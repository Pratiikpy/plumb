# Cleanverse Capability Reference

**What Cleanverse can and cannot do — hard limits, established by direct measurement.**

Compiled 2026-08-05. Every claim below is tagged with how it was established:

| Tag | Meaning |
|---|---|
| **[LIVE]** | Verified by hitting the live API or Monad/Base RPC during this research. Reproducible with the commands given. |
| **[DOC]** | From the official Cleanverse Cooperate API guide **v5.2 (2026-06-03)**, recovered from `reference-impls/payzon-cleanverse-hackathon/docs.md`. Not independently verified — we have no credentials. |
| **[CODE]** | From a reference implementation's source. May be wrong; several are. |
| **[INFERRED]** | Deduced from bytecode, selector analysis, or error-code behaviour. Method stated so you can re-derive it. |
| **[UNVERIFIED]** | Asserted somewhere but not confirmed. Treat as unknown. |

> **The single most important thing in this document** is the section
> [WHAT YOU CAN BUILD ON CLEANVERSE TODAY](#part-8--what-you-can-build-on-cleanverse-today).
> Everything before it is the evidence for it.

---

## Part 0 — Executive summary of the hard limits

Read this before planning anything.

1. **There are three API surfaces, not two.** The open Skills API, the credentialed Cooperate API, and an undocumented third surface — the ClevrGo magic-link BFF at `test-magiclink.cleanverse.com` — which is how A-Passes are actually issued to end users. **[LIVE]**

2. **Production does not exist for either documented API.** `https://api.cleanverse.com/api/skills/*` and `.../api/cooperate/*` both return HTTP 500 `No static resource`. Everything Cleanverse-related that works today is on the UAT/sandbox host `uatapi.cleanverse.com`. **[LIVE]** This is the hardest limit in this document: *there is no production Cleanverse API to ship against.*

3. **The open Skills API is read-only in practice.** Its one write endpoint, `register_data`, refuses to do anything until the wallet already has an A-Pass (`Please register Apass first!`). Without an A-Pass you cannot write anything through the open API. **[LIVE]**

4. **You cannot self-serve an A-Pass on Monad.** The magic-link registration flow rejects Monad outright: `BIZ_008 Unsupported chain types: monad`. It supports only base, ethereum, polygon, bsc, arbitrum, solana. Monad A-Passes exist, but only via the credentialed `generate_apass`. **[LIVE]**

5. **You cannot self-serve an A-Pass on *any* chain without an existing KYC record.** A fresh wallet can complete the whole SIWE flow and get a Cleanverse user account, but `/api/apass/evm/register` then fails with `POINTS_001 Financial authentication information not found`. A-Pass issuance requires a KYC ("financial authentication") record that no public endpoint creates. **[LIVE]**

6. **On-chain, an A-Token enforces exactly one thing by default: both parties must hold an A-Pass NFT.** Proven live — `aUSDC.transfer()` to a wallet without an A-Pass reverts `NoAPass(address)`. Tier/group/sub-tier are enforced *only if rules are explicitly added*. **[LIVE]**

7. **Not one of the 30 A-Tokens on Monad testnet has a single on-chain compliance rule.** All 30 return an empty rule array. By contrast 36 of 45 sampled Base Sepolia A-Tokens do have rules. The Monad deployment is an A-Pass gate and nothing more. **[LIVE]**

7a. **On Base, adding a rule to an A-Token blocks essentially everyone.** Measured against a live A-Pass holder (tier 50, subTier 10, group `""`): **29 of 30 rule-bearing A-Tokens rejected the transfer** with `ComplianceFailed(token)`, while **13 of 16 rule-free A-Tokens allowed it**. Even a maximally permissive-looking rule `{group:"", subGroup:"", minTier:0, minSubTier:0}` rejected a tier-50 holder. Rule semantics in the deployed contract are **materially stricter than the documentation describes** — plan to test any rule against a real pass before relying on it. **[LIVE]**

8. **The on-chain rule struct has exactly four fields and no country dimension.** `(bytes2 allowedGroup, bytes2 allowedSubGroup, uint8 minTier, uint8 minSubTier)`. There is **no** `is_black_list`, **no** country allow/deny list, **no** expiry rule, **no** amount limit on-chain. **[LIVE/INFERRED]** The "v5.6 country allow/deny rules with `is_black_list`" claim could not be substantiated anywhere — see [Part 5](#part-5--the-rules-engine-exactly-what-exists).

9. **Every core contract is a UUPS proxy owned by a single Cleanverse EOA.** AccessCore, A-Pass, every A-Token, the DepositGateway and the Policy contract are all ERC-1967 UUPS proxies. `AccessCore.owner()` and `DepositGateway.owner()` are both `0x050f11c22e323da6c06d832f5fade11f5813a59f`. Cleanverse can change the semantics of anything you build on, at any time, with no timelock. **[LIVE]**

10. **A-Pass is soulbound and address-keyed.** `tokenId == uint256(holderAddress)`; `transferFrom` and `approve` revert `TokenNotTransferable()`; `tokenURI` is the empty string, so no attributes are on-chain in metadata. **[LIVE]**

11. **The Cooperate API is credential-gated at the edge and we have no credentials.** Every one of its 34 endpoints returns `403 Forbidden.Please check your api-id Or contact Cleanverse.` Credentials come from a business onboarding flow (`onboard.cleanverse.com`) that demands company documentation. **[LIVE]**

12. **The whole thing is a sandbox with test data in it.** The Base institution whitelist has 40 entries, 6 of which are junk (`mike`, `lulu`, `test`, `Curless`, `circle faucet`, one blank). Total aUSDC supply on Monad is 112.205536 tokens. **[LIVE]**

13. **Cleanverse holds no financial licence anywhere, and disclaims regulated status in its own Terms of Service.** The MAS Financial Institutions Directory returns zero results for both `cleanverse` and its former name `firstkyc`. There is no published audit — the website's "Audit" footer link resolves to a GitHub org with one repo and no audit report. **Never describe a product built on Cleanverse as "licensed" or "regulated".** See [Part 10](#part-10--the-company). **[WEB]**

14. **Three of the eight advertised "core capabilities" have no product surface at all** — **Gateway Network**, **Clean Payment Rails** and **Agent Skill Framework**. No endpoint, no contract, no named partner. **CVI** and **CVA** — the two terms the hackathon rubric scores you on — are simply **A-Pass** and **A-Token**. **[WEB]**

---

## Part 1 — The three API surfaces

### 1.1 Surface map

| Surface | Base URL | Auth | Endpoints | Status |
|---|---|---|---|---|
| **Skills API** | `https://uatapi.cleanverse.com/api/skills` | none | 7 | **[LIVE]** working |
| **Cooperate API** | `https://uatapi.cleanverse.com/api/cooperate` | `api-id` header + AES payload encryption | 34 | **[LIVE]** reachable, 403 without credentials |
| **ClevrGo magic-link BFF** | `https://test-magiclink.cleanverse.com` | SIWE session (wallet signature) | 10 | **[LIVE]** working, undocumented |
| Skills API — production | `https://api.cleanverse.com/api/skills` | — | 0 | **[LIVE] DOES NOT EXIST** |
| Cooperate API — production | `https://api.cleanverse.com/api/cooperate` | — | 0 | **[LIVE] DOES NOT EXIST** |

Only two namespaces exist under `/api/` on the UAT host. A scan of 36 candidate namespaces (`app`, `admin`, `public`, `open`, `v1`, `v2`, `openapi`, `partner`, `merchant`, `member`, `auth`, `pay`, `wallet`, `kyc`, `agent`, `mcp`, `swagger`, `actuator`, `health`, …) returned 404 for all but `skills` and `cooperate`. **[LIVE]**

### 1.2 Production is dead — proof

```bash
curl -s -X POST "https://api.cleanverse.com/api/skills/query_apass" \
  -H "Content-Type: application/json" \
  -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"base","address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"}'
```

```json
{"transNo":null,"transOrderId":null,"transBatchId":null,"success":false,
 "errorCode":"SYSTEM_ERROR","errorMsg":"系统异常: No static resource api/skills/query_apass.",
 "status":null,"transMoney":null,"transStartTime":null,"transEndTime":null,
 "transFee":null,"channel":null}
```

HTTP 500. The same for `/api/cooperate/*`. Note the response envelope — `transNo`, `transOrderId`, `transMoney`, `transFee`, `channel` — `api.cleanverse.com` is running a *different, payment-gateway* application that has never heard of `/api/skills`. The official `SKILL.md` and `api-doc.md` both list this production URL. **They are wrong.** **[LIVE]**

### 1.3 A Cloudflare gotcha that will waste your time

`uatapi.cleanverse.com` sits behind Cloudflare with browser-integrity checking. Any client whose `User-Agent` looks automated gets:

```
HTTP/1.1 403
error code: 1010
```

Python's default `Python-urllib/3.11` is blocked. `curl` is not. **Always send a browser `User-Agent`.** This is not an auth failure and not rate limiting — it is a WAF fingerprint check. **[LIVE]**

```python
HEADERS = {
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
}
```

### 1.4 Rate limits and latency

100 requests to `query_apass` at 20-way concurrency: **100/100 returned `0000`.** No 429s, no throttling. Latency min 0.77 s, mean 1.40 s, max 3.86 s. There is no observable rate limit on the Skills API, but the latency is high enough that you must not put it on a synchronous UI path without caching. **[LIVE]**

---

## Part 2 — Skills API: complete reference (open, no credentials)

Backend is Spring Boot. Envelope is always `{code, message, data}` with HTTP 200, *except* for framework-level errors which return real HTTP status codes with a Spring error body.

### 2.1 Response codes — corrected

The official docs claim three codes. Live behaviour is richer. **[LIVE]**

| Code | HTTP | Meaning | Notes |
|---|---|---|---|
| `0000` | 200 | Success | `message` is `"success"` or `"ok"` depending on endpoint |
| `0001` | 200 | Parameter error | Documented; **never observed live** in any probe |
| `0002` | 200 | Failure | The catch-all. Carries a prefixed sub-code in `message` |
| — | 400 | Bad Request | Malformed JSON body. Spring error envelope, not Cleanverse's |
| — | 405 | Method Not Allowed | e.g. `GET /query_apass` |
| — | 500 | Internal Server Error | Unhandled NPE. See `query_deposit_address` below |
| — | 403 | `error code: 1010` | Cloudflare WAF, not the app |

Sub-codes seen inside `0002` messages: **[LIVE]**

| Prefix | Example message |
|---|---|
| `[400]` | `[400]Parameter verification failed: 链类型不能为空, 钱包地址不能为空` |
| `[400]` | `[400]Parameter verification failed: The chain is not supported yet!` |
| `[CV_503]` | `[CV_503]BASE address format incorrectly (must be a 42-bit hexadecimal address starting with 0x)` |
| `[CN_001]` | `[CN_001]get apass err: apass not found for user 0x…` |
| *(none)* | `get deposit address err: invalid chain` |
| *(none)* | `User not found` |
| *(none)* | `Please register Apass first!` |
| *(none)* | `fail` |

Validation messages come back **in Chinese** (`链类型不能为空` = "chain type cannot be empty", `钱包地址不能为空` = "wallet address cannot be empty"). Do not surface these to users.

### 2.2 `query_chain_config`

```bash
curl -s "https://uatapi.cleanverse.com/api/skills/query_chain_config" -H "User-Agent: Mozilla/5.0"
```

`GET` or `POST`. No parameters. **Any parameters you pass are ignored** — `?chain=monad` and `{"chain":"monad"}` both return the full 66,820-byte payload for all 8 chains. There is no server-side filtering. **[LIVE]**

**Live chain list (8 chains, all testnets):** **[LIVE]**

| chain | chain_id | Network | native | gas sponsor | tokens | A-Pass address |
|---|---|---|---|---|---|---|
| `base` | 84532 | Base Sepolia | ETH | true | 124 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `solana` | -1 | Solana Devnet | SOL | true | 4 | `APASSjT9ADM1vXG9jwzgJmGoff8HNVsreQm9pASgncdp` |
| `polygon` | 80002 | Polygon Amoy | POL | true | 4 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `ethereum` | 11155111 | Sepolia | ETH | true | 6 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `bsc` | 97 | BNB Testnet | BNB | true | 7 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `monad` | 10143 | Monad Testnet | MON | true | 31 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `hashkey` | 133 | HashKey Testnet | HSK | **false** | 6 | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| `platon` | 20250407 | PlatON DevNet3 | LAT | **false** | 4 | `0x301A7bFeEDC64711e58136589e2199c0F21a6e8F` |

**Arbitrum and Avalanche are NOT in the live config**, despite `SKILL.md` listing arbitrum in its supported-chains table and the Cooperate docs listing both in every `chain` enum. Confirmed: the live API is authoritative and the static docs overstate coverage. **[LIVE]**

Note the same A-Pass address on 6 of 8 EVM chains — deterministic CREATE2 deployment. PlatON is the odd one out.

Chain object fields (15): `chain`, `chain_id`, `chain_name`, `chain_token`, `explorer`, `is_evm`, `rpc_url`, `operator_address`, `fee_pay_address`, `fee_receive_address`, `rent_payer_address`, `apass_address`, `wallet_core`, `supports_gas_sponsor`, `tokens[]`.

`chain_token` and `supports_gas_sponsor` are **undocumented** — they are not in `api-doc.md`. **[LIVE]**

Token object fields (10): `chain`, `symbol`, `a_symbol`, `token_address`, `name`, `decimals`, `icon`, `token_category`, `access_core`, `deposit_gateway`.

- `token_category` is `"token"` (origin) or `"atoken"`.
- `access_core` and `deposit_gateway` are populated **only** on `atoken` rows.
- `a_symbol` is the paired symbol. For `usdc` it is `ausdc`; for `ausdc` it is `usdc`. **For every launched RWA A-Token it is the empty string** — those tokens have no origin token, which is how you tell a standard A-Token from a Wrapped A-Token in the config. **[LIVE]**

**Security note:** every `rpc_url` in the response leaks the same Alchemy API key `_ztkT79iUO-dFpkTNDBFB`. Do not use these RPC URLs; bring your own. **[LIVE]**

#### Monad testnet contract set **[LIVE]**

| Contract | Address |
|---|---|
| A-Pass (ERC-721) | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` |
| WalletCore | `0xd3963796f41A502F7Aa256A8e91b4cAfe69fFf5E` |
| AccessCore | `0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC` |
| DepositGateway | `0x8e084646080a35347B2D053Dd72F550f12245c8B` |
| USDC (origin) | `0x534b2f3A21130d7a60830c2Df862319e593943A3` |
| aUSDC | `0xaC0893567D43C3E7e6e35a72803df05416C1f20D` |
| **Policy (rules engine)** | `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` ← *not in any config or doc* |

The Policy contract is **not returned by `query_chain_config`** and is **not mentioned in any Cleanverse documentation**. It is discoverable only by calling `policy()` on an A-Token. It is the actual on-chain rules engine. See [Part 5](#part-5--the-rules-engine-exactly-what-exists).

#### The 30 A-Tokens on Monad testnet **[LIVE]**

`ausdc`, `SPT0001`, `mXAUt0` (Mock Tether Gold), `mCETES` (Mock Etherfuse CETES), `mSYRUP` (Mock Maple syrupUSDC), `mEURW` (Mock Newrails EURW), `CCUSD2` (CleanCredit USD), `CAD` (CleanACE), `SPTFIX0728`, `CA`, `test`, `CWUSD` (Clearwave USD), `CWRS01`/`CWRS02`/`CWRS03` (Clearwave Royalty Share I–III), `MINV01` (Mordant Invoice Note), `CVN` (Coven CVN-2026-0042), `CSB1409`, `CSB145559`, `TLNB` (Talon Bond 2026), `CRAIL4791` (CleanRail Trade Dollar), `TLNCASH` (Talon Cash), `ASSAYUSD`, `mUSDCA2M282` (Monsoon Verified Settlement USD), `CLDT01` (CircuitLend Device Note T1), `RUSDC623663`, `LGCPROP1` (Legacy Test Property), `RCP342535`, `MUBOND` (muBOND), `AAFAL` (AA_FalconXUSDC Vault Tokens).

All 30 share `access_core = 0x8F1183…` and `deposit_gateway = 0x8e0846…`. Decimals are 6 except `mXAUt0`, `mCETES`, `mSYRUP`, `mEURW`, `CSB1409` which are 18. Most are prior-hackathon artefacts.

### 2.3 `query_apass`

```bash
curl -s -X POST "https://uatapi.cleanverse.com/api/skills/query_apass" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"base","address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"}'
```

```json
{"code":"0000","message":"success","data":{
  "subTier":0,"tier":"5","expirationTime":0,"subGroup":"",
  "cvRecordId":null,"countries":[],
  "currentKycHash":"0x954bd44a6d61d1db6c7cce4ff1bbb1f9718642d30b8a2d4ec536b44fb6e4da66",
  "group":"","status":1}}
```

**Corrections to the official `api-doc.md`:** **[LIVE]**

| Doc says | Live reality |
|---|---|
| `state` (integer) | Field is named **`status`**, not `state` |
| — | **`countries` (array) exists** and is undocumented |
| `tier: "4"` | Tier is a **numeric string 0–99**, not an enum |
| `cvRecordId: "2018305464961933312"` | Can be **`null`** |
| `expirationTime` always set | Can be **`0`** (meaning: no expiry) |

The undocumented **`countries: []`** array is the only trace of a country dimension anywhere in the live system. It was empty for every A-Pass queried. It is **not** part of the on-chain rule struct.

**Parameter behaviour:** **[LIVE]**

| Input | Result |
|---|---|
| `chain` uppercase (`"BASE"`) | **Accepted** — chain is case-insensitive |
| `address` all-lowercase | **Accepted** |
| `address` all-uppercase (`0X121C…D3`) | **Rejected** — `[CV_503]…address format incorrectly` (the `0X` prefix fails the regex) |
| `address` EIP-55 mixed case | **Accepted** |
| `symbol` present | **Ignored** — identical response |
| Unknown extra fields (`orgId`, `foo`) | **Ignored** — the 2026-04-01 `orgId` removal is confirmed |
| Missing `address` | `0002` `[400]…: 钱包地址不能为空` |
| Missing `chain` | `0002` `[400]…: 链类型不能为空` |
| Both missing | `0002` `[400]…: 链类型不能为空, 钱包地址不能为空` |
| Unsupported chain | `0002` `[400]…: The chain is not supported yet!` |
| Malformed address | `0002` `[CV_503]BASE address format incorrectly…` |
| Address with no A-Pass | `0002` `[CN_001]get apass err: apass not found for user 0x…` |
| `GET` | HTTP 405 |
| Non-JSON body | HTTP 400 |

**A-Pass is per-chain.** The same address returns tier 5 on `base` and `apass not found` on `monad`. You must query every chain you care about. **[LIVE]**

Handle the "no A-Pass" case as `code === "0002" && message.includes("apass not found")` — it is a **success outcome**, not an error. Cordon gets this right with `queryApassSafe`. **[CODE]**

### 2.4 `get_magiclink`

```bash
curl -s "https://uatapi.cleanverse.com/api/skills/get_magiclink" -H "User-Agent: Mozilla/5.0"
```

```json
{"code":"0000","message":"success","data":{"register_url":"https://test-magiclink.cleanverse.com/"}}
```

Accepts `GET`, `POST` with `{}`, and `POST` with an empty body. All parameters ignored. **The URL is a constant** — it is not per-user, carries no token, and has no query string. It is simply a link to the ClevrGo onboarding page. **[LIVE]**

That page renders:

> Cleanverse Digital Payment Platform · Payment invitation · **Create your A-Pass to receive a payment.** · Continue with Web3 wallet · Continue with email (App)* · *No wallet needed. Sign in with email to create an A-Pass. · © 2026 Cleanverse International Pte Ltd.

See [Part 4](#part-4--the-third-surface-the-clevrgo-magic-link-bff) — this is a real, probe-able API, and it is where the A-Pass gate actually is.

### 2.5 `query_deposit_address`

```bash
curl -s -X POST "https://uatapi.cleanverse.com/api/skills/query_deposit_address" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"monad","address":"0x121C439ff356e806C3da108eE794c4Dd485984d3"}'
```

```json
{"code":"0000","message":"ok","data":{
  "address":"0x121C439ff356e806C3da108eE794c4Dd485984d3","chain":"monad","txHash":"",
  "aPassAddress":"","depositUSDCWallet":"0x0dEC6769c98cFA47BF94A668F8d1A27bBcD66f10",
  "depositUSDTWallet":"0x0dEC6769c98cFA47BF94A668F8d1A27bBcD66f10"}}
