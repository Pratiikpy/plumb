# Findings — control-enforcement scan

Produced by `scan.py` against every Cleanverse A-Token on Monad testnet and Base Sepolia, 2026-08-05.

**Method.** Fork-local `eth_call` simulation only. No transaction was broadcast, nothing moved, no credentials were used or fabricated, and the issuer's RPC was never contacted. Every verdict is re-derivable from public state at the named block.

**Honesty rule.** No token is called `DECORATIVE` unless the positive control passed — proving the gate is observable at all. Otherwise the verdict is `GATE_NOT_OBSERVABLE`, which is a different claim.

## Headline

| Chain | A-Tokens | Zero supply | Enforcing | Decorative | Not observable |
|---|---|---|---|---|---|
| monad | 31 | **13 (41.9%)** | 12 | 0 | 6 |
| base | 103 | **65 (63.1%)** | 1 | 0 | 37 |
| **TOTAL** | **134** | **78 (58.2%)** | **13** | **0** | **43** |

### What this says

1. **78 of 134 A-Tokens (58.2%) have zero supply.** They are deployments, not markets.
2. **Not one token was found `DECORATIVE`.** Wherever a gate was observable, it fired. The Cleanverse transfer gate works — the problem is that most tokens have nothing to gate.
3. **Base is emptier than Monad**: 63.1%% zero-supply against 41.9%%, and exactly one Base A-Token yielded a verdict at all.
4. **43 tokens could not be judged.** Reported as unknown rather than guessed.

## monad — 18 tokens with supply

| Symbol | Supply | Verdict | Refusal observed |
|---|---|---|---|
| mCETES | 2000000000000000000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x51d86cca |
| mEURW | 2000000000000000000000 | GATE_NOT_OBSERVABLE | CountryBlacklisted(address) — the named address is blocked by a jurisdiction/country rule |
| mSYRUP | 2000000000000000000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x9742a8f1 |
| mXAUt0 | 2000000000000000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CRAIL4791 | 293131000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x9742a8f1 |
| mUSDCA2M282 | 255000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CCUSD2 | 203000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CWUSD | 11000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| ASSAYUSD | 1000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| SPTFIX0728 | 1000000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| ausdc | 112140000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| RWRN01 | 100000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x9742a8f1 |
| CWRS03 | 15000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CWRS01 | 10000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CWRS02 | 10000000 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| CLDT01 | 3000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x9742a8f1 |
| TLNB | 64505 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| RCP342535 | 1 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |

**Zero supply (13):** AAFAL, CA, CAD, CSB1409, CSB145559, CVN, LGCPROP1, MINV01, MUBOND, RUSDC623663, SPT0001, TLNCASH, test

## base — 38 tokens with supply

| Symbol | Supply | Verdict | Refusal observed |
|---|---|---|---|
| TUSDA | 10000000000000000000000000 | GATE_NOT_OBSERVABLE | — |
| ATTT | 1492000000000000000000 | GATE_NOT_OBSERVABLE | — |
| T0728AA | 1000000000000000000000 | GATE_NOT_OBSERVABLE | — |
| TT20 | 1000000000000000000000 | GATE_NOT_OBSERVABLE | — |
| TTT | 123000000000000000000 | GATE_NOT_OBSERVABLE | — |
| 5000000 | 100000000000000000000 | GATE_NOT_OBSERVABLE | — |
| NT | 100000000000000000000 | GATE_NOT_OBSERVABLE | — |
| T30 | 100000000000000000000 | GATE_NOT_OBSERVABLE | — |
| TT30 | 1000000000000000000 | GATE_NOT_OBSERVABLE | — |
| ausdc | 1010577611006 | ENFORCING | NoAPass(address) — the named address holds no A-Pass credential |
| RUSDCW4316 | 128971625000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x9742a8f1 |
| TTESG | 80000000000 | GATE_NOT_OBSERVABLE | — |
| KUSDC | 50000000000 | GATE_NOT_OBSERVABLE | NoAPass(address) — the named address holds no A-Pass credential |
| TESG | 30000000000 | GATE_NOT_OBSERVABLE | — |
| WAP8837 | 6000000000 | GATE_NOT_OBSERVABLE | ComplianceFailed(address) — the named address failed the token's compliance rule set (tier / group / sub-group) |
| AB26 | 4000000000 | GATE_NOT_OBSERVABLE | — |
| SEAS | 3200000000 | GATE_NOT_OBSERVABLE | — |
| GEF6 | 3000000000 | GATE_NOT_OBSERVABLE | — |
| GRNT6 | 3000000000 | GATE_NOT_OBSERVABLE | — |
| TRT002 | 3000000000 | GATE_NOT_OBSERVABLE | UNKNOWN SELECTOR 0x51d86cca |

_(18 more with supply, see scan-base.json)_

**Zero supply (65):** AL14615115, ATK, ATT34824, CADRE0090, CADRE0100, CADRE1001, CB01617150, CB14430683, CRAIL536450, DSE1, FEES, GEF, GREN202602, GRT, GRTT, GT26716, HS001, HSTT1, HSTT2, LW14685623, NTK, NTT, PX254067, RT623753, RT809094, RWTE, SOIF, SOIF1, SPT260726B, T0727, T205, T5555, T5556, T5557, T5558, T5559, TAT_1774509373, TCS, TEST, TEST99, TESTRW3652, TRT001, TSGD, TT20873, TT42922, TT42932, TT44621, TT51847, TT72963, TT76727, TT79795, TT82052, TT92078, TTC, TTK, TTTT, VYL, WAP77223, WAP84460, WSEC, WTUSD, aG, lUSDC, tUSDC, warpcc

## Refusal lexicon

Every on-chain rejection is an unreadable hex string. This is the translation.

| Selector | Signature | Meaning | Confirmed by |
|---|---|---|---|
| `0xa6725971` | `NoAPass(address)` | the named address holds no A-Pass credential | selector brute-force match via cast sig |
| `0xc8fb0862` | `TokenNotTransferable()` | soulbound — transfer and approve are permanently disabled | 4byte registry |
| `0x308b32a5` | `CountryBlacklisted(address)` | the named address is blocked by a jurisdiction/country rule | 4byte registry |
| `0x8a4e1859` | `ComplianceFailed(address)` | the named address failed the token's compliance rule set (tier / group / sub-group) | 4byte registry |
| `0x649815a5` | `TokenIsPaused()` | the token is globally paused; no transfer can proceed | 4byte registry |

**Pending — reported as unknown, never guessed:**

- `0x9742a8f1` — V1 positive control - blocks a CREDENTIALED tier-20 holder. Seen on: CLDT01, CRAIL4791, RWRN01, mSYRUP
- `0x51d86cca` — V1 positive control. Seen on: mCETES

## Corrections this scan forces

- **Country gating IS enforced on-chain.** `CountryBlacklisted(address)` (`0x308b32a5`) is a live revert. Earlier research concluded the A-Token rule struct `(group, subGroup, minTier, minSubTier)` has no country dimension — true of that struct, but wrong as a conclusion. The dimension exists elsewhere, almost certainly driven by the undocumented `countries[]` field on the A-Pass record.
- **Credential substance is not checked, only existence.** An A-Pass with tier 5, a zero KYC hash and zero expiry transfers freely. Holding a credential and having been verified are different properties.
