// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

/// @title ICleanverse — the parts of Cleanverse that actually work, typed.
///
/// @notice Cleanverse publishes a Skills API, a credentialed Cooperate API, and a
///         rules engine. Measured against the live chain:
///
///           - production (`api.cleanverse.com`) returns HTTP 500; every configured
///             chain is a testnet
///           - an A-Pass cannot be self-issued on Monad at all — registration rejects
///             the chain outright with `BIZ_008 Unsupported chain types: monad`
///           - the A-Token rules engine refuses even a maximally permissive rule; 29
///             of 30 rule-bearing tokens on Base reject a valid tier-50 holder
///
///         Two things do work perfectly, are free, need no credentials, and appear in
///         no Cleanverse documentation whatsoever. This interface is those two things.
///
///         Depending on them instead of the API means our contracts keep working when
///         Cleanverse's servers do not — which, as of writing, they do not.
///
/// @dev    Verified on Monad testnet (chain 10143), 2026-08-05, against three live
///         holders. Every field below matched the off-chain `query_apass` response
///         byte for byte, including the KYC hashes.

/// @notice A-Pass credential record, read straight off the chain.
/// @dev The struct order is fixed by the deployed contract's return layout. Do not
///      reorder — it is decoded positionally.
struct APassData {
    uint256 status;         // 1 = active, 2 = frozen
    uint256 tier;           // e.g. 5, 20, 28. NOT an assurance level — see below.
    uint256 subTier;
    bytes32 group;          // ascii, e.g. "28"
    bytes32 subGroup;       // ascii, e.g. "CD"
    uint256 expirationTime; // unix seconds; 0 means no expiry was ever set
    uint256 issuedAt;
    uint256 reserved;
    bytes32 currentKycHash; // 0x0 means NO KYC DATA IS BEHIND THIS CREDENTIAL
    uint256 reserved2;
}

interface IAPass {
    /// @notice The full credential record, on-chain, free, uncredentialed.
    /// @dev Undocumented by Cleanverse. This is the call that makes on-chain
    ///      eligibility possible without their API being up.
    function getAPassData(address holder) external view returns (APassData memory);

    /// @notice A-Pass is a soulbound ERC-721 whose tokenId is `uint256(uint160(holder))`.
    /// @dev So credential existence is checkable with no registry lookup and no API:
    ///      `ownerOf(uint256(uint160(user))) == user`. Reverts if absent.
    ///      Transfer and approve both revert with `TokenNotTransferable()`.
    function ownerOf(uint256 tokenId) external view returns (address);
}

interface IPolicy {
    /// @notice Cleanverse's own eligibility oracle. Public, free, exact.
    /// @dev Returns true for a permitted pair. Reverts with a TYPED error naming the
    ///      failure otherwise — `NoAPass(address)`, `CountryBlacklisted(address)`,
    ///      `ComplianceFailed(address)`, `TokenIsPaused()`. The typed revert is why
    ///      this is worth calling rather than reimplementing: it tells you WHICH party
    ///      failed and WHY, which no boolean can.
    function canTransfer(address token, address from, address to, uint256 amount)
        external view returns (bool);
}

/// @notice Live Cleanverse deployments on Monad testnet (chain 10143), all verified.
library Cleanverse {
    address internal constant APASS  = 0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9;
    address internal constant POLICY = 0x36489bE45fa84f70a0c2BDB11D824Be608CB12Dd;
    address internal constant AUSDC  = 0xaC0893567D43C3E7e6e35a72803df05416C1f20D;

    // Refusal selectors observed live. Kept here so a caller can decode a bubbled
    // revert without a lookup table. Two more (0x9742a8f1, 0x51d86cca) are known to
    // exist but resisted identification and are deliberately NOT guessed at.
    bytes4 internal constant NO_A_PASS            = 0xa6725971; // NoAPass(address)
    bytes4 internal constant COUNTRY_BLACKLISTED  = 0x308b32a5; // CountryBlacklisted(address)
    bytes4 internal constant COMPLIANCE_FAILED    = 0x8a4e1859; // ComplianceFailed(address)
    bytes4 internal constant TOKEN_IS_PAUSED      = 0x649815a5; // TokenIsPaused()
    bytes4 internal constant NOT_TRANSFERABLE     = 0xc8fb0862; // TokenNotTransferable()

    uint256 internal constant STATUS_ACTIVE = 1;
    uint256 internal constant STATUS_FROZEN = 2;

    /// @notice tokenId for an address under the A-Pass soulbound scheme.
    function passId(address holder) internal pure returns (uint256) {
        return uint256(uint160(holder));
    }
}
