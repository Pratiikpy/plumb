#!/usr/bin/env python3
"""
universe.py — build the token universe from Cleanverse itself, not from a file
we once wrote down.

WHY THIS REPLACED A STATIC LIST
    The Register measured 157 tokens across 2 chains. Then the authenticated
    query_chain_config endpoint was called with real hackathon credentials, and
    it returned 222 tokens across 7 chains. We had been measuring a snapshot of
    a subset, and had no way to know it: a hand-maintained TSV cannot tell you
    what it is missing.

    Sixty-five tokens were absent, including every tokenized equity on Monad
    (hNVDA, hAAPL, hTSLA, hMSFT, hAMZN, hGOOGL, hMETA, hAMD, hNFLX, hCOIN),
    tokenized gold, and four entire chains. A register that silently omits a
    third of its subject is not conservative, it is wrong — and the omission
    would have looked exactly like coverage.

    So the universe is now derived, every run, from the issuer's own API, and
    the derivation is dated and stored. If Cleanverse lists a token, we measure
    it or we say why we did not.

WHAT IS DELIBERATELY EXCLUDED, AND SAID OUT LOUD
    Solana (chain_id -1) is not EVM. The ERC-3643 vector set is a set of EVM
    calls against a Solidity interface; running it against Solana would produce
    a column of failures that describe our instrument, not those tokens. Solana
    tokens are therefore listed, counted, and marked out of scope — never
    dropped, and never graded.

Usage:
    python cleanverse/universe.py                     # refresh from the API
    python cleanverse/universe.py --show
"""

from __future__ import annotations
import argparse, io, json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

OUT_JSON = os.path.join(HERE, "universe.json")
OUT_TSV = os.path.join(ROOT, "probe", "results", "tokens.tsv")

# A chain we can measure needs an EVM RPC. The config supplies its own rpc_url
# per chain (an Alchemy key belonging to Cleanverse), but a public endpoint is
# preferred so anyone can re-run the sweep without our credentials — that
# re-runnability is the whole claim of the Register.
PUBLIC_RPC = {
    "monad":    "https://testnet-rpc.monad.xyz",
    "base":     "https://base-sepolia-rpc.publicnode.com",
    "ethereum": "https://ethereum-sepolia-rpc.publicnode.com",
    "polygon":  "https://polygon-amoy-bor-rpc.publicnode.com",
    "bsc":      "https://bsc-testnet-rpc.publicnode.com",
    "hashkey":  "https://testnet.hsk.xyz",
}
NON_EVM = {"solana"}


def build(cv=None) -> dict:
    from client import Cleanverse
    cv = cv or Cleanverse()
    ok, payload, how = cv.chain_config()
    if not ok:
        raise RuntimeError(f"query_chain_config failed ({how}) — refusing to "
                           f"fall back to a stale list, because a stale list "
                           f"is indistinguishable from full coverage")
    cfg = payload["data"]

    chains, tokens = {}, []
    for c in cfg.get("chains", []):
        name = c["chain"]
        evm = bool(c.get("is_evm")) and name not in NON_EVM
        rpc = PUBLIC_RPC.get(name) or (c.get("rpc_url") if evm else None)
        chains[name] = {
            "chain": name,
            "chain_id": c.get("chain_id"),
            "chain_name": c.get("chain_name"),
            "is_evm": evm,
            "measurable": bool(evm and rpc),
            "rpc": rpc,
            "rpc_is_public": name in PUBLIC_RPC,
            "explorer": c.get("explorer"),
            "apass_address": c.get("apass_address"),
            "wallet_core": c.get("wallet_core"),
            "why_not_measurable": (
                None if (evm and rpc) else
                ("not an EVM chain — the ERC-3643 vector set is a set of EVM "
                 "calls, so running it here would measure our instrument, not "
                 "the token" if not evm else
                 "no RPC endpoint known for this chain")),
        }
        for t in c.get("tokens", []):
            addr = t.get("token_address") or ""
            tokens.append({
                "chain": name,
                "address": addr,
                "symbol": t.get("symbol"),
                "a_symbol": t.get("a_symbol"),
                "name": t.get("name"),
                "decimals": t.get("decimals"),
                "category": t.get("token_category"),
                "access_core": t.get("access_core") or None,
                "deposit_gateway": t.get("deposit_gateway") or None,
                "evm": chains[name]["is_evm"],
                "measurable": chains[name]["measurable"]
                              and addr.startswith("0x") and len(addr) == 42,
            })

    return {
        "source": "Cleanverse query_chain_config (authenticated)",
        "retrieved": datetime.datetime.now(datetime.timezone.utc)
                     .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "chains": chains,
        "tokens": tokens,
        "totals": {
            "chains": len(chains),
            "measurable_chains": sum(1 for c in chains.values() if c["measurable"]),
            "tokens": len(tokens),
            "atokens": sum(1 for t in tokens if t["category"] == "atoken"),
            "measurable": sum(1 for t in tokens if t["measurable"]),
            "excluded": sum(1 for t in tokens if not t["measurable"]),
        },
        "honesty": {
            "derived_not_curated":
                "The universe is read from the issuer's own API every run. A "
                "hand-maintained list cannot report what it is missing, and the "
                "previous static list was missing 65 of 222 tokens and four "
                "entire chains.",
            "excluded_is_listed":
                "A token we cannot measure is listed, counted and given a "
                "reason. It is never dropped, because a dropped token and a "
                "measured one look identical in a total.",
        },
    }