```

**Key finding: this endpoint returns a deposit address for ANY address, including addresses with no A-Pass and no registration.** `0x0000…0001` gets `0xE71Dc283c114A12ea82975C569F4B76659eeFdc6`. The address is computed deterministically (CREATE2 clone via `DepositGateway.getAccount(address)`), not looked up. **A non-empty response here is NOT evidence that a wallet is enrolled.** **[LIVE]**

On EVM chains `depositUSDCWallet == depositUSDTWallet` — one account per user, not per token. **[LIVE]** matches **[DOC]**.

`aPassAddress` is **always the empty string on EVM** (populated only on Solana, where it is the A-Pass PDA). The official `api-doc.md` example shows it populated — that example is Solana. **[LIVE]**

Deposit address is **the same across chains** for a given user (`0x0dEC67…` on both base and monad) — deterministic on the user address, not chain-scoped.

**Bug:** omitting `chain` causes **HTTP 500 Internal Server Error**, not a validation error. An unhandled null-pointer. Always send `chain`. **[LIVE]**

### 2.6 `query_deposit_institutions`

```bash
curl -s -X POST "https://uatapi.cleanverse.com/api/skills/query_deposit_institutions" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"base","symbol":"usdc"}'
```

Returns `{chain, token_whitelist:[{origin_symbol, origin_token_address, atoken_symbol, atoken_address, whitelist:[{service_name, entity_name, category, icon}]}]}`.

**Live coverage — this is thinner than it looks:** **[LIVE]**

| chain / symbol | Result |
|---|---|
| `base` / `usdc` | **40 institutions** |
| `monad` / `usdc` | **4 institutions**: `test`, `lulu`, `usdc_faucet`, `Anchorage Digital` |
| `base` / `usdt` | **empty** — `token_whitelist: []` |
| `monad` / `ausdc` | **empty** (A-Token symbols are not valid here; use origin symbols) |
| `monad` / `mXAUt0` | **empty** — no launched RWA A-Token has a deposit whitelist |
| any / bogus symbol | **empty**, `code: 0000` — silent, not an error |
| `symbol` omitted | Returns **all** whitelists for the chain |
| `chain` omitted | Returns a **global default** with `chain: ""` and a *different* `origin_token_address` |

**Monad's institution whitelist is effectively empty** — three of its four entries are test junk. **[LIVE]**

The Base list of 40 includes Anchorage, BitGo, Bitstamp, Blockchain.com, Circle, Coinbase, Coinbase Prime, DBS Vickers, Crypto.com, GSR, Coinhako, HashKey, Independent Reserve, OKX, Paxos, Revolut, Ripple, Amber, StraitsX, Upbit, Bullish, Korbit, Coinone, Bithumb, bitFlyer, Bitpay, Cumberland, Fidelity Digital Assets, Gemini, MoonPay, PayPal, Robinhood, WisdomTree, Zero Hash — **plus 6 junk rows**: `mike`, `lulu`, `test`, `Curless`, `circle faucet`, and one entirely blank entry. **[LIVE]**

The legitimate entries are predominantly MAS-licensed Singapore entities plus US trust companies. **Treat this as a sandbox fixture, not a roster of commercial partners** — the junk rows prove nobody curates it, and no independent confirmation of any partnership was found.

**Do not use `query_deposit_institutions` as a compliance signal.** An empty result means "no fixture configured", not "no institutions permitted".

### 2.7 `register_data` — the open API's only write, and it is gated

```bash
curl -s -X POST "https://uatapi.cleanverse.com/api/skills/register_data" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"monad","symbol":"usdc","address":"0x9f6bA1cC2A4E3D7B85F0e21C6a4D3b8E5c7A0F12"}'
```

```json
{"code":"0002","message":"Please register Apass first!","data":"{}"}
```

**This corrects a widely-held assumption.** `register_data` is not an open write endpoint. It refuses every wallet that does not already hold an A-Pass on that chain. **[LIVE]**

| Input | Result |
|---|---|
| Fresh wallet, valid chain/symbol | `0002` `Please register Apass first!` |
| Same call repeated | Identical — no state created (`query_user` still says `User not found`) |
| Garbage address `0xdeadbeef` | `0002` `Please register Apass first!` — **A-Pass check runs before address validation** |
| Bogus symbol `zzz` | `0002` `Please register Apass first!` |
| A-Token symbol `ausdc` | `0002` `Please register Apass first!` |
| Bad chain `zzz` | `0002` `fail` |
| Missing `address` | `0002` `fail` |

So the open API's write path is **unreachable without an A-Pass**, and an A-Pass is unreachable without KYC. The open API is read-only in every way that matters.

### 2.8 `query_user`

```bash
curl -s -X POST "https://uatapi.cleanverse.com/api/skills/query_user" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"base","symbol":"usdc","address":"0x543b96420d072BF587B63C41C0B0922762E986Ce"}'
```

```json
{"code":"0000","message":"ok","data":{"chain":"base","symbol":"",
 "user_address":"0x543b96420d072BF587B63C41C0B0922762E986Ce",
 "deposit_address":"0xd771AeB7942DA6226fb6cd75f26393C648361E3d",
 "deposit_address_status":"","status":0,"blacklist_reason":""}}
```

- `symbol` in the **response** is always `""` regardless of input. **[LIVE]**
- `symbol` in the **request** is documented as required but is **ignored** — omitting it or sending garbage returns the same record. Registration is per (chain, address), not per token. **[LIVE]**
- Unregistered → `0002` `User not found`, `data: "{}"` (a **string**, not an object — a JSON-shape inconsistency you must handle). **[LIVE]**
- `status: 0` and `blacklist_reason: ""` observed on every live record. **No non-zero status or populated blacklist reason was ever observed.** The blacklist mechanism is documented but unexercised in the sandbox. **[LIVE]**

**Do not build a blacklist feature on `query_user`.** There is no evidence it is ever populated. `status: 0` is not in the documented enum (docs say "e.g. 0" without defining it).

---

## Part 3 — Cooperate API: complete unofficial reference

We have **no credentials**. Everything here is [DOC] from the recovered v5.2 guide, cross-checked against a live 404-vs-403 endpoint enumeration and against `payzon`'s route table.

### 3.1 How the surface was enumerated without credentials **[LIVE]**

The gateway leaks its route table through status-code differences:

| Request | Meaning |
|---|---|
| `POST /api/cooperate/<path>` with `{}` and **no** `api-id` → **404** | Route does not exist |
| Same → **400** | Route exists; body binding failed before the auth filter |
| `POST` with `{"data":"AAAA"}` + `api-id: test` → **403** `Forbidden.Please check your api-id Or contact Cleanverse.` | Route exists; credentials rejected |

Running that oracle over ~250 candidate paths yields the **exact** route table. It also proves two things people get wrong:

- `query_institution_whitelist` → **404. Does not exist.** The real path is **`query_institution_white_list`** (three words). **[LIVE]**
- `atoken/remove_whitelist_for_institutional` → **400. Exists**, but is **absent from the v5.2 documentation**. **[LIVE]**

### 3.2 The complete route table — 34 endpoints

Legend: **E** = request body must be AES-encrypted · **P** = plain JSON · **S** = additionally requires an EIP-191 owner signature inside the encrypted payload.

#### A-Pass Management

| # | Endpoint | Method | Enc | Roles | Required fields |
|---|---|---|---|---|---|
| 1 | `/generate_apass` | POST | **E** | Issue, Gateway | `customerId`, `expirationTime`, `wallet.address`, `wallet.chain` |
| 2 | `/update_status` | POST | **E** | Issue, Gateway | `status`, `wallet.chain`, `wallet.address` |

#### A-Token Management (Issue Member only)

| # | Endpoint | Method | Enc | Required fields |
|---|---|---|---|---|
| 3 | `/atoken/launch` | POST | **E** | `chain`, `token_name`, `token_symbol`, `decimals`, `admin_address`, `rule`, `icon` |
| 4 | `/atoken/register_atoken` | POST | **E S** | `chain`, `atoken_address`, `owner_signature`, `atoken_icon` |
| 5 | `/atoken/launch_wrapped_atoken` | POST | **E** | `chain`, `token_name`, `token_symbol`, `decimals`, `admin_address`, `rule`, `origin_token_address`, `origin_token_icon`, `icon` |
| 6 | `/atoken/register_wrapped_atoken` | POST | **E S** | `chain`, `atoken_address`, `atoken_icon`, `origin_token_address`, `origin_token_icon`, `owner_signature` |
| 7 | `/atoken/query_apply_status/{requestId}` | **GET** | P | path param `requestId` |
| 8 | `/atoken/add_rule` | POST | **E** | `chain`, `atoken_address`, `rule` |
| 9 | `/atoken/rules` | POST | P | `chain`, `atoken_address` |
| 10 | `/atoken/remove_rule` | POST | **E** | `chain`, `atoken_address`, `index` |
| 11 | `/atoken/is_paused` | POST | P | `chain`, `atoken_address` |
| 12 | `/atoken/set_paused` | POST | **E** | `chain`, `atoken_address`, `paused` |
| 13 | `/atoken/add_whitelist_for_institutional` | POST | **E** | `entityName`, `serviceName`, `category`, `license`, `logoUrl`, `addressList` |
| 14 | `/atoken/remove_whitelist_for_institutional` | POST | ? | **UNDOCUMENTED** — exists live, fields unknown |

#### Validator Compliance (Issue Member only)

| # | Endpoint | Method | Enc | Required fields |
|---|---|---|---|---|
| 15 | `/validator/grant` | POST | **E S** | `chain`, `address`, `owner_signature` |
| 16 | `/validator/register` | POST | **E S** | `chain`, `contract_address`, `rule`, `owner_signature` |
| 17 | `/validator/is_register` | POST | P | `chain`, `contract_address` |
| 18 | `/validator/set_rule` | POST | **E** | `chain`, `contract_address`, `rule` |
| 19 | `/validator/add_rule` | POST | **E** | `chain`, `contract_address`, `rule` |
| 20 | `/validator/remove_rule` | POST | **E** | `chain`, `contract_address`, `index` |
| 21 | `/validator/rules` | POST | P | `chain`, `contract_address` |
| 22 | `/validator/verify` | POST | P | `chain`, `contract_address`, `user_address` |
| 23 | `/validator/set_paused` | POST | **E** | `chain`, `contract_address`, `paused` |
| 24 | `/validator/is_paused` | POST | P | `chain`, `contract_address` |

#### Common Queries

| # | Endpoint | Method | Enc | Roles | Required fields |
|---|---|---|---|---|---|
| 25 | `/query_deposit_atoken_list` | POST | P | all | `chain` |
| 26 | `/query_apass` | POST | P | all | `chain`, `address` |
| 27 | `/query_apass_list` | POST | P | ? | **UNDOCUMENTED** — exists live |
| 28 | `/verify_apass` | POST | P | all | `chain`, `atoken`, `address` |
| 29 | `/query_deposit_address` | POST | P | all | `chain`, `address` |
| 30 | `/query_institution_white_list` | POST | P | all | `chain` |
| 31 | `/query_txs` | POST | P | all | `chain`, `address` |
| 32 | `/query_institution_txs` | POST | P | all | `chain`, `institutionAddress`, `userAddress`, `type` |
| 33 | `/download_travel_rule` | POST | P | all | `txHash`, `wallet.chain`, `wallet.address` |
| 34 | `/faucet` | POST | P | all | `chain`, `symbol`, `depositAddress`, `amount` |

#### Also present but undocumented in v5.2

| Endpoint | Evidence |
|---|---|
| `/blacklist/add` | **[LIVE]** returns 400/403 (exists). Listed in the v5.2 *Encryption* section as requiring an encrypted body, but has **no endpoint section anywhere in the guide**. Fields unknown. |

Confirmed **absent** (404): `blacklist/remove`, `blacklist/query`, `query_institution_whitelist`, `query_user`, `register_data`, `query_chain_config`, `get_magiclink`, `atoken/list`, `atoken/mint`, `atoken/burn`, `atoken/transfer`, `validator/unregister`, and ~200 other guesses. **[LIVE]**

### 3.3 Integration roles — you get one of three **[DOC]**

| Role | Allowed modules |
|---|---|
| **Issue Member** | A-Pass Management, A-Token Management, Validator Compliance, Common Queries |
| **Gateway Member** | A-Pass Management, Common Queries |
| **Service Partner** | Common Queries only |

**This is a hard limit on partnership.** Only an **Issue Member** can launch A-Tokens or manage validator pools. If Cleanverse grants you Service Partner, you get 10 read endpoints and nothing else. You do not choose your role.

### 3.4 Authentication and encryption **[DOC]** + **[CODE]**

Headers on every request:

| Header | Required | Value |
|---|---|---|
| `Content-Type` | yes | `application/json` |
| `api-id` | yes | Issued by Cleanverse. **Not** the AES key. |
| `X-Request-ID` | no | UUID for log correlation |

For the 17 encrypted endpoints, the body becomes `{"data": "<base64 ciphertext>"}`:

- **Algorithm:** AES
- **Mode:** `AES/CBC/PKCS5Padding` (PKCS5 and PKCS7 are identical for 16-byte blocks — use PKCS7 in Node/WebCrypto)
- **IV:** fixed **16 zero bytes** — `0x00000000000000000000000000000000`
- **Key:** base64-**decode** the `api-key` and use the resulting bytes directly as the AES key
- **Encoding:** base64 · **Charset:** UTF-8

> **A fixed zero IV means identical plaintexts produce identical ciphertexts.** This is a real cryptographic weakness in Cleanverse's design (no semantic security, vulnerable to block-level analysis on repeated payloads). You cannot fix it — the server requires it. Do not reuse this pattern elsewhere.

Canonical implementation, from `payzon-cleanverse-hackathon/frontend/api/_cleanverse/encryption.js`: **[CODE]**

```js
import crypto from "node:crypto";
const ZERO_IV = Buffer.alloc(16, 0);

