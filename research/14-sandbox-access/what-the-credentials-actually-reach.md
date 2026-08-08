# What the hackathon credentials actually reach

Measured against the live Cleanverse sandbox with the credentials issued to team
Plumb, and against the public Monad testnet RPC. Every claim here is a call that
was made.

---

## CORRECTION — the first version of this file was wrong

An earlier version of this document stated that **"only two of roughly forty
endpoints answer to hackathon credentials."** That was false, and it was false
because of how it was measured: the endpoint names were *guessed* and the base
path was wrong. The probe posted to `/api/skills/<invented_name>`; the real
surface is `/api/cooperate/<namespaced_path>`.

Once the actual v5.6 reference was read — it is on this machine at
`C:\Users\prate\Downloads\cleanverse.md` — and the documented paths were probed
with the documented header (`api-id`), the result inverted:

**43 of 43 documented endpoints answer.** None returns 404.

The lesson is the one this project keeps relearning: an absence you produced by
looking in the wrong place is not a finding about the thing you were looking for.
The original claim was reported with confidence, in a research file, and would
have gone into a submission. It is corrected here rather than quietly deleted.

## What answers, and how

| Class | Count | Meaning |
|---|---|---|
| **Fully working** (`code 0000`) | 9 | Answers with data on the first correct call |
| **Reachable, needs correct parameters** | 16 | Returns a specific validation error naming the missing field |
| **403 — role required** | 18 | Exists and authenticates, but needs Issue Member / Gateway Member |

Working today with no extra role:
`query_apass` · `query_apass_list` · `query_deposit_address` ·
`query_deposit_atoken_list` · `query_institution_white_list` ·
`query_ramp_countries` · `query_ramp_crypto_currencies` ·
`query_ramp_fiat_currencies` · `query_ramp_payment_methods` · plus
`verify_apass` and `validator/is_register` once called correctly.

The 403s are all **write** operations — `atoken/launch`, `atoken/register_atoken`,
`atoken/add_rule`, `validator/register`, `validator/grant`, `generate_apass`,
`update_status`, `set_paused`, `blacklist/add`. That is the honest shape of the
constraint: a hackathon key can **read** the compliance stack and **verify**
against it, but not **mutate** it.

**Auth, established by calling it:** base
`https://uatapi.cleanverse.com/api/cooperate`, header `api-id` (plus `api-key`).
Bodies are plain JSON on the endpoints above; some write endpoints additionally
require AES encryption and an owner signature. `api.cleanverse.com` does not
answer these credentials.

## The CCP pre-transaction check is available, and it discriminates

`POST /verify_apass` with `{atoken, chain, address}` — note `atoken`, not
`aTokenAddress`, and `address`, not `fromAddress`. Measured on aUSDC / Monad:

| Address | `data.code` | Meaning |
|---|---|---|
| `0x03681955…4d0a8` | **4** | valid A-Pass, transfer allowed |
| `0x1111…1111` | **4** | valid A-Pass, transfer allowed |
| `0xdeadbeef…beef` | **2** | user does not have an A-Pass |
| `0x3333…3333` | **2** | user does not have an A-Pass |

The documented code set:

- **1** — A-Token not found
- **2** — user does not have an A-Pass
- **3** — A-Pass exists but cannot transfer this A-Token (**expired or frozen**)
- **4** — valid A-Pass, transfer allowed

Two distinct outcomes across four addresses, agreeing exactly with the on-chain
A-Pass check. This is a real pre-transaction eligibility verdict, from the
issuer's own engine, available to us today.

**Code 3 matters more than the rest.** It is the difference between *holding* a
credential and holding a *usable* one — expiry and freeze — which is precisely
the Stage 1 requirement the Register records as unmeasured. It means credential
substance is not merely queryable in the abstract; the issuer's own gate returns a
distinct verdict for it.

## `validator/is_register` confirms the CVA finding from the issuer's side

