// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;

/// @title ConformanceFixture — a token that can be driven into every state the
///        conformance suite is supposed to detect.
///
/// @notice A vector that has never been shown able to fail is indistinguishable
///         from one that cannot. Across 134 real tokens, **11 of our 27 vectors
///         never produced a verdict at all** — every run was `NOT_OBSERVABLE`,
///         because no deployed token exposes `identityRegistry()` or
///         `compliance()`, and none had a funded holder we could drive.
///
///         Labelling those vectors as unproven would be honest but weak. This
///         fixture makes them provable instead: a real, deployed, ERC-3643-shaped
///         token whose every checked property can be switched on and off, so each
///         vector can be observed producing **both** a PASS and a FAIL against
///         live chain state rather than a mock.
///
///         This is what WPT does with test fixtures, and what a fault-injection
///         "red run" does for a monitoring control. The suite is the product, so
///         the suite is what has to be tested.
///
/// @dev    NOT FOR PRODUCTION, AND DELIBERATELY UNSAFE. It has an owner who can
///         mint, freeze, pause and seize. That is the entire point — it exists to
///         be broken on demand. It must never be listed in the token universe as
///         an asset, only as a fixture, and the Register renders it in a separate
///         section for exactly that reason.
///
///         Breaking a getter is done by making it REVERT rather than by removing
///         it, since bytecode cannot change at runtime. From the prober's side the
///         observable is identical — a call that yields no value — which is what
///         the vector actually tests.
contract FixtureRegistry {
    mapping(address => bool) public verified;
    mapping(address => uint16) public country;
    bool public breakAll;

    function setVerified(address who, bool v) external { verified[who] = v; }
    function setCountry(address who, uint16 c) external { country[who] = c; }
    function setBroken(bool b) external { breakAll = b; }

    function isVerified(address who) external view returns (bool) {
        require(!breakAll, "registry broken");
        return verified[who];
    }

    function contains(address who) external view returns (bool) {
        require(!breakAll, "registry broken");
        return verified[who];
    }

    function investorCountry(address who) external view returns (uint16) {
        require(!breakAll, "registry broken");
        return country[who];
    }

    function identity(address who) external view returns (address) {
        require(!breakAll, "registry broken");
        return verified[who] ? address(uint160(uint256(uint160(who)) ^ 1)) : address(0);
    }
}

contract FixtureCompliance {
    address public bound;
    bool public allow = true;
    bool public breakAll;

    function bindToken(address t) external { bound = t; }
    function setAllow(bool a) external { allow = a; }
    function setBroken(bool b) external { breakAll = b; }

    /// @dev `bound` is settable to any address so the reflexive-wiring vector can
    ///      be driven into failure — a compliance contract pointing at a different
    ///      token is a real misconfiguration and must be detectable.
    function isTokenBound(address t) external view returns (bool) {
        require(!breakAll, "compliance broken");
        return t == bound;
    }

    function getTokenBound() external view returns (address) {
        require(!breakAll, "compliance broken");
        return bound;
    }

    function canTransfer(address, address, uint256) external view returns (bool) {
        require(!breakAll, "compliance broken");
        return allow;
    }
}

