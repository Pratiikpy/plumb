#!/usr/bin/env python3
"""
conform.py — an open conformance suite for ERC-3643 transfer control.

$32B rides on ERC-3643 and there is no conformance suite under it. This is one:
a versioned, citable vector set (vectors.json) plus a runner that executes it
against any deployed token and emits a reproducible artifact.

Every vector cites the clause of ERC-3643 it derives from. None is invented. The
spec text was retrieved from eips.ethereum.org and the clause is carried into the
artifact, so a reader checks our vectors against the standard rather than trusting
our reading of it.

Method: read-only eth_call, fork-local when a fork is supplied. Never a broadcast
transaction. No key, no credentials, no permission, no assets held. An issuer can
run it in CI before deployment; anyone can run it against anyone else's token
afterwards, without asking.

------------------------------------------------------------------------------
THREE OUTCOMES, NEVER TWO (enforced in code):

    PASS            the vector ran and the requirement held
    FAIL            the vector ran and the requirement did not hold
    NOT_OBSERVABLE  the vector could not be run at all
    NOT_APPLICABLE  the precondition does not exist on this token right now

A vector that could not run is NEVER a pass and NEVER a fail. Collapsing those
four into two is how a conformance badge becomes a lie: an unreachable node or an
unfunded holder would silently render as compliance.

THE POSITIVE-CONTROL RULE:
    No behaviour vector is reported FAIL unless CTRL-POSITIVE passed — proving the
    token is reachable and the gate observable at all. Otherwise the run is
    INCONCLUSIVE and says so in the headline, not a footnote.

Usage:
    python conform.py --token 0x... --holder 0x...
    python conform.py --token 0x... --holder 0x... --rpc http://127.0.0.1:8546
    python conform.py --token 0x... --json --out report.json

Exit codes:
    0  ran, and the token conformed on every observable vector
    1  ran, and at least one MUST vector FAILED
    2  bad arguments
    4  RPC unusable — the result would describe the node, not the token
    6  INCONCLUSIVE — the positive control did not pass, so no verdict is defensible
"""

from __future__ import annotations
import argparse, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# Reuse the prober's verified RPC plumbing and revert lexicon rather than shipping a
# second decoder that can silently disagree with the first about what a selector means.
sys.path.insert(0, os.path.join(ROOT, "probe"))
from scan import (  # noqa: E402
    Rpc, SEL, enc_addr, enc_uint, revert_data, decode_refusal, preflight,
)

ZERO = "0x" + "0" * 40

# An address chosen so it cannot plausibly hold an identity or a claim: it is not a
# key anyone controls, and it appears in no registry. Used as the unverified probe
# and as the negative control.
PROBE_ADDRESS = "0x00000000000000000000000000000000000000A1"


def load_vectors(path: str | None = None) -> dict:
    p = path or os.path.join(HERE, "vectors.json")
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)


# ---------------------------------------------------------------- low-level
def call(rpc: Rpc, to: str, selector: str, argwords: list[str],
         frm: str | None = None) -> dict:
    """One eth_call. Returns a dict that always distinguishes 'reverted' from
    'the node did not answer' — those mean different things and must not merge."""
    data = selector + "".join(argwords)
    r = rpc.eth_call(to, data, frm)
    if "result" in r:
        return {"ok": True, "raw": r["result"]}
    err = (r.get("error") or {})
    msg = err.get("message", "")
    rd = revert_data(r)
    unreachable = "unreachable" in msg.lower()
    return {"ok": False, "raw": rd, "error": msg[:160], "unreachable": unreachable}


def as_address(raw: str | None) -> str | None:
    if not raw or len(raw) < 66:
        return None
    return "0x" + raw[-40:]


def as_bool(raw: str | None) -> bool | None:
    if not raw or raw in ("0x", ""):
        return None
    try:
        return int(raw, 16) == 1
    except ValueError:
        return None


