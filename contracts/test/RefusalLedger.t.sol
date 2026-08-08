// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Test} from "forge-std/Test.sol";
import {RefusalLedger} from "../src/RefusalLedger.sol";

/// The tests that matter here are the ones protecting the ledger's integrity claims,
/// not its features. If any of these fail, nothing published from the ledger is
/// trustworthy.
contract RefusalLedgerTest is Test {
    RefusalLedger led;

    address constant ASSET = address(0xA55E7);
    address constant ALICE = address(0xA11CE);
    address constant BOB = address(0xB0B);
    address constant NOPASS = address(0xA1);

    bytes4 constant NO_APASS = 0xa6725971;            // NoAPass(address)
    bytes4 constant INSUFFICIENT = 0xe450d38c;        // ERC20InsufficientBalance(...)
    bytes4 constant COMPLIANCE_FAILED = 0x8a4e1859;   // ComplianceFailed(address)

    function setUp() public {
        led = new RefusalLedger();
    }

    // ------------------------------------------------------------ core writes

    function test_RecordsAnAllowWithNoSelector() public {
        uint256 id = led.record(
            ASSET, ALICE, BOB, 1e6, 10143, 51_139_511,
            RefusalLedger.Outcome.Allowed, bytes4(0)
        );
        RefusalLedger.Decision memory d = led.get(id);
        assertEq(uint8(d.outcome), uint8(RefusalLedger.Outcome.Allowed));
        assertEq(d.selector, bytes4(0));
        assertEq(d.attestor, address(this));
        assertEq(d.chainId, 10143);
        assertEq(d.blockSeen, 51_139_511);
    }

    function test_RecordsARefusalWithItsSelector() public {
        uint256 id = led.record(
            ASSET, ALICE, NOPASS, 1e6, 10143, 51_139_511,
            RefusalLedger.Outcome.Refused, NO_APASS
        );
        assertEq(led.get(id).selector, NO_APASS);
    }

    /// The whole point: a refusal is as recordable as an allow.
    function test_RefusalsAreRetrievableJustLikeAllows() public {
        led.record(ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.Allowed, bytes4(0));
        led.record(ASSET, ALICE, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, NO_APASS);
        (uint256 a, uint256 r, , ) = led.tallyByAsset(ASSET);
        assertEq(a, 1);
        assertEq(r, 1);
    }

    // ------------------------------------------------------------ evidence rules

    /// Without this a caller can write "refused" with no evidence of by what — the
    /// exact unfalsifiable claim this contract exists to prevent.
    function test_RevertsOnRefusalWithoutASelector() public {
        vm.expectRevert(RefusalLedger.SelectorMissingOnRefusal.selector);
        led.record(ASSET, ALICE, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, bytes4(0));
    }

    function test_RevertsOnAllowCarryingASelector() public {
        vm.expectRevert(RefusalLedger.SelectorOnAllow.selector);
        led.record(ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.Allowed, NO_APASS);
    }

    function test_RevertsOnUnsetOutcome() public {
        vm.expectRevert(RefusalLedger.OutcomeUnset.selector);
        led.record(ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.Unset, bytes4(0));
    }

    /// A mechanical refusal is NOT a gate decision. It may carry no selector, because
    /// the honest record of "we never funded the sender" has no compliance evidence.
    function test_MechanicalRefusalMayOmitSelector() public {
        uint256 id = led.record(
            ASSET, ALICE, BOB, 1e18, 10143, 1,
            RefusalLedger.Outcome.RefusedMechanical, INSUFFICIENT
        );
        assertEq(uint8(led.get(id).outcome), uint8(RefusalLedger.Outcome.RefusedMechanical));
        led.record(ASSET, ALICE, BOB, 1e18, 10143, 1,
            RefusalLedger.Outcome.RefusedMechanical, bytes4(0));
    }

    function test_NotObservableIsRecordable() public {
        uint256 id = led.record(
            ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.NotObservable, bytes4(0)
        );
        assertEq(uint8(led.get(id).outcome), uint8(RefusalLedger.Outcome.NotObservable));
    }

    // ------------------------------------------------------------ append-only

    /// THE core property. There is no function that can change a written record —
    /// asserted by re-reading after many subsequent writes.
    function test_RecordsAreImmutableOnceWritten() public {
        uint256 id = led.record(
            ASSET, ALICE, NOPASS, 42, 10143, 777, RefusalLedger.Outcome.Refused, NO_APASS
        );
        RefusalLedger.Decision memory before = led.get(id);

        for (uint256 i; i < 25; ++i) {
            led.record(ASSET, ALICE, BOB, i, 10143, 778, RefusalLedger.Outcome.Allowed, bytes4(0));
        }

        RefusalLedger.Decision memory after_ = led.get(id);
        assertEq(after_.amount, before.amount);
        assertEq(after_.selector, before.selector);
        assertEq(after_.blockSeen, before.blockSeen);
        assertEq(uint8(after_.outcome), uint8(before.outcome));
        assertEq(after_.attestor, before.attestor);
    }

    function test_IdsAreSequentialAndTotalMatches() public {
        for (uint256 i; i < 5; ++i) {
            assertEq(
                led.record(ASSET, ALICE, BOB, i, 10143, 1,
                    RefusalLedger.Outcome.Allowed, bytes4(0)),
                i
            );
        }
        assertEq(led.total(), 5);
    }

    // ------------------------------------------------------------ attestor

    /// A record is only as good as its attestor, so the attestor is part of the
    /// record. There is no allowlist to capture and no admin to trust.
    function test_AnyoneMayAttestAndIsAlwaysRecorded() public {
        address stranger = address(0xDECAF);
        vm.prank(stranger);
        uint256 id = led.record(
            ASSET, ALICE, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, NO_APASS
        );
        assertEq(led.get(id).attestor, stranger);
    }

    // ------------------------------------------------------------ indexes

    function test_IndexByAssetAndParty() public {
        led.record(ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.Allowed, bytes4(0));
        led.record(ASSET, BOB, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, NO_APASS);

        assertEq(led.idsByAsset(ASSET).length, 2);
        assertEq(led.idsByParty(ALICE).length, 1);
        assertEq(led.idsByParty(BOB).length, 2);       // sender once, recipient once
        assertEq(led.idsByParty(NOPASS).length, 1);
    }

    function test_SelfTransferIsNotDoubleIndexed() public {
        led.record(ASSET, ALICE, ALICE, 1, 10143, 1, RefusalLedger.Outcome.Allowed, bytes4(0));
        assertEq(led.idsByParty(ALICE).length, 1);
    }

    /// "Show me everything ever refused for having no credential."
    function test_IndexBySelector() public {
        led.record(ASSET, ALICE, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, NO_APASS);
        led.record(ASSET, BOB, NOPASS, 1, 10143, 1, RefusalLedger.Outcome.Refused, NO_APASS);
        led.record(ASSET, BOB, NOPASS, 1, 10143, 1,
            RefusalLedger.Outcome.Refused, COMPLIANCE_FAILED);

        assertEq(led.idsBySelector(NO_APASS).length, 2);
        assertEq(led.idsBySelector(COMPLIANCE_FAILED).length, 1);
        assertEq(led.idsBySelector(bytes4(0xdeadbeef)).length, 0);
    }

    function test_AllowsAreNotIndexedBySelector() public {
        led.record(ASSET, ALICE, BOB, 1, 10143, 1, RefusalLedger.Outcome.Allowed, bytes4(0));
        assertEq(led.idsBySelector(bytes4(0)).length, 0);
    }

    // ------------------------------------------------------------ paging

    /// Unbounded getters become uncallable as the ledger grows, which would make the
    /// evidence inaccessible — the exact failure this contract exists to avoid.
    function test_PagingIsBoundedAndComplete() public {
        for (uint256 i; i < 30; ++i) {
            led.record(ASSET, ALICE, BOB, i, 10143, 1,
                RefusalLedger.Outcome.Allowed, bytes4(0));
        }
        assertEq(led.page(0, 10).length, 10);
        assertEq(led.page(25, 10).length, 5);          // clamps at the end
        assertEq(led.page(30, 10).length, 0);          // past the end is empty
        assertEq(led.page(100, 10).length, 0);
        assertEq(led.page(0, 10)[3].amount, 3);
        assertEq(led.page(25, 10)[0].amount, 25);
    }

    // ------------------------------------------------------------ batch

    function test_BatchRecordsEveryRow() public {
        uint256 n = 4;
        address[] memory assets = new address[](n);
        address[] memory froms = new address[](n);
        address[] memory tos = new address[](n);
        uint256[] memory amts = new uint256[](n);
        RefusalLedger.Outcome[] memory outs = new RefusalLedger.Outcome[](n);
        bytes4[] memory sels = new bytes4[](n);

        for (uint256 i; i < n; ++i) {
            assets[i] = ASSET;
            froms[i] = ALICE;
            tos[i] = i % 2 == 0 ? BOB : NOPASS;
            amts[i] = i + 1;
            outs[i] = i % 2 == 0
                ? RefusalLedger.Outcome.Allowed
                : RefusalLedger.Outcome.Refused;
            sels[i] = i % 2 == 0 ? bytes4(0) : NO_APASS;
        }

        (uint256 first, uint256 count) =
            led.recordBatch(assets, froms, tos, amts, 10143, 51_139_511, outs, sels);
        assertEq(first, 0);
        assertEq(count, n);
        assertEq(led.total(), n);
        (uint256 a, uint256 r, , ) = led.tallyByAsset(ASSET);
        assertEq(a, 2);
        assertEq(r, 2);
    }

    function test_BatchRevertsOnEmpty() public {
        vm.expectRevert(RefusalLedger.EmptyBatch.selector);
        led.recordBatch(
            new address[](0), new address[](0), new address[](0), new uint256[](0),
            10143, 1, new RefusalLedger.Outcome[](0), new bytes4[](0)
        );
    }

    function test_BatchRevertsOnLengthMismatch() public {
        address[] memory a2 = new address[](2);
        vm.expectRevert("length mismatch");
        led.recordBatch(
            a2, new address[](1), new address[](2), new uint256[](2),
            10143, 1, new RefusalLedger.Outcome[](2), new bytes4[](2)
        );
    }

    function test_BatchRevertsAboveMax() public {
        uint256 n = led.MAX_BATCH() + 1;
        vm.expectRevert(
            abi.encodeWithSelector(RefusalLedger.BatchTooLarge.selector, n, led.MAX_BATCH())
        );
        led.recordBatch(
            new address[](n), new address[](n), new address[](n), new uint256[](n),
            10143, 1, new RefusalLedger.Outcome[](n), new bytes4[](n)
        );
    }

    /// One bad row must not silently land as a partial batch.
    function test_BatchIsAllOrNothing() public {
        uint256 n = 2;
        address[] memory assets = new address[](n);
        address[] memory froms = new address[](n);
        address[] memory tos = new address[](n);
        uint256[] memory amts = new uint256[](n);
        RefusalLedger.Outcome[] memory outs = new RefusalLedger.Outcome[](n);
        bytes4[] memory sels = new bytes4[](n);
        assets[0] = ASSET; assets[1] = ASSET;
        outs[0] = RefusalLedger.Outcome.Allowed;
        outs[1] = RefusalLedger.Outcome.Refused;   // refusal with no selector -> revert
        sels[1] = bytes4(0);

        vm.expectRevert(RefusalLedger.SelectorMissingOnRefusal.selector);
        led.recordBatch(assets, froms, tos, amts, 10143, 1, outs, sels);
        assertEq(led.total(), 0, "a failed batch left partial state behind");
    }

    // ------------------------------------------------------------ events

    function test_EmitsDecisionRecorded() public {
        vm.expectEmit(true, true, true, true);
        emit RefusalLedger.DecisionRecorded(
            0, ASSET, RefusalLedger.Outcome.Refused, NO_APASS,
            ALICE, NOPASS, 5, 10143, 900, address(this)
        );
        led.record(ASSET, ALICE, NOPASS, 5, 10143, 900,
            RefusalLedger.Outcome.Refused, NO_APASS);
    }

    // ------------------------------------------------------------ fuzz

    function testFuzz_AnyRefusalRoundTrips(
        address asset, address from, address to, uint256 amount,
        uint64 chainId, uint64 blockSeen, bytes4 selector
    ) public {
        vm.assume(selector != bytes4(0));
        uint256 id = led.record(
            asset, from, to, amount, chainId, blockSeen,
            RefusalLedger.Outcome.Refused, selector
        );
        RefusalLedger.Decision memory d = led.get(id);
        assertEq(d.asset, asset);
        assertEq(d.from, from);
        assertEq(d.to, to);
        assertEq(d.amount, amount);
        assertEq(d.chainId, chainId);
        assertEq(d.blockSeen, blockSeen);
        assertEq(d.selector, selector);
    }

    function testFuzz_PagingNeverRevertsOrOverruns(uint256 offset, uint256 limit) public {
        limit = bound(limit, 0, 50);
        offset = bound(offset, 0, 200);
        for (uint256 i; i < 12; ++i) {
            led.record(ASSET, ALICE, BOB, i, 10143, 1,
                RefusalLedger.Outcome.Allowed, bytes4(0));
        }
        RefusalLedger.Decision[] memory out = led.page(offset, limit);
        assertLe(out.length, limit);
        if (offset < 12) assertLe(out.length, 12 - offset);
        else assertEq(out.length, 0);
    }
}