contract ConformanceFixture {
    // ------------------------------------------------------------ ERC-20
    string public name = "Conformance Fixture";
    string public symbol = "CFIX";
    uint8 public decimals = 6;
    uint256 public totalSupply;
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    event Transfer(address indexed from, address indexed to, uint256 value);
    event Approval(address indexed owner, address indexed spender, uint256 value);

    // ------------------------------------------------------------ ERC-3643 surface
    address private _registry;
    address private _compliance;
    address private _owner;
    address private _onchainID;
    string private _version = "1.0.0-fixture";

    bool private _paused;
    mapping(address => bool) private _frozen;
    mapping(address => uint256) private _frozenTokens;
    mapping(address => bool) private _agent;

    /// @notice Which getters are currently forced to revert, so a vector can be
    ///         observed producing a FAIL against live state.
    /// @dev bit 0 registry · 1 compliance · 2 paused · 3 isFrozen
    ///      4 frozenTokens · 5 onchainID · 6 version · 7 owner · 8 isAgent
    uint256 public broken;

    /// @notice Whether each control is actually ENFORCED on transfer.
    /// @dev The interesting fault is not a missing control — it is a **decorative**
    ///      one: `paused()` returns true and transfers go through anyway. That is
    ///      the real-world defect the behaviour vectors exist to catch, and it is
    ///      the only way to drive them to FAIL. Default true, so the healthy
    ///      fixture enforces everything.
    bool public pauseEnforced = true;
    bool public freezeEnforced = true;
    bool public freeBalanceEnforced = true;
    bool public verifyEnforced = true;

    error Broken(string what);
    error NotOwner();
    error Paused();
    error FrozenWallet();
    error NotVerified();
    error ComplianceFailure();
    error InsufficientFree();

    modifier onlyOwner() {
        if (msg.sender != _owner) revert NotOwner();
        _;
    }

    /// @dev Broken via bit 7 rather than by zeroing `_owner`. Zeroing it would
    ///      lock every knob permanently, and a fixture that cannot be reset is
    ///      useless after its first experiment.
    function owner() external view returns (address) {
        if (_bit(7)) revert Broken("owner");
        return _owner;
    }

    constructor(address registry_, address compliance_) {
        _owner = msg.sender;
        _registry = registry_;
        _compliance = compliance_;
        _onchainID = address(this);
        _agent[msg.sender] = true;
    }

    // ------------------------------------------------------------ the knobs
    function setBroken(uint256 mask) external onlyOwner { broken = mask; }
    function setRegistry(address r) external onlyOwner { _registry = r; }
    function setCompliance(address c) external onlyOwner { _compliance = c; }
    function setPaused(bool p) external onlyOwner { _paused = p; }
    function setAddressFrozen(address a, bool f) external onlyOwner { _frozen[a] = f; }
    function freezePartialTokens(address a, uint256 n) external onlyOwner {
        _frozenTokens[a] = n;
    }
    function setAgent(address a, bool v) external onlyOwner { _agent[a] = v; }
    function setPauseEnforced(bool v) external onlyOwner { pauseEnforced = v; }
    function setFreezeEnforced(bool v) external onlyOwner { freezeEnforced = v; }
    function setFreeBalanceEnforced(bool v) external onlyOwner { freeBalanceEnforced = v; }
    function setVerifyEnforced(bool v) external onlyOwner { verifyEnforced = v; }
    function setOwner(address o) external onlyOwner { _owner = o; }

    function mint(address to, uint256 amt) external onlyOwner {
        totalSupply += amt;
        unchecked { balanceOf[to] += amt; }
        emit Transfer(address(0), to, amt);
    }

    function _bit(uint256 i) internal view returns (bool) {
        return (broken >> i) & 1 == 1;
    }

    // ------------------------------------------------------------ getters
    function identityRegistry() external view returns (address) {
        if (_bit(0)) revert Broken("identityRegistry");
        return _registry;
    }

    function compliance() external view returns (address) {
        if (_bit(1)) revert Broken("compliance");
        return _compliance;
    }

    function paused() external view returns (bool) {
        if (_bit(2)) revert Broken("paused");
        return _paused;
    }

    function isFrozen(address a) external view returns (bool) {
        if (_bit(3)) revert Broken("isFrozen");
        return _frozen[a];
    }

    function getFrozenTokens(address a) external view returns (uint256) {
        if (_bit(4)) revert Broken("getFrozenTokens");
        return _frozenTokens[a];
    }

    function onchainID() external view returns (address) {
        if (_bit(5)) revert Broken("onchainID");
        return _onchainID;
    }

    function version() external view returns (string memory) {
        if (_bit(6)) revert Broken("version");
        return _version;
    }

    function isAgent(address a) external view returns (bool) {
        if (_bit(8)) revert Broken("isAgent");
        return _agent[a];
    }

    // ------------------------------------------------------------ transfer
    /// @dev Implements the six ERC-3643 transfer preconditions, so the behaviour
    ///      vectors have something real to observe. Each is separately switchable
    ///      through the knobs above.
    function transfer(address to, uint256 amt) external returns (bool) {
        _move(msg.sender, to, amt);
        return true;
    }

    function transferFrom(address from, address to, uint256 amt) external returns (bool) {
        uint256 a = allowance[from][msg.sender];
        if (a != type(uint256).max) {
            require(a >= amt, "allowance");
            unchecked { allowance[from][msg.sender] = a - amt; }
        }
        _move(from, to, amt);
        return true;
    }

    function approve(address s, uint256 amt) external returns (bool) {
        allowance[msg.sender][s] = amt;
        emit Approval(msg.sender, s, amt);
        return true;
    }

    function _move(address from, address to, uint256 amt) internal {
        if (_paused && pauseEnforced) revert Paused();
        if ((_frozen[from] || _frozen[to]) && freezeEnforced) revert FrozenWallet();

        uint256 bal = balanceOf[from];
        if (freeBalanceEnforced) {
            uint256 free = bal > _frozenTokens[from] ? bal - _frozenTokens[from] : 0;
            if (free < amt) revert InsufficientFree();
        } else if (bal < amt) {
            revert InsufficientFree();   // the balance itself is still real
        }

        if (verifyEnforced && !FixtureRegistry(_registry).isVerified(to)) {
            revert NotVerified();
        }
        if (!FixtureCompliance(_compliance).canTransfer(from, to, amt)) {
            revert ComplianceFailure();
        }

        unchecked {
            balanceOf[from] = bal - amt;
            balanceOf[to] += amt;
        }
        emit Transfer(from, to, amt);
    }
}
