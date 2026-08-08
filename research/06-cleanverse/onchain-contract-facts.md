# Cleanverse contracts on Monad testnet — verified directly on-chain

Collected on the main thread, 2026-08-05, via `cast` against `https://testnet-rpc.monad.xyz`
(chainId 10143). Everything here is a direct RPC result, not a claim from documentation.

Separate file from `cleanverse-capability-reference.md` to avoid collision with the agent
working on that document.

---

## 1. A-Token does NOT implement ERC-3643

This was the open question. It is now answered.

```
aUSDC = 0xaC0893567D43C3E7e6e35a72803df05416C1f20D

supportsInterface(0xb897f8a2)  IERC3643  -> false
supportsInterface(0x01ffc9a7)  ERC-165   -> true
supportsInterface(0x36372b07)  IERC20    -> false

identityRegistry()  -> execution reverted
compliance()        -> execution reverted
onchainID()         -> execution reverted
paused()            -> execution reverted
version()           -> execution reverted
owner()             -> execution reverted
```

Every ERC-3643 / T-REX entry point reverts. The token declares ERC-165 support but explicitly
answers **false** to the IERC3643 interface ID.

**Consequence.** Cleanverse's A-Token is a **proprietary permissioned-token design, not
ERC-3643**. Set against the finding that ERC-3643 is open-source, free, audited, and already
carries ~$32B of a ~$37B market, this means:

- Nothing built on A-Token is portable to the ERC-3643 ecosystem, and nothing in that
  ecosystem (Tokeny T-REX tooling, ONCHAINID, existing transfer agents, the DINO distribution
  network) works with A-Token without an adapter.
- Any integrator has to learn a bespoke API surface instead of a standard.
- Conversely, an ERC-3643 ↔ A-Token adapter does not appear to exist and would be a real
  piece of missing infrastructure.

## 2. A-Pass is an ERC-721

```
A-Pass = 0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9

name()                        -> "A-Pass"
symbol()                      -> "APASS"
supportsInterface(0x80ac58cd) -> true    (ERC-721)
```

The identity credential is an NFT, not a registry mapping or an attestation. Whether it is
soulbound (transfer-blocked) is not yet confirmed — the Skills API exposes `status`
(1 = active, 2 = frozen), `tier`, `subTier`, `group`, `subGroup`, `expirationTime` and
`currentKycHash`, which suggests state is held per token.

**To verify next:** attempt a static `transferFrom` simulation to confirm soulboundness, and
read the token URI / per-token storage to see what is actually on-chain versus what is only
returned by the API. The gap between the two is the real trust boundary.

## 3. All three contracts are upgradeable proxies controlled by Cleanverse

Every core contract is an **ERC-1967 proxy** (bytecode is 246 chars — a minimal proxy stub —
and the ERC-1967 implementation slot is populated):

| Contract | Proxy address | Implementation |
|---|---|---|
| aUSDC (A-Token) | `0xaC0893567D43C3E7e6e35a72803df05416C1f20D` | `0x5a520e9992d30416c33e2dcdc2d8f3befce426da` |
| AccessCore | `0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC` | `0xb099f7049517a9f886fdbc60cf4a9db33ff02f9a` |
| A-Pass | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` | `0x9406f5d46268ee6617f7ab28ed8ae0767d3415a3` |

Read the implementation slot with:
```bash
cast storage <proxy> 0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc \
  --rpc-url https://testnet-rpc.monad.xyz
```

**Consequence.** The token, the settlement core and the identity credential can all be
replaced by whoever holds the upgrade authority. Anything built on these inherits that trust
assumption. For a product sold on "verifiable trust", the upgrade key is the actual root of
trust — not the chain.

### The upgrade authority is not discoverable through any standard interface

Followed up directly. The result is more interesting than expected:

```
ERC-1967 admin slot (0xb53127684a568b3173ae13b9f8a6016e243e63b6e8ee1178d6a717850b5d6103)
  aUSDC       -> 0x000...000  (empty)
  AccessCore  -> 0x000...000  (empty)
  A-Pass      -> 0x000...000  (empty)

