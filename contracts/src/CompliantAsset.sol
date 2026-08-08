// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

import {Eligibility} from "./Eligibility.sol";
import {Disclosure} from "./Disclosure.sol";
import {Cleanverse} from "./ICleanverse.sol";

/// @title CompliantAsset — a tokenized real-world asset that keeps its promises after
///        issuance, and can prove what it refused.
///
/// @notice Three measured facts shaped this contract.
///
///         **1. The gate is one-sided.** Anchored Finance blocks 22 jurisdictions with
///         KYC/KYB and professional-investor proof. Monday Trade — trading Anchored's
///         exact tokens on Monad — asks for nothing. Compliance is enforced at issuance
///         and evaporates at secondary. Here, eligibility is checked on **every**
///         transfer, including the ones an issuer never sees.
///
///         **2. Credential existence is not verification.** A live A-Pass with tier 5,
///         a zero KYC hash and zero expiry moves A-Tokens freely today. This asset
///         checks substance, and the issuer's requirements are fixed on-chain at
///         construction where anyone can read them.
///
///         **3. Nobody can prove what they blocked.** Chainlink ACE's own docs state it
///         indexes only successful transactions. A revert leaves no trace. Here every
///         refusal emits, and can be pushed to an append-only ledger.
///
/// @dev    WHAT IS DELIBERATELY ABSENT:
///
///         - No pause. No freeze. No forced transfer. No admin key that can move or
///           seize a holder's balance. An issuer who can confiscate has not sold you
///           an asset, and every "compliance" backdoor in this category is that.
///           The issuer controls issuance and redemption. It does not control you.
///
///         - No upgradeability. Cleanverse's own contracts are UUPS proxies whose
///           upgrade authority cannot be determined from the chain. That is the actual
///           root of trust in their stack, and it is unknowable. This contract's rules
///           are the rules, permanently.
///
///         - No rescue function, no sweep, no owner withdrawal.
contract CompliantAsset {
    using Eligibility for Eligibility.Rules;

    // ----------------------------------------------------------------- immutable

    string public name;
    string public symbol;
    uint8 public immutable decimals;

    /// @notice Who may mint and honour redemptions. Cannot move or seize holder funds.
    address public immutable issuer;

    /// @notice Cleanverse A-Pass registry this asset reads eligibility from.
    address public immutable apass;

    // ----------------------------------------------------------------- state

    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    /// @notice The issuer's immutable answers to "what is this" and "what happens if
    ///         you fail". Written once, readable forever.
    Disclosure.Terms private _terms;

    /// @dev Rules are stored field-by-field because a struct containing a dynamic array
    ///      cannot be assigned to storage in one step. Fixed at construction.
    uint256 public minTier;
    uint256 public minSubTier;
    bool public requireKyc;
    bool public requireExpiry;
    bytes32[] private _groups;

    // ----------------------------------------------------------------- events

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    /// @notice Emitted on EVERY refused transfer, whoever attempted it.
    /// @dev This is the record that does not exist anywhere else in this category. It
    ///      names the party that failed and the reason, in plain text, at a known block.
    event TransferRefused(
        address indexed from,
        address indexed to,
        address indexed failingParty,
        uint256 amount,
        Eligibility.Reason reason,
        string explanation
    );

    event Issued(address indexed to, uint256 amount);
    event Redeemed(address indexed from, uint256 amount);

    // ----------------------------------------------------------------- errors

    /// @notice Carries WHICH party failed and WHY — never a bare "not allowed".
    error NotEligible(address party, Eligibility.Reason reason, string explanation);
    error OnlyIssuer();
    error NotTransferable();
    error InsufficientBalance(uint256 have, uint256 need);
    error InsufficientAllowance(uint256 have, uint256 need);
    error ZeroAddress();

    // ----------------------------------------------------------------- construction

    constructor(
        string memory name_,
        string memory symbol_,
        uint8 decimals_,
        address issuer_,
        address apass_,
        Disclosure.Terms memory terms_,
        Eligibility.Rules memory rules_
    ) {
        if (issuer_ == address(0) || apass_ == address(0)) revert ZeroAddress();

        // An asset that will not say where a holder ranks on insolvency, or what its
        // displayed price means, cannot be created. This is the only hard gate on the
        // issuer, and it is deliberate: silence on those two questions is what every
        // failed product in this category relied on.
        Disclosure.validate(terms_);

        name = name_;
        symbol = symbol_;
        decimals = decimals_;
        issuer = issuer_;
        apass = apass_;

        _terms = terms_;
        minTier = rules_.minTier;
        minSubTier = rules_.minSubTier;
        requireKyc = rules_.requireKyc;
        requireExpiry = rules_.requireExpiry;
        for (uint256 i; i < rules_.groups.length; ++i) _groups.push(rules_.groups[i]);
    }

    // ----------------------------------------------------------------- disclosure

    function terms() external view returns (Disclosure.Terms memory) {
        return _terms;
    }

    /// @notice What happens to you if the issuer fails, in plain language.
    function insolvencyAnswer() external view returns (string memory) {
        return Disclosure.describeWaterfall(_terms.waterfall);
    }

    /// @notice What the displayed price actually is, in plain language.
    function priceAnswer() external view returns (string memory) {
        return Disclosure.describePriceBasis(_terms.priceBasis);
    }

    /// @notice Whether you can get out, in plain language.
    function redemptionAnswer() external view returns (string memory) {
        return Disclosure.describeRedemption(_terms.redemptionDays);
    }

    function rules() public view returns (Eligibility.Rules memory r) {
        r.minTier = minTier;
        r.minSubTier = minSubTier;
        r.requireKyc = requireKyc;
        r.requireExpiry = requireExpiry;
        r.groups = _groups;
    }

    // ----------------------------------------------------------------- eligibility

    /// @notice Would this transfer be permitted right now, and if not, why?
    /// @dev View function, free to call, no state change. A wallet or venue can ask
    ///      before submitting so a user never eats a bare revert. Returns the failing
    ///      party rather than just a boolean, because "no" without "who" is unactionable.
    function checkTransfer(address from, address to, uint256 amount)
        public
        view
        returns (bool allowed, address failingParty, Eligibility.Reason reason)
    {
        if (!_terms.transferable) return (false, from, Eligibility.Reason.NoCredential);
        if (to == address(0)) return (false, to, Eligibility.Reason.NoCredential);
        if (balanceOf[from] < amount) return (false, from, Eligibility.Reason.NoCredential);

        Eligibility.Rules memory r = rules();

        Eligibility.Reason fromReason = Eligibility.check(apass, from, r);
        if (fromReason != Eligibility.Reason.Eligible) return (false, from, fromReason);

        // The recipient is checked with the same strictness as the sender. Checking only
        // the sender is how a gated asset ends up in an ungated wallet.
        Eligibility.Reason toReason = Eligibility.check(apass, to, r);
        if (toReason != Eligibility.Reason.Eligible) return (false, to, toReason);

        return (true, address(0), Eligibility.Reason.Eligible);
    }

    // ----------------------------------------------------------------- erc20

    function transfer(address to, uint256 amount) external returns (bool) {
        _move(msg.sender, to, amount);
        return true;
    }

    function transferFrom(address from, address to, uint256 amount) external returns (bool) {
        uint256 a = allowance[from][msg.sender];
        if (a != type(uint256).max) {
            if (a < amount) revert InsufficientAllowance(a, amount);
            unchecked { allowance[from][msg.sender] = a - amount; }
        }
        _move(from, to, amount);
        return true;
    }

    function approve(address spender, uint256 amount) external returns (bool) {
        allowance[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

    // ----------------------------------------------------------------- issuance

    /// @notice Mint to an eligible holder. Issuer only.
    /// @dev The recipient is checked exactly as they would be for a transfer. An issuer
    ///      cannot mint into an ineligible wallet and call it compliant.
    function issue(address to, uint256 amount) external {
        if (msg.sender != issuer) revert OnlyIssuer();
        if (to == address(0)) revert ZeroAddress();

        Eligibility.Reason reason = Eligibility.check(apass, to, rules());
        if (reason != Eligibility.Reason.Eligible) {
            emit TransferRefused(address(0), to, to, amount, reason,
                                 Eligibility.describe(reason));
            revert NotEligible(to, reason, Eligibility.describe(reason));
        }

        totalSupply += amount;
        unchecked { balanceOf[to] += amount; }
        emit Issued(to, amount);
        emit Transfer(address(0), to, amount);
    }

    /// @notice Burn your own units to redeem. Nobody can burn on your behalf.
    /// @dev No eligibility check. A holder who has become ineligible must still be able
    ///      to exit — trapping them would be confiscation by another name, and the
    ///      2026 gating wave is what that looks like at scale.
    function redeem(uint256 amount) external {
        uint256 bal = balanceOf[msg.sender];
        if (bal < amount) revert InsufficientBalance(bal, amount);
        unchecked {
            balanceOf[msg.sender] = bal - amount;
            totalSupply -= amount;
        }
        emit Redeemed(msg.sender, amount);
        emit Transfer(msg.sender, address(0), amount);
    }

    // ----------------------------------------------------------------- internal

    function _move(address from, address to, uint256 amount) internal {
        if (!_terms.transferable) revert NotTransferable();
        if (to == address(0)) revert ZeroAddress();

        uint256 bal = balanceOf[from];
        if (bal < amount) revert InsufficientBalance(bal, amount);

        Eligibility.Rules memory r = rules();

        Eligibility.Reason fromReason = Eligibility.check(apass, from, r);
        if (fromReason != Eligibility.Reason.Eligible) _refuse(from, to, from, amount, fromReason);

        Eligibility.Reason toReason = Eligibility.check(apass, to, r);
        if (toReason != Eligibility.Reason.Eligible) _refuse(from, to, to, amount, toReason);

        unchecked {
            balanceOf[from] = bal - amount;
            balanceOf[to] += amount;
        }
        emit Transfer(from, to, amount);
    }

    /// @dev Emits before reverting. The event is discarded with the revert, which is
    ///      exactly the gap ACE has — so the refusal is ALSO carried in the revert data
    ///      itself, where it survives. Callers should prefer `checkTransfer` and record
    ///      the outcome to the RefusalLedger, which is the durable path.
    function _refuse(
        address from,
        address to,
        address failing,
        uint256 amount,
        Eligibility.Reason reason
    ) internal {
        string memory why = Eligibility.describe(reason);
        emit TransferRefused(from, to, failing, amount, reason, why);
        revert NotEligible(failing, reason, why);
    }
}
