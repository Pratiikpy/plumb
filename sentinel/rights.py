#!/usr/bin/env python3
"""
rights.py — Sentinel Tier 1. Exercise every holder right, and find the SIZE at
which each one switches on.

Everyone reports whether a transfer is allowed. Nobody reports **at what position
size**. Yet that is the number that decides whether a right is real for a retail
holder: a redemption that only works above 100,000 units is not a redemption a
small holder has, and no product in this category publishes the threshold.

This exercises each right across the size axis and binary-searches the exact
boundary where the answer flips.

    transfer   : allowed at 1, allowed at 10,000, REFUSED at 10,001
                 -> a per-transfer ceiling exists at 10,000, undocumented

------------------------------------------------------------------------------
WHAT MAKES A THRESHOLD REAL (enforced in code):

 1. MECHANICAL IS NOT COMPLIANCE. Running out of balance is not a right being
    withheld. A threshold is only reported when the refusal is a COMPLIANCE
    refusal — an insufficient-balance revert at size N is thrown away, not
    published as "your transfer right ends at N". This was a real bug class in
    the prober and it is the easiest way to invent a finding here.

 2. MONOTONICITY IS VERIFIED, NOT ASSUMED. Binary search is only valid if the
    answer flips once. Before reporting a boundary the tool re-probes both sides
    and, if the behaviour is not monotone, reports NON_MONOTONE with the samples
    instead of a fake clean number.

 3. A POSITIVE CONTROL GATES EVERY THRESHOLD. If nothing succeeds at any size,
    there is no boundary — there is an unreachable token. That is
    NO_RIGHT_OBSERVED, never "the right switches on at infinity".

Method: fork-local eth_call. Never a broadcast transaction. Balances are
fabricated with anvil_setStorageAt so sizes ABOVE the holder's real balance can
be probed — which is the whole point, and is why --fork is required for that.

Usage:
    python rights.py --token 0x... --holder 0x... --rpc http://127.0.0.1:8546
    python rights.py --token 0x... --holder 0x... --receiver 0x... --json

Exit codes:
    0  completed
    2  bad arguments
    4  RPC unusable
"""

from __future__ import annotations
import argparse, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import (  # noqa: E402
    Rpc, SEL, preflight, enc_addr, enc_uint, revert_data, decode_refusal,
    is_mechanical, BALANCE_SLOT, KNOWN_HOLDERS, NO_PASS, DEFAULT_RPC,
)

# Rights a holder is supposed to have. Each is a real call, simulated from the
# holder's own address — not a capability read off an interface.
RIGHTS = {
    "transfer": {
        "selector": SEL["transfer"],
        "args": lambda to, amt: enc_addr(to) + enc_uint(amt),
        "means": "move your position to another eligible party",
    },
    "approve": {
        "selector": "0x095ea7b3",  # approve(address,uint256)
        "args": lambda to, amt: enc_addr(to) + enc_uint(amt),
        "means": "authorise a venue or agent to move your position",
    },
    "redeem": {
        "selector": "0xdb006a75",  # redeem(uint256)
        "args": lambda to, amt: enc_uint(amt),
        "means": "exit to the issuer",
    },
    "burn": {
        "selector": "0x42966c68",  # burn(uint256)
        "args": lambda to, amt: enc_uint(amt),
        "means": "destroy your own units",
    },
}


def attempt(rpc: Rpc, token: str, holder: str, to: str, right: str,
            amount: int) -> dict:
    spec = RIGHTS[right]
    data = spec["selector"] + spec["args"](to, amount)
    r = rpc.eth_call(token, data, holder)
    if "result" in r:
        res = r["result"]
        if res in ("0x", "", None):
            return {"outcome": "ALLOWED"}
        try:
            return {"outcome": "ALLOWED" if int(res, 16) == 1 else "RETURNED_FALSE"}
        except ValueError:
            return {"outcome": "ALLOWED"}
    msg = ((r.get("error") or {}).get("message", "")).lower()
    if "unreachable" in msg:
        return {"outcome": "UNREACHABLE"}
    rd = revert_data(r)
    sel, human = decode_refusal(rd)
    return {"outcome": "REFUSED", "selector": sel, "refusal": human,
            "mechanical": is_mechanical(sel)}


