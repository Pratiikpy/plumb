#!/usr/bin/env python3
"""
implementations.py — how many distinct contracts are actually behind the rows.

The Register lists 134 permissioned tokens. A reader who sees thirteen of them
reach Stage 0 will reasonably conclude that thirteen separate things were
checked and thirteen separate teams got something right. On Monad, that
conclusion is wrong: thirty of the thirty-one A-Tokens are byte-for-byte the
same runtime code, deployed thirty times with different names.

That is not a criticism of the issuer — a factory is the correct way to mint a
family of assets. It is a fact about what our own numbers mean. Thirty rows of
evidence about one implementation is one piece of evidence, repeated. A register
that lets its row count stand in for its coverage is inflating itself, quietly,
in exactly the direction that flatters it.

So: fetch the runtime bytecode of every token, hash it, and group. The count of
distinct implementations travels beside the count of tokens, everywhere the
token count appears.

    python register/implementations.py --out register/implementations.json
"""

from __future__ import annotations
import argparse, hashlib, io, json, os, sys, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# The RPC is never configured here. Each sweep records the exact endpoint and
# chain id it read from, and this tool reuses that. A second copy of the
# endpoint is a second thing that can be wrong: pointed at Base mainnet while
# the sweep had measured Base Sepolia, this tool reported 124 tokens as having
# no code — which was true of mainnet and irrelevant to the data.
UA = "plumb-register/1.0 (+https://plumb.vercel.app)"


