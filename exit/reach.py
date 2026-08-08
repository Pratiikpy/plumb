#!/usr/bin/env python3
"""
reach.py — eligibility-reachable counterparty analysis for permissioned RWA tokens.

Answers, for a specific holder of a specific gated token:

    Of the counterparties that exist, how many are you LEGALLY PERMITTED to sell to,
    and for the ones you are not, exactly which rule stops you?

Method: read-only eth_call against live or forked state. Never a broadcast
transaction. No key, no credentials, no permission, no assets held.

------------------------------------------------------------------------------
THE DISTINCTION THIS TOOL EXISTS TO PROTECT (non-negotiable, enforced in code):

    ELIGIBILITY REACH  is not  LIQUIDITY.

A counterparty you are permitted to transfer to is not a counterparty who wants to
buy. Reporting "12 reachable counterparties" as though it were depth would be the
exact error the industry has made for eight years -- Propellr's CEO on the 2018
wave: "what they were claiming as liquidity, is really market access."

So this tool reports eligibility reach, labels it as such, and reports bid depth as
a SEPARATE, explicitly unmeasured field unless a venue is supplied. The verdict line
never merges them. `--require-bids` makes the omission fatal rather than cosmetic.

THE COVERAGE RULE (also enforced):
    We can only check counterparties we can enumerate. Every result therefore states
    its denominator and is labelled a LOWER BOUND. A reach of "4 of 4 known" is not
    "4 of all". Monad's public RPC caps eth_getLogs at 100 blocks and retains ~3.3h
    of state, so full holder enumeration is not available from the public endpoint,
    and the tool says so rather than implying completeness.

THE POSITIVE-CONTROL RULE (inherited from probe/scan.py):
    If the Policy contract refuses EVERY counterparty including ones independently
    known to be credentialed, the finding is about our call or the node -- not the
    holder. That is reported POLICY_NOT_OBSERVABLE, never "you can reach nobody".

Usage:
    python reach.py --token 0x... --holder 0x...
    python reach.py --token 0x... --holder 0x... --size 1000000 --json
    python reach.py --token 0x... --holder 0x... --counterparties cps.txt
    python reach.py --token 0x... --holder 0x... --rpc http://127.0.0.1:8546

Exit codes:
    0  completed
    2  bad arguments
    4  RPC unusable -- the result would be about the node, not the asset
    5  --require-bids given but no venue supplied, so exit cannot be evidenced
"""

from __future__ import annotations
import argparse, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# The prober already owns the verified RPC plumbing, the revert lexicon and the
# A-Pass decoder, all covered by its own 74 tests. Re-deriving them here would mean
# two decoders that can silently disagree about what a selector means -- and the
# whole product rests on that decoding being right exactly once.
sys.path.insert(0, os.path.join(ROOT, "probe"))
from scan import (  # noqa: E402
    Rpc, SEL, POLICY, APASS, KNOWN_HOLDERS, NO_PASS,
    enc_addr, enc_uint, revert_data, decode_refusal,
    preflight, apass_data, balance_of, policy_can_transfer,
)

# A counterparty that provably holds no credential. Included in every run as the
# negative control: if this address comes back REACHABLE, the gate is not filtering
# and no other result in the run means anything.
NEGATIVE_CONTROL = NO_PASS


# ---------------------------------------------------------------- counterparties
def load_counterparties(path: str | None) -> tuple[list[str], str]:
    """Return (addresses, provenance). Provenance is carried into the report so a
    reader always knows where the denominator came from."""
    if not path:
        return (list(KNOWN_HOLDERS),
                "built-in set of A-Pass holders discovered by scanning; NOT exhaustive")
    with io.open(path, encoding="utf-8") as f:
        addrs = [ln.strip() for ln in f
                 if ln.strip() and not ln.strip().startswith("#")]
    bad = [a for a in addrs if not (a.startswith("0x") and len(a) == 42)]
    if bad:
        raise ValueError(f"not an address: {bad[0]}")
    return (addrs, f"supplied by the caller in {os.path.basename(path)}")


