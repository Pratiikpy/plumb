// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Eligibility} from "./Eligibility.sol";
import {Cleanverse} from "./ICleanverse.sol";

/// @title PolicyGate — consult Cleanverse's OWN policy engine, and know when it
///        has not answered.
///
/// @notice `Eligibility` reads the A-Pass registry and applies the issuer's stated
///         rules. That is our reading of the credential. This library asks the other
///         question: **what does Cleanverse itself say?**
///
///         `Policy.canTransfer(token, from, to, amount)` is the engine every real
///         A-Token routes its transfers through. It is public, free and
///         uncredentialed, and it reverts with a TYPED error naming the failure
///         rather than returning a bare false.
///
/// @dev    THE DISTINCTION THIS LIBRARY EXISTS FOR:
///
///         The engine only rules on tokens it has a record of. For anything else it
///         reverts `TokenNotRegistered()` (`0x259ba1ad`) — **regardless of the
///         parties**. So that revert is a statement about the TOKEN'S REGISTRATION
///         and not about anybody's eligibility.
///
///         Collapsing the two would be the worst error available here: an
///         unregistered token would be reported as non-compliant, when in truth the
///         engine simply declined to look. `Verdict.NotRegistered` is therefore a
///         first-class outcome, separate from `Refused`, everywhere it appears.
///
///         Measured on Monad testnet, 2026-08-06 — a third party cannot make this
///         engine rule on a token it deployed itself:
///           - `isTokenRegistered(ourAsset)` returns false
///           - the Policy contract exposes NO registration function; every candidate
///             selector reverts with empty returndata
///           - a wrapper contract cannot hold a registered A-Token either, because
///             it has no A-Pass (`NoAPass(address)`), and the registry exposes no
///             mint path
///
///         So this library is written to be useful to the assets that ARE
///         registered, not to smuggle our own token past a gate that will not open.
library PolicyGate {
    enum Verdict {
        Allowed,        // 0 — Cleanverse permits this transfer
        Refused,        // 1 — Cleanverse refuses it, and named a reason
        NotRegistered,  // 2 — the engine has no record of the token. NOT a refusal.
        Unreachable     // 3 — the call itself failed to produce an answer
    }

    /// @notice Ask Cleanverse. Never reverts — a caller needs the answer, not a throw.
    /// @return verdict what Cleanverse said, with `NotRegistered` kept distinct
    /// @return selector the raw 4-byte error, zero when allowed. Kept RAW so the
    ///         record is checkable against the chain rather than against our decoding.
    function consult(address token, address from, address to, uint256 amount)
        internal
        view
        returns (Verdict verdict, bytes4 selector)
    {
        (bool ok, bytes memory ret) = Cleanverse.POLICY.staticcall(
            abi.encodeWithSignature(
                "canTransfer(address,address,address,uint256)", token, from, to, amount
            )
        );

        if (ok) {
            // A bare success with no decodable bool is not an approval. Treat an
            // unreadable answer as unreachable rather than as a yes.
            if (ret.length < 32) return (Verdict.Unreachable, bytes4(0));
            return (abi.decode(ret, (bool))
                ? (Verdict.Allowed, bytes4(0))
                : (Verdict.Refused, bytes4(0)));
        }

        if (ret.length < 4) return (Verdict.Unreachable, bytes4(0));
        selector = bytes4(ret);

        if (selector == TOKEN_NOT_REGISTERED) return (Verdict.NotRegistered, selector);
        return (Verdict.Refused, selector);
    }

    /// @notice Is Cleanverse's engine willing to rule on this token at all?
    /// @dev Worth asking BEFORE relying on a verdict, so a caller can tell
    ///      "Cleanverse approved it" from "Cleanverse was never consulted".
    function isRegistered(address token) internal view returns (bool) {
        (bool ok, bytes memory ret) = Cleanverse.POLICY.staticcall(
            abi.encodeWithSignature("isTokenRegistered(address)", token)
        );
        if (!ok || ret.length < 32) return false;
        return abi.decode(ret, (bool));
    }

    bytes4 internal constant TOKEN_NOT_REGISTERED = 0x259ba1ad; // TokenNotRegistered()

    /// @notice Plain-language reading, on-chain, so a reader needs no decoder.
    function describe(Verdict v, bytes4 selector) internal pure returns (string memory) {
        if (v == Verdict.Allowed) return "cleanverse permits this transfer";
        if (v == Verdict.NotRegistered) {
            return "cleanverse has no record of this token and did not rule on it - "
                   "this is NOT a refusal";
        }
        if (v == Verdict.Unreachable) return "cleanverse gave no decodable answer";
        if (selector == Cleanverse.NO_A_PASS) return "cleanverse: a party holds no A-Pass";
        if (selector == Cleanverse.COUNTRY_BLACKLISTED) {
            return "cleanverse: blocked by a jurisdiction rule";
        }
        if (selector == Cleanverse.COMPLIANCE_FAILED) {
            return "cleanverse: failed the token's compliance rule set";
        }
        if (selector == Cleanverse.TOKEN_IS_PAUSED) return "cleanverse: the token is paused";
        return "cleanverse refused, reason not in our lexicon - reported, not guessed";
    }

    /// @notice Map a Cleanverse refusal onto our own reason enum where the meaning is
    ///         unambiguous.
    /// @dev Deliberately conservative. An unrecognised Cleanverse selector maps to
    ///      `NoCredential` ONLY as a placeholder for "refused, cause unknown to us",
    ///      and `describe` above says so in words rather than implying we decoded it.
    ///      Guessing a specific rule from an unknown selector would put a reason on
    ///      the record that Cleanverse never gave.
    function toReason(bytes4 selector) internal pure returns (Eligibility.Reason) {
        if (selector == Cleanverse.NO_A_PASS) return Eligibility.Reason.NoCredential;
        if (selector == Cleanverse.COMPLIANCE_FAILED) return Eligibility.Reason.WrongGroup;
        if (selector == Cleanverse.COUNTRY_BLACKLISTED) return Eligibility.Reason.WrongGroup;
        return Eligibility.Reason.NoCredential;
    }
}
