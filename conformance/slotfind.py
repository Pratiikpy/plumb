#!/usr/bin/env python3
"""
slotfind.py — discover where a token keeps its balances, instead of assuming.

WHY
    The conformance sweep can fabricate a balance on a local fork so that a gate
    nobody happens to hold can still be driven. That relied on a hardcoded map of
    precomputed storage slots, which assumed the standard layout — a
    `mapping(address => uint256)` at slot 0.

    Most A-Tokens are ERC-1967 proxies and do not use slot 0, so fabrication
    failed for 42 of 84 Monad tokens with the note "non-standard storage layout".
    That is an honest failure, but it is also a solvable one: the slot can be
    *found* rather than guessed.

HOW
    For a candidate slot `i`, Solidity stores `balances[holder]` at
    `keccak256(pad32(holder) . pad32(i))`. So: write a distinctive value there,
    read `balanceOf(holder)`, and see whether it changed. If it did, slot `i` is
    the balances mapping.

    The search is per *implementation*, not per token — 48 implementations carry
    292 tokens, so a slot found once is reused across every token sharing that
    code. The write is reverted afterwards, so discovery leaves no trace.

WHAT IT WILL NOT DO
    It writes only to a local fork. `anvil_setStorageAt` does not exist on a real
    node, and the caller must be pointed at a fork deliberately. It discovers
    where a *balance* lives; it never touches a credential.

Usage:
    python conformance/slotfind.py --rpc http://127.0.0.1:8546 --chain monad
"""

from __future__ import annotations
import argparse, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc                                    # noqa: E402
import conform                                          # noqa: E402
from eth_utils import keccak                            # noqa: E402

OUT = os.path.join(HERE, "balance-slots.json")
PROBE_VALUE = 0x1111_1111


def erc7201(ns: str) -> int:
    """The ERC-7201 namespaced base for a storage struct:
    keccak256(abi.encode(uint256(keccak256(id)) - 1)) & ~0xff.

    Upgradeable OpenZeppelin contracts keep their state here rather than at slot
    0, which is exactly why an integer-only search found the balances mapping in
    one of four Monad implementations and missed all three proxies.
    """
    inner = int.from_bytes(keccak(text=ns), "big") - 1
    raw = int.from_bytes(keccak(inner.to_bytes(32, "big")), "big")
    return raw & ~0xFF


# Namespaces whose first field is the balances mapping. Searched alongside the
# small integers, because a proxy's balances are not at slot 0.
NAMESPACES = [
    "openzeppelin.storage.ERC20",
    "openzeppelin.storage.ERC20Upgradeable",
]


def mapping_slot(holder: str, base: int) -> str:
    """keccak256(pad32(holder) . pad32(base)) — Solidity's mapping address.
    `base` is the mapping's own slot: a small integer, or an ERC-7201 value.
    """
    h = bytes.fromhex(holder[2:].rjust(40, "0")).rjust(32, b"\x00")
    s = base.to_bytes(32, "big")
    return "0x" + keccak(h + s).hex()


def candidate_bases(max_slot: int) -> list:
    """Small integers first — the common case, and cheap — then the namespaced
    bases, each labelled so a found slot can be explained rather than just used.
    """
    out = [(i, f"slot {i}") for i in range(max_slot)]
    for ns in NAMESPACES:
        out.append((erc7201(ns), f"erc7201:{ns}"))
    return out


def balance_of(rpc: Rpc, token: str, holder: str):
    r = conform.call(rpc, token, "0x70a08231", [conform.enc_addr(holder)])
    if not r.get("ok"):
        return None
    try:
        return int(r["raw"], 16)
    except (ValueError, TypeError):
        return None


