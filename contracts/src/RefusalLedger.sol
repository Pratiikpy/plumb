// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

/// @title RefusalLedger — durable on-chain evidence of eligibility decisions,
///        including the ones that were REFUSED.
///
/// @notice Every compliance system on-chain today can prove what it permitted. None
///         can prove what it stopped. Chainlink's own ACE documentation states it
///         indexes only successful transactions, because the event it relies on is
///         "only persisted on-chain when the transaction succeeds". A reverted
///         transfer leaves no record anywhere.
///
///         So the first question an auditor or supervisor asks — *show me what you
///         blocked, and why* — currently has no answer from any system in this
///         category.
///
///         This contract answers it. A decision is recorded whether it was an allow
///         or a refusal, with the refusal reason preserved as the raw 4-byte selector
///         the token actually returned, so the record is verifiable against the chain
///         rather than against our description of it.
///
/// @dev    DESIGN CONSTRAINTS, deliberate:
///
///         1. APPEND ONLY. There is no update and no delete. A correction is a new
///            record. Nothing here can be rewritten by anyone, including the owner.
///
///         2. FACTS, NOT CONCLUSIONS. The contract stores what was observed — the
///            parties, the asset, the outcome, the selector. It stores no verdict
///            like "fraudulent" and no score. Publishing a legal conclusion about a
///            named party to an immutable ledger is a liability with no undo, and the
///            reader should draw the conclusion, not us.
///
///         3. ANYONE MAY ATTEST, AND THE ATTESTOR IS ALWAYS RECORDED. There is no
///            allowlist to capture and no admin to trust. A record is only as good as
///            its attestor, so the attestor is part of the record. Readers filter.
///
///         4. NO ORACLE DEPENDENCE FOR THE WRITE. Callers submit what they observed.
///            Trust comes from independent reproducibility — the accompanying prober
///            re-derives any record from public state at the stated block — not from
///            this contract vouching for anything.
contract RefusalLedger {
    /// @notice What happened when eligibility was evaluated.
    /// @dev Deliberately includes the states that mean "we do not know", because a
    ///      system that can only say allow/deny will be forced to guess.
    enum Outcome {
        Unset,             // 0 — never written; guards against uninitialised reads
        Allowed,           // 1 — the transfer was permitted
        Refused,           // 2 — refused on a compliance rule
        RefusedMechanical, // 3 — refused for insufficient balance or bad input.
                           //     NOT a gate decision, and conflating it with Refused
                           //     produces false "the gate blocked me" claims.
        NotObservable      // 4 — the gate could not be observed at all. The honest
                           //     answer when a positive control fails.
    }

    struct Decision {
        address asset;      // token the decision concerned
        address from;       // proposed sender
        address to;         // proposed recipient
        uint256 amount;     // proposed amount
        uint64  chainId;    // chain the observation was made on
        uint64  blockSeen;  // block at which it was observed — makes it reproducible
        uint48  recordedAt; // block.timestamp of the record itself
        Outcome outcome;
        bytes4  selector;   // raw revert selector, zero when allowed. Kept RAW so the
                            // record is checkable against the chain, not against our
                            // decoding of it.
        address attestor;   // who submitted this. Always recorded, never trusted.
    }

    /// @dev Append-only storage. No mapping is ever overwritten.
    Decision[] private _decisions;

    /// @dev Indexes for retrieval. Values are appended, never removed.
    mapping(address => uint256[]) private _byAsset;
    mapping(address => uint256[]) private _byParty;
    mapping(bytes4 => uint256[]) private _bySelector;

    /// @notice Emitted for every decision. Events are the durable read path for
    ///         indexers; storage is the durable read path for contracts.
    event DecisionRecorded(
        uint256 indexed id,
        address indexed asset,
        Outcome outcome,
        bytes4 selector,
        address from,
        address to,
        uint256 amount,
        uint64 chainId,
        uint64 blockSeen,
        address indexed attestor
    );

    error EmptyBatch();
    error OutcomeUnset();
    error SelectorOnAllow();
    error SelectorMissingOnRefusal();
    error BatchTooLarge(uint256 given, uint256 max);

    uint256 public constant MAX_BATCH = 256;

    /// @notice Record one observed eligibility decision.
    /// @return id index of the new record
    function record(
        address asset,
        address from,
        address to,
        uint256 amount,
        uint64 chainId,
        uint64 blockSeen,
        Outcome outcome,
        bytes4 selector
    ) public returns (uint256 id) {
        if (outcome == Outcome.Unset) revert OutcomeUnset();

        // An allow carries no selector, and a compliance refusal must carry one.
        // Without this a caller can write "refused" with no evidence of by what, which
        // is precisely the unfalsifiable claim this contract exists to prevent.
        if (outcome == Outcome.Allowed && selector != bytes4(0)) revert SelectorOnAllow();
        if (outcome == Outcome.Refused && selector == bytes4(0)) {
            revert SelectorMissingOnRefusal();
        }

        id = _decisions.length;
        _decisions.push(
            Decision({
                asset: asset,
                from: from,
                to: to,
                amount: amount,
                chainId: chainId,
                blockSeen: blockSeen,
                recordedAt: uint48(block.timestamp),
                outcome: outcome,
                selector: selector,
                attestor: msg.sender
            })
        );

        _byAsset[asset].push(id);
        _byParty[from].push(id);
        // Avoid a duplicate index entry for a self-transfer.
        if (to != from) _byParty[to].push(id);
        if (selector != bytes4(0)) _bySelector[selector].push(id);

        emit DecisionRecorded(
            id, asset, outcome, selector, from, to, amount, chainId, blockSeen, msg.sender
        );
    }

    /// @notice Record many decisions in one transaction. A scan produces hundreds of
    ///         observations; one call per observation would make publishing them
    ///         prohibitive and the ledger would simply go unwritten.
    function recordBatch(
        address[] calldata assets,
        address[] calldata froms,
        address[] calldata tos,
        uint256[] calldata amounts,
        uint64 chainId,
        uint64 blockSeen,
        Outcome[] calldata outcomes,
        bytes4[] calldata selectors
    ) external returns (uint256 firstId, uint256 count) {
        count = assets.length;
        if (count == 0) revert EmptyBatch();
        if (count > MAX_BATCH) revert BatchTooLarge(count, MAX_BATCH);
        require(
            froms.length == count &&
                tos.length == count &&
                amounts.length == count &&
                outcomes.length == count &&
                selectors.length == count,
            "length mismatch"
        );

        firstId = _decisions.length;
        for (uint256 i; i < count; ++i) {
            record(
                assets[i], froms[i], tos[i], amounts[i],
                chainId, blockSeen, outcomes[i], selectors[i]
            );
        }
    }

    // ------------------------------------------------------------------ reads

    function total() external view returns (uint256) {
        return _decisions.length;
    }

    function get(uint256 id) external view returns (Decision memory) {
        return _decisions[id];
    }

    /// @notice Page through records. Unbounded getters become uncallable as the
    ///         ledger grows, which would make the evidence inaccessible — the exact
    ///         failure this contract exists to avoid.
    function page(uint256 offset, uint256 limit)
        external
        view
        returns (Decision[] memory out)
    {
        uint256 n = _decisions.length;
        if (offset >= n) return new Decision[](0);
        uint256 end = offset + limit;
        if (end > n) end = n;
        out = new Decision[](end - offset);
        for (uint256 i; i < out.length; ++i) out[i] = _decisions[offset + i];
    }

    function idsByAsset(address asset) external view returns (uint256[] memory) {
        return _byAsset[asset];
    }

    function idsByParty(address party) external view returns (uint256[] memory) {
        return _byParty[party];
    }

    /// @notice Every decision that carried a given revert selector — "show me
    ///         everything ever refused for having no credential".
    function idsBySelector(bytes4 selector) external view returns (uint256[] memory) {
        return _bySelector[selector];
    }

    /// @notice Counts per outcome for one asset. The number an auditor actually asks
    ///         for, computed on-chain so it cannot be massaged in a dashboard.
    function tallyByAsset(address asset)
        external
        view
        returns (uint256 allowed, uint256 refused, uint256 mechanical, uint256 notObservable)
    {
        uint256[] storage ids = _byAsset[asset];
        for (uint256 i; i < ids.length; ++i) {
            Outcome o = _decisions[ids[i]].outcome;
            if (o == Outcome.Allowed) ++allowed;
            else if (o == Outcome.Refused) ++refused;
            else if (o == Outcome.RefusedMechanical) ++mechanical;
            else if (o == Outcome.NotObservable) ++notObservable;
        }
    }
}
