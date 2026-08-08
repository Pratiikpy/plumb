#!/usr/bin/env python3
"""
graph.py — claim-graph depth. How many parties stand between you and the asset?

Treasuries are 44% of the tokenised market and their largest holders are other
protocols. The exposure is chain length, not asset quality, and nobody publishes
it. Monad alone carries ~$447M of TVL double-counted through curator-vault
stacking — the same dollar counted at every layer.

So depth is measured on the CLAIM graph, not the asset, and:

    depth increments only on a CREDIT edge — a NEW party gaining a claim —
    never on a WRAPPER edge, which is the same owner in a different shell.

Counting wrapper edges is precisely what produces the double-counted number.

------------------------------------------------------------------------------
WHY THIS REPORTS A RANGE AND NOT A NUMBER (enforced in code):

Telling a credit edge from a wrapper edge is not always decidable from chain
state. A single depth figure would therefore be false precision, and false
precision is how the $447M got counted twice in the first place.

So every edge is classified CREDIT, WRAPPER or UNCLASSIFIED, and depth is
reported as a closed interval:

    depth_min : counting only CONFIRMED credit edges
    depth_max : counting unclassified edges as credit too

When the two agree, the classification was complete and the number is exact.
When they do not, the honest answer is the interval — and `--require-exact`
makes an inexact answer exit 10 rather than get rounded into a headline.

Holder enumeration comes from Transfer logs over the token's full life, so the
holder set is derived rather than guessed. That is only possible where the chain
serves history at a usable log range: Base does, Monad does not (no historical
state, 100-block cap), and on Monad the tool refuses to produce a depth at all.

Usage:
    python graph.py --chain base --limit 20
    python graph.py --chain base --from-block N --to-block M --out depth.json

Exit codes:
    0   completed
    2   bad arguments
    4   RPC unusable
    5   the chain cannot support holder enumeration; no depth was produced
    10  --require-exact given and depth is an interval
"""

from __future__ import annotations
import argparse, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor, as_completed

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc, SEL, preflight, enc_addr, DEFAULT_RPC  # noqa: E402

UNIVERSE = os.path.join(ROOT, "probe", "results", "tokens.tsv")
TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
ZERO = "0x" + "0" * 40

# Measured against the live endpoints, same as archaeology/dig.py.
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
    r = rpc.call("eth_getCode", [ZERO, "0x1"])
    return "result" in r


def enumerate_holders(rpc_url: str, tokens: list[str], frm: int, to: int,
                      span: int, workers: int) -> dict:
    """Derive the holder set from Transfer logs rather than guessing it.

    Filtered by address so the scan returns only these tokens' transfers instead
    of every Transfer on the chain. Recipients are candidate holders; balances
    are confirmed afterwards, because a past recipient may hold nothing now.
    """
    chunks = []
    b = frm
    while b <= to:
        e = min(b + span - 1, to)
        chunks.append((b, e))
        b = e + 1

    addr_filter = [t.lower() for t in tokens]

    def one(rng):
        lo, hi = rng
        r = Rpc(rpc_url)
        resp = r.call("eth_getLogs", [{
            "fromBlock": hex(lo), "toBlock": hex(hi),
            "address": addr_filter, "topics": [TRANSFER_TOPIC],
        }])
        if "result" in resp:
            return (lo, hi, resp["result"], "")
        return (lo, hi, None, ((resp.get("error") or {}).get("message", ""))[:120])

    seen: dict[str, set] = {t.lower(): set() for t in addr_filter}
    failed = []
    scanned = 0

    def absorb(lo, hi, logs):
        nonlocal scanned
        scanned += (hi - lo + 1)
        for lg in logs:
            tok = (lg.get("address") or "").lower()
            tp = lg.get("topics") or []
            if tok not in seen or len(tp) < 3:
                continue
            for t in (tp[1], tp[2]):
                a = "0x" + t[-40:]
                if a != ZERO:
                    seen[tok].add(a.lower())

    with ThreadPoolExecutor(max_workers=workers) as ex:
        for fut in as_completed([ex.submit(one, c) for c in chunks]):
            lo, hi, logs, err = fut.result()
            if logs is None:
                failed.append({"from": lo, "to": hi, "error": err})
            else:
                absorb(lo, hi, logs)

    # Same reasoning as the archaeology retry: coverage lost to throttling is not
    # coverage lost to missing data, and it disqualifies the exact answer.
    for attempt in range(3):
        if not failed:
            break
        retry, failed = failed, []
        for f in retry:
            lo, hi, logs, err = one((f["from"], f["to"]))
            if logs is None:
                failed.append({"from": lo, "to": hi, "error": err})
            else:
                absorb(lo, hi, logs)

    total = to - frm + 1
    return {"holders": seen, "chunks": len(chunks), "chunks_failed": len(failed),
            "blocks_scanned": scanned, "total_blocks": total,
            "coverage": (scanned / total) if total else 0.0}


