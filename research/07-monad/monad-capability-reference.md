# Monad Capability Reference

**Purpose:** never plan something Monad cannot do; never rebuild something that already exists.
**Compiled:** 2026-08-05. **Research only — no recommendations.**

## How this was verified

| Evidence class | Method | Trust |
|---|---|---|
| Chain parameters (chainId, block time, gas limit, base fee) | Direct JSON-RPC calls to `https://rpc.monad.xyz` | **Highest** — measured, not claimed |
| Token supplies | On-chain `totalSupply()` via `eth_call` | **Highest** |
| Protocol registry | `monad-crypto/protocols` repo (local clone) — Foundation-maintained, PR-reviewed | High |
| Token registry | `monad-crypto/token-list` repo (local clone), timestamp `2026-07-16T00:25:17Z` | High |
| Protocol parameters | `monad-crypto/MIPs` repo (local clone) | High |
| TVL / volume / fees | DefiLlama public API, fetched 2026-08-05 | Medium-high |
| Chain internals | `docs.monad.xyz` (`llms-full.txt`, 1.63 MB full dump) | High, **but see stale-docs warnings below** |
| MON market data | CoinGecko API, 2026-08-05 | Medium-high |

**Two documentation errors found and corrected against the live chain** — flagged inline. Do not trust `docs.monad.xyz/developer-essentials/gas-pricing` for block gas limit.

---

# 1. The chain

## 1.1 Network identity

| Parameter | Mainnet | Testnet |
|---|---|---|
| Chain ID | **143** (`0x8f`) — verified by RPC | **10143** |
| Network name | Monad Mainnet | Monad Testnet |
| Currency | MON, 18 decimals | MON (valueless) |
| Client version (2026-08-05) | v0.15.1 / `MONAD_NINE` | v0.15.2 / `MONAD_NINE` (testnet leads) |
| Primary explorer | monadvision.com (BlockVision) | testnet.monadvision.com |
| Secondary explorer | monadscan.com (Etherscan-built) | testnet.monadscan.com |
| Network viz | gmonads.com | — |
| App hub | app.monad.xyz | testnet.monad.xyz |
| Faucet | n/a | faucet.monad.xyz |
| Last regenesis | none | **2025-12-16 (reset from genesis)** |

**Testnet is not a stable historical record.** It was wiped 2025-12-16. Anything indexed before that is gone.

## 1.2 Launch timeline (chain-derived + docs)

| Event | Date | Source |
|---|---|---|
| Mainnet **block 1** timestamp | **2025-05-14 14:24:49 UTC** | RPC `eth_getBlockByNumber(1)` |
| First mainnet client release in changelog (`v0.12.2`) | 2025-11-19 | docs changelog/releases |
| MON TGE / public launch window | **~2025-11-24**; MON all-time high **2025-11-26** | CoinGecko ATH date |
| `MONAD_NINE` hard fork — mainnet | **2026-03-19 14:30 UTC** | docs changelog |
| Block time 400ms → **300ms** — mainnet | **2026-07-23**, round 89,758,000 | MIP-12 + docs changelog; block 89,758,000 timestamp verified |
| Current block height | 93,230,103 (at time of research) | RPC |

**Important nuance:** the mainnet chain has been producing blocks since **2025-05-14**, roughly six months before the public launch/TGE in November 2025. Genesis-to-date block history exists, but public activity effectively starts in late November 2025.

## 1.3 Consensus — MonadBFT

| Property | Value |
|---|---|
| Family | Pipelined HotStuff derivative, 2-phase |
| Round structure | Leader proposes → validators vote to *next* leader → next leader aggregates QC |
| Signature aggregation | BLS |
| Block time (min / measured) | **300 ms** / **301.5 ms measured over 2,000 blocks** |
| Speculative finality | 1 block = **300 ms** (QC received) |
| **Full finality** | 2 blocks = **600 ms** (QC-squared) |
| Supermajority | >2/3 stake weight; n = 3f+1 |
| Message complexity | Linear on the happy path |
| Block propagation | **RaptorCast** (erasure-coded broadcast) |
| Tail-fork resistance | Timeout Certificates + `high_tip` reproposal obligation + No-Endorsement Certificates |
| Failed-leader cost | 1 timeout delay (improved from 2) |
| Active validator set | **`ACTIVE_VALSET_SIZE` = 200** (MIP-9 proposes 300 — **Draft, not live**) |
| **Slashing** | **NOT IMPLEMENTED.** "Automated in-protocol slashing is not currently implemented." Logging only. |

**Validator economics**

| Constant | Value |
|---|---|
| `MIN_AUTH_ADDRESS_STAKE` (validator self-delegation) | 100,000 MON |
| `ACTIVE_VALIDATOR_STAKE` (min total delegation) | **10,000,000 MON** (~$207k at $0.0207) |
| `REWARD` (inflationary block reward) | **18 MON/block** (was 25 pre-MIP-12) |
| `BOUNDARY_BLOCK_PERIOD` (epoch) | 50,000 blocks (~4.2 h at 300 ms; docs still say "~5.5 h", a 400 ms-era figure) |
| `EPOCH_DELAY_ROUNDS` | 5,000 rounds |
| `WITHDRAWAL_DELAY` | 1 epoch |
| `DUST_THRESHOLD` (min delegation) | 1 gwei |
| Priority fees | Go **to the validator only** by default; sharing with delegators is opt-in via `externalReward` |

**Node hardware — bare metal mandatory.** "Cloud-based environments are not officially supported." 16-core CPU @ 4.5 GHz+ base, 32 GB+ RAM, 2 TB NVMe (PCIe Gen4x4) for TrieDB + 500 GB for BFT/OS, 300 Mbit/s (validator) / 100 Mbit/s (full node). Docs explicitly name Nextorage SSDs as unreliable.

## 1.4 Parallel execution

- **Optimistic, not declarative.** Transactions execute in parallel speculatively; inputs of tx N are compared against outputs of tx N-1..1; conflicting transactions are re-executed with correct state.
- **State updates are merged sequentially** to perform the conflict check.
- **Deterministic and Ethereum-identical.** Docs: *"Monad blocks are the same as Ethereum blocks — a linearly ordered set of transactions. The result of executing the transactions in a block is identical between Monad and Ethereum."*
- **No access lists required.** The docs give **no** guidance that developers must declare state access, restructure contracts, or shard storage. Parallelism is transparent to the contract author.
- Re-execution reuses cached work (signature recovery, memory lookups) to reduce the penalty.

**Implication for contract design:** contention does **not** cause failure or reordering — it costs *validator throughput*, not correctness, and the cost is invisible to the user. There is no on-chain penalty, no user-visible fee difference, and no API for a developer to opt into parallel-friendly layouts. **The parallel execution model imposes no contract-design requirements today.** Hot-account contention (a single AMM pool, a single counter) degrades the chain's effective parallelism, not your app's correctness. This is the opposite of Solana, where account contention is explicit and user-visible.

## 1.5 Deferred (asynchronous) execution

| Property | Value |
|---|---|
| Execution lag `D` | **3 blocks** (mainnet and testnet) — i.e. **900 ms** |
| Block header contains | Merkle root from **D blocks ago**, not the current state root |
| Consensus-time validation | Uses **delayed state from 3 blocks prior** |
| Why | Lets execution occupy the *full* block time instead of ~1% of it |

**Consequences that bite:**
- Consensus admits transactions based on 3-block-old balances. A transaction can be **included in a block and then revert at execution** because the sender could not actually pay. This is normal protocol behaviour, not a bug.
- Newly-funded accounts must wait. Docs: wait for the receipt, **then wait another ~1.2 seconds** before spending from a freshly-credited account.
- Light clients can only prove state from D blocks back. Full nodes speculatively execute to serve fresher RPC reads.

## 1.6 MonadDb and execution engine

- **MonadDb** — custom state database, authenticated Patricia trie stored natively on SSD, using asynchronous I/O (Linux `io_uring`) rather than the RocksDB/LevelDB embedding used by Ethereum clients. Removes the read-amplification of a trie-on-a-KV-store-on-a-filesystem.
- **Native compilation / JIT** — contract bytecode is compiled ahead of time to native code, amortised across repeated invocations. This is the stated justification for allowing 128 KB contracts (MIP-2).
- **Pipelining** — consensus and execution run as overlapping stages rather than sequentially.
- **MIP-8 "Page-ified Storage State"** — partitions EVM storage to align with database pages. Status: **Draft**, but the `v0.15.2` release notes reference a "MIP-8 gas schedule", so it is at least partially shipping.

## 1.7 Performance: claimed vs measured

| Metric | Official claim | **Measured on mainnet 2026-08-05** |
|---|---|---|
| Throughput | **10,000 TPS** (repeated throughout docs) | **~44 TPS sustained** |
| Block time | 300 ms | **301.5 ms** ✅ claim holds |
| Finality | 600 ms | 600 ms (2 blocks) ✅ structurally true |
| Gas utilisation | — | **6.5%** of the 150M block limit |
| Avg txs/block | — | **13.1** |
| Max txs/block observed | — | **41** (sample of 60 blocks over ~16.7 h) |
| Avg gas used/block | — | 9,807,317 of 150,000,000 |

**Hard ceilings (derived from live parameters):**

| Bound | Calculation | Ceiling |
|---|---|---|
| **Transaction-count bound** | 3,750 tx/block ÷ 0.3 s | **12,500 TPS** ← the real cap |
| Gas bound | 150,000,000 gas ÷ 0.3 s | 500,000,000 gas/s |
| — simple MON transfers (21k gas) | | 23,809 TPS (but capped at 12,500 by tx count) |
| — ERC-20 transfers (~50k gas) | | **10,000 TPS** |
| — typical DEX swap (~150k gas) | | ~3,333 TPS |

**Reading:** the "10,000 TPS" claim is defensible as an ERC-20-transfer figure and is bounded above by a genuine 12,500 TPS protocol limit. It is **not** achievable for swap-weight transactions (~3,300 TPS). Real current usage is ~0.35% of the ceiling. **Monad's throughput is real headroom, not a demonstrated load.** Nothing on Monad has ever been throughput-constrained.

---

# 2. Gas model — the biggest divergence from Ethereum

| Property | Ethereum | **Monad** |
|---|---|---|
| **Charged on** | `gas_used` | **`gas_limit`** |
| Total debit | `value + gas_used × price` | **`value + gas_bid × gas_limit`** |
| Base fee | Dynamic EIP-1559, floor 7 wei | Dynamic, **floor 100 gwei**; currently **pinned at the 100 gwei floor** (verified across sampled blocks) |
| Base-fee controller | Symmetric | **Rises slowly, falls quickly**; `max_step_size = 1/28`, β = 0.96 |
| Block gas limit | ~45M | **150,000,000** ⚠️ (see below) |
| Per-transaction gas limit | none (EIP-7825 pending) | **30,000,000** |
| Block byte limit | ~2 MB soft | **1,500,000 bytes** |
| Transactions per block | ~200 | **3,750** |
| Priority fee | To proposer | To validator only (delegator sharing opt-in) |