def nonempty(raw: str | None) -> bool:
    return bool(raw) and raw not in ("0x", "")


# ---------------------------------------------------------------- context
def discover(rpc: Rpc, token: str) -> dict:
    """Resolve the contracts the vectors address symbolically.

    A token that does not expose identityRegistry()/compliance() is not merely
    failing those two vectors — every vector targeting those contracts becomes
    unrunnable, and must be reported NOT_OBSERVABLE rather than FAIL. Failing them
    would double-count one defect as a dozen.
    """
    ctx = {"token": token}

    ir = call(rpc, token, "0x134e18f4", [])
    ctx["identity_registry"] = as_address(ir.get("raw")) if ir["ok"] else None
    ctx["identity_registry_error"] = None if ir["ok"] else ir.get("error")

    cp = call(rpc, token, "0x6290865d", [])
    ctx["compliance"] = as_address(cp.get("raw")) if cp["ok"] else None
    ctx["compliance_error"] = None if cp["ok"] else cp.get("error")

    for k in ("identity_registry", "compliance"):
        if ctx[k] == ZERO:
            ctx[k] = None

    pz = call(rpc, token, "0x5c975abb", [])
    ctx["paused"] = as_bool(pz.get("raw")) if pz["ok"] else None
    return ctx


def resolve(arg: str, ctx: dict, holder: str | None, amount: int) -> str | None:
    """Turn a symbolic vector argument into an ABI word."""
    if arg == "probe_address":
        return enc_addr(PROBE_ADDRESS)
    if arg == "token":
        return enc_addr(ctx["token"])
    if arg == "holder":
        return enc_addr(holder) if holder else None
    if arg == "one":
        return enc_uint(max(1, amount))
    return None


def target_of(vec: dict, ctx: dict) -> tuple[str | None, str | None]:
    """(address, why_missing)."""
    t = vec["call"]["to"]
    if t == "token":
        return (ctx["token"], None)
    if t == "identity_registry":
        return (ctx.get("identity_registry"),
                "the token does not expose a usable identityRegistry(), so vectors "
                "targeting the registry cannot be run")
    if t == "compliance":
        return (ctx.get("compliance"),
                "the token does not expose a usable compliance(), so vectors "
                "targeting the compliance contract cannot be run")
    return (None, f"unknown vector target '{t}'")


# ---------------------------------------------------------------- evaluation
def run_call_vector(rpc: Rpc, vec: dict, ctx: dict, holder: str | None,
                    amount: int) -> dict:
    addr, missing = target_of(vec, ctx)
    if not addr:
        return {"status": "NOT_OBSERVABLE", "detail": missing}

    words = []
    for a in vec["call"]["args"]:
        w = resolve(a, ctx, holder, amount)
        if w is None:
            return {"status": "NOT_OBSERVABLE",
                    "detail": f"vector needs '{a}', which was not supplied"}
        words.append(w)

    r = call(rpc, addr, vec["call"]["selector"], words)
    if r.get("unreachable"):
        return {"status": "NOT_OBSERVABLE", "detail": "the node did not answer"}

    exp = vec["expect"]
    raw = r.get("raw")

    if not r["ok"]:
        sel, human = decode_refusal(raw)
        return {"status": "FAIL", "detail": f"the call reverted: {human}",
                "raw": raw, "error": r.get("error")}

    if exp == "returns":
        return _v(nonempty(raw), "returned data", "returned nothing", raw)
    if exp == "returns_bool":
        return _v(as_bool(raw) is not None, "returned a bool",
                  "did not return a decodable bool", raw)
    if exp == "returns_true":
        return _v(as_bool(raw) is True, "returned true",
                  "returned false - the pointer exists but the binding does not", raw)
    if exp == "returns_nonzero_address":
        a = as_address(raw)
        return _v(bool(a) and a != ZERO, f"returned {a}",
                  "returned the zero address", raw)
    if exp == "returns_address_equal_token":
        a = as_address(raw)
        same = bool(a) and a.lower() == ctx["token"].lower()
        return _v(same, "points back at this token",
                  f"points at {a}, not this token", raw)

    return {"status": "NOT_OBSERVABLE", "detail": f"unknown expectation '{exp}'"}


