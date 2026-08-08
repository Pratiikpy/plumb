#!/usr/bin/env python3
"""
cycles.py — circularity: is the backstop denominated in the thing it backstops?

Treasuries are 44% of the tokenised market and their largest holders are **other
protocols** using them as collateral. The exposure is not asset quality, it is
chain length and reflexivity — and nobody publishes it.

The sharpest form of that risk is a cycle. If contract A holds token B and
contract B holds token A, then whatever backstops A is denominated in something
that fails at the same moment A does. Maple's insurance fund is the canonical
shape: a reserve that cannot pay out precisely when it is needed.

------------------------------------------------------------------------------
WHY THIS SURVIVES THE COVERAGE PROBLEM (and the depth index does not):

    A cycle is PRESENT or ABSENT. It is not a percentage.

Finding one cycle proves circularity exists, no matter how much of the graph went
unexamined. That asymmetry is the whole reason this ships before any ranking:

    * "A cycle exists here"  -- provable from a partial graph. Publishable.
    * "No cycle exists here" -- requires the COMPLETE graph. NOT publishable
                                from our node set, and the tool refuses it.

So a positive finding is stated plainly and a negative one is reported as
`NO_CYCLE_IN_SCANNED_GRAPH`, never as "this is not circular". The distinction is
enforced in code, and `--require-complete-graph` makes the weaker claim exit 9.

Method: balanceOf reads only. Read-only, fork-safe, no key, no permission.

Usage:
    python cycles.py --chain monad
    python cycles.py --chain monad --rpc http://127.0.0.1:8546 --json
    python cycles.py --chain base --limit 40 --out cycles-base.json

Exit codes:
    0  completed, no cycle found in the scanned graph
    2  bad arguments, or the token universe is unusable
    4  RPC unusable
    9  at least one cycle was found (so CI can fail on it)
"""

from __future__ import annotations
import argparse, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc, SEL, preflight, enc_addr, DEFAULT_RPC  # noqa: E402

UNIVERSE = os.path.join(ROOT, "probe", "results", "tokens.tsv")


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


def is_contract(rpc: Rpc, addr: str) -> bool:
    r = rpc.call("eth_getCode", [addr, "latest"])
    return "result" in r and r["result"] not in ("0x", "")


def balance_of(rpc: Rpc, token: str, holder: str) -> int | None:
    """None means we could not read it. Zero means we read it and it was zero.
    Collapsing those would turn an unread pair into a confidently absent edge."""
    r = rpc.eth_call(token, SEL["balanceOf"] + enc_addr(holder))
    if "result" not in r or r["result"] in ("0x", "", None):
        return None
    try:
        return int(r["result"], 16)
    except ValueError:
        return None


def build_graph(rpc_url: str, nodes: list[str], workers: int) -> dict:
    """Edge A -> B means: contract A holds a non-zero balance of token B.

    Every ordered pair is probed. A pair we could not read is recorded as
    unreadable rather than as a missing edge, because "no edge" is what a
    negative finding would rest on.
    """
    pairs = [(a, b) for a in nodes for b in nodes if a != b]

    def probe(pair):
        holder, token = pair
        bal = balance_of(Rpc(rpc_url), token, holder)
        return (holder, token, bal)

    edges: dict[str, dict[str, int]] = {}
    unreadable = 0
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for holder, token, bal in ex.map(probe, pairs):
            if bal is None:
                unreadable += 1
            elif bal > 0:
                edges.setdefault(holder, {})[token] = bal

    return {"edges": edges, "pairs_probed": len(pairs), "unreadable_pairs": unreadable}


