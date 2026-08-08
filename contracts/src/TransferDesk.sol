// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {CompliantAsset} from "./CompliantAsset.sol";
import {Eligibility} from "./Eligibility.sol";
import {RefusalLedger} from "./RefusalLedger.sol";

/// @title TransferDesk — the piece that makes a refusal survive.
///
/// @notice A revert erases its own evidence. `CompliantAsset` emits `TransferRefused`
///         before reverting, but the revert discards the event, so the refusal exists
///         for exactly as long as the failed call and is then gone.
///
///         That is not unique to us. Chainlink's ACE documentation states it indexes
///         only successful transactions, because the event it depends on is "only
///         persisted on-chain when the transaction succeeds". The whole category can
///         prove what it permitted and nothing about what it stopped.
///
/// @dev    THE THING THAT COSTS SOMETHING, STATED PLAINLY:
///
///         Writing the record before attempting the transfer does NOT make it durable.
///         A revert rolls back the entire transaction, including any state written
///         earlier in the same call. We built it that way first, and the test caught it.
///
///         There is exactly one way for a refusal to persist: **the refusing
///         transaction must succeed.** So `send` does not revert when a transfer is
///         refused. It records the refusal, moves nothing, and returns `false`.
///
///         That is a real ergonomic cost and callers must not be surprised by it:
///
///           - `send` returns `(bool moved, uint256 recordId)`. **Check `moved`.**
///             A caller that ignores the return value will believe a refused transfer
///             succeeded. `sendOrRevert` exists for callers who want the usual
///             fail-loudly behaviour and are willing to give up the durable record.
///           - Nothing moves unless `moved` is true. The gate is never weakened —
///             only the failure signalling changes.
///
///         Durability and reverting are mutually exclusive on the EVM. Every system in
///         this category has quietly chosen reverting. We chose durability, and say so.
///
///         The desk holds no funds and has no privileges. It moves tokens with the
///         caller's own allowance, so it can never touch anything a holder has not
///         explicitly approved, and there is nothing here for an admin to seize.
contract TransferDesk {
    RefusalLedger public immutable ledger;

    /// @param moved whether tokens actually moved
    /// @param recordId ledger index — the durable evidence, whichever way it went
    event Attempted(
        address indexed asset,
        address indexed from,
        address indexed to,
        uint256 amount,
        bool moved,
        uint256 recordId
    );

    error Refused(address failingParty, Eligibility.Reason reason, string explanation);
    error ZeroAddress();

    constructor(address ledger_) {
        if (ledger_ == address(0)) revert ZeroAddress();
        ledger = RefusalLedger(ledger_);
    }

    /// @notice Send through the desk. **Does not revert on refusal** — that is the point.
    /// @return moved true if tokens moved. **Callers must check this.**
    /// @return recordId ledger index of the decision, allow or refuse.
    function send(address asset, address to, uint256 amount)
        external
        returns (bool moved, uint256 recordId)
    {
        return _run(asset, msg.sender, to, amount);
    }

    /// @notice For callers who want a revert on refusal and accept losing the record.
    /// @dev Provided so the durable path is a deliberate choice rather than the only
    ///      option. The revert rolls the ledger write back — that is inherent, not a
    ///      bug, and the reason `send` exists.
    function sendOrRevert(address asset, address to, uint256 amount) external {
        (bool moved,) = _run(asset, msg.sender, to, amount);
        if (!moved) {
            (, address failing, Eligibility.Reason reason) =
                CompliantAsset(asset).checkTransfer(msg.sender, to, amount);
            revert Refused(failing, reason, Eligibility.describe(reason));
        }
    }

    /// @notice Record what would happen, without moving anything. Never reverts.
    /// @dev For a venue that wants the evidence trail without executing — the honest
    ///      way to answer "would you have let this through?" and prove the answer later.
    function attest(address asset, address from, address to, uint256 amount)
        external
        returns (bool wouldMove, uint256 recordId)
    {
        (bool allowed,, Eligibility.Reason reason) =
            CompliantAsset(asset).checkTransfer(from, to, amount);
        recordId = _write(asset, from, to, amount, allowed, reason);
        emit Attempted(asset, from, to, amount, false, recordId);
        return (allowed, recordId);
    }

    // ----------------------------------------------------------------- internal

    function _run(address asset, address from, address to, uint256 amount)
        internal
        returns (bool moved, uint256 recordId)
    {
        // 1. ASK — view only.
        (bool allowed,, Eligibility.Reason reason) =
            CompliantAsset(asset).checkTransfer(from, to, amount);

        // 2. RECORD — and crucially, do not revert afterwards, or this is undone.
        recordId = _write(asset, from, to, amount, allowed, reason);

        // 3. ACT — only if allowed. On refusal the transaction still succeeds, which
        //    is precisely what keeps the record alive.
        if (allowed) {
            CompliantAsset(asset).transferFrom(from, to, amount);
            moved = true;
        }

        emit Attempted(asset, from, to, amount, moved, recordId);
    }

    function _write(
        address asset,
        address from,
        address to,
        uint256 amount,
        bool allowed,
        Eligibility.Reason reason
    ) internal returns (uint256) {
        RefusalLedger.Outcome outcome;
        bytes4 selector;

        if (allowed) {
            outcome = RefusalLedger.Outcome.Allowed;
            selector = bytes4(0); // the ledger rejects an allow carrying a selector
        } else {
            (outcome, selector) = _classify(asset, from, amount, reason);
        }

        return ledger.record(
            asset, from, to, amount, uint64(block.chainid), uint64(block.number), outcome, selector
        );
    }

    /// @dev A short balance is not a gate decision. Recording it as `Refused` would
    ///      manufacture a false "compliance blocked me" claim, and those are exactly
    ///      what this ledger exists to make impossible. `checkTransfer` collapses
    ///      several non-gate failures onto `NoCredential`, so re-derive which it was.
    function _classify(address asset, address from, uint256 amount, Eligibility.Reason reason)
        internal
        view
        returns (RefusalLedger.Outcome, bytes4)
    {
        if (reason == Eligibility.Reason.NoCredential) {
            if (CompliantAsset(asset).balanceOf(from) < amount) {
                return (RefusalLedger.Outcome.RefusedMechanical, bytes4(0));
            }
        }
        // Selector encodes WHICH rule refused ("RFN" + reason ordinal), so the record is
        // checkable against the reason rather than against our prose description of it.
        return (RefusalLedger.Outcome.Refused, bytes4(uint32(uint8(reason)) | 0x52464e00));
    }
}