> ⚠️ **Documentation error.** `docs.monad.xyz/developer-essentials/gas-pricing` states a **200M** block gas limit and a 160M target. This is **stale**. MIP-12 (activated mainnet 2026-07-23) reduced `proposal_gas_limit` from 200,000,000 → **150,000,000**, `tx_limit` 5,000 → **3,750**, `proposal_byte_limit` 2,000,000 → **1,500,000**, and `block_reward` 25 → **18 MON**. Live `eth_getBlockByNumber` returns `gasLimit = 150000000`. Historical blocks confirm the transition: block 20,000,000 = 150M, blocks 42M–60M = 200M, block 89,758,000 onward = 150M.

### Why "charged on gas limit" matters

This is the single most consequential difference for anyone building on Monad.

1. **Over-estimating gas costs real money.** Setting `gasLimit = 500,000` on a transaction that uses 80,000 gas costs you **500,000 × 100 gwei**, not 80,000. Wallets and SDKs that pad gas estimates by 20–50% (the Ethereum default) silently overcharge users by that same margin.
2. **`eth_estimateGas` padding must be tightened**, not loosened.
3. Docs explicitly recommend **hardcoding gas limits** where the cost is static (e.g. 21,000 for a native transfer) — both for cost and to skip the RPC round trip.
4. The rationale is DoS resistance: under deferred execution, blocks are built before execution, so the proposer must know the worst-case cost up front.

### Reserve balance — a Monad-only account rule

| Rule | Detail |
|---|---|
| Reserve amount | **10 MON per account** |
| Applies to | All EOA-originated transactions |
| Consensus-time budget | `min(10 MON, balance from 3-block-delayed state)` bounds combined in-flight gas fees |
| Execution-time rule | Balance may not drop below 10 MON, **except** for an "emptying transaction" |
| "Emptying transaction" | Allowed if: sender undelegated **and** no other tx from sender in the prior **k = 3 blocks** and no delegation/undelegation in the past 3 blocks |
| Delegated (EIP-7702) accounts | **No emptying exception.** Cannot drop below 10 MON, ever |
| Introspection | Precompile **`0x1001`**, method `dippedIntoReserve()` |

**Practical impact:**
- Accounts holding **< 10 MON can transact only once every ~3 blocks (~0.9–1.2 s)**.
- Delegated EOAs with < 10 MON **cannot send outbound transfers at all**, regardless of timing.
- Wallets must subtract 10 MON when displaying "available" balance or they will show users a spendable balance they cannot spend.
- Transactions can be included and then revert on this rule. Expect it in receipts.

---

# 3. EVM divergences — what breaks standard tooling

## 3.1 Limits that are *larger* than Ethereum (not blockers)

| Item | Ethereum | Monad | MIP |
|---|---|---|---|
| Max contract code size | 24 KB | **128 KB** (131,072 B) | MIP-2 (Final) |
| Max initcode size | 48 KB | **256 KB** | MIP-2 (Final) |
| Memory expansion cost | `3w + w²/512` (quadratic) | **`w/2` (linear)** | MIP-3 (Final) |
| Memory limit | Bounded by gas | **8 MB hard cap per transaction** | MIP-3 (Final) |

- Deploying a maximum-size 128 KB contract costs ~26.2M gas for the code deposit alone — it fits under the 30M per-tx limit, but barely, leaving little room for constructor logic.
- Expanding memory to the full 8 MB costs only **131,072 gas** (far cheaper than Ethereum). Memory is counted **cumulatively across call frames**; a child call gets `8 MB − (parent + current usage)`. Exceeding it halts the frame exceptionally and consumes all frame gas — indistinguishable from OOG to the caller.
- Contracts allocating >8 MB will now halt. In practice nothing does (historical max observed ~2 MB).

## 3.2 Opcode repricing — **cold state access is ~4× more expensive**

| Access type | Ethereum | **Monad** | Multiplier |
|---|---|---|---|
| Cold **account** access | 2,600 | **10,100** | 3.88× |
| Cold **storage** access (`SLOAD`/`SSTORE`) | 2,100 | **8,100** | 3.86× |
| Warm account access | 100 | 100 | 1× |
| Warm storage access | 100 | 100 | 1× |

Affected opcodes: `BALANCE`, `EXTCODESIZE`, `EXTCODECOPY`, `EXTCODEHASH`, `CALL`, `CALLCODE`, `DELEGATECALL`, `STATICCALL`, `SELFDESTRUCT`, `SLOAD`, `SSTORE`.

**Implication:** storage-scattered designs are penalised disproportionately on Monad. Touching many distinct cold slots or many distinct contracts is ~4× costlier relative to compute than on Ethereum. Warm-path loops are unaffected. Monad's stated logic: rather than discounting every opcode, they raised the few that map to disk I/O.

## 3.3 Precompile repricing — **ZK/pairing work is up to 5× more expensive**

| Precompile | Address | Ethereum | **Monad** | Multiplier |
|---|---|---|---|---|
| `ecRecover` | `0x01` | 3,000 | **6,000** | 2× |
| `ecAdd` | `0x06` | 150* | **300*** | 2× |
| `ecMul` | `0x07` | 6,000* | **30,000*** | **5×** |
| `ecPairing` | `0x08` | 45,000* | **225,000*** | **5×** |
| `blake2f` | `0x09` | rounds × 1 | rounds × 2 | 2× |
| `point_eval` (KZG) | `0x0a` | 50,000 | **200,000** | 4× |

\* per input/operation.

**Implication:** on-chain Groth16/PLONK verification, BLS aggregation and signature-heavy designs cost materially more gas on Monad than on Ethereum. A pairing-heavy ZK verifier is 5× the gas. Against a 30M per-tx limit this narrows what fits in one transaction. Native MON gas is cheap in absolute terms, so this is usually a design constraint rather than a cost problem — but it is the opposite of the "everything is cheaper" intuition.

## 3.4 Precompiles available

**All Ethereum precompiles through the Fusaka fork are supported. None are missing.**

| Address | Name |
|---|---|
| `0x01`–`0x09` | ecRecover, sha256, ripemd160, identity, modexp, ecAdd, ecMul, ecPairing, blake2f |
| `0x0a` | point_eval (KZG) |
| `0x0b`–`0x11` | BLS12-381 full set: g1_add, g1_msm, g2_add, g2_msm, pairing_check, map_fp_to_g1, map_fp2_to_g2 |
| **`0x0100`** | **P256 / secp256r1 verification (EIP-7951)** — WebAuthn/passkey signatures verify on-chain |
| **`0x1000`** | **Staking precompile** (Monad-only) |
| **`0x1001`** | **Reserve balance precompile** (Monad-only, MIP-4) |

`0x0100` is significant: **passkey-native accounts work on Monad without a custom verifier contract.**

## 3.5 Transaction types

| Type | Standard | Monad |
|---|---|---|
| 0 | Legacy | ✅ |
| 1 | EIP-2930 access list | ✅ |
| 2 | EIP-1559 | ✅ (default) |
| **3** | **EIP-4844 blobs** | ❌ **NOT SUPPORTED** |
| 4 | EIP-7702 set-code | ✅ |

**No blobs.** Any design assuming cheap blob data availability (rollup-style DA, large calldata posting) has no Monad equivalent. `blobGasUsed` and `excessBlobGas` are present in headers but always `0` (verified live).

## 3.6 EIP-7702 restrictions (Monad-specific)

1. Delegated EOAs **cannot hold a balance below 10 MON** (removable only after undelegating).
2. Delegated EOAs executing contract code **cannot use `CREATE` or `CREATE2`**.

Both are hard protocol rules. Any 7702 smart-account design that factory-deploys from the delegated EOA will fail on Monad.

## 3.7 No global mempool

Monad has **no global mempool**. Each validator keeps a *local* mempool; RPC nodes forward transactions directly to upcoming leaders.

| Parameter | Value |
|---|---|
| Leaders forwarded to (`N`) | **3** |
| Re-send attempts (`K`) | **3** |
| Eviction | On block finalization; on periodic revalidation (bad nonce/balance); on soft size limit |

**What this breaks:**
- **Mempool-watching is not possible in the Ethereum sense.** There is no network-wide pending set to subscribe to. `txpool_*` and `eth_subscribe("newPendingTransactions")` cannot give you a global view — at best you see what your own node forwarded.
- Generalised front-running/sandwich bots built on public mempool observation do not port.
- Conversely: **transaction privacy before inclusion is materially better than Ethereum's by default.**
- Transaction status must be tracked by the "owner node" (the RPC node you submitted to), which is responsible for re-sending.

## 3.8 Historical state — the severe one

| Data class | Availability |
|---|---|
| Transactional data (blocks, txs, receipts, logs, traces) | ✅ **Full history, all the way back** |
| **Historical state** (balances/storage at an old block) | ❌ **~40,000 blocks only** on a 2 TB SSD |

40,000 blocks × 0.3 s = **~3.3 hours of historical state**.

Docs are explicit: *"full nodes do not provide access to arbitrary historic state"* and *"no RPC provider is currently offering access to arbitrarily-far-back historical state."* Every Monad full node is technically an archive node, but the lookback depends purely on the operator's disk.

**What this breaks:**
- Historical `eth_call` / `eth_getBalance` / `eth_getStorageAt` at an arbitrary past block: **not possible** beyond the eviction window.
- Point-in-time portfolio reconstruction, historical TVL backfill by state-reading, retroactive airdrop snapshots computed by reading old state: **not possible**.
- The documented workaround: **emit events for anything you will need later**, and use an indexer. There is a dedicated historical-state RPC at `https://rpc-mainnet.monadinfra.com` supporting `eth_call`, `eth_getBalance`, `eth_getCode`, `eth_getStorageAt`, `eth_getTransactionCount`, `eth_estimateGas`, `eth_createAccessList`, `debug_traceCall` against historical state — but its depth is still bounded by that operator's disk.

**Design rule that follows: on Monad, state is ephemeral for reads; events are the durable record.**

## 3.9 Monad-specific RPC additions

| Method | Purpose |
|---|---|
| `eth_sendRawTransactionSync` | Submit and wait for the receipt in one call (v0.12.3) — viable because finality is 600 ms |
| `eth_fillTransaction` | v0.14.0 |
| `eth_simulateV1` | v0.15.0 |
| Execution Events / event ring | Native C and Rust SDK for streaming execution events off a local node — bypasses JSON-RPC entirely |

`eth_sendRawTransactionSync` is genuinely novel and only makes sense on a sub-second chain. A local example exists at `monad/send-transaction-sync-example`.

---