def rpc(url, method, params, timeout=30):
    body = json.dumps({"jsonrpc": "2.0", "id": 1,
                       "method": method, "params": params}).encode()
    req = urllib.request.Request(
        url, body, {"Content-Type": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
    if "error" in d:
        raise RuntimeError(d["error"].get("message", "rpc error"))
    return d["result"]


def get_code(url, addr):
    """Runtime bytecode, or None if the node would not tell us. A node that
    refuses is recorded as unknown; it is never folded into a group, because
    that would silently merge things we did not compare."""
    try:
        return rpc(url, "eth_getCode", [addr, "latest"])
    except (urllib.error.URLError, OSError, RuntimeError, ValueError):
        return None


# A minimal proxy sniff. EIP-1167 clones and ERC-1967 proxies are common enough
# that grouping on the proxy's own bytecode would report N identical shells and
# miss that they may point at different logic. We record the implementation slot
# when there is one, and group on that instead.
EIP1967_IMPL = "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc"
CLONE_PREFIX = "0x363d3d373d3d3d363d73"


def implementation_of(url, addr, code):
    """Return (group_key, kind). The key is what we group on; the kind explains
    to a reader why two rows share a group."""
    if code is None:
        return None, "unknown"
    if code in ("0x", "0x0", ""):
        return None, "no code"
    if code.startswith(CLONE_PREFIX) and len(code) >= 50:
        target = "0x" + code[len(CLONE_PREFIX):len(CLONE_PREFIX) + 40]
        inner = get_code(url, target)
        if inner:
            return hashlib.sha256(inner.encode()).hexdigest()[:16], "minimal-proxy"
        return target.lower(), "minimal-proxy (target unreadable)"
    try:
        slot = rpc(url, "eth_getStorageAt", [addr, EIP1967_IMPL, "latest"])
        if slot and int(slot, 16) != 0:
            target = "0x" + slot[-40:]
            inner = get_code(url, target)
            if inner:
                return hashlib.sha256(inner.encode()).hexdigest()[:16], "erc1967-proxy"
            return target.lower(), "erc1967-proxy (target unreadable)"
    except (urllib.error.URLError, OSError, RuntimeError, ValueError):
        pass
    return hashlib.sha256(code.encode()).hexdigest()[:16], "direct"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Group tokens by implementation.")
    p.add_argument("--out", default=os.path.join(HERE, "implementations.json"))
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    import glob
    sweeps = sorted(glob.glob(os.path.join(ROOT, "conformance", "results-*.json")))
    if not sweeps:
        sys.stderr.write("ERROR: no conformance sweeps to read tokens from.\n")
        return 2

    tokens, unknown, networks = {}, [], {}
    for f in sweeps:
        with io.open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        chain = d.get("chain")
        url = d.get("rpc")
        if not url:
            sys.stderr.write(
                f"  sweep {os.path.basename(f)} records no rpc — skipped, because "
                f"guessing one risks reading a different network than was measured\n")
            continue
        networks[chain] = {"rpc": url, "chain_id": d.get("chain_id")}
        rows = d.get("results", [])
        for i, r in enumerate(rows, 1):
            addr = r.get("token")
            code = get_code(url, addr)
            key, kind = implementation_of(url, addr, code)
            if key is None:
                unknown.append({"chain": chain, "token": addr,
                                "symbol": r.get("symbol"), "why": kind})
            tokens[addr.lower()] = {
                "chain": chain, "symbol": r.get("symbol"),
                "in_scope": r.get("category") == "atoken",
                "impl": key, "kind": kind,
                "size": (len(code) - 2) // 2 if code and code != "0x" else 0,
            }
            if i % 25 == 0:
                sys.stderr.write(f"  {chain}: {i}/{len(rows)}\n")

    groups = {}
    for addr, t in tokens.items():
        if not t["impl"]:
            continue
        g = groups.setdefault((t["chain"], t["impl"]),
                              {"chain": t["chain"], "impl": t["impl"],
                               "kind": t["kind"], "members": [], "in_scope": 0})
        g["members"].append({"token": addr, "symbol": t["symbol"]})
        if t["in_scope"]:
            g["in_scope"] += 1

    glist = sorted(groups.values(), key=lambda g: (-len(g["members"]), g["chain"]))
    in_scope_tokens = [t for t in tokens.values() if t["in_scope"]]
    in_scope_impls = {(t["chain"], t["impl"]) for t in in_scope_tokens if t["impl"]}

    out = {
        "networks": networks,
        "tokens": {k: v for k, v in tokens.items()},
        "groups": glist,
        "unknown": unknown,
        "summary": {
            "tokens": len(tokens),
            "in_scope_tokens": len(in_scope_tokens),
            "in_scope_implementations": len(in_scope_impls),
            "largest_group": len(glist[0]["members"]) if glist else 0,
            "unreadable": len(unknown),
        },
        "honesty": {
            "rows_are_not_coverage":
                "Rows count deployments; implementations count distinct code. "
                "When one implementation carries thirty rows, thirty passing "
                "rows are one passing implementation observed thirty times.",
            "proxies_are_resolved":
                "Minimal-proxy clones and ERC-1967 proxies are grouped by the "
                "code they delegate to, not by the shell, so N identical "
                "shells pointing at different logic are never merged.",
            "unreadable_is_not_grouped":
                "A token whose code we could not fetch joins no group. Merging "
                "it into one would assert a sameness we never checked.",
        },
    }

    with io.open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    if a.json:
        print(json.dumps(out["summary"], indent=2))
    else:
        s = out["summary"]
        print(f"\n  IMPLEMENTATIONS BEHIND THE REGISTER")
        print("  " + "-" * 62)
        print(f"    {s['in_scope_tokens']:>4}  permissioned tokens")
        print(f"    {s['in_scope_implementations']:>4}  distinct implementations behind them")
        if s["unreadable"]:
            print(f"    {s['unreadable']:>4}  code unreadable — grouped with nothing")
        print()
        for g in glist[:8]:
            syms = ", ".join(m["symbol"] or "?" for m in g["members"][:6])
            more = f" … +{len(g['members']) - 6}" if len(g["members"]) > 6 else ""
            print(f"    {len(g['members']):>3}x  {g['chain']:<6} {g['impl']}  "
                  f"[{g['kind']}]  {syms}{more}")
        print(f"\n  wrote {a.out}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
