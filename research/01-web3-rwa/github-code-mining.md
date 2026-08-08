# GitHub Code Mining — RWA Tokenization & Compliance

**Research date:** 2026-08-05
**Method:** `gh` CLI (`gh search repos`, `gh search code`, `gh api`) + shallow clones + direct source reading. Every architectural claim below was read out of the actual `.sol`/`.rs`/`.go` file, not the README. Where only a README or a marketing page exists, that is stated explicitly.
**Scope note:** This is a descriptive inventory. No recommendations, no decisions.

---

## How to read this document

Repo metadata is reported as pulled from the GitHub API on 2026-08-05:

| Field | Meaning |
|---|---|
| Stars | `stargazers_count` — popularity, not quality. Most high-star repos in this space are dead. |
| Last push | `pushed_at` — activity on **any** branch. Where `main` is dormant but `develop` is live, that is called out. |
| Archived | GitHub archive flag. Archived = read-only, maintainer has walked away. |
| License | SPDX id. **Read this column carefully** — several "open source" RWA repos carry non-commercial or BUSL terms on the parts that matter. |

Three labels are used throughout for maturity:

- **PRODUCTION** — deployed, audited, real money has moved through it.
- **REFERENCE** — real, complete, compiles and tests, but is a spec implementation rather than a live deployment.
- **DEMO** — example/tutorial code, or a stub. Not usable as-is.
- **MARKETING** — announced, no public code found.

---
## 1. Token standards and their reference implementations

### 1.0 Standards status table — what is actually a finalised ERC

Checked directly against `ethereum/ERCs` and `ethereum/EIPs` file trees on 2026-08-05.

| Standard | Title | In `ethereum/ERCs`? | Status | Notes |
|---|---|---|---|---|
| **ERC-3643** | T-REX — Permissioned Tokens | `ERCS/erc-3643.md` | **Final** | The only *finalised* permissioned-security-token standard. |
| **ERC-7943** | uRWA — Universal Real World Asset Interface | `ERCS/erc-7943.md` | **Final** | Created 2025-06-10, already Final. Minimal interface, not a framework. |
| **ERC-7540** | Asynchronous ERC-4626 Tokenized Vaults | `ERCS/erc-7540.md` | **Final** | The RWA-relevant vault standard (settlement is not instant). |
| **ERC-7575** | Multi-Asset ERC-4626 Vaults | `ERCS/erc-7575.md` | **Final** | Splits share token from vault; Centrifuge V3 uses it. |
| **ERC-7518** | Dynamic Compliant Interop Security Token | `ERCS/erc-7518.md` | **Review** | ERC-1155-based. Author: Zoniqx. |
| **ERC-6960** | Dual Layer Token (DLT) | `ERCS/erc-6960.md` | **Draft** | Main-id / sub-id two-level fungibility. Author: Polytrade. |
| **ERC-8226** | Regulated Agent Mandate | `ERCS/erc-8226.md` | **Draft** | Created 2026-04-12. Compliance delegation layer for **AI agents** on tokenized regulated assets. Authors from Brickken + the uRWA author (Dario Lo Buglio). |
| **ERC-1400** | Security Token Standard | ❌ **NOT PRESENT** | never merged | Not in `ethereum/EIPs` either. It is a community doc, not an EIP. |
| ERC-1410 / 1594 / 1643 / 1644 | ERC-1400 sub-standards | ❌ **NOT PRESENT** | never merged | Same. |
| **ERC-1404** | Simple Restricted Token | ❌ **NOT PRESENT** | never merged | Same. Widely cited, never standardised. |
| ERC-3525 | Semi-Fungible Token | `ERCS/erc-3525.md` | Final | Used for some RWA/bond structures. |
| ERC-5484 / ERC-5192 | Consensual SBT / Minimal SBT | present | Final | Occasionally used as a KYC badge. |

> **Finding worth flagging:** the two most-cited "security token standards" in the industry — **ERC-1400 and ERC-1404 — are not EIPs at all.** Neither file exists in `ethereum/EIPs` or `ethereum/ERCs`. Every "ERC-1400 compliant" claim is a claim of conformance to an unmerged PR / community markdown.

---

### 1.1 ERC-3643 / T-REX (Tokeny) — the canonical permissioned security token

There are **two** repos and they are not the same code. This matters.

| | `TokenySolutions/T-REX` | `ERC-3643/ERC-3643` |
|---|---|---|
| Stars / forks | **273 / 231** | 152 |
| Last push | 2025-10-28 | 2026-06-11 (`develop`); `main` frozen at 2025-06-12 |
| **Archived** | ✅ **YES — read-only** | No |
| Language | Solidity | Solidity |
| License | GPL-3.0 **+ per-file CC-BY-NC-4.0 on compliance modules** | GPL-3.0 |
| npm | `@tokenysolutions/t-rex` v4.1.6 | `@erc3643org/erc-3643` v4.1.3 |
| `.sol` files | 86 | 66 |
| Latest release | 4.1.7-beta1 (2025-02-05) | 4.2.0-beta1 (2025-06-12) |
| Maturity | **PRODUCTION** (billions in tokenized assets claimed) | **REFERENCE** |

**The fork is a licensing event, not a mirror.** Commit `remove Tokeny contracts` (2025-02-02) on the association repo deleted, from the "official" standard repo:

```
removed  contracts/compliance/modular/modules/ConditionalTransferModule.sol
removed  contracts/compliance/modular/modules/CountryAllowModule.sol
removed  contracts/compliance/modular/modules/CountryRestrictModule.sol
removed  contracts/compliance/modular/modules/ExchangeMonthlyLimitsModule.sol
removed  contracts/compliance/modular/modules/MaxBalanceModule.sol
removed  contracts/compliance/modular/modules/TimeExchangeLimitsModule.sol
removed  contracts/compliance/modular/modules/TimeTransfersLimitsModule.sol
removed  contracts/compliance/modular/modules/TokenListingRestrictionsModule.sol
removed  contracts/compliance/modular/modules/TransferFeesModule.sol
removed  contracts/compliance/modular/modules/TransferRestrictModule.sol
removed  contracts/DVA/DVATransferManager.sol
removed  contracts/DVD/DVDTransferManager.sol
removed  contracts/roles/permissioning/agent/AgentManager.sol
removed  contracts/roles/permissioning/owner/OwnerManager.sol
```

The archived Tokeny repo's own CHANGELOG for v4.1.6 says why:

> "Added commercial licensing to all modules of compliance as they are part of Tokeny's IP."

And each module file now carries this header **in addition to** GPL-3.0:

> "This specific smart contract is also licensed under the Creative Commons Attribution-NonCommercial 4.0 International License (CC-BY-NC-4.0), which prohibits commercial use. For commercial inquiries, please contact Tokeny sàrl for licensing options."

**Net state of ERC-3643 in code, as of today:** the *framework* (Token, ModularCompliance, IdentityRegistry, TrustedIssuersRegistry, ClaimTopicsRegistry, TREXFactory, proxies) is GPL-3.0 and available in both repos. The *twelve concrete compliance rules* — country allow/restrict, max balance, supply limit, transfer limits, exchange limits, fees, conditional transfer, listing restrictions — exist **only** in the archived Tokeny repo under dual GPL/CC-BY-NC. The association repo ships `AbstractModule` + `TestModule` and nothing else.

#### Architecture (read from source)

Six contracts, all upgradeable behind a shared `TREXImplementationAuthority`:

```
Token (ERC-20 + IToken)
  ├── IIdentityRegistry      _tokenIdentityRegistry   → who is this wallet?
  │     ├── IdentityRegistryStorage  (address → {ONCHAINID, country})
  │     ├── ClaimTopicsRegistry      (which claim topics are required)
  │     └── TrustedIssuersRegistry   (which ClaimIssuers may attest each topic)
  └── IModularCompliance     _tokenCompliance         → is this transfer allowed?
        └── up to 25 IModule contracts
```

#### How transfer restriction is enforced — the exact code

`contracts/token/Token.sol`:

```solidity
function transfer(address _to, uint256 _amount) public override whenNotPaused returns (bool) {
    require(!_frozen[_to] && !_frozen[msg.sender], "wallet is frozen");
    require(_amount <= balanceOf(msg.sender) - (_frozenTokens[msg.sender]), "Insufficient Balance");
    if (_tokenIdentityRegistry.isVerified(_to) && _tokenCompliance.canTransfer(msg.sender, _to, _amount)) {
        _transfer(msg.sender, _to, _amount);
        _tokenCompliance.transferred(msg.sender, _to, _amount);
        return true;
    }
    revert("Transfer not possible");
}
```

`transferFrom` is byte-for-byte the same gate with `_from` substituted. Four things to notice, all of which are real design constraints an integrator inherits:

1. **`isVerified` is only ever called on `_to`.** The sender's identity is never re-verified on transfer. A wallet that passed KYC at mint and later lost its claim can still send.
2. **Two-phase design**: `canTransfer(...)` is a `view` pre-check, `transferred(...)` is the state-mutating post-hook. Modules that need counters (rolling volume limits) update in `transferred`, not in the check.
3. **The revert string is a single opaque `"Transfer not possible"`.** There is no reason code. ERC-3643 does *not* solve "tell the user why". (ERC-1404 does; CMTAT bridges both.)
4. **Wallet freeze and partial token freeze are on the token itself**, not in a module — `_frozen[]` and `_frozenTokens[]`.

`contracts/compliance/modular/ModularCompliance.sol` — the module loop:

```solidity
function canTransfer(address _from, address _to, uint256 _value) external view override returns (bool) {
    uint256 length = _modules.length;
    for (uint256 i = 0; i < length; i++) {
        if (!IModule(_modules[i]).moduleCheck(_from, _to, _value, address(this))) {
            return false;
        }
    }
    return true;
}
```

Hard cap: `require(_modules.length <= 24, "cannot add more than 25 modules")`. Every transfer is an unbounded-ish loop of external `STATICCALL`s — gas grows linearly with the number of rules, and there is no short-circuit ordering hint.

`contracts/registry/implementation/IdentityRegistry.sol` — `isVerified` is the expensive part:

```solidity
for (claimTopic = 0; claimTopic < requiredClaimTopics.length; claimTopic++) {
    IClaimIssuer[] memory trustedIssuers =
        _tokenIssuersRegistry.getTrustedIssuersForClaimTopic(requiredClaimTopics[claimTopic]);
    if (trustedIssuers.length == 0) {return false;}
    bytes32[] memory claimIds = new bytes32[](trustedIssuers.length);
    for (uint256 i = 0; i < trustedIssuers.length; i++) {
        claimIds[i] = keccak256(abi.encode(trustedIssuers[i], requiredClaimTopics[claimTopic]));
    }
    for (uint256 j = 0; j < claimIds.length; j++) {
        (foundClaimTopic, scheme, issuer, sig, data, ) = identity(_userAddress).getClaim(claimIds[j]);
        if (foundClaimTopic == requiredClaimTopics[claimTopic]) {
            try IClaimIssuer(issuer).isClaimValid(identity(_userAddress), requiredClaimTopics[claimTopic], sig, data)
                returns (bool _validity) { ... } catch { ... }
        }
    }
}
```

This is a nested loop over (required topics × trusted issuers), each iteration doing an external `getClaim` on the user's ONCHAINID contract **plus** an external `isClaimValid` on the issuer contract, which itself does `ecrecover`. A token requiring 3 claim topics with 3 trusted issuers each performs up to 9 `getClaim` + 9 `ecrecover` **per transfer**. The `try/catch` swallows issuer reverts and treats them as "invalid", so a self-destructed or reverting issuer silently blocks users.

#### The twelve compliance modules (archived repo only) — what each actually checks

| Module | `moduleCheck` logic (from source) |
|---|---|
| `CountryAllowModule` | `isCountryAllowed(_compliance, countryOf(_to))` — receiver country must be on an allowlist. |
| `CountryRestrictModule` | inverse — receiver country must not be on a blocklist. |
| `MaxBalanceModule` | `_IDBalance[compliance][identityOf(_to)] + _value <= _maxBalance` — cap is **per ONCHAINID, not per wallet**. |
| `SupplyLimitModule` | only fires on mint (`_from == address(0)`): `totalSupply() + _value <= _supplyLimits`. |
| `TimeTransfersLimitsModule` | rolling per-identity counters over N configurable time windows; skips agents and mints. |
| `TimeExchangeLimitsModule` | same, but only when the receiver's ONCHAINID is tagged as an exchange. |
| `ExchangeMonthlyLimitsModule` | the older single-window version of the above. |
| `TransferRestrictModule` | pure allowlist of addresses: passes if **either** `_from` or `_to` is allowed. |
| `ConditionalTransferModule` | `isTransferApproved(keccak256(from,to,value,token))` — every transfer must be pre-approved by an agent. This is the manual-approval workflow. |
| `TokenListingRestrictionsModule` | **investor-side** opt-in/opt-out: an investor whitelists/blacklists which tokens may be sent to them. Prevents unsolicited security-token airdrops. |
| `TransferFeesModule` | `moduleCheck` returns `true` unconditionally; the whole module works in `moduleTransferAction` (post-hook), which pulls a fee. |
| `MaxBalanceModule` "preset" | requires an off-chain-computed pre-population of balances before it can be attached to a live token. |

Modules are `AbstractModuleUpgradeable` (ERC-1967 via `ModuleProxy`) since v4.1.4. `isPlugAndPlay()` distinguishes modules that can be bound to a live token from ones that need state pre-loading.

#### What an integrator has to implement

Deployment is one call, `TREXFactory.deployTREXSuite(salt, TokenDetails, ClaimDetails)`:

```solidity
struct TokenDetails {
    address owner; string name; string symbol; uint8 decimals;
    address irs;              // reuse an existing IdentityRegistryStorage, or 0 to deploy new
    address ONCHAINID;        // the *token's own* identity
    address[] irAgents;       // ≤5
    address[] tokenAgents;    // ≤5
    address[] complianceModules;
    bytes[]   complianceSettings;   // ≤30 setup calls
}
struct ClaimDetails {
    uint256[] claimTopics;    // ≤5
    address[] issuers;        // ≤5
    uint256[][] issuerClaims;
}
```

So the on-chain part is nearly free. **The work an integrator actually owns is entirely off-chain**: run (or buy) a `ClaimIssuer` that signs KYC claims, deploy an ONCHAINID per investor, get the claim written into that identity, and operate the `AgentRole` keys. `TREXGateway` adds deployer allowlisting, deployment fees and per-deployer discounts on top — i.e. it is designed for a *tokenization-platform* business model, not a single issuer.

**Centralisation surface**: `onlyAgent` can `mint`, `burn`, `forcedTransfer`, `setAddressFrozen`, `freezePartialTokens`, `pause`, and `recoveryAddress`. `recoveryAddress(lostWallet, newWallet, investorOnchainID)` moves an entire balance if the new wallet holds a purpose-1 key on the identity — a real seize-and-reissue capability by design.

#### What ERC-3643 does NOT solve

- No reason codes on rejection (single opaque revert).
- No sender-side verification on transfer.
- No privacy: country, identity address, and every claim topic are public on-chain. `isVerified` leaks the full compliance graph.
- No cross-chain identity. `IdentityRegistryStorage` is per-chain; the same investor needs a separate ONCHAINID deployment and re-attested claims on every chain.
- No DEX/AMM compatibility out of the box — a Uniswap pool contract has no ONCHAINID, so it fails `isVerified`. (Tokeny shipped forked `uniswap-interface` / `uniswap-v2-sdk-trex` repos in 2022 to experiment with this; both are 1-star and dead. A 2026 attempt exists: `DOWGO/permissioned-erc3643` — "ERC-3643 to Uniswap v4 PermissionedPools bridge", 0 stars.)
- No NAV / pricing / corporate actions / dividend distribution. Purely a transfer-control layer.
- No settlement (DvP) in the association repo — `DVDTransferManager` and `DVATransferManager` were removed with the rest of Tokeny's IP.
- Gas is unbounded-ish in two dimensions (claim topics × issuers, and module count).

---

### 1.2 ERC-1400 family — Consensys UniversalToken

| Field | Value |
|---|---|
| Repo | `Consensys/UniversalToken` |
| Stars / forks | 354 / 195 |
| Last push | 2024-06-24 |
| **Archived** | ✅ **YES** |
| Language | JavaScript (contracts in Solidity) |
| License | Apache-2.0 |
| Maturity | **REFERENCE**, abandoned |

Also relevant: `SecurityTokenStandard/EIP-Spec` (115 stars, last push 2022-12-10) — the original Polymath-authored spec repo. Both dead.

**Architecture.** `ERC1400.sol` is a partition-based token (`bytes32 partition` = tranche/class, e.g. locked vs unlocked, Reg-D vs Reg-S). Compliance is delegated through **ERC-1820 interface registry hooks** rather than a directly-wired module list:

```solidity
string constant internal ERC1400_TOKENS_CHECKER   = "ERC1400TokensChecker";
string constant internal ERC1400_TOKENS_VALIDATOR = "ERC1400TokensValidator";
...
validatorImplementation = interfaceAddr(address(this), ERC1400_TOKENS_VALIDATOR);
IERC1400TokensValidator(validatorImplementation)
    .tokensToValidate(msg.data, partition, operator, from, to, value, data, operatorData);
```

Sender-side and recipient-side hooks also exist (`ERC1400TokensSender` on `from`, `ERC1400TokensRecipient` on `to`), resolved via ERC-1820 on the *user's* address — genuinely more flexible than ERC-3643, and genuinely more gas.

`ERC1400TokensValidator.sol` is the reference compliance module and implements per-token feature flags:

- `_whitelistActivated[token]` / `_blacklistActivated[token]` (role-based allow/deny lists)
- `_granularityByPartitionActivated[token]`
- `_holdsActivated[token]` — escrow/hold primitives with `HoldStatusCode`
- **certificate validation** — `_functionSupportsCertificateValidation(payload)`: the issuer signs an off-chain certificate (nonce- or salt-based) that the token verifies on-chain. This is the "off-chain approval, on-chain enforcement" pattern, and it is the only mainstream security-token codebase that ships it.

Interfaces present: `IERC1643` (documents), `IERC20HoldableToken`, `IHoldableERC1400TokenExtension`. Tools: `FundIssuer.sol`, `Swaps.sol` (DvP), `BatchTokenIssuer.sol`, `BatchBalanceReader.sol`.

**What it does NOT solve.** It is archived and pinned to an old Solidity/OpenZeppelin generation. ERC-1820 is a global singleton registry — an extra `STATICCALL` per hook per transfer, and a foot-gun (any address can register an implementer for itself). The partition model is powerful but no wallet, explorer, or DeFi protocol understands partitions, so in practice issuers collapse to a single default partition and lose the point. No identity layer at all — it assumes you bring your own allowlist. Certificate validation requires a live signing service; if that service is down, the token is frozen.

---

### 1.3 ERC-1404 — Simple Restricted Token

| Field | Value |
|---|---|
| Repo | `simple-restricted-token/simple-restricted-token` |
| Stars | 85 |
| Last push | 2024-02-23 |
| License | none declared |
| Maturity | **REFERENCE**, effectively abandoned — `pragma solidity ^0.4.24` |

The entire standard is two functions:

```solidity
contract ERC1404 is ERC20 {
    function detectTransferRestriction (address from, address to, uint256 value) public view returns (uint8);
    function messageForTransferRestriction (uint8 restrictionCode) public view returns (string);
}
```

That is the whole idea and it is a good one: **a machine-readable rejection code plus a human-readable message**. This is the single thing ERC-3643 lacks. `MessagesAndCodes.sol` is a small library for registering code→message pairs.

The repo also contains adapters showing the lineage of the space: `token/R-Token/` (Harbor's RegulatedToken + `RegulatorService` + `ServiceRegistry`) and `token/ST20/` (Polymath's ST-20). Example restrictions in `examples/`: `BasicWhitelistToken`, `ManagedWhitelistToken` (send/receive lists separately), `MaxNumShareholdersToken`, `MaxOwnershipStakeToken`, `IndivisibleToken`.

**What it does NOT solve.** Everything except the error code. No identity, no issuer, no revocation, no upgrade path, no modules. Solidity 0.4 means it cannot be used as-is. Its real legacy is that the *interface* got absorbed: CMTAT ships `draft-IERC1404.sol` and a `RuleEngineERC1404` variant, which is how the reason-code idea survives in maintained code.

---

### 1.4 ERC-7943 — uRWA (Universal RWA Interface) — **the newest and most consequential**

**Status: Final.** Authors: Dario Lo Buglio (@xaler5), Tino Martinez Molina, Mihai Colceriu (Brickken-affiliated). Created 2025-06-10.

Reference implementation lives in the ERCs repo itself: `ethereum/ERCs → assets/erc-7943/contracts/{IERC7943.sol, uRWA20.sol, uRWA721.sol, uRWA1155.sol}`.
**Production-grade implementation: `OpenZeppelin/openzeppelin-community-contracts`.**

The interface is deliberately tiny — three variants (Fungible / NonFungible / MultiToken), six functions each:

```solidity
interface IERC7943Fungible is IERC165 {
    event ForcedTransfer(address indexed from, address indexed to, uint256 amount);
    event Frozen(address indexed account, uint256 amount);
    error ERC7943CannotSend(address account);
    error ERC7943CannotReceive(address account);
    error ERC7943CannotTransfer(address from, address to, uint256 amount);
    error ERC7943InsufficientUnfrozenBalance(address account, uint256 amount, uint256 unfrozen);

    function forcedTransfer(address from, address to, uint256 amount) external returns (bool result);
    function setFrozenTokens(address account, uint256 amount) external returns (bool result);
    function canSend(address account)    external view returns (bool allowed);
    function canReceive(address account) external view returns (bool allowed);
    function getFrozenTokens(address account) external view returns (uint256 amount);
    function canTransfer(address from, address to, uint256 amount) external view returns (bool allowed);
}
```

Note what it standardises that nothing else did: **`canSend` and `canReceive` as separate, publicly callable predicates**, plus **typed custom errors** (the ERC-1404 reason-code idea, done in modern Solidity), plus **`forcedTransfer` and freeze as first-class standard functions** rather than vendor extensions.

It deliberately says nothing about *how* you decide. There is no identity registry, no module system, no claim model. It is the DeFi-integration surface — the thing an AMM or lending market can call to ask "can I hold this?" without knowing anything about ERC-3643 or CMTAT.

#### OpenZeppelin's implementation

`OpenZeppelin/openzeppelin-community-contracts` (89 stars, pushed 2026-08-04, MIT) `contracts/token/ERC20/extensions/`:

```
ERC20Allowlist.sol      ERC20Blocklist.sol      ERC20Collateral.sol
ERC20Custodian.sol      ERC20Freezable.sol      ERC20Restricted.sol
ERC20uRWA.sol           ERC4626Fees.sol         ERC7540.sol
ERC7540AdminDeposit.sol ERC7540AdminRedeem.sol  ERC7540DelayDeposit.sol
ERC7540DelayRedeem.sol  ERC7540SyncDeposit.sol  ERC7540SyncRedeem.sol
```

`ERC20uRWA` composes `ERC20 + ERC165 + ERC20Freezable + ERC20Restricted + IERC7943Fungible`. The enforcement point:

```solidity
function _update(address from, address to, uint256 value) internal virtual override {
    ...
    if (from != address(0)) require(canSend(from), ERC20UserRestricted(from));   // not minting
    if (to   != address(0)) require(canReceive(to), ERC20UserRestricted(to));    // not burning
    ...
}
```

`ERC20Restricted` is the allow/deny primitive, and it is a three-state enum rather than a boolean — which is the correct model and is rarer than it should be:

```solidity
abstract contract ERC20Restricted is ERC20 {
    enum Restriction {
        DEFAULT, // User has no explicit restriction
        BLOCKED, // User is explicitly blocked
        ALLOWED  // User is explicitly allowed
    }
    mapping(address account => Restriction) private _restrictions;
    function getRestriction(address account) public view virtual returns (Restriction);
    function canTransact(address account) public view virtual returns (bool);
    function _blockUser(address account) internal virtual;
    function _allowUser(address account) internal virtual;
    function _resetUser(address account) internal virtual;
}
```

The shipped default is **blocklist semantics** — `canTransact` returns `getRestriction(account) != Restriction.BLOCKED` (i.e. DEFAULT and ALLOWED both pass), USDC-style. The source's own docstring gives the one-line override for **allowlist semantics** (security-token style):

```solidity
function canTransact(address account) public view virtual override returns (bool) {
    return getRestriction(account) == Restriction.ALLOWED;
}
```

Same contract, three states, one line to flip the polarity. `_checkRestriction` then does `require(canTransact(account), ERC20UserRestricted(account))`.

`ERC20Custodian` is the freeze primitive: `frozen(user)`, `freeze(user, amount)` gated by `_isCustodian`, and `availableBalance(account)`.

`ERC20Collateral` is **on-chain proof-of-reserve as a token extension**, and it is 15 lines:

```solidity
function _update(address from, address to, uint256 value) internal virtual override {
    super._update(from, to, value);
    if (from == address(0)) {                       // minting only
        (uint256 amount, uint48 timestamp) = collateral();
        uint48 expiration = timestamp + liveness();
        if (expiration < clock()) revert ERC20ExpiredCollateral(timestamp, expiration);
        uint256 supply = totalSupply();
        if (supply > amount) revert ERC20ExceededSupply(supply, amount);
    }
}
```

The integrator implements one abstract function, `collateral() returns (uint256 amount, uint48 timestamp)` — wire it to a Chainlink PoR feed, an attestation, or anything. Both **staleness** and **over-issuance** are enforced. This is the cleanest PoR-guard code found anywhere in this survey.

**What ERC-7943 does NOT solve.** It is an interface, not a system — you still must build or buy the identity/claims layer behind `canSend`/`canReceive`. No partitions, no reason codes beyond the four typed errors, no cross-chain story, no settlement, no corporate actions. And `canTransfer` being a public view means the compliance predicate is fully enumerable off-chain — anyone can map the allowlist by brute force.

---

### 1.5 ERC-7518 — Zoniqx DyCIST

| Field | Value |
|---|---|
| Repo | `zoniqx/erc7518_reference` |
| Stars | 4 |
| Last push | 2025-12-02 |
| Language | Solidity (Foundry) |
| License | GPL-3.0 |
| Maturity | **REFERENCE** — thin, single-vendor |

ERC-1155-based. Each `id` is a partition; the standard adds compliance + wrapping. `IERC7518` surface:

```solidity
function canTransfer(address from, address to, uint id, uint amount, bytes calldata data) external view returns (bool);
function lockTokens(address account, uint id, uint amount, uint releaseTime) external returns (bool);
function forceTransfer(...); function forceTokenUnlock(...);
function freeze(address account, bytes memory data) external returns (bool);
function unFreeze(...);
function restrictTransfer(uint id) external returns (bool);
function setWrappedTokenAddress(uint256 id, address token) external returns (bool);
function wrapToken(uint256 id, uint256 amount, bytes calldata data) external returns (bool);
function wrapTokenFromPartition(...); function unwrapToken(...);
```

Modules in `src/module/`: `FreezeAddress`, `RestrictTransfer`, `TokenLock`, `Payout`, `PaymentTracker`, `IssuerFactory`, `ERC1155Permit`, `ERC1155AllowanceWrapper`, `ERC2771Context`. Compliance is fronted by `CompliTo.sol`, whose interface is only `verifySignature(...)` / `batchVerifySignature(...)` — i.e. **the compliance decision is made off-chain by Zoniqx's service and delivered as a signature**. That is the whole model.

**What it does NOT solve.** It is a vendor product with a spec number attached. `ICompliTo` has no notion of identity, revocation, or issuer registry — it verifies a signature. `wrapToken` is the interesting part (turn a partition into a plain ERC-20 for DeFi), but the wrapped token then escapes the compliance gate unless the wrapper itself is restricted, and the reference does not demonstrate that end-to-end. 4 stars; no third-party adoption found.

---

### 1.6 ERC-6960 — Dual Layer Token (Polytrade)

| Repo | Stars | Last push | Notes |
|---|---|---|---|
| `Aboudjem/ERC-6960` | 10 | 2023-11-22 | reference impl by the EIP author |
| `polytrade-finance/dual-layer-token` | 10 | 2023-09-01 | Polytrade's own |
| `polytrade-finance/marketplace-sc` | 0 | 2025-07-18 | the live-ish product |

Status **Draft**. The idea: `mainId` + `subId` two-level identifiers, so an invoice pool (mainId) can hold many individual invoices (subId) that are each fungible within themselves. It is ERC-1155 with an extra dimension, aimed at trade-finance/invoice factoring.

**What it does NOT solve.** No compliance layer at all — it is purely an accounting/identifier standard. Everything about who may hold it is left to the implementer. Adoption is essentially Polytrade only; the reference repos have been static since 2023. Draft status after 3 years is itself the finding.

---

### 1.7 ERC-4626 / ERC-7540 / ERC-7575 — vaults in RWA

Plain **ERC-4626** is used constantly in RWA (Maple pools, OpenEden TBILL, Superstate) but it is a poor fit and everyone works around the same two problems:

1. **Redemption is not instant.** T-bills settle T+1/T+2; private credit is 30–90 days. ERC-4626's `redeem()` promises synchronous settlement. Every RWA protocol therefore bolts on a withdrawal queue (Maple's `WithdrawalManager`, Centrifuge's epochs).
2. **`totalAssets()` is an oracle.** For an RWA vault the NAV is an off-chain fact. `totalAssets()` becomes a trusted-writer surface, which is the single largest centralisation point in most RWA vaults.

**ERC-7540 (Final)** standardises the fix: request/claim asynchrony.

OpenZeppelin's `ERC7540.sol` (community-contracts) is the reference to read. Key surface:

```solidity
abstract contract ERC7540 is ERC165, ERC20, IERC4626, IERC7540, IERC7575Share {
    mapping(address owner => mapping(address controller => bool)) private _isOperator;
    function setOperator(address operator, bool approved) public returns (bool);
    function pendingDepositRequest(uint256 requestId, address controller)   public view returns (uint256);
    function claimableDepositRequest(uint256 requestId, address controller) public view returns (uint256);
    function pendingRedeemRequest(uint256 requestId, address controller)    public view returns (uint256);
    function claimableRedeemRequest(uint256 requestId, address controller)  public view returns (uint256);
    function totalPendingDepositAssets() public view virtual returns (uint256);
    function totalPendingRedeemShares()  public view virtual returns (uint256);
}
```

Plus six composable policy mixins, which is the genuinely useful part: `ERC7540SyncDeposit` / `ERC7540SyncRedeem` (one side instant), `ERC7540DelayDeposit` / `ERC7540DelayRedeem` (time-locked), `ERC7540AdminDeposit` / `ERC7540AdminRedeem` (operator fulfils manually). An RWA fund that takes instant subscriptions but queues redemptions is `ERC7540SyncDeposit + ERC7540AdminRedeem`.

**ERC-7575 (Final)** separates the share token from the vault contract, allowing one share token with multiple asset entry points — Centrifuge V3's structure.

**Ecosystem tooling for ERC-7540 is thin.** The whole public surface is: `Recon-Fuzz/erc7540-reusable-properties` (14 stars — invariant tests), `hemilabs/viem-erc7540` (0 stars), `ondefy/erc7540-wrapper` (2), `Arkonix-finance/arkonix-vault-sdk` (1). No widely-adopted frontend SDK, no subgraph standard, no aggregator support.

**What vaults do NOT solve.** No transfer restriction on the *share* token — a compliant vault must separately make its share an ERC-3643/uRWA/restricted token, and then the share can't be used as DeFi collateral. No NAV attestation standard (see §5). No fee/waterfall standard beyond `ERC4626Fees`.

---

### 1.8 Permissioned ERC-20 patterns in production (non-standard)

The largest permissioned tokens by value do not use any of the above. They use hand-rolled blocklists.

| Repo | Stars | Last push | License | Pattern |
|---|---|---|---|---|
| `circlefin/stablecoin-evm` (was `centrehq/centre-tokens`) | **782** | 2026-06-26 | Apache-2.0 | `blacklist(address)` + `blacklister` role + `pause` + `rescuer`. Deny-by-exception. FiatTokenV2_2. **PRODUCTION** — USDC/EURC. |
| `paxosglobal/usdp-contracts` | 177 | 2026-01-06 | MIT | `setLawEnforcementRole`, `freeze`/`unfreeze`/`wipeFrozenAddress`. **PRODUCTION** — USDP/PYUSD lineage. |
| `fireblocks/fireblocks-smart-contracts` | 8 | 2025-07-21 | AGPL-3.0 | pluggable `IAccessRegistry` (see §4). |

The Circle model is worth naming precisely because it is the one that actually scaled: **no identity, no claims, no registry — a single `blacklisted` mapping and an off-chain compliance team with a key.** Everything in §1.1–1.6 is an attempt to be more principled than this, and none of them has moved comparable value.

---

### 1.9 Non-EVM permissioned token primitives

**Solana — Token-2022 Transfer Hooks.** `solana-program/token-2022` (205 stars, Apache-2.0, pushed 2026-08-04) is the base. The Transfer Hook extension lets a mint designate a program invoked on every transfer, which is the SVM equivalent of `moduleCheck`. Real wrapper: `LoopscaleLabs/rwa-token` (30 stars, MIT, last push 2024-10-08) — "wrapper and extension program for Solana Token Extensions that creates a uniform approach to permissioned tokens on SVM". Everything else found is tutorial-grade: `pawsengineer/spl-token-2022-transfer-hook-anchor` (23), `buffalojoec/transfer-hook-order-tracker` (16), `sks006/solana-compliance-hook` (0), `Yashb404/jetty` (2), `Yonkoo11/multihook` (0, allowlist + OFAC). **There is no Solana equivalent of T-REX or CMTAT with real adoption.**

**Stellar/Soroban.** `OpenZeppelin/stellar-contracts` (94 stars, Rust, pushed 2026-08-04) is the credible base library. RWA-specific work is nascent (`VERITOKEN-xx/Veritoken`, `Kevin737866/stellar-asset-tokenization-suite` — both 0 stars, 2026).

**Other chains.** CMTA has ported its standard widely — `CMTAT-Solana` (spec only), `CMTAT-Canton`, `CMTAT-Tezos-FA2`, `private-CMTAT-aztec` (Noir). `kadena-io/RWA-token` (2 stars, Pact). `fcroiseaux/ERC3643-Cairo` and `luishsr/erc3643_starknet` (Starknet, 2 and 0 stars). All effectively single-author.

---

### 1.10 Historical reference implementations (dead, but the lineage matters)

| Repo | Stars | Last push | State |
|---|---|---|---|
| `TokenMarketNet/smart-contracts` | 1328 | 2022-12-08 | dead — the 2017-era STO contract set |
| `PolymathNetwork/polymath-core` | 333 | 2024-06-18 | dead — ST-20, `modules/{TransferManager,STO,Checkpoint,PermissionManager,Burn,Wallet}` + `ModuleFactory`. The modular-compliance idea originates here. |
| `TokenMarketNet/sto` | 98 | 2022-12-08 | dead — Python STO manager |
| `SecurityTokenStandard/EIP-Spec` | 115 | 2022-12-10 | dead — the ERC-1400 spec home |

Polymath's `TransferManager` module pattern → Tokeny's `IModule` → TokenF's `AbstractRegulatoryModule` → Chainlink ACE's `Policy` is one continuous idea, re-implemented four times in eight years.

---

## 2. Identity / compliance on-chain primitives

All facts read from source (cloned or fetched via `gh api`). Metadata pulled 2026-08-05.

### 2.0 Master metadata table

| # | Repo | ★ | Forks | Last push | Lang | License | Archived |
|---|---|---|---|---|---|---|---|
| 1 | `onchain-id/solidity` | 202 | 67 | 2026-07-25 | TypeScript (Sol contracts) | GPL-3.0 | no |
| 1b | `TokenySolutions/T-REX` (holds `IdentityRegistry`) | 273 | 231 | 2025-10-28 | Solidity | GPL-3.0 | **YES** |
| 1c | `ERC-3643/erc3643-packages` | 10 | 8 | 2024-02-07 | TypeScript | none | no (dormant) |
| 2 | `circlefin/verite` | 141 | 63 | 2025-03-03 | TypeScript | MIT | **YES** |
| 3 | `ethereum-attestation-service/eas-contracts` | 318 | 130 | 2026-07-16 | TypeScript (Sol) | MIT | no |
| 3b | `ethereum-attestation-service/eas-sdk` | 140 | 59 | 2026-05-29 | TypeScript | MIT | no |
| 4 | `Consensys/linea-attestation-registry` (Verax) | 176 | 98 | 2026-08-01 | TypeScript (Sol) | MIT | no |
| 5 | `iden3/contracts` | 102 | 43 | 2026-08-03 | TypeScript (Sol) | GPL-3.0 | no |
| 5b | `0xPolygonID/contracts` | 102 | 45 | 2026-06-16 | TypeScript (Sol) | GPL-3.0 | no |
| 5c | `0xPolygonID/js-sdk` | 73 | 45 | 2026-06-18 | TypeScript | Apache-2.0 | no |
| 6 | `zkPassOfficial/zkPass-tutorial-examples` (only public on-chain verifier source) | 25 | 12 | 2025-03-17 | TypeScript | Apache-2.0 | no |
| 6b | `zkPassOfficial/Transgate-JS-SDK` | 40 | 20 | 2025-10-21 | TypeScript | none | no |
| 7 | `Galxe/identity-protocol` | 24 | 10 | 2026-03-10 | Circom | MIT | no |
| 8 | `identity-com/on-chain-identity-gateway` (TS SDK + CLI only) | 58 | 19 | 2024-08-08 | TypeScript | MIT | no |
| 8b | `identity-com/gateway-protocol-evm` (**actual Solidity**) | 1 | 0 | 2025-01-24 | TypeScript | none | no |
| 9 | Quadrata — **org deleted (404)**; mirror `metatrust-benchmark-repo-org/QuadrataNetwork-passport-contracts` | 0 | — | 2022-09-06 | Solidity | BUSL-1.1 in headers | no |
| 10 | `coinbase/verifications` | 121 | 32 | 2024-08-14 | Solidity | MIT | no |