# 4. Practical differences: building on Monad vs Ethereum/Base

| Concern | Ethereum / Base | Monad | Severity |
|---|---|---|---|
| Gas charged | `gas_used` | **`gas_limit`** — padding costs real money | 🔴 **Must change code** |
| Gas estimation padding | 20–50% standard | Tighten or hardcode | 🔴 |
| Minimum account balance | none | **10 MON reserve** | 🔴 Wallet UX must change |
| Historical state reads | Archive nodes, unlimited | **~3.3 hours** | 🔴 Architecture change |
| Blob data (EIP-4844) | Available | **None** | 🔴 If you depended on it |
| Mempool observation | Global, subscribable | **None** | 🔴 If you depended on it |
| 7702 + `CREATE2` from delegated EOA | Works | **Forbidden** | 🔴 If you depended on it |
| Cold `SLOAD` | 2,100 | **8,100** | 🟠 Re-tune gas assumptions |
| Pairing/ZK verification | baseline | **5×** | 🟠 |
| Newly funded account spendable | Immediately | **After ~1.2 s extra** | 🟠 Onboarding flow |
| Tx included but reverts on balance | Rare | **Expected behaviour** | 🟠 Error handling |
| Contract size | 24 KB | **128 KB** — no more diamond-pattern splitting | 🟢 Improvement |
| Memory | Quadratic | **Linear, 8 MB** | 🟢 Improvement |
| Passkeys on-chain | Custom verifier needed | **Native `0x0100`** | 🟢 Improvement |
| Solidity / Vyper / Yul / Huff | ✅ | ✅ identical | 🟢 No change |
| Foundry / Hardhat / viem / wagmi / ethers | ✅ | ✅ | 🟢 No change |
| Contract semantics, ordering, determinism | — | **Byte-identical execution result** | 🟢 No change |
| Parallel execution | — | **Zero contract-design requirements** | 🟢 No change |

**Summary:** Monad is a genuinely drop-in EVM for *contract code*. The divergences are almost entirely in the **transaction/account/data layer** — gas accounting, account minimums, mempool, and historical data. A Solidity codebase ports unchanged; a *product* built on Ethereum assumptions needs work in the wallet, indexing and gas-estimation layers.

---

# 5. Ecosystem map

**Source of truth:** `monad-crypto/protocols` — the Foundation-maintained registry. **175 protocols on mainnet, 16 on testnet.** Cross-referenced with DefiLlama (116 protocols reporting Monad TVL).

## 5.1 Chain-level scoreboard (2026-08-05)

| Metric | Value | Source |
|---|---|---|
| **Total TVL** | **$854,623,203** | DefiLlama `/v2/chains` |
| **Global TVL rank** | **#10** (behind Arbitrum $1.19B, ahead of Polygon $800M) | DefiLlama |
| DEX volume 24h | $38,677,764 | DefiLlama |
| DEX volume 7d | $281,886,327 | DefiLlama |
| DEX volume 30d | **$1,299,064,541** | DefiLlama |
| Chain fees 24h | $101,978 | DefiLlama |
| Chain fees 30d | $2,603,273 | DefiLlama |
| Stablecoins (USD-pegged) | **$597,730,675** | DefiLlama |
| Stablecoins (EUR-pegged) | €878,353 | DefiLlama |
| Protocols in official registry (mainnet) | **175** | monad-crypto/protocols |
| Monad-**exclusive** protocols | **42** | DefiLlama |

## 5.2 Top protocols by TVL on Monad

| # | Protocol | Category | Monad TVL | Monad-only? |
|---|---|---|---|---|
| 1 | **Aave V3** | Lending | **$305,339,191** | no |
| 2 | K3 Capital | Risk curator* | $278,786,773 | no |
| 3 | **Euler V2** | Lending | **$219,579,216** | no |
| 4 | Hyperithm | Risk curator* | $167,852,780 | no |
| 5 | **Pendle** | Yield | **$153,842,348** | no |
| 6 | **Morpho Blue** | Lending | **$146,532,439** | no |
| 7 | **Valos** | **RWA** | **$109,947,067** | ✅ **yes** |
| 8 | **Curvance** | Lending | **$96,265,169** | ✅ **yes** |
| 9 | AFI Protocol | RWA/Farm | $49,990,620 | no |
| 10 | Steakhouse Financial | Risk curator* | $38,753,669 | no |
| 11 | **Uniswap V4** | DEX | **$29,080,053** | no |
| 12 | **Midas RWA** | **RWA** | **$21,949,298** | no |
| 13 | Upshift | Capital allocator | $21,447,242 | no |
| 14 | **Neverland** | Lending | $15,416,052 | ✅ yes |
| 15 | **Centrifuge** | **RWA** | **$15,063,398** | no |
| 16 | **Tether Gold (XAUt0)** | **RWA** | **$14,767,182** | no |
| 17 | Balancer V3 | DEX | $11,712,329 | no |
| 18 | **ShMonad** (FastLane) | Liquid staking | $8,787,808 | ✅ yes |
| 19 | Curve DEX | DEX | $8,446,936 | no |
| 20 | Yuzu Money | Yield/stable | $7,661,495 | no |
| 21 | **Perpl** | Perps | $7,239,700 | ✅ yes |
| 22 | Beefy | Yield aggregator | $6,060,454 | no |
| 23 | Uniswap V3 | DEX | $2,737,474 | no |
| 24 | LeverUp | Perps | $2,380,614 | ✅ yes |
| 25 | **Kintsu** | Liquid staking | $2,145,588 | no |
| 26 | Mento V3 | FX stables | $2,029,820 | no |
| 27 | PancakeSwap V3 | DEX | $1,499,743 | no |
| 28 | **Kuru CLOB** | Orderbook DEX | **$1,318,738** | ✅ yes |
| 29 | **Magma Staking** | Liquid staking | $1,103,054 | ✅ yes |
| 30 | **aPriori** | Liquid staking | **$535,305** | ✅ yes |

\* "Risk curators" (K3, Hyperithm, Steakhouse, Clearstar, Ouroboros, UltraYield, Unified Labs, alphagrowth, Tulipa, Native Lend) run vaults **on top of** Euler/Morpho/Aave. Their TVL **double-counts** with the underlying lending protocols. Treat the raw sum with caution.

## 5.3 DEX volume by venue (24h / 7d, 2026-08-05)

| Venue | 24h volume | 7d volume |
|---|---|---|
| **Uniswap V4** | **$11,762,478** | $67,273,946 |
| Pendle | $4,769,417 | $14,529,150 |
| Uniswap V3 | $3,657,536 | $26,235,477 |
| Balancer V3 | $2,332,407 | $20,358,604 |
| Curve DEX | $1,316,352 | $8,032,298 |
| **Hanji Protocol** (CLOB) | $1,081,338 | $5,084,323 |
| PancakeSwap V3 | $809,278 | $4,513,473 |
| Joe V2.2 (LFJ) | $499,800 | $3,042,520 |
| **Clober V2** (CLOB) | $388,862 | $626,640 |
| Pangolin V3 | $199 | $1,938 |
| Bean Exchange | **$34** | $290 |
| PancakeSwap AMM, iZiSwap, Wombat, Skate, EulerSwap, BrownFi, Nabla, zkSwap, Joe V2.1, Garden, Spectra, GMGN, Swyrl | **$0** | ~$0 |

**Reading:** DEX activity is concentrated in **Uniswap V4** (30% of 24h volume). A long tail of ~15 DEXes has literally zero volume. Kuru — the flagship Monad-native orderbook — **does not appear in DefiLlama's DEX volume table at all**, despite $1.3M TVL.

## 5.4 Ecosystem by category (from the official registry)

### DEX / AMM — 36 protocols
Deployed: **Uniswap** (V2/V3/V4), **PancakeSwap**, **Curve Finance**, **Balancer**, **LFJ** (ex-Trader Joe), **KyberSwap**, **SushiSwap**, **iZiSwap**, WooFi, Dexalot, zkSwap, Swaap, Skate AMM, OctoSwap, BrownFi, Nabla, DYORSwap, AethonSwap, SomeSwap, Aegis (Uniswap-v4 hooks infra), 0x, Matcha, OpenOcean, Orbiter.
**Monad-native:** **Kuru** (all-in-one trading hub + CLOB), **Clober** (on-chain CLOB), **Hanji** (on-chain CLOB), **Capricorn**, **Monday Trade**, **Metric** (propAMM), **LunarBase** (propAMM), **Atlantis** (V4 DEX), **Purps**, **Bean Exchange** (perps + DLMM), Dirol, Fibrous, Kansei.

### DEX aggregators — 9
**Monorail** (Monad-native, the default), **Mace**, Eisen, Fly Trade, Gmgn, OKX Wallet, Rubic, SushiSwap, Velvet Capital.

### Lending / money markets — 12
**Aave V3** ($305M), **Euler Finance** ($220M), **Morpho** ($147M), **Curvance** ($96M, Monad-native), **Neverland** ($15.4M, Monad-native, 132 contracts), Gearbox, Folks Finance, **Timeswap** (deployed, ~zero TVL), TownSquare, Sumer, Peridot, Tadle, Covenant (CDP).

### Perps / derivatives — 6
**Perpl** ($7.2M, Monad-native), **LeverUp** ($2.4M), Monday Trade Perps ($581k), **Drake Exchange**, **OBSDN** (crypto + **equity** + RWA perps), **Narwhal Finance**, **Pingu Exchange** (crypto + **real-world assets** with leverage).
*DefiLlama exposes no aggregate perps-volume endpoint for Monad — perps volume is not independently verifiable.*

### Liquid staking — 6
**ShMonad / FastLane** ($8.8M, shMON + MEV), **Kintsu** ($2.1M, sMON), **Magma** ($1.1M, gMON), **aPriori** ($535k, aprMON — MEV-aware), Puffer, Moonmace, SatLayer, StakeStone.

### Launchpads / memecoins — 8
**Nad.fun** (Monad-native flagship, 34 contracts, V1+V2), **Flap**, **Mongu**, **bonad.fun**, **Printr**, **Doppler**, **Clanker**, **Something**, Monad Grid, NOXA Fun.

### Prediction markets / betting — 5+
**Kizzy** ($84k), Castora, Blinq, CRSH Market (livestream markets), Parletto (parlay AMM), Trendle (AttentionFi), **Levr Bet** (leveraged sports betting), Nar.bet.

### Consumer / social — 5
**Talentum** (SocialFi quests), Collective Memory, Fluffle, Jenius, Yap Market (Kaito-based attention marketplace).

### Gaming — 11
Valley of Heroes (real-time fully on-chain MMORPG), LumiterraGame, ESP.Fun (fantasy esports), Grimmy's, M0narch, Bro Fun, FoMonad, Rug Rumble, LootGO (walk-to-earn), PlayKami.