def allowed(res: dict) -> bool:
    return res["outcome"] == "ALLOWED"


def compliance_refusal(res: dict) -> bool:
    """A refusal that is about the gate, not about an empty wallet. Only these may
    produce a published threshold."""
    return res["outcome"] in ("REFUSED", "RETURNED_FALSE") and not res.get("mechanical")


def fund(rpc: Rpc, token: str, holder: str, amount: int) -> bool:
    """Fabricate balance on a fork so sizes above the real holding can be probed.
    Fails harmlessly on a real node, which is why the caller must pass --fork."""
    slot = BALANCE_SLOT.get(holder) or BALANCE_SLOT.get(
        next((k for k in BALANCE_SLOT if k.lower() == holder.lower()), ""), None)
    if not slot:
        return False
    return rpc.set_storage(token, slot, amount)


def find_threshold(rpc: Rpc, token: str, holder: str, to: str, right: str,
                   lo_ok: int, hi_bad: int, fabricate: bool) -> dict:
    """Binary-search the boundary between an allowed size and a refused one.

    Only called once both endpoints have been observed, so the boundary is known
    to exist. Monotonicity is re-checked afterwards rather than trusted.
    """
    lo, hi = lo_ok, hi_bad
    while hi - lo > 1:
        mid = lo + (hi - lo) // 2
        if fabricate:
            fund(rpc, token, holder, max(mid * 2, mid + 1))
        res = attempt(rpc, token, holder, to, right, mid)
        if allowed(res):
            lo = mid
        elif compliance_refusal(res):
            hi = mid
        else:
            # A mechanical failure mid-search would corrupt the boundary. Stop and
            # say so rather than fold it into a compliance threshold.
            return {"state": "MECHANICAL_INTERFERENCE", "at": mid,
                    "detail": res.get("refusal", "")}
    return {"state": "FOUND", "max_allowed": lo, "min_refused": hi}


def is_reachable(rpc: Rpc, token: str, holder: str) -> bool:
    """The control for FUNCTION_ABSENT. An empty revert only means 'no such
    function' if the contract answers something. Otherwise it means we cannot
    reach it, and blaming the token would be a fabricated finding."""
    r = rpc.eth_call(token, SEL["balanceOf"] + enc_addr(holder))
    return "result" in r and r["result"] not in ("0x", "", None)