def find_cycles(edges: dict[str, dict[str, int]], max_len: int = 6) -> list[list[str]]:
    """Every simple cycle up to max_len, deduplicated by rotation.

    Iterative DFS: a graph built from an unbounded token universe should not be
    able to blow the Python stack and take the whole run with it.
    """
    seen: set[tuple] = set()
    out: list[list[str]] = []

    def canonical(cyc: list[str]) -> tuple:
        i = cyc.index(min(cyc))
        return tuple(cyc[i:] + cyc[:i])

    for start in edges:
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            for nxt in edges.get(node, {}):
                if nxt == start and len(path) >= 2:
                    c = canonical(path)
                    if c not in seen:
                        seen.add(c)
                        out.append(list(c))
                elif nxt not in path and len(path) < max_len:
                    stack.append((nxt, path + [nxt]))
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Circularity: is a backstop denominated in the thing it "
                    "backstops? A cycle is present or absent, never a percentage.")
    p.add_argument("--chain", default="monad")
    p.add_argument("--rpc")
    p.add_argument("--limit", type=int)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--max-cycle", type=int, default=6)
    p.add_argument("--require-complete-graph", action="store_true",
                   help="exit 9 unless every pair was readable, so a 'no cycle' "
                        "result can never be mistaken for 'not circular'")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.limit is not None and a.limit < 2:
        sys.stderr.write("ERROR: --limit must be at least 2; a cycle needs two nodes.\n")
        return 2
    if a.max_cycle < 2:
        sys.stderr.write("ERROR: --max-cycle must be at least 2\n")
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
    if len(universe) < 2:
        sys.stderr.write(f"ERROR: fewer than two tokens for chain '{a.chain}'. A cycle "
                         "needs at least two nodes, so this could not find one even if "
                         "it existed.\n")
        return 2

    nodes = [r["address"] for r in universe]
    label = {r["address"].lower(): r.get("symbol", "") for r in universe}

    g = build_graph(rpc_url, nodes, a.workers)
    cycles = find_cycles(g["edges"], a.max_cycle)

    complete = g["unreadable_pairs"] == 0
    n_edges = sum(len(v) for v in g["edges"].values())

    out = {
        "chain": a.chain, "chain_id": pf.get("chain_id"), "rpc": rpc_url,
        "nodes": len(nodes),
        "pairs_probed": g["pairs_probed"],
        "unreadable_pairs": g["unreadable_pairs"],
        "graph_complete": complete,
        "edges": n_edges,
        "cycles_found": len(cycles),
        "cycles": [
            {"length": len(c),
             "path": [{"address": x, "symbol": label.get(x.lower(), "")} for x in c],
             "amounts": [g["edges"][c[i]][c[(i + 1) % len(c)]] for i in range(len(c))]}
            for c in cycles
        ],
        "scope_note": (
            "The graph contains only tokens in our universe. A contract outside it "
            "cannot appear, so a cycle running through one would be invisible here."
        ),
    }

    # The asymmetry, enforced. A positive finding survives a partial graph; a
    # negative one does not.
    if cycles:
        out["verdict"] = "CIRCULARITY_PRESENT"
        out["claim_supported"] = True
        out["verdict_plain"] = (
            f"{len(cycles)} cycle(s) found. A cycle is proof regardless of how much "
            "of the graph went unexamined, so this finding stands on a partial scan."
        )
    elif complete:
        out["verdict"] = "NO_CYCLE_IN_COMPLETE_GRAPH"
        out["claim_supported"] = True
        out["verdict_plain"] = (
            f"Every one of the {g['pairs_probed']} ordered pairs among these "
            f"{len(nodes)} tokens was readable, and none forms a cycle. Still bounded "
            "by the node set: a cycle through a contract outside our universe would "
            "not appear here."
        )
    else:
        out["verdict"] = "NO_CYCLE_IN_SCANNED_GRAPH"
        out["claim_supported"] = False
        out["verdict_plain"] = (
            f"No cycle among the pairs we could read, but {g['unreadable_pairs']} of "
            f"{g['pairs_probed']} pairs were unreadable. THIS IS NOT A CLAIM THAT THE "
            "GRAPH IS ACYCLIC — an absent edge and an unread edge are different things."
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
        print(f"  CIRCULARITY — {a.chain} (chain {pf.get('chain_id')})")
        print("  " + "-" * 66)
        print(f"  nodes            {len(nodes)}")
        print(f"  pairs probed     {g['pairs_probed']:,}  "
              f"({g['unreadable_pairs']} unreadable)")
        print(f"  holding edges    {n_edges}")
        print(f"  graph complete   {complete}")
        print()
        if cycles:
            print(f"  CYCLES FOUND: {len(cycles)}")
            for c in out["cycles"][:20]:
                names = " -> ".join(
                    (x["symbol"] or x["address"][:10]) for x in c["path"])
                print(f"    len {c['length']}: {names} -> (back to start)")
        else:
            print("  no cycle among the pairs that could be read")
        print()
        print(f"  VERDICT  {out['verdict']}   claim_supported={out['claim_supported']}")
        for line in _wrap(out["verdict_plain"], 66):
            print(f"           {line}")
        print(f"  note: {out['scope_note']}")
        print()

    if cycles:
        return 9
    if a.require_complete_graph and not complete:
        sys.stderr.write(
            f"ERROR: --require-complete-graph was given and {g['unreadable_pairs']} "
            "pair(s) were unreadable. 'No cycle found' is not 'not circular'.\n")
        return 9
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