# ---------------------------------------------------------------- per-counterparty
def assess(rpc: Rpc, token: str, holder: str, cp: str, size: int) -> dict:
    """Two independent questions per counterparty, kept separate on purpose.

    1. Policy.canTransfer  -- Cleanverse's own oracle, typed reverts naming the rule
    2. token.transfer      -- what the token ITSELF does, simulated from the holder

    They can disagree. A disagreement is a finding, not an error to be smoothed over,
    so both answers are reported verbatim and the mismatch is flagged.
    """
    rec: dict = {"counterparty": cp}

    pol = policy_can_transfer(rpc, token, holder, cp, size)
    rec["policy"] = pol

    tok = _simulate_transfer(rpc, token, holder, cp, size)
    rec["token"] = tok

    pol_ok = pol.get("outcome") == "ALLOWED"
    tok_ok = tok.get("outcome") == "ALLOWED"
    rec["reachable"] = bool(pol_ok and tok_ok)

    if pol_ok != tok_ok:
        rec["disagreement"] = (
            f"Policy says {pol.get('outcome')} but the token says {tok.get('outcome')}. "
            "The token's answer is the one that governs a real transfer."
        )

    # Why, in the reader's language, without inventing a reason we did not observe.
    if not rec["reachable"]:
        rec["blocked_by"] = (tok.get("refusal") or pol.get("refusal")
                             or "no revert reason returned")

    # Credential context for the counterparty. Explains the refusal rather than
    # merely asserting it -- "tier 5, KYC hash is zero" is actionable, "denied" is not.
    rec["credential"] = apass_data(rpc, cp)
    return rec


def _simulate_transfer(rpc: Rpc, token: str, frm: str, to: str, amt: int) -> dict:
    """Simulate the real transfer and report what actually happened.

    This is the difference between a depth chart and an observation. We do not tell
    the user what we think would happen; we run it against live state and report the
    outcome, including the verbatim revert. Anyone can re-run the same eth_call.
    """
    data = SEL["transfer"] + enc_addr(to) + enc_uint(amt)
    r = rpc.eth_call(token, data, frm)
    if "result" in r:
        res = r["result"]
        if res in ("0x", "", None):
            return {"outcome": "ALLOWED", "note": "no returndata; treated as success"}
        try:
            return {"outcome": "ALLOWED" if int(res, 16) == 1 else "RETURNED_FALSE"}
        except ValueError:
            return {"outcome": "ALLOWED", "note": "unparseable returndata"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"outcome": "REFUSED", "selector": sel, "refusal": human, "raw": rd}


