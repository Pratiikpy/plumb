# Cleanverse + Monad — local research corpus

Everything cloned here on 2026-08-05 to support building on Cleanverse for the
**Cleanverse Build: Trusted Assets Hackathon** (Monad Foundation sponsored).

- Registration closes **Aug 7, 23:59 UTC** · Hacking **Aug 8–9** · Results **Aug 14**
- $16K USDC, two tracks: RWA (compliance embedded at issuance) and DeFi (identity-gated)
- Judging: CVI/CVA integration depth 30 · build quality 25 · concept 20 · UX/demo 15 · scalability 10

---

## The two API surfaces

This is the single most important thing to understand before writing code.

### 1. Skills API — open, no credentials, read-mostly

```
Sandbox     https://uatapi.cleanverse.com/api/skills
Production  https://api.cleanverse.com/api/skills
```

Verified live and unauthenticated on 2026-08-05. Envelope is `{code, message, data}`,
`0000` = success, `0001` = parameter error, `0002` = not found. `orgId` was dropped
from every endpoint on 2026-04-01.

| Endpoint | Method | Params |
|---|---|---|
| `query_chain_config` | GET | — |
| `get_magiclink` | POST | — |
| `query_apass` | POST | `chain`, `address`, `symbol?` |
| `query_user` | POST | `chain`, `symbol`, `address` |
| `query_deposit_address` | POST | `chain`, `address`, `symbol?` |
| `query_deposit_institutions` | POST | `chain`, `symbol` |
| `register_data` | POST | `chain`, `symbol`, `address` |

All params lowercase. Full spec: `official/clevrpay/skills/clevrpay/references/api-doc.md`.

### 2. Cooperate API — partner surface, credentials + payload encryption

```
Sandbox     https://uatapi.cleanverse.com/api/cooperate
Production  https://api.cleanverse.com/api/cooperate
```

This is where issuance and settlement live. It needs an **API ID** and **API Key**
we do not have yet — see `EMAIL-invitation-request.md`.

Auth scheme, reverse-engineered from two independent hackathon integrations
(`reference-impls/councilpay/src/lib/cleanverse/crypto.ts` and
`reference-impls/payzon-cleanverse-hackathon/frontend/api/_cleanverse/encryption.js`):

- Header `api-id: <CLEANVERSE_API_ID>`
- Sensitive request bodies wrapped as `{ "data": "<base64 ciphertext>" }`
- Cipher: **AES-256-CBC, PKCS7 padding, 16 zero bytes as IV**, key = base64-decoded API Key
- Responses may return `data` as ciphertext; decrypt with the same key

Endpoints observed in the wild:

```
/generate_apass          /verify_apass            /query_apass
/query_deposit_address   /query_deposit_atoken_list
/query_institution_whitelist   /query_institution_txs
/query_txs               /download_travel_rule    /update_status
/faucet
/atoken/launch           /atoken/launch_wrapped_atoken
/atoken/rules            /atoken/set_paused
/validator/rules         /validator/verify        /validator/is_register
```

`/atoken/launch` + `/atoken/rules` + `/validator/rules` are the RWA-track primitives.
`/verify_apass` + `/validator/verify` are the DeFi-track gate.

---

## Monad testnet — live config from `query_chain_config`

```
chain          monad
chainId        10143
native token   MON
explorer       https://testnet.monadvision.com/
gas sponsor    supported
```

| Contract | Address |
|---|---|
| A-Pass | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| WalletCore | `0xd3963796f41A502F7Aa256A8e91b4cAfe69fFf5E` |
| AccessCore | `0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC` |
| DepositGateway | `0x8e084646080a35347B2D053Dd72F550f12245c8B` |
| USDC | `0x534b2f3A21130d7a60830c2Df862319e593943A3` |
| aUSDC | `0xaC0893567D43C3E7e6e35a72803df05416C1f20D` |

~30 RWA A-Tokens are already deployed on Monad testnet (mXAUt0 gold, mCETES,
mEURW, MUBOND, LGCPROP1, ASSAYUSD, …) — all share the same AccessCore and gateway.

AccessCore ABI (only the externally useful part):
`withdraw(address aToken, uint256 amount, address recipient)`, emits
`Withdraw(aToken indexed, originToken indexed, uint256, recipient indexed, bytes32 data)`.
Full JSON: `official/clevrpay/skills/clevrpay/references/access_core.md`.

**Do not hardcode any of the above.** Read `query_chain_config` at runtime — the
official skill says live config wins over any static doc, and the static docs are
already wrong (see Discrepancies).

---

## Repos

### `official/`

| Repo | What it is |
|---|---|
| `clevrpay` | **The only official Cleanverse code on GitHub** (`github.com/cleanverseorg`). A Claude Skill containing the full Skills API spec, LLM tool schemas, AccessCore ABI, glossary, and the deposit/withdraw/transfer workflows. Install with `npx skills add cleanverseorg/clevrpay -g -y --skill '*'`. Start here. |