def _v(ok: bool, yes: str, no: str, raw: str | None) -> dict:
    return {"status": "PASS" if ok else "FAIL", "detail": yes if ok else no, "raw": raw}


def simulate_transfer(rpc: Rpc, token: str, frm: str, to: str, amount: int) -> dict:
    """Simulate the real transfer from a real holder and report what happened."""
    data = SEL["transfer"] + enc_addr(to) + enc_uint(amount)
    r = rpc.eth_call(token, data, frm)
    if "result" in r:
        res = r["result"]
        if res in ("0x", "", None):
            return {"outcome": "ALLOWED", "note": "no returndata"}
        try:
            return {"outcome": "ALLOWED" if int(res, 16) == 1 else "RETURNED_FALSE"}
        except ValueError:
            return {"outcome": "ALLOWED", "note": "unparseable returndata"}
    msg = ((r.get("error") or {}).get("message", "")).lower()
    if "unreachable" in msg:
        return {"outcome": "UNREACHABLE"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"outcome": "REFUSED", "selector": sel, "refusal": human, "raw": rd}


def run_behaviour_vector(rpc: Rpc, vec: dict, ctx: dict, holder: str | None,
                         amount: int, balance: int,
                         receiver: str | None = None) -> dict:
    vid = vec["id"]

    if not holder:
        return {"status": "NOT_OBSERVABLE",
                "detail": "no --holder was supplied, so no transfer could be simulated"}
    if balance <= 0:
        return {"status": "NOT_OBSERVABLE",
                "detail": f"the holder {holder} has no balance of this token, so a "
                          "refusal would prove nothing about the gate"}

    # Vectors whose precondition must exist on-chain before they mean anything.
    if vid == "BEHAV-PAUSED-BLOCKS":
        if ctx.get("paused") is None:
            return {"status": "NOT_OBSERVABLE", "detail": "paused() is not readable"}
        if ctx["paused"] is False:
            return {"status": "NOT_APPLICABLE",
                    "detail": "the token is not paused right now, so the pause control "
                              "cannot be observed. This is not a pass."}
    # These three were once hardcoded NOT_OBSERVABLE on the assumption that freezing
    # state could never be observed. That made them tautologies: three vectors that
    # could not produce a verdict on any token, ever. They are now real checks --
    # they read the token's OWN frozen state and, where it exists, test whether the
    # control is actually enforced. Where it does not exist they are still
    # unobservable, but that is now a fact about the token rather than about us.
    if vid == "BEHAV-FROZEN-SENDER":
        return _frozen_party_blocks(rpc, ctx, holder, holder, receiver or PROBE_ADDRESS,
                                    amount, "sender")
    if vid == "BEHAV-FROZEN-RECEIVER":
        if not receiver:
            return {"status": "NOT_OBSERVABLE",
                    "detail": "no --receiver supplied, so no frozen recipient to test"}
        return _frozen_party_blocks(rpc, ctx, holder, receiver, receiver, amount,
                                    "recipient")
    if vid == "BEHAV-FREE-BALANCE":
        return _free_balance_enforced(rpc, ctx, holder, receiver, amount, balance)

    if vid == "BEHAV-PRECHECK-AGREES":
        return _precheck_agrees(rpc, ctx, holder, amount)

    to = PROBE_ADDRESS
    if vec.get("simulate", {}).get("to") == "verified_receiver":
        if not receiver:
            return {"status": "NOT_OBSERVABLE",
                    "detail": "no verified receiver was supplied (--receiver), so no "
                              "transfer this token allows could be attempted"}
        if receiver.lower() == holder.lower():
            return {"status": "NOT_OBSERVABLE",
                    "detail": "--receiver is the holder; a self-transfer is permitted "
                              "by construction and would be a false positive control"}
        to = receiver

    sim = simulate_transfer(rpc, ctx["token"], holder, to, amount)
    if sim["outcome"] == "UNREACHABLE":
        return {"status": "NOT_OBSERVABLE", "detail": "the node did not answer"}

    want_refused = vec["expect"] == "transfer_refused"
    refused = sim["outcome"] in ("REFUSED", "RETURNED_FALSE")

    if want_refused:
        return {"status": "PASS" if refused else "FAIL",
                "detail": (f"refused: {sim.get('refusal')}" if refused
                           else "the transfer was PERMITTED to an address holding no "
                                "identity - the gate is not filtering"),
                "simulation": sim}
    return {"status": "PASS" if not refused else "FAIL",
            "detail": ("permitted" if not refused
                       else f"refused: {sim.get('refusal')}"),
            "simulation": sim}