# ---------------------------------------------------------------- the run
def analyse(rpc: Rpc, token: str, holder: str, size: int,
            counterparties: list[str], provenance: str,
            venue: str | None = None) -> dict:
    out: dict = {
        "token": token,
        "holder": holder,
        "size": size,
        "counterparty_provenance": provenance,
        "measures": "ELIGIBILITY REACH ONLY - this is not liquidity and not depth",
    }

    # The holder's own position. A reach analysis for a holder with nothing to sell
    # is a hypothetical, and it must be labelled as one rather than read as advice.
    bal = balance_of(rpc, token, holder)
    out["holder_balance"] = bal
    out["holder_credential"] = apass_data(rpc, holder)
    if bal == 0:
        out["hypothetical"] = (
            "The holder's balance is zero, so this describes what WOULD be reachable, "
            "not an exit they can take today."
        )
    elif 0 < bal < size:
        out["hypothetical"] = (
            f"Requested size {size} exceeds the holder's balance {bal}. Results describe "
            "a position larger than the one held."
        )

    # Never analyse the holder against itself -- a self-transfer is always permitted
    # and would inflate reach by one for free.
    targets = [c for c in counterparties if c.lower() != holder.lower()]
    if NEGATIVE_CONTROL.lower() not in [t.lower() for t in targets]:
        targets = targets + [NEGATIVE_CONTROL]

    results = [assess(rpc, token, holder, cp, size) for cp in targets]
    out["counterparties"] = results

    # -------- controls, evaluated before any verdict is allowed to form
    control = next((r for r in results
                    if r["counterparty"].lower() == NEGATIVE_CONTROL.lower()), None)
    graded = [r for r in results
              if r["counterparty"].lower() != NEGATIVE_CONTROL.lower()]

    out["negative_control"] = {
        "address": NEGATIVE_CONTROL,
        "holds_credential": bool((control or {}).get("credential", {}).get("present")),
        "reachable": bool((control or {}).get("reachable")),
    }

    reachable = [r for r in graded if r["reachable"]]
    blocked = [r for r in graded if not r["reachable"]]

    out["reach"] = {
        "reachable": len(reachable),
        "checked": len(graded),
        "bound": "LOWER BOUND - only enumerable counterparties were checked",
    }

    # A negative control that comes back reachable invalidates the whole run.
    if control is not None and control.get("reachable"):
        out["verdict"] = "GATE_NOT_FILTERING"
        out["verdict_plain"] = (
            "An address holding no credential at all was permitted. The gate is not "
            "filtering on this token, so no reach number from this run is meaningful."
        )
    elif len(graded) == 0:
        out["verdict"] = "NO_COUNTERPARTIES_ENUMERATED"
        out["verdict_plain"] = "No counterparties could be checked. This is a coverage gap, not a finding about the asset."
    elif not reachable:
        # Distinguish "everyone is genuinely blocked" from "we cannot see anything".
        observed = [r for r in graded
                    if r["token"].get("selector") or r["token"].get("outcome") == "ALLOWED"]
        if not observed:
            out["verdict"] = "POLICY_NOT_OBSERVABLE"
            out["verdict_plain"] = (
                "Not one counterparty produced a decodable answer. This is a statement "
                "about the node or our call, NOT about the holder's ability to exit."
            )
        else:
            out["verdict"] = "NO_ELIGIBLE_COUNTERPARTY"
            out["verdict_plain"] = (
                f"Of {len(graded)} enumerable counterparties, this holder is permitted to "
                "transfer to none. Every refusal below carries the rule that caused it."
            )
    else:
        out["verdict"] = "ELIGIBLE_COUNTERPARTIES_EXIST"
        out["verdict_plain"] = (
            f"This holder is permitted to transfer to {len(reachable)} of {len(graded)} "
            "enumerable counterparties. Permission to transfer is NOT a bid - see below."
        )

    # -------- the part everyone else reports as liquidity, reported honestly
    if venue:
        out["bid_depth"] = {
            "state": "NOT_IMPLEMENTED_FOR_VENUE",
            "venue": venue,
            "detail": (
                "A venue was supplied but no order-book adapter is wired for it. Rather "
                "than emit a zero that would read as 'no bids', this states the gap."
            ),
        }
    else:
        out["bid_depth"] = {
            "state": "NOT_MEASURED",
            "detail": (
                "No venue was supplied, so no bid was looked for. This is an absence of "
                "measurement, NOT a measurement of absence. Eligibility reach above says "
                "nothing about whether anyone will buy."
            ),
        }

    # Refusals grouped by the rule that caused them -- the view a supervisor asks for.
    by_rule: dict[str, int] = {}
    for r in blocked:
        by_rule[r.get("blocked_by", "unknown")] = by_rule.get(r.get("blocked_by", "unknown"), 0) + 1
    out["blocked_by_rule"] = by_rule

    return out


# ---------------------------------------------------------------- rendering
def render(rep: dict) -> str:
    L = []
    a = L.append
    a("")
    a("  EXIT REACH")
    a("  " + "-" * 66)
    a(f"  token         {rep['token']}")
    a(f"  holder        {rep['holder']}")
    hc = rep.get("holder_credential", {})
    if hc.get("present"):
        a(f"                tier {hc.get('tier')}, sub-tier {hc.get('sub_tier')}, "
          f"KYC {'ABSENT' if hc.get('kyc_hash_is_zero') else 'present'}")
    else:
        a("                holds no A-Pass credential")
    bal = rep.get("holder_balance", -1)
    a(f"  balance       {bal if bal >= 0 else 'unreadable'}")
    a(f"  size tested   {rep['size']}")
    a("")

    if rep.get("hypothetical"):
        a(f"  ! {rep['hypothetical']}")
        a("")

    r = rep["reach"]
    a(f"  ELIGIBILITY REACH   {r['reachable']} of {r['checked']} enumerable counterparties")
    a(f"                      {r['bound']}")
    a(f"                      source: {rep['counterparty_provenance']}")
    a("")

    for c in rep["counterparties"]:
        if c["counterparty"].lower() == NEGATIVE_CONTROL.lower():
            continue
        mark = "REACHABLE" if c["reachable"] else "BLOCKED  "
        a(f"  {mark}  {c['counterparty']}")
        cred = c.get("credential", {})
        if cred.get("present"):
            a(f"             tier {cred.get('tier')}, "
              f"KYC {'ABSENT' if cred.get('kyc_hash_is_zero') else 'present'}"
              + (f", expires {cred.get('expiry')}" if cred.get("expiry") else ", no expiry set"))
        else:
            a("             no A-Pass credential")
        if not c["reachable"]:
            a(f"             {c['blocked_by']}")
        if c.get("disagreement"):
            a(f"             ! {c['disagreement']}")
        a("")

    nc = rep["negative_control"]
    a(f"  negative control    {nc['address']}")
    a(f"                      credential: {'present' if nc['holds_credential'] else 'none'}"
      f"  reachable: {nc['reachable']}"
      + ("   <-- INVALIDATES THIS RUN" if nc["reachable"] else "   (correctly refused)"))
    a("")

    bd = rep["bid_depth"]
    a(f"  BID DEPTH           {bd['state']}")
    for line in _wrap(bd["detail"], 62):
        a(f"                      {line}")
    a("")

    a(f"  VERDICT  {rep['verdict']}")
    for line in _wrap(rep["verdict_plain"], 66):
        a(f"           {line}")
    a("")
    return "\n".join(L)


