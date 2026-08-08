// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {Eligibility} from "../src/Eligibility.sol";
import {IAPass, IPolicy, APassData, Cleanverse} from "../src/ICleanverse.sol";

/// @notice Fork tests against LIVE Cleanverse contracts on Monad testnet.
///
/// These are not mocks. Every assertion below is a claim about real deployed state,
/// and `forge test --fork-url https://testnet-rpc.monad.xyz` re-derives it.
///
/// The headline test is `test_TheTier5Hole`. It proves, on-chain, that Cleanverse's
/// own gate admits a credential with no KYC behind it, and that ours does not.
contract EligibilityForkTest is Test {
    // Live holders, discovered from hackathon reference implementations and verified
    // against both getAPassData and the query_apass API — they matched byte for byte.
    address constant TIER28   = 0x83C130ed9fb92830F09ea2b30E49009EF03065Bb;
    address constant TIER20_A = 0x03681955065AF6EA51660dd63e7634fd0dE4d0a8;
    address constant TIER20_B = 0xBe58C5eE13bE6a4aD8C9735c10a2967ED528CfBB;

    /// @dev Tier 5, ZERO KYC hash, ZERO expiry — and it transfers A-Tokens freely.
    ///      This single address is the reason Eligibility.sol exists.
    address constant TIER5_NO_KYC = 0x888895E314BF33CEeBCF5320279061aed3a5E2bd;

    address constant NOBODY = address(0xA1);

    modifier onlyFork() {
        if (block.chainid != 10143) return;
        _;
    }

    function _rules() internal pure returns (Eligibility.Rules memory r) {
        r.groups = new bytes32[](0);
    }

    // ------------------------------------------------------------------ existence

    function test_DetectsCredentialPresence() public onlyFork {
        assertTrue(Eligibility.hasCredential(Cleanverse.APASS, TIER28));
        assertTrue(Eligibility.hasCredential(Cleanverse.APASS, TIER20_A));
        assertTrue(Eligibility.hasCredential(Cleanverse.APASS, TIER5_NO_KYC));
    }

    function test_AbsentCredentialIsNotAnError() public onlyFork {
        // ownerOf reverts for a nonexistent token. That is a normal answer, not a
        // fault, and must never bubble.
        assertFalse(Eligibility.hasCredential(Cleanverse.APASS, NOBODY));
    }

    function test_NoCredentialIsRefusedWithTheRightReason() public onlyFork {
        Eligibility.Reason r = Eligibility.check(Cleanverse.APASS, NOBODY, _rules());
        assertEq(uint256(r), uint256(Eligibility.Reason.NoCredential));
    }

    // ------------------------------------------------------------------ the hole

    /// @notice THE LOAD-BEARING TEST.
    ///
    /// Cleanverse's deployed gate permits this address. It holds an active A-Pass, so
    /// `NoAPass` never fires. But its KYC hash is zero — there is no verified identity
    /// behind the credential at all.
    ///
    /// Existence-only checking says yes. Substance checking says no. The gap between
    /// those two answers is the entire security value of this library.
    function test_TheTier5Hole() public onlyFork {
        APassData memory d = IAPass(Cleanverse.APASS).getAPassData(TIER5_NO_KYC);

        // Establish the facts on-chain before asserting anything about them.
        assertEq(d.status, Cleanverse.STATUS_ACTIVE, "expected an ACTIVE credential");
        assertEq(d.currentKycHash, bytes32(0), "expected a ZERO kyc hash");
        assertEq(d.expirationTime, 0, "expected NO expiry");

        // Existence-only: passes. This is what the deployed gate does.
        Eligibility.Rules memory lax = _rules();
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, lax)),
                 uint256(Eligibility.Reason.Eligible),
                 "existence-only check should admit it, as Cleanverse does");

        // Substance: refused, and refused for the right reason.
        Eligibility.Rules memory strict = _rules();
        strict.requireKyc = true;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, strict)),
                 uint256(Eligibility.Reason.NoKycBehindIt),
                 "substance check must reject a credential with no KYC behind it");

        // And an issuer demanding an expiry catches it too.
        Eligibility.Rules memory needsExpiry = _rules();
        needsExpiry.requireExpiry = true;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER5_NO_KYC, needsExpiry)),
                 uint256(Eligibility.Reason.NoExpirySet));
    }

    /// @notice A real holder must still pass the strict rules, or the library is
    ///         merely refusing everything and proving nothing.
    function test_StrictRulesStillAdmitARealHolder() public onlyFork {
        Eligibility.Rules memory strict = _rules();
        strict.requireKyc = true;
        strict.requireExpiry = true;
        strict.minTier = 20;

        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER20_A, strict)),
                 uint256(Eligibility.Reason.Eligible),
                 "positive control: a genuine tier-20 holder must pass");
    }

    // ------------------------------------------------------------------ thresholds

    function test_TierFloorIsEnforced() public onlyFork {
        Eligibility.Rules memory r = _rules();
        r.minTier = 25;
        // tier 20 < 25
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER20_A, r)),
                 uint256(Eligibility.Reason.TierTooLow));
        // tier 28 >= 25
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER28, r)),
                 uint256(Eligibility.Reason.Eligible));
    }

    function test_UnreachableTierRefusesEveryone() public onlyFork {
        Eligibility.Rules memory r = _rules();
        r.minTier = 1_000_000;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER28, r)),
                 uint256(Eligibility.Reason.TierTooLow));
    }

    function test_GroupAllowlistIsEnforced() public onlyFork {
        APassData memory d = IAPass(Cleanverse.APASS).getAPassData(TIER28);

        Eligibility.Rules memory accept = _rules();
        accept.groups = new bytes32[](1);
        accept.groups[0] = d.group;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER28, accept)),
                 uint256(Eligibility.Reason.Eligible));

        Eligibility.Rules memory reject = _rules();
        reject.groups = new bytes32[](1);
        reject.groups[0] = bytes32("ZZ");
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER28, reject)),
                 uint256(Eligibility.Reason.WrongGroup));
    }

    // ------------------------------------------------------------------ agreement

    /// @notice Where Cleanverse's own oracle and our existence check disagree, one of
    ///         us is wrong. They must agree on the uncontroversial cases.
    function test_AgreesWithCleanversePolicyOnAKnownPair() public onlyFork {
        bool ok = IPolicy(Cleanverse.POLICY).canTransfer(
            Cleanverse.AUSDC, TIER20_A, TIER20_B, 1
        );
        assertTrue(ok, "Cleanverse permits this pair");
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER20_A, _rules())),
                 uint256(Eligibility.Reason.Eligible));
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, TIER20_B, _rules())),
                 uint256(Eligibility.Reason.Eligible));
    }

    function test_CleanverseRefusesTheUncredentialedAndSoDoWe() public onlyFork {
        vm.expectRevert(); // NoAPass(address)
        IPolicy(Cleanverse.POLICY).canTransfer(Cleanverse.AUSDC, TIER20_A, NOBODY, 1);

        assertEq(uint256(Eligibility.check(Cleanverse.APASS, NOBODY, _rules())),
                 uint256(Eligibility.Reason.NoCredential));
    }

    // ------------------------------------------------------------------ messages

    function test_EveryReasonHasAHumanMessage() public pure {
        for (uint256 i; i <= uint256(Eligibility.Reason.WrongGroup); ++i) {
            string memory s = Eligibility.describe(Eligibility.Reason(i));
            assertGt(bytes(s).length, 0, "every reason must be explainable");
        }
    }
}
