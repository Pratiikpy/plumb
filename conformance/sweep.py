#!/usr/bin/env python3
"""
sweep.py — run the ERC-3643 conformance suite across a whole token universe.

One token's conformance is a data point. A whole universe measured with the same
versioned vector set, at one block, is the thing nobody has published: **how much
of the deployed permissioned-token population actually implements the standard
$32B is said to ride on.**

Reads the same token universe as probe/scan.py (probe/results/tokens.tsv) so the
two tools can never disagree about what the universe is.

Usage:
    python sweep.py --chain monad
    python sweep.py --chain monad --rpc http://127.0.0.1:8546
    python sweep.py --chain base --limit 20 --out sweep-base.json

Exit codes:
    0  the sweep completed
    2  bad arguments, or the universe file is unusable
    4  the RPC is unusable, so nothing measured would be about the tokens
"""

from __future__ import annotations
import argparse, io, json, os, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

import scan as scan_mod                                      # noqa: E402
from scan import Rpc, preflight, KNOWN_HOLDERS, DEFAULT_RPC  # noqa: E402
import conform  # noqa: E402
import slotfind  # noqa: E402


def _load_balance_slots():
    """Balance-mapping locations found by slotfind.py, keyed by token. Absent is
    fine — fabrication then falls back to the standard layout and reports failure
    honestly rather than guessing."""
    import glob
    merged = {}
    # One file per chain (balance-slots.json, balance-slots-base.json, ...).
    # Loading only the first meant a Base sweep silently fell back to the
    # standard-layout guess while a perfectly good Base slot map sat on disk.
    for p in sorted(glob.glob(os.path.join(HERE, "balance-slots*.json"))):
        try:
            with io.open(p, encoding="utf-8") as f:
                merged.update(json.load(f).get("by_token", {}))
        except (OSError, ValueError):
            continue
    return merged


BALANCE_SLOTS = _load_balance_slots()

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


def is_local(url: str) -> bool:
    return any(h in (url or "") for h in ("127.0.0.1", "localhost", "0.0.0.0"))


def take_snapshot(rpc: Rpc):
    """Snapshot the fork, so every fabricated write can be undone afterwards.

    A fork accumulates state, and running a fabricated sweep twice against the
    same anvil meant the second run found balances the FIRST run had fabricated
    and recorded them as real — fabricated state laundered into apparent live
    state, with the provenance flag reading false. That is the worst shape of bug
    this project can have.

    The first attempt at preventing it compared eth_blockNumber against
    forkConfig.forkBlockNumber to detect a dirty fork. On Monad those differ by
    ~2,100 blocks on a *fresh* fork, so the guard fired every time and silently
    blocked all fabrication — three runs reported "fabricated 0" and looked like
    a failure of the feature rather than of the guard. A check that errs in the
    safe direction is still a broken check.

    Snapshot-and-revert is strictly better: it does not try to detect
    cleanliness, it enforces it.
    """
    r = rpc.call("evm_snapshot", [])
    return (r or {}).get("result")


def revert_snapshot(rpc: Rpc, snap) -> bool:
    if not snap:
        return False
    r = rpc.call("evm_revert", [snap])
    return bool((r or {}).get("result"))


