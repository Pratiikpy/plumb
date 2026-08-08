#!/usr/bin/env python3
"""
publish.py — write scan results to the RefusalLedger on-chain.

Closes the loop: scan.py observes, this publishes, and the record becomes durable
evidence anyone can query — including, uniquely, evidence of what was REFUSED.

WHY THIS MATTERS
    Chainlink's ACE documentation states it indexes only successful transactions,
    because the event it relies on is "only persisted on-chain when the transaction
    succeeds". A reverted transfer leaves no record anywhere in this category. So the
    first question an auditor asks — show me what you blocked and why — has no answer.
    Publishing refusals is the whole point.

WHAT IT REFUSES TO DO
    - It will not invent a decision. Only verdicts scan.py actually produced.
    - It will not publish a compliance refusal without the selector that caused it;
      the contract rejects that, and so does this.
    - It will not silently map an unknown selector to a known meaning. Unknown stays
      unknown, recorded as the raw bytes.
    - It never signs anything unless you pass --private-key. Default is a dry run.

Usage:
    python publish.py --results results/scan-monad.json --ledger 0x... --dry-run
    python publish.py --results results/scan-monad.json --ledger 0x... \
        --rpc http://127.0.0.1:8546 --private-key 0x...
"""

from __future__ import annotations
import argparse
import io
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Must match RefusalLedger.Outcome exactly. A mismatch here would publish decisions
# that mean something other than what was observed.
OUTCOME = {
    "Unset": 0, "Allowed": 1, "Refused": 2,
    "RefusedMechanical": 3, "NotObservable": 4,
}
ZERO_SEL = "0x00000000"


def load_lexicon() -> dict:
    with io.open(os.path.join(HERE, "lexicon.json"), encoding="utf-8") as f:
        return json.load(f)


def classify(vec: dict, lex: dict) -> tuple[str, str]:
    """Map one probe vector to (outcome_name, selector).

    The mechanical/compliance split is load-bearing: publishing an insufficient-balance
    revert as a compliance refusal would be a false claim that a gate blocked someone.
    """
    if vec.get("outcome") == "ALLOWED":
        return "Allowed", ZERO_SEL
    sel = vec.get("selector") or ZERO_SEL
    entry = lex.get(sel)
    if entry and entry.get("kind") == "mechanical":
        return "RefusedMechanical", sel
    if sel == ZERO_SEL:
        # Refused with no selector. The contract rejects this as unfalsifiable, and it
        # genuinely is: a refusal we cannot attribute to anything.
        return "NotObservable", ZERO_SEL
    return "Refused", sel


def decisions_from(results: dict, lex: dict) -> list[dict]:
    """Extract publishable decisions. One per token: the V2 vector, which is the
    question that matters — was an uncredentialed recipient refused?"""
    out = []
    for r in results.get("results", []):
        verdict = r.get("verdict")
        token = r.get("token")
        if not token:
            continue

        if verdict in ("NO_SUPPLY", "UNREACHABLE", "ERROR"):
            continue     # nothing was evaluated; publishing would imply we tried

        if verdict == "GATE_NOT_OBSERVABLE":
            v1 = r.get("vectors", {}).get("V1_positive_control", {})
            out.append({
                "asset": token, "from": r.get("sender") or ZERO_ADDR,
                "to": r.get("recipient") or ZERO_ADDR, "amount": r.get("amount", 0),
                "outcome": "NotObservable", "selector": ZERO_SEL,
                "symbol": r.get("symbol"), "why": v1.get("refusal", "")[:80],
            })
            continue

        v2 = r.get("vectors", {}).get("V2_to_uncredentialed")
        if not v2:
            continue
        outcome, sel = classify(v2, lex)
        out.append({
            "asset": token, "from": r.get("sender"), "to": NO_PASS,
            "amount": r.get("amount", 0), "outcome": outcome, "selector": sel,
            "symbol": r.get("symbol"), "why": v2.get("refusal", "")[:80],
        })
    return out


ZERO_ADDR = "0x0000000000000000000000000000000000000000"
NO_PASS = "0x00000000000000000000000000000000000000A1"


def cast_send(rpc: str, key: str, ledger: str, d: dict, chain_id: int,
              block_seen: int) -> tuple[bool, str]:
    cmd = [
        "cast", "send", ledger,
        "record(address,address,address,uint256,uint64,uint64,uint8,bytes4)",
        d["asset"], d["from"] or ZERO_ADDR, d["to"] or ZERO_ADDR, str(d["amount"]),
        str(chain_id), str(block_seen), str(OUTCOME[d["outcome"]]), d["selector"],
        "--rpc-url", rpc, "--private-key", key,
    ]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except Exception as e:                                  # noqa: BLE001
        return False, f"{type(e).__name__}: {e}"[:160]
    if p.returncode != 0:
        return False, (p.stderr or p.stdout).strip().splitlines()[-1][:160]
    for line in (p.stdout or "").splitlines():
        if line.startswith("transactionHash"):
            return True, line.split()[-1]
    return True, "sent"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--rpc", default="http://127.0.0.1:8546")
    ap.add_argument("--private-key", default=None)
    ap.add_argument("--chain-id", type=int, default=10143)
    ap.add_argument("--block-seen", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    try:
        with io.open(a.results, encoding="utf-8") as f:
            results = json.load(f)
    except Exception as e:                                  # noqa: BLE001
        print(f"ERROR: cannot read {a.results}: {e}", file=sys.stderr)
        return 2

    lex = load_lexicon()
    ds = decisions_from(results, lex)
    if a.limit:
        ds = ds[:a.limit]

    if not ds:
        print("ERROR: no publishable decisions in this file. Tokens with no supply or "
              "an unreachable endpoint are deliberately skipped — publishing them "
              "would imply an evaluation that never happened.", file=sys.stderr)
        return 3

    counts: dict[str, int] = {}
    for d in ds:
        counts[d["outcome"]] = counts.get(d["outcome"], 0) + 1

    print(f"  {len(ds)} publishable decisions from {a.results}")
    for k, v in sorted(counts.items(), key=lambda x: -x[1]):
        print(f"    {k:<20} {v}")
    print()
    for d in ds[:8]:
        print(f"    {d['symbol']:<12} {d['outcome']:<18} {d['selector']}  {d['why'][:52]}")
    if len(ds) > 8:
        print(f"    … and {len(ds) - 8} more")

    if a.dry_run or not a.private_key:
        print("\n  DRY RUN — nothing signed, nothing sent."
              "\n  Pass --private-key to publish. Default is always a dry run: this tool "
              "\n  never signs unless you explicitly ask it to.")
        return 0

    print(f"\n  publishing to {a.ledger} via {a.rpc} …")
    ok = fail = 0
    for d in ds:
        good, info = cast_send(a.rpc, a.private_key, a.ledger, d,
                               a.chain_id, a.block_seen)
        if good:
            ok += 1
        else:
            fail += 1
            print(f"    FAILED {d['symbol']}: {info}", file=sys.stderr)
    print(f"\n  published {ok}, failed {fail}")
    return 0 if fail == 0 else 4


if __name__ == "__main__":
    sys.exit(main())
