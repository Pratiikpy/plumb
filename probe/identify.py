#!/usr/bin/env python3
"""
identify.py — name an unknown refusal selector, or say plainly that it is unknown.

Every rejection on chain is four bytes of hex. The lexicon translates the ones we
have identified; three appeared in live scans that it could not name, and an
unnamed selector is the difference between "this transfer was refused because the
recipient holds no credential" and "0x9742a8f1".

Identification here is arithmetic, not guesswork: keccak256 of a candidate
signature either equals the selector or it does not. A candidate that matches is
proof; a selector no candidate matches stays unknown and is reported as unknown,
because a plausible-sounding guess in a lexicon is worse than a gap — it would be
published as a translation and believed.

Usage:
    python probe/identify.py                       # every unknown from the scans
    python probe/identify.py 0x9742a8f1 0x51d86cca
    python probe/identify.py --write               # add confirmed names to the lexicon
"""

from __future__ import annotations
import argparse, glob, io, json, os, sys
from eth_utils import keccak

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEXICON = os.path.join(HERE, "lexicon.json")

# Candidate signatures, drawn from the standards and libraries these tokens are
# actually built from: ERC-3643 / T-REX, OpenZeppelin v5 custom errors, ERC-20,
# Ownable/AccessControl, and the vocabulary Cleanverse's own reference uses.
CANDIDATES = [
    # --- ERC-20 and OpenZeppelin v5
    "ERC20InsufficientBalance(address,uint256,uint256)",
    "ERC20InvalidSender(address)", "ERC20InvalidReceiver(address)",
    "ERC20InsufficientAllowance(address,uint256,uint256)",
    "ERC20InvalidApprover(address)", "ERC20InvalidSpender(address)",
    "ERC20Paused()", "EnforcedPause()", "ExpectedPause()",
    "OwnableUnauthorizedAccount(address)", "OwnableInvalidOwner(address)",
    "AccessControlUnauthorizedAccount(address,bytes32)",
    "AccessControlBadConfirmation()",
    "AddressEmptyCode(address)", "FailedInnerCall()",
    "ERC1967InvalidImplementation(address)", "ERC1967NonPayable()",
    "InvalidInitialization()", "NotInitializing()",
    "UUPSUnauthorizedCallContext()", "UUPSUnsupportedProxiableUUID(bytes32)",
    "ReentrancyGuardReentrantCall()",
    "SafeERC20FailedOperation(address)",
    # --- ERC-3643 / T-REX transfer control
    "TransferNotPossible()", "TransferNotAllowed()", "TokenPaused()",
    "SenderFrozen()", "ReceiverFrozen()", "AddressFrozen(address)",
    "IdentityNotVerified()", "IdentityNotVerified(address)",
    "NotVerified(address)", "NotVerified()",
    "ComplianceNotFollowed()", "ComplianceCheckFailed()",
    "InsufficientFreeBalance()", "InsufficientBalance()",
    "AgentRoleRequired()", "OnlyAgent()", "OnlyOwner()",
    "TokenNotRegistered()", "NoAPass(address)", "NoAPass()",
    "InvalidIdentity()", "IdentityRegistryNotSet()",
    "MaxBalanceExceeded()", "MaxHoldersReached()",
    "CountryNotAllowed()", "CountryRestricted(uint16)",
    "TierTooLow()", "TierTooLow(uint8,uint8)",
    "Blacklisted(address)", "NotWhitelisted(address)",
    "ExpiredCredential()", "CredentialExpired()",
    "FrozenTokens()", "FrozenWallet()",
    # --- Cleanverse vocabulary from the v5.6 reference
    "APassNotFound()", "APassNotFound(address)",
    "APassExpired()", "APassFrozen()", "APassInvalid()",
    "AccessDenied()", "AccessDenied(address)",
    "PoolNotRegistered()", "PoolNotRegistered(address)",
    "ValidatorNotRegistered()", "RuleNotSatisfied()",
    "NotIssueMember()", "NotGatewayMember()",
    "Unauthorized()", "Unauthorized(address)",
    "Forbidden()", "InvalidChain()", "InvalidToken()",
    "InvalidAmount()", "ZeroAmount()", "ZeroAddress()",
    "Paused()", "NotPaused()",
    # --- generic
    "Error(string)", "Panic(uint256)",
]


def selector(sig: str) -> str:
    return "0x" + keccak(text=sig)[:4].hex()


def unknown_from_scans(lex: dict) -> dict:
    """Selectors the live scans saw that the lexicon cannot name."""
    import collections
    seen = collections.Counter()
    for f in glob.glob(os.path.join(HERE, "results", "scan-*.json")):
        try:
            with io.open(f, encoding="utf-8") as fh:
                d = json.load(fh)
        except (OSError, ValueError):
            continue
        for k, v in (d.get("unknown_selectors") or {}).items():
            seen[k] += v if isinstance(v, int) else 1
        for r in d.get("results", []):
            s = r.get("selector")
            if s and s not in lex:
                seen[s] += 1
    return dict(seen)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Identify a refusal selector.")
    p.add_argument("selectors", nargs="*")
    p.add_argument("--write", action="store_true",
                   help="add confirmed identifications to lexicon.json")
    a = p.parse_args(argv)

    with io.open(LEXICON, encoding="utf-8") as f:
        lex = json.load(f)

    table = {}
    for sig in CANDIDATES:
        table.setdefault(selector(sig), []).append(sig)

    targets = a.selectors or sorted(unknown_from_scans(lex))
    if not targets:
        print("\n  no unknown selectors in the recorded scans\n")
        return 0

    print(f"\n  IDENTIFYING {len(targets)} SELECTOR(S) "
          f"against {len(CANDIDATES)} candidate signatures")
    print("  " + "-" * 66)
    found, still_unknown = {}, []
    for sel in targets:
        sel = sel.lower()
        if sel in lex and not sel.startswith("_"):
            print(f"    {sel}  already named: {lex[sel].get('name', lex[sel])}")
            continue
        hit = table.get(sel)
        if hit:
            found[sel] = hit[0]
            print(f"    {sel}  = {hit[0]}"
                  + (f"   (also {', '.join(hit[1:])})" if len(hit) > 1 else ""))
        else:
            still_unknown.append(sel)
            print(f"    {sel}  UNKNOWN — no candidate matches")

    print("\n  " + "-" * 66)
    print(f"    {len(found)} identified by keccak, {len(still_unknown)} still unknown")
    if still_unknown:
        print("    An unknown selector stays unknown. A plausible guess published as a"
              "\n    translation would be believed, which is worse than a gap.")

    if a.write and found:
        for sel, sig in found.items():
            name = sig.split("(")[0]
            lex[sel] = {
                "name": name, "signature": sig,
                "kind": "compliance",
                "means": f"{name} — identified by keccak256('{sig}')[:4].",
                "verified": "arithmetic: keccak of the signature equals the selector",
            }
        with io.open(LEXICON, "w", encoding="utf-8") as f:
            json.dump(lex, f, indent=2, ensure_ascii=False)
        print(f"\n    wrote {len(found)} entries to "
              f"{os.path.relpath(LEXICON, ROOT)}\n")
    else:
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