### AI — 8
Symphony (agent launchpad), Kodeus, Banza, KINETK, Kinic, dFusion AI, Cycle Network, **ERC-8004 Trustless Agents** (canonical registries, documented at `docs.monad.xyz/guides/erc-8004`).

### NFT — 6
**OpenSea**, Mintpad, NFTs2Me, Mintto.xyz, Monad Cards, **Nad Name Service** (NNS), AllDomains.

### Payments
**PingMe** (neobank/stablecoin messaging), plus a Monad **x402 facilitator** and the **MPP SDK** for agentic payments (both Monad-native, see §7.9).

## 5.5 Specifically requested protocols — verification results

| Protocol | In official registry? | DefiLlama TVL | **Verdict** |
|---|---|---|---|
| **Kuru** | ✅ mainnet + testnet, 15 contracts | $1,318,738 | ✅ **Live on mainnet.** But zero reported DEX volume — much smaller than its reputation |
| **aPriori** | ✅ mainnet, 3 contracts | $535,305 | ✅ Live. aprMON token + Chainlink `APRMON_MON` feed exist |
| **Magma** | ✅ mainnet + testnet | $1,103,054 | ✅ Live. gMON token + Chainlink feed |
| **Kintsu** | ✅ mainnet | $2,145,588 | ✅ Live. sMON token + Chainlink feed |
| **Curvance** | ✅ mainnet, 58 contracts | **$96,265,169** | ✅ **Live and large.** Monad-exclusive, 2 audits |
| **Timeswap** | ✅ mainnet, 30 contracts | **not listed** | ⚠️ **Deployed but effectively dead** — contracts exist, no measurable TVL |
| **Ambient** | ❌ **not in mainnet or testnet registry** | not listed | ❌ **NOT ON MONAD.** Refuted |
| **Bean Exchange** | ✅ mainnet, 4 contracts | $6,485 | ⚠️ **Live but near-dead** — $34/24h volume |
| **Purps** | ✅ mainnet, 3 contracts | $1,068 | ⚠️ **Live but near-dead** |
| **Fantasy** | ❌ **not in registry** | not listed | ❌ **NOT ON MONAD.** Refuted |
| **Nad.fun** | ✅ mainnet + testnet, 34 contracts | $292,272 (V1+V2) | ✅ Live, the canonical Monad launchpad |

**Additional traction not on the original list:** Valos ($110M RWA), Neverland ($15.4M lending), Perpl ($7.2M perps), Yuzu Money ($7.7M), Monday Trade, Hanji, Clober, Capricorn, Monorail, Mace, Kizzy, Talentum.

---

# 6. RWA on Monad — the deep dive

**Headline: RWA is one of the most developed verticals on Monad, materially more so than the original brief assumed.** Approximately **$162M of RWA TVL**, ~19% of all Monad TVL, plus **$598M of stablecoins**.

## 6.1 RWA TVL by protocol

| Protocol | Category | Monad TVL | Chains | Notes |
|---|---|---|---|---|
| **Valos** | RWA | **$109,947,067** | **Monad only** | "Institutional-Grade Digital Asset Yield Solutions". @Valos_io. **Listed on DefiLlama 2026-07-23** — ~2 weeks old, already the largest RWA protocol on the chain. No public URL in DefiLlama, 0 audits recorded. **Highest-uncertainty entry in this report.** |
| **AFI Protocol** | RWA / Farm | $49,990,620 | Base, Ethereum, Monad | "Proof-of-Reserve infrastructure for Real-World Assets". 2 audits |
| **Midas RWA** | RWA | $21,949,298 | 30 chains | Monad is Midas's **2nd-largest chain** after Ethereum ($75.9M) |
| **Centrifuge Protocol** | RWA | $15,063,398 | 10 chains | Full v3 deployment: Hub, Spoke, NAVManager, vault factories, restriction hooks |
| **Tether Gold (XAUt0)** | RWA | $14,767,182 | 8 chains | **Monad is XAUt0's #2 chain** after Ethereum |
| **Etherfuse** | RWA | $53,044 | Solana, Monad, Base, Polygon, Stellar | 6 tokens deployed, **only 2 have supply** |
| **Travessia Credit** | RWA lending | $11,246 | | Private credit |
| **Mu Digital** | RWA | $0 | Monad only | 22 contracts deployed; muBOND has 927k supply but $0 DefiLlama TVL |
| **Maple (syrupUSDC)** | Private credit | *not attributed to Monad by DefiLlama* | | But **191.8M syrupUSDC verified on-chain** — see below |

**Approximate RWA total: ~$162M** (excluding syrupUSDC, which DefiLlama attributes to Ethereum).

## 6.2 RWA tokens — verified on-chain `totalSupply()` (2026-08-05)

All addresses from `monad-crypto/token-list` (mainnet, chainId 143). Supplies read live via `eth_call`.

### Confirmed and substantial

| Token | Symbol | Address | **On-chain supply** | Bridge |
|---|---|---|---|---|
| **Maple Syrup USDC** | syrupUSDC | `0xaB6e5a0C3799d020c790D34F7B2C02639e238AF7` | **191,829,629.93** | Chainlink CCIP |
| **Valos RWA-backed lending** | vUSD | `0x8d3F9f9Eb2f5E8B48EFBB4074440D1E2A34Bc365` | **106,247,759.03** | native |
| rwaUSDi | rwaUSDi | `0x650b616b46fF94000Eb115926aB8393B90788D76` | **61,812,373.72** | native |
| Asian Dollar | AZND | `0x4917a5ec9fCb5e10f47CBB197aBe6aB63be81fE8` | 16,326,375.99 | native |
| **Anemoy Tokenized Apollo Diversified Credit Fund** | ACRDX | `0x2FaBf1c784B8583d63C00c5c9C0377D8cf1a3245` | **9,837,361.46** | Centrifuge |
| **Janus Henderson Treasury Fund** | JTRSY | `0xC18e6f730896971a79D748E8deA61067A9Bc6040` | **4,079,788.86** | Centrifuge |
| **Tether Gold** | XAUt0 | `0x01bFF41798a0BcF287b996046Ca68b395DbC1071` | **3,624.83 oz** (~$14.8M) | LayerZero OFT |
| Mu Bond | muBOND | `0x336D414754967C6682B5A665C7DAF6F1409E63e8` | 927,145.60 | native |
| **Janus Henderson AAA CLO Fund** | JAAA | `0xAD48F183E586e92A591A610397ebf534609DF797` | 483,418.08 | Centrifuge |
| Midas mEDGE | mEDGE | `0x1c8eE940B654bFCeD403f2A44C1603d5be0F50Fa` | 515,373.28 | native |
| **Newrails Euro** | **EURW** | `0x1111B3DED9F1fE1801AD4ebeF8E2788183a24111` | **495,295.53** | native |
| Midas Hyperithm | mHYPER | `0xd90F6bFEd23fFDE40106FC4498DD2e9EDB95E4e7` | 327,434.72 | LayerZero OFT |
| Mento Euro | EURm | `0x4D502d735B4C574B487Ed641ae87cEaE884731C7` | 267,225.68 | Wormhole NTT |

### Deployed but effectively empty ⚠️

| Token | Address | **Supply** | Verdict |
|---|---|---|---|
| **Etherfuse CETES** (Mexican bonds) | `0x834df4C1d8f51Be24322E39e4766697BE015512F` | 135,998.87 (MXN-denom) | **Live but tiny** |
| **Etherfuse KTB** (Korean treasuries) | `0xe9c082921dc3564e10196c5cc15dB1250AC7d5C6` | 63,463,121.61 (KRW-denom ≈ low-$k) | Live, low USD value |
| **Etherfuse USTRY** (US treasuries) | `0x7ceE47e7B7CD04CF984e8Dd86C42595B5771A9B2` | **0.05** | ❌ **Empty shell** |
| **Etherfuse EUROB** (EU bonds) | `0xC6221856E45ed806F8325a084bED3D69D32C526d` | **0.48** | ❌ **Empty shell** |
| **Etherfuse GILTS** (UK gilts) | `0x46080F31351A6568f44575E3EFfDE7f0C86867f9` | **1.00** | ❌ **Empty shell** |
| **Etherfuse TESOURO** (Brazil) | `0x7A9990ffe3057EDC18558cA4C8804430fe917456` | **0.05** | ❌ **Empty shell** |
| **Pareto AA Tranche FalconX USDC** | `0x91D93DBd823221ea9E54fb3e447BD917CE41f2e8` | **18.34** | ❌ Effectively dead |
| thBILL | `0xfDD22Ce6D1F66bc0Ec89b20BF16CcB6670F55A5a` | **102.11** | ❌ Effectively dead |

**Correction to the brief's premise:** Etherfuse CETES is real but small; **four of Etherfuse's six Monad tokens have zero supply.** They are contract deployments, not live markets.

### Derivative / wrapped RWA (deRWA — permissionless DeFi wrappers of Centrifuge assets)

| Token | Address |
|---|---|
| deJTRSY | `0x8DE0F3295B9e42b29E7617BAdA7C603277420451` |
| deJAAA | `0x5F8a1C74C112865BD05dbe4752C7608332719062` |
| deCRDX | `0x9E2679eABFF131b8b1b48fF7566140794E0eEdc4` |

Centrifuge's vault addresses (JTRSY/JAAA/ACRDX ↔ USDC) are also deployed:
`0x796ba8a2f2d80340ddb6ca8e43e7883812f13cd5`, `0x926030b9912bd42b092151cfb2396499b967df3a`, `0x082c62088669facc1fa9f056c5efc8cbccda39b2`.

## 6.3 Stablecoin landscape — verified on-chain

| Stablecoin | Address | **On-chain supply** | Issuance route |
|---|---|---|---|
| **USDC (native, Circle)** | `0x754704Bc059F8C67012fEd69BC8A327a5aafb603` | **$243,940,028.76** | **Circle CCTP** ✅ |
| **AUSD (Agora)** | `0x00000000eFE302BEAA2b3e6e1b18d08D69a9012a` | **$128,272,756.84** | LayerZero OFT |
| **USDT0 (Tether)** | `0xe7cd86e13AC4309349F30B3435a9d337750fC82D` | **$90,427,224.80** | LayerZero OFT |
| sUSDe (Ethena staked) | `0x211Cc4DD073734dA055fbF44a2b4667d5E5fE5d2` | $12,505,234.73 | LayerZero OFT |
| USDe (Ethena) | `0x5d3a1Ff2b6BAb83b63cd9AD0787074081a52ef34` | $10,956,024.63 | LayerZero OFT |
| **M (M0)** | `0x866A2BF4E572CbcF37D5071A7a58503Bfb36be1b` | $7,391,131.28 | M0 Portal |
| **mUSD (MetaMask USD)** | `0xacA92E438df0B2401fF60dA7E4337B687a2435DA` | $7,365,769.59 | M0 Portal |
| USD1 (World Liberty Financial) | `0x111111d2bf19e43C34263401e0CAd979eD1cdb61` | $107,252.99 | Chainlink CCIP |
| **Mento FX suite** | USDm/EURm/GBPm/JPYm/CHFm | see token-list | Wormhole NTT |
| Others in token-list | rUSD, yzUSD, avUSD, suUSD, USD*, IDRX, FUSD, xUSDC, USDat | | |

