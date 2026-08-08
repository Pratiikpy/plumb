#!/usr/bin/env python3
"""
dig.py — refusal archaeology. Has a compliance control EVER actually been used?

Issuers describe freezes, clawbacks, forced transfers and pauses as capabilities.
Nobody has published how often any of them has ever actually fired. This digs the
public log history for the events those actions emit, and counts them.

    "In the entire history of these 134 tokens, the freeze function was called
     N times."

For most cells N will be zero — and a zero drawn from complete history is
unarguable in a way no simulation is.

------------------------------------------------------------------------------
THE RULE THAT MAKES THIS WORTH ANYTHING (enforced in code):

    A "this never happened" claim requires 100% COVERAGE OF THE SCANNED RANGE.

A zero from complete history is a finding. A zero from 3% of history is noise
wearing a finding's clothes, and publishing it would be the single worst thing
this tool could do. So coverage is computed exactly, from real block counts, and
`claim_supported` is False whenever a single chunk failed or the range was
truncated. `--require-complete` turns that into exit code 7.

Two chains, two very different ceilings, both measured rather than assumed:

  * Base Sepolia serves historical state, so a token's deployment block is found
    by binary search on eth_getCode and the scan is bounded to its actual life.
  * Monad's public RPC serves NO historical state and caps eth_getLogs at 100
    blocks. Deployment blocks are therefore undiscoverable there and the full
    history is ~500,000 requests. The tool scans what it can, reports the real
    coverage fraction, and REFUSES the zero claim. That refusal is the correct
    output, not a failure of the tool.

Method: eth_getLogs only. Read-only. No key, no credentials, no permission.

Usage:
    python dig.py --chain base
    python dig.py --chain base --require-complete
    python dig.py --chain monad --window 50000        # bounded recent window
    python dig.py --chain base --out dig-base.json --json

Exit codes:
    0  the dig completed
    2  bad arguments, or the token universe is unusable
    4  the RPC is unusable
    7  --require-complete was given and coverage was not complete
"""

from __future__ import annotations
import argparse, io, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc, preflight, DEFAULT_RPC  # noqa: E402

UNIVERSE = os.path.join(ROOT, "probe", "results", "tokens.tsv")

# The events a compliance ACTION emits. Every signature here was hashed with
# `cast keccak` from the exact signature in the standard, not copied from a table.
ACTIONS = {
    "0x7fa523c84ab8d7fc5b72f08b9e46dbbf10c39e119a075b3e317002d14bc9f436": {
        "sig": "AddressFrozen(address,bool,address)",
        "means": "an investor's wallet was frozen or unfrozen",
        "source": "ERC-3643 IERC3643"},
    "0xa065e63c631c86f1b9f66a4a2f63f2093bf1c2168d23290259dbd969e0222a45": {
        "sig": "TokensFrozen(address,uint256)",
        "means": "part of an investor's balance was frozen",
        "source": "ERC-3643 IERC3643"},
    "0x9bed35cb62ad0dba04f9d5bfee4b5bc91443e77da8a65c4c84834c51bb08b0d6": {
        "sig": "TokensUnfrozen(address,uint256)",
        "means": "part of an investor's balance was unfrozen",
        "source": "ERC-3643 IERC3643"},
    "0xf0c9129a94f30f1caaceb63e44b9811d0a3edf1d6c23757f346093af5553fed0": {
        "sig": "RecoverySuccess(address,address,address)",
        "means": "tokens were moved from a lost wallet to a new one",
        "source": "ERC-3643 IERC3643"},
    "0x62e78cea01bee320cd4e420270b5ea74000d11b0c9f74754ebdbfc544b05a258": {
        "sig": "Paused(address)",
        "means": "the token was paused - all transfers stopped",
        "source": "OpenZeppelin Pausable / ERC-3643"},
    "0x5db9ee0a495bf2e6ff9c91a7834c1ba4fdd244a5e8aa4e537bd38aeae4b073aa": {
        "sig": "Unpaused(address)",
        "means": "the token was unpaused",
        "source": "OpenZeppelin Pausable / ERC-3643"},
    "0x59d6590e225b81befe259af056324092801080acbb7feab310eb34678871f327": {
        "sig": "IdentityRemoved(address,address)",
        "means": "an investor was removed from the identity registry",
        "source": "ERC-3643 IIdentityRegistry"},
    "0x04ed3b726495c2dca1ff1215d9ca54e1a4030abb5e82b0f6ce55702416cee853": {
        "sig": "CountryUpdated(address,uint16)",
        "means": "an investor's jurisdiction was changed",
        "source": "ERC-3643 IIdentityRegistry"},
}

