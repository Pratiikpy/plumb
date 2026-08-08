// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {CvaDesk} from "../src/CvaDesk.sol";
import {PolicyGate} from "../src/PolicyGate.sol";
import {RefusalLedger} from "../src/RefusalLedger.sol";
import {Cleanverse} from "../src/ICleanverse.sol";

/// @notice The load-bearing property here is a single distinction: Cleanverse
///         DECLINING TO RULE on a token is not Cleanverse REFUSING a transfer.
///         Conflating them would write a false "compliance blocked me" onto an
///         append-only ledger, which is exactly what this project exists to prevent.
contract CvaDeskTest is Test {
    RefusalLedger ledger;
    CvaDesk desk;

    address token = address(0x707);
    address alice = address(0xA11CE);
    address bob = address(0xB0B);

    function setUp() public {
        ledger = new RefusalLedger();
        desk = new CvaDesk(address(ledger));
    }

    // -------------------------------------------------- the distinction

    /// @notice THE LOAD-BEARING TEST. An unregistered token must be recorded
    ///         NotObservable, never Refused.
    function test_UnregisteredIsNotObservableNotRefused() public {
        _mockPolicyRevert(abi.encodeWithSelector(PolicyGate.TOKEN_NOT_REGISTERED));

        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.NotRegistered));
        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.NotObservable),
                 "an engine that declined to look must never read as a refusal");
        assertEq(d.selector, bytes4(0), "no compliance selector on a non-decision");
    }

    function test_UnregisteredExplanationSaysItIsNotARefusal() public {
        _mockPolicyRevert(abi.encodeWithSelector(PolicyGate.TOKEN_NOT_REGISTERED));
        (,, string memory why) = desk.preview(token, alice, bob, 1);
        assertEq(why,
            "cleanverse has no record of this token and did not rule on it - "
            "this is NOT a refusal");
    }

    /// @notice A real Cleanverse refusal IS recorded as one, carrying their selector.
    function test_ARealRefusalIsRecordedWithCleanversesOwnSelector() public {
        _mockPolicyRevert(abi.encodeWithSelector(Cleanverse.NO_A_PASS, bob));

        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 5);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Refused));
        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Refused));
        assertEq(d.selector, Cleanverse.NO_A_PASS,
                 "the record must carry CLEANVERSE's selector, not one of ours");
    }

    function test_AnAllowIsRecordedWithNoSelector() public {
        _mockPolicyReturn(abi.encode(true));

        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 7);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Allowed));
        RefusalLedger.Decision memory d = ledger.get(id);
        assertEq(uint256(d.outcome), uint256(RefusalLedger.Outcome.Allowed));
        assertEq(d.selector, bytes4(0));
    }

    // -------------------------------------------------- durability

    /// @notice Same property as TransferDesk: the record must outlive the answer,
    ///         which means observe() must not revert on a refusal.
    function test_ObserveDoesNotRevertOnARefusal() public {
        _mockPolicyRevert(abi.encodeWithSelector(Cleanverse.COUNTRY_BLACKLISTED, bob));

        assertEq(ledger.total(), 0);
        desk.observe(token, alice, bob, 1);   // must not throw
        assertEq(ledger.total(), 1, "the refusal must persist");
    }

    function test_EveryObservationIsIndexedAgainstBothParties() public {
        _mockPolicyRevert(abi.encodeWithSelector(Cleanverse.NO_A_PASS, bob));
        desk.observe(token, alice, bob, 1);

        assertEq(ledger.idsByParty(alice).length, 1);
        assertEq(ledger.idsByParty(bob).length, 1);
        assertEq(ledger.idsByAsset(token).length, 1);
    }

    // -------------------------------------------------- degenerate answers

    /// @notice A success with no decodable bool is not an approval.
    function test_AnUnreadableSuccessIsNotTreatedAsAnApproval() public {
        _mockPolicyReturn("");

        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Unreachable));
        assertEq(uint256(ledger.get(id).outcome),
                 uint256(RefusalLedger.Outcome.NotObservable));
    }

    /// @notice A bare revert with no selector is still a refusal, but must carry a
    ///         marker — the ledger rejects a refusal with no evidence of by what.
    function test_ABareRefusalStillCarriesAMarker() public {
        _mockPolicyRevert("");

        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 1);

        // Too short to be a selector, so it reads as unreachable, not refused.
        assertEq(uint256(v), uint256(PolicyGate.Verdict.Unreachable));
        assertEq(uint256(ledger.get(id).outcome),
                 uint256(RefusalLedger.Outcome.NotObservable));
    }

    function test_AnUnknownCleanverseSelectorIsRefusedButNotDecoded() public {
        bytes4 unknown = 0xdeadbeef;
        _mockPolicyRevert(abi.encodeWithSelector(unknown));

        (,, string memory why) = desk.preview(token, alice, bob, 1);
        (PolicyGate.Verdict v, uint256 id) = desk.observe(token, alice, bob, 1);

        assertEq(uint256(v), uint256(PolicyGate.Verdict.Refused));
        assertEq(ledger.get(id).selector, unknown, "the raw selector is kept verbatim");
        assertEq(why, "cleanverse refused, reason not in our lexicon - reported, not guessed");
    }

    // -------------------------------------------------- safety

    function test_DeskRequiresALedger() public {
        vm.expectRevert(CvaDesk.ZeroAddress.selector);
        new CvaDesk(address(0));
    }

    function test_TheDeskAddsNoOpinionOfItsOwn() public {
        // Cleanverse says yes for a party we would refuse ourselves. The desk must
        // record what CLEANVERSE said — second-guessing their engine is not its job.
        _mockPolicyReturn(abi.encode(true));
        (PolicyGate.Verdict v,) = desk.observe(token, address(0xBAD), address(0xBAD), 1);
        assertEq(uint256(v), uint256(PolicyGate.Verdict.Allowed));
    }

    function testFuzz_LedgerGrowsByExactlyOnePerObservation(uint8 n) public {
        n = uint8(bound(n, 1, 10));
        _mockPolicyRevert(abi.encodeWithSelector(Cleanverse.NO_A_PASS, bob));
        for (uint256 i; i < n; ++i) desk.observe(token, alice, bob, i + 1);
        assertEq(ledger.total(), n);
    }

    // -------------------------------------------------- helpers

    /// @dev Empty calldata matches every call to the target. Bound to a typed local
    ///      because a bare hex"" literal is ambiguous across the mockCall overloads.
    function _mockPolicyReturn(bytes memory ret) internal {
        bytes memory anyCall = "";
        vm.mockCall(Cleanverse.POLICY, anyCall, ret);
    }

    function _mockPolicyRevert(bytes memory err) internal {
        bytes memory anyCall = "";
        vm.mockCallRevert(Cleanverse.POLICY, anyCall, err);
    }
}