**Native Circle USDC is live on Monad mainnet with full CCTP v2.** Contracts (from registry): `TokenMessengerV2 0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d`, `MessageTransmitterV2 0x81D40F21F12A8F0E3252Bccb954D722d4c464B64`, `TokenMinterV2 0xfd78EE919681417d192449715b2594ab58f5D002`, `MessageV2 0xec546b6B005471ECf012e5aF77FBeC07e0FD8f78`. There is **no bridged USDC.e** — the canonical USDC is the real thing.

**Testnet has only 4 tokens total** (MON, USDC `0x534b2f3A21130d7a60830c2Df862319e593943A3`, WETH, WMON). **There is no RWA on Monad testnet.**

## 6.4 RWA infrastructure — what EXISTS

| Layer | Status | Detail |
|---|---|---|
| **FX price feeds** | ✅ **Chainlink mainnet** | `EUR/USD`, `GBP/USD`, `JPY/USD`, `CHF/USD`, `CAD/USD` |
| **Commodity feeds** | ✅ **Chainlink mainnet** | **`XAU/USD` (gold)**, **`XAG/USD` (silver)** |
| **NAV oracle** | ✅ Chainlink mainnet | `BTCPLUS_NAV`; Centrifuge ships its own `NAVManager 0x493b6C8ccC7BfD43c5a20C4F2C648701f74E9130` |
| **Proof-of-Reserve** | ✅ Chainlink mainnet | `OPENEDEN_PRISM_RESERVES` feed |
| **RWA NAV feeds (RedStone)** | ✅ mainnet | `muBOND_USD_FUNDAMENTAL`, `AZND_USD_FUNDAMENTAL` |
| **MEV-aware oracle (Chainlink SVR)** | ✅ mainnet | SVR variants of BTC, ETH, MON, USDC, cbBTC, USDT0, AUSD, and LST feeds — recaptures oracle-update MEV for protocols |
| **Transfer restriction / compliance hooks** | ✅ mainnet | Centrifuge `FreezeOnlyHook`, `RedemptionRestrictionsHook`, `FullRestrictionsHook` — permissioned-transfer machinery is live |
| **Cross-chain RWA messaging** | ✅ mainnet | Centrifuge `LayerZeroAdapter` + `ChainlinkAdapter`; CCIP `TokenAdminRegistry`, `TokenPoolFactory`, `RMN`, `MonadToEthOnRamp`, `EthToMonadOffRamp` |
| **Institutional custody** | ✅ mainnet | **Fireblocks, BitGo, Anchorage Digital, Coinbase Custody, HexTrust, zerohash, Cubist, Utila, Fordefi** |
| **Compliance / risk analytics** | ✅ mainnet | **Chainalysis (incl. Hexagate), TRM Labs, Elliptic, Blockaid, zeroShadow, Philidor** |
| **Stablecoin issuance-as-a-service** | ✅ mainnet | **Brale** — dedicated Monad guide at `docs.monad.xyz/guides/brale`; M0 Portal live (M, wM, mUSD) |
| **Payment orchestration** | ✅ mainnet | Brale, Bridge (Stripe), Checker, Mesh, zerohash |
| **Fiat on/off ramps** | ✅ mainnet | 35+ providers incl. MoonPay, Transak, Banxa, Ramp, Coinbase Onramp, Onramper, Halliday, Mercuryo, Topper. **Switch** explicitly settles "USDC and USDT0 on Monad" in EUR/GBP/NGN/KES/GHS/INR |
| **Institutional yield vault infra** | ✅ mainnet | Veda, Lagoon, Upshift, Blend (compliance-first), Pods, Vaults.fyi, Yield.xyz |

## 6.5 RWA infrastructure — what does NOT exist

| Missing | Detail |
|---|---|
| **Tokenised equities** | ❌ **No Ondo Global Markets, no Backed xStocks, no Dinari, no Swarm on Monad.** OBSDN and Pingu offer *synthetic* equity **perps**, not spot tokenised stock |
| **Ondo (USDY / OUSG)** | ❌ Not in the token-list, not in the protocols registry |
| **Superstate, Franklin Templeton BENJI, BlackRock BUIDL, OpenEden TBILL, Spiko** | ❌ None deployed. (Chainlink carries an OpenEden *reserves* feed, but the TBILL token itself is absent) |
| **Backed Finance bTokens** | ❌ Absent |
| **Equity / stock price feeds** | ❌ No Chainlink equity feeds on Monad. Pyth *can* serve equities via pull, but no mainnet equity integration is documented |
| **Interest-rate / credit benchmark feeds** | ❌ No SOFR, ESTR, or credit-spread feeds |
| **ERC-3643 / T-REX permissioned token standard** | ❌ Not in the registry. Centrifuge's own hooks are the only compliance-transfer mechanism |
| **Chainlink ACE (Automated Compliance Engine)** | ❌ Not deployed |
| **Securitize, Tokeny** (transfer agents) | ❌ Absent |
| **Goldfinch, Credix, Huma, Tren** (private credit) | ❌ Absent. Maple (via syrupUSDC) and Travessia are the only private-credit presences |
| **KYC/identity primitives** | ❌ No Sumsub / Persona / Coinbase Verifications / Privado / zkPass on-chain. Only **Primus zkTLS** (rule-based distribution) and **Unlink** (ZK private accounts) exist |
| **On-chain identity registry for RWA** | ❌ Only Nad Name Service and AllDomains (naming, not KYC) |

**The RWA gap on Monad is the compliance/identity layer and tokenised equities — not assets, custody, oracles, or rails.**

---

# 7. Infrastructure availability