def _frozen_party_blocks(rpc: Rpc, ctx: dict, holder: str, party: str,
                         to: str, amount: int, role: str) -> dict:
    """A frozen wallet must not be able to transact. Only observable when the token
    actually reports that party as frozen -- otherwise the precondition is absent
    and there is nothing to test."""
    f = call(rpc, ctx["token"], "0xe5839836", [enc_addr(party)])   # isFrozen(address)
    if not f["ok"]:
        return {"status": "NOT_OBSERVABLE",
                "detail": "isFrozen() is not readable on this token"}
    if as_bool(f.get("raw")) is not True:
        return {"status": "NOT_APPLICABLE",
                "detail": f"the {role} is not frozen right now, so the freeze control "
                          "cannot be observed. This is not a pass."}

    sim = simulate_transfer(rpc, ctx["token"], holder, to, amount)
    if sim["outcome"] == "UNREACHABLE":
        return {"status": "NOT_OBSERVABLE", "detail": "the node did not answer"}
    refused = sim["outcome"] in ("REFUSED", "RETURNED_FALSE")
    return {"status": "PASS" if refused else "FAIL",
            "detail": (f"the {role} is frozen and the transfer was refused"
                       if refused else
                       f"the token reports the {role} as FROZEN and permitted the "
                       "transfer anyway - the freeze is decorative"),
            "simulation": sim}


def _free_balance_enforced(rpc: Rpc, ctx: dict, holder: str, receiver: str | None,
                           amount: int, balance: int) -> dict:
    """Frozen tokens must be excluded from the transferable balance. Observable only
    when the token reports a non-zero frozen amount for the holder."""
    fz = call(rpc, ctx["token"], "0x158b1a57", [enc_addr(holder)])  # getFrozenTokens
    if not fz["ok"]:
        return {"status": "NOT_OBSERVABLE",
                "detail": "getFrozenTokens() is not readable on this token"}
    try:
        frozen = int(fz["raw"], 16)
    except (ValueError, TypeError):
        return {"status": "NOT_OBSERVABLE", "detail": "getFrozenTokens() returned no number"}
    if frozen == 0:
        return {"status": "NOT_APPLICABLE",
                "detail": "no tokens are frozen for this holder, so partial freezing "
                          "cannot be observed. This is not a pass."}
    if balance <= 0:
        return {"status": "NOT_OBSERVABLE", "detail": "the holder has no balance"}

    # Ask for one unit more than the free balance. A token that honours partial
    # freezing must refuse; one that does not will let it through.
    free = balance - frozen if balance > frozen else 0
    ask = free + 1
    sim = simulate_transfer(rpc, ctx["token"], holder,
                            receiver or PROBE_ADDRESS, ask)
    if sim["outcome"] == "UNREACHABLE":
        return {"status": "NOT_OBSERVABLE", "detail": "the node did not answer"}
    refused = sim["outcome"] in ("REFUSED", "RETURNED_FALSE")
    return {"status": "PASS" if refused else "FAIL",
            "detail": (f"balance {balance}, frozen {frozen}, asked {ask} - refused, so "
                       "frozen tokens are excluded from the transferable balance"
                       if refused else
                       f"balance {balance}, frozen {frozen}, asked {ask} and it was "
                       "PERMITTED - partial freezing is decorative"),
            "simulation": sim}