def pick_actors(rpc: Rpc, token: str,
                fabricate: bool = False) -> tuple[str | None, str | None, dict]:
    """Find a funded holder and a distinct receiver among known credentialed
    addresses.

    Without a funded holder the behaviour vectors are unobservable, and saying so
    is the point — so a credential is never invented. But 161 of 259 tokens read
    "no credentialed holder known to us" purely because nobody happens to hold
    them, which describes our reach and not the token. On a local fork that is
    fixable honestly: fabricate a *balance* for an address that already holds a
    real A-Pass, and disclose it.

    The distinction is the whole point and it is enforced, not merely intended:
      - balance is fabricated; a credential never is
      - only on a fork — anvil_setStorageAt fails on a real node, and the caller
        must pass fabricate=True deliberately
      - every fabricated run is flagged in the record, so a reader can discard it

    Returns (holder, receiver, provenance).
    """
    prov = {"fabricated_balance": False, "notes": []}
    funded = []
    for h in KNOWN_HOLDERS:
        r = conform.call(rpc, token, "0x70a08231", [conform.enc_addr(h)])
        if r["ok"]:
            try:
                if int(r["raw"], 16) > 0:
                    funded.append(h)
            except (ValueError, TypeError):
                pass
        if len(funded) >= 2:
            break

    if not funded and fabricate:
        # Where this token keeps balances, discovered rather than assumed. The
        # hardcoded slot map only covered the standard layout, so fabrication
        # failed for every ERC-1967 proxy — which is most A-Tokens. slotfind.py
        # locates the mapping per implementation; 83 of 84 Monad tokens resolve.
        discovered = BALANCE_SLOTS.get(token.lower())
        for h in KNOWN_HOLDERS:
            if discovered:
                slot = slotfind.mapping_slot(h, int(discovered["base"], 16))
            else:
                slot = scan_mod.BALANCE_SLOT.get(h)
            if not slot:
                continue
            if not rpc.set_storage(token, slot, 10 ** 7):
                continue
            r = conform.call(rpc, token, "0x70a08231", [conform.enc_addr(h)])
            try:
                if r["ok"] and int(r["raw"], 16) > 0:
                    funded = [h]
                    prov["fabricated_balance"] = True
                    prov["notes"].append(
                        "balance fabricated on a local fork for an address that "
                        "already holds a real A-Pass, so the gate could be driven; "
                        "the credential was NOT fabricated")
                    break
            except (ValueError, TypeError):
                continue
        if not funded:
            # Distinguish the two causes. "Non-standard storage layout" was the
            # only note here, and it was wrong for 41 Monad tokens: they were
            # deployed AFTER the block this fork was taken at, so they have no
            # code on the fork at all. Blaming a storage layout for a contract
            # that does not exist yet is exactly the misattribution this project
            # exists to prevent.
            has_code = False
            r = rpc.call("eth_getCode", [token, "latest"])
            got = (r or {}).get("result") or "0x"
            has_code = len(got) > 2
            if not has_code:
                prov["notes"].append(
                    "this token has no code at the forked block — it was deployed "
                    "after the fork was taken, so it cannot be measured here. Fork "
                    "at a later block, or measure it live without fabrication")
                prov["absent_at_fork_block"] = True
            else:
                prov["notes"].append(
                    "balance fabrication failed although the contract exists — the "
                    "balances mapping was not found where slotfind located it for "
                    "this implementation, so the gate stays unobservable rather "
                    "than being guessed at")

    holder = funded[0] if funded else None
    receiver = next((h for h in KNOWN_HOLDERS
                     if holder and h.lower() != holder.lower()), None)
    return holder, receiver, prov