def _wrap(s: str, w: int) -> list[str]:
    words, out, cur = s.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > w:
            out.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        out.append(cur)
    return out


# ---------------------------------------------------------------- cli
def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Eligibility-reachable counterparty analysis. Reports eligibility "
                    "reach, which is NOT liquidity and NOT depth.")
    p.add_argument("--token", required=True, help="permissioned token address")
    p.add_argument("--holder", required=True, help="the holder trying to exit")
    p.add_argument("--size", type=int, default=1,
                   help="position size in base units (default 1)")
    p.add_argument("--rpc", default="https://testnet-rpc.monad.xyz",
                   help="RPC endpoint; point at a local fork to stay off the issuer's node")
    p.add_argument("--counterparties",
                   help="file of candidate counterparty addresses, one per line")
    p.add_argument("--venue", help="venue address for bid depth (no adapter wired yet)")
    p.add_argument("--require-bids", action="store_true",
                   help="fail with exit 5 unless bid depth was actually measured, so a "
                        "reach number can never be mistaken for an evidenced exit")
    p.add_argument("--json", action="store_true", help="machine-readable output")
    p.add_argument("--out", help="write the JSON report to this path")
    args = p.parse_args(argv)

    for label, val in (("--token", args.token), ("--holder", args.holder)):
        if not (val.startswith("0x") and len(val) == 42):
            sys.stderr.write(f"ERROR: {label} is not a 20-byte address: {val}\n")
            return 2
    if args.size < 0:
        sys.stderr.write("ERROR: --size cannot be negative\n")
        return 2

    try:
        cps, provenance = load_counterparties(args.counterparties)
    except (OSError, ValueError) as e:
        sys.stderr.write(f"ERROR: could not read --counterparties: {e}\n")
        return 2
    if not cps:
        sys.stderr.write("ERROR: the counterparty file is empty. An empty denominator "
                         "would produce a reach of 0/0, which reads as a finding but is "
                         "a coverage gap.\n")
        return 2

    rpc = Rpc(args.rpc)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(
            f"ERROR: RPC is {pf['state']} ({pf.get('detail', '')}).\n"
            "Any result now would describe the node, not the asset. Refusing to guess.\n")
        return 4

    rep = analyse(rpc, args.token, args.holder, args.size, cps, provenance, args.venue)
    rep["chain_id"] = pf.get("chain_id")
    rep["rpc"] = args.rpc

    if args.out:
        try:
            with io.open(args.out, "w", encoding="utf-8") as f:
                json.dump(rep, f, indent=2)
        except OSError as e:
            sys.stderr.write(f"ERROR: could not write --out: {e}\n")
            return 1

    sys.stdout.write(json.dumps(rep, indent=2) if args.json else render(rep))
    sys.stdout.write("\n")

    if args.require_bids and rep["bid_depth"]["state"] != "MEASURED":
        sys.stderr.write(
            "ERROR: --require-bids was given but bid depth was not measured. "
            "Eligibility reach alone does not evidence an exit.\n")
        return 5
    return 0


if __name__ == "__main__":
    sys.exit(main())