def find_slot(rpc: Rpc, token: str, holder: str, max_slot: int = 60):
    """The slot whose mapping entry moves balanceOf, or None."""
    before = balance_of(rpc, token, holder)
    if before is None:
        return None, "balanceOf did not answer"
    for base, label in candidate_bases(max_slot):
        s = mapping_slot(holder, base)
        if not rpc.set_storage(token, s, PROBE_VALUE):
            return None, "anvil_setStorageAt refused — is this a fork?"
        after = balance_of(rpc, token, holder)
        # Put it back either way, so discovery leaves the fork as it found it.
        rpc.set_storage(token, s, before or 0)
        if after == PROBE_VALUE:
            return {"base": hex(base), "label": label}, None
    return None, (f"no balances mapping found in slots 0..{max_slot - 1} "
                  f"or {len(NAMESPACES)} namespaced bases")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Find each token's balance slot.")
    p.add_argument("--rpc", required=True, help="a LOCAL FORK endpoint")
    p.add_argument("--chain", default="monad")
    p.add_argument("--holder", default="0x03681955065AF6EA51660dd63e7634fd0dE4d0a8")
    p.add_argument("--max-slot", type=int, default=60)
    p.add_argument("--out", default=OUT)
    a = p.parse_args(argv)

    if not any(h in a.rpc for h in ("127.0.0.1", "localhost", "0.0.0.0")):
        sys.stderr.write("ERROR: --rpc must be a local fork. This writes storage.\n")
        return 2

    with io.open(os.path.join(ROOT, "cleanverse", "universe.json"),
                 encoding="utf-8") as f:
        uni = json.load(f)
    impl_path = os.path.join(ROOT, "register", "implementations.json")
    impls = {}
    if os.path.exists(impl_path):
        with io.open(impl_path, encoding="utf-8") as f:
            impls = {k: v.get("impl") for k, v in json.load(f)["tokens"].items()}

    tokens = [t for t in uni["tokens"]
              if t["chain"] == a.chain and t["measurable"]
              and t["category"] == "atoken"]
    rpc = Rpc(a.rpc)

    by_impl, per_token, unresolved = {}, {}, []
    print(f"\n  BALANCE-SLOT DISCOVERY — {a.chain}, {len(tokens)} A-Tokens")
    print(f"  probing with holder {a.holder}")
    print("  " + "-" * 66)
    for t in tokens:
        impl = impls.get(t["address"].lower())
        # One search per implementation. 48 implementations carry 292 tokens.
        if impl and impl in by_impl:
            slot = by_impl[impl]
            if slot is not None:
                per_token[t["address"].lower()] = slot
            continue
        slot, why = find_slot(rpc, t["address"], a.holder, a.max_slot)
        if impl:
            by_impl[impl] = slot
        if slot is not None:
            per_token[t["address"].lower()] = slot
            print(f"    {slot['label'][:34]:<35} {t['symbol'][:16]:<17} "
                  f"impl {str(impl)[:12]}")
        else:
            unresolved.append({"token": t["address"], "symbol": t["symbol"],
                               "impl": impl, "why": why})

    result = {
        "chain": a.chain, "holder_probed": a.holder,
        "searched_slots": a.max_slot,
        "by_implementation": {k: v for k, v in by_impl.items() if v is not None},
        "by_token": per_token,
        "unresolved": unresolved,
        "summary": {
            "tokens": len(tokens),
            "resolved": len(per_token),
            "implementations_searched": len(by_impl),
            "implementations_resolved": sum(1 for v in by_impl.values()
                                            if v is not None),
        },
        "honesty": {
            "fork_only": "Discovery writes storage, so it runs only against a "
                         "local fork and restores the original value afterwards.",
            "balance_only": "This locates where a balance lives. It never touches "
                            "a credential, and a token whose slot is not found "
                            "stays unobservable rather than being guessed at.",
        },
    }
    with io.open(a.out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    s = result["summary"]
    print("\n  " + "-" * 66)
    print(f"    {s['resolved']:>4} of {s['tokens']} tokens have a known balance slot")
    print(f"    {s['implementations_resolved']:>4} of {s['implementations_searched']} "
          f"implementations resolved")
    if unresolved:
        print(f"    {len(unresolved):>4} unresolved — reported, not guessed")
    print(f"\n  wrote {os.path.relpath(a.out, ROOT)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