owner()     -> reverts
admin()     -> reverts
getAdmin()  -> reverts
```

An empty ERC-1967 admin slot means these are **UUPS proxies**, not TransparentUpgradeableProxy
— the upgrade authority lives inside the implementation contract rather than in the proxy's
admin slot. But the implementations do **not** expose `owner()`, `admin()` or `getAdmin()`
either, so they are not using OpenZeppelin's standard `Ownable` or `AccessControl` surface.

Delegation itself works (`name()` and `symbol()` return correctly through the A-Pass proxy),
so this is not a broken proxy — the access-control scheme is simply bespoke and not
introspectable from outside.

**Net position:** the contracts are upgradeable, and *who* can upgrade them cannot be
determined from the chain without the verified implementation source. That is a material
unknown for anyone building on this stack, and it should be asked of Cleanverse directly.

## 3a. A-Pass is SOULBOUND, and its tokenId is `uint160(holderAddress)`

Both facts confirmed against a real holder, `0x83C130ed9fb92830F09ea2b30E49009EF03065Bb`
(found in the cloned reference implementations and verified live against `query_apass`).

**The tokenId scheme is deterministic:**

```
balanceOf(0x83C130…65Bb)  -> 1
ownerOf(752186097050193714117547815002591991570254292411) -> 0x83C130…65Bb
                ^ this is just uint160(0x83C130ed9fb92830F09ea2b30E49009EF03065Bb)
```

`ownerOf(uint256(uint160(addr)))` returns `addr`. One A-Pass per address, ID derived directly
from the address. `ownerOf` on small sequential IDs (0–3) reverts, confirming IDs are not
sequential. `tokenOfOwnerByIndex` reverts — not ERC721Enumerable.

**Transfers and approvals are both blocked, called by the true owner with the correct ID:**

```
transferFrom(0x83C130…65Bb, 0x…02, <correct tokenId>)  from=holder -> revert 0xc8fb0862
approve(0x…02, <correct tokenId>)                      from=holder -> revert 0xc8fb0862
```

Custom error `0xc8fb0862` is the transfer-disabled error. A-Pass is a **soulbound ERC-721**.

### Why this matters more than it looks

Because the tokenId is a pure function of the address, **any contract or client can verify an
A-Pass entirely on-chain, with no Cleanverse API call and no credentials**:

```solidity
// does this address hold an A-Pass on Monad?
try IERC721(APASS).ownerOf(uint256(uint160(user))) returns (address o) {
    holdsPass = (o == user);
} catch { holdsPass = false; }
```

That is a significant, previously undocumented capability. The Skills API is not the only path
to identity verification — presence of the credential is readable from the chain directly, and
therefore usable inside a smart contract at transfer time rather than only off-chain.

### CORRECTION — the full credential record IS on-chain

An earlier version of this file said on-chain `ownerOf` proves only *existence*, and that
tier, status, expiry and KYC hash were API-only. **That was wrong.** `getAPassData(address)`
returns the entire record on-chain, and it matches the API byte for byte.

```
APass.getAPassData(address) -> 10 words
  w0  status          1 = active
  w1  tier            uint
  w2  subTier         uint
  w3  group           bytes  (ascii)
  w4  subGroup        bytes  (ascii)
  w5  expirationTime  unix seconds
  w6  issued/updated  unix seconds
  w7  (zero)
  w8  currentKycHash  bytes32
  w9  (zero)
```

Verified against three live holders:

| Address | status | tier | subTier | group | subGroup | expiry | KYC hash |
|---|---|---|---|---|---|---|---|
| `0x83C130…65Bb` | 1 | 28 | 0 | `"28"` | `"0"` | 2097058610 | `0xa0d415ff…166b` |
| `0xBe58C5…CfBB` | 1 | 20 | 9 | `""` | `"CD"` | 1863690034 | `0xe4cd172c…a34e` |
| `0x888895…E2bd` | 1 | 5 | 0 | `""` | `""` | **0** | **`0x000…000`** |

Every field matches the `query_apass` API response exactly, including the KYC hashes.

**This changes what is buildable.** A contract can enforce tier, sub-tier, group, sub-group,
expiry and active-status **entirely on-chain, at transfer time, with no API call, no
credentials and no trust in Cleanverse's server availability**:

```solidity
(uint256 status, uint256 tier, uint256 subTier, /*…*/, uint256 expiry, /*…*/)
    = IAPass(APASS).getAPassData(user);