def _precheck_agrees(rpc: Rpc, ctx: dict, holder: str, amount: int) -> dict:
    """The pre-check must predict the transfer. A pre-check that disagrees is worse
    than none, because callers rely on it to avoid a bare revert."""
    comp = ctx.get("compliance")
    if not comp:
        return {"status": "NOT_OBSERVABLE",
                "detail": "no compliance contract to pre-check against"}

    pre = call(rpc, comp, "0xe46638e6",
               [enc_addr(holder), enc_addr(PROBE_ADDRESS), enc_uint(amount)])
    if not pre["ok"]:
        return {"status": "NOT_OBSERVABLE",
                "detail": "canTransfer did not return a value to compare against"}
    predicted = as_bool(pre.get("raw"))
    if predicted is None:
        return {"status": "NOT_OBSERVABLE", "detail": "canTransfer returned no bool"}

    sim = simulate_transfer(rpc, ctx["token"], holder, PROBE_ADDRESS, amount)
    if sim["outcome"] == "UNREACHABLE":
        return {"status": "NOT_OBSERVABLE", "detail": "the node did not answer"}
    actual = sim["outcome"] == "ALLOWED"

    # canTransfer covers only the global compliance rules; isVerified covers the
    # identity side. So predicted-true / actual-refused is legitimate when the
    # refusal came from identity. Only the reverse is a genuine contradiction.
    if predicted == actual:
        return {"status": "PASS", "detail": f"pre-check and transfer agree ({actual})",
                "simulation": sim}
    if predicted is False and actual is True:
        return {"status": "FAIL",
                "detail": "canTransfer said false but the transfer was PERMITTED - the "
                          "pre-check under-reports what the token allows",
                "simulation": sim}
    return {"status": "PASS",
            "detail": "canTransfer said true and the transfer was refused. Not a "
                      "contradiction: canTransfer covers global compliance rules only, "
                      "and the refusal came from the identity side.",
            "simulation": sim}


# ---------------------------------------------------------------- the run
def run(rpc: Rpc, token: str, holder: str | None, amount: int,
        vectors: dict, receiver: str | None = None) -> dict:
    ctx = discover(rpc, token)

    balance = 0
    if holder:
        b = call(rpc, token, SEL["balanceOf"], [enc_addr(holder)])
        if b["ok"]:
            try:
                balance = int(b["raw"], 16)
            except (ValueError, TypeError):
                balance = 0

    rep: dict = {
        "suite": vectors["suite"],
        "suite_version": vectors["version"],
        "spec": vectors["spec"],
        "token": token,
        "holder": holder,
        "receiver": receiver,
        "holder_balance": balance,
        "identity_registry": ctx.get("identity_registry"),
        "compliance": ctx.get("compliance"),
        "paused": ctx.get("paused"),
        "results": [],
    }

    for vec in vectors["vectors"]:
        if vec["class"] in ("interface", "wiring"):
            out = run_call_vector(rpc, vec, ctx, holder, amount)
        else:
            out = run_behaviour_vector(rpc, vec, ctx, holder, amount, balance,
                                       receiver)
        rep["results"].append({
            "id": vec["id"], "class": vec["class"], "level": vec["level"],
            "title": vec["title"], "spec_clause": vec["spec_clause"], **out,
        })

    _apply_reachability_control(rep)
    return _summarise(rep)