`POST /validator/is_register {chain, contract_address}` returns
`{"registered": false}` for Plumb's own `TransferDesk`
(`0x57fcf5cc…59a7`).

This corroborates, from Cleanverse's own API, what was previously established
only from on-chain reverts: a third-party contract is **not** a registered
validator pool, and `validator/register` is one of the 403s. So the CVA path is
closed to us not by a missing call but by a **role** we were not granted — which
is a sharper and more accurate statement than "structurally closed."

## `query_apass` takes `address`, and returns real credential substance

`userAddress` and `walletAddress` both fail with a Chinese-language validation
error (*"钱包地址不能为空"*). The correct key is `address`. What comes back:

```json
{ "tier": "20", "subTier": 9, "group": "", "subGroup": "CD",
  "countries": [], "status": 1, "expirationTime": 1863690034,
  "currentKycHash": "0x0f1e6fc3cc0e7ea23a9438ce22bc3e75e9ee06dff6c5a956f9cc6fbc39ae03fb",
  "cvRecordId": null }
```

A real KYC hash, a real expiry, a real tier. Substance exists and is readable.

## The A-Pass registry answers `balanceOf` on chain — and discriminates

`0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9` on Monad Testnet:

| Address | Returns |
|---|---|
| `0x03681955…4d0a8`, `0x…dEaD`, `0x1111…`, `0x2222…` | `1` |
| `0xdeadbeef…beef`, `0x3333…`, operator, wallet_core | `0` |
| `0x0000…0000` | reverts |

Three distinct outcomes, needing **no API credentials**, so anyone can reproduce
it. Not enumerable: `totalSupply()` and `tokenByIndex(uint256)` revert and
`supportsInterface(0x780e9d63)` is false, so passes can be **checked** but never
**listed**.

Method note: this check was first declared broken because it returned `1` for
`0x1111…`, which looked stuck. It was not — the sandbox has passes seeded on
vanity addresses. It was only vindicated by testing an address that *should*
fail. A check is not proven by the cases you expected to pass.

## Why tokens are still unobservable, precisely

**The public Monad RPC limits `eth_getLogs` to a 100-block range** —
`-32614  eth_getLogs is limited to a 100 range`, HTTP 413, confirmed by probing
100,000 / 10,000 / 1,000 / 500 / 100. Scanning 400,000 blocks for holders costs
~4,000 calls per token. Monad *does* serve historical state at 50,000 blocks back,
so this is a rate limit and not a pruning limit.

Holder discovery was therefore solved a different way: fabricate a **balance** on
a local fork for an address that already holds a **real** A-Pass, never a
credential, and disclose it on every affected row. Finding where each token keeps
balances required discovering the mapping slot rather than assuming slot 0 — most
A-Tokens are ERC-1967 proxies using `erc7201:openzeppelin.storage.ERC20` —
resolving **84 of 84** Monad tokens and **157 of 157** Base tokens.

That took "no credentialed holder known to us" from **161 tokens to 13**, and
what replaced it is the truth: **159** have no supply at all, and **63** have
actors and a live contract yet still produce no verdict — the only group that is a
statement about the token.

---

## What changed in the product because of all this

- The token universe is derived from `query_chain_config` every run — which is how
  we found we had been measuring 157 tokens on 2 chains when there were 296 on 7.
- Unobservability is attributed to a cause, so our own reach is never reported as
  someone else's failing.
- Balance fabrication is disclosed per row, fork-only, and reverted afterwards.
- `verify_apass` gives a real pre-transaction verdict, and its code 3 is a
  concrete route to measuring Stage 1's substance requirement.
- **`pkill` does not exist in this shell**, so every "restart the fork" step in
  `run.sh` was a silent no-op and hours of measurement ran against a fork 375,000
  blocks stale. Replaced with a portable kill. Unrelated to Cleanverse, and the
  single most expensive environment fact discovered here.