def sweep_one(rpc_url: str, rec: dict, vectors: dict,
              fabricate: bool = False) -> dict:
    rpc = Rpc(rpc_url)
    token = rec["address"]
    holder, receiver, prov = pick_actors(rpc, token, fabricate)
    rep = conform.run(rpc, token, holder, 1, vectors, receiver)
    return {
        "symbol": rec.get("symbol", ""),
        "category": rec.get("category", ""),
        "token": token,
        "verdict": rep["verdict"],
        "tally": rep["tally"],
        "controls": rep["controls"],
        # The control that licenses an interface verdict at all. Without it, an
        # absent function and an unreachable contract are the same observation, so
        # it belongs in the artifact next to the verdict it authorises.
        "interface_reachable":
            rep["controls_detail"]["interface_reachability"]["passed"],
        "identity_registry": rep.get("identity_registry"),
        "compliance": rep.get("compliance"),
        "failed": [r["id"] for r in rep["results"] if r["status"] == "FAIL"],
        # Full per-vector status, not just the failures. selfcheck.py needs both
        # sides to tell a vector that discriminates from one that only ever
        # returns a single answer -- and a failed-id list cannot show that.
        "vectors": [{"id": r["id"], "status": r["status"]} for r in rep["results"]],
        "holder": holder,
        "receiver": receiver,
        # Provenance travels with the verdict. A result obtained on a fork with a
        # fabricated balance is a real observation of the gate, but a reader must
        # be able to tell it from one taken against untouched live state — so it
        # is labelled here rather than explained in a README nobody opens.
        "fabricated_balance": prov["fabricated_balance"],
        "provenance_notes": prov["notes"],
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Run the ERC-3643 conformance suite across a token universe.")
    p.add_argument("--chain", default="monad")
    p.add_argument("--rpc")
    p.add_argument("--fabricate", action="store_true",
                   help="on a local fork only: fabricate a BALANCE for an "
                        "address that already holds a real A-Pass, so a gate "
                        "nobody happens to hold can still be driven. Never "
                        "fabricates a credential; every affected row is flagged.")
    p.add_argument("--limit", type=int)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.limit is not None and a.limit < 1:
        sys.stderr.write("ERROR: --limit must be at least 1\n")
        return 2

    rpc_url = a.rpc or DEFAULT_RPC.get(a.chain)
    if not rpc_url:
        sys.stderr.write(f"ERROR: no RPC known for chain '{a.chain}'. "
                         f"Known: {', '.join(sorted(DEFAULT_RPC))}. Pass --rpc.\n")
        return 2

    try:
        universe = load_universe(a.chain, a.limit)
    except OSError as e:
        sys.stderr.write(f"ERROR: could not read the token universe: {e}\n")
        return 2
    if not universe:
        sys.stderr.write(f"ERROR: no tokens for chain '{a.chain}' in "
                         f"{os.path.relpath(UNIVERSE, ROOT)}. An empty sweep would "
                         "render as '0 non-conformant', which is a coverage gap.\n")
        return 2

    snap = None
    if a.fabricate:
        if not is_local(rpc_url):
            sys.stderr.write(
                "ERROR: --fabricate writes storage and only works on a local fork.\n"
                "       anvil --fork-url <upstream> --port 8546 --silent\n")
            return 2
        snap = take_snapshot(Rpc(rpc_url))
        if not snap:
            sys.stderr.write(
                "ERROR: this endpoint does not support evm_snapshot, so fabricated\n"
                "       state could not be undone and a later run would read it as\n"
                "       genuine. Refusing to fabricate.\n")
            return 5

    pf = preflight(Rpc(rpc_url))
    if pf["state"] != "HEALTHY":
        sys.stderr.write(
            f"ERROR: RPC is {pf['state']} ({pf.get('detail', '')}).\n"
            "Nothing measured now would be about the tokens. Refusing to guess.\n")
        return 4

    vectors = conform.load_vectors()
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        results = list(ex.map(
            lambda r: sweep_one(rpc_url, r, vectors, a.fabricate), universe))

    # Undo every fabricated write, so the next run starts from live state and can
    # never mistake our fabrication for someone's real balance.
    if snap:
        if revert_snapshot(Rpc(rpc_url), snap):
            sys.stderr.write("  fork reverted to its pre-sweep state\n")
        else:
            sys.stderr.write(
                "  WARNING: evm_revert failed. This fork now carries fabricated\n"
                "           balances; restart it before any further measurement.\n")

    # ------------------------------------------------------------------
    # ERC-3643 conformance is only a meaningful question for a token that claims
    # to be permissioned. Plain USDC does not implement the standard and never
    # said it would, so counting it as "non-conformant" would inflate the finding
    # with a token that was never in scope. The denominator is the claim.
    IN_SCOPE = {"atoken"}
    in_scope = [r for r in results if r["category"] in IN_SCOPE]
    out_of_scope = [r for r in results if r["category"] not in IN_SCOPE]

    tally: dict[str, int] = {}
    for r in in_scope:
        tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1

    # Which MUST vectors fail most often across the population. This is the number
    # that says something about the STANDARD's adoption rather than any one issuer.
    fail_freq: dict[str, int] = {}
    for r in in_scope:
        for vid in r["failed"]:
            fail_freq[vid] = fail_freq.get(vid, 0) + 1

    conformant = tally.get("CONFORMANT_ON_OBSERVED", 0)
    measurable = sum(v for k, v in tally.items()
                     if k not in ("NOTHING_OBSERVED", "INCONCLUSIVE"))

    out = {
        "suite": vectors["suite"], "suite_version": vectors["version"],
        "spec": vectors["spec"],
        "chain": a.chain, "chain_id": pf.get("chain_id"),
        # The endpoint a STRANGER should use, not the one we happened to read
        # from. Recording a local fork URL here made every "re-run this yourself"
        # command on the site print http://127.0.0.1:8546 — an instruction only
        # this machine could follow, which quietly voids the reproducibility the
        # whole Register rests on.
        "rpc": DEFAULT_RPC.get(a.chain, rpc_url),
        "measured_via": rpc_url,
        "forked": bool(is_local(rpc_url)),
        "fork_note": (
            "Measured against a local anvil fork of the public endpoint above. A "
            "fork is byte-identical to live state at the block it forked, and it "
            "is what allows a balance to be fabricated for an address that "
            "already holds a real A-Pass so an otherwise unobservable gate can be "
            "driven. Credentials were never fabricated, and every affected row is "
            "flagged." if is_local(rpc_url) else None),
        "tokens": len(results),
        "in_scope": len(in_scope),
        "scope_rule": (
            "ERC-3643 conformance is only asked of tokens that claim to be "
            "permissioned (category 'atoken'). A plain ERC-20 never claimed to "
            "implement the standard, so counting it as non-conformant would inflate "
            "the finding with tokens that were never in scope."
        ),
        "out_of_scope": [
            {"symbol": r["symbol"], "token": r["token"], "category": r["category"],
             "verdict": r["verdict"]} for r in out_of_scope
        ],
        "verdicts": tally,
        "measurable": measurable,
        "conformant": conformant,
        "most_failed_vectors": dict(sorted(fail_freq.items(),
                                           key=lambda kv: -kv[1])),
        "results": results,
        "caveat": (
            "NOTHING_OBSERVED and INCONCLUSIVE tokens are excluded from the "
            "conformance rate rather than counted as failures — they describe our "
            "access, not the token."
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
        return 0

    print()
    print(f"  ERC-3643 CONFORMANCE SWEEP — {a.chain} (chain {pf.get('chain_id')})")
    print(f"  suite {vectors['version']}  ·  {len(in_scope)} permissioned tokens in "
          f"scope of {len(results)} scanned  ·  vectors cite {vectors['spec']['standard']}")
    print("  " + "-" * 68)
    for r in sorted(in_scope, key=lambda x: (x["verdict"], x["symbol"])):
        print(f"  {r['verdict']:<24} {r['symbol'][:14]:<15} {r['token']}")
    if out_of_scope:
        print()
        print(f"  excluded as out of scope ({len(out_of_scope)}) — these never claimed")
        print("  to implement ERC-3643, so non-conformance would not be a finding:")
        for r in out_of_scope:
            print(f"    {r['symbol'][:14]:<15} {r['token']}  [{r['category']}]")
    print()
    print("  verdicts (in-scope tokens only)")
    for k, v in sorted(tally.items(), key=lambda kv: -kv[1]):
        print(f"    {v:>4}  {k}")
    print()
    if measurable:
        print(f"  CONFORMANT: {conformant} of {measurable} measurable tokens "
              f"({100.0 * conformant / measurable:.1f}%)")
    else:
        print("  CONFORMANT: no token was measurable — this is about our access, "
              "not the tokens")
    print(f"  {out['caveat']}")
    print()

    # Interface conformance and enforced behaviour are different measurements with
    # different coverage, and averaging them would hide that.
    reach = sum(1 for r in in_scope if r["interface_reachable"])
    beh = [r for r in in_scope if r["controls"]["negative"] == "PASS"]
    beh_unobs = [r for r in in_scope if r["controls"]["negative"] == "NOT_OBSERVABLE"]
    print("  coverage, split by what was actually measurable")
    print(f"    interface : {reach} of {len(in_scope)} tokens answered an ERC-20 "
          "getter, so their interface verdict is licensed")
    print(f"    behaviour : {len(beh)} of {len(in_scope)} could be exercised; "
          f"{len(beh_unobs)} had no funded known holder")
    print("    a token whose gate could not be exercised is NOT reported as "
          "ungated — only as unobserved")
    print()
    if fail_freq:
        print("  most-failed MUST vectors across the population")
        for vid, n in list(out["most_failed_vectors"].items())[:10]:
            print(f"    {n:>4}  {vid}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