Adjacent, found in sweeps: `worldcoin/world-id-contracts` (195★, 2026-03-26, MIT), `passportxyz/passport` (1,226★, 2026-08-03, active — Gitcoin Passport successor), `sismo-core/sismo-badges` (15,891★ but **last push 2023-10-03 — dead**), `solana-foundation/solana-attestation-service` (73★, Rust, 2025-12-01), `EthSign/sign-protocol-evm` (6★ — the public EVM repo is tiny despite Sign Protocol's marketing), `Nexera-Foundation/erc7208-core` (0★).

---

### 2.1 ONCHAINID — `onchain-id/solidity`

**One line:** ERC-734/735 identity contract per user; issuers sign claims off-chain, the claim + signature is stored *inside the user's own identity contract*, and a `Verifier` re-checks the signature at read time.

**Key files:** `contracts/Identity.sol` (599 lines, ERC-734 keys + ERC-735 claims) · `contracts/ClaimIssuer.sol` · `contracts/storage/Structs.sol` + `Storage.sol` · `contracts/verifiers/Verifier.sol` · `contracts/factory/IdFactory.sol` (CREATE2 deployment, wallet linking) · `contracts/gateway/Gateway.sol` (signature-gated deployment) · `contracts/proxy/IdentityProxy.sol` + `ImplementationAuthority.sol`. ERC-3643 side (archived): `TokenySolutions/T-REX → contracts/registry/implementation/IdentityRegistry.sol`.

**Credential representation** (`contracts/storage/Structs.sol`):

```solidity
struct Claim {
    uint256 topic;
    uint256 scheme;
    address issuer;
    bytes   signature;
    bytes   data;
    string  uri;
}
```

Stored as `mapping(bytes32 => Claim) internal _claims;` plus `mapping(uint256 => bytes32[]) internal _claimsByTopic;`.

**Critical design fact:** `claimId = keccak256(abi.encode(_issuer, _topic))` — **one claim per (issuer, topic) pair per identity**. Re-adding overwrites (`ClaimChanged` instead of `ClaimAdded`). Keys: `struct Key { uint256[] purposes; uint256 keyType; bytes32 key; }`, purposes 1 = MANAGEMENT, 2 = ACTION, 3 = CLAIM.

**Revocation — two independent mechanisms:**

1. Issuer-side, in `ClaimIssuer.sol`: `mapping(bytes => bool) public revokedClaims;` keyed **by the raw signature bytes**. `revokeClaimBySignature(bytes calldata signature)` and `revokeClaim(bytes32 _claimId, address _identity)`. Read via `isClaimRevoked(bytes memory _sig)`.
2. Holder/issuer deletion: `Identity.removeClaim(bytes32 _claimId)` — `onlyClaimKey`, deletes storage, emits `ClaimRemoved`.

**How a consuming contract checks it:**

```solidity
IClaimIssuer(issuer).isClaimValid(IIdentity _identity, uint256 claimTopic, bytes sig, bytes data) returns (bool)
Verifier.verify(address identity) returns (bool isVerified)
IdentityRegistry.isVerified(address _userAddress) returns (bool)   // ERC-3643 token path
```

`isClaimValid` recomputes `keccak256(abi.encode(_identity, claimTopic, data))`, prefixes `"\x19Ethereum Signed Message:\n32"`, `ecrecover`s, hashes the recovered address, then requires `keyHasPurpose(hashedAddr, 3) && !isClaimRevoked(sig)`.

**Gas / practicality.** `Verifier.verify()` is a nested triple loop — per required topic × per trusted issuer × claimIds, each doing an external `getClaim` (returns `bytes` + `string uri`) and an external `isClaimValid` (an `ecrecover` + storage read on the issuer). Hence the hard caps in code: `require(length < 15, "cannot require more than 15 topics")`, `require(claimTopics.length <= 15)`, `require(trustedIssuers.length < 50)`. `IdentityRegistry.isVerified` is the same loop, called on **every transfer** of an ERC-3643 token. Each claim write stores a 65-byte signature + dynamic `data` + `string uri`. Revocation lookup is a mapping keyed on a 65-byte dynamic key — hashing the whole signature on every check.

**What it does NOT solve.** No privacy — topic and issuer are public; the *existence* of a KYC claim from a named issuer is public. **No expiry primitive: the `Claim` struct has no expiration field at all** — time-bounding must be encoded in `data` and enforced by a custom verifier. No global claim registry — you must know the identity address (via `IdFactory.getIdentity(wallet)`). Revocation is per-signature and lives on the issuer contract, so consumers must call out to each issuer; an unreachable issuer is caught and treated as invalid. One claim per (issuer, topic) — no history, no concurrent attestations. And the canonical token suite (`T-REX`) is archived.

---

### 2.2 Verite (Circle) — `circlefin/verite` — **ARCHIVED / DEAD**

**Status: `archived = true`.** Last commit 2025-03-03; last substantive code commit 2024-07-02 (a CI node bump). Last real feature work: 2023.

**One line:** Off-chain W3C Verifiable Credentials (the JS SDK is the product); the on-chain part is a *sample* `VerificationRegistry` where whitelisted verifiers post EIP-712-signed "this address passed" receipts.

**Key files:** `packages/contract/contracts/{IVerificationRegistry,VerificationRegistry,PermissionedToken,ThresholdToken}.sol` · `packages/verite/` (the SDK — issuance, presentation, StatusList2021 revocation) · `packages/solana/`.

```solidity
struct VerificationRecord {
    bytes32 uuid; address verifier; address subject;
    uint256 entryTime; uint256 expirationTime; bool revoked;
}
struct VerificationResult { string schema; address subject; uint256 expiration; }  // what the verifier signs
struct VerifierInfo { bytes32 name; string did; string url; address signer; }
```

It is a **registry of verifiers, not of credentials.** `addVerifier`/`updateVerifier`/`removeVerifier` are `onlyOwner`. A registered verifier calls `registerVerification(VerificationResult, bytes signature)`; the contract rebuilds the EIP-712 digest `keccak256("VerificationResult(string schema,address subject,uint256 expiration)")` via `_hashTypedDataV4`, recovers the signer, requires a match. **The VC itself never touches the chain** — only a boolean-ish receipt.

**Revocation:** `revokeVerification(bytes32 uuid)` — `onlyVerifier`, sets `revoked = true`. `removeVerification` deletes the record; the source itself notes *"Nothing is truly 'deleted' from on-chain storage."* Off-chain the SDK uses StatusList2021 bitstrings.

**Consumption:** `IVerificationRegistry(registry).isVerified(address subject) returns (bool)`. `PermissionedToken._beforeTokenTransfer` calls `_validCounterparty(from)` and `_validCounterparty(to)`. `isVerified` walks `_verificationsForSubject[subject]` and returns true on the first non-expired record — an unbounded loop.

**What it does NOT solve.** Everything real. It is explicitly sample code. No schema registry, no cross-app reuse, no on-chain privacy, no canonical mainnet instance. And Circle abandoned it.

---

### 2.3 Ethereum Attestation Service (EAS)

`ethereum-attestation-service/eas-contracts` (318★, MIT, active 2026-07-16) + `eas-sdk` (140★).

**One line:** Two global singleton contracts — a permissionless `SchemaRegistry` and an `EAS` attestation store — with optional per-schema `resolver` hooks for policy.

**Key files:** `contracts/Common.sol` (the `Attestation` struct) · `contracts/EAS.sol` (776 lines) · `contracts/SchemaRegistry.sol` · `contracts/resolver/SchemaResolver.sol` + `examples/` (10 resolvers) · `contracts/eip1271/EIP1271Verifier.sol` · `contracts/eip712/proxy/EIP712Proxy.sol` + `examples/PermissionedEIP712Proxy.sol` · `contracts/Indexer.sol` · SDK: `src/offchain/offchain.ts`, `src/private-data.ts`, `src/schema-encoder.ts`.

```solidity
struct Attestation {
    bytes32 uid; bytes32 schema;
    uint64 time; uint64 expirationTime; uint64 revocationTime;
    bytes32 refUID; address recipient; address attester;
    bool revocable; bytes data;
}
struct SchemaRecord { bytes32 uid; ISchemaResolver resolver; bool revocable; string schema; }
```

Storage: `mapping(bytes32 uid => Attestation) private _db;`. Schema UID = `keccak256(abi.encodePacked(schema, resolver, revocable))` — content-addressed, registerable once. Attestation UID = `keccak256(abi.encodePacked(schema, recipient, attester, time, expirationTime, revocable, refUID, data, bump))` with a `bump` collision loop — so **two identical attestations in the same block get different UIDs**, and UIDs are not deterministic from content.

**Revocation — three mechanisms:**
1. On-chain `revoke`/`multiRevoke`/`revokeByDelegation`. `_revoke` requires `attestation.attester == revoker` (**only the original attester**, hard `AccessDenied()`), requires `revocable`, requires not already revoked. Sets `revocationTime`. Data is never deleted.
2. Off-chain `revokeOffchain(bytes32 data)` → `mapping(address revoker => mapping(bytes32 data => uint64))`. This is how never-posted signed attestations get revoked with one ~20k-gas SSTORE.
3. Schema-level irrevocability: `if (!schemaRecord.revocable && request.revocable) revert Irrevocable();`.

Also `timestamp(bytes32 data)` / `getTimestamp` for cheap proof-of-existence.

**Consumption:**

```solidity
IEAS(eas).getAttestation(bytes32 uid) external view returns (Attestation memory);
IEAS(eas).isAttestationValid(bytes32 uid) external view returns (bool);
```

**Critical:** `isAttestationValid` is literally `return _db[uid].uid != EMPTY_UID;` — **it does not check expiry or revocation.** Integrators must do it themselves (Coinbase wrote a library for exactly this — §2.10). There is also **no recipient→attestation lookup in `EAS.sol`**; you need `contracts/Indexer.sol` (`getReceivedAttestationUIDs(recipient, schemaUID, start, length, reverseOrder)`), an app-specific indexer, or an off-chain graph.

**Resolvers** (`SchemaResolver.sol`): `onAttest(Attestation calldata, uint256 value) returns (bool)` / `onRevoke(...)`, both `onlyEAS`. `isPayable()` defaults false and a non-payable resolver reverts on ETH receipt.

**Off-chain attestations (SDK):** EIP-712, domain `"EAS Attestation"`, three versions; V2 adds a `salt`. `src/private-data.ts` implements selective disclosure via an OpenZeppelin `StandardMerkleTree` over `[type, name, abi.encode(value), salt]` tuples, `generateMultiProof(indexes)` / `verifyMultiProof(root, proof)`. Only the root goes on-chain.

**Deployment / gas.** Every attestation SSTOREs a full 10-field struct including dynamic `bytes` — roughly 5 cold slots plus dynamic data, which is why the useful deployments are all L2. Deployed as an **OP-Stack predeploy**: EAS `0x4200000000000000000000000000000000000021`, SchemaRegistry `...0020` on Optimism, Base and other OP chains — zero deployment cost, canonical address. L1: EAS `0xA1207F3BBa224E2c9c3c6D5aF63D0eb1582Ce587`, SchemaRegistry `0xA7b39296258348C78294F95B872b282326A97BDF` (v0.26). Also Arbitrum One/Nova and many more in `deployments/`. `multiAttest`/`multiRevoke` amortise calldata and resolver calls.

**What it does NOT solve.** No revocation/expiry check in the "is it valid" function — a real footgun. No indexing — you cannot ask "does address X have a valid KYC attestation" on-chain without a separate indexer or a known UID. No on-chain privacy (recipient, attester, schema, raw `data` all public; merkle privacy is SDK-only). **No issuer trust model at all** — anyone can attest anything to any schema unless a resolver gates it. No delegation of revocation rights. No cross-chain: UIDs carry no chain identifier.

---

### 2.4 Verax — `Consensys/linea-attestation-registry`

**One line:** EAS-shaped registry where *all writes must go through a registered "Portal" contract*, and Portals run a pipeline of registered "Modules" (ECDSA check, fee, sender allowlist, issuer allowlist…) before the attestation lands.

**Key files:** `contracts/src/types/Structs.sol` · `AttestationRegistry.sol` (353 lines) · `PortalRegistry.sol`, `ModuleRegistry.sol`, `SchemaRegistry.sol`, `Router.sol` · `abstracts/AbstractPortalV2.sol`, `AbstractModuleV2.sol` · **`AttestationReader.sol`** (reads EAS *and* Verax through one interface) · `stdlib/{ECDSAModuleV2, ERC1271ModuleV2, FeeModuleV2, IndexerModuleV2, IssuersModuleV2, SchemaModuleV2, SenderModuleV2}.sol` · `DefaultPortalV2.sol`; `examples/src/portals/{EASPortal,NFTPortal,PausablePortal}.sol`.

```solidity
struct Attestation {
  bytes32 attestationId; bytes32 schemaId; bytes32 replacedBy;
  address attester; address portal;
  uint64 attestedDate; uint64 expirationDate; uint64 revocationDate;
  uint16 version; bool revoked;
  bytes subject;          // EVM address, DID, URL etc. — NOT typed as address
  bytes attestationData;
}
```

**Two things Verax does that EAS does not:**
1. **`subject` is `bytes`, not `address`** — supports DIDs, URLs, non-EVM identifiers.
2. **Sequential, chain-prefixed IDs**: `generateAttestationId(id) = bytes32(abi.encode(chainPrefix + id))`. Prefixes: Linea `0x0000`, Arbitrum `0x0001`, Base `0x0005`, BSC `0x0006`, Ethereum Sepolia `0x0008`. An attestation ID is globally unique **across chains** — unlike EAS UIDs.

**Write path (`AbstractPortalV2.attest`):**

```
moduleRegistry.runModulesV2(modules, payload, validationPayloads, msg.value, msg.sender, getAttester(), OperationType.Attest)
  → _onAttest(...) hook
  → attestationRegistry.attest(payload, getAttester())   // onlyPortals(msg.sender)
```

**Revocation:** `revoke(bytes32 attestationId)` requires registered, not already revoked, `msg.sender == attestations[id].portal` (**only the attesting Portal**), and `isRevocable(portal)` — a per-**Portal** flag, not per-schema and not per-attestation. `bulkRevoke` loops. Additionally `replace(attestationId, payload, attester)` = revoke + attest + sets `attestations[old].replacedBy = newId` — a first-class **supersede** primitive EAS lacks.

**Consumption — the cleanest read in the landscape:**

```solidity
AttestationRegistry.getAttestation(bytes32 attestationId) returns (Attestation memory)  // reverts if unregistered
AttestationRegistry.balanceOf(address account, uint256 id) returns (uint256)            // ERC-1155-shaped, DOES check validity
AttestationRegistry.balanceOfBatch(address[] accounts, uint256[] ids) returns (uint256[])
AttestationReader.getAttestation(bytes32 uid) returns (EASAttestation memory)           // EAS-compatible, reads both
```

`balanceOf` returns 0 for missing, revoked, or expired, and 1 only if the `subject` bytes decode to `account` (handles 20- and 32-byte encodings). `AttestationReader` tries EAS first, falls back to Verax, and converts (mapping Verax `portal.isRevocable` → EAS `revocable`, zeroing non-address subjects).

**Module standard library — the compliance-relevant bits.** `IssuersModuleV2.run(...)` decodes the `subject` to an address and reverts `UnauthorizedSubject()` unless `portalRegistry.isIssuer(subject)` — Verax has a **first-class registered-issuer concept** (`mapping(address => bool) isIssuer` in `PortalRegistry`, `setIssuer`/`removeIssuer`, `onlyOwner`). `ECDSAModuleV2`/`ERC1271ModuleV2` for delegated attestation, `SenderModuleV2` caller allowlist, `SchemaModuleV2` per-portal schema restriction, `FeeModuleV2` per-schema fees.

**Deployed:** Linea Mainnet `AttestationRegistry 0x3de3893aa4Cdea029e84e75223a152FD08315138`, `PortalRegistry 0xd5d61e4ECDf6d46A63BfdC262af92544DFc19083`, `Router 0x4d3a380A03f3a18A5dC44b01119839D8674a552E`, `AttestationReader 0x40871e247CF6b8fd8794c9c56bB5c2b8a4FA3B6c`. Also Linea Sepolia, Arbitrum (+Sepolia), Base (+Sepolia), BSC (+testnet), Ethereum Sepolia.

**Gas.** Heavier than EAS: a 12-field struct with **two** dynamic `bytes` fields, plus `AbstractPortalV2` → `ModuleRegistry` → N module external calls, plus a `Router` indirection on every lookup. `massImport(payload[], portal)` is `onlyOwner` — an explicit backdoor to bulk-migrate attestations bypassing module checks. `bulkAttest` carries a documented caveat: IDs are not incremented until end of tx, so ID-checking modules misbehave. UUPS-upgradeable with `incrementVersionNumber()` stamped into each attestation.

**A real third-party portal, worth naming because it is the only deployed KYC-vendor attestation contract found in this survey.** `SumSubstance/sumsub-linea-portal` — Solidity 0.8.21, one contract `contracts/SumsubPortalV3.sol`:

```solidity
contract SumsubPortalV3 is AbstractPortalV2, Ownable, EIP712
```

`_onAttest` decodes the `subject` bytes as a 20-byte address, checks `schemaId` against a mutable `mapping(bytes32 => bool)`, then verifies an EIP-712 signature (`SIGNING_DOMAIN = "VerifySumsub"`) from a **single** `signerAddress`. `_onBulkAttest` reverts `NotImplemented`. **Live on Linea mainnet: portal `0x501e742CF30eCE300E3e8CB45a975c15057D5B46`, deployed 2025-07-02, signer `0x887F94C1283697c607b321860bd95263AC0E2467`.** It carries **proof-of-humanity only** — no IVMS101, no travel-rule data, no KYC payload — and the trust model is one centralised oracle key.

**What it does NOT solve.** Permissioned by construction: `PortalRegistry.register` is gated (`OnlyAllowlisted`), `setIssuer` is `onlyOwner` — Consensys governs the issuer/portal set. Same discoverability gap as EAS (no `subject → attestationIds` on-chain; `IndexerModuleV2` is opt-in per portal; the real index is the subgraph). No privacy. Effectively Linea-centric. If a Portal was registered `isRevocable = false`, its attestations are permanently irrevocable.

---

### 2.5 Polygon ID / Privado ID — `iden3/contracts` + `0xPolygonID/contracts`

**One line:** The credential is **never on-chain** — only the issuer's Sparse Merkle Tree state root. Users prove possession of a non-revoked credential satisfying a query with a Groth16 zk-SNARK, and the on-chain `Verifier` records only "requestId × address = verified".

**Key files (`iden3/contracts`):** `contracts/state/State.sol` (identity state + GIST, `transitState`, `getGISTProof`) · `contracts/lib/{SmtLib,StateLib,Poseidon,ReverseHashLib}.sol` · `contracts/identitytreestore/IdentityTreeStore.sol` (on-chain Reverse Hash Service for revocation) · `contracts/verifiers/{Verifier,UniversalVerifier,EmbeddedVerifier,RequestDisableable,RequestOwnership,ValidatorWhitelist}.sol` · `contracts/validators/request/{CredentialAtomicQueryV3Validator,…MTPV2Validator,…SigV2Validator,LinkedMultiQueryValidator}.sol` · `contracts/validators/auth/{AuthV2Validator,AuthV3Validator,EthIdentityValidator}.sol` · `contracts/lib/groth16-verifiers/*` (~22 generated verifiers) · `contracts/cross-chain/CrossChainProofValidator.sol`. Integration examples: `0xPolygonID/contracts/contracts/examples/{ERC20Verifier,ERC20SelectiveDisclosureVerifier,BalanceCredentialIssuer}.sol`.

```solidity
struct IdentityStateRoots { uint256 state; uint256 claimsTreeRoot; uint256 revocationTreeRoot; uint256 rootOfRoots; }
struct Proof { uint256 root; bool existence; uint256[] siblings; uint256 index; uint256 value;
               bool auxExistence; uint256 auxIndex; uint256 auxValue; }
struct CredentialStatus { IdentityStateRoots issuer; Proof mtp; }

struct RequestData { string metadata; IRequestValidator validator; bytes params; address creator; }
struct RequestProofStatus { uint256 requestId; bool isVerified; string validatorVersion; uint256 timestamp; }
struct CredentialAtomicQueryV3 {
    uint256 schema; uint256 claimPathKey; uint256 operator; uint256 slotIndex;
    uint256 queryHash; /*…*/ uint256 groupID; uint256 nullifierSessionID;
    uint256 proofType; uint256 verifierID;
}
```

**Revocation — non-inclusion proof against an on-chain SMT.** Each credential has a `revocationNonce`; the issuer publishes a `revocationTreeRoot`. `IdentityTreeStore` stores preimages via `saveNodes(uint256[][] nodes)`, then:

```solidity
getRevocationStatus(uint256 id, uint64 nonce) returns (CredentialStatus)
getRevocationStatusByIdAndState(uint256 id, uint256 state, uint64 nonce)
```

`_getRevocationStatusByState` reads `roots = getNode(state)`, takes `roots[1]` as the revocation root, and `_getProof(roots[1], nonce)` walks up to `MAX_SMT_DEPTH`, returning `existence = false` + siblings when the nonce is **not** in the tree = not revoked. Revoking = insert the nonce and `State.transitState`. The ZK circuit consumes `issuerClaimNonRevState` as a public signal, so **revocation is checked inside the proof**, not by the consuming contract.

**Consumption — two-phase:**

```solidity
// user submits proof (state-changing, once):
IVerifier.submitResponse(AuthResponse authResponse, Response[] responses, bytes crossChainProofs) external;
// consuming contract then reads (view, cheap):
IVerifier.isRequestProofVerified(address sender, uint256 requestId) external view returns (bool);
IVerifier.isRequestProofVerifiedByUserId(uint256 userId, uint256 requestId) external view returns (bool);
IVerifier.areMultiRequestProofsVerified(uint256 multiRequestId, address userAddress) external view returns (bool);
IVerifier.getResponseFieldValue(uint256 requestId, address sender, string responseFieldName) external view returns (uint256);
```

Real integration, `0xPolygonID/contracts/contracts/examples/ERC20Verifier.sol`:

```solidity
modifier beforeTransfer(address to) {
    require(isRequestProofVerified(to, $.transferRequestId),
        'only identities who provided proof for transfer requests are allowed to receive tokens');
    _;
}
```

Two topologies: **EmbeddedVerifier** (`ERC20Verifier is ERC20Upgradeable, EmbeddedVerifier`) or **UniversalVerifier** (one shared singleton at `0xfcc86A79fCb057A8e55C6B853dff9479C3cf607c` on Polygon Mainnet and Amoy; anyone can `setRequests`, with `RequestOwnership`/`RequestDisableable`/`ValidatorWhitelist` mixins).

**Deployed:** State — Polygon Mainnet `0x624ce98D2d27b20b8f8d521723Df8fC4db71D79D`, Amoy `0x1a4cC30f2aA0377b0c3bc9848766D90cb4404124`. IdentityTreeStore — Mainnet `0xbEeB6bB53504E8C872023451fd0D23BeF01d320B`.

**Gas.** `submitResponse` = a Groth16 pairing verification (~250–350k gas) plus cross-chain proof processing plus per-field SSTOREs — a **one-time cost amortised over cheap `view` reads afterwards**, the key architectural difference from ONCHAINID/EAS. `_getProof` loops to `MAX_SMT_DEPTH` with an SLOAD per level (but is `view`). ~22 verifier contracts to deploy/maintain. Storage uses ERC-7201 namespaced slots. `nullifierSessionID` + `checkNullifierSessionIdUniqueness` gives per-session Sybil resistance.

**What it does NOT solve.** Enormous complexity: circuits + issuer node (`0xPolygonID/issuer-node`, Go) + wallet SDK + validators + state contract; not a drop-in. Requires a wallet that can generate proofs — client-side proving is heavy (witnesscalc/rapidsnark native libs; hence the Flutter/Android/iOS SDK repos). Revocation latency: until `transitState` lands, a revoked credential still proves valid. Proof-of-verification is bound to `(requestId, msg.sender)` — a fresh wallet needs a fresh proof; nothing is transferable. Ecosystem churn: rebranded Polygon ID → Privado ID; several older repos archived.

---

### 2.6 zkPass — `zkPassOfficial/*`

**Blunt finding: zkPass has no canonical on-chain verifier repo.** The org has 12 public repos; none is a contracts repo. The only public Solidity is a 3-file example inside `zkPassOfficial/zkPass-tutorial-examples` (25★, 2025-03-17, Apache-2.0) at `contracts/contracts/{Common,ProofVerifier,SampleAttestation}.sol`. The VOLEitH/MPC-TLS proving stack is **not open source**.

**One line:** Not a ZK on-chain verifier at all — the contract checks **two ECDSA signatures** (allocator + validator). The zero-knowledge happens off-chain in the TransGate extension; the chain only verifies that a whitelisted node attested to the result.

```solidity
struct Proof {
    bytes32 taskId; bytes32 schemaId; bytes32 uHash;   // hashed user identifier
    address recipient; bytes32 publicFieldsHash; address validator;
    bytes allocatorSignature; bytes validatorSignature;
}
struct Attestation { bytes32 uid; bytes32 schema; bytes32 uHash; address recipient; bytes32 publicFieldsHash; }
```

UID generation is copied from EAS, bump-loop included. `ProofVerifier` hard-codes `address public defaultAllocator = 0x19a567b3b212a5b35bA0E3B600FbEd5c2eE9083d;`. The allocator signs `keccak256(abi.encode(taskId, schemaId, validator))` (authorising which validator serves which schema); the validator signs `keccak256(abi.encode(taskId, schemaId, uHash, publicFieldsHash, recipient))`. Both `"\x19Ethereum Signed Message:\n32"`-prefixed with a malleability guard (`s > secp256k1n/2` reverts).

**Consumption:** `ProofVerifier.verify(Proof calldata _proof) public view returns (bool)` — allocator sig AND validator sig.

**Revocation: none. Zero.** No revocation mechanism, no expiry field, no status list, no allocator rotation path. `defaultAllocator` is a hard-coded non-updatable public variable. `SampleAttestation.attest` writes and never deletes.

**Gas.** Two `ecrecover`s (~3,000 gas each) + one struct SSTORE — the **cheapest on-chain check in this entire landscape**, because it is doing almost nothing.

**What it does NOT solve.** No revocation, expiry, issuer registry, or key rotation. Trust reduces to "the allocator and validator are honest" — a centralised 1-of-1 signer in the reference. `schemaId` is a bare `bytes32` with no registry, field types, or discoverability. `uHash` is opaque — the consuming contract cannot tell what was proven. No public source for the proving system. Org repos are drifting to AI/demo territory (`zkPass-AI-Schema-Copilot`, `Transgate-AI-Agent`).

---

### 2.7 Galxe Identity Protocol — `Galxe/identity-protocol`

**Also blunt: "Galxe Passport" itself is closed source.** No `galxe/passport` contracts repo exists (only `Galxe/galxe-passport-subgraph`, 32★, dead since 2022-09-12). The Galxe org's recent repos are all Gravity chain / Reth / Safe forks. `Galxe/identity-protocol` (24★, MIT, 2026-03-10) is a separate, more interesting, low-activity thing.

**One line:** BabyJubJub-signed credentials + Circom circuits; on-chain you get a `TypeRegistry` (types → circuit verifiers), an `IssuerRegistry` (issuer pubkeys + revocation SMT roots), and a `BabyzkStatefulVerifier` that combines proof verification with key-active and revocation-root checks.

**Key files:** `packages/evm-contracts/contracts/{IssuerRegistry,TypeRegistry,ContextRegistry}.sol` · `contracts/babyzk/StatefulProofVerifier.sol` (contract `BabyzkStatefulVerifier`) · `contracts/babyzk/AggregatedStatefulProofVerifier.sol` (Nebra UPA aggregation) · `contracts/babyzk/DefaultPublicSignalGetter.sol` · `contracts/primitive/{boolean,scalar,scalar256,property,unit,passport,passport_v2.1}_verifier.sol` · `apps/{issuer,sstyper,tutorial}`.

```solidity
enum PublicKeyStatus { UNINITIALIZED, REVOKED, ACTIVE }
struct PublicKey { mapping(uint8 => bool) enabledVerificationStacks; PublicKeyStatus status; bytes raw; }
struct SignatureState { bytes32 root; string treeURI; }
struct Issuer { string name; address admin; }
```

Keyed by `(typeId, contextId, issuerId)` for `SignatureState`, `(issuerId, publicKeyId)` for keys.

**Revocation — two levers, both root/status based:**
1. Per-key: `updatePublicKeyStatus(issuerId, publicKeyId, PublicKeyStatus)` — issuer-admin only. `REVOKED` invalidates every credential signed by that key at once.
2. Per-credential: the issuer maintains an SMT of revoked signature IDs and publishes the root via `updateSignatureState(...)` / `setSignatureState(..., treeURI, root)`. The circuit emits the root it proved against, and:

```solidity
if (_typeRegistry.isRevocable(typeId)) {
    uint256 root = psGetter.getPublicSignal(uint8(IntrinsicSignalName.SIG_REVOCATION_SMT_ROOT), publicSignals);
    uint256 currentRoot = uint256(_issuerRegistry.getSignatureStateRoot(typeId, contextId, issuerId));
    if (currentRoot != root) return VerifyResult.SIG_REVOCATION_SMT_ROOT_MISMATCH;
}
```

**Strict equality against the current root** — any root update invalidates all outstanding proofs, forcing regeneration. Simple, but brittle.

**Consumption:**

```solidity
IStatefulVerifier.verifyProofFull(uint160 typeId, uint160 contextId, uint256 issuerId,
    uint256[] calldata proofs, uint256[] calldata publicSignals) external view returns (VerifyResult);
IStatefulVerifier.verifyProofStatic(uint160 typeId, uint160 contextId, uint256 keyId, ...) external view returns (VerifyResult);
```

Returns an **enum, not a bool**: `{ OK, TYPE_UNINITIALIZED, TYPE_ID_MISMATCH, CONTEXT_ID_MISMATCH, PUBKEY_INACTIVE, SIG_REVOCATION_SMT_ROOT_MISMATCH, PROOF_INVALID, EXPIRED, UNKNOWN_ERROR }` — **the most diagnosable verification interface of any protocol here.** `verifyProofFull` checks in order: type initialised for stack → typeId → contextId → `isPublicKeyActiveForStack` → `EXPIRATION_LB >= block.timestamp` → revocation root → Groth16 `verifyProof`. `STACK_ID = 1` (babyzk).

**Gas.** Both entry points are `view`, so a consuming contract can gate a call without a prior state-changing submission (unlike Polygon ID) — the pairing still costs gas inside a state-changing tx. `AggregatedStatefulProofVerifier.sol` integrates Nebra UPA (`IUpaVerifier`) — **the only proof-aggregation path in this survey**. The type system is well-factored (primitive verifiers for boolean/scalar/scalar256/property/unit, plus a dedicated `passport` type), with `IPublicSignalGetter` indirection so each type defines its own signal layout.

**What it does NOT solve.** Root equality means every root update breaks all cached proofs. `PublicKey.raw` is explicitly "not used in the contract… the spec for marshalling the public key is defined by the issuer" — no on-chain key format standard. No deployed-address table; no evidence of significant production usage. The source itself flags the trust subtlety: *"it does not mean that the credential is directly generated by the issuer"* — the chain is `credential ← signed by ← public key ← authorized by ← issuer`. And Galxe Passport, the actual consumer product with millions of users, does not run on this and is not open source.

---

### 2.8 Civic — `identity-com/on-chain-identity-gateway` + `identity-com/gateway-protocol-evm`

**Repo layout gotcha:** `on-chain-identity-gateway` (58★, MIT, 2024-08-08) contains **only** the TypeScript SDK (`ethereum/gateway-eth-ts`) and `gatekeeper-cli`; every `*.sol` path there is a typechain output *directory*. The real Solidity is in `identity-com/gateway-protocol-evm` at `smart-contract/contracts/` (**1★**, no license file, 2025-01-24, default branch `develop`).

**One line:** A non-transferable ERC-3525 token ("Gateway Token") minted by a Gatekeeper into a numbered Gatekeeper Network slot, with expiry, freeze, revoke, and a 256-bit feature bitmask; consumers inherit a `gated` modifier.

**Key files:** `GatewayToken.sol` · `Gated.sol`, `GatedERC2771.sol`, `GatedERC2771Upgradeable.sol` · `interfaces/{IGatewayTokenVerifier,IGatewayToken,IERC721Expirable,IERC721Freezable,IERC721Revokable}.sol` · `GatewayNetwork.sol`, `Gatekeeper.sol`, `GatewayStaking.sol`, `ChargeHandler.sol`, `FlagsStorage.sol` · `TokenBitMask.sol`, `library/{BitMask,Charge}.sol` · `ParameterizedAccessControl.sol`, `MultiERC2771ContextUpgradeable.sol`, `FlexibleNonceForwarder.sol`.

```solidity
contract GatewayToken is UUPSUpgradeable, MultiERC2771ContextUpgradeable, ERC3525Upgradeable,
    ParameterizedAccessControl, IERC721Freezable, IERC721Expirable, IERC721Revokable, IGatewayToken, TokenBitMask
{
    mapping(uint => TokenState) internal _tokenStates;   // ACTIVE / FROZEN / REVOKED
    mapping(uint => uint)       internal _expirations;
    mapping(uint => address)    internal _issuingGatekeepers;
    address internal _gatewayNetworkContract;
    address internal _gatekeeperContract;
    address internal _gatewayStakingContract;
    IChargeHandler internal _chargeHandler;
}
```

The **ERC-3525 `slot` is the gatekeeper network id**. Plus a 256-bit bitmask per token via `TokenBitMask`, with `FlagsStorage` naming the bits. `getToken(tokenId)` returns `(owner, state, identity, expiration, bitmask)`.

**Minting** `mint(address to, uint network, uint expiration, uint mask, ChargeParties)` is gatekeeper-only with a minimum stake. Expiry precedence: the **network's** `passExpireDurationInSeconds` overrides any caller-supplied `expiration`.

**Revocation — five levers:**
1. `revoke(tokenId)` — gatekeeper, permanent, sets `TokenState.REVOKED`.
2. `freeze` / `unfreeze(tokenId, ChargeParties)` — reversible; unfreeze charges a fee.
3. `burn(tokenId)`.
4. **Expiry** — `setExpiration(tokenId, timestamp, partiesInCharge)` is payable and blocked while a network-set expiration is live.
5. Indirect — `_existsAndActive` checks the `REMOVE_GATEKEEPER_INVALIDATES_TOKENS` network feature: **removing a gatekeeper can invalidate every token it ever issued.**

**Consumption — the cleanest integration surface in the landscape:**

```solidity
interface IGatewayTokenVerifier {
    function verifyToken(address owner, uint256 network) external view returns (bool);
    function verifyToken(uint256 tokenId) external view returns (bool);
}

abstract contract Gated {
    modifier gated() {
        IGatewayTokenVerifier verifier = IGatewayTokenVerifier(_gatewayTokenContract);
        if (!verifier.verifyToken(msg.sender, _gatekeeperNetwork))
            revert IsGated__InvalidGatewayToken(_gatewayTokenContract);
        _;
    }
    constructor(address gatewayTokenContract, uint256 gatekeeperNetwork) { ... }
}
```

`verifyToken(owner, network)` calls `_getTokenIdsByOwnerAndNetwork(owner, network, true)` and returns `count > 0` — **one call, checks state + expiry + gatekeeper-still-valid.** This is what you would copy if designing an integrator API.

**Transfers:** `transfersRestricted()` returns `true`; `_isApprovedOrOwner` returns hard-coded `false`; both `approve` overloads revert. Genuinely soulbound.

**Gas.** ERC-3525 + UUPS + ERC-2771 + parameterised AccessControl is a heavy base; minting touches four mappings plus external `GatewayNetwork` and `ChargeHandler` calls. The `gated` check is one external `view` — cheap for the consumer; cost is pushed onto issuance. Real economics built in (`ChargeHandler`, `FeeType.ISSUE`/`FREEZE`, bps split, `GatewayStaking.hasMinimumGatekeeperStake`) — unusual here. `MultiERC2771Context` + `FlexibleNonceForwarder` gives gasless issuance.

**What it does NOT solve.** Boolean-only: the token says "this address passed network N", nothing about *what* was verified beyond an opaque 256-bit bitmask. No privacy — holding a Civic Pass publicly links a wallet to KYC status. Repo hygiene is poor: contracts in a 1★ repo with no license file, 30+ stale branches. `_existsAndActive` reads `_expirations[tokenId] != 0`, so **a token with `expiration == 0` never expires**. `getToken` returns a `string identity` that is never assigned — vestigial. And the `civicteam` org has fully pivoted to AI/MCP tooling (40+ agent repos in 2026).

---

### 2.9 Quadrata — **unmaintained; org deleted from GitHub**

`github.com/quadrata` returns 404. `quadrata/passport-contracts`, `QuadrataNetwork/passport-contracts` — all 404. The only readable copy is a benchmark mirror, `metatrust-benchmark-repo-org/QuadrataNetwork-passport-contracts` (0★, last push **2022-09-06**; source headers say `BUSL-1.1`). Deployed bytecode survives in `tintinweb/smart-contract-sanctuary-{polygon,arbitrum}` (18+ verified `QuadPassport.sol` copies). **Is it maintained? No. It is gone.**

**One line:** A soulbound ERC-1155 "passport" whose payload is a set of per-attribute, per-issuer `bytes32` values, read through a **pay-per-query** `QuadReader`.

```solidity
struct Attribute { bytes32 value; uint256 epoch; address issuer; }   // epoch = when verified

mapping(bytes32 => bool)        internal _usedSigHashes;
mapping(bytes32 => Attribute[]) internal _attributes;   // key = keccak256(userAddress || keccak256(attrType))
                                                        //    or keccak256(DID         || keccak256(attrType))
mapping(bytes32 => uint256)     internal _position;
```

**Dual keying** — wallet-scoped vs DID-scoped attributes. DID-scoped ones follow the person across wallets: `attributes()` resolves the DID first, then re-keys. **The one genuinely distinctive idea in Quadrata.**

Attribute types are hard-coded hashes in `QuadConstant.sol`: `ATTRIBUTE_DID`, `ATTRIBUTE_IS_BUSINESS`, `ATTRIBUTE_COUNTRY`, **`ATTRIBUTE_AML`** (a *risk score* as `bytes32` — the only protocol here shipping one as a first-class attribute), plus `DIGEST_TO_SIGN`.

**Issuance:** `setAttributes(AttributeSetterConfig, bytes _sigIssuer, bytes _sigAccount)` — **dual signature: issuer + account consent** — or `setAttributesIssuer(...)`. Replay-protected via `_usedSigHashes`.

**Revocation — deletion, not flagging:** `burnPassports()` (user-initiated, zeroes all eligible attributes and burns the ERC-1155); `burnPassportsIssuer(address)` (`ISSUER_ROLE`, deletes **only that issuer's** attributes via swap-and-pop, burns only `if (isEmpty)`); `QuadGovernance.setIssuerStatus` / `deleteIssuer`.

**Critical flaw in the read path:** `QuadPassport.attributes()` does **not** filter by issuer status. It checks `hasRole(READER_ROLE, msg.sender)` and `governance.eligibleAttributes(_attribute)`, then returns `_attributes[attrKey]` raw. Nothing checks `getIssuerStatus(issuer)` at read time, and **there is no expiry field** — only `epoch`. Deactivating an issuer does not invalidate its already-written attributes.

**Consumption:**

```solidity
IQuadReader.getAttributes(address _account, bytes32 _attribute) external payable returns (Attribute[] memory);
IQuadReader.getAttributesBulk(address _account, bytes32[] _attributes) external payable returns (Attribute[] memory);
IQuadReader.queryFee(address _account, bytes32 _attribute) external view returns (uint256);
IQuadReader.balanceOf(address _account, bytes32 _attribute) external view returns (uint256);
IQuadReader.hasPassportByIssuer(address _account, bytes32 _attribute, address _issuer) external view returns (bool);
```

**`getAttributes` is `payable`, not `view`** — `require(msg.value == fee, "INVALID_QUERY_FEE")`, split between issuers and treasury via `governance.revSplitIssuer()`. **Reading a credential is a state-changing, paid transaction.** That is the biggest practical difference from every other system here, and almost certainly why it failed: you cannot use Quadrata in a `view` function or a gas-sensitive transfer hook without paying per read.

**What it does NOT solve.** It doesn't solve anything anymore — the project is dead. Architecturally: no expiry, no read-time issuer-status check, paid non-view reads, no privacy, country/AML as opaque `bytes32` requiring off-chain decode, and `burnPassports()` loops unbounded over all attribute types × issuers.

---

### 2.10 Coinbase Verifications / cb.id — `coinbase/verifications`

121★, MIT, Foundry, **last push 2024-08-14** (no commits in ~2 years, but the contracts are live and heavily used on Base).

**One line:** Not a new primitive — a thin, well-designed **integration layer on top of EAS**: a permissioned resolver, a static attester, an indexer, and (most usefully) a library that fixes EAS's missing validity checks.

**Key files:** `src/CoinbaseVerificationsResolver.sol` · `src/AttestationIndexer.sol` · `src/StaticAttester.sol` · **`src/abstracts/AttestationAccessControl.sol`** (what integrators inherit) · `src/abstracts/{SchemaResolverUpgradeable,AllowlistResolverUpgradeable,IndexerResolverUpgradeable}.sol` · `src/libraries/{AttestationVerifier,AttestationErrors,Predeploys}.sol`.

Credential = the plain EAS `Attestation`. Coinbase adds only an index:

```solidity
mapping(address recipient => mapping(bytes32 schemaUid => bytes32 attestationUid)) private _attestationsByRecipient;
```

Explicitly one attestation per (recipient, schema) — the source comments *"Overriding existing attestations is OK by design"*.

| Schema | Payload | Base Mainnet UID |
|---|---|---|
| Verified Account | `bool`, always `true` — user has a valid Coinbase trading account | `0xf8b05c79f090979bf4a80270aba232dff11a10d9ca55c4f88de95317970f0de9` |
| Verified Country | `string`, ISO 3166-1 alpha-2 country of residence | `0x1801901fabd0e6189356b4fb52bb0ab855276d84f7ec140839fbd1f6801ca065` |
| Verified Coinbase One | `bool`, active membership | `0x254bd1b63e0591fefa66818ca054c78627306f253f86be6023725a67ee6bf9f4` |

**Deployed (Base Mainnet):** EAS `0x4200…0021` (predeploy), SchemaRegistry `0x4200…0020`, Coinbase Indexer `0x2c7eE1E5f416dfF40054c27A62f7B357C4E8619C`, Attester `0x357458739F90461b99789350868CD7CF330Dd7EE`, Resolver `0xD867CbEd445c37b0F95Cc956fe6B539BdEf7F32f`.

**Revocation** is delegated to EAS; **the index is not cleared on revoke** — instead the read path re-verifies:

```solidity
function verifyAttestation(Attestation memory attestation, address recipient, bytes32 schemaUid) internal view {
    if (attestation.uid == 0) revert AttestationNotFound();
    if (attestation.recipient != recipient) revert AttestationRecipientMismatch(attestation.recipient, recipient);
    if (attestation.schema != schemaUid) revert AttestationSchemaMismatch(attestation.schema, schemaUid);
    _verifyAttestation(attestation);   // expirationTime, revocationTime, attester != 0, schema != 0
}
```

**Consumption — the exact integrator call:**

```solidity
contract MyThing is AttestationAccessControl { ... }

modifier onlyAttestation(bytes32 schemaUid) {
    Attestation memory attestation = _getAttestation(msg.sender, schemaUid);
    AttestationVerifier.verifyAttestation(attestation, msg.sender, schemaUid);
    _;
}

function _getAttestation(address recipient, bytes32 schemaUid) internal view returns (Attestation memory) {
    bytes32 attestationUid = indexer.getAttestationUid(recipient, schemaUid);
    return _eas.getAttestation(attestationUid);
}
```

Install: `forge install coinbase/verifications`. Read gate = 1 SLOAD + 1 external `getAttestation` from the predeploy + pure checks — cheap and `view`-safe, usable inside a transfer hook. Everything is UUPS-upgradeable with granular namespaced roles (`INDEXER_ROLE`, `PAUSER_ROLE`, `UPGRADER_ROLE`, `ATTESTER_ROLE`).

**What it does NOT solve.** Base-only (predeploy addresses hard-coded in `Predeploys.sol`). Fully centralised: Coinbase is sole allowlisted attester, sole indexer role holder, sole upgrader, and can `pause()` — **pausing the indexer halts new attestations**, since indexing happens in the resolver's `onAttest`.

**Coinbase explicitly disclaims reliance.** From the README, verbatim:

> "this attestation is for informational purposes only and should not be relied upon by you or any third party for any legal, compliance, or contractual purpose… subsequent changes to the status of such individual's Coinbase account that result in such attestation no longer being true may not be reflected immediately… the specific processes that Coinbase uses to verify the identities of its customers may differ by jurisdiction."

For an RWA/compliance report that is the single most important sentence in the repo — it is a **marketing/eligibility signal, not a KYC credential you can build regulated flows on.** Also: one attestation per (recipient, schema) so no history; zero privacy (a `Verified Country` attestation publicly discloses residence, forever — revocation doesn't delete); the index can be stale ("another valid attestation with a different unique identifier" may exist); and the schema UIDs live only in this README, with no `base-org` schema-registry repo.

---

### 2.11 Cross-cutting observations on identity

**Repo health.**
- **Dead/abandoned:** Verite (archived), T-REX/ERC-3643 reference (archived 2025-10-28), Quadrata (org deleted), Sismo (2023), Galxe Passport subgraph (2022), Civic gateway Solidity (2025-01, 1★ repo).
- **Active:** EAS (2026-07), Verax (2026-08), iden3/contracts (2026-08), ONCHAINID (2026-07), passportxyz/passport (2026-08).
- **Static-but-live:** coinbase/verifications (2024-08, deployed and in production on Base), zkPass examples (2025-03).

**Four architectural families.**
1. **Claim-in-identity-contract** (ONCHAINID) — signature re-verified at read; expensive read, no expiry field.
2. **Global attestation registry** (EAS, Verax, Coinbase, Sign Protocol, zkPass sample) — struct in a shared mapping; cheap read, zero privacy, revocation = a timestamp field.
3. **ZK-proof + published root** (Polygon ID/Privado, Galxe) — nothing about the credential on-chain; revocation via SMT non-inclusion or root equality; expensive verify, cheap subsequent read.
4. **Soulbound token** (Civic, Quadrata) — the credential *is* the token; revocation = state flag or burn; simplest integrator API, least expressive payload.

**Recurring gaps nobody solves.**
- **Discoverability.** EAS, Verax and ONCHAINID all require you to already know a UID/identity address. Every production system bolts on an indexer. Only Civic (`verifyToken(owner, network)`), Quadrata (`getAttributes(account, attr)`) and Verax `balanceOf` accept a wallet address directly.
- **Validity semantics.** `EAS.isAttestationValid()` ignores expiry and revocation. Quadrata's `attributes()` ignores issuer status and has no expiry. zkPass has neither. Only Verax `balanceOf`, Civic `_existsAndActive`, Coinbase `AttestationVerifier` and Galxe `verifyProofFull` check all conditions in one call.
- **Privacy.** Only Polygon ID/Privado and Galxe give real selective disclosure on-chain. EAS's is SDK-only merkle; zkPass's `uHash` is a pseudonym, not a proof.
- **Cross-chain.** Only Verax (chain-prefixed IDs), Polygon ID (`CrossChainProofValidator`) and Chainlink ACE (`ccid`, §4.2) address it at all.
- **Issuer trust.** EAS has none. Verax, Galxe, ONCHAINID, Quadrata and Civic all have explicit issuer/gatekeeper registries — and all are `onlyOwner`-governed.

---

## 3. RWA protocol source code that is public

### 3.0 Repository index

| Repo | ★ | Last push | Lang | License | Archived | Status |
|---|---|---|---|---|---|---|
| `centrifuge/tinlake` | 117 | 2023-11-17 | Solidity | AGPL-3.0 | no | **Legacy gen-1**, frozen |
| `centrifuge/liquidity-pools` | 28 | 2025-01-13 | Solidity | LGPL-3.0 | no | **Gen-2 (V2)**, frozen |
| `centrifuge/protocol` | 49 | 2026-07-08 | Solidity | **BUSL-1.1** | no | **Gen-3 (V3/V3.1), LIVE**; active dev in private `protocol-internal` |
| `centrifuge/sdk` / `api-v3` | 5 / 5 | 2026-08-04 | TypeScript | — | no | live tooling |
| `goldfinch-eng/mono` | 67 | 2025-12-01 | Solidity | MIT | no | **contracts frozen since 2023-05-15**; 2025 commits are docs only |
| `goldfinch-eng/goldfinch-contracts` | 58 | 2023-02-22 | Solidity | MIT | no | dead snapshot |
| `maple-labs/maple-core-v2` | 163 | 2026-05-28 | Solidity | BUSL-1.1 | no | **LIVE** — integration umbrella, submodules |
| `maple-labs/pool-v2` | 16 | 2025-05-25 | Solidity | BUSL-1.1 | no | live |
| `maple-labs/globals-v2` | 2 | 2025-09-25 | Solidity | BUSL-1.1 | no | live — the protocol registry |
| `maple-labs/pool-permission-manager` | 0 | 2025-05-25 | Solidity | BUSL-1.1 | no | live — the bitmap permission engine |
| `maple-labs/withdrawal-manager-queue` | 0 | 2025-11-27 | Solidity | BUSL-1.1 | no | live — FIFO redemption |
| `maple-labs/{fixed,open}-term-loan{,-manager}`, `liquidations` | 0–2 | 2025-05-25 | Solidity | BUSL-1.1 | no | live |
| `maple-labs/maple-core` (v1) | 73 | 2022-01-07 | Shell | — | no | dead |
| `ondoprotocol/usdy` | 24 | 2024-06-12 | Solidity | **none** | no | partial source drop, **no LICENSE file** |
| `ondoprotocol/global-markets-solana` | 13 | 2026-07-15 | Rust | NOASSERTION | no | **LIVE** — tokenized stocks on Solana |
| `ondoprotocol/usdy-noble` | 15 | 2024-11-07 | Go | NOASSERTION | no | USDY on Noble/Cosmos |
| `ondoprotocol/ondo-v1` | 37 | 2022-05-05 | TypeScript | NOASSERTION | no | dead |
| `code-423n4/2023-01-ondo` | — | audit snapshot | Solidity | — | — | **canonical public source** for OUSG `Cash*`, `CashManager`, `KYCRegistry`, **Flux Finance** |
| `code-423n4/2023-09-ondo` | — | audit snapshot | Solidity | — | — | **canonical public source** for `USDY`, `rUSDY`, Allowlist/Blocklist/SanctionsList, `RWAHub` |
| `code-423n4/2024-03-ondo-finance` | — | audit snapshot | Solidity | — | — | **canonical public source** for `OUSG`, `rOUSG`, `ousgInstantManager` |
| `superstateinc/ustb` | 5 | 2025-04-14 | Solidity | BUSL-1.1 | no | **LIVE** — contains BOTH `SuperstateToken` and `AllowList` |
| `superstateinc/onchain-redemptions` | 2 | 2025-04-14 | Solidity | none | no | live — `SuperstateOracle` + redemption |
| `trusttoken/contracts-pre22` (TrueFi legacy) | 319 | 2025-02-17 | TypeScript | NOASSERTION | no | OSS |
| `TrueFi-Protocol/contracts-ragnarok` | 13 | 2023-11-21 | TypeScript | NOASSERTION | no | OSS — Capital Markets v1 |
| `TrueFi-Protocol/contracts-carbon` | 4 | 2024-05-27 | TypeScript | **BUSL-1.1** | no | OSS — structured credit |
| `TrueFi-Protocol/contracts-beryllium` / `-tequila` / `-helium` / `-fluorine` / `-nitrogen` | 0–3 | 2022–2024 | Solidity | none | no | OSS |
| `clearpool-finance/CPOOL` | 6 | 2026-06-17 | JavaScript | none | no | token + vesting **only** |
| `clearpool-finance/clearpool-payfi-vaults` | 0 | 2026-07-25 | Solidity | none | no | BoringVault fork |
| **Clearpool core pools + Prime** | — | — | — | — | — | **NO PUBLIC SOURCE — Etherscan-verified only** |
| `fsinbad/untangled-protocol` (branch `dev`) | 0 | 2024-10-07 | Solidity | AGPL-3.0 | no | OSS **mirror; not in the official org** |
| `credix-finance/credix-permissioned-market` (branch `devnet-deploy`) | 3 | 2023-03-07 | Rust | none | no | OSS — full Anchor program |
| `credix-finance/credix-client` | 1 | 2022-02-22 | TypeScript | MIT | **YES** | archived SDK |
| **`midas-apps/contracts`** | 9 | **2026-07-31** | TypeScript | **GPL-3.0** | no | **OSS, most actively developed in this survey** |
| `OpenEdenHQ/openeden.vault.audit` | 4 | 2026-07-15 | Solidity | MIT | no | **OSS** — TBILL vault |
| `OpenEdenHQ/openeden.usdoexpress.audit` | 4 | 2026-06-26 | TypeScript | MIT | no | OSS — USDO |
| `OpenEdenHQ/openeden.prism.audit` | 1 | 2026-06-26 | TypeScript | MIT | no | OSS — PRISM |
| `OpenEdenHQ/openeden.hybond.audit` | 1 | **2026-08-04** | TypeScript | MIT | no | OSS — HYBOND |
| `backed-fi/backed-token-contract` | 15 | 2026-06-29 | TypeScript | MIT | no | **OSS** — xStocks / bCSPX issuer |
| `mountainprotocol/tokens` | 12 | 2024-01-10 | TypeScript | MIT | no | OSS — USDM |
| `plumenetwork/contracts` | 27 | 2026-03-04 | Solidity | MIT | no | OSS — Arc RWA framework |
| `TangibleTNFT/tangible-foundation-contracts` | 11 | 2024-09-25 | Solidity | MIT | no | OSS |
| `SwarmMarkets/open-dotc` | 1 | 2026-01-22 | TypeScript | none | no | OSS — **OTC only**, not the xToken core |

**Repos the brief assumed that do not exist:** `superstateinc/allowlist` (AllowList lives at `ustb/src/allowlist/AllowList.sol`); `ondoprotocol/flux-finance`; `ondoprotocol/tokenized-funds` (the `fluxfinance` org exists with **0 public repos**); `maple-labs/pool` / `contracts-pool` / `contracts-lines-of-credit`. Note `centrifuge/liquidity-pools` was **superseded by** `centrifuge/protocol` — both exist as separate repos.

---

### 3.1 Centrifuge — three generations

#### 3.1a Tinlake (gen-1) — `centrifuge/tinlake`

**One line:** Ethereum-only securitisation of NFT-collateralised real-world loans into a two-tranche (DROP senior / TIN junior) pool with epoch-based investment. **Dead** (no commit since 2023-11-17).

**Key files:** `src/root.sol` (`TinlakeRoot`) · `src/lender/token/restricted.sol` (`RestrictedToken` = DROP/TIN) · `src/lender/token/memberlist.sol` · `src/lender/admin/member.sol` · `src/lender/operator.sol` · `src/lender/tranche.sol` · `src/lender/assessor.sol` · `src/lender/coordinator.sol` (`EpochCoordinator`) · `src/lender/reserve.sol` · `src/borrower/{shelf,pile}.sol`, `src/borrower/feed/navfeed.sol` · `src/lender/adapters/mkr/clerk.sol` (MakerDAO DAI adapter).

**Architecture.** Borrowers lock an asset NFT in `Shelf`, `NAVFeed` prices it, `Pile` accrues debt. Investors go through `Operator` → `Tranche`, which **queues** supply/redeem orders; nothing settles instantly. `EpochCoordinator.closeEpoch()` closes an epoch and, if orders can't all be filled, a solver submits a solution via `submitSolution()` checked against `validateCoreConstraints`/`validateRatioConstraints`/`validatePoolConstraints`, then `executeEpoch()` after `minChallengePeriodEnd`. `Assessor` computes DROP/TIN prices and enforces `minSeniorRatio`/`maxSeniorRatio`/`maxReserve` — the waterfall: DROP accrues at a fixed rate, TIN absorbs the residual, so losses hit TIN first.

**Compliance — two layers, one memberlist.**

Token level, `src/lender/token/restricted.sol`:

```solidity
modifier checkMember(address usr) { memberlist.member(usr); _; }

function transferFrom(address from, address to, uint256 amount) public override checkMember(to) returns (bool) {
    return super.transferFrom(from, to, amount);
}
```

and `Memberlist.member`:

```solidity
function member(address usr) public view {
    require((members[usr] >= block.timestamp), "not-allowed-to-hold-token");
}
```

The base ERC-20 routes `transfer` through `transferFrom`, so both paths are gated. **Only the recipient is checked** — a frozen/expired sender can still send, and the spender in `transferFrom` is never checked. `mint` is not overridden and is only `auth`, so a ward can mint to any address regardless of membership.

Flow level, `src/lender/operator.sol`: `require((token.hasMember(msg.sender) == true), "user-not-allowed-to-hold-token")` in `supplyOrder`, `redeemOrder` and both `disburse` overloads.

**Notable finding — on-chain revocation is impossible:**

```solidity
uint256 constant minimumDelay = 7 days;

function updateMember(address usr, uint256 validUntil) public auth {
    require((safeAdd(block.timestamp, minimumDelay)) < validUntil);
    members[usr] = validUntil;
}
```

`validUntil` **must be more than 7 days in the future**. There is no `removeMember`, and you cannot set an expiry in the past or near future. Once whitelisted, a member cannot be de-whitelisted for at least 7 days — sanctions response is structurally slow.

**Centralisation.** `TinlakeRoot` is a ward on everything with `relyContract(target, usr)`/`denyContract(target, usr)` — the root key can make any address a ward on any pool contract, **no timelock**. `Assessor` wards can `file()` reserve and ratio caps. `EpochCoordinator` can be flipped to `poolClosing`. The `Clerk` can draw/wipe DAI.

**Does NOT solve.** No identity primitive — membership is an opaque `address → uint256 expiry`. No KYC attestation, credential, or issuer; no jurisdiction/accreditation; no reason codes; no sanctions integration; no instant revocation; sender and spender unchecked; not portable; membership fully public. Loan enforcement is entirely off-chain legal — the NFT is a pointer, not the asset.

#### 3.1b Centrifuge V2 — `centrifuge/liquidity-pools`

**One line:** Multi-chain Centrifuge pools where each tranche is an ERC-7540 async vault plus a hook-gated ERC-20 tranche token, driven cross-chain from Centrifuge Chain. Frozen Jan 2025, but **the cleanest reference implementation of the hook pattern.**

**Key files:** `src/ERC7540Vault.sol` · `src/token/Tranche.sol` · `src/token/RestrictionManager.sol` · `src/interfaces/token/IHook.sol` · `src/PoolManager.sol` · `src/InvestmentManager.sol` · `src/Escrow.sol` · `src/Root.sol` · `src/gateway/Gateway.sol` + `adapters/axelar/Adapter.sol` · `src/admin/Guardian.sol` · `src/CentrifugeRouter.sol`.

**Architecture.** Each tranche is a separate `Tranche` ERC-20 plus one or more `ERC7540Vault`s (one per accepted asset, ERC-7575 style). Investors `requestDeposit`/`requestRedeem`; `InvestmentManager` books it, assets/shares move to a single global `Escrow`, and the pricing/fulfilment decision comes back as a cross-chain message from Centrifuge Chain via `Gateway` — which sends the full payload on one adapter and proofs on n−1, requiring agreement. `PoolManager` is the only thing that can `addPool`, `addTranche`, `deployTranche`, `deployVault`, `updateRestriction`, `updateTrancheHook`. `Root` is a ward on everything, holds `endorsements` (core contracts that bypass restrictions), and gates new wards behind a timelock.

**Compliance.** `Tranche.sol` delegates on every ordinary transfer:

```solidity
require(
    hook == address(0)
        || IHook(hook).onERC20Transfer(from, to, value, HookData(hookDataOf(from), hookDataOf(to)))
            == IHook.onERC20Transfer.selector,
    ...
);
```

and exposes ERC-1404 (`checkTransferRestriction` / `detectTransferRestriction`). The default hook is the entire rule:

```solidity
function checkERC20Transfer(address from, address to, uint256, HookData calldata hookData)
    public view returns (bool)
{
    if (uint128(hookData.from).getBit(FREEZE_BIT) == true && !root.endorsed(from)) return false;
    if (root.endorsed(to) || to == address(0)) return true;
    uint128 toHookData = uint128(hookData.to);
    if (toHookData.getBit(FREEZE_BIT) == true) return false;
    if (toHookData >> 64 < block.timestamp) return false;    // not a member
    return true;
}
```

**The data layout is the innovation:** compliance state is packed into 16 bytes *stored on the token's own balance struct* (`balances[user].hookData`) — top 8 bytes are the memberlist `validUntil` (uint64), the least-significant bit (`FREEZE_BIT = 0`) is the freeze flag. **A compliance check costs zero extra SLOADs beyond the balance read.**

Writes (`updateMember`/`freeze`/`unfreeze`) are `auth`, callable only by `PoolManager` relaying from Centrifuge Chain. Unlike Tinlake, `validUntil` may equal `block.timestamp` → **immediate revocation is possible**.

**Escape hatch:** `Tranche.authTransferFrom` calls `onERC20AuthTransfer`, which the `RestrictionManager` unconditionally approves. Any ward can move tokens between arbitrary addresses ignoring the memberlist.

The vault itself does **not** check membership — only `require(owner == msg.sender || isOperator[owner][msg.sender], ...)`. Compliance is enforced transitively via the share mint/transfer hook.

**Centralisation.** `Root`: instant `pause()`/`unpause()`, `relyContract`/`denyContract` on any contract, `endorse`/`veto` (endorsed addresses bypass freeze and memberlist entirely), `scheduleRely` → `executeScheduledRely` behind `delay` (`MAX_DELAY = 4 weeks`). `Guardian` is Safe-gated on top. `PoolManager` can swap the hook wholesale via `updateTrancheHook(...)` — **replacing the entire compliance ruleset of a live token**. Upstream, membership decisions originate on Centrifuge Chain, so the real trusted party is the pool issuer plus the Axelar adapter set.

#### 3.1c Centrifuge V3 — `centrifuge/protocol` — the current one

**One line:** Hub-and-spoke multi-chain onchain asset management: one hub chain holds accounting/pricing/order management, N spoke chains hold balance sheets and issue ERC-20 share tokens fronted by ERC-7540 async / ERC-4626 sync vaults, with compliance as a swappable hook. **Live** — 19 security reviews, 6 chains.

**Key files.** Spoke: `src/core/spoke/ShareToken.sol`, `interfaces/ITransferHook.sol`, `Spoke.sol`, `BalanceSheet.sol`, `VaultRegistry.sol`, `PoolEscrow.sol`. Hooks: `src/hooks/BaseTransferHook.sol`, `FullRestrictions.sol`, `RedemptionRestrictions.sol`, `FreelyTransferable.sol`, `FreezeOnly.sol`, `libraries/UpdateRestrictionMessageLib.sol`. Vaults: `src/vaults/{AsyncVault,BaseVaults,SyncDepositVault,SyncManager,AsyncRequestManager,BatchRequestManager}.sol`. Hub: `src/core/hub/{Hub,HubRegistry,ShareClassManager,Accounting,Holdings}.sol`. Messaging: `src/core/messaging/{Gateway,MultiAdapter,MessageProcessor,MessageDispatcher}.sol`, `src/adapters/{Axelar,Wormhole,LayerZero,Chainlink,Recovery}Adapter.sol`. Governance: `src/admin/{Root,ProtocolGuardian,OpsGuardian,TokenRecoverer}.sol`, `src/misc/Auth.sol`.

**Architecture.** A pool lives on one **hub** chain which owns pricing, order batching and a full double-entry ledger; **spokes** on every other chain issue the ERC-20 `ShareToken` and custody assets per-pool, per-share-class. `AsyncVault` implements ERC-7540 (request → fulfil → claim, both directions); `SyncDepositVault` gives ERC-4626 instant deposit with async redeem; both are ERC-7575 so one share token can front multiple assets. Every cross-chain instruction goes through `Gateway` → `MultiAdapter`, requiring a configurable `threshold` of `quorum` adapters to independently confirm. Compliance is externalised into a `hook` — a pluggable extension over an immutable core.

**The ERC-7540 design, precisely.** `requestDeposit(assets, controller, owner)` → observable as `pendingDepositRequest` → `claimableDepositRequest`; cancellation is itself two-phase (`cancelDepositRequest` → `pendingCancelDepositRequest` → `claimableCancelDepositRequest` → `claimCancelDepositRequest`). Redemption is symmetric. Authorisation is the ERC-7540 controller/operator model plus EIP-712 `authorizeOperator` with a nonce, plus `setEndorsedOperator` letting any `root.endorsed(...)` contract self-appoint as operator.

**Compliance — the genuinely novel part.** V3 **classifies which protocol action a transfer represents from the `(from, to)` pair**, so one hook applies different rules to a deposit vs a redeem vs a peer transfer. From `ITransferHook.sol`:

```
Deposit request/issuance:  address(0)       -> address(user)
Deposit fulfillment:       address(0)       -> poolEscrow
Deposit claim:             poolEscrow       -> address(user)
Redeem request:            address(user)    -> ESCROW_HOOK_ID
Redeem fulfillment:        balanceSheet     -> address(0)
Redeem claim/revocation:   address(user)    -> address(0)
Cross-chain transfer:      address(user)    -> address(uint160(chainId))
Cross-chain execution:     crosschainSource -> address(user)
```

`ESCROW_HOOK_ID = address(uint160(0x1CF60))` is a magic sentinel keeping the redeem-request check O(1).

Predicates in `BaseTransferHook`:

```solidity
function isSourceOrTargetFrozen(address from, address to, HookData calldata hookData) public view returns (bool) {
    return (uint128(hookData.from).getBit(FREEZE_BIT) == true && !isPoolEscrow(from))
        || (uint128(hookData.to).getBit(FREEZE_BIT) == true && !isPoolEscrow(to));
}
function isSourceMember(address from, HookData calldata hookData) public view returns (bool) {
    return uint128(hookData.from) >> 64 >= block.timestamp || isPoolEscrow(from);
}
function isTargetMember(address to, HookData calldata hookData) public view returns (bool) {
    return uint128(hookData.to) >> 64 >= block.timestamp || root.endorsed(to) || isPoolEscrow(to);
}
```

The four shipped policies, in full:

**`FullRestrictions`** (permissioned fund — the RWA default):
```solidity
if (isSourceOrTargetFrozen(from, to, hookData)) return false;
if (isDepositRequestOrIssuance(from, to))       return isTargetMember(to, hookData);
if (isDepositFulfillment(from, to))             return true;
if (isDepositClaim(from, to))                   return isTargetMember(to, hookData);
if (isRedeemRequest(from, to))                  return isSourceMember(from, hookData);
if (isRedeemFulfillment(from, to))              return true;
if (isRedeemClaimOrRevocation(from, to))        return true;
if (isCrosschainTransfer(from, to))             return true;
if (isCrosschainTransferExecution(from, to))    return isTargetMember(to, hookData);
return isTargetMember(to, hookData);            // else, a plain transfer
```

**`RedemptionRestrictions`** (freely tradable, gated exit):
```solidity
if (isSourceOrTargetFrozen(from, to, hookData)) return false;
if (isRedeemRequest(from, to)) return isSourceMember(from, hookData);
return true;
```

**`FreelyTransferable`** (gated only at request/claim boundaries) and **`FreezeOnly`** (sanctions only) follow the same shape.

Writes use `authOrManager` — a real delegation improvement:

```solidity
modifier authOrManager(address token) {
    require(wards[msg.sender] == 1 || manager[token][msg.sender], IAuth.NotAuthorized());
    _;
}
```

so an issuer's ops key can run the memberlist for its own token without being a global ward. `updateRestriction(address token, bytes payload)` decodes `UpdateRestrictionType.{Member,Freeze,Unfreeze}`.

**Escape hatch (worse than V2):** the `onERC20AuthTransfer` interface comment now says explicitly *"Cannot be blocked, can only be used to update state. Return value is ignored."* A ward can move share tokens between any two addresses with zero compliance checks.

**Centralisation.** `Root` — ward on everything, instant pause, `endorse`/`veto`, `relyContract`/`denyContract`, `scheduleRely` behind `delay` (`MAX_DELAY = 4 weeks`). `ProtocolGuardian` — Safe-gated; **any single Safe owner can `pause()` unilaterally**. `OpsGuardian` — separate ops Safe (`initAdapters`, `wire`, `createPool`). `TokenRecoverer` — temporarily elevates itself to recover tokens out of protocol contracts. `Spoke` — `updateShareHook(...)` swaps the entire compliance policy on a live token. Per-token hook `manager`s can freeze/updateMember without global privilege. `MultiAdapter.setAdapters(..., threshold, recoveryIndex)` — safety is exactly threshold-of-quorum, and `recoveryIndex` lets a designated recovery adapter substitute votes.

**Does NOT solve.** The hook system is a *policy engine*, not an *identity system* — state is still `uint64 validUntil` + 1 freeze bit per address per token. No credential, attestation, issuer signature, jurisdiction, accreditation tier, or proof that KYC happened. Membership is not portable between share classes, pools, protocols or chains — and `address(uint160(centrifugeId))` must itself be whitelisted as a "member" to enable cross-chain transfer, which is a hack around that same limitation. `authTransferFrom` is an unblockable admin override. Endorsed addresses are permanently exempt. Everything is public. No reason codes beyond ERC-1404's single string. No on-chain notion of the legal wrapper, transfer agent, or offering terms.

---

### 3.2 Goldfinch — `goldfinch-eng/mono`

**One line:** Uncollateralised USDC lending to off-chain (mostly emerging-market) credit businesses, split into a per-deal junior "backer" tranche and an automated senior pool, all participation gated by an ERC-1155 KYC token.

**Live/dead: contracts are frozen.** `packages/protocol/contracts` last changed **2023-05-15**; the only commits since are a Feb-2025 "Add Goldfinch Prime" doc and a Nov-2025 README edit.

**Key files (all under `packages/protocol/contracts/`):** `protocol/core/UniqueIdentity.sol` (**UID**) · `protocol/core/Go.sol` · `interfaces/IGo.sol` · `protocol/core/GoldfinchConfig.sol` (+ legacy `goList`) · `protocol/core/TranchedPool.sol` · `protocol/core/TranchingLogic.sol` (**the waterfall**) · `CreditLine.sol` · `SeniorPool.sol` · `FixedLeverageRatioStrategy.sol` · `PoolTokens.sol` (ERC-721 backer receipt) · `Fidu.sol` (senior LP token) · `WithdrawalRequestToken.sol` · `GoldfinchFactory.sol` + `proxy/{ImplementationRepository,UcuProxy}.sol` · `membership/**`.

**Architecture.** `GoldfinchFactory` deploys a `TranchedPool` + `CreditLine` per deal. Backers deposit USDC into the **junior** tranche and receive an ERC-721 `PoolTokens` receipt; after `lockJuniorCapital()`, `SeniorPool` invests into the **senior** tranche sized by `config.getLeverageRatio()` (historically 4×). `SeniorPool` takes USDC from anyone go-listed and mints FIDU, with withdrawals queued as `WithdrawalRequestToken` ERC-721s settled per epoch.

**The waterfall, exactly.** `TranchingLogic.applyToSeniorTranche` deducts **both the junior fee and the protocol reserve fee before paying senior**:

```solidity
uint256 desiredNetInterestSharePrice = scaleByFraction(
  expectedInterestSharePrice,
  uint256(100).sub(juniorFeePercent.add(sliceInfo.reserveFeePercent)),
  uint256(100)
);
uint256 reserveDeduction = scaleByFraction(interestRemaining, sliceInfo.reserveFeePercent, uint256(100));
interestRemaining = interestRemaining.sub(reserveDeduction);
```

then `applyToJuniorTranche` receives *everything remaining* — junior takes first loss. Up to 5 slices per pool (`require(numSlices < 5, "SL")`).

**Compliance — the credential is a typed, soulbound ERC-1155.** `IGo.sol`:

```solidity
uint256 public constant ID_TYPE_0 = 0; // non-US individual
uint256 public constant ID_TYPE_1 = 1; // US accredited individual
uint256 public constant ID_TYPE_2 = 2; // US non accredited individual
uint256 public constant ID_TYPE_3 = 3; // US entity
uint256 public constant ID_TYPE_4 = 4; // non-US entity
// ID_TYPE_5 … ID_TYPE_10 unlabelled
```

**This is the one genuine on-chain accreditation/jurisdiction taxonomy in the entire survey.**

Soulbound, `UniqueIdentity._beforeTokenTransfer`:
```solidity
require((from == address(0) && to != address(0)) || (from != address(0) && to == address(0)),
        "Only mint or burn transfers are allowed");
```

Minting requires an off-chain `SIGNER_ROLE` signature, replay-protected by nonce and chain-id:
```solidity
modifier onlySigner(address account, uint256 id, uint256 expiresAt, bytes calldata signature) {
    require(block.timestamp < expiresAt, "Signature has expired");
    bytes32 hash = keccak256(abi.encodePacked(account, id, expiresAt, address(this), nonces[account], block.chainid));
    require(hasRole(SIGNER_ROLE, ECDSAUpgradeable.recover(ECDSAUpgradeable.toEthSignedMessageHash(hash), signature)),
            "Invalid signer");
    _;
}
```
plus `require(msg.value >= MINT_COST_PER_TOKEN)` (0.00083 ETH), `require(supportedUIDTypes[id])`, `require(balanceOf(mintToAddress, id) == 0)`. `burn` is likewise `onlySigner` — **revocation exists and is instant**, but unilateral to whoever holds the signer key.

**The gate, `Go.goOnlyIdTypes`:**
```solidity
if (hasRole(ZAPPER_ROLE, account)) { return true; }
GoldfinchConfig legacyGoListConfig = _getLegacyGoList();
for (uint256 i = 0; i < onlyIdTypes.length; ++i) {
  uint256 idType = onlyIdTypes[i];
  if (idType == ID_TYPE_0 && legacyGoListConfig.goList(account)) { return true; }
  uint256 accountIdBalance = IUniqueIdentity0612(uniqueIdentity).balanceOf(account, idType);
  if (accountIdBalance > 0) { return true; }
  uint256 txOriginIdBalance = IUniqueIdentity0612(uniqueIdentity).balanceOf(tx.origin, idType);
  if (txOriginIdBalance > 0) {
    return IUniqueIdentity0612(uniqueIdentity).isApprovedForAll(tx.origin, account);
  }
}
return false;
```

Three notable behaviours: a legacy `goList` mapping still short-circuits for `ID_TYPE_0`; `ZAPPER_ROLE` is an unconditional bypass; and **`tx.origin` is used for access control** — if the EOA holds the UID and has `setApprovalForAll`'d the calling contract, that contract inherits the credential. The code carries its own warning comment.

Senior pool uses a restricted subset — `[ID_TYPE_0, ID_TYPE_1, ID_TYPE_3, ID_TYPE_4]` — so **US non-accredited individuals (`ID_TYPE_2`) are excluded from the senior pool.** A jurisdiction/accreditation rule expressed directly in code.

Enforcement: `TranchedPool.deposit` → `require(hasAllowedUID(msg.sender), "NA")`; withdrawal → `require(config.getPoolTokens().isApprovedOrOwner(msg.sender, tokenId) && hasAllowedUID(msg.sender), ...)`. **`setAllowedUIDTypes(uint256[] ids)` is `onlyLocker` — each borrower sets which investor types may fund its own pool.** `SeniorPool` calls `require(config.getGo().goSeniorPool(msg.sender), "NA")` on deposit, requestWithdrawal, cancel, and claim.

**Critical gap: the position tokens are NOT restricted.** `PoolTokens.sol` (ERC-721) has **no** `_beforeTokenTransfer` UID check; `Fidu.sol` (ERC-20) has **no** `go()` check — its hook concerns only asset/liability. **A KYC'd holder can freely transfer a PoolToken or FIDU to a non-KYC'd address**; the gate reappears only at withdrawal.

**Centralisation.** `SIGNER_ROLE` on `UniqueIdentity` is the whole KYC system — mint any type to any address, and **burn** any account's UID. `GO_LISTER_ROLE` runs the legacy list. `GoldfinchConfig` owner sets every core address and `LeverageRatio`. `ZAPPER_ROLE` is an unconditional bypass. `LOCKER_ROLE` (granted to the borrower *and* the owner) can `drawdown`, `lockPool`, `initializeNextSlice`, and `setAllowedUIDTypes`. **No timelock anywhere.**

**Does NOT solve.** UID encodes a *type*, not a *fact* — no issuer identity, no expiry on the credential (permanent until burned), no attestation payload, no revocation reason. Single signer key: a compromise mints unlimited KYC. `tx.origin` delegation is a documented footgun. Position tokens are freely transferable to non-KYC'd addresses. **No sanctions screening anywhere in the protocol.** Not portable, not composable, no privacy (a type-1 UID publicly announces "US accredited individual"). Underwriting and enforcement are entirely off-chain; `CreditLine` is a bookkeeping mirror with no on-chain recourse. Unmaintained since May 2023.

---

### 3.3 Maple Finance — `maple-labs/*` (v2)

**One line:** Institutional undercollateralised lending: permissioned ERC-4626 pools run by a Pool Delegate, lending to allowlisted borrowers, with a protocol-wide registry (`MapleGlobals`) and a bitmap-based lender permission engine. **The most actively maintained set in this survey** (`maple-core-v2` 2026-05-28, `syrup-utils` 2026-07-31).

**Key files:** `globals-v2/contracts/MapleGlobals.sol` + `GovernorTimelock.sol` · `pool-v2/contracts/{MaplePool,MaplePoolManager,MaplePoolDelegateCover,MaplePoolDeployer}.sol` · **`pool-permission-manager/contracts/MaplePoolPermissionManager.sol`** · `withdrawal-manager-queue/contracts/MapleWithdrawalManager.sol` + `utils/SortedLinkedList.sol` · `{fixed,open}-term-loan{,-manager}/` · `liquidations/`.

**Architecture.** `MaplePoolDeployer` atomically deploys a `MaplePoolManager` proxy, its `MaplePool` (ERC-4626), a `MaplePoolDelegateCover`, and a `MapleWithdrawalManager`. **`MaplePool` holds no logic** — every external function carries a `checkCall` modifier asking the manager for permission; the manager owns `totalAssets()`, `unrealizedLosses()`, `liquidityCap`, and the strategy set. `MapleGlobals` is a `NonTransparentProxied` singleton every factory consults for validity, pause state, fee rates and oracle prices.

**Compliance — four layers.**

*Layer 0 — the pool delegates everything.* `pool-v2/contracts/MaplePool.sol`:
```solidity
modifier checkCall(bytes32 functionId_) {
    ( bool success_, string memory errorMessage_ ) =
        IPoolManagerLike(manager).canCall(functionId_, msg.sender, msg.data[4:]);
    require(success_, errorMessage_);
    _;
}
```
Applied to `deposit`, `depositWithPermit`, `mint`, `mintWithPermit`, `removeShares`, `requestRedeem`, `requestWithdraw`, **and the ERC-20 transfer functions**:
```solidity
function transfer(address recipient_, uint256 amount_)
    public override(IERC20, ERC20) checkCall("P:transfer") returns (bool success_) { ... }
function transferFrom(address owner_, address recipient_, uint256 amount_)
    public override(IERC20, ERC20) checkCall("P:transferFrom") returns (bool success_) { ... }
```
**So Maple's ERC-4626 share token itself restricts `transfer` and `transferFrom`, checking both parties.**

*Layer 1 — `MaplePoolManager.canCall`* decodes calldata to find the affected lender(s):
```solidity
if (IGlobalsLike(globals()).isFunctionPaused(msg.sig)) return (false, "PM:CC:PAUSED");
...
if (functionId_ == "P:transfer" || functionId_ == "P:transferFrom") {
    address[] memory lenders_ = new address[](2);
    ( lenders_[0], lenders_[1] ) = functionId_ == "P:transfer" ?
        (caller_,              _address(params_[0])) :
        (_address(params_[0]), _address(params_[1]));
    if (!IPoolPermissionManagerLike(poolPermissionManager).hasPermission(address(this), lenders_, functionId_))
        return (false, "PM:CC:NOT_ALLOWED");
}
```
Redeem/withdraw/requestRedeem/requestWithdraw run the same check — **exits are permissioned too**, so a de-listed lender cannot withdraw. `maxDeposit` returns 0 rather than reverting, so ERC-4626 integrators see the restriction.

*Layer 2 — `MaplePoolPermissionManager`, four levels + bitmaps.* **The most expressive compliance model in this survey:**
```solidity
uint256 constant PRIVATE        = 0;  // allowlist only (default)
uint256 constant FUNCTION_LEVEL = 1;  // function-specific pool bitmaps
uint256 constant POOL_LEVEL     = 2;  // pool bitmaps
uint256 constant PUBLIC         = 3;  // always allow

function _hasPermission(address poolManager_, address lender_, uint256 permissionLevel_, bytes32 functionId_)
    internal view returns (bool hasPermission_)
{
    if (permissionLevel_ == PUBLIC) return true;
    if (lenderAllowlist[poolManager_][lender_]) return true;
    if (permissionLevel_ == PRIVATE) return false;
    if (permissionLevel_ == POOL_LEVEL) functionId_ = bytes32(0);
    uint256 poolBitmap_ = poolBitmaps[poolManager_][functionId_];
    hasPermission_ = (poolBitmap_ & lenderBitmaps[lender_]) == poolBitmap_;
}
```
`lenderBitmaps[lender]` is a 256-bit set of *attributes* the lender has; `poolBitmaps[poolManager][functionId]` is the set a pool *requires* — the check is a strict **superset test**, and requirements can differ per function. Bits are semantically meaningless on-chain; their meaning lives entirely in Maple's off-chain compliance system.

`PUBLIC` is a **one-way door**: `require(permissionLevels[poolManager_] != PUBLIC, "PPM:CP:PUBLIC_POOL")` in both `configurePool` and `setPoolPermissionLevel` — once public, never re-permissionable.

*Layer 3 — `MapleGlobals` registries:* `isBorrower`, `isCollateralAsset`, `isPoolAsset`, `isInstanceOf`, `poolDelegates`, `isContractPaused`, `isFunctionUnpaused`. Borrower gating happens at *deployment* time via `canDeployFrom(factory, caller)`. Pause is three-tier with per-function unpause carve-outs:
```solidity
function isFunctionPaused(address contract_, bytes4 sig_) public view override returns (bool) {
    return (protocolPaused || isContractPaused[contract_]) && !isFunctionUnpaused[contract_][sig_];
}
```
Timelock: `timelockParametersOf[contract][functionId] = TimelockParameters(delay, duration)` applied to upgrades — **with a bypass**: `require(msg.sender == globals_.securityAdmin(), "PM:U:NO_AUTH")`.

**Withdrawal queue.** `processRedemptions` is `onlyRedeemer` (a `WITHDRAWAL_REDEEMER` instance, the pool delegate, or the operational admin). `setManualWithdrawal(...)` pulls a lender out of the FIFO into `manualSharesAvailable[owner]` that only the delegate can then process. **A lender cannot force their own exit** — they can queue and cancel, but settlement is entirely at the delegate's discretion. Combined with `canCall` gating on `P:redeem`, exit is doubly permissioned.

**Centralisation.**

| Actor | Powers |
|---|---|
| **Governor** | All `onlyGovernor` in `MapleGlobals`: valid assets, deployers, security/operational/migration admins, treasury, price oracles, **`setManualOverridePrice`** (override any asset price), timelock windows, `unscheduleCall` for any caller. Also `admin()` in the PPM. |
| **Operational Admin** | `setValidBorrower`, `setValidPoolDelegate`, `activatePoolManager`, fee rates, `bootstrapMint`; in PPM can act as any pool delegate; on WM can `setManualWithdrawal` and `processRedemptions` on any pool. |
| **Security Admin** | `setProtocolPause`/`setContractPause`/`setFunctionUnpause`, and **can upgrade PoolManagers and WithdrawalManagers bypassing the timelock entirely**. |
| **Pool Delegate** | Per-pool: `setLenderAllowlist`, `setPoolBitmaps`, `setPoolPermissionLevel`, `setLiquidityCap`, `setWithdrawalManager`, `withdrawCover`, `triggerDefault`, `impairLoan`, `processRedemptions`. **Can de-list a lender, blocking that lender's transfers *and* redemptions.** |
| **Permission Admin** | `setLenderBitmaps` — global lender attributes across all Maple pools. |

**Does NOT solve.** No on-chain identity or attestation: `lenderBitmaps` is 256 opaque bits whose meaning exists only off-chain; `lenderAllowlist` is a bare boolean. No credential, issuer, signature, or proof. **No expiry** on any permission. No jurisdiction or accreditation taxonomy (unlike Goldfinch). **No sanctions-list integration.** Nothing portable outside Maple. Because permissions gate *exit* as well as entry, a de-listed lender's capital is frozen inside the pool with no on-chain recourse. `PUBLIC` is irreversible. `securityAdmin` can upgrade live pool logic with no delay. No privacy.

---

### 3.4 Ondo Finance

**One line:** Tokenised US Treasuries and money-market exposure (OUSG, USDY) as permissioned ERC-20s, each wrapped by an optional rebasing token, gated by either a KYC registry (OUSG) or an allowlist + blocklist + Chainalysis-sanctions triple (USDY).

**Source caveat:** products are live and among the largest RWA issuances, but the *public source is fragmented*. `ondoprotocol/usdy` (2024-06) is partial and ships **no LICENSE file at all** — technically not open source. The complete OUSG/rOUSG/Flux code is public only through Code4rena audit snapshots.

**Key files:** `contracts/kyc/{KYCRegistry,KYCRegistryClient,KYCRegistryClientUpgradeable}.sol` · `contracts/ousg/{ousg,rOUSG,ousgInstantManager,ousgManager}.sol` · `contracts/cash/token/{Cash,CashKYCSender,CashKYCSenderReceiver}.sol` · `contracts/cash/CashManager.sol` · **`contracts/lending/**` (Flux Finance, a Compound-v2 fork — only public copy)** · `contracts/usdy/{USDY,rUSDY,rUSDYFactory}.sol` · `contracts/usdy/allowlist/AllowlistUpgradeable.sol` · `contracts/usdy/blocklist/Blocklist.sol` · `contracts/sanctions/SanctionsListClient*.sol` + `contracts/external/chainalysis/ISanctionsList.sol` · `contracts/{RWAHub,RWAHubOffChainRedemptions}.sol`, `usdy/USDYManager.sol` · `contracts/rwaOracles/RWADynamicOracle.sol` · `contracts/bridge/{SourceBridge,DestinationBridge}.sol`.

**Architecture — two parallel stacks.** *OUSG:* an `ERC20PresetMinterPauserUpgradeable` that also inherits `KYCRegistryClientUpgradeable`, consulting a shared `KYCRegistry` at a per-token `kycRequirementGroup`; `rOUSG` wraps it into a share-based rebasing token priced by an `IRWAOracle`; `ousgInstantManager` mints/redeems against USDC and BlackRock BUIDL. *USDY:* inherits three independent client mixins — `AllowlistClientUpgradeable`, `BlocklistClientUpgradeable`, `SanctionsListClientUpgradeable`; `rUSDY` is the rebasing wrapper; `RWAHub`/`USDYManager` run the subscription/redemption queue with a `claimableTimestamp` delay. **Flux Finance** is a separately-governed Compound-v2 fork accepting OUSG as collateral, inheriting OUSG's restrictions by construction.

**Compliance — OUSG path.** The registry combines a per-group whitelist with a live sanctions oracle:

```solidity
mapping(uint256 => mapping(address => bool)) public kycState;
mapping(uint256 => bytes32) public kycGroupRoles;
ISanctionsList public immutable sanctionsList;

function getKYCStatus(uint256 kycRequirementGroup, address account) external view override returns (bool) {
    return kycState[kycRequirementGroup][account] && !sanctionsList.isSanctioned(account);
}
```

Writes are either role-gated batch calls or **EIP-712 signature-based self-registration**, which is genuinely differentiated — onboarding is user-paid and permissionless-to-relay:

```solidity
bytes32 public constant _APPROVAL_TYPEHASH =
    keccak256("KYCApproval(uint256 kycRequirementGroup,address user,uint256 deadline)");

function addKYCAddressViaSignature(uint256 kycRequirementGroup, address user, uint256 deadline,
                                   uint8 v, bytes32 r, bytes32 s) external {
    require(v == 27 || v == 28, "KYCRegistry: invalid v value in signature");
    require(!kycState[kycRequirementGroup][user], "KYCRegistry: user already verified");
    require(block.timestamp <= deadline, "KYCRegistry: signature expired");
    bytes32 structHash = keccak256(abi.encode(_APPROVAL_TYPEHASH, kycRequirementGroup, user, deadline));
    address signer = ECDSA.recover(_hashTypedDataV4(structHash), v, r, s);
    _checkRole(kycGroupRoles[kycRequirementGroup], signer);
    kycState[kycRequirementGroup][user] = true;
}
```

Token check (`contracts/ousg/ousg.sol`):

```solidity
function _beforeTokenTransfer(address from, address to, uint256 amount) internal override {
    super._beforeTokenTransfer(from, to, amount);
    require(_getKYCStatus(_msgSender()), "CashKYCSenderReceiver: must be KYC'd to initiate transfer");
    if (from != address(0)) require(_getKYCStatus(from), "...`from` address must be KYC'd to send tokens");
    if (to   != address(0)) require(_getKYCStatus(to),   "...`to` address must be KYC'd to receive tokens");
}
```

**A three-party check — `msg.sender` (the spender/operator), `from`, and `to`** — stricter than Centrifuge, Tinlake or Superstate. `CashKYCSender.sol` is the sender-only variant; `Cash.sol` is unrestricted.

**Compliance — USDY path, three independent lists:**

```solidity
function _beforeTokenTransfer(address from, address to, uint256 amount) internal override {
    super._beforeTokenTransfer(from, to, amount);
    if (from != msg.sender && to != msg.sender) {
      require(!_isBlocked(msg.sender),    "USDY: 'sender' address blocked");
      require(!_isSanctioned(msg.sender), "USDY: 'sender' address sanctioned");
      require(_isAllowed(msg.sender),     "USDY: 'sender' address not on allowlist");
    }
    if (from != address(0)) { /* same three for from */ }
    if (to   != address(0)) { /* same three for to   */ }
}
```

Nine `require`s per transfer in the worst case — the most expensive compliance check in this cohort, and **the only one with a live third-party sanctions oracle** (Chainalysis `ISanctionsList.isSanctioned`).

**The allowlist has a genuinely novel feature: versioned terms-of-service.**

```solidity
mapping(address => mapping(uint256 => bool)) public verifications;   // user => termIndex => accepted
uint256 public currentTermIndex = 0;
function addTerm(string calldata term) ... { ... setCurrentTermIndex(terms.length - 1); }
function setValidTermIndexes(uint256[] calldata _validIndexes) ...
function addSelfToAllowlist(uint256 termIndex) external override { _setAccountStatus(msg.sender, termIndex, true); }
```

A user self-attests acceptance of a specific terms version; when Ondo publishes new terms and narrows `validTermIndexes`, **every user on an old version is silently de-allowlisted in one transaction.** The only ToS-versioning primitive found anywhere in this survey.

**Rebasing mechanics.** `rUSDY` holds shares and derives balances from the oracle: `balanceOf(a) = (_sharesOf(a) * oracle.getPrice()) / (1e18 * BPS_DENOMINATOR)`, with `BPS_DENOMINATOR = 10_000` scaling purely for rounding, and `if (usdyAmount < BPS_DENOMINATOR) revert UnwrapTooSmall();`.

**Centralisation.** `REGISTRY_ADMIN` can `assignRoletoKYCGroup(group, role)` — reassign who controls any KYC group. **`KYC_CONFIGURER_ROLE` on the token can `setKYCRegistry(address)` — repoint the token at an entirely different registry.** `LIST_CONFIGURER_ROLE` on USDY can `setBlocklist`/`setAllowlist`/`setSanctionsList` — swap or neutralise any of the three. Allowlist owner can mass-revoke by invalidating a term index. **`BURNER_ROLE`: `USDY.burn(address from, uint256 amount)` is explicitly documented as an "admin-burn" — the admin can burn any holder's tokens with no consent.** `USDY_MANAGER_ROLE` can `setOracle(address)` — **replace the price oracle, which directly rewrites every holder's `balanceOf`.** All tokens are `TransparentUpgradeableProxy` with **no timelock** in the audited source. And Chainalysis is an external oracle whose operator can freeze an address across all Ondo tokens without Ondo acting.

**Does NOT solve.** Despite the name, the "KYC Registry" stores no KYC data — a `group → address → bool` map with no attestation, issuer, expiry, level, or evidence. `kycRequirementGroup` is an opaque integer, not a jurisdiction model. Nothing portable. No user recourse: burn, list-swap, oracle-swap, and undelayed proxy upgrades. Allowlist state fully public. ToS mass-revocation is silent with no grace period. The three USDY lists are AND-ed with no precedence and no reason codes. Redemption is off-chain and discretionary. **Public source is incomplete and unlicensed.**

---

### 3.5 Superstate — `superstateinc/ustb`

**One line:** Tokenised Treasury (USTB) and crypto-carry (USCC) funds as pausable ERC-20s whose every transfer consults a single upgradeable `AllowList` keyed on an **entity** rather than an address, with per-fund permissions. Live; BUSL-1.1. Only 5★ but production code.

**Key files:** `src/allowlist/AllowList.sol` (V2) · `src/allowlist/v1/AllowListV1.sol` · `src/interfaces/allowlist/IAllowListV2.sol` (`type EntityId is uint256`) · `src/SuperstateToken.sol` (V4 base) · `src/v1/{SuperstateTokenV1,USTBv1,USCCv1}.sol` (V1 was ERC-7246 "encumberable") · `contract_deployment/`.

**Architecture.** One `AllowList` singleton serves all Superstate funds. `SuperstateToken` is the shared implementation behind USTB and USCC proxies — `ERC20Upgradeable` + `PausableUpgradeable` + `Ownable2StepUpgradeable`, with a **second, independent `accountingPaused` flag** gating mint/burn separately from transfers. Beyond transfers it supports on-chain subscription (`subscribe(inAmount, stablecoin)` priced by a `SuperstateOracle` with `maximumOracleDelay` and a `MINIMUM_ACCEPTABLE_PRICE` floor), off-chain redemption (`offchainRedeem`, or a plain `transfer` to `address(this)`), and `bridge(...)`. V1's ERC-7246 encumbrance machinery is deprecated in place.

**The entity model is the distinguishing idea:**

```solidity
mapping(address => EntityId) public addressEntityIds;
mapping(EntityId => mapping(string fundSymbol => bool permission)) public fundPermissionsByEntityId;
mapping(address protocol => uint256 numberOfFunds) public protocolPermissionsForFunds;
mapping(address protocol => mapping(string fundSymbol => bool permission)) public protocolPermissions;
```

Permissions attach to an **`EntityId`**, and an entity may own many addresses. **One institution = one entity = N wallets**; permissioning the institution permissions every wallet at once.

```solidity
function isAddressAllowedForFund(address addr, string calldata fundSymbol) external view returns (bool) {
    if (EntityId.unwrap(addressEntityIds[addr]) == 0) return protocolPermissions[addr][fundSymbol];
    return isEntityAllowedForFund(addressEntityIds[addr], fundSymbol);
}
```

A second track — **protocol permissions** for smart contracts (DeFi integrations) — is deliberately mutually exclusive with entities, with an EOA guard (`extcodesize(addr) == 0 → revert CodeSizeZero()`) and a symmetric guard on the entity side. Entity-id assignment is **two-step, never a direct swap**: `if (EntityId.unwrap(prevId) != 0 && EntityId.unwrap(entityId) != 0) revert NonZeroEntityIdMustBeChangedToZero();` — preventing an accidental one-tx transfer of a wallet between institutions.

Permissions are **per-fund, keyed by the token's own symbol**: `allowListV2.isAddressAllowedForFund(addr, symbol())`. An investor can be cleared for USTB but not USCC.

**Transfer enforcement** — not a `_beforeTokenTransfer` override; the public functions are overridden directly so the redeem path can be special-cased:

```solidity
function transfer(address dst, uint256 amount) public override(IERC20Upgradeable, ERC20Upgradeable) returns (bool) {
    if (!isAllowed(msg.sender)) revert InsufficientPermissions();
    if (dst == address(this)) {
        _requireNotAccountingPaused();
        _burn(msg.sender, amount);
        emit OffchainRedeem({burner: msg.sender, src: msg.sender, amount: amount});
    } else {
        _requireNotPaused();
        if (!isAllowed(dst)) revert InsufficientPermissions();
        _transfer(msg.sender, dst, amount);
    }
    return true;
}
```

Two consequences: **transferring to `address(this)` is a redemption**, so the destination check is deliberately skipped on that branch; and **`transferFrom` does not check `msg.sender`** — an un-allowlisted spender may move an allowlisted holder's tokens between two allowlisted addresses. Contrast with Ondo, which checks all three parties.

**Two independent pause axes** — `pause()` blocks transfers, `accountingPause()` blocks mint/burn — so transfers can be halted while redemptions still settle, or vice versa. **Ownership cannot be renounced**: `renounceOwnership()` reverts `RenounceOwnershipDisabled()` on both contracts.

**Centralisation — the most centralised design in this cohort by an order of magnitude, and it does not hide it.** A single `owner` on `AllowList` can `setEntityIdForAddress`, `setEntityIdForMultipleAddresses`, `setEntityAllowedForFund`, `setProtocolAddressPermission(s)` — grant or revoke any address's ability to hold any Superstate fund, instantly, in bulk. A single `owner` on `SuperstateToken` can `mint`, `bulkMint`, **`adminBurn(src, amount)` (unilateral confiscation)**, `pause`/`accountingPause`, and **`initializeV3(AllowList)` — repoint the token at a different AllowList entirely** — plus `superstateOracle`, `maximumOracleDelay`, `supportedStablecoins`, `redemptionContract`, `supportedChainIds`. Both are upgradeable proxies driven through Fireblocks per the README. **No on-chain timelock, no multisig requirement in code, no guardian split, no role decomposition (no `AccessControl` at all).**

**Does NOT solve.** `EntityId` is a bare `uint256` — no name, attestation, issuer, evidence, jurisdiction, accreditation tier, or verification timestamp. **No expiry** — nothing decays, so a stale allowlist stays valid indefinitely and re-verification is invisible. **No sanctions integration** (unlike Ondo) and **no freeze primitive** (unlike Centrifuge) — the only lever is removing the permission, which blocks send *and* receive, stranding the holder with no path out except an owner `adminBurn`. `transferFrom` leaves the spender unchecked. The entity↔address mapping is fully public, so the on-chain graph reveals **which wallets belong to the same institution** — arguably worse privacy than a flat allowlist.
### 3.6 TrueFi (rebranding to **Elara**)

**Live/dead:** contract repos static since 2024. The only 2026 activity in `TrueFi-Protocol` is `elara-defillama-adapters` (2026-07-27), `elara-dimension-adapters`, `elara-peggedassets-server` — **the brand has migrated to "Elara" and the on-chain codebase is frozen.** Note the org is `TrueFi-Protocol`, not `trusttoken` (which now hosts stablecoin/Aleo work).

#### 3.6a Legacy v1/v2 — `trusttoken/contracts-pre22`

`contracts/truefi/{TrueLender,LoanToken,TrueFiPool,TrueRatingAgencyV2}.sol` · `contracts/truefi2/{TrueFiPool2,LineOfCreditAgency,FixedTermLoanAgency,TrueFiCreditOracle,BorrowingMutex,SAFU,Liquidator2}.sol`.

Borrower allowlist: `mapping(address => bool) public allowedBorrowers;` (owner-set). **LoanToken is non-transferable by default** — `mapping(address => bool) public canTransfer;` with:
```solidity
require(sender == lender || canTransfer[sender],
        "LoanToken: This can be performed only by lender or accounts allowed to transfer");
```
**There is no lender-side KYC at all in v1/v2** — anyone can deposit into `TrueFiPool`. This is the permissionless-lender era.

#### 3.6b Capital Markets v1 — `TrueFi-Protocol/contracts-ragnarok`

`contracts/ragnarok/{ManagedPortfolio,ManagedPortfolioFactory,BulletLoans,ProtocolConfig}.sol` · `GlobalWhitelistLenderVerifier.sol`, `WhitelistLenderVerifier.sol`, `SignatureOnlyLenderVerifier.sol`, `TwoWhitelistsVerifier.sol`, `interfaces/ILenderVerifier.sol`.

**The compliance gate is fully pluggable and the interface is one function:**
```solidity
function isAllowed(address lender, uint256 amount, bytes memory signature) external view returns (bool);
```
Single call site, `ManagedPortfolio.sol:86`:
```solidity
require(lenderVerifier.isAllowed(msg.sender, depositAmount, metadata),
        "ManagedPortfolio: Lender is not allowed to deposit");
```

Four implementations ship, and they are worth naming because they span the design space:

1. **`GlobalWhitelistLenderVerifier`** — the KYC gate, and it is nothing but a manager-controlled address map: `mapping(address => bool) public isWhitelisted;`, `setWhitelistStatus` / `setWhitelistStatusForMany` `onlyManager`. **No expiry, no identity type, no jurisdiction, no attestation. KYC is entirely off-chain; the contract stores a boolean the operator flips.**
2. **`WhitelistLenderVerifier`** — same, keyed per-portfolio.
3. **`SignatureOnlyLenderVerifier`** — no whitelist at all; the lender EIP-712-signs a terms-of-service attestation. `AGREEMENT_TYPEHASH = keccak256("Agreement(string confirmation)")`, domain `"TrueFi"` v `"1.0"`, ERC-1271 supported. This is *legal-consent capture*, not identity.
4. **`TwoWhitelistsVerifier`** — the only one touching an external regulated registry, and it **ORs** it:
   ```solidity
   return registryService.isInvestor(registryService.getInvestor(lender)) ||
          globalWhitelistService.isAllowed(lender, amount, signature);
   ```
   `DSRegistryServiceInterface` is **Securitize's** investor registry. The `||` means the local whitelist is a full bypass of the regulated registry. *This declaration is also the only public trace of Securitize's DS Protocol interface found in this entire survey.*

**LP shares are hard non-transferable:** `require(from == address(0) || to == address(0), "ManagedPortfolio: transfer of LP tokens prohibited")`. Compliance by immobility.

**Centralisation.** The portfolio `manager` can `setLenderVerifier` — **swap the entire KYC policy, including to a no-op** — plus `setMaxSize`, `setEndDate`, `createBulletLoan` (transfers principal directly to an arbitrary borrower address), `markLoanAsDefaulted`.

#### 3.6c Structured Credit Vaults — `TrueFi-Protocol/contracts-carbon` (BUSL-1.1)

`contracts/{StructuredPortfolio,StructuredPortfolioFactory,TrancheVault,LoansManager,ProtocolConfig}.sol` · `contracts/controllers/{DepositController,WithdrawController,TransferEnabledController,TransferDisabledController}.sol` · `contracts/lenderVerifiers/AllowAllLenderVerifier.sol`.

Tranched senior/mezz/equity portfolios of `FixedInterestOnlyLoans`, **each tranche an ERC-4626 vault with three swappable controllers** — deposit, withdraw, transfer. The generalised version of the ragnarok `ILenderVerifier` idea.

*Deposit axis:* `DepositController.maxDeposit` returns 0 when `!lenderVerifier.isAllowed(receiver)` — the ERC-4626-correct way to express "not permitted". **The shipped verifier is `AllowAllLenderVerifier` (`return true`), so carbon vaults are permissionless by default**; the KYC verifier is a deployment-time choice.

*Transfer axis:* `TrancheVault._transfer` → `require(transferController.onTransfer(...), "TV: Transfer not allowed")`. `TransferDisabledController.onTransfer` is literally `return false;` — a permanent freeze.

**Centralisation.** `TRANCHE_CONTROLLER_OWNER_ROLE` can hot-swap the entire compliance policy of a **live** tranche, including replacing a KYC verifier with `AllowAllLenderVerifier` or freezing all transfers.

#### 3.6d Permissioned Portfolios — `contracts-beryllium` / `contracts-tequila`

The only place TrueFi implements security-token-grade controls. `PermissionedPortfolio.sol` implements **EIP-1644 controller transfer**:

```solidity
bytes32 public constant FORCED_TRANSFERS_ADMIN_ROLE = keccak256("FORCED_TRANSFERS_ADMIN_ROLE");

function controllerTransfer(address _from, address _to, uint256 _value)
    external whenNotPaused onlyRole(FORCED_TRANSFERS_ADMIN_ROLE) {
    _transfer(_from, _to, _value);
    emit ControllerTransfer(msg.sender, _from, _to, _value);
}
```

A named admin can move any holder's shares to any address with no consent and no cap. The role is **its own role admin** (`_setRoleAdmin(FORCED_TRANSFERS_ADMIN_ROLE, FORCED_TRANSFERS_ADMIN_ROLE)`) — self-perpetuating, and the manager cannot revoke it. Also here: `MerkleTreeVerifierDepositController.sol` (Merkle-proof allowlist — the one gas-efficient variant in the whole TrueFi codebase) and `contracts-tequila/AlternativeTradingSystemDepositStrategy.sol` (ATS/broker-dealer hook).

---

### 3.7 Clearpool — **the core protocol is closed-source**

**The most important negative finding in this section.** `clearpool-finance` has 12 public repos and **none is the lending protocol**:

| Repo | What it actually is |
|---|---|
| `clearpool-finance/CPOOL` | `contracts/CPOOL.sol`, `Vesting.sol`, `AutoVesting.sol` — governance token + vesting. |
| `clearpool-finance/clearpool-payfi-vaults` | A **fork of Se7en-Seas/Veda BoringVault** (`src/base/BoringVault.sol`, `src/atomic-queue/AtomicQueue.sol`, dozens of `DecodersAndSanitizers`). Deployment configs for `eth-ola-payfi`, `eth-hex-payfi`, `eth-blackopal-ls2`. Includes `ClearpoolVaultDecoderAndSanitizer.sol` and an **`AnemoyDecoderAndSanitizer.sol`**. Audits by 0xmacro, pashov, spearbit checked into `audit/`. |
| everything else | forks of DefiLlama adapters, ledger-live, idle-tranches, yield-server, trustwallet-listing. |

`PoolFactory`, `PoolMaster`, cpTokens, and **Clearpool Prime are not published anywhere on GitHub** — Etherscan-verified only. Third-party audit summaries at `mixbytes/audits_public/Clearpool/`. The only readable copy is an Etherscan mirror, e.g. `tintinweb/smart-contract-sanctuary-polygon → contracts/mainnet/98/9827d94f5484326806fA43Ee8CEE3c7711280CfD_PoolMaster.sol` (2,668 lines flattened).

**Reading that verified `PoolMaster` (v1.1.0, Solidity 0.8.9):** `contract PoolMaster is PoolRewards, PoolConfiguration, PoolMetadata` over `PoolBase → PoolBaseInfo → ERC20Upgradeable` — **the pool contract *is* the cpToken**. Lenders `provide`/`redeem`; the manager `borrow`/`repay`; utilisation drives an `IInterestRateModel`; `warningUtilization`, `provisionalDefaultUtilization`, `warningGracePeriod`, `maxInactivePeriod`, `periodToStartAuction` govern default; defaulted pools go to `IAuction` where the manager's staked CPOOL is burned.

**Compliance enforcement in the public pools: THERE IS NONE.** A case-insensitive grep for `whitelist|kyc|blacklist|permission|accredit` across the entire flattened `PoolMaster` returns **zero matches**. `_beforeTokenTransfer` is the stock unmodified OpenZeppelin hook. **Clearpool's permissionless pools are fully open to any address and cpTokens are freely transferable.** The only gate is on the *borrower* side — pools are created by `PoolFactory` for KYC'd institutional borrowers off-chain.

**Clearpool Prime** — the whitelisted/KYC pool product — has **no public source and no verified interface in any public repo**. Its whitelist mechanism cannot be verified from code. Everything published about it is documentation. That is a real gap: the KYC-gated product of a major RWA credit protocol is unauditable from source.

---

### 3.8 Untangled Finance

**Source caveat:** the official `untangledfinance` org has **no protocol contracts** — only docs sites, a `soroban-vault-contract`, and web tooling. The full protocol source exists at **`fsinbad/untangled-protocol`**, branch `dev`, HEAD `a017820` ("Upgrade pool imple on celo", 2024-05-31), `package.json` name `untangled-protocol-open`, **AGPL-3.0**, with `deployments/` for ether, polygon, polygon_v2, celo, alfajores, amoy, mumbai, sepolia. Docs repo pushed 2026-06 → the protocol is alive, the contracts are frozen at mid-2024.

**One line:** Securitisation pools taking real-world loans as ERC-721 collateral (`LoanAssetToken`) and issuing senior (SOT) / junior (JOT) note tokens against a NAV waterfall.

**Key files (`contracts/`):** `protocol/pool/{Pool,PoolStorage,SecuritizationManager,NoteTokenVault,SecuritizationPoolValueService}.sol` · `tokens/ERC20/NoteToken.sol` · `protocol/note-sale/MintedNormalTGE.sol` + `fab/{NoteTokenFactory,TokenGenerationEventFactory}.sol` · `tokens/ERC721/{LoanAssetToken,UntangledERC721,LATValidator}.sol`, `protocol/loan/LoanKernel.sol` · **`protocol/Go.sol`, `uid/UniqueIdentity.sol`, `storage/Registry.sol`** · `libraries/logic/{PoolAssetLogic,PoolNAVLogic,RebaseLogic,TGELogic,GenericLogic}.sol`, `libraries/Discounting.sol`.

**Architecture.** `SecuritizationManager` (POOL_ADMIN_ROLE) deploys `Pool` proxies. Each pool runs two token generation events via `MintedNormalTGE` — junior first, senior unlocks once `currencyRaised() >= initialAmount()`. Investors call `SecuritizationManager.buyTokens(tge, amount)`. Loans arrive as `LoanAssetToken` ERC-721s validated by an EIP-712 `LATValidator` signature, and `PoolNAVLogic`/`Discounting` compute a discounted-cash-flow NAV driving the senior/junior rebase. Redemptions are epoch-batched through `NoteTokenVault`, executed by a `BACKEND_ADMIN_ROLE` off-chain operator.

**Compliance — a direct fork of Goldfinch's UID system.** `contracts/protocol/Go.sol` carries the header `// https://github.com/goldfinch-eng/mono ... Copyright (C) 2022 GoldFinch / Copyright (C) 2023 Untangled.Finance`. Same soulbound ERC-1155, same `SIGNER_ROLE` EIP-191 mint signature over `keccak256(abi.encodePacked(account, id, expiresAt, address(this), nonces[account], block.chainid))`, same `MINT_COST_PER_TOKEN = 830000 gwei`, and **`burnFrom(address account, uint256 id) public onlyRole(SUPER_ADMIN_ROLE)`** — an admin can unilaterally revoke anyone's identity.

The same ID-type taxonomy (0 = non-US individual … 4 = non-US entity), **but with a genuine inconsistency**: `UniqueIdentity.sol` labels 0–3 differently from `Go.sol` (`1 = US individual, 2 = non-US entity, 3 = US entity`) — two contracts in the same repo disagree about what an ID type means.

The gate (`Go.goOnlyIdTypes`) is Goldfinch's, `tx.origin` branch and `ZAPPER_ROLE` bypass included. Call sites: `SecuritizationManager.buyTokens` → `require(hasAllowedUID(_msgSender()), 'Unauthorized. Must have correct UID')`, and `NoteTokenVault.sol:103` on redeem-order creation. `setAllowedUIDTypes(uint256[])` is `onlyRole(DEFAULT_ADMIN_ROLE)`.

**The note-token transfer restriction is separate and much cruder — and there is a hole between the two mechanisms.** `contracts/tokens/ERC20/NoteToken.sol`:
```solidity
function _beforeTokenTransfer(address from, address to, uint256 amount) internal virtual override {
    Registry registryContract = IPool(_poolAddress).registry();
    require(from == address(0) || registryContract.isValidNoteTokenTransfer(from, to), 'Invalid transfer');
}
```
and `contracts/storage/Registry.sol`:
```solidity
function isValidNoteTokenTransfer(address from, address to) external view returns (bool) {
    return whiteListFromAddresses[from] || whiteListToAddresses[to];
}
```
**This is an OR, not an AND** — one whitelisted sender is enough to move notes to *any* address, and the UID check does **not** apply on secondary transfer. A UID is required to buy from the TGE and to redeem, but a whitelisted intermediary can transfer SOT/JOT to a non-UID holder.

**On Chainlink:** the repo depends on `@chainlink/contracts` and `@chainlink/contracts-ccip`, and has `protocol/ccip/{UntangledBridgeRouter,UntangledSender,UntangledReceiver}.sol` — **these are for cross-chain pool bridging, not rating.** A grep for `rating|credio|AggregatorV3|oracle` across `contracts/*.sol` at `dev` HEAD returns **no matches**. The Chainlink-delivered ML credit rating ("Credio") is a **separate off-chain product** (`untangledfinance/credio-docs`, `credio-agents`) and is **not wired into the pool contracts**. Risk scores are set manually: `Pool.setupRiskScores(...)` and `updateAssetRiskScore(bytes32 nftID_, uint256 risk_)`, both `onlyRole(POOL_ADMIN_ROLE)`.

**Centralisation.** `SIGNER_ROLE` mints every UID; `SUPER_ADMIN` burns any UID; `POOL_ADMIN_ROLE` sets risk scores and writes off loans (thereby moving NAV); `BACKEND_ADMIN_ROLE` executes redemption epochs and can `setRedeemDisabled(pool, true)` to halt all redemptions; `OWNER_ROLE` can `withdrawAssets`; Registry `onlyAdmin` controls the note-transfer whitelist. Plus `ORIGINATOR_ROLE`, `VALIDATOR_ROLE`, `MINTER_ROLE`, `ZAPPER_ROLE`, `PAUSER_ROLE`.

**Does NOT solve.** UID has no on-chain expiry check at *use* time (only at mint-signature time), so stale KYC keeps working until an admin burns it; the ID-type enum is internally inconsistent; secondary note transfers are not UID-gated; NAV and risk are admin-asserted, not attested; redemption is entirely at the backend operator's discretion.

---

### 3.9 Credix (Solana / Anchor, Rust)

**Live/dead:** `credix-app` and `credix-client` are **archived**; last program push 2023-03-07. `credipay-rdme-docs` pushed 2026-08 — **the company pivoted to CrediPay**; the lending protocol is dormant. Program ID `6i5vHpj1fVDqaWxknwH8mfCjkm2zZVwgDtfPMg19nzQK`.

**Where the code is:** `credix-finance/credix-permissioned-market`, branch **`devnet-deploy`** — a Cargo workspace containing the actual Credix Anchor program, not just the market proxy: `programs/credix/src/{lib,context,state,processor,errors,util,spl_token_utils}.rs` · `programs/credix-permissioned-market/src/lib.rs` (program ID `GuPsqCV7H2bw35UFBHvmzNgK28qVe92U5vq7JJigjPUv`) · `permissioned/src/{lib,middleware,proxy}.rs` (a Serum DEX market-proxy middleware fork). SDK: `credix-finance/credix-client` branch `localnet`.

**Architecture.** One `GlobalMarketState` PDA per market holds the liquidity pool, an LP mint whose freeze authority is a `signing-authority` PDA, and a `gatekeeper_network: Pubkey`. Investors `deposit_funds`/`withdraw_funds`; the market owner creates `Deal`s. **LP tokens are frozen at rest** and only thawed for the duration of a permissioned Serum order — that is how Credix gets a compliant secondary market.

**Compliance — TWO independent gates, which is unusual and notable.**

**Gate 1 — `credix_pass` PDA (protocol-level role/status):**
```rust
#[account]
#[derive(Default)]
pub struct CredixPass { pub bump: u8, pub active: bool }
```
Seeds: `[global_market_state, pass_holder, b"credix-pass"]`. The Anchor constraint:
```rust
#[account(
    seeds = [global_market_state.key().as_ref(), investor.key.as_ref(), CREDIX_PASS_SEED.as_bytes()],
    bump,
    constraint = credix_pass.active @ ErrorCode::CredixPassInactive,
)]
pub credix_pass: Account<'info, CredixPass>,
```
**Because the seed includes the investor's pubkey, a missing pass makes the account derivation fail — the instruction cannot even be constructed.** Deactivation is one instruction: `update_credix_pass(ctx, is_active: bool)`, market-owner-callable, no timelock.

**Gate 2 — Civic gateway token (the actual KYC):**
```rust
pub mod gateway_program { declare_id!("gatem74V238djXdzWnJf94Wo1DcnuGkfijbf3AuBhfs"); }

pub fn civic_check<'a>(user: &AccountInfo<'a>, gateway_token: &AccountInfo<'a>, gatekeeper: &Pubkey)
    -> Result<(), GatewayError> {
    Gateway::verify_gateway_token_account_info(
        gateway_token, user.key, gatekeeper,
        Some(VerificationOptions { check_expiry: false, expiry_tolerance_seconds: None }),
    )
}
```
Called at the top of `deposit_funds` and in `freeze_lp_tokens`/`thaw_lp_tokens`.

**Important weakness, quoted exactly: `check_expiry: false`.** Credix explicitly disables Civic gateway-token expiry checking — **an expired KYC pass still passes `civic_check`.** Revocation must therefore be driven through `credix_pass.active` by the operator, not by the identity provider.

**Gate 3 — LP tokens are frozen SPL accounts.** The `signing-authority` PDA is both mint and **freeze** authority. Secondary trading only happens through `credix-permissioned-market`, which wraps every Serum instruction with a thaw-before / freeze-after CPI pair:
```rust
fn new_order_v3(&self, ctx: &mut Context, _ix: &mut NewOrderInstructionV3) -> ProgramResult {
    self.thaw_lp_token_cpi(ctx);
    self.freeze_lp_token_cpi(ctx);
    ctx.accounts = ctx.accounts[13..].to_vec();
    Ok(())
}
```
and the `FreezeThawLpTokens` context re-checks **both** gates on every instruction. `fallback` returns `Err(ProgramError::InvalidInstructionData)`.

**This is architecturally the strongest secondary-market containment in the entire survey:** the token is frozen by default and can only move inside a program that re-verifies identity on every instruction.

**Does NOT solve.** Expiry is deliberately ignored. The pass has no jurisdiction/accreditation fields in this branch (`bump` + `active` only). No on-chain record of what KYC was performed. No sanctions screening beyond whatever Civic does off-chain. And the whole thing is now dormant.

---

### 3.10 Midas — `midas-apps/contracts`

**The most actively developed repo in this survey** — pushed 2026-07-31, GPL-3.0. Notably ships `.claude/skills/` (add-changeset, feynman-auditor, nemesis-auditor, state-inconsistency-auditor, solidity-style, testing) — an AI-assisted audit workflow checked into the repo. `.openzeppelin/` manifests cover mainnet, base, arbitrum-one, optimism, bsc, sepolia, scroll plus ~18 more chain IDs. Contracts built by **RedDuck Software**.

**Token roster** (`config/types/tokens.ts`) — started as mTBILL/mBASIS, now a **~50-token white-label platform**: `mTBILL, mBASIS, mBTC, mEDGE, mRE7, mRE7SOL, mMEV, mSL, mFONE, mHYPER, mAPOLLO, hbUSDT, hbXAUt, TACmBTC, TACmEDGE, TACmMEV, mLIQUIDITY, hypeETH, hypeBTC, hypeUSD, tETH, tUSDe, tBTC, mevBTC, lstHYPE, liquidHYPE, hbUSDC, mFARM, wVLP, dnHYPE, kmiUSD, msyrupUSD, dnPUMP, zeroGUSDV, zeroGETHV, zeroGBTCV, JIV, mRE7BTC, kitUSD, kitHYPE, kitBTC, dnFART, mXRP, msyrupUSDp, mWildUSD, plUSD, splUSD, tacTON, wNLP…`

**Key files:** `contracts/mToken.sol`, `contracts/mTokenPermissioned.sol` · `contracts/DepositVault.sol`, `RedemptionVault.sol` + variants (`…WithAave`, `…WithBUIDL`, `…WithMorpho`, `…WithUSTB`, `…WithSwapper`) · `contracts/abstract/{ManageableVault,MidasInitializable,WithSanctionsList}.sol` · `contracts/access/{MidasAccessControl,MidasAccessControlRoles,WithMidasAccessControl,Greenlistable,Blacklistable,Pausable,MidasTimelockController}.sol` · `contracts/feeds/{DataFeed,CompositeDataFeed,CustomAggregatorV3CompatibleFeed,…}.sol` · `ROLES.md`.

**Architecture.** Every token is an upgradeable `mToken` (ERC20Pausable) minted/burned only by its paired `DepositVault`/`RedemptionVault`. A user deposits a supported stablecoin; the vault prices it against `DataFeed` and the token's own NAV feed, takes a fee, forwards the asset to `tokensReceiver` (an off-chain custodian address), and mints. Redemption is either `redeemInstant` (from vault liquidity) or `redeemRequest` (queued, admin-settled). All authorisation flows through a single `MidasAccessControl` shared by every contract.

**Compliance — THREE stacked checks in one internal function.** `contracts/abstract/ManageableVault.sol`:

```solidity
function _validateUserAccess(address user)
    internal view
    onlyGreenlisted(user)
    onlyNotBlacklisted(user)
    onlyNotSanctioned(user)
{}
```

Called at the top of every user-facing entry point, and **twice** on custom-recipient overloads:
```solidity
_validateUserAccess(msg.sender);
if (recipient != msg.sender) { _validateUserAccess(recipient); }
```

1. **Greenlist** — a *role* used as an allowlist, and it is **globally toggleable**:
   ```solidity
   bool public greenlistEnabled;
   modifier onlyGreenlisted(address account) { if (greenlistEnabled) _onlyGreenlisted(account); _; }
   modifier onlyAlwaysGreenlisted(address account) { _onlyGreenlisted(account); _; }   // ignores the toggle
   function setGreenlistEnable(bool enable) external {
       _onlyGreenlistToggler(msg.sender);
       require(greenlistEnabled != enable, "GL: same enable status");
       greenlistEnabled = enable;
   }
   ```
   **When `greenlistEnabled == false` the KYC check is skipped entirely.** The single most important line in the Midas compliance model: the allowlist is a per-vault switch a role-holder flips in one transaction.
2. **Blacklist** — `onlyNotBlacklisted` → `onlyNotRole(BLACKLISTED_ROLE, account)`. Always on.
3. **Sanctions** — a live Chainalysis oracle:
   ```solidity
   modifier onlyNotSanctioned(address user) {
       address _sanctionsList = sanctionsList;
       if (_sanctionsList != address(0)) {
           require(!ISanctionsList(_sanctionsList).isSanctioned(user), "WSL: sanctioned");
       }
       _;
   }
   ```
   Note the null-address escape: setting `sanctionsList = address(0)` disables screening.

**Token-level restriction, two tiers.**

`contracts/mToken.sol` — the default, permissionless-transfer tier, blacklist only, with a deliberate asymmetry:
```solidity
function _beforeTokenTransfer(address from, address to, uint256 amount) internal virtual override {
    if (to != address(0)) { _onlyNotBlacklisted(from); _onlyNotBlacklisted(to); }
    ERC20PausableUpgradeable._beforeTokenTransfer(from, to, amount);
}
```
`to == address(0)` is a burn — **a blacklisted holder can still be burned out of their position**, the intended seizure path. Reinforced by:
```solidity
function burn(address from, uint256 amount) external onlyRole(_burnerRole(), msg.sender) {
    _onlyNotBlacklisted(from); _burn(from, amount);
}
function burnGoverned(address from, uint256 amount) external onlyRole(_burnerRole(), msg.sender) {
    _burn(from, amount);   // no blacklist check
}
```
**`burnGoverned` is the explicit forced-seizure primitive** — a BURNER role can destroy any holder's tokens, blacklisted or not.

`contracts/mTokenPermissioned.sol` — the fully-restricted tier (mTBILL-class securities). Greenlist on both legs, and **this check bypasses the `greenlistEnabled` toggle** (it calls its own private `_onlyGreenlisted` with an unconditional `onlyRole`).

**Oracle.** `DataFeed.sol` wraps `AggregatorV3Interface` with three admin-set guards — `healthyDiff` (max staleness), `minExpectedAnswer`, `maxExpectedAnswer` — all mutable by `feedAdminRole()`. `CustomAggregatorV3CompatibleFeed` lets Midas publish its **own** NAV as a Chainlink-shaped feed; `ManageableVault._requireVariationTolerance` bounds each price move (`require(priceDifPercent <= variationTolerance, "MV: exceed price diviation")`).

**Centralisation.** A Midas admin can: flip the entire KYC check off (`setGreenlistEnable(false)`), blacklist any address instantly, `burnGoverned` any balance, change the price aggregator, change `variationTolerance`, redirect `tokensReceiver` and `feeReceiver`, `freeFromMinAmount(user, true)` per user, pause any individual function selector, and upgrade every contract. `MidasTimelockController` exists but its enforcement over these roles is a deployment-config question, not a code guarantee.

**Does NOT solve.** Greenlist membership carries **zero identity semantics** — one `bytes32` role, no jurisdiction, accreditation, expiry, or attestation. No on-chain proof of what KYC was done. The `greenlistEnabled` toggle means a live token's compliance posture is one transaction from being switched off. No travel-rule/counterparty data. A single shared `MidasAccessControl` is a systemic single point of failure across ~50 tokens on ~25 chains.

---

### 3.11 OpenEden

Four separate audited repos, all MIT, all pushed mid-2026 — **the most actively maintained OSS RWA stack after Midas.**

| Product | Repo | Contracts |
|---|---|---|
| TBILL vault | `openeden.vault.audit` | `OpenEdenVaultV2/V3Impl/V4Impl/V5Impl.sol`, `Controller.sol`, **`KycManager.sol`**, `TBillPriceOracle.sol`, `feeManager.sol`, `PartnerShip.sol`, `Timelock.sol`, `DoubleQueueModified.sol`, `redemption/UsycRedemption.sol` |
| USDO stablecoin | `openeden.usdoexpress.audit` | `tokens/USDO.sol`, `tokens/cUSDO.sol`, `extensions/USDOExpressV2.sol`, `extensions/AssetRegistry.sol`, `USDOMintRedeemLimiterV2.sol`, **`USDOPoRAssetsTracking.sol`**, `USDOMultiEVMPoRAddressList.sol` |
| PRISM staking | `openeden.prism.audit` | `core/{Token,Vault,RedemptionQueue}.sol`, `extension/{Express,AssetRegistry,MintRedeemLimiter}.sol` |
| HYBOND | `openeden.hybond.audit` | `core/KycManager.sol`, `core/Token.sol`, `extension/{Express,PriceOracle,DepositRedeemLimiter,PartnerShip}.sol`, `governance/GovernanceTimelock.sol` |

**Architecture (TBILL).** `OpenEdenVaultV5Impl` is an ERC-4626 whose `totalAssets` is driven by `TBillPriceOracle`. Deposits go through `feeManager` (workday/holiday fee split) and land with the off-chain treasury. Redemptions push a `(sender, receiver, shares, prevId)` tuple onto a `DoubleQueueModified` FIFO that a maintainer drains as T-bills settle; `redeemIns` bypasses the queue by selling USYC through `UsycRedemption`.

**Compliance — a genuine three-state model, not a boolean:**

```solidity
enum KycType { NON_KYC, US_KYC, GENERAL_KYC }
struct User { KycType kycType; bool isBanned; }
mapping(address => User) public userList;
bool public strictOn;
```

**US vs non-US is a first-class on-chain fact** — more than TrueFi, Clearpool, Superstate or Midas encode. Setters are split across five roles: `UPGRADE_ROLE`, `GRANT_ROLE`, `REVOKE_ROLE`, `BAN_ROLE`, `UNBAN_ROLE`, with bulk variants.

Enforcement, `OpenEdenVaultV5Impl.sol:1116`:
```solidity
function _validateKyc(address _from, address _to) internal view {
    bool res = kycManager.isKyc(_from) && kycManager.isKyc(_to) &&
               !kycManager.isBanned(_from) && !kycManager.isBanned(_to);
    if (!res) revert TBillInvalidateKyc(_from, _to);
}
```
Called on `deposit`, `redeem`, `redeemIns`, **and on every share transfer**:
```solidity
function _beforeTokenTransfer(address _from, address _to, uint256) internal view override {
    if (_from == address(0) || _to == address(0) || _from == address(this)) return;
    _validateKyc(_from, _to);
}
```
So **TBILL shares are fully non-transferable to non-KYC'd addresses**, both legs checked.

**Notable gap:** although `KycManager` stores US vs non-US and exposes `isUSKyc`/`isNonUSKyc`/`isStrict`, **`_validateKyc` in V5 does not use them** — it only checks `!= NON_KYC` and `!isBanned`. The jurisdictional distinction is recorded on-chain but not enforced in the vault path.

**Oracle.** `TBillPriceOracle` is admin/operator-published NAV, **not Chainlink-sourced**. `OPERATOR_ROLE` calls `updatePrice(uint256)` guarded by `maxPriceDeviation()`; **`updateCloseNavPriceManually(uint256 price) public onlyAdmin` has no deviation guard at all** — an admin can set any NAV. `maxPriceDeviation` is itself admin-mutable.

**Fee model.** `feeManager.sol` has four separate rates — `_txFeeWorkdayDepositPct`, `_txFeeWorkdayWithdrawPct`, `_txFeeHolidayDepositPct`, `_txFeeHolidayWithdrawPct` — selected by `getTxFeePct(action, isWeekend)`, plus `firstDeposit` minimum, `managementFeeRate`, `minTxsFee`, `maxHolidayAggDepositPct`/`maxHolidayDepositPct` caps. **This is a T-bill market-hours model expressed in Solidity** — deposits on non-settlement days cost more and are capped. Nothing else in this survey encodes settlement-calendar economics.

**USDO — a materially different, weaker posture, worth contrasting.** `tokens/USDO.sol` is a rebasing ERC-20 whose transfer hook is **banlist-only and sender-only**. KYC lives one layer up, in the mint/redeem gateway `extensions/USDOExpressV2.sol`: `if (!_kycList[from] || !_kycList[to]) revert USDOExpressNotInKycList(from, to);`

**So OpenEden runs two different compliance models simultaneously:** TBILL (a security) is KYC-gated on transfer; USDO (a stablecoin) is freely transferable and only KYC-gated at the mint/redeem boundary. That is the correct regulatory distinction, and it is one of the very few places in this survey where a protocol clearly encodes it. `USDOPoRAssetsTracking` + `USDOMultiEVMPoRAddressList` + `USDONonEvmPoRAddressList` implement Chainlink Proof-of-Reserve address enumeration.

**Does NOT solve.** The US/non-US distinction is stored but not enforced in the V5 vault path; no expiry or re-verification; `setKycManager` (`onlyOwner`) lets the owner replace the entire gate; NAV is operator-published with an admin bypass; no sanctions oracle in the vault repo (unlike Midas/Backed); no travel rule; **no forced-transfer/recovery primitive — a lost key is a permanently locked position.**

---

### 3.12 The rest of the sweep

#### Backed Finance — OSS, `backed-fi/backed-token-contract` (MIT, 15★, 2026-06-29)

`contracts/{BackedTokenImplementation,BackedFactory,BackedAutoFeeTokenImplementation,BackedAutoFeeTokenFactory,WrappedBackedTokenImplementation,WrappedBackedTokenFactory,ERC20PermitDelegateTransfer}.sol` · **`contracts/SanctionsList.sol`** · `contracts/oracle/{BackedOracle,BackedOracleFactory,BackedOracleForwarder}.sol`. Also `backed-ccip-contract`, `backed-token-tron-contract`, `backed-tezos-token-contracts`, and a public `audits` repo. This is the **xStocks / bCSPX / bNIU** issuer.

**Compliance model — sanctions-only, no allowlist:**
```solidity
require(!isPaused, "BackedToken: token transfer while paused");
require(!sanctionsList.isSanctioned(from), "BackedToken: sender is sanctioned");
require(!sanctionsList.isSanctioned(to),   "BackedToken: receiver is sanctioned");
```
plus on approvals. `setSanctionsList` has a sanity check: `require(!SanctionsList(newSanctionsList).isSanctioned(address(this)), "BackedToken: Wrong List interface")`.

**Legal restriction is handled off-chain by contract, not by code.** The source file carries an inline "Disclaimer and Terms of Use" stating tokens "may not be offered, sold or delivered within the United States… only to transferees that are Non-United States Persons", and the contract stores `string public terms` (default `https://www.backedassets.fi/legal-documentation`, owner-settable, emits `NewTerms`). **There is no US-person check in code.**

`burner` can only burn its own or the contract's balance: `require(account == _msgSender() || account == address(this), "BackedToken: Cannot burn account")` — **no forced seizure**, a deliberate and unusual choice versus Midas.

#### Mountain Protocol USDM — OSS, `mountainprotocol/tokens` (MIT, 12★, 2024-01-10)

`contracts/USDM.sol` + `contracts/wUSDM.sol`. Rebasing yield-bearing stablecoin. **Sender-side blocklist only, and they say why:**
```solidity
function _beforeTokenTransfer(address from, address /* to */, uint256 /* amount */) private view {
    // Each blocklist check is an SLOAD, which is gas intensive.
    // We only block sender not receiver, so we don't tax every user
    if (isBlocked(from)) revert USDMBlockedSender(from);
    if (paused()) revert USDMPausedTransfers();
}
```
An explicit **gas-cost-over-completeness** trade-off: **you can send USDM *to* a blocked address**, you just can't send *from* one. No KYC, no allowlist, no sanctions oracle, no seizure. USDM is a permissionless bearer instrument with an emergency freeze.

#### Plume Network — OSS, `plumenetwork/contracts` (MIT, 27★, 2026-03-04)

RWA framework under `arc/`: `arc/src/{ArcToken,ArcTokenFactory,ArcTokenPurchase}.sol` · **`arc/src/restrictions/{WhitelistRestrictions,YieldBlacklistRestrictions,IYieldRestrictions,ITransferRestrictions}.sol`**.

**A modular two-slot restriction router** — `ArcToken._update` consults a **per-token module AND a global module**, with the global one inside a `try` so a reverting global module degrades gracefully.

`WhitelistRestrictions` uses ERC-7201-style namespaced storage and is **default-open**:
```solidity
function isTransferAllowed(address from, address to, uint256 /*amount*/) external view override returns (bool) {
    WhitelistStorage storage ws = _getWhitelistStorage();
    if (ws.transfersAllowed) return true;
    return ws.isWhitelisted[from] && ws.isWhitelisted[to];
}
```
`initialize` sets `ws.transfersAllowed = true`, so **a freshly deployed ArcToken is unrestricted until an `ADMIN_ROLE` calls `setTransfersAllowed(false)`**. Separate `YieldBlacklistRestrictions` excludes addresses from yield distribution **without blocking transfers** — a distinction none of the other protocols make.

**Does NOT solve.** Same core weakness as Midas — a global on/off switch plus a semantics-free boolean whitelist; no identity type, expiry, sanctions, or jurisdiction; and the `try`-wrapped global module means a broken or malicious global restriction contract can silently stop restricting.

#### Tangible, Swarm

**Tangible** — `TangibleTNFT/tangible-foundation-contracts` (MIT, 11★, 2024-09-25), `tangible-marketplace`, `usdr-contracts`, `usdr-redemption-v2` (pushed 2026-07-31 — the USDR depeg wind-down is still being worked), `baskets-foundry`, `tnftv2-audit`. Real-estate NFTs + the USDR stablecoin. No dedicated KYC/transfer-restriction module — consistent with a permissionless retail posture.

**Swarm Markets** — `swarm-markets-token` (3★), `open-dotc` (OTC desk, 1★, 2026-01), forks of `balancer-core` and `configurable-rights-pool`, plus `audits` and `price-feeds`. **The regulated xToken layer that enforces their BaFin-licensed permissioning is NOT published.** Partly open (AMM + OTC), closed exactly where compliance lives.

#### No public source at all — recorded explicitly

| Protocol | GitHub source? | Where the code actually is |
|---|---|---|
| **Hashnote USYC** | **None.** No `hashnote` org; zero code-search hits for `USYCHelper`. | Etherscan-verified only. The only readable interface is third-party: `OpenEdenHQ/openeden.vault.audit → contracts/redemption/UsycRedemption.sol` declares `interface IUsycHelper { sellFor(uint256, address); sellPaused(); sellFee(); oracle(); }` plus `mock/{MockUSYC,MockUsycHelper}.sol`. USYC's compliance surface is inferable only from an integrator's mocks. |
| **Matrixdock / Matrixport STBT** | **None.** Zero hits for `ISTBT`, `STBT moderator` in any sanctuary mirror. | Etherscan-verified only. Its documented moderator/rebasing model **cannot be verified from any public repo.** |
| **Anemoy** | **None.** No org, no repos. | A Centrifuge pool. The only on-chain artefact in public code is a third-party shim: `clearpool-finance/clearpool-payfi-vaults → src/base/DecodersAndSanitizers/Protocols/AnemoyDecoderAndSanitizer.sol`. |
| **Franklin Templeton BENJI** | **None.** Only `FTdigitalassets/Benji-API-Documentation` (2★, API docs). | The fund's share ledger is off-chain-authoritative with the blockchain as a secondary record. No contract source published. |
| **Figure / Provenance** | Chain infra only: `provenance-io/provwasm` (30★, CosmWasm bindings), `metadata-asset-model`, `ProvLabs/vault` (Go, an ERC-4626/7540/7575 analogue). | **The RWA loan/asset contracts are not public** — Provenance's `metadata` module holds asset records; Figure's origination logic is proprietary. |
| **RealT** | **None.** No org, no contract repos. | Gnosis-chain deployments, Etherscan-verified. Whitelist-per-property model documented but unpublished. |
| **Securitize (DS Protocol)** | **None.** | Etherscan-verified. The only public trace of its interface is TrueFi's `DSRegistryServiceInterface` declaration (§3.6b). |
| **Clearpool core / Prime** | **None** (§3.7). | Etherscan-verified; audits at `mixbytes/audits_public/Clearpool/`. |

---

### 3.13 Cross-cutting observations on RWA protocols

| | Credential model | Expiry | Revocation speed | Sanctions oracle | Spender checked | Position token restricted | Portable |
|---|---|---|---|---|---|---|---|
| Tinlake | `address→uint256` | yes | **≥7 days (blocked)** | no | no | yes (recipient only) | no |
| Centrifuge V2 | 8B validUntil + 1 freeze bit | yes | instant | no | n/a (hook) | yes | no |
| Centrifuge V3 | same + action-aware policy | yes | instant | no | n/a (hook) | yes | no |
| Goldfinch | **ERC-1155 UID, 11 typed IDs** | no | instant (signer burn) | no | no | **NO — PoolTokens & FIDU free** | in principle, unused |
| Maple | **256-bit attribute bitmap** | no | instant | no | both parties | yes (blocks exit too) | no |
| Ondo | `group→address→bool` | no | instant | **yes (Chainalysis)** | **yes** | yes | no |
| Superstate | **EntityId → per-fund bool** | no | instant | no | no | yes | own funds only |
| TrueFi | `address→bool` (pluggable) | no | instant | no | no | frozen entirely | no |
| Clearpool (public pools) | **none** | — | — | no | no | **no restriction at all** | — |
| Untangled | UID (Goldfinch fork) | mint-time only | instant (admin burn) | no | no | weak (OR whitelist) | no |
| Credix | `credix_pass` + Civic token | **explicitly disabled** | instant (operator) | via Civic | n/a | **frozen SPL + permissioned market** | Civic is |
| Midas | `GREENLISTED_ROLE` + toggle | no | instant | **yes (Chainalysis)** | no | two tiers | no |
| OpenEden | **`KycType{NON,US,GENERAL}` + banned** | no | instant | no | no | yes (TBILL) / no (USDO) | no |
| Backed | **none** (sanctions only) | — | — | **yes (Chainalysis)** | no | sanctions only | — |
| Mountain | blocklist, **sender only** | — | instant | no | no | sender only | — |
| Plume | `isWhitelisted` + global toggle | no | instant | no | no | yes (when enabled) | no |

**The compliance primitive is almost always `mapping(address => bool)`.** Most protocols with readable source reduce KYC to a single boolean flipped by an operator. **Only three encode real identity semantics:** Goldfinch's UID (11 typed jurisdiction/accreditation IDs), Untangled's fork of it, and OpenEden's `KycType{NON_KYC, US_KYC, GENERAL_KYC}` — and OpenEden's V5 vault doesn't actually branch on the distinction it stores.

**Nobody enforces expiry on-chain.** Untangled checks `expiresAt` only in the mint signature. Credix explicitly sets `check_expiry: false` on Civic. Midas, TrueFi, Plume, Maple, Superstate, Goldfinch and OpenEden have no expiry field at all. Only Centrifuge (V2/V3) has a real `validUntil` that is checked at use time — and Tinlake's version **cannot be set to less than 7 days out**.

**Every gate has an off-switch.** `Midas.setGreenlistEnable(false)`; `Plume.setTransfersAllowed(true)`; `TrueFi.setLenderVerifier(AllowAllLenderVerifier)`; `OpenEden.setKycManager(newAddress)`; `Ondo.setKYCRegistry(...)` / `setBlocklist` / `setAllowlist` / `setSanctionsList`; `Superstate.initializeV3(newAllowList)`; `Centrifuge.updateShareHook(...)`; `Midas.setSanctionsList(address(0))`; Untangled `ZAPPER_ROLE`; Goldfinch `ZAPPER_ROLE`. **In every case a single role-holder can neutralise the entire compliance posture of a live product in one transaction, with no timelock in the code path.**

**Three secondary-market strategies, in increasing order of strength:**
1. *Freeze the share* — TrueFi ManagedPortfolio, `TransferDisabledController`. Compliance by making the asset dead.
2. *Check on transfer* — Centrifuge, Maple, Ondo, Superstate, Midas `mTokenPermissioned`, OpenEden TBILL, Plume, Backed (sanctions), Untangled (weakly, an OR not an AND).
3. *Freeze the token and re-verify inside a permissioned venue* — **Credix alone.** LP tokens are SPL-frozen at rest; the only path to move them is a market proxy that thaw-executes-refreezes and re-runs both gates on **every** instruction.

**Forced-seizure primitives** are shipped by Midas (`burnGoverned`), TrueFi (`PermissionedPortfolio.controllerTransfer`, EIP-1644, self-administering role), Ondo (`BURNER_ROLE` admin-burn), Superstate (`adminBurn`), and Centrifuge (`authTransferFrom`). Backed **deliberately does not**. OpenEden, Untangled, Plume, Maple and Mountain have none — a lost key is an unrecoverable position.

**Only three protocols screen sanctions on-chain**, all via Chainalysis, all with an owner-swappable address: **Ondo, Midas, Backed**. Nobody else does.

**Maintenance signal.** The actively-maintained OSS RWA contract work in 2026 is concentrated in **`midas-apps/contracts`** (2026-07-31), the four **`OpenEdenHQ/*.audit`** repos (through 2026-08-04), **`centrifuge/protocol`** (2026-07-08) and **`maple-labs/*`**. TrueFi is frozen and rebranding to Elara. Goldfinch's contracts are frozen at May 2023. Credix pivoted to CrediPay. Untangled's contracts are frozen at 2024 and were never published in the official org. Clearpool never published its core at all.

---

## 4. Tokenization frameworks and toolkits anyone can fork

Ranked by how much of a working system you get from a `git clone`.

| Framework | Repo | ★ | Last push | License | Forkable? |
|---|---|---|---|---|---|
| **CMTAT** (CMTA, Swiss) | `CMTA/CMTAT` | 82 | 2026-08-03 | **MPL-2.0** | ✅ fully, commercially |
| **Chainlink ACE** | `smartcontractkit/chainlink-ace` | 22 | 2026-07-23 | **BUSL-1.1** | ⚠️ source-available, not open |
| **T-REX / ERC-3643** | `TokenySolutions/T-REX` (archived) / `ERC-3643/ERC-3643` | 273 / 152 | 2025-10 / 2026-06 | GPL-3.0 (+ CC-BY-NC on modules) | ⚠️ framework yes, modules no |
| **TokenF** (Distributed Lab) | `dl-tokenf/contracts` | 76 | 2025-11-12 | **MIT** | ✅ fully |
| **OpenZeppelin community-contracts** | `OpenZeppelin/openzeppelin-community-contracts` | 89 | 2026-08-04 | **MIT** | ✅ fully |
| **Fireblocks tokenization** | `fireblocks/fireblocks-smart-contracts` | 8 | 2025-07-21 | **AGPL-3.0** | ⚠️ copyleft-viral |
| Securitize | — | — | — | — | ❌ **no public contracts** |
| Brickken | `Brickken/*` | 0 | 2026-07 | — | ❌ **no public contracts** (only n8n nodes + API CLI) |
| Zoniqx | `zoniqx/erc7518_reference` | 4 | 2025-12-02 | GPL-3.0 | ⚠️ thin reference only |

---

### 4.1 CMTAT — `CMTA/CMTAT` — the most complete open framework found

Reference Solidity implementation of the Capital Markets and Technology Association (Swiss) security-token standard. **MPL-2.0** — genuinely permissive for commercial use, unlike T-REX's modules or ACE. 161 `.sol` files. Pushed 2026-08-03, i.e. actively developed *today*.

It is not one contract but a **deployment matrix**. Under `contracts/deployment/` you pick a preset, each in Standalone and Upgradeable form:

```
CMTATStandardStandalone / CMTATStandardUpgradeable      — the full token
light/       — minimal
allowlist/   — built-in allowlist instead of an external rule engine
holderList/  — on-chain holder enumeration (for cap-table/registry duties)
snapshot/    — ERC-20 snapshots for dividends/votes
debt/        — debt instrument fields
debtEngine/  — external debt/credit-event engine
permit/      — ERC-2612
ERC1363/     — transfer-and-call
ERC7551/     — the CMTA "compliance" interface
```

Modules compose in numbered layers (`contracts/modules/`): `0_CMTATBaseCore` → `2_…AccessControl` → `3_…Allowlist` / `3_…RuleEngine` → `4_…Debt` / `4_…ERC1404` → `5_…ERC20CrossChain` → `6_…DebtEngine` / `…ERC2612` / `…ERC2771` → `7_…ERC7551Enforcement` → `8_…ERC1363` / `…ERC7551` / `…HolderList`.

**Standards implemented simultaneously** — this is the interesting part, and no other framework does it:

| Interface file | Standard |
|---|---|
| `interfaces/tokenization/draft-IERC1404.sol` | ERC-1404 reason codes |
| `interfaces/tokenization/draft-IERC1643.sol` + `IERC1643CMTAT.sol` | document management |
| `interfaces/tokenization/IERC3643Partial.sol` | ERC-3643 compatibility surface |
| `interfaces/tokenization/draft-IERC7551.sol` | CMTA compliance interface |
| `interfaces/tokenization/draft-IERC7943.sol` | uRWA |
| `interfaces/tokenization/draft-IERC8343.sol` | (newer draft) |
| `interfaces/technical/IERC7802.sol`, `IGetCCIPAdmin.sol` | crosschain mint/burn + **Chainlink CCIP admin hook** |
| `interfaces/technical/IERC5679.sol` | mint/burn extension |

**The enforcement architecture** is an external `RuleEngine` rather than an internal module list:

```solidity
interface IRuleEngine is IERC7551Compliance, IERC3643IComplianceContract, IERC165 {
    function transferred(address spender, address from, address to, uint256 value) external;
}
interface IRuleEngineERC1404 is IERC1404Extend, IRuleEngine { }
```

`contracts/modules/wrapper/core/ValidationModuleCore.sol`:

```solidity
function canTransfer(address from, address to, uint256 value) ... {
    return _canTransferByModule(address(0), from, to, value);
}
function canTransferFrom(address spender, address from, address to, uint256 value) ... {
    return _canTransferByModule(spender, from, to, value);
}
```

Note `canTransferFrom` takes the **spender** as a first-class party — CMTAT is one of the few frameworks that lets a rule reject based on who is executing the transfer, not just source and destination.

The engine itself is a separate repo, `CMTA/RuleEngine` (7★, pushed 2026-05-23), with `src/interfaces/IRule.sol`, `IRulesManagementModule.sol`, `IERC3643Compliance.sol`, and rule implementations (`RuleWhitelist`, `RuleAddressList`, `RuleConditionalTransferLight`, `RuleMintAllowance`). Rules live in `CMTA/Rules`; a standalone conditional-transfer rule in `CMTA/RuleConditionalTransfer`.

**The surrounding CMTA ecosystem is the widest ported standard in this survey:**

| Repo | ★ | Pushed | What |
|---|---|---|---|
| `CMTA/CMTAT` | 82 | 2026-08-03 | core Solidity |
| `CMTA/RuleEngine` | 7 | 2026-05-23 | rules engine (works with **ERC-3643 tokens too**) |
| `CMTA/Rules` | 1 | 2026-07-14 | rule library |
| `CMTA/DocumentEngine` | 1 | 2026-07-28 | ERC-1643 documents |
| `CMTA/DebtEngine` | 1 | 2026-02-11 | debt + credit events |
| `CMTA/SnapshotEngine` | 2 | 2026-06-09 | ERC-20 snapshots |
| `CMTA/IncomeVault` | 1 | 2024-08-14 | on-chain coupon payment |
| `CMTA/DVP` | 5 | 2023-02-15 | delivery-vs-payment |
| `CMTA/CMTAT-Factory` | 1 | 2026-07-06 | Transparent/UUPS/Beacon factories |
| `CMTA/CMTAT-ACE` | 1 | 2026-06-26 | **CMTAT for Chainlink ACE** |
| `CMTA/CMTAT-LayerZero` | 2 | 2026-03-16 | LayerZero bridging example |
| `CMTA/CMTAT-FIX` | 3 | 2026-05-24 | **FIX protocol descriptor support** |
| `CMTA/CMTAT-Confidential` | 5 | 2026-07-15 | **encrypted balances via Zama FHE** |
| `CMTA/private-CMTAT-aztec` (also `taurushq-io/private-CMTAT-aztec`, 18★) | 0 / 18 | 2025-11 / 2025-12 | **Noir / Aztec private security token** |
| `CMTA/CMTAT-Solana` | 7 | 2025-12-09 | Solana spec |
| `CMTA/CMTAT-Canton` | 1 | 2026-05-23 | Canton |
| `CMTA/CMTAT-Tezos-FA2` | 3 | 2023-02-23 | Tezos |
| `CMTA/AuthorizationEngine` | 1 | 2024-05-03 | supplementary checks |

**What CMTAT does NOT solve.** No identity layer whatsoever — it assumes you bring an allowlist or a rule engine; there is no ONCHAINID equivalent, no claims, no issuer registry. No NAV/pricing. The star count (82) badly understates the code quality but accurately reflects adoption outside Switzerland/Taurus. The module layering (`0_`…`8_`) is genuinely hard to navigate and the deployment matrix means there is no single "the contract". FIX and Canton ports are specs/examples, not production paths.

---

### 4.2 Chainlink ACE (Automated Compliance Engine) — `smartcontractkit/chainlink-ace`

**This is not marketing. There is real code**, 165 `.sol` files, pushed 2026-07-23. **License: Business Source License 1.1**, Licensed Work `chainlink-ace`, © 2025 SmartContract Chainlink Limited SEZC, **Change Date 2029-10-06, Change License MIT** — source-available, not open source.

**And the grant is narrower than it looks.** The BUSL parameters read `Additional Use Grant: Any uses listed and defined in this repository`; the referenced file `chainlink-ace-License-grants` contains only a header and **an empty list**:

```
Additional Use Grant(s):
1. You may make use of chainlink-ace, which is available subject to the license here (the "Licensed Work"),
   solely for purposes listed below:
```

As published, nothing is enumerated, so production use falls back to BUSL's default — **non-production only until 2029-10-06.** That is the most important single fact about ACE.

Three packages:

```
packages/policy-management/     — the policy engine (standalone)
packages/cross-chain-identity/  — portable credentials (requires policy-management)
packages/tokens/                — ComplianceTokenERC20, ComplianceTokenERC3643
packages/vendor/               — vendored ERC-3643 + ONCHAINID interfaces
```

**Policy management.** The core idea is that compliance is decoupled from the token by *decoding calldata*. A `PolicyProtected` contract routes a call through a `PolicyEngine`:

```solidity
struct Payload { bytes4 selector; address sender; bytes data; bytes context; }

function check(Payload calldata payload) external view;
function run(Payload calldata payload) external;
function addPolicy(address target, bytes4 selector, address policy, bytes32[] calldata policyParameterNames) external;
function setExtractor(bytes4 selector, address extractor) external;
function setDefaultPolicyAllow(bool defaultAllow) external;
function upgradePolicy(address policy, address newImplementation, bytes calldata data) external;
```

The consumer side is a modifier:

```solidity
abstract contract PolicyProtectedBase {
    IPolicyEngine internal s_policyEngine;
    modifier runPolicy() { _runPolicyBefore(); _; _runPolicyAfter(); }
    function attachPolicyEngine(address policyEngine) external virtual;
    function setContext(bytes calldata context) public override;
}
```

**Extractors** are the novel piece — one contract per function signature that decodes `msg.data` into named parameters so policies can be written generically:

```
extractors/ERC20TransferExtractor.sol            extractors/ERC20ApproveExtractor.sol
extractors/ERC3643ForcedTransferExtractor.sol    extractors/ERC3643FreezeUnfreezeExtractor.sol
extractors/ERC3643MintBurnExtractor.sol          extractors/ComplianceTokenForceTransferExtractor.sol
extractors/ComplianceTokenFreezeUnfreezeExtractor.sol
extractors/ComplianceTokenMintBurnExtractor.sol  extractors/CredentialRegistryExtractor.sol
```

Note the ERC-3643 extractors: ACE is explicitly designed to sit **on top of an existing T-REX deployment**, not to replace it.

**Shipped policies** (`packages/policy-management/src/policies/`):

```
CertifiedActionValidatorPolicy   IntervalPolicy        MaxPolicy
OnlyAuthorizedSenderPolicy       OnlyOwnerPolicy       OnlySubjectOwnerPolicy
PausePolicy                      RejectPolicy          RoleBasedAccessControlPolicy
SecureMintPolicy                 VolumePolicy          VolumeRatePolicy
```

`SecureMintPolicy` is the Proof-of-Reserve mint guard. `VolumePolicy`/`VolumeRatePolicy` are rolling-window transfer limits. `CertifiedActionValidatorPolicy` is the off-chain-signed-approval path.

**Cross-chain identity** (`packages/cross-chain-identity/src/`):

```solidity
struct Credential { uint40 expiresAt; bytes credentialData; }

function registerCredential(...);
function removeCredential(bytes32 ccid, bytes32 credentialTypeId, bytes calldata context) external;
function renewCredential(bytes32 ccid, bytes32 credentialTypeId, uint40 expiresAt, bytes calldata context) external;
function isCredentialExpired(bytes32 ccid, bytes32 credentialTypeId) external view returns (bool);
function getCredential(bytes32 ccid, bytes32 credentialTypeId) external view returns (Credential memory);
```

Two things nobody else in this survey ships together: **a `ccid` (cross-chain identity id) rather than an address**, and **`expiresAt` as a first-class field with `renewCredential`**. Supporting contracts: `IdentityRegistry`, `TrustedIssuerRegistry`, `CredentialRegistryIdentityValidator`, `GroupedCredentialRegistryIdentityValidator`, `AllowDenyListDataValidator`, `ConfigVersionController`, plus factories for each (`*Factory.sol`) so an issuer deploys its own registry instance.

**Related Chainlink repos:**

| Repo | ★ | Pushed | What |
|---|---|---|---|
| `smartcontractkit/chainlink-ace` | 22 | 2026-07-23 | the engine, BUSL-1.1 |
| `smartcontractkit/future-proof-regulated-token` | 1 | 2026-05-26 | Foundry starter: "integrate ACE once, then attach compliance policies without changing the token" |
| `smartcontractkit/Compliant-Private-Transfer-Demo` | 8 | 2026-02-23 | Apache-2.0, privacy + compliance demo |
| `smartcontractkit/rwa-tokenization` | 22 | 2025-12-15 | MIT, TypeScript — RWA tokenization example |
| `CMTA/CMTAT-ACE` | 1 | 2026-06-26 | CMTAT wired to ACE |

**What ACE does NOT solve.** BUSL-1.1 means you cannot ship a competing product on it. It is an *enforcement* engine — it does not issue credentials, it consumes them; the actual KYC still comes from an off-chain provider. Being calldata-decoding-based, every new function you want to govern needs a new extractor. `setDefaultPolicyAllow` means a misconfigured engine fails open. The whole thing is new (2025–2026) with no production track record visible in the repo, and no deployed-address table.

---

### 4.3 TokenF — `dl-tokenf/contracts` (Distributed Lab)

76★, **MIT**, Solidity, pushed 2025-11-12. "On-chain RWA Tokenization Framework". 50 `.sol` files. **The cleanest MIT-licensed T-REX alternative found.**

Diamond/facet-style single-contract architecture with two orthogonal compliance axes:

```
TokenF.sol / NFTF.sol / AbstractAssetF.sol
core/AgentAccessControl.sol
core/KYCCompliance.sol          ← "who is this?"
core/RegulatoryCompliance.sol   ← "is this transfer allowed?"
modules/AbstractKYCModule.sol
modules/AbstractRegulatoryModule.sol
modules/kyc/SimpleKYCModule.sol
modules/regulatory/ERC20TransferLimitsModule.sol
modules/regulatory/ERC721TransferLimitsModule.sol
```

Splitting **KYC** (a property of an address) from **regulatory rules** (a property of a transfer) is the design difference from ERC-3643, which lumps everything into `IModule`. Both are module loops:

```solidity
function isKYCed(IAssetF.Context memory ctx_) public view virtual returns (bool) {
    address[] memory regulatoryModules_ = getKYCModules();
    for (uint256 i = 0; i < regulatoryModules_.length; ++i) {
        if (!AbstractKYCModule(regulatoryModules_[i]).isKYCed(ctx_)) return false;
    }
    return true;
}

function canTransfer(IAssetF.Context memory ctx_) public view virtual returns (bool) {
    address[] memory regulatoryModules_ = getRegulatoryModules();
    for (uint256 i = 0; i < regulatoryModules_.length; ++i) {
        if (!AbstractRegulatoryModule(regulatoryModules_[i]).canTransfer(ctx_)) return false;
    }
    return true;
}
```

**The `Context` struct is what makes it more expressive than ERC-3643.** Every hook receives the *selector* alongside the parties:

```solidity
bytes4 public constant TRANSFER_SELECTOR        = this.transfer.selector;
bytes4 public constant FORCED_TRANSFER_SELECTOR = this.forcedTransfer.selector;
```

and each of `transfer`, `transferFrom`, `mint`, `burn`, `forcedTransfer`, and `recovery` calls `_canTransfer(from, to, amount, operator)` then `_transferred(...)`. A module can therefore apply a different rule to a mint than to a peer transfer than to a forced transfer — the same capability Centrifuge V3 achieves by inferring the action from `(from, to)` sentinels, but declared explicitly instead of inferred.

Mocks in the repo (`mock/core/ComplianceFalseHooksMock.sol`, `ComplianceRevertHooksMock.sol`) show they explicitly tested the fail-open/fail-closed behaviour of misbehaving modules.

**What TokenF does NOT solve.** Ships only two regulatory modules (ERC-20/ERC-721 transfer limits) and one KYC module (`SimpleKYCModule` + an `SBTMock`) — no country rules, no supply cap, no exchange limits, no conditional transfer. No identity/claims system, no factory/gateway for issuers, no DvP, no vault. 76 stars but no visible production deployments. It is a well-built skeleton, not a product.

---

### 4.4 OpenZeppelin — the RWA-relevant modules

`OpenZeppelin/openzeppelin-contracts` (27,205★, MIT, pushed 2026-08-04) core RWA-relevant pieces: `token/ERC20/extensions/ERC4626.sol`, `ERC20Pausable.sol`, `ERC20Capped.sol`, `draft-ERC20Bridgeable.sol`, `ERC20Crosschain.sol`, `ERC20TransferAuthorization.sol`, `draft-ERC3009.sol` (transfer-with-authorization — the gasless meta-transfer used by USDC), `access/AccessControl.sol`, `access/manager/` (AccessManager — role scheduling + delay).

`OpenZeppelin/openzeppelin-community-contracts` (89★, MIT, pushed 2026-08-04) is where the actual RWA work lives, and it is the single most important recent development in this section. Full list in §1.4; recapping the RWA-specific set:

| Contract | Purpose |
|---|---|
| `ERC20Restricted` | three-state DEFAULT/BLOCKED/ALLOWED — allowlist **or** blocklist from one contract |
| `ERC20Allowlist` / `ERC20Blocklist` | the two concrete specialisations |
| `ERC20Freezable` / `ERC20Custodian` | partial-balance freeze, `availableBalance()` |
| `ERC20Collateral` | proof-of-reserve mint guard with staleness + supply cap (15 lines) |
| `ERC20uRWA` | the ERC-7943 composition |
| `ERC7540` + 6 policy mixins | async vaults |
| `ERC4626Fees` | entry/exit fees |

**What OZ does NOT solve.** No identity, no claims, no issuer registry, no factory, no rule engine, no cross-chain, no NAV. These are *primitives*, deliberately. They are also `community-contracts` — a separate, less-audited repo than `openzeppelin-contracts`, and the README says so.

---

### 4.5 Fireblocks — `fireblocks/fireblocks-smart-contracts`

8★, **AGPL-3.0**, Solidity, pushed 2025-07-21. Small but genuinely well-designed, and it is the only major custodian shipping open tokenization contracts.

```
contracts/ERC20F.sol  ERC721F.sol  ERC1155F.sol
contracts/library/AccessRegistry/{AllowList,DenyList,AccessListUpgradeable,AccessRegistrySubscriptionUpgradeable}.sol
contracts/library/AccessRegistry/interface/IAccessRegistry.sol
contracts/gasless-contracts/{ERC20FGasless,TrustedForwarder,GaslessFactory,AllowListGasless,DenyListGasless}.sol
contracts/gasless-upgrades/{ERC20FV2,AllowListV2,DenyListV2}.sol
contracts/bridge-adapter/FungibleLayerZeroAdapter.sol
contracts/library/Utils/{PauseUpgradeable,SalvageUpgradeable,RoleAccessUpgradeable,ContractUriUpgradeable,MarketplaceOperatorUpgradeable,BoundedRoleMembership}.sol
```

**The compliance abstraction is a single function**, and it is the most minimal in this survey:

```solidity
interface IAccessRegistry {
    function hasAccess(address account, address caller, bytes calldata data) external view returns (bool);
}
```

Three arguments — the *subject*, the *caller*, and the **raw calldata**. That last argument means one registry can apply different rules per function without an extractor layer. Enforcement in `ERC20F.sol`:

```solidity
if (address(accessRegistry) != address(0)) {
    if (!accessRegistry.hasAccess(account, _msgSender(), _msgData())) { ... }
}
```

Note the `!= address(0)` guard: **the registry is optional and a token with no registry set is unrestricted.** Swapping is `AccessRegistrySubscriptionUpgradeable.accessRegistryUpdate(address)`, which ERC-165-checks the new registry implements `IAccessRegistry` before accepting it — a small but real safety detail most frameworks skip.

Also notable: `ERC20F.recoverTokens(account, amount)` requires the account to *fail* the access check before recovery is allowed —

```solidity
function recoverTokens(address account, uint256 amount) external virtual onlyRole(RECOVERY_ROLE) {
    if (amount == 0) revert LibErrors.ZeroAmount();
    if (address(accessRegistry) == address(0)) revert LibErrors.AccessRegistryNotSet();
    if (accessRegistry.hasAccess(account, _msgSender(), _msgData())) revert LibErrors.RecoveryOnActiveAccount(account);
    emit TokensRecovered(_msgSender(), account, amount);
    _transfer(account, _msgSender(), amount);
}
```

i.e. you can only seize from an already-blocked address. That is a deliberate constraint on the seize power, and it is the only framework here that constrains it in code.

**What Fireblocks does NOT solve.** AGPL-3.0 is viral — using it commercially without open-sourcing your stack is a legal question, not a technical one. `hasAccess` returns a bare bool, so no reason codes. No identity, claims, issuer registry, or expiry. No vault, no NAV, no DvP. Only 8 stars — it exists to serve Fireblocks' own tokenization product, and the SDK repos (`fireblocks-sdk-js` 84★, `ts-sdk`, `hardhat-fireblocks`, `fireblocks-web3-provider` 47★) are the actual product surface.

---

### 4.6 Securitize and Brickken — the notable absences

**Securitize.** No public smart-contract repo exists. `securitize-io` is not a GitHub org with contracts; searches for "securitize" return Centrifuge's tinlake and unrelated academic work. Securitize's **DS Protocol** (`DSRegistryService`, `DSToken`, `DSComplianceService`) is deployed and Etherscan-verified but not published as source. The only public trace of its interface found in this survey is *third-party*: TrueFi's `TwoWhitelistsVerifier.sol` declares a `DSRegistryServiceInterface` in order to integrate with it. So the largest US-regulated tokenization platform is, in code terms, a black box you can only see through its integrators.

**Brickken.** The `Brickken` GitHub org exists and is active (`n8n-nodes-brickken-sign` 2025-11, `n8n-node-brickken-api` 2026-03, `brickken-api-cli` 2026-07) — but ships **only API/automation tooling, zero contracts**. `TheDischarged/protocol` ("Public repository for Brickken protocol") is empty and dead since 2022. Brickken's engineering output in the open is standards work, not code: they authored **ERC-8226 (Regulated Agent Mandate)** and co-authored **ERC-7943 (uRWA)**.

**Chainlink RWA examples.** `smartcontractkit/rwa-tokenization` (22★, MIT, TypeScript, 2025-12-15) is misleadingly named — it is a Chainlink **Functions** real-estate NFT demo with **no Proof-of-Reserve, no mint guard and no `AggregatorV3Interface` anywhere** (see §5C.4). `smartcontractkit/docs-cct-foundry` (2026-08-04) and `docs-cct-hardhat` (2026-06-23) are the Cross-Chain Token deployment kits; `docs-cct-foundry` alone ships ~149 Foundry scripts covering `configure/allowlist/`, `configure/authorized-callers/`, `configure/ccv/`, `configure/rate-limits/`, `configure/fee-config/` — i.e. CCIP token onboarding is now a scripted, documented path rather than a bespoke integration.

---

## 5. Travel Rule on-chain — is there real code?

**Short answer, established by direct source inspection: essentially no.** The FATF Travel Rule stack that exists in working code is off-chain PKI plus peer-to-peer or hub-and-spoke messaging. Two projects put *VASP institutional identity* on-chain and both are dead. **There is no on-chain representation of IVMS101 anywhere** (`gh search code "ivms101 language:solidity"` → **0 results globally**), and no contract anywhere conditions a token transfer on Travel Rule data having been exchanged.

### 5.1 Landscape table

| Project | Repo / host | ★ | Last push | Lang | Licence | On-chain? | Verdict |
|---|---|---|---|---|---|---|---|
| **TRISA** | `trisacrypto/trisa` | 49 | 2026-01-05 | Go | MIT | **No — verified** | real working code, protocol frozen |
| TRISA Envoy (node) | `trisacrypto/envoy` | 14 | 2026-07-15 | Go | MIT | No | real working code, actively developed |
| TRISA Directory (GDS) | `trisacrypto/directory` | 8 | 2026-04-13 | Go | MIT | No | real working code, live production |
| TRISA TestNet + rVASPs | `trisacrypto/testnet` | 3 | 2026-01-05 | Go | MIT | No | demo/example by design |
| TRISA courier / lei / pyenvoy / helm-charts | `trisacrypto/*` | 0–3 | 2023–2026 | Go/Jupyter | MIT | No | supporting |
| **OpenVASP contracts** | `OpenVASP/openvasp-contracts` | 5 | **2023-05-07** | Solidity | — | **Yes** | on-chain VASP registry — **dead** |
| **Notabene's OpenVASP contracts** | `notabene-id/openvasp-contracts` | 0 | **2020-10-29** | Solidity | MIT | **Yes** | second on-chain VASP registry — **archived, Ropsten** |
| OpenVASP spec / UI / OVIPs | `OpenVASP/*` | 1–5 | 2020–2024 | TeX/TS | — | — | UI self-labelled *"OUTDATED"* |
| **TRP spec** | **`gitlab.com/OpenVASP/travel-rule-protocol`** | 11 | 2025-04-23 | md | — | No | **canonical** (v3.2.1, Jul-2024) |
| TRP spec (fork) | `gitlab.com/notabene/travel-rule-protocol` | 0 | 2024-11-18 | md | — | No | `forked_from` the above |
| **Shyft Veriscope** | `ShyftNetwork/veriscope` | 9 | **2024-07-23** | JS | NOASSERTION | **Yes — but source withheld** | real working code, dormant |
| Veriscope v2 | `ShyftNetwork/veriscope-v2` | 1 | 2026-03-09 | JS | — | — | near-empty |
| **Notabene** | `notabene-id` (GitHub) + **`gitlab.com/notabene` (21 projects)** | 0–2 | 2026-08-04 | TS/Go | MIT/none | No (post-2020) | real working code, **on GitLab** |
| **Sumsub** | `SumSubstance` (20 repos) | 0–32 | 2026-08-05 | multi | **none, any repo** | one Verax portal | KYC SDKs; travel rule = 1 Postman file |
| **21 Analytics** | `gitlab.com/21analytics` | 0–6 | 2026-07-07 | Rust | **AGPL-3.0** | No | real code, **frozen 2023**, open-core |
| **Global Travel Rule** | `Global-Travel-Rule` (7 repos) | 0–3 | **2026-07-31** | Java/md | MIT | No | most-published vendor stack, newest |
| **Sygna Bridge** | `sygnaio` (8 repos) | 0–2 | 2026-05-05 | JS/Py/Java/Go | none | No | real, actively maintained SDKs |
| **TAP** | `TransactionAuthorizationProtocol` (8 repos) | 0–5 | 2026-07-23 | Rust/TS/Go | MIT/CC0 | **No — verified** | real code, single-vendor (see §5B) |
| IVMS101 TS (2020+2023) | `TransactionAuthorizationProtocol/ivms101` | 0 | 2025-11-23 | TS | **none** | No | real working code |
| IVMS101 Rust | `gitlab.com/21analytics/ivms101` | 2 | 2023-06-19 | Rust | AGPL-3.0 | No | real working code, frozen |
| IVMS101 Java POJOs | `epam/openvasp-java-core` | 2 | 2023-03-14 | Java | MIT | No | real, dormant |
| IVMS101 Go builders | `sygnaio/sygna-bridge-ivms-utils` | 1 | 2026-05-05 | Go | none | No | real working code |
| IVMS101 guide (Korea/CODE) | `codevasp-lab/IVMS101` | 2 | 2026-03-24 | — | — | No | docs + **divergent** schema |
| IVMS101 "protocols" | `Global-Travel-Rule/IVMS101-Protocols` | 1 | 2025-04-17 | JSON/proto | MIT | No | **verbatim copy of Shyft's** |
| IVMS101 Java validator | `s-bhole/ivms101-java-validator` | 0 | 2026-08-04 | Java | — | No | created 1 day before this research; 4 KB |

### 5.2 TRISA — the real implementation, and it never touches a chain

Two gRPC services (`trisa/proto/trisa/api/v1beta1/api.proto`):

```protobuf
service TRISANetwork {
    rpc Transfer(SecureEnvelope) returns (SecureEnvelope) {}
    rpc TransferStream(stream SecureEnvelope) returns (stream SecureEnvelope) {}
    rpc ConfirmAddress(Address) returns (AddressConfirmation) {}
    rpc KeyExchange(SigningKey) returns (SigningKey) {}
}
```

`SecureEnvelope` carries an envelope ID (a UUID reused across every message about one blockchain transaction), the encrypted `payload`, `encryption_key`/`encryption_algorithm`, `hmac`/`hmac_secret`/`hmac_algorithm`, a `sealed` flag, `public_key_signature`, timestamp, optional `Error`, and `transfer_state`. **Compliance errors travel inside the envelope, not as gRPC errors** — the proto says so explicitly: *"if the counterparty wishes to send a TRISA error, they should send an OK gRPC response with the error in this field."* gRPC status codes are reserved for transport failures.

`TransferState`: `UNSPECIFIED · STARTED · PENDING · REVIEW · REPAIR · ACCEPTED · COMPLETED · REJECTED`.

**Authentication is mTLS and nothing else** (`pkg/trisa/mtls/mtls.go`, 91 lines): `ClientAuth: tls.RequireAndVerifyClientCert`, TLS 1.2+, against a trust pool of GDS-issued CA chains. The certificate common name is the VASP's endpoint domain and is the network identity.

**Payload crypto is layered separately** (`pkg/trisa/envelope/envelope.go`): marshal `Payload` → AES-256-GCM encrypt → HMAC-SHA256 sign the ciphertext → RSA-OAEP-SHA512 seal the AES key and HMAC secret to the counterparty's public key → stamp `public_key_signature`. State machine `Clear → Unsealed → Sealed`. Signing keys come from the GDS record or peer-to-peer via `KeyExchange` (RSA only).

**Two hard gaps in TRISA's PKI, both verified:**

1. **No CRL, no OCSP.** `grep -riE 'crl|ocsp|revocation'` across `trisa/pkg` and `envoy/pkg` returns one hit, a `KeyUsageCRLSign` flag in a test mock.
2. **The GDS never calls its own revocation code.** `pkg/sectigo/sectigo.go:805` implements `RevokeCertificate(profileID, reasonCode, serialNumber)` with RFC 5280 reason codes, but the only caller outside `pkg/sectigo` is `cmd/sectigo/main.go:569` — a manual operator CLI. The admin API has `DELETE /vasps/:vaspID` and no revoke endpoint.

Combined with Envoy's directory sync defaulting to a **6-hour** interval (`envoy/pkg/config/config.go`, `DirectorySyncConfig{Enabled: true, Interval: 6h}`), **a revoked VASP stays cryptographically able to connect to peers until every peer independently re-syncs its trust pool.**

**Issuance** runs through `pkg/gds/certman/certs.go` (1,025 lines): register with an `ivms101.LegalPerson` + contacts + endpoint + a **TRIXO questionnaire** (regulator, licence, AML/CFT posture, thresholds) → email verification → human review → `submitCertificateRequest()` to **Sectigo**, the actual CA (`pkg/sectigo/`) → delivery by emailed PKCS-12 or webhook to `trisacrypto/courier`. States: `SUBMITTED → EMAIL_VERIFIED → PENDING_REVIEW → REVIEWED → ISSUING_CERTIFICATE → VERIFIED`.

**The directory is live production infrastructure.** `https://bff.trisa.directory/v1/status` → `{"status":"ok","version":"1.11 (df0b9f1)","testnet":"healthy","mainnet":"healthy"}`. Member and certificate endpoints return `401` — not publicly enumerable.

**How an exchange completes** (`trisa/docs/content/api/workflows.md`):

```
RPC 1:  Originator → Beneficiary   Transfer(STARTED)
        Beneficiary → Originator   Transfer(PENDING)      [beneficiary runs KYC + sanctions]
RPC 2:  Beneficiary → Originator   Transfer(ACCEPTED)
        Originator → Beneficiary   Transfer(ACCEPTED)     ← echo
                                                          [originator broadcasts on-chain tx]
RPC 3:  Originator → Beneficiary   Transfer(COMPLETED)    ← now carries the txid
        Beneficiary → Originator   Transfer(COMPLETED)    ← echo
```

The stated goal is *"to ensure that both counterparties have the exact same Travel Rule payload, stored using a cryptographic method that only they can decrypt"* — hence the echo, where a response is often the identical payload re-sealed to the requester's key. Rejection is an envelope with no payload and `Error{retry: false}`. `REPAIR` lets a counterparty fill in missing beneficiary details and hand the payload back.

**Envoy** (`trisacrypto/envoy`) is the deployable node: gRPC TRISA server + HTTP TRP server + web UI + REST API + SQLite. It speaks **three protocols** (`pkg/enum/protocol.go`): `ProtocolTRISA`, `ProtocolTRP`, and **`ProtocolSunrise`** — emailing a compliance contact at a counterparty with no travel-rule node at all (default 14-day expiry). The docs are candid: *"Envoy does not… Solve the **Sunrise** problem (nothing does yet)."* It stores every envelope sealed on disk; deleting the sealing private key is the documented PII-deletion mechanism.

> Note: **`trisacrypto/trisa-postman` does not exist** (404). The name refers to `envoy/pkg/postman/` — an internal Go package pairing an inbound and outbound envelope into one "packet".

**Proof that no part touches a blockchain**, across all three repos: zero `*.sol` / `hardhat.config*` / `foundry.toml`; zero `ethereum|go-ethereum|btcd|web3|solana|smart.?contract` in any `go.mod`; zero `github.com/(ethereum|btcsuite|gagliardetto|blockcypher)` in any `go.sum`; no `ethers|web3|viem|wagmi|@solana|hardhat|@openzeppelin` in any of the three `package.json` files. The chain appears only as **data** — `generic.Transaction{txid, network, asset_type, …}` for correlation, and `Address.confirmation = ONCHAIN` as a *suggested* proof-of-control workflow that no code in the repo performs or verifies. `pkg/slip0044/` supplies coin-type identifiers.

**Adoption signal is thin.** `gh search code "trisacrypto/trisa"` at limit 100 returns hits in **four repos — all four are TRISA's own.** The single third-party appearance (`pilipandr770/AML-18`) *vendored* Envoy's source rather than importing it. (Real VASP integrations would be private, so this bounds public evidence, not actual usage.) Commits in the trailing year: `trisa` **1**, `directory` **7**, `envoy` **15** — the protocol is frozen, the node is where work happens. Maintainer: **Rotational Labs**.

### 5.3 TRP — and where its spec actually lives

**Correction worth stating: the canonical TRP spec is OpenVASP's, on GitLab — Notabene's is a fork.** Verified via the GitLab API:

| Project | Created | ★ | Forks | Last activity | `forked_from` |
|---|---|---|---|---|---|
| `gitlab.com/OpenVASP/travel-rule-protocol` | **2020-05-06** | **11** | **10** | 2025-04-23 | **null (origin)** |
| `gitlab.com/notabene/travel-rule-protocol` | 2021-05-03 | 0 | 0 | 2024-11-18 | `OpenVASP/travel-rule-protocol` |

`core/specification.md` runs 1.0.0 (Aug-2020) → **3.2.1 (Jul-2024)**; v3.0.0 introduced mTLS on both sides. Extensions: `did-based-vasp-identification`, `discoverability`, `extended-ivms101`, `message-signing`, `offchain-data`, `trisa`, `vc-beneficiary-info`.

TRISA implements TRP too (`trisa/pkg/openvasp/`, with `traddr/` for Travel Address base58 and `lnurl/` bech32), and names TRP's three structural weaknesses bluntly in its own docs:

1. *"mTLS is a core part of TRP, however, **TRP does not specify a Certificate Authority**."*
2. *"**There is no directory of TRP VASPs**, TRP discovery is facilitated by Travel Addresses."*
3. *"**TRP only supports transport-level cryptography, not payload-level cryptography.**"*

The `did-based-vasp-identification` extension links to a notabene.id blog post proposing W3C DIDs + Verifiable Credentials for VASP identity — the direct ancestor of TAP (§5B).

### 5.4 The two on-chain VASP registries, both dead

**`OpenVASP/openvasp-contracts`** — 5★, last contract commit 2023-05-07, README requires **Node v10**:

```
contracts/VASPContract.sol   contracts/VASPContractFactory.sol   contracts/VASPIndex.sol
contracts/VASPDirectory.sol  contracts/VASPRegistry.sol
contracts/access/{AdministratorRole,OwnerRole}.sol
```

`VASPContract` is a per-VASP identity holding transport/message/signing public keys and a `bytes4 vaspCode`, with a `*KeyChanged` event per field. `VASPIndex` is a bidirectional `bytes4 ↔ address` map with `createVASPContract`, `pause`, `terminate`, `getVASPAddressByCode`, `getVASPCodeByAddress`. `VASPDirectory` is the credential layer and is the closest anyone has come to on-chain Travel Rule identity:

```solidity
contract VASPDirectory is VASPRegistry, AdministratorRole, OwnerRole {
    mapping(bytes6 => bytes32) private _credentialsHashes;
    event CredentialsInserted(bytes6 indexed vaspId, bytes32 indexed credentialsRef, bytes32 indexed credentialsHash, ...);
    event CredentialsRevoked(bytes6 indexed vaspId, bytes32 indexed credentialsRef, bytes32 indexed credentialsHash);
    function insertCredentials(bytes6 vaspId, ...) { bytes32 credentialsHash = _calculateCredentialsHash(credentials); ... }
    function revokeCredentials(bytes6 vaspId) { ... }
}
```

Only a **hash** of the credentials goes on-chain. Note what it registers: **institutions, never individuals.** The IVMS101 originator/beneficiary personal data was always meant to travel off-chain over the OpenVASP messaging layer (originally Whisper).

**`notabene-id/openvasp-contracts`** — a second, independent Solidity implementation of the same idea. MIT, **archived 2020-10-29**, Truffle + OpenZeppelin SDK: `contracts/vasp/VASP.sol`, `contracts/registry/{VaspRegistry,IVaspRegistry}.sol`, `contracts/factory/VaspFactory.sol`, `contracts/builder/VaspBuilder.sol`, `contracts/VaspFacade.sol`, `contracts/utils/Channels.sol`. Facade deployed at Ropsten `0xb838ef6121b8093f425fdc336d59e1142c2e289`. **Ropsten no longer exists.**

### 5.5 Shyft Veriscope — on-chain, but the contract source is withheld

9★, 13 forks, created 2021-09-15, **last push 2024-07-23**, 1,530 files. Top level: `API-Docs/`, `chains/`, `IVMS-101/`, `infra/`, `scripts/`, `veriscope_ta_dashboard/` (Laravel), `veriscope_ta_node/`.

`veriscope_ta_node/` is a Node.js Trust Anchor worker with Bull queue jobs — `processors/{taSetAttestation, taSetAttestationStatusCheck, taTraceAndParseTransaction, taEmptyTransaction, taEmptyTransactionStatusCheck, taWebhookSend}.js`. `chains/{fed_mainnet, fed_testnet, veriscope_testnet}/` each carry `shyftchainspec.json` and `static-nodes.json` — **Veriscope runs on its own Parity/OpenEthereum federated chain**, not a public L1.

**It is on-chain — but you cannot audit it.** `chains/*/artifacts/` holds ~100 Hardhat/Truffle JSON artifacts: `TrustAnchorManager.json`, `TrustAnchorStorage.json`, `TrustAnchor_Generic.json`, `TrustAnchorExtraData_{Generic,Unique}.json`, `ITrustAnchor{Attestation,Manager,Storage}.json`, `DIDTrustAnchor.json`, `DMTrustAnchor.json`, `EthereumDIDRegistry.json`, `CuratedBinding.json`, `DMTrustChannelRules.json` — **ABIs and bytecode only. There is not one `.sol` file among the 1,530.** Independently confirmed: `gh search code "TrustAnchorManager language:solidity"` returns a single unrelated result.

`IVMS-101/` contains `json-schema.json` + four fixtures — a JSON Schema and examples, not a structure a contract can read.

### 5.6 IVMS101 — no canonical schema, and the field is fragmented

The data model (`trisa/proto/ivms101/identity.proto`): `IdentityPayload{Originator, Beneficiary, OriginatingVasp, BeneficiaryVasp, TransferPath, PayloadMetadata}`. The structural key is that **every role is the same `Person` type**:

```protobuf
message Person {
    oneof person { NaturalPerson natural_person = 1; LegalPerson legal_person = 2; }
}
```

`NaturalPersonName` carries three parallel arrays — `nameIdentifier`, `localNameIdentifier` (local script), `phoneticNameIdentifier` — each entry `{primaryIdentifier (required), secondaryIdentifier, nameIdentifierType ∈ ALIA|BIRT|MAID|LEGL|MISC}`, with at least one `LEGL`. `LegalPerson` name types are `LEGL|SHRT|TRAD`. `NationalIdentification` types for a legal person are `RAID|MISC|LEIX|TXID`, and anything but `LEIX` requires a `registrationAuthority` from the **GLEIF Registration Authorities List** (hence `trisa/pkg/gleif/`). TRISA implements 21 `Validate()` methods encoding the named constraints (`ValidAddress`, `DateInPast`, `LegalNamePresent`, `ValidLEI`, `OriginatorInformationLegalPerson`, …).

**There is no `intervasp` GitHub organisation, and no official machine-readable artifact of any kind.** The interVASP JWG publishes a **PDF only** — no JSON Schema, no proto, no OpenAPI. Five verified consequences:

**(a) The most-copied JSON Schema is Shyft's, not interVASP's.** `ShyftNetwork/veriscope/IVMS-101/json-schema.json` (10,452 bytes, 24 definitions) — and it includes `transferPath` and `payloadMetadata`, which are **not base IVMS101** but the TRISA/CipherTrace `IdentityPayload` extension. It has two real defects, both propagated downstream: length constraints implemented as regexes that also restrict the **character set** (`"streetName": {"pattern": "^[a-zA-Z0-9' ]{1,70}$"}` — rejects hyphens, periods, accents, and every non-Latin script, contradicting IVMS101's own `LocalMax*Text` and transliteration design); and `buildingName`/`buildingNumber` length bounds transposed relative to the standard.

**(b) `Global-Travel-Rule/IVMS101-Protocols` is that schema republished with attribution removed.** Normalise both with `json.dumps(sort_keys=True)` → **identical, 7,333 bytes, MD5 `1c94557537c774d5dcbcafbae07b1919` for both.** The README is Shyft's word-for-word, reflowed. GTR's `proto/ivms101.proto` is TRISA's proto reindented with the `Protocol Buffer Specification Copyright (c) 2020 CipherTrace, Inc.` line **deleted**.

**(c) Two live networks use incompatible JSON casing.** TRISA / Veriscope / GTR / TAP use `originator`, `beneficiary`, `originatingVASP`, `beneficiaryVASP`. **CODE Protocol (Korea)** — `codevasp-lab/IVMS101` — uses **`Originator`, `Beneficiary`, `OriginatingVASP`, `BeneficiaryVASP`**, PascalCase, and marks all four `required`. Two production travel-rule networks cannot exchange raw IVMS101 JSON without a translation layer.

**(d) TRISA ships a hand-written alias table because of this.** `trisa/pkg/ivms101/rekey.go` implements `Rekey(data, keyMap)` with 20 call sites. The maps are a catalogue of what has actually arrived on the wire:

```go
var serialOriginatorFields = map[string]string{
    "originatorPersons": "originatorPersons", "originatorPerson": "originatorPersons",
    "originator_persons": "originatorPersons", "originator_person": "originatorPersons",
    "originator": "originatorPersons", "originators": "originatorPersons",
    ...
}
```

Six accepted spellings for one field; eight for `geographicAddress` (including a bare `"address"` and `"dob"` for `dateAndPlaceOfBirth`).

**(e) There are two mutually incompatible versions of the standard.** IVMS101.2023 renames the collection fields and flattens the VASP wrappers — `originatorPersons` → `originatorPerson`, `originatingVASP` stops being a wrapper and becomes a bare `Person`, and a `payloadVersion` discriminator is added. **TRISA's proto is still 2020-shaped.** Only the TAP libraries implement 2023, via `TransactionAuthorizationProtocol/ivms101/src/converter.ts` (bidirectional, lossless). Implementations also disagree on cardinality within 2020: `NaturalPerson.name` is a single value in TRISA's proto but `OneToN<NaturalPersonName>` in 21 Analytics' Rust crate; `Address.townName` is optional in one and required in the other.

**Six genuinely independent implementations exist. That is all.**

| # | Implementation | Lang | Host | Distribution | Licence |
|---|---|---|---|---|---|
| 1 | `trisacrypto/trisa` → `pkg/ivms101/` + proto | Go | GitHub | — | MIT |
| 2 | `gitlab.com/21analytics/ivms101` | Rust | **GitLab** | crates.io `ivms101 0.1.0`, 1,577 downloads, **frozen 2023-06-19** | **AGPL-3.0** |
| 3 | `TransactionAuthorizationProtocol/ivms101` | TS | GitHub | npm `ivms101@2.0.0` | **none declared** |
| 4 | `tap-ivms101` (in `tap-rs`) | Rust | GitHub | crates.io `0.7.0`, 1,337 downloads | MIT |
| 5 | `epam/openvasp-java-core` | Java | GitHub | — (29 POJOs, no validation) | MIT |
| 6 | `sygnaio/sygna-bridge-ivms-utils` | Go | GitHub | npm twin `@sygna/bridge-ivms-util@0.0.9` | none |

#1 is the most complete (proto source of truth, 21 validators, GLEIF + ISO-3166 checks, JSON rekeying). #2 has the most rigorous typing — cardinality and length encoded in the type system (`OneToN<Person>`, `ZeroToN<StringMax100>`, `#[serde(deny_unknown_fields)]`) — but it is **AGPL-3.0-only and never mirrored to GitHub**, so it is commercially unusable for most VASPs. #3 is the only one implementing both standard versions and owns the bare npm name `ivms101`, with Zod validators, fast-check property generators, and both PDFs in `specs/` — and **has no LICENSE file**.

**Package-registry reality check:** npm has exactly two IVMS101 packages; crates.io has exactly two; **PyPI `ivms101` → 404. There is no Python IVMS101 library at all.**

### 5.7 The vendors — open vs closed

| Vendor | Public code | Closed |
|---|---|---|
| **Notabene** | 9 GitHub repos (7 archived, 2020–22) + **21 GitLab projects**, actively pushed: `javascript-sdk` (npm `@notabene/javascript-sdk@2.20.0`, 2026-08-03), `ndar`, `schemas`, `pii-sdk`, `trusthub-client`, `notabene-nodejs`, `tap-parser`, **`trisa-nodejs-sdk`**, **`veriscope-nodejs-sdk`**, **`code-travel-rule-nodejs-sdk`**, `cli`, `react-native-sdk`, `trp-testing`. `notabene-id/go-didcomm` (MIT, 2026-07-28) is a real self-contained DIDComm v2 JWE codec (signed / anoncrypt / ECDH-1PU authcrypt) where private keys never enter the library — the caller implements a `KeyStore`, so HSM/KMS backing is native. | Compliance engine, risk scoring, counterparty directory. |
| **Sumsub** | 20 repos, **none with an SPDX licence**. All are client SDKs, samples, or Postman collections. **Travel rule is one file** — `SumSubstance/TMandTRPostmanCollection`. No IVMS101 model, no counterparty protocol, no VASP directory anywhere in public code. | The entire travel-rule product. |
| **21 Analytics** | Two GitHub repos, both stating verbatim *"read-only mirror of gitlab.com/21analytics/…"*. `21-travel-deployment` (6★, 2026-07-07) is the product's reference deployment and contains only `values.yaml`, podman quadlets and secret-extraction scripts — **images are pulled, not built.** | The engine. Classic open-core. |
| **Global Travel Rule** | 7 repos, MIT, **single public member and sole contributor across all seven (`gtr-developer`)**. `travel-rule-protocols` = six TRVIP specs (0001 protocol, 0002 PII crypto, 0003 name-matching algorithm, 0004 error codes, 0005 VASP obligations, 0006 VASP codes) defining a **hub model** where a TRSP sits between the two VASPs. Real Java: `encryption-tools`, `pii-matching-tools` (Levenshtein / token-sort / fuzzy, implementing TRVIP-0003), `compliance-tools` (2026-07-31, newest). `integration-tools` ships **checked-in prebuilt binaries** (`ed25519_*_{darwin,linux,win}*`) — opaque executables in a compliance repo. | The TRSP hub itself. |
| **Sygna Bridge** | 8 repos, all pushed 2026, no licences: `sygna-bridge-util` (JS), `-py`, `-j` (Java), `-go`, `sygna-bridge-ivms-utils`, plus API docs. **The only vendor publishing first-party SDKs in four languages on GitHub.** | The hub. |

**One Sumsub repo is genuinely on-chain and deployed, and it belongs in the identity section as much as here.** `SumSubstance/sumsub-linea-portal` — Solidity 0.8.21, Hardhat, one contract `contracts/SumsubPortalV3.sol`:

```solidity
contract SumsubPortalV3 is AbstractPortalV2, Ownable, EIP712
```

A **Verax Attestation Registry portal** (§2.4) writing Sumsub proof-of-humanity attestations on Linea. `_onAttest` decodes the subject as a 20-byte address, checks `schemaId` against a mutable `mapping(bytes32 => bool)`, then verifies an EIP-712 signature (`SIGNING_DOMAIN = "VerifySumsub"`) from a single `signerAddress`. `_onBulkAttest` reverts `NotImplemented`. **Live: portal `0x501e742CF30eCE300E3e8CB45a975c15057D5B46` on Linea mainnet, deployed 2025-07-02, signer `0x887F94C1283697c607b321860bd95263AC0E2467`.** It carries no IVMS101 and no travel-rule semantics — proof-of-humanity only, via a single centralised signer.

### 5.8 What the closed vendor APIs actually look like

`GENERALBYTESCOM/batm_public` (103★, 242 forks, Java, pushed 2026-08-04) — GeneralBytes' Bitcoin-ATM server — carries **production travel-rule integrations for Notabene, Sumsub and GTR side by side** under `server_extensions_extra/src/main/java/com/generalbytes/batm/server/extensions/travelrule/{notabene,sumsub,gtr}/`. It is the best public window into three closed APIs.

**Notabene** (JAX-RS, bearer token): `GET /tf/simple/vasps` · `POST /tx/validate/full` · `POST /tx/create` · `POST /tx/update` · `POST /tx/{approve,confirm,reject,accept,decline}` · `GET /tx/info` → `NotabeneTransferInfoWithIvms` · `GET /v1/addresses/address-ownerships/{address}` · `POST|DELETE /webhook`. 36 DTOs including `NotabeneIvms`, `NotabenePerson/NaturalPerson/PersonName/NameIdentifier`, `NotabeneGeographicAddress`, `NotabeneNationalIdentification`, `NotabeneProof`.

**Sumsub** (base `/resources`): `GET /vasps/-` · `POST /applicants/-/kyt/txns/-/data` · `PATCH /kyt/txns/{id}/data/info` · `GET /kyt/txns/{id}/one` · `POST /kyt/txns/{id}/ownership/{confirmed,unconfirmed}` · `POST /kyt/txns/{id}/travelRuleOwnership`. Auth is `HMAC_SHA512_HEX` with headers `Vasp-Did`, `X-Payload-Digest-Alg`, `X-Payload-Digest` — note **`Vasp-Did`: Sumsub identifies VASPs by DID.** Webhooks: `applicantKytTxnApproved | applicantKytTxnRejected | applicantKytOnHold`.

**GTR** (base `/api`, mTLS + login token): `POST /login` · `GET /vasp/list` · `GET /vasp/detail` · `POST /verify/v2/register` · `POST /verify/v2/verify_address` · `POST /verify/v2/verify_pii` · `POST /verify/v2/notify_tx_id` — mapping exactly onto TRVIP-0001.

**All three are hub-and-spoke REST APIs with a vendor-operated VASP directory. None is peer-to-peer.** That is the structural contrast with TRISA.

### 5.9 On-chain Travel Rule code search — the raw result

`gh search code "travel rule" --language solidity` returns, in full, hobby repos with zero stars:

```
joe-thker/blockchain-web3-terms      F/FATFTravelRule{Token,ERC20,ERC721,ERC1155}.sol
aethelred-foundation/noblepay        contracts/src/TravelRule.sol
kevanbtc/Global-Swift-Stablecoins    contracts/compliance/TravelRuleEngine.sol
bankcoin-capital/contracts           src/TravelRuleUpgradeable.sol
hyunkicho/nft_with_travelRule        contracts/ERC721TravelRuleExtension.sol
FTHTrading/GA-RWA-EDGE               contracts/src/core/AMLTravelRuleGate.sol
kevanbtc/UnyKorn-L1                  contracts/ComplianceRegistry.sol
```

None has stars, adoption, audits, or a deployment.

### 5.10 What is precisely missing

1. **An on-chain IVMS101 encoding.** The model is defined four ways off-chain (PDF, JSON Schema, protobuf, TS types). Nothing encodes it into calldata, storage, or a verifiable hash commitment. `gh search code "ivms101 language:solidity"` → **0 results globally.**
2. **A transfer gate conditioned on Travel Rule data.** No contract anywhere asks "was originator/beneficiary information exchanged for this transfer?" before allowing it.
3. **A live, maintained on-chain VASP registry.** Two were built (OpenVASP, Notabene) and both are dead; Shyft's runs on a private federated chain with unpublished contract source. TRISA's directory is a centralised off-chain CA with no CRL/OCSP and manual-only revocation.
4. **A canonical machine-readable IVMS101 artifact.** Six implementations, two incompatible standard versions, two incompatible JSON casings in production, and the most-copied schema is a third party's with two encoding bugs in it.
5. **Any linkage between the Travel Rule stack and the RWA stack.** Not one of the sixteen RWA protocols in §3 references IVMS101, TRISA, TRP, a VASP identifier, or counterparty data of any kind. The two worlds share no code.

---

## 5B. TAP — Transaction Authorization Protocol

Worth a section of its own: it is the most serious current attempt to redesign travel-rule messaging, it ships four language implementations, and **it is one company's standard published in the open.**

**Org:** `TransactionAuthorizationProtocol`, created 2023-11-22, 8 repos, **`/members` and `/public_members` both empty**.

| Repo | ★ | Forks | Last push | Lang | Licence |
|---|---|---|---|---|---|
| `tap-rs` | 5 | 0 | 2026-05-05 | Rust (11 crates) | MIT |
| `TAIPs` | 1 | 6 | 2026-05-04 | HTML/md | CC0-1.0 |
| `tap-go` | 0 | 1 | **2026-07-23** | Go | MIT |
| `tap-ts` | 0 | 0 | 2026-05-05 | TS | CC0-1.0 |
| `ivms101` | 0 | 1 | 2025-11-23 | TS | **none** |
| `iso20022-external-code-sets` | 0 | 0 | 2025-05-12 | TS | none |
| `website` | 0 | 1 | 2025-08-27 | TS | none |
| `registry` | 0 | 0 | 2023-11-22 | — | none |

**`registry` is one file** — a `README.md` containing the line `# TAIP Registry`, created and abandoned the same day the org was. If the name suggests a chain-anchored registry: it does not exist.

**The specs.** 20 TAIPs, CC0-1.0, published to `taips.tap.rsvp` with machine-readable JSON Schemas (`schemas/messages/*.json` ×20, `schemas/data-structures/*`, validated in CI). **Only TAIP-1, the meta process doc, is Final** — nine are Last Call, eight Review, two Draft. After 2.5 years no substantive TAIP has reached Final. Highlights: TAIP-3 Asset Transfer, TAIP-4 the authorization protocol, TAIP-5 Agents, TAIP-6 Parties, TAIP-7 Agent Policies, TAIP-8 Selective Disclosure, TAIP-10 IVMS101, TAIP-12 hashed participant-name sharing, TAIP-14 Payments, TAIP-17 Composable Escrow, TAIP-19 ISO 20022 mapping, TAIP-20 on-chain transfer correlation.

**The model.** Identity is **DIDs** natively (`type DID = \`did:${string}:${string}\``); every message is a **DIDComm v2** envelope typed `https://tap.rsvp/schema/1.0#Transfer` with JSON-LD bodies. 21 message types (`Transfer`, `Payment`, `RFQ`, `Quote`, `Authorize`, `Settle`, `Reject`, `Cancel`, `Revert`, `Lock`, `Capture`, `Connect`, `UpdatePolicies`, …). The core idea is the **Party/Agent split**:

- **Party** (TAIP-6) — a human or legal entity: schema.org `Person` or `Organization` (+ `leiCode`), roles `originator | beneficiary | customer | merchant | principal`.
- **Agent** (TAIP-5) — `interface Agent extends Partial<Organization>` with `"@id": DID`, **`for: DID | DID[]`** (which party it acts for — the load-bearing field), `role?` (`SettlementAddress | SourceAddress | CustodialService | EscrowAgent | …`), and `policies?` (TAIP-7: `RequireAuthorization`, `RequirePresentation`, `RequirePurpose`, `RequireRelationshipConfirmation`).

A transaction is a **graph of agents declaring who they act for**, each publishing machine-readable policies the counterparty must satisfy, renegotiable mid-flight via `UpdatePolicies`. Chain identifiers are CAIP throughout (CAIP-2/10/19/220, CAIP-74 CACAO for wallet-control proofs), and TradFi rails are first-class: `Asset = CAIP19 | DTI` and `SettlementAddress = CAIP10 | PayToURI` (RFC 8905 — `payto://iban/…`, `payto://ach/…`, `payto://upi/…`).

**IVMS101 enters two ways:** statically, by importing the `ivms101` npm package into `Person`/`Organization` types (plus `Person.nameHash` for TAIP-12 privacy-preserving matching); and at runtime as **W3C Verifiable Presentations in DIDComm attachments**, requested by a `RequirePresentation` policy with `"@context": ["https://intervasp.org/ivms101"]` and delivered in a WACI Present-Proof message.

**On-chain component: none. Verified four ways.** Zero `.sol` files across all 8 repos (1,125 paths walked); `gh search code "org:TransactionAuthorizationProtocol solidity"` and `… pragma` → zero each; the `registry` repo is one line of markdown; and grepping all 20 TAIPs for `smart contract|solidity|ERC-|EIP-` yields three hits, all disclaimers. TAIP-1 argues smart-contract authorization *"do[es] not work universally across different kinds of blockchains"* — the stated motivation for going off-chain. `tap-rs/README.md`: *"securely authorizing blockchain transactions **before they are submitted on-chain**"* and *"Conduct Travel Rule compliance checks **off-chain**."*

The single point of chain contact is **TAIP-20 (Draft), and it is write-only metadata**: `tap_hash = SHA-256(UTF8(tap_transfer_id))` placed in a chain's existing memo field (Stellar memos, XRPL destination tags, Cosmos `TxBody.memo`), implemented at `tap-rs/tap-msg/src/utils/memo_hash.rs`. No contract is deployed, called, or read.

**Worth stating explicitly: TAIP-17 "Composable Escrow" is not on-chain.** The escrow is a message flow — a `Lock` message asks an agent bearing `role: "EscrowAgent"` to hold assets, and `Capture`/`Cancel`/`Settle` drive a state machine (`tap-node/src/state_machine/fsm.rs`). The spec says the escrow agent may be *"a dedicated escrow service, the originator's wallet provider, or any other trusted agent."* **There is no escrow contract. Custody is a trust assumption, not a code guarantee.**

**`tap-rs` is real, complete work** — 498 files, 11 crates all on crates.io: `tap-msg` (one file per message + a `tap-msg-derive` proc macro), `tap-agent` (key management, `secret_helper.rs` pulling from Vault/AWS-KMS/1Password), `tap-node` (SQLite store, 8 migrations, event bus, `travel_rule_processor.rs`), `tap-http` (DIDComm over HTTP, `did:web` hosting, and a pluggable `external_decision/` protocol that shells out to an operator-supplied executable for authorize/reject), `tap-caip`, `tap-ivms101`, `tap-cli`, `tap-wasm`, `tap-mcp` (an MCP server so an LLM can drive a TAP node).

**But it is one vendor and one person.** All 20 TAIPs are authored from `@notabene.id` addresses. Commit counts: `pelle` (Pelle Braendgaard, Notabene co-founder/CTO, GitHub `company: Notabene`) holds ~715 of ~764 total org commits and is the **sole contributor to `tap-rs`**. Co-authors `crosby` (`richard@notabene.id`), Andrés Junge and Tarek Mohammad are all Notabene. The TAIPs README footer: *"Transaction Authorization Protocol by **Notabene, Inc.** is licensed under CC BY-SA 4.0"* — which also contradicts the repo's own CC0-1.0 LICENSE. Cross-confirmed from the vendor side: `notabene-id/skills` ships a `tap-protocol-expert` skill, and Notabene's GitLab hosts `notabene/open-source/tap-parser`. **The last TAIPs commit of all time is "Add HubSpot tracking script to default layout" (2026-05-04).**

**Adoption is CI-scale.** crates.io totals at v0.7.0: `tap-caip` 4,248 · `tap-msg` 3,373 · `tap-agent` 2,949 · `tap-node` 2,541 · `tap-http` 1,946 · `tap-ivms101` 1,337 · **`tap-cli` 39 lifetime downloads.** 1★ on the spec repo, 5★ on the flagship, 6 forks across the whole org, zero public org members, no second implementer.

**Does not solve:** no counterparty *discovery* (you must already know the other agent's DID), no VASP directory, no sanctions or risk screening (delegated to an external executable), no on-chain settlement or escrow, single-node SQLite, and DID resolution + DIDComm endpoint availability is the liveness bottleneck.

**Genealogy:** the TRP `did-based-vasp-identification` extension links to a notabene.id post proposing DIDs + VCs for VASP identity. TAP is that idea built out in full, moved out of OpenVASP's spec repo into Notabene's own org.

---

## 5C. Oracles, Proof of Reserve, NAV and cross-chain for RWA

### 5C.1 Chainlink CCIP and permissioned tokens

`smartcontractkit/chainlink-ccip` (50★, pushed 2026-08-04) holds the current EVM contracts at `chains/evm/contracts/pools/`:

```
TokenPool.sol                  BurnMintTokenPool.sol          BurnMintTokenPoolAbstract.sol
BurnFromMintTokenPool.sol      BurnWithFromMintTokenPool.sol  BurnToAddressMintTokenPool.sol
LockReleaseTokenPool.sol       SiloedLockReleaseTokenPool.sol ERC20LockBox.sol
CrossChainPoolToken.sol        AdvancedPoolHooks.sol          USDC/  Lombard/  extractors/
```

`TokenPool.sol` is the base — `lockOrBurn` / `releaseOrMint` with `_validateLockOrBurn` and `_preflightCheck`, `getRmnProxy()` (the Risk Management Network kill switch, `CursedByRMN()`), per-chain rate limits, and cross-chain decimal reconciliation (`InvalidRemoteChainDecimals`, `OverflowDetected(remoteDecimals, localDecimals, remoteAmount)`).

**`AdvancedPoolHooks.sol` is the piece built for compliant tokens:**

```solidity
/// @notice Advanced pool hooks for additional security features like allowlists, CCV management, and policy engine runs.
contract AdvancedPoolHooks is IAdvancedPoolHooks, ITypeAndVersion, AuthorizedCallers {
  error AllowListNotEnabled();
  error SenderNotAllowed(address sender);
  error PolicyEngineDetachReverted(address oldPolicyEngine, bytes err);
  /// @dev A set of addresses allowed to trigger lockOrBurn as original senders.
  /// This can be used to ensure only token-issuer specified addresses can move tokens.
  /// @dev Threshold token transfer amount at which additional CCVs are required.
  /// @dev The policy engine to use. Value of 0 disables policy engine checks.
  function preflightCheck(...)   // allowlist + policy engine, outbound
  function postflightCheck(...)  // policy engine, inbound
  function checkAllowList(...)
}
```

Three things matter. The pool can restrict **who may originate** a cross-chain transfer (`SenderNotAllowed`). There is a **direct integration point for a policy engine** — Chainlink ACE (§4.2) wired into the bridge, evaluated on both legs. And a **value threshold above which extra cross-chain verifiers (CCVs) are required** — a size-based escalation primitive, conceptually the closest thing in any bridge to a Travel Rule threshold, though it is a security control, not a data-exchange one.

The residual constraint for a permissioned token: `BurnMintTokenPool` needs mint/burn authority on the token, `LockReleaseTokenPool` needs the pool address itself to be transfer-eligible. For an ERC-3643 or CMTAT token the pool must be whitelisted/endorsed like any other holder, and the destination chain's registry must independently recognise the recipient. **CCIP moves the token; it does not move the credential.**

Tooling: `smartcontractkit/docs-cct-foundry` (2026-08-04) and `docs-cct-hardhat` — ~149 Foundry scripts across `configure/{allowlist,authorized-callers,ccv,rate-limits,fee-config,finality-config}/`. `ccip-starter-kit-foundry` (104★, MIT) and `chainlink-local` (107★) are the on-ramps. The old `smartcontractkit/ccip` repo (148★) has been dormant since 2025-03-14.

### 5C.2 Chainlink ACE — and a licence correction

**Correction to §4.2, and it is material.** `smartcontractkit/chainlink-ace` is BUSL-1.1, Licensed Work `chainlink-ace`, © 2025 SmartContract Chainlink Limited SEZC, **Change Date 2029-10-06, Change License MIT**. The BUSL parameters say `Additional Use Grant: Any uses listed and defined in this repository`, and the referenced file `chainlink-ace-License-grants` contains only:

```
Additional Use Grant(s):
1. You may make use of chainlink-ace, which is available subject to the license here (the "Licensed Work"),
   solely for purposes listed below:
```

**The list is empty.** As published, the grant enumerates nothing, so production use falls back to BUSL's default — non-production only until 2029-10-06.

**`SecureMintPolicy.sol` is the production-shaped PoR guard** and the most advanced version of the pattern anywhere:

```solidity
function run(address, address subject, bytes4, bytes[] calldata parameters, bytes calldata)
    public view override returns (IPolicyEngine.PolicyResult)
{
    if (parameters.length != 1) revert InvalidParameters("expected 1 parameter");
    uint256 amount = abi.decode(parameters[0], (uint256));
    SecureMintPolicyStorage storage $ = _getSecureMintPolicyStorage();
    (, int256 reserve,, uint256 updatedAt,) = $.reservesFeed.latestRoundData();
    if (reserve < 0) revert IPolicyEngine.PolicyRejected("reserve value is negative");
    if ($.maxStalenessSeconds > 0 && block.timestamp - updatedAt > $.maxStalenessSeconds) {
        revert IPolicyEngine.PolicyRejected("reserve data is stale");
    }
    uint8 feedDecimals = $.reservesFeed.decimals();
    uint256 scaledReserve = uint256(reserve);
    if (tokenDecimals > feedDecimals)      scaledReserve *= 10 ** (tokenDecimals - feedDecimals);
    else if (tokenDecimals < feedDecimals) scaledReserve /= 10 ** (feedDecimals - tokenDecimals);
    if (amount + IERC20Metadata(subject).totalSupply() > totalMintableSupply(scaledReserve)) {
        revert IPolicyEngine.PolicyRejected("mint would exceed available reserves");
    }
    return IPolicyEngine.PolicyResult.Continue;
}
```

with a configurable collateralisation margin — the one genuinely new idea in PoR since 2022:

```solidity
enum ReserveMarginMode { None, PositivePercentage, PositiveAbsolute, NegativePercentage, NegativeAbsolute }
function totalMintableSupply(uint256 reserves) internal view returns (uint256) {
    if (mode == None)               return reserves;
    if (mode == PositivePercentage) return (reserves * (BASIS_POINTS - margin)) / BASIS_POINTS;   // over-collateralised
    if (mode == PositiveAbsolute)   return reserves < margin ? 0 : reserves - margin;
    if (mode == NegativePercentage) return (reserves * (BASIS_POINTS + margin)) / BASIS_POINTS;   // fractional reserve
    if (mode == NegativeAbsolute)   return reserves + margin;
}
```

Its own NatSpec carries the warning: *"The reserve feed MUST report values in the same decimals as the protected token… Mismatched decimals will cause incorrect reserve calculations, potentially allowing over-minting."*

**`defaultPolicyAllow` is a genuine footgun, and it has already produced a High-severity finding in the wild.** Shipped policies never return `Allowed` — only `Continue` or a revert. So with `defaultAllow = false` and no terminal allow policy, every call reverts; with `defaultAllow = true`, **any selector you forget to wire is completely ungated.** See §5C.3.

### 5C.3 CMTAT × ACE — `CMTA/CMTAT-ACE`

1★, 0 forks, created 2025-12-10, pushed 2026-06-26, MPL-2.0 at the repo level. **Not a fork** — it consumes `CMTA/CMTAT` and `CMTA/RuleEngine` as git submodules and `@chainlink/ace@1.1.1` as an npm dependency. **The assembled artifact is not cleanly MPL-2.0**: `contracts/modules/chainlink-ace/custom/MintBurnExtractor.sol` is BUSL-1.1, and the ACE dependency carries the empty grant above.

Two variants. **Lite** keeps CMTAT's `AccessControlUpgradeable` and uses ACE only for transfers. **Standard** is policy-authoritative and does something unusual — it replaces `AccessControlUpgradeable` with `OwnableUpgradeable` and **empties every CMTAT `_authorize*` hook, leaving only the `runPolicy` modifier**:

```solidity
function _authorizeMint()           internal virtual override(ERC20MintModule)        runPolicy {}
function _authorizeBurn()           internal virtual override(ERC20BurnModule)        runPolicy {}
function _authorizeForcedTransfer() internal virtual override(ERC20EnforcementModule) runPolicy {}
function _authorizeCCIPSetAdmin()   internal virtual override(CCIPModule)             runPolicy {}
```

Role checks themselves become policy decisions. Standard also exposes an ERC-7943 (uRWA) surface via synthetic `canSend(address)` / `canReceive(address)` selectors.

**The bridge is the cleverest piece.** `TransferValidationPolicy.sol` wraps CMTAT `IRule` contracts as ACE policies and splits `run`/`postRun` for a stated reason: *"Without this, stateful rules are never advanced and can be bypassed by repeated transfers (NM-2)."* `run` must be `view` (the engine STATICCALLs it), so the state-mutating `IRule.transferred` goes in `postRun`. `MintBurnExtractor.sol` models issuance and redemption as transfers — mint = transfer from `address(0)`, burn = transfer to `address(0)` — so the same rules screen them, and emits four parameters so one extractor feeds both `SecureMintPolicy` and `TransferValidationPolicy`.

**Audit status (`doc/audits/AUDIT_OVERVIEW.md`): no human third-party audit.** Slither (0 High / 11 Med), Aderyn, Nethermind AuditAgent (AI), Claude (AI). The Claude findings:

| ID | Severity | Finding | Status |
|---|---|---|---|
| VULN-1 | **High** | Standard variant: unwired privileged overloads/multiplexers (`mint(…,bytes)`, `burnAndMint`, `batch*`) callable by **anyone** under `defaultAllow=true` → unlimited mint / theft | **"Accepted as design"**, mitigated by a deployment-time preflight script |
| VULN-2 | Medium | `MintBurnExtractor` omitted `burn(address,uint256)` (`0x9dc29fac`) → screening gap | Fixed |
| VULN-3 | Low | Preflight coverage list omitted overloads → false assurance | Fixed |

**VULN-1 is the realised consequence of `defaultAllow=true`: anything you forget to wire is wide open, and in the Standard variant that means unlimited mint.** The mitigation is a script (`scripts/preflight.js`), not a contract-level invariant. Out of audit scope: the CMTAT submodule, the ACE package, and RuleEngine.

### 5C.4 Proof of Reserve — the pattern is four years settled

**Public reference implementations are almost nonexistent.** `smartcontractkit/por-demo-contracts` is 4★, last pushed **2022-07-19**, deployed to **Rinkeby**, and every file header says *"Contract has not been audited and is meant to be for demonstration purposes."* It nonetheless contains the canonical guard:

```solidity
require(answer > 0, "invalid answer from PoR feed");
require(updatedAt >= block.timestamp - s_heartbeat, "answer outdated");
// …normalise decimals both directions…
require(currentSupply + _amount <= reserves, "total supply would exceed reserves after mint");
```

and the off-chain half:

```solidity
interface IPoRAddressList {
    function getPoRAddressListLength() external view returns (uint256);
    function getPoRAddressList(uint256 startIndex, uint256 endIndex) external view returns (string[] memory);
}
```

Addresses are returned **as strings**, deliberately, so the DON job can query non-EVM chains. `MAX_HEARTBEAT_DAYS = 7` is declared and **never enforced** — `setHeartbeat` accepts any value.

The tutorial variant in `smartcontractkit/smart-contract-examples/stablecoin-project/` has a subtle bug worth noting: the guard is `amount <= reserves - totalSupply()`, so **if reserves ever drop below supply, `availableToMint()` reverts on unsigned underflow instead of returning 0.** Its `SmartDataMock.sol` hard-returns a constant — the demo never touches a real feed.

The official docs consumer, `documentation/public/samples/DataFeeds/ReserveConsumerV3.sol`, is a bare `latestRoundData()` read with **no staleness check, no positivity check, and no mint guard**.

Cleanest expressions of the pattern, both already covered above: **`OpenZeppelin/ERC20Collateral`** (MIT, 15 lines, staleness + supply, one abstract `collateral()`) and **ACE `SecureMintPolicy`** (BUSL, margin modes, attachable to an existing token without modifying it). Production reserve-address enumeration in an RWA repo exists only at `OpenEdenHQ/openeden.usdoexpress.audit` — `USDOPoRAssetsTracking.sol`, `USDOMultiEVMPoRAddressList.sol`, `USDONonEvmPoRAddressList.sol`.

**Two Chainlink repos are misleadingly named.** `smartcontractkit/rwa-tokenization` (22★) has **no Proof-of-Reserve, no mint guard, and no `AggregatorV3Interface` anywhere** — it is a Chainlink **Functions** real-estate NFT demo whose JS source is a string literal hitting one hardcoded endpoint (`https://api.chateau.voyage/house/${id}`), storing prices as unparsed strings, on Avalanche Fuji, with no access control on `requestPrice` (anyone can drain the owner's Functions subscription). `smartcontractkit/Compliant-Private-Transfer-Demo` (8★, Apache-2.0) contains **one 20-line ERC-20 and no compliance contract of its own** — the Vault's source is not in the repo, the privacy engine is a **closed hosted API** at `convergence2026-token-api.cldev.cloud`, and the deployed `PolicyEngine` runs `defaultAllow = true`. No ZK proofs anywhere.

### 5C.5 RedStone — the pull model, and real NAV feeds

`redstone-finance/redstone-oracles-monorepo` — 23★ (repo was migrated, so stars understate it), pushed 2026-08-04, very active. Repo licence `NOASSERTION`; **the Solidity files carry `SPDX-License-Identifier: BUSL-1.1`**.

The consumer inherits `packages/evm-connector/contracts/core/RedstoneConsumerNumericBase.sol` and calls:

```solidity
uint256 price = getOracleNumericValueFromTxMsg(bytes32("ETH"));
```

which reads **`msg.data`, not storage** — *"This function expects that tx calldata contains redstone payload in the end."* Each data package is hashed and `ecrecover`ed; the recovered address must map through `getAuthorisedSignerIndex` (which **reverts** for unauthorised signers), a bitmap prevents double-counting one signer, `uniqueSignerCount >= getUniqueSignersThreshold()` is enforced, and values are aggregated by **median**. Timestamps must all be equal, non-zero, and inside a tolerance window — and are in **milliseconds**, unlike Chainlink's seconds.

| | Chainlink push (`latestRoundData`) | RedStone pull (calldata-appended) |
|---|---|---|
| Where data lives | on-chain storage, written by the network | **the transaction's own calldata**, appended by the caller |
| Who pays to publish | oracle network / sponsor, continuously | the **consumer**, only when they transact |
| Read cost | cheap `SLOAD` + external call | assembly calldata parse + N × `ecrecover` + median |
| Consumer code | `(, int256 a, , uint256 t, ) = feed.latestRoundData();` | `uint256 p = getOracleNumericValueFromTxMsg(bytes32("ETH"));` |
| Trust surface | the feed contract + its updater set | **the signer set the consumer itself declares** |
| Failure mode | **stale data silently returned** (you must check `updatedAt`) | **reverts** on insufficient signers / timestamp mismatch / staleness |
| Feed availability | only feeds someone deployed and funded | any feed the data service signs — thousands, zero deploy cost |
| Integration cost | drop-in | every caller, keeper, liquidator and integrator must be RedStone-aware |

RedStone ships both models — `packages/evm-adapters/contracts/price-feeds/PriceFeedBase.sol` implements the Chainlink interface on top of an adapter, with a comment explaining the trade-off: *"If you are flexible, it's much better (and cheaper in terms of gas) to query the PriceFeedAdapter contract directly."*

**The RWA/NAV work is real and in production — but it is configuration, not RWA Solidity.** NAV relayer manifests live at `packages/relayer-remote-config/main/relayer-manifests/{ethereumSpkccNav, ethereumEurspkccNav, polygonSpkccNav, polygonEurspkccNav}.json`:

```json
{ "chain": { "name": "mainnet", "id": 1 },
  "updateTriggers": { "deviationPercentage": 0.000001, "timeSinceLastUpdateInMilliseconds": 43200000 },
  "adapterContract": "0x9e37DBF40fE5Fe9320E45fe6B95b000aa05459A9",
  "dataServiceId": "redstone-primary-prod",
  "priceFeeds": { "SPKCC_NAV": "0x9e37DBF40fE5Fe9320E45fe6B95b000aa05459A9" } }
```

Note the parameters — effectively any change triggers an update, with a **12-hour heartbeat**. That is a NAV cadence, not a price cadence.

Feed deployments name real issuers, and the **`_FUNDAMENTAL` suffix is RedStone's convention for redemption/NAV value rather than secondary-market price** — precisely the distinction that matters for RWA collateral: `BENJI_ETHEREUM_FUNDAMENTAL` and `iBENJI_…` (**Franklin Templeton BENJI**), `deJTRSY_FUNDAMENTAL-USD` and `deJAAA_FUNDAMENTAL-USD` (**Centrifuge / Janus Henderson**), `USDY_FUNDAMENTAL-USD` (**Ondo**), `USST_FUNDAMENTAL`, `XAUm_FUNDAMENTAL-USD`, `savUSD_FUNDAMENTAL`, `SolvBTC_FUNDAMENTAL-USD`.

Two supporting details that confirm the RWA business is real: `packages/cache-service/src/utils/strip-rwa-metadata.ts` is a cron agent (logger `"rwa-feed-ids"`) that **strips RWA metadata out of the public cache** — implying licence-gated feeds; and `packages/node-remote-config/dev/other/rwa-market-config.json` is a ~100-ticker **market-hours map** (`"TSLA": "UsEquity"`, `"SPY"`, `"NVDA"`, `"COIN"`, `"BRKB"`), an RWA-only concern.

**But:** `grep -iE 'reserve|proof.?of'` restricted to `.sol` across the whole monorepo returns **zero**. **RedStone ships no Proof-of-Reserve Solidity at all.** A NAV feed is consumed exactly like any other feed.

### 5C.6 Chronicle — the only mainnet-live, audited, open-source NAV oracle found

41 public repos. Core: `chronicleprotocol/chronicle-std` (3★, **MIT**), `chronicleprotocol/scribe` (59★, `NOASSERTION`, Schnorr-aggregated signatures, `docs/Schnorr.md`), plus `aggor`, `greenhouse` (CREATE3), `self-kisser`, `scribe-chainlinklike` (MIT — *"For everyone that took shortcuts during their Chainlink integration"*).

The read interface is deliberately different from Chainlink's:

```solidity
interface IChronicle {
    function wat() external view returns (bytes32 wat);
    function read() external view returns (uint value);                    // REVERTS if no value set
    function readWithAge() external view returns (uint value, uint age);   // REVERTS if no value set
    function tryRead() external view returns (bool isValid, uint value);
    function tryReadWithAge() external view returns (bool isValid, uint value, uint age);
}
```

`read()` reverts rather than returning stale garbage; values are `uint`, not `int256`; `age` is an update timestamp, not a round id. Chainlink compatibility exists but takes a shortcut — `latestRoundData()` **hardcodes `roundId = 1` and `startedAt = 0`**, so anything doing round-based historical logic breaks.

**Every read is toll-gated.** `read()`/`tryRead()` carry a `toll` modifier reverting `NotTolled(address)`; grants are `kiss(address)`/`diss(address)`. **Initially no address is tolled, so a fresh oracle is unreadable by anyone.** `SelfKisser` — the contract that lets you whitelist yourself — is **testnet-only**. On mainnet, whitelisting is a manual Chronicle-side operation. **You cannot permissionlessly read a Chronicle mainnet feed.** That is the single biggest practical difference from Chainlink, and it breaks composability by design.

**`chronicleprotocol/uscribe` — the Verified Asset Oracle (VAO) / Proof of Asset.** 0★, created 2024-09-10, pushed 2026-06-10, `NOASSERTION` — and it ships **`audits/Cantina@v1.0.0.pdf`, a real third-party audit**, which nothing else in this section has.

The design difference from Scribe is the whole point: **the payload is arbitrary bytes, not a uint.**

```solidity
struct UPokeData  { bytes payload; string proofURI; }
struct SchnorrData { bytes32 signature; address commitment; bytes validatorIds; }
struct ECDSAData   { uint8 v; bytes32 r; bytes32 s; }
```

`bytes payload` is what lets a full NAV report — NAV/share, AUM, outstanding shares, holdings composition, custodian attestations — go on-chain instead of a single price. `string proofURI` points at the off-chain validity proof. Both Schnorr (aggregated, cheap) and ECDSA verification are supported, each with its own validator set and `bar` threshold.

The consumer inherits `UScribe` and implements `_poke`, and the NatSpec pushes the hard problems onto them:

```solidity
/// @dev The implementation MUST deserialize the payload and perform [application logic].
///      Consumers MUST implement application specific logic to prevent [replay] — validators
///      attested to the payload at some point in time... To protect against cross-chain
///      replayability issues the payload [must be chain-scoped].
function _poke(bytes calldata payload) internal virtual returns (bytes4);
```

with `err = _poke(payload); if (err != _NO_ERR) revert PokeError_ConsumerRejectedPayload(err);` — push-shaped, but with a **consumer veto**, the reverse of Chainlink.

Integration is `Customer Contract → ChainlinkAdapter → Router → uScribe Oracle`, named `ChronicleVAO_<Issuer>_<AssetTicker>_{Router,ChainlinkAdapter}_<N>`, so a Chainlink-shaped integration is a drop-in. **The Router and ChainlinkAdapter source is not published in any Chronicle repo** — only deployed addresses. The surface you are told to integrate against is unauditable from source.

**Live mainnet RWA/NAV oracles (Ethereum):**

| Oracle | Router | Chainlink Adapter |
|---|---|---|
| **Securitize BUIDL** (BlackRock) | `0x8c68E0CacB61a065b99E2104457aCC829d61cbB0` | `0x35cE8603C90A4286CF91C4c05EfaE4565Daf7eFb` |
| **Superstate USTB** | `0xDf8deCbDB89C95297ee6ef816Bd8A7B66973f254` | `0x5D2edCaD212E2f480CD8E97d839b7D539249b6E5` |
| Centrifuge JTRSY | `0xE980a33EFA3EDDaa689eCbdCE4B2278D4DB94471` | `0x22d9527ad4489D3C760A6380a3c4dD06114B09aE` |
| Centrifuge JAAA | `0x5D44916E0Db13EcD661b20Df4D645904E57589C8` | `0x5A4BEEB8854442D69267C9a0a3A17BE60fDded04` |
| Centrifuge ACRDX | `0x87603527aeBbBDf46D73E524830bE81f93778FFa` | `0x486A0A7676e966a77A32359134F11D95BBcF77dd` |
| Centrifuge deJAAA / deJTRSY / deSPXA | `0x25563a…` / `0x2EdD94…` / `0x58AA44…` | partial |
| Securitize STAC | `0x802CaCc19B9b3eb474C7DEf6f28c64AB67fb0753` | `0xc5fc229d60c70420A0c5a64d0A7f59aA7F6f081d` |
| Galaxy CLO | `0xBAAC5e7e609930922E52ff0F3DE94903CC98A5ab` | `0xA9D9fBB82900ec4F55Fe8d5213387456b7336974` |
| Keyring pACRDX | `0xa4A2E6472feb29b3b17f488Da6b5C5Fc1e34EC5A` | `0x162D75665AA16526e4E509428333e4669A15119c` |
| Fission NAV | `0xE7A65449bb4e68cBa274E92Df7607319DA669415` | — |

**Also deployed on Base (deJAAA, deSPXA, deSPXA 7/24) and on Monad (deJTRSY, deJAAA, deCRDX).**

Chronicle's own docs: *"Flexible outputs – Send any structured data onchain (not just prices), such as attestation proofs, NAVs, balances"* · *"Data is fetched from custodians, NAV administrators, or authorized agents, independently validated, and published onchain."* · glossary: `NAV = Assets - Liabilities`.

**Does not solve:** toll-gating makes integration permissioned and non-composable; uScribe pushes replay protection, cross-chain scoping and all payload semantics onto the consumer (getting them wrong means accepting a stale or wrong-chain NAV); the Router/Adapter source is unpublished; `uscribe` itself is 0★ with `NOASSERTION` licensing; and **there is no reserve-backed mint guard and no compliance layer anywhere in the Chronicle org.** VAO produces attested numbers — enforcement is entirely your contract's job.

### 5C.7 NAVLink, DTCC Smart NAV, SmartData

| Search | Result |
|---|---|
| `gh search repos "smart nav"` | **Zero relevant.** All "nav" = *navigation*. |
| `gh search repos navlink` / `gh search code "NAVLink"` | **Zero relevant.** Every hit is a React Router `<NavLink>` or a wiki token. **No Chainlink NAVLink code exists on GitHub.** |
| `gh api orgs/dtcc` | Org **exists**, **`public_repos: 0`**. **DTCC has published zero public code.** |
| `grep -i nav` over all 381 `smartcontractkit` repo names + descriptions | **0 matches.** |

**NAVLink: marketing with no code. DTCC Smart NAV: marketing with no code** — the May-2024 pilot with Chainlink and ten US financial institutions was announced and nothing from it was open-sourced.

**SmartData is a real product with published mainnet feed addresses, but its entire public code surface is two files in the docs site.** `gh search code "smartdata" --owner smartcontractkit` hits exactly one repo — `smartcontractkit/documentation` (`src/content/data-feeds/smartdata/{index,addresses}.mdx`, `src/content/data-streams/smartdata-streams/index.mdx`) — plus UI filter config. The docs are explicit on delivery: *"**Single-value SmartData Feeds**… use the `AggregatorV3Interface` and are read the same way as other Data Feeds"*, and SmartData **NAV (offchain)** is *"Sourced directly from Fund Administrator or Asset Manager of the fund."*

The closest thing to public NAV code is `documentation/public/samples/DataFeeds/MVR/MVRDataConsumer.sol`, using the **MVR (Multiple-Variable Response)** bundle format via `IBundleAggregatorProxy`:

```solidity
struct Data {
  uint256 netAssetValue; uint256 assetsUnderManagement; uint256 outstandingShares;
  uint256 netIncomeExpenses; bool openToNewInvestors;
}
if (!isDataFresh()) revert StaleData(s_proxy.latestBundleTimestamp(), block.timestamp, STALENESS_THRESHOLD);
Data memory d = abi.decode(s_proxy.latestBundle(), (Data));
netAssetValue = d.netAssetValue / (10 ** decimals[0]);
```

The struct order and types must match the feed exactly — **there is no on-chain schema, only convention** — and the scaled fields use truncating integer division (the contract's own comment: *"if decimals[0] = 8 and rawNetAssetValue = 1850000000, then netAssetValue = 18"*), so only the `raw*` values are usable for math.

### 5C.8 Maturity map

| Artifact | Label | Mainnet? | Audited? |
|---|---|---|---|
| ACE `SecureMintPolicy` (PoR guard with margin modes) | real working code | unknown | not publicly |
| ACE `PolicyEngine` / `Policy` / `PolicyProtected` | real working code | unknown | not publicly |
| `OpenZeppelin/ERC20Collateral` (PoR mint guard, MIT) | real working code | n/a (library) | OZ community repo |
| `por-demo-contracts/ExampleTokenWithPoR.sol` | demo/example only | no (Rinkeby) | no |
| `stablecoin-project/StableCoin.sol` | demo/example only | no (mock feed) | no |
| `ReserveConsumerV3.sol` (docs sample) | demo/example only | reads live WBTC PoR | no |
| `MVRDataConsumer.sol` (docs sample, NAV) | demo/example only | reads live SmartData | no |
| `future-proof-regulated-token` (ACE starter kit) | demo/example only | no | no |
| `Compliant-Private-Transfer-Demo` | demo/example only; engine is a **closed API** | Sepolia | no |
| `rwa-tokenization` (Functions NFT, **no PoR**) | demo/example only | no (Fuji) | no |
| `CMTAT-ACE` | real working code | no | Slither / Aderyn / AI only |
| RedStone pull consumer (`RedstoneConsumerNumericBase`) | real working code | yes | external, off-repo |
| RedStone NAV feeds (`*Nav.json` manifests) | real working config, **no RWA Solidity** | **yes** | n/a |
| Chronicle `Scribe` | real working code | yes | yes |
| **Chronicle `uscribe` (VAO / Proof of Asset)** | **real working code** | **yes — ETH, Base, Monad; BUIDL, USTB, JTRSY, JAAA** | **yes — Cantina** |
| Chronicle VAO Routers / ChainlinkAdapters | **deployed, source unpublished** | yes | unknown |
| Chainlink NAVLink | **marketing with no code** | — | — |
| DTCC Smart NAV | **marketing with no code** | — | — |

**Three things to carry forward.**

1. **The PoR mint-guard pattern has been settled since 2022 and is identical everywhere** — read `latestRoundData()`, reject negative/stale, normalise decimals, revert if `totalSupply + amount > reserves`. The only real advance since is ACE's `SecureMintPolicy`, which moves the guard *out of the token* into a configurable policy with collateralisation margin modes.
2. **Chainlink's public NAV story is documentation; Chronicle's is deployed, audited contracts.** Chainlink has the larger product surface (SmartData, live addresses, MVR) and publishes essentially no NAV code. Chronicle publishes `uscribe` with a Cantina audit and has BUIDL / USTB / JTRSY / JAAA oracles live on three chains. RedStone sits between — real production NAV feeds for BENJI, USDY and Centrifuge, and zero RWA-specific Solidity.
3. **The same gap recurs across all three vendors: every one delivers *a verified number*, and none of them — except ACE's `SecureMintPolicy` — ships anything that *enforces* against it.** Chronicle's uScribe explicitly pushes replay protection and cross-chain scoping onto the consumer. RedStone ships no reserve contract at all. **The enforcement layer is where the work actually is.**

---

## 6. Repositories cloned locally

Fifteen repos, shallow-cloned (`--depth 1`) into `C:\Users\prate\cleanverse\research\_raw\rwa-repos\`. 302 MB total. These are the architecturally load-bearing ones — every code quotation in this document was read out of one of them or fetched directly via `gh api`.

| Local dir | Upstream | .sol/.rs files | Size | Why it is here |
|---|---|---|---|---|
| `T-REX/` | `TokenySolutions/T-REX` | 86 | 8 MB | The ERC-3643 reference **including the 12 compliance modules that were stripped from the association repo**. Archived upstream — this clone is the only complete copy. |
| `ERC-3643/` | `ERC-3643/ERC-3643` | 66 | 7 MB | The "official" association repo, for diffing against Tokeny's. Shows exactly what was removed and why. |
| `onchainid/` | `onchain-id/solidity` | 18 | 2 MB | ERC-734/735 identity + `ClaimIssuer` + `IdFactory` + `Verifier` — the identity layer ERC-3643 assumes. |
| `CMTAT/` | `CMTA/CMTAT` | 161 | 134 MB | The most complete **MPL-2.0** security-token framework: ERC-1404 + 1643 + 3643-partial + 7551 + 7943 + 8343 in one codebase. |
| `CMTA-RuleEngine/` | `CMTA/RuleEngine` | 92 | 30 MB | CMTAT's external rule engine — also usable with ERC-3643 tokens. |
| `chainlink-ace/` | `smartcontractkit/chainlink-ace` | 165 | 3 MB | **Chainlink's Automated Compliance Engine — real code, BUSL-1.1.** Policy engine, calldata extractors, cross-chain `ccid` credential registry with real expiry. |
| `centrifuge-protocol/` | `centrifuge/protocol` | 352 | 37 MB | Centrifuge V3 — hub-and-spoke multichain, ERC-7540/7575 vaults, and the action-classifying transfer-hook system. |
| `midas-contracts/` | `midas-apps/contracts` | 607 | 24 MB | The most actively developed OSS RWA repo (GPL-3.0). ~50 tokens, greenlist/blacklist/Chainalysis triple check, `burnGoverned` seizure. |
| `openeden-vault/` | `OpenEdenHQ/openeden.vault.audit` | 37 | 22 MB | The only protocol with a three-state `KycType{NON_KYC, US_KYC, GENERAL_KYC}` and a settlement-calendar fee model. |
| `oz-community/` | `OpenZeppelin/openzeppelin-community-contracts` | 85 | 3 MB | **ERC-7943 uRWA + ERC20Restricted/Custodian/Collateral + the full ERC-7540 mixin set**, MIT. The current primitive layer. |
| `tokenf/` | `dl-tokenf/contracts` | 50 | 2 MB | MIT modular RWA framework splitting KYC compliance from regulatory compliance, with selector-aware `Context` hooks. |
| `fireblocks-sc/` | `fireblocks/fireblocks-smart-contracts` | 45 | 4 MB | AGPL-3.0 ERC20F/721F/1155F + the minimal `IAccessRegistry.hasAccess(account, caller, data)` abstraction. |
| `UniversalToken/` | `Consensys/UniversalToken` | 45 | 29 MB | The ERC-1400 reference (archived). Partitions, ERC-1820 validator/checker hooks, certificate validation, holds/escrow. |
| `erc1404-srt/` | `simple-restricted-token/simple-restricted-token` | 31 | 1 MB | The ERC-1404 reason-code standard plus the R-Token and ST-20 lineage. Solidity 0.4 — historical value only. |
| `erc7518-zoniqx/` | `zoniqx/erc7518_reference` | 29 | 3 MB | ERC-7518 (Review status) — ERC-1155 partitions + off-chain-signature compliance + token wrapping. |

Not cloned but read via `gh api` and quoted in this document: `smartcontractkit/chainlink-ccip` (TokenPool, AdvancedPoolHooks), `ethereum/ERCs` (spec status + `assets/erc-7943/`), `OpenVASP/openvasp-contracts`, `ShyftNetwork/veriscope`, `circlefin/stablecoin-evm`, `paxosglobal/usdp-contracts`, `PolymathNetwork/polymath-core`, and the Code4rena Ondo audit snapshots.

---

## 7. What is already solved in code vs what nobody has built

Purely descriptive. This section states what exists and what does not; it makes no recommendation about what should be built.

---

### 7.1 Solved — multiple independent, production-grade implementations exist

**Transfer gating on a token.** Every conceivable variant is written and deployed: recipient-only (Tinlake), sender-only (Mountain USDM, with a stated gas rationale), both-legs (OpenEden TBILL, Midas `mTokenPermissioned`, Plume, Centrifuge), three-party including the spender (Ondo `CashKYCSenderReceiver`, Maple `P:transferFrom`), and hook-delegated (Centrifuge, CMTAT, ERC-3643, TokenF, Fireblocks). Blocked-by-default and allowed-by-default are both one-line configurations in `OpenZeppelin/ERC20Restricted`.

**Modular compliance engines.** The "pluggable rule module" pattern has been independently re-implemented at least six times: Polymath `TransferManager` modules (2018) → Tokeny `IModule`/`ModularCompliance` (2020) → Consensys ERC-1400 `TokensValidator` (2020) → CMTA `RuleEngine` (2021–2026) → Distributed Lab TokenF `AbstractRegulatoryModule` (2024) → Chainlink ACE `Policy`/`PolicyEngine` (2025–2026). The design is settled; the differences are in expressiveness (ACE and TokenF pass the function selector; ERC-3643 does not) and in licensing.

**Allowlists, blocklists, freeze, forced transfer, seizure.** Fully solved and standardised. ERC-7943 (**Final**) codifies `canSend`/`canReceive`/`canTransfer`/`forcedTransfer`/`setFrozenTokens`; OpenZeppelin ships `ERC20Restricted`, `ERC20Freezable`, `ERC20Custodian`, `ERC20uRWA` under MIT. Production seizure exists in Midas (`burnGoverned`), Ondo (`BURNER_ROLE`), Superstate (`adminBurn`), TrueFi (`controllerTransfer`, EIP-1644) and Centrifuge (`authTransferFrom`).

**Async / queued vaults.** ERC-7540 and ERC-7575 are **Final**, OpenZeppelin ships a reference plus six composable policy mixins, and Centrifuge V3 runs it in production. Redemption queues are solved independently at least three ways: Centrifuge epochs, Maple's `SortedLinkedList` FIFO, and OpenEden's `DoubleQueueModified`.

**Attestation infrastructure.** EAS is a canonical OP-Stack predeploy on Base/Optimism at a fixed address, with a maintained SDK, off-chain attestations, delegated attestation via EIP-1271, and merkle selective disclosure. Verax adds portals, modules, chain-prefixed globally-unique IDs, a `bytes` subject supporting DIDs, and a first-class `replace()` supersede primitive. Coinbase ships a production integration library on Base.

**ZK credential verification.** Polygon ID / Privado (`iden3/contracts`) and Galxe `identity-protocol` both work end-to-end: circuits, on-chain Groth16 verifiers, SMT-root revocation, and cheap `view` reads after a one-time proof submission. Galxe additionally has proof aggregation via Nebra UPA.

**Cross-chain token movement, including for restricted tokens.** Chainlink CCIP's `TokenPool` family (BurnMint, LockRelease, SiloedLockRelease, BurnToAddressMint, BurnWithFromMint) plus `TokenAdminRegistry` and `AdvancedPoolHooks` — and `AdvancedPoolHooks` explicitly carries an allowlist of permitted original senders *and a policy-engine address*, i.e. the permissioned-token bridging problem has been engineered. `docs-cct-foundry` reduces onboarding to scripts.

**Proof-of-reserve as a mint guard.** `OpenZeppelin/ERC20Collateral` does it in 15 lines with both staleness and supply checks, from one abstract `collateral()` function. Chainlink ACE's `SecureMintPolicy` is the policy-engine version. OpenEden's `USDOPoRAssetsTracking` + `USDOMultiEVMPoRAddressList` + `USDONonEvmPoRAddressList` is the production reserve-address enumeration.

**Off-chain-signed approval delivered on-chain.** Consensys `ERC1400TokensValidator` certificate validation, Ondo's EIP-712 `addKYCAddressViaSignature`, Goldfinch/Untangled's `SIGNER_ROLE` UID mint signature, zkPass's dual-ECDSA verifier, ACE's `CertifiedActionValidatorPolicy`, and CMTAT's `AuthorizationEngine`. Six independent implementations of the same idea.

**Non-EVM permissioned tokens.** Solana Token-2022 transfer hooks (`solana-program/token-2022`, plus `LoopscaleLabs/rwa-token`), CMTAT ports to Solana/Canton/Tezos/Aztec-Noir, `OpenZeppelin/stellar-contracts`. Working, but with far less depth than EVM.

---

### 7.2 Partially solved — real code exists, but with a caveat that matters

**A finalised permissioned-token standard exists, but the reference implementation is fragmented and partly non-commercial.** ERC-3643 is Final. Its canonical implementation, `TokenySolutions/T-REX`, is **archived** and its twelve compliance modules are dual-licensed **CC-BY-NC-4.0 (commercial use prohibited)**. The association fork deliberately deleted those modules in Feb 2025 and ships `AbstractModule` + `TestModule` only; its `main` branch has been dormant since June 2025 (work continues on `develop`). So "just use ERC-3643" resolves to: a GPL framework, plus twelve rules you must either license from Tokeny or rewrite.

**Jurisdiction and accreditation exist on-chain — in exactly three places.** Goldfinch's `UniqueIdentity` ID types 0–10 (non-US individual / US accredited / US non-accredited / US entity / non-US entity), Untangled's fork of it (with the two contracts in the same repo disagreeing on what the types mean), and OpenEden's `KycType{NON_KYC, US_KYC, GENERAL_KYC}`. Goldfinch actually *enforces* it (`ID_TYPE_2` is excluded from the senior pool); OpenEden stores it but `_validateKyc` never branches on it. Goldfinch's contracts have been frozen since May 2023.

**Credential expiry exists — in three places, none of them a token standard.** Chainlink ACE's `Credential.expiresAt` with `renewCredential`; EAS's `expirationTime` (but `isAttestationValid` ignores it); Centrifuge's packed `uint64 validUntil` checked at use time. ONCHAINID's `Claim` struct has **no expiration field at all**. Civic has expiry but `_existsAndActive` treats `expiration == 0` as never-expires. Credix explicitly disables Civic's expiry check with `check_expiry: false`.

**Reason codes exist but are orphaned.** ERC-1404 defined `detectTransferRestriction`/`messageForTransferRestriction` and is a **dead Solidity-0.4 repo that was never accepted as an EIP**. The interface survives only inside CMTAT (`draft-IERC1404.sol`, `RuleEngineERC1404`) and Centrifuge's tranche tokens. ERC-3643 reverts with a single opaque `"Transfer not possible"`. ERC-7943 has four typed errors, which is a partial answer.

**Cross-chain identity is engineered but unproven.** Verax gives globally unique chain-prefixed attestation IDs; Polygon ID has `CrossChainProofValidator`; Chainlink ACE has a `ccid` and factories for per-issuer registries. None has visible production usage. Everything actually deployed — ONCHAINID, Centrifuge memberlists, Maple bitmaps, Superstate entities, Ondo KYC groups — is strictly per-chain and per-protocol.

**Privacy exists, and nothing regulated uses it.** Working private-token code: `CMTA/CMTAT-Confidential` (Zama FHE encrypted balances), `taurushq-io/private-CMTAT-aztec` (Noir), Polygon ID and Galxe selective disclosure, EAS merkle private data, `smartcontractkit/Compliant-Private-Transfer-Demo`. Meanwhile every live RWA protocol publishes its entire investor allowlist on-chain. Superstate's entity model is arguably the worst case — the public `addressEntityIds` map reveals **which wallets belong to the same institution**.

---

### 7.3 Not solved — no working code found anywhere

**Travel Rule on-chain.** This is the largest and cleanest gap in the survey, and §5 documents it in detail. The working stack is entirely off-chain: TRISA (`trisacrypto/trisa`, `directory`, `envoy` — Go, gRPC + mTLS + x509 issued by Sectigo, MIT) exchanges IVMS101 payloads peer-to-peer with **zero blockchain involvement, verified four ways**; TAP (§5B) is explicit that authorization happens *before* the transaction is submitted on-chain; Notabene, Sumsub, 21 Analytics, Global Travel Rule and Sygna all run hub-and-spoke REST APIs with vendor-operated VASP directories. Two projects put *institutional* VASP identity on-chain — `OpenVASP/openvasp-contracts` (dead 2023) and `notabene-id/openvasp-contracts` (archived 2020, deployed to the now-defunct Ropsten) — and both registered organisations, never individuals. Shyft's Veriscope is on-chain but on its own federated Parity chain, and **ships ABIs and bytecode with no `.sol` source among its 1,530 files**. `gh search code "ivms101 language:solidity"` returns **0 results globally**. **There is no on-chain representation of IVMS101, no on-chain originator/beneficiary data model, and no contract anywhere that conditions a transfer on Travel Rule data having been exchanged.**

**A canonical machine-readable IVMS101 artifact.** There is no `intervasp` GitHub organisation; the standard is published as a **PDF only**. The most-copied JSON Schema is Shyft Veriscope's (with two encoding defects, including regexes that reject every non-Latin script), republished verbatim by Global Travel Rule with the CipherTrace copyright stripped. Two production networks disagree on JSON casing (TRISA camelCase vs CODE Protocol PascalCase). Two mutually incompatible standard versions exist (2020 vs 2023) and only the TAP libraries implement both. TRISA ships a hand-written 6-to-8-alias-per-field rekeying table because of it. Six independent implementations exist in total, and **PyPI has no IVMS101 library at all.**

**An identity credential that is simultaneously issuer-signed, expiring, revocable, and portable.** No system has all four. ONCHAINID has issuer + revocation, no expiry, no portability. EAS has expiry + revocation, no issuer trust model, and `isAttestationValid` checks neither. Civic has expiry + revocation + a clean API, but the payload is a bare bitmask with no issuer semantics. Polygon ID has all four cryptographically but requires a proving wallet and is bound to `(requestId, msg.sender)`. Chainlink ACE has issuer + expiry + `ccid` portability and is BUSL-licensed with no production track record. **Every deployed RWA protocol therefore fell back to `mapping(address => bool)`.**

**A compliance state that cannot be switched off by one key.** Every single protocol examined has a single role that can neutralise its entire compliance posture in one transaction with no timelock: `setGreenlistEnable(false)`, `setTransfersAllowed(true)`, `setLenderVerifier(AllowAllLenderVerifier)`, `setKycManager(...)`, `setKYCRegistry(...)`, `initializeV3(newAllowList)`, `updateShareHook(...)`, `setSanctionsList(address(0))`, `ZAPPER_ROLE`, `authTransferFrom`, `securityAdmin` upgrade-without-delay. Centrifuge V3's 4-week `MAX_DELAY` on `scheduleRely` is the only meaningful delay in the survey — and its Guardian pause and `authTransferFrom` route around it.

**Portability of KYC between protocols.** Zero instances found. An investor cleared on Maple must be re-cleared on Centrifuge, on Ondo, on Superstate, on Midas, on OpenEden. The one attempted cross-protocol read is TrueFi's `TwoWhitelistsVerifier`, which reads Securitize's DS registry — and ORs it with a local whitelist, so the regulated registry can be bypassed.

**A compliance check that reveals nothing.** Every deployed allowlist is publicly enumerable. `canTransfer`/`canSend`/`canReceive` being public views means an observer can brute-force the entire investor set of any fund. Nothing regulated ships FHE or ZK today.

**Sanctions screening as a norm.** Only three of the sixteen protocols examined screen sanctions on-chain — Ondo, Midas and Backed — all three via Chainalysis, all three with an owner-swappable oracle address. The rest do not screen on-chain at all. Notably, none of the *standards* (ERC-3643, ERC-1400, ERC-7943, ERC-7518) mention sanctions.

**NAV attestation.** Every RWA vault's `totalAssets()` is ultimately a number an operator writes. OpenEden's `updateCloseNavPriceManually(uint256 price) public onlyAdmin` has **no deviation guard at all**. Midas bounds moves with `variationTolerance`, but the tolerance is admin-mutable. Ondo's `setOracle(address)` can replace the oracle and thereby rewrite every holder's `balanceOf`. **There is no standard, and no implementation, for an attested NAV with an independent signer set.** Chainlink NAVLink / SmartData and the DTCC Smart NAV pilot have no public code.

**On-chain DvP / settlement for security tokens.** Tokeny's `DVDTransferManager` and `DVATransferManager` were removed from the open association repo along with the compliance modules. `CMTA/DVP` is 5★ and last touched 2023-02-15. Consensys `Swaps.sol` is inside an archived repo. Nothing maintained exists.

**Corporate actions.** Dividends, coupons, splits, redemptions, voting, cap-table reporting. `CMTA/IncomeVault` (coupon payment, 1★, 2024) and `CMTA/SnapshotEngine` are the only maintained attempts; `CMTA/DebtEngine` handles debt/credit events. ERC-3643, ERC-7943 and ERC-7518 say nothing about any of it. Every issuer does this off-chain.

**Restricted tokens in DeFi.** The structural conflict is unresolved. An AMM pool contract has no ONCHAINID, holds no UID, and is on nobody's allowlist — so it fails every gate examined. The workarounds found are: Superstate's separate `protocolPermissions` track for contracts (with an `extcodesize` guard), Goldfinch's `ZAPPER_ROLE` and `tx.origin` delegation (documented as a footgun in its own source), Centrifuge's `root.endorsed` exemption, and Ondo's Flux Finance (a whole forked Compound deployment that inherits OUSG's restrictions). Tokeny's 2022 Uniswap forks are 1★ and dead; `DOWGO/permissioned-erc3643` (Uniswap v4 permissioned pools, 2026-08-04) has 0 stars. **Nobody has shipped a working, adopted permissioned-token AMM.**

**Chain-agnostic RWA infrastructure.** CMTAT has ports to Solana, Canton, Tezos and Aztec — all specs or single-author examples. Solana's most credible permissioned-token wrapper (`LoopscaleLabs/rwa-token`) has 30★ and has not been touched since Oct 2024. Everything with real assets behind it is EVM.

---

### 7.4 The gap between what is starred and what is maintained

A recurring pattern worth recording separately, because star counts mislead badly in this space.

| Repo | ★ | Last real commit | State |
|---|---|---|---|
| `sismo-core/sismo-badges` | 15,891 | 2023-10-03 | **dead** |
| `TokenMarketNet/smart-contracts` | 1,328 | 2022-12-08 | **dead** |
| `Consensys/UniversalToken` (ERC-1400 ref) | 354 | 2024-06-24 | **archived** |
| `PolymathNetwork/polymath-core` | 333 | 2024-06-18 | **dead** |
| `trusttoken/contracts-pre22` | 319 | 2025-02-17 | frozen |
| `TokenySolutions/T-REX` (ERC-3643 ref) | 273 | 2025-10-28 | **archived** |
| `circlefin/verite` | 141 | 2024-07-02 | **archived** |
| `centrifuge/tinlake` | 117 | 2023-11-17 | superseded twice |
| `SecurityTokenStandard/EIP-Spec` | 115 | 2022-12-10 | **dead** |
| Quadrata | — | 2022-09-06 | **GitHub org deleted** |
| `simple-restricted-token` (ERC-1404 ref) | 85 | 2024-02-23 | Solidity 0.4, dead |
| `goldfinch-eng/mono` (contracts) | 67 | **2023-05-15** | frozen |

Against that, the repos actually being written in 2026: `midas-apps/contracts` (9★), the four `OpenEdenHQ/*.audit` repos (1–4★), `smartcontractkit/chainlink-ace` (22★), `CMTA/CMTAT` (82★) and its ~18 satellites (0–7★ each), `centrifuge/protocol` (49★), `OpenZeppelin/openzeppelin-community-contracts` (89★), `Consensys/linea-attestation-registry` (176★), `iden3/contracts` (102★), `ethereum-attestation-service/eas-contracts` (318★).

**The most consequential RWA compliance code being written today sits in repos with single- or double-digit star counts.** The high-star repos are, with the exception of EAS and OpenZeppelin, monuments to a previous cycle.

---

### 7.5 Licence map — what is actually forkable

| Licence | Repos |
|---|---|
| **MIT** — freely forkable | `OpenZeppelin/openzeppelin-contracts`, `openzeppelin-community-contracts` (ERC-7943 uRWA, ERC-7540, ERC20Restricted/Custodian/Collateral), `dl-tokenf/contracts`, `ethereum-attestation-service/eas-contracts` + `eas-sdk`, `Consensys/linea-attestation-registry`, `coinbase/verifications`, `Galxe/identity-protocol`, `identity-com/on-chain-identity-gateway` (SDK only), `goldfinch-eng/mono`, `backed-fi/backed-token-contract`, `mountainprotocol/tokens`, `plumenetwork/contracts`, `TangibleTNFT/*`, `trisacrypto/*`, `smartcontractkit/{rwa-tokenization,ccip-starter-kit-foundry,smart-contract-examples,docs-cct-*}`, `LoopscaleLabs/rwa-token`, `solana-program/token-2022` (Apache-2.0) |
| **MPL-2.0** — file-level copyleft, commercially usable | `CMTA/CMTAT` and the whole CMTA satellite set |
| **GPL-3.0** — copyleft | `TokenySolutions/T-REX` **framework**, `ERC-3643/ERC-3643`, `onchain-id/solidity`, `zoniqx/erc7518_reference`, `midas-apps/contracts`, `iden3/contracts`, `0xPolygonID/contracts` |
| **AGPL-3.0** — network copyleft | `fireblocks/fireblocks-smart-contracts`, `centrifuge/tinlake`, `fsinbad/untangled-protocol` |
| **LGPL-3.0** | `centrifuge/liquidity-pools` |
| **BUSL-1.1** — source-available, **not** open source | `smartcontractkit/chainlink-ace` (**Additional Use Grant list is empty as published → non-production only until 2029-10-06**), `centrifuge/protocol` (V3), all `maple-labs/*`, `superstateinc/ustb`, `TrueFi-Protocol/contracts-carbon`, `redstone-finance/redstone-oracles-monorepo` (per-file SPDX on the Solidity), Quadrata (headers) |
| **AGPL-3.0-only** — commercially hostile | `gitlab.com/21analytics/ivms101` (the most rigorously typed IVMS101 implementation, and unusable for most VASPs because of it) |
| **CC-BY-NC-4.0** — non-commercial only | **The twelve T-REX compliance modules**, per-file, on top of GPL-3.0 |
| **No licence file at all** | `ondoprotocol/usdy`, `identity-com/gateway-protocol-evm`, `superstateinc/onchain-redemptions`, `clearpool-finance/*`, most `TrueFi-Protocol/contracts-*` |
| **No public source** | Securitize DS Protocol, Clearpool core + Prime, Hashnote USYC, Matrixdock STBT, Anemoy, Franklin BENJI, RealT, Figure origination, Swarm's regulated xToken layer, Brickken protocol, Galxe Passport, zkPass proving system |

The pattern: **the primitives are permissive (MIT/MPL), the working protocols are BUSL, and the parts a regulated issuer most needs — Securitize's registry, Clearpool Prime's whitelist, Matrixdock's moderator model — are not published at all.**

---

### 7.6 Ecosystem coverage — where RWA compliance code actually exists

Checked by org enumeration and code search on 2026-08-05.

| Chain / ecosystem | RWA-compliance code found |
|---|---|
| **Ethereum + L2s (Base, Arbitrum, Optimism, Linea, Polygon)** | Everything in this document. This is where the entire body of work lives. |
| **Solana** | `solana-program/token-2022` transfer hooks (205★); `LoopscaleLabs/rwa-token` (30★, untouched since 2024-10); `credix-finance/credix-permissioned-market` (Anchor, dormant); `ondoprotocol/global-markets-solana` (13★, **active 2026-07**); `solana-foundation/solana-attestation-service` (73★). Tutorial-grade hook examples otherwise. |
| **Stellar / Soroban** | `OpenZeppelin/stellar-contracts` (94★, active) as a base; RWA-specific repos are all 0★ and 2026-vintage. |
| **Cosmos** | `ondoprotocol/usdy-noble` (15★, Go, 2024-11). |
| **Provenance** | `provenance-io/provwasm` (30★) — chain infra; the asset contracts are proprietary. |
| **Tezos / Canton / Aztec / Starknet / Kadena** | Single-author CMTAT ports and 0–3★ experiments only. |
| **Monad** | **No first-party RWA code, but live third-party RWA oracle infrastructure.** `gh search repos "monad RWA"` and `gh search code "monad erc3643"` both return zero results; the `monad-crypto`, `category-labs` and `monad-developers` orgs contain the client (`category-labs/monad`, 1,211★), consensus (`monad-bft`, 675★), MIPs, a token list, tooling and miniapp templates — **no RWA, tokenization, or compliance contracts of any kind.** However **Chronicle has Verified Asset Oracles deployed on Monad — `deJTRSY`, `deJAAA`, `deCRDX`** (Centrifuge / Janus Henderson tokenized treasuries and CLOs), the same VAO stack that serves BUIDL and USTB on Ethereum. So the NAV layer has arrived on Monad ahead of any token or compliance layer. |

The concentration is extreme: outside EVM mainnet and its L2s, there is essentially no maintained RWA compliance code with real assets behind it. Where non-Ethereum chains do appear (Monad, Base), it is as a *deployment target for oracle infrastructure*, not as a home for tokenization or compliance contracts.