def probe_right(rpc: Rpc, token: str, holder: str, to: str, right: str,
                ladder: list[int], fabricate: bool, reachable: bool = True) -> dict:
    out: dict = {"right": right, "means": RIGHTS[right]["means"],
                 "contract_reachable": reachable, "samples": []}

    last_ok: int | None = None
    first_bad: int | None = None
    saw_unreachable = False

    for amt in ladder:
        if fabricate:
            fund(rpc, token, holder, max(amt * 2, amt + 1))
        res = attempt(rpc, token, holder, to, right, amt)
        out["samples"].append({"amount": amt, **res})

        if res["outcome"] == "UNREACHABLE":
            saw_unreachable = True
            continue
        if allowed(res):
            last_ok = amt
        elif compliance_refusal(res) and last_ok is not None and first_bad is None:
            first_bad = amt

    # RULE 3 — no success at any size means no boundary, only an unreachable right.
    if last_ok is None:
        first_reason = next((s.get("refusal") for s in out["samples"]
                             if s.get("refusal")), None)

        # "The function is not there" and "the function refused you" are different
        # findings, and the second is far the more serious accusation. A selector a
        # contract does not implement reverts with EMPTY returndata. So if every
        # attempt came back bare AND the contract demonstrably answers other calls,
        # the honest report is that the right does not exist on this token at all.
        bare = [s for s in out["samples"] if s["outcome"] == "REFUSED"]
        all_bare = bool(bare) and all(not s.get("selector") for s in bare)
        if all_bare and reachable:
            out["state"] = "FUNCTION_ABSENT"
            out["detail"] = (
                "Every attempt reverted with empty returndata while the contract "
                "answered other calls, so this token does not implement the "
                "function. The right is not restricted — it does not exist here."
            )
            return out

        out["state"] = "NO_RIGHT_OBSERVED"
        out["detail"] = (
            "Not one size succeeded, so there is no threshold to find. "
            + (f"First refusal: {first_reason}. " if first_reason else "")
            + ("The node did not answer for some sizes. " if saw_unreachable else "")
            + ("The contract did not answer a control call either, so this may be "
               "about our access rather than the token. " if not reachable else "")
            + "This is not 'the right switches on above our ladder'."
        )
        return out

    if first_bad is None:
        out["state"] = "NO_CEILING_FOUND"
        out["detail"] = (
            f"Allowed at every probed size up to {last_ok}. No compliance ceiling "
            "exists below that, which is a bound on our ladder, not proof of none."
        )
        out["max_allowed"] = last_ok
        return out

    b = find_threshold(rpc, token, holder, to, right, last_ok, first_bad, fabricate)
    if b["state"] != "FOUND":
        out["state"] = b["state"]
        out["detail"] = (
            f"A mechanical failure at size {b['at']} interrupted the search "
            f"({b['detail']}). A balance limit is not a right being withheld, so no "
            "threshold is reported."
        )
        return out

    # RULE 2 — verify the flip is monotone before publishing a clean number.
    if fabricate:
        fund(rpc, token, holder, max(b["max_allowed"] * 2, 1))
    recheck_ok = attempt(rpc, token, holder, to, right, b["max_allowed"])
    if fabricate:
        fund(rpc, token, holder, max(b["min_refused"] * 2, 1))
    recheck_bad = attempt(rpc, token, holder, to, right, b["min_refused"])

    if not allowed(recheck_ok) or not compliance_refusal(recheck_bad):
        out["state"] = "NON_MONOTONE"
        out["detail"] = (
            "Re-probing the boundary did not reproduce it, so the answer does not "
            "flip exactly once and a binary search is not valid here. Reporting the "
            "samples instead of a number that would look cleaner than the truth."
        )
        out["recheck"] = {"at_max_allowed": recheck_ok, "at_min_refused": recheck_bad}
        return out

    out["state"] = "THRESHOLD_FOUND"
    out["max_allowed"] = b["max_allowed"]
    out["min_refused"] = b["min_refused"]
    out["refusal_at_boundary"] = recheck_bad.get("refusal")
    out["detail"] = (
        f"Allowed at {b['max_allowed']}, refused at {b['min_refused']}. "
        f"The boundary is a compliance refusal: {recheck_bad.get('refusal')}"
    )
    return out


