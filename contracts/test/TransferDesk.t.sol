// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {TransferDesk} from "../src/TransferDesk.sol";
import {RefusalLedger} from "../src/RefusalLedger.sol";
import {CompliantAsset} from "../src/CompliantAsset.sol";
import {Eligibility} from "../src/Eligibility.sol";
import {Disclosure} from "../src/Disclosure.sol";
import {APassData} from "../src/ICleanverse.sol";

contract MockAPass2 {
    mapping(address => APassData) private _d;
    mapping(address => bool) private _has;
    function grant(address who, APassData memory d) external { _d[who] = d; _has[who] = true; }
    function revoke(address who) external { _has[who] = false; }
    function getAPassData(address who) external view returns (APassData memory) { return _d[who]; }
    function ownerOf(uint256 id) external view returns (address) {
        address who = address(uint160(id));
        require(_has[who], "ERC721: invalid token ID");
        return who;
    }
}

/// @notice The desk exists for one property: a refusal must still be on-chain after the
///         fact. Getting there cost something, and the first two tests are the pair that
///         proves it — `test_RefusalIsDurable` and `test_TheRevertingVariantLosesIt`.
///         They are the same refusal down two paths. Only the non-reverting one survives.
contract TransferDeskTest is Test {
    MockAPass2 apass;
    RefusalLedger ledger;
    TransferDesk desk;
    CompliantAsset asset;

    address issuer = address(0x1);
    address alice = address(0xA11CE);
    address bob = address(0xB0B);
    address mallory = address(0xBAD);

    function setUp() public {
        apass = new MockAPass2();
        ledger = new RefusalLedger();
        desk = new TransferDesk(address(ledger));

        _pass(alice, 20, true);
        _pass(bob, 20, true);

        Disclosure.Terms memory t;
        t.assetDescription = "Demo receivable";
        t.legalWrapper = "Demo SPV";
        t.waterfall = Disclosure.Waterfall.Secured;
        t.priceBasis = Disclosure.PriceBasis.NavPerUnit;
        t.transferable = true;

        Eligibility.Rules memory r;
        r.minTier = 10;
        r.requireKyc = true;
        r.groups = new bytes32[](0);

        asset = new CompliantAsset("Demo", "DEMO", 6, issuer, address(apass), t, r);
        vm.prank(issuer);
        asset.issue(alice, 1_000_000);

        vm.prank(alice);
        asset.approve(address(desk), type(uint256).max);
    }

    function _pass(address who, uint256 tier, bool kyc) internal {
        APassData memory d;
        d.status = 1;
        d.tier = tier;
        d.expirationTime = block.timestamp + 365 days;
        d.currentKycHash = kyc ? keccak256(abi.encode(who)) : bytes32(0);
        apass.grant(who, d);
    }

    // ------------------------------------------------------------------ the point

    /// @notice THE LOAD-BEARING TEST. Nothing moves, and the refusal is still there
    ///         afterwards. This is the property ACE does not have, by its own docs.
    function test_RefusalIsDurable() public {
        assertEq(ledger.total(), 0);

        vm.prank(alice);
        (bool moved, uint256 id) = desk.send(address(asset), mallory, 100);

        assertFalse(moved, "a refused transfer must report that nothing moved");
        assertEq(asset.balanceOf(mallory), 0, "no tokens should have moved");
        assertEq(ledger.total(), 1, "the refusal must persist");

        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Refused));
        assertEq(d.from, alice);
        assertEq(d.to, mallory);
        assertEq(d.amount, 100);
        assertTrue(d.selector != bytes4(0), "a refusal must carry evidence of by what");
        assertEq(d.attestor, address(desk));
    }

    /// @notice THE PRICE, MADE VISIBLE. The identical refusal down the reverting path
    ///         leaves nothing behind — the revert rolls the ledger write back with it.
    ///         Writing the record first does not save it. This is why `send` returns a
    ///         status instead of throwing, and the test exists so nobody "fixes" that
    ///         back into a revert without seeing what it costs.
    function test_TheRevertingVariantLosesIt() public {
        vm.prank(alice);
        vm.expectRevert();
        desk.sendOrRevert(address(asset), mallory, 100);

        assertEq(asset.balanceOf(mallory), 0, "nothing moved either way");
        assertEq(ledger.total(), 0, "and this time the evidence is gone");
    }

    /// @notice The hazard of the choice above, stated as a test rather than hidden in a
    ///         comment: a caller that ignores the return value learns nothing. Integrators
    ///         must check `moved`. `sendOrRevert` is there for those who would rather throw.
    function test_ACallerThatIgnoresTheReturnValueIsNotWarned() public {
        vm.prank(alice);
        desk.send(address(asset), mallory, 100); // return deliberately discarded

        assertEq(asset.balanceOf(mallory), 0, "the transfer silently did not happen");
        assertEq(uint256(ledger.get(0).outcome), uint256(RefusalLedger.Outcome.Refused));
    }

    function test_AllowIsAlsoRecorded() public {
        vm.prank(alice);
        (bool moved, uint256 id) = desk.send(address(asset), bob, 500);

        assertTrue(moved);
        assertEq(asset.balanceOf(bob), 500, "the transfer should have happened");
        assertEq(ledger.total(), 1);

        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Allowed));
        assertEq(d.selector, bytes4(0), "an allow must carry no selector");
    }

    function test_AllowedTransfersAlsoWorkThroughTheRevertingVariant() public {
        vm.prank(alice);
        desk.sendOrRevert(address(asset), bob, 500);

        assertEq(asset.balanceOf(bob), 500);
        assertEq(ledger.total(), 1, "a successful call keeps its record on either path");
    }

    /// @notice A short balance is NOT a gate decision. Recording it as `Refused` would
    ///         manufacture a false "compliance blocked me" claim.
    function test_ShortBalanceIsMechanicalNotCompliance() public {
        vm.prank(alice);
        (bool moved,) = desk.send(address(asset), bob, 999_999_999);
        assertFalse(moved);

        RefusalLedger.Decision memory d = ledger.get(0);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.RefusedMechanical));
        assertEq(d.selector, bytes4(0), "mechanical refusals carry no compliance selector");
    }

    /// @notice The same sender, one unit short versus genuinely revoked, must not land in
    ///         the same bucket — otherwise the tally an auditor reads is worthless.
    function test_MechanicalAndComplianceRefusalsAreCountedSeparately() public {
        vm.prank(alice);
        desk.send(address(asset), bob, 999_999_999); // short balance

        vm.prank(alice);
        desk.send(address(asset), mallory, 1); // recipient has no credential

        (uint256 allowed, uint256 refused, uint256 mechanical,) = ledger.tallyByAsset(address(asset));
        assertEq(allowed, 0);
        assertEq(refused, 1);
        assertEq(mechanical, 1);
    }

    // ------------------------------------------------------------------ ordering

    /// @notice If someone reorders record-then-act into act-then-record, an allowed
    ///         transfer that fails downstream would go unrecorded. Asserted by its
    ///         observable consequence: a sender with no credential at all still records.
    function test_RecordHappensBeforeTheTransferIsAttempted() public {
        apass.revoke(alice);           // sender becomes ineligible
        vm.prank(alice);
        (bool moved,) = desk.send(address(asset), bob, 1);

        assertFalse(moved);
        assertEq(ledger.total(), 1, "recorded even though the transfer could never run");
        assertEq(asset.balanceOf(bob), 0);
    }

    function test_EveryAttemptIsIndexedAgainstBothParties() public {
        vm.prank(alice);
        desk.send(address(asset), mallory, 1);

        assertEq(ledger.idsByParty(alice).length, 1);
        assertEq(ledger.idsByParty(mallory).length, 1);
        assertEq(ledger.idsByAsset(address(asset)).length, 1);
    }

    /// @notice The selector encodes WHICH rule refused, so "show me everything blocked
    ///         for the same reason" is answerable without trusting our prose.
    function test_RefusalsAreQueryableByTheRuleThatCausedThem() public {
        vm.prank(alice);
        desk.send(address(asset), mallory, 1);

        bytes4 sel = ledger.get(0).selector;
        assertEq(ledger.idsBySelector(sel).length, 1);

        vm.prank(alice);
        desk.send(address(asset), mallory, 2);
        assertEq(ledger.idsBySelector(sel).length, 2, "same rule, same selector");
    }

    // ------------------------------------------------------------------ attest

    function test_AttestRecordsWithoutMoving() public {
        uint256 before = asset.balanceOf(bob);
        (bool wouldMove,) = desk.attest(address(asset), alice, bob, 100);

        assertTrue(wouldMove);
        assertEq(asset.balanceOf(bob), before, "attest must not move anything");
        assertEq(ledger.total(), 1);
        assertEq(uint256(ledger.get(0).outcome), uint256(RefusalLedger.Outcome.Allowed));
    }

    /// @notice Attesting a refusal is the whole point of attest — it must not throw, or
    ///         it inherits the exact defect it exists to avoid.
    function test_AttestOnARefusalIsRecordedAndDoesNotThrow() public {
        (bool wouldMove, uint256 id) = desk.attest(address(asset), alice, mallory, 100);

        assertFalse(wouldMove);
        assertEq(ledger.total(), 1, "the refusal is on-chain");
        assertEq(uint256(ledger.get(id).outcome), uint256(RefusalLedger.Outcome.Refused));
    }

    function test_AttestNeedsNoApprovalAndNoBalance() public {
        // mallory has no pass, no tokens and has approved nothing. Attesting still works.
        (bool wouldMove,) = desk.attest(address(asset), mallory, bob, 1);
        assertFalse(wouldMove);
        assertEq(ledger.total(), 1);
    }

    // ------------------------------------------------------------------ safety

    function test_DeskHoldsNothingAndCannotMoveWithoutApproval() public {
        _pass(mallory, 20, true);
        vm.prank(issuer);
        asset.issue(mallory, 100);

        // mallory never approved the desk, so the transfer is ALLOWED by the gate and
        // then fails on allowance. That reverts, and takes its own record with it —
        // inherent, and the reason a refusal must not be signalled by reverting.
        vm.prank(mallory);
        vm.expectRevert();
        desk.send(address(asset), bob, 10);

        assertEq(asset.balanceOf(mallory), 100, "untouched");
        assertEq(asset.balanceOf(address(desk)), 0, "the desk never takes custody");
    }

    /// @notice alice approved the desk for an unlimited amount. That approval must be
    ///         unusable by anyone but alice.
    /// @dev The protection is structural rather than a check: `send` passes `msg.sender`
    ///      as the sender and there is no overload that accepts one. So a fully
    ///      credentialed mallory calling with alice's approval sitting there does not get
    ///      refused — mallory simply cannot name alice as the payer. The record proves it.
    function test_TheDeskCannotSpendOnSomeoneElsesBehalf() public {
        _pass(mallory, 20, true);

        vm.prank(mallory);
        (bool moved,) = desk.send(address(asset), mallory, 1000);

        assertFalse(moved, "mallory has no balance of their own");
        assertEq(asset.balanceOf(alice), 1_000_000, "alice's balance is untouched");
        assertEq(ledger.get(0).from, mallory, "the payer is always the caller, never a parameter");
        assertEq(
            uint256(ledger.get(0).outcome),
            uint256(RefusalLedger.Outcome.RefusedMechanical),
            "mallory was eligible and simply broke - not a compliance refusal"
        );
    }

    /// @notice `attest` DOES take an arbitrary `from`, so it must never move anything.
    function test_AttestCannotBeUsedToSpendAnApprovedBalance() public {
        vm.prank(mallory);
        desk.attest(address(asset), alice, mallory, 1000);

        assertEq(asset.balanceOf(alice), 1_000_000, "attest moves nothing, ever");
        assertEq(asset.balanceOf(mallory), 0);
    }

    function test_DeskRequiresALedger() public {
        vm.expectRevert(TransferDesk.ZeroAddress.selector);
        new TransferDesk(address(0));
    }

    function testFuzz_LedgerGrowsByExactlyOnePerAttempt(uint8 n) public {
        n = uint8(bound(n, 1, 12));
        for (uint256 i; i < n; ++i) {
            vm.prank(alice);
            desk.send(address(asset), i % 2 == 0 ? bob : mallory, 1);
        }
        assertEq(ledger.total(), n, "one record per attempt, allow or refuse");
    }
}