# The exact schema probe/scan.py and conformance/sweep.py already read. Writing a
# shorter, reordered version of this file broke five probe acceptance checks with
# an IndexError — the generated universe has to honour the existing contract, not
# redefine it.
TSV_COLUMNS = ("chain", "chain_id", "symbol", "address", "category", "access_core")


def write_tsv(u: dict, path: str = OUT_TSV) -> int:
    """The sweep and the prober both read this TSV. Keep the column contract
    byte-for-byte; only the contents are now derived."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rows = [t for t in u["tokens"] if t["measurable"]]
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(TSV_COLUMNS) + "\n")
        for t in rows:
            f.write("\t".join([
                t["chain"],
                str(u["chains"][t["chain"]]["chain_id"] or ""),
                t["symbol"] or "",
                t["address"],
                t["category"] or "",
                t["access_core"] or "",
            ]) + "\n")
    return len(rows)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Build the token universe.")
    p.add_argument("--show", action="store_true", help="print, do not write")
    a = p.parse_args(argv)

    try:
        u = build()
    except RuntimeError as e:
        sys.stderr.write(f"ERROR: {e}\n")
        return 4

    if not a.show:
        with io.open(OUT_JSON, "w", encoding="utf-8") as f:
            json.dump(u, f, indent=2)
        written = write_tsv(u)

    t = u["totals"]
    print(f"\n  TOKEN UNIVERSE — {u['source']}")
    print("  " + "-" * 66)
    print(f"    {t['tokens']:>4}  tokens listed by Cleanverse")
    print(f"    {t['atokens']:>4}  A-Tokens (CVA)")
    print(f"    {t['measurable']:>4}  measurable with the ERC-3643 suite")
    print(f"    {t['excluded']:>4}  excluded, with a stated reason")
    print()
    for name, c in sorted(u["chains"].items()):
        per = sum(1 for x in u["tokens"] if x["chain"] == name)
        a_ = sum(1 for x in u["tokens"] if x["chain"] == name
                 and x["category"] == "atoken")
        mark = "measurable" if c["measurable"] else "EXCLUDED  "
        print(f"    {mark}  {name:<9} id={str(c['chain_id']):<9} "
              f"{per:>4} tokens  {a_:>4} A-Tokens")
        if c["why_not_measurable"]:
            print(f"                {c['why_not_measurable']}")
    if not a.show:
        print(f"\n  wrote {os.path.relpath(OUT_JSON, ROOT)} and "
              f"{os.path.relpath(OUT_TSV, ROOT)} ({written} measurable rows)\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