require(status == 1 && tier >= MIN_TIER && (expiry == 0 || expiry > block.timestamp));
```

Neither `getAPassData` nor the tokenId scheme appears in any Cleanverse documentation.

**The one thing still off-chain:** the `countries` array is returned by the API but does not
appear in this struct. Jurisdiction is an off-chain attribute.

### Live A-Pass records observed (Monad, via the open Skills API)

| Address | tier | subTier | group | subGroup | status | expiry | KYC hash |
|---|---|---|---|---|---|---|---|
| `0x83C130…65Bb` | 28 | 0 | 28 | 0 | 1 | 2097058610 | `0xa0d415ff…` |
| `0xBe58C5…CfBB` | 20 | 9 | (empty) | CD | 1 | 1863690034 | `0xe4cd172c…` |
| `0x036819…d0a8` | 20 | 9 | (empty) | CD | 1 | 1863690034 | `0x0f1e6fc3…` |
| `0x888895…E2bd` | 5 | 0 | (empty) | (empty) | 1 | **0** | `0x000…000` (zero) |

Notes: tier is a string, and values run far higher than the "Tier 4" in the official docs'
example — 5, 20 and 28 all appear. `0x888895…` has a **zero KYC hash and zero expiry**,
i.e. a credential with no KYC behind it and no expiration. Whatever tier 5 means, it is
not backed by verified identity data.

**Undocumented field found:** responses include a **`countries: []`** array that appears in no
Cleanverse documentation we hold. This is almost certainly the jurisdiction primitive behind
the country allow/deny rules that one hackathon project (AMBIT) attributed to "API v5.6". It
is empty for all four addresses observed.

## 4. Scale check: aUSDC supply is 112.14

```
totalSupply() -> 112140000   (6 decimals) = 112.14 aUSDC
```

One hundred and twelve dollars of aUSDC exist on Monad testnet. This is a sandbox with no
economic activity, which is expected for a testnet, but it means every capability claim about
A-Token is untested at any real scale. Mainnet supply needs a separate check against
`https://api.cleanverse.com/api/skills/query_chain_config`.

Note for contrast: the hackathon's $16,000 prize pool is denominated in aUSDC — roughly 140×
the entire current testnet supply of the asset.

## 5. Reproduce any of this

```bash
export PATH="$PATH:/c/Users/prate/tools/foundry"
RPC=https://testnet-rpc.monad.xyz
cast call 0xaC0893567D43C3E7e6e35a72803df05416C1f20D "supportsInterface(bytes4)(bool)" 0xb897f8a2 --rpc-url $RPC
cast call 0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9 "name()(string)" --rpc-url $RPC
cast code 0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC --rpc-url $RPC
```

## 6. Policy.canTransfer — independently verified, and the best thing in the stack

`0x36489be45fa84f70a0c2bdb11d824be608cb12dd` on Monad testnet (also an ERC-1967 proxy).
Surfaced by the capability workstream; re-tested here independently.

```bash
# both parties hold an A-Pass
cast call 0x36489be45fa84f70a0c2bdb11d824be608cb12dd \
  "canTransfer(address,address,address,uint256)" \
  $aUSDC 0x83C130…65Bb 0xBe58C5…CfBB 1000000 --rpc-url https://testnet-rpc.monad.xyz
-> 0x…01   (true)

# recipient has no A-Pass
cast call … $aUSDC 0x83C130…65Bb 0x…0001 1000000
-> revert 0xa6725971…   (typed error, offending address ABI-encoded in the payload)
```

It behaves exactly as reported: **public, free, uncredentialed, and exact.** A valid pair
returns `true`; an invalid one reverts with a *typed* error that names the failure rather than
returning a bare boolean. That is a better interface than most compliance APIs sell.

Combined with `getAPassData(address)`, the two calls give a contract everything it needs to
enforce eligibility on-chain, at transfer time, with no API key and no dependence on
Cleanverse's server — which is currently down in production anyway.

Neither call appears in any Cleanverse documentation. **The only part of this stack that works
as advertised is the part nobody wrote down.**

## Open items

- [ ] Identify the proxy admin / upgrade authority for all three contracts
- [ ] Confirm whether A-Pass is soulbound
- [ ] Determine what A-Pass stores on-chain vs what only the API returns
- [ ] Read the implementation contracts' verified source, if published on monadvision
- [ ] Check mainnet deployments and real supply, not just testnet
- [ ] Establish whether an ERC-3643 ↔ A-Token adapter exists anywhere