export function encryptCleanversePayload(payload, base64ApiKey) {
  const key = Buffer.from(base64ApiKey, "base64");
  if (![16, 24, 32].includes(key.length)) throw new Error("bad AES key length");
  const cipher = crypto.createCipheriv(`aes-${key.length * 8}-cbc`, key, ZERO_IV);
  const plaintext = JSON.stringify(payload);
  return Buffer.concat([cipher.update(plaintext, "utf8"), cipher.final()]).toString("base64");
}

export function decryptCleanversePayload(base64Ciphertext, base64ApiKey) {
  const key = Buffer.from(base64ApiKey, "base64");
  const decipher = crypto.createDecipheriv(`aes-${key.length * 8}-cbc`, key, ZERO_IV);
  return JSON.parse(Buffer.concat([
    decipher.update(Buffer.from(base64Ciphertext, "base64")),
    decipher.final(),
  ]).toString("utf8"));
}
```

Note it derives AES-128/192/256 from the key length. The docs only say "AES". **[CODE]**

**Response decryption:** the docs describe a decryption process, but no reference implementation ever successfully exercised it, and both guards are written defensively — payzon only decrypts when `parsed.data` is a string **and `parsed.code` is falsy**; councilpay only when `data.length > 100` and swallows failures. **In practice every documented response example is plaintext JSON.** Treat encrypted responses as **[UNVERIFIED]**. **[CODE]**

**Owner signature** (`register_atoken`, `register_wrapped_atoken`, `validator/grant`, `validator/register`): **[DOC]**

- EIP-191 `personal_sign`, hex, 65 bytes.
- Signed message = **lowercase chain slug** concatenated with **lowercase hex address**, no separator.
  Example: `base0x742d35cc6634c0532925a3b844bc9e7595f0beb0`
- `grant` signs over the `address` field; `register` signs over `contract_address`; the `atoken/register_*` pair sign over `atoken_address`.
- Cleanverse verifies the signature came from the on-chain `owner()` of that address. For contracts this means `Ownable.owner()` must be exposed.

### 3.5 Cooperate response codes **[DOC]**

| HTTP | Code | Meaning |
|---|---|---|
| 200 | `0000` | Success |
| 200 | `0001` | Parameter incorrect |
| 200 | `0002` | Failure — contact support |
| 200 | `1000` | *Special:* "If there is an A-Pass group, whether it is updated or not, the update will affect the circulation of tokens under the previous group" → retry with `override: true` |
| 200 | `12015` | No application found for the given `request_id` |
| 200 | `12026` | Validator **on-chain write** failed (grant/register/rule/pause) |
| 200 | `12027` | Validator **on-chain read** failed (e.g. `verify` on a paused pool) |
| 400 | — | Invalid parameters or encryption format |
| 403 | — | Invalid/missing `api-id`; unallowed IP; unauthorized; **data decryption failure** |
| 404 | — | Not found |
| 409 | — | Resource already exists |
| 500 | — | Server error |

**403 also means "your IP is not allowlisted".** Cleanverse IP-allowlists partners. Your server's egress IP must be registered — a deployment constraint that will bite on serverless platforms with rotating egress IPs. **[DOC]**

Observed error strings: `chain signature invalid.`, `Invalid contract owner signature.`, `[400]Solana address format is incorrect`, `No application found for the given request_id.`, `InstitutionFaucet failed: faucet request too frequent, please wait 86396 seconds`, `fail`, `Failure. Please contact Cleanverse Support.` **[DOC]**

**The faucet is rate-limited to roughly once per 24 hours** (86,396 s ≈ 23 h 59 m 56 s). **[DOC]**

### 3.6 Key payload shapes **[DOC]**

#### `/generate_apass` (encrypted)

```json
{
  "customerId": "1234561234567892",
  "kycSource": "sumsub",
  "kycId": "1234567890",
  "subTier": 9,
  "subGroup": "CD",
  "override": false,
  "expirationTime": 1863690034,
  "wallet": { "address": "9wF7Yp8MZk2J6qX4R5GQKxE3P7H8YyNQ1JZVfA6mB2c", "chain": "solana" },
  "identityDataList": [{
    "idType": "PASSPORT", "fullName": "Jerry Cui", "idNumber": "A123456789",
    "validUntil": "2030-12-31", "issuingCountryISO2": "US"
  }],
  "bankAccountList": [{
    "bankCountry": "US", "bankName": "Bank of America", "bankAccount": "6222021234567890",
    "bankAccountType": "A", "balance": 0, "currency": "USD"
  }]
}
```

Constraints that will fail you if ignored:

- **`customerId`: minimum 12 characters, `[A-Za-z0-9]` only.** No hyphens, underscores, spaces or any other special character. A UUID will be rejected.
- `expirationTime`: **required**, Unix **seconds**.
- `wallet`: required, non-null; `address` and `chain` both required.
- `subTier`: optional, 1–99 when present. `subGroup`: optional, exactly 2 letters, **case-sensitive**.
- `idType` enum: `ID_CARD`, `PASSPORT`, `DRIVER_LICENSE`, `HK_MACAO_TAIWAN_PASS`, `RESIDENCE_PERMIT`.
- `idNumber` may be a **SHA-256 hex hash** instead of the raw number — the privacy-preserving option.
- `issuingCountryISO2` / `bankCountry`: ISO 3166-1 alpha-2. `currency`: ISO 4217.
- `bankAccountType`: `C` = credit, `D` = debit, `A` = bank account.
- **`tier` is not an input.** The caller supplies `subTier`; **Cleanverse assigns `tier`** and returns it. You cannot choose a wallet's tier.

Response returns `customerId`, `cvRecordId`, `tier`, and a `wallet` object with `operate`, `address`, `chain`, `txHash`, `depositUSDCWallet`, `depositUSDTWallet`, and Solana-only `depositUSDCAccount`, `depositUSDTAccount`, `apassAddress`.

#### `/atoken/launch` (encrypted)

```json
{
  "chain": "base",
  "token_name": "Test AToken",
  "token_symbol": "ATT85293",
  "decimals": 6,
  "admin_address": "0x0cBAEF79966…74eCb24Fd9bA56",
  "rule": { "allowed_group": "", "allowed_sub_group": "", "min_tier": 30, "min_sub_tier": 0 },
  "icon": "https://images.cleanverse.com/app/token_icon/USDC.svg"
}
```

→ `{"code":"0000","message":"success","data":{"requestId":"IA20260407153906803586","issueAssetId":28}}`

**Issuance is asynchronous and subject to manual approval.** The response only confirms submission. Poll `/atoken/query_apply_status/{requestId}`:

```
PENDING → REJECTED                    (terminal failure, `rejectReason` set)
PENDING → APPROVED → ISSUED           (success — the ONLY success state)
PENDING → APPROVED → ISSUE_FAILED     (terminal failure, `issueErrorMsg` set)
```

`flowType` ∈ `LAUNCH`, `LAUNCH_WRAPPED`, `REGISTER_WRAPPED`, `REGISTER_ATOKEN`. `requestId` prefixes: `IA…` launch, `IAR…` register, `WA…` launch wrapped, `WAR…` register wrapped.

> **Plan for this.** There is a human in the loop. You cannot launch an A-Token on demand during a live demo. Launch it days in advance and confirm `ISSUED`.

**After `ISSUED` you must do on-chain work yourself:**
- Standard A-Token: using `admin_address`, grant `MINTER_ROLE` to your minter. Until then nothing can be minted.
- Wrapped A-Token: grant `MINTER_ROLE` **to the `access_core` contract** (look it up via `query_deposit_atoken_list`). Then a native-token transfer from a whitelisted institution address to the user's deposit address causes `access_core` to lock the native balance and mint 1:1.

#### `/atoken/add_rule` (encrypted)

```json
{"chain":"base","atoken_address":"0xe94E6Ad521F3413D3976382f8b667878574490a0",
 "rule":{"allowed_group":"ab","allowed_sub_group":"cf","min_tier":60,"min_sub_tier":10}}