### `reference-impls/` — prior-round hackathon projects

Ranked by how much they teach.

| Repo | Why it matters |
|---|---|
| `payzon-cleanverse-hackathon` | Most complete. Full server-side Cleanverse gateway: encryption, rate limiting, validation, audit, and one route per endpoint. The template to copy for the Cooperate API. |
| `cordon` | Cleanest code. Typed TS client over the Skills API, published as `@usecordon/cleanverse`. Product: inbound compliance firewall for agent wallets, live on Monad. |
| `councilpay` | The clearest `generate_apass` / `atoken/launch` payload shapes anywhere, plus the AES-CBC helper. |
| `cleanmandate` | Rust. Verified payment mandates for AI agents, with a CCP pre-check + Travel Rule model. `docs/CLEANVERSE_INTEGRATION.md` is worth reading. |
| `cleanmandate-icohangar` | Same project under a second org — diff the two before assuming either is canonical. |
| `payhub` | Dispute/chargeback rail on Monad over A-Pass + CCP + Travel Rule. |
| `cx402` | x402 with Cleanverse compliance primitives, settled on Monad. Pairs with `monad/x402-rs`. |
| `compliance-router` | Real-time routing decisions derived from A-Pass tier data. |
| `verified-trade` | B2B marketplace: A-Pass identity + A-Token settlement. |
| `cleanverse-settlement-desk`, `Cleanverse-Hackathon`, `PayAgent` | Thinner, but useful for seeing the range of accepted submissions. |

Not cloned: `OpeyemiMoses/CleanTreasury-AI` — the repo is **empty** (zero commits,
description only). `TeamTajweed/cleanverseback`, `stat231-s21/Blog-library-cleanverse`,
`prasanthmpp2/CLEANVERSE-AI` — unrelated name collisions.

### `monad/`

| Repo | Use |
|---|---|
| `scaffold-monad-foundry` | Fastest path to a deployed contract on Monad testnet. |
| `hardhat3-monad` | Same, Hardhat 3 flavour. |
| `monad-std` | Solidity helpers/libraries for Monad + Foundry. |
| `monad-ts` | Monad TypeScript utilities. |
| `send-transaction-sync-example` | Synchronous send — matters when demoing sub-second finality. |
| `monode` | Execution Events SDK example. Use for indexing A-Token transfers. |
| `x402-rs`, `x402-workshop` | HTTP 402 payment flows; direct prior art for a compliant-x402 angle. |
| `kuru-flow-api-example` | DEX flow API — relevant to the DeFi track. |
| `monad-solonet` | Run a full Monad network locally. |
| `MIPs`, `protocols` | Protocol specs and improvement proposals. |
| `token-list` | Canonical token registry. See caveat below. |
| `alloy-monad-evm`, `monad-services` | Rust EVM bindings and service definitions. |
| `community-resources` | Links hub. |

Deliberately not cloned: `category-labs/monad` (39 MB C++ node), `monad-bft` (81 MB),
the `foundry` forks, `EIPs`, `execution-specs`. Not needed to build an app.

**`monad-inc` is a different company** — a security-data-pipeline vendor with Singer
taps and Redshift targets. Nothing to do with the Monad blockchain. Ignore it.

---

## Caveats and known-wrong facts

- **Arbitrum is not supported**, despite both the hackathon page and the official
  `SKILL.md` listing it. Live `query_chain_config` returns only: `base`, `solana`,
  `polygon`, `ethereum`, `bsc`, `monad`, `hashkey`, `platon`.
- **`docs.cleanverse.com` is gated** behind an invitation code. The `clevrpay` repo is
  the open substitute for the Skills API; the Cooperate API is only documented there.
- **Cleanverse leaks an Alchemy key** in every `rpc_url` returned by
  `query_chain_config`. Use your own RPC endpoint.
- **`monad/token-list` has an unusable git index on Windows** — the repo contains a
  directory literally named `USD*`, which is an illegal filename. All 230 other files
  checked out fine, including `tokenlist-mainnet.json` and `tokenlist-testnet.json`.
  Treat it as read-only; do not run git commands inside it.
- `onboard.cleanverse.com` is business KYC enrolment, not developer signup.

---

## Suggested first moves

1. Read `official/clevrpay/skills/clevrpay/references/api-doc.md` end to end.
2. `curl https://uatapi.cleanverse.com/api/skills/query_chain_config` — confirm the
   Monad block still matches the table above.
3. Send `EMAIL-invitation-request.md` to get the docs code and UAT Cooperate credentials.
   Everything in the RWA track needs `/atoken/launch`, which needs those credentials.
4. Build the read path against the Skills API immediately — it needs no credentials, so
   A-Pass gating, tier checks, and chain config can all be working before the keys land.