# Measured, not assumed. See the module docstring.
LOG_SPAN = {"monad": 100, "base": 2000}
DEFAULT_SPAN = 500


def load_universe(chain: str, limit: int | None) -> list[dict]:
    rows = []
    with io.open(UNIVERSE, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 4:
                continue
            rec = dict(zip(header, parts))
            if rec.get("chain") != chain:
                continue
            if not (rec.get("address", "").startswith("0x") and len(rec["address"]) == 42):
                continue
            rows.append(rec)
    return rows[:limit] if limit else rows


def serves_history(rpc: Rpc) -> bool:
    """Does this endpoint answer for an old block at all? Determines whether a
    deployment block can be found, and therefore whether 'full history' is even a
    coherent target here."""
    r = rpc.call("eth_getCode", ["0x0000000000000000000000000000000000000000", "0x1"])
    return "result" in r


def deployment_block(rpc: Rpc, addr: str, head: int) -> int | None:
    """Binary search for the first block at which this address has code.
    ~26 calls. Returns None when the endpoint serves no historical state."""
    def has_code(b: int) -> bool | None:
        z = rpc.call("eth_getCode", [addr, hex(b)])
        if "result" not in z:
            return None
        return z["result"] not in ("0x", "")

    if has_code(1) is None:
        return None
    lo, hi = 0, head
    while lo < hi:
        mid = (lo + hi) // 2
        c = has_code(mid)
        if c is None:
            return None
        if c:
            hi = mid
        else:
            lo = mid + 1
    return lo


def get_logs(rpc: Rpc, frm: int, to: int, topics: list[str]) -> tuple[list | None, str]:
    r = rpc.call("eth_getLogs", [{
        "fromBlock": hex(frm), "toBlock": hex(to), "topics": [topics],
    }])
    if "result" in r:
        return (r["result"], "")
    return (None, ((r.get("error") or {}).get("message", ""))[:120])


def dig(rpc_url: str, chain: str, frm: int, to: int, span: int,
        workers: int) -> dict:
    """Scan [frm, to] for every action topic at once.

    Filtering by topic rather than by address means ONE pass covers every token on
    the chain — including ones not in our universe, whose hits are still evidence
    about the ecosystem and are recorded rather than dropped.
    """
    chunks = []
    b = frm
    while b <= to:
        e = min(b + span - 1, to)
        chunks.append((b, e))
        b = e + 1

    topics = list(ACTIONS.keys())
    hits: list[dict] = []
    failed: list[dict] = []
    scanned_blocks = 0

    def one(rng):
        lo, hi = rng
        r = Rpc(rpc_url)
        logs, err = get_logs(r, lo, hi, topics)
        return (lo, hi, logs, err)

    def absorb(lo, hi, logs):
        nonlocal scanned_blocks
        scanned_blocks += (hi - lo + 1)
        for lg in logs:
            t0 = (lg.get("topics") or [None])[0]
            hits.append({
                "topic": t0,
                "event": ACTIONS.get(t0, {}).get("sig", "unknown"),
                "address": (lg.get("address") or "").lower(),
                "block": int(lg.get("blockNumber", "0x0"), 16),
                "tx": lg.get("transactionHash"),
            })

    with ThreadPoolExecutor(max_workers=workers) as ex:
        for fut in as_completed([ex.submit(one, c) for c in chunks]):
            lo, hi, logs, err = fut.result()
            if logs is None:
                failed.append({"from": lo, "to": hi, "error": err})
                continue
            absorb(lo, hi, logs)

    # A transient rate-limit must not cost coverage, because lost coverage is what
    # disqualifies the zero claim — and a claim lost to throttling rather than to
    # missing data would be a false negative about our own evidence. Retry the
    # stragglers slowly and serially before conceding the range is incomplete.
    # Anything still failing after this is a real gap and is reported as one.
    for attempt in range(3):
        if not failed:
            break
        retry, failed = failed, []
        for f in retry:
            logs, err = get_logs(Rpc(rpc_url), f["from"], f["to"], topics)
            if logs is None:
                failed.append({"from": f["from"], "to": f["to"], "error": err})
            else:
                absorb(f["from"], f["to"], logs)
        if failed:
            time.sleep(2.0 * (attempt + 1))

    total = to - frm + 1
    return {
        "range": {"from": frm, "to": to, "blocks": total},
        "chunks": len(chunks),
        "chunks_failed": len(failed),
        "retried": True,
        "failures": failed[:20],
        "blocks_scanned": scanned_blocks,
        "coverage": (scanned_blocks / total) if total > 0 else 0.0,
        "hits": hits,
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Refusal archaeology: has a compliance control ever actually "
                    "been used? A zero is only publishable at complete coverage.")
    p.add_argument("--chain", default="base")
    p.add_argument("--rpc")
    p.add_argument("--from-block", type=int,
                   help="explicit start block. With --to-block, scans exactly that "
                        "range so a long dig can be run in resumable segments.")
    p.add_argument("--to-block", type=int, help="explicit end block")
    p.add_argument("--window", type=int,
                   help="scan only the most recent N blocks instead of full history")
    p.add_argument("--limit", type=int, help="limit the token universe (for testing)")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--require-complete", action="store_true",
                   help="exit 7 unless coverage is complete, so a partial zero can "
                        "never be mistaken for a historical finding")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.window is not None and a.window < 1:
        sys.stderr.write("ERROR: --window must be at least 1\n")
        return 2

    rpc_url = a.rpc or DEFAULT_RPC.get(a.chain)
    if not rpc_url:
        sys.stderr.write(f"ERROR: no RPC known for '{a.chain}'. Pass --rpc.\n")
        return 2

    rpc = Rpc(rpc_url)
    pf = preflight(rpc)
    if pf["state"] != "HEALTHY":
        sys.stderr.write(f"ERROR: RPC is {pf['state']} ({pf.get('detail','')}).\n"
                         "Refusing to guess.\n")
        return 4

    try:
        universe = load_universe(a.chain, a.limit)
    except OSError as e:
        sys.stderr.write(f"ERROR: could not read the token universe: {e}\n")
        return 2

    hb = rpc.call("eth_blockNumber", [])
    if "result" not in hb:
        sys.stderr.write("ERROR: could not read the head block.\n")
        return 4
    head = int(hb["result"], 16)

    archive = serves_history(rpc)
    span = LOG_SPAN.get(a.chain, DEFAULT_SPAN)

    # ---- decide the range, and be explicit about why it is what it is
    deployments: dict[str, int | None] = {}
    if a.from_block is not None:
        frm, head = a.from_block, a.to_block
        basis = (f"an explicit segment {frm}..{head}, supplied by the caller. A "
                 "segment is not full history, so the zero claim is refused here "
                 "even at perfect coverage — combine segments deliberately.")
        complete_possible = False
    elif a.window:
        frm = max(0, head - a.window + 1)
        basis = f"the most recent {a.window} blocks, as requested"
        complete_possible = False
    elif archive and universe:
        with ThreadPoolExecutor(max_workers=min(8, a.workers)) as ex:
            futs = {ex.submit(deployment_block, Rpc(rpc_url), r["address"], head):
                    r["address"] for r in universe}
            for fut in as_completed(futs):
                deployments[futs[fut]] = fut.result()
        found = [b for b in deployments.values() if b is not None]
        if found:
            frm = min(found)
            basis = (f"the earliest deployment among {len(found)} tokens "
                     f"(block {frm}) to head — the full life of every token in scope")
            complete_possible = True
        else:
            frm = max(0, head - 100_000)
            basis = "no deployment block could be determined; fell back to 100k blocks"
            complete_possible = False
    else:
        frm = max(0, head - 100_000)
        basis = (f"{a.chain} serves no historical state, so deployment blocks are "
                 "undiscoverable and full history cannot be bounded; scanned the "
                 "most recent 100k blocks only")
        complete_possible = False

    est = ((head - frm) // span) + 1
    sys.stderr.write(f"  scanning blocks {frm:,}..{head:,} in {est:,} chunks "
                     f"of {span}\n")

    res = dig(rpc_url, a.chain, frm, head, span, a.workers)

    # ---- attribute hits, and never drop the ones we cannot attribute
    known = {r["address"].lower(): r for r in universe}
    per_event: dict[str, int] = {}
    per_token: dict[str, int] = {}
    # Tallied over EVERY hit, not the truncated sample kept for the artifact — the
    # elsewhere-on-chain count is the built-in positive control for this whole scan,
    # so it has to be exact rather than a lower bound from the first 500 rows.
    per_other: dict[str, int] = {}
    unattributed = 0
    for h in res["hits"]:
        per_event[h["event"]] = per_event.get(h["event"], 0) + 1
        if h["address"] in known:
            per_token[h["address"]] = per_token.get(h["address"], 0) + 1
        else:
            per_other[h["address"]] = per_other.get(h["address"], 0) + 1
            unattributed += 1

    coverage = res["coverage"]
    # THE RULE. A zero only means something at complete coverage.
    claim_supported = bool(
        complete_possible and res["chunks_failed"] == 0 and coverage >= 0.999999)

    out = {
        "chain": a.chain, "chain_id": pf.get("chain_id"), "rpc": rpc_url,
        "head": head,
        "serves_historical_state": archive,
        "log_span_limit": span,
        "range_basis": basis,
        "range": res["range"],
        "chunks": res["chunks"], "chunks_failed": res["chunks_failed"],
        "failures": res["failures"],
        "coverage": coverage,
        "coverage_pct": round(100.0 * coverage, 4),
        "claim_supported": claim_supported,
        "tokens_in_universe": len(universe),
        "events_hunted": {k: v["sig"] for k, v in ACTIONS.items()},
        "total_actions_found": len(res["hits"]),
        "by_event": per_event,
        "by_token": per_token,
        "tokens_in_universe_that_ever_acted": len(per_token),
        "unattributed_hits": unattributed,
        "other_contracts_that_acted": len(per_other),
        "by_other_contract": dict(sorted(per_other.items(), key=lambda kv: -kv[1])),
        "positive_control": {
            "passed": unattributed > 0,
            "basis": (f"{unattributed} of these events were found on "
                      f"{len(per_other)} OTHER contracts in the same range"),
            "why": ("A zero across our universe only means something if the scan can "
                    "find these events at all. Hits elsewhere on the same chain, in "
                    "the same blocks, with the same topics, prove it can."),
        },
        "hits": res["hits"][:500],
    }

    universe_actions = sum(per_token.values())
    if claim_supported and universe_actions == 0 and unattributed > 0:
        out["finding"] = (
            f"Across the COMPLETE history of {len(universe)} {a.chain} tokens "
            f"({res['range']['blocks']:,} blocks, {res['chunks']:,} chunks, none "
            f"failed), not one of them EVER emitted any of the {len(ACTIONS)} "
            f"compliance actions hunted. In the same range the scan found "
            f"{unattributed:,} of those events on {len(per_other)} other contracts, "
            "so the scan demonstrably detects them. The zero is a measurement, not "
            "a blind spot."
        )
    elif claim_supported and out["total_actions_found"] == 0:
        out["finding"] = (
            f"Across the complete history of {len(universe)} tokens on {a.chain} "
            f"({res['range']['blocks']:,} blocks), not one of the "
            f"{len(ACTIONS)} compliance actions hunted was ever emitted. "
            "Coverage is complete, so this zero is a finding."
        )
    elif claim_supported:
        out["finding"] = (
            f"Across complete history, {out['total_actions_found']} compliance "
            f"action(s) were emitted. Coverage is complete."
        )
    else:
        out["finding"] = (
            f"{out['total_actions_found']} compliance action(s) found across "
            f"{out['coverage_pct']}% of the scanned range"
            + (f", and {res['chunks_failed']} chunk(s) failed" if res["chunks_failed"] else "")
            + ". THIS DOES NOT SUPPORT A 'NEVER HAPPENED' CLAIM. A zero here is an "
              "absence of scanning, not an absence of events."
        )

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
        print(f"  REFUSAL ARCHAEOLOGY — {a.chain} (chain {pf.get('chain_id')})")
        print("  " + "-" * 68)
        print(f"  head block            {head:,}")
        print(f"  historical state      {'served' if archive else 'NOT SERVED'}")
        print(f"  eth_getLogs cap       {span} blocks")
        print(f"  range                 {res['range']['from']:,}..{res['range']['to']:,} "
              f"({res['range']['blocks']:,} blocks)")
        print(f"  basis                 {basis}")
        print(f"  chunks                {res['chunks']:,}  ({res['chunks_failed']} failed)")
        print(f"  COVERAGE              {out['coverage_pct']}%")
        print()
        print(f"  compliance actions found: {out['total_actions_found']}")
        for topic, meta in ACTIONS.items():
            n = per_event.get(meta["sig"], 0)
            print(f"    {n:>6}  {meta['sig']}")
        if unattributed:
            print(f"  {unattributed} hit(s) were on addresses outside our universe "
                  "and are kept, not dropped")
        print()
        print(f"  claim supported: {claim_supported}")
        for line in _wrap(out["finding"], 66):
            print(f"    {line}")
        print()

    if a.require_complete and not claim_supported:
        sys.stderr.write(
            "ERROR: --require-complete was given and coverage is not complete "
            f"({out['coverage_pct']}%). A partial zero is not a historical finding.\n")
        return 7
    return 0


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


if __name__ == "__main__":
    sys.exit(main())