```

**Create-only. There is no update.** Submitting a rule identical to an existing one is rejected. To change behaviour you `remove_rule` by index then `add_rule`. **[DOC]**

#### `/verify_apass` (plain) — the single most useful gate

```json
{"atoken":"0xaC0893567D4…df05416C1f20D","chain":"base","address":"0x888895E314B…79061aed3a5E2bd"}
```

Response `data.code` is a **verification result**, not an API error. HTTP 200 + `code:"0000"` means the check ran:

| `data.code` | Meaning |
|---|---|
| 1 | AToken not found |
| 2 | User does not have an A-Pass |
| 3 | A-Pass exists but cannot transfer this A-Token (expired or frozen) |
| **4** | **Success — valid A-Pass, transfer allowed** |

Also returns `magickLink` — a registration URL to hand a failing user. (Spelled `magickLink` in the docs, with a `k`. Assume that is literal.)

#### `/validator/verify` (plain)

```json
{"chain":"base","contract_address":"0x742d35Cc…","user_address":"0x5702b241…"}
```

→ `data.valid: true|false`. Again: **HTTP 200 + `0000` + `valid:false` is a successful call reporting ineligibility.** If the pool is paused you get `12027` instead of a `valid` field. **[DOC]**

#### `/query_txs` (plain)

Filters: `chain`+`address` (required), `symbol`, `startTime`, `endTime`, `txHash`, `type` (`transfer`/`deposit`/`withdraw`), `page` (default 1), `pageSize` (default 10). Returns `total_count` and `txs[]` with `chain`, `symbol`, `tx_hash`, `from_address`, `from_org_name`, `to_address`, `amount`, `fee_amount`, `pay_fee_index`, `type`, `block_number`, `block_time`, `status`.

`from_org_name` is the institution attribution — the one field here you cannot reconstruct from a block explorer.

#### `/download_travel_rule` (plain)

`txHash` + `wallet{chain,address}` → `{downloadUrl, fileName}`. The URL is token-based and time-limited, served from `test-admin.cleanverse.com`. Two report types by which hash you pass: a **withdraw** hash gives a Travel Rule report; a **transfer** hash gives a Transaction report (A-Token and Wrapped A-Token transfers only). **[DOC]**

---

## Part 4 — The third surface: the ClevrGo magic-link BFF

**Undocumented anywhere.** Discovered by extracting API paths from the Next.js bundle at `test-magiclink.cleanverse.com`. This is the surface that actually issues A-Passes to end users. **[LIVE]**

### 4.1 Endpoints

| Endpoint | Method | Purpose |
|---|---|---|
| `/api/auth/nonce` | GET | Issue a UI nonce + token. Query params `walletAddress`, `force`. |
| `/api/auth/challenge` | POST | Return a SIWE message to sign |
| `/api/auth/verify` | POST | Verify the signature, create/return the user |
| `/api/auth/privy/verify` | POST | Email/social path (Privy-backed) |
| `/api/auth/wallet/link/v2` | POST | Link an additional wallet |
| `/api/apass/evm/register` | POST | **Mint an A-Pass on an EVM chain** |
| `/api/apass/solana/prepare` | POST | Build the Solana A-Pass transaction |
| `/api/apass/solana/submit` | POST | Submit the signed Solana transaction |
| `/api/sdk/workflows/bootstrap` | POST | SDK workflow init (`clientType` ∈ `web`, `android`, `iOS`) |
| `/api/sdk/workflows/status` | POST | SDK workflow status |

Auth headers are **`x-cv-nonce`** and **`x-cv-token`**, taken from `/api/auth/nonce`. Nonces are **single-use** (`Nonce already used`). The app also uses Privy for the email/social path (`/api/v1/*` routes in the bundle are Privy's SDK, not Cleanverse's).

Envelope: `{success: bool, data|error: {...}}` — **completely different from the `{code,message,data}` envelope of the other two surfaces.**

### 4.2 The full flow, verified live

```bash
# 1. nonce
curl -s "https://test-magiclink.cleanverse.com/api/auth/nonce?walletAddress=0xYOUR" \
  -H "User-Agent: Mozilla/5.0"
# {"success":true,"data":{"nonce":"aa6dd7d6-…","token":"eyJub25jZSI6…","expiresAt":1785898859801}}

# 2. challenge  (headers carry the nonce/token)
curl -s -X POST "https://test-magiclink.cleanverse.com/api/auth/challenge" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -H "x-cv-nonce: aa6dd7d6-…" -H "x-cv-token: eyJub25jZSI6…" \
  -d '{"walletAddress":"0xYOUR","chain":"base"}'
```

Returns `{domain, expiresAt, message, nonce}` where `message` is a SIWE payload:

```
clevrgo wants you to sign in with your Ethereum account:
0xab340959168a03e9a77Ccc931b52Cc0d2956A342

Welcome to ClevrGo! Please sign this message to verify your wallet ownership.

URI: https://clevrgo
Version: 1
Chain ID: 1
Nonce: 202f6b15701345af803e5ba5a1906b6f
Issued At: 2026-08-05T03:01:39.075Z
Expiration Time: 2026-08-05T03:06:39.075Z
```

Note `Chain ID: 1` and `URI: https://clevrgo` are constants regardless of the `chain` you requested. The signature window is **5 minutes**.

```bash
# 3. verify — needs a FRESH nonce/token pair in headers, AND the SIWE nonce in the body
curl -s -X POST "https://test-magiclink.cleanverse.com/api/auth/verify" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -H "x-cv-nonce: <fresh>" -H "x-cv-token: <fresh>" \
  -d '{"walletAddress":"0xYOUR","chain":"base","message":"<siwe message>",
       "signature":"0x<65-byte sig>","nonce":"202f6b15701345af803e5ba5a1906b6f"}'
# {"success":true,"message":"Success","code":"200",
#  "data":{"isRegistered":false,"userId":905,"walletAddress":"0xab34…"}}

# 4. mint the A-Pass
curl -s -X POST "https://test-magiclink.cleanverse.com/api/apass/evm/register" \
  -H "Content-Type: application/json" -H "User-Agent: Mozilla/5.0" \
  -d '{"chain":"base","address":"0xYOUR"}'
```

### 4.3 The two walls

**Wall 1 — chain support.** `/api/auth/challenge` rejects three of the eight configured chains: **[LIVE]**

| chain | Result |
|---|---|
| `base`, `ethereum`, `polygon`, `bsc`, `arbitrum` | **200** — EVM SIWE message |
| `solana` | **200** — Solana SIWS message |
| `monad` | **500** `BIZ_008 Unsupported chain types: monad` |
| `hashkey` | **500** `BIZ_008 Unsupported chain types: hashkey` |
| `platon` | **500** `BIZ_008 Unsupported chain types: platon` |
| `avalanche` | **500** `BIZ_008 Unsupported chain types: avalanche` |

Note `arbitrum` is accepted here but is **absent from `query_chain_config`** — the two systems disagree about which chains exist.

**No self-service A-Pass on Monad. Full stop.**

**Wall 2 — KYC.** With a fresh throwaway wallet, step 3 succeeds (a real Cleanverse `userId` is created) and step 4 fails: **[LIVE]**

```json
{"success":false,"error":{"code":"POINTS_001","message":"Financial authentication information not found"}}
```

And the public Skills API confirms nothing was created:

```
query_apass(base,  0xab34…) → 0002 apass not found
query_apass(monad, 0xab34…) → 0002 apass not found
register_data(base,usdc,…)  → 0002 Please register Apass first!
query_user(base,usdc,…)     → 0002 User not found
```

**A-Pass issuance requires a pre-existing "financial authentication" (KYC) record, and no endpoint on any of the three surfaces creates one.** The magic-link bundle contains **no KYC endpoint at all** — the flow assumes the record already exists. The only routes to one are:

1. The credentialed `POST /generate_apass` with `identityDataList` (Issue or Gateway Member), or
2. A Cleanverse-operated onboarding process outside these APIs.

`onboard.cleanverse.com` is the business enrolment front door: *"Join the Cleanverse network. Please note that you will be required to submit company-specific information to process your application."* — company onboarding, not developer signup. **[LIVE]**

---

## Part 5 — The rules engine: exactly what exists

This section answers the brief's question 4 definitively, from **on-chain bytecode and live calls**, not documentation.

### 5.1 There are two independent rule systems

| System | Applies to | Configure via | On-chain contract |
|---|---|---|---|
| **A-Token rules** | ERC-20 A-Token transfers | `/atoken/{add,remove}_rule`, `/atoken/rules` | **Policy** `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` |
| **Validator pool rules** | Any registered contract ("pool") | `/validator/{set,add,remove}_rule`, `/validator/rules`, `/validator/verify` | APass Compliance Validator (address not published) |

They use **the same rule object** but are enforced in different places. A-Token rules gate token movement automatically. Validator rules gate nothing by themselves — **your contract must call the validator**; it is an eligibility oracle for DeFi pools, not an automatic gate.

### 5.2 The rule struct — complete, from bytecode

Recovered by extracting `PUSH4` selectors from the Policy implementation and matching against computed keccak signatures: **[INFERRED, high confidence — 3 independent selector matches]**

```solidity
struct Rule {
    bytes2 allowedGroup;     // "" = no restriction
    bytes2 allowedSubGroup;  // "" = no restriction
    uint8  minTier;          // 0-99, 0 = no restriction
    uint8  minSubTier;       // 0-99, 0 = no restriction
}
```

Matched selectors:

| Selector | Signature |
|---|---|
| `0x011cc5e7` | `addRule(address,(bytes2,bytes2,uint8,uint8))` |
| `0x9fb5b88e` | `setRule(address,(bytes2,bytes2,uint8,uint8))` |
| `0x97012214` | `setRule((bytes2,bytes2,uint8,uint8))` *(on the A-Token itself)* |
| `0xe1fc07cc` | `removeRule(address,uint256)` |
| `0x550363ec` | `getRules(address)` |

Confirmed by decoding live `getRules()` output on Base Sepolia as a `Rule[]` of 4×32-byte words per element — it decodes cleanly into readable groups and sane tier numbers. **[LIVE]**

### 5.3 The complete list of rule primitives — there are four

| Primitive | Type | Range | Semantics **[DOC]** |
|---|---|---|---|
| `allowed_group` | `bytes2` | `""` or exactly 2 chars, **case-sensitive** | User allowed if their A-Pass `group` matches |
| `allowed_sub_group` | `bytes2` | `""` or exactly 2 chars, **case-sensitive** | User allowed if their A-Pass `subGroup` matches |
| `min_tier` | `uint8` | 0–99 | User allowed if their A-Pass `tier` is **greater than** this value |
| `min_sub_tier` | `uint8` | 0–99 | User allowed if their A-Pass `subTier` is greater than this value |

Multiple rules per token are supported (`getRules` returns an array; `add_rule` appends; `remove_rule` takes an index).

> **The docs' wording for `min_tier` is "greater than", not "greater than or equal".** So `min_tier: 30` admits tier 31+, not tier 30. **[DOC]** — not independently verified. Assume strict `>` and set your thresholds one below your intended floor. Also note the v5.2 text for `min_sub_tier` says *"a user is allowed if the user's **A-Pass tier** is greater than this value"* — almost certainly a copy-paste error for subTier, but it is what the doc says.

### 5.4 What does NOT exist in the rules engine

Verified by exhaustive selector extraction on the Policy implementation (94 candidate selectors) and by decoding live rule data:

| Claimed primitive | Verdict |
|---|---|
| **Country allow-list / deny-list** | **DOES NOT EXIST** on-chain. No country field in the rule struct, no country-related selector on the Policy contract. |
| **`is_black_list` flag** | **NOT FOUND** anywhere: not in the v5.2 docs, not in the on-chain struct, not in any of the 12 reference implementations (grepped for `is_black_list`, `isBlackList`, `allowed_countries`, `denied_countries`, `country_rule` — zero hits outside unrelated `typescript@5.6.3` version strings). |
| **Expiry as a rule** | Not a rule primitive. A-Pass expiry is a property of the pass (`expirationTime`), not of a token rule. |
| **Amount limits / velocity / thresholds** | **DO NOT EXIST.** No min/max amount, no daily cap, no velocity control anywhere. |
| **Pause as a rule** | Not a rule. Pause is separate state — `Policy.setPaused(address,bool)` / `isPaused(address)` and `/atoken/set_paused`. |
| **Per-address allow/deny list** | Does not exist. Blocking one wallet is done by freezing its A-Pass, which blocks it for **every** A-Token at once. |
| **Time-of-day / jurisdiction / purpose-code rules** | Do not exist. |

**On the AMBIT "API v5.6 country allow/deny rules with `is_black_list`" claim:** it could not be substantiated. Our best documentation is **v5.2 (2026-06-03)**, whose revision history runs v4.0 → v5.0 → v5.1 → v5.2 with no country rules at any version. The only country-shaped thing in the entire live system is the undocumented **`countries: []`** array on the Skills API `query_apass` response — an *attribute of the A-Pass*, empty on every pass we queried, and **not** an input to any rule. If a v5.6 exists it postdates our copy and adds a capability that is **not deployed on Monad testnet today**. Treat country rules as **NOT AVAILABLE**. **[LIVE + UNVERIFIED]**

### 5.5 What is actually configured on-chain right now

**Monad testnet — 0 of 30 A-Tokens have any rule.** **[LIVE]**

```
ausdc, SPT0001, mXAUt0, mCETES, mSYRUP, mEURW, CCUSD2, CAD, SPTFIX0728, CA, test,
CWUSD, CWRS01, MINV01, CWRS02, CWRS03, CVN, CSB1409, CSB145559, TLNB, CRAIL4791,
TLNCASH, ASSAYUSD, mUSDCA2M282, CLDT01, RUSDC623663, LGCPROP1, RCP342535, MUBOND, AAFAL
  → every single one: rules = []
```

All 30 **are** registered with the Policy contract (`isTokenRegistered` → `true`), so the hook is wired; there is simply nothing in it.

**Base Sepolia — 36 of 45 sampled A-Tokens DO have rules.** Real examples: **[LIVE]**

```
HS001     rules=[{group:"AA", subGroup:"AA", minTier:10, minSubTier:10}]
HSTT1     rules=[{group:"A",  subGroup:"A",  minTier:10, minSubTier:10},
                 {group:"a",  subGroup:"a",  minTier:0,  minSubTier:0}]
tUSDC     rules=[{group:"aa", subGroup:"zz", minTier:99, minSubTier:99}]
TSGD      rules=[{group:"CV", subGroup:"",   minTier:0,  minSubTier:0},
                 {group:"",   subGroup:"",   minTier:0,  minSubTier:0}]
ATT34824  rules=[{group:"",   subGroup:"",   minTier:30, minSubTier:0}]
TT72963   rules=[{group:"a",  subGroup:"a",  minTier:9,  minSubTier:9},
                 {group:"b",  subGroup:"b",  minTier:10, minSubTier:10}]
```

This proves the pipeline works end-to-end — and that **Monad is the neglected deployment**. If you demo "identity-gated RWA" on Monad using an existing A-Token, you are demoing a token with no rules on it.

### 5.5a — Rules do not behave as documented. Measure before you trust them.

Method: for each Base Sepolia A-Token, read **that token's own** `policy()` (not an assumed shared address), then call `getRules(token)` and `canTransfer(token, H, H, 1)` on that policy, where `H = 0x1111…1111` — a live A-Pass holder with **tier 50, subTier 10, group `""`, subGroup `""`, status 1, expiry 2027-07-27**. Result over 60 tokens: **[LIVE]**

| Token state | `canTransfer` = TRUE | Reverted |
|---|---|---|
| **rules = 0** | **13** | 3 (2× `ComplianceFailed`, 1× unresolved `0x81df4480`) |
| **rules ≥ 1** | **1** | **29** (25× `ComplianceFailed(token)`, 4× unresolved `0x649815a5`) |
| no `policy()` function at all | — | 14 tokens (older A-Token implementation, not policy-gated) |

**All 46 tokens that expose `policy()` point at the same contract** — `0x36489be45fa84f70a0c2bdb11d824be608cb12dd`, byte-for-byte the same address as on Monad. One shared, CREATE2-deterministic rules engine across chains. **[LIVE]**

Individually confirmed across **five different A-Pass holders** (tiers 5, 33, 50; groups `""` and `"ab"`; expiries 0 and 2027) against four ruled tokens — **20 of 20 combinations reverted `ComplianceFailed`**, while the same holders passed on a rule-free token 5 of 5 times.

The most damning single data point: **`TTT` carries the rule `{allowed_group:"", allowed_sub_group:"", min_tier:0, min_sub_tier:0}`** — the most permissive rule expressible — **and it rejected every holder tested, including tier 50.** Under the documented semantics ("empty = no restriction", "allowed if tier > min_tier") a tier-50 pass must pass. It does not.

**Interpretation — stated honestly.** Two explanations fit and we cannot separate them without the source (which is unverified on every explorer):

1. `allowed_group`/`allowed_sub_group` matching is stricter than "empty means unrestricted" — plausible for the many rules that specify a non-empty group (`AA`, `ab`, `CV`, `D`…) against holders whose group is empty, but it does **not** explain the all-empty `TTT` rule failing.
2. The rule-evaluation branch in the deployed Policy implementation is simply broken.

**What is certain, and is what you must plan around:** the empirically measured behaviour is that **a rule-bearing A-Token rejects nearly every A-Pass holder**, and the documented rule semantics do not predict live behaviour. This is very likely why all 30 Monad A-Tokens carry zero rules.

> **Practical consequence:** do not ship a design whose compliance story depends on A-Token rules until you have added a rule to a token you control and proven a transfer still succeeds for your own A-Pass. If you cannot, your options are (a) ship with zero rules and gate on A-Pass possession only, or (b) enforce tier/group **in your own contract** by reading `APass.getAPassData()` directly — which works today, needs no credentials, and is not subject to this defect.

Reproduce:

```bash
# Policy.getRules(atoken) — selector 0x550363ec
curl -s -X POST https://testnet-rpc.monad.xyz -H "Content-Type: application/json" -d '{
  "jsonrpc":"2.0","id":1,"method":"eth_call","params":[{
    "to":"0x36489be45fa84f70a0c2bdb11d824be608cb12dd",
    "data":"0x550363ec000000000000000000000000ac0893567d43c3e7e6e35a72803df05416c1f20d"
  },"latest"]}'
# -> 0x...0020...0000  (offset 32, length 0 == empty array)
```

---

## Part 6 — On-chain reality: what the contracts actually enforce

**This is the section that matters most for trust assumptions.** The distinction between what the API promises and what the chain enforces is large.

### 6.1 Everything is an upgradeable proxy

All five core contracts on Monad are **122-byte ERC-1967 UUPS proxies**, byte-identical, compiled with **Solidity 0.8.30**, using OpenZeppelin **v5.0.0** (`UPGRADE_INTERFACE_VERSION()` → `"5.0.0"`). The ERC-1967 *admin* slot is zero on all of them, confirming **UUPS** (upgrade authority lives in the implementation), not TransparentProxy. **[LIVE]**

| Contract | Proxy | Implementation | Impl size |
|---|---|---|---|
| AccessCore | `0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC` | `0xb099f7049517a9f886fdbc60cf4a9db33ff02f9a` | 7,083 B |
| A-Pass | `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` | `0x9406f5d46268ee6617f7ab28ed8ae0767d3415a3` | 10,001 B |
| aUSDC | `0xaC0893567D43C3E7e6e35a72803df05416C1f20D` | `0x5a520e9992d30416c33e2dcdc2d8f3befce426da` | 6,631 B |
| DepositGateway | `0x8e084646080a35347B2D053Dd72F550f12245c8B` | `0x56b7ae83aa9dd37e6e465d195c5a88b4da081cde` | 7,712 B |
| **Policy** | `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` | `0xc644e79e4c8ee94c4dee49b76f8591e994e58101` | 12,966 B |

```bash
# read the ERC-1967 implementation slot yourself
curl -s -X POST https://testnet-rpc.monad.xyz -H "Content-Type: application/json" -d '{
 "jsonrpc":"2.0","id":1,"method":"eth_getStorageAt","params":[
  "0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC",
  "0x360894a13ba1a3210667c828492db98dca3e2076cc3735a920a3ca505d382bbc","latest"]}'
```

**Ownership:** `AccessCore.owner()` and `DepositGateway.owner()` both return
**`0x050f11c22e323da6c06d832f5fade11f5813a59f`**, with `pendingOwner() == address(0)`. They use OpenZeppelin `Ownable2Step`. **[LIVE]**

> **Trust assumption you cannot engineer around:** a single Cleanverse-controlled address can upgrade the A-Pass contract, the Policy contract, the AccessCore and every A-Token, changing transfer semantics, minting, or freezing arbitrarily, with **no timelock and no multisig visible on-chain**. Anything you build inherits that. Say so in any risk section you write; do not claim the compliance guarantees are trustless.

**No verified source is published.** `testnet.monadvision.com` is behind Cloudflare, `monadexplorer.com` redirects, and `api-testnet.monadscan.com` only serves a deprecation notice. Every ABI in this document was recovered from bytecode. **[LIVE]**

### 6.2 A-Pass — soulbound, address-keyed, no on-chain metadata

ERC-721 (`supportsInterface(0x80ac58cd)` present) + AccessControl + UUPS. `name()` = `"A-Pass"`, `symbol()` = `"APASS"`. **[LIVE]**

Recovered interface (selected):

| Selector | Signature | Confidence |
|---|---|---|
| `0xf1537686` | `getTokenId(address)` | **[LIVE]** verified |
| `0x7a28eae6` | `hasAPass(address)` | **[LIVE]** verified |
| `0x6a069f61` | `getAPassData(address)` | **[LIVE]** verified |
| `0x8d1fdf2f` | `freeze(address)` | **[INFERRED]** 4byte |
| `0x45c8b1a6` | `unfreeze(address)` | **[INFERRED]** 4byte |
| `0x74a8f103` | `revoke(address)` | **[INFERRED]** 4byte |
| `0x82aefa24` | `ISSUER_ROLE()` → `0x114e74f6ea3bd819998f78687bfcb11b140da08e9b7d222fa9c1f1ba1f2aa122` | **[LIVE]** |
| `0x077f224a` | `initialize(string,string,address)` | **[INFERRED]** 4byte |

**`getTokenId(address) == uint256(address)`.** For `0x1111…1111` it returns `97433442488726861213578988847752201310395502865` = the address itself. There is exactly one A-Pass per address and its id is derived, not sequential. `ownerOf(1)` reverts `ERC721NonexistentToken(1)`. **[LIVE]**

**A-Pass is soulbound:** **[LIVE]**

```
transferFrom(holder, other, tokenId)  → revert 0xc8fb0862  TokenNotTransferable()
approve(other, tokenId)               → revert 0xc8fb0862  TokenNotTransferable()
```

**`tokenURI(tokenId)` returns the empty string.** There is no on-chain metadata, no attribute JSON, no image. Anything that reads A-Pass attributes must call `getAPassData` or the API. **[LIVE]**

#### The on-chain A-Pass record

`getAPassData(address)` returns 10 words. Live output for `0x1111…1111` on Monad, decoded: **[LIVE]** (field names **[INFERRED]** by matching the documented `query_apass` response shape)

| Word | Raw | Decoded | Field |
|---|---|---|---|
| 0 | `…0001` | 1 | `status` (1 = active, 2 = frozen) |
| 1 | `…0014` | 20 | `tier` |
| 2 | `…0032` | 50 | `subTier` |
| 3 | `…0000` | `0x0000` | `group` (bytes2, empty) |
| 4 | `4344…` | `"CD"` | `subGroup` (bytes2) |
| 5 | `…6fd24a3c` | 1876052540 → **2029-06-13 13:42:20 UTC** | `expirationTime` |
| 6 | `…6a2eafbe` | 1781444542 → **2026-06-14 13:42:22 UTC** | `issuedAt` |
| 7 | `0000…` | empty | `previousKycHash` |
| 8 | `4249a133…` | hash | `currentKycHash` |
| 9 | `…0000` | 0 | reserved |

For `0x2222…2222` both hash words are populated, confirming word 7 is a previous-KYC slot.

Calling it for an address with no A-Pass reverts `0xfb524a44` with the address appended (an `APassNotFound(address)`-shaped custom error; exact name not resolved).

**So tier, subTier, group, subGroup, expiry, status and KYC hash ARE all on-chain** — just not in `tokenURI`. Anyone can read another wallet's compliance attributes from the chain. There is no privacy here.

Reproduce:

```bash
curl -s -X POST https://testnet-rpc.monad.xyz -H "Content-Type: application/json" -d '{
 "jsonrpc":"2.0","id":1,"method":"eth_call","params":[{
  "to":"0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9",
  "data":"0x6a069f610000000000000000000000001111111111111111111111111111111111111111"
 },"latest"]}'
```

### 6.3 The Policy contract — the real gate

`0x36489be45fa84f70a0c2bdb11d824be608cb12dd`. **Not in any documentation or config.** Found via `aUSDC.policy()`. Recovered interface: **[LIVE]** / **[INFERRED]**

| Selector | Signature | Confidence |
|---|---|---|
| `0x6d62a4fe` | `canTransfer(address token, address from, address to, uint256 amount)` | **[LIVE]** |
| `0x550363ec` | `getRules(address token)` | **[LIVE]** |
| `0x011cc5e7` | `addRule(address,(bytes2,bytes2,uint8,uint8))` | **[INFERRED]** |
| `0x9fb5b88e` | `setRule(address,(bytes2,bytes2,uint8,uint8))` | **[INFERRED]** |
| `0xe1fc07cc` | `removeRule(address,uint256)` | **[INFERRED]** |
| `0x09824a80` | `registerToken(address)` | **[INFERRED]** 4byte |
| `0x26aa101f` | `isTokenRegistered(address)` | **[LIVE]** |
| `0x89eba0d2` | `setPaused(address,bool)` | **[INFERRED]** 4byte |
| `0x5b14f183` | `isPaused(address)` | **[LIVE]** |
| `0x46de0fb1` | `isFrozen(address,address)` | **[LIVE]** |
| `0x8eecfafa` | `apass()` → `0xba82d189540cac9dc6ff46b6837cac1bfdec58b9` | **[LIVE]** |
| `0x04a0fb17` | `FACTORY_ROLE()` → `0xdfbefbf47cfe66b701d8cfdbce1de81c821590819cb07e71cb01b6602fb0ee27` | **[LIVE]** |

Custom errors: `0x259ba1ad` = `TokenNotRegistered()`, `0xa6725971` = `NoAPass(address)`.

### 6.4 `canTransfer` — proven semantics

Live truth table against `aUSDC` on Monad (which has **zero** rules): **[LIVE]**

| from | to | Result |
|---|---|---|
| A-Pass holder | A-Pass holder | `true` |
| A-Pass holder | **no A-Pass** | **revert `NoAPass(0xdead…beef)`** |
| **no A-Pass** | A-Pass holder | **revert `NoAPass(0xdead…beef)`** |
| `address(0)` (mint) | A-Pass holder | `true` |
| A-Pass holder | `address(0)` (burn) | `true` |
| `address(0)` | **no A-Pass** | **revert `NoAPass(…)`** |
| any | any, **unregistered token** | **revert `TokenNotRegistered()`** |

**Therefore the evaluation order is:**

1. Token must be registered with the Policy → else `TokenNotRegistered()`.
2. Both non-zero parties must hold an A-Pass → else `NoAPass(address)`.
   `address(0)` is exempt so mint and burn work.
3. Rules (if any) are evaluated against A-Pass attributes.
4. **With zero rules, the result is `true`** — the policy **fails open** once both parties hold a pass.

> **The default posture is permissive.** An A-Token with no rules is an ERC-20 restricted to A-Pass holders and nothing more. Not by tier, not by group, not by jurisdiction. Every Monad A-Token is in exactly this state.

**And the non-default posture is broken.** Once a rule exists, step 3 rejects nearly every holder with `ComplianceFailed(token)` (`0x8a4e1859`) — see [§5.5a](#55a--rules-do-not-behave-as-documented-measure-before-you-trust-them). So in practice an A-Token today is either *"any A-Pass holder"* or *"effectively nobody"*. There is no working middle ground via the on-chain rules engine.

### 6.5 The gate is live in the token, not just a view

This is the proof that the policy is actually enforced in `_update`, not merely advisory: **[LIVE]**

```bash
# holder -> holder (both have A-Pass, sender has 0 balance)
eth_call aUSDC.transfer(0x2222…, 1) from 0x1111…
  → revert 0xe450d38c  ERC20InsufficientBalance(0x1111…, 0, 1)     ← policy PASSED, failed on balance

# holder -> wallet with no A-Pass
eth_call aUSDC.transfer(0xdead…beef, 1) from 0x1111…
  → revert 0xa6725971  NoAPass(0xdeadbeef…)                        ← policy BLOCKED
```

The A-Pass check fires **before** the balance check. This is a genuine on-chain transfer restriction.

### 6.6 aUSDC (A-Token) interface

ERC-20 + AccessControl + UUPS. `name()` = `"Access USDC"`, `symbol()` = `"aUSDC"`, `decimals()` = 6. **[LIVE]**

| Selector | Signature |
|---|---|
| `0x0505c8c9` | `policy()` → `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` |
| `0x7d4163d3` | `setPolicy(address)` |
| `0x6d62a4fe` | `canTransfer(address,address,address,uint256)` (delegates to Policy) |
| `0x97012214` | `setRule((bytes2,bytes2,uint8,uint8))` |
| `0x40c10f19` | `mint(address,uint256)` |
| `0x9dc29fac` | `burn(address,uint256)` |
| `0xd5391393` | `MINTER_ROLE()` → `0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6` |
| `0x651d8366` | `initialize(string,string,address,address,uint8)` |

`MINTER_ROLE` is the standard `keccak256("MINTER_ROLE")`.

**Live supply on Monad: `totalSupply()` = `0x06af1ee0` = 112,205,536 base units = 112.205536 aUSDC.** And `AccessCore.getTotalDeposited(aUSDC)` returns **exactly the same number** — 1:1 backing holds, on a supply of roughly one hundred dollars. **[LIVE]**

### 6.7 AccessCore

Ownable2Step + UUPS. `UPGRADE_INTERFACE_VERSION()` = `"5.0.0"`. **[LIVE]**

| Selector | Signature | Confidence |
|---|---|---|
| `0x69328dec` | `withdraw(address aToken, uint256 amount, address recipient)` | **[LIVE]** matches official `access_core.md` ABI |
| `0x3bc1f1ed` | `deposit(address,address,uint256,address)` | **[INFERRED]** 4byte |
| `0x0c9c31bd` | `getTotalDeposited(address)` | **[LIVE]** |
| `0x40c10f19` / `0x9dc29fac` | `mint` / `burn` | **[INFERRED]** |
| `0x8da5cb5b` / `0xf2fde38b` / `0x79ba5097` / `0xe30c3978` | `owner` / `transferOwnership` / `acceptOwnership` / `pendingOwner` | **[LIVE]** |

Errors: `ZeroAmount()` `0x1f2a2005`, `ZeroAddress()` `0xd92e233d`, `SafeERC20FailedOperation(address)` `0x5274afe7`.

The official skill ships only `withdraw` + the `Withdraw` event. The real contract has ~30 functions. The published ABI is a deliberate subset. **[LIVE]**

`Withdraw(address indexed aToken, address indexed originToken, uint256 amount, address indexed recipient, bytes32 data)` — the `data` field is undocumented. **[DOC]**

### 6.8 DepositGateway — a CREATE2 account factory

Ownable2Step + UUPS. **[LIVE]** / **[INFERRED]**

| Selector | Signature |
|---|---|
| `0x9859387b` | `createAccount(address)` |
| `0xfbcbc0f1` | `getAccount(address)` |
| `0xaaf10f42` | `getImplementation()` → `0xd1a9186b6e588e3dc3580845ff4aa44c9e377316` |
| `0x9870d7fe` / `0xac8a584a` / `0x6d70f7ae` | `addOperator` / `removeOperator` / `isOperator` |
| `0x6d4a6cb6` | `setAccessCore(address)` |
| `0xbeabacc8` | `transfer(address,address,uint256)` |

`getAccount(0x1111…1111)` → `0x7a49575e0e57c601e6191217cf8a95e7bba5f7b8`. Error `FailedDeployment()` `0xb06ebf3d` confirms CREATE2 clone deployment. **[LIVE]**

This explains why `query_deposit_address` answers for any address: it is a deterministic address derivation, not a database lookup.

### 6.9 The off-chain / on-chain split — the table that matters

| Control | Enforced on-chain? | Enforced off-chain? | Notes |
|---|---|---|---|
| Both parties hold an A-Pass | **YES** — `NoAPass(address)` revert | yes | The only default guarantee |
| A-Token registered with Policy | **YES** — `TokenNotRegistered()` | — | |
| Minimum tier / sub-tier | **Only if a rule was added.** 0/30 on Monad | yes, `verify_apass` | |
| Allowed group / sub-group | **Only if a rule was added.** 0/30 on Monad | yes, `verify_apass` | |
| A-Pass frozen | Likely — `Policy.isFrozen`, `APass.freeze` exist | yes, `update_status` | **[UNVERIFIED]** no frozen pass available to test against |
| A-Pass expired | Likely — `expirationTime` is on-chain | yes, `verify_apass` code 3 | **[UNVERIFIED]** same reason |
| A-Token paused | **YES** — `Policy.isPaused` / `setPaused` | yes, `atoken/is_paused` | |
| **Country / jurisdiction** | **NO** | **NO** | Does not exist in either layer |
| **Amount limits, velocity, thresholds** | **NO** | **NO** | Do not exist anywhere |
| **Institution deposit whitelist** | **NO** | **YES only** | Enforced by Cleanverse's off-chain indexer at deposit time |
| **Travel Rule data** | **NO** | **YES only** | A PDF from a partner endpoint |
| **Blacklist / `blacklist_reason`** | **NO** | Endpoint exists, never observed populated | |
| **Validator pool rules** | Only if **your** contract calls the validator | yes, `validator/verify` | Not automatic |

**The load-bearing sentence:** the only compliance property the chain guarantees for free is *"both parties hold an A-Pass."* Everything richer is either an optional on-chain rule that nobody has configured on Monad, or an off-chain API call your own code must make and honour. If your design says "compliance is enforced at the token level", that is true only in the weakest sense unless you add rules yourself.

---

## Part 7 — Reference implementations: what to copy and what is wrong

12 prior hackathon projects were reviewed. **Most of the Cooperate-API integrations were never executed** — the authors had no credentials either.

### 7.1 Quality ranking

| Repo | Surface used | Real or mocked | Verdict |
|---|---|---|---|
| **payzon-cleanverse-hackathon** | Cooperate (33 routes) | Code correct, **never run** (no credentials) | **Copy this.** Also contains `docs.md` — the full v5.2 official guide. The single most valuable artefact in the corpus. |
| **cordon** | Skills API | **REAL** — `scripts/day0.ts` says *"Hits the REAL Cleanverse sandbox — no mocks"* | **Copy this** for the Skills API. Correct types, correct `0002`-means-absent handling. Published as `@usecordon/cleanverse`. |
| councilpay | Cooperate | Unrun; **has field-name bugs** | Useful for the AES helper only. See below. |
| compliance-router | Skills + invented tiers | Partly real; **tier model is fabricated** | Do not copy the tier semantics. |
| payhub | Cooperate | **Mock by default** — `const MOCK = !APP_ID || !API_KEY` | Honest about it. Good mock-fixture pattern. |
| cleanverse-settlement-desk | Cooperate | **Mock-with-fallback** — `liveOrMock()` silently degrades | Dangerous pattern; a failed live call looks like success. |
| cleanmandate / -icohangar | **Fictional API** | **Mock by default** | See below. |
| cx402, verified-trade, Cleanverse-Hackathon, PayAgent | mixed | mostly unrun | Low value. |

### 7.2 Bugs in reference code that will cost you hours

**councilpay** — `src/lib/cleanverse/api.ts` uses wrong field names throughout. These calls would fail against the real API: **[CODE]**

| councilpay sends | Real API expects |
|---|---|
| `{chain, atokenAddress}` to `/atoken/rules` | `{chain, atoken_address}` |
| `{chain, atokenAddress, paused}` to `/atoken/set_paused` | `{chain, atoken_address, paused}` |
| `{chain, poolAddress, address}` to `/validator/verify` | `{chain, contract_address, user_address}` |
| `{chain, poolAddress}` to `/validator/rules`, `/validator/is_register` | `{chain, contract_address}` |
| `POST /query_institution_whitelist` | `POST /query_institution_white_list` (404 otherwise) |
| `/download_travel_rule` with `{txHash}` only | also requires `wallet{chain,address}` |

**cleanmandate** — `docs/CLEANVERSE_INTEGRATION.md` targets *"Cleanverse API v3"* with endpoints **that do not exist**: `POST /apass/verify`, `POST /ccp/pre-check`, `POST /atoken/transfer`. There is no CCP ("Compliance Control Plane") endpoint anywhere in the real API. It runs `CLEANVERSE_MODE=mock` by default. **Do not use it as an API reference.** Its own doc admits: *"API documentation requires a Cleanverse invitation code."* **[CODE]**

**compliance-router** — invents `TIER_1` / `TIER_2` / `TIER_3` string tiers with AML thresholds ($10K / $3K / $1K), max amounts ($50K / $20K / $10K) and per-tier Travel Rule field lists. **None of this is Cleanverse.** Real tiers are numeric strings 0–99 with no published meaning, and Cleanverse has no AML-threshold concept at all. Its README presents these as if they were platform behaviour. **[CODE]**

**cordon** annotates tier `"28"` with display name `"Silver"` and its smoke test references *"verified identity (Silver / tier 28)"*. No Cleanverse source defines tier names. Treat as the project's own convention. **[CODE]**

### 7.3 Consensus facts across implementations

Where independent projects agree, confidence is higher:

- AES-256-CBC / PKCS7 / **16 zero bytes IV** / base64-decoded api-key — payzon, councilpay, compliance-router, cx402, settlement-desk all implement it identically. **High confidence.**
- Header is `api-id`; env vars conventionally `CLEANVERSE_API_ID` (or `CLEANVERSE_APP_ID`) and `CLEANVERSE_API_KEY`.
- `{code, message, data}` envelope with `0000` = success.
- All treat the Cooperate API as **server-side only** — payzon's gateway README is explicit: *"Browser code must call `/api/cleanverse/*` routes and must never call Cleanverse directly."* **Correct: the api-key must never reach a browser.**
- payzon applies its own client-side rate limit of **10 requests/minute per IP on encrypted endpoints** — a self-imposed guard, not a Cleanverse limit. **[CODE]**

### 7.4 No leaked credentials

Grepping all 12 repos found **no committed `api-id` or `api-key`**. Every one reads from env and most ship a `.env.example` with blanks. **You cannot borrow credentials from the reference corpus.** **[LIVE]**

---

## Part 8 — WHAT YOU CAN BUILD ON CLEANVERSE TODAY

The definitive section. Three buckets, brutally precise.

---

### 8.A — WHAT WORKS TODAY, WITH NO CREDENTIALS

Everything here was executed live during this research. It works right now, on `uatapi.cleanverse.com` and Monad/Base testnet, with zero Cleanverse relationship.

#### Reads from the open Skills API

| Capability | Endpoint | Caveat |
|---|---|---|
| Enumerate 8 chains, all contract addresses, all tokens, RPC + explorer URLs | `query_chain_config` | No filtering; 66 KB every call — **cache it** |
| Discover every A-Token on any chain (30 on Monad, 102 on Base) | `query_chain_config` → `token_category == "atoken"` | |
| Read any wallet's A-Pass: tier, subTier, group, subGroup, status, expiry, KYC hash, `countries` | `query_apass` | Per-chain. `0002 apass not found` = "no pass", not an error |
| Distinguish A-Token from Wrapped A-Token | `a_symbol == ""` means no origin token | |
| Get a deposit address for any wallet | `query_deposit_address` | Returns one for **any** address — not proof of enrolment |
| Read the institution deposit whitelist | `query_deposit_institutions` | 40 entries on Base (6 junk), 4 on Monad (3 junk) |
| Check registration + blacklist fields | `query_user` | `status` always 0, `blacklist_reason` always empty in the sandbox |
| Get the onboarding URL | `get_magiclink` | Constant string, no token |

No rate limit observed (100/100 at 20-way concurrency). Mean latency 1.4 s.

#### Reads and writes directly on-chain

| Capability | How |
|---|---|
| Check A-Pass possession | `APass.hasAPass(address)` `0x7a28eae6` |
| Read the full on-chain A-Pass record (status, tier, subTier, group, subGroup, expiry, issuedAt, KYC hashes) | `APass.getAPassData(address)` `0x6a069f61` |
| Get an A-Pass token id | `APass.getTokenId(address)` `0xf1537686` (== `uint256(address)`) |
| **Pre-flight any A-Token transfer** | `Policy.canTransfer(token, from, to, amount)` `0x6d62a4fe` on `0x36489be4…` |
| Read a token's compliance rules | `Policy.getRules(token)` `0x550363ec` |
| Check token registered / paused / frozen | `isTokenRegistered` `0x26aa101f`, `isPaused` `0x5b14f183`, `isFrozen` `0x46de0fb1` |
| Read 1:1 backing | `AccessCore.getTotalDeposited(aToken)` vs `aToken.totalSupply()` |
| Derive a user's deposit account | `DepositGateway.getAccount(address)` `0xfbcbc0f1` |
| **Move A-Tokens between A-Pass holders** | standard ERC-20 `transfer` / `transferFrom` — if you hold a balance |
| **Withdraw A-Token → origin token** | `AccessCore.withdraw(aToken, amount, recipient)` `0x69328dec` — if you hold a balance |
| Index all A-Token flows | ERC-20 `Transfer` events + `AccessCore.Withdraw` |
| Detect a Cleanverse contract upgrade | watch ERC-1967 slot `0x360894a1…` on the 5 core proxies |

#### Products that are genuinely buildable right now

1. **A compliance/eligibility read layer.** Screen any wallet against A-Pass state on any of 8 chains, on-chain or via API. Cordon already ships this. Fully functional today.
2. **A pre-flight transfer simulator.** `Policy.canTransfer` is a free, public, exact answer to "will this A-Token transfer succeed?" — no credentials, no gas. This is the strongest primitive available without a partnership.
3. **A rules/attestation explorer.** Read and display every A-Token's rules across chains. The Base vs Monad rules gap is a real, demonstrable finding.
4. **An indexer / analytics product** over A-Token transfers, deposits, withdrawals and A-Pass issuance on any supported chain.
5. **A wallet or agent guard** that refuses to construct a transfer that `canTransfer` says would revert — better UX than a failed transaction.
6. **Your own contracts that consume A-Pass as an identity oracle.** `hasAPass` and `getAPassData` are public views. You can gate your own pool, vault or market on A-Pass tier **without any Cleanverse credential and without the Validator module at all**. This is the single most under-used path in the reference corpus: everyone reached for the credentialed Validator API when a plain `staticcall` to A-Pass would have done it.
7. **A monitoring product** that alerts on Cleanverse proxy upgrades or ownership changes — a real risk-surface given §6.1.

---

### 8.B — WHAT REQUIRES CREDENTIALS WE DO NOT HAVE

Everything here is blocked by an `api-id` + `api-key` obtained through `onboard.cleanverse.com` (company documentation required), plus a role grant, plus IP allowlisting.

#### Blocked by Cooperate API credentials

| Capability | Endpoint | Minimum role |
|---|---|---|
| **Issue an A-Pass to a wallet** | `/generate_apass` | Gateway Member |
| Freeze / unfreeze an A-Pass | `/update_status` | Gateway Member |
| Add a wallet to the blacklist | `/blacklist/add` | ? (undocumented) |
| **Launch a new A-Token** | `/atoken/launch` | **Issue Member** |
| **Launch a Wrapped A-Token** | `/atoken/launch_wrapped_atoken` | **Issue Member** |
| Register an existing token as an A-Token | `/atoken/register_atoken` | **Issue Member** + owner signature |
| **Add / remove compliance rules** | `/atoken/add_rule`, `/atoken/remove_rule` | **Issue Member** |
| Pause / unpause an A-Token | `/atoken/set_paused` | **Issue Member** |
| Manage the institutional deposit whitelist | `/atoken/add_whitelist_for_institutional` | **Issue Member** |
| Register / rule / pause a Validator compliance pool | `/validator/*` mutations | **Issue Member** + owner signature |
| `verify_apass` — the clean "can this wallet hold this A-Token" check | `/verify_apass` | any role |
| `validator/verify`, `validator/rules`, `validator/is_register` | `/validator/*` reads | Issue Member |
| Cleanverse-indexed transaction history with institution attribution | `/query_txs`, `/query_institution_txs` | any role |
| **Travel Rule / Transaction report PDFs** | `/download_travel_rule` | any role |
| Testnet token faucet | `/faucet` | any role (~24 h cooldown) |
| `atoken/rules`, `atoken/is_paused`, `query_deposit_atoken_list`, `query_institution_white_list` | reads | any role |

> Note several of these have **free on-chain equivalents**: `atoken/rules` ≈ `Policy.getRules`, `atoken/is_paused` ≈ `Policy.isPaused`, `verify_apass` ≈ `Policy.canTransfer`, `query_deposit_atoken_list` ≈ `query_chain_config`. **Prefer the chain.** The genuinely credential-only capabilities are: issuing A-Passes, launching A-Tokens, mutating rules, institution attribution on transactions, and Travel Rule PDFs.

#### Blocked by the KYC gate (not the same wall)

| Capability | Blocker |
|---|---|
| Self-serve an A-Pass for a fresh wallet on **any** chain | `POINTS_001 Financial authentication information not found` |
| Get an A-Pass on **Monad, hashkey, platon, avalanche** by any self-serve route | `BIZ_008 Unsupported chain types` |
| Use `register_data` on the open Skills API | `Please register Apass first!` |
| Hold or receive **any** A-Token, anywhere | on-chain `NoAPass(address)` revert |

> **This is the real bottleneck, and it is worse than the credential wall.** Even with an api-id you must call `generate_apass` with real `identityDataList` KYC data to create a pass. There is no test-mode, no self-serve, no faucet for A-Passes. **Without at least one A-Pass-holding wallet you cannot hold, receive, send, mint or withdraw a single A-Token.** Any demo involving actual A-Token movement requires Cleanverse to have issued you a pass first.
>
> If you need working A-Pass wallets, **that is the first thing to ask Cleanverse for** — before api credentials, before Issue Member status. And it must be on **Monad** specifically, because no self-serve path reaches Monad at all.

---

### 8.C — WHAT DOES NOT EXIST

Do not plan any of this. It is not gated — it is absent.

#### Absent from the platform entirely

| Thing | Reality |
|---|---|
| **A production API** | `api.cleanverse.com/api/{skills,cooperate}` → HTTP 500 `No static resource`. Sandbox only. **[LIVE]** |
| **Mainnet deployment** | All 8 configured chains are testnets/devnets. No mainnet contract addresses are published anywhere. **[LIVE]** |
| **Country / jurisdiction rules** | No country field in the on-chain rule struct; no country selector on the Policy contract; nothing in v5.2 docs. The `countries: []` array on `query_apass` is an A-Pass attribute, always empty, and is not a rule input. **[LIVE]** |
| **`is_black_list` rule flag** | Not in the docs, not on-chain, not in any of 12 reference repos. Unsubstantiated. **[LIVE]** |
| **Amount limits, velocity caps, AML thresholds** | Do not exist in any layer. `compliance-router`'s $10K/$3K/$1K tiers are that project's invention. **[LIVE]** |
| **Per-address allow/deny lists on a token** | Do not exist. The only per-wallet lever is freezing its A-Pass, which affects every A-Token at once. **[LIVE]** |
| **Rule updates** | `add_rule` is create-only; duplicates are rejected; there is no update. Remove-by-index then re-add. **[DOC]** |
| **A `/ccp/pre-check` or "Compliance Control Plane" endpoint** | Fiction, from `cleanmandate`. Not in the route table. **[LIVE]** |
| **`/atoken/transfer`, `/apass/verify` (v3-style routes)** | 404. Do not exist. **[LIVE]** |
| **`query_institution_whitelist`** | 404. The real path is `query_institution_white_list`. **[LIVE]** |
| **Arbitrum / Avalanche support** | Not in `query_chain_config`, despite `SKILL.md` and the Cooperate docs listing them. (Arbitrum *is* accepted by the magic-link BFF — the two systems disagree.) **[LIVE]** |
| **USDT on Base or Monad** | `query_deposit_institutions(base, usdt)` → empty. Only USDC. **[LIVE]** |
| **On-chain A-Pass metadata** | `tokenURI` returns `""`. No image, no attributes JSON. **[LIVE]** |
| **A transferable A-Pass** | Soulbound — `TokenNotTransferable()`. **[LIVE]** |
| **Verified contract source** | Not published on any Monad explorer. Every ABI here came from bytecode. **[LIVE]** |
| **Public API documentation** | `docs.cleanverse.com` is invitation-gated. The `clevrpay` skill repo covers only the 7 open Skills endpoints. **[LIVE]** |
| **A published tier taxonomy** | Tier is a numeric string 0–99 with **no documented meaning anywhere**. "Silver", "TIER_1" etc. are project inventions. **[LIVE]** |
| **A rules engine on Monad** | 0 of 30 A-Tokens have a single rule. The capability exists; nothing uses it on Monad. **[LIVE]** |
| **A *working* tier/group rules engine anywhere** | On Base, 29 of 30 rule-bearing A-Tokens reject a tier-50 A-Pass holder, including one whose rule is entirely empty. Documented semantics do not predict live behaviour. **Do not plan a product on A-Token rules without proving a transfer works first.** **[LIVE]** |
| **A production API, a mainnet deployment, a published audit, or a financial licence** | None of these exist. See [Part 10](#part-10--the-company). **[LIVE]** |
| **`data` typing consistency** | `data` is sometimes an object, sometimes `""`, sometimes the **string** `"{}"`. Parse defensively. **[LIVE]** |

#### Terminology with no verified referent

The following appear in Cleanverse-adjacent marketing and hackathon materials. **None resolves to a callable endpoint, a deployed contract, or a documented product surface in anything examined here.** Treat every one as unverified positioning until Cleanverse shows otherwise:

- **"Gateway Network"** — the only concrete referent found is the **Gateway Member** integration role in the v5.2 docs (a permission tier: A-Pass Management + Common Queries). No network product. **[DOC]**
- **"Clean Payment Rails"** — no endpoint, no contract, no doc section. **NOT FOUND**
- **"Playground"** — no endpoint, no host, no doc section. **NOT FOUND**
- **"Agent Skill Framework"** — the only artefact is the `clevrpay` Claude Skill at `github.com/cleanverseorg/clevrpay` (a `SKILL.md` + 6 reference markdown files + one Python helper). That is a skill *package*, not a framework. **[LIVE]**
- **"CVI" / "CVA"** — appear in hackathon judging criteria ("CVI/CVA integration depth 30%"). **No expansion of these acronyms was found in any Cleanverse documentation, the skill repo, the v5.2 API guide, or any of 12 reference implementations.** **NOT FOUND**
- **"CCP"** — used by `cleanmandate` as "Compliance Control Plane" with `/ccp/pre-check`. That endpoint does not exist. The acronym does not appear in the official v5.2 guide. **NOT FOUND**

> If any of these terms appears in a brief you are answering, ask what it maps to before designing against it. The honest answer today is that the shipped product is: A-Pass (soulbound identity NFT) + A-Token (policy-gated ERC-20) + AccessCore (1:1 wrap/unwrap) + DepositGateway (deterministic deposit accounts) + a partner REST API. Everything else is naming.

---

## Part 9 — Practical guidance

### 9.1 Rules for building on this stack

1. **Never hardcode addresses.** Read `query_chain_config` at runtime and cache. Even the official skill says live config wins.
2. **Never use Cleanverse's `rpc_url`.** It leaks their Alchemy key. Use your own.
3. **Always send a browser `User-Agent`,** or Cloudflare returns `403 error code: 1010`.
4. **Always send `chain`** to `query_deposit_address`, or you get an HTTP 500.
5. **Treat `0002` + `apass not found` as a value, not an error.**
6. **Handle `data` being `""`, `"{}"` or an object.**
7. **Prefer the chain over the API** wherever both can answer — it is free, uncredentialed, faster, and cannot be rate-limited. `Policy.canTransfer` beats `verify_apass` for pre-flight.
8. **Never put the api-key in a browser.** Server-side gateway only, per payzon's pattern.
9. **Register your egress IP** with Cleanverse before deploying — 403 also means "unallowed IP", which will break serverless deployments with rotating egress.
10. **Cache `query_chain_config`.** 66 KB per call, ~1.4 s.
11. **Launch A-Tokens days ahead.** Approval is asynchronous and manual; `ISSUED` is the only success state.
12. **After `ISSUED`, grant `MINTER_ROLE` yourself.** Nothing can be minted until you do — to your minter for a standard A-Token, to `access_core` for a wrapped one.
13. **If you need on-chain rules on Monad, you must add them.** No existing Monad A-Token has any.
14. **Do not claim trustlessness.** Every contract is a UUPS proxy owned by one EOA with no timelock.
15. **Set `min_tier` one below your intended floor** — the comparison is documented as strict `>`.

### 9.2 The exact asks for Cleanverse, in priority order

1. **A-Pass–holding wallets on Monad testnet.** Without this you cannot move a single A-Token. Nothing else unblocks this — no self-serve path reaches Monad, and every path anywhere is KYC-gated. **This is the blocker.**
2. **`api-id` + `api-key` for UAT, with your server's egress IP allowlisted.** Hackathon registration claims *"Instant Onboarding — Register and receive your API access and full technical documentation instantly by automated email."* **Register first and check that email before assuming you need a sales conversation** — it may deliver both the credentials and the docs invitation code.
3. **The `Issue Member` role** if you need to launch an A-Token or mutate rules. Gateway Member and Service Partner cannot.
4. **An explanation of the A-Token rule defect.** Ask directly: *"Here is a token with rule `{"","",0,0}` and a holder with tier 50 — `canTransfer` reverts `ComplianceFailed`. What is the actual predicate?"* Until answered, do not design around A-Token rules. See [§5.5a](#55a--rules-do-not-behave-as-documented-measure-before-you-trust-them).
5. **The docs invitation code** for `docs.cleanverse.com`, and confirmation of the current doc version — specifically whether a **v5.6** exists and whether it adds country rules or `is_black_list`.
5. **Confirmation that `api.cleanverse.com` production is intentionally offline**, and what the real production base URL is if one exists.
6. **The published meaning of tier values 0–99**, and of group/subGroup codes.
7. **The Policy contract address per chain**, since it is not in `query_chain_config`.

### 9.3 Reproducing this research

All probe scripts are in `C:\Users\prate\cleanverse\research\06-cleanverse\probe\`:

| Script | Purpose |
|---|---|
| `probe_skills.py`, `probe2.py`, `probe3.py` | Skills API endpoint + error-code matrix |
| `probe4.py` | Cooperate API auth-surface probe |
| `cvenum.py`, `cvenum2.py`, `cvenum3.py`, `cvenum4.py` | 404-vs-400 route enumeration (~250 paths) |
| `sel.py`, `resolve.py`, `fourbyte2.py`, `sigmatch.py`, `brute.py`, `brute2.py`, `brute3.py` | Selector extraction + signature recovery |
| `policy.py`, `policy2.py`, `getrules.py`, `monad_rules.py`, `base_rules.py` | Policy contract + rule sweeps |
| `apass.py`, `apass2.py`, `apassdata.py`, `cantransfer.py`, `ct2.py`, `final_chain.py` | A-Pass semantics, `canTransfer` truth table |
| `ml.py`, `apassflow.py`, `apassflow2.py`, `chaintest.py`, `fullflow.py` | Magic-link BFF discovery + full SIWE flow |
| `ratelimit.py` | Rate-limit / latency measurement |
| `chain_config.json` | Cached live chain config (2026-08-05) |

Primary sources:

- **`reference-impls/payzon-cleanverse-hackathon/docs.md`** — full official Cooperate API guide v5.2 (2026-06-03), 2,728 lines. **The single most valuable file in the corpus.** Includes the ISO 3166-1 and ISO 4217 appendices.
- `reference-impls/payzon-cleanverse-hackathon/frontend/api/_cleanverse/` — canonical gateway (encryption, client, config, handler, validation, rate limit).
- `reference-impls/payzon-cleanverse-hackathon/frontend/api/cleanverse/*.js` — 33 route definitions with exact required fields.
- `reference-impls/cordon/packages/cleanverse/src/` — best Skills API client.
- `official/clevrpay/skills/clevrpay/references/api-doc.md` — official Skills API spec (has errors; see §2.3).
- `official/clevrpay/skills/clevrpay/references/access_core.md` — official partial AccessCore ABI.

---

## Part 10 — The company

Established by public-record search: Singapore registry aggregators, the MAS Financial Institutions Directory, Cleanverse's own Terms of Service and press releases, GitHub, the Wayback Machine, and live probes. Labels as before, plus **[WEB]** for public-record findings.

### 10.1 Registry identity **[WEB — six independent aggregators]**

| Field | Value |
|---|---|
| Registered name | **CLEANVERSE INTERNATIONAL PTE. LTD.** |
| **Former name** | **FIRSTKYC PTE. LTD.** — renamed **2026-05-10** |
| UEN | **202505775N** |
| Incorporated | **2025-02-11** |
| Status | Private Company Limited by Shares · Live |
| Registered address | 12 Lakeshore View, Singapore 098284 (a residential address) |
| Primary SSIC | **63909 — "Other information service activities n.e.c."** |
| Paid-up capital | **$0** |

Two things matter here. The **SSIC is a generic information-services code, not a financial-services code** — consistent with an entity holding no financial licence. And the company was **incorporated as a KYC startup called FirstKYC**; the Cleanverse name is only ~3 months old at the registry, though the brand launched 7 months earlier. Their old domain `firstkyt.com` now serves a page titled "Cleanverse Console — Login".

**Size:** headcount signals step 1 → 4 → 5 across 2025. LinkedIn ~520–538 followers; X @TheCleanverse 538 followers, joined Aug 2025. Realistically **under 20 people**.

**Funding: NOT FOUND.** No disclosed round, no named investors, no valuation. The Crunchbase profile is Cloudflare-gated and its indexed excerpt shows no funding section. **$0 paid-up capital is inconsistent with a priced institutional round having closed into this entity.**

### 10.2 Licences — **Cleanverse holds none, and says so itself**

**MAS Financial Institutions Directory, searched live 2026-08-05:** **[WEB]**
- `cleanverse` → **"No result for: cleanverse"**
- `firstkyc` → **"0 result(s)"**

**No MAS licence of any kind** — not Major Payment Institution, not Standard Payment Institution, not Money-Changing, not a DPT service licence, not trust or custody. Under neither name.

Their own **Terms of Service** (dated 2025-09-29) states verbatim: **[WEB]**

> "Cleanverse **does not provide regulated financial services**, and does not act as a custodian, exchange, broker, dealer, **payment service provider**, money transmitter, or issuer of digital assets. Access to any regulated financial functionality is provided solely by independent third parties under their own licenses and terms."

> "Cleanverse does not intermediate, execute, clear, match, convert, or settle transactions between users, and does not hold, custody, or control user assets at any time."

This is an explicit, lawyer-drafted disclaimer of regulated status. It is not ambiguous.

**What they do have — memberships, not authorisations:** Singapore Fintech Association member (confirmed on SFA's own directory: *Category FinTech · Vertical RegTech · Company ID 202505775N*) and Global Finance and Technology Network member. Both are **paid trade-association memberships**. Cleanverse tends to cite them immediately after regulatory-sounding language; a non-expert reader may take them as accreditation. They are not.

**Licences "in progress": NOT FOUND.** No in-principle approval, no pending-applicant listing, no US MTL, no VASP registration in any jurisdiction. Japan/Korea/Hong Kong appear in their expansion narrative as *markets*, not licence applications.

> **Bottom line: Cleanverse is an unlicensed software vendor selling compliance middleware.** Every regulated action in the architecture is performed by a third party. If you write copy claiming your product is "regulated" or "licensed" because it uses Cleanverse, that is false.

### 10.3 Founders and team **[WEB]**

| Name | Role | Background |
|---|---|---|
| **Charles Huang** | Founder / Chairman | No public background found |
| **Ceridwen Choo** | Co-Founder & CEO | Ex-**DCS (Diners Club Singapore)** (digital payments, tokenisation, stablecoin pilots); ex-**Mastercard**; ex-**Railsbank** |
| **Sandeep Y.** | Chief Growth Officer | Surname not public |
| **Mark Cheng** | Director, Communications & Ecosystem Engagement | SMU |
| **Chenqi Li** | Director of Business Operations | — |
| **CTO / Head of Engineering** | — | **NOT FOUND** |

**No technical founder is publicly identifiable** — notable for a company shipping upgradeable smart contracts and a compliance API.

⚠️ **Do not misattribute panel co-listings.** **Jo Yeo** (Director & Head, Payments Development & Data Connectivity Office) is a **MAS official**, not Cleanverse. **Angela Ang** is at **TRM Labs**. Both merely appear alongside Ceridwen Choo in GFTN speaker listings. **Sandeep Malhotra** (Mastercard EVP) is a different person from Cleanverse's Sandeep Y. None of these imply a MAS or TRM endorsement.

### 10.4 The eight "core capabilities" — shipped vs marketing

Cleanverse's hackathon page presents eight capabilities as a flat list with **no availability status**. Only two of the eight have any reachable surface. **[WEB]** + **[LIVE]**

| Term | Verdict |
|---|---|
| **CVI — Cleanverse Verified Identity** | **SHIPPED.** = **A-Pass**. Live and queryable unauthenticated on the sandbox. This is what the hackathon rubric's "CVI" means. |
| **CVA — Cleanverse Verified Assets** | **SHIPPED.** = **A-Token**. ~30 on Monad testnet. |
| **CCP — Cleanverse Compliance Protocol** | **Real as an umbrella brand name** for CVI + CVA + rules. Their About page footnotes it literally. It is **not a separate protocol artifact and has no endpoint** — `cleanmandate`'s `/ccp/pre-check` is fiction. |
| **A-Pass** | **SHIPPED.** ToS: *"a non-transferable, on-chain credential that attests to the User's identity and compliance status… may be structured with different verification levels or tiers"*. |
| **A-Token / Access Token** | **SHIPPED (testnet).** ToS: *"an infrastructure-level tagged representation (a 'mirror') of an underlying regulated stablecoin… do not constitute legal tender, e-money, stored value, securities, or deposits"*. |
| **AccessCore** | **SHIPPED**, but internal naming only — appears on no marketing page, only in the deployed contract and the `clevrpay` skill. |
| **"Access Pass"** | **NOT A REAL TERM.** No source expands "A-Pass" to "Access Pass". The ToS expands only A-Token → Access Token. A mis-expansion. |
| **Playground** | **EXISTS as deployed software.** `playground.cleanverse.com` → 200, title *"Cleanverse - Playground"*, redirects to `/login` with a working form and a self-serve "Register now" link. Contents behind auth; depth unassessed. Marketed as a *"compliance workbench for designing rule engines, validating transaction flows, and generating audit-ready reports"*. |
| **Gateway Network** | **CLAIMED-ONLY.** Marketed as *"licensed on/off ramps bridging compliant on-chain assets and off-chain fiat liquidity"*. No product surface, no endpoint, no named licensed ramp partner. The word "Gateway" in the API means the **Gateway Member** permission tier — an integration scope, not a network. |
| **Clean Payment Rails** | **CLAIMED-ONLY / pure marketing.** Promises *"escrow settlement and merchant acceptance guarantees"* — **there is no escrow endpoint and no merchant endpoint anywhere in the v5.2 surface.** The most aspirational of the eight. |
| **Agent Skill Framework** | **CLAIMED-ONLY.** Promises *"programmable mandate execution with principal verification, counterparty validation, spend controls, and immutable audit trails"*. The only artifact is the `cleanverseorg/clevrpay` Claude Skill — a read-only wrapper over 7 open endpoints. **There is no mandate primitive, no spend-control primitive, and no principal/counterparty verification API.** The largest gap between claim and code of the eight. |

**Two parallel partner taxonomies — do not conflate them.** The API doc's **Issue Member / Gateway Member / Service Partner** are *permission scopes*. The public site uses entirely different commercial tiers: **Principal Member / Network Participant / Infrastructure Partner**.

Also real: **GovOS** (launched 2026-06-23, a "beta supervisory operating environment") — it serves **the same Next.js bundle as Playground**, with a `/regulator` route. GovOS and Playground are one codebase.

**ClevrGo** is real and shipping: an iOS app (released 2026-07-07 under the Cleanverse International Pte Ltd developer account) plus `clevrgo.com`. It is the consumer brand and the owner of the magic-link BFF in [Part 4](#part-4--the-third-surface-the-clevrgo-magic-link-bff) — which is why the SIWE message reads *"clevrgo wants you to sign in"*. Note **`clevrpay.com` is a parked domain for sale** and is *not* a Cleanverse property; "ClevrPay" exists only as a GitHub repo name.

### 10.5 Documentation and the v5.6 / `is_black_list` question — settled

`docs.cleanverse.com` is invitation-gated. Page title: *"Cleanverse API v3 - Integration Documentation"*; body is an invitation-code form. The "v3" is the portal version and does not match the v4.0/v5.0/v5.1/v5.2 revisions inside. **[WEB]**

- **Wayback Machine has exactly one capture (2026-06-16) — of the gate. No documentation content was ever archived.** **[WEB]**
- `github.com/cleanverseorg` has **one public repo** (`clevrpay`), covering only the 7 open Skills endpoints.
- The **only** public copies of the Cooperate docs are verbatim scrapes in hackathon participants' repos — chiefly the 2,728-line `docs.md` in `payzon-cleanverse-hackathon`, which is v5.2.

**v5.2 (2026-06-03) is the newest version present in any public artifact anywhere.**

**On the "API v5.6 country allow/deny rules with `is_black_list`" claim — the citation does not hold up:** **[WEB]** + **[LIVE]**

- Google `"v5.6" cleanverse API` → **literal zero-result page**.
- GitHub code search `"v5.6" cleanverse` → **0 results**. `"is_black_list" cleanverse` → **0 results**. `allowed_countries cleanverse` → **0 results**.
- Full-corpus grep (official skill + v5.2 doc + 12 reference implementations) → **zero occurrences** of `is_black_list`, `black_list`, or `allowed_countries`.
- Google `"AMBIT" cleanverse hackathon` → **"did not match any documents."** No AMBIT project connected to Cleanverse exists in public record.
- The v5.2 `/atoken/rules` object has **exactly four fields and no country dimension**, and the deployed on-chain struct — read from bytecode — has the same four.

A v5.6 could exist behind the invitation gate (three months have passed, and they shipped the whole Validator module in a single week). But **there is no public evidence of it and no way to verify its contents**, and the claim directly contradicts the only public spec.

**Be precise about the real adjacent facts, because there is a genuine kernel:**
- `query_apass` **does** return a **`countries: []`** field — country data exists on the A-Pass credential. **[LIVE]**
- `query_user` **does** return **`blacklist_reason`**. **[LIVE]**
- **`POST /blacklist/add`** is a real endpoint (exists live; listed in v5.2's encryption section with no endpoint section of its own). **[LIVE]**
- The launch press release claims enforcement includes *"blacklist controls and jurisdiction-specific rules"*.

So Cleanverse has blacklist and country concepts **in the identity layer**. It demonstrably does **not** have a country allow/deny list **on A-Token transfer rules**, nor a field named `is_black_list`. Cite the identity layer; do not cite a version number or field name you cannot show.

### 10.6 Hackathons **[WEB]**

Two, per Cleanverse's own newsroom (*"the second installation of the Cleanverse Build Hackathon series"*).

**Round 1 — "Cleanverse Build", 2026-06-12.** Sponsored by Monad Foundation. Prize **$10K** (one Monad post says "10k mon" — **discrepancy unresolved**). Categories: global payments, agent trading. *"More than 50 developers"* (Cleanverse's own figure). ⚠️ An X post claiming *"over 250 submissions"* almost certainly refers to a different Monad event — do not attribute it. **Winners were never published.** ClevrGo is described as coming *"from the hackathon's winning team"*, but that team is never named.

**Round 2 — "Cleanverse Build: Trusted Assets Hackathon", Aug 2026.** (The page `<title>` says *"Verified Finance Hackathon"* while the `<h1>` says *"Trusted Assets"* — both names are in use.)

- Registration Jul 21 – **Aug 7 23:59 UTC** · Hacking **Aug 8–9** (48 h) · Judging Aug 10–14 · **Results Aug 14**
- Prize pool: page says **"$16K USDC"**; both @TheCleanverse and @monad_dev say **"16,000 aUSDC"**. ⚠️ **aUSDC is the Cleanverse A-Token and exists only on testnet.** Whether prizes settle in real USDC is stated nowhere.
- **Track 01 — RWA:** *"tokenization platforms, secondary markets, or settlement pipelines where CVI and CVA are integrated into the core logic starting from the issuance stage — accredited-investor whitelisting, transfer restrictions, and Travel Rule-compliant settlement."*
- **Track 02 — Compliant DeFi:** *"Use CVI as a protocol entry condition or risk parameter — gated lending pools and AMMs, identity-based under-collateralized lending, permissioned staking — or use CVA as the settlement layer for cross-chain flows."*
- **Self-hosted only** at `cleanverse.com/hackathon`. No DoraHacks, Devpost, Akindo or Taikai listing. Distribution via Luma and X.
- ⚠️ **The judging rubric (CVI·CVA integration 30 / build quality 25 / concept 20 / UX·demo 15 / scalability 10) does not appear on the public page.** It presumably comes from the registration email. Treat as accurate-but-uncitable. A per-track "$5K/$2K/$1K" split also circulates and is **not on the page** — unverified.
- Support offered includes *"Instant Onboarding — Register and receive your API access and full technical documentation instantly by automated email."* **If true, that is the fastest route to the credentials in [§8.B](#8b--what-requires-credentials-we-do-not-have) and to the docs invitation code.**

### 10.7 Partners **[WEB]**

**The deposit-institution whitelist is a sandbox fixture, not a partner list.** Six of the 40 Base entries are developer junk (`mike`, `lulu`, `test`, `Curless`, `circle faucet`, one blank). Monad's list is worse — 3 of 4 are junk. The legitimate 34 are copied from public registers: their legal-entity strings are verbatim MAS-register and US-trust-company names, and Anchorage appears twice under two different legal entities while sharing one icon filename. **No press release from Cleanverse or from any of those 34 institutions names the other as a partner.** **[LIVE + WEB]**

Partners that are real:

| Partner | Substance |
|---|---|
| **Monad Foundation** | Real. **Hackathon sponsorship only.** |
| **ZenithBlox** (Toronto) | Real and mutual — full press release with named executives on both sides. Enterprise blockchain middleware, TradeTrust-Ready certified by IMDA Singapore. Note the Malaysian national-blockchain work is **ZenithBlox's**, not Cleanverse's. |
| **Algebra** | Mutual X announcement claiming "Permissioned DeFi… live now". Not independently verified. |
| **dtcpay, DigiFT, FOMO Group, KUN** | **CLAIMED-ONLY** — named as a "founding circle" in the launch PR. No counter-announcement from any of the four. |

PR is handled by **SPRG**, a paid agency — which explains the volume of trade-press pickup relative to company size.

### 10.8 Other load-bearing findings **[WEB]** + **[LIVE]**

- **No token, no airdrop, no TGE.** A-Tokens are explicitly disclaimed in the ToS as not legal tender, e-money, stored value, securities or deposits, and as carrying no *"redemption rights against Cleanverse"*.
- **No audit exists.** The website footer has an **"Audit"** link. It points to `github.com/cleanverseorg` — an org with one repo (a Claude Skill), created 2026-04-02 and not pushed since. **There is no audit report and no auditor named.** For contracts meant to enforce sanctions and Travel Rule compliance, a footer link labelled "Audit" resolving to an empty GitHub org materially overstates assurance.
- **The GitHub org is dormant.** 1 public repo, 2 followers, 0 public members, unverified. All real Cleanverse-related code on GitHub was written by hackathon participants.
- **No security incidents found.**
- **Chain-list inconsistencies:** the homepage lists 9 chains, the API serves 8, all testnets. **Arbitrum is advertised but absent from `query_chain_config`.** Hedera appears in archived homepage assets but is not in the current list.
- **Deliberate low-surface posture:** `robots.txt` sets `Content-Signal: ai-train=no` and `Disallow: /` for ClaudeBot, GPTBot, Google-Extended, CCBot, Bytespider, Amazonbot, Applebot-Extended and meta-externalagent. Combined with the gated docs and Cloudflare, this is why almost nothing about the API is indexed.

### 10.9 The honest one-paragraph summary

**Real:** a roughly five-person, ~18-month-old Singapore company (renamed from FirstKYC three months ago) with a genuinely working **testnet** compliance stack — soulbound A-Pass identity NFTs, policy-gated A-Token ERC-20s, a shared on-chain rules engine, a deployed Playground/GovOS web app, a shipped iOS app, one substantive mutual partnership, Monad Foundation sponsorship, and competent professional PR.

**Not real:** any financial licence anywhere (disclaimed in their own ToS; MAS returns zero for both company names); any disclosed funding; any mainnet deployment (the production API returns HTTP 500 and all eight configured chains are testnets); any published audit; any of the 34 whitelisted institutions as confirmed partners (the same list contains rows named `mike` and `test`); a working tier/group rules engine (29 of 30 ruled tokens reject a valid tier-50 pass); and three of the eight advertised core capabilities — **Gateway Network, Clean Payment Rails, Agent Skill Framework** — which have no product surface, no endpoint, and no named partner.

---

## Appendix A — Selector reference (recovered from bytecode)

Confidence: **[L]** verified by live `eth_call` · **[4]** matched via 4byte.directory · **[K]** matched by local keccak brute-force.

### A-Pass `0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9`

```
0x06fdde03 name()                                     -> "A-Pass"          [L]
0x95d89b41 symbol()                                   -> "APASS"           [L]
0x70a08231 balanceOf(address)                                              [L]
0x6352211e ownerOf(uint256)                                                [L]
0xc87b56dd tokenURI(uint256)                          -> ""                [L]
0xf1537686 getTokenId(address)                        == uint256(address)  [K,L]
0x7a28eae6 hasAPass(address)                                               [K,L]
0x6a069f61 getAPassData(address)                      -> 10-word record    [K,L]
0x8d1fdf2f freeze(address)                                                 [4]
0x45c8b1a6 unfreeze(address)                                               [4]
0x74a8f103 revoke(address)                                                 [4]
0x82aefa24 ISSUER_ROLE()   0x114e74f6ea3bd819998f78687bfcb11b140da08e9b7d222fa9c1f1ba1f2aa122  [L]
0xa217fddf DEFAULT_ADMIN_ROLE()                                            [L]
0x2f2ff15d grantRole(bytes32,address)  0xd547741f revokeRole(bytes32,address)
0x91d14854 hasRole(bytes32,address)    0x248a9ca3 getRoleAdmin(bytes32)
0x077f224a initialize(string,string,address)                               [4]
0x4f1ef286 upgradeToAndCall(address,bytes)  0x52d1902d proxiableUUID()
0xad3cb1cc UPGRADE_INTERFACE_VERSION() -> "5.0.0"                          [L]
errors: 0xc8fb0862 TokenNotTransferable()  [K,L]
        0xfb524a44 <APassNotFound(address)-shaped, name unresolved>  [L]
```

### Policy `0x36489be45fa84f70a0c2bdb11d824be608cb12dd`  *(undocumented)*

```
0x6d62a4fe canTransfer(address,address,address,uint256)                    [4,L]
0x550363ec getRules(address)                                               [4,L]
0x011cc5e7 addRule(address,(bytes2,bytes2,uint8,uint8))                    [K]
0x9fb5b88e setRule(address,(bytes2,bytes2,uint8,uint8))                    [K]
0xe1fc07cc removeRule(address,uint256)                                     [K]
0x09824a80 registerToken(address)                                          [4]
0x26aa101f isTokenRegistered(address)                                      [4,L]
0x89eba0d2 setPaused(address,bool)                                         [4]
0x5b14f183 isPaused(address)                                               [K,L]
0x46de0fb1 isFrozen(address,address)                                       [K,L]
0x8eecfafa apass() -> 0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9           [K,L]
0x04a0fb17 FACTORY_ROLE() 0xdfbefbf47cfe66b701d8cfdbce1de81c821590819cb07e71cb01b6602fb0ee27  [4,L]
errors: 0x259ba1ad TokenNotRegistered()   0xa6725971 NoAPass(address)      [4,K,L]
```

### AccessCore `0x8F118338a1fa41E7Fa86Be19A4e8B99Ed58A6EcC`

```
0x69328dec withdraw(address,uint256,address)                               [4,L]
0x3bc1f1ed deposit(address,address,uint256,address)                        [4]
0x0c9c31bd getTotalDeposited(address)                                      [4,L]
0x40c10f19 mint(address,uint256)      0x9dc29fac burn(address,uint256)     [4]
0x8da5cb5b owner() -> 0x050f11c22e323da6c06d832f5fade11f5813a59f           [L]
0xe30c3978 pendingOwner() -> 0x0      0xf2fde38b transferOwnership(address)
0x79ba5097 acceptOwnership()          0x715018a6 renounceOwnership()
0xc4d66de8 initialize(address)        0x4f1ef286 upgradeToAndCall(address,bytes)
0xad3cb1cc UPGRADE_INTERFACE_VERSION() -> "5.0.0"                          [L]
errors: 0x1f2a2005 ZeroAmount()  0xd92e233d ZeroAddress()
        0x5274afe7 SafeERC20FailedOperation(address)                       [4]
event Withdraw(address indexed aToken, address indexed originToken,
               uint256 amount, address indexed recipient, bytes32 data)    [DOC]
```

### A-Token / aUSDC `0xaC0893567D43C3E7e6e35a72803df05416C1f20D`

```
0x06fdde03 name() -> "Access USDC"    0x95d89b41 symbol() -> "aUSDC"       [L]
0x313ce567 decimals() -> 6            0x18160ddd totalSupply() -> 112205536 [L]
0x0505c8c9 policy() -> 0x36489be45fa84f70a0c2bdb11d824be608cb12dd          [4,L]
0x7d4163d3 setPolicy(address)                                              [4]
0x6d62a4fe canTransfer(address,address,address,uint256)                    [4]
0x97012214 setRule((bytes2,bytes2,uint8,uint8))                            [K]
0x40c10f19 mint(address,uint256)      0x9dc29fac burn(address,uint256)     [4]
0xd5391393 MINTER_ROLE() 0x9f2df0fed2c77648de5860a4cc508cd0818c85b8b8a1ab4ceeef8d981c8956a6  [4,L]
0x651d8366 initialize(string,string,address,address,uint8)                 [4]
+ full ERC-20 + AccessControl + UUPS
```

### DepositGateway `0x8e084646080a35347B2D053Dd72F550f12245c8B`

```
0x9859387b createAccount(address)                                          [4]
0xfbcbc0f1 getAccount(address)                                             [4,L]
0xaaf10f42 getImplementation() -> 0xd1a9186b6e588e3dc3580845ff4aa44c9e377316  [4,L]
0x9870d7fe addOperator(address)   0xac8a584a removeOperator(address)
0x6d70f7ae isOperator(address)    0x6d4a6cb6 setAccessCore(address)        [4,K]
0xbeabacc8 transfer(address,address,uint256)                               [4]
0x8da5cb5b owner() -> 0x050f11c22e323da6c06d832f5fade11f5813a59f           [L]
errors: 0xb06ebf3d FailedDeployment()  0xcf479181 InsufficientBalance(uint256,uint256)  [4]
```

---

## Appendix B — Live error-code catalogue

### Skills API **[LIVE]**

| Trigger | HTTP | Response |
|---|---|---|
| Automated User-Agent | 403 | `error code: 1010` (Cloudflare, plain text) |
| Success | 200 | `{"code":"0000","message":"success"\|"ok","data":{…}}` |
| Missing chain | 200 | `{"code":"0002","message":"[400]Parameter verification failed: 链类型不能为空","data":""}` |
| Missing address | 200 | `…: 钱包地址不能为空` |
| Both missing | 200 | `…: 链类型不能为空, 钱包地址不能为空` |
| Unsupported chain | 200 | `…: The chain is not supported yet!` |
| Bad address format | 200 | `{"code":"0002","message":"[CV_503]BASE address format incorrectly (must be a 42-bit hexadecimal address starting with 0x)","data":""}` |
| No A-Pass | 200 | `{"code":"0002","message":"[CN_001]get apass err: apass not found for user 0x…","data":""}` |
| Unregistered user | 200 | `{"code":"0002","message":"User not found","data":"{}"}` |
| `register_data` without A-Pass | 200 | `{"code":"0002","message":"Please register Apass first!","data":"{}"}` |
| `register_data` bad chain / missing field | 200 | `{"code":"0002","message":"fail","data":"{}"}` |
| Bad chain to `query_deposit_address` | 200 | `{"code":"0002","message":"get deposit address err: invalid chain","data":""}` |
| **Missing chain to `query_deposit_address`** | **500** | Spring error envelope — unhandled NPE |
| `GET` on a POST-only endpoint | 405 | Spring error envelope |
| Non-JSON body | 400 | Spring error envelope |
| Unknown endpoint | 404 | Spring error envelope |

### Cooperate API **[LIVE]**

| Trigger | HTTP | Response |
|---|---|---|
| Route does not exist | 404 | Spring error envelope |
| Route exists, no `api-id`, empty body | 400 | Spring error envelope |
| Route exists, bad `api-id` | 403 | `Forbidden.Please check your api-id Or contact Cleanverse.` (plain text) |

### On-chain custom errors **[LIVE]**

| Selector | Name | Emitted by | Meaning |
|---|---|---|---|
| `0xa6725971` | `NoAPass(address)` | Policy / A-Token | Named party holds no A-Pass. `address(0)` is exempt (mint/burn). |
| `0x259ba1ad` | `TokenNotRegistered()` | Policy | Token not registered with this Policy instance |
| `0x8a4e1859` | `ComplianceFailed(address token)` | Policy | **Rule evaluation rejected the transfer.** The dominant failure on rule-bearing tokens — see §5.5a |
| `0xc8fb0862` | `TokenNotTransferable()` | A-Pass | A-Pass is soulbound; `transferFrom` / `approve` blocked |
| `0xfb524a44` | *(unresolved)* `…(address)` | A-Pass | `getAPassData` on an address with no A-Pass |
| `0x649815a5` | *(unresolved)* | Policy | Alternative rule-path failure; 4 of 30 ruled tokens |
| `0x81df4480` | *(unresolved)* | Policy | Seen once on a rule-free token |
| `0xe450d38c` | `ERC20InsufficientBalance(address,uint256,uint256)` | A-Token | Standard OZ v5 — fires **after** the A-Pass check passes |
| `0x89c62b64` | `ERC721NonexistentToken(uint256)` | A-Pass | |

### Magic-link BFF **[LIVE]**

| Trigger | HTTP | Response |
|---|---|---|
| Success | 200 | `{"success":true,"data":{…}}` |
| Missing `x-cv-nonce`/`x-cv-token` | 401 | `{"success":false,"error":{"code":"UNKNOWN_ERROR","message":"Missing UI nonce/token"}}` |
| Reused nonce | 401 | `…"message":"Nonce already used"` |
| Unsupported chain | 500 | `{"success":false,"error":{"code":"BIZ_008","message":"Unsupported chain types: monad"}}` |
| Missing body fields | 400 | `{"success":false,"error":{"code":"INVALID_REQUEST","message":"Required","details":[zod issues]}}` |
| **No KYC record** | 500 | `{"success":false,"error":{"code":"POINTS_001","message":"Financial authentication information not found"}}` |
| Expired/absent session | 401 | `{"success":false,"error":{"message":"AUTH_EXPIRED"}}` |
