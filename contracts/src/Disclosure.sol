// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

/// @title Disclosure — the answers to the questions no RWA product answers.
///
/// @notice Across 120 Reddit threads read in full, the single most common objection to
///         tokenized assets is *"do I actually own anything?"* — and no defender ever
///         closed the argument. The law sides with the sceptics: Franklin Templeton's
///         own audited N-CSR states the records are *"under the full and complete
///         control of the Fund's transfer agent"*, and UNIDROIT calls a token transfer
///         *"legally neutral"* toward the underlying.
///
///         Of 21 RWA products torn down with screenshots, **not one** explains what the
///         displayed price actually is, and **not one** explains what happens to a
///         holder if the issuer fails.
///
///         An asset using this library must answer both, in plain language, immutably,
///         before it can issue a single unit.
///
/// @dev    DELIBERATELY IMMUTABLE. These fields are written once at construction and
///         can never be changed — not by the issuer, not by an admin, not by an
///         upgrade. An issuer who could quietly rewrite what backs an asset, or where
///         a holder ranks in insolvency, would make the disclosure worthless. If the
///         terms change, that is a new asset.
///
///         DELIBERATELY NOT A SCORE. Nothing here rates or ranks an issuer. It records
///         what the issuer states, permanently, so it can be held against them later.
///         A false statement here is evidence, which is the point.
library Disclosure {
    /// @notice Where a holder stands if the issuer becomes insolvent.
    /// @dev `Unstated` is the zero value on purpose. An issuer who says nothing gets
    ///      labelled as having said nothing, rather than defaulting to something
    ///      flattering. PeerStreet holders learned this the hard way: notes sold as
    ///      "direct interest" were reclassified secured → unsecured in bankruptcy, and
    ///      investors bore ~9.5% of principal in costs before any credit loss.
    enum Waterfall {
        Unstated,        // 0 — the issuer has not said. Treat as unsecured.
        Unsecured,       // 1 — general unsecured creditor, ranks behind secured debt
        Secured,         // 2 — secured claim over identified collateral
        SegregatedTrust, // 3 — assets held on trust, outside the issuer's estate
        DirectTitle      // 4 — the holder is the legal owner of record
    }

    /// @notice What the price shown to a user actually means.
    /// @dev Monday Trade displays three different AAPL prices on one screen with no
    ///      explanation of any of them. A price without a stated meaning is noise.
    enum PriceBasis {
        Unstated,      // 0
        LastTrade,     // 1 — last on-chain execution of this token
        NavPerUnit,    // 2 — issuer or administrator NAV
        Oracle,        // 3 — external reference feed
        UnderlyingRef  // 4 — the reference asset's price, NOT this token's
    }

    /// @notice Immutable facts an issuer must state before issuing.
    struct Terms {
        string    assetDescription;  // what the holder has economic exposure to
        string    legalWrapper;      // the entity/instrument that owes the holder
        string    custodian;         // who holds the underlying, "" if none
        string    attestationUri;    // where backing evidence is published
        Waterfall waterfall;         // rank on issuer insolvency
        PriceBasis priceBasis;       // what a displayed price means
        uint32    redemptionDays;    // stated business days to honour a redemption.
                                     // 0 means NO REDEMPTION IS OFFERED — stated, not implied.
        bool      transferable;      // can it move on a secondary market at all
    }

    error DescriptionRequired();
    error LegalWrapperRequired();
    error WaterfallMustBeStated();
    error PriceBasisMustBeStated();

    /// @notice Reject terms that dodge the two questions that actually matter.
    /// @dev An issuer may legitimately offer no redemption, no custodian, or a
    ///      non-transferable instrument. All of those are fine — they just have to be
    ///      said. What is not permitted is silence about the waterfall or the price
    ///      basis, because silence there is what every failed product relied on.
    function validate(Terms memory t) internal pure {
        if (bytes(t.assetDescription).length == 0) revert DescriptionRequired();
        if (bytes(t.legalWrapper).length == 0) revert LegalWrapperRequired();
        if (t.waterfall == Waterfall.Unstated) revert WaterfallMustBeStated();
        if (t.priceBasis == PriceBasis.Unstated) revert PriceBasisMustBeStated();
    }

    /// @notice Plain-language insolvency answer, readable by a person.
    function describeWaterfall(Waterfall w) internal pure returns (string memory) {
        if (w == Waterfall.DirectTitle)
            return "You are the legal owner of record. The issuer's insolvency does not transfer your title.";
        if (w == Waterfall.SegregatedTrust)
            return "Assets are held on trust and sit outside the issuer's estate. You claim against the trust, not the issuer.";
        if (w == Waterfall.Secured)
            return "You hold a secured claim over identified collateral. You rank ahead of unsecured creditors, behind any prior security.";
        if (w == Waterfall.Unsecured)
            return "You are a general unsecured creditor. You rank behind secured creditors and may recover little or nothing.";
        return "The issuer has not stated where you rank on insolvency. Assume unsecured.";
    }

    /// @notice Plain-language explanation of the displayed price.
    function describePriceBasis(PriceBasis p) internal pure returns (string memory) {
        if (p == PriceBasis.LastTrade)
            return "Last executed on-chain trade of this token. Not a valuation, and not the underlying's price.";
        if (p == PriceBasis.NavPerUnit)
            return "Net asset value per unit, as published by the issuer or administrator.";
        if (p == PriceBasis.Oracle)
            return "An external oracle reference price.";
        if (p == PriceBasis.UnderlyingRef)
            return "The reference asset's price. This token may trade away from it, and nothing here guarantees convergence.";
        return "The issuer has not stated what this price represents.";
    }

    /// @notice Plain-language redemption answer.
    function describeRedemption(uint32 days_) internal pure returns (string memory) {
        if (days_ == 0)
            return "No redemption is offered. Your only exit is selling to another eligible holder, if one exists.";
        return "Redemption is offered. See the stated business-day target; it is a target, not a guarantee.";
    }
}