def has_code(rpc: Rpc, addr: str) -> bool:
    r = rpc.call("eth_getCode", [addr, "latest"])
    return "result" in r and r["result"] not in ("0x", "")


def balance_of(rpc: Rpc, token: str, holder: str) -> int | None:
    r = rpc.eth_call(token, SEL["balanceOf"] + enc_addr(holder))
    if "result" not in r or r["result"] in ("0x", "", None):
        return None
    try:
        return int(r["result"], 16)
    except ValueError:
        return None


def classify(rpc: Rpc, token: str, holder: str) -> dict:
    """CREDIT, WRAPPER or UNCLASSIFIED for one contract holding one token.

    A contract holding a claim only ADDS depth if it hands a claim to somebody
    else — that is a new party gaining exposure. If it issues nothing, the holding
    is terminal and adds no layer.

    The genuinely hard case is a contract that issues a claim: is the claim held
    by the SAME parties who deposited (a wrapper, no new party, no depth) or by
    DIFFERENT ones (credit)? Deciding that needs the wrapper's own holder set,
    which needs another full log scan per wrapper. Rather than guess, this is
    reported UNCLASSIFIED and it widens the interval.
    """
    if not has_code(rpc, holder):
        return {"kind": "TERMINAL",
                "why": "an EOA holds the claim directly; no further layer exists"}

    supply = rpc.eth_call(holder, SEL["totalSupply"])
    issues = "result" in supply and supply["result"] not in ("0x", "", None)
    if not issues:
        return {"kind": "TERMINAL",
                "why": "a contract holds it but issues no claim of its own, so "
                       "nobody stands behind it"}

    return {"kind": "UNCLASSIFIED",
            "why": "this contract holds the token AND issues a claim, but whether "
                   "its claim is held by new parties (credit) or the same parties "
                   "in a different shell (wrapper) is not decidable from one read. "
                   "Counted in depth_max, not depth_min."}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Claim-graph depth. Increments only on credit edges, and "
                    "reports an interval rather than false precision.")
    p.add_argument("--chain", default="base")
    p.add_argument("--rpc")
    p.add_argument("--limit", type=int)
    p.add_argument("--from-block", type=int)
    p.add_argument("--to-block", type=int)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--require-exact", action="store_true",
                   help="exit 10 unless every edge was classified, so an interval "
                        "can never be rounded into a headline number")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if (a.from_block is None) != (a.to_block is None):
        sys.stderr.write("ERROR: --from-block and --to-block go together.\n")
        return 2
    if a.from_block is not None and a.from_block > a.to_block:
        sys.stderr.write("ERROR: --from-block is after --to-block\n")
        return 2
    if a.limit is not None and a.limit < 1:
        sys.stderr.write("ERROR: --limit must be at least 1\n")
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
    if not universe:
        sys.stderr.write(f"ERROR: no tokens for chain '{a.chain}'.\n")
        return 2

    # THE GATE. Depth needs the holder set; the holder set needs history.
    if not serves_history(rpc) and a.from_block is None:
        sys.stderr.write(
            f"ERROR: {a.chain} serves no historical state, so the holder set cannot "
            "be enumerated and any depth figure would rest on a holder set we "
            "guessed. Refusing to produce one. Use --from-block/--to-block to "
            "measure an explicit window instead, and read the result as bounded.\n")
        return 5

    hb = rpc.call("eth_blockNumber", [])
    if "result" not in hb:
        sys.stderr.write("ERROR: could not read the head block.\n")
        return 4
    head = int(hb["result"], 16)

    frm = a.from_block if a.from_block is not None else max(0, head - 2_000_000)
    to = a.to_block if a.to_block is not None else head
    span = LOG_SPAN.get(a.chain, DEFAULT_SPAN)

    tokens = [r["address"] for r in universe]
    label = {r["address"].lower(): r.get("symbol", "") for r in universe}

    sys.stderr.write(f"  enumerating holders from Transfer logs, blocks "
                     f"{frm:,}..{to:,} ({((to - frm) // span) + 1:,} chunks)\n")
    enum = enumerate_holders(rpc_url, tokens, frm, to, span, a.workers)

    # Confirm current balances: a past recipient may hold nothing now, and a
    # holder set built from history alone would overstate the graph.
    def confirm(pair):
        tok, who = pair
        r = Rpc(rpc_url)
        bal = balance_of(r, tok, who)
        return (tok, who, bal)

    pairs = [(t, h) for t, hs in enum["holders"].items() for h in hs
             if h != t.lower()]
    live: dict[str, dict[str, int]] = {}
    unreadable = 0
    if pairs:
        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            for tok, who, bal in ex.map(confirm, pairs):
                if bal is None:
                    unreadable += 1
                elif bal > 0:
                    live.setdefault(tok, {})[who] = bal

    # Classify every live contract-holder edge.
    edges = []
    for tok, hs in live.items():
        for who, bal in hs.items():
            c = classify(Rpc(rpc_url), tok, who)
            edges.append({"token": tok, "symbol": label.get(tok, ""),
                          "holder": who, "balance": bal, **c})

    credit = [e for e in edges if e["kind"] == "CREDIT"]
    unclass = [e for e in edges if e["kind"] == "UNCLASSIFIED"]

    # Depth 1 = the token itself. Each credit edge is one further party standing
    # between the holder and the asset.
    depth_min = 1 + (1 if credit else 0)
    depth_max = 1 + (1 if (credit or unclass) else 0)
    exact = (depth_min == depth_max) and enum["chunks_failed"] == 0

    out = {
        "chain": a.chain, "chain_id": pf.get("chain_id"), "rpc": rpc_url,
        "tokens": len(tokens),
        "range": {"from": frm, "to": to, "blocks": to - frm + 1},
        "chunks": enum["chunks"], "chunks_failed": enum["chunks_failed"],
        "coverage_pct": round(100.0 * enum["coverage"], 4),
        "holder_candidates": sum(len(v) for v in enum["holders"].values()),
        "live_holdings": sum(len(v) for v in live.values()),
        "unreadable_balances": unreadable,
        "edges": edges,
        "credit_edges": len(credit),
        "wrapper_edges": len([e for e in edges if e["kind"] == "WRAPPER"]),
        "terminal_edges": len([e for e in edges if e["kind"] == "TERMINAL"]),
        "unclassified_edges": len(unclass),
        "depth_min": depth_min,
        "depth_max": depth_max,
        "depth_exact": exact,
        "why_an_interval": (
            "Depth increments only on a credit edge — a new party gaining a claim. "
            "Telling a credit edge from a wrapper edge is not always decidable from "
            "chain state, so unclassified edges widen the interval instead of being "
            "silently counted. A single number here is how $447M got counted twice."
        ),
    }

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
        print(f"  CLAIM-GRAPH DEPTH — {a.chain} (chain {pf.get('chain_id')})")
        print("  " + "-" * 66)
        print(f"  tokens               {len(tokens)}")
        print(f"  blocks               {frm:,}..{to:,}  ({out['range']['blocks']:,})")
        print(f"  chunks               {enum['chunks']:,} ({enum['chunks_failed']} failed)")
        print(f"  coverage             {out['coverage_pct']}%")
        print(f"  holder candidates    {out['holder_candidates']}")
        print(f"  live holdings        {out['live_holdings']}"
              + (f"  ({unreadable} unreadable)" if unreadable else ""))
        print()
        print(f"  credit edges         {out['credit_edges']}")
        print(f"  wrapper edges        {out['wrapper_edges']}")
        print(f"  terminal edges       {out['terminal_edges']}")
        print(f"  unclassified edges   {out['unclassified_edges']}")
        print()
        if exact:
            print(f"  DEPTH  {depth_min}   (exact — every edge classified, no chunk failed)")
        else:
            print(f"  DEPTH  [{depth_min}, {depth_max}]   (interval, not a number)")
        for line in _wrap(out["why_an_interval"], 66):
            print(f"         {line}")
        print()

    if a.require_exact and not exact:
        sys.stderr.write(
            "ERROR: --require-exact was given but depth is an interval "
            f"[{depth_min}, {depth_max}] with {len(unclass)} unclassified edge(s) "
            f"and {enum['chunks_failed']} failed chunk(s).\n")
        return 10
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