def build_ladder(max_power: int) -> list[int]:
    """1, 10, 100 … — a log ladder finds the decade, and the binary search finds
    the exact number inside it. A linear sweep would cost thousands of calls."""
    return [10 ** i for i in range(max_power + 1)]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Sentinel Tier 1: exercise each holder right and find the "
                    "position size at which it switches on.")
    p.add_argument("--token", required=True)
    p.add_argument("--holder", required=True)
    p.add_argument("--receiver", help="counterparty for transfer/approve")
    p.add_argument("--rpc", default="http://127.0.0.1:8546")
    p.add_argument("--max-power", type=int, default=12,
                   help="ladder runs 1 .. 10^N (default 12)")
    p.add_argument("--fabricate", action="store_true",
                   help="set balance on a FORK so sizes above the real holding can "
                        "be probed. Without it, every large size fails mechanically "
                        "and no threshold is discoverable.")
    p.add_argument("--rights", help="comma-separated subset of rights")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    for label, v in (("--token", a.token), ("--holder", a.holder)):
        if not (v.startswith("0x") and len(v) == 42):
            sys.stderr.write(f"ERROR: {label} is not a 20-byte address: {v}\n")
            return 2
    if a.receiver and not (a.receiver.startswith("0x") and len(a.receiver) == 42):
        sys.stderr.write("ERROR: --receiver is not a 20-byte address\n")
        return 2
    if a.max_power < 1:
        sys.stderr.write("ERROR: --max-power must be at least 1\n")
        return 2

    chosen = list(RIGHTS)
    if a.rights:
        chosen = [r.strip() for r in a.rights.split(",") if r.strip()]
        bad = [r for r in chosen if r not in RIGHTS]
        if bad:
            sys.stderr.write(f"ERROR: unknown right(s): {', '.join(bad)}. "
                             f"Known: {', '.join(RIGHTS)}\n")
            return 2

    rpc = Rpc(a.rpc)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(f"ERROR: RPC is {pf['state']} ({pf.get('detail','')}).\n"
                         "Refusing to guess.\n")
        return 4

    receiver = a.receiver or next(
        (h for h in KNOWN_HOLDERS if h.lower() != a.holder.lower()), NO_PASS)

    # Fabrication only works against a fork. Detect rather than assume, so a run
    # against a real node cannot silently produce all-mechanical results and read
    # as "this holder has no rights".
    fabricate = a.fabricate
    fab_working = False
    if fabricate:
        fab_working = fund(rpc, a.token, a.holder, 10 ** (a.max_power + 2))
        if not fab_working:
            sys.stderr.write(
                "WARNING: --fabricate had no effect. Either this endpoint is not an "
                "anvil fork, or the holder has no known balance slot. Sizes above the "
                "real balance will fail MECHANICALLY and no threshold above it can be "
                "found. Results are bounded accordingly.\n")
            fabricate = False

    ladder = build_ladder(a.max_power)
    reachable = is_reachable(rpc, a.token, a.holder)
    results = [probe_right(rpc, a.token, a.holder, receiver, r, ladder, fabricate,
                           reachable) for r in chosen]

    out = {
        "token": a.token, "holder": a.holder, "receiver": receiver,
        "chain_id": pf.get("chain_id"), "rpc": a.rpc,
        "ladder": ladder,
        "contract_reachable": reachable,
        "fabricated_balance": fabricate,
        "fabrication_note": (
            "Balances were fabricated on a fork, so sizes above the holder's real "
            "position were probed." if fabricate else
            "Balances were NOT fabricated. Any size above the holder's real balance "
            "fails mechanically, so thresholds above it are undiscoverable here."),
        "rights": results,
    }
    thresholds = [r for r in results if r["state"] == "THRESHOLD_FOUND"]
    out["thresholds_found"] = len(thresholds)
    out["rights_absent"] = [r["right"] for r in results
                            if r["state"] == "FUNCTION_ABSENT"]

    if a.out:
        try:
            with io.open(a.out, "w", encoding="utf-8") as f:
                json.dump(out, f, indent=2)
        except OSError as e:
            sys.stderr.write(f"ERROR: could not write --out: {e}\n")
            return 1

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print()
        print("  SENTINEL — HOLDER RIGHTS BY POSITION SIZE")
        print("  " + "-" * 66)
        print(f"  token      {a.token}")
        print(f"  holder     {a.holder}")
        print(f"  receiver   {receiver}")
        print(f"  ladder     1 .. 10^{a.max_power}")
        print(f"  fabricate  {fabricate}")
        print()
        for r in results:
            print(f"  {r['right']:<10} {r['state']}")
            print(f"             ({r['means']})")
            for line in _wrap(r.get("detail", ""), 58):
                print(f"             {line}")
            print()
        print(f"  {out['fabrication_note']}")
        print()
    return 0


def _wrap(s: str, w: int) -> list[str]:
    words, res, cur = s.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > w:
            res.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        res.append(cur)
    return res


if __name__ == "__main__":
    sys.exit(main())