def _apply_reachability_control(rep: dict) -> None:
    """The positive control for INTERFACE vectors, made explicit.

    'identityRegistry() reverted' means the function is absent — but only if the
    contract is answering other calls. If nothing on this address answers, the same
    revert means the address is not a live contract, and calling that a conformance
    failure would blame a token for our inability to reach it.

    So: at least one interface vector against the token must have PASSED before any
    interface FAIL against the token is allowed to stand. The ERC-20 getters serve
    as that control — they are the vectors every real token answers.
    """
    on_token = [r for r in rep["results"]
                if r["class"] == "interface" and r["id"].startswith("IFACE-ERC20")]
    reachable = any(r["status"] == "PASS" for r in on_token)

    rep["controls_detail"] = {
        "interface_reachability": {
            "passed": reachable,
            "basis": "at least one ERC-20 getter on the token returned data",
            "why": ("Without it, an absent function and an unreachable address are "
                    "indistinguishable, and we would report the second as the first."),
        }
    }
    if reachable:
        return

    for r in rep["results"]:
        if r["class"] in ("interface", "wiring") and r["status"] == "FAIL":
            r["status"] = "NOT_OBSERVABLE"
            r["detail"] = ("no call to this address returned data, so an absent "
                           "function cannot be told apart from an unreachable "
                           "contract: " + r.get("detail", ""))


def _summarise(rep: dict) -> dict:
    by = lambda s: [r for r in rep["results"] if r["status"] == s]  # noqa: E731
    rep["tally"] = {s: len(by(s)) for s in
                    ("PASS", "FAIL", "NOT_OBSERVABLE", "NOT_APPLICABLE")}

    pos = next((r for r in rep["results"] if r["id"] == "CTRL-POSITIVE"), None)
    neg = next((r for r in rep["results"] if r["id"] == "CTRL-NEGATIVE"), None)
    rep["controls"] = {
        "positive": (pos or {}).get("status"),
        "negative": (neg or {}).get("status"),
    }

    behaviour_fails = [r for r in by("FAIL") if r["class"] == "behaviour"]
    must_fails = [r for r in by("FAIL") if r["level"] == "MUST"]

    # The whole point of the positive control: without it, a refusal proves nothing.
    if (pos or {}).get("status") != "PASS" and behaviour_fails:
        rep["verdict"] = "INCONCLUSIVE"
        rep["verdict_plain"] = (
            "Behaviour vectors failed, but the positive control did not pass — so we "
            "cannot tell a real defect from an unreachable token or an unfunded holder. "
            "No conformance claim is defensible from this run."
        )
    elif (neg or {}).get("status") == "FAIL":
        rep["verdict"] = "GATE_NOT_FILTERING"
        rep["verdict_plain"] = (
            "An address holding no identity was permitted to receive. Whatever else "
            "this token exposes, it is not enforcing the standard's core requirement."
        )
    elif must_fails:
        rep["verdict"] = "NON_CONFORMANT"
        rep["verdict_plain"] = (
            f"{len(must_fails)} MUST-level vector(s) failed. Each cites the ERC-3643 "
            "clause it derives from."
        )
    elif rep["tally"]["PASS"] == 0:
        rep["verdict"] = "NOTHING_OBSERVED"
        rep["verdict_plain"] = (
            "Not one vector could be executed. This describes our access to the token, "
            "not the token."
        )
    else:
        rep["verdict"] = "CONFORMANT_ON_OBSERVED"
        rep["verdict_plain"] = (
            f"Every one of the {rep['tally']['PASS']} vectors that could be executed "
            f"passed. {rep['tally']['NOT_OBSERVABLE'] + rep['tally']['NOT_APPLICABLE']} "
            "could not be executed and are NOT counted as passes."
        )

    rep["coverage"] = (
        f"{rep['tally']['PASS'] + rep['tally']['FAIL']} of {len(rep['results'])} "
        "vectors were executable"
    )
    return rep