Legend: ✅ supported · ❌ not supported · ❓ unknown/unconfirmed · ⌛ in progress.
Primary source: `docs.monad.xyz/tooling-and-infra/*` (the Foundation's own maintained matrix), fetched 2026-08-05.

## 7.1 RPC providers

| Provider | Mainnet | Testnet | Notes |
|---|---|---|---|
| Alchemy | ✅ | ✅ | Powers `rpc1.monad.xyz`. **`debug_` and `trace_` disabled** |
| QuickNode | ✅ | ✅ | Powers `rpc.monad.xyz` |
| Ankr | ✅ | ✅ | Powers `rpc3.monad.xyz`, `debug_` disabled. Testnet: no archive |
| Goldsky Edge | ✅ | — | Powers `rpc2.monad.xyz`, **historical state supported** |
| Monad Foundation (MF) | ✅ | ✅ | `rpc-mainnet.monadinfra.com`, **historical state supported** |
| Blockdaemon, BlockPI, Chainstack, dRPC, Dwellir, GetBlock, OnFinality, Spectrum, Tatum, thirdweb, Validation Cloud | ✅ | ✅ | |
| Triton One | ✅ | ❌ | mainnet only |
| Envio HyperRPC | ✅ | ✅ | Read-only, subset of methods, **10,000-block lookback** |
| **Infura** | ❌ | ❌ | **Not listed. No Monad support** |

**Public endpoint rate limits (mainnet):**

| Endpoint | Provider | Rate limit | Batch limit |
|---|---|---|---|
| `rpc.monad.xyz` | QuickNode | **25 rps** | 100 |
| `rpc1.monad.xyz` | Alchemy | **15 rps** | 100 |
| `rpc2.monad.xyz` | Goldsky | **300 / 10 s** | 10 |
| `rpc3.monad.xyz` | Ankr | **300 / 10 s** | 10 |
| `rpc-mainnet.monadinfra.com` | MF | **20 rps** | **1 (no batching)** |

Testnet: QuickNode 50 rps (25 rps for `eth_call`/`eth_estimateGas`), Ankr 300/10s + 12,000/10min, MF 20 rps no batching. WebSockets available on all mainnet endpoints (`wss://`).

**The public endpoints are not production-grade** (15–30 rps). A serious product needs a paid provider.

## 7.2 Indexers — frameworks

| Provider | Mainnet | Testnet | Language | Notes |
|---|---|---|---|---|
| **Envio HyperIndex/HyperSync** | ✅ | ✅ | TS/JS/ReScript | WebSocket subs, on+offchain data |
| **The Graph** | ✅ | ✅ | AssemblyScript | Decentralised network supported; network id `monad-mainnet` |
| **Goldsky** | ✅ | ✅ | AssemblyScript/SQL/TS | Subgraphs + Mirror (Postgres sink) + Turbo |
| **SQD / Subsquid** | ✅ | ✅ | TypeScript | Partially decentralised |
| **SubQuery** | ✅ | ✅ | TypeScript | Decentralised hosted |
| **Ghost (GhostGraph)** | ✅ | ✅ | **Solidity** | |
| **Ormi** | ✅ | ✅ | AssemblyScript | Sub-second subgraphs |
| **Sentio** | ✅ | ❌ | TS/JS | mainnet only |
| **StreamingFast / Substreams** | ✅ | ❌ | Rust | gRPC streaming, 20+ sinks. mainnet only |

## 7.3 Indexers — common/prebuilt data

| Provider | Mainnet | Testnet | Access |
|---|---|---|---|
| Allium | ✅ | ✅ | API + Kafka/PubSub/SNS streams |
| **Dune Sim** | ✅ | ✅ | API |
| GoldRush (Covalent) | ✅ | ✅ | API |
| Goldsky | ✅ | ✅ | API + streaming |
| **Moralis** | ✅ | **❌** | API — **mainnet only** |
| QuickNode Streams | ✅ | ✅ | Webhooks, S3, Postgres |
| thirdweb Insight | ✅ | ✅ | REST, chain id 143/10143 |
| Zerion | ✅ | ✅ | API + webhooks |
| Codex, Mobula, SonarX, SQD | ✅ | ✅ | |
| Birdeye Data Services, Rarible (NFT) | ✅ | — | mainnet only |
| Sequence Indexer | ❓ | ✅ | mainnet unconfirmed |

**Native alternative — Execution Events.** Monad ships a first-party **C and Rust SDK** streaming execution events from a shared-memory "event ring" on a local node, bypassing JSON-RPC entirely. Local clone at `monad/monode`. This is the lowest-latency data path and has no Ethereum equivalent.

**Dune:** ✅ mainnet and testnet (analytics section).
**Flipside:** ✅ mainnet and testnet.

## 7.4 Oracles

| Provider | Mainnet | Testnet | Type | Notes |
|---|---|---|---|---|
| **Chainlink** | ✅ | ✅ | Push (Data Feeds) + Pull (Data Streams) | **197 contracts.** ~45 price pairs, FX, gold/silver, LST rates, **SVR** MEV-recapture feeds, NAV + PoR, full **CCIP** stack |
| **Pyth** | ✅ | ✅ | Pull + Entropy VRF | Mainnet `PriceFeed 0x2880aB155794e7179c9eE2e38200202908C17B43`, `Entropy 0xD458261E832415CFd3BAE5E416FdF3230ce6F134`. MON/USD feed id `0x3149…6cd1`, graduated from beta |
| **RedStone** | ✅ | ✅ | Push + Pull | 27 feeds, heavy on LST/LRT "FUNDAMENTAL" rates + RWA NAV |
| **Chronicle** | ✅ | ✅ | Push + custom | 29 feeds, Schnorr-based (60–80% less gas/update), 90+ feeds available incl. RWA |
| **Stork** | ✅ | ✅ | Push + Pull | 355+ feeds, sub-second |
| **Supra** | ✅ | ✅ | Push + Pull + dVRF | |
| **Switchboard** | ✅ | ✅ | Pull + VRF | Mainnet `0xB7F03eee7B9F56347e32cC71DaD65B303D5a0E67`. Permissionless feed creation, Surge sub-10ms |
| **Gelato VRF** | **❌** | ✅ | VRF | **Testnet only** |
| **eOracle** | ⚠️ **INACTIVE** | — | | Registry note: *"Deployed on Monad mainnet but inactive since 2026-01-15 — no on-chain feed updates since then"* |
| Band, Orochi | listed in registry | | | Not in the docs oracle matrix; treat as unverified |
| **API3** | ❌ | ❌ | | Absent |

**VRF on mainnet:** Pyth Entropy, Supra dVRF, Switchboard. **Chainlink VRF is not listed for Monad. Gelato VRF is testnet-only.**

## 7.5 Account abstraction & smart accounts

| Provider | Mainnet | Testnet | Services |
|---|---|---|---|
| **Pimlico** | ✅ | ✅ | Bundler + Paymaster + permissionless.js |
| **ZeroDev** | ✅ | ✅ | Meta-AA infra, smart accounts, session keys |
| **Alchemy Account Kit** | ✅ | ✅ | Gas Manager + Bundler + smart wallets |
| **Biconomy** | ✅ | ✅ | Nexus smart account, MEE orchestration |
| **thirdweb** | ✅ | ✅ | Bundler + Paymaster |
| **Sequence** | ✅ | ✅ | Relayer: gasless, batched, parallelised |
| **MetaMask Smart Accounts Kit** | ✅ | ✅ | 4337 **and** 7702 |
| **FastLane** | **❓** | ✅ | Mainnet status marked unknown in docs |
| **Gelato** (paymaster/bundler) | **❌** | ✅ | **Testnet only** |
| **Openfort** | **❌** | ✅ | **Testnet only** |

**ERC-4337 EntryPoints all deployed on mainnet:** v0.6 `0x5FF137D4b0FDCD49DcA30c7CF57E578a026d2789`, v0.7 `0x0000000071727De22E5E9d8BAf0edAc6f37da032`, **v0.8 `0x4337084d9e255fF0702461CF8895cE9E3b5Ff108`**.
**EIP-7702 supported** (tx type 4) with the two Monad-specific restrictions in §3.6.
**UserOp explorer:** JiffyScan ✅ (`jiffyscan.xyz/?network=monad`).

## 7.6 Embedded wallets / WaaS

All ✅ on **both** mainnet and testnet: **Privy** (TEE+SSS), **Turnkey** (TEE), **Dynamic** (TEE/TSS-MPC), **Para** (MPC+DKG), **Coinbase CDP**, **Crossmint**, **Cubist** (HSM+TEE), **Fordefi** (MPC), **MetaMask Embedded** (MPC-SSS/TSS), **Openfort**, **Portal** (TSS-MPC), **Privy**, **Reown/AppKit**, **Sequence**, **thirdweb**, **Alchemy**, and **Mera** — Category Labs' own passkey wallet (WebAuthn PRF-derived BIP-44 EOAs, no seed phrase; guide at `docs.monad.xyz/guides/mera`).

Monad ships **7 first-party app templates** (Next.js + Privy/thirdweb/0x, React Native + Privy/Pimlico sponsored tx, Farcaster Mini Apps).

## 7.7 Wallets

| Wallet | Mainnet | Testnet |
|---|---|---|
| **MetaMask** | ✅ | ✅ |
| **Rabby** | ✅ | ✅ |
| **OKX Wallet** | ✅ | ✅ |
| **Backpack** | ✅ | ✅ |
| **Trust, Bitget, Coin98, imToken, SafePal, Uniswap Wallet, Zerion** | ✅ | ✅ |
| **Rainbow, Binance Wallet, Exodus, Keplr, Ambire, Infinex** | ✅ | ❌ (mainnet only) |
| **Phantom** | **not listed** | **not listed** |
| **Ledger** (hardware) | ✅ | **❌** |
| SafePal, Tangem (hardware) | ✅ | ✅ |
| D'Cent (hardware) | ❌ | ✅ |
| **Safe (multisig)** | ✅ **v1.3.0, v1.4.1 + EIP-155 variants, 30 contracts** | ✅ |
| Institutional: Cubist, **Porto by Anchorage**, Utila | ✅ | — |

**Phantom is not in the Monad docs wallet matrix.** Treat Phantom support as unconfirmed.
**Ledger works on mainnet but NOT testnet** — an easy trap when testing hardware flows.
Clear-signing (ERC-7730) guide exists at `docs.monad.xyz/guides/clear-signing`.

## 7.8 Bridges & interoperability — 30+ on mainnet

| Provider | Mainnet | Testnet | Type |
|---|---|---|---|
| **Circle CCTP (v2)** | ✅ | ✅ | Native USDC — **Monad is a supported CCTP domain** |
| **LayerZero** | ✅ | ✅ | AMB + OFT — most-used token bridge on Monad |
| **Wormhole / Portal** | ✅ | — | AMB + NTT |
| **Chainlink CCIP** | ✅ | — | AMB + token bridge, full stack incl. RMN |
| **Hyperlane** | ✅ | — | AMB + Warp Routes |
| **Axelar** | ✅ | — | AMB + token bridge |
| **Across, deBridge, Stargate, Relay, Squid, Socket, Polymer, Mayan, Garden (BTC), Gas.zip, Li.Fi, Bungee, Jumper, Rango, Orbiter, DZap, Trails, Trustware, Particle, Flashnet** | ✅ | — | various |
| Garden | ✅ | ✅ | BTC bridge |

**Bridge routes actually used** (from token-list `bridgeInfo`): LayerZero OFT (most), Chainlink CCIP, Wormhole NTT, Circle CCTP, M0 Portal, Hyperlane Warp Route.
**Testnet bridging is nearly non-existent — only Garden and LayerZero.**

## 7.9 Agentic payments (Monad-native)

| Service | Protocol | Mainnet | Detail |
|---|---|---|---|
| **Monad x402 Facilitator** | x402 | ✅ | `https://x402-facilitator.molandak.org`; guide at `docs.monad.xyz/guides/x402`. Local clones: `monad/x402-rs`, `monad/x402-workshop` |
| **MPP SDK** | MPP | ✅ | npm `@monad-crypto/mpp` |
| **ERC-8004 Trustless Agents** | ERC-8004 | ✅ | Canonical multi-chain registries, guide at `docs.monad.xyz/guides/erc-8004` |

## 7.10 Dev tooling

| Tool | Status |
|---|---|
| **Foundry** | ✅ + **Monad Foundry** fork with `--fork-url` for Monad mainnet/testnet and a local Monad node |
| **Hardhat** | ✅ v2 and **v3** (local clone `monad/hardhat3-monad`) |
| **viem / wagmi / ethers** | ✅ chain definitions shipped |
| **Remix** | ✅ dedicated guide |
| **Scaffold-ETH** | ✅ (`monad/scaffold-monad-foundry`) |
| **Monad Solonet** | ✅ single-node local network (`monad/monad-solonet`) — the "anvil" of Monad |
| **monad-std** | ✅ Solidity standard library for Monad (staking/reserve precompile bindings) |
| **monad-ts** | ✅ first-party TypeScript SDK |
| **alloy-monad-evm** | ✅ Rust/Alloy Monad EVM types |
| **Monad MCP server** | ✅ guide at `docs.monad.xyz/guides/monad-mcp` |
| **Tenderly** | ✅ explorer, debugger, simulation, virtual testnets |
| **BlockSec Phalcon** | ✅ mainnet + testnet |
| **Contract verification** | ✅ **Sourcify** via `https://sourcify-api-monad.blockvision.org` **and** **Etherscan API** via `https://api.monadscan.com/api` — both foundry and hardhat guides exist |
| **Gelato** (automation/relay) | ⚠️ VRF and paymaster are **testnet-only**; automation status unconfirmed for mainnet |
| **OpenZeppelin Defender** | ❌ not listed |
| **Chainlink Automation** | ❌ not listed for Monad |

## 7.11 CEX support

MON trades on **Coinbase Exchange, OKX, Bybit, HTX, BitMart, LBank, Hotcoin** and on-chain via Uniswap V4 (CoinGecko tickers, 2026-08-05). Which of these support **deposits/withdrawals over the Monad network** (as opposed to trading MON) is **not verifiable from the sources available** — the docs do not publish a CEX network-support matrix. **Flagged as unverified.**

## 7.12 Privacy — nearly empty

| Provider | Mainnet | Testnet |
|---|---|---|
| **Unlink** | ✅ | ✅ | ZK private accounts: deposit/transfer/withdraw/execute |
| Primus (zkTLS distribution) | ✅ registry | — |
| AnomaPay | ✅ registry | — |
| Ghost Protocol | registry, **$0 TVL** | — |

**Exactly one privacy provider is in the official docs matrix.** No Railgun, no Aztec, no FHE (Fhenix/Inco/Zama), no confidential-token standard.

---

# 8. Hard limits — consolidated

## 8.1 Protocol constants

| Limit | Value | Source |
|---|---|---|
| Block time | **300 ms** (min) | MIP-12, measured 301.5 ms |
| Full finality | **600 ms** (2 blocks) | MonadBFT docs |
| Execution lag `D` | **3 blocks (900 ms)** | async-execution docs |
| **Block gas limit** | **150,000,000** | MIP-12, **live-verified** |
| **Per-transaction gas limit** | **30,000,000** | MIP-2 |
| **Transactions per block** | **3,750** | MIP-12 |
| **Block byte limit** | **1,500,000 bytes** | MIP-12 |
| Base fee floor | **100 gwei** | gas-pricing docs, live-verified |
| **Max contract code size** | **131,072 B (128 KB)** | MIP-2 |
| **Max initcode size** | **262,144 B (256 KB)** | MIP-2 |
| **Max memory per tx** | **8 MB (8,388,608 B)**, cumulative across call frames | MIP-3 |
| Cost to reach 8 MB memory | 131,072 gas | MIP-3 |
| **Account reserve balance** | **10 MON** | reserve-balance docs |
| Emptying-tx window `k` | 3 blocks | reserve-balance docs |
| Leaders forwarded to `N` | 3 | local-mempool docs |
| Re-send attempts `K` | 3 | local-mempool docs |
| Active validator set | **200** | staking docs |
| Min validator total stake | 10,000,000 MON | staking docs |
| Block reward | 18 MON | MIP-12 |
| Epoch | 50,000 blocks | staking docs |
| **Historical state depth** | **~40,000 blocks (~3.3 h)** on 2 TB SSD | historical-data docs |

## 8.2 Capability gaps

| Gap | Impact |
|---|---|
| **No EIP-4844 blobs (tx type 3)** | No cheap DA. Header fields exist but are always 0 |
| **No global mempool** | No mempool observation, no `txpool` semantics, no public-mempool MEV |
| **No arbitrary historical state** | ~3.3 h lookback. Snapshots/point-in-time reads must be event-derived |
| **No slashing** | Validator misbehaviour is logged, not economically punished |
| **Cloud nodes unsupported** | Bare metal required; you cannot run a validator on EC2 |
| **Delegated EOAs cannot `CREATE`/`CREATE2`** | Breaks 7702 factory patterns |
| **Delegated EOAs need ≥10 MON** | Small accounts cannot use 7702 transfers at all |
| **Public RPC ≤ 25 rps** | Not production-viable without a paid provider |
| **`debug_`/`trace_` disabled on Alchemy + Ankr public endpoints** | Use QuickNode/MF endpoints for tracing |
| **Envio HyperRPC 10,000-block lookback** | ~50 min of history |
| **eOracle inactive since 2026-01-15** | Deployed ≠ working. Verify feed liveness before integrating |
| **Gelato VRF, Gelato paymaster, Openfort AA: testnet only** | Mainnet AA choice is narrower than testnet |
| **Ledger unsupported on testnet** | Hardware-wallet flows can't be tested pre-mainnet |
| **Moralis: mainnet only** | Testnet indexing needs a different provider |
| **Testnet wiped 2025-12-16** | No long-lived testnet history |

## 8.3 Known instability / operational risk

- **No incidents, outages or chain halts are documented** in the Monad release notes or changelog. I found no evidence of a mainnet halt.
- The chain has shipped **13 mainnet releases** (v0.12.2 → v0.15.2) in ~9 months. Two consensus-breaking hard forks (`MONAD_EIGHT`, `MONAD_NINE`) plus a block-parameter fork (MIP-12) in that window. **Parameters change often** — the 400→300 ms and 200M→150M gas changes landed only 2 weeks before this report.
- **Documentation lags the chain.** Two confirmed stale values (block gas limit, epoch duration). Always verify chain parameters against the live RPC.
- MIP-9 (validator set 200→300) and MIP-8 (page-ified storage) are **Draft** but partially referenced in shipped releases — MIP status in the repo is not a reliable indicator of what is live.

---

# 9. Monad Foundation

## 9.1 Entities

| Entity | Role |
|---|---|
| **Monad Foundation** | Ecosystem, grants, programmes, comms. Jobs at `jobs.ashbyhq.com/monad.foundation`. YouTube `@MonadFoundation` |
| **Category Labs** (formerly Monad Labs) | Core engineering. Authors most MIPs. Owns the client repos: `github.com/category-labs/monad-bft` (consensus), `github.com/category-labs/monad` (execution). Also ships **Mera** wallet (`mera.category.xyz`) and research (`category-labs.github.io/category-research`) |
| **`monad-crypto`** GitHub org | Protocol/token registries, MIPs, SDKs |
| **`monad-developers`** GitHub org | Developer-facing examples and tooling |

## 9.2 Funding

| Round | Date | Amount | Lead | Valuation |
|---|---|---|---|---|
| Seed | **Feb 2023** | **$19M** | **Dragonfly Capital** | — |
| Series A | **April 2024** | **$225M** | **Paradigm** | **$3B** |

**Investors named:** Paradigm, Dragonfly, Electric Capital, Greenoaks, Coinbase Ventures, Galaxy Digital, Animoca Brands, eGirl Capital, and angels including **Naval Ravikant**.
*(CoinGecko portfolio tags independently corroborate Paradigm, Coinbase Ventures, Galaxy Digital, Animoca Brands, eGirl Capital.)*

⚠️ **Confidence note:** funding figures come from CoinGecko's profile page, not a primary Paradigm/Monad announcement — direct web search was unavailable during this research. The $19M/Feb-2023 and $225M/Apr-2024/$3B figures are widely reported and internally consistent, but should be re-verified against a primary source before being cited externally.

## 9.3 MON token (CoinGecko, 2026-08-05)

| Metric | Value |
|---|---|
| Price | **$0.02069** |
| Market cap | **$244,631,144** |
| **FDV** | **$2,082,861,345** |
| Circulating supply | **11,825,165,000 MON** (11.7%) |
| Total supply | **100,682,925,000 MON** |
| Max supply | **Uncapped** (18 MON/block inflation) |
| Market cap rank | **#142** |
| 24h volume | $13,421,244 |
| **ATH** | **$0.04882901 on 2025-11-26** |
| **ATL** | **$0.01636691 on 2026-02-05** |
| From ATH | **−57.6%** |

**~88% of supply is still locked.** FDV/market-cap ratio is 8.5×. Emissions are perpetual and uncapped.

## 9.4 Programmes

| Programme | URL | Status |
|---|---|---|
| **DeltaV** — founder hub, the current front door for funding & ecosystem support | `deltav.monad.xyz` | ✅ **Active** — successor to Momentum |
| **Mach Accelerator** | `mach.accelerator.monad.xyz` | Listed on site; **domain did not resolve during research** — status unverified |
| **Monad Madness** — pitch competition/accelerator | `madness.monad.xyz` | Listed; page unreachable during research |
| **Monad Momentum** | `momentum.monad.xyz` | ❌ **CONCLUDED.** "Applications are closed." Redirects teams to DeltaV |
| **evm/accathon** — inaugural hackathon | `hackathon.monad.xyz` | ❌ **Concluded** (Feb 24 – Mar 12, ETHDenver). >$100k pool: $20k/$12k/$8k + $5k infra credits each; up to $30k milestone funding per team; NYC Builder Residency for top 5. 50+ judges from Paradigm, Dragonfly, Pantera, Framework. 25+ sponsors |
| **Monad Blitz** — in-person hackathon series | via `monad.xyz/events` | Cities listed: **Jakarta, London, Bangalore, NYC** |
| **Validator Delegation Program (VDP)** | `docs.monad.xyz/node-ops/validator-delegation-program` | ✅ Active — Foundation delegates stake to validators; has an explicit **MEV policy** |

**Explicit build priorities** (evm/accathon tracks): **AI, DeFi, NFTs & Gaming, Tooling, Consumer & Social**. Notably, **RWA is not a named track** despite being ~19% of chain TVL.

**Community channels:** X `@monad`, `@monad_eco`, `@monad_dev` (DevNads), `@pipeline_xyz`; Discord `discord.gg/monad` + `discord.gg/monaddev`; Telegram `@monad_xyz` + `@monad_devs`; research forum `forum.monad.xyz`; newsletter `news.monad.xyz`; subreddit r/Monad; ecosystem jobs `eco-jobs.monad.xyz`.

⚠️ **Not verifiable in this research:** current grant sizes, grant application URL, ecosystem-fund size, Discord/X follower counts, Monad Madness cohort winners, and individual statements by Keone Hon / James Hunsaker / Eunice Giarta. Web search was exhausted and the relevant pages were unreachable or JS-gated. **These are open items.**

---

# 10. WHAT MONAD CAN DO TODAY vs WHAT IT CANNOT

## ✅ WHAT MONAD CAN DO TODAY — verified

**Chain**
- Produce blocks every **300 ms** with **600 ms full finality**. Measured, not claimed.
- Execute **any unmodified Solidity/Vyper/Yul/Huff contract** with byte-identical results to Ethereum. Full Fusaka-level EVM.
- Handle **up to 3,750 transactions per block / 12,500 TPS** as a hard protocol ceiling; ~10,000 TPS of ERC-20-weight transactions; ~3,300 TPS of swap-weight transactions.
- Run contracts up to **128 KB** and allocate up to **8 MB of memory** per transaction — both far beyond Ethereum.
- Verify **P256/WebAuthn passkey signatures natively** at precompile `0x0100`. Passkey-first UX needs no custom verifier.
- Support **EIP-7702** (type 4), **all three ERC-4337 EntryPoints (v0.6/0.7/0.8)**, and **Safe multisig** (v1.3.0 + v1.4.1).
- Offer **`eth_sendRawTransactionSync`** — submit-and-get-receipt in one call, which only makes sense on a sub-second chain.
- Stream **execution events off a local node via a first-party C/Rust SDK**, bypassing JSON-RPC.

**Money & assets**
- Hold **$854.6M TVL — the #10 chain in the world**, ahead of Polygon and Avalanche.
- Settle **$243.9M of native Circle USDC** via **full CCTP v2**. Not bridged. Not a wrapper.
- Support **$597.7M of stablecoins** across USDC, AUSD ($128M), USDT0 ($90M), USDe/sUSDe, M0/MetaMask USD, and a **five-currency Mento FX suite** (USD/EUR/GBP/JPY/CHF).
- Carry **~$162M of real-world assets**: Valos ($110M), AFI ($50M), Midas ($21.9M), Centrifuge ($15.1M), Tether Gold ($14.8M) — plus **191.8M syrupUSDC** from Maple verified on-chain.
- Price **FX (EUR/GBP/JPY/CHF/CAD)** and **commodities (XAU gold, XAG silver)** via Chainlink on mainnet.
- Provide **NAV oracles, Proof-of-Reserve feeds, and MEV-recapture (SVR) oracles** on mainnet.
- Enforce **permissioned/restricted token transfers** today via Centrifuge's Freeze / RedemptionRestrictions / FullRestrictions hooks.
- Custody institutionally through **Fireblocks, BitGo, Anchorage, Coinbase Custody, HexTrust, zerohash, Utila, Fordefi**.
- Screen for compliance with **Chainalysis, TRM Labs, Elliptic, Blockaid**.
- On-ramp fiat through **35+ providers**, including local rails settling directly into USDC/USDT0 on Monad (EUR, GBP, NGN, KES, GHS, INR).
- Issue a custom stablecoin through **Brale**, with a Monad-specific guide in the official docs.

**Ecosystem**
- Draw on **175 registered mainnet protocols**, including **Aave V3 ($305M), Euler V2 ($220M), Pendle ($154M), Morpho ($147M), Uniswap V4, Curve, Balancer, PancakeSwap**.
- Route trades through **$1.30B of 30-day DEX volume**, three on-chain CLOBs (Kuru, Clober, Hanji), and native aggregators (Monorail, Mace).
- Use **7 oracle networks**, **9 indexing frameworks** (incl. The Graph, Envio, Goldsky, Substreams), **16 RPC providers**, **30+ bridges**, **17 embedded-wallet providers**, and **7 AA providers** — all on mainnet.
- Build agentic payments natively: **x402 facilitator, MPP SDK, ERC-8004 registries** all live on mainnet.
- Verify contracts through **both Sourcify and an Etherscan-compatible API**.

## ❌ WHAT MONAD CANNOT DO — verified

**Protocol-level impossibilities**
- **Cannot post blob data.** EIP-4844 / tx type 3 is unsupported. No cheap DA layer, no rollup-style blob posting.
- **Cannot observe a global mempool.** There is none. Mempool-watching bots, public-mempool MEV, and `txpool`-based tooling do not work.
- **Cannot read arbitrary historical state.** ~**40,000 blocks / ~3.3 hours**. No historical balance lookups, no point-in-time state reconstruction, no retroactive state-based snapshots. Events are the only durable record.
- **Cannot `CREATE`/`CREATE2` from an EIP-7702-delegated EOA.** Factory-from-delegated-EOA patterns are forbidden.
- **Cannot let an account go below 10 MON** while delegated, or transact more than once per ~3 blocks while below 10 MON.
- **Cannot slash a malicious validator.** No automated in-protocol slashing exists.
- **Cannot run a validator in the cloud.** Bare metal only; AWS/GCP/Azure explicitly unsupported.
- **Cannot exceed 30M gas in one transaction**, 8 MB of memory, or 128 KB of contract code.

**Economics that will surprise you**
- **Cannot pay only for gas used.** You are charged **`gas_limit × price`**. Ethereum-standard estimation padding directly burns user funds.
- **Cannot rely on cheap cold storage.** Cold `SLOAD` is **8,100 gas (3.9× Ethereum)**; cold account access **10,100 (3.9×)**.
- **Cannot do cheap on-chain pairing/ZK.** `ecPairing` and `ecMul` are **5×** Ethereum; `point_eval` **4×**; `ecRecover` **2×**.
- **Cannot assume inclusion means success.** Deferred execution + reserve balance mean transactions are routinely included and then revert.
- **Cannot spend from a newly funded account immediately.** Wait for the receipt, then ~1.2 s more.

**Ecosystem absences — do not assume these exist**
- **No tokenised equities.** No Ondo Global Markets, Backed xStocks, Dinari, or Swarm. Only synthetic equity *perps* (OBSDN, Pingu).
- **No tokenised treasuries from the majors.** No Ondo USDY/OUSG, no BlackRock BUIDL, no Franklin Templeton BENJI, no Superstate, no OpenEden TBILL, no Spiko, no Backed bTokens.
- **No ERC-3643/T-REX, no Chainlink ACE, no Securitize, no Tokeny.** The compliance-token standard layer is missing; Centrifuge's hooks are the only mechanism.
- **No on-chain KYC/identity primitives.** No Sumsub, Persona, Coinbase Verifications, Privado, or zkPass. Only Primus zkTLS and Unlink.
- **Almost no privacy stack.** Exactly one provider (Unlink) in the official matrix. No Railgun, Aztec, or FHE.
- **No Ambient. No Fantasy.** Neither is on Monad — both refuted against the official registry and DefiLlama.
- **Timeswap, Purps, Bean Exchange are effectively dead** — contracts deployed, ~$0 activity (Bean: $34/24h volume).
- **Four of six Etherfuse tokens (USTRY, EUROB, GILTS, TESOURO) have zero supply.** Deployments, not markets.
- **eOracle is deployed but has not updated a feed since 2026-01-15.**
- **No Infura.** No Chainlink VRF. No Chainlink Automation. No OpenZeppelin Defender.
- **Gelato VRF/paymaster and Openfort AA are testnet-only.** FastLane's mainnet AA status is marked unknown by the Foundation itself.
- **No credit, interest-rate, or equity price feeds.** No SOFR/ESTR/credit spreads.

**Reality checks on the marketing**
- **10,000 TPS is headroom, not throughput.** Measured sustained load is **~44 TPS at 6.5% gas utilisation**. Nothing on Monad has ever been throughput-constrained. Building "because Monad is fast" solves a problem no live Monad app currently has.
- **Kuru, the flagship Monad-native orderbook, reports $1.3M TVL and zero DEX volume on DefiLlama.** The largest venues by volume are Uniswap V4, Pendle, and Uniswap V3 — all forks/deployments of Ethereum incumbents.
- **The chain's TVL is dominated by Ethereum incumbents**: Aave, Euler, Pendle, Morpho are the top 4 and together hold ~$825M of the $855M. Monad-native protocols hold a small minority — Valos ($110M) and Curvance ($96M) are the only two above $20M.
- **~$278M and ~$168M of the "TVL" (K3 Capital, Hyperithm) are risk-curator vaults that double-count** the Euler/Morpho/Aave TVL beneath them.
- **MON is −57.6% from its ATH, ranked #142, with 88% of supply locked and uncapped inflation.**
- **The docs are unreliable on chain parameters.** Two stale values found (200M gas limit, 5.5h epoch). Verify everything against the live RPC.

## The single most important thing to remember

Monad is a **fast, faithful, well-provisioned EVM with unusually deep RWA and stablecoin rails for its age — and almost no users.** The technology is real and the infrastructure is genuinely production-grade. The four things that will actually break your plans are: **gas charged on the limit**, **the 10 MON reserve balance**, **~3.3 hours of historical state**, and **no global mempool**. Everything else ports.

---

## Appendix A — Canonical mainnet addresses

| Contract | Address |
|---|---|
| Wrapped MON (WMON) | `0x3bd359C1119dA7Da1D913D1C4D2B7c461115433A` |
| Multicall3 | `0xcA11bde05977b3631167028862bE2a173976CA11` |
| Permit2 | `0x000000000022d473030f116ddee9f6b43ac78ba3` |
| ERC-4337 EntryPoint v0.6 | `0x5FF137D4b0FDCD49DcA30c7CF57E578a026d2789` |
| ERC-4337 EntryPoint v0.7 | `0x0000000071727De22E5E9d8BAf0edAc6f37da032` |
| ERC-4337 EntryPoint v0.8 | `0x4337084d9e255fF0702461CF8895cE9E3b5Ff108` |
| Create2Deployer | `0x13b0D85CcB8bf860b6b79AF3029fCA081AE9beF2` |
| Safe (GnosisSafe v1.3.0 eip155) | `0x69f4D1788e39c87893C980c06EdF4b7f686e2938` |
| Safe v1.4.1 | `0x41675C099F32341bf84BFc5382aF534df5C7461a` |
| Safe ProxyFactory v1.4.1 | `0x4e1DCf7AD4e460CfD30791CCC4F9c8a4f820ec67` |
| Pyth PriceFeed | `0x2880aB155794e7179c9eE2e38200202908C17B43` |
| Pyth Entropy | `0xD458261E832415CFd3BAE5E416FdF3230ce6F134` |
| Switchboard Oracle | `0xB7F03eee7B9F56347e32cC71DaD65B303D5a0E67` |
| Circle CCTP TokenMessengerV2 | `0x28b5a0e9C621a5BadaA536219b3a228C8168cf5d` |
| Circle CCTP MessageTransmitterV2 | `0x81D40F21F12A8F0E3252Bccb954D722d4c464B64` |
| P256 precompile | `0x0000000000000000000000000000000000000100` |
| Staking precompile | `0x0000000000000000000000000000000000001000` |
| Reserve balance precompile | `0x0000000000000000000000000000000000001001` |

## Appendix B — Primary sources

| Source | URL |
|---|---|
| Docs (full dump used) | `https://docs.monad.xyz/llms-full.txt` |
| Network info (mainnet) | `https://docs.monad.xyz/developer-essentials/network-information` |
| Differences vs Ethereum | `https://docs.monad.xyz/developer-essentials/differences` |
| Gas pricing ⚠️ *stale block gas limit* | `https://docs.monad.xyz/developer-essentials/gas-pricing` |
| Opcode pricing | `https://docs.monad.xyz/developer-essentials/opcode-pricing` |
| Precompiles | `https://docs.monad.xyz/developer-essentials/precompiles` |
| Reserve balance | `https://docs.monad.xyz/developer-essentials/reserve-balance` |
| Historical data | `https://docs.monad.xyz/developer-essentials/historical-data` |
| Local mempool | `https://docs.monad.xyz/monad-arch/consensus/local-mempool` |
| Asynchronous execution | `https://docs.monad.xyz/monad-arch/consensus/asynchronous-execution` |
| Staking constants | `https://docs.monad.xyz/monad-arch/consensus/staking` |
| Tooling & infra matrix | `https://docs.monad.xyz/tooling-and-infra/` |
| Release changelog | `https://docs.monad.xyz/developer-essentials/changelog/releases` |
| **Protocol registry** | `https://github.com/monad-crypto/protocols` |
| **Token list** | `https://github.com/monad-crypto/token-list` |
| **MIPs** | `https://mips.monad.xyz` / `https://github.com/monad-crypto/MIPs` |
| Consensus client | `https://github.com/category-labs/monad-bft` |
| Execution client | `https://github.com/category-labs/monad` |
| DefiLlama chain | `https://defillama.com/chain/Monad` · API `https://api.llama.fi/v2/chains` |
| Mainnet RPC (used for all live measurements) | `https://rpc.monad.xyz` |
| CoinGecko MON | `https://www.coingecko.com/en/coins/monad` |

## Appendix C — Open items (not verified in this pass)

Web search quota was exhausted mid-research; these could not be closed:

1. Grant programme details — current sizes, application URL, ecosystem-fund size.
2. Monad Madness cohorts and winners; Mach Accelerator terms (domain did not resolve).
3. Direct quotes/positions from Keone Hon, James Hunsaker, Eunice Giarta on what they want built.
4. Primary-source confirmation of the $19M and $225M rounds (currently CoinGecko-sourced).
5. MON token allocation breakdown and unlock schedule.
6. Token holder counts (all explorer APIs require keys — supplies were used instead, which are stronger).
7. Which CEXs support **deposits/withdrawals over the Monad network** vs merely trading MON.
8. Perps volume on Monad (DefiLlama exposes no derivatives endpoint for the chain).
9. Identity and backing of **Valos** — the largest RWA protocol on Monad, listed on DefiLlama only 2026-07-23, no public URL, no recorded audits. **Highest-priority open item.**
