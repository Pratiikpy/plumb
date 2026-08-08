// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {IAPass, APassData, Cleanverse} from "./ICleanverse.sol";

/// @title Eligibility — checks credential SUBSTANCE, not just credential existence.
///
/// @notice This library exists because of one measured fact:
///
///         On Monad testnet, address `0x888895…E2bd` holds an active A-Pass with
///         **tier 5, a zero KYC hash and zero expiry** — and it transfers A-Tokens
///         freely. Cleanverse's own gate lets it through.
///
///         So the deployed gate answers "does a credential exist?". It does not ask
///         "is anyone actually behind it?". Holding a credential and having been
///         verified are different properties, and every product built on that gate
///         silently assumes they are the same.
///
///         This library asks the second question. An issuer states what it requires,
///         and each requirement is checked against the on-chain record, with the
///         precise reason returned on failure rather than a bare false.
///
/// @dev    Reads are free, uncredentialed and independent of Cleanverse's API, which
///         is currently returning HTTP 500 in production. Nothing here calls out to a
///         server.
library Eligibility {
    /// @notice Why a party was refused. Ordered from most to least fundamental.
    enum Reason {
        Eligible,        // 0 — passed every stated requirement
        NoCredential,    // 1 — no A-Pass at all
        Frozen,          // 2 — credential exists but status != active
        Expired,         // 3 — expirationTime is in the past
        NoExpirySet,     // 4 — expirationTime == 0 and the issuer requires one
        NoKycBehindIt,   // 5 — KYC hash is zero. A credential with nothing behind it.
        TierTooLow,      // 6 — below the issuer's minimum tier
        SubTierTooLow,   // 7 — below the issuer's minimum sub-tier
        WrongGroup       // 8 — group is not one the issuer accepts
    }

    /// @notice What an issuer demands of a holder. Every field is opt-in, so an issuer
    ///         states exactly as much as it means and no more.
    /// @dev `requireKyc` and `requireExpiry` default to false so that a struct of all
    ///      zeroes means "no requirements" rather than accidentally-strict. An issuer
    ///      that wants real assurance must say so explicitly, and that choice is then
    ///      visible on-chain forever.
    struct Rules {
        uint256 minTier;
        uint256 minSubTier;
        bool requireKyc;      // reject a zero KYC hash
        bool requireExpiry;   // reject a credential with no expiry set
        bytes32[] groups;     // empty = any group accepted
    }

    /// @notice Evaluate one party against one rule set.
    /// @return reason `Eligible`, or the first requirement that failed.
    function check(address apass, address who, Rules memory r)
        internal
        view
        returns (Reason reason)
    {
        // Existence first. A missing credential makes every later field meaningless,
        // and getAPassData on an unknown address returns a zeroed struct that would
        // otherwise read as "frozen" and mislabel the failure.
        if (!hasCredential(apass, who)) return Reason.NoCredential;

        APassData memory d = IAPass(apass).getAPassData(who);

        if (d.status != Cleanverse.STATUS_ACTIVE) return Reason.Frozen;

        if (d.expirationTime == 0) {
            if (r.requireExpiry) return Reason.NoExpirySet;
        } else if (d.expirationTime <= block.timestamp) {
            return Reason.Expired;
        }

        // The tier-5 hole. A credential whose KYC hash is zero has no verified identity
        // behind it, whatever its tier says.
        if (r.requireKyc && d.currentKycHash == bytes32(0)) return Reason.NoKycBehindIt;

        if (d.tier < r.minTier) return Reason.TierTooLow;
        if (d.subTier < r.minSubTier) return Reason.SubTierTooLow;

        if (r.groups.length != 0) {
            bool ok;
            for (uint256 i; i < r.groups.length; ++i) {
                if (d.group == r.groups[i]) { ok = true; break; }
            }
            if (!ok) return Reason.WrongGroup;
        }

        return Reason.Eligible;
    }

    /// @notice Does this address hold an A-Pass at all?
    /// @dev Uses the soulbound tokenId scheme (`tokenId == uint160(holder)`) rather
    ///      than a registry call. `ownerOf` reverts for a nonexistent token, so the
    ///      staticcall is wrapped and a revert is read as "no credential" — never
    ///      bubbled, because a missing credential is a normal answer here, not a fault.
    function hasCredential(address apass, address who) internal view returns (bool) {
        (bool ok, bytes memory ret) = apass.staticcall(
            abi.encodeWithSelector(IAPass.ownerOf.selector, Cleanverse.passId(who))
        );
        if (!ok || ret.length < 32) return false;
        return abi.decode(ret, (address)) == who;
    }

    /// @notice Human-readable reason, for events and off-chain display.
    /// @dev On-chain because the whole point of the refusal record is that a reader
    ///      does not need our off-chain decoder to understand it.
    function describe(Reason r) internal pure returns (string memory) {
        if (r == Reason.Eligible)      return "eligible";
        if (r == Reason.NoCredential)  return "no A-Pass credential";
        if (r == Reason.Frozen)        return "credential is frozen";
        if (r == Reason.Expired)       return "credential has expired";
        if (r == Reason.NoExpirySet)   return "credential has no expiry set";
        if (r == Reason.NoKycBehindIt) return "credential has no KYC behind it";
        if (r == Reason.TierTooLow)    return "tier below the required minimum";
        if (r == Reason.SubTierTooLow) return "sub-tier below the required minimum";
        return "group not accepted for this asset";
    }
}