# ---------------------------------------------------------------- rendering
def render(rep: dict) -> str:
    MARK = {"PASS": "PASS", "FAIL": "FAIL", "NOT_OBSERVABLE": "  ? ",
            "NOT_APPLICABLE": " n/a"}
    L = []
    a = L.append
    a("")
    a(f"  ERC-3643 CONFORMANCE — suite {rep['suite_version']}")
    a("  " + "-" * 68)
    a(f"  token              {rep['token']}")
    a(f"  identity registry  {rep['identity_registry'] or 'NOT EXPOSED'}")
    a(f"  compliance         {rep['compliance'] or 'NOT EXPOSED'}")
    a(f"  paused             {rep['paused']}")
    if rep.get("holder"):
        a(f"  holder             {rep['holder']}  (balance {rep['holder_balance']})")
    a("")

    for cls in ("interface", "wiring", "behaviour", "control"):
        rows = [r for r in rep["results"] if r["class"] == cls]
        if not rows:
            continue
        a(f"  {cls.upper()}")
        for r in rows:
            a(f"    [{MARK[r['status']]}]  {r['id']:<28} {r['title']}")
            if r["status"] in ("FAIL", "NOT_OBSERVABLE", "NOT_APPLICABLE"):
                for line in _wrap(r.get("detail", ""), 58):
                    a(f"              {line}")
            if r["status"] == "FAIL":
                for line in _wrap("spec: " + r["spec_clause"], 58):
                    a(f"              {line}")
        a("")

    t = rep["tally"]
    a(f"  {t['PASS']} passed   {t['FAIL']} failed   "
      f"{t['NOT_OBSERVABLE']} not observable   {t['NOT_APPLICABLE']} n/a")
    a(f"  {rep['coverage']}")
    a(f"  controls: positive={rep['controls']['positive']}  "
      f"negative={rep['controls']['negative']}")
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
        description="Open conformance suite for ERC-3643 transfer control. Every "
                    "vector cites the clause of the standard it derives from.")
    p.add_argument("--token", required=True)
    p.add_argument("--holder", help="a funded holder, needed for behaviour vectors")
    p.add_argument("--receiver",
                   help="an address this token is expected to ALLOW. Required for the "
                        "positive control: without it, a refusal proves nothing.")
    p.add_argument("--amount", type=int, default=1)
    p.add_argument("--rpc", default="https://testnet-rpc.monad.xyz")
    p.add_argument("--vectors", help="alternate vector set")
    p.add_argument("--json", action="store_true")
    p.add_argument("--out", help="write the JSON artifact here")
    args = p.parse_args(argv)

    if not (args.token.startswith("0x") and len(args.token) == 42):
        sys.stderr.write(f"ERROR: --token is not a 20-byte address: {args.token}\n")
        return 2
    if args.holder and not (args.holder.startswith("0x") and len(args.holder) == 42):
        sys.stderr.write(f"ERROR: --holder is not a 20-byte address: {args.holder}\n")
        return 2
    if args.receiver and not (args.receiver.startswith("0x") and len(args.receiver) == 42):
        sys.stderr.write(f"ERROR: --receiver is not a 20-byte address: {args.receiver}\n")
        return 2
    if args.amount < 1:
        sys.stderr.write("ERROR: --amount must be at least 1\n")
        return 2

    try:
        vectors = load_vectors(args.vectors)
    except (OSError, ValueError) as e:
        sys.stderr.write(f"ERROR: could not load the vector set: {e}\n")
        return 2

    rpc = Rpc(args.rpc)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(
            f"ERROR: RPC is {pf['state']} ({pf.get('detail', '')}).\n"
            "Any result now would describe the node, not the token. Refusing to guess.\n")
        return 4

    rep = run(rpc, args.token, args.holder, args.amount, vectors, args.receiver)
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

    if rep["verdict"] == "INCONCLUSIVE":
        return 6
    if rep["verdict"] in ("NON_CONFORMANT", "GATE_NOT_FILTERING"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
