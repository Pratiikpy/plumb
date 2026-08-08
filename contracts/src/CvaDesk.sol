// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {PolicyGate} from "./PolicyGate.sol";
import {RefusalLedger} from "./RefusalLedger.sol";
import {Eligibility} from "./Eligibility.sol";

/// @title CvaDesk — durable refusals for Cleanverse's OWN registered assets.
///
/// @notice `TransferDesk` gives our asset a refusal that survives. This gives the
///         same thing to **any A-Token Cleanverse has already registered** — the
///         assets that actually route through their Policy engine today.
///
///         That is the CVA integration available to a third party. We cannot register
///         a token of our own (measured: `Policy.canTransfer` returns
///         `TokenNotRegistered()` for it, and the Policy contract exposes no
///         registration function at all), and we cannot wrap a registered one either
///         (a wrapper contract holds no A-Pass, so it cannot receive the token). What
///         we CAN do is make Cleanverse's engine produce evidence that outlives the
///         call — which is precisely the thing their stack cannot currently do.
///
/// @dev    HOW THIS DIFFERS FROM `TransferDesk`:
///
///         `TransferDesk` gates on OUR reading of the credential (`Eligibility`).
///         `CvaDesk` gates on CLEANVERSE'S OWN VERDICT (`Policy.canTransfer`) and
///         records that. It adds no opinion of its own. The point is not to
///         second-guess their engine — it is to keep what their engine said.
///
///         THE LINE THIS CONTRACT DOES NOT CROSS:
///
///         `NotRegistered` is never recorded as a refusal. The engine declining to
///         look at a token is not the engine blocking a transfer, and conflating them
///         would put a false "compliance blocked me" on an immutable ledger. It is
///         recorded as `NotObservable`, which is the honest outcome and already exists
///         in the ledger for exactly this shape of answer.
///
///         Like `TransferDesk`, `observe` DOES NOT REVERT on a refusal — a revert
///         would roll back the very record it exists to write.
contract CvaDesk {
    RefusalLedger public immutable ledger;

    /// @param verdict what Cleanverse said
    /// @param recordId the durable evidence, whichever way it went
    event Consulted(
        address indexed token,
        address indexed from,
        address indexed to,
        uint256 amount,
        PolicyGate.Verdict verdict,
        bytes4 selector,
        uint256 recordId
    );

    error ZeroAddress();

    constructor(address ledger_) {
        if (ledger_ == address(0)) revert ZeroAddress();
        ledger = RefusalLedger(ledger_);
    }

    /// @notice Ask Cleanverse about a transfer and write the answer down permanently.
    /// @dev Read-only against Cleanverse; the only state written is our own ledger.
    ///      Never reverts, because the record must survive a refusal.
    /// @return verdict what Cleanverse said, with `NotRegistered` kept distinct
    /// @return recordId where the answer is now permanently stored
    function observe(address token, address from, address to, uint256 amount)
        external
        returns (PolicyGate.Verdict verdict, uint256 recordId)
    {
        bytes4 selector;
        (verdict, selector) = PolicyGate.consult(token, from, to, amount);

        RefusalLedger.Outcome outcome;
        bytes4 recorded = selector;

        if (verdict == PolicyGate.Verdict.Allowed) {
            outcome = RefusalLedger.Outcome.Allowed;
            recorded = bytes4(0); // the ledger rejects an allow carrying a selector
        } else if (verdict == PolicyGate.Verdict.Refused) {
            outcome = RefusalLedger.Outcome.Refused;
            // A refusal must carry evidence of by what. Cleanverse always returns a
            // typed error, but if one ever came back bare, fall back to the marker for
            // "refused, cause not stated" rather than writing a zero the ledger rejects.
            if (recorded == bytes4(0)) recorded = REFUSED_WITHOUT_REASON;
        } else {
            // NotRegistered and Unreachable are both "no claim can be made", which is
            // what NotObservable means. Neither is a refusal.
            outcome = RefusalLedger.Outcome.NotObservable;
            recorded = bytes4(0);
        }

        recordId = ledger.record(
            token, from, to, amount,
            uint64(block.chainid), uint64(block.number), outcome, recorded
        );

        emit Consulted(token, from, to, amount, verdict, selector, recordId);
    }

    /// @notice Is Cleanverse's engine willing to rule on this token at all?
    /// @dev A caller should ask this before reading anything into a verdict, so
    ///      "Cleanverse approved it" is never confused with "Cleanverse never looked".
    function isRegistered(address token) external view returns (bool) {
        return PolicyGate.isRegistered(token);
    }

    /// @notice What Cleanverse would say right now, without writing anything.
    function preview(address token, address from, address to, uint256 amount)
        external
        view
        returns (PolicyGate.Verdict verdict, bytes4 selector, string memory explanation)
    {
        (verdict, selector) = PolicyGate.consult(token, from, to, amount);
        explanation = PolicyGate.describe(verdict, selector);
    }

    /// @dev "RFN" + 0xFF — our marker for a Cleanverse refusal that carried no typed
    ///      error. Distinct from the reason-ordinal markers TransferDesk writes, so a
    ///      reader can tell "Cleanverse refused without saying why" from any rule of ours.
    bytes4 internal constant REFUSED_WITHOUT_REASON = 0x52464eff;
}
