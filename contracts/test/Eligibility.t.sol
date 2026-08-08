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

    /// @dev Was tier 5 with a ZERO KYC hash and ZERO expiry, transferring A-Tokens
    ///      freely — the address that is the reason Eligibility.sol exists. Its KYC
    ///      hash has since been edited on chain to `0x01` padded; tier and expiry are
    ///      unchanged. Kept as a scan candidate, no longer trusted as the fixture.
    address constant TIER5_NO_KYC = 0x888895E314BF33CEeBCF5320279061aed3a5E2bd;

    address constant NOBODY = address(0xA1);

    /// @dev Skips VISIBLY when there is no fork. The previous version was
    ///      `if (block.chainid != 10143) return;`, which made every test in this
    ///      file return early and be recorded by forge as PASS. Off-fork the gate
    ///      therefore reported 11 green tests that executed nothing at all — a
    ///      vacuous pass, which is worse than a skip because it looks like cover.
    ///      `vm.skip` makes the absence show up in the output, and `run.sh test`
    ///      treats a skip here as a gap and fails.
    modifier onlyFork() {
        vm.skip(block.chainid != 10143);
        _;
    }

    /// @dev The address this file used as "the hole" had its `currentKycHash`
    ///      edited on chain from zero to `0x01` padded, so the fixture is
    ///      discovered rather than named. See ForkMonad.t.sol for the full note.
    ///      Both candidates are addresses read on chain; none is invented.
    function zeroKycHolder() internal view returns (address) {
        address[2] memory c = [
            0x7f7098632b0258Af07e527015D65e6bc743f4CF5,
            TIER5_NO_KYC
        ];
        for (uint256 i = 0; i < c.length; i++) {
            APassData memory d = IAPass(Cleanverse.APASS).getAPassData(c[i]);
            if (d.status == Cleanverse.STATUS_ACTIVE && d.currentKycHash == bytes32(0)) {
                return c[i];
            }
        }
        revert(
            "no live zero-KYC credential remains: the hole may be closed. Re-verify "
            "and re-date the published finding rather than deleting this assertion."
        );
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
        address hole = zeroKycHolder();
        APassData memory d = IAPass(Cleanverse.APASS).getAPassData(hole);

        // Establish the facts on-chain before asserting anything about them.
        assertEq(d.status, Cleanverse.STATUS_ACTIVE, "expected an ACTIVE credential");
        assertEq(d.currentKycHash, bytes32(0), "expected a ZERO kyc hash");
        assertEq(d.expirationTime, 0, "expected NO expiry");

        // Existence-only: passes. This is what the deployed gate does.
        Eligibility.Rules memory lax = _rules();
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, hole, lax)),
                 uint256(Eligibility.Reason.Eligible),
                 "existence-only check should admit it, as Cleanverse does");

        // Substance: refused, and refused for the right reason.
        Eligibility.Rules memory strict = _rules();
        strict.requireKyc = true;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, hole, strict)),
                 uint256(Eligibility.Reason.NoKycBehindIt),
                 "substance check must reject a credential with no KYC behind it");

        // And an issuer demanding an expiry catches it too.
        Eligibility.Rules memory needsExpiry = _rules();
        needsExpiry.requireExpiry = true;
        assertEq(uint256(Eligibility.check(Cleanverse.APASS, hole, needsExpiry)),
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
