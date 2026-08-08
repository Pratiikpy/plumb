# The Web3 RWA Protocol Landscape

**Research date: 5 August 2026.** All figures carry the date they were observed and the URL they came from. This is a data-gathering document: it describes what exists, how it works, and what it is worth. It makes no recommendation.

Roughly 632 source URLs, 131 explicitly flagged unverified claims. Sources are overwhelmingly primary: protocol documentation (including machine-readable `llms-full.txt` dumps), SEC EDGAR filings, the DefiLlama and CoinGecko REST APIs, chain explorers, and rwa.xyz.

### Contents

| § | Section |
|---|---|
| 0 | [How to read the numbers](#0-how-to-read-the-numbers-in-this-document) — the three incompatible definitions of "RWA TVL" |
| 1 | Market aggregates — totals, asset classes, growth, chains, failures |
| 1.9 | **Master summary table** — every protocol at a glance |
| 2 | Token standards and compliance architecture — ERC-3643/T-REX deep dive |
| 3 | Issuance and compliance infrastructure — Securitize, Tokeny, Swarm, INX, Republic |
| 4 | RWA-specific chains — Plume, Canton, MANTRA, Provenance, and the incumbents |
| 5 | Tokenized treasuries — BUIDL, USYC, Ondo, BENJI, Superstate |
| 6 | Treasury and tokenized-security challengers — OpenEden, Midas, Matrixdock, Spiko, Etherfuse, Backed |
| 7 | Private credit and PayFi — Centrifuge, Maple, Goldfinch, TrueFi, Clearpool, Credix, Untangled, Polytrade, Huma, **Figure/Provenance**, Hastra |
| 8 | Tokenized equities — bStocks, xStocks, Robinhood, Dinari, Monday Trade |
| 9 | Pharos Network |
| 10 | Real estate — RealT, Lofty, Tangible |
| 11 | Commodities — XAUT, PAXG, Justoken, tokenized diamonds |
| 12 | Synthetic RWA and derivatives — Parcl, Ostium, reinsurance |
| 13 | **MANTRA ($OM) — full post-mortem** |
| 14 | Gap sweep — everything else with meaningful value |
| 15 | Cross-cutting findings — standards, composability, concentration, the failure log |
| 16 | Open items and explicitly unverified claims |

---

## 0. How to read the numbers in this document

Three different bodies count "RWA TVL" and they do not agree, because they are not measuring the same thing. Every figure below is labelled with its source so the reader can tell which definition is in play.

| Source | What it counts | Total (5 Aug 2026) |
|---|---|---|
| **rwa.xyz — "Distributed Asset Value"** | Tokens actually issued and held in on-chain wallets, excluding stablecoins | **$37.38B–$37.45B** |
| **rwa.xyz — "Represented Asset Value"** | Assets recorded on a ledger but not distributed as freely-held on-chain tokens (permissioned/institutional ledgers, e.g. Figure's HELOC book on Provenance, Avalanche Evergreen subnets) | **$419.71B** |
| **rwa.xyz — stablecoins** | Counted separately, not in either figure above | **$295.85B** |
| **DefiLlama — "RWA" category** | Protocol-level TVL for protocols DefiLlama has tagged RWA; excludes Maple, Grove, Figure Markets, Aave Horizon and others which sit in Lending / Onchain Capital Allocator / OTC categories | **$26.78B** across 153 protocols |

Source: [app.rwa.xyz](https://app.rwa.xyz/) (accessed 5 Aug 2026); [api.llama.fi/protocols](https://api.llama.fi/protocols) (pulled 5 Aug 2026).

The gap between $37B and $420B is the single most important methodological fact in this market. The "represented" number is dominated by ledgers where a regulated institution has recorded assets on a private or semi-private chain — it is not liquid, not composable, and in most cases not transferable by the holder. The gap between DefiLlama's $26.78B and rwa.xyz's $37.38B is mostly categorisation: DefiLlama files several of the largest RWA-adjacent protocols outside the RWA tag.

**Where a number could not be verified from a primary source it is marked `UNVERIFIED`. No figure in this document is estimated or inferred.**

---

## 1. Market aggregates (5 August 2026)

### 1.1 Headline

| Metric | Value | Change | Source |
|---|---|---|---|
| Distributed asset value (ex-stablecoins) | $37.38B–$37.45B | +1.45% / 30d | [rwa.xyz](https://app.rwa.xyz/) |
| Represented asset value | $419.71B | +88.17% / 30d | [rwa.xyz](https://app.rwa.xyz/) |
| Stablecoin market value | $295.85B | +0.10% / 30d | [rwa.xyz](https://app.rwa.xyz/) |
| Total RWA asset holders | 1,588,665–1,589,077 | +52.5% / 30d | [rwa.xyz](https://app.rwa.xyz/) |
| Stablecoin holders | 280.57M | +3.31% / 30d | [rwa.xyz](https://app.rwa.xyz/) |
| Assets tracked | 1,188 | — | [rwa.xyz](https://app.rwa.xyz/) |

The +88% 30-day jump in *represented* value against +1.45% in *distributed* value is the clearest signal in the dataset: institutional ledger-recording is growing roughly 60x faster than genuinely on-chain, holder-controlled tokenisation.

### 1.2 By asset class

| Asset class | Distributed value | Holders | Other metrics | Source |
|---|---|---|---|---|
| **Tokenized US Treasuries / govt securities** | **$16.17B** | 62,959 | 85 products; 7-day APY 3.28%; +3.90% / 30d | [rwa.xyz/treasuries](https://app.rwa.xyz/treasuries) |
| **Credit (private credit + specialty finance)** | **$7.03B** (represented: $36.45B) | 191,142 | 2,536 assets; −1.14% / 30d | [rwa.xyz/private-credit](https://app.rwa.xyz/private-credit) |
| **Commodities** | **$4.58B** | 253,740 | 92 assets; $4.23B monthly transfer volume; −3.65% / 30d | [rwa.xyz/commodities](https://app.rwa.xyz/commodities) |
| **Active strategies (hedge-fund-like / yield)** | **$3.17B** | — | sUSDe $1.6B, eurSAFO $933.8M | [rwa.xyz/institutional-funds](https://app.rwa.xyz/institutional-funds) |
| **Stocks / tokenized equities** | **$2.28B** | 982,890 | 3,315 assets; $9.78B monthly transfer volume; holders +116.88% / 30d | [rwa.xyz/stocks](https://app.rwa.xyz/stocks) |
| **Private equity / VC** | **$1.41B** | — | BCAP $960.7M, TTN-III $362.2M, HERA-I-E $342.2M | [rwa.xyz/institutional-funds](https://app.rwa.xyz/institutional-funds) |
| **Specialty finance / corporate + ABS credit** | **$1.21B** | — | — | [rwa.xyz/institutional-funds](https://app.rwa.xyz/institutional-funds) |
| **Real estate** | **$202.49M** | 18,680 | 105 assets across 11 countries; −0.10% / 30d; 899 monthly active addresses | [rwa.xyz/real-estate](https://app.rwa.xyz/real-estate) |

Two observations that fall straight out of the table: treasuries are **43%** of all distributed RWA value, and real estate — the asset class most often used to sell the RWA narrative — is **0.54%** of it, with fewer than 900 monthly active addresses globally.

Tokenized equities show the fastest holder growth of any class (+116.88% in 30 days to 982,890 holders) on only $2.28B of value, i.e. a very large number of very small positions.

### 1.2b Growth — measured, not asserted

Headline growth claims in this sector are usually undated and unsourced. To put a verifiable number on it, a **fixed basket of 12 major RWA protocols** was priced at three dates from the DefiLlama per-protocol historical series ([api.llama.fi/protocol/&lt;slug&gt;](https://api.llama.fi/protocols), pulled 5 Aug 2026). Same 12 protocols at every date, so the comparison is like-for-like:

*Basket: BlackRock BUIDL, Circle USYC, Ondo Yield Assets, Spiko, Invesco USTB, WisdomTree, OpenEden TBILL, Centrifuge, Anemoy Capital, VanEck Treasury Fund, Hastra, Midas.*

| Date | Basket value | |
|---|---|---|
| 5 Aug 2025 | **$6,563,771,293** | |
| 1 Jan 2026 | **$9,082,788,554** | |
| 5 Aug 2026 | **$16,417,546,752** | |

- **Year-to-date (1 Jan → 5 Aug 2026): +80.8%**
- **Year-on-year (5 Aug 2025 → 5 Aug 2026): +150.1%**

This independently corroborates the commonly cited *"tokenized US Treasury funds ~$16.2B, +77% YTD"* claim — the rwa.xyz treasuries figure is **$16.17B** on 5 Aug 2026 and this basket's measured YTD growth is **+80.8%**, close to and slightly above the +77% figure.

Individual protocol trajectories inside the basket diverge sharply, and the averages hide it:

| Protocol | 5 Aug 2025 | 1 Jan 2026 | 5 Aug 2026 | YoY |
|---|---|---|---|---|
| Circle USYC | $207.3M | $1,523.3M | $3,004.1M | **+1,349%** |
| Spiko | $419.6M | $593.8M | $2,265.1M | **+440%** |
| Hastra | $0 | $0 | $500.7M | **new** |
| Anemoy Capital | $383.6M | $263.5M | $871.2M | +127% |
| BlackRock BUIDL | $2,272.9M | $2,005.2M | $3,493.7M | +54% |
| Invesco USTB | $274.4M | $575.3M | $786.8M | +187% |
| Ondo Yield Assets | $1,377.6M | $1,500.3M | $2,528.1M | +84% |
| Centrifuge | $847.1M | $1,346.7M | $1,628.0M | +92% |
| WisdomTree | $604.9M | $735.3M | $775.7M | +28% |
| OpenEden TBILL | $277.2M | $106.1M | $255.5M | −8% |
| **Midas** | $200.7M | $274.6M | **$115.4M** | **−42%** |

The category grew; roughly half its constituents did not. Growth is concentrated in USYC, Spiko and one entrant (Hastra) that did not exist a year earlier.

### 1.3 Top 10 tokenized treasury products

| # | Product | Ticker | Platform / issuer | Value | Networks |
|---|---|---|---|---|---|
| 1 | Circle USYC | USYC | Circle (ex-Hashnote) | $3.01B | Solana, Ethereum, BNB Chain |
| 2 | BlackRock USD Institutional Digital Liquidity Fund | BUIDL | Securitize | $2.67B | 9 networks |
| 3 | Ondo U.S. Dollar Yield | USDY | Ondo | $2.15B | 12 networks |
| 4 | iBENJI | iBENJI | Franklin Templeton | $1.74B | Ethereum, BNB Chain |
| 5 | Janus Henderson Treasury Fund | JTRSY | Centrifuge (Anemoy) | $882M | 9 networks |
| 6 | JPMorgan OnChain Liquidity-Token MMF | JLTXX | Kinexys Digital Assets | $797M | Ethereum |
| 7 | Invesco Short Duration US Govt Securities Fund | USTB | Superstate | $774M | Solana, Plume, Ethereum |
| 8 | WisdomTree Treasury MMF Digital Fund | WTGXX | WisdomTree | $765M | 8 networks |
| 9 | BENJI | BENJI | Franklin Templeton | $721M | 8 networks |
| 10 | ChinaAMC USD Digital MMF Class I | CUMIU | Libeara | $551M | Ethereum |

Source: [app.rwa.xyz/treasuries](https://app.rwa.xyz/treasuries), 5 Aug 2026.

Note the composition change versus prior years: the #1 slot is now Circle's USYC (acquired from Hashnote), JPMorgan's own money-market token has entered the top 6, and Superstate's flagship fund is now branded as an **Invesco** fund — the asset-manager brands have taken over the league table from the crypto-native issuers.

### 1.4 By network

| # | Network | Total RWA value | Assets | Holders | % distributed |
|---|---|---|---|---|---|
| 1 | Ethereum | $17.20B | 1,737 | 221,475 | 99.4% |
| 2 | Avalanche | $13.33B | 354 | 9,223 | **14.4%** |
| 3 | BNB Chain | $5.84B | 1,196 | 309,680 | 100.0% |
| 4 | Solana | $3.81B | 2,595 | 325,671 | 96.7% |
| 5 | ZKsync Era | $3.16B | 50 | 155 | **30.4%** |
| 6 | Stellar | $3.15B | 70 | 19,191 | 97.5% |
| 7 | Liquid Network | $1.33B | 9 | 58 | 100.0% |
| 8 | Polygon | $1.17B | 405 | 22,524 | **42.3%** |
| 9 | Arbitrum | $839.56M | 2,756 | 9,290 | 97.5% |
| 10 | Monad | $465.55M | 22 | 1,269 | 100.0% |

Source: [app.rwa.xyz/networks](https://app.rwa.xyz/networks), 5 Aug 2026.

The "% distributed" column is the tell. Avalanche's $13.33B is 85.6% *represented* rather than distributed — institutional subnet bookkeeping rather than freely-held tokens. ZKsync Era's $3.16B is 69.6% represented (largely Blockchain Capital's BCAP and Sygnum's fund). Ethereum, BNB Chain, Solana, Stellar and Monad are the networks where the recorded value is overwhelmingly in real, holder-controlled tokens.

Note also the holder-count inversion: **BNB Chain (309,680) and Solana (325,671) each have more RWA holders than Ethereum (221,475)**, on a fraction of the value — retail-sized tokenized-equity and fund positions concentrate there.

### 1.5 DefiLlama RWA category — top protocols

$26.78B total across 153 protocols ([api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026).

| Protocol | TVL | Chains |
|---|---|---|
| BlackRock BUIDL | $3.494B | Ethereum, Aptos, Solana, Avalanche, BNB, Optimism, Arbitrum, Polygon |
| Circle USYC | $3.004B | BNB, Ethereum, Noble, Near |
| Tether Gold | $2.903B | Ethereum, Monad, Plasma, Avalanche, Arbitrum, Celo, Ink, Polygon |
| Ondo Yield Assets | $2.528B | Ethereum, Stellar, Sei, XRPL, Solana, Mantle, Noble, Sui, Aptos, Arbitrum, Polygon + |
| Spiko | $2.265B | Stellar, Arbitrum, Ethereum, Polygon, Base, Starknet, Etherlink |
| Paxos Gold | $1.801B | Ethereum |
| Centrifuge Protocol | $1.628B | Ethereum, Avalanche, Base, Plume, Monad, Pharos, BNB, Optimism, Arbitrum |
| Blockchain Capital (BCAP) | $960.0M | ZKsync Era |
| Ondo Global Markets | $943.2M | Ethereum, BNB, Solana |
| Anemoy Capital | $871.2M | Ethereum, Celo, Base |
| Invesco USTB (Superstate) | $786.8M | Ethereum, Solana, Plume |
| WisdomTree | $775.7M | Ethereum, Stellar |
| Hastra | $500.7M | Ethereum, Solana |
| xStocks (Backed) | $369.4M | Solana, Arbitrum |
| Ethena USDtb | $353.0M | Ethereum |
| OpenTrade | $262.4M | Avalanche, Plume, Ethereum |
| Re | $261.0M | Ethereum, Base, Arbitrum, Avalanche |
| OpenEden TBILL | $255.5M | BNB, XRPL, Ethereum, Solana, Arbitrum |
| OnRe | $250.2M | Solana |
| VanEck Treasury Fund (VBILL) | $193.1M | Avalanche, Ethereum, BNB, Solana |
| DigiFT | $160.7M | Ethereum, Plume, Arbitrum, BNB |
| RealT Tokens | $156.8M | Gnosis Chain |
| Midas RWA | $115.4M | Ethereum, Monad, Hyperliquid, Arbitrum, Plasma, Etherlink, Plume + |
| Apollo ACRED (Securitize) | $115.3M | Ethereum, Solana, Aptos, Sei, Ink, Avalanche, Polygon |
| Nest Credit (Plume) | $112.3M | Plume, Solana, Ethereum |
| Securitize Tokenized AAA CLO Fund | $102.9M | Ethereum |
| Lofty | $100.1M | Algorand |
| Usual USD0 | $94.9M | Ethereum |
| Sky RWA | $79.3M | Ethereum |
| MatrixDock XAUM | $62.3M | BNB, Ethereum, Sui, Solana, Plume |
| stUSDT | $62.3M | Tron, Ethereum |
| MatrixDock STBT | $23.5M | Ethereum |
| Clearpool TPOOL | $20.7M | Flare, Ethereum |
| Tangible RWA | $42.1M | Polygon, Arbitrum, Optimism, re.al, Base, Ethereum |
| Republic Note | $12.4M | Avalanche |

### 1.6 Large RWA-adjacent protocols DefiLlama files *outside* the RWA category

These matter because they are among the biggest real flows in the sector but never appear in "RWA TVL" headlines.

| Protocol | DefiLlama category | TVL (5 Aug 2026) |
|---|---|---|
| Maple Finance | Lending | **$2.268B** |
| Grove Finance (Sky ecosystem allocator) | Onchain Capital Allocator | **$2.429B** |
| Figure Markets Exchange | OTC Marketplace | **$1.572B** |
| Spark Liquidity Layer | Onchain Capital Allocator | $1.583B |
| Falcon Finance (USDf) | Basis Trading | $1.253B |
| Aave Horizon RWA | RWA Lending | $257.5M |
| Pareto Credit | RWA Lending | $234.1M |
| Huma Finance V2 | Yield | $219.4M |
| Figure Markets Democratized Prime | RWA Lending | $175.3M |
| USD AI | RWA Lending | $172.7M |
| RealT RMM Marketplace V2 | Lending | $30.0M |

Source: [api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026.

### 1.7 The failure column — protocols that are effectively dead

Included because a landscape map that only shows survivors is misleading. All figures [api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026.

| Protocol | TVL now | Peak status |
|---|---|---|
| **Credix** | **$1** | Solana emerging-market private credit; functionally wound down |
| **TrueFi** | **$13,825** | Once one of the largest uncollateralized lenders on-chain |
| **Swarm Markets** | **$30,661** | BaFin-regulated tokenized-securities DEX |
| **Untangled Finance** | **$151,524** | Tokenized private credit (Celo/Polygon) |
| **Goldfinch** | **$1.84M** | Once >$100M of emerging-market private credit |
| **Tinlake (Centrifuge legacy)** | **$61,307** | Superseded by Centrifuge V3 |
| **Clearpool Lending** | **$256,219** | Main lending product; only TPOOL ($20.7M) retains size |
| **Parcl V3** | **$1.12M** | Real-estate perps; V2 at $5,359 |

Token prices tell the same story: TRU at $0.00086 ($1.08M cap), GFI at $0.0311 ($2.90M cap), PRCL at $0.0059 ($5.90M cap) — all [CoinGecko](https://api.coingecko.com/api/v3/simple/price), 5 Aug 2026.

---

## 1.9 Master summary table

All TVL/value figures are **5 August 2026**, sourced from [api.llama.fi/protocols](https://api.llama.fi/protocols) (DefiLlama, "DL") or [app.rwa.xyz](https://app.rwa.xyz/) ("RW") as marked. Where the two disagree materially the discrepancy is noted in the protocol's detailed section.

### Tokenized treasuries and money-market funds

| Protocol / product | Asset class | Chains | Value | Compliance standard | Customer |
|---|---|---|---|---|---|
| **Circle USYC** | T-bills + reverse repo | BNB (97%), Ethereum, Solana, Noble, NEAR, Canton | $3.01B RW / $3.00B DL | ERC-20 + allowlist; SPL Token-2022. Reg S | Non-US institutions only (38 holders) |
| **BlackRock BUIDL** | T-bills, repo, cash | Ethereum, Aptos, Solana, Avalanche, BNB, Optimism, Arbitrum, Polygon, Tempo | $2.67B RW / $3.49B DL | ERC-20/BEP-20 + KYC whitelist; Token-2022; Aptos-FA. Reg D 506(c) + §3(c)(7) | US qualified purchasers; protocols as reserve (114 holders) |
| **Ondo USDY** | T-bills, ETF, bank deposits | 11 chains | $2.15B RW | ERC-20 + allowlist. Reg S | Non-US retail + institutions (15,559 holders) |
| **Spiko** | EU + US MMFs — but **only 48.9% is Treasuries**; 51.11% is an Amundi/BNP total-return-swap fund. Real Treasury book **$1.07B** | Stellar, Arbitrum, Ethereum, Polygon, Base, Starknet, Etherlink | $2.27B DL (**+82.2% in ONE day**, 24 Jul 2026, when DefiLlama began counting SAFO) | UCITS SICAV (France, AMF); **allowlist-only** | EU institutions/retail; US excluded. **EUR 83.5% / USD 13.4% / GBP 2.1%** |
| **Franklin iBENJI** | Govt securities, repo | Ethereum, BNB | $1.74B RW | ERC-20/BEP-20; transfer-agent registry | Institutions, $5M min (37 holders) |
| **Janus Henderson JTRSY** | Treasuries | 9 networks | $882M RW | via Centrifuge/Anemoy | Institutions |
| **JPMorgan JLTXX** | Money-market fund | Ethereum | $797M RW | Kinexys permissioned | Institutions |
| **Invesco USTB** (Superstate) | Short-duration T-bills | Ethereum (99%), Solana, Plume | $774M RW / $787M DL | Upgradeable OZ ERC-20 + `AllowlistV3`/Entity Ids; Token-2022 with permissionless `Thaw`. Reg D 506(c) + 3(c)(7) | US QP + accredited (104 holders) |
| **WisdomTree WTGXX** | Treasury MMF | Ethereum, Stellar | $765M RW | Transfer-agent registry | Retail + institutions |
| **Franklin BENJI (FOBXX)** | **Registered '40 Act govt MMF** | Stellar, Polygon, Arbitrum, Avalanche, Aptos, Ethereum, Base, Solana, BNB | $721M RW | **SEC-registered mutual fund; chain is the official share register** | **US retail, $20 minimum** (1,126 holders) |
| **Libeara ChinaAMC CUMIU** | USD money-market fund | Ethereum | $551M RW | Permissioned | Institutions |
| **Ondo OUSG** | Fund-of-funds (MMF shares) | Ethereum, Polygon, Solana, XRPL | $451M RW | ERC-20 + allowlist. Reg D 506(c) + 3(c)(7) | US QP only (60 holders) |
| **OpenEden TBILL** | Short-dated T-bills | BNB (79%), XRPL, Ethereum, Solana, Arbitrum | $256M DL | Allowlist-only, BVI professional fund | Professional investors (48 holders) |
| **VanEck VBILL** | Treasuries | Avalanche, Ethereum, BNB, Solana | $193M DL | Securitize allowlist | Institutions |
| **Midas** | Multi-strategy (only 1 of ~22 products is T-bills) | Ethereum, Monad, Hyperliquid, Arbitrum, Plasma, Etherlink, Plume | $115M DL / $582M own site | **Gated mint, free transfer** | Retail + DeFi protocols |
| **Sygnum / Fidelity ILF** | Money-market fund | ZKsync Era | $23.9M DL | Swiss bank issuer | Institutions |
| **Matrixdock STBT** | T-bills + reverse repo | Ethereum | $23.5M DL (**−85.7% from ATH**) | **Genuine ERC-1400** (1594+1643+1644); `isControllable()` returns true; force-transfer of 2,819,088 wSTBT demonstrated | Professional (44 holders) |
| **Etherfuse** | LatAm sovereign bonds (CETES etc.) | Solana, Polygon, Base, Monad, Stellar | $0.97M–$19M (**disputed**) | — | LatAm retail |

### Tokenized equities

| Protocol | Asset class | Chains | Value | Compliance standard | Customer |
|---|---|---|---|---|---|
| **bStocks** (Binance) | US equities | BNB Chain only | $574M RW | Offshore wrapper | Non-US retail (163,937 holders) |
| **xStocks** (Backed) | US equities/ETFs | 10 networks (Solana 63%) | $540M RW / $369M DL | Jersey issuer, Liechtenstein FMA prospectus, Reg S. **No KYC gate — only a Chainalysis sanctions screen.** Solana mint has **`permanentDelegate` + freeze + pause** | Non-US retail (274,872 holders) |
| **Ondo Global Markets** | 100+ US equities/ETFs | Ethereum, BNB, Solana | $943M DL | **Structured notes (debt)**, BVI SPV, Reg S | Non-US, institutional access |
| **Securitize (SECZ + EXOD)** | Real registered shares | Solana, Avalanche, Algorand | $218M RW | SEC transfer agent + ATS | Accredited/institutional |
| **Dinari** | US equities | — | $32M RW | — | Retail (14,001 holders) |
| **Robinhood** | US equities (1,917 assets) | Robinhood network | **$28M RW** | Broker-dealer wrapper | EU retail (**368,445 holders**) |
| **Superstate Opening Bell** | **Actual SEC-registered shares with governance rights** | Ethereum, Solana | — | Allowlist; **no accreditation required** | Public-company issuers |
| **Monday Trade** (via Anchored) | Top-10 NASDAQ equities | Monad | UNVERIFIED | Self-custodial DEX; issuer-level restrictions | Retail |

### Private credit and on-chain lending

| Protocol | Asset class | Chains | Value | Compliance standard | Customer |
|---|---|---|---|---|---|
| **Maple Finance** | Institutional **over**-collateralised crypto lending + basis trade | Solana, Ethereum | $2.27B DL (−30% from ATH 30 Oct 2025). **Own site claims $4.31B by adding $1.90B borrower collateral to $1.54B of loans** | ERC-4626 vaults (syrupUSDC/USDT/USDG); KYC'd institutional pools | Institutions; SYRUP $194.7M cap. **LIVE: Core Foundation Cayman injunction (26 Sep 2025) alleging $150M+ lender BTC impaired** |
| **Figure / Provenance** | **HELOCs, DSCR, personal loans** | Provenance | **$26.89B total assets**; $20.8B HELOC token (RW); exchange "$1.57B DL" is **93% customer cash — real on-chain ≈$106M** | Provenance-native; SEC-reporting Nasdaq issuer (FIGR); **profitable, $134.3M FY2025 net income** | Consumers + institutional loan buyers; 300+ partner lenders |
| **Hastra** | **Wrapped YLDS (99.9%)** — Figure's DeFi valve | Ethereum ($327M), Solana ($173M) | $500.7M DL (at ATH) | wYLDS held permissionlessly; underlying YLDS is KYC-gated | DeFi — **not an independent protocol** |
| **Centrifuge** | Fund issuance rails (not an underwriter) | Ethereum, Avalanche, Base, Plume, Monad, Pharos, BNB, Optimism, Arbitrum | **$1.63B DL / $1.8B own site / $746M RW** (−18% from ATH $1.991B, 24 Apr 2026) | ERC-20 share tokens + ERC-7540/4626 vaults; investor whitelisting | Janus Henderson, Apollo, NYLIM, S&P DJI; CFG $64.4M cap |
| **Anemoy Capital** | Treasury + AAA CLO funds | Ethereum, Celo, Base | $871M DL | Fund wrapper | Institutions |
| **Aave Horizon RWA** | Stablecoin borrowing vs RWA collateral | Ethereum | $257M DL | Permissioned Aave market | Institutions/qualified |
| **Pareto Credit** | Private credit marketplace | Ethereum, Polygon, Arbitrum, Optimism | $234M DL | KYC'd | Institutional lenders |
| **Huma Finance** | PayFi / payment receivables | Solana + **Scroll** (EVM pools) | **$219M DL (at ATH)** | Tiered; **geoblocks India** | Retail + institutions; 100K+ LPs; HUMA $34.1M cap, −83% from ATH |
| **USD AI** | AI/compute infrastructure lending | Arbitrum | $173M DL | — | DeFi |
| **Figure Democratized Prime** | Crypto/cash-backed lending | Provenance | $175M DL | Permissioned | Retail + institutions |
| **Clearpool** | T-bill pool + uncollateralised institutional lending | Flare, Ethereum + 8 more | $20.95M total — but **$20.69M is the Flare T-Pool; the actual loan book is $256,219 (−98.99%)** | Prime (KYC) + Dynamic (permissionless to whitelisted borrowers) | Institutions; CPOOL $18.0M cap. **No publicly documented realized default** |
| **Goldfinch** | EM private credit → now a feeder to Ares/Apollo/Golub | Ethereum, Base | **$1.84M DL (−96.6%)** | Non-US only; quarterly liquidity | **WINDING DOWN — GIP-87 passed 23 Jun 2026 (100% YES). 8 pools, $53.82M outstanding, ZERO performing.** GFI $2.90M cap |
| **Untangled** | Private credit → pivoted to vaults/lending | **Stellar** (remaining $151K), + 2 other listings | **~$303K DL combined** | SOT/JOT ERC-20 tranches, Luxembourg SPV | **Pivoted off private credit entirely** |
| **TrueFi → Brila Finance** | Was uncollateralised lending; now NFT lending + treasury yield | Ethereum, Arbitrum, HyperEVM | **$13.8K DL (−100.00% from $813.7M)** | — | **Rebranded 5 Mar 2026.** BVI Foundation wound up, Panama entities formed, TRU→BRLA swap **portal closed Q2 2026 — unmigrated TRU is stranded** |
| **Credix** | EM private credit | Solana | **$10.67M loans outstanding; $1.00 available liquidity** | — | **In runoff**; company pivoted to non-crypto Brazilian B2B credit. **Never hacked** — see disambiguation in §7 |
| **Polytrade** | Trade finance / RWA marketplace | Multi | **$7.89 DL** | — | **Dead**; TRADE −98.8% from ATH |

### Issuance and compliance infrastructure

| Protocol | What it does | Chains | Value | Standard | Customer |
|---|---|---|---|---|---|
| **Securitize** | SEC transfer agent + broker-dealer + ATS; issues BUIDL, ACRED, VBILL | 10+ | **$4.89B across 24 RWAs (RW)** | ERC-20 + allowlist, Token-2022, Aptos-FA | BlackRock, Apollo, VanEck, Hamilton Lane, KKR |
| **Tokeny** (Apex Group) | T-REX platform; authored ERC-3643 | Public + private | $32B claimed (undated), 120+ customers | **ERC-3643 / ONCHAINID** | Banks, fund admins |
| **DigiFT** | **MAS-licensed on-chain exchange** (RMO + CMS) | Ethereum, Plume, Arbitrum, BNB | $161M DL | Regulated venue | Institutions |
| **Brickken** | White-label issuance | BNB, Ethereum, Base, Avalanche, Polygon | $42.4M DL | Embedded compliance | Businesses |
| **Stobox** | Turnkey tokenization | Arbitrum, BNB, Polygon | $14.0M DL | Regulated infra | Businesses |
| **Republic** | Mirror Tokens (rSpaceX), Republic Note | Avalanche | $12.4M DL | **Reg CF / Reg A+ — non-accredited US retail** | US retail |
| **INX** | SEC broker-dealer + ATS; first registered token IPO | — | UNVERIFIED | Full BD/ATS | Retail + institutions |
| **Swarm** | BaFin-regulated tokenized-securities DEX | Ethereum, Polygon | **$30.7K DL** | KYC gate, free transfer post-issuance | **Effectively dormant** |

### RWA-specific chains

| Chain | Architecture | RWA value on chain | Native token (5 Aug 2026) | Compliance model |
|---|---|---|---|---|
| **Canton** | Privacy L1, Daml, CometBFT Global Synchronizer | $198K DL (opaque by design) | **Canton Coin $4.275B cap** | Chain-level; IP whitelist + SV sponsor; sub-transaction privacy |
| **Provenance** | Figure's chain (Cosmos SDK) | **$26.89B total assets** (chain explorer) | HASH | 98 validators, but **7 control >33.4%**, all at 60% commission |
| **Plume** | Arbitrum Nitro/Stylus L2 | $149.7M DL (chain DeFi TVL $6.66M) | PLUME $65.9M cap | **Sequencer-level OFAC screening via Forta Firewall** |
| **Pharos** | Modular L1, EVM+WASM, AsyncBFT, SPNs | $135.2M DL (chain DeFi TVL $10.8M) | PROS | **Protocol-layer ZK-KYC/AML** (announced) |
| **MANTRA** | Cosmos SDK + EVM L1 | — (chain TVL $559K) | **$30.1M–$68.1M (disputed); −99.4% from ATH** | Chain-level, VARA licence |
| **Polymesh** | Purpose-built permissioned security-token chain | not tracked by DL | POLYX $41.9M cap | Chain-level identity |

### Real estate, commodities, synthetics

| Protocol | Asset class | Chains | Value | Compliance | Customer |
|---|---|---|---|---|---|
| **Tether Gold (XAUT)** | Physical gold | Ethereum, Monad, Plasma, Avalanche, Arbitrum, Celo, Ink, Polygon | $2.46B RW / $2.90B DL | Issuer/vault detail **UNVERIFIED** | Global retail + institutions |
| **Justoken (JMWH + soy)** | Warehouse receipts + agri commodities | XRPL, Polygon | **$2.83B RW** | — | Asia institutions |
| **Paxos Gold (PAXG)** | Physical gold (LBMA London) | Ethereum, Solana | $1.79B RW | **Paxos Trust Company N.A., OCC-regulated**; monthly attestation | Global retail + institutions |
| **Ctrl Alt** | **Tokenized diamonds** | XRPL | $151M RW | — | Institutions |
| **RealT** | US rental property | Gnosis Chain | $157M DL (+$30M RMM) | KYC; property-level entities | Global retail (65K+ investors) |
| **Lofty** | US rental property | Algorand | $100M DL | KYC; **per-property LLC membership** | Global retail, ~$50 min |
| **Reental** | Property | Polygon | $80M RW | — | Retail |
| **Groma** | Boston real-estate trust | Base | $68.6M RW | — | Retail |
| **Matrixdock XAUm** | Gold (Asia vaults) | BNB, Ethereum, Sui, Solana, Plume | $62.3M DL | Permissioned + permissionless modes | Retail + institutions |
| **Tangible** | Property SPVs + USTB | Polygon, Arbitrum, Optimism, re.al, Base, Ethereum | $42.1M DL | SPV per property | Retail |
| **Re** | **Reinsurance** | Ethereum, Base, Arbitrum, Avalanche | $261M DL | — | DeFi + institutions |
| **OnRe** | **Reinsurance** | Solana | $250M DL | — | DeFi |
| **Ostium** | RWA perps (FX, metals, indices, stocks) | Arbitrum | $18.1M DL | **No KYC** | Retail traders |
| **Parcl** | Real-estate index perps (27 markets) | Solana | $1.12M DL | **No KYC** | Retail traders; PRCL $5.90M cap |
| **Toucan / KlimaDAO** | Carbon credits | Polygon, Celo, Base, Regen | **$535K / $13.1K DL** | — | **Category collapsed** |

### RWA-backed allocators and synthetic dollars

| Protocol | What it is | Chains | Value | Note |
|---|---|---|---|---|
| **Grove Finance** | Sky-ecosystem RWA allocator | Ethereum, Base, Avalanche, Plume | **$2.43B DL** | 3rd-largest RWA flow in the sector |
| **Spark Liquidity Layer** | Sky-ecosystem allocator | 6 chains | $1.58B DL | |
| **Falcon Finance (USDf)** | Synthetic dollar | Multi | $1.25B DL | FF $1.42B cap |
| **Blockchain Capital (BCAP)** | Tokenized VC fund interest | ZKsync Era | $960M DL | Indirect, fractional, **non-voting** economic interest |
| **Ethena USDtb** | BUIDL-backed digital dollar | Ethereum | $353M DL | **−80.8% from Nov-2025 ATH** |
| **Usual (USD0)** | RWA-backed stablecoin | Ethereum | $94.9M DL | **−94.9% from Jan-2025 ATH**; caused the USYC collapse |
| **Sky RWA** | Maker/Sky RWA collateral | Ethereum | $79.3M DL | |
| **Elixir** | Synthetic dollar | — | **$13 DL** | Total write-off |

---


## 2. Token standards and compliance architecture

Every protocol in this document sits somewhere on a spectrum from "ERC-20 with an allowlist mapping" to "permissioned chain where the ledger itself enforces eligibility". This section defines the options precisely, because the choice determines what is and is not possible downstream — above all whether the asset can touch DeFi.

### 2.1 ERC-3643 / T-REX — full technical deep dive

**What it is.** ERC-3643 is the formal Ethereum standard for permissioned tokens, finalised as an EIP and maintained as the open-source T-REX ("Token for Regulated EXchanges") suite. It is governed by the **ERC3643 Association (ERC3643 ASBL), a Luxembourg non-profit** with 20+ founding members including **Invesco, Bitstamp, Capgemini, Polygon and DLA Piper**. The Association claims **"more than $32 billion assets tokenized"** using ERC-3643 — note this figure is published without a date on [erc3643.org](https://www.erc3643.org/) and should be treated as a marketing aggregate, not a measured TVL.

Primary sources: [EIP-3643](https://eips.ethereum.org/EIPS/eip-3643), [docs.erc3643.org](https://docs.erc3643.org/), [github.com/TokenySolutions/T-REX](https://github.com/TokenySolutions/T-REX).

**Contract architecture — six contracts plus an identity system.**

1. **Token contract (`IERC3643`)** — ERC-20-compatible surface with a compliance layer wrapped around every state-changing call.
   - Transfers: `transfer()`, `transferFrom()` — both run the full compliance check
   - Supply: `mint()`, `burn()`
   - Coercive: `forcedTransfer()` — bypasses compliance rules but still requires the receiver to be verified
   - Wallet controls: `setAddressFrozen()`, `freezePartialTokens()`, `unfreezePartialTokens()`
   - Global: `pause()`, `unpause()`
   - Recovery: `recoveryAddress()` — moves a holder's balance and on-chain history to a new wallet when keys are lost
   - Batch: `batchTransfer()`, `batchMint()`, `batchBurn()`, `batchFreezePartialTokens()` and others

2. **Identity Registry (`IIdentityRegistry`)** — maps wallet addresses to on-chain identity contracts plus an ISO-3166 country code. Key calls: `registerIdentity()`, `updateIdentity()`, `deleteIdentity()`, `batchRegisterIdentity()`, `contains()`, `investorCountry()`, and critically **`isVerified()`**, which is the eligibility oracle for the whole system.

3. **Identity Registry Storage (`IIdentityRegistryStorage`)** — storage split out from logic so that **multiple tokens can share one investor whitelist**. This is the piece that makes an issuer's KYC work reusable across an entire product line: `addIdentityToStorage()`, `modifyStoredInvestorCountry()`, `bindIdentityRegistry()`, `unbindIdentityRegistry()`.

4. **Trusted Issuers Registry (`ITrustedIssuersRegistry`)** — the list of parties whose attestations count. `addTrustedIssuer()`, `removeTrustedIssuer()`, `updateIssuerClaimTopics()`, `getTrustedIssuersForClaimTopic()`.

5. **Claim Topics Registry (`IClaimTopicsRegistry`)** — declares *which* claims a holder must possess for this specific token (e.g. KYC, AML, accreditation). `addClaimTopic()`, `removeClaimTopic()`, `getClaimTopics()`.

6. **Compliance contract (`ICompliance`)** — offering-level rules, implemented as pluggable modules. `canTransfer()` for the pre-flight check; `transferred()`, `created()`, `destroyed()` as post-hooks so modules can maintain counters (e.g. holders-per-country); `bindToken()`, `unbindToken()`.

**ONCHAINID — the identity layer.** ONCHAINID is a smart-contract identity implementing **ERC-734 (key management) and ERC-735 (claims)**. Its properties, per [docs.erc3643.org](https://docs.erc3643.org/):

- A wallet is explicitly **not** an identity. One person may control many wallets; all of them link to a single ONCHAINID, so compliance is enforced per *person*, not per address. This is the core design argument against plain allowlists.
- **Claims** are attestations issued by trusted Claim Issuers. Sensitive data (ID documents, photos) stays **off-chain with the claim issuer**; only a signature/hash goes on-chain. This is how the design attempts to satisfy privacy regulation while remaining verifiable.
- Claims can be **generic** (reusable across tokens and issuers — e.g. accreditation status) or **specific** to one offering.
- All ONCHAINIDs are deployed as **beacon proxies via an `IdFactory` using CREATE2**, so the same deployer wallet gets the **same ONCHAINID address on every EVM chain**. Because most claim signatures bind to the claim content plus the ONCHAINID address, **claims signed on one chain are valid on all of them without re-signature**. This is the standard's strongest cross-chain property.
- ONCHAINIDs can act as wallets directly (via `execute`/`approve` inherited from ERC-734) and the docs note the design can be made **ERC-4337-compatible** by adding a `userOperation` function.

**The exact transfer-check flow.** On a `transfer()` the token requires *all* of the following (code as given in the EIP):

```solidity
require(!_frozen[_to] && !_frozen[msg.sender], "ERC-3643: Frozen wallet");
require(_amount <= balanceOf(msg.sender) - (_frozenTokens[msg.sender]),
        "ERC-3643: Insufficient Balance");
require(_tokenIdentityRegistry.isVerified(to), "ERC-3643: Invalid identity");
require(_tokenCompliance.canTransfer(from, to, amount), "ERC-3643: Compliance failure");
```

and `isVerified()` itself resolves in four steps:
1. Fetch the recipient's ONCHAINID from Identity Registry Storage.
2. Compare the claims held against the requirements in the Claim Topics Registry and Trusted Issuers Registry.
3. Validate each claim's signature against the Claim Issuer contract (so a revoked issuer invalidates its claims retroactively).
4. Return true/false.

Both `isVerified()` and `canTransfer()` are view functions, so a front-end or an integrating protocol can **simulate eligibility before submitting**. That pre-flight capability is what makes limited DeFi integration feasible at all.

**Modular compliance modules.** The docs are explicit that these were built by tokenization platforms and are **not part of the open-source protocol** — an important caveat, since it means two "ERC-3643 tokens" can enforce entirely different rules:

| Module | Function |
|---|---|
| `CountryAllowModule` | Whitelist of permitted investor countries |
| `CountryRestrictModule` | Blacklist of prohibited countries |
| `MaxBalanceModule` | Cap on tokens held by any single address |
| `SupplyLimitModule` | Hard cap on total supply |
| `TimeTransfersLimitsModule` | Volume ceiling per rolling time window |
| `TimeExchangeLimitsModule` | Per-exchange transfer limits within a timeframe |
| `ExchangeMonthlyLimitsModule` | Monthly transfer ceiling |
| `TransferFeesModule` | Protocol fee taken on each transfer, paid to a collector address |
| `TransferRestrictModule` | Permit-list of addresses allowed to transfer at all, with batch management |

**Upgradeability.** T-REX uses **ERC-1822 (UUPS)** for contract upgrades and a **Beacon Proxy** pattern for centralised version management across an issuer's whole token estate.

**Criticisms and limitations** — stated plainly, since this is the standard most likely to be adopted by any new entrant:

- **The agent role is a centralisation point by design.** `IAgentRole` (`addAgent`, `removeAgent`, `isAgent`) grants addresses the power to force transfers, freeze wallets and balances, pause the token, and re-issue a holder's position to a new address. `forcedTransfer()` and `recoveryAddress()` are, functionally, an issuer backdoor over any holder's assets. This is intentional — it is what makes court-ordered transfers and lost-key recovery possible — but it means an ERC-3643 token is never bearer-like, and holder custody is always conditional.
- **Gas cost.** Every transfer performs a registry lookup, a claim-topic comparison, N signature validations, and a compliance-module loop. This is materially more expensive than an ERC-20 transfer and scales with the number of required claims and active modules.
- **DeFi incompatibility is structural, not incidental.** An AMM pool, a lending-market contract, or a vault is *an address without an ONCHAINID*. Unless that contract is itself registered and verified, `isVerified()` fails and the transfer reverts. Composability therefore requires per-protocol whitelisting of specific contract addresses — which is why almost every ERC-3643 asset that reaches DeFi does so through a *wrapper* or a permissioned deployment (isolated Morpho markets, Aave Horizon) rather than open pools.
- **Module fragmentation.** Because the compliance modules are not part of the standard, "ERC-3643 compliant" tells an integrator very little about what rules actually apply to a given token.
- **The $32B figure is undated** on the Association's own site and cannot be reconciled with any independent measure.

Security: the EIP notes audits by Kaspersky and Hacen, with no notable vulnerabilities reported against the core principles.

### 2.2 Competing and adjacent standards

| Standard | Model | Where it fits |
|---|---|---|
| **ERC-3643 (T-REX)** | On-chain identity (ONCHAINID) + modular compliance contract; person-level, cross-chain-portable claims | The de facto European/institutional standard; Tokeny and much of the EU tokenization stack |
| **ERC-1400 / ERC-1410 (Polymath lineage)** | **Partitioned/tranched** security token: balances split into partitions (e.g. Reg D vs Reg S lots, lockup tranches) with `transferByPartition`, plus documented `canTransferByPartition` status codes | Preferred where an instrument genuinely needs *tranching* — different lots of the same security with different restrictions. Heavier and less adopted than 3643 |
| **ERC-1404** | Minimal "simple restricted token": `detectTransferRestriction()` returns a code, `messageForTransferRestriction()` explains it. No identity layer at all | The lightest possible compliance wrapper; the issuer defines restriction logic entirely off-standard |
| **ERC-20 + allowlist mapping** | A `mapping(address => bool)` checked in a transfer hook. Wallet-level, not person-level | By far the most *common* pattern in production — used by most US treasury-fund tokens because the issuer already has a transfer agent performing identity checks off-chain and only needs the chain to enforce a binary list |
| **ERC-7518** | Multi-class/dynamic-payload token standard aimed at regulated assets with lifecycle events | Emerging; limited production use |
| **SPL token + freeze authority** (Solana) | Mint carries a freeze authority that can freeze any token account; the Token-2022 permanent-delegate extension enables forced transfer | The Solana equivalent of allowlist + forced transfer; used by xStocks, Ondo Global Markets and Securitize's Solana deployments |
| **Permissioned chain** | Eligibility enforced at the ledger/validator layer rather than the token layer | Canton, Provenance, Polymesh. Removes the need for token-level checks but removes public composability |

**The practical trade-off** that runs through the entire landscape: token-level permissioning (3643, allowlists) keeps the asset on a public chain where it *could* be composable but usually is not; chain-level permissioning (Canton, Provenance) gives institutions the privacy and control they actually ask for, but yields a walled garden. Almost every protocol below has picked one of these two, and its choice predicts its customer base.

---


## 3. Issuance and compliance infrastructure

These companies do not (mostly) own the assets. They provide the rails — legal wrappers, transfer agency, identity, trading venues — that other people's assets ride on. Their economics are fee-on-AUM and fee-on-issuance rather than spread.

### 3.1 Securitize

**What it is.** Securitize is the largest tokenization platform in the market by assets under tokenization. Unlike almost every other protocol in this document, it is not primarily a smart-contract protocol — it is a stack of **US-regulated financial entities** (SEC-registered transfer agent, broker-dealer, and alternative trading system) with a token-issuance layer bolted on top. When BlackRock, Apollo, VanEck, Hamilton Lane or KKR want a fund on-chain, Securitize is the entity that does the paperwork, maintains the official shareholder register, and mints the token.

**Asset classes.** Money-market/treasury funds (BUIDL, VBILL), private credit and structured credit (Apollo ACRED, the Tokenized AAA CLO Fund), private equity/VC funds (Hamilton Lane), crypto index funds (Mantle Index Four), and corporate equity (Exodus Movement's Class A shares; Securitize's own shares as SECZ).

**Scale (5 Aug 2026).** **$4.89B distributed asset value across 24 tokenized RWAs**, per [app.rwa.xyz/platforms/securitize](https://app.rwa.xyz/platforms/securitize). Individual products visible in the DefiLlama and rwa.xyz datasets on the same date:

| Product | Value | Chains |
|---|---|---|
| BlackRock BUIDL | $3.494B (DefiLlama) / $2.67B (rwa.xyz) | Ethereum, Aptos, Solana, Avalanche, BNB, Optimism, Arbitrum, Polygon |
| Apollo Diversified Credit Securitize Fund (ACRED) | $115.3M | Ethereum, Solana, Aptos, Sei, Ink, Avalanche, Polygon |
| Mantle Index Four Fund | $117.6M | Mantle |
| Securitize Tokenized AAA CLO Fund | $102.9M | Ethereum |
| Securitize Corp. (SECZ) — own equity | $170.5M | Solana, Avalanche |
| Exodus Movement Inc. (EXOD) | $47.6M | Algorand |
| Real estate (1 asset) | $16.3M | Ethereum |
| VanEck Treasury Fund (VBILL) | $193.1M | Avalanche, Ethereum, BNB, Solana |
| Hamilton Lane Senior Credit Opportunities | $4.29M | Polygon, Ethereum, Optimism |

Note the **BUIDL discrepancy**: DefiLlama reports $3.494B, rwa.xyz reports $2.67B on the same date. The likely cause is DefiLlama aggregating share classes or including the BUIDL-backed collateral held inside other protocols. Flagged, not resolved.

**Mechanics.** An asset manager appoints Securitize as **transfer agent** (SEC-registered) — meaning Securitize maintains the legally authoritative record of who owns the fund's shares. The token is a mirror of that register, not a bearer instrument: the register is the truth, the chain is a representation of it. Subscription is fiat or stablecoin through Securitize's platform; the fund's assets sit with a conventional custodian (for BUIDL, BNY Mellon acts as custodian and administrator; the CLO fund's services are provided by BNY per [BNY's announcement](https://www.bny.com/corporate/global/en/about-us/newsroom/company-news/securitize-launches-tokenized-aaa-clo-fund-with-services-provided-by-bny-bringing-institutional-structured-credit-on-chain.html)). Redemption is a fund redemption processed by the transfer agent, settling in fiat or stablecoin.

**Compliance model.** ERC-20 with an allowlist enforced by the transfer agent, plus SPL/Token-2022 equivalents on Solana. Offerings are made under **Reg D 506(c)** (US accredited/qualified purchasers) and **Reg S** (non-US), which is why minimums on the institutional funds run to $5M for BUIDL-class products and why the holder counts are so small relative to the value. Transfers are restricted to wallets whitelisted by Securitize; a transfer to any other address reverts. Securitize also operates **Securitize Markets**, an SEC-registered broker-dealer and ATS, so a secondary trade can be executed on-venue rather than peer-to-peer.

**What a user can do.** Browse and subscribe to primary offerings; hold tokens in a Securitize-linked wallet; receive distributions on-chain; redeem through the platform; trade eligible assets on Securitize Markets ATS; use certain tokens as collateral in permissioned DeFi venues.

**Fees / business model.** Issuance and setup fees to the asset manager, ongoing basis-point administration and transfer-agent fees on AUM, and trading fees on the ATS. Exact schedules are not published; `UNVERIFIED`.

**Customers.** Exclusively institutional issuers (BlackRock, Apollo, VanEck, Hamilton Lane, KKR, Mantle) and accredited/qualified investors on the buy side. Other protocols are also customers: Ethena's USDtb is backed largely by BUIDL, and Securitize's sACRED wrapper is what allows ACRED into isolated Morpho markets.

**Limitations and criticisms.**
- Concentration: a very large share of the entire "tokenized RWA" number in the market runs through one private company's transfer-agent register. That is a single point of legal and operational failure.
- The token is a *representation*; in a dispute the register controls. Holders do not have bearer rights.
- Whitelist gating means the assets are only composable where Securitize has explicitly enabled it.
- Minimums (commonly $5M for the flagship institutional funds) exclude essentially all retail.

**Composability.** Partial and deliberate. BUIDL is used as reserve collateral by Ethena (USDtb) and accepted in some institutional venues; ACRED reaches Morpho via the sACRED wrapper; the rest is a walled garden.

### 3.2 Tokeny

**What it is.** Tokeny is the Luxembourg-based tokenization software company that authored the **T-REX protocol** and drove **ERC-3643** into an Ethereum standard. It sells the "onchain finance operating system" — the issuance, compliance and investor-management software — to financial institutions that want to run tokenization themselves rather than outsource the register. **Apex Group acquired a majority stake in May 2025** ([tokeny.com](https://tokeny.com/)), placing it inside a large fund-administration group.

**Asset classes.** Agnostic — equity, debt, funds, real estate, e-money and loyalty programs, per its own documentation.

**Scale.** **$32B total value tokenized and 120+ customers**, per [tokeny.com](https://tokeny.com/) (accessed 5 Aug 2026). This is the same $32B figure the ERC3643 Association publishes, so the two should not be added together. Named clients include **Apex Group, ABN AMRO, BlocHome, SkyBridge Capital and Fasanara**.

**Mechanics.** Tokeny does not custody or issue. An issuer deploys a T-REX token suite (token + identity registry + registry storage + trusted issuers + claim topics + compliance modules), appoints KYC providers as trusted claim issuers, and manages investors through Tokeny's interface. Legal issuance remains entirely the client's responsibility.

**Compliance model.** ERC-3643 / ONCHAINID as described in §2.1 — the most rigorous on-chain compliance architecture in production. Supports both public and private chains; Polygon and Avalanche appear in recent client deployments.

**Fee model.** Software licensing and per-issuance fees; not published. `UNVERIFIED`.

**Customers.** Banks, fund administrators, asset managers — not retail, not DeFi protocols.

**Limitations.** Inherits every ERC-3643 limitation in §2.1. Its headline value figure is undated and unaudited. As software rather than infrastructure, it holds no assets and its "TVL" is not comparable to any protocol number in this document.

**Composability.** The tooling is neutral; in practice its clients' tokens are permissioned and largely non-composable.

### 3.3 Swarm (Swarm Markets)

**What it is.** Swarm Markets was built as the first BaFin-regulated DeFi protocol — a KYC-gated DEX where tokenized stocks, bonds and gold traded against crypto in a single pool structure, with the stated ambition of a unified market ("gold/BTC in one market infrastructure", per its own docs).

**Current status — effectively dormant.** DefiLlama reports Swarm Markets TVL of **$30,661** on Ethereum and Polygon as of 5 Aug 2026 ([api.llama.fi/protocols](https://api.llama.fi/protocols)). Its public site returned HTTP 403 to automated retrieval on the same date, so its current operating posture is `UNVERIFIED`, but the on-chain figure is unambiguous: this protocol no longer holds meaningful assets.

**Mechanics (as documented).** Users onboard with KYC/AML. Security tokens are purchased with USDC; redemption returns **the USD value of the underlying stocks in USDC, not the stocks themselves** — the docs state plainly: *"Presently we don't have a license to transfer real underlying stocks directly to token holders."* A decentralised OTC (`dOTC`) smart contract allows peer offers against listed assets. Notably, **after initial issuance the RWA tokens are freely transferable** between KYC'd users.

**Compliance model.** Platform-level KYC gate; token transferable post-issuance among verified users. Chains: Ethereum and Polygon. SMT is the protocol token, with a documented **no team allocation**.

**Limitations.** The redemption design — cash-settled value rather than delivery of the security — makes the instrument economically a derivative on the stock rather than ownership of it, which is the same criticism levelled at most tokenized-equity products. Combined with near-zero TVL, Swarm is best read as a cautionary case: full regulatory licensing did not produce liquidity.

**Composability.** Was designed to be composable within its own permissioned pools; not composable with open DeFi.

### 3.4 INX

**What it is.** INX is a US-regulated trading group for digital securities. Its historic significance is being the first company to complete an **SEC-registered token IPO** (an F-1-registered public offering of a blockchain token). It now operates as a regulated venue for crypto and tokenized securities.

**Regulated entities**, per [inx.co](https://www.inx.co/) (accessed 5 Aug 2026):
- **INX Digital, Inc. (INXD)** — registered with FinCEN and multiple US states as a money transmitter
- **INX Securities, LLC (INXS)** — SEC-registered broker-dealer and alternative trading system; FINRA and SIPC member
- **INX Limited** — Gibraltar-incorporated technology provider to the affiliated entities

**Products (2026).** Crypto and stablecoin trading; tokenized real-world assets and securities; **tokenized shares (Animoca Brands is a named example)**; the **Republic Note**; self-custody wallet solutions; 24/7 markets.

**Relationship to Republic.** The Republic Note trades on the INX platform, and INX sits inside the Republic group. Details of the acquisition terms are `UNVERIFIED` from primary sources retrieved here.

**Compliance model.** Full US broker-dealer/ATS model — account-level KYC, accreditation checks where the offering requires it, and trading confined to the regulated venue. Securities are issued under standard US exemptions rather than a novel on-chain standard.

**Limitations.** Volume and AUM figures are not published on the site; `UNVERIFIED`. The INX token's historic SEC-registered offering has not been repeated at scale by others, which suggests the cost/benefit of full registration remains unattractive.

**Composability.** Walled garden — a regulated exchange, not a DeFi protocol.

### 3.5 Republic

**What it is.** Republic is a retail-facing private-markets investment platform that has extended into tokenization. Its distinctive product is the **Mirror Token** line (e.g. **rSpaceX**), which offers retail investors economic exposure to named private companies they could not otherwise access, and the **Republic Note**, a token providing broad exposure to Republic's own venture and crypto portfolio.

**Scale.** **Republic Note TVL $12.4M on Avalanche** as of 5 Aug 2026 ([api.llama.fi/protocols](https://api.llama.fi/protocols)); described by DefiLlama as *"One asset, broad exposure to venture & crypto"*, product page [republic.com/note](https://republic.com/note).

**Mechanics.** Republic operates broker-dealer and funding-portal entities and uses US retail exemptions — **Reg CF** and **Reg A+** — which is what permits non-accredited US investors to participate at low minimums, in contrast to every Reg D product in this document. Mirror Tokens are structured so the investor holds a claim whose value tracks the reference company rather than actual shares in it. Full structural detail (issuing entity per token, redemption mechanics, fee schedule) could not be retrieved: [republic.com](https://republic.com/) returned HTTP 403 to automated retrieval on 5 Aug 2026. **Marked `UNVERIFIED` pending manual review.**

**Why it matters structurally.** Republic is one of very few players in this landscape whose compliance model is built for **non-accredited retail**. Almost everything else in tokenized RWA is Reg D / Reg S / professional-investor-only. Whether the mirror-token structure survives regulatory scrutiny is the open question — the investor is exposed to Republic's counterparty risk, not to the underlying cap table.

**Composability.** Limited; Avalanche-deployed but gated.

### 3.6 Other issuance platforms with real assets

| Platform | What it is | TVL (5 Aug 2026) | Chains | Notes |
|---|---|---|---|---|
| **DigiFT** | Singapore MAS-licensed **Recognised Market Operator with a Capital Markets Services licence**; on-chain exchange with AMM-based continuous liquidity for security tokens | $160.7M | Ethereum, Plume, Arbitrum, BNB | One of the very few genuinely licensed on-chain *exchanges* rather than issuance platforms ([digift.io](https://www.digift.io/)) |
| **Brickken** | White-label token-issuance suite for businesses raising private/public capital against RWAs | $42.4M | BNB, Ethereum, Base, Avalanche, Polygon | [brickken.com](https://www.brickken.com) |
| **Stobox** | Turnkey regulated tokenization infrastructure with embedded compliance | $14.0M | Arbitrum, BNB, Polygon | [stobox.io](https://www.stobox.io) |
| **Sygnum** | Swiss bank; token issuer for **Fidelity International's Institutional Liquidity Fund (ILF) USD Class G** | $23.9M | ZKsync Era | The route by which a Fidelity fund reached chain ([sygnum.com](https://www.sygnum.com/)) |
| **Libeara** | Standard Chartered-incubated issuer; **ChinaAMC USD Digital Money Market Fund** | $551M | Ethereum | 10th-largest treasury product globally |
| **KAIO (formerly Libre Capital)** | Regulated RWA access layer across many chains | $42.6M | Sei, Immutable zkEVM, Aptos, Sui, Near, Avalanche, Solana, Polygon + | [kaio.xyz](https://www.kaio.xyz/) |
| **Asseto** | Tokens backed 1:1 by Class C shares of underlying funds | $23.8M | Avalanche, HashKey Chain | Asia/HashKey-aligned ([asseto.finance](https://asseto.finance/product)) |

---


## 4. RWA-specific chains and networks

A distinct strategy in this market: rather than issuing assets, build the chain the assets live on. Three approaches are represented — a public L2 with compliance in the sequencer (Plume), a privacy-preserving institutional L1 (Canton), and a Cosmos-based RWA L1 (MANTRA) — plus the incumbent public chains that host most of the actual value.

### 4.1 RWA value by chain (DefiLlama, RWA + RWA Lending categories, 5 Aug 2026)

| Chain | RWA TVL | Chain's total DeFi TVL |
|---|---|---|
| Ethereum | $14.12B | $41.01B |
| BNB Chain | $3.67B | — |
| Stellar | $1.94B | $217.6M |
| Solana | $1.79B | $4.79B |
| Avalanche | $1.27B | $441.4M |
| ZKsync Era | $983.9M | — |
| Aptos | $856.8M | $61.6M |
| Arbitrum | $758.9M | $1.19B |
| Sei | $288.2M | $38.0M |
| XRP Ledger | $262.4M | $31.9M |
| Polygon | $232.5M | — |
| Provenance | $175.3M | $1.572B |
| Monad | $161.8M | $854.6M |
| Gnosis Chain | $157.3M | $97.1M |
| **Plume** | **$149.7M** | **$6.66M** |
| Mantle | $147.4M | $68.2M |
| Base | $144.5M | $4.59B |
| Pharos | $135.2M | $10.8M |
| Algorand | $130.0M | $29.8M |
| Tron | $60.4M | — |
| **MANTRA** | — | **$559K** |
| **Canton** | — | **$197,956** |

Source: [api.llama.fi/protocols](https://api.llama.fi/protocols) and [api.llama.fi/v2/chains](https://api.llama.fi/v2/chains), 5 Aug 2026.

The striking pattern: **on Stellar, Aptos, Sei, XRPL and Avalanche the RWA value exceeds the chain's entire general DeFi TVL, often by several multiples.** These chains have won RWA issuance mandates without a DeFi ecosystem to use them in. Ethereum is the opposite — huge RWA value inside a far larger DeFi economy. This is the composability question expressed as a number.

### 4.2 Plume Network

**What it is.** Plume is a public, EVM-compatible **Arbitrum Nitro / Stylus-based L2** purpose-built for real-world assets ("RWAfi"). Its differentiator is that compliance runs at the infrastructure layer rather than being left to each token.

**Architecture** ([docs.plume.org](https://docs.plume.org/)):
- **Arc** — the tokenization engine: creation, onboarding and management of tokenized assets with automated compliance checks
- **Passport** — smart wallets with custody and compliance abstracted into the wallet, so RWA holdings can be staked, collateralised and used in DeFi
- **Nexus** — a data highway piping off-chain real-world data on-chain for pricing, lending and prediction markets
- Built on **Arbitrum Nitro and Arbitrum Stylus**, per the chain's own audit documentation

**Compliance model — the most technically distinctive in the landscape.** Plume states it is *"the only public and permissionless blockchain that runs AML at the sequencer level."* The exact flow, from its docs:
1. All transactions are submitted through the Plume RPC before reaching the sequencer.
2. The RPC forwards transaction details (to, from, value, inputs) to the **Forta Firewall** API.
3. Forta simulates the transaction and generates traces, "unpacking" internal transactions and event logs in milliseconds.
4. Wallet addresses are extracted from the unpacked data.
5. Addresses are screened against the **OFAC SDN list**.
6. If a sanctioned address is involved, the Firewall returns an error and **the transaction is dropped before execution**.

Screening happens *at the moment of transfer, right after the bridge* — so illicit USDC bridged from another chain never mints on Plume. Additional monitoring partners: **Predicate** (contract/frontend-level risk), **TRM** (enterprise wallet screening), **Chainalysis** and **Elliptic**. Contact for false positives is published as compliance@plume.org.

This is a genuinely different design point from every other chain here: not chain-level *permissioning* (you need approval to participate) but chain-level *screening* (anyone can participate unless sanctioned).

**Assets and ecosystem.** Plume appears as a deployment chain for **Superstate's Invesco USTB, Centrifuge, Midas, OpenTrade, DigiFT, MatrixDock XAUM, Nest Credit, Grove Finance, RealtyX, Kasu and HARVEST FLOW** in the DefiLlama dataset (5 Aug 2026). **Nest Credit** ($112.3M) is the flagship native product, providing "native yield from tokenized RWAs on Plume" ([nest.credit](https://nest.credit/)). Plume claims **200+ protocols onboarded** and testnet history of 18 million wallets / 280 million transactions ([docs.plume.org](https://docs.plume.org/)).

**Token.** PLUME — gas, governance, staking, ecosystem incentives. Total supply **10 billion**; TGE circulating **20%**. Allocation: Community/Ecosystem/Foundation **59%**, Early Backers **21%**, Core Contributors **20%**. Price **$0.01067**, market cap **$65.94M**, −1.70% /24h ([CoinGecko](https://api.coingecko.com/api/v3/simple/price), 5 Aug 2026). **pUSD** is the ecosystem stablecoin, mint/redeem live on Ethereum and Plume against native USDC.

**Limitations and criticisms.**
- **The gap between narrative and usage is large.** RWA value on Plume is $149.7M against a general DeFi TVL of $6.66M — and PLUME's $65.9M market cap is below the RWA value the chain hosts. For a chain positioning as the RWA settlement layer, these are small numbers.
- Sequencer-level screening is a centralisation vector: the sequencer plus a third-party API (Forta) can drop any transaction pre-execution. Plume argues the determination is binary against a published list, but the capability is unilateral.
- L2 with a centralised sequencer inherits the standard L2 liveness/censorship caveats.

**Composability.** Designed for it — this is the entire thesis (Passport wallets, Nest vaults, pUSD as collateral). Whether the assets on it are deeply composable in practice is not yet demonstrable at scale.

### 4.3 Canton Network

**What it is.** Canton is a privacy-enabled public blockchain built by **Digital Asset**, aimed squarely at regulated capital markets. Its pitch — "the only public chain with privacy" — addresses the reason banks will not use Ethereum: on a transparent ledger, your positions and counterparties are visible.

**Architecture and privacy model** ([docs.canton.network](https://docs.canton.network/), [canton.network](https://www.canton.network/)):
- Smart contracts are written in **Daml**, a functional language designed for multi-party workflows.
- The defining feature is **sub-transaction privacy**: a single atomic transaction executes while **each party sees only the parts relevant to them**. Parties see only contracts where they are a stakeholder (signatory or observer).
- **Each organisation runs its own validator and controls its own data. No single validator can see all transactions** — the synchronizer routes encrypted transaction views only to the validators that need them.
- The **Global Synchronizer** is the decentralised interoperability backbone, operated by a set of **Super Validators** running **CometBFT** Byzantine-fault-tolerant consensus. No single Super Validator can censor or reorder.
- Different workflows can use different synchronizers: a sensitive bilateral trade can settle on a private synchronizer run by the two counterparties, while payment against Canton Coin settles on the public Global Synchronizer.
- Governance sits with the **Canton Foundation** (renamed from the Global Synchronizer Foundation in September 2025).

**Network statistics** ([canton.foundation](https://canton.foundation/), data attributed to The Tie, accessed 5 Aug 2026):

| Metric | Value |
|---|---|
| Super Validator nodes | **59** |
| Total validators | **667** |
| Daily fees | **$1.5M** |
| Canton Coin supply | **39.3B** |

**Canton Coin (CC).** Native utility token implemented through **Splice**, the open-source infrastructure layer ([github.com/canton-network/splice](https://github.com/canton-network/splice)). Uses:
- **Buying traffic** — CC converts into non-transferable *traffic credits* held in a validator's traffic budget; each transaction deducts credits based on size and complexity. Validators can enable **auto-top-up**.
- **Validator rewards** — for operating infrastructure
- **Application rewards** — app providers earn CC based on usage of their application
- **Governance** — Super Validators stake CC to participate in synchronizer governance

Critically: **CC balances and transaction history are publicly visible via the scan service — CC does not have the privacy property that application contract data has.**

Market data: Canton Coin **$0.108898**, market cap **$4.275B**, −6.55% /24h ([CoinGecko](https://api.coingecko.com/api/v3/simple/price), 5 Aug 2026). Note this market cap exceeds every other RWA-sector token in this document by a wide margin.

**Access model.** MainNet requires **IP whitelist plus a formal onboarding process** and a **Super Validator sponsor**; DevNet requires VPN access and SV sponsorship with a stated 2–4 week approval. This is a permissioned-entry network in practice, regardless of the "public chain" branding.

**Institutional participants.** Premier Foundation members include **Broadridge, Digital Asset, Euroclear and Tradeweb**. Publicly announced activity: **DTCC and Digital Asset partnering to tokenize DTC-custodied US Treasury securities (targeted 2026); HSBC completing a tokenized deposit pilot; S&P tokenizing a Treasuries index** ([canton.network](https://www.canton.network/)). The Protocol Development Fund launched **19 February 2026**.

**Limitations and criticisms.**
- **DefiLlama measures $197,956 of TVL on Canton** (5 Aug 2026) — essentially nothing by DeFi standards, against a $4.275B token market cap. The value on Canton is almost entirely invisible to public analytics *by design*, which means no independent party can verify claims about assets on it. Every figure about what Canton holds comes from participants.
- Privacy cuts both ways: it is the reason institutions adopt it and the reason no outsider can audit it.
- Onboarding gated by IP whitelist and sponsor approval makes it a consortium network in substance.
- Canton Coin's public balances are an unusual asymmetry — the money is transparent while the contracts are private.

**Composability.** Atomic composability *within* Canton across permissioned apps is the core technical claim. Composability with public DeFi is essentially nil.

### 4.4 MANTRA Chain

**What it is.** MANTRA is an **EVM-compatible Cosmos-SDK Layer 1 for RWAs** with dual Cosmos-VM/EVM execution (tokens move between the two via move.mantrachain.io), positioned around regulatory compliance and a Middle East licensing strategy ([docs.mantrachain.io](https://docs.mantrachain.io/)).

**The April 2025 OM collapse — the most severe single incident in the RWA sector.**

The verifiable facts from market data ([coinmarketcap.com/currencies/mantra](https://coinmarketcap.com/currencies/mantra/), accessed 5 Aug 2026):
- **All-time high: $9.04 on 23 February 2025**
- **Current price: $0.057223 — down 99.37% from ATH**
- Market cap **$68.12M**, circulating supply **1.19B OM (self-reported)**
- The token has since **rebranded from OM to MANTRA and undergone a 1:4 swap**

A second source gives materially different figures on the same date: [CoinGecko](https://api.coingecko.com/api/v3/simple/price) reports the `mantra` asset at **$0.00545266** with a **$30.09M** market cap. **The two sources disagree by roughly 10x on price and 2.3x on market cap** — almost certainly an artefact of the 1:4 swap and the two trackers indexing different token contracts. **Both are reported here; neither is treated as authoritative. Flagged as an open discrepancy.**

What is not in dispute: the token lost essentially all of its value, and the collapse happened in a single session in April 2025 rather than as a gradual decline. The competing explanations at the time — forced liquidation of a large position by an exchange versus insider distribution by parties close to the project — were never conclusively resolved in public. **Detailed on-chain forensics of the April 2025 event, MANTRA's official response, and the subsequent status of the announced DAMAC agreement could not be retrieved from primary sources during this research pass and are marked `UNVERIFIED`.**

**Current state.** MANTRA chain TVL is **$559,117** ([api.llama.fi/v2/chains](https://api.llama.fi/v2/chains), 5 Aug 2026). MANTRA Swap holds $4,899; MANTRA DAO $2,366 ([api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026). The chain is operational and documented, but by on-chain measures it is not currently a material venue for RWA activity.

**Limitations.** Beyond the collapse: the token's value destruction has removed the security budget and incentive mechanism that a Cosmos L1 depends on, and reputational damage in a sector whose entire pitch is institutional trust is difficult to price.

### 4.5 Provenance Blockchain

**What it is.** Provenance is the public blockchain built by Figure Technologies, and — by loan volume — the most consequential RWA chain in existence. Native token **HASH**.

**Scale (5 Aug 2026).** The chain's own explorer reports **$26,892,099,658 of total assets on Provenance** ([service-explorer.provenance.io/api/v2/spotlight](https://service-explorer.provenance.io/api/v2/spotlight)) — larger than the entire rest of the tokenized-RWA market's distributed value combined. DefiLlama, which measures only DeFi-style TVL, reports **$1.572B**, essentially all of it **Figure Markets Exchange**, plus **$175.3M** in **Figure Markets Democratized Prime** ([api.llama.fi/v2/chains](https://api.llama.fi/v2/chains)). rwa.xyz records the **Figure HELOC Token at $20.8B of *represented* value** — the largest single RWA on any chain. The three figures are all correct and measure three different things; the gap between $26.89B and $1.57B is the represented-vs-distributed distinction in its purest form.

**Consensus and decentralisation.** Provenance runs **98 validators**, but **7 of them control more than 33.4% of stake** — above the Byzantine-fault threshold at which a coordinated subset can halt the chain — and **all validators charge an identical 60% commission**, which is not a competitive validator market. This is the strongest available evidence for the recurring criticism that Provenance is a private ledger with a token attached rather than a decentralised network.

Further detail on Figure/Provenance — the DART registry, Figure Connect, YLDS, the 2025 Nasdaq listing — is covered in the private-credit section below.

### 4.6 Other chains competing for RWA issuance

| Chain | RWA TVL (5 Aug 2026) | What it has actually won |
|---|---|---|
| **Ethereum** | $14.12B | The default. BUIDL, USYC, Ondo, Spiko, Centrifuge, PAXG, Securitize funds, Aave Horizon, Sky/Grove |
| **BNB Chain** | $3.67B | **97% of Circle's USYC** sits here; also iBENJI, bStocks, OpenEden. 309,680 RWA holders — the most of any chain |
| **Stellar** | $1.94B | Franklin Templeton BENJI, WisdomTree, Spiko, Ondo. RWA value is ~9x the chain's general DeFi TVL |
| **Solana** | $1.79B | xStocks, Ondo Global Markets, OnRe, Hastra, Securitize SECZ, USYC. 325,671 RWA holders |
| **Avalanche** | $1.27B distributed / $13.33B represented (rwa.xyz) | Evergreen-style institutional deployments; VBILL, Republic Note, Re. Only **14.4% distributed** |
| **ZKsync Era** | $983.9M | Blockchain Capital's BCAP ($960M) and Sygnum's Fidelity ILF fund. Only **30.4% distributed** |
| **Aptos** | $856.8M | BUIDL and ACRED deployments; RWA value ~14x its general DeFi TVL |
| **XRP Ledger** | $262.4M | Justoken's JMWH ($2.23B on rwa.xyz's commodities table) and Ctrl Alt's tokenized diamonds; OpenEden TBILL |
| **Monad** | $161.8M | New entrant; Tether Gold, Centrifuge, Midas, Valos ($109.9M) |
| **Pharos** | $135.2M | R25 ($130.8M) — a single protocol is essentially the whole chain |
| **Gnosis Chain** | $157.3M | RealT's entire property portfolio and the RealT RMM lending market |
| **Algorand** | $130.0M | Lofty ($100.1M), Vesta Equity, Exodus shares, Meld Gold |
| **Injective** | $9.47M (chain DeFi TVL) | iAssets / RWA module; small in practice |
| **Polymesh** | Not tracked by DefiLlama | Purpose-built permissioned security-token chain; POLYX $0.03212, market cap **$41.9M** ([CoinGecko](https://api.coingecko.com/api/v3/simple/price), 5 Aug 2026) |

**Note on Ondo Chain:** per research conducted for this document, **Ondo discontinued its planned L1 and replaced it with an off-chain TEE-based "Ondo Network" (announced 28 July 2026)**. Ondo Chain should not be counted as a live RWA chain. See §5.

---


## 5. Tokenized treasuries and money-market funds

The largest category in the market: **$16.17B distributed value across 85 products, 62,959 holders, aggregate 7-day APY 3.28%** ([rwa.xyz/treasuries](https://app.rwa.xyz/treasuries), 5 Aug 2026).

**Five structural changes reshaped this category in the six months to August 2026:**
1. **Securitize — BUIDL's transfer agent — listed on the NYSE as `SECZ` on 2 July 2026** ([CoinDesk, 3 Aug 2026](https://www.coindesk.com/business/2026/08/03/blackrock-expands-tokenized-cash-with-new-blockchain-based-money-market-offerings)).
2. **Ondo cancelled its planned L1 "Ondo Chain"** and shipped an off-chain TEE-based execution network, **"Ondo Network", on 28 July 2026** ([CoinDesk](https://www.coindesk.com/business/2026/07/28/ondo-drops-tokenized-asset-blockchain-plans-for-private-high-speed-trading-network)).
3. **Superstate handed asset management of both its funds to outside managers** — Invesco took USTB (24 Mar 2026), Bitwise took USCC (7 May 2026). Superstate is now transfer agent and infrastructure, not the money manager.
4. **BlackRock launched two further tokenized MMF vehicles on 3 Aug 2026** (BSTBL, BRSRV), explicitly aimed at GENIUS Act stablecoin-reserve eligibility.
5. **USYC is fully absorbed into Circle**; its original domain `usyc.io` is now a parked for-sale page.

### Ondo Finance

#### What it actually is

Ondo Finance is a US (Delaware) fintech that runs three distinct businesses under one brand: (1) **OUSG**, a Reg D / 3(c)(7) qualified-purchaser fund that holds *other issuers'* tokenized and traditional Treasury money-market funds and wraps them in a 24/7-mintable token; (2) **USDY**, a bearer-style yield-bearing *note* sold only to non-US persons under Reg S, backed by short-term Treasuries and bank deposits, which functions as a de facto yield-bearing dollar for offshore users; and (3) **Ondo Global Markets / "Ondo Stocks"**, a BVI SPV that issues structured notes tracking 100+ US-listed stocks and ETFs, again Reg S / non-US only. As of 2026 Ondo has abandoned its institutional L1 blockchain ambition in favour of an off-chain TEE execution network ("Ondo Network") whose first application is a perpetual-futures venue on tokenized equities and commodities.

#### Asset class(es) tokenized

- **OUSG** — *not* direct T-bills. OUSG is a fund-of-funds: it holds institutional money-market fund shares from BlackRock (BUIDL is the largest single holding), Franklin Templeton, WisdomTree, Fidelity, and Wellington/FundBridge, plus bank deposits and USDC for liquidity. Underlying exposure is short-term US Treasuries and government-sponsored-enterprise (GSE) securities. Sources: [rwa.xyz/assets/OUSG](https://app.rwa.xyz/assets/OUSG), [docs.ondo.finance OUSG overview](https://docs.ondo.finance/qualified-access-products/ousg/overview).
- **USDY** — short-term US Treasuries, shares of the iShares Short Treasury Bond ETF, and bank demand deposits (mix varies by issuance date). Source: [USDY basics](https://docs.ondo.finance/general-access-products/usdy/basics).
- **Ondo Stocks / Global Markets** — US equities (NYSE/NASDAQ only), equity ETFs (QQQ, SPY), and fixed-income ETFs (TLT, TIP, AGG); named examples include Tesla, Nvidia, Figma. 100+ assets. Also non-US ADRs. Source: [available-assets](https://docs.ondo.finance/ondo-stocks/available-assets).

#### Mechanics

**OUSG**
- **Legal issuer: `Ondo I LP`, a Delaware limited partnership, incorporated 2022.** Confirmed from SEC EDGAR: CIK 0001957431. Form D/A signed 2026-01-20. Classified in its own Form D as a **"Hedge Fund"** under industry group "Pooled Investment Fund." Source: [EDGAR CIK 0001957431](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001957431&type=D).
- **What the token legally represents:** a limited-partnership interest in Ondo I LP. The fund is **taxed as a partnership** and holders receive **K-1 forms**; profits/losses pass through to partners. Source: [OUSG fees & taxes](https://docs.ondo.finance/qualified-access-products/ousg/fees-and-taxes).
- **Cumulative amount sold per Form D/A (signed 2026-01-20): $1,857,726,909.** Date of first sale 2023-02-06. Minimum investment accepted per the filing: **$5,000**. Source: [Form D/A primary_doc.xml](https://www.sec.gov/Archives/edgar/data/1957431/000195743126000001/primary_doc.xml).
- **Minimums (product-level):** instant mint/redeem **$5,000**; non-instant subscription **$100,000**, non-instant redemption **$50,000**. rwa.xyz lists the headline minimum as $100,000. Sources: [OUSG overview](https://docs.ondo.finance/qualified-access-products/ousg/overview), [OUSG redeeming](https://docs.ondo.finance/qualified-access-products/ousg/redeeming), [rwa.xyz/assets/OUSG](https://app.rwa.xyz/assets/OUSG).
- **Issuance/settlement:** instant mint and redeem 24/7/365 via **USDC or PYUSD**, atomic in a single transaction, subject to published daily instant limits. Instant mint/redeem is **Ethereum mainnet only**. Standard (non-instant) redemption settles **next business day if requested before 4pm ET, otherwise two business days**. NAV updates daily at end of business day; whoever holds the token at the price-update moment receives that day's yield. Weekend yield accrues into Monday's price update. Sources: [OUSG redeeming](https://docs.ondo.finance/qualified-access-products/ousg/redeeming), [OUSG technical](https://docs.ondo.finance/qualified-access-products/ousg/technical).
- **Custody / service providers:** **NAV Consulting** is fund administrator, with direct read-only access to all fund accounts daily, and independently calculates NAV. Full daily financials are published (may lag up to 3 days behind the on-chain price update). Annual audit is performed and shared with investors. Source: [OUSG trust & transparency](https://docs.ondo.finance/qualified-access-products/ousg/trust-and-transparency). **The identity of the OUSG bank custodian and audit firm is UNVERIFIED** — Ondo's public docs name only NAV Consulting.

**USDY**
- **Legal issuer: `Ondo Global Markets (BVI) Limited`, a British Virgin Islands business company.** This is a change: USDY was **formerly issued by `Ondo USDY LLC`**, and issuance was **folded into the Ondo Stocks/Global Markets structure on 2025-12-15**. Sources: [USDY basics](https://docs.ondo.finance/general-access-products/usdy/basics), [USDY important notes](https://docs.ondo.finance/general-access-products/usdy/important-notes).
  - **Discrepancy flagged:** rwa.xyz still lists the USDY issuer as "Ondo USDY" (CIK 0001949480) with jurisdiction "United States of America" as of 2026-08-05 — this appears **stale** relative to Ondo's own documentation. Source: [rwa.xyz/assets/USDY](https://app.rwa.xyz/assets/USDY).
- **What the token legally represents:** a **tokenized note** — a debt claim, *not* fund shares and *not* Treasuries. Ondo's docs are explicit: USDY holders "provide their holders with economic exposure to short-term US treasuries, but USDY tokens are not themselves US treasuries and do not provide their holders with rights to hold or receive any US treasuries." Source: [USDY important notes](https://docs.ondo.finance/general-access-products/usdy/important-notes).
- **Minimums:** bank-wire deposits **$100,000**; on Sui, Aptos, Stellar, XRP, Noble the minimum is **$5,000**. rwa.xyz lists $100,000. Source: [USDY basics](https://docs.ondo.finance/general-access-products/usdy/basics).
- **Issuance/redemption:** mint with USDC or USD bank wire; interest accrues as soon as the transaction is processed. Redemption in USD by bank wire **to non-US bank accounts only**, or in USDC via Ondo Global Markets (BVI) Limited. **Exact USDY redemption settlement time (T+0/T+1/T+2) is UNVERIFIED from the docs pages retrieved.**
- **Custodian:** rwa.xyz names **Morgan Stanley Smith Barney LLC** (SEC ID 0001092203) as USDY custodian, as of 2026-08-05. Source: [rwa.xyz/assets/USDY](https://app.rwa.xyz/assets/USDY).
- **Yield mechanism:** USDY is **non-rebasing** — yield shows up as a rising token price, updated daily. **rUSDY** is the rebasing variant (share-based accounting, supply expands daily at the same moment the USDY price updates, in the same block). Users convert between the two via the Ondo Converter. Source: [USDY rebasing](https://docs.ondo.finance/general-access-products/usdy/rebasing).

**Ondo Stocks / Global Markets**
- **Legal issuer: `Ondo Global Markets (BVI) Limited`, a bankruptcy-remote special purpose vehicle in the British Virgin Islands.** Ownership: **90.01% owned by Flux Finance Inc.** (an Ondo Foundation subsidiary) and **9.99% owned by Ondo Finance Inc.** Source: [Ondo Stocks legal & regulatory](https://docs.ondo.finance/ondo-stocks/legal-and-regulatory).
- **What the token legally represents:** a **structured note — a debt instrument.** Tokenholders do **not** own the underlying shares, have **no shareholder voting rights and no information rights**. They hold a claim backed by the securities, with a **first-priority perfected security interest** held via a Security Agent, plus redemption rights. Source: [Ondo Stocks legal & regulatory](https://docs.ondo.finance/ondo-stocks/legal-and-regulatory).
- **Not 1:1 with shares:** "one token does not necessarily represent the value of one share" — the tokens are **total-return trackers** where dividends are reinvested after withholding tax, so token price diverges from the underlying share price over time. Source: [Ondo Stocks overview](https://docs.ondo.finance/ondo-stocks/overview).
- **Backing:** fully backed by underlying securities plus cash in transit, with over-collateralization, a third-party security interest, and daily asset attestations. Assets held via a **regulated custodial broker-dealer** — **the specific broker-dealer is not named in the public docs (UNVERIFIED).**
- **Mint/redeem:** purchased with **USDon**, Ondo's own intermediary stablecoin, with atomic 1:1 USDC↔USDon conversion so a user can buy directly with USDC in one transaction. Minting instant; redemption to USDon always instant; redemption to USDC instant **if** the stablecoin swapper has liquidity, otherwise redeem to USDon and swap later. **Minimum $1.00**, fractional supported. Bank wire funding of USDon only for **$500,000+**. No bank-wire redemption. Market hours 24/5, with pauses during corporate actions. Sources: [investing & redeeming](https://docs.ondo.finance/ondo-stocks/investing-and-redeeming), [Ondo Stocks overview](https://docs.ondo.finance/ondo-stocks/overview).

#### Compliance / identity model

- **OUSG:** Reg D **Rule 506(c)** offering; Investment Company Act exemption **Section 3(c)(7)**; sales limited to **qualified purchasers**. Confirmed both in Ondo's docs and in the Form D/A machine-readable exemption codes (`06c`, `3C`, `3C.7`). Sources: [OUSG regulatory compliance](https://docs.ondo.finance/qualified-access-products/ousg/regulatory-compliance), [Form D/A](https://www.sec.gov/Archives/edgar/data/1957431/000195743126000001/primary_doc.xml). rwa.xyz lists eligibility as "U.S. Qualified Purchasers."
- **USDY:** **Reg S, non-US persons only.** Fully prohibited jurisdictions: Afghanistan, Belarus, **Canada**, Crimea/Donetsk/Luhansk, Cuba, North Korea, Iran, Libya, Myanmar, Russia, Somalia, South Sudan, Sudan, Syria, and **the United States** (including anyone placing buy orders from within the US and anyone meeting the Reg S "US person" definition). **Restricted** jurisdictions requiring elevated investor status: Brazil (Qualified/Professional per CVM Res. 30), EU/EEA (MiFID II Professional Client or Qualified Investor), Hong Kong (Professional Investor), Malaysia (Sophisticated/Accredited), Singapore (Accredited or Institutional), Switzerland (FinSA Professional/Institutional), UK (Professional Client or Qualified Investor). KYC and certification of eligible status required at onboarding. Source: [USDY eligibility](https://docs.ondo.finance/general-access-products/usdy/eligibility).
- **Ondo Stocks:** **Regulation S**, non-US persons outside the United States only, plus jurisdictional/sanctions/AML-CFT screening. Direct platform access requires KYC and is **currently limited to institutional participants**. Sources: [Ondo Stocks legal & regulatory](https://docs.ondo.finance/ondo-stocks/legal-and-regulatory), [Ondo Stocks overview](https://docs.ondo.finance/ondo-stocks/overview).
- **Token standard:** Ondo Stocks tokens are described as **"ERC20 compliant and transferable"** and work with standard wallets (MetaMask, Trust Wallet) and custodians (BitGo, Fireblocks, Ledger); most CEX accounts (Binance, Coinbase) do **not** support them. Ondo Stocks are **transferable outside the US** subject to jurisdictional restrictions. Source: [transferability](https://docs.ondo.finance/ondo-stocks/transferability), [investing & redeeming](https://docs.ondo.finance/ondo-stocks/investing-and-redeeming). **Whether OUSG/USDY use a formal permissioned standard (ERC-1400/ERC-3643) versus plain ERC-20 + off-chain allowlist is UNVERIFIED** — Ondo's technical docs page does not state a standard, and the OUSG token architecture is described only generically.

#### Chains deployed

Per [docs.ondo.finance/addresses](https://docs.ondo.finance/addresses):
- **OUSG (4):** Ethereum, Polygon, Solana, XRP Ledger. *(Instant mint/redeem: Ethereum only.)*
- **USDY (11):** Ethereum, BNB Chain, Mantle, Solana, Sui, Aptos, Noble, Arbitrum, Stellar, Plume, Sei. (rwa.xyz additionally shows XRP Ledger supply for the Ondo yield complex.)
- **rUSDY (1):** Ethereum only.
- **Ondo Stocks (4):** Ethereum, BNB Chain, Solana, HyperEVM (via bridge).

#### Current TVL / AUM

| Metric | Value | As of | Source |
|---|---|---|---|
| USDY AUM | **$2,151,363,455** | 2026-08-05 | [rwa.xyz/assets/USDY](https://app.rwa.xyz/assets/USDY) |
| USDY holders | 15,559 | 2026-08-05 | rwa.xyz |
| USDY 7-day APY | 3.49% | 2026-08-05 | rwa.xyz |
| OUSG AUM | **$451,029,648** (−6.54% over 30 days) | 2026-08-05 | [rwa.xyz/assets/OUSG](https://app.rwa.xyz/assets/OUSG) |
| OUSG holders | **60** | 2026-08-05 | rwa.xyz |
| OUSG NAV / 7d APY / 30d APY | $116.00 / 3.42% / 3.60% | 2026-08-05 | rwa.xyz |
| "Ondo Yield Assets" (USDY+OUSG) TVL | **$2,528,148,439** | 2026-08-05 | [DefiLlama API](https://api.llama.fi/protocol/ondo-yield-assets) |
| Ondo Yield Assets ATH | $3,311,986,008 | **2026-05-12** | DefiLlama API |
| "Ondo Global Markets" (stocks) TVL | **$943,168,824** | 2026-08-05 | [DefiLlama API](https://api.llama.fi/protocol/ondo-global-markets) |
| Ondo Global Markets ATH | $1,203,088,610 | **2026-06-01** | DefiLlama API |

**Cross-check:** rwa.xyz USDY + OUSG = $2.602B vs DefiLlama "Ondo Yield Assets" $2.528B — a ~2.9% gap, within normal methodology variance (DefiLlama measures on-chain circulating supply; rwa.xyz may include book-entry/off-chain shares).

**Trend note (important):** both Ondo product lines are **down materially from recent peaks** — the yield complex is **−23.7% from its 2026-05-12 ATH**, and tokenized stocks are **−21.6% from their 2026-06-01 ATH**, both measured to 2026-08-05 (DefiLlama).

Chain-level split of the Ondo yield complex, 2026-08-05 (DefiLlama): Ethereum $1,275.4M; Stellar $532.2M; Sei $257.9M; XRP Ledger $212.6M; Solana $179.0M; Mantle $28.8M; Noble $14.4M; Sui $14.3M; Aptos $7.8M; Arbitrum $5.6M; Polygon ~$0; Plume ~$0.

Ondo Global Markets chain split, 2026-08-05 (DefiLlama): Ethereum $604.5M; BNB Chain $312.1M; Solana $26.5M.

#### Feature list — what a user can actually do

- **Web app at app.ondo.finance**: mint/redeem OUSG (instant, USDC or PYUSD), mint/redeem USDY, buy/sell 100+ tokenized stocks and ETFs with USDC/USDon, fractional orders from $1.
- **Ondo Converter tool** — convert USDY ↔ rUSDY, and USDY ↔ mUSD (Mantle). Source: [tools/converter](https://docs.ondo.finance/tools/converter/usdy-musd-conversion).
- **Ondo Token Bridge** — move tokens across supported chains. Source: [tools/ondo-bridge](https://docs.ondo.finance/tools/ondo-bridge).
- **A substantial public REST + WebSocket API** — this is one of Ondo's genuinely differentiated surfaces. Endpoints include: contract addresses per asset/network, current price for an asset, prices for all assets, dividend information, enhanced prices, market data, metadata, **OHLC candles**, shares-multiplier history, **mint/redeem attestation requests**, **soft attestation quotes**, token balances per user/token, session limits, trading limits, asset statuses, current market status, and price/volume by ticker. Streaming surfaces: **price streaming, OHLC streaming, and soft-quote depth streaming**, with a **protobuf schema** and code generation. OpenAPI spec published at `docs.ondo.finance/openapi.json`. Source: [Ondo API reference index](https://docs.ondo.finance/llms.txt).
- **Ondo Perps** — perpetual futures on tokenized equities and commodities; first application on Ondo Network. Listed on DefiLlama as protocol `ondo-perps` (TVL not reported as of 2026-08-05).

#### Fee model

- **OUSG:** management fee **0.15%**, explicitly **waived until 2027-01-01**. Fund expenses capped at 0.15%/yr. Instant mint/redeem "may incur extra fees" (rate published on the product page, not in docs). rwa.xyz reports 0% subscription/redemption fee and 0% performance fee. Sources: [OUSG fees & taxes](https://docs.ondo.finance/qualified-access-products/ousg/fees-and-taxes), [rwa.xyz/assets/OUSG](https://app.rwa.xyz/assets/OUSG).
- **USDY:** rwa.xyz reports **0% management, 0% performance, 0% subscription/redemption** as of 2026-08-05. Ondo earns the **spread between the underlying Treasury/deposit yield and the rate passed through to USDY holders** — i.e., net interest margin, not an explicit fee. Source: [rwa.xyz/assets/USDY](https://app.rwa.xyz/assets/USDY).
- **Ondo Stocks:** **no explicit mint/burn fee.** Ondo monetizes via **pricing spread**: "the price may be slightly more (or less) than the price at which Ondo Stocks buys (or sells) the underlying stock, with any difference and any fees being retained by Ondo Stocks." Users pay their own gas. Additionally, **30% US withholding tax is applied to dividends** paid to the BVI entity (so a $1 AAPL dividend reinvests as $0.70); non-US ADRs suffer home-country withholding (e.g. Luxembourg 15%). Source: [Ondo Stocks fees & taxes](https://docs.ondo.finance/ondo-stocks/fees-and-taxes).

**How the company makes money, summarised:** net interest margin on USDY (the largest product, and the one with no stated fee — this is the profit engine), a 0.15% management fee on OUSG (currently waived), and bid/ask spread capture plus retained dividend float on tokenized stocks.

#### Customer type & known users/integrations

- **OUSG:** US **qualified purchasers** only; just **60 holders** as of 2026-08-05 — a genuinely institutional, highly concentrated book.
- **USDY:** non-US retail *and* institutions — **15,559 holders**, by far the widest distribution in this batch. This is the only product in Batch 1 with meaningful retail-scale holder counts other than Franklin's BENJI.
- **Ondo Stocks:** non-US; direct platform access currently **institutional only**.
- **Named integrations:** **Flux Finance** (Compound v2 fork, an on-chain Treasury repo marketplace built by Ondo and since **sold to the Ondo Foundation**) accepts **OUSG** as collateral — [docs.ondo.finance/protocols/flux](https://docs.ondo.finance/protocols/flux). **Mantle** — USDY↔mUSD conversion is a first-class documented integration, and Ondo publishes dedicated [Mantle integration guidelines](https://docs.ondo.finance/developer-guides/mantle-integration-guidelines). Ondo also publishes a [USDY_InstantManager integration guide](https://docs.ondo.finance/developer-guides/usdy-instant-manager-integration) for third parties.

#### Known limitations, criticisms, incidents

- **The Ondo Chain L1 was cancelled.** After marketing an institutional, permissioned-validator L1 for over a year, Ondo shipped **Ondo Network** instead on **2026-07-28** — an *off-chain* execution network running trading software inside **Trusted Execution Environments (enclaves)**, keeping order flow and positions private and settling transfers on public blockchains. CEO Ian De Bode framed it as "the evolution of Ondo Chain rather than a fresh product" and confirmed the company **will not run the two systems side by side**. Source: [CoinDesk, 2026-07-28](https://www.coindesk.com/business/2026/07/28/ondo-drops-tokenized-asset-blockchain-plans-for-private-high-speed-trading-network), [Blockhead, 2026-07-29](https://www.blockhead.co/2026/07/29/ondo-abandons-l1-blockchain-plan-launches-execution-layer-instead/). This is a material roadmap reversal for anyone who underwrote Ondo on the L1 thesis.
- **Structural criticism of Ondo Stocks:** tokens are **unsecured-style structured notes**, not shares. No voting rights, no information rights, and **dividends are reinvested only after a 30% US withholding haircut**. Token price intentionally **does not track the share price 1:1**. Counterparty risk sits with a BVI SPV.
- **OUSG is a fund-of-funds**, so holders pay Ondo's fee layer *on top of* the underlying funds' expenses (Ondo discloses that underlying fund fees reduce returns but are not charged directly to shareholders). Its largest holding is BUIDL — so OUSG carries stacked exposure to BlackRock/Securitize as well as Ondo.
- **Concentration/liquidity:** OUSG has 60 holders; instant mint/redeem works only on **Ethereum mainnet** despite the token being live on 4 chains.
- **Flux Finance, Ondo's own DeFi venue for OUSG, is small**: **$44.5M TVL as of 2026-08-05**, against an all-time high of **$47.0M on 2024-09-27** — i.e., it has been essentially flat-to-down for ~2 years. Source: [DefiLlama API, flux-finance](https://api.llama.fi/protocol/flux-finance).
- **AUM is contracting from 2026 peaks** — see the trend note above (yield complex −23.7% from May, stocks −21.6% from June).
- **Issuer migration risk / disclosure lag:** USDY's issuer moved from Ondo USDY LLC to a **BVI** entity on 2025-12-15, changing the creditor's counterparty and jurisdiction. Third-party data (rwa.xyz) has **not** caught up and still shows a US issuer — an example of aggregator data being unreliable on legal structure.
- **UNVERIFIED:** I found **no evidence of a depeg, exploit, redemption gate, or regulatory enforcement action against Ondo** in the sources reviewed.

#### Composability

**Mixed — genuinely permissionless at the token layer for the offshore products, walled at the qualified-access layer.**
- **USDY / rUSDY:** the most composable asset in this batch. Deployed on 11 chains, freely transferable to standard wallets, with a documented instant-manager integration path and a first-class Mantle/mUSD conversion route.
- **Ondo Stocks:** ERC-20 compliant and transferable, works with MetaMask/Trust Wallet/BitGo/Fireblocks/Ledger — but **most centralized exchanges do not support them**, and transfers are subject to jurisdictional restrictions.
- **OUSG:** effectively a walled garden — qualified purchasers only, and its main DeFi outlet (Flux) is a $44.5M protocol.

---

### BlackRock BUIDL (BlackRock USD Institutional Digital Liquidity Fund)

#### What it actually is

BUIDL is a **British Virgin Islands** private fund sponsored and managed by BlackRock and tokenized/administered by **Securitize**, sold in the US under Reg D 506(c) to **qualified purchasers** under the Investment Company Act's 3(c)(7) exclusion. It holds cash, US Treasury bills and repurchase agreements, targets a stable **$1.00 NAV**, and pays yield as **daily-accrued dividends distributed monthly as newly minted tokens** directly to holders' whitelisted wallets. It is the flagship institutional tokenized-MMF product — the one most often used as *reserve backing for other people's products* (synthetic dollars, other tokenized funds, exchange collateral) rather than as an end-user savings instrument. It now sits inside a publicly traded tokenization platform: **Securitize listed on the NYSE as `SECZ` on 2026-07-02**.

#### Asset class tokenized

Cash, **US Treasury bills**, and **repurchase agreements** — i.e., a government money-market-fund-equivalent portfolio, held in a private (non-'40 Act) offshore wrapper. Note BUIDL is **not** a registered '40 Act money market fund (its Form D states `is40Act = false`); it is a private fund that behaves like one.

#### Mechanics

- **Legal issuer: `BlackRock USD Institutional Digital Liquidity Fund Ltd.` — incorporated in the British Virgin Islands in 2023.** Confirmed directly from SEC EDGAR, CIK **0002013810**, business address 50 Hudson Yards, New York NY 10001. Source: [EDGAR submissions CIK 0002013810](https://data.sec.gov/submissions/CIK0002013810.json).
- **Directors of record (Form D/A, signed 2026-07-23):** Ian Pilgrim, W. Woods, Noelle L'Heureux, Jennifer Collins. Source: [Form D/A primary_doc.xml, filed 2026-07-27](https://www.sec.gov/Archives/edgar/data/2013810/000201381026000002/primary_doc.xml).
- **What the token legally represents:** a **share (equity interest) in the BVI fund company**. Not a note, not a direct claim on Treasuries.
- **Exemptions claimed (machine-readable from Form D/A):** `06c` (**Rule 506(c)**, general solicitation permitted, all purchasers verified accredited), `3C` and `3C.7` (**Investment Company Act §3(c)(7) — qualified purchasers**). `is40Act = false`. Industry group: **Pooled Investment Fund**, type "Other Investment Fund."
- **Cumulative amount sold, per Form D/A signed 2026-07-23: $5,135,523,412.** Date of first sale **2024-03-04**. Aggregate NAV range: "Decline to Disclose."
- **Minimum investment accepted per the SEC filing: $100,000.** However the **marketed/practical minimum subscription is $5,000,000**, with a **$250,000 redemption minimum**, as widely reported. Both figures are real and refer to different things (the Form D discloses the lowest amount the issuer will accept; $5M is the standard offering minimum). Sources: [Form D/A](https://www.sec.gov/Archives/edgar/data/2013810/000201381026000002/primary_doc.xml), [CCN explainer](https://www.ccn.com/education/crypto/blackrock-buidl-fund-tokenized-money-markets-explained/), [Cointelegraph launch coverage](https://cointelegraph.com/news/blackrock-begins-asset-tokenization-launch-digital-liquidity-fund).
- **Subscription:** via **Securitize Markets** (SEC-registered broker-dealer / transfer agent). Investors onboard, are whitelisted, and subscribe in USD or USDC.
- **Redemption — two paths:**
  1. **Standard redemption** through Securitize back to USD.
  2. **Instant/24-7 redemption via Circle's dedicated smart contract**: whitelisted BUIDL holders send BUIDL to a Circle contract and **atomically receive USDC in the same transaction**. Announced 2024-04-11. This is the single most important liquidity feature of the product. Sources: [Circle press release](https://www.circle.com/pressroom/circle-announces-usdc-smart-contract-for-transfers-by-blackrocks-buidl-fund-investors), [Businesswire, 2024-04-11](https://www.businesswire.com/news/home/20240411966052/en/Circle-Announces-USDC-Smart-Contract-for-Transfers-by-BlackRocks-BUIDL-Fund-Investors).
- **Custodian: The Bank of New York Mellon Corporation** (holds the fund's cash/securities). **Transfer agent and tokenization platform: Securitize.** Source: [rwa.xyz/assets/BUIDL](https://app.rwa.xyz/assets/BUIDL). BlackRock Financial Management, Inc. acts as manager/sponsor.
- **NAV:** targets **$1.00** per token; yield paid as new tokens.

#### Compliance / identity model

- **KYC gate + whitelist.** Transfers are restricted to wallets that pass KYC and appear on an approved allowlist — BUIDL tokens can only move between pre-approved addresses. Confirmed in the Circle/BUIDL redemption reporting: "Transfers are limited to wallets that pass know-your-customer (KYC) checks and appear on an approved whitelist."
- **US investors: Reg D 506(c) + §3(c)(7) — qualified purchasers only.** (A QP threshold is materially higher than accredited investor: generally $5M in investments for individuals.)
- **Token standard:** **not a formal permissioned standard** — it is plain **ERC-20 on EVM chains with an off-chain-governed allowlist**, **BEP-20** on BNB Chain, **SPL Token-2022** on Solana, and **Aptos Fungible Asset (Aptos-FA)** on Aptos. Source: [rwa.xyz/assets/BUIDL](https://app.rwa.xyz/assets/BUIDL). **No evidence BUIDL uses ERC-1400 or ERC-3643.**

#### Chains deployed

Per rwa.xyz and DefiLlama on 2026-08-05, BUIDL is live on **10 networks**: **Ethereum** (two share classes/entries), **Solana**, **Avalanche C-Chain**, **Aptos**, **BNB Chain**, **Optimism**, **Arbitrum**, **Polygon**, and **Tempo**. (Tempo appearing in the rwa.xyz breakdown at ~$17.0M is notable as a newer network.)

#### Current TVL / AUM — with a significant cross-source discrepancy

| Source | AUM | As of |
|---|---|---|
| [rwa.xyz/assets/BUIDL](https://app.rwa.xyz/assets/BUIDL) | **$2,674,737,384** | 2026-08-05 |
| [DefiLlama API, blackrock-buidl](https://api.llama.fi/protocol/blackrock-buidl) | **$3,493,655,782** | 2026-08-05 |
| [CoinDesk](https://www.coindesk.com/business/2026/08/03/blackrock-expands-tokenized-cash-with-new-blockchain-based-money-market-offerings) | "approximately $2.5 billion" | 2026-08-03 |
| SEC Form D/A — *cumulative sold, not AUM* | $5,135,523,412 | signed 2026-07-23 |

**⚠️ DISCREPANCY — $819M gap between rwa.xyz and DefiLlama.** I traced it: the gap is **almost entirely the Aptos line**. DefiLlama reports **Aptos = $821,900,663**; rwa.xyz reports **Aptos = $16,152,251**. Difference = $805.7M, against a total gap of $818.9M. Every other chain agrees closely (e.g. Avalanche: DefiLlama $631,149,279 vs rwa.xyz $631,089,019; BNB: $110,808,044 vs $110,797,404). **One of the two is mis-measuring the Aptos deployment. This is UNRESOLVED — do not rely on either total without re-verifying the Aptos figure.** CoinDesk's independent "~$2.5B" on 2026-08-03 leans toward rwa.xyz being closer to correct.

Other confirmed figures (2026-08-05):
- **Holders: 114** — [rwa.xyz](https://app.rwa.xyz/assets/BUIDL). Extremely concentrated.
- **7-day APY: 3.38%** — rwa.xyz.
- **Management fee: 0.20%–0.50% depending on share class; 0% performance fee** — rwa.xyz.
- **All-time-high TVL: $3,689,881,474 on 2026-07-15** — [DefiLlama API](https://api.llama.fi/protocol/blackrock-buidl). On DefiLlama's own basis, BUIDL is **−5.6% from its ATH 3 weeks ago**.

DefiLlama chain split, 2026-08-05: Ethereum $1,188.97M; Aptos $821.90M *(disputed)*; Solana $676.49M; Avalanche $631.15M; BNB Chain $110.81M; Optimism $26.34M; Arbitrum $24.53M; Polygon $13.46M.

#### Feature list — what a user can actually do

- Onboard and pass KYC/AML with **Securitize Markets**; verify QP status.
- Subscribe in USD or USDC; hold BUIDL in a whitelisted wallet.
- Receive **daily-accrued dividends paid monthly as newly minted BUIDL tokens** airdropped to the wallet.
- **Transfer BUIDL peer-to-peer between whitelisted wallets** (24/7).
- **Redeem to USDC atomically, 24/7, via Circle's smart contract**, or redeem to USD via Securitize.
- **Bridge/hold across 10 networks.**
- Use BUIDL as **posted collateral at supported trading venues** (see composability).

#### Fee model

- **Management fee 0.20%–0.50%** depending on share class; **0% performance fee** ([rwa.xyz](https://app.rwa.xyz/assets/BUIDL)).
- BlackRock earns the management fee; **Securitize earns tokenization, transfer-agent, broker-dealer and fund-administration fees** — and Securitize is now a public company (`SECZ`, NYSE, listed 2026-07-02), so this revenue line is becoming publicly disclosed.

#### Customer type & known users/integrations

**Institutions and, most distinctively, other crypto protocols using BUIDL as reserve backing.**
- **Ethena — USDtb** is the most significant known integration: a BUIDL-backed synthetic dollar. USDtb TVL **$353.0M as of 2026-08-05**, down from an **ATH of $1,842.8M on 2025-11-06** (**−80.8%**). Source: [DefiLlama API, ethena-usdtb](https://api.llama.fi/protocol/ethena-usdtb).
- **Ondo OUSG** holds BUIDL as its **largest single underlying position** — [rwa.xyz/assets/OUSG](https://app.rwa.xyz/assets/OUSG).
- **Circle** — the USDC atomic-redemption contract.
- **Frax** (frxUSD / Frax USD, $109.7M TVL on 2026-08-05 per DefiLlama) has publicly used BUIDL-class collateral. **The current, live status of the Frax–BUIDL backing relationship is UNVERIFIED.**
- Widely reported as accepted **off-exchange/derivatives collateral** at venues including Deribit, Crypto.com, FalconX and Komainu. **I could not re-verify these individually within this session — treat the specific venue list as UNVERIFIED.**
- Securitize also tokenizes adjacent institutional funds on the same rails: **Apollo Diversified Credit Securitize Fund ($115.3M)**, **Securitize Tokenized AAA CLO Fund ($102.9M)**, **Hamilton Lane Senior Credit Opportunities Securitize Fund ($4.3M)** — all 2026-08-05, DefiLlama.

#### Known limitations, criticisms, incidents

- **114 holders.** For a ~$2.7–3.5B fund, this is extreme concentration — a handful of redemptions can move the entire product's AUM. It is an institutional plumbing asset, not a distributed one.
- **$5M practical subscription minimum + qualified-purchaser gate** puts it out of reach of essentially all retail and most funds.
- **Fully permissioned/whitelisted transfers** mean BUIDL cannot circulate in open DeFi; every integration must be individually whitelisted. This is *by design*, but it caps composability hard.
- **Second-order fragility demonstrated by USDtb:** the largest BUIDL-backed downstream product fell **−80.8% from its Nov-2025 ATH** to $353M. BUIDL's AUM is partly a function of other protocols' health.
- **Data quality problem:** the unresolved ~$819M Aptos discrepancy between the two leading RWA data sources (above) means even BUIDL's headline AUM is not cleanly knowable from public aggregators.
- **BUIDL is not a '40 Act fund** — no SEC-registered mutual fund investor protections, no daily N-MFP portfolio disclosure, and the issuer **declined to disclose** its aggregate NAV range on the Form D.
- **Competition from its own sponsor:** on **2026-08-03** BlackRock launched **BSTBL** (a tokenized share class of an existing BlackRock Treasury liquidity fund, on Ethereum) and **BRSRV** (BlackRock Daily Reinvestment Stablecoin Reserve Vehicle, multi-chain), both explicitly designed to be **eligible reserve assets for permitted US payment stablecoin issuers under the GENIUS Act**, with Securitize again as transfer agent. Jon Steel, BlackRock Global Head of Product and Platform, framed it as giving clients "additional choice." Source: [CoinDesk, 2026-08-03](https://www.coindesk.com/business/2026/08/03/blackrock-expands-tokenized-cash-with-new-blockchain-based-money-market-offerings). These products may cannibalise BUIDL's stablecoin-reserve use case.
- **UNVERIFIED:** no depeg, gate, or enforcement action against BUIDL found in sources reviewed.

#### Composability

**Walled garden at the token layer, but the single most-integrated *reserve asset* in the category.** BUIDL itself can only move between whitelisted addresses — it cannot be dropped into a permissionless AMM or lending market. Its composability is achieved indirectly: institutions wrap it (Ethena USDtb), stack it (Ondo OUSG), or off-ramp it atomically (Circle's USDC contract). That is a fundamentally different composability model from a freely transferable token.

---

### Franklin Templeton BENJI (FOBXX / Franklin OnChain U.S. Government Money Fund)

#### What it actually is

BENJI is the on-chain share-class token of the **Franklin OnChain U.S. Government Money Fund (FOBXX)** — the **first US-registered mutual fund to use a public blockchain as its official share-ownership record**, launched April 2021 (registration statement first filed September 2019). Unlike every other product in this batch, FOBXX is a **fully SEC-registered '40 Act government money market fund available to US retail investors with a $20 minimum**. Franklin has since built the "Benji" brand into a **platform** spanning multiple funds and wrappers — the US-registered FOBXX (`BENJI`), a BVI institutional fund (`iBENJI`), and an HSBC-tokenized-deposit-linked variant (`gBENJI`) — which is why press AUM figures for "BENJI" vary wildly depending on whether they mean the fund or the platform.

#### Asset class tokenized

- **BENJI / FOBXX:** shares of a **US-registered government money market fund** — portfolio is US government securities, cash and repo. SEC money-market category: **"Government."** Source: [FOBXX Form N-MFP3, report date 2026-06-30](https://www.sec.gov/Archives/edgar/data/1786958/000207169126015662/primary_doc.xml).
- **iBENJI:** shares of the **Franklin OnChain Institutional Liquidity Fund, Ltd.**, a **BVI-domiciled money fund** backed by government securities, cash and **repurchase agreements**. Source: [rwa.xyz/assets/iBENJI](https://app.rwa.xyz/assets/iBENJI).
- **gBENJI:** a fund token that works with **HSBC's tokenized deposits** to enable around-the-clock settlement. Source: [Crypto Briefing](https://cryptobriefing.com/franklin-templeton-tokenized-treasury-2b-growth/). **Full legal structure of gBENJI is UNVERIFIED.**

#### Mechanics

**BENJI / FOBXX**
- **Legal issuer: a series of `FRANKLIN TEMPLETON TRUST` (Florida), SEC CIK 0001786958, series ID S000067043.** Registered under the **Investment Company Act of 1940**. Source: [EDGAR CIK 0001786958](https://data.sec.gov/submissions/CIK0001786958.json).
- **What the token legally represents:** **one BENJI token = one share of FOBXX**, a registered mutual fund share, at a stable **$1.00 NAV**. The fund's **transfer agent maintains the official record of share ownership via a proprietary blockchain-integrated system, the Benji® platform** — i.e., the blockchain *is* the books and records, not a mirror. Source: [digitalassets.franklintempleton.com/benji](https://digitalassets.franklintempleton.com/benji/).
- **Yield:** accrues daily and is distributed as **newly minted tokens airdropped to shareholder wallets** (so the token count grows; NAV stays $1.00).
- **Minimum investment: $20.** Eligible for **US retail and institutional** investors. **Daily subscription and redemption, 0% subscription/redemption fees.** Source: [rwa.xyz/assets/BENJI](https://app.rwa.xyz/assets/BENJI).
- **Custodian: J.P. Morgan.** Source: [rwa.xyz/assets/BENJI](https://app.rwa.xyz/assets/BENJI).
- **Only 1 share class in the series** (per N-MFP3). **Not a feeder fund** (`feederFundFlag = N`).
- **Settlement:** standard registered-MMF daily dealing. **Exact intraday cutoff time is UNVERIFIED.**

**iBENJI**
- **Legal issuer: `Franklin OnChain Institutional Liquidity Fund Ltd.`, British Virgin Islands.** Launched **2025-03-25**.
- **Minimum initial investment $5,000,000; subsequent minimum $100,000. Institutional only.** Daily subscription/redemption, no fees. NAV $1.00. Source: [rwa.xyz/assets/iBENJI](https://app.rwa.xyz/assets/iBENJI).

#### Compliance / identity model

- **BENJI/FOBXX is the most open product in this batch**: a **registered '40 Act fund** sold to **US retail** at a **$20 minimum** — no accreditation, no qualified-purchaser test, no Reg D/Reg S gating. This is a fundamentally different regulatory posture from every other asset here.
- Ownership is nonetheless **permissioned at the wallet level**: shares are recorded by the transfer agent on the Benji platform, and holders must be onboarded shareholders of record. Transfers are between recognised shareholder wallets. Franklin has a retail **mobile app** for access.
- **iBENJI** is institutional-only, BVI-domiciled, $5M minimum — a conventional offshore private-fund gate. **The exact exemption relied on for iBENJI (Reg S vs 3(c)(7)) is UNVERIFIED.**
- **Token standard:** **ERC-20 and network-native standards** per rwa.xyz — e.g. **Stellar SAC** on Stellar, **BEP-20** on BNB Chain, ERC-20 on EVM chains. **No formal ERC-1400/ERC-3643 usage identified (UNVERIFIED).** Compliance is enforced at the transfer-agent/registry layer, not by an on-chain permissioning standard.

#### Chains deployed

- **BENJI/FOBXX — 9 networks:** **Stellar, Polygon, Arbitrum, Avalanche, Aptos, Ethereum, Base, Solana, BNB Smart Chain.** Source: [digitalassets.franklintempleton.com/benji](https://digitalassets.franklintempleton.com/benji/). (rwa.xyz shows supply distributed across 8 of these on 2026-08-05.) Stellar remains dominant — **474.9M tokens on Stellar**, next largest **Base at 59.4M** ([rwa.xyz](https://app.rwa.xyz/assets/BENJI), 2026-08-05).
- **iBENJI — 2 networks:** **BNB Chain (BEP-20) and Ethereum (ERC-20)** ([rwa.xyz](https://app.rwa.xyz/assets/iBENJI), 2026-08-05).

#### Current TVL / AUM

| Metric | Value | As of | Source |
|---|---|---|---|
| **FOBXX net assets (SEC primary source)** | **$753,241,527.25** | **2026-06-30** | [Form N-MFP3](https://www.sec.gov/Archives/edgar/data/1786958/000207169126015662/primary_doc.xml) |
| FOBXX 7-day **gross** yield (SEC) | **3.67%** | 2026-06-30 | Form N-MFP3 |
| FOBXX cash | $24,798,538.34 | 2026-06-30 | Form N-MFP3 |
| FOBXX total portfolio securities | $745,727,058.11 | 2026-06-30 | Form N-MFP3 |
| **BENJI AUM** | **$720,803,558** | 2026-08-05 | [rwa.xyz/assets/BENJI](https://app.rwa.xyz/assets/BENJI) |
| BENJI holders | **1,126** | 2026-08-05 | rwa.xyz |
| BENJI 7-day APY | 3.55% | 2026-08-05 | rwa.xyz |
| **iBENJI AUM** | **$1,741,343,266** | 2026-08-05 | [rwa.xyz/assets/iBENJI](https://app.rwa.xyz/assets/iBENJI) |
| iBENJI holders | **37** | 2026-08-05 | rwa.xyz |
| **BENJI + iBENJI combined** | **$2,462,146,824** | 2026-08-05 | rwa.xyz (sum) |

**Cross-check — good agreement:** SEC-filed FOBXX net assets of **$753.2M on 2026-06-30** vs rwa.xyz **$720.8M on 2026-08-05** — a −4.3% move over ~5 weeks, entirely plausible. **This is the cleanest primary-source validation in the batch**, because FOBXX is the only fund here that files public N-MFP portfolio reports.

**⚠️ Beware press figures.** Widely reported claims that "BENJI grew from ~$594M in January 2026 to over $2.5B by July 2026" ([Crypto Briefing](https://cryptobriefing.com/franklin-templeton-benji-tokenized-treasuries-growth/)) refer to the **whole Benji platform (BENJI + iBENJI + gBENJI)**, **not** FOBXX. FOBXX itself was **$753M on 2026-06-30** per its own SEC filing. Reported platform composition as of mid-2026: iBENJI ~$734.3M and the three listed entries combined ~$2.41B ([Crypto Briefing](https://cryptobriefing.com/franklin-templeton-tokenized-treasury-2b-growth/)) — note that this iBENJI figure (~$734M) is itself far below rwa.xyz's $1.74B on 2026-08-05, implying **iBENJI roughly doubled between mid-2026 and 2026-08-05**, or that one figure is wrong. **Flagged as an unresolved discrepancy.**

Also reported: **FOBXX held $843.74M as of 2026-03-31**, third in global tokenized-MMF rankings ([Crypto Briefing](https://cryptobriefing.com/franklin-templeton-tokenized-treasury-2b-growth/)). That is consistent with FOBXX declining from $843.7M (Mar) → $753.2M (Jun) → $720.8M (Aug) — **FOBXX itself has been shrinking through 2026 while iBENJI absorbed the institutional growth.**

**Note:** Franklin/BENJI is **not tracked by DefiLlama's RWA category**, so no independent on-chain TVL cross-check is available. rwa.xyz + SEC filings are the two sources.

#### Feature list — what a user can actually do

- **Benji mobile app + web** for US retail: open an account, buy FOBXX shares from **$20**, redeem daily, see share balance recorded on-chain.
- **Receive daily yield as newly minted tokens** airdropped to the wallet.
- **Hold across 9 blockchains** and (per Franklin's platform design) move between supported networks.
- **Institutional path (iBENJI):** $5M minimum, BVI fund, daily dealing, BNB Chain/Ethereum.
- **gBENJI:** settlement against **HSBC tokenized deposits** for around-the-clock institutional operations.
- **Distribution partnerships:** Franklin Templeton and **DigiFT** announced an institutional BENJI partnership ([Hubbis](https://www.hubbis.com/news/franklin-templeton-and-digift-advance-institutional-tokenization-through-strategic-benji-partnership)); DigiFT itself holds $160.7M TVL on DefiLlama (2026-08-05).
- Franklin has also used **BENJI tokens as acquisition consideration** — it paid for a crypto deal in tokenized fund shares ([fintechlaw.ai](https://fintechlaw.ai/blog/franklin-templeton-franklin-crypto-benji-token-acquisition-tokenization)).

#### Fee model

- **BENJI/FOBXX: 0.20% management fee / expense ratio.** **0% subscription and redemption fees. 0% performance fee.** Sources: [rwa.xyz/assets/BENJI](https://app.rwa.xyz/assets/BENJI), [Franklin Templeton FOBXX fund page](https://www.franklintempleton.com/investments/options/money-market-funds/products/29386/SINGLCLASS/franklin-on-chain-u-s-government-money-fund/FOBXX).
- **iBENJI: 0.50% management fee, 0% performance fee, 0% subscription/redemption.** Source: [rwa.xyz/assets/iBENJI](https://app.rwa.xyz/assets/iBENJI).
- **How Franklin makes money:** straightforward asset-management fees — notably, **the offshore institutional wrapper (iBENJI) charges 2.5× the fee of the registered US retail fund (0.50% vs 0.20%)**, and holds 2.4× the assets. That is where the economics of this franchise sit.

#### Customer type & known users/integrations

- **BENJI/FOBXX: US retail + institutions.** **1,126 holders** — the **highest holder count of any fund-share product in this batch** (only Ondo's USDY note, at 15,559, is broader, and that is a note sold offshore rather than a registered fund).
- **iBENJI: institutions only, 37 holders** — extreme concentration.
- **Named integrations:** **DigiFT** (institutional distribution), **HSBC** (tokenized deposits via gBENJI), and deployment on Stellar via the **Stellar Development Foundation** partnership, which marked **five years of BENJI** in 2026 ([Stellar press](https://stellar.org/press/franklin-templeton-stellar-development-foundation-mark-five-years-of-benji-the-first-u-s-registered-tokenized-money-market-fund)). Franklin also filed a **STEP application on Arbitrum** ([Arbitrum forum](https://forum.arbitrum.foundation/t/franklin-onchain-u-s-government-money-fund-fobxx-step-application/23655)).

#### Known limitations, criticisms, incidents

- **The registered retail fund is shrinking.** FOBXX: $843.7M (2026-03-31) → $753.2M (2026-06-30) → $720.8M (2026-08-05). Growth has migrated to the **offshore, institutional, higher-fee** iBENJI wrapper. The "first US-registered tokenized MMF" headline masks the fact that the US-registered vehicle is the smaller, decelerating half of the franchise.
- **Press AUM figures for "BENJI" are systematically misleading** — routinely quoted at $2.5B when the named fund is ~$721–753M. Anyone underwriting this needs to specify which entity.
- **Unresolved data conflict on iBENJI** (~$734M mid-2026 per Crypto Briefing vs $1.74B on 2026-08-05 per rwa.xyz).
- **No independent on-chain TVL source** — DefiLlama does not track it, so the only cross-check is SEC filings (which cover FOBXX only, not iBENJI/gBENJI, both of which are BVI and file nothing public).
- **Composability is near-zero** (see below) — the blockchain here is a *record-keeping* technology, not a DeFi integration surface.
- **UNVERIFIED:** no depeg, redemption gate, incident, or regulatory action against FOBXX/BENJI found in the sources reviewed. As a registered government MMF with a $1.00 stable NAV and J.P. Morgan custody, it is the most conservatively structured product in the batch.

#### Composability

**Effectively a walled garden — the most closed product in this batch on the DeFi axis, and deliberately so.** BENJI's blockchain use is *registry* innovation: the chain is the official share record, which delivers real operational benefits (instant settlement, transparency, 24/7 record updates) but not DeFi composability. I found **no lending market, DEX, or collateral venue accepting BENJI**. Its integrations are with regulated financial institutions (HSBC, DigiFT, J.P. Morgan) rather than protocols. This is the inverse of Ondo's USDY.

---

### Superstate (USTB, USCC, Opening Bell)

#### What it actually is

Superstate is a Delaware fintech (founded 2023, by Compound founder Robert Leshner) that has repositioned from *asset manager* to **regulated market infrastructure**: an **SEC-registered transfer agent** plus tokenization rails. In 2026 it **handed both of its funds to outside managers** — **Invesco** took over USTB (announced 2026-03-24) and **Bitwise** took over USCC (announced 2026-05-07) — while Superstate retained the on-chain infrastructure, allowlist, and digital transfer-agent role. Its strategically distinctive product is **Opening Bell**, which puts **actual SEC-registered shares of public companies** on-chain (not derivative notes), and the **Direct Issuance Program**, which lets those companies **sell newly issued registered shares directly to investors for stablecoins** — a genuine primary-capital-markets function that no other issuer in this batch performs.

#### Asset class(es) tokenized

- **USTB** — short-duration **US Treasury bills** (direct, not fund-of-funds). Full name now **Invesco Short Duration US Government Securities Fund**.
- **USCC** — **crypto cash-and-carry basis trade**: long spot BTC/ETH vs short futures to capture the futures premium, **plus staking positions**, plus US Treasuries. This is the only non-Treasury strategy in the batch.
- **CUSHY** — **Coinbase Asset Management** fund: **stablecoin private credit / direct lending**, targeting **SOFR + 400–700bps or more**. Source: [Superstate available funds](https://docs.superstate.com/investors/tokenized-funds/available-funds).
- **Opening Bell / tokenized equities** — **real, legal shares of SEC-registered public companies**, tokenized on-chain. "These are legal shares of public companies, tokenized onchain." Source: [docs.superstate.com/investors/tokenized-equities](https://docs.superstate.com/investors/tokenized-equities).
- **Superstate Native Yield Fund** — a new fund, first sale **2026-04-01**. Source: SEC EDGAR CIK 0002124201.

#### Mechanics

**Fund structure (all funds)**
- **Legal issuer: series of `Superstate Asset Trust`, a Delaware statutory trust.** Each fund is a separate series:
  - **USTB — `Invesco Short Duration US Government Securities Fund, a separate series of Superstate Asset Trust`**, Delaware, incorporated 2023. SEC CIK **0002004367**. Latest Form D/A **2026-07-14**. **Cumulative amount sold: $5,923,963,438.** Date of first sale **2024-02-14**. Minimum accepted **$100,000**. Exemptions **`06c` / `3C` / `3C.7`**. `is40Act = false`. Source: [Form D/A](https://www.sec.gov/Archives/edgar/data/2004367/000200436726000008/primary_doc.xml).
  - **USCC — `Superstate Crypto Carry Fund, a series of Superstate Asset Trust`**, Delaware, incorporated 2024. SEC CIK **0002030263**. Form D/A **2025-07-17**. **Cumulative amount sold: $211,043,879.** First sale **2024-07-12**. Minimum **$100,000**. Same exemptions. Source: [Form D/A](https://www.sec.gov/Archives/edgar/data/2030263/000094562125000588/primary_doc.xml).
  - **`Superstate Native Yield Fund`**, Delaware, incorporated 2026. CIK **0002124201**. Form D **2026-04-06**. **Amount sold $28,000,000**, first sale **2026-04-01**. Minimum $100,000. Source: [Form D](https://www.sec.gov/Archives/edgar/data/2124201/000094562126000539/primary_doc.xml).
- **What the token legally represents:** **shares of a series of a Delaware statutory trust** (a private fund). rwa.xyz shows USTB **NAV $11.16** and USCC **NAV $11.66** — these are **accumulating, non-$1.00-NAV** tokens (price rises with yield), unlike BUIDL/BENJI/USYC-style $1.00 designs.
- **Subscription:** **USD wire or USDC** (on a supported network); accepted methods vary by fund. Investors bear gas and bank charges.
- **Settlement — differs by fund's pricing cadence:**
  - **USTB is continuously priced at NAV when funds arrive.** USDC subscriptions deliver **shares within minutes**; USD wires settle **same-day if sent before 1pm ET**, otherwise next business day. Redemptions: **immediate for USDC requests**, or same-day for USD wires received before 1pm ET.
  - **USCC is priced once per market day at 5pm ET.** Subscriptions/redemptions are **T+1 if before the 5pm ET cutoff, T+2 if after**. rwa.xyz adds that USCC redemption requests are processed by the next business day's open with payment expected after 2+ business days.
  - Sources: [subscribe](https://docs.superstate.com/investors/tokenized-funds/subscribe), [Invesco USTB](https://docs.superstate.com/investors/tokenized-funds/available-funds/invesco-ustb), [Bitwise USCC](https://docs.superstate.com/investors/tokenized-funds/available-funds/bitwise-uscc).
- **Delivery destination is a user setting:** shares are delivered **either as tokens to an allowlisted address or as book-entry shares** — a genuinely dual-rail design. Users can **tokenize book-entry shares** and convert back at will.
- **Service providers:**
  - **USTB — Custodian: UMB Bank, National Association.** Manager: **Invesco Capital Management**. Source: [rwa.xyz/assets/USTB](https://app.rwa.xyz/assets/USTB).
  - **USCC — Custodian: Anchorage Digital Bank N.A. Fund administrator: NAV Fund Services. Auditor: Ernst & Young.** Manager: **Bitwise**. Source: [rwa.xyz/assets/USCC](https://app.rwa.xyz/assets/USCC).

**Opening Bell**
- Companies contact Superstate, register an entity, sign a **Digital Transfer Agent Agreement**, and coordinate with their existing transfer agent on supported chains/protocols. Superstate maintains an **SEC-compliant shareholder registry spanning book-entry holdings, tokenized holdings, and integrated DeFi protocols**, visible in an Issuance dashboard.
- **Existing shareholders migrate shares in via DRS transfer from a brokerage or transfer agent**, then tokenize to an allowlisted wallet.
- **Trading happens on decentralized exchanges, not through Superstate.**
- **Direct Issuance Program:** SEC-registered public companies **issue new shares directly to eligible investors**, settled immediately in wallets at **real-time market prices, in stablecoins**. Shares carry **standard economic and governance rights**. Superstate pitches this against traditional ATM offerings that charge **2–3% of capital raised**. Sources: [Opening Bell docs](https://docs.superstate.com/issuers/opening-bell), [superstate.com/opening-bell](https://superstate.com/opening-bell), [The Block](https://www.theblock.co/post/382027/superstates-new-direct-issuance-programs-let-public-companies-raise-capital-using-tokenized-stock).

#### Compliance / identity model

- **Funds: Reg D Rule 506(c) + Investment Company Act §3(c)(7).** Confirmed from Form D exemption codes `06c` / `3C` / `3C.7` on all three funds.
  - **USTB eligibility: U.S. Qualified Purchaser *and* U.S. Accredited Investor** ([rwa.xyz](https://app.rwa.xyz/assets/USTB)).
  - **USCC eligibility: U.S. Qualified Purchaser only** ([rwa.xyz](https://app.rwa.xyz/assets/USCC)).
  - Note these are **US-investor products** — the mirror image of Ondo's USDY and Circle's USYC, which exclude US persons.
- **Tokenized equities: no accreditation required.** "Tokenized shares are available to all investors in supported jurisdictions and do not require accredited investor status." Wallets must still be **allowlisted** before holding tokens in third-party wallets. Source: [tokenized-equities](https://docs.superstate.com/investors/tokenized-equities).
- **Token standard — the most technically detailed disclosure in this batch:**
  - **EVM:** a **standard upgradeable OpenZeppelin ERC-20 with permissioning checks** — *not* ERC-1400/ERC-3643. Transfer functions verify **both sender and receiver** authorization. Contracts include **`AllowlistV3`**, USTB/USCC tokens, **`RedemptionIdle`**, and price oracles, on **Ethereum mainnet + Sepolia** and **Plume mainnet + testnet**.
  - **SVM (Solana):** **SPL Token-2022** with extensions **Default Account State (frozen), Permanent Delegate, Metadata Pointer, Immutable Owner**. The **Allowlist Program is the Freeze Authority**; accounts must be thawed before transferring.
  - **Allowlist model:** addresses are **grouped by `Entity Id`** — "Entity Ids are how Superstate identifies investors," so one investor's multiple wallets share an identity. Only the **Superstate Admin Address** can modify allowlist status.
  - **Critically for DeFi:** Solana exposes **"a permissionless `Thaw` instruction" that DeFi protocols can invoke** for seamless integration — an explicit design accommodation for composability that no other issuer in this batch offers.
  - **On-chain functions:** **`Subscribe` (EVM) atomically swaps USDC for newly minted USTB at oracle-determined pricing, zero fees**; **`Redeem`** burns tokens for stablecoin via `RedemptionIdle`; **`Bridge` (EVM only)** moves tokens cross-chain or converts to book-entry.
  - Source: [docs.superstate.com/investors/smart-contracts](https://docs.superstate.com/investors/smart-contracts).

#### Chains deployed

- **USTB (3):** **Ethereum, Solana, Plume** — plus **book-entry** as a non-chain option.
- **USCC (3):** **Ethereum, Solana, Plume.**
- **Opening Bell / tokenized equities:** **Ethereum and Solana** (network support varies per equity).

#### Current TVL / AUM

| Metric | Value | As of | Source |
|---|---|---|---|
| **USTB AUM** | **$774,175,534** | 2026-08-05 | [rwa.xyz/assets/USTB](https://app.rwa.xyz/assets/USTB) |
| USTB AUM (cross-check) | **$786,818,985** | 2026-08-05 | [DefiLlama API](https://api.llama.fi/protocol/invesco-ustb) |
| USTB holders | **104** | 2026-08-05 | rwa.xyz |
| USTB NAV | $11.16 | 2026-08-05 | rwa.xyz |
| USTB management fee | **0.15%** | 2026-08-05 | rwa.xyz |
| USTB minimum | $100,000 (waivable by Superstate) | 2026-08-05 | rwa.xyz / docs |
| **USTB ATH TVL** | **$923,759,963** | **2026-04-28** | DefiLlama API |
| USTB cumulative sold (SEC) | $5,923,963,438 | Form D/A 2026-07-14 | [EDGAR](https://www.sec.gov/Archives/edgar/data/2004367/000200436726000008/primary_doc.xml) |
| **USCC AUM** | **$43,000,330** | 2026-08-05 | [rwa.xyz/assets/USCC](https://app.rwa.xyz/assets/USCC) |
| USCC holders | **48** | 2026-08-05 | rwa.xyz |
| USCC NAV | $11.66 | 2026-08-05 | rwa.xyz |
| USCC management fee | **0.75%**, 0% performance | 2026-08-05 | rwa.xyz |
| USCC 7d / 30d APY | 0.32% / 3.48% | 2026-08-05 | rwa.xyz |
| Superstate Native Yield Fund sold | $28,000,000 | Form D 2026-04-06 | [EDGAR](https://www.sec.gov/Archives/edgar/data/2124201/000094562126000539/primary_doc.xml) |

USTB chain split, 2026-08-05 (DefiLlama): **Ethereum $780.1M; Solana $4.7M; Plume $2.0M** — i.e. **99.2% on Ethereum**; the Solana and Plume deployments are so far immaterial.

**Cross-check:** rwa.xyz $774.2M vs DefiLlama $786.8M for USTB — a 1.6% gap. Good agreement.

**⚠️ USCC COLLAPSED — the single most dramatic number in this batch.**

| Date | USCC AUM | Source |
|---|---|---|
| 2026-04-30 | **$267,000,000** | [Bitwise/PRNewswire, 2026-05-07](https://www.prnewswire.com/news-releases/bitwise-announces-inaugural-tokenized-fund-the-bitwise-crypto-carry-fund-in-partnership-with-superstate-302765289.html) |
| 2026-08-05 | **$43,000,330** | [rwa.xyz/assets/USCC](https://app.rwa.xyz/assets/USCC) |

**That is a −83.9% decline in ~3 months**, immediately following the transition of investment management to Bitwise (transition expected to complete 2026-06-01). The fund's cumulative-sold figure of $211.0M (as of the July-2025 Form D/A) against $43.0M of current AUM confirms heavy net redemptions. Its **7-day APY of 0.32%** vs 30-day 3.48% points at the likely cause: **the crypto basis trade compressed**, removing the fund's reason to exist. **The precise driver is UNVERIFIED** — I could not retrieve reporting specifically explaining the outflows.

**USTB is also off its peak: −16.2% from its 2026-04-28 ATH** of $923.8M.

**Corporate:** Superstate Inc. (Delaware, CIK 0001981398) filed a Form D on **2026-01-28** showing a **$110,000,756 offering with $77,500,800 sold**, first sale **2026-01-09**. Press reported this as an **$82.5M Series B led by Bain Capital Crypto and Distributed Global**, with **Galaxy Digital** participating. Sources: [EDGAR Form D](https://www.sec.gov/Archives/edgar/data/1981398/000198139826000004/primary_doc.xml), [CoinDesk, 2026-01-22](https://www.coindesk.com/business/2026/01/22/tokenization-firm-superstate-raises-usd82-5-million-to-bring-wall-street-onchain), [Ledger Insights](https://www.ledgerinsights.com/superstate-raises-82-5m-series-b-for-tokenized-securities-platform/). *(Note the SEC "sold" figure of $77.5M as of 2026-01-27 is slightly below the announced $82.5M — consistent with a round that closed in tranches.)*

#### Feature list — what a user can actually do

- **Investor Portal**: sign up, submit required documents, complete KYC/accreditation; **manage allowlisted addresses**; **tokenize book-entry shares** and convert back; set a **default purchase destination** (tokens vs book-entry); view portfolio; access a **DeFi modal** to reach select protocols.
- **Subscribe/redeem** in USD wire or USDC across USTB, USCC, CUSHY.
- **On-chain `Subscribe`** — atomically swap USDC for freshly minted USTB at oracle pricing, **zero fee**, without touching the portal.
- **On-chain `Redeem`** via `RedemptionIdle`; **`Bridge`** across Ethereum/Solana/Plume or to book-entry.
- **Public APIs**: a **Transactions API** and a **Balances API** ([docs](https://docs.superstate.com/investors/api)), an **Onboarding API** for integration partners, and a **Direct Issuance Program** API surface.
- **Issuer Portal (Opening Bell)**: manage an offering, view the unified shareholder registry across book-entry + tokenized + DeFi holdings, run a Direct Issuance capital raise settled in stablecoins.

#### Fee model

- **USTB: 0.15% management fee**, 0% performance, **0% subscription/redemption** ([rwa.xyz](https://app.rwa.xyz/assets/USTB)).
- **USCC: 0.75% management fee**, 0% performance, 0% subscription/redemption ([rwa.xyz](https://app.rwa.xyz/assets/USCC)).
- **CUSHY:** fee **UNVERIFIED**; strategy targets SOFR + 400–700bps.
- **How Superstate makes money now:** since handing management to Invesco and Bitwise, Superstate's revenue is shifting from management fees to **infrastructure economics** — digital transfer-agent fees, tokenization/platform fees from fund managers, Opening Bell issuer fees, and Direct Issuance placement economics (pitched against the 2–3% ATM standard). **The exact fee split between Superstate and Invesco/Bitwise is UNVERIFIED.**

#### Customer type & known users/integrations

- **US qualified purchasers and accredited investors**; USCC explicitly targets "hedge funds, venture funds, corporations, vaults, wealthy individuals, and protocols" ([Bitwise PR](https://www.prnewswire.com/news-releases/bitwise-announces-inaugural-tokenized-fund-the-bitwise-crypto-carry-fund-in-partnership-with-superstate-302765289.html)).
- **Named asset-manager partners: Invesco (USTB), Bitwise (USCC), Coinbase Asset Management (CUSHY).** Landing three managers of that calibre on one set of rails is the clearest evidence of the infrastructure pivot working.
- **Opening Bell issuers: Galaxy Digital and SharpLink** have both tokenized existing shares via Superstate — though **neither issued new securities to raise capital**; existing shares were moved on-chain for secondary holding and DeFi integration ([The Block](https://www.theblock.co/post/382027/superstates-new-direct-issuance-programs-let-public-companies-raise-capital-using-tokenized-stock)). **Forward Industries (FWDI)** is reported as the first tokenized equity accepted as collateral.
- **DeFi collateral: Kamino** (largest Solana lending protocol, reported at $2.24B TVL) accepts Superstate tokenized shares as collateral, starting with **Forward Industries (FWDI)**, letting eligible **non-US** investors borrow stablecoins against tokenized public equities while retaining exposure — described as the first time SEC-registered, exchange-listed equities were used directly as DeFi collateral. Source: [The Defiant](https://thedefiant.io/news/defi/superstate-tokenized-shares-collateral-solana-defi-kamino). **⚠️ The date returned for this article parsed as 2024-12-18, which is inconsistent with Forward Industries' tokenization timeline — treat the DATE as UNVERIFIED while the substance is corroborated by Superstate's own docs describing DeFi availability.**

#### Known limitations, criticisms, incidents

- **USCC's −83.9% AUM collapse** (Apr→Aug 2026) is the headline risk signal. A basis-trade fund is only viable while the basis is wide; the 0.32% 7-day APY suggests it is not. Management changed hands to Bitwise in the middle of this.
- **USTB down −16.2% from its April 2026 ATH.**
- **Superstate gave up the asset-management business.** Handing USTB to Invesco and USCC to Bitwise concedes the higher-margin role. Its remaining moat is the transfer agent + rails — a real but lower-take-rate business, and one where Securitize (now NYSE-listed) is a direct, better-capitalized competitor.
- **Extreme concentration:** USTB 104 holders, USCC 48 holders.
- **Multi-chain deployments are nominal:** 99.2% of USTB sits on Ethereum; Solana ($4.7M) and Plume ($2.0M) are rounding errors despite full technical support.
- **Opening Bell has not yet done its core job.** Galaxy and SharpLink only migrated *existing* shares; **the Direct Issuance Program's first actual primary capital raises were still "expected in 2026"** as of the reporting reviewed. The capital-formation thesis is, so far, unproven in production. **UNVERIFIED whether any Direct Issuance raise has completed as of 2026-08-05.**
- **Upgradeable contracts** — the EVM tokens are "standard upgradeable OpenZeppelin ERC-20," and only the Superstate Admin Address can change allowlist state. That is centralized admin risk, disclosed openly.
- **UNVERIFIED:** no depeg, hack, or regulatory action against Superstate found in sources reviewed.

#### Composability

**The most deliberately DeFi-composable of the five — by design, though small in practice.** The **permissionless `Thaw` instruction on Solana explicitly invitable by DeFi protocols** is a real architectural concession that BUIDL, BENJI and USYC do not make. Superstate maintains a registry that spans **"book-entry holdings, tokenized holdings, and integrated DeFi protocols"** — treating DeFi positions as first-class shareholder records is unique in this batch. Concrete integration: **Kamino accepting tokenized equities as collateral**. But the assets remain allowlisted, USTB is 99% Ethereum, and total DeFi-deployed value is small.

---

### Hashnote USYC → Circle USYC

#### What it actually is

USYC is a tokenized money-market fund that began as **Hashnote's** product (incubated by **Cumberland Labs**, DRW's crypto arm) and was **acquired by Circle in January 2025**. It represents shares in a fund holding **short-duration US Treasury bills and reverse repurchase agreements on US Treasuries**, and it is positioned specifically as **yield-bearing collateral with near-instant convertibility to USDC** — Circle's institutional complement to the non-yielding USDC. It is now, by rwa.xyz's and DefiLlama's measures, **the largest tokenized treasury product in the world**, having round-tripped from $1.64B to $204M and back to $3.0B. Its original website `usyc.io` is now a parked domain; the product lives entirely inside Circle.

#### Asset class tokenized

**Short-duration US Treasury bills and overnight reverse repurchase agreements on US Treasuries.** Sources: [circle.com/usyc](https://www.circle.com/usyc), [rwa.xyz/assets/USYC](https://app.rwa.xyz/assets/USYC).

#### Mechanics

- **Legal issuer — CONFLICTING SOURCES, flagged:**
  - Circle's own USYC page describes it as representing shares in **`Hashnote International Short Duration Yield Fund Ltd.`, a Cayman Islands mutual fund** — while *simultaneously* naming the **Bermuda Monetary Authority** as regulator on the same page. Source: [circle.com/usyc](https://www.circle.com/usyc).
  - **rwa.xyz lists the issuer as "Circle International," Bermuda-domiciled**, as of 2026-08-05. Source: [rwa.xyz/assets/USYC](https://app.rwa.xyz/assets/USYC).
  - A third-party 2026 deep dive still describes it as **Cayman-domiciled**. Source: [eco.com USYC deep dive](https://eco.com/support/en/articles/15254018-usyc-deep-dive-2026-hashnote-and-circle-s-tokenized-money-market).
  - **Reading:** the fund appears to have **redomiciled from Cayman to Bermuda** under Circle's ownership (Circle's own regulator disclosure says BMA), with legacy Cayman copy left un-updated. **The exact current legal issuer name and domicile is UNVERIFIED and needs primary confirmation from the current offering memorandum.** This is a material gap — it determines the investor's counterparty and insolvency regime.
  - **Note:** the Hashnote entities filed with the SEC (`Hashnote Stablecoin Fund LP`, CIK 0001968399, Delaware, last filing 2023-03-13; `Hashnote Long Token Fund LP`, CIK 0002017717, Delaware, last filing 2024-04-01) are **different, dormant vehicles** — the USYC fund itself is offshore and files nothing public with the SEC.
- **What the token legally represents:** **shares in the offshore money-market fund.**
- **NAV: $1.13 and rising** — USYC is **non-rebasing**; yield accrues via **token price appreciation**, no staking or claiming required. Source: [rwa.xyz](https://app.rwa.xyz/assets/USYC), [circle.com/usyc](https://www.circle.com/usyc).
- **Minimum investment: $100,000 USDC.**
- **Subscription:** in **USDC**, **daily on US banking days, 09:00–14:00 EST** (per rwa.xyz).
- **Redemption:** **within 1 business day** of request (rwa.xyz). Circle's page is more granular: **redemptions below the instant-redemption capacity settle in one block time; larger amounts settle T+0 or T+1.** The instant-redemption buffer is the key liquidity feature.
- **USDC integration:** "A single API connects USYC and USDC," designed for institutions to move between yield-bearing collateral and liquid cash.
- **Service providers:** **Fund administrator: NAV Fund Services. Auditor: Valaston International. Traditional broker: Marex Group.** Manager: **Circle**. Source: [rwa.xyz/assets/USYC](https://app.rwa.xyz/assets/USYC). **No bank custodian is named in the sources reviewed (UNVERIFIED).**

#### Compliance / identity model

- **Non-US persons ONLY.** Circle's page: available exclusively to **non-U.S. Persons** as defined under the Securities Act. rwa.xyz confirms "Non-U.S. only." (One secondary source claims availability to "qualified non-US investors **and US qualified purchasers**" — [eco.com](https://eco.com/support/en/articles/15254018-usyc-deep-dive-2026-hashnote-and-circle-s-tokenized-money-market) — which **contradicts Circle's own disclosure**. Trust Circle's primary statement: **non-US only**. Flagged.)
- **KYC screening + permissioned allowlist.**
- **Regulator: Bermuda Monetary Authority** (per Circle's page).
- **Token standards: ERC-20 and SPL Token-2022 ("SPL-22")** per Circle. **No formal permissioned standard (ERC-1400/3643) identified — UNVERIFIED.**

#### Chains deployed — sources disagree

| Source | Chains listed |
|---|---|
| [circle.com/usyc](https://www.circle.com/usyc) | Ethereum, **Solana**, **BNB**, **Canton**, **NEAR** |
| [rwa.xyz](https://app.rwa.xyz/assets/USYC) (2026-08-05) | **BNB Chain, Ethereum, Solana** |
| [DefiLlama API](https://api.llama.fi/protocol/circle-usyc) (2026-08-05) | **BNB Chain, Ethereum, Noble, NEAR** |
| [eco.com deep dive](https://eco.com/support/en/articles/15254018-usyc-deep-dive-2026-hashnote-and-circle-s-tokenized-money-market) | Ethereum, **Sui**, Canton |

**Union of claims: Ethereum, BNB Chain, Solana, Canton Network, NEAR, Noble, Sui.** The consistent core is **Ethereum + BNB Chain**; **Canton Network** is corroborated by Circle's acquisition announcement (Circle simultaneously brought native USDC to Canton). Treat Sui/NEAR/Noble/Solana line items as **partially UNVERIFIED**.

#### Current TVL / AUM — with a 10x discrepancy against Circle's own website

| Source | AUM | As of |
|---|---|---|
| [rwa.xyz/assets/USYC](https://app.rwa.xyz/assets/USYC) | **$3,006,510,875** | 2026-08-05 |
| [DefiLlama API](https://api.llama.fi/protocol/circle-usyc) | **$3,004,114,877** | 2026-08-05 |
| **[circle.com/usyc](https://www.circle.com/usyc) — Circle's own page** | **$312,900,000** | read 2026-08-05 |

**⚠️ MAJOR DISCREPANCY.** Two independent sources agree to within **0.08%** ($3.0065B vs $3.0041B). **Circle's own marketing page shows $312.9M — roughly one-tenth.** Given the two independent on-chain-derived sources agree so precisely, **Circle's page figure appears badly stale** — and notably, **$312.9M is very close to USYC's actual TVL in mid-2025** (DefiLlama shows ~$305.8M on 2025-07-01), suggesting Circle's page has not been refreshed in over a year. **Do not cite the $312.9M figure.** But note the reputational point: the issuer's own public AUM disclosure is off by 10x.

Other confirmed figures (2026-08-05):
- **Holders: 38** — the **most concentrated asset in this entire batch**, at ~$79M per holder ([rwa.xyz](https://app.rwa.xyz/assets/USYC)).
- **NAV: $1.13. 7-day APY: 3.19%.**
- **ATH TVL: $3,131,487,357 on 2026-06-26** ([DefiLlama API](https://api.llama.fi/protocol/circle-usyc)). Currently **−4.1% from ATH**.

**⚠️ EXTREME CHAIN CONCENTRATION.** DefiLlama chain split, 2026-08-05:

| Chain | TVL | Share |
|---|---|---|
| **BNB Chain** | **$2,916,443,799** | **97.08%** |
| Ethereum | $87,671,079 | 2.92% |
| Noble | ~$0 | 0% |
| NEAR | ~$0 | 0% |

**97% of the world's largest tokenized treasury sits on BNB Chain.** This is almost certainly Binance-related institutional collateral usage rather than organic DeFi. It means USYC's headline AUM is a **single-venue, single-counterparty-cluster exposure**, not a diversified book. This is the most important structural fact about USYC and it is invisible in headline league tables.

#### What happened to TVL — the full round trip (the question asked)

Reconstructed from [DefiLlama's USYC TVL series](https://api.llama.fi/protocol/circle-usyc):

| Date | TVL | Event |
|---|---|---|
| 2025-01-01 | **$1,640,642,027** | pre-acquisition peak era |
| 2025-01-15 | $1,530,871,781 | Circle's cited "$1.52B deployed as of January 15, 2025" ✓ **matches** |
| **2025-01-21** | **$1,259,663,715** | **Circle announces acquisition of Hashnote** (Davos) |
| 2025-02-01 | $1,197,121,422 | outflows continue |
| 2025-03-01 | $1,021,914,751 | |
| 2025-04-01 | $660,581,704 | −60% from January |
| 2025-07-01 | $305,849,634 | |
| **2025-08-14** | **$203,730,445** | **TROUGH — −87.6% from 2025-01-01** |
| 2025-10-01 | $723,808,274 | recovery begins |
| 2026-01-01 | $1,523,017,456 | back to pre-acquisition level |
| 2026-04-01 | $2,687,219,477 | |
| **2026-06-26** | **$3,131,487,357** | **ALL-TIME HIGH** |
| 2026-08-05 | $3,004,114,877 | current |

**Summary: USYC lost 87.6% of its assets in the seven months following the Circle acquisition announcement, bottoming at $203.7M on 2025-08-14, then grew ~14.8x off that low to an ATH of $3.13B on 2026-06-26.** The recovery is overwhelmingly a **BNB Chain** phenomenon.

**Cause of the 2025 collapse — the Usual USD0++ episode.** USYC was the principal reserve asset behind **Usual's USD0** stablecoin. Usual's TVL trajectory maps almost exactly onto USYC's:

| Date | Usual USD0 TVL | Source |
|---|---|---|
| **2025-01-07** | **$1,870,900,000 (ATH)** | [DefiLlama API, usual-usd0](https://api.llama.fi/protocol/usual-usd0) |
| 2025-01-10 | $1,649,700,000 | |
| 2025-01-15 | $1,543,100,000 | |
| 2025-02-01 | $1,211,500,000 | |
| 2025-04-01 | $622,500,000 | |
| **2026-08-05** | **$94,900,000 (−94.9% from ATH)** | |

Usual's ATH was **2025-01-07**; its collapse began within days, triggered by Usual changing **USD0++** redemption terms, which caused a depeg and a rush for the exits. Because USYC was the collateral, the USD0 unwind forced USYC redemptions. **USYC itself is not reported to have depegged** — the damage was to its largest downstream consumer, and hence to its AUM. **The specific mechanics of Usual's redemption-term change are UNVERIFIED in this session** (search budget exhausted); the TVL correlation and timing are directly evidenced above.

#### Feature list — what a user can actually do

- Onboard as a **non-US institution**, pass KYC, get an allowlisted wallet.
- **Subscribe in USDC**, daily 09:00–14:00 EST on US banking days, **$100k minimum**.
- **Hold a non-rebasing, price-appreciating token** — yield requires no action.
- **Redeem to USDC**: instant (one block) below the instant-redemption buffer; T+0/T+1 above it.
- Use **a single API bridging USYC and USDC** to sweep between yield and liquidity.
- **Post USYC as yield-bearing collateral** at supported venues (its core marketed use case).
- Hold on Ethereum, BNB Chain, and (per Circle) Canton/NEAR/Solana.

#### Fee model

Per [circle.com/usyc](https://www.circle.com/usyc) and [rwa.xyz](https://app.rwa.xyz/assets/USYC), 2026-08-05:
- **Management fee: 0%.**
- **Performance fee: 10% of yield** — this is the revenue engine, and it is **the only performance fee in this batch**.
- **Subscription fee: 0.04%; redemption fee: 0.03%** — but **both are waived on the first $1M of combined daily volume** for eligible investors. rwa.xyz accordingly reports 0% subscription/redemption fees.

**How Circle makes money:** a **10% cut of the fund's yield**, plus small subscription/redemption fees above the $1M/day waiver — and, strategically, USYC exists to keep institutional cash inside the USDC ecosystem rather than leaking to competitors.

#### Customer type & known users/integrations

- **Non-US institutions only. 38 holders.** This is a small number of very large, professional counterparties.
- **DRW / Cumberland** — Circle announced a **strategic partnership with DRW via Cumberland** alongside the acquisition; Hashnote was **incubated by Cumberland Labs**. Source: [Canton Network announcement](https://www.canton.network/news/circle-announces-acquisition-of-hashnote-and-usyc-tokenized-money-market-fund-alongside-strategic-partnership-with-global-trading-firm-drw).
- **Canton Network** — Circle brought **native USDC to Canton** concurrently with the acquisition; Canton is the privacy-preserving institutional chain where USYC serves TradFi counterparties.
- **Usual (USD0)** — historically the largest downstream consumer; now $94.9M, largely unwound.
- **BNB Chain / Binance ecosystem** — inferred from the 97% chain concentration; **the specific Binance collateral program is UNVERIFIED** but the on-chain concentration is directly evidenced.
- Marketed as **exchange/derivatives collateral**; specific venue names **UNVERIFIED**.

#### Known limitations, criticisms, incidents

- **The 2025 87.6% AUM collapse** following the Circle acquisition and the Usual USD0++ blowup — documented in full above. This is the single most instructive failure case in tokenized treasuries: the product's AUM was **rented from one downstream protocol**, and when that protocol broke, the fund lost seven-eighths of its assets in seven months.
- **97% single-chain concentration on BNB Chain.** The same structural fragility, re-created. A change in one venue's collateral policy could repeat 2025.
- **38 holders** — the most concentrated holder base in the batch.
- **Circle's own website understates USYC's AUM by ~10x** ($312.9M vs ~$3.0B) — an issuer-disclosure quality problem, and it means anyone doing naive diligence on the official site gets a badly wrong number.
- **Legal-domicile ambiguity:** Circle's own page names a **Cayman** fund and a **Bermuda** regulator in the same document; rwa.xyz says Bermuda; a third source says Cayman. The investor's actual counterparty and insolvency regime is **not cleanly determinable from public sources**.
- **`usyc.io` — the product's original documentation domain — is now a parked "this domain may be for sale" page.** Public technical documentation for USYC has effectively been deleted; only Circle's marketing page remains. This is a real diligence obstacle relative to Ondo's and Superstate's extensive published docs.
- **Chain list is inconsistent across every source**, including Circle's own.
- **Non-US only** — structurally unavailable to US investors.
- **Downstream contagion history:** Usual USD0 −94.9% from ATH; Elixir (another protocol in the adjacent tokenized-collateral cluster) reads **$0.0M TVL** on DefiLlama as of 2026-08-05.
- **UNVERIFIED:** USYC itself is not reported to have depegged, gated redemptions, or drawn a regulatory action.

#### Composability

**Permissioned and institutionally-oriented, and in practice extremely narrow.** USYC is allowlisted, non-US-only, and 97% of it sits in one chain's institutional collateral plumbing. Its historic DeFi composability was essentially a **single integration** (Usual's USD0), and that integration's failure took most of the fund with it. The Canton Network deployment points at privacy-preserving TradFi settlement rather than open DeFi. Circle's design intent — a yield-bearing collateral asset that swaps atomically with USDC via one API — is a **treasury-management primitive, not a DeFi lego**.

---

### 5.6 Cross-protocol comparison tables

#### Headline AUM (all 2026-08-05 unless noted)

| Product | rwa.xyz | DefiLlama | Holders | Notes |
|---|---|---|---|---|
| USYC | $3,006,510,875 | $3,004,114,877 | 38 | sources agree to 0.08%; **Circle's own site says $312.9M (stale)** |
| BUIDL | $2,674,737,384 | $3,493,655,782 | 114 | **$819M unresolved gap, isolated to Aptos** |
| USDY | $2,151,363,455 | — | 15,559 | DefiLlama bundles with OUSG |
| iBENJI | $1,741,343,266 | not tracked | 37 | BVI institutional |
| USTB | $774,175,534 | $786,818,985 | 104 | 1.6% gap |
| BENJI (FOBXX) | $720,803,558 | not tracked | 1,126 | SEC N-MFP: **$753.2M @ 2026-06-30** |
| OUSG | $451,029,648 | — | 60 | DefiLlama bundles with USDY |
| USCC | $43,000,330 | — | 48 | **was $267M @ 2026-04-30** |
| *Ondo Yield Assets (USDY+OUSG)* | *$2.60B (sum)* | *$2,528,148,439* | — | 2.9% gap |
| *Ondo Global Markets (stocks)* | — | *$943,168,824* | — | |

#### Distance from all-time-high TVL (DefiLlama, 2026-08-05)

| Product | ATH | ATH date | Now | Change |
|---|---|---|---|---|
| BUIDL | $3,689,881,474 | 2026-07-15 | $3,493,655,782 | **−5.3%** |
| USYC | $3,131,487,357 | 2026-06-26 | $3,004,114,877 | **−4.1%** |
| Ondo Yield Assets | $3,311,986,008 | 2026-05-12 | $2,528,148,439 | **−23.7%** |
| Ondo Global Markets | $1,203,088,610 | 2026-06-01 | $943,168,824 | **−21.6%** |
| USTB | $923,759,963 | 2026-04-28 | $786,818,985 | **−14.8%** |
| USCC (rwa.xyz basis) | $267M (2026-04-30, issuer PR) | 2026-04-30 | $43,000,330 | **−83.9%** |
| *Ethena USDtb (BUIDL-backed)* | *$1,842,800,000* | *2025-11-06* | *$353,000,000* | ***−80.8%*** |
| *Usual USD0 (USYC-backed)* | *$1,870,900,000* | *2025-01-07* | *$94,900,000* | ***−94.9%*** |

**Every single product in this batch is below its 2026 peak.** The category peaked between late April and mid-July 2026.

#### Legal structure at a glance

| Product | Legal issuer | Domicile | Token = | US access | Exemptions |
|---|---|---|---|---|---|
| OUSG | Ondo I LP | **Delaware** | LP interest (K-1, partnership tax) | **Yes** — QP only | 506(c), 3(c)(7) |
| USDY | Ondo Global Markets (BVI) Limited | **BVI** | **Note (debt)** | **No** | Reg S |
| Ondo Stocks | Ondo Global Markets (BVI) Limited | **BVI** (bankruptcy-remote SPV) | **Structured note (debt)** | **No** | Reg S |
| BUIDL | BlackRock USD Institutional Digital Liquidity Fund Ltd. | **BVI** (inc. 2023) | Fund share | **Yes** — QP only | 506(c), 3(c)(7) |
| BENJI/FOBXX | series of Franklin Templeton Trust | **US (Florida trust)** | **Registered '40 Act MMF share** | **Yes — retail, $20 min** | **Registered** |
| iBENJI | Franklin OnChain Institutional Liquidity Fund Ltd. | **BVI** | Fund share | institutional | UNVERIFIED |
| USTB | Invesco Short Duration US Govt Securities Fund, series of Superstate Asset Trust | **Delaware** | Trust series share | **Yes** — QP + accredited | 506(c), 3(c)(7) |
| USCC | Superstate Crypto Carry Fund, series of Superstate Asset Trust | **Delaware** | Trust series share | **Yes** — QP only | 506(c), 3(c)(7) |
| USYC | Hashnote Intl Short Duration Yield Fund Ltd. / "Circle International" | **Cayman→Bermuda (CONFLICTING)** | Fund share | **No** | Reg S |

#### Fees

| Product | Mgmt fee | Perf fee | Sub/Redeem | Real revenue mechanism |
|---|---|---|---|---|
| OUSG | 0.15% (**waived to 2027-01-01**) | 0% | 0% | mgmt fee (currently nil) |
| USDY | 0% stated | 0% | 0% | **net interest margin (spread)** |
| Ondo Stocks | none stated | — | **no mint/burn fee** | **bid/ask spread + 30% dividend withholding drag** |
| BUIDL | **0.20–0.50%** | 0% | — | mgmt fee + Securitize platform fees |
| BENJI/FOBXX | **0.20%** | 0% | 0% | mgmt fee |
| iBENJI | **0.50%** | 0% | 0% | mgmt fee |
| USTB | **0.15%** | 0% | 0% | mgmt fee (now Invesco's) + Superstate infra fees |
| USCC | **0.75%** | 0% | 0% | mgmt fee (now Bitwise's) |
| USYC | **0%** | **10% of yield** | 0.04% / 0.03%, **waived <$1M/day** | **10% performance fee** |

#### Token standards

| Product | EVM | Solana | Other | Formal permissioned standard? |
|---|---|---|---|---|
| OUSG / USDY | ERC-20 (+ off-chain allowlist) | SPL | Stellar SAC, Aptos-FA, XRPL, Noble | **No evidence of ERC-1400/3643** |
| Ondo Stocks | **ERC-20 compliant, transferable** | SPL | — | No |
| BUIDL | ERC-20 / BEP-20 + **KYC whitelist** | **Token-2022** | **Aptos-FA** | **No** |
| BENJI | ERC-20 / BEP-20 | native | **Stellar SAC** | No — control at transfer-agent registry |
| USTB / USCC | **upgradeable OpenZeppelin ERC-20 + permissioning, `AllowlistV3`, Entity Ids** | **Token-2022** (Default Account State frozen, Permanent Delegate, Metadata Pointer, Immutable Owner) + **permissionless `Thaw` for DeFi** | — | No — custom allowlist |
| USYC | ERC-20 | **SPL Token-2022** | Canton | No |

**Finding: not one of the five uses ERC-1400 or ERC-3643.** Every product enforces compliance with **plain ERC-20/Token-2022 plus a centrally administered allowlist**, or at the off-chain transfer-agent registry. The "security token standard" thesis has not been adopted by any major issuer in this batch.

#### Composability spectrum (most → least open)

1. **Ondo USDY** — 11 chains, freely transferable offshore, documented third-party integration guides, Mantle/mUSD conversion. Broadest holder base (15,559).
2. **Superstate USTB/USCC/equities** — allowlisted but with an explicit **permissionless `Thaw`** hook for DeFi, a registry that treats DeFi positions as shareholder records, and a live lending integration (Kamino). Small in absolute terms.
3. **Ondo Stocks** — ERC-20, transferable, works with Fireblocks/BitGo/Ledger; **most CEXs do not support them**.
4. **BUIDL** — strictly whitelisted; composability only via wrappers (Ethena USDtb), stacking (Ondo OUSG), and the Circle USDC atomic off-ramp. The most *integrated* reserve asset, the least *permissionless* token.
5. **USYC** — permissioned, non-US, 97% concentrated on one chain; historical DeFi footprint was essentially one integration (Usual) that blew up.
6. **BENJI/FOBXX** — effectively zero DeFi composability; blockchain used as the official share registry, integrations are with HSBC/DigiFT/J.P. Morgan.

---

### 5.7 Open items for this category

1. **BUIDL's true AUM** — the ~$819M Aptos discrepancy between DefiLlama ($821.9M) and rwa.xyz ($16.2M) is unresolved. CoinDesk's independent "~$2.5B" (2026-08-03) favours rwa.xyz.
2. **USYC's current legal issuer and domicile** — Cayman vs Bermuda conflict appears within Circle's own page.
3. **Cause of USCC's −83.9% collapse** (Apr→Aug 2026) — basis compression is strongly implied by the 0.32% 7-day APY but not directly sourced.
4. **iBENJI AUM conflict** — ~$734M (mid-2026, Crypto Briefing) vs $1,741M (2026-08-05, rwa.xyz).
5. **Whether any Superstate Direct Issuance primary raise has actually completed** as of 2026-08-05.
6. **Specific exchange/venue names accepting BUIDL and USYC as collateral** — widely reported (Deribit, Crypto.com, FalconX, Komainu) but not re-verified here.
7. **The identity of the counterparty cluster behind USYC's $2.92B on BNB Chain** — inferred to be Binance-related, not confirmed.
8. **Custodian/auditor identities**: OUSG bank custodian and audit firm; USYC bank custodian; Ondo Stocks' "regulated custodial broker-dealer"; CUSHY's full terms.
9. **USDY redemption settlement timing** (T+0/T+1/T+2) — not stated on the docs pages retrieved.
10. **Exact Usual USD0++ redemption-term change mechanics** in January 2025.
11. **gBENJI's full legal structure.**
12. **Exact fee split between Superstate and Invesco/Bitwise.**

*Research constraint note: the WebSearch budget (200 calls) was exhausted during this session. All findings after that point were obtained via direct WebFetch of known URLs, the DefiLlama REST API, and SEC EDGAR (`data.sec.gov` submissions + Form D/N-MFP3 XML), which is why SEC primary sources are unusually well represented above.*


## 6. Treasury and tokenized-security challengers

The second tier of tokenized-yield issuers — smaller than BUIDL/USYC/Ondo, but structurally more varied, and the place where the DeFi-composability question is actually being tested. Two architectures separate cleanly here: **allowlist** designs (OpenEden TBILL, Matrixdock STBT, Spiko — where DeFi is impossible by construction) versus **blocklist / gated-mint** designs (Midas, Backed — where only minting is controlled and the token then circulates freely, reaching Morpho, Curve, Euler and Kamino).

### 6.1 Cross-protocol TVL snapshot (all 2026-08-05)

DefiLlama protocol-level TVL, live API pull on 2026-08-05 (`https://api.llama.fi/protocols`):

| Protocol (DefiLlama slug) | TVL 2026-08-05 | 30d ago | 90d ago | 180d ago |
|---|---|---|---|---|
| Spiko (`spiko`) | $2,265,146,182.83 | $1,209,695,094 (2026-07-08) | $1,187,486,735 (2026-05-09) | $946,684,468 (2026-02-08) |
| xStocks (`xstocks`) | $369,422,568.93 | $328,886,244 (2026-07-07) | $418,084,089 (2026-05-08) | $164,990,694 (2026-02-07) |
| OpenEden TBILL (`openeden-tbill`) | $255,532,126.67 | $212,304,758 (2026-07-08) | $119,998,425 (2026-05-09) | $98,467,050 (2026-02-07) |
| Midas RWA (`midas-rwa`) | $115,443,516.75 | $113,190,341 (2026-07-08) | $169,897,048 (2026-05-09) | $274,643,394 (2026-01-29) |
| MatrixDock XAUM (`matrixdock-xaum`) | $62,296,735.60 | $63,208,970 (2026-07-07) | $73,364,323 (2026-05-08) | $81,226,417 (2026-02-07) |
| OpenEden USDO (`openeden-usdo`) | $24,841,353.38 | $28,121,554 (2026-07-07) | $37,961,969 (2026-05-08) | $80,151,845 (2026-02-07) |
| MatrixDock STBT (`matrixdock-stbt`) | $23,541,013.45 | $23,098,669 (2026-07-08) | $69,291,874 (2026-05-09) | $5,916,060 (2026-02-08) |
| BackedFi (`backedfi`, bTokens only) | $4,050,010.74 | $7,983,416 (2026-07-08) | $8,139,650 (2026-05-09) | $12,527,221 (2026-02-08) |
| Etherfuse (`etherfuse`) | $973,668.72 | $1,080,158 (2026-07-08) | $5,600,506 (2026-05-09) | $18,174,383 (2026-02-08) |
| OpenEden PRISM (`openeden-prism`) | $570,927.01 | — | — | — |

Sector context from rwa.xyz (fetched 2026-08-05, `https://app.rwa.xyz/treasuries`): tokenized Treasury funds sector shows **$16.17B distributed value across 85 assets and 62,959 holders**, 7-day APY 3.28%. Largest: Circle USYC $3.0B, BlackRock BUIDL $2.67B, Ondo USDY $2.15B.

**Directional read of the trailing-180d column:** Spiko +139%, OpenEden TBILL +159%, xStocks +124%, STBT +298% (from a very low base) — versus Midas −58%, OpenEden USDO −69%, BackedFi bTokens −68%, Etherfuse −95%.

---

### OpenEden (TBILL, USDO)

#### What it is

OpenEden is a Singapore-founded tokenization group that runs four distinct products off one compliance stack: **TBILL** (a tokenized BVI professional fund holding short-dated US T-Bills), **USDO** (a Bermuda-issued, rebasing, yield-bearing stablecoin collateralized largely by TBILL), **PRISM/xPRISM** (a synthetic multi-strategy yield token also issued out of Bermuda), and **HyBond** (an ERC-20 wrapper over the BNY Global Short-Dated High Yield Bond Fund). TBILL is the flagship and the only one of the four with external credit ratings. OpenEden describes itself as "the largest issuer of tokenized US Treasuries in Asia and Europe" (`https://docs.openeden.com/`, fetched 2026-08-05).

#### Asset class(es) tokenized

- **TBILL** — short-duration US Treasury Bills (weighted-average maturity under 3 months) plus a small USD cash sleeve. Source: `https://docs.openeden.com/tbill/product-structuring.md`.
- **USDO** — claim on a reserve of US T-Bills and reverse repurchase agreements, held mostly via TBILL itself. Source: `https://docs.openeden.com/usdo/introduction.md`.
- **PRISM/xPRISM** — synthetic multi-strategy: cash-and-carry arbitrage, overcollateralized lending, DeFi strategies, Treasury-backed assets. Strategy management outsourced to **Monarq Asset Management** (NFA member, CFTC-registered Commodity Pool Operator). Source: `https://docs.openeden.com/prism/introduction.md`.
- **HyBond** — BNY Global Short-Dated High Yield Bond Fund (corporate high-yield credit, not Treasuries). Source: `https://docs.openeden.com/hybond/introduction.md`.

#### Mechanics

**TBILL issuance/subscription**
- Minimum first deposit **100,000 USDC**; subsequent deposits minimum **1 USDC**. Source: `https://docs.openeden.com/tbill/subscriptions.md` and `https://docs.openeden.com/tbill/faq.md`.
- Only USDC is accepted into the vault. Mint is atomic: `tbillTokensReceived = usdcDeposited / exchangeRate`, executed on deposit from a whitelisted address.
- Vault documentation claims "24/7 instant settlement" on-chain versus "up to two business days" for equivalent fiat rails. Source: `https://docs.openeden.com/tbill/introduction`.
- **Cut-off times: not published in the TBILL docs — UNVERIFIED.**

**TBILL redemption**
- Minimum redemption **1 USDC**. Requests enter a FIFO queue, "typically processed on the next 1 U.S. business day." Exchange rate and fee are struck at the time the request is processed, not submitted. Source: `https://docs.openeden.com/tbill/redemptions.md`.
- rwa.xyz records instant redemption as available with a 0.05% fee, "subject to liquidity availability" (`https://app.rwa.xyz/assets/TBILL`, 2026-08-05).

**TBILL custody**
- US T-Bills custodied at **BNY (Bank of New York Mellon)**. **Coinbase Prime** is the fiat on-ramp. Assets sit in segregated accounts at regulated financial institutions. Source: `https://docs.openeden.com/tbill/faq.md`.
- rwa.xyz lists BNY Mellon as both custodian and asset manager for the TBILL fund (2026-08-05).
- Smart contracts audited by **Hacken** and **Verichains**. **Ernst & Young** performed an independent operational audit covering KYC procedures, valuation methodology and asset transfer/custody procedures, reported with no critical or high-risk findings. Sources: `https://docs.openeden.com/tbill/faq.md`, `https://docs.openeden.com/tbill/trust-and-transparency.md`.
- A third-party fund administrator publishes daily and monthly NAV reports.

**TBILL legal issuer**
- **Treasury Bills Institutional Liquidity Limited**, domiciled in the **British Virgin Islands** (per `https://app.rwa.xyz/assets/TBILL`, 2026-08-05). OpenEden's own docs describe the token issuer as a BVI-registered professional fund established under the **BVI Securities and Investment Business Act 2010**, regulated by the **BVI Financial Services Commission**, managed by OpenEden's licensed investment management entity. Source: `https://docs.openeden.com/tbill/introduction`.
- **What the token legally represents:** "an Investor's economic interest in the Fund," conveying "legal rights to the redemption value of the net assets held by the Fund, proportional to the amount of TBILL tokens." Source: `https://docs.openeden.com/tbill/product-structuring.md`. It is a fund interest, not a direct claim on any specific T-Bill.

**USDO issuance/redemption**
- Issuer: **OpenEden Digital ("OED")**, a wholly-owned subsidiary of OpenEden Group, holding a **Digital Assets Business Licence from the Bermuda Monetary Authority (BMA)** under the Digital Asset Business Act (DABA) 2018, issuing out of a **Bermuda-registered segregated accounts company (SAC)**. Sources: `https://docs.openeden.com/usdo/introduction.md`, `https://docs.openeden.com/usdo/introduction/product-structuring.md`, `https://app.rwa.xyz/assets/USDO`.
- Mint eligibility: **non-US resident, minimum initial purchase of USD 100,000, completed KYC**. Source: `https://docs.openeden.com/usdo/introduction/eligibility.md`.
- Instant mint accepts **USDC at 1:1** or **TBILL tokens at the prevailing TBILL exchange rate**; wallets must be granted `instantMint` access on-chain after KYC/KYT. Source: `https://docs.openeden.com/usdo/usdo-token/minting-workflow.md`.
- USDO **rebases daily including weekends** via a programmatically updated bonus multiplier set by the issuer. **cUSDO** is the non-rebasing wrapper (constant balance, appreciating price), converted through a **permissionless wrapper contract**. Source: `https://docs.openeden.com/usdo/faq.md`.
- USDO service providers: **BitGo Custody, Coinbase MPC Web3 Wallet, Coinbase Prime** (custody/wallets); **ChainSecurity** (smart contract audit); **Harris and Trotter** (audit); **Chainalysis** (compliance analytics); **Carey Olsen** (offshore counsel); **Protege Fund Services** (third-party signing). Source: `https://docs.openeden.com/usdo/introduction/service-providers.md`.

**HyBond mechanics** — subscriptions settle **T+2 business days**, redemptions **T+4 business days**; Ethereum only. Source: `https://docs.openeden.com/hybond/introduction.md`.

#### Compliance / identity model

- **TBILL is fully permissioned.** Investors must qualify as **Professional Investors** under the BVI Securities and Investment Business Act 2010, or as US **Accredited Investors** under **Regulation D Rule 501(a)**. Source: `https://docs.openeden.com/tbill/investor-onboarding.md`. Note: the accredited-investor path means the TBILL fund is *not* categorically closed to US persons the way most peers here are — it uses a Reg D-style carve-out. The docs do not publish a prohibited-jurisdiction list for TBILL.
- Onboarding flow: portal application → compliance review of KYC documents → **KYT** wallet screening → on-chain whitelisting of the wallet address → approval notice. Submission takes ~15–20 minutes; review follows. Source: same page.
- **Transfer restriction:** "An Investor may only transfer to other whitelisted Investors." Source: `https://docs.openeden.com/tbill/faq.md`. Enforced by a dedicated on-chain **KYC Manager** contract per chain.
- **Token standard:** ERC-20 with an external allowlist enforced by a `KYCManager` contract, alongside a `TBILL Vault` and a `Price Oracle` on each chain. This is a custom allowlist design, **not** ERC-1400 or ERC-3643. Source: `https://docs.openeden.com/tbill/smart-contract-addresses.md`.
- **USDO prohibited jurisdictions (verbatim list):** "Abkhazia, Afghanistan, Angola, Belarus, Burundi, Central African Republic, Congo, Cuba, Ethiopia, Guinea-Bissau, Iran, Iraq, Ivory Coast (Cote D'Ivoire), Lebanon, Liberia, Libya, Mali, Burma (Myanmar), Nagorno-Karabakh, Nicaragua, North Korea, Northern Cyprus, Russia, Sahrawi Arab Democratic Republic, Somalia, Somaliland, South Ossetia, South Sudan, Sudan, Syria, Ukraine, United States and Venezuela, Yemen, Zimbabwe." Source: `https://docs.openeden.com/usdo/introduction/eligibility/prohibited-jurisdictions.md`. **The United States is on the USDO prohibited list**, in contrast to TBILL's Reg D accredited-investor path.
- USDO primary minting is KYC-gated; the cUSDO wrapper contract itself is permissionless and USDO/cUSDO circulate on secondary venues such as Curve. Source: `https://docs.openeden.com/usdo/faq.md`.

#### Chains deployed

**TBILL** (contract registry, `https://docs.openeden.com/tbill/smart-contract-addresses.md`):
- **Ethereum v2** — Vault `0xdd50C053C096CB04A3e3362E2b622529EC5f2e8a`, Oracle `0xCe9a6626Eb99eaeA829D7fA613d5D0A2eaE45F40`, KYC Manager `0x51Be497AcEd1a2C19f6151064301e356B020D947`
- **BNB Smart Chain v3** — Vault `0x5b4681F0d7A01B817675F25892D3Ad73572FD1D9`
- **Arbitrum v3** — Vault `0xF84D28A8D28292842dD73D1c5F99476A80b6666A`
- Ethereum v1 (`0xad6250f0BD49F7a1eB11063af2cE9F25B9597b0F`) is deprecated. Testnets: Ethereum Goerli v2, Arbitrum Sepolia v3.
- DefiLlama additionally attributes TBILL TVL to **Solana** and **Ripple/XRPL** as of 2026-08-05, and rwa.xyz confirms XRP Ledger and Solana balances. The docs' contract registry has not been updated to list these.

**TBILL TVL by chain, DefiLlama 2026-08-05:** BNB Chain $201,284,644.72 · XRPL $30,113,659.68 · Ethereum $23,890,519.88 · Solana $230,622.06 · Arbitrum $12,680.34. (rwa.xyz corroborates the shape: BNB 174.7M tokens, XRPL 26.1M, Ethereum 20.8M, Solana 230K, Arbitrum 11K.) **The overwhelming majority of TBILL sits on BNB Chain, not Ethereum.**

**USDO / USDOExpress** (`https://docs.openeden.com/usdo/developers/contracts.md`):
- **Ethereum** — USDO `0x8238884Ec9668Ef77B90C6dfF4D1a9F4F4823BFe`, USDOExpress `0x80e49D1bdCE8F80c38E88Dd5C4c004dDb9B4E887`
- **Base** — USDO `0xaD55aebc9b8c03FC43cd9f62260391c13c23e7c0`
- **BNB Chain** — USDO `0x302e52AFf9815B9D1682473DBFB9C74F9B750AA8`
- **Kaia** — USDO `0x87e617C7484aDE79FcD90db58BEB82B057facb48`
- Docs FAQ states USDO is natively supported on **Ethereum, Base, BNB Smart Chain and Kaia**; **cUSDO additionally supports Solana**. DefiLlama also attributes USDO TVL to **XRPL ($19.6M) and Polygon ($2.46M)**, neither of which appears in the docs' contract registry.

**HyBond** — Ethereum only. **PRISM/xPRISM** — Ethereum (DefiLlama).

#### TVL / AUM with dates and sources

| Product | Figure | As of | Source |
|---|---|---|---|
| TBILL | **$255,532,126.67** | 2026-08-05 | `https://api.llama.fi/protocol/openeden-tbill` |
| TBILL | **$255,557,743** | 2026-08-05 | `https://app.rwa.xyz/assets/TBILL` |
| USDO | **$24,841,353.38** | 2026-08-05 | `https://api.llama.fi/protocol/openeden-usdo` |
| USDO | **$19.79M** | 2026-08-05 | `https://app.rwa.xyz/assets/USDO` |
| PRISM | $570,927.01 | 2026-08-05 | `https://api.llama.fi/protocol/openeden-prism` |

**Cross-check result — TBILL: clean.** DefiLlama and rwa.xyz agree to within 0.01% ($255.53M vs $255.56M).

**Cross-check result — USDO: material discrepancy of ~$5.05M (~25%).** DefiLlama books $19.64M of USDO on XRPL and only $2.74M on Ethereum; rwa.xyz books $18.81M-equivalent on Ethereum and does not show XRPL at all. The two are counting different chain sets, and at least one of them is mis-attributing chains. Treat "USDO is roughly $20–25M" as the safe statement.

**Third-party marketing figures that do NOT reconcile.** A promotional article (`https://phemex.com/academy/what-is-openeden-guide-tbill-usdo-prism-rwa-platform`, undated in the copy retrieved) claims "over $277 million in USDO TVL and over $286 million in TBILL TVL." The TBILL figure is plausible as a past peak; the USDO figure is **more than 10x both independent live sources** and should be treated as stale or wrong. DefiLlama's own history shows USDO peaking around $80.15M on 2026-02-07 and declining steadily since — it has never been near $277M in the tracked window.

**Holders (rwa.xyz, 2026-08-05):** TBILL **48 holders**. USDO **607 holders**. TBILL is an institutional product with a very small holder base relative to its size.

**Yield (rwa.xyz, 2026-08-05):** TBILL 7-day APY 3.86%, 30-day 3.13%.

#### Feature list — what a user can actually do

- Complete a ~15–20 minute KYC/KYT onboarding and get a wallet whitelisted on-chain.
- Mint TBILL with USDC from a whitelisted wallet (≥100,000 USDC first ticket); redeem to USDC (≥1 USDC) with next-business-day settlement, or use instant redemption subject to buffer capacity.
- Transfer TBILL to other whitelisted wallets only.
- Mint USDO with USDC or with TBILL tokens; hold rebasing USDO or wrap into non-rebasing cUSDO for DeFi venues that reject rebasing tokens; unwrap permissionlessly.
- Stake PRISM to receive xPRISM (accrual model) and unstake.
- Subscribe/redeem HyBond for high-yield corporate bond exposure (T+2 / T+4).
- Verify holdings via daily/monthly NAV reports, on-chain contracts, and published attestation material.
- Hold and stake the **EDEN** token (OpenEden Foundation) — staking, distribution and utility documented at `https://docs.openeden.com/openeden-foundation/eden/overview.md`.

#### Fee model

| Product | Fee | Source |
|---|---|---|
| TBILL | **0.30% p.a.** total expense ratio, accrued daily on TVL | `https://docs.openeden.com/tbill/fees` |
| TBILL | **5 bps** on subscription and redemption transactions | same |
| TBILL (rwa.xyz reading) | 0.31% management, 0% performance, 0.05% instant redemption | `https://app.rwa.xyz/assets/TBILL` |
| USDO | **3 bps (0.03%)** mint fee | `https://docs.openeden.com/usdo/usdo-token/fees.md` |
| USDO | **10 bps (0.10%)** redemption fee | same |
| HyBond | **1.00% p.a.** management (inclusive of BNY's costs); **0.05%** redemption | `https://docs.openeden.com/hybond/introduction.md` |

Revenue model: OpenEden earns the spread between the T-Bill yield it captures and the 0.30% expense ratio it charges on TBILL, plus transaction fees at both ends. USDO monetizes the same underlying twice — it is collateralized by TBILL (which already pays OpenEden 0.30%) and layers mint/redeem fees on top. HyBond's 1.00% is the richest management fee in the stack because it wraps an external BNY fund.

#### Customer type and named users/integrations

Institutional and accredited/professional only for primary issuance. Named counterparties and integrations:
- **BNY** — TBILL custodian and asset manager; also the manager of the underlying fund for HyBond, developed as a **BNY Investments collaboration**.
- **Binance** — approved **cUSDO as its first yield-bearing digital asset for off-exchange collateral**. Source: `https://openeden.com/news/openeden-closes-rwa-strategic-investment-round/` (2025-12-02).
- **Coinbase Prime** — fiat on-ramp; **BitGo** — custody.
- **Curve** — cUSDO/USDO secondary liquidity (`https://docs.openeden.com/usdo/faq.md`).
- **Monarq Asset Management** — PRISM strategy manager.
- Strategic investors (2025-12-02 round, amount undisclosed): **Ripple, Lightspeed Faction, Gate Ventures, FalconX, Anchorage Digital Ventures, Flowdesk, P2 Ventures, Selini Capital, Kaia Foundation, Sigma Capital**; earlier investment from **Yzi Labs** (2024). The Ripple and Kaia investments explain the XRPL and Kaia deployments.

#### Ratings

- **S&P Global: AA+f / S1+** on the TBILL Fund. **Moody's: "A-bf"** bond fund rating (docs state Moody's investment-grade "A"). Sources: `https://docs.openeden.com/tbill/introduction`, `https://openeden.com/news/openeden-closes-rwa-strategic-investment-round/`. OpenEden claims TBILL was the first RWA product to receive a Moody's investment-grade rating.

#### Known limitations, criticisms, incidents

- **Disclosed risks** (`https://docs.openeden.com/tbill/risks.md`): interest rate risk (token price can decline), market liquidity risk if the fund is forced to sell T-Bills below mark, US sovereign credit risk, transactions risk (losses when fulfilling redemptions during turbulence), general market risk, and smart contract risk. Notably the risk page does **not** address custody risk, regulatory risk, or depeg risk.
- **No public incident, exploit, depeg or regulatory action against OpenEden was found in this research pass.** WebSearch quota was exhausted before an adversarial press sweep could be completed, so this is **an absence of found evidence, not a verified clean record.**
- **USDO has shrunk ~69% in six months** ($80.15M on 2026-02-07 → $24.84M on 2026-08-05, DefiLlama). That is a real and unexplained contraction alongside TBILL growing 159% over the same window — the yield-bearing stablecoin is losing ground while the fund wrapper gains it.
- **Holder concentration:** 48 TBILL holders against $255M. Any single large redemption is a material share of the fund.
- **Chain concentration:** 79% of TBILL sits on BNB Chain. Documentation has not kept pace with deployments (Solana and XRPL TBILL, and XRPL/Polygon USDO, are live per data providers but absent from the published contract registry).
- **US treatment is inconsistent across products** — TBILL admits US accredited investors under Reg D; USDO explicitly prohibits the United States. A US-facing integrator needs to handle these two differently.

#### Composability

- **TBILL is a walled garden by design.** Whitelist-to-whitelist transfers only. It cannot be used as collateral in a permissionless lending market because liquidators could not receive it.
- **USDO/cUSDO is the composable arm.** cUSDO exists specifically to be DeFi-compatible (non-rebasing), circulates on Curve, and is accepted by **Binance as off-exchange collateral**. Docs describe integration "across major decentralized exchanges, liquidity protocols, lending markets, and yield markets" (`https://openeden.com/news/openeden-closes-rwa-strategic-investment-round/`) but do **not** name individual lending protocols — **the specific Aave/Morpho/Euler/Pendle listings for cUSDO are UNVERIFIED.**

---

### Midas (mTBILL, mBASIS, mRE7YIELD, mEDGE and ~20 more)

#### What it is

Midas is a tokenization *platform* rather than a single-fund issuer: it wraps third-party investment strategies — run by external managers like BlackRock/Superstate, Fasanara, Hyperithm, Re7 Labs, Edge Capital, Apollo Crypto, RockawayX, M1 Capital, MembersCap and Maple/Syrup — into freely transferable ERC-20 "mTokens" issued under European offering documentation. Its differentiator against every other name in this batch is that **the token itself is permissionless once minted**: KYC gates minting and redemption at the Midas boundary, but the token transfers like any ERC-20 afterwards, which is what makes mTokens usable as DeFi collateral. Midas has drifted well beyond Treasuries — as of 2026-08-05 only one of its ~22 live products (mTBILL) is a Treasury product, and it is the third-largest by TVL.

#### Asset class(es) tokenized

Per `https://midas.app/products` (fetched 2026-08-05), the live product set and its categories:

| Token | Category | Strategy manager | TVL 2026-08-05 | APY |
|---|---|---|---|---|
| mF-ONE | Asset-Backed Credit | Fasanara | $71.57M | 10.19% |
| mGLOBAL | Asset-Backed Credit | Fasanara | $60.51M | 6.88% (Jun 1–30) |
| **mTBILL** | **Treasuries** | **Superstate / BlackRock** | **$55.49M** | **3.34%** |
| mGLO | Asset-Backed Credit | Fasanara | $40.28M | — (new) |
| mHYPER | Market Neutral Crypto | Hyperithm | $38.10M | 9.01% |
| mSL (Midas Staked Liquidity) | Liquidity | Midas | $31.00M | 4.19% |
| mM1-USD | Market Neutral Crypto | M1 Capital | $27.09M | N/A |
| mHyperBTC | Market Neutral Crypto | Hyperithm | $23.12M | 2.33% |
| mRe7ETH | Market Neutral Crypto | Re7 Labs | $9.03M | 2.24% |
| **mRe7YIELD** | Market Neutral Crypto | Re7 Labs | **$8.18M** | 8.74% |
| mAPOLLO | Market Neutral Crypto | Apollo Crypto | $8.02M | 8.79% |
| mROX | Market Neutral Crypto | RockawayX | $6.67M | 6.14% |
| **mBASIS** | **Crypto Basis Trade** | **Edge Capital** | **$5.08M** | 6.91% |
| msyrupUSDp | Market Neutral Crypto | Plasma / Edge Capital | $4.55M (of $318.38M underlying) | 3.78% |
| mMEV | Market Neutral Crypto | RockawayX | $3.36M | 6.14% |
| **mEDGE** | Market Neutral Crypto | Edge Capital | **$2.31M** | 9.06% |
| mRe7BTC | Market Neutral Crypto | Re7 Labs | $820.13K | 0.49% |
| mXRP | Market Neutral Crypto | Hyperithm | $709.61K (of $22.34M) | 2.21% |
| mHyperETH | Market Neutral Crypto | Hyperithm | $64.37K (of $19.05M) | 0.85% |
| mEVUSD | Market Neutral Crypto | Apollo Crypto | $2K (of $52.27M) | 3.12% |
| mRE | Reinsurance | MembersCap | $0.00 | — |

Additional tokens with legal documentation published but not on the products grid at time of fetch: **mBTC, mevBTC, mFARM, mRe7SOL, msyrupUSD, solmHyper** (`https://docs.midas.app/llms.txt`, fetched 2026-08-05).

So the actual asset classes are: short-dated US Treasuries (mTBILL, via a BlackRock/Superstate fund), private asset-backed credit (Fasanara — mF-ONE, mGLOBAL, mGLO), crypto delta-neutral/basis trades (the large majority of tokens), BTC/ETH/XRP/SOL-denominated market-neutral strategies, MEV strategies, and reinsurance (mRE, currently $0).

#### Mechanics

**Issuance**
- Two modes. **Instant deposit:** mTokens minted atomically at current NAV and delivered immediately. **Standard deposit:** an on-chain request is queued and settled at the NAV prevailing at settlement, "T+0 to T+X depending on the product." Time to settlement is displayed in the UI before confirmation. Source: `https://docs.midas.app/welcome/quick-guide-to-investing`.
- Accepted deposit assets: **USDC, USDT, DAI, wETH, WBTC**, varying by product.
- Midas is explicit about *why* standard deposits exist: instant issuance before funds are deployed creates cash drag that dilutes existing holders, and it would let a depositor arbitrage a NAV update by depositing immediately before and withdrawing immediately after.
- Instant-deposit capacity is finite; when the vault's instant capacity is exhausted, users must toggle to standard.

**Redemption**
- **Standard redemption: fee-free**, follows the natural settlement timeline of the underlying — "usually T+2 to T+X," and for some strategies can be "several days or weeks," with a submission window before the next NAV date. Source: `https://docs.midas.app/liquidity-and-composability/open-liquidity-architecture`.
- **Instant redemption:** immediate settlement into a stablecoin, drawn from a dedicated liquidity pool, subject to capacity, and charged a **fixed instant redemption fee**. The contract checks NAV, burns the mToken, and returns stablecoins in one transaction.
- **Internal Liquidity Sleeve:** for some products, "typically up to 10% of the total value locked" is held in a highly liquid buffer (USDC or **mTBILL**) to service instant redemptions. Because mTBILL itself has atomic redemption, other mTokens piggyback on it — which means **mTBILL's instant redemption capacity is a shared constraint across the whole product line.** Midas states plainly that this sleeve introduces cash drag on the portfolio.
- **Midas Staked Liquidity (MSL)** is the on-demand liquidity pool backing instant redemption ($31.00M as of 2026-08-05). This is what makes mTokens eligible as lending-market collateral: liquidation bots need instant convertibility.
- **Emergency powers:** Midas "may pause deposit and redemption facilities" for external security incidents, external depeg events, external bad debt events, technical failures, internal security incidents, or extreme market volatility — explicitly "even when Midas has no direct exposure to the incident." It can also declare a **"Market Disruption Event"** that pauses the valuation date and all redemptions until a precise NAV can be verified. Sources: `https://docs.midas.app/liquidity-and-composability/open-liquidity-architecture`, `https://docs.midas.app/transparency/pricing-of-the-mtoken`.
- **User-level pause:** "In extreme cases, such as suspected wallet compromises, compliance breaches, or active exploits, Midas retains the ability to pause an mToken for specific individual users." Source: `https://docs.midas.app/legal/eligibility-and-compliance`.

**Pricing / NAV**
- NAV = total value of underlying portfolio ÷ mTokens outstanding, in the product's base currency (USD, BTC, ETH or other). Cadence ranges from daily to weekly or longer by product.
- Strategy managers supply primary valuation data; Midas performs an internal cross-reference against independent sources, deducts accrued fees, and runs sanity checks. Each price update is initiated from a secured backend and **reviewed by at least two trained co-signers**; an oracle-level tolerance check blocks large deviations. Source: `https://docs.midas.app/transparency/pricing-of-the-mtoken`.
- Midas warns explicitly that launching at NAV 1.0 "does not imply any form of pegging or flooring mechanism" — mTokens can go down.
- A **Midas Attestation Engine** for independent NAV verification is "currently being rolled out and may not be available for all products yet."

**Legal issuer — two parallel structures**

Source: `https://docs.midas.app/legal/legal-structure` (fetched 2026-08-05).

1. **German Issuer Setup — Midas Software GmbH** (Germany). Products issued by this entity give holders "contractual exposure to the performance of the underlying strategy." Midas states plainly: "This structure does **not** use statutory compartmentalisation, and investors should not assume that assets are ring-fenced at issuer level in the same way as under the Luxembourg securitisation framework." Some products' offering documents provide collateral and security arrangements in favour of tokenholders; others do not.
2. **Luxembourg Securitisation Setup** — an orphan securitisation vehicle under the **Luxembourg law of 22 March 2004 on securitisation**, owned through a charitable trust with no shareholder link to other Midas entities. Each product sits in a dedicated compartment, with segregation enshrined statutorily. **The exact registered name of the Luxembourg vehicle is not published in the docs — UNVERIFIED.**

The published prospectus is the **"Midas Software GmbH Base Prospectus 2026"** (`https://docs.midas.app/resources/legal-product-documentation/mtbill`, last updated 13 days before 2026-08-05), with per-product **Final Terms** (`Midas_Final_Terms_mTBILL.pdf`, `Midas_Final_Terms_mBASIS.pdf`, `Midas_Final_Terms_mRE7YIELD.pdf`) and, for some products, a **PRIIPs-style Key Investor Document (KID)** — mRE7YIELD publishes `KID_mRe7YIELD.pdf`. Issuer financial statements (Midas Software GmbH FY2025, in German) and a cash-flow statement are published.

**What the token legally represents:** a **security token / tokenized certificate** — a debt-style claim on the issuer referencing the performance of a named strategy. rwa.xyz describes mHYPER as a "tokenized certificate" referencing the Hyperithm strategy. Under the German structure it is contractual exposure to the issuer; under the Luxembourg structure it is a claim on a ring-fenced compartment. It is **not** a fund unit and **not** direct ownership of the underlying assets.

**Regulatory approval:** both mTBILL and mBASIS received regulatory approval from **Liechtenstein's Financial Market Authority (FMA)**; the approved prospectus allows mTBILL to be offered to **retail investors across the EU with a zero minimum investment threshold** — a notable EU first (`https://www.theblock.co/post/320120/in-an-eu-first-tokenization-firm-midas-opens-mtbill-and-mbasis-tokens-to-retail-traders`). rwa.xyz confirms **mTBILL minimum investment 0 USDC** (2026-08-05).

#### Compliance / identity model

Source: `https://docs.midas.app/legal/eligibility-and-compliance` (fetched 2026-08-05).

Excluded categories, verbatim:
- **U.S. Persons** — "Midas tokens are not offered to citisens of, or residents in, the United States of America."
- **Sanctioned Jurisdictions** — countries/regions under comprehensive international sanctions.
- **Sanctioned Individuals or Entities** — anyone on global sanctions or travel-ban lists.
- **Malicious Actors** — money laundering, terrorism financing, cybercrime associations.
- **Restricted Countries** — any jurisdiction Midas deems an unacceptable legal/regulatory risk.

Enforcement is layered ("Technical Gates"):
- **Geographic filtering** — DNS-level filtering plus high-fidelity IP intelligence.
- **Wallet screening** — every interacting wallet is checked against sanctions lists and analysed for "taint," including proximity to mixers, known hacks, or fraud.
- **KYC and AML** — "depending on the risk profile of a transaction or wallet, we may require investors to provide additional information," up to government ID checks and Source-of-Wealth reviews. Note this is risk-based, not universal.
- **Market integrity monitoring** — wash trading, price distortion.
- **Professional whitelisting** — certain strategies are legally restricted to professional/institutional investors and require manual onboarding plus explicit wallet whitelisting before the smart contracts will accept interaction. mF-ONE is one such product (rwa.xyz shows **"Accredited Investor" and "Non-U.S. Investor" required**).

**Token standard: plain ERC-20, permissionless after minting.** Source: `https://docs.midas.app/liquidity-and-composability/composability` — "Once minted, an mToken is fully permissionless," freely transferable between wallets, tradable on DEXes and CEXes, and depositable as collateral in third-party protocols. The docs explicitly note: "Certain products operate on a whitelist basis, which restricts who can subscribe or redeem directly through Midas. **This does not affect the transferability of the token itself.**" This is the structural difference between Midas and OpenEden/Matrixdock. Not ERC-1400, not ERC-3643.

#### Chains deployed

From `https://docs.midas.app/resources/smart-contracts-registry` (fetched 2026-08-05), per-token:
- **mTBILL** — Ethereum, Base, Oasis, Plume, Rootstock, Etherlink
- **mBASIS** — Ethereum, Base, Plume, Etherlink
- **mBTC** — Ethereum, Rootstock
- **mEDGE** — Ethereum, Plume, 0G, Monad
- **mevBTC** — Ethereum
- **mMEV** — Ethereum, Etherlink, Plume
- **mRe7YIELD** — Ethereum, Etherlink, TAC
- **mRe7BTC** — Ethereum
- **mRe7SOL** — Katana
- **mRe7ETH** — Optimism
- **mF-ONE** — Ethereum
- **msyrupUSD / msyrupUSDp** — Ethereum
- **mAPOLLO** — Ethereum
- **mFARM** — Ethereum
- **mHYPER** — Ethereum, Plasma, Monad, Katana (with a LayerZero **OFT** on Ethereum/Monad/Katana)
- **mXRP** — XRPL EVM, BSC
- **mHyperETH** — Ethereum
- **mHyperBTC** — Ethereum, Monad, Rootstock (with OFT)
- **mEVUSD** — Ethereum, Base
- **mM1-USD** — Ethereum
- **mROX** — Ethereum
- **mGLOBAL** — Ethereum
- **mGLO** — Base, and a **Robinhood** chain deployment (mGLO token `0xFEd493F38c1aAcb4EA4e6A11F8b9287849EE0096`, oracle `0x49D9Dd1Fa6EA3709aB8A5d5f16a1cf207eb91dd0`, issuance vault `0x2A3b139EA78CC54290C672162e2b6A8c486f4791`, redemption vault swapper `0x89db0aA579F0b136A295C427e8C0D35A3dcD0a2e`). **The Robinhood chain deployment is notable and is published in Midas's own registry.**

DefiLlama TVL by chain, 2026-08-05: Ethereum $75,928,848.58 · Monad $21,949,298.91 · Hyperliquid L1 $8,467,385.18 · Arbitrum $5,219,602.54 · Plasma $3,561,301.92 · Etherlink $126,575.31 · Plume $65,528.58 · Base $47,411.97 · RSK $29,323.95 · Optimism $21,611.01 · Flare $10,118.39 · BNB $8,831.42 · Solana $4,410.70 · Linea, Katana, Unichain, Sonic, Avalanche, Ink, Mantle, TAC, Bitcoin, Celo, Sei, Berachain, 0G, Polygon, XRPL EVM, Sapphire, Scroll, Sui (all sub-$1,500). **31 chains tracked** — the widest chain footprint of any protocol in this batch.

#### TVL / AUM with dates and sources

| Source | Figure | As of |
|---|---|---|
| midas.app site header | **$581.64M** | 2026-08-05 (`https://midas.app/products`) |
| DefiLlama `midas-rwa` | **$115,443,516.75** | 2026-08-05 (`https://api.llama.fi/protocol/midas-rwa`) |
| Sum of Midas's own per-product TVL grid | **~$395M** | 2026-08-05 (`https://midas.app/products`) |

**Cross-check result — major discrepancy, ~5x between the highest and lowest figure.** Three different numbers for the same protocol on the same day:
- The **$581.64M** site header appears to be a headline aggregate that includes underlying strategy sizes rather than Midas-issued token value. Several product rows are shown in a "Midas share / total strategy" format — e.g. msyrupUSDp "$4.55M / $318.38M", mXRP "$709.61K / $22.34M", mHyperETH "$64.37K / $19.05M", mEVUSD "$2K / $52.27M". If the larger side of those pairs is being summed, the header materially overstates Midas's own book.
- The **~$395M** sum of the product grid's Midas-side numbers is the most defensible read of the site's own data.
- DefiLlama's **$115.4M** is the narrowest, counting only on-chain token value it can price on tracked chains.

Per-token cross-check against rwa.xyz (2026-08-05):
- **mTBILL** — rwa.xyz $52,292,283 vs midas.app $55.49M. Close, ~6% apart. 3,216 holders. Mgmt fee 0%, min 0 USDC, no redemption fee, "instant liquidity" for verified users with a queue of ~1–7 business days as fallback. rwa.xyz describes the underlying as a **BlackRock Treasury Bond fund**; midas.app credits **Superstate and BlackRock** as strategy managers.
- **mBASIS** — rwa.xyz **$132,228** vs midas.app **$5.08M**. **~38x discrepancy — the single worst mismatch found in this research.** rwa.xyz reports 2,153 holders across Ethereum (109,296.23 tokens) and Plume (636.79). One of the two is badly wrong; do not cite an mBASIS figure without re-verifying on-chain.
- **mHYPER** — rwa.xyz $37.6M vs midas.app $38.10M. Clean. 985 holders. **1.00% management + 20% performance + 0.50% redemption fee, $1 minimum.**
- **mF-ONE** — rwa.xyz $69.6M vs midas.app $71.57M. Clean. **Only 29 holders.** 0% management, 0% performance, **1.00% redemption fee**, accredited + non-US required. Inception 2025-06-20.
- **mRE7YIELD and mEDGE do not have retrievable rwa.xyz asset pages** — coverage gap on rwa.xyz's side, not a Midas issue. Use midas.app's $8.18M and $2.31M.

**Trajectory:** Midas is down 58% over six months ($274.6M on 2026-01-29 → $115.4M on 2026-08-05 on DefiLlama) and has been roughly flat over the last 30 days. That decline coincides with the mix shifting away from Treasuries toward market-neutral crypto strategies.

#### Feature list

- Browse ~22 products filtered by category, denomination, strategy manager, network, and integration.
- Connect a wallet; deposit USDC/USDT/DAI/wETH/WBTC; choose **Instant** or **Standard** mint.
- Choose **Instant** (fee, capacity-limited) or **Standard** (free, slower) redemption.
- Move mTokens freely — wallets, CEXes, DEXes, third-party protocols.
- Bridge mHYPER/mHyperBTC across chains via LayerZero **OFT**.
- Provide liquidity into **MSL (Midas Staked Liquidity)** — $31.00M as of 2026-08-05.
- New **Portfolio page** aggregating positions, performance and activity across every product.
- Verify NAV via the (partially rolled-out) **Midas Attestation Engine**; read published prospectus, Final Terms, KIDs and issuer financial statements.
- Request access/whitelisting for professional-investor-only strategies.

#### Fee model

Fees are per-product, disclosed in each Final Terms, and vary widely:
- **mTBILL** — 0% management, 0% subscription, 0% redemption (rwa.xyz, 2026-08-05). Midas earns nothing directly on mTBILL; it is a loss-leader / liquidity utility (it backs the Internal Liquidity Sleeve for other products).
- **mBASIS** — 0% management, **20% performance**, **0.50% instant redemption** (rwa.xyz).
- **mHYPER** — **1.00% management, 20% performance**, 0% subscription, **0.50% redemption** (rwa.xyz).
- **mF-ONE** — 0% management, 0% performance, 0% subscription, **1.00% redemption** (rwa.xyz).
- **Universal:** standard redemption is always free; instant redemption always carries a fixed fee. Fees accrued since the last price update are deducted at each NAV update.

Revenue model: performance fees on the market-neutral/basis strategies (where the alpha is), management fees on the higher-touch products, and instant-redemption fees as a liquidity charge. Midas splits economics with the external strategy managers — it is a distribution and wrapper layer, not the alpha generator.

#### Customer type and named integrations

Stated target: "institutional asset manager, a DAO treasury looking to diversify into real-world assets, a high-net-worth individual (crypto whale), or a sophisticated retail investor" (`https://docs.midas.app/legal/eligibility-and-compliance`). The EU retail prospectus for mTBILL/mBASIS with a **zero minimum** genuinely opens the retail door in the EU — unusual in this cohort.

Holder counts confirm a barbell: mTBILL 3,216 holders and mBASIS 2,153 holders (retail-shaped) versus mF-ONE 29 holders (institutional-shaped).

**Named strategy managers:** Superstate, BlackRock (mTBILL), Fasanara (mF-ONE, mGLOBAL, mGLO), Hyperithm (mHYPER, mHyperBTC, mHyperETH, mXRP), Re7 Labs (mRe7YIELD, mRe7ETH, mRe7BTC, mRe7SOL), Edge Capital (mBASIS, mEDGE, msyrupUSDp), Apollo Crypto (mAPOLLO, mEVUSD), RockawayX (mMEV, mROX), M1 Capital (mM1-USD), MembersCap (mRE), Plasma (msyrupUSDp).

**Named DeFi integrations** (from the integration badges on `https://midas.app/products`, 2026-08-05): **Morpho** (mF-ONE, mGLO, mHYPER, mM1-USD, mHyperBTC, mAPOLLO, mBASIS, mEDGE, mHyperETH), **Aave** (mGLOBAL), **Pendle** (mTBILL, mHYPER, mHyperBTC, mAPOLLO, mEDGE), **Curve** (mTBILL, mRe7YIELD, mBASIS), **Gearbox** (mTBILL, mRe7YIELD, mBASIS), **Euler** (mHYPER, mAPOLLO, mEDGE), **Strata** (mM1-USD), **Stargate** (mHyperBTC), **Lista** (mXRP). Also a **Robinhood** chain deployment for mGLO.

#### Known limitations, criticisms, incidents

- **Two-tier legal structure with materially different investor protection, and Midas says so itself.** German-issuer products are unsecured contractual exposure to Midas Software GmbH with **no statutory ring-fencing**; only the Luxembourg-compartment products get statutory segregation. An investor must read each product's offering document to know which they are buying. This is the single biggest structural caveat in the Midas stack.
- **Broad discretionary powers.** Midas can pause deposits and redemptions protocol-wide "even when Midas has no direct exposure to the incident," declare Market Disruption Events halting redemptions until NAV can be verified, and pause an mToken for individual users. Legitimate risk controls, but they are issuer discretion, not code.
- **Valuation dependency on the strategy managers.** Midas cross-checks but does not independently price; NAV originates with the external manager. The Attestation Engine intended to close this gap is still rolling out and "may not be available for all products yet."
- **Shared liquidity constraint.** The Internal Liquidity Sleeve routes other tokens' instant redemptions through mTBILL. Midas states: "instant redemption capacity for mTBILL is also subject to availability, meaning **it can constrain the instant redemption capacity of other mTokens if fully utilised.**" A stress event in one product can throttle liquidity across the platform.
- **Acknowledged cash drag** from the liquidity sleeve, disclosed as reducing APY.
- **58% TVL decline over six months** (DefiLlama, 2026-01-29 → 2026-08-05).
- **Long tail of near-dead products.** mRE at $0.00, mEVUSD at $2K, mHyperETH at $64K, mRe7BTC at $820K. Roughly half the catalogue is sub-$10M.
- **Data quality:** the ~38x mBASIS gap between rwa.xyz and midas.app, and the ~5x gap between Midas's own headline TVL and DefiLlama's, mean any Midas figure needs sourcing discipline.
- **No exploit, depeg or regulatory action against Midas was found in this research pass.** Midas publishes a "Standard Incident Response Protocol" page (`https://docs.midas.app/security/standard-incident-response-protocol`) but it returned 403 on fetch and its contents are **UNVERIFIED**. Because WebSearch quota was exhausted, this is **absence of found evidence, not a verified clean record.**

#### Composability

**The most composable protocol in this batch, deliberately.** Permissionless ERC-20 after mint; MSL exists specifically to give liquidation bots instant convertibility so mTokens qualify as premium lending collateral. Confirmed live integrations span **Morpho, Aave, Pendle, Curve, Euler, Gearbox, Strata, Stargate, Lista**, plus a Robinhood-chain deployment. Only the subscribe/redeem boundary is gated, and only for professional-investor products.

---

### Matrixdock / STBT (Matrixport) — and XAUm

#### What it is

Matrixdock is the RWA arm of **Matrixport**, the Singapore-headquartered crypto financial services group. It issues **STBT** (a rebasing, whitelist-only, accredited-investor-only ERC-20 pegged 1:1 to USD and backed by short-term US Treasuries, reverse repos and now BUIDL/USTB), **wSTBT** (the non-rebasing wrapper), **XAUm** (LBMA gold, one token = one troy ounce, KYC-only rather than accredited-only), and **XAGm** (silver). The structure's defining feature is an **orphan purpose-trust** that separates the token issuer and asset-holding entity from Matrixport's balance sheet. As of 2026-08-05, **XAUm is roughly 2.6x the size of STBT** — Matrixdock is now primarily a tokenized-metals business with a Treasury product attached.

#### Asset class(es) tokenized

- **STBT** — US Treasury Bills with **≤6 months maturity**, fully collateralized reverse repurchase agreements backed by government securities, and USD cash. Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/treasury-bill-token-stbt/faq`.
- Live reserve composition (`https://www.matrixdock.com/stbt`, fetched 2026-08-05): **U.S. T-Bills $23.26M (95.90%, <3 months)**, **USTB (Superstate) $0.51M (2.09%)**, **BUIDL (BlackRock) $0.49M (2.00%)**, **USD Cash $0.00M (0.00%)**. Total Reserves NAV **$24,427,033.46**; Total Supply **24,255,305.60 STBT**; **Total Distributed Interest since launch $6,945,149.23**; **30d Avg. APY after fees 3.46%**.
- STBT has progressively added tokenized funds to its own reserves: **Superstate USTB** (added per the 2026-04-28 announcement) and **BlackRock BUIDL** (added per the "Comprehensive Upgrade" announcement). STBT is now partly a fund-of-tokenized-funds.
- **XAUm** — 99.99% purity LBMA physical gold; 1 token = 1 troy ounce. **XAGm** — physical silver.

#### Mechanics

**Minting / redemption (current terms, effective 2026-04-28 UTC+8)**
Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/stbt-custodian-and-conversion-fee-reduction-and-settlement-optimization`.
- **Minting: T+0 (same day).** Conversion fee **USDC 0%, USDT 10 bps**.
- **Redemption: T+0 for transactions ≤$1M; T+2 for amounts exceeding $1M.** Redemption conversion fee **0% across all amounts**.
- **Custodian fee reduced from 0.35% to 0.20% p.a.** on the same date.

An earlier announcement (`.../stbt-comprehensive-upgrade-t+1-minting-t+0-redemption-and-zero-redemption-fee-or-service-fees`, no effective date given) set: T+1 minting for orders exceeding 250K; T+0 redemption within a daily quota subject to daily asset updates; custody fee 0.35% p.a.; **operational service fee temporarily waived (was 0.15% p.a.)**; **redemption fee eliminated (previously 0.1%)**. The docs FAQ still shows the older regime (T+2 standard, 0.35% custodian fee, daily quota for T+0 redemption and T+1 minting) — **the documentation set is internally inconsistent; the 2026-04-28 announcement is the most recent dated source.**

The matrixdock.com STBT page as of 2026-08-05 states: "STBT mints are processed in **T+0 days** and STBT redemptions are processed in **T+2 days** (T+0 days redemption available for **daily global limit of $1M**)."

- **Accepted stablecoin: USDC** (USDT accepted with a 10 bps conversion fee).
- **Channels:** Matrixdock webapp (`app.matrixdock.com/stbt/mint`), the **BIT App** (formerly Matrixport), or direct on-chain transfers to dedicated addresses.
- **Rebasing:** STBT distributes daily interest as additional STBT tokens to holders. wSTBT is the non-rebasing wrapper whose price appreciates instead.
- **Minimum investment: not published in the docs — UNVERIFIED.**

**Custody**
- STBT's underlying T-Bills and repo collateral are held by third-party custodians; **their identities are not publicly disclosed.** LlamaRisk flagged this explicitly: "The identities of custodians holding T-bills and reverse repo collateral remain undisclosed publicly, as do the broker-dealer details" (`https://llamarisk.com/research/archive-llamarisk-asset-risk-assessment-short-term-treasury-bill-token-stbt`).
- **Cactus Custody** — a Matrixport subsidiary — custodies the private keys associated with Matrixdock operations. This is a related-party arrangement.
- **Proof of Reserves** attested by **The Network Firm LLP**, sourcing from custodial APIs (LlamaRisk).
- **Bloomberg** terminal data drives daily NAV.
- **XAUm gold custody: Brink's Global Services Ltd.**, vaulted in Asia (`https://app.rwa.xyz/assets/XAUM`, 2026-08-05); Matrixdock announced the Brink's partnership for global RWA custody starting with gold.

**Legal issuer and structure**
- **Token-issuing entity: Prometheus Solutions Ltd.** **Asset-holding entity: Epimetheus Technologies SPC.** Both sit under an **orphan purpose trust**, structured as bankruptcy-remote SPVs and segregated from Matrixdock's balance sheet. **Appleby Global Services** acts as the trust's guardian; **Hamilton Services** oversees trustee activities. Sources: LlamaRisk risk assessment; `https://www.matrixdock.com/transparency/bankruptcy-remoteness`.
- **Jurisdiction is contested across sources.** Matrixdock published "STBT: Notice on the Continuation of Prometheus Solutions Ltd. to **BVI**" (`https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/stbt-notice-on-the-continuation-of-prometheus-solutions-ltd.-to-bvi`), indicating a re-domiciliation to the British Virgin Islands. rwa.xyz still lists Prometheus Solutions Ltd. as domiciled in **Seychelles** (2026-08-05). rwa.xyz separately lists **Matrixdock (XAUm issuer) as BVI**. Best read: originally Seychelles, continued to BVI, with rwa.xyz not yet updated — but the two live sources genuinely disagree today.
- **What the token legally represents:** 1 STBT = 1 USD net asset value of short-term US Treasuries, entitling the holder to redemption in USD-pegged digital assets net of fees. The docs frame it as a claim on the reserve pool held by Epimetheus Technologies SPC. "1 STBT trades at a 1 US Dollar equivalent of stablecoin."
- **XAUm** issued via a separate purpose trust — "The XAUm and STBT SPVs are segregated and designed to provide bankruptcy remoteness between the two products."

#### Compliance / identity model

- **STBT: KYC + Accredited Investor verification, both mandatory.** "Only whitelisted individuals and entities that have passed KYC and Accredited Investor checks can mint/hold/transfer/redeem STBT." Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/treasury-bill-token-stbt/token-features`. Matrixdock's own marketing: "STBT is exclusively tailored for Accredited Investors."
- **XAUm: KYC only, no accredited-investor requirement.** Secondary transfers of XAUm and NFT conversions are **permissionless**; only primary mint/redeem into USDC/USD fiat or physical gold requires KYC. Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/what-is-xaum`. This is why XAUm has ~52,789 holders versus STBT's 44.
- **Transfer restriction on STBT:** whitelist-to-whitelist only, including on secondary venues — the Curve STBT/3CRV pool is restricted to whitelisted wallets.
- **Token standard: ERC-20 with ERC-1400-style controller powers.** LlamaRisk: "The Controller role permits **mandatory transfers between any addresses and forced redemptions** — provisions aligned with ERC-1400 security token standards." Timelocks: 24 hours for implementation upgrades and role changes, 4 hours for interest distribution and issuance, **1 second for permission modifications**. XAUm uses **ERC-20/BEP-20 plus ERC-721/BEP-721 NFT standards** (the NFT represents allocated physical bars).
- Onboarding: sign up at `matrixdock.com/dock/sign-up` → verification at `app.matrixdock.com/verification` → whitelist wallet at `app.matrixdock.com/whitelist`. Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/get-started/onboard-with-matrixdock`.
- **Restricted jurisdiction list: not published in the docs — UNVERIFIED.** rwa.xyz notes STBT "requires U.S. accredited investor status for eligibility," implying US accredited investors are admitted.

#### Chains deployed

**STBT** — token contracts published on the matrixdock.com STBT page (2026-08-05):
- **Ethereum** — `0x530824DA86689C9C17CdC2871Ff29B058345b44a`
- **BNB Chain** — `0x88bfaaa980fab8fb57a0c9979e2abc21aa930f82`
- **Arbitrum** — `0xcc262877981abeb6f261fcae73255ebff8ddf7a5`

DefiLlama tracks STBT on **Ethereum only** ($23,541,013.45). rwa.xyz also lists **Ethereum only**. The BSC and Arbitrum deployments carry little or no tracked value.

**XAUm** — DefiLlama (2026-08-05): **BNB Chain $22,673,536.99 · Ethereum $22,186,565.25 · Sui $10,920,051.70 · Solana $6,440,337.36 · Plume $76,244.30**. rwa.xyz lists Ethereum (ERC-20), BNB Chain, Solana (token-2022), Plume (ERC-20). Matrixdock has also announced **XAUm on Stellar** (`.../announcements/xaum-launches-on-stellar-network`) — a 6th chain not yet reflected in the TVL sources.

#### TVL / AUM with dates and sources

| Product | Figure | As of | Source |
|---|---|---|---|
| STBT | **$23,541,013.45** | 2026-08-05 | `https://api.llama.fi/protocol/matrixdock-stbt` |
| STBT | **$17,310,156** | 2026-08-05 | `https://app.rwa.xyz/assets/STBT` |
| STBT (reserves NAV, issuer's own) | **$24,427,033.46** | 2026-08-05 | `https://www.matrixdock.com/stbt` |
| STBT (total supply, issuer's own) | **24,255,305.60 STBT** | 2026-08-05 | same |
| XAUm | **$62,296,735.60** | 2026-08-05 | `https://api.llama.fi/protocol/matrixdock-xaum` |
| XAUm | **$52,068,471** | 2026-08-05 | `https://app.rwa.xyz/assets/XAUM` |
| XAUm (supply/reserves, issuer's own) | 16,331.179 XAUM supply vs 16,331.184 troy oz reserves | 2026-08-05 | `https://www.matrixdock.com/transparency/underlying-assets` |

**Cross-check result — STBT: material discrepancy of $6.23M (36%).** rwa.xyz ($17.31M) is well below both DefiLlama ($23.54M) and Matrixdock's own reserves NAV ($24.43M). DefiLlama and the issuer agree to within 4%, so **rwa.xyz appears stale on this asset** — its page also carried an ambiguous "updated 30 days prior" marker.

**Cross-check result — XAUm: discrepancy of $10.2M (20%).** DefiLlama $62.30M vs rwa.xyz $52.07M. DefiLlama includes **Sui ($10.92M)**, which rwa.xyz's chain list omits — that single chain almost exactly explains the gap.

**Holders (rwa.xyz, 2026-08-05):** STBT **44 holders**. XAUm **~52,789 holders**. The 1,200x holder ratio is the clearest possible statement of who each product is for.

**Trajectory:** STBT went from $5.92M (2026-02-08) to $69.29M (2026-05-09) to $23.54M (2026-08-05) — a 12x run-up followed by a 66% drawdown in three months. XAUm has slowly declined from $81.23M (2026-02-07) to $62.30M.

#### Feature list

- Sign up, complete KYC (and Accredited Investor verification for STBT), whitelist wallet addresses.
- Mint STBT with USDC (0% conversion fee) or USDT (10 bps), T+0.
- Redeem STBT to USD-pegged stablecoins, T+0 up to $1M/day globally, T+2 above.
- Receive daily interest automatically via rebasing; wrap into **wSTBT** for non-rebasing exposure; unwrap.
- Trade STBT on the **Curve STBT/3CRV pool** (whitelisted wallets only) or via **1inch**; provide liquidity for LP rewards.
- Borrow **USDT/USDC against STBT** on **BIT** at KYC-L4.
- Mint/redeem **XAUm** (KYC only) into USDC/USD or **redeem for physical gold** (min 32.148 tokens); look up your allocated physical bars via Matrixdock's allocation tool; convert to/from an NFT representing allocated bars; swap **$10 minimum into gold via BIT Swap**; use XAUm as **collateral on CeFi and DeFi lending platforms** and earn yield on **Morpho**; **XAUm + BTC auto-invest** and **Matrixdock Smart Invest** strategies; leveraged spot gold strategy.
- Mint/redeem **XAGm** (silver).
- Monitor via the Transparency Panel, Underlying Assets page, on-chain mint/redeem transaction feed, PoR data feed contract, and a public **Dune dashboard** (`https://dune.com/matrixdock/stbt-dune-dashboard`).

#### Fee model

**STBT (current, effective 2026-04-28):**
- **Custodian fee 0.20% p.a.** (reduced from 0.35%).
- **Operational service fee: temporarily waived** (previously 0.15% p.a.).
- **Minting conversion fee: USDC 0%, USDT 10 bps.**
- **Redemption fee: 0%** (previously 0.1%).
- rwa.xyz records a **0.30% management fee** for STBT (2026-08-05) — inconsistent with the announced 0.20% custodian + waived service fee. **Discrepancy noted; the dated announcement is more authoritative.**

**XAUm (rwa.xyz, 2026-08-05):** management 0%, performance 0%, **subscription 0%**, **redemption 0.25%**. Minimum mint **$10,000**; minimum redemption **$10,000** in stablecoins or **32.148 tokens** for physical gold delivery. Matrixdock has run promotional periods with the minting fee waived and 0% USDC currency fee.

Revenue model: STBT is currently near-free to the user — custodian fee 0.20%, service fee waived, both conversion fees zero on USDC. Matrixdock appears to be running STBT as a loss-leader/retention product for the Matrixport/BIT ecosystem while monetizing XAUm through the 0.25% redemption fee and, more importantly, through order flow into the wider BIT exchange, lending and auto-invest products.

#### Customer type and named users/integrations

- **STBT: accredited investors and institutions only.** 44 holders.
- **XAUm: retail-accessible with KYC.** ~52,789 holders.
- Named integrations: **Curve** (STBT/3CRV pool), **1inch**, **BIT / Matrixport** (mint, redeem, swap, and USDT/USDC borrowing against STBT for KYC-L4 users), **Morpho** (yield on XAUm), **Zoth** (held a wSTBT vault — see incidents), **Brink's Global Services** (gold custody), **The Network Firm LLP** (PoR attestation), **Cactus Custody** (key custody, Matrixport subsidiary), **Appleby Global Services** and **Hamilton Services** (trust guardian/trustee), plus **BNB Chain** co-marketing. Matrixdock also publishes an **HKUST–Matrixdock tokenized gold report** and a **Fungible Reserve Standard (FRS) whitepaper**.

#### Known limitations, criticisms, incidents

Primary source for most of this: LlamaRisk asset risk assessment (`https://llamarisk.com/research/archive-llamarisk-asset-risk-assessment-short-term-treasury-bill-token-stbt`). Note this assessment dates from **August 2023**; some findings may have been remediated since.

**Incidents**
- **Zoth incident and forced transfer (2025).** On **2025-03-21** Zoth reported a security incident affecting one of its vaults. Zoth's wSTBT vault "was **not** affected" but was frozen precautionarily. Zoth then formally requested relocation of the tokens, and on **2025-07-03** Matrixdock executed a transfer of **2,819,088.62 wSTBT** from `0x800BaE296599D2cAB2202CF7D21De96504B5ACa8` to `0x1772b87737A0C7FB7fd3E13400022F0F30c8D020` using the STBT contract administrator's **`controllerTransfer`** function, after legal/compliance review and consultation with security experts and law enforcement. Source: `https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/notice-wstbt-transfer-on-request-from-zoth`. **This is a live demonstration that Matrixdock can and will move user tokens between addresses without the holder's key.** It was used cooperatively here; the capability is unconditional.
- **Minor depeg, 2023-03-14** — STBT traded to **$0.9931**. Source: LlamaRisk.
- **Curve integration friction, July 2023** — shortly after the STBT/3CRV pool was created, the Curve contracts needed whitelisting from Matrixdock to withdraw admin fees, exposing the operational friction of putting a permissioned asset into a permissionless protocol. Resolved.
- **Curve Vyper exploit, 2023-07-31** — the STBT/3CRV pool escaped direct impact, but LPs withdrew precautionarily and pool TVL fell significantly.
- **Asset reallocation disclosure** — Matrixdock disclosed that reallocating between T-Bills, repos and cash "may extend over several days, which could potentially affect STBT yields," citing a transfer of a T-Bill maturing 28 September into repos with a position of **10,239,000.00**. Source: `.../important-announcement-regarding-stbt-underlying-asset-handling`.

**Structural criticisms (LlamaRisk)**
- **Single service provider dependency.** Matrixdock is the sole operational manager; minting, burning, interest distribution and transfer permissions all require its active participation. "If the team ceased operations, these functions would halt and users might struggle to redeem tokens."
- **Undisclosed counterparties.** Custodians and broker-dealers are not publicly named. Matrixdock confirmed privately they are "reputable"; that is not verifiable.
- **Extraordinary controller powers** — forced transfers and forced redemptions between any addresses.
- **Promised multi-signature never implemented.** The whitepaper stated Matrixdock "will find several reputable partner institutions to manage the private keys of this function with Matrixdock in the future." As of the assessment this remained unexecuted with no announced timeline. **Whether it has since been implemented is UNVERIFIED.**
- **1-second timelock on permission modifications** — effectively no delay on the most sensitive control.
- **Bloomberg single point of failure** for daily NAV pricing.
- **Amortized cost valuation rather than mark-to-market**, which "may obscure potential deficits if treasuries require pre-maturity sale."
- **Deferred negative rebasing** — NAV declines do not immediately reflect in token supply, delaying transparency on collateral deterioration.
- **Whitelisting inhibits arbitrage.** Because only whitelisted wallets can trade on secondary markets, arbitrage competition is throttled and "depegs [may] persist longer than they would in unrestricted markets."
- **T-Bill liquidity risk** — redemptions exceeding 90% of supply in a month would force pre-maturity liquidation and crystallize losses.
- **Audits:** BlockSec and Zellic found precision loss, nonce errors and non-standard proxy patterns, all reportedly addressed; no critical vulnerabilities outstanding as of August 2023.

**Additional observations**
- **Related-party key custody.** Cactus Custody is a Matrixport subsidiary, so the "third-party" key custody is intra-group.
- **Documentation inconsistency.** The GitBook FAQ still describes the pre-2026-04-28 fee and settlement regime while the announcements page describes the current one. At least three different fee schedules are simultaneously live across Matrixdock's own surfaces plus rwa.xyz.
- **Jurisdiction ambiguity** between Seychelles (rwa.xyz) and BVI (Matrixdock's own continuation notice).
- **66% STBT drawdown** from the 2026-05-09 peak.
- **No regulatory action against Matrixdock/Matrixport was found in this research pass** — WebSearch quota exhausted, so this is absence of found evidence.

#### Composability

**STBT is a walled garden with two narrow doors.** Whitelist-only transfers mean it cannot enter permissionless lending markets. Its only DeFi venues are the **Curve STBT/3CRV pool (whitelisted wallets only)** and **1inch** routing into that pool. Lending against STBT happens off-chain at **BIT** (KYC-L4), not in DeFi. wSTBT exists as the non-rebasing wrapper but inherits the same whitelist.

**XAUm is genuinely composable** — permissionless secondary transfers, five-to-six chains, live on **Morpho** for yield, accepted as collateral on CeFi and DeFi lending platforms, and swappable on multiple secondary markets. Matrixdock's composability story is entirely on the metals side.

---

### Spiko (EUTBL, USTBL, UKTBL — plus Smart Cash and Cash & Carry)

#### What it is

Spiko is a French fintech that tokenizes **regulated EU UCITS money market funds** — not a bespoke offshore SPV, but actual AMF-authorised SICAV sub-funds whose share register is maintained on public blockchains. The Spiko T-Bills funds (USTBL, EUTBL, UKTBL) were the first tokenized funds to receive regulatory approval in the European Union. Spiko has since layered on **Smart Cash** (a UCITS fund built on a total-return swap with Amundi, branded "Spiko Euro/Dollar/Pound/Franc") and **Cash & Carry** (a professional fund running a crypto basis trade). By TVL it is the largest protocol in this batch by a factor of six, and the growth is recent and steep.

#### Asset class(es) tokenized

Three distinct product lines (`https://docs.spiko.io/documentation/product_overview/overview`, fetched 2026-08-05):

| | Spiko T-Bills | Spiko Smart Cash | Spiko Cash & Carry |
|---|---|---|---|
| Strategy | Government Treasury Bills | Total Return Swap with Tier 1 banks | Market-neutral digital assets basis trade (spot long / futures short) |
| Yield target | Risk-free rate | Risk-free rate + spread | Crypto futures carry premium |
| Currencies | EUR, USD, GBP | EUR, USD, GBP, CHF | USD, EUR |
| Liquidity on withdrawal | D | D+1 | D+2 |
| Risk level (SRI) | 1/7 | 1/7 | 2/7 |
| Fund type | **UCITS MMF** | **UCITS** | **Professional fund** |

**T-Bills funds** (`https://docs.spiko.io/documentation/product_overview/tbills/spiko_MMFs`):

| | Spiko T-Bills Dollar | Spiko T-Bills Euro | Spiko T-Bills Pound |
|---|---|---|---|
| Symbol | `USTBL` | `EUTBL` | `UKTBL` |
| Official name | Spiko US T-Bills Money Market Fund | Spiko EU T-Bills Money Market Fund | Spiko UK T-Bills Money Market Fund |
| ISIN | **FR001400ODM9** | **FR001400ODL1** | **FR0014012MN7** |
| Bloomberg | SPKUSMM | SPKEUMM | SPKUKMM |
| Benchmark | Effective Federal Funds Rate (EFFR) | Euro Short-Term Rate (€STR) | SONIA |
| Holdings | US T-Bills <6m maturity | Investment-grade Eurozone T-Bills (primarily Germany, France) <6m | UK T-Bills <6m |
| Cut-off | **11:30am Paris time** | **11:30am Paris time** | **11:30am Paris time** |

Investment mandate (`https://docs.spiko.io/documentation/product_overview/tbills/investment`): average portfolio maturity **cannot exceed 2 months**; up to **10% residual cash** to service flows. Safeguarding page adds: **WAM max 60 days, WAL max 120 days, individual security maturity max 6 months**, cash capped at 10%.

**Smart Cash** (`https://docs.spiko.io/documentation/product_overview/smart_cash/funds`) — four share classes of the **Spiko Amundi Overnight Swap Fund**: `SAFO` (USD, FR0014015LE1), `eurSAFO` (EUR, FR0014015LD3), `gbpSAFO` (GBP, FR0014015LF8), `chfSAFO` (CHF, FR0014015LG6). Benchmark = overnight rate + 0.25%. **Current performance as of 2026-07-10, net of fees: SOFR + 0.40%, €STR + 0.33%, SONIA + 0.32%, SARON + 0.19%.** Cut-off **3pm Paris time**, liquidity D+1.

**Cash & Carry** (`https://docs.spiko.io/documentation/product_overview/cash_and_carry/fund`) — **Spiko Digital Assets Cash and Carry Fund**, `SPKCC` (USD, FR0014010OM9) and `eurSPKCC` (EUR hedged, FR0014010ON7). Tracks the **SPKCARRY** index. EUR class hedges FX via forwards. Liquidity **D+2**, cut-off **11:00am Paris time**.

#### Mechanics

**Subscription**
- Each client account and share class gets a **dedicated virtual IBAN (vIBAN)**, visible in the UI and via API. Transfers to the vIBAN reconcile automatically with a real-time notification. Source: `https://docs.spiko.io/documentation/account_management/deposits_withdrawals`.
- **Payment rails: EUR** — SEPA, TARGET2, SWIFT. **GBP** — CHAPS, BACS, Faster Payments, SWIFT. **USD** — SWIFT. **CHF** — SIC, SWIFT.
- Beneficiary names differ by product/currency (e.g. USTBL/USD → "Spiko Sicav - Spiko US T-Bills Money Market Fund"; Smart Cash any currency → "Spiko Amundi"; Cash & Carry → "Spiko Digital Assets Cash and Carry Fund").
- **Minimum investment: rwa.xyz lists $1,000 for USTBL (2026-08-05). Spiko's own docs do not publish a minimum — the $1,000 figure is single-sourced.**
- Interest is **automatically reinvested**, increasing share value (accumulating, not distributing). No rebasing.

**Redemption / withdrawal**
- **Standard withdrawal** — default for all clients, timing per product (T-Bills D, Smart Cash D+1, Cash & Carry D+2), on business days.
- **Instant withdrawal (EUR only)** — for **Spiko Euro and Spiko T-Bills Euro**, via **SEPA instant credit transfer**, **available 24/7**, funds arriving within minutes, for **up to €500,000 per day**. Above that it reverts to standard. **Spiko covers the cost — free to the user.** Source: `https://docs.spiko.io/documentation/account_management/deposits_withdrawals`.
- **Withdrawal security:** bank account holder name must match the Spiko account holder (individuals) or the legal entity (corporates). Non-matching accounts are rejected; ownership verification is mandatory.
- Withdrawals carry **no charge (0%)** and require no notice.

**Custody and service providers** (`https://docs.spiko.io/documentation/product_overview/tbills/stakeholders`) — the most fully disclosed provider stack in this batch:
- **Depositary bank: CACEIS Bank** (asset servicing arm of **Crédit Agricole**), banking licence **18129**, supervised by **ACPR** and **AMF**. Holds custody of all assets and supervises fund operations.
- **Sub-custodian for US T-Bills: The Bank of New York Mellon.**
- **Correspondent bank for USD: JPMorgan Chase.**
- **Sub-custodian for UK Gilts and correspondent bank for GBP: HSBC.**
- **Fund administrator: CACEIS Fund Administration** (Crédit Agricole subsidiary) — calculates daily NAV.
- **Statutory auditor: PricewaterhouseCoopers France (PwC)**, H3C registration **66006213**.
- **Distributor and technology provider: Spiko Finance**, licensed as an investment firm by **ACPR under no. CIB 19183**, verifiable at `www.regafi.fr`. Docs state explicitly: **"Client deposits are never held by Spiko itself."**
- **Asset manager: Twenty First Capital**, an independent portfolio management company managing over **€2 billion**, under **AMF licence GP-11000029**.

**Legal issuer**
- **Spiko SICAV**, an open-ended investment company **domiciled in France**; EUTBL, USTBL and UKTBL are **sub-funds** of it. Regulated as **short-term VNAV Money Market Funds under EU law**, authorised by the **Autorité des marchés financiers (AMF)**, operating under the **UCITS Directive (2009/65/EC)**. The EU fund was created **2024-02-21** and authorised by the AMF **2024-04-05** (per Quantalys/AMF GECO records); rwa.xyz gives an EUTBL inception of **2024-05-15**.
- Smart Cash is issued as share classes of the **Spiko Amundi Overnight Swap Fund**; Cash & Carry as the **Spiko Digital Assets Cash and Carry Fund** (a professional fund, not UCITS).
- **What the token legally represents: an actual share of a regulated UCITS money market fund.** Not a certificate, not a note, not a synthetic claim. The blockchain is the share register. Spiko frames this as "leverag[ing] blockchain networks for registry management ('tokenization')." Source: `https://docs.spiko.io/documentation/tokenization/tokenization`. **This is the strongest legal wrapper in the batch.**

#### Compliance / identity model

- **Token standard: ERC-20 + ERC-1363**, with an external **PermissionManager** contract enforcing the allowlist and a separate **Redemption** and **Minter** contract set. Source code is public at `https://github.com/spiko-tech/contracts` (EVM), `https://github.com/spiko-tech/starknet-contracts` (Cairo), `https://github.com/spiko-tech/stellar-contracts` (Rust/Soroban). Source: `https://docs.spiko.io/documentation/tokenization/transfers`. **Not ERC-1400, not ERC-3643 — a custom allowlist built on standard ERC-20 + ERC-1363.**
- **Allowlisted wallets only.** "The Spiko Funds' shares can **only be held in allowlisted addresses**." Your deposit wallet is automatically allowlisted before minting; additional addresses are added via `My Profile`. Shares are then "**freely transferable between allowlisted addresses**, just like any other ERC-20 token" and are "transferable 24/7/365 globally among our clients."
- **Secondary transfers are legally binding.** "When you sign a transfer using your private key to transfer shares to another person's wallet, you permanently transfer ownership of those fund shares."
- **Admin rights retained.** "In compliance with regulations, the **Funds retain admin rights over their shares**, ensuring that your fund shares cannot be lost or stolen." Force-transfer capability, framed as a consumer protection.
- **Self-custody is optional** — clients can opt in to hold shares in their own wallet, or leave custody with Spiko with no change to the user experience.
- **Unavailable countries** (`https://docs.spiko.io/documentation/account_management/unavailable_countries`, fetched 2026-08-05) — Spiko can onboard clients from all countries **except**:
  - *Africa:* Algeria, Libya; Burkina Faso, Côte d'Ivoire, Mali, Nigeria; Kenya, Mozambique, Uganda, Somalia, Sudan, South Sudan, Tanzania, Zimbabwe; Angola, Cameroon, Central African Republic, Democratic Republic of the Congo; Namibia, South Africa
  - *Americas:* **United States**; Anguilla, Antigua and Barbuda, British Virgin Islands, Cuba, Haiti, Turks and Caicos Islands, Trinidad and Tobago, U.S. Virgin Islands; Belize, Nicaragua, Panama; Bolivia, Venezuela
  - *Asia:* North Korea; Iran, Iraq, Lebanon, Palestine, Syria, Yemen; Afghanistan, Nepal; Myanmar, Vietnam, Lao PDR
  - *Europe:* Belarus, Bulgaria, Monaco, Russia, Ukraine
  - *Oceania:* Guam, Palau, American Samoa, Vanuatu
- **US persons are excluded.** **Note a direct contradiction:** rwa.xyz's USTBL page (2026-08-05) states the fund is available "to U.S. and global retail investors." **Spiko's own documentation explicitly lists the United States as an unavailable country. Spiko's primary source governs; the rwa.xyz statement is wrong.**
- **No accredited-investor requirement** for the UCITS products — these are retail-eligible EU public funds. Cash & Carry is a professional fund and is restricted accordingly.
- **MiCA relevance:** Spiko markets its MMFs to **e-money token issuers** under MiCA Article 38, which permits up to 70% of reserves in "secure, low-risk, highly liquid instruments" (the other 30% must be bank deposits). Source: `https://docs.spiko.io/documentation/product_overview/tbills/safeguarding`.

#### Chains deployed

**Seven networks: Ethereum, Polygon PoS, Arbitrum One, Base, Etherlink, Starknet, Stellar.** Source: `https://docs.spiko.io/documentation/tokenization/transfers` and `https://docs.spiko.io/documentation/tokenization/addresses` (fetched 2026-08-05).

Selected addresses (same address reused across most EVM chains):
- **USTBL** — Ethereum/Polygon/Base/Etherlink `0xe4880249745eAc5F1eD9d8F7DF844792D560e750`; Arbitrum `0x021289588cd81dc1ac87ea91e91607eef68303f5`; Starknet `0x020ff2f6021ada9edbceaf31b96f9f67b746662a6e6b2bc9d30c0d3e290a71f6`
- **EUTBL** — Ethereum/Polygon/Base/Etherlink `0xa0769f7A8fC65e47dE93797b4e21C073c117Fc80`; Arbitrum `0xcbeb19549054cc0a6257a77736fc78c367216ce7`; Starknet `0x04f5e0de717daa6aa8de63b1bf2e8d7823ec5b21a88461b1519d9dbc956fb7f2`
- **UKTBL** — Ethereum `0xf695Df6c0f3bB45918A7A82e83348FC59517734E`; Starknet `0x0153d6e0462080bb2842109e9b64f589ef5aa06bb32b26bbdb894aca92674395`
- **SPKCC** — Ethereum `0x4f33aCf823E6eEb697180d553cE0c710124C8D59`; **eurSPKCC** — Ethereum `0x3868D4e336d14D38031cf680329d31e4712e11cC`
- **SAFO** — Ethereum `0xcbade7d9bdee88411cb6cbcbb29952b742036992`; **eurSAFO** `0x0990b149e915cb08e2143a5c6f669c907eddc8b0`; **gbpSAFO** `0xc273986a91e4bfc543610a5cb5860b7cfefb6cc0`; **chfSAFO** `0x18b5c15e5196a38a162b1787875295b76e4313fb`
- **PermissionManager** — `0x344278aff344d6fb960705dc18a4912221608472` (Ethereum/Polygon/Base/Etherlink); **RedemptionManager** — `0xDA5599f04e9b437C8394b0c2BC68B502A66ebFe8`; **Minter** — `0x5ed5a75eeed1934ea060186e35187eaa73331366` (Ethereum); **MultiATM** — `0xBD6AD96f51E8d732811587468d0E2F9EFa55f605` (Ethereum only)

DefiLlama TVL by chain, 2026-08-05: **Stellar $1,380,771,063.26 (61%) · Arbitrum $463,473,061.00 (20%) · Ethereum $187,012,273.66 (8%) · Polygon $159,675,032.38 (7%) · Base $36,223,429.49 · Starknet $33,095,355.57 · Etherlink $4,895,967.48.** **Stellar is Spiko's dominant chain by a wide margin** — an unusual and strategically notable fact.

#### TVL / AUM with dates and sources

| Metric | Figure | As of | Source |
|---|---|---|---|
| Spiko protocol total (all funds) | **$2,265,146,182.83** | 2026-08-05 | `https://api.llama.fi/protocol/spiko` |
| EUTBL | **$898,455,751** (−7.35% on 30d) | 2026-08-05 | `https://app.rwa.xyz/assets/EUTBL` |
| USTBL | **$145,519,602** | 2026-08-05 | `https://app.rwa.xyz/assets/USTBL` |
| EUTBL + USTBL | ~$1.044B | 2026-08-05 | derived |
| Historical: "almost $400m AUM after less than a year" | $400M | 2025-07-28 | `https://www.ledgerinsights.com/french-tokenized-mmf-startup-spiko-raises-22m-in-funding/` |

**Cross-check result — reconcilable but requires care.** DefiLlama's $2.265B covers **all** Spiko products; rwa.xyz's EUTBL + USTBL = **$1.044B**. The ~$1.22B remainder is UKTBL, the four Smart Cash share classes, and the two Cash & Carry classes — none of which have rwa.xyz asset pages retrieved here. **Do not present $2.265B as "tokenized Treasuries"; the T-Bills funds are roughly $1.0–1.2B of it and the rest is swap-based and basis-trade product.** This is the most important framing correction in this document.

**EUTBL detail (rwa.xyz, 2026-08-05):** NAV **$1.22/token**; **3,824 holders** (+5.03% on 30d); 7-day APY 2.21%, 30-day 2.32%; management fee 0.30%; inception 2024-05-15. Chain split: Stellar 378.5M tokens, Arbitrum 282.1M, Polygon 45.3M, Ethereum 17.8M, Base 15.5M.

**USTBL detail (rwa.xyz, 2026-08-05):** **924 holders**; 7-day APY 4.34%, 30-day 3.76%; management fee 0.30%; minimum $1,000; chains Ethereum, Stellar, Arbitrum, Polygon, Base.

**Trajectory: Spiko TVL nearly doubled in 30 days** — $1,209,695,094 on 2026-07-08 → $2,265,146,182.83 on 2026-08-05 (+87%). Over 180 days it is +139% from $946,684,468. **Note the internal divergence: EUTBL was down 7.35% over the same 30 days.** The near-doubling therefore came from the non-T-Bills products (Smart Cash and/or Cash & Carry) or from UKTBL, not from the flagship EU Treasury fund. That is a meaningful mix shift worth watching.

#### Feature list

- Open an account as an individual or legal entity; multi-user access management for corporate accounts.
- Fund via a dedicated **vIBAN** per account per share class, over SEPA/TARGET2/SWIFT/CHAPS/BACS/Faster Payments/SIC.
- Subscribe to any of nine share classes across three product lines and four currencies (USD, EUR, GBP, CHF).
- **Currency exchange** between share classes (swap orders via API).
- Withdraw with **no fee and no notice**; use **instant SEPA withdrawal 24/7 up to €500,000/day** on EUR products.
- **Opt in to self-custody** — hold fund shares in your own wallet on any of seven chains; allowlist additional addresses from `My Profile`.
- Transfer shares peer-to-peer **24/7/365** between allowlisted addresses; secondary transfers are legally binding.
- Real-time audit of fund operations; **daily fund composition data** published via the **Public API** for CRR look-through.
- Use Spiko MMFs as a **safeguarding instrument** — EMD2/PSD2 client-fund safeguarding for PSPs and EMIs, MiFID2 safeguarding for investment firms, **CRR Article 132 look-through with max 2% risk weight** for credit institutions, and MiCA Article 38 reserve assets for e-money token issuers.
- Three developer surfaces: **Public API** (funds, share classes, NAV, index values, exchange rates), **Investor API** (accounts, deposits, subscriptions, redemptions incl. **instant redemption orders**, transfers, withdrawals, portfolio, yields, accounting positions, statements), and **Distributor API** (create investors, distributor-investor contracts with configurable fees, swap orders, webhooks, invitations, bank accounts). Sandbox environments for both.
- **Spiko Embedded** — three operating models: view-only portfolio display; **distribute under Spiko's licence**; or **distribute under your own licence** with either named accounts or an omnibus account.

#### Fee model

**T-Bills** (`https://docs.spiko.io/documentation/product_overview/tbills/fees`):
- Deposits **0%**, withdrawals **0%** — all three currencies.
- **Annual fee 0.25% p.a.** for USTBL, EUTBL and UKTBL alike, accrued and deducted daily pro-rata directly from accrued interest, so displayed balances and returns are always net. "There are no hidden charges or additional costs."
- **Note a discrepancy:** rwa.xyz lists **0.30%** management for both EUTBL and USTBL (2026-08-05), and the Quantalys fund record shows "0.30% TTC max." Spiko's own current docs say **0.25%**. Most likely reading: 0.30% is the prospectus maximum, 0.25% is the fee actually charged. Cite both.

**Smart Cash** (`https://docs.spiko.io/documentation/product_overview/smart_cash/fees`):
- Deposits 0%, withdrawals 0%.
- Annual fees: **SAFO (USD) 0.23% · eurSAFO (EUR) 0.23% · gbpSAFO (GBP) 0.30% · chfSAFO (CHF) 0.15%.**

**Cash & Carry** (`https://docs.spiko.io/documentation/product_overview/cash_and_carry/fees`):
- Deposits 0%, withdrawals 0%.
- **Management fee 0.10%** (covers accounting, custodian bank, auditor).
- **MAREX note cost 1.00% p.a.** — a third-party structuring cost passed through.
- **Performance fee 25% above the risk-free rate** (SOFR for USD, €STR for EUR), charged only on outperformance. Worked example from the docs: 5% return against 2% SOFR → 25% × 3% = **0.75%**.

Revenue model: a thin, transparent management fee on the two low-risk lines (0.25% and 0.15–0.30%) monetized on scale — at $2.265B, a blended ~0.25% is roughly **$5.7M/yr of gross fee revenue**. The economics improve materially on Cash & Carry via the 25% performance fee. Spiko also monetizes distribution: the Distributor API exposes **configurable per-investor fees** that partners set and Spiko collects and reports (`update-distributor-investor-contract-fee`, `get-paid-fees`), making Spiko Embedded a B2B2C revenue line on top of the fund fees.

#### Customer type and named users/integrations

Target customers per Spiko's own materials: individuals, SMEs, startups, corporate treasuries — plus regulated financial institutions using the funds for **safeguarding** (payment service providers, e-money institutions, investment firms, credit institutions, stablecoin/EMT issuers). Ledger Insights notes Spiko targets "businesses with idle cash in both crypto and mainstream sectors," explicitly contrasting with US competitors "whose largest investors are stablecoin issuers," against a backdrop of "€25 trillion in idle cash deposits" in Europe.

Holder counts (rwa.xyz, 2026-08-05): **EUTBL 3,824 · USTBL 924.** A real, broad, non-crypto-native client base — the largest holder base of any Treasury product in this batch.

**Named institutional counterparties:** CACEIS Bank / Crédit Agricole (depositary + administrator), BNY Mellon (US T-Bill sub-custodian), JPMorgan Chase (USD correspondent), HSBC (Gilt sub-custodian, GBP correspondent), PwC France (auditor), Twenty First Capital (asset manager), **Amundi** (Smart Cash total-return-swap counterparty, product co-branded "Spiko Amundi Overnight Swap Fund" / SAFO), **MAREX** (Cash & Carry note issuer), **Arbitrum** (deployment announced via PRNewswire), **Solana** (announced deployment — see limitations), **Stellar**, **Starknet**, **Etherlink**, **Base**, **Polygon**.

**Funding:** **$22M** led by **Index Ventures**, announced **2025-07-28**, with angels including Revolut co-founder **Nikolay Storonsky**, Kyriba founder **Jean-Luc Robert**, and Wise CTO **Harsh Sinha**. AUM at the time: "nearly $400 million after less than one year." Source: `https://www.ledgerinsights.com/french-tokenized-mmf-startup-spiko-raises-22m-in-funding/`.

#### Known limitations, criticisms, incidents

- **Allowlist-only holding.** Shares can only sit in allowlisted addresses. This blocks permissionless DeFi composability outright — see below.
- **Issuer retains force-transfer/admin rights** over shares (framed as anti-loss/anti-theft protection, but it is unilateral issuer power).
- **Very broad country exclusion list** — the United States plus ~55 other jurisdictions, including several that are not obvious sanctions cases (South Africa, Namibia, Nigeria, Kenya, Tanzania, Vietnam, Nepal, Bulgaria, Monaco, Panama, Trinidad and Tobago). This materially narrows the addressable market versus a Reg S/Reg D structure.
- **Documentation/data conflicts:** the 0.25% vs 0.30% management fee, and rwa.xyz's incorrect claim that USTBL is available to US retail investors.
- **Solana deployment is announced but not evidenced.** TheStreet reported Spiko bringing its tokenized MMF to Solana, but Solana appears in neither Spiko's own address registry (which lists seven networks, no Solana) nor DefiLlama's chain breakdown. **Status UNVERIFIED.**
- **Mix drift.** The 87% 30-day TVL jump did not come from the AMF-regulated T-Bill MMFs — EUTBL actually shrank 7.35% over that window. Growth is concentrated in the swap-based Smart Cash (which carries **Amundi/Tier-1 bank counterparty risk** rather than pure sovereign risk) and/or the **professional-investor-only Cash & Carry basis trade** (SRI 2/7, D+2 liquidity, MAREX note counterparty risk, 25% performance fee). The headline "$2.265B tokenized Treasuries" framing would be materially misleading.
- **ECB attention.** The ECB published "Tokenised money market funds: new technology, familiar risks?" in its April 2026 Macroprudential Bulletin (`https://www.ecb.europa.eu/press/financial-stability-publications/macroprudential-bulletin/html/ecb.mpbu202604_04.en.html`), signalling supervisory interest in exactly this product category. **The article's specific findings were not retrieved in this pass — UNVERIFIED.**
- **No exploit, depeg, redemption gate or regulatory action against Spiko was found in this research pass.** WebSearch quota exhausted; absence of found evidence, not a verified clean record.

#### Composability

**Walled garden by design, and Spiko does not pretend otherwise.** Allowlist-only holding means no Aave, Morpho, Pendle, Euler or Curve listing is possible — a liquidation bot or an AMM pool contract cannot hold the token. There is no non-permissioned wrapper analogous to cUSDO or wSTBT.

What Spiko offers instead is **regulatory composability**: the funds slot into EMD2/PSD2 safeguarding, MiFID2 client-money rules, **CRR Article 132 look-through at a 2% max risk weight**, and **MiCA Article 38 EMT reserve assets** — with a Public API publishing daily fund composition specifically so credit institutions can implement look-through. Plus **technical composability at the distribution layer** (Spiko Embedded: three operating models, omnibus or named accounts, distribute under Spiko's licence or your own). Spiko is building for balance-sheet integration at regulated institutions, not for DeFi money legos. Given it is six times the size of anything else in this batch, that trade appears to be working.

---

### Etherfuse (Stablebonds — CETES, TESOURO, USTRY, EUROB, GILTS, KTB)

#### What it is

Etherfuse is a Mexico-based issuer of **Stablebonds**: SPL tokens on Solana (bridged to four more chains) that represent a proportional economic claim on the NAV of a segregated pool of sovereign debt held at regulated Mexican brokerages. Its distinguishing feature is **emerging-market local-currency sovereign debt** — Mexican CETES, Brazilian Tesouro, Korean KTB — which nothing else in this batch touches. Its second distinguishing feature is an unusually specific regulatory position: a **CNBV resolution finding that its tokens are not securities under Mexican law**, layered on top of **Swiss ledger-based-security registration**. Etherfuse has since pivoted its front-end toward two commercial products — **eYield** (treasury/float) and **eFX** (USD-MXN cross-border settlement) — with an on/off-ramp and swap API as the primary distribution surface. It is by far the smallest protocol in this batch and has lost ~95% of tracked TVL in six months.

#### Asset class(es) tokenized

Six sovereign bond markets (`https://etherfuse.com/products/stablebonds` and `https://app.etherfuse.com/`, both fetched 2026-08-05):

| Ticker | Country | Currency | Underlying | Yield/APY | Tokens available | NAV/unit |
|---|---|---|---|---|---|---|
| **CETES** | 🇲🇽 Mexico | MXN | Mexican government short-term bonds (Certificados de la Tesorería) | ~5.5% (site) / **5.54% APY** (app) | 4,688,812 | MX$1.17501 |
| **TESOURO** | 🇧🇷 Brazil | BRL | Brazilian government bonds | ~12.8% / **12.76%** | 219,281 | R$1.23739 |
| **USTRY** | 🇺🇸 United States | USD | US Treasury Notes | ~3.2% / **3.2%** | 256,919 | $1.07141 |
| **EUROB** | 🇪🇺 European Union | EUR | European sovereign bonds | ~1.9% / **1.92%** | 7,154 | €1.02787 |
| **GILTS** | 🇬🇧 United Kingdom | GBP | UK government gilts | ~3.5% / **3.48%** | 36,599 | £1.06399 |
| **KTB** | 🇰🇷 South Korea | KRW | Korean government bonds | ~2.5% / **2.5%** | 237,354,394 | ₩1.01163 |

App data as of the 2026-07-30 22:00 start date shown, fetched 2026-08-05. Note the legal docs list only three backing asset types — "(i) Mexican government debt (CETES); (ii) US government debt (US Treasury Notes); and (iii) UK Government liability (Gilt)" — meaning **the legal documentation has not been updated to cover TESOURO, EUROB or KTB.** Source: `https://app.etherfuse.com/legal/stablebonds-overview`.

**Critically: Stablebonds are NOT stablecoins and NOT pegged.** Etherfuse states this explicitly: "Stablebonds are fully reserve-backed on an NAV basis, but **they are not pegged to one unit of fiat currency**. For example, a CETES token may have a NAV of MXN 1.234 even though one peso equals MXN 1.00." NAV "is not guaranteed to increase" and "secondary-market price may differ from published NAV."

#### Mechanics

**Issuance / redemption**
- Four-step flow per Etherfuse's own description: browse and select a sovereign bond market → place an order via API or dashboard → Etherfuse "source[s] and settle[s] through regulated custodians on your behalf" → tokens arrive, yield accrues automatically.
- Purchase is made in **USDC**. Minimum purchase historically "the USDC equivalent of one peso" (`https://solana.com/news/case-study-etherfuse`).
- **Redemption at NAV any business day. "No lock-ups, no gates."** rwa.xyz records CETES redemption time as **instant**, redemption fee **0%**, minimum redemption **0**.
- On/off-ramp mechanics (`https://docs.etherfuse.com/overview`): quote via `POST /ramp/quote`, **quotes expire after 2 minutes**; the quote returns `exchangeRate` (post-fee), `nominalRate` (pre-fee), `feeBps`/`feeAmount`, `destinationAmount` (already net), `requiresSwap`, `expiresAt`. Three quote types: `onramp` (fiat→tokens), `offramp` (tokens→fiat), `swap` (token→token).
- **Live fiat market: Mexico only (MXN over SPEI).** Upcoming: Brazil (BRL), Korea (KRW), Argentina (ARS).
- **On/off-ramp chains: Solana, Stellar, Base, Polygon, Monad. Swap chains: Stellar and Solana only (not yet EVM). Embedded wallets: Stellar only.**
- Stellar has a first-time-wallet flow: pass `walletAddress` in the quote to enable automatic trustline setup; the quote fee then includes a one-time onboarding cost, and the order returns a `stellarClaimTransaction` (unsigned XDR) the user signs to add the trustline and claim tokens.

**Custody**
- "Every Stablebond is held by fully-regulated, insured custodians in the home country of the issuer."
- Named custodians (`https://app.etherfuse.com/legal/asset-security`): **BBVA México, Actinver Casa de Bolsa, and Kuspit Casa de Bolsa** — all Category I regulated Mexican financial institutions, "without solvency problems and not subject to special regulatory measures." Etherfuse enters brokerage agreements with them for purchase, custody, administration and deposit of securities.
- Etherfuse's marketing page also cites **BBVA, Shinhan, B3** and others (`https://etherfuse.com/`, 2026-08-05) — Shinhan for Korea, B3 for Brazil. rwa.xyz lists **B3 SA Brasil Bolsa Balcao** as TESOURO's custodian.
- **Weekly independent proof-of-reserves attestations** reconciling on-chain issuance against bank and brokerage statements.

**Legal issuers — a two-entity Mexican structure plus Swiss token law**

Source: `https://app.etherfuse.com/legal/legal-qa` and `https://app.etherfuse.com/legal/asset-security` (both fetched 2026-08-05). This is the most precisely documented legal position of any small issuer in this batch.

1. **Etherfuse Liquid Mx, S.A.P.I. de C.V. ("Etherfuse Liquid")** — the entity that obtained **CNBV Resolution P090/2024, dated 2024-04-16**. The CNBV found that the Tokens: (a) **do not constitute credit titles** under the General Law of Credit Titles and Credit Transactions; (b) **do not constitute Securities** under the Securities Market Law (SML) — "although they may share some of the characteristics of Securities, they do not comply with all the formal requirements… among which the most important are that they are not a credit title and that they are not susceptible to circulate in the markets regulated by said Law"; (c) **do not constitute Electronic Titles** under SML Article 282 / Banxico Circular 36/2020. And that the intended services "are not subject to any authorization, registration or concession in accordance with the **FinTech Law** or any other financial law." Etherfuse notes this is "a definitive administrative act," applies **only to Etherfuse Liquid**, and that AML and data-protection obligations still apply. Etherfuse claims to be "the only Mexican blockchain company with a resolution from the financial authority (CNBV) confirming that its Tokens do not require authorization, registration, or concession."
2. **Etherfuse Mx, S.A. de C.V. ("Etherfuse®")** — same business group; the customer-facing issuer. It offers the "Agreement for the Provision of Services and Commercialization of Tokens" **by reverse solicitation** — "a private and direct invitation." Incorporated under Mexican law per **public deed 46,971, dated 2023-06-07**, before **Ana de Jesús Jiménez Montañez, Public Notary 146 in Mexico City**, registered at the **RPPCDMX under folio N-2023048250, dated 2023-06-21**. Legal representative and sole director: **David James Taylor** (CEO).
3. **Swiss layer:** Stablebonds are **registered as ledger-based securities under Article 973d of the Swiss Code of Obligations**, pursuant to a **Registrierungsvereinbarung prepared by MME Legal, Zürich**, with a formal validity confirmation dated **2025-04-08** (`Etherfuse - Tokenization Under Swiss Law - Confirmation - 08.04.25.pdf`). Consequences: on-chain transfers are legally valid transfers of rights without paper or a CSD; and **Swiss DLT Act amendments to the Debt Enforcement and Bankruptcy Act (Articles 242a–242b) let holders reclaim tokens from an insolvent custodian's estate.** Swiss law governs the tokenization, form and transfer; the underlying financial assets remain governed by their own jurisdictions.

**Bankruptcy remoteness (Mexican law).** Customer funds are received by Etherfuse **"in administration" — not as Etherfuse's property.** Under **Articles 70–72 of the Ley de Concursos Mercantiles**, assets received in administration can be separated from the bankruptcy estate "even if those assets have been exchanged for other assets," via an **acción de separación** executed before any creditors are paid. Etherfuse acts as custodian under a **comisión mercantil** per the Código de Comercio and "does not take ownership of customer funds at any point." Additional protections: contractual prohibition on lending/crediting/using customer assets for anything but the specified backing assets, with **criminal liability for officers under LFPIORPI**; the right to file a **tercería excluyente de dominio** if Etherfuse's assets are judicially seized; and, on voluntary dissolution, a liquidator obligated under the Ley General de Sociedades Mercantiles to pay Stablebond holders before shareholders.

**What the token legally represents:** "each Stablebond grants the customer an **individual credit right** on the applicable NAV of the underlying securities, as recognized under the Normas de Información Financiera." The acquisition "generates the right in favor of its holder to claim: (i) the applicable NAV of the Financial Asset backing the Stablebond; as well as (ii) its accessories upon maturity." "Accessories" = the **Rewards** Etherfuse sets on the platform, sourced from the yield on the underlying. So: a credit right against Etherfuse referencing a segregated asset pool — not a fund unit, not direct bond ownership.

#### Compliance / identity model

- **KYC/KYB required.** "Etherfuse® is a socially responsible company, it carries out a process of identification and knowledge of its customers. Therefore, you will be only able to generate a profile on the platform in the event that the Company successfully verifies the data and documents provided." Two implementation paths: a hosted **KYC WebSDK** (single `/idv` launch) or a **KYC API**, with a **Sumsub shared token** integration. Business onboarding via a **KYB** flow. Sources: `https://docs.etherfuse.com/guides/onboarding`, `.../kyc-websdk`, `.../kyc-api`, `.../kyc-sumsub-shared-token`, `.../kyb`.
- **United States excluded.** The Etherfuse app displays a persistent banner: "**Etherfuse services are not available in United States**" (`https://app.etherfuse.com/`, 2026-08-05), linking to a restricted-countries section. **The full restricted-country list was not retrievable in this pass — UNVERIFIED beyond the US exclusion.**
- **Reverse solicitation is the distribution mechanism** — Etherfuse Mx offers the service "solely and exclusively by means of a direct and particular invitation addressed to you," and tokens "may represent securities in a **private offering** based on Mexico's regulatory framework." Note the tension: the CNBV found the tokens are *not* securities under the SML, while the Regulatory Status text describes them as possibly representing securities in a private offering. Both statements appear on the same page.
- **No accredited-investor requirement stated.** Retail-accessible outside restricted jurisdictions. Holder counts support this (CETES 5,139 holders).
- **Token standard: SPL on Solana**, using **Solana token extensions — specifically the interest-bearing (IB) extension** (`https://solana.com/news/case-study-etherfuse`). App asset identifiers carry an `spl-` prefix (`spl-cetes`, `spl-ustry`, `spl-gilts`, `spl-ktb`, `spl-brntn`, `spl-eurob`). **Whether a freeze authority is retained on the SPL mints is not documented — UNVERIFIED.** On Stellar, tokens require **trustlines** (an issuer-controlled gate by construction). EVM deployments (Base, Polygon, Monad) are presumably ERC-20 — **standard not explicitly documented, UNVERIFIED.**
- Regulatory frameworks cited: Mexican **LMV, LFPC, LFPDPPP, Código de Comercio, Código Civil Federal, CNPC, LIC, LRITF**; Swiss **DLT Act / CO Art. 973d**. Complaints route to **PROFECO** (Mexican consumer protection authority) — notably a consumer-protection forum, not a securities regulator.

#### Chains deployed

**Five networks: Solana, Stellar, Base, Polygon, Monad.** Sources: `https://etherfuse.com/`, `https://etherfuse.com/products/stablebonds`, `https://docs.etherfuse.com/overview` (per-chain guides for each), all fetched 2026-08-05.

DefiLlama TVL by chain, 2026-08-05: **Solana $680,758.36 · Polygon $135,077.41 · Base $104,787.17 · Monad $53,044.04 · Stellar $1.74.**

**Note the sharp conflict with rwa.xyz on chain weighting.** rwa.xyz shows USTRY as **Stellar 11,514,083.80 tokens** versus Polygon 0.25, Monad 0.05, Solana 0.00 — i.e. essentially all on Stellar. DefiLlama shows Stellar at **$1.74**. These cannot both be right. Given Etherfuse's docs describe Stellar as the only chain with embedded wallets and one of only two swap chains, rwa.xyz's Stellar-heavy picture is more plausible and **DefiLlama appears to be missing Etherfuse's Stellar balances entirely** — which would explain the whole TVL gap below.

Capability differs by chain: on/off-ramps on all five; **swaps only on Stellar and Solana**; **embedded wallets only on Stellar**.

#### TVL / AUM with dates and sources

| Metric | Figure | As of | Source |
|---|---|---|---|
| Etherfuse protocol total | **$973,668.72** | 2026-08-05 | `https://api.llama.fi/protocol/etherfuse` |
| USTRY | **$12,334,820** | 2026-08-05 | `https://app.rwa.xyz/assets/USTRY` |
| CETES | **$5,365,833** | 2026-08-05 | `https://app.rwa.xyz/assets/CETES` |
| TESOURO | **$806,984** | 2026-08-04 | `https://app.rwa.xyz/assets/TESOURO` |
| GILTS | **$82,226** | 2026-08-05 | `https://app.rwa.xyz/assets/GILTS` |
| **Sum of rwa.xyz asset pages (4 of 6 tokens)** | **~$18.59M** | 2026-08-05 | derived |

**Cross-check result — the worst discrepancy in this document: ~19x.** DefiLlama says **$973,669**; the four rwa.xyz asset pages retrieved sum to **~$18.59M** before adding EUROB and KTB. The most likely explanation is DefiLlama's missing Stellar coverage (it books Stellar at $1.74 while rwa.xyz books 11.5M USTRY tokens there). **Do not cite either figure without the caveat.** The defensible statement is "Etherfuse is somewhere between roughly $1M and $19M depending on whether Stellar balances are counted; the higher figure is better supported by the per-asset data."

Note also that DefiLlama's own history shows Etherfuse at **$18,174,383 on 2026-02-08** — very close to the rwa.xyz per-asset sum today. That is consistent with DefiLlama having *lost* an adapter (most likely the Stellar one) somewhere between February and May 2026, rather than with a genuine 95% collapse. **The apparent "-95% in six months" is probably a data artefact, not a business event.** Flagging this rather than repeating the decline as fact.

**Holders (rwa.xyz, 2026-08-05):** CETES **5,139** (largest retail base of any single asset in this batch outside xStocks), USTRY **1,968**, TESOURO **483**, GILTS **49**.

**Yields (rwa.xyz, 2026-08-05):** CETES 7d APY 4.60%, 30d 4.72%.

#### Feature list

- **Onboard** with KYC (individual) or KYB (business), via hosted WebSDK or API; Sumsub shared-token supported.
- **Buy Stablebonds with USDC** or fiat (MXN via SPEI) across six sovereign markets.
- **Onramp** (fiat → tokens), **offramp** (tokens → fiat), **swap** (token → token, Stellar and Solana only).
- **Bridge** between supported chains (`app.etherfuse.com/bridge`).
- **Redeem at NAV any business day, instantly, 0% fee, no minimum, no lock-ups or gates.**
- Accrue yield automatically; APY adjusts with market conditions.
- Use Stablebonds as **collateral**, in DeFi, or as the yield layer inside remittance/wallet products.
- **eFX**: USD-MXN conversion marketed at **1/10th the cost of banks**, instant settlement, government-backed collateral.
- **eYield**: corporate float, treasury allocation, institutional liquidity, collateral.
- **Embedded wallets** — non-custodial wallets a partner provisions and signs for programmatically (Stellar only).
- **Partner fee layer** — organizations can set an additional fee up to **500 bps** on top of the platform fee, per-quote or as an org default, tracked per order and settled offline.
- **Child organizations** created programmatically, each with its own partner-fee default.
- Signed real-time **webhooks** for orders, swaps, KYC and bank accounts; idempotency via client-generated UUIDs; pagination with date filters.
- **TypeScript and Rust SDKs**; an **MCP server** for driving the API from Claude/ChatGPT; downloadable OpenAPI spec; full sandbox at `api.sand.etherfuse.com`.
- Live dashboards, weekly proof-of-reserves, and a **Reports** page showing accrued partner fees.

#### Fee model

**Two layers.**

**1. Platform ramp fees — volume-tiered on rolling 30-day volume** (`https://docs.etherfuse.com/fees`, fetched 2026-08-05), Mexico/MXN live:

| 30-day volume (USD) | Fee |
|---|---|
| 0 – 5M | **20 bps (0.20%)** |
| 5 – 10M | **15 bps (0.15%)** |
| 10 – 50M | **10 bps (0.10%)** |
| 50 – 100M | **8 bps (0.08%)** |
| 100M+ | **5 bps (0.05%)** |

Charged on the **source amount**, in the source asset (fiat for onramps, source token for offramps and swaps). `destinationAmount` is already net. Tier applied automatically.

**2. Partner fees** — up to **500 bps (5.00%)** configurable by the integrating organization, folded into the same `feeBps`/`feeAmount` (so `platformBps = feeBps − partnerFeeBps`). Settled **on a calendar-month basis, remitted ~2 weeks after month-end**, paid in the underlying currency.

**3. Annual management fees on the bonds themselves** (rwa.xyz, 2026-08-05, per-asset): **CETES 0.50% · TESOURO 1.50% · USTRY 0.25% · GILTS 0.25%**, performance fee 0% across the board, subscription and redemption **0%**. All four carry a **variable commission structure of 0.25% to 1.5% p.a. tiered on the underlying yield** — GILTS' page spells it out as "fixed commission of 0.25% for yields below 4.5%, scaling to 1.5% for yields above 10%." That is a **yield-participation model**: the higher the sovereign yield, the larger Etherfuse's cut, which is why TESOURO (12.76% Brazilian yield) carries the 1.50% top-of-band fee and USTRY/GILTS sit at 0.25%.

Revenue model: three streams — (a) tiered ramp/swap fees on flow, (b) a yield-scaled management commission on AUM that is deliberately highest on the highest-yielding emerging-market bonds, and (c) a B2B2C take-rate architecture where partners layer up to 5% and Etherfuse collects and remits. The last of these is the real strategy: Etherfuse is selling infrastructure to fintechs, not competing for end-users.

#### Customer type and named users/integrations

Explicit target segments (`https://etherfuse.com/`): **Fintechs & Neobanks** ("embed sovereign yield and FX rails into your product"), **Remittance & Transfer Companies** ("move money across borders at 1/10th the cost"), **Corporate Treasuries** ("put idle capital to work"). Also "institutions & builders."

Retail-accessible in permitted jurisdictions; CETES had "customers from **40 different countries**" per the Solana case study, and 5,139 holders today.

**Named third parties:** custodians **BBVA México, Actinver Casa de Bolsa, Kuspit Casa de Bolsa, Shinhan, B3**; auditors **OtterSec** (Rust/Solana program audit, dated 2024-10-22) and **Highland Security**; AML audit by **BHR ENW México Group, S.C.**; legal counsel **Legal Paradox®** (Mexican FinTech/blockchain boutique, "advised more than 410 national and foreign companies," recognized by Leaders League and Chambers and Partners) and **MME Legal** (Zürich, Swiss registration agreement); Mexican authorities **CNBV, Secretaría de Economía, IMPI, PROFECO**. Advisory bench includes **Carlos Valderrama** (General Counsel Mexico), **Arturo Alvarado** (Compliance Officer) and **Aaron Brogan** (Outside General Counsel USA).

**Known DeFi integration: Falcon Finance added tokenized Mexican sovereign bills as USDf collateral** (`https://news.bitcoin.com/falcon-finance-adds-tokenized-mexican-sovereign-bills-to-diversify-usdf-collateral/`). **Date not captured in this pass — UNVERIFIED.**

Founders: **David (Dave) James Taylor** (CEO, sole director, legal representative) and **AJ Taylor** (CTO) — brothers. Team across Mexico City, the US and Europe.

#### Known limitations, criticisms, incidents

- **Smallest protocol in this batch by an order of magnitude**, on either TVL reading.
- **Severe data disagreement** (~19x) between DefiLlama and rwa.xyz, most likely from DefiLlama missing Stellar. rwa.xyz's own "legal identifier" field for Etherfuse assets is **demonstrably wrong** — it lists **"Spiko SICAV"** as USTRY's legal identifier and **"Archax Ltd"** as GILTS', while correctly naming Etherfuse for CETES and TESOURO, and gives the domicile as "United States of America" for a Mexican issuer. **Treat rwa.xyz issuer metadata for Etherfuse as unreliable.**
- **Legal documentation lags the product line.** The Stablebonds Overview names only CETES, US Treasury Notes and Gilts as backing assets; TESOURO, EUROB and KTB are live and sold but absent from the legal text.
- **Internal contradiction on securities status** — the CNBV resolution says the tokens are not securities under the SML, while the same page's Regulatory Status paragraph says they "may represent securities in a private offering." A counterparty's counsel will notice.
- **The CNBV resolution applies only to Etherfuse Liquid Mx, S.A.P.I. de C.V.**, not to the customer-facing Etherfuse Mx, S.A. de C.V. The protection is asserted to flow through group membership plus reverse solicitation. That is a structural argument, not a regulatory grant to the selling entity.
- **Reverse-solicitation distribution is inherently fragile** — it depends on the customer having initiated contact, which is difficult to sustain alongside public marketing, a public app and a partner-fee programme designed to drive volume.
- **Consumer-protection forum, not securities forum.** Disputes route to PROFECO. There is no securities regulator supervising the product and no investor-compensation scheme.
- **Only one live fiat market.** Mexico/MXN is live; Brazil, Korea and Argentina are "upcoming" with no dates. Yet Etherfuse sells Brazilian and Korean bonds today — buyers of TESOURO and KTB have no local fiat rail.
- **Capability is unevenly distributed across chains** — swaps only on Stellar and Solana, embedded wallets only on Stellar. The five-chain claim overstates functional coverage.
- **NAV can fall and is explicitly not guaranteed**; secondary price can diverge from NAV; **FX risk is fully borne by the holder** — a CETES holder earning 5.54% in MXN is long the peso, and the docs do not net that out of the marketing yield.
- **Emerging-market sovereign credit and convertibility risk** on Mexico, Brazil and Korea are the whole point of the product and are not hedged.
- **Very thin books outside CETES and USTRY** — GILTS at $82,226 across 49 holders; EUROB shows 7,154 tokens available.
- **No exploit, depeg, redemption failure or regulatory action against Etherfuse was found in this research pass.** WebSearch quota exhausted; absence of found evidence, not a verified clean record.

#### Composability

**Partially open, structurally constrained.** Etherfuse markets Stablebonds as "high-quality collateral for financial products built onchain… Sovereign-backed, composable, and redeemable at NAV," and there is at least one confirmed external integration (**Falcon Finance** accepting tokenized Mexican sovereign bills as USDf collateral). Stellar trustlines are an issuer-controlled gate by construction; whether the Solana SPL mints retain a freeze authority is undocumented. There is no Aave/Morpho/Pendle/Euler/Curve listing evidenced in this research.

The honest characterization: Etherfuse is not building for DeFi composability as its primary channel. Its distribution strategy is **embedded B2B2C via API** — onramps, offramps, swaps, embedded wallets, partner fees and child organizations, with an MCP server and SDKs — selling the yield layer into fintechs, neobanks and remittance companies rather than into money markets.

---

### Backed Finance — bTokens AND xStocks

Backed runs two distinct product lines out of the same Jersey issuer. The original **bTokens** (bIB01, bCSPX, bC3M and others) are 2023-vintage tokenized ETF trackers, now in steep decline. **xStocks**, launched 2025-06-30 with Kraken, is a tokenized US equity programme that is now the dominant tokenized-equities franchise by holders and volume and is ~90x the size of the bToken book. Both are **tracker certificates** — bearer debt instruments — not shares.

#### What it is

**Backed Finance AG** (Switzerland) structures and operates; **Backed Assets (JE) Limited** (Jersey) issues. The product in both lines is the same legal instrument: a **bearer debt instrument classified as a tracker certificate**, issued as a freely transferable ERC-20 or SPL Token-2022, fully collateralized 1:1 by the underlying security held with regulated custodians and brokers, distributed under an EU/EEA base prospectus approved by the **Liechtenstein FMA**, with the on-chain record given legal effect by the **Swiss DLT Act**. What distinguishes xStocks from bTokens is not the legal wrapper but the distribution: Kraken, Bybit, Gate, Bitget, OKX and ~100 other partners, plus a rebasing mechanism that handles dividends and splits.

#### Asset class(es) tokenized

**bTokens** — tokenized UCITS ETFs and fixed income:
- **bIB01** — tracks the **iShares $ Treasury Bond 0-1yr UCITS ETF** (short-dated US Treasuries).
- **bCSPX** — tracks the **iShares Core S&P 500 UCITS ETF (USD)** (US large-cap equity).
- **bC3M** — tracks the **Amundi ETF GOVIES 0–6 Months EUROMTS Investment Grade UCITS ETF**, targeting the **FTSE Eurozone Government Bill 0–6 Month Capped Index**; subscriptions in **EURC**.
- Other bTokens referenced in Backed's materials (bHIGH, bNIU, bERNX and similar) exist but **individual details were not verified in this pass — UNVERIFIED.**

**xStocks** — tokenized publicly traded equities and ETFs:
- Launched **2025-06-30** with ~60 tickers including AAPL, NVDA, TSLA, AMZN, MSFT, COIN, MSTR and SPY.
- **640 stocks and ETFs** as of the xstocks.com fetch on 2026-08-05; the July 2026 anniversary post says xStocks "will cross 500 listed tokenized equities, on a path to 1,000 shortly after."
- Expanding into **tokenized non-US equities**, **commodities**, **Franklin Templeton ETFs** (seven announced), **Fundrise VCX fund** (private tech company exposure), and **tokenized IPO / Pre-IPO access**.

#### Mechanics

**Issuance and redemption (xStocks)**
Source: `https://docs.xstocks.fi/docs/issuance-and-redemption` and `https://docs.xstocks.fi/docs/frequently-asked-questions` (both fetched 2026-08-05).
- **Primary market access requires onboarding with the issuer, including KYC and AML. "Once onboarded, wallet addresses must be whitelisted before interacting with the issuance or redemption infrastructure. Only whitelisted wallets may interact with the platform."**
- **Three issuance/redemption flows:** `atomic-rfq-xchange` (**xChange**), `market-flow`, and `in-kind-flow-xport` (**xPort**, the in-specie tokenization engine). Issuance and redemption can be done with **stablecoins or with the underlying equity** (in-kind, via xPort).
- **Minimum transaction size direct with the issuer: $5,000.** No minimum on secondary markets.
- **Retail users can legally redeem directly with the issuer**, subject to KYC and the $5,000 minimum — "In practice, most users access liquidity through secondary markets."
- **Primary issuance/redemption operates 24/5**, aligned with US market hours. **Secondary trading is 24/7.**
- Issuer platform features: dedicated **sweeping addresses** per product per blockchain for the market flow, **API keys**, real-time transaction status, and full interaction history. Public API reference at `https://docs.xstocks.fi/apis/openapi`.

**Corporate actions — rebasing**
- **Dividends are reinvested into additional units of the same asset**, net of applicable taxes, and reflected through a rebasing multiplier. **Holders never receive cash dividends.**
- Stock splits and reverse splits adjust balances proportionally through the same mechanism. No holder action required.
- Implementation differs by chain: **on EVM the token contract adjusts balances automatically; on Solana the raw on-chain balance stays constant and the multiplier is applied for display via the Scaled UI extension.**

**Collateral, custody and safeguarding**
- "Every xStock is fully collateralized by the corresponding underlying asset." Collateral held with **regulated custodians and brokers**, backed **asset-by-asset**, in **dedicated sub-accounts**, with **no commingling between products**. "Tokens referencing one equity are backed solely by that specific equity."
- Named custodians (rwa.xyz, 2026-08-05): **Alpaca Securities LLC** (SEC CIK 0001702580) for xStocks (TSLAx, SPYx, bCSPX); **InCore Bank AG** (LEI 529900V0KW3BY148IT37) for bIB01 and bC3M.
- **Three-party Account Control Agreement** between issuer, custodian/broker, and an **independent Security Agent**. The Security Agent has visibility over collateral accounts and "may assume control if token holders' rights, as defined in the prospectus, are not being upheld." **On issuer default the Security Agent may take control of the collateral accounts, liquidate the underlying, and distribute proceeds to token holders per the prospectus terms.**
- **Proof of reserves** published at `https://defi.xstocks.fi/proof-of-reserves`.

**Legal issuer**
- **Backed Assets (JE) Limited** — a private limited company incorporated in **Jersey** under the **Companies (Jersey) Law 1991**, Jersey companies register **no. 152608**, registered office **First Floor, La Chasse Chambers, Ten La Chasse, St Helier JE2 4UE, Jersey**. LEI **984500001AB7C6C7F577**.
- "A Jersey-based **special purpose vehicle dedicated solely to the issuance and redemption of xStocks**. The SPV maintains its own bank and collateral accounts and conducts KYC and AML procedures in accordance with Jersey law."
- **Registered with the Jersey Financial Services Commission (JFSC)** and holds the required **COBO and CGPO consents** to issue security tokens.
- Source: `https://docs.xstocks.fi/docs/product-legal-overview` (fetched 2026-08-05).

**What the token legally represents**
- "Each xStock is a **bearer debt instrument classified as a tracker certificate**. It provides economic exposure to the underlying equity. **It does not confer shareholder voting rights.** xStocks are **structured financial instruments, not direct equity ownership.**"
- "The token is the certificate. **Holding the token constitutes holding the instrument.**" The **Swiss DLT Act** establishes DLT-based records as valid evidence of title to financial instruments.
- bTokens are the same instrument type — bCSPX "represents ownership of this structured product, which Backed issues as freely-transferable ERC-20 tokens, per the Swiss DLT act."

#### Compliance / identity model

- **Prospectus regime:** for EU/EEA distribution, a **base prospectus approved by the Liechtenstein Financial Market Authority (FMA) under the EU Prospectus Regulation**, **passportable across the EEA**, enabling licensed third-party distributors to offer xStocks **to retail clients**. Each product has its own **Final Terms** published alongside. Documentation at `assets.backed.fi/legal-documentation`. Prior filings were also acknowledged in Malta (MFSA published `Backed-Assets-JE-Limited-Final-Terms-Document-dated-23-July-2024-bIB01.pdf` and the bCSPX equivalent).
- **US persons excluded.** "xStocks are not marketed, offered, or solicited in the United States, to U.S. Persons, or in any other prohibited jurisdiction." Also unavailable in the **UK, Canada and Australia** per Kraken's disclaimers. The Backed Assets site geo-blocks US visitors outright: "Backed's products are prohibited for individuals who are US citizens, US residents, or anyone who is otherwise taxable in the United States."
- **The Reg S structure, verbatim** (`https://assets.backed.fi/products`, 2026-08-05): "The securities have not been and will not be registered under the U.S. Securities Act of 1933, as amended or with any securities regulatory authority of any State or other jurisdiction of the United States and (i) may not be offered, sold or delivered within the United States to, or for the account or benefit of U.S. Persons, and (ii) **may be offered, sold or otherwise delivered at any time only to transferees that are Non-United States Persons (as defined by the U.S. Commodities Futures Trading Commission).**" **No US registration, no Form D, offshore-only.**
- The Backed Assets homepage adds that products are "restricted to **Professional Clients and Qualified Investors**; not available to US persons or UK retail clients" — which sits in tension with the FMA prospectus explicitly enabling **retail** distribution across the EEA. The distinction appears to be: retail-eligible in the EEA via licensed distributors under the passported prospectus; professional/qualified only elsewhere.
- **Jurisdictional classification risk is disclosed:** "Although xStocks are issued as securities under the frameworks of Jersey and the European Union, **other jurisdictions may classify them differently, including as crypto assets.** Licensing requirements for distribution vary accordingly."
- **Token standards: SPL Token-2022 (Solana) or ERC-20 (EVM chains).** Freely transferable on-chain like any other token. **Not ERC-1400, not ERC-3643.**
- **Two-layer permission model:** the **primary market is whitelist-gated** (KYC/AML onboarding, wallet whitelisting, $5,000 minimum); the **secondary layer is fully permissionless**. This is the same architecture as Midas and the opposite of OpenEden/Matrixdock/Spiko.

#### Chains deployed

**xStocks — "issued natively on Ethereum, Solana, Arbitrum, Mantle, TON, Ink, and other EVM-compatible networks"** (`https://docs.xstocks.fi/docs/how-xstocks-work`). xstocks.com lists **Ethereum, Solana, BNB Smart Chain, Mantle, TON, Ink** plus more coming. Per-asset chain lists from rwa.xyz (2026-08-05) show **TSLAx on seven chains** (Solana, Arbitrum, HyperEVM, Ink, Ethereum, BNB Chain, Mantle) and **SPYx on eight** (Solana, Ethereum, Arbitrum, HyperEVM, Ink, BNB Chain, Mantle, Optimism). The July 2026 anniversary post says xStocks are "embedded into **seven** blockchain ecosystems."

**The xStocks CCIP bridge (xBridge)** at `https://defi.xstocks.fi/bridge` moves xStocks between supported networks without selling and rebuying — Chainlink CCIP is the transport (Chainlink appears among Backed's partner logos).

DefiLlama xStocks TVL by chain, 2026-08-05: **Solana $369,419,159.25 · Arbitrum $3,409.67.** DefiLlama is tracking essentially only Solana.

**bTokens** — DefiLlama (2026-08-05): **Ethereum $3,497,579.39 · Gnosis/xDai $500,496.51 · Base $35,625.56 · Avalanche $12,185.22 · Polygon $3,092.14 · Arbitrum $1,031.93 · Fantom $0 · BNB $0.** rwa.xyz confirms bIB01 across **Arbitrum, Ethereum, Avalanche C-Chain, Base, Polygon and Gnosis**, and bCSPX across **Ethereum, Avalanche, Arbitrum, Polygon and Gnosis**.

#### TVL / AUM with dates and sources

| Product | Figure | As of | Source |
|---|---|---|---|
| xStocks (protocol) | **$369,422,568.93** | 2026-08-05 | `https://api.llama.fi/protocol/xstocks` |
| TSLAx | **$44,436,426** (NAV $322/token) | 2026-08-05 | `https://app.rwa.xyz/assets/TSLAX` |
| SPYx | **$39.2M** | 2026-08-05 | `https://app.rwa.xyz/assets/SPYX` |
| BackedFi bTokens (protocol) | **$4,050,010.74** | 2026-08-05 | `https://api.llama.fi/protocol/backedfi` |
| bC3M | **$9,968,704** | 2026-08-05 | `https://app.rwa.xyz/assets/bC3M` |
| bCSPX | **$5,102,127** | 2026-08-05 | `https://app.rwa.xyz/assets/bCSPX` |
| bIB01 | **$1,694,491** | 2026-08-05 | `https://app.rwa.xyz/assets/bIB01` |

**Cross-check result — bTokens: severe discrepancy.** DefiLlama's `backedfi` protocol total is **$4.05M**, but three individual bToken pages on rwa.xyz sum to **$16.77M** — four times DefiLlama's figure for the whole protocol, from just three tokens. DefiLlama's bToken adapter appears to be under-counting (bC3M alone at $9.97M exceeds DefiLlama's entire protocol total). **Use rwa.xyz per-asset figures for bTokens.**

**Cross-check result — xStocks: DefiLlama's $369.4M is broadly consistent** with the per-asset scale (TSLAx $44.4M + SPYx $39.2M = $83.6M from just two of 640 tickers), but note DefiLlama books it almost entirely on Solana while rwa.xyz shows 7–8 chains per asset. The total is probably right; the chain attribution is not.

**Holders (rwa.xyz, 2026-08-05) — the sharpest contrast in this document:**
- **TSLAx: 32,337 holders** (5,303 active addresses in the trailing 30 days)
- **SPYx: 27,284 holders**
- **bCSPX: 715 holders**
- **bIB01: 129 holders**
- **bC3M: 3 holders**

**Volume and scale claims (Backed's own, dated):**
- **$20B+ cumulative CEX+DEX trading volume** since June 2025 launch, as of **2026-02-17** (Dune) — `https://xstocks.fi/us/news/setting-the-record-straight-real-adoption-of-tokenized-stocks`
- **$35B+ total transaction volume, including $12.5B traded on-chain; ~200,000 holders; 100+ partners; 7 blockchain ecosystems**, as of **2026-07-02** — `https://xstocks.fi/us/news/one-year-of-xstocks-the-tokenized-equities-framework-that-made-a-market`
- **"640 Stocks and ETFs" and "over $35 billion" total transaction volume** on xstocks.com as of 2026-08-05
- **7 of the top 10 tokenized stocks by 24h volume** (CoinMarketCap) and **the top 8 tokenized stocks by unique holders, plus 68% of the top 25 by unique holders** (RWA.xyz), as of 2026-02-17
- **8 of the 15 largest tokenized stocks by market cap** are Payward-issued, per CoinGecko as of **2026-07-01**
- Earlier milestone: **$300M in onchain volume** by **2025-07-23** (CoinDesk)

**Trajectory:** xStocks +124% over 180 days ($164.99M on 2026-02-07 → $369.42M), but **down 12% from the 2026-05-08 peak of $418.08M**. bTokens −68% over 180 days ($12.53M → $4.05M on DefiLlama).

#### Feature list

**As an end user (secondary market, no KYC with Backed):**
- Buy/sell 640 tokenized stocks and ETFs **24/7** on Kraken, Bybit, Gate.io, Bitget, OKX, VALR, Luno, BitMart, LBank, Bitso, and others.
- Hold in **Phantom, Solflare, Trust Wallet, OKX Web3 Wallet, Zerion, Bitget Wallet (90M self-custodial users), Wallet V**.
- Trade/swap on **Jupiter, Orca, Raydium**; lend and borrow on **Kamino** and **Morpho** (Morpho with institutional-grade liquidity provided by **Flowdesk**).
- **Bridge across chains** via the CCIP-based **xBridge** without selling and rebuying.
- Receive dividends automatically as **reinvested additional units** via rebasing; splits handled automatically.
- Trade **during weekends, holidays and overnight** — Backed argues weekend xStocks pricing is "an early signal for where the underlying equities are likely to open on Monday."
- **Purchases as small as $1** on secondary venues.
- **xPoints** loyalty programme.
- **Tokenized IPO / Pre-IPO access** for retail investors globally (price exposure only; allocation may be full, partial or none, and unallocated funds are returned).

**As a direct/institutional client:**
- Onboard with KYC/AML, get wallets whitelisted, access the issuer platform.
- Issue/redeem via **xChange** (atomic RFQ), **market flow** (sweeping addresses per product per chain), or **xPort** (in-kind/in-specie, delivering or receiving the actual underlying shares).
- $5,000 minimum; 24/5 operation; API keys, real-time transaction status, full interaction history; public OpenAPI spec.
- Institutional execution via **Talos**, **CoinRoutes**, and Kraken's forthcoming **RFQ** offering.
- Verify collateral through the public **proof-of-reserves** portal.

#### Fee model

**xStocks** (rwa.xyz TSLAx and SPYx pages, 2026-08-05):
- **Management fee 0%. Performance fee 0%.**
- **Subscription fee 0.50% of market price, minimum USD 100.**
- **Redemption fee 0.50% of market price, minimum USD 100.**
- **Minimum investment $5,000.**

**bTokens** (rwa.xyz, 2026-08-05):
- **bIB01** — management **0.25%**, performance 0%, subscription **0.20%**, redemption **0.20%**, minimum **5,000 USDC**.
- **bCSPX** — management **0%**, performance 0%, subscription **0.20%**, redemption **0.20%**, minimum **5,000 USDC**.
- **bC3M** — management **0%**, performance 0%, subscription **0.20%**, redemption **0.20%**.

Revenue model: **primary-market spread, not AUM fees.** Backed earns 0.50% in and 0.50% out on xStocks (100 bps round-trip, floored at $200) from market makers and institutions doing creation/redemption, and 0.20%/0.20% on bTokens. It takes **zero management fee on the equity products** — the dividend is reinvested net of tax rather than skimmed. This is a **creation/redemption-fee model like an ETF authorised participant arrangement**, which is why volume (~$35B) matters far more to Backed's economics than TVL (~$369M). Distribution partners (Kraken/Payward, Bybit, etc.) monetize separately on their own spreads and trading fees.

#### Customer type and named users/integrations

**Two entirely different customer bases.** bTokens are institutional and near-dormant (bC3M has **3 holders**, bIB01 has **129**). xStocks are mass retail via exchanges — **TSLAx alone has 32,337 holders**, and ~200,000 holders across the programme as of 2026-07-02.

**Named exchanges and platforms:** **Kraken** (launch partner; offered via **Payward Digital Solutions Ltd. ("PDSL")**, licensed to conduct digital asset business by the **Bermuda Monetary Authority**), **Bybit**, **Gate.io**, **Bitget**, **OKX**, **VALR**, **Luno** (South Africa), **BitMart**, **LBank**, **Bitso** (Latin America), **360x**, **Alchemy Pay**, **Alpaca**.

**Named wallets:** Phantom, Solflare, Trust Wallet, OKX Web3 Wallet, Zerion, Bitget Wallet, Wallet V.

**Named DeFi protocols:** **Morpho** (lending, liquidity by **Flowdesk**), **Kamino** (lending market), **Orca**, **Raydium**, **Jupiter** (aggregator).

**Named institutions:** **Nasdaq** (xStocks to power Nasdaq's "gateway connecting permissioned and permissionless tokenized equities markets"), **Franklin Templeton** (seven ETFs to be tokenized), **Deutsche Börse Group**, **Fundrise** (VCX fund tokenization), **State Street** (SPY issuer), **Chainlink** (CCIP bridge), **Solana**, **Talos**, **CoinRoutes**, **Alpaca Securities LLC** (broker/custodian), **InCore Bank AG** (bToken custodian).

**Important structural note:** by the 2026-07-02 anniversary post, Backed describes the franchise as increasingly **Payward-issued** — "8 of the 15 largest tokenized stocks are issued by Payward" and "Through Payward, xStocks established partnerships with Nasdaq, Franklin Templeton, Deutsche Börse Group and others." Kraken's parent has moved from distributor to co-issuer. The current legal formula is: **"xStocks are issued by Backed Assets (JE) Limited (a Jersey private limited company) and offered to eligible Kraken customers via Payward Digital Solutions Ltd. ('PDSL'), a company licensed to conduct digital asset business by the Bermuda Monetary Authority."** Anyone modelling counterparty risk needs both entities.

Corroborating this shift: **`docs.backed.fi` now 301-redirects to `docs.xstocks.fi`** (verified 2026-08-05). The standalone bToken documentation site no longer exists — Backed has consolidated its entire documentation estate under the xStocks brand. That, plus the 68% bToken TVL decline, indicates the original bToken line is being wound down in practice if not formally.

#### Known limitations, criticisms, incidents

**The shareholder-rights criticism — the central one, and Backed concedes the substance.**
- xStocks "**do not convey shareholder rights, such as voting rights**" (`https://docs.xstocks.fi/docs/frequently-asked-questions`). The Product Legal Overview: "It provides economic exposure to the underlying equity. **It does not confer shareholder voting rights.** xStocks are **structured financial instruments, not direct equity ownership.**"
- Holders have **no legal claim to the underlying company shares** and **no claim on residual assets in the event of the underlying company's liquidation**. Their claim runs against Backed Assets (JE) Limited and the collateral pool, not against Tesla or Apple.
- **No cash dividends.** Dividends are compulsorily reinvested into additional units, net of applicable taxes. A holder cannot elect to take income. The tax treatment of that forced reinvestment is the holder's problem, in whatever jurisdiction they sit.
- Commentators have compared the instrument to **European CFDs** — synthetic price exposure without ownership. See `https://www.pionex.com/blog/do-you-own-the-stock-xstocks-ondo-rights/` and `https://www.panewslab.com/en/articles/dmdphr1h`.
- Backed's own anniversary post effectively concedes the gap, describing the roadmap as "systematically **closing the gap between what tokenized equity ownership delivers and what traditional shareholders have always taken for granted**."

**Other limitations and criticisms**
- **Issuer credit risk is real and structural.** This is a bearer debt instrument. The mitigation is the three-party Account Control Agreement and the Security Agent — good design, but on default a holder's recovery depends on the Security Agent liquidating collateral and distributing per prospectus terms, not on owning a share.
- **Liquidity has been a persistent criticism**, particularly on weekends. Backed published `upgrading-xstocks-markets-with-deeper-onchain-liquidity` (contents 403 on fetch — **UNVERIFIED**) and Kraken is "rolling out 24/7 liquidity on a significantly expanded set of assets, marking one of the most meaningful infrastructure unlocks in xStocks' history" — an implicit admission that liquidity was inadequate.
- **Backed publicly disputes the TVL framing.** Its 2026-02-17 post argues "TVL can describe parked capital, but it does not capture whether tokenized stocks are actually being used" and that leadership should be measured on unique holders, repeat trading and multi-venue flow. Whatever one makes of the argument, it is a signal that a competitor was beating Backed on the TVL metric and Backed chose to contest the metric.
- **Primary market is genuinely gated** — KYC/AML plus wallet whitelisting plus a **$5,000 minimum**. Retail redemption is "legally permitted" but practically routed to secondary markets, so retail depends on exchange liquidity and secondary price rather than a redemption backstop.
- **Primary market runs 24/5 while secondary runs 24/7.** During the ~63 weekly hours when creation/redemption is closed, the arbitrage mechanism that keeps token price near NAV is unavailable. Backed reframes this as a feature ("weekend pricing offers an early signal"), but the mechanical consequence is unconstrained basis risk during closed hours.
- **Not registered with any securities regulator anywhere.** The Kraken disclaimer is explicit: "**xStocks are not nor will be registered with any local securities regulators.**" The Liechtenstein FMA approves the prospectus for distribution; that is not registration of the security.
- **Geographic exclusions:** United States, United Kingdom, Canada, Australia, plus other prohibited jurisdictions. Backed's own site geo-blocks US visitors.
- **Classification risk disclosed by the issuer** — other jurisdictions may treat xStocks as crypto assets rather than securities, with different licensing consequences for distributors.
- **Documentation/eligibility inconsistency** — the Backed Assets site says "Professional Clients and Qualified Investors," while the FMA-passported prospectus explicitly enables retail distribution through licensed distributors.
- **bTokens are in structural decline** — 68% TVL fall over 180 days, bC3M down to **3 holders**, and the entire `docs.backed.fi` documentation site now redirecting to xStocks.
- **xStocks is 12% below its 2026-05-08 peak** despite the strong 180-day number.
- **Concentration on a single distributor.** Kraken/Payward is launch partner, primary distributor, increasingly co-issuer, and the counterparty behind the Nasdaq/Franklin Templeton/Deutsche Börse relationships. That is a large single point of dependence.
- **No exploit, depeg, collateral shortfall or regulatory enforcement action against Backed was found in this research pass.** WebSearch quota was exhausted before an adversarial sweep could be completed; **absence of found evidence, not a verified clean record.** Specifically **UNVERIFIED**: whether any xStock has materially depegged from its underlying during closed primary-market hours.

#### Composability

**The most composable product in this batch on the secondary layer, and the clearest two-tier design.**
- **Primary market: whitelist-gated** (KYC/AML + wallet whitelisting + $5,000 minimum).
- **Secondary market: fully permissionless.** Standard **SPL Token-2022** and **ERC-20** tokens, freely transferable, "compatible with wallets, exchanges, and DeFi protocols," fractional by design.
- **Confirmed DeFi integrations: Morpho** (lending, with institutional liquidity from Flowdesk), **Kamino** (lending market — Backed published a dedicated case study, `how-kamino-turned-xstocks-into-a-lending-market`), **Orca**, **Raydium**, **Jupiter**.
- **Cross-chain via Chainlink CCIP** (xBridge) across 7–8 networks without unwinding the position.
- **No Aave, Pendle, Euler or Curve listing for xStocks was evidenced in this research — UNVERIFIED.**
- Backed's stated strategy is explicitly anti-walled-garden: "Tokenized equity markets don't grow by concentrating assets, they grow by **circulating** them… There's a difference between assets that are minted and retained within a narrow ecosystem — and assets that function as open market instruments." The **$12.5B of on-chain volume out of $35B total** (2026-07-02) is the strongest composability evidence in this document.

---

### 6.8 Discrepancy register for this category

Every material conflict found between sources, all as of 2026-08-05 unless noted. Anyone using these numbers should read this section first.

| # | Item | Source A | Source B | Gap | Assessment |
|---|---|---|---|---|---|
| 1 | **Etherfuse total** | DefiLlama $973,669 | rwa.xyz per-asset sum ~$18.59M (4 of 6 tokens) | **~19x** | DefiLlama books Stellar at $1.74 while rwa.xyz shows 11.5M USTRY tokens on Stellar. DefiLlama appears to have lost its Stellar adapter. The apparent "−95% in 6 months" is likely a data artefact. |
| 2 | **Midas mBASIS** | rwa.xyz $132,228 | midas.app $5.08M | **~38x** | Unresolved. Do not cite without on-chain re-verification. |
| 3 | **Midas total** | midas.app header $581.64M | DefiLlama $115.44M | **~5x** | midas.app's header appears to aggregate underlying strategy sizes, not Midas-issued token value. Sum of Midas's own per-product grid ≈ $395M. Three different numbers, same day, same protocol. |
| 4 | **Backed bTokens** | DefiLlama protocol $4.05M | rwa.xyz 3 assets sum $16.77M | **~4x** | bC3M alone ($9.97M) exceeds DefiLlama's whole-protocol figure. Use rwa.xyz per-asset. |
| 5 | **Matrixdock STBT** | DefiLlama $23.54M / issuer NAV $24.43M | rwa.xyz $17.31M | **36%** | DefiLlama and the issuer agree within 4%. rwa.xyz appears stale. |
| 6 | **Matrixdock XAUm** | DefiLlama $62.30M | rwa.xyz $52.07M | **20%** | Gap ≈ Sui ($10.92M), which rwa.xyz omits from its chain list. |
| 7 | **OpenEden USDO** | DefiLlama $24.84M (XRPL-heavy) | rwa.xyz $19.79M (Ethereum-heavy) | **25%** | Different chain sets; at least one mis-attributes chains. |
| 8 | **OpenEden USDO (marketing)** | Phemex article "over $277M USDO TVL" | Both live sources ~$20–25M | **~12x** | Marketing figure is stale or wrong. DefiLlama history never shows USDO above ~$80M. |
| 9 | **Spiko US availability** | rwa.xyz USTBL: "available to U.S. and global retail investors" | Spiko docs: United States listed as unavailable country | Direct contradiction | **Spiko's primary source governs. rwa.xyz is wrong.** |
| 10 | **Spiko management fee** | Spiko docs 0.25% p.a. | rwa.xyz 0.30%; Quantalys "0.30% TTC max" | 5 bps | Likely prospectus maximum (0.30%) vs fee actually charged (0.25%). |
| 11 | **Spiko headline TVL composition** | DefiLlama all-Spiko $2.265B | EUTBL + USTBL = $1.044B | ~$1.22B unattributed | The remainder is UKTBL, Smart Cash (swap-based) and Cash & Carry (basis trade). **Do not call $2.265B "tokenized Treasuries."** |
| 12 | **Matrixdock STBT fees** | 2026-04-28 announcement: 0.20% custodian, service fee waived | rwa.xyz 0.30% management; GitBook FAQ 0.35% | Three live values | The dated announcement is most authoritative. Matrixdock's own docs are internally inconsistent. |
| 13 | **Matrixdock issuer domicile** | Matrixdock announcement: continuation to **BVI** | rwa.xyz: **Seychelles** | Direct conflict | Likely Seychelles → BVI with rwa.xyz not updated. |
| 14 | **rwa.xyz Etherfuse issuer metadata** | "Spiko SICAV" as USTRY legal identifier; "Archax Ltd" for GILTS; domicile "United States" | Etherfuse Mx, S.A. de C.V., Mexico | Demonstrably wrong | **Treat rwa.xyz issuer metadata for Etherfuse as unreliable.** |
| 15 | **OpenEden chain coverage** | Docs contract registry: TBILL on Ethereum/BNB/Arbitrum; USDO on Ethereum/Base/BNB/Kaia | DefiLlama + rwa.xyz also show TBILL on Solana + XRPL; USDO on XRPL + Polygon | Docs lag deployments | Contract registry is not current. |
| 16 | **Spiko Solana** | TheStreet reported a Solana deployment | Absent from Spiko's own 7-chain address registry and from DefiLlama | Unconfirmed | **UNVERIFIED.** |
| 17 | **Etherfuse legal docs coverage** | Legal overview names only CETES, US Treasury Notes, Gilts | Six products sold live (adds TESOURO, EUROB, KTB) | 3 products undocumented | Legal documentation lags the product line. |
| 18 | **Backed eligibility** | Backed Assets site: "Professional Clients and Qualified Investors" | FMA prospectus enables **retail** distribution across EEA | Apparent conflict | Likely retail-eligible in EEA via licensed distributors; professional/qualified elsewhere. |

### 6.9 Unverified items for this category

- Midas: **exact registered name of the Luxembourg securitisation vehicle**.
- Midas: contents of the **Standard Incident Response Protocol** page (403 on fetch); any past incident record.
- Matrixdock: **STBT minimum investment**; **restricted jurisdiction list**; whether the promised **multi-signature** transition of the controller key was ever implemented.
- Matrixdock: current **XAUm/XAGm underlying-asset attestation documents** (transparency table returned "No results" on fetch).
- Etherfuse: **full restricted-country list** beyond the US exclusion; **freeze-authority status of the Solana SPL mints**; **token standard on Base/Polygon/Monad**; **date of the Falcon Finance USDf collateral integration**; **EUROB and KTB AUM**.
- Backed: **individual details for bHIGH, bNIU, bERNX and other bTokens beyond bIB01/bCSPX/bC3M**; contents of `upgrading-xstocks-markets-with-deeper-onchain-liquidity` and `defi.xstocks.fi/proof-of-reserves` (both 403); **whether any xStock has materially depegged during closed primary-market hours**; **Aave/Pendle/Euler/Curve listings for xStocks**.
- OpenEden: **TBILL subscription cut-off times**; **specific lending protocols accepting cUSDO** beyond Binance off-exchange collateral and Curve.
- Spiko: **published minimum investment** in Spiko's own docs (the $1,000 USTBL figure is single-sourced to rwa.xyz); **findings of the ECB April 2026 Macroprudential Bulletin article on tokenised MMFs**.
- **All six protocols: adversarial press/incident sweep is incomplete.** The WebSearch budget (200 calls) was exhausted partway through this research. Where a section says "no incident found," that means **no evidence was found in this pass**, not that a clean record has been verified.

---

### Addendum A — ATH / drawdown analysis, on-chain token-standard verification, and corrections

*Appended 2026-08-05 in a second research pass. This addendum (a) supplies the all-time-high and %-from-ATH analysis that the body of the document did not contain, (b) verifies every protocol's token standard against **deployed contract source code and live on-chain state** rather than documentation claims, (c) audits the DefiLlama time series for data artefacts, and (d) corrects two errors in the body above. All figures computed directly from the full DefiLlama historical series (`https://api.llama.fi/protocol/<slug>`, pulled 2026-08-05) unless otherwise sourced.*

### A1. All-time high, ATH date, and % from ATH — all ten tracked entities

Computed by taking the maximum of `tvl[].totalLiquidityUSD` over each protocol's complete DefiLlama history and comparing to the 2026-08-05 value.

| Protocol | slug | TVL 2026-08-05 | ATH | ATH date | Days since ATH | **% from ATH** | First tracked | First value |
|---|---|---|---|---|---|---|---|---|
| **Spiko (all funds)** | `spiko` | $2,265,146,182 | $2,265,146,182 | **2026-08-05** | 0 | **at ATH (0.00%)** | 2024-08-13 | $28,756,954 |
| **xStocks** | `xstocks` | $369,422,568 | $582,032,537 | **2026-06-25** | 41 | **−36.53%** | 2025-07-01 | $0 |
| **OpenEden TBILL** | `openeden-tbill` | $255,532,126 | $292,030,607 | **2025-08-23** | 347 | **−12.50%** | 2023-03-28 | $10,009 |
| **Midas RWA** | `midas-rwa` | $115,443,516 | $927,760,481 | **2025-10-27** | 282 | **−87.56% as reported — but see A4: not like-for-like. Consistent-basis figure is −60.9%** | 2024-07-12 | $4,080,526 |
| **MatrixDock XAUm** | `matrixdock-xaum` | $62,296,735 | $86,898,877 | **2026-03-02** | 156 | **−28.31%** | 2025-06-19 | $42,280,302 |
| **OpenEden USDO** | `openeden-usdo` | $24,841,353 | $298,939,928 | **2025-07-16** | 385 | **−91.69%** | 2025-04-04 | $59,678,530 |
| **MatrixDock STBT** | `matrixdock-stbt` | $23,541,013 | $164,907,168 | **2026-03-24** | 134 | **−85.72%** | 2023-04-11 | $65,319,140 |
| **BackedFi (bTokens)** | `backedfi` | $4,050,010 | $48,333,524 | **2023-12-01** | 978 | **−91.62%** | 2023-09-09 | $46,384,236 |
| **Etherfuse** | `etherfuse` | $973,668 | $19,361,100 | **2026-01-03** | 214 | **−94.97%** | 2025-11-13 | $25,155 |
| **OpenEden PRISM** | `openeden-prism` | $570,927 | $5,805,733 | **2026-04-16** | 111 | **−90.17%** | 2026-04-16 | $5,805,733 |

**The headline read: only one of the six protocols is anywhere near its peak.** Spiko is at its ATH (set today — see the caveat in A3). OpenEden TBILL is the only other one within 15% of its high. Everything else is 28–95% below peak, and **five of ten entities are down more than 85%**. Midas, USDO, STBT, bTokens, Etherfuse and PRISM have each lost the large majority of their tracked value. This is a sector in drawdown, and any framing of these protocols as "growing challengers" has to be reconciled against that.

Note also that **BackedFi's bToken ATH is 2023-12-01 — 978 days ago.** The original bToken product line peaked more than two and a half years ago and never recovered; Backed's entire growth story since is xStocks, a different product with a materially different token design.

### A2. Correction to the body — OpenEden USDO's peak

> The body of this document states, in the TVL section and in discrepancy-register row 8: *"DefiLlama's own history shows USDO peaking around $80.15M on 2026-02-07 and declining steadily since — it has never been near $277M in the tracked window."*

**That is wrong.** The full DefiLlama series for `openeden-usdo` shows:

| Date | USDO TVL |
|---|---|
| 2025-04-04 (first tracked) | $59,678,530 |
| **2025-07-16 (ATH)** | **$298,939,928** |
| 2025-07-30 | $260,384,352 |
| 2025-07-31 | $216,101,787 (−17.0% in one day) |
| 2025-11-20 | $181,675,151 |
| 2025-11-21 | $139,149,526 (−23.4% in one day) |
| 2025-11-25 | $67,167,329 (−37.0% in one day) |
| 2026-02-07 | $80,151,845 |
| 2026-08-05 | $24,841,353 |

$80.15M on 2026-02-07 is a mid-decline waypoint, **not** the peak. USDO peaked at **$298,939,928 on 2025-07-16** and is now **−91.69%** from that. Consequently the third-party marketing claim of *"over $277 million in USDO TVL"* is **not** off by ~12x — it is a **stale but historically accurate** figure, consistent with USDO's level in July 2025. Discrepancy-register row 8 should be read as "stale marketing figure quoting a July-2025 peak," not "wrong by an order of magnitude."

Source: `https://api.llama.fi/protocol/openeden-usdo` (full `tvl[]` series, pulled 2026-08-05).

**The decline profile is also informative.** USDO lost value in three discrete steps — 2025-07-31 (−17.0%), 2025-11-21 (−23.4%) and 2025-11-25 (−37.0%) — not by gradual attrition. The November 2025 steps sit squarely in the same window as the broader on-chain credit stress of that month. Whether USDO was directly affected or simply saw large holders de-risk is **UNVERIFIED**.

### A3. Correction to the body — what actually happened to Spiko on 2026-07-24

The body attributes Spiko's +87% 30-day move to organic "mix drift" toward Smart Cash and Cash & Carry. **The mechanism is more specific than that, and it materially changes how the $2.265B should be read.**

**Spiko's TVL did not grow 87% over 30 days. It jumped 82.2% in a single day.**

| Date | Spiko TVL |
|---|---|
| 2026-07-22 | $1,231,819,168 |
| 2026-07-23 | $1,228,970,597 |
| **2026-07-24** | **$2,238,907,546** |
| 2026-07-25 | $2,259,679,105 |

**Step 2026-07-23 → 2026-07-24: +$1,009,936,949 (+82.2%) in a single day.**

The cause is visible in DefiLlama's per-token series: the tickers **`SAFO`, `EURSAFO` and `GBPSAFO` first appear in the data on 2026-07-24**. These are the Smart Cash share classes (the Spiko Amundi Overnight Swap Fund). Their combined value on that first day accounts for essentially the entire step. Earlier additions follow the same pattern: `SPKCC` first appears **2025-12-24**, `EURSPKCC` **2026-01-05**, `UKTBL` **2026-01-15**.

**This is an adapter-coverage event, not a $1.01B inflow — now confirmed against Spiko's own disclosures.** DefiLlama began tracking three additional share classes; that does not evidence that a billion dollars arrived at Spiko on 24 July. **Verified in Addendum C: Spiko's own blog reports Smart Cash already held more than $1B across ~6,500 users as at 2026-07-22 — two days *before* DefiLlama first counted it.** Anyone quoting "Spiko doubled in a month," or treating 2026-08-05 as a meaningful all-time high, is reading a data-coverage change as growth. **Spiko's continuously-tracked line was flat through July 2026**: $1,209,695,094 on 2026-07-08 → $1,228,970,597 on 2026-07-23, i.e. **+1.6% over 15 days**.

**Equally important, and confirmed in Addendum C: there is no double-counting.** SAFO is a genuinely separate sub-fund with its own portfolio, its own NAV and ring-fenced sub-fund accounting — not a re-wrapper of the T-Bill funds. Spiko's own dashboard reads **$2.27B across 11,738 users** and its Public API sums to **$2.302B**, both corroborating DefiLlama's $2.265B total. **The $2.265B is real money; it is simply not all Treasuries.**

**Corollary: Spiko's "at ATH, 0% from ATH" row in table A1 is technically true but economically misleading, and should be footnoted wherever it is used.**

#### Spiko — exact product-line and currency split (2026-08-05)

Computed by summing DefiLlama's per-chain `tokensInUsd` for the latest datapoint across all seven chains. This resolves the body's open question (the "~$1.22B unattributed" remainder) to exact figures.

| Token | Product line | Value 2026-08-05 | % of Spiko |
|---|---|---|---|
| **EURSAFO** | Smart Cash (EUR) | **$979,142,202** | **43.23%** |
| **EUTBL** | T-Bills MMF (EUR) | **$904,970,237** | **39.95%** |
| **SAFO** | Smart Cash (USD) | **$148,411,514** | **6.55%** |
| **USTBL** | T-Bills MMF (USD) | **$148,129,260** | **6.54%** |
| **GBPSAFO** | Smart Cash (GBP) | $30,191,153 | 1.33% |
| **`-`** (unlabelled, Starknet only) | unidentified | $22,757,888 | 1.00% |
| **UKTBL** | T-Bills MMF (GBP) | $17,909,725 | 0.79% |
| **EURSPKCC** | Cash & Carry (EUR) | $7,594,299 | 0.34% |
| **SPKCC** | Cash & Carry (USD) | $6,039,906 | 0.27% |
| **Total** | | **$2,265,146,183** | 100% |

**By product line:**

| Line | Structure | Value | Share |
|---|---|---|---|
| **T-Bills money market funds** (EUTBL + USTBL + UKTBL) | AMF-authorised UCITS short-term VNAV MMFs holding sovereign T-Bills | **$1,071,009,221** | **47.28%** |
| **Smart Cash** (SAFO + EURSAFO + GBPSAFO) | UCITS fund built on a **total return swap with Amundi** — bank counterparty risk, not sovereign risk | **$1,157,744,868** | **51.11%** |
| **Cash & Carry** (SPKCC + EURSPKCC) | **Professional-investor-only** crypto basis trade, MAREX note | $13,634,205 | 0.60% |
| Unlabelled Starknet balance | unidentified by the adapter | $22,757,888 | 1.00% |

**The single most important framing correction in this dossier: a majority of Spiko's $2.265B — 51.11% — is not a Treasury fund at all.** It is a swap-based UCITS carrying Amundi/Tier-1 bank counterparty exposure. The actual tokenized-sovereign-debt book is **$1,071,009,221**. Describing Spiko as "the 5th-largest RWA protocol with $2.27B of tokenized Treasuries" overstates its Treasury business by roughly **2.1x**.

**By currency of denomination (the explicit EUR-vs-USD question):**

| Currency | Tokens | Value | Share of Spiko |
|---|---|---|---|
| **EUR** | EUTBL + EURSAFO + EURSPKCC | **$1,891,706,738** | **83.5%** |
| **USD** | USTBL + SAFO + SPKCC | **$302,580,680** | **13.4%** |
| **GBP** | UKTBL + GBPSAFO | $48,100,878 | 2.1% |
| unidentified | Starknet `-` | $22,757,888 | 1.0% |

Within the money-market funds alone, **EUTBL is 84.5% of the T-Bills book** ($904,970,237 of $1,071,009,221) and USTBL only 13.8%. **Spiko is overwhelmingly a euro-denominated business — EUTBL alone is 6.1x USTBL.** That is genuinely differentiated: every other issuer in this dossier is a USD shop. It is also a concentration — Spiko's fortunes track the ECB deposit rate and European corporate-treasury demand, not the Fed.

**Chain concentration:** Stellar holds **$1,380,771,063 (61.0%)** of Spiko — more than the other six chains combined. Arbitrum $463,473,061 (20.5%), Ethereum $187,012,274 (8.3%), Polygon $159,675,032 (7.0%), Base $36,223,429, Starknet $33,095,356, Etherlink $4,895,967.

**The unlabelled Starknet balance — resolved.** DefiLlama books **$22,757,888 on Starknet under an empty ticker (`-`)**. Addendum C resolves this by direct Starknet RPC reads: it is **EUTBL and USTBL merged into a single unnamed bucket** — 9,375,401.93 EUTBL shares + 10,371,661.84 USTBL shares = 19,747,064 shares, against DefiLlama's 19,759,784. **So the true T-Bills MMF total is higher than the table above shows**, and the Smart Cash / T-Bills split is correspondingly closer than the DefiLlama-ticker view implies. Reallocating the Starknet balance moves the T-Bills line from $1,071,009,221 to roughly **$1,093.8M** and leaves Smart Cash at $1,157.7M — i.e. **Smart Cash still exceeds the Treasury book, but by ~6% rather than ~8%.** Addendum C, working from Spiko's own Public API rather than DefiLlama, gives **Smart Cash $1.194B vs T-Bill MMFs $1.094B** — same conclusion, independently derived.

**Reconciliation of the residual gap between DefiLlama ($2.265B) and Spiko's own API ($2.302B), from Addendum C:** Solana SAFO **$10.01M** (an entire chain the DefiLlama adapter does not track, verified on-chain), plus **eurSAFOd $26.6M** (an Arbitrum "D" share class absent from the adapter), plus dust — approximately **$36.6M**, which closes the difference.

### A4. Time-series integrity audit — which collapses are real and which are data artefacts

The body flags Etherfuse's decline as "probably a data artefact." Running the same test across every series produces a more differentiated picture. Method: identify the largest single-day moves, then inspect the surrounding days to distinguish a **step** (drops and stays down → real redemption) from a **spike/dip** (recovers within days → adapter glitch) from a **gap** (missing datapoints → not a one-day event at all).

**Confirmed gaps in the DefiLlama series (>2 days between consecutive points):**
- `midas-rwa`: **2025-11-11 → 2025-12-03 (22 days missing)** and 2026-03-02 → 2026-03-13 (11 days missing).
- `etherfuse`: 2025-12-05 → 2025-12-08 (3 days).
- `spiko`, `xstocks`, `matrixdock-stbt`: **no gaps.**

#### Midas — the "−61.7% single day" is neither a single day nor entirely a business event

| Date | Midas TVL |
|---|---|
| 2025-10-27 (ATH) | $927,760,481 |
| 2025-11-05 | $909,812,866 |
| 2025-11-06 | $684,149,219 (−19.5% in one day) |
| 2025-11-11 | $657,875,981 |
| *(22-day gap — no data)* | |
| **2025-12-03** | **$252,236,312** |
| 2025-12-09 | $247,974,189 |

Two separate things are tangled together here, and they must be separated.

**First, the apparent −61.7% one-day crash is DefiLlama's 22-day data gap**, not an event. Whatever happened, happened across the three weeks 2025-11-11 → 2025-12-03 that the series does not cover.

**Second — and this supersedes the simple reading — 2025-12-03 is also the date DefiLlama rewrote its Midas adapter.** Deep-dive verification (see Addendum B) establishes that the adapter changed methodology on exactly that date, from *"sum mToken circulating supply"* to *"sum identifiable on-chain collateral locations, excluding anything classified as `Unclassified`."* The proof is visible in DefiLlama's own per-token series: **every individual mToken series terminates at $0 on 2025-12-03 and is replaced by a single synthetic `USDT` bucket** — which is exactly what the current data shows (every chain reports its entire balance under one ticker, `USDT`, rather than under mTBILL/mBASIS/etc.).

**Consequence: the −87.56% from-ATH figure in table A1 is not like-for-like and overstates the decline.** On a consistent basis the fall is **$927,760,481 → $362,710,000 ≈ −60.9%**. The remaining apparent gap between the Midas API's $362.71M and DefiLlama's $115.44M is the ~68.9% of the book sitting in collateral locations Midas's own transparency API labels `Unclassified`, which the rewritten adapter discards.

**Both facts are still bad news, just different bad news.** A −60.9% drawdown from peak is real and large, the −19.5% single day on 2025-11-06 is real, five Midas products peaked on 2025-11-04–08 immediately before the November 2025 on-chain credit stress, and DefiLlama separately flags *"mF-ONE suffered a 2% loss"* dated 2025-12-03. But **"Midas is down 87.6%" is a measurement artefact and should not be reported as such.** Use **−60.9%** and state the basis.

**Table A1 correction:** for `midas-rwa`, read the ATH ($927,760,481 on 2025-10-27) as sound, and the current-value comparison as methodologically broken. Like-for-like: **−60.9%**.

#### MatrixDock STBT — a clean, real step (one holder leaving)

| Date | STBT TVL |
|---|---|
| 2026-05-23 … 2026-05-28 | $69.35M – $69.39M (flat) |
| **2026-05-29** | **$6,881,132 (−90.1%)** |
| 2026-05-30 … 2026-06-04 | $6.88M – $6.91M (flat) |

Flat before, flat after, no recovery — this is a **genuine redemption**, and given STBT's minimum-ticket structure it is almost certainly a single institutional holder exiting ~$62.5M. The same signature appears at 2025-06-19 (−76.2%, $55.5M → $13.2M) and 2026-04-29 (−33.4%, $104.0M → $69.2M). **STBT's book is a handful of very large tickets and its TVL is therefore extremely lumpy** — it went $164.9M (ATH, 2026-03-24) → $104.0M → $69.4M → $6.9M → $23.5M in under five months. Treat any single STBT reading as a snapshot of who happened to be invested that week, not as a trend.

#### Etherfuse — the decline is real in DefiLlama's terms, but the adapter is unreliable in both directions

| Date | Etherfuse TVL |
|---|---|
| 2025-12-29 | $7,817,367 |
| **2025-12-30** | **$19,311,302** (+147% in one day) |
| 2026-01-03 (ATH) | $19,361,100 |
| 2026-01-11 | $17,795,311 |
| 2026-03-16 | $17,155,785 |
| **2026-03-17** | **$4,987,473 (−70.9%)** |
| 2026-06-10 | $834,793 (−76.6% that day) |
| 2026-06-24 | $1,082,047 |
| **2026-06-25** | **$13,620,069** (one-day spike) |
| 2026-06-26 | $1,275,657 |
| 2026-08-05 | $973,668 |

Two findings. First, the **$19.36M ATH was a sustained level** for roughly ten weeks (late Dec 2025 through mid-March 2026), so it is a legitimate high — though it too began with a one-day +147% jump on 2025-12-30 that looks like an adapter addition rather than an inflow. Second, the **2026-06-25 reading of $13.62M is unambiguously a one-day glitch** — $1.08M the day before, $1.28M the day after. **The body's conclusion stands (do not report "−94.97%" as a business event), but the reason is general adapter instability rather than specifically a lost Stellar adapter.** rwa.xyz's per-asset sum (~$18.59M across 4 of 6 tokens) is the more credible current figure. **Flagged: DefiLlama $973,668 vs rwa.xyz ~$18.59M, a ~19x gap, both 2026-08-05.**

#### xStocks — the ATH is inflated and the crash partly reversed

| Date | xStocks TVL |
|---|---|
| 2026-06-22 – 06-24 | $494.7M – $501.5M |
| **2026-06-25 (ATH)** | **$582,032,537** (+17.6% in one day) |
| 2026-06-27 | $577,899,061 |
| **2026-06-28** | **$235,288,734 (−59.3%)** |
| 2026-06-29 | $237,404,777 |
| 2026-06-30 | $324,288,239 (+36.6% recovery) |
| 2026-07-04 | $321,900,262 |
| 2026-08-05 | $369,422,568 |

The **$582.03M ATH is a one-day outlier** — it jumped 17.6% above a stable ~$500M base and lasted three days. The subsequent −59.3% drop partially reversed within 48 hours (back to $324M). The honest read: xStocks' underlying level moved from **~$500M in late June to ~$320–370M in July–August**, a real decline of roughly 26–30%, and the **−36.53%-from-ATH figure in table A1 overstates the drawdown** because the ATH itself is suspect. Use "**xStocks is down roughly 26% from a stable ~$500M level in late June 2026**" as the defensible statement.

**Adapter methodology note (not documented elsewhere in this dossier):** the xStocks adapter explicitly **subtracts pre-minted treasury inventory** before reporting TVL — Solana treasury `S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS` and EVM treasury `0x5F7A4c11bde4f218f0025Ef444c369d838ffa2aD`. So DefiLlama's xStocks figure is genuinely circulating float, not gross minted supply. It currently tracks **61 tickers, of which 40 have Solana mints and 61 have Arbitrum contracts** — meaning **the Arbitrum deployment now covers more tickers than Solana**, even though Solana holds 99.999% of the value ($369,419,159 vs $3,410 on 2026-08-05). Source: `https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/xstocks/index.js` (fetched 2026-08-05).

### A5. Token standards — verified against deployed contract source and live on-chain state

The body asserts token standards from documentation. This section verifies them from **deployed contracts' verified source and live on-chain reads**. Verification route: Blockscout contract-source API (`https://eth.blockscout.com/api/v2/smart-contracts/<addr>`, `https://arbitrum.blockscout.com/...`), Solana JSON-RPC `getAccountInfo` with `jsonParsed`, and `eth_call` against public RPCs. All checks run 2026-08-05.

**Headline finding: no issuer in this batch uses ERC-3643, and five of the six use a plain ERC-20 with a hand-rolled transfer hook — but there is one genuine exception, and an earlier draft of this addendum got it wrong.**

> ### ⚠ Correction — Matrixdock STBT *does* implement ERC-1400
>
> An earlier version of this section asserted that "not one of these issuers uses ERC-3643 or ERC-1400." **That is false for Matrixdock STBT.** The error came from reading only the contract's inheritance line (`contract STBTv2 is Ownable, ISTBT`) without resolving the `ISTBT` interface, which Blockscout serves as a **separate source file** (`contracts/interfaces/ISTBT.sol`) rather than inline.
>
> Re-verified from the deployed implementation `0xE7EFc5060B6Ad57B68F5911eCa6c5cD1952Da152` on 2026-08-05, **STBT implements three of the four ERC-1400 sub-standards**:
> - **ERC-1594** (core security token) — `canTransfer(address,uint256,bytes) returns (bool, uint8, bytes32)` and `canTransferFrom(...)` with the exact ERC-1594 tri-part return signature, plus `issue(...)` and `redeem(...)`.
> - **ERC-1643** (document management) — `setDocument(bytes32 _name, string _uri, bytes32 _documentHash)` / `getDocument`, backed by a `Document` struct, a `docNames` array and `docIndexes` mapping.
> - **ERC-1644** (controller operation) — `isControllable() external pure returns (bool) { return true; }`, `controllerTransfer(address _from, address _to, uint256 _value, bytes _data, bytes _operatorData) external onlyController`, `controllerRedeem(...)`, and a `ControllerTransfer` event.
> - **Not ERC-1410** — there is no partitioned-balance logic.
>
> Matrixdock's own STBT Terms & Conditions state verbatim that *"The STBT Token is an **ERC-1400** cryptographic token"* (see Addendum D). **So the documentation and the deployed code agree, and this addendum's earlier claim was the thing that was wrong.**
>
> **The substantive consequence:** `isControllable()` hard-returns `true`, and `controllerTransfer` / `controllerRedeem` give the controller role **unconditional power to move or burn any holder's STBT**. This is the EVM equivalent of the permanent-delegate authority found on the xStocks Solana mints, and it is stronger than the allowlist alone.

With that correction made, the accurate statement is:

**No issuer in this batch uses ERC-3643 (T-REX). There is no ONCHAINID, no identity registry and no ERC-3643 compliance module anywhere in the six. Five of six use a plain OpenZeppelin-lineage ERC-20 with a bespoke transfer hook. One — Matrixdock STBT — is a genuine ERC-1400-family security token (ERC-1594 + ERC-1643 + ERC-1644, no partitions).** What differs across the other five is only *the shape of the hook* — and that difference is the real design axis: **allowlist** (you must be approved to hold) versus **blocklist** (anyone may hold unless banned).

| Protocol / token | Contract (verified) | Declared inheritance | Gate type | ERC-3643 / ERC-1400? |
|---|---|---|---|---|
| **OpenEden TBILL** (Ethereum) | proxy `0xdd50C053C096CB04A3e3362E2b622529EC5f2e8a` → impl `0xc4545Bf80f935894CbE138D86b506923Dab7c048` `OpenEdenVaultV5` | `ERC20Upgradeable, OwnableUpgradeable, IOpenEdenVault, UUPSUpgradeable` | **Allowlist** (external `KycManager`) | **No** |
| **Midas mTBILL** (Ethereum) | proxy `0xDD629E5241CbC5919847783e6C96B2De4754e438` → impl `0xD4998Cc1ba435298C521f250b81856B1F25C8455` `mTBILL` | `ERC20PausableUpgradeable, Blacklistable, IMTbill` | **Blocklist** + global pause | **No** |
| **Matrixdock STBT** (Ethereum) | proxy `0x530824DA86689C9C17CdC2871Ff29B058345b44a` `UpgradeableSTBT` → impl `0xE7EFc5060B6Ad57B68F5911eCa6c5cD1952Da152` `STBTv2` | `Ownable, ISTBT`, where **`ISTBT is IERC20, IERC20Metadata, IERC1594, IERC1643, IERC1644`** — bespoke rebasing share accounting, **not** an OZ ERC-20 | **Allowlist with per-address expiry, plus ERC-1644 controller force-transfer/force-redeem** | **ERC-1400 family: YES** (1594 + 1643 + 1644; no 1410 partitions). ERC-3643: No |
| **Backed bIB01** (Ethereum) | proxy `0xCA30c93B02514f86d5C86a6e375E3A330B435Fb5` `BackedTokenProxy` → impl `0x28A0b491650FE761c8a66528422Bc7CA24EcAeda` `BackedTokenImplementation` v1.1.0 | `OwnableUpgradeable, ERC20PermitDelegateTransfer` | **Sanctions blocklist only** (Chainalysis oracle) + pause | **No** |
| **xStocks TSLAx** (Arbitrum) | proxy `0x8ad3c73f833d3f9a523ab01476625f269aeb7cf0` → impl `0x65c40D624Af3B18C109fBF87B7DEff34CdC5f19b` `BackedAutoFeeTokenImplementation` | `BackedTokenImplementation, IBackedAutoFeeToken` | **Sanctions blocklist only** + pause, plus a fee-multiplier | **No** |
| **xStocks TSLAx** (Solana) | mint `XsDoVfqeBukxuZHWhdvWHBhgEHjGNst4MLodqsJHzoB` | **SPL Token-2022** (`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`) | **No allowlist** (`defaultAccountState: initialized`), but permanent delegate + freeze authority + pause | n/a — **not** a restricted-transfer configuration |
| **Spiko** (EVM) | `PermissionManager` `0x344278aff344d6fb960705dc18a4912221608472` | ERC-20 + ERC-1363 + external PermissionManager (per docs; source public at `https://github.com/spiko-tech/contracts`) | **Allowlist** | **No** |
| **OpenEden USDO / cUSDO** | Ethereum USDO `0x8238884Ec9668Ef77B90C6dfF4D1a9F4F4823BFe` (`ERC1967Proxy`); Solana cUSDO `BnANu5CtUogLqcvBNByJuwaRvRxNtVuDcAytwjsUUtqs` | ERC-20 / BEP-20 / SPL **Token-2022** | KYC at mint/redeem only; **the USDO↔cUSDO wrapper is permissionless** | **No** |

#### Evidence — OpenEden TBILL (allowlist)

`OpenEdenVaultV5` enforces the whitelist through a single OpenZeppelin `_beforeTokenTransfer` hook delegating to an external registry. Mints and burns are exempt:

```solidity
contract OpenEdenVaultV5 is ERC20Upgradeable, OwnableUpgradeable, IOpenEdenVault, UUPSUpgradeable

function _beforeTokenTransfer(address _from, address _to, uint256) internal view override {
    if (_from == address(0) || _to == address(0) || _from == address(this)) return;
    _validateKyc(_from, _to);
}

function _validateKyc(address _from, address _to) internal view {
    bool res = kycManager.isKyc(_from) && kycManager.isKyc(_to)
            && !kycManager.isBanned(_from) && !kycManager.isBanned(_to);
    if (!res) revert TBillInvalidateKyc(_from, _to);
}
```

Compiler v0.8.9. Both counterparties must be KYC'd and neither banned. `_authorizeUpgrade(address) internal override onlyOwner {}` — **the owner can replace the entire token implementation unilaterally** (UUPS). Verified at `https://eth.blockscout.com/api/v2/smart-contracts/0xc4545Bf80f935894CbE138D86b506923Dab7c048`. Per-chain KYC Manager registries: Ethereum `0x51Be497AcEd1a2C19f6151064301e356B020D947`, BSC `0xd9cf8C5bB16422d992595f3e3342De25fE7F5cf9`, Arbitrum `0x0d7690bAa1008c8d3C5dae9D5033FF846738BAfB`.

#### Evidence — Midas mTBILL (blocklist, not allowlist)

```solidity
contract mTBILL is ERC20PausableUpgradeable, Blacklistable, IMTbill
```

This is the structural reason Midas tokens are DeFi-composable while OpenEden's and Spiko's are not: **Midas gates who may be *excluded*; everyone else transfers freely**, so an AMM pool or a Morpho market contract can hold mTBILL without being individually whitelisted. Verified at `https://eth.blockscout.com/api/v2/smart-contracts/0xD4998Cc1ba435298C521f250b81856B1F25C8455`. The token sits behind a `TransparentUpgradeableProxy` and inherits `ERC20PausableUpgradeable` — **all transfers can be halted globally by the admin**.

#### Evidence — Matrixdock STBT (allowlist with expiring permissions — unique in this batch)

`STBTv2` is not an OpenZeppelin ERC-20 at all; it implements its own share/supply rebasing accounting (`getAmountByShares(shares) = shares * totalSupply / totalShares`) and its own permission struct:

```solidity
contract STBTv2 is Ownable, ISTBT

function _transferWithCheck(address _sender, address _recipient, uint256 _amount) internal {
    _checkSendPermission(_sender);
    _checkReceivePermission(_recipient);
    _transfer(_sender, _recipient, _amount);
}

function _checkSendPermission(address _sender) private view {
    Permission memory permTx = permissions[_sender];
    require(permTx.sendAllowed, 'STBT: NO_SEND_PERMISSION');
    require(permTx.expiryTime == 0 || permTx.expiryTime > block.timestamp, 'STBT: SEND_PERMISSION_EXPIRED');
}
```

**Send and receive rights are separately controlled, and each carries an `expiryTime`** — a KYC-expiry clock baked directly into the token, so a holder whose documentation lapses is frozen automatically without any admin action. No other issuer in this batch does this.

**And, per the correction above, STBT layers the ERC-1400 sub-standards on top of that allowlist.** The three that matter, verbatim from the same deployed implementation:

```solidity
// ERC-1594 — transfer pre-check with reason codes
function canTransfer(address _recipient, uint256 _amount, bytes calldata _data)
    external view returns (bool, uint8, bytes32) { return _checkTransfer(msg.sender, _recipient, _amount, _data); }
// returns e.g. (false, PermissionRequested, "CANNOT_RECEIVE") or (false, UpperLimit, "SHARES_NOT_ENOUGH")

// ERC-1644 — controller operations
function isControllable() external pure returns (bool) { return true; }
function controllerTransfer(address _from, address _to, uint256 _value, bytes calldata _data, bytes calldata _operatorData)
    external onlyController { _transfer(_from, _to, _value); emit ControllerTransfer(msg.sender, _from, _to, _value, _data, _operatorData); }
function controllerRedeem(address _tokenHolder, uint256 _value, bytes calldata _data, bytes calldata _operatorData) external onlyController { ... }

// ERC-1643 — on-chain legal document registry
function setDocument(bytes32 _name, string calldata _uri, bytes32 _documentHash) external onlyOwner { ... }
```

`isControllable()` is `pure` and hard-coded to `true` — it can never be turned off without a contract upgrade. **The controller can move or burn any holder's STBT at will.** Note also the interest mechanic sitting alongside it: `distributeInterest` mints new supply subject to `require(newTotalSupply <= uint(getLatestReserve()), "STBT: EXCEED_RESERVE")` — reserve is read from a **Chainlink `AggregatorV3Interface`** feed, and a `minDistributeInterval` throttles how often interest can be pushed. Verified at `https://eth.blockscout.com/api/v2/smart-contracts/0xE7EFc5060B6Ad57B68F5911eCa6c5cD1952Da152` (the `ISTBT` interface is served as the separate source file `contracts/interfaces/ISTBT.sol`).

#### Evidence — Backed bTokens (no allowlist at all; sanctions blocklist only)

The most permissionless design in the batch, by a distance. From the contract's own header comment and code:

```solidity
/**
 * It inherits ERC20PermitDelegateTransfer.sol … Enforces Sanctions List via the Chainalysis standard interface.
 * The contract contains three roles: a minter, a burner, a pauser, and an owner …
 */
contract BackedTokenImplementation is OwnableUpgradeable, ERC20PermitDelegateTransfer {
    string constant public VERSION = "1.1.0";
    ...
    function _beforeTokenTransfer(address from, address to, uint256 amount) internal virtual override {
        require(!isPaused, "BackedToken: token transfer while paused");
        if (from != address(0) && to != address(0)) {
            require(!sanctionsList.isSanctioned(from), "BackedToken: sender is sanctioned");
            require(!sanctionsList.isSanctioned(to), "BackedToken: receiver is sanctioned");
        }
        super._beforeTokenTransfer(from, to, amount);
    }
```

**There is no whitelist, no KYC registry, no identity check.** Any wallet not on the Chainalysis sanctions oracle can hold and transfer a bToken. The contract also stores a public, owner-mutable `terms` string ("Usually a web or IPFS link") — the legal terms are pinned on-chain. Verified at `https://eth.blockscout.com/api/v2/smart-contracts/0x28A0b491650FE761c8a66528422Bc7CA24EcAeda`.

#### Evidence — xStocks on Arbitrum (Backed AutoFee variant), with live parameter reads

`BackedAutoFeeTokenImplementation is BackedTokenImplementation, IBackedAutoFeeToken` adds a share/multiplier model in which a `multiplierUpdater` role decrements a global multiplier each period to collect a management fee (`feePerPeriod`, `periodLength`, `lastTimeFeeApplied`). Live `eth_call` reads against Tesla xStock on Arbitrum (`0x8ad3c73f833d3f9a523ab01476625f269aeb7cf0`, via `https://arbitrum-one-rpc.publicnode.com`, 2026-08-05):

| Function | Raw return | Decoded |
|---|---|---|
| `feePerPeriod()` | `0x00…00` | **0** |
| `periodLength()` | `0x…093a80` | **604,800 seconds (7 days)** |
| `multiplier()` | `0x…0de0b6b3a7640000` | **1.000000000000000000 (unchanged)** |
| `isPaused()` | `0x00…00` | **false** |
| `sanctionsList()` | `0x…40c57923924b5c5c5455c48d93317139addac8fb` | Chainalysis sanctions oracle on Arbitrum |

**This independently confirms the body's claim that Backed charges no management fee on the equity products** — the fee machinery is deployed and wired, `periodLength` is set to a weekly cadence, but `feePerPeriod` is **zero** and the multiplier has never moved off 1.0. Backed monetizes on the 0.50%/0.50% creation-redemption spread, not on AUM. It also means **the fee could be switched on by the `multiplierUpdater` role at any time without a contract upgrade or a holder vote.**

#### Evidence — xStocks on Solana (SPL Token-2022 extension set)

`getAccountInfo` on mint `XsDoVfqeBukxuZHWhdvWHBhgEHjGNst4MLodqsJHzoB` (Tesla xStock), Solana mainnet, 2026-08-05. Owner program: **`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb` (Token-2022)**. Decimals 8; supply 22,963,828,158,683 base units = **229,638.28 TSLAx**.

| Field / extension | Value | What it means |
|---|---|---|
| `freezeAuthority` | `JDq14BWvqCRFNu1krb12bcRpbGtJZ1FLEakMw6FdxJNs` | **Set** — the issuer can freeze any individual token account. |
| `permanentDelegate` | `5aMNNLQJwAEeoemTEMkv5NVjqKwvvefRYCQ5Z67HFvEq` | **The issuer can move any holder's tokens without consent, at any time.** The single most consequential control in the design. |
| `defaultAccountState` | `initialized` | **New token accounts are NOT frozen by default → there is no allowlist.** Anyone may receive and hold xStocks. |
| `pausableConfig` | `paused: false`, authority `JDq14…xJNs` | All transfers can be halted globally. |
| `scaledUiAmountConfig` | `multiplier: 1`, authority `S7vYFFWH6BjJyEsdrPQpqpYTqLTrPRK6KW3VwsJuRaS` | Mechanism for **stock splits and corporate actions** — rescale every balance without moving tokens. Currently 1. |
| `transferHook` | authority set, **`programId: null`** | Hook slot reserved but **no compliance program is active today**. |
| `confidentialTransferMint` | `autoApproveNewAccounts: false`, `auditorElgamalPubkey: null` | Confidential transfers configured but not auto-enabled. |
| `tokenMetadata` | name "Tesla xStock", symbol "TSLAx", uri `https://xstocks-metadata.backed.fi/tokens/Solana/TSLAx/metadata.json` | Confirms Backed operates the Solana mints. |

**Reconciling the two halves of the xStocks story.** Holders get genuine permissionless transferability — no allowlist, no active transfer hook, no KYC to hold — which is precisely why xStocks trades on DEXs and CEXs and has generated its reported volume. But that openness is paired with **a permanent delegate, a freeze authority and a global pause switch, all held by the issuer**. **The holder has no shareholder rights, no vote, and — provably from on-chain state — not even unconditional custody of the token itself.** The permanent-delegate extension is a stronger issuer power than anything in the EVM contracts in this batch, and it is not surfaced in the xStocks marketing language quoted in the body ("All xStocks are freely transferable tokens… Hold them in your own wallet"). **This materially strengthens the "no shareholder rights" criticism: the gap is not only in the legal wrapper, it is in the token itself.**

#### Design-axis summary

| Gate design | Protocols | Consequence |
|---|---|---|
| **Allowlist** — approved wallets only | OpenEden TBILL, Matrixdock STBT (+ ERC-1644 controller force-transfer), Spiko (all funds, + stated issuer admin rights) | **Cannot be used in permissionless DeFi.** No AMM pool, lending market or liquidation bot can hold the token, because the pool contract itself would have to be individually whitelisted. Composability requires a separate unpermissioned wrapper (cUSDO, wSTBT) or does not exist at all (Spiko). |
| **Blocklist** — anyone except banned/sanctioned | Midas mTokens, Backed bTokens, xStocks (EVM) | **Fully DeFi-composable.** This is the structural reason Midas and Backed appear in Morpho/Euler/DEX venues and Spiko and OpenEden TBILL do not. |
| **No account gate, but issuer holds unilateral asset control** | xStocks (Solana Token-2022) | Maximum tradability; permanent delegate + freeze + pause mean the issuer retains effective control regardless. |

**A cross-cutting caveat worth stating explicitly: every single token examined here is upgradeable or issuer-controlled.** UUPS/transparent proxies with `onlyOwner` upgrade authority (OpenEden, Midas, Backed, Matrixdock), global pause switches (Midas, Backed, xStocks), force-transfer or permanent-delegate powers (Spiko's stated admin rights, xStocks' permanent delegate), and blocklists/allowlists editable at will. **The "trustless" framing common to RWA marketing does not survive contact with the deployed code in any of these six cases.** That is not automatically a criticism — regulated securities arguably require these powers — but it should be stated plainly rather than left implicit.

### A6. Funding rounds (DefiLlama `raises` field, pulled 2026-08-05)

Not covered in the body. Source: the `raises` array on each `https://api.llama.fi/protocol/<slug>` response.

| Protocol | Round | Date | Amount | Lead(s) | Other investors |
|---|---|---|---|---|---|
| **Midas** | (seed) | 2024-03-30 | **$8.75M** | BlockTower Capital, Framework Ventures, HV Capital | Coinbase Ventures, Ledger, GSR, Hack VC, 6th Man Ventures, Axelar, FJ Labs, PeerCapital |
| **Midas** | Grant | 2024-12-04 | **$5M** | Oasis Foundation | — |
| **Midas** | **Series A** | **2026-03-30** | **$50M** | **RRE Ventures, Creandum** | Framework Ventures, HV Capital, Cathay Ledger Fund, North Island Ventures, Coinbase Ventures, **Franklin Templeton**, GSR Markets |
| **Spiko** | **Series A** | **2025-07-17** | **$22M** | **Index Ventures** | Blockwall Management, White Star Capital, **BPI France**, Frst, Rerail |
| **Etherfuse** | Seed | 2024-07-20 | **$3M** (valuation $12.5M) | White Star Capital, North Island Ventures | Stellar Development Foundation, FunFair Ventures, Department of XYZ, Anna Yuan, Luganodes, Pendle, LayerZero, Kyber Network, Stakestone, Ether.fi, Renzo, Elixir Capital, Merit Circle, Kelp, Pumpbtc, Ankr, Hashflow, Galxe, Parallel, RockX, Axelar, Signum Capital, Bloq, Maelstrom, Symbolic Capital, RockTree Capital, Borderless Capital, F2Pool, Nonce Classic, Gate.io, Arcanum Capital, Wormhole Crosschain Ecosystem Fund |
| **OpenEden** | — | — | **No raises recorded** (`raises: []`) | — | — |
| **Matrixdock** | — | — | **No raises recorded** (subsidiary of Matrixport) | — | — |
| **Backed / xStocks** | — | — | **No raises recorded** (`raises: []`) | — | — |

Two things stand out. **Midas raised a $50M Series A on 2026-03-30 with Franklin Templeton participating — roughly five months after its TVL peak and while it was already ~73% below that peak.** And **Etherfuse's $3M seed at a $12.5M valuation (2024-07-20) has an unusually long tail of ~30 crypto-protocol angels** (Pendle, LayerZero, Ether.fi, Renzo, Elixir, Ankr, Axelar, Kelp, Stakestone…), which reads as ecosystem/BD investment rather than institutional conviction — and none of those integrations shows up in Etherfuse's current TVL.

Note: absence of a DefiLlama `raises` entry is not proof a protocol never raised; it means **DefiLlama has no round recorded**. OpenEden's and Backed's actual funding histories are **UNVERIFIED** in this pass.

**DefiLlama records zero hacks for all six protocols** (`hacks: []` on every slug queried, 2026-08-05). This is an absence of recorded incidents in DefiLlama's dataset, **not** an audited clean record.

### A7. Additional verified facts not in the body

- **OpenEden TBILL's XRPL and Solana deployments, from the adapter source** (`https://github.com/DefiLlama/DefiLlama-Adapters/blob/main/projects/openeden-tbill/index.js`, fetched 2026-08-05): XRPL **issuer account `rJNE2NNz83GJYtWVLwMvchDWEon3huWnFn`**, **subscription operator `rB56JZWRKvpWNeyqM3QYfZwW4fS9YEyPWM`**, **currency code `TBL`** (not "TBILL"). Solana mint **`4MmJVdwYN8LwvbGeCowYjSx7KoEi6BJWg8XXnW4fDDp6`**. Neither appears anywhere in OpenEden's 486 KB `llms-full.txt` — **the string "XRPL" appears zero times in the entire OpenEden documentation corpus**, despite XRPL holding ~12% of TBILL and ~79% of USDO.
- **DefiLlama's OpenEden parent total is internally inconsistent.** TBILL ($255,532,127) + USDO ($24,841,353) + PRISM ($570,927) = **$280,944,407**, but the parent `openeden` reports **$259,747,021** on the same date. Inspecting the parent's per-chain figures shows XRPL booked at $30,113,658 — exactly the TBILL XRPL number, i.e. **USDO's $19.64M XRPL balance is silently dropped from the parent**. De-duplication (USDO holds TBILL as reserve, so naive addition double-counts) is being applied, but inconsistently. **Use per-product figures; do not cite the parent.** Parent ATH: **$373,319,697 on 2025-07-15**, now **−30.42%**.
- **OpenEden's PRISM documentation is materially incomplete for a live product.** As of 2026-08-05 the following doc pages are empty or read "TBD": Prohibited Jurisdictions, Onboarding Steps, Cut-Off Time, Transparency, **Fees ("PRISM minting and redemption fees: TBD")**, **expense ratio ("TBD")**, **daily NAV update time ("TBD")**, and **instant redemption partner ("TBD")**. Source: `https://docs.openeden.com/prism/*`. Shipping a live yield product with an unpublished fee schedule and no published cut-off time is a genuine transparency failure. PRISM is also down **−90.17%** from its first-day value in under four months (see A1).
- **PRISM redemption is slow and outsourced**: "For large redemption requests (e.g., 2m in a single request), this process requires a minimum of **T+4 days**," because Monarq Asset Management must unwind multi-strategy positions; xPRISM unstaking is a **T+3 cooldown queue** during which the position stops accruing yield. Forecast blended APY **6–10%**. PRISM assets sit in a separate Bermuda segregated account ("SAC PRISM") distinct from "SAC USDO". Sources: `https://docs.openeden.com/prism/prism-token/redemption-workflow.md`, `https://docs.openeden.com/prism/xprism-token.md`, `https://docs.openeden.com/prism/introduction/bankruptcy-remoteness.md`.
- **PRISM's full service-provider stack** (not in the body): issuer **OpenEden Digital Limited**; portfolio manager **Monarq Asset Management**; institutional prime brokerage **BitGo**; partner curator **Clearstar Labs**; institutional trading & risk **August Digital, FalconX DMA**; smart-contract monitoring **Hypernative**; oracle **Chainlink**; cross-chain **Chainlink CCIP**; auditor/bounty **HackenProof**; instant redemption partner **TBD**. OED "currently holds a Class M licence and is intending to apply for a Class F upgrade in 2026." Sources: `https://docs.openeden.com/prism/introduction/service-providers.md`, `https://docs.openeden.com/prism/introduction/product-structuring.md`.
- **OpenEden's USDO yield is administratively set, not passed through.** `USDO Balance = shares × bonusMultiplier`, and the multiplier is "programmatically updated daily including weekends… at a predetermined rate **set by OpenEden Digital**… The APY will be preset by the issuer and may be adjusted periodically based on market conditions." Source: `https://docs.openeden.com/usdo/usdo-token/bonus-multiplier.md`. **The spread between realised reserve yield and the posted APY is retained by the issuer and is disclosed nowhere as a fee.** Relatedly, rwa.xyz shows USDO's 7-day and 30-day APY as **0.00%** on 2026-08-05 (`https://app.rwa.xyz/assets/USDO`) — either the tracker is not reading the multiplier or the issuer set the rate to zero. **UNVERIFIED which.**
- **USDO's instant-redemption path is a dependency chain on two external parties**: USDO → TBILL protocol → **BlackRock/Securitize BUIDL allocation** → **Circle's BUIDL smart contract** → USDC. Stress at BUIDL or USDC propagates directly into USDO liquidity. Source: `https://docs.openeden.com/usdo/usdo-token/redemption-workflow.md`. **USDO is also not redeemable to fiat USD at all** — only to USDC; fiat redemption is "in the planning and development stages" (`https://docs.openeden.com/usdo/faq.md`).
- **USDO's named reserve assets are four other issuers' tokens**, i.e. USDO is a fund-of-tokenized-funds: OpenEden **TBILL**, Securitize/BlackRock **BUIDL** (`0x6a9DA2D710BB9B700acde7Cb81F10F1fF8C89041`), Securitize/VanEck **VBILL** (`0x2255718832bC9fD3bE1CaF75084F4803DA14FF01`), Hashnote/Circle **USYC** (`0x136471a34f6ef19fe571effc1ca711fdb8e49f2b`). Source: `https://docs.openeden.com/usdo/usdo-token/reserve-assets.md`.
- **OpenEden hard-codes USDC = $1.00**: "the USDC/USD token price will be set at a 1:1 ratio to align with the offerings provided by the Vault's providers," backstopped only by the "Price Guard" circuit-breaker that halts the vault on abnormal deviation. Source: `https://docs.openeden.com/tbill/token-price.md`.
- **OpenEden's named ecosystem is 62 entries** (`https://openeden.com/ecosystem`, fetched 2026-08-05): 51 Partner, 6 Chain, 6 Custody, 2 Prime Broker, 10 Exchange, 15 DeFi, 13 Service Provider, 2 Reserve Assets, 8 Institution. DeFi partners named: **Morpho, Euler Finance, Pendle Finance, Spectra Finance, Napier Finance, Upshift, Term Structure (TermMax), Doppler Finance, Neutrl, ClearStar, Jigsaw Finance, Solayer**. Exchange/DEX: **Binance, Gate, KuCoin, Bithumb, MEXC, Uniswap, Curve, Balancer, PancakeSwap, Aerodrome**. Custody: **Anchorage Digital, BitGo, Zodia Custody, Ceffu, Hex Trust, Rakkar Digital**. Prime brokers: **Ripple Prime, FalconX**. Institutions: **BNY, BlackRock, VanEck, Galaxy Digital, EX.IO, Lightspeed Faction, SOOHO.IO, HashKey Capital**. Homepage additionally shows **YZi Labs** (formerly Binance Labs), **S&P Global** and **LSEG**. **Caveat: "Partner" on a marketing page is not evidence of a live market. Individual Morpho/Euler/Pendle market IDs and sizes were not verified — UNVERIFIED at the market level. Aave is not listed and no Aave market was found.**
- **Supported wallets for the TBILL vault**: BitGo, Coinbase Wallet, Fireblocks, Gnosis Safe, MetaMask, RakkaR, WalletConnect, Zodia Custody. Source: `https://docs.openeden.com/tbill/faq.md`.
- **Spiko's Trail of Bits security review** is public at `https://github.com/trailofbits/publications/blob/master/reviews/2023-10-spiko-securityreview.pdf` (October 2023), per DefiLlama's `audit_links` for `spiko`.
- **OpenEden's TBILL audit trail**: Verichains (March 2023) `https://github.com/verichains/public-audit-reports/blob/main/Verichains%20Public%20Audit%20Report%20-%20OpenEden%20Vault%20-%20v1.1.pdf`; Hacken (Nov 2024) `https://hacken.io/audits/openeden/sca-openeden-vault-nov2024`. USDO audited by **ChainSecurity**; PRISM covered by **HackenProof**.
- **DefiLlama carries a standing alert banner on Midas only**: *"We are not tracking offchain positions or non EVM chains."* No such banner exists on the other five. This is DefiLlama itself conceding its Midas figure is incomplete, and it is the formal basis for the ~5x gap between DefiLlama ($115.44M) and Midas's own site header ($581.64M).

### A8. Revised confidence ranking of the headline TVL figures

Ordering by how much the reported number can be trusted, after the series audit in A4 and the cross-source register in the body's appendix.

| Rank | Protocol | Reported 2026-08-05 | Confidence | Why |
|---|---|---|---|---|
| 1 | **OpenEden TBILL** | $255,532,127 | **High** | DefiLlama and rwa.xyz agree within 0.01%. No gaps, no spikes anywhere in the series. |
| 2 | **Spiko** | $2,265,146,182 | **High for the number, low for the framing** | Series is clean and gapless, but 51.11% is a swap-based fund rather than Treasuries, and the 2026-07-24 doubling is an adapter-coverage event. The real Treasury book is **$1,071,009,221**. |
| 3 | **MatrixDock XAUm** | $62,296,736 | **Medium-high** | 20% gap to rwa.xyz is explained by Sui ($10.92M), which rwa.xyz omits from its chain list. |
| 4 | **MatrixDock STBT** | $23,541,013 | **Medium-high for accuracy, low for stability** | Agrees with issuer NAV within 4%, but the book is a handful of tickets and fell −90% in a single clean step as recently as 2026-05-29. |
| 5 | **xStocks** | $369,422,569 | **Medium** | No gaps, and the adapter correctly nets out treasury inventory, but the ATH is a one-day outlier and there was a −59%/+37% round trip on 2026-06-28–30. |
| 6 | **Midas** | $115,443,517 | **Low** | Three different figures on the same day (DefiLlama $115.44M, Midas's own site header $581.64M, sum of Midas's own product grid ≈$395M), a DefiLlama alert banner conceding untracked off-chain and non-EVM positions, and a 22-day hole in the series across the critical Nov–Dec 2025 decline. |
| 7 | **BackedFi bTokens** | $4,050,011 | **Low** | Three rwa.xyz assets alone sum to $16.77M — 4x DefiLlama's whole-protocol figure. bC3M alone exceeds it. |
| 8 | **Etherfuse** | $973,669 | **Very low** | ~19x gap to rwa.xyz, and the adapter demonstrably produces one-day spikes (+147% on 2025-12-30, +970% on 2026-06-25) as well as cliffs. Do not cite the DefiLlama figure. |

### A9. Addendum-level UNVERIFIED register

- **Spiko:** identity of the **$22,757,888 unlabelled Starknet balance** (empty ticker `-` in DefiLlama's token map).
- **Spiko:** whether the Smart Cash balance existed off-DefiLlama before 2026-07-24, or genuinely arrived that week. The adapter-coverage explanation is strongly indicated by the token-first-seen dates but is **not directly confirmed** by a Spiko announcement.
- **Midas:** what caused the ~73% decline between 2025-10-27 and 2025-12-03, and whether any Midas product was impaired (as opposed to curators de-risking). The 22-day data gap sits exactly over the event.
- **OpenEden:** cause of USDO's −91.69% decline from its 2025-07-16 peak; whether the three discrete step-downs were single-holder redemptions.
- **OpenEden:** whether rwa.xyz's USDO "0.00% APY" reading reflects a zero issuer-set rate or a tracker failure.
- **OpenEden / Backed / Matrixdock:** funding history — DefiLlama records none; not independently checked.
- **All protocols:** CoinGecko price/market-cap cross-checks were **not completed** — the public API returned HTTP 429 rate-limit errors on every attempt during this pass. **No secondary-market depeg analysis was performed for any token here.** Any claim about USDO/cUSDO, mTBILL, STBT or xStocks trading at, above or below NAV on secondary venues is **unverified in this document.**
- **All protocols:** the adversarial press/incident sweep remains incomplete (WebSearch quota exhausted before this pass began). "No incident found" continues to mean *no evidence found*, not a verified clean record.

---

### Addendum B — Midas: deep-dive supersession

*Appended 2026-08-05. This section is a full re-research of Midas from primary sources (docs.midas.app via Jina Reader, midas.app/products, Midas's own vault and transparency APIs, deployed contract source, Morpho/Euler market data, and the DefiLlama adapter's git history). **Where it conflicts with the Midas section in the body of this document, this section governs** — in particular on the legal issuer entity (Midas Software GmbH, Berlin, not a Liechtenstein or BVI vehicle), on what the token legally is (subordinated debt security, not a fund interest), and on the size and nature of the TVL decline.*

### Midas — full dossier (supersedes the body section)

**Research date: 2026-08-05.** All figures carry a date + source URL. Where a figure could not be verified it is marked **UNVERIFIED**. Cross-source discrepancies are flagged with both numbers.

> **Headline correction to the research premise up front:** the "-87.56% from ATH" figure derived from DefiLlama is **largely a measurement artifact, not an AUM collapse of that magnitude**. DefiLlama's Midas adapter was *rewritten on 2025-12-03* from "sum of mToken supply" to "sum of on-chain collateral locations, excluding `Unclassified`". The pre- and post-rewrite series measure different things and are not comparable. Details in §6 and §10. There *is* a real decline (~-61% on a like-for-like basis, and far worse for specific products), but it is not -87.56%.

---

#### 1. What Midas actually is

Midas is a Berlin-headquartered issuer of tokenised, yield-bearing **security tokens** ("mTokens") that wrap third-party institutional investment strategies into freely-transferable ERC-20s. It is not an asset manager: it is an issuance-and-distribution platform that appoints external **strategy managers** (BlackRock/Superstate for treasuries, Fasanara Capital for asset-backed credit, Hyperithm, Edge Capital, Re7 Labs, Apollo Crypto, RockawayX, M1 Capital, MembersCap for reinsurance), holds legal title to the assets itself, publishes a periodic NAV via an oracle pipeline, and issues a token whose price tracks that NAV. Each mToken is a debt-type security issued off an FMA-approved **base prospectus + product-specific Final Terms + KID**, sold under Reg-S-style exclusion of U.S. persons, and — critically for DeFi — is a **plain ERC-20 with a blocklist** (not ERC-3643/ERC-1400), so once minted it moves without a whitelist and can be used as collateral in Morpho, Euler, Pendle, Curve and Gearbox. Midas's stated differentiators are its "Open Liquidity Architecture" (instant redemption backed by a dedicated senior liquidity pool, **MSL**, instead of an idle cash sleeve), an on-chain **Attestation Engine** built with Chainlink CRE / LlamaRisk / vlayer / Canary, and permissionless secondary transferability.
Sources: <https://docs.midas.app/llms-full.txt> ("About Midas"), <https://midas.app/products>, <https://defillama.com/protocol/midas-rwa>.

---

#### 2. Asset classes tokenized — per token

Live product list and per-product TVL/APY as displayed on <https://midas.app/products> (fetched 2026-08-05), cross-checked against Midas's own vault API `https://api-midas.deltay.xyz/vaults?scope=endorsed` (fetched 2026-08-05) and CoinGecko.

| Token | Category (Midas's own label) | Strategy manager / underlying | NAV USD (Midas API, 2026-08-05) | Site TVL | 7D APY | Unit price |
|---|---|---|---|---|---|---|
| **mF-ONE** | Asset-Backed Credit | **Fasanara Capital** — "stablecoin yield strategy through diversified off-chain and on-chain positions" | $70,889,808 | $71.57M | 10.19% | $1.1118 |
| **mGLOBAL** | Asset-Backed Credit | **Fasanara Capital** | $60,514,372 | $60.51M | 8.64% (site: 6.88%, "June 1–30") | $1.0113 |
| **mTBILL** | Treasuries | **Superstate + BlackRock** (BlackRock treasury fund; Superstate USTB) | $56,635,310 | $55.49M | 4.25% (site 3.34%) | $1.0678 |
| **mGLO** | Asset-Backed Credit | **Fasanara** — "Global Diversified Alternative Debt" (newest product) | $40,282,618 | $40.28M | 0.00% / n.a. | $1.0000 |
| **mHYPER** | Market Neutral Crypto | **Hyperithm** | $38,070,062 | $38.10M | 8.72% (site 9.01%) | $1.1178 |
| **mSL** (Midas Staked Liquidity) | Liquidity provision | Midas itself — senior loan facility funding instant redemptions | not in endorsed list | $31.00M | 4.19% | — |
| **mM1-USD** | Market Neutral Crypto | **M1 Capital** | $27,091,335 | $27.09M | 1.46% (site N/A) | $1.0182 |
| **mHyperBTC** | Market Neutral Crypto | **Hyperithm** (BTC-denominated) | $19,133,757 | $23.12M ⚠ | 1.52% (site 2.33%) | $64,056.17 |
| **mRE7YIELD** | Market Neutral Crypto | **Re7 Labs / Re7 Capital** | $9,075,652 | $8.18M | 8.74% | $1.0725 |
| **mRE7ETH** | Market Neutral Crypto | **Re7 Labs** (ETH-denominated, on Optimism) | $9,000,465 | $9.03M | 2.24% | $1,862.69 |
| **mAPOLLO** | Market Neutral Crypto | **Apollo Crypto** | $8,002,455 | $8.02M | 10.01% (site 8.79%) | $1.1077 |
| **mROX** | Market Neutral Crypto | **RockawayX** | $6,667,101 | $6.67M | 8.16% (site 6.14%) | $1.1382 |
| **mBASIS** | Crypto Basis Trade | **Edge Capital** — funding-rate/basis, market-neutral | $5,079,675 | $5.08M | 5.39% (site 6.91%) | $1.2028 |
| **msyrupUSDp** | Market Neutral Crypto | **Plasma + Edge Capital** (wraps Maple `syrupUSD` on Plasma) | $4,549,122 | $4.55M / **$318.38M** vault | 3.78% | $1.0613 |
| **mMEV** | Market Neutral Crypto | **RockawayX** (note: *not* MEV Capital) | $3,362,888 | $3.36M | 8.16% (site 6.14%) | $1.1382 |
| **mEDGE** | Market Neutral Crypto | **Edge Capital** | $2,357,466 | $2.31M | 7.18% (site 9.06%) | $1.1306 |
| **mRE7BTC** | Market Neutral Crypto | **Re7 Labs** (BTC) | $807,568 | $820.13k | 0.49% | $62,109.30 |
| **mXRP** | — | XRP-denominated (XRPL + BNB Chain) | $728,747 | — | 2.21% | $1.1114 |
| **msyrupUSD** | — | Maple `syrupUSD` wrapper | $320,503 | — | 0.40% | $1.0185 |
| **mHyperETH** | Market Neutral Crypto | **Hyperithm** (ETH) | $64,181 | — | 0.85% | $1,883.11 |
| **mFARM** | — | UNVERIFIED manager | $37,674 | — | 4.18% | $1.0126 |
| **mBTC** | — | BTC-denominated yield | $21,008 | — | 1.08% | $64,631.48 |
| **mEVUSD** | — | UNVERIFIED manager | $12,113 | — | 3.12% | $1.0454 |
| **mevBTC** | — | UNVERIFIED manager | $1,081 | — | 28.98% | $64,081.77 |
| **mRE7SOL** | Market Neutral Crypto | **Re7 Labs** (SOL, on Katana) | $419 | — | 3.32% | $74.71 |
| **mRE** | Reinsurance | **MembersCap** | not live | **$0.00** | — | — |

⚠ **mHyperBTC discrepancy**: Midas vault API $19,133,757 vs midas.app/products $23.12M (both 2026-08-05).
⚠ **mMEV internal inconsistency**: Midas's `/vaults` endpoint reports $3,362,888 but its own `/vaults/mMEV/sankey` endpoint totals **$10,104,035** on the same day. Midas's two public APIs disagree by 3x on the same product.
Other dead/deprecated tickers present in the pre-Dec-2025 DefiLlama adapter but no longer listed: `mWildUSD` (0x605A84861EE603e385b01B9048BEa6A86118DB0a).

**Answers to the specific mapping asked:** mTBILL = short-dated **US Treasuries** (via BlackRock fund + Superstate USTB); mBASIS = **crypto basis/funding-rate trade** (Edge Capital); mEDGE = **market-neutral crypto** (Edge Capital); mRE7YIELD = **market-neutral crypto/DeFi yield** (Re7 Labs, *not* "Re7 Capital" per Midas's own labelling); mF-ONE = **asset-backed credit / private credit** (Fasanara Capital — confirmed); mMEV = **market-neutral crypto, RockawayX** (the assumption that mMEV = "MEV Capital" is **wrong**; MEV Capital appears instead as a *Morpho curator* lending against Midas collateral); mAPOLLO = **Apollo Crypto** (an Australian crypto hedge fund — **not** Apollo Global Management; do not conflate); mLIQUIDITY does not exist as a ticker — the liquidity product is **mSL / Midas Staked Liquidity**; mHYPER = **Hyperithm** market-neutral.

---

#### 3. Mechanics: issuance, redemption, custody, legal issuer

##### Subscription / issuance
Two modes, chosen in the UI (<https://docs.midas.app/llms-full.txt>, "Quick Guide to Investing"):
- **Instant Deposit** — mTokens minted atomically in one transaction at the current NAV and sent straight to the wallet.
- **Standard Deposit** — request submitted on-chain; minting happens at a later settlement date, "typically at the next NAV update", ranging **T+0 to T+X** depending on product. Midas justifies this as avoiding cash drag and blocking NAV-timing arbitrage ("stopping users from depositing right before a NAV update and withdrawing immediately after").

Accepted payment assets: **USDC, USDT, DAI, wETH, WBTC** (varies by product).

Instant-deposit capacity is capped per vault; when exhausted, the UI forces the user to Standard mode.

##### Redemption
- **Standard Redemption** — always **free of charge**. Requests accumulate and are processed after the next NAV price update. Cadence is product-specific and "can span several days or weeks". Some strategies require the request to land inside a **cut-off window** before the next price update to make that cycle. Per the midas.app footnote (2026-08-05): *"Standard redemptions are usually processed after **two price updates**"*, and settlement is **T+2 to T+X**. Processing price is normally the price in effect **at execution**, except **mF-ONE where it is the request-time price**. Midas explicitly states the displayed redemption window is "indicative and not binding" and that completion depends on the Strategy Manager setting aside funds — "any latency in that step … is not controlled by Midas."
- **Instant Redemption** — single atomic transaction: checks NAV → burns mTokens → returns stablecoin. Subject to available capacity in the liquidity pool and a fixed fee (see §8).

##### The liquidity engine — two designs
1. **Internal Liquidity Sleeve** (legacy design, still used for some products): up to ~10% of TVL parked in USDC or mTBILL. Creates cash drag; mTBILL's own atomic redemption is the backstop, so **mTBILL instant-redemption capacity is a shared constraint that can throttle every other mToken**.
2. **MSL — Midas Staked Liquidity** (the flagship design): a separate pool of third-party LP capital. On an instant redemption, the manager pulls USDC from MSL to pay the user (net of the instant fee) and burns the mTokens; this creates an **on-chain registered liability** from the portfolio to MSL, repaid once the manager liquidates the underlying. MSL is **senior to all mToken equity holders** and capped at **10% of TVL**, so per Midas's own footnote MSL LPs "would only incur losses in the extreme event that the underlying portfolio's total asset value declines by more than 90%". MSL LPs earn only the instant-redemption fees, taking no market risk. mSL TVL: **$31.00M** (midas.app/products, 2026-08-05).

##### Pricing / NAV / oracle
NAV = total value of reference portfolio ÷ mTokens outstanding. Explicitly **not pegged**: "this does not imply any form of pegging or flooring mechanism". Cadence daily → weekly → longer, per product. Process: strategy manager supplies valuation → Midas internal review against independent sources → fees deducted → **≥2 trained co-signers** → pushed to **Oracle Feed** contract (enforces min/max deviation bounds; high-deviation updates need a higher quorum) → **Datafeed** contract (validates heartbeat/freshness + hardcoded price boundaries) → consumed by minter/redeemer. Failure of any check reverts atomically. Payment tokens priced by **Chainlink and Pyth**, with a **universal tolerance band of 0.997–1.003 for stablecoins** acting as a depeg circuit breaker.

##### Custody
- **Assets never belong to the strategy manager.** "Assets always remain the property of Midas"; managers have discretionary trading authority but no title and no unilateral withdrawal right.
- **MPC custody via Fordefi and Fireblocks**, with **Blockaid** as a co-signer performing pre-execution transaction simulation. Managers trade only inside an MPC Workspace, restricted to a Midas-controlled destination whitelist, subject to an Approver Quorum combining manager signers + Midas signers.
- **Midas Controller** ([0x0312a9d1ff2372ddedcbb21e4b6389afc919ac4b](https://etherscan.io/address/0x0312a9d1ff2372ddedcbb21e4b6389afc919ac4b)) runs a **1-of-3 quorum**: 1 Safe multisig (≥4 signers, cold-wallet backed), 1 Fordefi MPC (≥4 participants), 1 Fireblocks MPC (≥4 participants).
- **Named third-party custodians (mTBILL only, per rwa.xyz)**: Custodian **Maerki Baumann & Co. AG** (Swiss private bank); Crypto Custodian **OZL Offenes Zollager in Liechtenstein AG**; Paying Agent **ATG Azimut Treuhandgesellschaft mbH**. Source: <https://app.rwa.xyz/assets/MTBILL> (2026-08-05). Equivalent named providers for mBASIS and the other products are gated behind a rwa.xyz login ("Log in to Unlock") — **UNVERIFIED**.
- Portfolio monitoring runs on **1Token** (PMS) with **DeBank** for wallet data.

##### Legal issuer entities + jurisdiction — precise
Midas uses **two** issuance structures (<https://docs.midas.app/llms-full.txt>, "Legal Structure"):

1. **German issuer — `Midas Software GmbH`**
   - Registered address: **Pappelallee 78/79, 10437 Berlin, Deutschland**. Represented by **Dennis Klaus Dinkelmeyer**. Contact team@midas.app, +49 30 754 39725. (Privacy Policy, effective 2023-06-07, and midas.app footer.)
   - This is the entity named on every prospectus: *"The documents below pertain to Midas Software GmbH as the legal issuer of the applicable mTOKENs."*
   - **No statutory compartmentalisation.** Midas states plainly: investors "should not assume that assets are ring-fenced at issuer level in the same way as under the Luxembourg securitisation framework." Some products add contractual collateral/security arrangements in favour of tokenholders.
   - LEI for the issuer per rwa.xyz: **984500BB00BN6D2B7C48**.
   - Regime for mTBILL per rwa.xyz: **German Electronic Securities Act (eWpG)**, domicile Germany, referencing the BMF.

2. **Luxembourg securitisation vehicle** (entity name **UNVERIFIED** — Midas never names it in the docs)
   - Issues under the **Luxembourg law of 22 March 2004 on securitisation**, giving **statutory asset segregation and bankruptcy remoteness** via **per-product compartments**.
   - Structured as an **orphan vehicle owned through a charitable trust**, with no shareholder link to other Midas entities, shielding investors from Midas group credit risk.

- **There is no "Midas RWA SPC", and no Liechtenstein or BVI *issuer*.** The Liechtenstein connection in the premise is real but sits at a different layer: (a) the **crypto custodian** is Liechtenstein-domiciled (OZL Offenes Zollager in Liechtenstein AG), and (b) the prospectus is approved by **"the FMA"** — per the midas.app footer: *"The approval of the prospectus by the FMA should not be understood as an endorsement of the quality of the offering."* Given the Liechtenstein custody leg this is most plausibly the **Liechtenstein Finanzmarktaufsicht**, whose EEA approval passports into the EU under the Prospectus Regulation — but **Midas never spells out which FMA, so the specific competent authority is UNVERIFIED** (Austria's FMA is the other candidate).
- **Prospectus status: LIVE and approved.** Midas publishes a **Base Prospectus** (three versions/vintages), per-product **Final Terms**, per-product **Key Investor Documents (KID)**, plus **Financial Statements** and **Cashflow Statements of the Issuer**. See <https://docs.midas.app/resources/legal-product-documentation> and <https://docs.midas.app/resources/legal-product-documentation/issuer-documents>. A KID is a PRIIPs artifact, confirming an EU/EEA retail-facing regulated offering.

##### What the token legally represents
**A debt security (note/bond) issued off a base-prospectus programme — NOT a fund share and NOT a direct claim on the assets.** Evidence:
- Midas calls them "**security tokens**" throughout and never "fund units"/"shares".
- The Base Prospectus + Final Terms + KID architecture is the classic structure for a **debt issuance programme**, not a collective investment scheme.
- The "Credit Risk" disclosure is decisive: *"the investors may be exposed to the **creditworthiness of the issuer**. For some security tokens a **qualified subordination agreement** may apply. The qualified subordination means that **interest payments and loan repayment to the tokenholder will rank below all other creditors** of the company in the event of insolvency, but above the shareholders. Additionally, the tokenholder **may not be able to assert claims** for interest payments or loan repayment if doing so would lead to the issuer's insolvency."* That is unambiguously subordinated **debt**, not equity or a segregated fund interest.
- Midas describes the token as tracking a "**reference portfolio**" — i.e. a *reference* obligation, the language of a structured note / tracker certificate.
- The German-issuer products are therefore closest to a **subordinated tracker note**; the Luxembourg-compartment products are **securitisation notes with statutory ring-fencing**. Investor protection differs materially between the two, which Midas acknowledges.

---

#### 4. Compliance, identity, and the exact token standard

##### KYC gate — yes at the primary market, no at the secondary market
Midas runs "**Technical Gates**" (<https://docs.midas.app/legal/eligibility-and-compliance>):
- **Geographic filtering** at DNS level plus IP intelligence.
- **Wallet screening** of every interacting wallet against global sanctions lists, plus "taint" analysis for proximity to mixers, known hacks, fraud.
- **KYC/AML on a risk basis** — "depending on the risk profile of a transaction or wallet, we may require investors to provide additional information", up to government ID checks and **Source of Wealth** reviews. So KYC is *conditional*, not universal, for open products.
- **Professional whitelisting** — certain strategies are legally restricted to professional/institutional investors and require manual onboarding + explicit wallet whitelisting before the smart contracts will interact (the "Get access" button state).
- **Market-abuse monitoring** for wash trading / price distortion.
- Midas reserves the right to "refuse service, block access, or **blacklist any actor, wallet, or entity**", and — notably — *"in extreme cases … Midas retains the ability to **pause an mToken for specific individual users**"*, i.e. per-address freezing.

##### Jurisdictional exclusions
- **U.S. persons excluded**: *"Midas tokens are not offered to citizens of, or residents in, the United States of America."* The site footer is emphatic: *"Not for the distribution to any U.S. Person… Midas DOES NOT sell its tokens to U.S. Persons or for the account or benefit of U.S. Persons."* This is a **Reg S**-style offshore posture (Midas does not use the words "Reg S" or "Regulation S" anywhere in its docs — **the specific exemption is UNVERIFIED**).
- Comprehensively sanctioned jurisdictions, sanctioned persons, and a discretionary "Restricted Countries" list are also blocked.
- **MiCA**: Midas never mentions MiCA. Correctly so — these are **security tokens (financial instruments)**, which fall **outside MiCA** and inside MiFID II / the Prospectus Regulation. That is consistent with the FMA-approved prospectus + KID (PRIIPs) stack. Any claim that Midas is "MiCA-compliant" would be a category error. **UNVERIFIED / not applicable.**
- Accredited/professional rules apply **per product**, not platform-wide.

##### EXACT token standard — verified from source, not from marketing
Read directly from Midas's own repo <https://github.com/midas-apps/contracts>:

- **`contracts/mToken.sol`** — the standard mToken:
  ```solidity
  abstract contract mToken is ERC20PausableUpgradeable, Blacklistable, IMToken
  ```
  It is OpenZeppelin **`ERC20PausableUpgradeable`** plus a **`Blacklistable`** mixin. `_beforeTokenTransfer` enforces only `_onlyNotBlacklisted(from)` and `_onlyNotBlacklisted(to)`. Author tag: **RedDuck Software**.
- **`contracts/mTokenPermissioned.sol`** — the restricted variant, "mToken with fully permissioned transfers":
  ```solidity
  abstract contract mTokenPermissioned is mToken   // adds _onlyGreenlisted(from) && _onlyGreenlisted(to)
  ```
  This one requires **both** sender and receiver to hold the greenlist (allowlist) role.
- Supporting access contracts: `access/Blacklistable.sol`, `access/Greenlistable.sol`, `abstract/WithSanctionsList.sol`, `access/MidasAccessControl.sol`, `access/MidasTimelockController.sol`.

**Conclusion — this confirms the research hypothesis exactly: Midas uses plain ERC-20 + allowlist/blocklist, NOT ERC-3643 and NOT ERC-1400.** There is no ONCHAINID, no identity registry, no compliance module, no partitioned balances anywhere in the repo. The default product is *blocklist-only* (freely transferable); the allowlist is an opt-in per-product upgrade. Midas markets this as "**Permissionless Transferability**": *"Once minted, an mToken is fully permissionless… freely transferred between wallets… traded on both decentralised and centralised exchanges… deposited as collateral in third-party protocols."* With the caveat: *"Certain products operate on a whitelist basis, which restricts who can subscribe or redeem directly through Midas. This does not affect the transferability of the token itself."*

**Which products are actually gated — measured on-chain, not claimed.** Reading `greenlistEnabled()` on each Ethereum vault (`eth_call`, 2026-08-05, block ~0x187efd1):

| Vault | greenlistEnabled | paused |
|---|---|---|
| **mF-ONE Issuance / Redemption** | **YES** | live |
| mTBILL (issuance, std redeem, instant redeem) | no | live |
| mBASIS, mEDGE, mMEV, mRe7YIELD, mHYPER, mAPOLLO, mM1-USD, mHyperBTC, mFARM | no | see §10 |

So **mF-ONE — the single largest product at $70.9M — is the permissioned one**, consistent with an asset-backed private-credit strategy limited to professional investors. Midas also commissioned a dedicated audit titled "**Permissioned Token**" (Côme Du Crest, 03/2026), confirming `mTokenPermissioned` is in production.

- **Cross-chain**: LayerZero **OFT** (`MidasLzOFT`, `MidasLzMintBurnOFTAdapter`, `MidasLzOFTAdapter`, `MidasLzVaultComposerSync`) and **Axelar** (`MidasAxelarVaultExecutable`). Bridge contracts hold Minter/Burner roles. Audited by Côme Du Crest 11/2025.
- **Solana**: a separate `contracts-solana` repo exists; the bug-bounty scope covers "core Ethereum **and Solana** smart contracts". Solana mTokens are therefore SPL, not ERC-20.
- **Role separation**: Minter role (deposit vault + OFT bridge, mint-only), Burner role (redemption vault + OFT bridge, burn-only), Pauser role (isolated, multisig-gated, manual only — no automatic triggers), Token Management role (manual mint/burn for OTC).
- **Pause granularity**: vault-level (deposits only / instant redemptions only / standard redemptions only / all) and token-level (freezes **all ERC-20 transfers**). **Upgrades are timelocked 48 hours.**

---

#### 5. Every chain deployed on

**DefiLlama lists 31 chains** (<https://api.llama.fi/protocol/midas-rwa>, 2026-08-05). Per-chain TVL on the *new* (collateral-location) methodology:

| Chain | TVL 2026-08-05 | | Chain | TVL |
|---|---|---|---|---|
| Ethereum | $75,928,849 | | Linea | $1,372 |
| Monad | $21,949,299 | | Katana | $546 |
| Hyperliquid L1 | $8,467,385 | | Unichain | $543 |
| Arbitrum | $5,219,603 | | Sonic | $475 |
| Plasma | $3,561,302 | | Avalanche | $123 |
| Etherlink | $126,575 | | Ink | $58 |
| Plume Mainnet | $65,529 | | Mantle | $54 |
| Base | $47,412 | | TAC | $49 |
| RSK (Rootstock) | $29,324 | | Bitcoin | $39 |
| Optimism | $21,611 | | Celo | $7 |
| Flare | $10,118 | | Sei | $2 |
| Binance (BNB) | $8,831 | | Berachain | $1 |
| Solana | $4,411 | | 0G, Polygon, XRPL EVM, Sapphire, Scroll, Sui | $0 |

**Chains present in Midas's own data but not in that 31-list:**
- **XRPL (native, non-EVM)** — mXRP is on "XRPL" and "BNB Chain" per the Midas vault API. DefiLlama lists "XRPL EVM" at $0.
- **Algora** — listed as an mTBILL chain by Midas's API; absent from DefiLlama entirely.
- **Robinhood Chain** — appears in DefiLlama's *fees* adapter chain list for midas-rwa but **not** in the TVL chain list.
- **Oasis Sapphire** — Midas has a full mTBILL deployment (token, oracle, issuance vault, instant redemption vault) documented; DefiLlama shows $0.
- DefiLlama's own banner: *"We are not tracking offchain positions or non EVM chains"* — so Solana/Sui/XRPL/Bitcoin figures are unreliable.

**Verified deployment breadth by product** (Midas API `blockchains` field): mTBILL is the widest — Ethereum, Base, Oasis Sapphire, Etherlink, Rootstock, Plume, Algora (7). mHYPER — Ethereum, Katana, Monad, Plasma. mEDGE — Ethereum, Plume, TAC, 0G, Monad. mRE7YIELD — Ethereum, Etherlink, 0G, TAC. mBASIS — Ethereum, Base, Etherlink, Plume. mMEV — Ethereum, Etherlink, Plume, 0G. mRE7ETH — Optimism only. mRE7SOL — Katana only. mXRP — XRPL + BNB Chain. mF-ONE, mGLOBAL, mM1-USD, mAPOLLO, mROX — Ethereum only. mGLO — Base only.

---

#### 6. TVL / AUM — and the three-way discrepancy

| Source | Figure | Date | What it actually measures |
|---|---|---|---|
| **midas.app site header** | **$581.64M** | 2026-08-05 | "outstanding supply of all mTokens **and Midas-powered Vault Tokens**" |
| **Midas vault API** (sum of 24 endorsed mTokens) | **$362,705,379** | 2026-08-05 | mToken NAV only |
| **Sum of `/sankey` totals across all 24** | **$379,092,053** | 2026-08-05 | mToken NAV (Midas's second endpoint) |
| **DefiLlama** | **$115,443,516** | 2026-08-05 | *classified on-chain collateral locations only* |
| Sum of per-product tiles on midas.app/products | **~$395.18M** | 2026-08-05 | mTokens + mSL |

- **ATH: $927,760,481 on 2025-10-27** (<https://api.llama.fi/protocol/midas-rwa>). Today $115,443,516 = **-87.56%**.
- **But that -87.56% is not a like-for-like number.** See §10 for the proof. On a **like-for-like basis (mToken supply/NAV, the old methodology)**: **$927.76M (2025-10-27) → $362.71M (2026-08-05) = **-60.9%**.
- **On Midas's own headline basis**: $581.64M today vs an unknown peak (Midas does not publish a historical series) — **peak on Midas's own basis is UNVERIFIED**.

**Flagged discrepancies:**
1. **Midas $581.64M vs DefiLlama $115.44M — a 5.0x gap on the same day.** Root causes: (a) DefiLlama counts only *classified on-chain* collateral, excluding `Unclassified` (see §10); (b) Midas's number additionally includes partner "Vault Tokens" — most visibly msyrupUSDp, shown as "**$4.55M / $318.38M**" where the $318.38M is the partner vault, not Midas mToken supply. Midas concedes the reconciliation problem in its own FAQ: *"I don't manage to reconcile the total TVL shown on your website. Why?"*
2. **Midas $362.71M (`/vaults`) vs $379.09M (`/sankey`) — a $16.4M gap between two Midas endpoints on the same day.** Largest single contributor: **mMEV $3.36M vs $10.10M**. Also mGLOBAL $60.51M vs $66.55M.
3. **mTBILL**: midas.app $55.49M / Midas API $56,635,310 / CoinGecko $55,486,586 / **rwa.xyz $52,292,283** (all 2026-08-05). Spread ≈ $4.3M.
4. **mBASIS — severe**: midas.app **$5.08M** and CoinGecko/Midas API agree at ~$5.08M, but **rwa.xyz reports $132,228** with only 109,296.23 tokens on Ethereum (2026-08-05). rwa.xyz's supply figure appears stale by ~38x. Source: <https://app.rwa.xyz/assets/MBASIS>. **Treat rwa.xyz mBASIS as unreliable.**
5. **DefiLlama data gap**: no TVL datapoints at all between **2025-11-11 and 2025-12-03**.

**TVL trajectory (DefiLlama, month-end):** 2024-07 $8.09M → 2024-12 $18.75M → 2025-03 $51.43M → 2025-06 $135.72M → 2025-08 $214.97M → **2025-09-30 $726.39M** (+39.9% in one day on Sep 30) → **2025-10-27 $927.76M (ATH)** → 2025-11-04 $909.81M → **2025-11-05 $850.24M (-6.5%)** → **2025-11-06 $684.15M (-19.5%)** → 2025-11-11 $657.88M → *[22-day gap]* → **2025-12-03 $252.24M (-61.7%, methodology change)** → 2026-03 $214.68M → 2026-05 $115.67M → 2026-08-05 $115.44M.

**Fees & revenue** (<https://api.llama.fi/summary/fees/midas-rwa>, 2026-08-05): Fees 24h **$49,520**; 7d **$216,136**; 30d **$1,735,977**; 1y **$31,949,057**; all-time **$34,471,068**. Protocol **Revenue** 24h **$0.12**; 7d **$860.12**; 30d **$6,053.12**; 1y **$182,240.12**; all-time **$221,116.12**. ⚠ **This understates Midas's true revenue**: DefiLlama's methodology counts only mint/redeem fees as revenue and states *"Management and performance fees are deducted before NAV publication"* — i.e. the management/performance fees, which are the real business model, are invisible to DefiLlama and are booked inside NAV. **Midas's actual revenue is UNVERIFIED.**

**Market caps (CoinGecko, 2026-08-05, <https://api.coingecko.com/api/v3/simple/price>):** mF-ONE $71,497,742 ($1.11); mTBILL $55,486,586 ($1.068); mHYPER $37,470,193 ($1.12); mRe7YIELD $8,179,523 ($1.072); mMEV $3,364,730 ($1.14); mEDGE $2,314,422 ($1.13).

---

#### 7. Feature list — what a user can actually DO

1. **Browse & filter products** by category, denomination (USD/BTC/ETH/SOL/XRP), strategy manager, network, integrations; sort by TVL / 7D APY / 30D APY.
2. **Connect wallet** and pass automated screening (geo, sanctions, taint, and — for gated products — greenlist).
3. **Subscribe** with USDC/USDT/DAI/wETH/WBTC, in **Instant** (atomic mint at current NAV) or **Standard** (queued to next NAV) mode.
4. **Request access** ("Get access") for professional-investor-restricted products, submitting a wallet address for manual whitelisting.
5. **Hold** the mToken and accrue yield purely through **NAV appreciation** (no rebasing, no separate yield claim).
6. **Redeem** — Standard (free, T+2..T+X, processed after ~2 price updates) or Instant (fee, capacity-limited, atomic to stablecoin).
7. **Transfer freely** — send to any wallet, trade on DEX/CEX, deposit into third-party protocols (except greenlisted products like mF-ONE).
8. **Use as DeFi collateral** — borrow on Morpho/Euler, LP on Curve, trade yield on Pendle, leverage on Gearbox (see §11).
9. **Claim ecosystem rewards** — points/emissions earned by the underlying strategy are "crystallised" into stablecoins, converted into extra mTokens, and distributed **via Merkl** pro-rata by holding period, claimable on midas.app. **6-month claim window.** Works even while the mToken is deposited in a lending protocol.
10. **Portfolio page** (new feature) — positions, performance and activity across every product in one view (<https://midas.app/portfolio>).
11. **Transparency dashboard** — real-time asset allocations, protocol exposures and the actual on-chain wallets backing each token (<https://midas.app/transparency?token=mtbill>).
12. **Liquidity dashboard** — how much instant liquidity each mToken currently has (<https://midas.app/liquidity#liquidity-profile>).
13. **Provide liquidity to MSL** — institutions can supply USDC to the senior instant-redemption facility and earn the fees (contact-gated, not self-serve).
14. **Independently verify** — read contract state (`totalSupply`, `lastAnswer`, `minAmount`, `instantDailyLimit`, `instantFee`, `greenlistEnabled`, `paused`), inspect daily IPFS integrity reports, audit the Attestation Engine at [0x2D6e9F608807436DE5D9603B00Abe3FEd1Bc809d](https://etherscan.io/address/0x2d6e9f608807436de5d9603b00abe3fed1bc809d), track upgrades in the public Notion registry.
15. **Read legal docs** — Base Prospectus, Final Terms, KID, issuer financial and cashflow statements, per product.

---

#### 8. Fee model — how Midas makes money

**Four documented fee types** (<https://docs.midas.app/methodology-and-definitions>):
- **Management fee** — a % of NAV, accruing at each NAV update. Rate is set per product in the **Pricing Supplement / Final Terms**, not in the public docs. **Per-token bps: UNVERIFIED for every product except mTBILL and mBASIS.**
- **Performance fee** — % of positive returns above a **high-water mark**; HWM reset periodicity varies by strategy.
- **Instant redemption fee** — *"typically ranging from **20 to 100 basis points**"*, paid to compensate MSL liquidity providers. Standard redemption is **always free**.
- **Minting/issuance fee** — *"usually free"*; a small fee may apply for less common payment tokens, and a free alternative is always offered.
- Plus: "additional fees, transaction costs and other deductions may accrue within the underlying assets themselves."

**Verified on-chain fee parameters** (`eth_call` on Ethereum vaults, 2026-08-05; contract constant `ONE_HUNDRED_PERCENT = 100 * 100 = 10000`, so **1 unit = 1 bp**):

| Product | Mint fee | Instant redemption fee | Instant daily limit | Issuance status |
|---|---|---|---|---|
| **mTBILL** | **0.00%** | **0.07% (7 bp)** | 10,000,000 | live |
| **mBASIS** | 0.00% | **0.50% (50 bp)** | 100,000 | live |
| **mEDGE** | 0.00% | **0.50%** | 100,000 | live |
| **mMEV** | 0.00% | **0.50%** | 100,000 | **PAUSED** |
| **mRe7YIELD** | 0.00% | **0.50%** | 100,000 | **PAUSED** |
| **mFARM** | 0.00% | 0.00% | 100,000 | **PAUSED** |
| **mAPOLLO** | 0.00% | **0.50%** | 100,000 | live |
| **mM1-USD** | 0.00% | **0.50%** | (uint256 max) | live |
| **mHYPER** | 0.00% | **0.50%** | 1,000,000 | live |
| **mHyperBTC** | 0.00% | **0.30% (30 bp)** | 15 (BTC) | live |
| **mF-ONE** | **0.10% (10 bp)** | **1.00% (100 bp)** | 30,000,000 | live (greenlisted) |

This confirms the documented 20–100 bp band empirically, with mTBILL far cheaper (7 bp) and mF-ONE at the ceiling (100 bp).

**Published management/performance fees:**
- **mTBILL** — management **0%**, performance **0%**, subscription **0%**, redemption **0%** (<https://app.rwa.xyz/assets/MTBILL>, 2026-08-05). mTBILL is effectively a loss-leader / liquidity utility.
- **mBASIS** — management **0%**, **performance 20%**, subscription **0%**, redemption **0.50%** (<https://app.rwa.xyz/assets/MBASIS>, 2026-08-05). ⚠ The 0.50% matches the on-chain `instantFee` exactly, so rwa.xyz's "redemption 0.50%" is the *instant* fee; standard redemption remains free.
- All other products: **UNVERIFIED** (locked in per-product Pricing Supplement PDFs).

**How Midas makes money — synthesis.** Primarily **management + performance fees deducted from NAV before publication** (invisible on-chain and to DefiLlama), shared with the strategy manager; secondarily **instant-redemption fees** (though these are explicitly routed to MSL liquidity providers, not necessarily to Midas) and occasional mint fees on exotic payment tokens. DefiLlama's measured protocol revenue of **$221,116 all-time** is therefore a floor, not the real figure. **Midas's fee split with strategy managers, and its actual P&L, are UNVERIFIED** — though issuer financial statements are published as PDFs at <https://docs.midas.app/resources/legal-product-documentation/issuer-documents> (not parsed for this research).

---

#### 9. Customer type + named integrations

**Target customers** (<https://docs.midas.app/legal/eligibility-and-compliance>): institutional asset managers, **DAO treasuries** diversifying into RWAs, high-net-worth individuals ("crypto whales"), and sophisticated retail. Midas requires users to be "crypto-educated" and "risk-aware". Practically, the dominant customer is **DeFi lending-market curators and their depositors** — Midas's real distribution channel is being accepted as collateral, not direct retail subscription.

**Named strategy managers (supply side):** BlackRock, Superstate, Fasanara Capital, Hyperithm, Edge Capital, Re7 Labs, Apollo Crypto, RockawayX, M1 Capital, MembersCap, Plasma.

**Named DeFi integrations (from midas.app/products badges, 2026-08-05):** Morpho (mF-ONE, mGLO, mHYPER, mM1-USD, mHyperBTC, mAPOLLO, mBASIS, mEDGE), **Aave** (mGLOBAL), Pendle (mTBILL, mHYPER, mHyperBTC, mAPOLLO, mEDGE), Curve (mTBILL, mRe7YIELD, mBASIS), Gearbox (mTBILL, mRe7YIELD, mBASIS), Euler (mHYPER, mAPOLLO, mEDGE), Stargate (mHyperBTC), Strata (mM1-USD).

**Named curators verified live on Morpho (2026-08-05, api.morpho.org):** **Steakhouse Financial** (Smokehouse USDC), **MEV Capital** (Usual Boosted USDC), **Clearstar** (Clearstar USDC Reactor, Yield Clearstar USDC), **Hyperithm** (Hyperithm USDC Apex). *Gauntlet was not found with live Midas exposure.*

**Named infrastructure partners:** Chainlink (price feeds + **CRE** for attestations), Pyth (price feeds), **LlamaRisk** (co-developed the SAVE verification framework; independent on-chain verifier), **vlayer** (TLS-notarisation of NAV disclosure emails), **Canary** (independent verifier), **Fordefi** + **Fireblocks** (MPC custody), **Blockaid** (transaction simulation co-signer), **1Token** (portfolio management system), **DeBank** (wallet data), **Merkl** (reward distribution), **Pinata/IPFS** (integrity reports), **Sherlock** + **Cantina** (bug bounty), **RedDuck Software** (smart contract development), Cloudflare Enterprise (edge security), LayerZero + Axelar (bridging).

**Chain/ecosystem partners** who funded or hosted deployments: Oasis Foundation (a $5M grant, Dec 2024), Plume, Etherlink (Tezos), Monad, Plasma, Katana, TAC, 0G, Rootstock, XRPL, Hyperliquid, Algora.

---

#### 10. Known limitations, criticisms, incidents

##### 10a. The TVL "collapse" — proven to be mostly a methodology change
This is the most important finding in the report.

- **The DefiLlama adapter was rewritten on 2025-12-03.** Commit history of `projects/midas/index.js` (<https://api.github.com/repos/DefiLlama/DefiLlama-Adapters/commits?path=projects/midas/index.js>): the last commit under the old design was **2025-10-28** ("MidasRWA: Plasma, 0g, bsc and new ethereum vaults", #16862); it was replaced on **2025-12-03** by "**Add: Midas (#17264)**" from a different author (0xpeluche), then tweaked 2026-03-02/03-11/03-13.
- **Old adapter (commit `02c4336c65c1a88b43c0dae1e0eb2eff5c856d33`)**: a hardcoded `config` object mapping each chain to each mToken address — it summed **mToken token supply × price**.
- **New adapter**: calls `https://api-midas.deltay.xyz/vaults?scope=endorsed`, pulls each vault's `/sankey`, and sums `navUsd` **only for entries whose `locationName` is a classified on-chain protocol** — with an explicit `PROTOCOL_BLACKLIST = { all: ['Unclassified'] }`.
- **Proof from the data itself**: DefiLlama's `tokensInUsd` series shows every per-token series (MHYPER, MF-ONE, MTBILL, MMEV, MEDGE, …) terminating at exactly **$0** and being replaced by a single synthetic bucket labelled **"USDT"** which holds the entire $115,443,517. A protocol whose TVL is 100% labelled "USDT" is not reporting token supply.
- **Quantified reconciliation (2026-08-05)**: Midas total NAV across all 24 products = **$379,092,053**; of that, **$261,235,816 (68.9%)** sits in `Unclassified` locations and is excluded; the classified remainder = **$117,856,237** ≈ DefiLlama's **$115,443,516**. The gap is fully explained.
- **Therefore**: ATH $927.76M (old basis) vs $115.44M (new basis) is apples-to-oranges. **Like-for-like decline is $927.76M → $362.71M = -60.9%**, still severe but a third smaller than the headline.

##### 10b. Extreme opacity — 68.9% of the portfolio is "Unclassified" in Midas's own transparency feed
Computed from `https://api-midas.deltay.xyz/vaults/{token}/sankey` for all 24 products, 2026-08-05:

| Product | NAV | Unclassified | % opaque |
|---|---|---|---|
| **mF-ONE** (largest product) | $70,889,321 | $70,711,371 | **99.7%** |
| **mGLOBAL** | $66,551,722 | $66,091,584 | **99.3%** |
| **mGLO** | $40,282,618 | $40,282,516 | **100.0%** |
| **mM1-USD** | $27,091,335 | $27,091,299 | **100.0%** |
| **mRE7ETH** | $9,212,964 | $9,193,521 | **99.8%** |
| **mRE7YIELD** | $9,065,172 | $9,012,293 | **99.4%** |
| **mROX** | $6,662,991 | $6,605,817 | **99.1%** |
| **mHyperBTC** | $19,363,442 | $14,568,258 | 75.2% |
| **mRE7BTC** | $817,585 | $697,524 | 85.3% |
| **mBASIS** | $5,077,776 | $2,222,394 | 43.8% |
| **mEDGE** | $2,622,493 | $948,273 | 36.2% |
| **mAPOLLO** | $7,999,787 | $2,636,436 | 33.0% |
| **mHYPER** | $39,154,087 | $10,040,526 | 25.6% |
| **mTBILL / msyrupUSDp / mMEV / mFARM / mevBTC** | — | $0 | **0.0%** |
| **AGGREGATE** | **$379,092,053** | **$261,235,816** | **68.9%** |

This is the sharpest criticism available and it is **self-reported**: Midas markets "Asset Transparency" and an "Attestation Engine", yet its own API cannot classify where **~$261M — nearly 7 of every 10 dollars** — is held. The three largest products (mF-ONE, mGLOBAL, mGLO — **all Fasanara**, together **$177.7M, 47% of the book**) are **99.3–100% opaque**. Midas's own caveat applies: *"The Midas Attestation Engine is currently being rolled out and may not be available for all products yet"* and *"Independent onchain verification … does not yet apply to all mTokens … and does not currently condition the onchain price update."* Note this is partly structural — off-chain private credit genuinely has no on-chain footprint — but it means the "verifiable, on-chain, transparent RWA" pitch does not hold for the majority of assets.

Where assets *are* classified, notable concentrations: **mHYPER holds $17,476,658 in Morpho V2 on Monad** (chain 143) — 44.6% of that product — plus Hypercore $6.56M, Fluid $2.13M (Arbitrum) / $1.80M (Plasma) / $0.70M (Ethereum), Kamino $3,866 (Solana). **mEDGE** sits on Lighter ($947,120), Hypercore ($672,783), Gearbox on Monad ($31,399), Ethena, flare.

##### 10c. Confirmed incident: mF-ONE / Fasanara loss, 2025-12-03
**DefiLlama's own metadata carries an explicit annotation**: `dimensions.fees.genuineSpikes = [["2025-12-03", "Midas mF-ONE suffered a 2% loss"]]` (<https://api.llama.fi/protocol/midas-rwa>, field verified 2026-08-05). This is a **confirmed ~2% NAV writedown on mF-ONE dated 2025-12-03**, flagged by DefiLlama as a genuine (non-artifact) event.

- **Root cause: UNVERIFIED.** No public post-mortem was retrievable. All general web search was unavailable for this research (WebSearch budget exhausted; DuckDuckGo HTML/lite and searx.be all returned zero results or bot-challenges; docs.midas.app returns 403 to direct crawlers).
- **Circumstantial context**: mF-ONE is Fasanara Capital asset-backed credit, 99.7% off-chain/unclassified, is the **only greenlisted (permissioned) product**, carries the **highest instant-redemption fee (1.00%)**, the **highest instant daily limit ($30M)**, and is the **only product where the redemption processing price is the request-time price rather than the execution price** — a bespoke term that materially shifts NAV-movement risk onto the redeeming holder. Midas also singles out mF-ONE by name in its site-wide footnote. Together these read as a product that required special handling.
- Fasanara exposure is now **larger, not smaller**: mF-ONE $70.89M + mGLOBAL $60.51M + mGLO $40.28M = **$177.68M, ~47% of total mToken NAV**, all under one manager, all ~99%+ opaque. **This single-manager concentration is the largest identifiable risk in the book.**

##### 10d. November 2025 stress — strong timing correlation with the Stream Finance / Elixir deUSD collapse
Stream Finance's collapse and the Elixir deUSD unwind occurred in **early November 2025**. Midas's data lines up precisely:

- DefiLlama TVL: 2025-11-04 $909.81M → **2025-11-05 $850.24M (-6.5%)** → **2025-11-06 $684.15M (-19.5%)** → 2025-11-07 $653.57M. **~$256M (-28%) left in 72 hours.**
- Per-token peaks cluster exactly on those dates (DefiLlama `tokensInUsd`): **MHYPER peaked 2025-11-04 at $280,196,902**; **MRE7YIELD peaked 2025-11-05 at $26,515,040**; **MSYRUPUSDP peaked 2025-11-08 at $202,148,512**; **MRE7BTC peaked 2025-11-04 at $1,931,485**; **MEVUSD peaked 2025-11-08 at $2,004,957**. Five products topping out within a four-day window is a redemption wave, not coincidence.
- Then DefiLlama recorded **no data at all from 2025-11-11 to 2025-12-03** — a 22-day blackout in the middle of the stress event.
- **Direct Midas exposure to Stream Finance or Elixir deUSD: UNVERIFIED.** Midas has never published a statement confirming or denying it, and no such statement was retrievable. Importantly, Midas's documented policy is that it pauses **proactively** even without exposure: *"We may pause deposit and redemption facilities in the event of … external depeg events, external bad debt events … This precautionary measure can be enacted **even when Midas has no direct exposure to the incident**."* So a pause in Nov 2025 would not by itself prove exposure. **Do not assert Midas held Stream/deUSD without further evidence.**
- What *is* certain is that Midas's customers were the curators at the centre of that crisis (Re7, MEV Capital, Steakhouse, Edge Capital), and the products managed by those curators are the ones that subsequently collapsed.

##### 10e. Per-product collapses (like-for-like, old DefiLlama methodology peak → current NAV)

| Product | Peak (date) | Now (2026-08-05) | Change |
|---|---|---|---|
| **mevBTC** | $19,845,674 (2025-10-28) | $1,081 | **-99.99%** |
| **mFARM** | $17,565,343 (2025-10-31) | $37,674 | **-99.8%** |
| **mXRP** | $32,913,027 (2025-10-07) | $728,747 | **-97.8%** |
| **mEDGE** | $58,906,612 (2025-07-11) | $2,357,466 | **-96.0%** |
| **mMEV** | $92,538,787 (2025-08-29) | $3,362,888 | **-96.4%** |
| **mBTC** | $12,281,931 (2025-10-07) | $21,008 | **-99.8%** |
| **msyrupUSD** | $19,797,006 (2025-10-25) | $320,503 | **-98.4%** |
| **msyrupUSDp** | $202,148,512 (2025-11-08) | $4,549,122 (mToken) | **-97.7%** |
| **mHYPER** | $280,196,902 (2025-11-04) | $38,070,062 | **-86.4%** |
| **mAPOLLO** | $33,990,470 (2025-10-08) | $8,002,455 | **-76.5%** |
| **mRE7YIELD** | $26,515,040 (2025-11-05) | $9,075,652 | **-65.8%** |
| **mBASIS** | $12,926,427 (2025-08-05) | $5,079,675 | **-60.7%** |
| **mF-ONE** | $168,973,233 (2025-10-31) | $70,889,808 | **-58.0%** |
| **mTBILL** | $29,084,679 (2025-10-23) | $56,635,310 | **+94.7%** ✅ |

**Reading**: the collapse is concentrated in the **market-neutral crypto** book. Both **Edge Capital** products were effectively wiped out (mEDGE -96.0%, mBASIS -60.7%) — the mEDGE peak predates the November crisis by four months, so its decline began earlier. Both **RockawayX** products fell ~96% (mMEV). **mTBILL, the only pure-treasury product, grew 94.7%** — a flight to quality within Midas's own book. ⚠ Caveat: old-methodology per-token figures did not cover every chain, so these are directional.

##### 10f. Products currently closed
Verified on-chain 2026-08-05: **mRe7YIELD issuance PAUSED**, **mMEV issuance PAUSED**, **mFARM issuance PAUSED**. Redemptions remain open on all three. A paused issuance vault with an open redemption vault is a product in **run-off**. Both Re7 and RockawayX flagship products are in this state. **mRE (MembersCap reinsurance) shows $0.00 TVL** — announced but never funded.

##### 10g. Structural limitations
- **No statutory ring-fencing on the German issuer.** Midas Software GmbH products expose holders to issuer credit risk with **qualified subordination** — tokenholders rank **below all other creditors** in insolvency and cannot enforce claims that would themselves cause the issuer's insolvency. Only the (unnamed) Luxembourg compartments get statutory segregation.
- **Not a peg.** NAV can fall; Midas states explicitly there is "no pegging or flooring mechanism". mTokens are appreciating-price tokens, so any integration that assumes $1 is mispriced.
- **Discretionary pause powers, no automatic triggers.** Midas can pause deposits, instant redemptions, standard redemptions, or all ERC-20 transfers — and can **freeze individual users' tokens**. All manual, multisig-gated.
- **Market Disruption Events** can suspend the valuation date and redemptions indefinitely when a reliable NAV cannot be established.
- **Instant liquidity is capped at 10% of TVL** and shared — mTBILL's instant capacity backstops other products' sleeves, so a run on one token can drain another's liquidity.
- **Manager discretion is the dominant risk.** Midas holds title and sets guardrails but the strategy managers run leveraged, market-neutral crypto books on venues like Hypercore, Lighter, Fluid and Morpho.
- **Centralised oracle.** NAV originates from the strategy manager, is validated by Midas internally, and is pushed by 2 Midas co-signers. Independent verification "does not currently condition the onchain price update."
- **1-of-3 controller quorum** — any single one of Safe / Fordefi / Fireblocks can act. Fault-tolerant by design, but it means compromise of one provider's threshold is sufficient.
- **DefiLlama depends on a Midas-controlled API** (`api-midas.deltay.xyz`) rather than on-chain reads — the issuer effectively controls its own reported TVL.
- **No hacks recorded.** DefiLlama `hacks: []`. No regulatory enforcement action against Midas was found. **Note: absence of evidence here is weak — general web search was unavailable for this research.**

##### 10h. Audits & bug bounty
Audits (<https://docs.midas.app/resources/audits>): Côme Du Crest — mToken burner integration verification (07/2026), mToken min balance (07/2026), **Permissioned Token (03/2026)**, Vault Strategy Integration incl. Aave/Morpho/mToken (03/2026), LayerZero & Axelar Bridge (11/2025), Vaults Max Supply (08/2025), Vaults and Oracle (07/2025), Redemption vault USTB (Q2 2025). Sherlock — Growth Oracle (08/2025), [contest #495 (Aug 2024)](https://audits.sherlock.xyz/contests/495), Minter/Redeemer Q2 2024 (×2), [contest #332](https://audits.sherlock.xyz/contests/332/report). Legacy: Hacken #1 and #2.
Bug bounty: **$1,000,000 pool, up to $500,000 per critical**, on [Cantina](https://cantina.xyz/bounties/d77405e5-99ce-4ba5-846c-885820b030e1) and [Sherlock](https://audits.sherlock.xyz/bug-bounties/122). Scope: Ethereum + Solana contracts, production configs, and the web interface.

---

#### 11. Composability — what actually accepts mTokens as collateral today

**Morpho — verified live via api.morpho.org, 2026-08-05.** 25 markets exist with a Midas mToken as collateral; **$28,186,352 total borrowed**. But it is extremely concentrated — three markets are 97.7% of it:

| Collateral / Loan | LLTV | Supplied | Borrowed | Utilisation | Supplying vaults (curator) |
|---|---|---|---|---|---|
| **mF-ONE / USDC** | 91.5% | $19,304,035 | **$17,432,686** | 90.3% | Clearstar USDC Reactor (**Clearstar**), Smokehouse USDC (**Steakhouse Financial**), Usual Boosted USDC (**MEV Capital**) |
| **mM1-USD / USDC** | 86.0% | $8,425,921 | **$7,644,360** | 90.7% | **none — direct suppliers only** |
| **mHyperBTC / USDC** | 77.0% | $2,732,844 | **$2,473,239** | 90.5% | Hyperithm USDC Apex (**Hyperithm**) |
| mHYPER / USDC | 77.0% | — | $370,735 | — | — |
| mAPOLLO / USDC | 86.0% | — | $221,592 | — | — |
| mHYPER / USDC | 86.0% | — | $43,264 | — | Usual Boosted USDC (MEV Capital) |
| mHyperBTC / cbBTC | 86.0% | — | $221 | — | — |
| mMEV / USDC | 91.5% | — | $221 | — | — |
| mTBILL / verUSDC | 96.5% | — | $17 | — | — |
| mMEV/USDC 86%, mMEV/USR, mBASIS/USDC ×2, mTBILL/USDC ×5, mEDGE/USDC ×2, mRe7YIELD/USDC, mF-ONE/AUSD, mMEV/USD0, mM1-USD/USDC, mHYPER/USDC | 86–98% | — | **≤ $5 each** | — | Yield Clearstar USDC (Clearstar), Pocky's High Yield USDC (Base) |

**Key observations:**
- **All three live markets sit at ~90% utilisation** — near-fully drawn, meaning lenders cannot exit without borrowers repaying. In a stress event these are the first things to gap.
- **91.5% LLTV on mF-ONE** is aggressive for an asset that is 99.7% off-chain, redeemable only at request-time NAV, and permissioned (liquidators must be greenlisted to receive the collateral).
- **Public curated-vault exposure is tiny — only $682,664 total** (Usual Boosted USDC $426,371 + Smokehouse USDC $192,902 into mF-ONE; Usual Boosted $46,263 into mHYPER; Yield Clearstar $15,067 + Pocky's $2,060 into mBASIS on Base). So the **$17.4M lent against mF-ONE and $7.6M against mM1-USD is overwhelmingly *direct*, non-curated supply** — mM1-USD has **zero** supplying vaults. That points to a small number of large, possibly related-party lenders rather than broad market acceptance.
- **Circularity worth noting**: mHYPER deploys **$17.48M into Morpho V2 on Monad** while Midas mTokens are simultaneously collateral for **$28.19M borrowed on Morpho**. Midas is both a large supplier to and a large borrower against the same protocol.

**Other protocols:**
- **Aave** — Midas shows an Aave badge for **mGLOBAL** ($60.51M), and ships `DepositVaultWithAave.sol` / `RedemptionVaultWithAave.sol` plus a dedicated 03/2026 audit of Aave vault integration. Live Aave market size **UNVERIFIED**.
- **Euler** — badged by Midas for mHYPER, mAPOLLO, mEDGE. The public Euler API returned only 9 mainnet vaults with **zero** Midas matches; **live Euler exposure UNVERIFIED**.
- **Pendle** — badged for mTBILL, mHYPER, mHyperBTC, mAPOLLO, mEDGE. Queried Pendle's active-markets API on chains 1 / 8453 / 999 (2026-08-05): **no active Midas markets found**. Midas maintains a `Pendle-SY-Public` repo, last updated **2025-04-16**. **Pendle integration appears dormant/expired.**
- **Curve** — badged for mTBILL, mRe7YIELD, mBASIS. Pool sizes **UNVERIFIED**.
- **Gearbox** — badged for mTBILL, mRe7YIELD, mBASIS; mEDGE holds $31,399 of collateral *in* Gearbox on Monad. **UNVERIFIED** as a live borrowing venue for mTokens.
- **Spark** — **no evidence of any Midas integration.** Not badged, not found on-chain.
- **Stargate** (mHyperBTC) and **Strata** (mM1-USD) badged; sizes **UNVERIFIED**.
- Native contract-level integrations built by Midas: `DepositVaultWithMorpho`, `RedemptionVaultWithMorpho`, `DepositVaultWithAave`, `RedemptionVaultWithAave`, `RedemptionVaultWithBUIDL` (**BlackRock BUIDL**), `DepositVaultWithUSTB` / `RedemptionVaultWithUSTB` (**Superstate USTB**), `RedemptionVaultWithSwapper`, `AcreAdapter`. Chainlink-compatible adapters exist for Pyth, Stork, Band, wstETH, weETH, rsETH, ERC-4626, **Syrup (Maple)**, Mantle LSP, BeHype, yINJ.

**Bottom line on composability**: real but shallow and concentrated. **$28.19M borrowed against a $362.7M book = ~7.8% of Midas's supply is actually doing anything in DeFi**, ~62% of that against a single opaque asset (mF-ONE), largely from non-curated direct lenders, at ~90% utilisation.

---

#### 12. Funding, backers, team

From DefiLlama's `raises` field (<https://api.llama.fi/protocol/midas-rwa>) — **three rounds, $63.75M total**:

| Date | Round | Amount | Lead investors | Other investors |
|---|---|---|---|---|
| **2024-03-30** | (seed, unlabelled) | **$8.75M** | **BlockTower Capital, Framework Ventures, HV Capital** | Coinbase Ventures, Ledger, GSR, Hack VC, 6th Man Ventures, Axelar, FJ Labs, PeerCapital |
| **2024-12-04** | Grant | **$5M** | **Oasis Foundation** | — (chains: Ethereum, Base) |
| **2026-03-30** | **Series A** | **$50M** | **RRE Ventures, Creandum** | Framework Ventures, HV Capital, Cathay Ledger Fund, North Island Ventures, Coinbase Ventures, **Franklin Templeton**, GSR Markets |

Notable: **Franklin Templeton** — a direct competitor in tokenised treasuries (BENJI) — invested in the Series A. **Framework Ventures and HV Capital** followed on from seed to Series A. The $50M Series A closed on **2026-03-30**, i.e. **after** the November 2025 stress and the mF-ONE loss, and after TVL had fallen from its peak.

**Team:** **Dennis Klaus Dinkelmeyer** is the named legal representative / managing director of Midas Software GmbH (Privacy Policy, docs.midas.app). Wider team composition, headcount and other founders are **UNVERIFIED** — Midas publishes no team page in its docs and general web search was unavailable for this research.

**Corporate/contact:** Midas Software GmbH, Pappelallee 78/79, 10437 Berlin, Germany · team@midas.app · +49 30 754 39725.

**Official channels:** <https://midas.app> · <https://docs.midas.app> · <https://x.com/midasrwa> · <https://t.me/midasrwa> · <https://discord.gg/midasrwa> · <https://www.linkedin.com/company/midasrwa> · <https://github.com/midas-apps> · <https://midas.sumcap.xyz/> · <https://defillama.com/protocol/midas-rwa> · <https://www.coingecko.com/en/categories/midas-liquid-yield-tokens>.
Upgrade tracker: [Notion SmartContract Upgrades Public Tracker](https://ludicrous-rate-748.notion.site/SmartContract-Upgrades-Public-Tracker-25b59c617f1980b686dee497cd18ceee).
Attestation Engine: [0x2D6e9F608807436DE5D9603B00Abe3FEd1Bc809d](https://etherscan.io/address/0x2d6e9f608807436de5d9603b00abe3fed1bc809d) (Ethereum). Midas Controller: [0x0312a9d1ff2372ddedcbb21e4b6389afc919ac4b](https://etherscan.io/address/0x0312a9d1ff2372ddedcbb21e4b6389afc919ac4b).

---

#### Method notes & unresolved items

**Tooling constraints encountered:** WebSearch budget was exhausted before this research began. `docs.midas.app` and `midas.app` return **403** to both plain curl and WebFetch; all documentation was obtained via `curl -A "Mozilla/5.0" https://docs.midas.app/llms-full.txt` (194,256 bytes, 2,461 lines — the complete docs) and via Jina Reader (`r.jina.ai`) for rendered pages. Python's `urllib` is sandbox-blocked for outbound HTTP; all RPC and API calls were made with `curl`. **All general web search was unavailable**: DuckDuckGo HTML and lite endpoints returned zero parseable results, and searx.be served a bot challenge. This is the reason §10c and §10d could not be pushed further.

**Primary sources used:** docs.midas.app/llms-full.txt · api.llama.fi/protocol/midas-rwa · api.llama.fi/summary/fees/midas-rwa · api-midas.deltay.xyz/vaults (Midas's own vault + sankey API) · api.morpho.org/graphql · api.coingecko.com · app.rwa.xyz/assets/MTBILL and /MBASIS · raw.githubusercontent.com/midas-apps/contracts · api.github.com (DefiLlama-Adapters commit history + adapter source at two revisions) · Ethereum JSON-RPC `eth_call` via ethereum-rpc.publicnode.com · api.openchain.xyz / 4byte.directory (selector resolution).

**Explicitly UNVERIFIED:** the Luxembourg securitisation vehicle's legal name; which national **FMA** approved the prospectus (Liechtenstein most likely, Austria possible); whether Reg S specifically is the exemption relied on; **minimum investment amounts** (the `minAmount()` selector `0xdc9d3b8d` from 4byte.directory did not resolve against the live vaults — likely a selector collision; the value is public via `minAmount()` on `ManageableVault.sol` line 123 but could not be read); per-product **cut-off times**; management/performance fees in bps for every product except mTBILL (0%/0%) and mBASIS (0%/20%); the root cause of the 2025-12-03 mF-ONE 2% loss; whether Midas had direct Stream Finance / Elixir deUSD exposure; live Aave / Euler / Curve / Gearbox / Stargate / Strata market sizes; named custodians for products other than mTBILL; Midas's true revenue and its fee split with strategy managers; team composition beyond the managing director.

---

### Addendum C — Spiko: deep-dive supersession

*Appended 2026-08-05. Full re-research of Spiko from primary sources (docs.spiko.io, Spiko's Public API and dashboard, Spiko's blog, the spiko-tech GitHub contract repos, Starknet and Solana RPC reads, and AMF/fund records). **Where it conflicts with the Spiko section in the body, this section governs.** It resolves the two questions Addendum A left open — what SAFO is, and what the unlabelled Starknet balance is — and confirms there is no double-counting between Spiko's fund lines.*

### Spiko — full dossier (supersedes the body section)

*Research date: 2026-08-05. Every figure carries a date and a source URL. Figures I could not verify are marked **UNVERIFIED**. Cross-source discrepancies are shown with both numbers.*

**Primary sources used (all fetched 2026-08-05):**
- Spiko Public API (no auth): `https://public-api.spiko.io/v0` — funds, share classes, AUM totals, NAV, yields. Docs: https://docs.spiko.io/developers/public_api/getting_started
- Spiko Open Data dashboard: https://data.spiko.io/ and https://data.spiko.io/web3 (Dune-powered)
- Spiko Tech Docs: https://docs.spiko.io/
- **Spiko SICAV Prospectus + Articles of Association, publication date 29 July 2026**: https://cdn.spiko.finance/legal_docs/EN/Prospectus_Spiko_SICAV_EN.pdf
- Spiko blog: https://www.spiko.io/blog
- DefiLlama: https://api.llama.fi/protocol/spiko
- rwa.xyz: https://app.rwa.xyz/assets/EUTBL , https://app.rwa.xyz/assets/USTBL
- On-chain RPC reads (Starknet Lava, Arbitrum, Etherlink, Solana mainnet-beta) — see §"SAFO / SPKCC finding"
- Morpho GraphQL API: `https://api.morpho.org/graphql`
- Contract source: https://github.com/spiko-tech/contracts , https://github.com/spiko-tech/starknet-contracts , https://github.com/spiko-tech/stellar-contracts

---

#### ⚑ HEADLINE FINDING — What SAFO / SPKCC are, and why DefiLlama's TVL doubled on 2026-07-24

**SAFO = the "Spiko Amundi Overnight Swap Fund".** It is not a wrapper, not a duplicate, and not a savings account. It is a **fourth sub-fund of the very same French SICAV** that already contains EUTBL, USTBL and UKTBL, run by **Amundi** (Europe's largest asset manager) as delegated portfolio manager, launched **19 March 2026**. Consumer-facing brand name: **"Spiko Smart Cash"**.

Source: https://www.spiko.io/blog/spiko-amundi-safo (19 March 2026) and the prospectus cover page, which lists the SICAV's sub-funds as: *Spiko US T-Bills Money Market Fund (USTBL), Spiko EU T-Bills Money Market Fund (EUTBL), Spiko UK T-Bills Money Market Fund (UKTBL), **Spiko Amundi Overnight Swap Fund (SAFO)***.

The DefiLlama ticker map is:

| DefiLlama ticker | What it actually is | Official fund | ISIN |
|---|---|---|---|
| `EURSAFO` | Spiko Euro (Smart Cash EUR) | Spiko Amundi Overnight Swap Fund – EUR Share | FR0014015LD3 |
| `SAFO` | Spiko Dollar (Smart Cash USD) | Spiko Amundi Overnight Swap Fund – USD Share | FR0014015LE1 |
| `GBPSAFO` | Spiko Pound (Smart Cash GBP) | Spiko Amundi Overnight Swap Fund – GBP Share | FR0014015LF8 |
| (`CHFSAFO`, zero supply) | Spiko Swiss Franc | Spiko Amundi Overnight Swap Fund – CHF Share | FR0014015LG6 |
| `SPKCC` | Spiko Cash & Carry Dollar | Spiko Digital Assets Cash and Carry Fund – USD Share | FR0014010OM9 |
| `EURSPKCC` | Spiko Cash & Carry Euro | Spiko Digital Assets Cash and Carry Fund – EUR Hedged Share | FR0014010ON7 |
| `-` (Starknet, unnamed) | **EUTBL + USTBL on Starknet, merged** — see below | — | — |

**How SAFO makes money (it is NOT a T-bill fund):** the sub-fund buys a diversified portfolio of large-cap equities (MSCI World / S&P 500 / STOXX Europe 600 constituents) and bonds, then enters a **Total Return Swap** with a Tier-1 bank — currently **BNP Paribas** — passing the entire portfolio performance to the bank in exchange for the overnight risk-free rate of the share-class currency **+ a fixed spread (typically 40–45 bps gross)**. The TRS **resets to zero every business day**, capping counterparty exposure at one day of market movement. The bank pays the spread because a TRS gives it equity exposure without inflating its Basel III leverage-ratio balance sheet. The spread with BNP Paribas is contracted **through end-2027 on €1bn of notional**.
Sources: https://docs.spiko.io/documentation/product_overview/smart_cash/what_is_smart_cash , https://www.spiko.io/blog/what-is-spiko-smart-cash (20 March 2026), prospectus §3.2.4 "Investment strategy".

**SPKCC = "Spiko Digital Assets Cash and Carry Fund"**, a **French specialized professional fund (fonds professionnel spécialisé / FPS)** — a *separate legal vehicle from the SICAV*, not a sub-fund of it. Each month it picks the highest-yielding of: BTC cash-and-carry on CME front-month futures, ETH cash-and-carry on CME, or T-bills. Execution and the structured note are provided by **Marex** (LSE-listed); the index (**SPKCARRY**) is administered by **Compass Financial Technologies** (methodology public at https://www.compassft.com/wp-content/uploads/SPKCARRY_Methodology.pdf , data at https://www.compassft.com/indice/spkcarry/); the asset manager is **Twenty First Capital**.
Sources: https://docs.spiko.io/documentation/product_overview/cash_and_carry/what_is_cash_and_carry , .../fund , .../stakeholders

##### Is Spiko genuinely a $2.27B issuer, or is $1.16B duplicative? — **Genuinely $2.27B. No double-counting.**

Four independent confirmations:

1. **Spiko's own Open Data dashboard** (https://data.spiko.io/, fetched 2026-08-05) reads **Total AUM $2.27B, Total users 11,738, MoM AUM growth +10.84% (+$222.15M vs 30d ago), MoM user growth +10.96% (+1,168)**. It breaks that down per product and the per-product AUM figures match the Public API to the cent.
2. **Per-share-class AUM straight from the issuer's own API** sums to **≈$2.302B** (see §6). SAFO's assets are equities + a TRS; EUTBL/USTBL/UKTBL's assets are Treasury bills. Different portfolios, different NAVs, different sub-fund accounting — additive, not overlapping.
3. **The prospectus** treats them as four ring-fenced sub-funds of one SICAV, each with its own ISIN, own NAV, own depositary reconciliation.
4. **On-chain**: the SAFO tokens are distinct contracts at distinct addresses from the EUTBL/USTBL contracts on every chain (see §5 address tables).

##### So why did DefiLlama's TVL jump from $1,228,970,597 (2026-07-23) to $2,238,907,546 (2026-07-24)?

**It is a DefiLlama adapter artifact, not a $1bn overnight inflow.** SAFO launched 19 March 2026 and had already crossed **$1B AUM with >6,500 users by 22 July 2026** — Spiko said so in writing: *"Since launch, SAFO has been widely adopted. The fund now holds more than $1B in assets under management and already counts more than 6,500 users"* (https://www.spiko.io/blog/borrow-stablecoins-against-your-safo-shares , 22 July 2026). DefiLlama simply did not track the SAFO contracts until 2026-07-24, then back-filled them at their then-current size. The same artifact explains SPKCC: the Public API gives its `launchDay` as **2025-07-24**, but DefiLlama's first SPKCC data point is 2025-12-24 (five months late).

Corroborating: Spiko's own Dune-powered on-chain page reports **30d AuM growth 10.14%, 90d 36.05%, YTD 213.79%** (https://data.spiko.io/web3, refreshed ~2026-08-04) — steady compounding, with no single-day doubling.

Also note DefiLlama's own protocol description is stale: *"Spiko USTBL / EUTBL are Tokenized Money Market Funds regulated by the French Financial Markets Authority that invest in US T-Bills / Eurozone T-Bills"* — it never mentions SAFO or SPKCC even though the adapter now counts them.

##### The unnamed `-` token on Starknet ($22,757,888) — SOLVED

I identified it by direct `starknet_call` to `total_supply` on the Starknet contracts via `https://rpc.starknet.lava.build` (2026-08-05):

| Starknet contract | total_supply (raw) | shares (5 dp) |
|---|---|---|
| EUTBL `0x04f5e0de717daa6aa8de63b1bf2e8d7823ec5b21a88461b1519d9dbc956fb7f2` | 0xda8ec368fd | **9,375,401.92509** |
| USTBL `0x020ff2f6021ada9edbceaf31b96f9f67b746662a6e6b2bc9d30c0d3e290a71f6` | 0xf182b9c55a | **10,371,661.83770** |
| eurSAFO `0x0128f41e…c346a6` | 0xbab9ced763 | 8,020,591.75779 |
| eurSPKCC `0x06472cab…dd1e07` | 0x0 | 0 |
| chfSAFO `0x06723dcb…4f709b` | 0x0 | 0 |

**9,375,401.93 + 10,371,661.84 = 19,747,063.77**, against DefiLlama's `-` raw amount of **19,759,783.727** (snapshot ts 1785888671 = 2026-08-04) — a 0.06% gap consistent with the few-hours snapshot lag. **The `-` bucket is EUTBL + USTBL on Starknet, merged into one unnamed entry because DefiLlama cannot resolve those two Cairo contracts' symbols.** DefiLlama then prices the combined raw amount at a single blended ratio of 1.1517 USD/token, which is neither fund's NAV.

Consequence: **DefiLlama's per-token EUTBL and USTBL figures are understated by exactly their Starknet portions.**

##### Full reconciliation: DefiLlama $2,265,146,182 vs Spiko's actual ≈$2,301,702,636

Implied FX rates recovered from DefiLlama's own `tokens` vs `tokensInUsd` ratios divided by Spiko's published NAVs (2026-08-04): **EUR/USD = 1.153030**, **GBP/USD = 1.345056**.

| Item | Amount (USD) | Explanation |
|---|---|---|
| DefiLlama reported total (2026-08-05) | **2,265,146,182** | api.llama.fi/protocol/spiko |
| + `eurSAFOd` (Spiko Euro – D share, Arbitrum only) | +26,605,201 | Not in the DefiLlama adapter at all. Verified on-chain: Arbitrum `0x72f9e2dfa5eed8a6f1bf4fe1edea896849ff1e9a` `totalSupply` = 0x2164a4176a6 → **22,950,380.43814 shares** × NAV 1.005516 = €23.08M |
| + `SAFO` on **Solana** | +10,013,111 | DefiLlama does not track Solana for Spiko. Verified: mint `BYwEFWHUQp7Biqye6TvcjSF1ZYbL1StE5BuFRkKejexo` supply = **9,854,459.48782** × NAV 1.016099. This *exactly* closes the SAFO gap (API $158,424,620 − DefiLlama $148,411,514 = $10,013,106) |
| + `eurUKTBL` (€50,199.02) | +57,881 | not in adapter |
| + `eurUSTBL` (€9,875.53) | +11,387 | not in adapter |
| + `SAFOd` ($1,009.46, Arbitrum `0xd7d3e185…`, `totalSupply` 0x5f5e100 = 1,000 shares) | +1,009 | not in adapter |
| ± rounding / snapshot timing | ≈ −131,000 | DefiLlama's EURSAFO reads $170k *above* the API |
| **≈ Spiko actual AUM** | **≈2,301,702,636** | matches Spiko's own "$2.27B" headline (which rounds and uses its own FX) |

Other Solana mints verified at **zero** supply on 2026-08-05: EUTBL `6rS8E5CQHLHmLenNNevUdJ9APzKNairr1kfWAM3EhDX3`, USTBL `3E2qphMMBQtH3HZH2ZSg7CkbF8gSLePuoy7yVpkDxHGn`, UKTBL `DEtiguzuMC72hRkMHETcsXeKrJ6Djb6tMebQqjZoBSgt`; eurSAFO `6ALgseJyDVHbXVep9hcqEB92xNUZJFLQ66PWoHbGu4P7` = 0.00202. **Solana is live but holds only Spiko Dollar (SAFO), ~$10M.** SAFO on Etherlink `0x5677a4dc7484762ffccee13cba20b5c979def446` = 0.

**Bottom line:** Spiko is genuinely a ~$2.27–2.30bn issuer. The single largest product line is now **SAFO/Smart Cash (~$1.194bn)**, which has overtaken the original T-Bill MMFs (**~$1.094bn**) in under five months.

---

#### 1. What Spiko is — one paragraph

Spiko is a Paris-headquartered fintech, founded June 2023 by two former French senior civil servants (Paul-Adrien Hyppolite, ex-French Treasury, CEO; Antoine Michon, ex-ministerial digital-transformation adviser and ex-Palantir, COO), that issues, administers and distributes **regulated European investment funds whose shareholder register lives natively on public blockchains** — i.e. the fund share *is* the token, not a wrapper over one. Its regulated distributing entity, **Spiko Finance SASU**, is an **ACPR-licensed MiFID investment firm (CIB 19183)** and an ORIAS-registered banking/payment intermediary (23008251); it also acts as **transfer agent and order-clearing agent** by delegation from the management company, and it holds no client money (all cash sits at CACEIS Bank). Spiko launched the **first UCITS money-market funds in the EU with a fully tokenized register** on 12 June 2024, and now runs three product lines across one SICAV (four sub-funds) plus a separate professional fund: **Spiko T-Bills** (sovereign short-term-debt MMFs in EUR/USD/GBP), **Spiko Smart Cash / SAFO** (a UCITS fund managed by Amundi delivering risk-free rate + spread via a daily-reset Total Return Swap with BNP Paribas), and **Spiko Cash & Carry / SPKCC** (a BTC/ETH basis-trade professional fund). Distribution is deliberately API-first — roughly twenty white-label partners (Memo Bank, Bitstack, Ramify, Conquest/Canary, Fygr…) push Spiko products inside their own apps — and the target customer is overwhelmingly **European corporate treasury**: B2B accounted for >92% of AUM at the $1bn mark. As of 2026-08-05 Spiko reports **$2.27bn AUM and 11,738 users**.
Sources: https://www.spiko.io/about , https://docs.spiko.io/documentation/legal_documentation/legal_notice , https://www.spiko.io/blog/1-billion-aum-numbers , https://data.spiko.io/

---

#### 2. Asset classes tokenized, per token — official names and ISINs

All ISINs, minimums and fees below come from the **Spiko Public API** `GET /v0/share-classes/` (fetched 2026-08-05) and are corroborated by the prospectus (29 July 2026) and https://docs.spiko.io/documentation/product_overview/overview.

**Product line comparison** (https://docs.spiko.io/documentation/product_overview/overview):

| | Spiko T-Bills | Spiko Smart Cash (SAFO) | Spiko Cash & Carry (SPKCC) |
|---|---|---|---|
| Strategy | Government Treasury Bills | Total Return Swap with Tier-1 banks | Market-neutral digital-asset basis trade (spot long / futures short) |
| Yield target | Risk-free rate | Risk-free rate + spread | Crypto futures carry premium |
| Currencies | EUR, USD, GBP | EUR, USD, GBP, CHF | USD, EUR |
| Withdrawal liquidity | **D** | **D+1** | **D+2** |
| Standardized risk (SRI) | 1/7 | 1/7 | 2/7 |
| Fund type | UCITS MMF | UCITS | Professional fund |

##### 2a. Spiko T-Bills — three UCITS short-term VNAV Money Market Funds (sub-funds of Spiko SICAV)

| Ticker | Official name | ISIN | Ccy | Underlying | Benchmark | Bloomberg |
|---|---|---|---|---|---|---|
| `EUTBL` | **Spiko EU T-Bills Money Market Fund** | FR001400ODL1 | EUR | *Exclusively* Treasury Bills of investment-grade Eurozone member states (primarily Germany and France), maturity < 6 months; up to 10% residual cash | Capitalized €STR | SPKEUMM |
| `USTBL` | **Spiko US T-Bills Money Market Fund** | FR001400ODM9 | USD | *Exclusively* U.S. T-Bills, maturity < 6 months; up to 10% residual cash | Capitalized EFFR | SPKUSMM |
| `eurUSTBL` | Spiko T-Bills Dollar (EUR) | FR001400SBD3 | EUR (unhedged) | same USTBL sub-fund, EUR share class | Capitalized EFFR | — |
| `UKTBL` | **Spiko UK T-Bills Money Market Fund** | FR0014012MN7 | GBP | *Exclusively* UK Treasury Bills (gilts ≤ 6 months) | Capitalized SONIA | SPKUKMM |
| `eurUKTBL` | Spiko T-Bills Pound (EUR) | FR0014012MO5 | EUR (unhedged) | same UKTBL sub-fund, EUR share class | Capitalized SONIA | — |

AMF classification (per API): *"EUR/USD/GBP short-term variable net asset value money market fund"* — i.e. **short-term VNAV MMF under Regulation (EU) 2017/1131 (MMFR)**, inside a UCITS governed by Directive 2009/65/EC. SFDR: Article 6. Portfolio constraints (https://docs.spiko.io/documentation/product_overview/tbills/safeguarding): **WAM ≤ 60 days, WAL ≤ 120 days, single-security maturity ≤ 6 months, cash ≤ 10%**; prospectus adds average portfolio maturity ≤ 2 months.

**Note on "UK gilts":** UKTBL holds **UK Treasury Bills** (≤6-month discount instruments), not long-dated gilts. HSBC is the sub-custodian "for UK Gilts" per Spiko's own stakeholder page, which is loose wording on their part.

##### 2b. Spiko Smart Cash — the SAFO sub-fund (UCITS, non-MMF)

Official name: **Spiko Amundi Overnight Swap Fund**. AMF classification: *"Not applicable"* (prospectus §3.2.4) — it is a UCITS but **not** an MMF. SFDR Article 6. Asset class actually held: **equities + bonds + money-market instruments, 100% swapped away via TRS**. Up to 120% of assets may be in public or private debt securities; securities with residual maturity > 2 years must be ≥20% of fixed income — but *"the sub-fund enters into these Total Return Swaps on its entire securities portfolio"*, so net exposure is overnight-rate-like.

| Ticker | Official name | ISIN | Ccy | Prospectus benchmark | "Current performance" (as of 2026-07-10) |
|---|---|---|---|---|---|
| `eurSAFO` | Spiko Amundi Overnight Swap Fund – EUR Share ("Spiko Euro") | FR0014015LD3 | EUR | €STR + 0.25% | €STR + 0.33% |
| `SAFO` | …– USD Share ("Spiko Dollar") | FR0014015LE1 | USD | SOFR + 0.25% | SOFR + 0.40% |
| `gbpSAFO` | …– GBP Share ("Spiko Pound") | FR0014015LF8 | GBP | SONIA + 0.25% | SONIA + 0.32% |
| `chfSAFO` | …– CHF Share ("Spiko Swiss Franc") | FR0014015LG6 | CHF | SARON + 0.25% | SARON + 0.19% |
| `eurSAFOd` | Spiko Euro – D (distributor share class) | FR0014017WQ8 | EUR | €STR + 0.50% (API `referenceIndex`) | — |
| `SAFOd` | Spiko Dollar – D | FR0014017WR6 | USD | EFFR + 0.50% (API) | — |

*Discrepancy flagged:* the docs table gives the prospectus benchmark as **"benchmark + 0.25%"** while the API's `referenceIndex` field for the same share classes says **"Capitalized €STR + 0.50%"**. The prospectus §3.2.4 "Investment management objective" states *"an annualized performance at least equal to that of the money market benchmark for the currency of the relevant share class + 0.50%, less the fees"* — so **the prospectus objective is +0.50% gross, and the docs' "+0.25%" is the net-of-fees benchmark**. Both are in Spiko's own published material.

**Share classes registered but not yet live** (prospectus front matter, 29 July 2026): GBP D `FR001401ACY3`, SEK `FR001401ACZ0`, NOK `FR001401AD08`, DKK `FR001401AD16`, PLN `FR001401AD24`, HUF `FR001401AD32`, CZK `FR001401AD40` — all with **1 unit** minimum. Spiko is clearly preparing a Nordic + CEE currency expansion.

##### 2c. Spiko Cash & Carry — separate professional fund

| Ticker | Official name | ISIN | Ccy | Index | Perf. benchmark |
|---|---|---|---|---|---|
| `SPKCC` | **Spiko Digital Assets Cash and Carry Fund – USD Share** | FR0014010OM9 | USD | SPKCARRY | SOFR |
| `eurSPKCC` | **Spiko Digital Assets Cash and Carry Fund – EUR Hedged Share** | FR0014010ON7 | EUR (FX-forward hedged) | SPKCARRY (EUR hedged) | €STR |

AMF classification (API): **"Specialized professional fund"** (*fonds professionnel spécialisé*). This is the only Spiko product that is **not** retail-eligible and the only one with a high minimum.

---

#### 3. Mechanics — subscription, minimums, cut-offs, settlement, custody, legal form, and what the token legally is

##### Minimum investment — **1 unit of currency, verified**

Public API `minimumInitialSubscription` / `minimumSubsequentSubscription` / `minimumRedemption`, and the prospectus "General characteristics" table, both give:

- **EUTBL, USTBL, UKTBL, eurSAFO, SAFO, gbpSAFO, chfSAFO, eurSAFOd, SAFOd: initial = 1, subsequent = 1, redemption = 1** (1 EUR / 1 USD / 1 GBP / 1 CHF).
- Exceptions found in the API (**not** in the prospectus, which says 1 unit for everything): `eurUSTBL` and `eurUKTBL` have `minimumInitialSubscription = 1000`; **`eurSPKCC` = 100,000 EUR and `SPKCC` = 120,000 USD** (consistent with FPS professional-fund rules). *Discrepancy: prospectus table says 1 EUR minimum for the EUR share classes of USTBL/UKTBL; the API enforces 1,000. Both cited.*
- Decimalization: prospectus §3.1.1 — *"Subscriptions are made in hundred-thousandths of a share"* (5 dp; API `shareDecimals` = 5, `navDecimals` = 6).

##### Cut-off times and settlement

| Product | Cut-off (Paris) | NAV used | Subscription settlement | Redemption settlement |
|---|---|---|---|---|
| EUTBL / USTBL / UKTBL | **11:30 a.m.** | **Known NAV** (last published, i.e. D-1) — API `executionMethod: "knownNAVs"` for EUTBL; `unknownNAVs` for USTBL/UKTBL | **D** (same day) | **D** (same day) |
| SAFO family | **3:00 p.m.** | NAV calculated on D (**unknown NAV**) | **D** | **D+1 business day** |
| SPKCC / eurSPKCC | **11:00 a.m.** | unknown NAV | — | **D+2 business days** |

Prospectus, EUTBL §3.2.2: *"Subscription orders, expressed as amounts, and redemption orders, expressed as amounts and numbers of shares, are cleared by Spiko Finance no later than 11:30 a.m. (Paris time)… These orders are executed based on the last known net asset value."* SAFO §3.2.4: *"cleared… no later than 3:00 p.m. … executed on the basis of the net asset value established on D and calculated on D… redemptions settled on D+1."*
Docs: https://docs.spiko.io/documentation/product_overview/tbills/spiko_MMFs , .../smart_cash/funds , .../cash_and_carry/fund

Internal EUR↔USD/GBP switches take ~2 business days; execution for EUTBL is ~12:00 Paris, for USTBL/UKTBL ~18:00 Paris (https://docs.spiko.io/documentation/account_management/currency_exchange).

##### Instant redemption — the standout feature

**€500,000 per day, 24/7 including weekends and public holidays, free**, on the two EUR products (Spiko Euro/eurSAFO and Spiko T-Bills Euro/EUTBL), via **SEPA Instant Credit Transfer**, settling *"in under 10 seconds"*. The cap rose from €100,000 to €500,000 on **16 July 2026** and was simultaneously extended from French businesses only to **all clients (businesses and individuals) in every country Spiko operates in**. Anything above the daily cap falls back to standard D/D+1. Cap resets at 00:00 UTC.
Source: https://www.spiko.io/blog/500-000-euros-instant-withdrawal (21 July 2026); https://docs.spiko.io/documentation/account_management/deposits_withdrawals
There is also an `POST /redemption-orders/instant` endpoint in the Investor API (https://docs.spiko.io/developers/investor_api/reference/redemption-orders-create-instant-redemption-order).

##### Custody chain — named parties (all confirmed in the prospectus §2 "Stakeholders")

- **Depositary bank / custodian: CACEIS Bank**, 89–91 rue Gabriel Péri, 92120 Montrouge, France — a credit institution authorized by CECEI/ACPR on 1 April 2005; banking licence **18129**; subsidiary of **Crédit Agricole** (and Santander). Duties: safekeeping of assets, verifying the management company's decisions, cash-flow monitoring. Also holds **all client cash** — *"Spiko does not hold any client funds"*.
- **Fund administrator / accounting agent: CACEIS Fund Administration** — calculates the daily NAV.
- **Sub-custodian for U.S. T-Bills: The Bank of New York Mellon.**
- **Sub-custodian for UK gilts: HSBC.**
- **Correspondent bank for USD: JPMorgan Chase.** (USTBL's published deposit account is `FR7618129000100050026675010`, BIC `ISAEFRPPXXX`, intermediary BIC `CHASUS33` — API `bankAccountIntermediaryBic`.)
- **Correspondent bank for GBP: HSBC.**
- **Management company (T-Bills + Cash & Carry): Twenty First Capital SAS**, 39 avenue Pierre 1er de Serbie, 75008 Paris — AMF licence **GP-11000029**, >€2bn AUM. Also the SICAV's registered head office address.
- **Delegated portfolio manager for SAFO: Amundi Asset Management SAS**, share capital €1,143,615,555, RCS Paris 437 574 452, 91–93 bd Pasteur Paris — AMF licence **GP-10400036** (Spiko's docs page writes it as GP-04000036; the prospectus says GP-10400036 — *flagged discrepancy between two Spiko sources*). >€2 trillion AUM.
- **SAFO swap counterparty: BNP Paribas** (a Tier-1 bank; Amundi's Credit Risk Committee requires minimum Fitch A− rating).
- **SPKCC note issuer / executing broker: Marex.** Index calculator: **Compass Financial Technologies**.
- **Statutory auditor: PricewaterhouseCoopers Audit**, 63 rue de Villiers, 92208 Neuilly-sur-Seine, represented by Olivier Gilet; H3C registration 66006213.
- **Transfer agent, share-register keeper and order clearer: Spiko Finance SASU** — *"Transfer agent duties are delegated to Spiko Finance, under the responsibility of the Management Company. The share register is maintained by Spiko Finance. Subscription and redemption orders are cleared by Spiko Finance."* (prospectus §3.1.1)
- **Distributor: Spiko Finance SASU**, 16 rue des Immeubles Industriels, 75011 Paris.

##### Exact legal issuer entities and jurisdiction — **France, not Luxembourg**

- **Issuer of EUTBL/USTBL/UKTBL/SAFO shares: SPIKO SICAV** — *"Société d'Investissement à Capital Variable à compartiments"* (open-ended investment company with sub-funds), **incorporated in France under French law**, governed by **Directive 2009/65/EC (UCITS)**. Head office **39 avenue Pierre 1er de Serbie, 75008 Paris**. **Created 15 May 2024; AMF approval 5 April 2024; 99-year life.** Four sub-funds.
- **Issuer of SPKCC/eurSPKCC: Spiko Digital Assets Cash and Carry Fund**, a French **specialized professional fund (FPS)** — separate from the SICAV.
- **Distributor / transfer agent: Spiko Finance SASU** (formerly styled "Spiko Finance SAS"), RCS Paris **980 659 585**, VAT FR01980659585, share capital **€2,500,000**. Two addresses appear in Spiko's own materials — **16 rue des Immeubles Industriels, 75011 Paris** (docs legal notice, prospectus) and **229 rue Saint-Honoré, 75001 Paris** (website footer). *Flagged: Spiko publishes both.*
- **Group parent: Spiko** (Paris, founded June 2023). Legal structuring of the tokenized funds was done with **Gide Loyrette Nouel**.

**So: France throughout. There is no Luxembourg vehicle.**

##### What the token legally is — **the token IS the registered share**. Verified.

Prospectus, **Articles of Association, Article 10 – Form of shares**:
> *"The shares will be in the registered form. **Pursuant to Article L. 211-4 of the French Monetary and Financial Code, securities must be registered in accounts or by way of a distributed ledger technology, maintained by the issuer or an authorized intermediary.** Holders' rights will be represented by an entry in an account or by way of a distributed ledger technology in their name with the issuer…"*

Prospectus §3.1.1 – Shares:
> *"The shares are registered on the designated DLT. **The shares are not registered on Euroclear France.** From a technical standpoint, shares are represented as tokens, whose safekeeping and transfer may be carried out by the investor through the set-up of a suitable wallet operated under his own responsibility."*

Prospectus §2 – Stakeholders:
> *"Entity responsible for maintaining the register of shareholders on behalf of the Management Company: **Spiko Finance maintains control over the management of the shareholder register. For this purpose, Spiko Finance relies on public Distributed Ledger Technologies (DLT).** The DLT used for the shareholder register are Ethereum, Polygon PoS, Arbitrum One, Starknet, Base, Etherlink, Stellar and Solana… At the time of subscription, an investor may choose from the listed DLT options the one to be used by Spiko Finance for maintaining the register of their shares."*

**The French "DEEP" regime — confirmed applicable.** The English prospectus translates *dispositif d'enregistrement électronique partagé* as "distributed ledger technology" and cites **Article L. 211-4 CMF** (with L. 211-5 for shareholder identification). L. 211-3/L. 211-4 CMF were amended by **Ordonnance n° 2017-1674 of 8 December 2017** (implemented by Décret n° 2018-1226 of 24 December 2018) to make a DEEP entry legally equivalent to a securities-account entry for non-listed financial securities. Because **no Euroclear France registration exists**, the blockchain entry is the *sole* legal record of title. *Caveat: the ordonnance number "2017-1674" does not itself appear in the English prospectus text — the prospectus cites the codified article (L. 211-4 CMF), which is the article that ordonnance created. I am inferring the ordonnance reference from the codified article; treat the specific ordonnance citation as **inferred, not quoted**.*

**Transfer = redemption + subscription for tax purposes.** Prospectus, "Transfer conditions": *"Shares in the Sub-Fund may be transferred by investors in over-the-counter transactions on terms agreed between the seller and the purchaser, provided that the purchaser has an address that has been subject to prior Allowlisting. Such a transfer of shares is treated as a redemption followed by a simultaneous subscription for the same number of shares and the same amount. Shareholders are advised that such a transfer constitutes a transfer for consideration for tax purposes and may give rise to a taxable capital gain."*

Docs restate it: *"Secondary transfers require your wallet signature and are legally binding. When you sign a transfer using your private key to transfer shares to another person's wallet, you permanently transfer ownership of those fund shares."* (https://docs.spiko.io/documentation/tokenization/transfers)

##### Redemption gates (a real, published limitation)

Prospectus, **"Redemption Cap Mechanism (gates)"**: the management company may refuse to execute all redemptions at a single NAV once **net redemptions reach 10% of the sub-fund's net assets**. Maximum duration: **20 NAVs over a rolling 3-month period, and never more than 1 consecutive month**. Unexecuted orders are carried to the next centralization date and are **irrevocable**; partial fills are pro-rata. Exemption if the redemption is immediately followed by an equal same-NAV subscription by the same investor. For **non-MMF sub-funds (i.e. SAFO)** the SICAV has *additionally* implemented **swing pricing** ("a net asset value adjustment mechanism"), pursuant to Directive (EU) 2024/927.

---

#### 4. Compliance, identity, transfer restrictions and the exact token standard

##### KYC / onboarding

- Individuals and legal entities onboard through the Spiko app or a distributor. Legal entities must supply: proof of registration (KBis / certificate of good standing / trade-register extract), articles of association, list of UBOs >25%, and proof of turnover or equity (source-of-funds). Then a personal official-ID scan (**passport or national ID card only**) plus **biometric liveness check via Onfido**, and possibly proof of address. Two-factor authentication is mandatory for withdrawals and bank-account changes. **Standard applications processed within ~24 hours.** French law also requires a suitability/appropriateness questionnaire ("Investment Profile"), after which Spiko issues personalized investment advice.
Source: https://docs.spiko.io/documentation/account_management/account_creation/legal_entities
- FATCA (France–US Model 1 IGA) and CRS reporting apply; GIIN collection; "recalcitrant" holders may be reported and force-redeemed.

##### Allowlist / whitelist mechanics — **shares can only live in allowlisted addresses**

> *"Before the investor can use a wallet to safeguard and transfer the tokens, it must be validated by the Management Company prior to the investor's subscription ('Allowlisting'). **Shares of the SICAV can only be held by and transferred between investors with an Allowlisted address.**"* — prospectus §3.1.1

> *"The Spiko Funds' shares can **only be held in allowlisted addresses**. When you make a deposit, your wallet address is automatically allowlisted before the fund shares are minted. To allowlist additional wallet addresses, go to the `My Profile` section on our platform. The shares are **freely transferable between allowlisted addresses**, just like any other ERC-20 token."* — https://docs.spiko.io/documentation/tokenization/transfers

**Answer to "can EUTBL be sent to any wallet?" — No.** Sender *and* receiver must both carry the allowlist role, enforced at the token-contract level on every chain. Sending to a non-allowlisted address reverts.

> *"In compliance with regulations, the **Funds retain admin rights over their shares**, ensuring that your fund shares cannot be lost or stolen."* — https://docs.spiko.io/documentation/tokenization/tokenization

##### Jurisdiction handling

- **US persons are excluded.** Prospectus: *"To date, the shares of the Sub-Fund may not be offered or sold directly or indirectly in the United States of America (including its territories and possessions), to a 'US Person', as defined by the American regulation 'Regulation S' adopted by the Securities and Exchange Commission."* Subscribers certify non-US-person status and must notify Spiko immediately if that changes.
- **Full list of countries Spiko will not onboard** (https://docs.spiko.io/documentation/account_management/unavailable_countries): *Africa* — Algeria, Libya, Burkina Faso, Côte d'Ivoire, Mali, Nigeria, Kenya, Mozambique, Uganda, Somalia, Sudan, South Sudan, Tanzania, Zimbabwe, Angola, Cameroon, Central African Republic, DR Congo, Namibia, South Africa. *Americas* — **United States**, Anguilla, Antigua & Barbuda, British Virgin Islands, Cuba, Haiti, Turks & Caicos, Trinidad & Tobago, U.S. Virgin Islands, Belize, Nicaragua, Panama, Bolivia, Venezuela. *Asia* — North Korea, Iran, Iraq, Lebanon, Palestine, Syria, Yemen, Afghanistan, Nepal, Myanmar, Vietnam, Lao PDR. *Europe* — Belarus, **Bulgaria**, **Monaco**, Russia, Ukraine. *Oceania* — Guam, Palau, American Samoa, Vanuatu.
- **Retail vs professional:** the SICAV sub-funds (EUTBL, USTBL, UKTBL, SAFO) are marked *"All investors"* in the prospectus — **retail-eligible UCITS with published KIDs**. The **D share classes** (eurSAFOd/SAFOd/gbpSAFOd) are restricted to *"Subscribers subscribing through certain distributors or financial intermediaries."* **SPKCC/eurSPKCC is a specialized professional fund** with €100k/$120k minimums — effectively professional-only.
- **KIDs (PRIIPs) published** for all live share classes at `https://cdn.spiko.finance/legal_docs/EN/KID_EUTBL_EN.pdf`, `KID_USTBL_EN.pdf`, `KID_UKTBL_EN.pdf`, plus KIDs for Spiko Euro/Dollar/Pound/Swiss Franc. Prospectus: `https://cdn.spiko.finance/legal_docs/EN/Prospectus_Spiko_SICAV_EN.pdf`. AMF GECO records: EUTBL https://geco.amf-france.org/produit-d-epargne/c79399 , USTBL https://geco.amf-france.org/produit-d-epargne/c79398 .
- **MiCA:** Spiko's funds are **not** MiCA instruments — they are MiFID financial instruments under UCITS, expressly outside MiCA's scope. MiCA is relevant to Spiko only *as a customer channel*: (a) Spiko markets its MMFs to **e-money-token issuers** as a MiCA Article 38 reserve asset (*"under MiCA, e-money token issuers must hold at least 30% of reserves in bank deposits. The remaining assets can be invested in secure, low-risk, highly liquid instruments (Article 38). Spiko MMFs provide a compliant solution"*), and (b) the DeFi integrations use SG-FORGE's **MiCA-licensed** stablecoins EURCV/USDCV.
- **AMF authorization "number":** the SICAV was **approved by the AMF on 5 April 2024** (prospectus). Spiko does not publish an AMF *agrément* number for the SICAV itself; the numbered licences are the management companies' (Twenty First Capital **GP-11000029**, Amundi **GP-10400036**) and Spiko Finance's ACPR investment-firm **CIB 19183** / ORIAS **23008251**. **There is no separate "AMF authorization number" for Spiko Finance — its licence is ACPR-issued.** Verifiable at www.regafi.fr and www.orias.fr.
- Also safeguarding-eligible: Spiko markets the MMFs as compliant client-money segregation vehicles under **EMD2/PSD2** (PIs and EMIs), **MiFID II** (investment firms), and **CRR Article 132 look-through** for credit institutions (max 2% risk weight: ≥90% Eurozone T-Bills at 0% RW under Art. 114, ≤10% cash at CACEIS at 20% RW under Art. 120). https://docs.spiko.io/documentation/product_overview/tbills/safeguarding

##### **EXACT token standard — per chain family. This is plain ERC-20 + allowlist. NOT ERC-3643, NOT ERC-1400.**

**EVM (Ethereum, Polygon PoS, Arbitrum One, Base, Etherlink).** Source: https://github.com/spiko-tech/contracts/blob/main/contracts/token/Token.sol (read in full, 2026-08-05). The inheritance list is:

```solidity
contract Token is
    ERC2771ContextUpgradeable,   // meta-tx / gasless relayer
    OwnableUpgradeable,
    ERC20Upgradeable,            // <-- plain ERC-20
    ERC20PausableUpgradeable,    // global pause
    ERC20PermitUpgradeable,      // EIP-2612 permit
    ERC1363Upgradeable,          // ERC-1363 transferAndCall
    PermissionManaged,           // <-- the allowlist hook
    UUPSUpgradeable,             // upgradeable proxy
    MulticallUpgradeable
```

The allowlist is a single override of `_update`:

```solidity
function _update(address from, address to, uint256 amount) internal override {
    if (from != address(0) && to != address(0) && !authority.canCall(from, address(this), IERC20.transfer.selector)) revert UnauthorizedFrom(...);
    if (to != address(0) && !authority.canCall(to, address(this), IERC20.transfer.selector)) revert UnauthorizedTo(...);
    super._update(from, to, amount);
}
```

`authority` is a shared **PermissionManager** contract (OpenZeppelin `IAuthority`), one per chain, e.g. Ethereum/Polygon/Base/Etherlink `0x344278aff344d6fb960705dc18a4912221608472`, Arbitrum `0xa925c217e4c1c82ee721ebd496d3863d5c2d829a`. **No ERC-3643 `IdentityRegistry`/`Compliance` modules, no ERC-1400 partitions, no ERC-1404 `detectTransferRestriction`.** Spiko's docs confirm the claim in their own words: *"These tokens implement the ERC-20 and ERC-1363 standards."*

Admin powers on the EVM token, all gated by `restricted()` (i.e. the PermissionManager): **`mint`, `burn` (can burn from a non-allowlisted account), `pause`, `unpause`, `setOwnership`, and UUPS `upgradeToAndCall`.** So the issuer can freeze the token, force-burn a holder's shares, and upgrade the implementation. That is the on-chain expression of *"the Funds retain admin rights over their shares."*

**Starknet.** Custom Cairo contract, https://github.com/spiko-tech/starknet-contracts/blob/main/src/lib.cairo , with a separate `permission_manager.cairo` (`0x07c7a6db2763d01aa889702bf5eb7b88a01a9df11da0e3d45c96a140c1f43ba3`) and `redemption.cairo`. Interface is the standard Starknet ERC-20 surface (`total_supply`, `balance_of`, `transfer`…), verified live by RPC call. Audited by Nethermind, Nov 2024.

**Stellar.** **Soroban smart contracts, not classic Stellar assets.** Source: https://github.com/spiko-tech/stellar-contracts/blob/main/contracts/token/src/contract.rs (read in full). It builds on `stellar_tokens::fungible::Base` (the OpenZeppelin-Stellar SEP-41-style fungible interface), with `stellar_access::ownable`, `stellar_contract_utils::pausable`, and `Upgradeable`. Whitelist enforcement is explicit in the contract body:

```rust
pub fn transfer(e: &Env, from: Address, to: Address, amount: i128) {
    Self::assert_has_role(e, &from, &WHITELISTED_ROLE);
    Self::assert_has_role(e, &to,   &WHITELISTED_ROLE);
    assert!(amount > 0, "Invalid zero-amount transfer");
    Base::transfer(e, &from, &to, amount);
}
```

plus `safe_transfer(..., idempotency_key)` with a 7-day idempotency lock, `mint` (requires MINTER_ROLE on caller and WHITELISTED_ROLE on recipient), `burn` (BURNER_ROLE), `pause`/`unpause` (PAUSER_ROLE), and owner-gated upgrade. Roles are resolved by cross-contract call into a **PermissionManager** Soroban contract (`CBGHLRSX5D5YMBPNK4ZGMUTJUHFIT7YGXGJURM5LFNZ7B6WNSXLGS26M`).

> **Important correction to a common assumption:** Spiko on Stellar does **not** use a classic Stellar asset with `AUTH_REQUIRED`/`AUTH_REVOCABLE` flags or **SEP-8 regulated assets**. All Spiko Stellar addresses are `C…` Soroban contract IDs. **rwa.xyz labels the Stellar deployment "Stellar Asset Contract (SAC)" — that label is wrong**; a SAC is the auto-deployed wrapper for a classic asset, whereas Spiko deployed its own custom Soroban token. *(rwa.xyz EUTBL page, 2026-08-05, vs Spiko's own repo + docs.)*

**Solana.** Live but near-empty. A **Solana Minter** program was audited by **OtterSec in June 2026** (report: https://github.com/AdevarLabs/audit-reports/blob/main/reports/2026-06-12_Spiko_Solana_Minter_audit_report.pdf) and Solana is named as a register DLT in the 29 July 2026 prospectus, but the docs' "Available networks" callout still lists only seven chains (no Solana). Token standard on Solana: **UNVERIFIED** in detail — the mints exist with 5 decimals; whether Spiko uses SPL Token-2022 transfer hooks or an equivalent allowlist mechanism is not documented publicly. Tech-blog write-up: https://tech.spiko.io/posts/solana-integration/ (10 July 2026).

**Cross-chain:** Spiko announced adoption of **Chainlink CCIP** as its preferred interoperability standard for EUTBL and USTBL on **1 July 2025** (when it had "$380M+" on-chain), with compliance enforced cross-chain — *"transactions are only finalized if the recipient is on an approved allowlist. If a transaction does not meet compliance conditions, the assets are securely rerouted to a recovery wallet."* https://www.spiko.io/blog/spiko-chainlink-ccip

##### Security audits (https://docs.spiko.io/documentation/tokenization/addresses)

| Auditor | Date | Scope | Report |
|---|---|---|---|
| Trail of Bits | Oct 2023 | EVM smart contracts | github.com/trailofbits/publications/…/2023-10-spiko-securityreview.pdf |
| Padok | Mar 2024 | Web application | not published |
| Nethermind | Nov 2024 | Starknet contracts | NM0333-FINAL_SPIKO.pdf |
| Theodo Cloud | Mar 2025 | Web application | not published |
| Pessimistic | Apr 2025 | ATMv2 contract | pessimistic-io/audits |
| Halborn | Sep 2025 | Stellar contracts | halborn.com/audits/spiko/stellar-contracts-879885 |
| Nethermind | Nov 2025 | MultiATM contract | NM_0691_Spiko_Final.pdf |
| Zenith | Nov 2025 | EVM Minter contract | zenith-security/reports |
| OtterSec | Jun 2026 | Solana Minter contract & setup | AdevarLabs/audit-reports |

---

#### 5. Every chain deployed on

**Eight, per the 29 July 2026 prospectus and the Public API:** Ethereum, Polygon PoS, Arbitrum One, Starknet, Base, Etherlink, Stellar, **Solana**.
The docs' "Available Networks" callout still lists only **seven** (omits Solana) — https://docs.spiko.io/documentation/tokenization/transfers. DefiLlama tracks **seven** (no Solana). *Flagged.*

**DefiLlama TVL by chain, 2026-08-05** (api.llama.fi/protocol/spiko):

| Chain | TVL (USD) | Share |
|---|---|---|
| Stellar | 1,380,771,063 | 61.0% |
| Arbitrum | 463,473,061 | 20.5% |
| Ethereum | 187,012,274 | 8.3% |
| Polygon | 159,675,032 | 7.0% |
| Base | 36,223,429 | 1.6% |
| Starknet | 33,095,356 | 1.5% |
| Etherlink | 4,895,967 | 0.2% |
| *(Solana — untracked)* | *≈10,013,111* | *0.4%* |

**Stellar is by far Spiko's dominant chain** — 61% of on-chain AUM — which is unusual for an EU RWA issuer and reflects a deliberate Stellar/Soroban push (contracts audited Sept 2025 by Halborn; tech write-up Feb 2026).

##### Contract addresses (from https://docs.spiko.io/documentation/tokenization/addresses and the Public API, cross-checked against the prospectus's per-sub-fund "Public addresses of the Sub-Fund's shares on the DLT used" tables)

**EVM**

| Token | Ethereum | Polygon PoS | Arbitrum One | Base | Etherlink |
|---|---|---|---|---|---|
| `USTBL` | 0xe4880249745eAc5F1eD9d8F7DF844792D560e750 | same | 0x021289588cd81dc1ac87ea91e91607eef68303f5 | same as ETH | same as ETH |
| `EUTBL` | 0xa0769f7A8fC65e47dE93797b4e21C073c117Fc80 | same | 0xcbeb19549054cc0a6257a77736fc78c367216ce7 | same as ETH | same as ETH |
| `UKTBL` | 0xf695Df6c0f3bB45918A7A82e83348FC59517734E | 0x970E2aDC2fdF53AEa6B5fa73ca6dc30eAFEDfe3D | 0x903d5990119bC799423e9C25c56518Ba7DD19474 | 0xA8De1f55Aa0E381cb456e1DcC9ff781eA0079068 | 0x970E2aDC… |
| `SAFO` | 0xcbade7d9bdee88411cb6cbcbb29952b742036992 | 0x6f64f47f95cf656f21b40e14798f6b49f80b3dc5 | 0x0c709396739b9cfb72bcea6ac691ce0ddf66479c | 0x0bb754d8940e283d9ff6855ab5dafbc14165c059 | 0x5677a4dc7484762ffccee13cba20b5c979def446 |
| `eurSAFO` | 0x0990b149e915cb08e2143a5c6f669c907eddc8b0 | 0x272ea767712cc4839f4a27ee35eb73116158c8a2 | 0x1412632f2b89e87bfa20c1318a43ced25f1d7b76 | 0xd879846cbe20751bde8a9342a3cca00a3e56ca47 | 0x35dfec1813c43d82e6b87c682f560bbb8ea0c121 |
| `gbpSAFO` | 0xc273986a91e4bfc543610a5cb5860b7cfefb6cc0 | 0x4fe515c67eeeadb3282780325f09bb7c244fe774 | 0xbe023308ac2ef7e1c3799f4e6a3003ee6d342635 | 0x2f6c0e5e06b43512706a9cdf66cd21f723fe0ec3 | 0xfe20ebe3881491b2e158b9d10cb95bcfa652262d |
| `chfSAFO` | 0x18b5c15e5196a38a162b1787875295b76e4313fb | 0x9de2b2dcdcf43540e47143f28484b6d15118f089 | 0x97e7962bcd091e7ecfb583fc96289b1e1553ac6e | 0xd9aa2300e126869182dfb6ecf54984e4c687f36b | 0xef53e7d17822b641c6481837238a64a688709301 |
| `SPKCC` | 0x4f33aCf823E6eEb697180d553cE0c710124C8D59 | 0x903d5990119bC799423e9C25c56518Ba7DD19474 | 0x99F70A0e1786402a6796c6B0AA997ef340a5c6da | 0xf695Df6c… | 0x4f33aCf8… |
| `eurSPKCC` | 0x3868D4e336d14D38031cf680329d31e4712e11cC | 0x99F70A0e… | 0x0e389C83Bc1d16d86412476F6103027555C03265 | 0x4f33aCf8… | 0x3868D4e3… |
| `eurSAFOd` | — | — | **0x72f9e2dfa5eed8a6f1bf4fe1edea896849ff1e9a** (Arbitrum only) | — | — |
| `SAFOd` | — | — | **0xd7d3e185ff6fb01e984a5379d8e4af616c4aa31e** (Arbitrum only) | — | — |
| **PermissionManager** | 0x344278aff344d6fb960705dc18a4912221608472 | same | 0xa925c217e4c1c82ee721ebd496d3863d5c2d829a | same | same |
| **RedemptionManager** | 0xDA5599f04e9b437C8394b0c2BC68B502A66ebFe8 | same | 0x15ea0ec460a0e6847ec0aa8d50a84b3a51b95f74 | same | same |
| **Minter** | 0x5ed5a75eeed1934ea060186e35187eaa73331366 | 0xaead1f7c9b189816cb845363d142cfcf339084c2 | 0x4640a8bf08d5917dcaef42edb14d3e06e1b23f39 | 0xaead1f7c… | 0x3690367edd22ede1fe827258352f900fbd05b8dc |
| **MultiATM** | 0xBD6AD96f51E8d732811587468d0E2F9EFa55f605 | — | — | — | — |

*(Spiko's own docs page has a typo in the SPKCC Polygon cell — "0x0x903d…". Cosmetic.)*

**Starknet:** USTBL `0x020ff2f6021ada9edbceaf31b96f9f67b746662a6e6b2bc9d30c0d3e290a71f6` · EUTBL `0x04f5e0de717daa6aa8de63b1bf2e8d7823ec5b21a88461b1519d9dbc956fb7f2` · UKTBL `0x0153d6e0462080bb2842109e9b64f589ef5aa06bb32b26bbdb894aca92674395` · SPKCC `0x04bade88e79a6120f893d64e51006ac6853eceeefa1a50868d19601b1f0a567d` · eurSPKCC `0x06472cabc51a3805975b9c60c7dec63897c9a287f2db173a1d6c589d18dd1e07` · SAFO `0x035bdc17f7a7d09c45d31ab476a576d4f7aad916676b2948fe172c3bcb33725a` · eurSAFO `0x0128f41ef8017ab56140ffad6439305a3196ed862841ba61ff4d78e380c346a6` · gbpSAFO `0x06e8a99926ff6d56f4cb93c37b63286d736cd1f81740d53f88b4875b4cbe7f49` · chfSAFO `0x06723dcb428eddb160c5adfc2d0a5e5adc184bf6a7298780c3cbf3fa764f709b` · PermissionManager `0x07c7a6db2763d01aa889702bf5eb7b88a01a9df11da0e3d45c96a140c1f43ba3` · Redemption `0x0746f632d9244dcabb7995b254f660b18b0ce82aba38c3318835f4d10cecc3a4`

**Stellar (Soroban):** USTBL `CARUUX2FZNPH6DGJOEUFSIUQWYHNL5AVDV7PMVSHWL7OBYIBFC76F4TO` · EUTBL `CBGV2QFQBBGEQRUKUMCPO3SZOHDDYO6SCP5CH6TW7EALKVHCXTMWDDOF` · UKTBL `CDT3KU6TQZNOHKNOHNAFFDQZDURVC3MSTL4ML7TUTZGNOPBZCLABP4FR` · SPKCC `CDS2GCAQTNQINSCJUJIVBJXILKBWP5PU7LOBGHMP3X47QCQBFKPMTCNT` · eurSPKCC `CDWOB6T7SVSMMQN5V3P2OPTBAXOP7DAZHGVW3PYTZIKHVFKN6TBSXR6A` · SAFO `CDGSC6BA4TCAOVSFQCUEHDMOIIHYYVNYBT6YEARS4MX3ITAHUINVGQHX` · eurSAFO `CBOOCGZSVRSZFRE4U2NWR2B4RXYVJWRCBTGOUD2JPI2TDJPWMTJX7FZP` · gbpSAFO `CAGYRRKPFSWKM6SJOE4QAAVYMOSHMDS5WOQ4T5A2E6XNCU7LZZKUNQKP` · chfSAFO `CAJD2IBSP7VO2VYJQUYJSOGPJINTUYV7MQITINXVPTIH3CCLCUENNMW4` · PermissionManager `CBGHLRSX5D5YMBPNK4ZGMUTJUHFIT7YGXGJURM5LFNZ7B6WNSXLGS26M` · Redemption `CAVZK26ERVGKGXLQGEOKPAQGIZS2YKN4BSXOYDMUY365EV66ZNSFEDBS`

**Solana (SPL mints, 5 dp):** USTBL `3E2qphMMBQtH3HZH2ZSg7CkbF8gSLePuoy7yVpkDxHGn` · EUTBL `6rS8E5CQHLHmLenNNevUdJ9APzKNairr1kfWAM3EhDX3` · UKTBL `DEtiguzuMC72hRkMHETcsXeKrJ6Djb6tMebQqjZoBSgt` · SAFO `BYwEFWHUQp7Biqye6TvcjSF1ZYbL1StE5BuFRkKejexo` · eurSAFO `6ALgseJyDVHbXVep9hcqEB92xNUZJFLQ66PWoHbGu4P7` · chfSAFO `6Gst8o3L5uNtkUvhEg23HpDLpYRdNQTgdn1Bc7jnCM5c` · eurUSTBL `Gy3Z9BuZAXHgtcXTyViwPu1dSvps82G3PSBaCRbFSRgz` · eurUKTBL `BF1LXDCrm4eHMssw5wrYHeT3Q2b139E5wLxKLWJEZXtU`

**On-chain NAV oracles.** Ethereum uses **Chainlink and RedStone** feeds (USTBL `0x477e363c51ab0c4d13b22cd6b57d56d4a3cb7abe`, EUTBL `0xfd628af590c4150a9651c1f4ddd0b4f532b703ae`, SPKCC `0x9e37DBF40fE5Fe9320E45fe6B95b000aa05459A9`, eurSPKCC `0x4B2C406f0Dbf7624a32971277DA7B4C43A7A942b`). Polygon/Arbitrum/Base/Etherlink use Spiko's own oracle contracts. https://docs.spiko.io/documentation/tokenization/nav

---

#### 6. AUM, ATH, currency split, growth trajectory, discrepancies

##### Current AUM — authoritative issuer numbers (Public API `GET /v0/share-classes/{symbol}/totals`, fetched 2026-08-05; NAV dated 2026-08-04 except SPKCC/eurSPKCC dated 2026-07-31)

| Share class | AUM (native) | AUM (USD, at FX below) | Holders | NAV | 30d yield | Cumulative interest paid | Cumulative order volume |
|---|---|---|---|---|---|---|---|
| `eurSAFO` Spiko Euro | **€849,043,297.20** | $978,972,193 | **6,834** | 1.009638 | 2.57% | €3,711,520.87 | €1,489,348,591.75 |
| `EUTBL` Spiko T-Bills Euro | **€794,779,184.62** | $916,404,243 | **3,098** | 1.056324 | 2.19% | €13,789,555.29 | €4,453,309,728.20 |
| `USTBL` Spiko T-Bills Dollar | **$159,454,068.50** | $159,454,069 | 824 | 1.091779 | 3.57% | $8,410,354.27 | $910,089,657.94 |
| `SAFO` Spiko Dollar | **$158,424,620.23** | $158,424,620 | 447 | 1.016099 | 4.12% | $1,862,597.52 | $321,026,866.75 |
| `gbpSAFO` Spiko Pound | **£22,445,785.76** | $30,190,754 | 169 | 1.016239 | 4.17% | £166,366.69 | £28,916,778.20 |
| `eurSAFOd` Spiko Euro – D | **€23,074,162.27** | $26,605,201 | 12 | 1.005516 | 2.468% | €1,360.58 | €23,272,801.69 |
| `UKTBL` Spiko T-Bills Pound | **£13,343,497.43** | $17,947,793 | 404 | 1.026101 | 3.45% | £263,626.90 | £68,301,247.11 |
| `eurSPKCC` Cash & Carry EUR | **€6,585,760.93** | $7,593,580 | 35 | **0.997302** | 0.95% | **−€122,686.05** | €64,343,620.50 |
| `SPKCC` Cash & Carry USD | **$6,039,905.70** | $6,039,906 | 13 | 1.020177 | 2.76% | $230,894.12 | $66,958,493.49 |
| `eurUKTBL` | €50,199.02 | $57,881 | 1 | 1.045682 | 4.47% | €20,199.02 | €1,970,000 |
| `eurUSTBL` | €9,875.53 | $11,387 | 1 | **0.987553** | −5.83% | **−€124.47** | €10,000 |
| `SAFOd` Spiko Dollar – D | $1,009.46 | $1,009 | 1 | 1.009455 | 4.014% | $9.46 | $1,000 |
| `chfSAFO` Spiko Swiss Franc | **CHF 0** | $0 | **0** | 1.000000 | 0.24% | CHF 0.0013 | CHF 40.00 |
| **TOTAL** | | **≈$2,301,702,636** | | | | | |

FX used: **EUR/USD 1.153030**, **GBP/USD 1.345056** — recovered from DefiLlama's own `tokensInUsd ÷ tokens` ratios divided by Spiko's published NAVs (internally consistent to 6 dp across all five EUR and both GBP tickers).

**Cumulative interest accrued across all products, all-time: $31,084,542** (https://data.spiko.io/, 2026-08-05).

##### Currency split — **EUR dominates ~5.8:1 over USD**

| Currency | AUM (USD equiv.) | Share |
|---|---|---|
| **EUR** (eurSAFO, EUTBL, eurSAFOd, eurSPKCC, eurUKTBL, eurUSTBL) | **$1,929,644,485** | **83.8%** |
| **USD** (USTBL, SAFO, SPKCC, SAFOd) | **$323,919,604** | **14.1%** |
| **GBP** (UKTBL, gbpSAFO) | **$48,138,547** | **2.1%** |
| **CHF** (chfSAFO) | $0 | 0.0% |

Cross-check: Spiko itself says *"the euro… accounts for **83.5%** of all assets placed with Spiko across every currency (as of July 19, 2026)"* — https://www.spiko.io/blog/500-000-euros-instant-withdrawal. My 83.8% on 2026-08-05 agrees.

**The headline EUTBL-vs-USTBL fact:** EUTBL €794.78M = **$916.40M** vs USTBL **$159.45M** — **EUTBL is 5.75× USTBL**. On the Smart Cash side the same skew holds: eurSAFO $978.97M vs SAFO $158.42M = **6.18×**. Spiko is emphatically a **euro** franchise; the dollar products are a minority sleeve. (This is the inverse of essentially every US-based tokenized-MMF issuer.)

##### Split by product line

| Product line | AUM (USD) | Share |
|---|---|---|
| **Spiko Smart Cash (SAFO sub-fund, all classes)** | **$1,194,193,777** | **51.9%** |
| **Spiko T-Bills (EUTBL + USTBL + UKTBL + EUR classes)** | **$1,093,875,373** | **47.5%** |
| **Spiko Cash & Carry (SPKCC + eurSPKCC)** | **$13,633,486** | **0.6%** |

**Smart Cash overtook the T-Bill MMFs within ~4.5 months of launch.**

##### ATH and trajectory

- **ATH = $2,265,146,182, set 2026-08-05 — 0% from ATH** (DefiLlama, as supplied). Spiko's own dashboard shows $2.27B the same day. **But** the DefiLlama series is discontinuous: pre-2026-07-24 it excludes SAFO entirely, so "ATH" is not a like-for-like time series. On a constant-product basis Spiko has grown monotonically; the 2026-07-24 step is an adapter change, as proven above.
- Milestones from Spiko's own publications:
  - **12 June 2024** — public launch of EUTBL + USTBL, "the world's first tokenized money market funds" and the first EU UCITS with a fully tokenized register (https://www.spiko.io/blog/spiko-launches-the-worlds-first-tokenized-money-market-funds).
  - **17 April 2025** — "over €220 million in AUM and a client base of 700 companies" (Bpifrance subscription press release).
  - **17 July 2025** — "over $400 million in AUM… more than $900 million in working capital from over 1,000 businesses processed through the platform… entirely organic growth, achieved without any dedicated sales efforts" (Series A release).
  - **19 February 2026** — **crossed $1bn** ("$1.03B"): Spiko Euro (then T-Bills) **€639.4M / 2,949 users**; Spiko Dollar **$218.9M / 918 users**; Spiko Pound **£6.2M / 245 users**; Spiko Cash & Carry **$43.3M / 137 users**. **B2B = >92% of AUM**; **France = $888.4M = 86% of AUM**; largest single holder in Spiko Euro = **2.8%** of that fund; largest in Dollar **10.9%**, in Pound **17.8%**. Since inception: **26,600+ transactions** (10,358 B2B subscriptions, 6,442 B2B redemptions, 7,100 B2C subs, 2,708 B2C redemptions), **cumulative transaction volume $2.85bn** ($2.66bn B2B / $187.2M B2C), weekly volumes regularly >$50M. (https://www.spiko.io/blog/1-billion-aum-numbers)
  - **22 July 2026** — SAFO alone "more than $1B AUM and more than 6,500 users", four months after launch.
  - **2026-08-05** — $2.27bn / 11,738 users.
- Supplied DefiLlama monthly series (Aug-2024 $28.8M → Jan-2025 $133.9M → Jul-2025 $381.4M → Jan-2026 $725.1M → Apr-2026 $1.153B → Jul-2026 $1.099B → Aug-2026 $2.265B). Two caveats: (a) the Apr→Jul-2026 *decline* ($1.153B→$1.099B) is a genuine T-Bills-only contraction, consistent with clients rotating into the higher-yielding SAFO which DefiLlama was not yet counting; (b) the Jul→Aug jump is the adapter artifact.
- Spiko's own live growth metrics (https://data.spiko.io/web3, Dune, refreshed ~2026-08-04): **Total AuM USD $2,245,629,954** · **Total holders 11,657** · **Active wallets 30d 6,982** · **New holders 30d +2,251** · **AuM growth 30d +10.14%, 90d +36.05%, YTD +213.79%**. Root dashboard (same day): **$2.27B / 11,738 users / +10.84% MoM AUM (+$222.15M) / +10.96% MoM users (+1,168)**.

##### Cross-source discrepancies — flagged with both numbers

| Metric | Spiko Public API / dashboard | Other source | Note |
|---|---|---|---|
| Total AUM | **$2.27B** (data.spiko.io) / **≈$2.3017B** (API sum) / **$2,245,629,954** (Spiko's Dune page) | **$2,265,146,182** (DefiLlama) | Three of Spiko's own surfaces disagree by ~$56M. The Dune page is on-chain-only and lags; the API sum is the true book. |
| EUTBL total value | **€794,779,184.62 ≈ $916.40M** | **$904,970,237** (DefiLlama, excl. Starknet) · **$898,455,751** (rwa.xyz, 2026-08-05) | DefiLlama short by the Starknet leg; rwa.xyz short by ~$18M with no stated cause. |
| EUTBL token supply | **752,400,953.32542 shares** (API `totalShares`) | **739,179,286.19** (rwa.xyz) | 1.8% gap. |
| EUTBL holders | **3,098** (API) / **3,093** (dashboard) | **3,824** (rwa.xyz) | rwa.xyz is 23% higher — it likely counts on-chain addresses, Spiko counts investor accounts. |
| USTBL total value | **$159,454,068.50** | **$148,129,260** (DefiLlama, excl. Starknet) · **$145,519,602** (rwa.xyz) | |
| USTBL holders | **824** | **924** (rwa.xyz) | |
| EUTBL/USTBL management fee | **0.25% p.a.** (docs "Annual Fees"; API `managementFees` 0.0025) | **0.30%** (rwa.xyz) · **0.30% incl. tax + max 0.10% operating** (prospectus fee table P1/P2) | The prospectus **caps** at 0.30%+0.10%; Spiko **charges** 0.25%. rwa.xyz quotes the prospectus cap. All three are "correct" at different layers. |
| gbpSAFO annual fee | **0.30%** (docs) / `managementFees` 0.0025 (API) | **0.25% TTC** cap for GBP shares (prospectus) | Docs' 0.30% presumably folds in the ≤0.10% operating charge. |
| Amundi AMF licence | **GP-04000036** (docs smart_cash/stakeholders) | **GP-10400036** (prospectus §3.2.4) | Two Spiko documents disagree. Prospectus is the legal document. |
| Spiko Finance address | **16 rue des Immeubles Industriels, 75011 Paris** (docs legal notice, prospectus) | **229 rue Saint-Honoré, 75001 Paris** (website footer) | Both published concurrently. |
| Stellar token standard | Custom Soroban contract (Spiko repo) | **"Stellar Asset Contract (SAC)"** (rwa.xyz) | rwa.xyz is wrong. |

---

#### 7. Feature list — what a user can actually do

**Accounts and money movement**
- Open an account as an **individual or a legal entity** (business treasury accounts are the core use case). Sub-accounts: an investor can hold multiple named **Accounts** (e.g. "Corporate Treasury" vs "Corporate Working Capital"), each holding one or more share classes.
- **Multi-user access management** with granular permissions and full audit logs (https://docs.spiko.io/documentation/account_management/multi_users; Conquest case study cites "granular permission management, multi-tenant architecture… full traceability of actions through audit logs").
- **Dedicated virtual IBAN (vIBAN) per Account per Share Class** — incoming transfers auto-reconcile with real-time notification, no manual matching. Not every share class has one; those fall back to a wire reference generated by a deposit order. (https://docs.spiko.io/embedded/spiko_embedded/core_architecture)
- **Payment rails supported:** EUR — SEPA, TARGET2, SWIFT. GBP — CHAPS, BACS, Faster Payments, SWIFT. USD — SWIFT. CHF — SIC, SWIFT. Plus **SEPA Direct Debit** (`create-deposit-order-by-direct-debit`, `create-subscription-order-by-direct-debit` endpoints).
- **Instant withdrawals: €500,000/day, 24/7 incl. weekends, free**, EUR products only (see §3).
- **Withdrawal bank-account ownership is enforced** — individual accounts must match the holder's name; corporate accounts must be in the entity's name. Mismatched withdrawals are rejected.
- **Stablecoin subscription and redemption — a genuine world first.** Since **30 June 2026** the Spiko T-Bills funds accept subscriptions and redemptions in **EURC and USDC** natively *at the fund level*, via **Coinbase Payments** integrated as a fund payment provider. Spiko: *"Our funds are now the first UCITS in the world to accept stablecoin payments natively at the fund level… Getting the depositary bank CACEIS and the AMF to approve Coinbase as a fund payment provider had never been done before. It is the result of nearly two years of work."* The prospectus formalizes this: payment *"may be made via book-entry currency (i.e., by bank transfer) or by transferring electronic money tokens… each electronic money token is deemed to be equal to one unit of its reference currency."* Investors bear the on-chain transfer fees and bear full loss risk if tokens are sent to a wrong address; the management company may suspend the option or refuse a token redemption for AML reasons. (https://www.spiko.io/blog/spiko-launches-stablecoin-deposits-and-withdrawals)
- **Currency exchange, zero fee** — deposit/withdraw EUR into the USD or GBP T-Bill funds, or transfer internally between Spiko T-Bills Euro and Dollar/Pound (~2 business days). FX at **Bloomberg BFIX 11:30 CET**, **no conversion fee**.
- **Self-custody:** clients may opt in to hold shares in their own wallet on any of the eight supported DLTs, chosen at subscription. If a client loses wallet access, the management company can remediate for **up to €500 ex-VAT**.
- **Accounting/tax:** downloadable account statements; accounting-position history endpoints; dedicated guidance for French vs non-French tax residents; French residents are warned that internal EUR↔USD switches and secondary transfers are taxable events.

**APIs** (https://docs.spiko.io/developers/introduction) — three surfaces:
1. **Public API** (no auth, `https://public-api.spiko.io/v0`) — funds, share classes, fund assets (daily portfolio composition, explicitly for CRR look-through), NAV history, index values, yields, exchange rates, SPKCC chart data. OpenAPI at `/v0/docs/openapi.json`.
2. **Investor API** — accounts, deposit instructions, subscription orders (incl. direct debit), redemption orders (incl. **instant**), transfer orders, withdrawal orders, portfolio + totals, transactions, bank accounts, statements, yield history.
3. **Distributor API** — investor creation/KYC upload, investor JWTs, distributor-investor contracts and **per-investor fee overrides** (`update-distributor-investor-contract-fee`, `get-paid-fees`), deposit/withdrawal/**swap** orders, allowed share classes, swap routes, wallets, user invitations, **webhooks** (create/enable/disable/rotate signing secret/list events), idempotency keys, versioning, and a **sandbox**.
- Technical standards cited by a partner: **REST, OAuth 2.0, encryption, dedicated sandbox**.

**Spiko Embedded — three operating models** (https://docs.spiko.io/embedded/spiko_embedded/operating_models):
1. **Retrieve Account Data** — surface Spiko balances/positions/history inside your product, no licence needed, no distribution.
2. **Distribute with Spiko's Licence** — Spiko is the regulated investment firm; you are a business introducer. For unregulated SaaS/TMS/accounting platforms and for EEA-regulated non-investment firms (PIs, EMIs, CASPs).
3. **Distribute with Your Licence** — you are the investment-services provider; Spiko is infrastructure. Either **Named Accounts** (default, needs RTO authorisation) or **Omnibus Account** (single account in your name, Spiko never sees the end-users; requires additional safekeeping/administration authorisation).
- **Country coverage** (30 EEA countries listed). "Retrieve Account Data" is available in all 30. "Distribute with Spiko's Licence – Named Accounts" is available in only **6**: Belgium, France, Germany, Luxembourg, Netherlands, Spain. "Omnibus" and "Distribute with Your Licence" cover 25 (excluded: Hungary, Iceland, Norway, Romania, Slovenia). Non-EEA on request via api@spiko.io.

**Not available:** there is **no Spiko card**, **no current account**, and **no lending product of Spiko's own**. Lending against shares is provided by third parties (Morpho + SG-FORGE — see §11). *(Verified by absence across the website product menu, docs, and API surface — Spiko's product menu is exactly: Spiko Euro / Dollar / Pound / Swiss Franc / T-Bills / Cash & Carry.)*

---

#### 8. Fee model — how Spiko makes money

**Zero on the transaction side, everywhere:** subscription fees **0%**, redemption fees **0%**, on every share class (API `subscriptionFees`/`redemptionFees` = "0"; prospectus fee tables: "None"). No spread on FX (BFIX mid). No withdrawal fee, no penalty, no notice period. Instant SEPA withdrawals are free and *Spiko covers the cost*.

**Annual management fee, deducted daily pro-rata from accrued interest** (so all displayed yields are net):

| Product | Docs "Annual Fees" | API `managementFees` | Prospectus cap |
|---|---|---|---|
| EUTBL / USTBL / UKTBL | **0.25% p.a.** | 0.0025 (EUTBL, USTBL, eurUSTBL); **0.001 (UKTBL, eurUKTBL)** | **0.30% incl. tax + max 0.10% operating expenses** |
| `SAFO` / `eurSAFO` | **0.23%** | 0.0025 | **0.25% TTC** (EUR/USD/GBP/CHF/SEK/NOK/DKK/PLN/HUF/CZK shares) |
| `gbpSAFO` | **0.30%** | 0.0025 | 0.25% TTC |
| `chfSAFO` | **0.15%** | 0.0015 | 0.25% TTC |
| `eurSAFOd` / `SAFOd` / `gbpSAFOd` (D shares) | — | **0.0035** | **0.40% TTC** |
| `SPKCC` / `eurSPKCC` | **0.10% management + 1.00% p.a. Marex note cost + 25% performance fee above SOFR/€STR** | 0.001 | (FPS, separate document) |

Notes:
- **UKTBL's API `managementFees` is 0.001 (10bp)** while the docs' T-Bills fee page says 0.25% for all three MMFs. *Flagged — Spiko's own two sources disagree on UKTBL.*
- **Performance fee exists only on SPKCC**: 25% of return above the currency's risk-free rate; nothing if the fund underperforms. Worked example from Spiko: 5% return vs 2% SOFR → 25% × 3% = **0.75%**. The SICAV sub-funds carry **no** performance fee (prospectus P5: "None").
- **SPKCC's all-in drag is ~1.10% + performance fee** — much heavier than the MMFs, because the Marex structured note costs 100bp.

**How Spiko makes money beyond the fee:**
1. **Its own share of the management fee** as distributor/transfer agent (the prospectus says fees "not paid to the Sub-Fund revert to the Management Company, the Distributor, etc.").
2. **The SAFO spread wedge.** The bank pays the fund the risk-free rate + ~40–45bp gross; investors receive risk-free rate + ~19–40bp net. Spiko states plainly: *"The difference between what the bank pays and what investors receive covers Spiko's intermediaries for this fund, such as Amundi."* This is a structurally richer revenue line than a 25bp MMF fee.
3. **Distributor fee overrides.** The Distributor API exposes `update-distributor-investor-contract-fee` and `get-paid-fees` — partners can be assigned per-investor fee schedules, i.e. Spiko sells wholesale and partners retail with a margin.

Investor-borne costs Spiko does **not** absorb: on-chain gas for self-custodied transfers and for stablecoin subscriptions (prospectus is explicit), and up to €500 ex-VAT if Spiko must technically remediate a lost wallet.

---

#### 9. Customers, named integrations, partners and investors

##### Customer profile
- **B2B-dominant.** At the $1bn mark (Feb 2026): **B2B > 92% of AUM**, and B2B users outnumbered B2C users from mid-2025. Segments Spiko markets to: start-ups, holding companies, SMEs, fintechs, crypto-natives ("web3"), real estate companies, freelancers, health, individuals.
- **Geographically French-heavy but diversifying:** France = **86% of AUM ($888.4M)** as of Feb 2026, "largely because, until recently, our sales and marketing activities were confined to France. Since obtaining MiFID investment firm status in January [2026], we can now offer brokerage services across Europe." User base spans **>20 countries**.
- **Regulated-entity use case:** PSPs/EMIs safeguarding client funds under PSD2/EMD2; MiFID investment firms; credit institutions using CRR Art. 132 look-through; **stablecoin issuers** meeting MiCA Art. 38 reserve requirements.
- **Low concentration:** largest single holder in Spiko Euro = 2.8% of that fund (Feb 2026); Dollar 10.9%; Pound 17.8%.

##### Named partners and integrations (all with primary sources)

| Partner | What | Date | Source |
|---|---|---|---|
| **Amundi** | Delegated portfolio manager of the SAFO sub-fund; Europe's largest asset manager, €2.4tn AUM | 19 Mar 2026 | spiko.io/blog/spiko-amundi-safo ; press release cdn.spiko.finance/press_releases/Press_Release_SAFO_EN.pdf |
| **BNP Paribas** | TRS counterparty for SAFO; spread contracted **through end-2027 on €1bn notional** | 2026 | docs smart_cash/stakeholders ; blog what-is-spiko-smart-cash |
| **CACEIS Bank (Crédit Agricole)** | Depositary, custodian, fund administrator, holder of all client cash. First to register client subscriptions in tokenized UCITS on public Ethereum | 7 Oct 2024 | spiko.io/blog/caceis-enregistre-les-souscriptions-… |
| **Twenty First Capital** | Management company of the SICAV and of the Cash & Carry FPS | since 2024 | prospectus |
| **BNY Mellon** | Sub-custodian for U.S. T-Bills | — | docs tbills/stakeholders |
| **HSBC** | Sub-custodian for UK gilts; GBP correspondent | — | same |
| **JPMorgan Chase** | USD correspondent bank | — | same |
| **PwC France** | Statutory auditor | — | same |
| **Marex** (LSE-listed) | SPKCC structured-note issuer and executing broker | 2025 | docs cash_and_carry/stakeholders |
| **Compass Financial Technologies** | Administrator of the SPKCARRY index | 2025 | same |
| **Chainlink** | **SmartData** NAV feeds on Ethereum (16 Oct 2024, in collaboration with CACEIS) and **CCIP** as preferred cross-chain standard for EUTBL/USTBL (1 Jul 2025) | 2024–25 | spiko.io/blog/spiko-in-collaboration-with-caceis-… ; /spiko-chainlink-ccip |
| **RedStone** | Second NAV oracle provider on Ethereum | — | docs tokenization/nav |
| **Société Générale–FORGE** | Partnership; EURCV/USDCV MiCA stablecoins as the borrow asset against Spiko collateral | 23–30 Sep 2025 | spiko.io/blog/spiko-morpho-sg-forge |
| **Morpho** | Lending protocol hosting the EUTBL→EURCV, USTBL→USDCV and eurSAFO→EURCV markets | Sep 2025 / Jul 2026 | same + /borrow-stablecoins-against-your-safo-shares |
| **Steakhouse Financial** | Curator that launched the SAFO→EUR CoinVertible Morpho market | 22 Jul 2026 | /borrow-stablecoins-against-your-safo-shares |
| **Coinbase (Coinbase Payments)** | Fund-level EURC/USDC settlement provider — approved by CACEIS **and the AMF**, a first | 30 Jun 2026 | /spiko-launches-stablecoin-deposits-and-withdrawals |
| **Bpifrance** | (i) Equity investor via its Digital Venture Fund; (ii) **subscribed to the Spiko Euro fund with its own balance sheet** | 17 Apr 2025 | /bpifrance-spiko-subscription |
| **Memo Bank** | French SME bank (ECB-authorised) offering Spiko MMFs inside its workspace; **>€35M allocated within two weeks** of launch | 24 Jul 2025 | /memo-bank-spiko-money-market-funds |
| **Bitstack** | France's #1 Bitcoin savings app, **350,000+ users across 20 European countries**; "Bitstack Boost" = white-labelled Spiko Smart Cash Euro at **2.51% net**, from €1, withdrawable within one business day | 23 Jun 2026 | /bitstack-boost-spiko-… |
| **Ramify** | "Digital alternative to private banking"; white-label Smart Cash for its B2B clients | 8 Jul 2026 | /ramify-chooses-spiko-for-its-new-b2b-offering |
| **Conquest / Canary** | €500M European infrastructure fund manager; **17 portfolio companies** connected via API across **3 countries**, integration built in **3 weeks**; targets all 50 entities | 26 May 2026 | /how-conquest-… |
| **Fygr** | Cash-flow management SaaS; named as an early distribution partner | Jul 2025 | Series A release |
| **Gide Loyrette Nouel** | Law firm; legal structuring of the tokenized funds | 2024 | launch release |

**Scale of the partner channel:** *"With around twenty partners, Spiko delivers its treasury yield services to thousands of clients on a white-label basis. Today this channel represents nearly **€500 million in assets, growing 15% per month since September**."* — https://www.spiko.io/blog/ramify-chooses-spiko-for-its-new-b2b-offering (8 July 2026). That is ~22% of total AUM coming through embedded distribution.

Chains that are also commercial partners in practice: **Stellar (SDF)** — 61% of on-chain AUM, contracts audited by Halborn; **Etherlink (Tezos)**; **Starknet**; **Arbitrum**; **Base**; **Polygon**; **Solana**.

##### Investors — **verified list, and a correction**

**€4M seed, announced 12 June 2024** (https://www.spiko.io/blog/spiko-launches-the-worlds-first-tokenized-money-market-funds): led by **Frst**, with **Blockwall**, **Kima [Ventures]**, **Financière Saint James**, **Bpifrance**, and angels **Adrien Montfort (Sorare)**, **Frédéric Montagnon (Arianee)**, **Jean-Charles Samuelian (Alan)**, **Nicolas Bacca (Ledger)**.

**$22M Series A, announced 17 July 2025** (https://www.spiko.io/blog/spiko-raises-22m-led-by-index-ventures): led by **Index Ventures** (Julia Andre, partner), with **White Star Capital**, **Frst**, **Rerail**, **Blockwall**, and **Bpifrance's Digital Venture Fund**. Angels: **Nikolay Storonsky** (Revolut co-founder), **Jean-Luc Robert** (Kyriba founder), **Zach Abrams** (Bridge co-founder), **Harsh Sinha** (Wise CTO), **Lionel Assant** (Blackstone co-CIO), and **Pennylane's founding team**.

**Correction to the working assumption:** the hypothesised list was "Karatage, White Star Capital, Blockwall, Frst, Cygni."
- **Confirmed: White Star Capital, Blockwall, Frst.**
- **Missing from the hypothesis and clearly material: Index Ventures (the lead), Bpifrance, Rerail, Kima, Financière Saint James.**
- **Karatage: UNVERIFIED.** Not named in any Spiko press release, blog post, docs page or the prospectus. karatage.com returned no readable content.
- **Cygni: UNVERIFIED.** Not named in any Spiko primary source.
Do not repeat Karatage/Cygni as fact without an independent source.

**Founders:** Paul-Adrien Hyppolite (CEO) — previously responsible for the regulation of financial-instruments markets at the French Treasury; ENS + École polytechnique, economics and finance. Antoine Michon (COO) — ministerial adviser for the digital transformation of the French state, previously deployment lead at Palantir; École polytechnique, applied maths. Company founded **June 2023**; nine-person team at the time of the Series A.

---

#### 10. Known limitations, criticisms, incidents, depegs, regulatory actions

**Incidents / hacks / depegs: none found.**
- **DefiLlama's hacks dataset (`api.llama.fi/hacks`) contains zero Spiko entries** (checked 2026-08-05).
- No security incident, exploit or fund-freeze event appears in Spiko's blog, docs, changelog or tech blog.
- No AMF or ACPR enforcement action against Spiko Finance or the Spiko SICAV was found in any source I could reach.
- **Caveat, stated plainly: WebSearch was unavailable for this research.** Absence of adverse news across issuer-controlled sources plus DefiLlama plus rwa.xyz is *suggestive*, not conclusive. Press coverage, forum criticism, and regulator bulletins were not searchable. **Treat "no incidents" as UNVERIFIED at the level of independent journalism.**

**Real, verifiable limitations:**

1. **Not capital-guaranteed, and two share classes are currently below par.** `eurSPKCC` NAV = **0.997302** (2026-07-31) with **cumulative interest of −€122,686.05** — the EUR-hedged Cash & Carry class has lost money since inception. `eurUSTBL` NAV = **0.987553** with cumulative **−€124.47** and a **−5.83% 30-day yield** (unhedged EUR exposure to a USD fund). Spiko's own docs carry a "Currency Risk" warning: *"Currency markets are volatile, and you may lose money due to changes in exchange rates."*
2. **Redemption gates are contractual, at 10% of net assets**, for up to 20 NAVs in a rolling quarter / max 1 consecutive month, with pro-rata partial fills and *irrevocable* carried-forward orders. Swing pricing additionally applies to SAFO. Daily liquidity is a *policy*, not a guarantee.
3. **The issuer can freeze and force-burn.** On EVM, `pause`, `burn(from, amount)` (explicitly permitted from a non-allowlisted account) and UUPS `upgradeToAndCall` are all admin-callable. Same on Stellar (PAUSER_ROLE / BURNER_ROLE / owner-gated upgrade) and Starknet. Spiko frames this positively (*"your fund shares cannot be lost or stolen"*), but it is unilateral issuer control over holder balances, and the contracts are **upgradeable proxies** — the code can be replaced.
4. **Allowlist means these are not bearer assets.** Every counterparty must be pre-approved. This is the single biggest constraint on composability (§11).
5. **US persons are wholly excluded**, plus ~50 other jurisdictions including South Africa, Nigeria, Vietnam, Panama, Bulgaria and Monaco. Named-account distribution under Spiko's own licence works in only **6 of 30 EEA countries**.
6. **Cash & Carry is expensive and risk-2/7**: 1.00% Marex note cost + 0.10% management + 25% performance fee above the risk-free rate, D+2 liquidity, €100k/$120k minimums, and only **13 + 35 holders** for a combined **$13.6M**. It has not found product-market fit.
7. **Dead and near-dead share classes.** `chfSAFO`: **0 AUM, 0 holders** since launch (cumulative orders CHF 40.00 — a test transaction). `eurUSTBL`: **1 holder, €9,876**. `eurUKTBL`: **1 holder, €50,199**. `SAFOd`: **1 holder, $1,009**. Seven further share classes (GBP D, SEK, NOK, DKK, PLN, HUF, CZK) are registered in the prospectus but not yet launched.
8. **Solana is announced but effectively empty** — only SAFO (~$10M); EUTBL, USTBL, UKTBL and eurSAFO all have ~zero supply there. The docs' network list still omits Solana entirely, contradicting the prospectus. Minor but real inconsistency in public disclosure.
9. **Concentration risk is meaningful in the smaller funds.** Even at the $1bn milestone, Spiko Pound's largest holder was **17.8%** of that fund and Spiko Dollar's **10.9%**. With UKTBL at £13.3M and 404 holders today, one exit is material.
10. **France concentration** — 86% of AUM as of Feb 2026. European expansion only became legally possible in January 2026 with the MiFID licence.
11. **Single points of failure by design:** one depositary (CACEIS) across every product; one TRS counterparty (BNP Paribas) for the entire $1.19bn SAFO line; one note issuer (Marex) for SPKCC; one transfer agent (Spiko Finance) maintaining the sole legal register, with **no Euroclear France backup**.
12. **DLT and wallet risk are disclosed as fund-level risks**: *"malfunctions and/or attacks they may be susceptible to… may temporarily impact the issuance, redemption, and transfer of shares"*, and loss of a wallet key is the investor's problem (Spiko will remediate for up to €500 ex-VAT). Stablecoin settlement carries an explicit disclaimer that neither the SICAV nor anyone else is liable for tokens sent to a wrong address.
13. **Disclosure inconsistencies** across Spiko's own surfaces — three different total-AUM figures, two management-fee figures per product, two AMF licence numbers for Amundi, two head-office addresses, a network list that contradicts the prospectus, and a typo'd contract address in the docs. Individually trivial; collectively they mean numbers should be taken from the API/prospectus, not the marketing pages.
14. **Third-party data quality is poor.** DefiLlama misattributes ~$22.8M, omits ~$26.6M of D-shares and an entire chain, and carries a stale description. rwa.xyz mislabels the Stellar standard and reports EUTBL ~$18M below the issuer's own book. Anyone sizing Spiko from aggregators will get it wrong.

---

#### 11. Composability — how composable is a French UCITS share, really?

**Short answer: barely, and only by explicit permission.** The allowlist is enforced inside `_update`/`transfer` on every chain, so **any smart contract that will ever hold, receive or move a Spiko token must itself be allowlisted by Spiko's PermissionManager.** There is no permissionless path. That rules out, by construction: Uniswap/Curve/Balancer pools, any AMM, any vault that accepts arbitrary ERC-20s, any bridge Spiko has not sanctioned, and any protocol that transfers tokens to unknown addresses (which includes most liquidation and flash-loan flows).

**What actually exists today — verified live on the Morpho GraphQL API, 2026-08-05:**

| Chain | Collateral → Loan | LLTV | Supply (USD) | Borrowed (USD) | Collateral posted (USD) | Market ID |
|---|---|---|---|---|---|---|
| Ethereum | **EUTBL → EURCV** | **96.5%** | **$3,002,569.49** | **$2,720,385.42** | **$3,065,392.53** | 0xaa7231d6bee28b578efe38b52e801d5d3067023853342fc06ded437d2a80ef98 |
| Ethereum | **eurSAFO → EURCV** | **94.5%** | **$12,058.70** | **$11,015.39** | **$15,013.92** | (Steakhouse market, launched 22 Jul 2026) |
| Ethereum | USTBL → USDCV | 96.5% | ~$0 | $0 | $0 | 0xa6395c255b2890a4df6be45df96bdc063af453a7c834c85c63b053d0443b7506 |
| Ethereum | USTBL → USDCV | 91.5% | $0 | $0 | $0 | 0xd81431620b647bc146579ff211469c565f217ba78dc2a7749386c67e10760950 |

That is the **entire** DeFi footprint: **$2.73M borrowed against ~$3.08M of Spiko collateral, on one chain, against one issuer's stablecoins.** Against $2.3bn of AUM that is **0.13%**.

- **The EUTBL market has been live since September 2025** and Spiko reports *"several million euros have already been borrowed against these shares"* over ten months — consistent with the ~$2.7M outstanding.
- **The eurSAFO market is 14 days old and has $11k borrowed.** Spiko's own framing: *"This is the first use case demonstrating SAFO's composability in DeFi."*
- **The USTBL markets are empty.** Both USDCV markets show zero supply and zero borrows — the dollar side has no demand.
- Liquidation works only because the fund NAV is published on-chain via **Chainlink** (Spiko: *"a lending market is only as reliable as the value of its collateral. The fund's net asset value (the very one computed daily by CACEIS) is therefore published onchain via Chainlink"*).
- The economics are Lombard lending, not leverage: LLTV 96.5% on a 1/7-risk MMF, so the borrower keeps earning the fund yield while accessing 24/7 stablecoin liquidity. Borrow APY on the EUTBL market was **1.77%** at time of query.

**Protocols with NO Spiko integration — checked, not assumed:**
- **Pendle** — queried `api-v2.pendle.finance/core/v1/{1,42161,137,8453}/markets`; **zero** markets referencing EUTBL/USTBL/UKTBL/SAFO/SPKCC.
- **Aave, Euler, Spark, Curve, Blackfin** — no listing, no announcement, no mention in Spiko's docs, blog or prospectus. Structurally these are hard: a Curve/Uniswap pool contract would need allowlisting *and* every LP interaction is a transfer to/from the pool, and Aave's aToken model mints a receipt token to arbitrary addresses. **UNVERIFIED that any of them has ever attempted an integration.**
- Spiko's *only* published DeFi partners are **Morpho** and **SG-FORGE**, plus **Chainlink/RedStone** as data providers and **Chainlink CCIP** for cross-chain movement.

**Honest characterisation:** Spiko's tokens are **permissioned, oracle-priced, single-venue collateral**. The composability story is real but narrow — it required Spiko to whitelist Morpho's contracts, SG-FORGE to issue a MiCA stablecoin on the other side, a curator (Steakhouse) to launch and manage the market, and Chainlink to carry NAV on-chain. Every additional venue needs the same four-party assembly. What tokenization has genuinely bought Spiko is **24/7 transferability between its own KYC'd clients, self-custody, a real-time-auditable register, cheap multi-currency share-class issuance, and API-native distribution** — not open DeFi money-legos. Spiko's own most-cited benefit is not composability at all: it is that acting as its own on-chain transfer agent lets it serve a €1 minimum profitably, which legacy transfer-agent economics cannot.


---

### Addendum D — Matrixdock (STBT + XAUm): deep-dive supersession

*Appended 2026-08-05. Full re-research from the real documentation host (`matrixdock.gitbook.io/matrixdock-docs`, which does serve `llms.txt` and `llms-full.txt`), plus deployed contract source, on-chain minter configuration reads, and issuer terms & conditions. **Where it conflicts with the Matrixdock section in the body, this section governs.** It is also the source of the ERC-1400 correction applied to Addendum A5 above — STBT is a genuine ERC-1400-family security token, contrary to this dossier's original working thesis.*

### Matrixdock (STBT + XAUm) — full dossier (supersedes the body section)

*Research date: 2026-08-05. Every figure below carries a date and a source URL. Items that could not be verified are marked **UNVERIFIED** and no figure has been invented. Cross-source conflicts are shown with all competing numbers.*

**Canonical documentation** — `docs.matrixdock.com` does not resolve. The real docs live at **https://matrixdock.gitbook.io/matrixdock-docs/v/english/** (English tree: `https://matrixdock.gitbook.io/matrixdock-docs/english/...`). The site publishes a machine-readable index at **https://matrixdock.gitbook.io/matrixdock-docs/llms.txt** and a full corpus dump at **https://matrixdock.gitbook.io/matrixdock-docs/llms-full.txt**; any page can be retrieved as Markdown by appending `.md` to its URL. `www.matrixdock.com` is behind Cloudflare and blocks `ClaudeBot` via robots.txt (`https://www.matrixdock.com/robots.txt`), and its `/sitemap.xml` returns a Cloudflare block page — it must be read through a renderer proxy (Jina Reader) or WebFetch.

---

#### 1. What these things are

##### Matrixdock (the company)

Matrixdock is the real-world-asset (RWA) tokenization arm of the Matrixport / **BIT** group. Per its own docs (https://matrixdock.gitbook.io/matrixdock-docs/english/get-started/what-is-matrixdock), Matrixdock was **founded in February 2023** and describes itself as "Asia's Real World Assets (RWA) leader," was "the first in Asia to introduce a tokenized short-term treasury bill product, STBT," and won the "Ecosystem Excellence TADS Award in 2023 for Trading & Liquidity Solutions." It introduced tokenized gold (XAUm) in 2024 and tokenized silver (**XAGm**) subsequently. Its tagline on the live site is "Beyond Tokenization. The Innovative RWA Reserve Layer." (https://www.matrixdock.com/stbt). Product line as of 2026-08-05: **XAUm** (gold), **XAGm** (silver), **STBT** (T-bills), **wSTBT** (non-rebasing STBT wrapper).

##### Matrixport / BIT (the parent)

Matrixport **rebranded to BIT** ("Bridge Into Tomorrow"); `matrixport.com/en/about-us` now 301-redirects to `bit.com/en/about-us`, and Matrixdock's own docs consistently write "BIT app (Formerly Matrixport App)" and "BIT Group (Formerly Matrixport Group)". Per **https://www.bit.com/about-us** (retrieved 2026-08-05):

- **Established 2019**
- **$6 B+** Assets Under Custody & Management (self-reported, marked "indicative only")
- **$7 B+** monthly trading volume (self-reported)
- Leadership: **Jihan Wu — Co-Founder & Chairman** (this **confirms** the Bitmain-co-founder link in the brief); **John Ge — Co-Founder & CEO**; **Cynthia Wu — Founding Partner & Chief Commercial Officer**; Sheldon Liu — CTO; Christopher Liu — Chief Compliance Officer.
- Group businesses include Prime Brokerage, **Cactus Custody™** (https://www.mycactus.com/), Spot/Structured OTC, Matrixport Frontier Fund, and "Real-World Assets" which links directly to matrixdock.com.

**Regulatory footprint of the BIT group** (https://www.bit.com/security-trust, "Licensing & Oversight → Regulatory Milestones", retrieved 2026-08-05). Note these are *group* licences, **not** licences over the STBT/XAUm token products themselves:

| Date | Jurisdiction | Licence / status |
|---|---|---|
| 2019.05 | Switzerland | SRO |
| 2019.09 | Hong Kong | TCSP |
| 2022.04 | United States | MSB |
| 2022.09 | Hong Kong | ML (Money Lenders) |
| 2022.11 | United Kingdom | AR (Appointed Representative) |
| 2024.09 | Switzerland | FINMA (Asset Manager) |
| 2025.03 | Hong Kong | DPMS (Dealers in Precious Metals & Stones) |
| 2025.03 | Singapore | MPI-DPT (MAS Major Payment Institution, Digital Payment Token) |
| 2025.07 | Bhutan | FSL |
| — | British Virgin Islands | VASP & SIBA IBL |

The UK "AR" entry corresponds to **Matrixport Advisors Limited (FCA FRN 987745)**, named in the STBT Terms & Conditions as a distributor.

The Hong Kong DPMS licence is held by **MATRIX INFINITUS (HONG KONG) LIMITED**, Category A Registration No. **A-B-25-03-08852**, "Certificate of Registration for Dealers in Precious Metals and Stones," Hong Kong Customs and Excise Department (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/licenses-and-certificates).

##### STBT — one-paragraph definition

**STBT (Short-term Treasury Bill Token)** is a permissioned, whitelist-gated, **rebasing** ERC-20-compatible security token on Ethereum, pegged 1:1 to the US dollar, whose holders receive daily interest as newly-rebased STBT balance rather than as price appreciation. It is issued by **Prometheus Solutions Ltd** (BVI) and, per its own Terms & Conditions, "**constitutes an unsecured debt obligation of Prometheus to you**" — i.e. it is a *debt claim on the issuer*, expressly **not** an ownership interest in the underlying Treasuries. Subscription proceeds (USDC/USDT/DAI) are deployed by Prometheus and affiliate **Epimetheus Technologies SPC** into US Treasury bills maturing within six months, repos/reverse repos collateralized by US Treasuries, Treasury-backed instruments, and cash (cash capped at 5%). Only wallets that have passed KYC **and Accredited Investor** verification and been written to an on-chain permission map can mint, hold, transfer, or redeem it. Its non-rebasing wrapper is **wSTBT**. Source: https://matrixdock.gitbook.io/matrixdock-docs/english/treasury-bill-token-stbt/token-features and the STBT Token Terms and Conditions PDF (Last Revised **20 January 2025**), https://matrixdock.gitbook.io/matrixdock-docs/english/legal/token-terms-and-conditions/stbt-terms-and-conditions.

##### XAUm — one-paragraph definition

**XAUm (Matrixdock Gold)** is a **permissionless-to-hold**, plain ERC-20 / BEP-20 (and SPL Token-2022 / Sui Coin / Stellar asset) token where **1 XAUm = 1 fine troy ounce of 99.99%-purity LBMA-accredited gold**. Per the XAUm Token Terms and Conditions (Last Revised **October 21, 2025**), it is issued by **Matrix Mining Limited** ("Token Issuer") and "**represents legal and beneficial ownership**" of LBMA Gold maintained by **Matrix Infinitus Hong Kong Limited** and other "Matrix Entities" *on behalf of* XAUm holders; "when you acquire an XAUm Token, you become the **bearer of an electronic document of title** to a corresponding amount of the Underlying Assets. The Matrix Entities are the **bailee** of the Underlying Assets." Gold is vaulted with **Brink's** (Singapore and Hong Kong) and **Malca-Amit** (Singapore). XAUm pays no yield, is redeemable into USDC/USDT **or into physical gold bars**, and can be "packed" into an ERC-721/BEP-721 **Matrixdock Gold NFT** representing one specific serial-numbered bar. Sources: https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/what-is-xaum, XAUm T&C PDF.

> **The single most important structural contrast:** STBT is an **unsecured debt claim** on a BVI shell with **no ownership interest in the collateral**; XAUm is **legal + beneficial title to allocated bullion** with the issuer as bailee. These are opposite ends of the RWA legal spectrum inside one brand.

---

#### 2. Exact asset classes tokenized

##### STBT — underlying assets

Per the STBT T&C (§ preamble), deposited stablecoins are used by Prometheus and Epimetheus to invest in:

1. **U.S. Treasury securities maturing within six (6) months**;
2. **repurchase and reverse repurchase agreements collateralized by U.S. Treasury securities**;
3. **products, instruments, securities or offerings whose underlying assets are** U.S. Treasury securities, Treasury-collateralized repos/reverse repos, and the U.S. dollar;
4. **the U.S. dollar**, "provided that the cash portion shall compose no more than **5%** of the Underlying Assets."

The FAQ restates the maturity profile as "T-bills with a maturity period of **six months or less**, as well as **reverse repurchase agreements (reverse repo) that are fully collateralized by U.S. government-backed securities**" (https://matrixdock.gitbook.io/matrixdock-docs/english/treasury-bill-token-stbt/faq).

**Live reserve composition** published on https://www.matrixdock.com/stbt (retrieved 2026-08-05):

| Asset class | Value | % | Maturity |
|---|---|---|---|
| U.S. T-Bills | $23.26 M | **95.90%** | **< 3 months** |
| **USTB** (Superstate Short Duration U.S. Government Securities Fund) | $0.51 M (shown also as $0.56 M) | 2.09% | n/a |
| **BUIDL** (BlackRock USD Institutional Digital Liquidity Fund) | $0.49 M | 2.00% | n/a |
| USD Cash | $0.00 M (shown also as $0.11 M) | 0.00% | n/a |
| **Total Reserves NAV** | **$24,427,033.46** | 100% | — |

Two notable observations: (a) **no reverse repos are currently held at all**, despite reverse repo being half the product's stated mandate — the book is 95.9% outright T-bills under 3 months; (b) STBT has become partly a **fund-of-tokenized-funds**, holding two competitor RWA products. BUIDL was added per https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/stbt-comprehensive-upgrade-t+1-minting-t+0-redemption-and-zero-redemption-fee-or-service-fees ("adding underlying assets with BUIDL (BlackRock USD Institutional Digital Liquidity Fund), significantly enhancing liquidity"); USTB was added effective **28 Apr 2026** per https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/stbt-custodian-and-conversion-fee-reduction-and-settlement-optimization ("STBT has added **Superstate USTB** to its underlying assets").

NAV methodology: "The NAV calculation uses **Bloomberg's daily closing prices**, which can be accessed via its historical prices (HP) function with reference to the **Bloomberg Generic (BGN)** price source on the Bloomberg Terminal" (STBT FAQ).

Portfolio-transition accounting caveat, disclosed by the issuer: "When assets are in the process of reallocation, they are recorded within the category of assets held **before** the reallocation commenced" — with a worked example of a $10,239,000 position moving from a T-bill maturing September 28 into Repos, and an admission that "these reallocation processes may extend over several days, which could potentially affect STBT yields" (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/important-announcement-regarding-stbt-underlying-asset-handling).

##### XAUm — underlying assets

**1 XAUm = 1 fine troy ounce of 99.99% purity LBMA gold.** Per the XAUm T&C §2.2, each token "represents legal and beneficial ownership of a single troy ounce of an **LBMA Gold 1KG bar or an LBMA Gold Good Delivery bar**."

**Vaults and cities** (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/physical-gold-custody): "The physical gold backing XAUm tokens is securely stored in vaults located in **Singapore and Hong Kong**. These vaults are managed by **Brink's**." Brink's is described as "one of four security carriers officially recognized and approved by LBMA"; Matrixdock is "also in discussions with **Malca Amit** as a backup provider." The July 2026 Bureau Veritas audit confirms live use of **three** vault sites: "**Malca-Amit Singapore, Brink's Hong Kong, and Brink's Singapore**."

**Refiners:** Matrixdock names **no specific refiners** anywhere in the public documentation. It references "**LBMA refinery invoices**" and "a diverse network of **LBMA-compliant refineries and brokers**" but never lists them. Individual bar provenance is exposed only per-user through the allocation lookup tool. → **Refiner identities: UNVERIFIED / not publicly disclosed.**

**Bar count and weight**, self-published on https://www.matrixdock.com/xaum (retrieved 2026-08-05):
- Total Supply: **16,331.179 XAUm**
- Total Bullion Weight: **16,331.184 Troy Oz.**
- **No. of Gold Bars: 508**
- Implied average bar size ≈ 32.1 troy oz ≈ 1 kg, consistent with a 1 kg-bar-dominated inventory.

> **Material caveat buried in the legal terms:** XAUm T&C §2.2 permits the gold to be held **"or on an *unallocated* basis (not identifiable by a unique serial number) with a reputable financial institution."** The marketing surface consistently implies fully allocated, serial-numbered bars at Brink's/Malca-Amit; the contract expressly reserves the right to back tokens with **unallocated** metal at an unnamed financial institution. §4.4(c) confirms this is operational, providing for redemption "with respect to **unallocated LBMA Gold**, credit to the **Loco London** bank account as provided by you." The proportion currently held unallocated is **UNVERIFIED**.

---

#### 3. Mechanics

##### 3.1 STBT — issuance, minimum, settlement, custody, redemption, legal entity

**Legal issuer entity + jurisdiction.** **Prometheus Solutions Ltd**, originally registered in the **Republic of Seychelles**, **deregistered in Seychelles and continued into the British Virgin Islands with effect from 2 January 2025** under Sections 180–183 of the BVI Business Companies Act 2004. Registered address: *Ritter House, Wickhams Cay II, PO Box 3170, Road Town, Tortola VG1110, British Virgin Islands*. Source: https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/stbt-notice-on-the-continuation-of-prometheus-solutions-ltd.-to-bvi

Related entities named in the T&C: **Epimetheus Technologies SPC** (the "Affiliate Entity" that actually holds and trades the assets), **Flying Otter** (named in the UK prospectus-exemption clause), and **Matrixport Advisors Limited (FRN 987745)** (UK distributor).

> **Discrepancy flag:** https://app.rwa.xyz/assets/STBT (retrieved 2026-08-05) still lists STBT as "**Domiciled in Seychelles**". Matrixdock's own announcement establishes BVI domicile from **2 January 2025**. rwa.xyz's domicile field is **out of date by ~19 months**. Governing law of the STBT T&C is likewise **British Virgin Islands** (§11.1), with arbitration seated in the BVI before the **BVI International Arbitration Centre (BVI IAC)** (§11.2).

**What the token legally represents.** T&C §3.2: "the STBT Token constitutes an **unsecured debt obligation of Prometheus** to you." §8.3.1: "your ownership of STBT Tokens **does not create a direct or indirect ownership interest in any of the Underlying Assets**." The assets sit in the "STBT Token Reserves Account" in the name of the Affiliate Entity; Prometheus holds only a **security interest** in that account under an **intercompany promissory note** (Prometheus as lender, Affiliate Entity as borrower). So the investor's chain of claim is: investor → unsecured creditor of Prometheus → Prometheus's secured claim under a note → Epimetheus's segregated brokerage account. It is **not** a fund share and **not** a direct title claim.

**Custody model / named custodian.** The T&C says only that "The Underlying Assets are held within one or more **brokerage or cash accounts maintained by broker-dealers and/or banks** in the name of each Affiliate Entity" (§8.2), and that these accounts are "segregated, and maintained separate and apart, from the Affiliate Entity's operating and reserve accounts." **Matrixdock never names the bank or broker-dealer in its own documentation.** The only named custodian for STBT comes from a third party: https://app.rwa.xyz/assets/STBT lists the custodian as **The Bank of New York Mellon Corporation (SEC CIK 0000813905)**. Matrixdock's docs refer generically to a "third-party custodian fee." → **Custodian = BNY Mellon per rwa.xyz; not corroborated by any Matrixdock source.**

**Rehypothecation risk, explicit.** T&C §8.1: "Each Affiliate Entity will have **sole and absolute discretion** in managing the Underlying Assets, including with respect to all trading and hedging activities, which **may include borrowing against or lending the Underlying Assets**." Lending/rehypothecation of the collateral is contractually permitted.

**MINIMUM INVESTMENT — verified on-chain, 2026-08-05.** This is the famous number. Read directly from the live Minter contract `0xca241823d4Bfe8b29610709Db617407FbC9AE02b` on Ethereum mainnet via `depositConfigMap(address)` / `redeemConfigMap(address)`:

| Stablecoin | **Minimum mint** | Minimum redeem | On-chain redeem fee rate |
|---|---|---|---|
| USDC (`0xA0b8…eB48`) | **100,000.00 USDC** | 5,000.00 STBT | 0.0000% |
| USDT (`0xdAC1…1ec7`) | **100,000.00 USDT** | 100,000.00 STBT | 0.0000% |
| DAI (`0x6B17…1d0F`) | **100,000.00 DAI** | 100,000.00 STBT | 0.1000% |

So the minimum subscription is **USD 100,000** across all three accepted stablecoins, enforced at the contract level (`require(depositAmount >= config.minimumDepositAmount, "MINTER: DEPOSIT_AMOUNT_TOO_SMALL")` — https://github.com/Matrixdock-STBT/STBT-contracts/blob/main/contracts/Minter.sol). Separately, for UK distribution the T&C §1.2.4 imposes a prospectus-exemption floor of "**a minimum total consideration of EUR 100,000**" per acquisition.

Note the asymmetry: the **minimum redemption in USDC is only 5,000 STBT** while USDT/DAI redemptions require 100,000 STBT — USDC is the privileged rail.

**Accepted mint assets:** USDC, USDT, DAI ("At a highly competitive rate, clients can now mint STBT with USDC, USDT, DAI" — STBT FAQ).

**Cutoff / settlement times — three conflicting published values, all flagged:**

| Source | Mint | Redeem | Date of source |
|---|---|---|---|
| STBT T&C §4.4 / §5.2 | "**T+3 settlement cycle**" | "in a timely manner" | Last revised 2025-01-20 |
| Docs "Minting & Redeeming" | "settlement time will be **within T+2 days** (T+0 for limited quota)" | same | current |
| Docs FAQ | "may take up to **T+2 New York Banking Days**"; daily quota for **T+1 quick mint** and **T+0 quick redemption** | same | current |
| Announcement 2026-04-28 | **T+0** | **T+0 (≤ USD 1M), T+2 (> USD 1M)** | effective 2026-04-28 (UTC+8) |
| Live site matrixdock.com/stbt | "STBT mints are processed in **T+0 days**" | "redemptions are processed in **T+2 days** (T+0 available for daily global limit of **$1M**)" | retrieved 2026-08-05 |

The **current authoritative position (2026-08-05)** is **mint T+0, redeem T+2 with a $1M/day T+0 quota**. The GitBook FAQ and the T&C PDF are both **stale** relative to the live site and the April 2026 announcement — an internal documentation inconsistency worth noting.

Settlement is measured in **New York Banking Days**. The on-chain `depositPeriod` and `redeemPeriod` parameters on the Minter read **4 seconds** and **5 seconds** respectively — these are timelock/queue parameters, not the business settlement cycle.

**Redemption mechanics + a severe contractual floor.** T&C §5.2: redemption credits "U.S. dollar-pegged Digital Assets equivalent in value … (at a rate equivalent to one U.S. dollar per STBT Token), **less any applicable Fees, trading losses** reflecting the value (at the time of redemption) of a pro rata amount of the Underlying Assets and/or **transactional costs** incurred in connection with sales of Underlying Assets." Because redemption may force an early T-bill sale, the FAQ gives a worked example where the execution price is `T-bill settlement price / prior-day market price` — e.g. `0.9965 / 0.9970 = $0.9994985`, so 102,500 STBT returns **$102,448.60**.

> **T&C §5.3 — the redemption floor:** the amount credited "shall at all times, and net of any applicable Fees, trading losses or transactional costs, have a value in U.S. dollars of **at least one tenth of the value** in U.S. dollars of U.S. dollar-pegged Digital Assets initially contributed." The contractual guarantee is **10 cents on the dollar**, not par. This is a striking disclosure for a product marketed as a 1:1 USD-pegged Treasury instrument.

Also: mint and redeem must be initiated from the Matrixdock **Account**, not an external wallet — "You cannot initiate a minting by using U.S. dollar-pegged Digital Assets that are maintained in an external digital wallet (e.g., Metamask)" (§4.2, §5.1). In practice Matrixdock also supports an on-chain transfer route for pre-verified users: send USDC to the dedicated mint address **`0x5a47DF2aaec5ad2F95A6a353c906559075f94186`**, or send STBT to the dedicated redemption address **`0xDEE9Ed3B19d104ADBbE255B6bEFC680b4eaAAda3`** (https://matrixdock.gitbook.io/matrixdock-docs/english/treasury-bill-token-stbt/minting-and-redeeming).

**Rebase mechanics.** Daily interest is distributed by expanding `totalSupply` while `totalShares` stays fixed (a Lido-style shares model): balances are `getAmountByShares(shares[account]) = shares * totalSupply / totalShares`. Rebase is executed by the `issuer` role calling `distributeInterests(int256, uint, uint)` — note the **signed int**, so negative rebases are technically possible, though bounded by `maxDistributeRatio` and `minDistributeInterval` guards. Per the FAQ, rebase runs Monday–Thursday with an automatic dynamic rate on Friday–Sunday (New York time) "which considers both the preceding Thursday's rebase rate and the composition ratio of Reverse Repos and T-Bills." **Negative interest is never rebased**: "Matrixdock will **not rebase negative interest** due to restrictions within DeFi protocols and associated potential risks. Instead, Matrixdock will accumulate negative interest until it becomes positive."

Live on-chain rebase index (2026-08-05): `totalSupply / totalShares = 24,255,305.60 / 20,925,451.90 = **1.15912936**` — i.e. **+15.913% cumulative** since inception.

**Bankruptcy remoteness.** "The STBT project offers 100% bankruptcy remoteness … achieved by establishing a **purpose trust** that legally owns the STBT issuer … exclusively dedicated to holding the STBT issuer shares … effectively mitigates counterparty risk related to the BIT Group (Formerly Matrixport Group)." (STBT Token Features). For XAUm the same structure is used with named providers: **Appleby Global Services (trustee)** and **Hamilton Services (enforcer)**.

##### 3.2 XAUm — issuance, minimum, settlement, custody, redemption, legal entity

**Legal issuer entity + jurisdiction.** **Matrix Mining Limited** ("Token Issuer"), with **Matrix Infinitus Hong Kong Limited** ("Matrix HK") as the Matrix Entity maintaining the gold. Domicile per https://app.rwa.xyz/assets/XAUM: **British Virgin Islands**, legal status "**Non-Regulated**", structure "Bankruptcy Remote". Governing law of the XAUm T&C §16.9: **British Virgin Islands**; disputes go to binding arbitration in **Road Town, Tortola, BVI** before a single arbitrator at the **BVI IAC** (§14.1–14.5), including a **class-action and jury-trial waiver**.

**What the token legally represents.** "**Legal and beneficial ownership**" of a troy ounce of LBMA gold; holder is "the **bearer of an electronic document of title**"; the Matrix Entities are the "**bailee**." This is title to (allocated, or possibly unallocated) bullion — categorically stronger than STBT's unsecured note.

**Minting flow** (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/minting-and-redeeming):
1. Log in to Matrixdock, **complete KYC**, bind a Web3 wallet.
2. At https://app.matrixdock.com/xaum/mint select chain, stablecoin type/amount, and **maximum acceptable price slippage**.
3. Approve and send stablecoins to the Matrixdock address — **the transfer must complete within 60 seconds** to initiate the order.
4. **Trading hours: 6:00 PM – 5:00 PM+1 New York Time on working days** (a 23-hour window). Inside slippage → immediate execution; outside slippage → order cancelled, Matrixdock re-quotes or refunds.
5. **XAUm delivered within T+3.**

There is a live promotion overriding this: **T+0 Quick Settlement** subject to a **shared USD 5M daily quota**, first-come-first-served, running from **13 May 2026, 16:00 SGT** "until further notice" (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/matrixdock-xaum-minting-campaign-0-usdc-currency-fee-and-t+0-quick-settlement).

Alternative mint route: **tokenizing existing LBMA gold** — "As an existing asset owner possessing an account with our partner vaults, a transfer of certified LBMA gold from your account to Matrixdock can be executed for tokenization. This may be subject to quality and due diligence checks." (XAUm FAQ).

**Redemption into stablecoins:** mirror image of minting — same 60-second window, same trading hours, same slippage guard, **stablecoins sent within T+3**.

**PHYSICAL GOLD REDEMPTION — yes, it is genuinely available, and here are the exact terms:**
- **Minimum: 32.148 XAUm**, "equivalent to a **1kg gold bar**."
- Collection by **customer pickup or secured delivery**.
- Process: request via Telegram (https://t.me/MatrixdockOfficial) or support@matrixdock.com → Matrixdock confirms → customer supplies ID documents for KYC and later cross-check at collection → customer transfers XAUm to a Matrixdock address → **Matrixdock burns the XAUm during the gold release process with the custodian vault** → customer collects. "Both methods enforce customer identity verification by multiple parties (Matrixdock and custodian vault/delivery)."
- T&C §4.4(a)/§4.5 add the legal mechanics: the Matrix Entity delivers "to a **vault account in your name** at a Vault Provider a corresponding amount of LBMA Gold," and "you will also have the right to **pick up in person** the LBMA Gold … located in either **Hong Kong or Singapore**," with passport/ID verification by the Vault Provider.
- For unallocated metal, §4.4(c): credit "to the **Loco London** bank account as provided by you."
- Users redeeming an exact named bar must send **extra XAUm above the bar's fine weight to cover the 0.25% redemption fee**.

**Minimum investment (XAUm):** **$10,000**, and minimum redemption **$10,000 in stablecoins or 32.148 XAUm for physical** — per https://app.rwa.xyz/assets/XAUM (retrieved 2026-08-05). Matrixdock's own docs state the physical minimum (32.148 XAUm) but **do not publish the $10,000 stablecoin minimum**; the docs instead claim minting "supports **unlimited order size** at a confirmed price." → the $10,000 figure is **rwa.xyz-sourced only, not corroborated by Matrixdock**.

**Custody model / named vault operators:** **Brink's** (NYSE: BCO, founded 1859, LBMA full member, SBMA member, ISO 9001:2015 / 14001:2015 / 45001:2018) — Singapore and Hong Kong; **Malca-Amit** (est. 1963, LBMA full member, ISO 9001 / 27001) — Singapore, originally described as backup but confirmed live in the July 2026 audit. Press release: https://www.prnewswire.com/apac/news-releases/matrixdock-partners-with-brinks-for-global-rwa-custody-starting-with-gold-302304215.html

**Insurance:** "Brink's provides comprehensive insurance coverage for gold stored in their vaults, protecting against risks such as theft, damage, or loss. **As of Nov 29 2024, the insurance provides coverage up to US$50M.**" → At a current bullion value of **~$67.2–67.8M** (2026-08-05), the last publicly-stated insurance limit **covers only ~74% of the reserve**. Whether the limit has since been raised is **UNVERIFIED** — the docs have not been updated since 2024-11-29. Additionally, T&C §7.9 disclaims all liability for vault-provider acts/omissions and warns the gold "may become subject to **seizure or forfeiture** by formal legal directive," and §7.10 states XAUm "is **not subject to any type of deposit insurance protection**. There is therefore a **risk of a run** on the Matrix Entities."

**Audit / proof of reserves:** **Bureau Veritas** performs independent reserve audits. As of the fourth consecutive semi-annual audit (**July 2026**), Bureau Veritas "individually weighed, measured, and reconciled **all 574 gold and silver bars** held at Malca-Amit Singapore, Brink's Hong Kong, and Brink's Singapore. **No discrepancies were identified.**" Report PDF: `https://2505056629-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2FZx9GNWaNV9JB3JZlW74D%2Fuploads%2FVaFEA9CzGKo22HcojuSO%2FMatrixdock%20Gold%20Bureau%20Veritas%20Audit%20Jul%202026.pdf?alt=media&token=54e9714e-c65f-4b0c-8bcf-c7869956dd20`. Note the docs elsewhere claim "**quarterly** audits" by Bureau Veritas while the announcements describe **semi-annual** audits — minor internal inconsistency. Between audits: monthly asset statements with on-chain-published hashes (https://www.matrixdock.com/transparency/underlying-assets — e.g. `XAUm_Asset_Statement_06_02.pdf`, hash `eec0fc1ed0e6bd65da0fd85d987439efc546c4c11be70a556d4d18e8a11b7cb0`, timestamped 2026-06-03 07:03:35) plus on-chain PoR and the allocation lookup tool.

**Proof-of-Reserve / cross-chain mint budget architecture** (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/smart-contract/por-and-mint-budget): a **PoR Oracle deployed on Ethereum mainnet** references total physical fine weight under custody. `Global Mint Budget = Oracle reserve − Σ totalSupply across all chains`. Each chain gets a **Local Mint Budget**; minting on a chain cannot exceed its local budget, and budgets are shuttled between chains via cross-chain messaging. This is a genuine supply-cap enforcement mechanism, not just a dashboard.

---

#### 4. Compliance, identity, transfer restrictions, and the EXACT token standard

##### 4.1 STBT — permissioned to the bone

**KYC gate:** STBT requires **both KYC and Accredited Investor verification** (XAUm requires KYC only). Onboarding: create account at https://www.matrixdock.com/dock/sign-up → verify at https://app.matrixdock.com/verification → whitelist addresses at https://app.matrixdock.com/whitelist, "users can sign to add addresses to whitelist, or manually add them via **Satoshi test**" (a micro-transaction proof-of-control test). Source: https://matrixdock.gitbook.io/matrixdock-docs/english/get-started/onboard-with-matrixdock

**Whitelist mechanics — exactly how it works on-chain.** Verified by reading the deployed source at https://github.com/Matrixdock-STBT/STBT-contracts. The contract stores a per-address struct:

```solidity
struct Permission {
    bool sendAllowed;      // default: true
    bool receiveAllowed;
    // Address holder's KYC will be validated till this time,
    // after that the holder needs to re-KYC.
    uint64 expiryTime;     // default: 0 = validated forever
}
mapping(address => Permission) public permissions;
```

Every transfer runs `_transferWithCheck` → `_checkSendPermission(sender)` **and** `_checkReceivePermission(recipient)`:

```solidity
require(permTx.sendAllowed, 'STBT: NO_SEND_PERMISSION');
require(permTx.expiryTime == 0 || permTx.expiryTime > block.timestamp, 'STBT: SEND_PERMISSION_EXPIRED');
```

So it is a **bidirectional allowlist with a built-in KYC expiry timestamp** — an address's permission can lapse automatically and require re-KYC, which is more sophisticated than a plain boolean allowlist. Permissions are written only by the **`moderator`** role (`setPermission(address, Permission)` is `onlyModerator`). Minting also checks receive permission (`_mintSharesWithCheck`), and burning checks send permission.

**Role model:** three privileged roles — `issuer` (mint/redeem/rebase), `controller` (force transfer/redeem), `moderator` (whitelist) — plus `owner`. The docs state "all the following three roles are contracts of governance/**TimelockController**.sol", and `StbtTimelockController` enforces a **per-function-selector delay map** (`delayMap[selector]`), rejecting any scheduled call whose selector has no configured delay. Read live on 2026-08-05, `issuer`, `controller` and `owner` all resolve to **`0x22276a1bd16bc3052b362c2e0f65aace04ed6f99`**. The token is deployed behind an upgradeable proxy (`UpgradeableSTBT is Proxy`) with `resetImplementation(address)` callable by `owner` — **STBT is an upgradeable contract**.

**Forced transfer / seizure capability is real and has been used.** `controllerTransfer` and `controllerRedeem` (`onlyController`) allow the issuer to move or burn any holder's tokens. This was exercised: on **3 July 2025**, **2,819,088.62 wSTBT** were transferred from `0x800BaE296599D2cAB2202CF7D21De96504B5ACa8` to `0x1772b87737A0C7FB7fd3E13400022F0F30c8D020` "via the **STBT contract admin** using the `controllerTransfer` function," at Zoth's formal request following Zoth's 21 March 2025 incident. Tx: https://etherscan.io/tx/0x9ec983260298bf6d35ac6b916c4c00b73311bc1715c7b472c794ccd150f6518d — source: https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/notice-wstbt-transfer-on-request-from-zoth

**EXACT TOKEN STANDARD — this corrects the research brief's hypothesis.** The brief expected "plain ERC-20 + allowlist, NOT ERC-3643." For **STBT that is wrong**. Two independent confirmations:

1. **The issuer's own contract:** `interface ISTBT is IERC20, IERC20Metadata, IERC1594, IERC1643, IERC1644` (https://github.com/Matrixdock-STBT/STBT-contracts/blob/main/contracts/interfaces/ISTBT.sol). Those are three of the four sub-standards that compose **ERC-1400**:
   - **ERC-1594** — `issue`, `redeem`, `redeemFrom`, `transferWithData`, `transferFromWithData`, `canTransfer`, `canTransferFrom`, `isIssuable`
   - **ERC-1643** — document management: `setDocument`, `removeDocument`, `getDocument`, `getAllDocuments`
   - **ERC-1644** — controller operations: `isControllable`, `controllerTransfer`, `controllerRedeem`
   - **ERC-1410** (partially-fungible tokens / partitions) is **NOT** implemented — there are no partitions.
   It also returns **EIP-1066 status codes** (`0x01` Success, `0x06` UpperLimit, `0x13` PermissionRequested, `0x16` RevokedOrBanned) from `canTransfer`.
2. **The legal terms:** STBT T&C §3.1 states verbatim — "The STBT Token is an **ERC-1400** cryptographic token that operates on the Ethereum blockchain."

**Verdict: STBT is an ERC-20-compatible, partial-ERC-1400 security token (ERC-1594 + ERC-1643 + ERC-1644, no ERC-1410 partitions), with a custom `Permission{sendAllowed, receiveAllowed, expiryTime}` allowlist and Lido-style rebasing shares. It is not ERC-3643 and not "plain ERC-20 + allowlist."** The brief's thesis holds for **XAUm**, not for STBT.

**Transfer restrictions:** the whole surface is closed. "Only whitelisted individuals and entities that have passed KYC and Accredited Investor checks can **mint/hold/transfer/redeem** STBT." Even secondary trading is gated: "Secondary swaps of STBT is enabled through the STBT pool on Curve, **only whitelisted wallets are able to execute swaps**." The T&C adds a hard warning: sending STBT to a non-approved wallet or contract is a "**Prohibited Transfer**" which "may result in the STBT Tokens subject to such Prohibited Transfer becoming **irretrievably lost or destroyed**."

**Jurisdiction handling:**
- **United States — Reg S, no U.S. Persons.** T&C §1.1.1: "You represent and warrant that you are **not a 'U.S. Person' as defined in Rule 902(k) of Regulation S** under the Securities Act of 1933," and §1.1.2–1.1.3 forbid onward sale to U.S. Persons absent registration or exemption.
  > **Discrepancy flag:** https://app.rwa.xyz/assets/STBT states STBT "requires **U.S. Accredited Investor** status." The T&C says the opposite — U.S. Persons are excluded under Reg S, and the accreditation test that actually applies is **Singapore's**. Treat the rwa.xyz field as wrong.
- **Singapore — SFA Section 275 exemption.** "This document has not been registered as a prospectus with the **Monetary Authority of Singapore (the 'MAS')** and this offering is **not regulated by any financial supervisory authority** pursuant to any legislation in Singapore. The STBT Token Product is **not authorised or recognised by the MAS** and Tokens are **not allowed to be offered to the retail public**." Distribution is limited to institutional investors under SFA s.4A, relevant persons under **s.275(2)/275(1)**, or s.275(1A). The **accredited investor** test cited is the Singapore one: an individual with **net personal assets exceeding S$2 million**. rwa.xyz corroborates the label: "**Singapore Securities and Futures Act Section 275 Exemption**."
- **United Kingdom — FPO exemptions.** Directed only at "certified high net worth individual" (Art. 48), high-net-worth company (Art. 49), "certified sophisticated investor" (Art. 50), "self-certified sophisticated investor" (Art. 50A), or "investment professional" (Art. 19) of FSMA 2000 (Financial Promotions) Order 2005/1529. Prospectus exemption relies on a **EUR 100,000 minimum per acquisition**. Where distributed by **Matrixport Advisors Limited (FRN 987745)**, it is **not to be made available to any UK retail client**.
- **Hong Kong** — professional-investor categories are enumerated (including central banks and multilateral agencies).
- **MiCA — avoided entirely, not complied with.** https://matrixdock.gitbook.io/matrixdock-docs/english/legal/prohibited-countries-regions lists prohibited jurisdictions as: **DPRK, Iran, Syria, Myanmar** (Asia); **Cuba** (Americas); **Crimea, Sevastopol, Russia, and — critically — "EU member states"** (Europe). Matrixdock **does not serve the EU at all**, which sidesteps MiCA rather than satisfying it. There is also a **Non-Solicitation Declaration** users must affirm (https://matrixdock.gitbook.io/matrixdock-docs/english/legal/non-solicitation-declaration) and a Terms of Use disclaiming that anything on the site is an offer or inducement.
- **No deposit insurance:** T&C §9.15 "the funds, Digital Assets and STBT Tokens held in your Account are **not subject to deposit insurance protection**."

##### 4.2 XAUm — materially more permissionless (confirmed)

The brief's expectation that XAUm is more open than STBT is **confirmed, and the docs state it explicitly**:

> "**Holding/transfer/secondary swaps of XAUm is permissionless.** Packing/unpacking XAUm tokens into/from NFT is **permissionless**. Primary minting and redeeming of XAUm directly with Matrixdock into USDC or USD fiat **requires KYC**." — https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/what-is-xaum

So the gate sits **only at the primary issuance/redemption boundary**. Once minted, XAUm is a free-floating bearer token: no allowlist, no transfer hook, no accreditation test, tradeable by anyone on Uniswap/PancakeSwap/Raydium/Bluefin/Aquarius. That is why XAUm has **52,789 holders** vs STBT's **44 addresses** (both https://app.rwa.xyz, 2026-08-05) — a **1,200×** difference driven purely by the permissioning design.

**EXACT TOKEN STANDARDS for XAUm, per chain — here the brief's thesis is correct:**

| Chain | Standard | Evidence |
|---|---|---|
| Ethereum | **Plain ERC-20** (upgradeable, timelocked) + **ERC-721** for Bullion NFTs | T&C: "an **ERC-20 and BEP-20** cryptographic token"; contract description page |
| BNB Chain | **Plain BEP-20** + BEP-721 NFT | same |
| **Solana** | **SPL Token-2022** — verified on-chain 2026-08-05: mint `5aLhp9VnUEKcsdtkfsf2DUgpJfomx7GmYVny24dHUZoB` owner program = **`TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb`** (Token-2022), **not** the legacy Token program | `getAccountInfo` via Solana mainnet RPC |
| **Sui** | **Sui Coin standard** — `Coin<XAUM>`, CoinType `0x9d297676e7a4b771ab023291377b2adfaa4938fb9080b8d12430e4b108b836a9::xaum::XAUM` | docs; CoinGecko platforms |
| Stellar | Stellar asset/contract `CC2RBGYNCFBCVENIDL5BFBWPH4OUZM2UA3OD2K2N54GLMWCC4KWPVAGO` | docs |
| Polygon / Tron / Plume / HashKey | ERC-20 / TRC-20 equivalents (`MTokenSide`) | docs |

**No ERC-3643 and no ERC-1400 anywhere in XAUm.** Whether the Token-2022 deployment enables any transfer-hook / permanent-delegate extension is **UNVERIFIED** — I confirmed only the owning program, not the extension set.

**Contract architecture (XAUm):** three contract types — an upgradeable **ERC-20** main contract ("Its privileged operations are carried out in a **time-locked** way"), an upgradeable **ERC-721** contract that locks/unlocks the corresponding fungible tokens on pack/unpack and "**does not support cross-chain transfers**", and a **Messenger** adaptor that "currently … uses **Chainlink's CCIP and LayerZero**."

**Jurisdiction handling (XAUm):** the same prohibited-country list applies (EU excluded). Unlike STBT, the XAUm T&C contains **no Regulation S / U.S. Person restriction** — eligibility requires only a Matrixdock or Matrixport account in good standing, satisfying "the accreditation requirements applicable to your jurisdiction, **if any**," being 18+, and not being sanctioned (OFAC, US State Dept, Denied Persons/Entity/Unverified Lists). rwa.xyz classifies XAUm's legal status as "**Non-Regulated**."

---

#### 5. Chains deployed, per token

**STBT** — Matrixdock's own product page (https://www.matrixdock.com/stbt) links **three** explorers:

| Chain | Address |
|---|---|
| **Ethereum** (primary; STBT token) | `0x530824da86689c9c17cdc2871ff29b058345b44a` |
| **BNB Chain** | `0x88bfaaa980fab8fb57a0c9979e2abc21aa930f82` |
| **Arbitrum** | `0xcc262877981abeb6f261fcae73255ebff8ddf7a5` |

Plus **wSTBT** on Ethereum at `0x288A8005C53632d920045b7C7c2e54A3f1Bc4C83`, bridged **Ethereum ↔ Arbitrum via Chainlink CCIP lock-and-mint** (https://matrixdock.gitbook.io/matrixdock-docs/english/non-rebasing-stbt-wstbt/token-features). The repo contains `CCSTBT.sol`, `CCSTBTArb.sol`, `CCWSTBT.sol`, `WSTBTBridge.sol` confirming cross-chain deployments.

> **Coverage gap:** DefiLlama tracks STBT on **Ethereum only** (`chainTvls` keys = `['Ethereum']`), so any BSC/Arbitrum STBT/wSTBT is **excluded** from the $23.5M figure.

**XAUm** — nine chains (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/multi-chain-networks):

| Chain | Form | Address |
|---|---|---|
| **Ethereum** | Token + NFT | MTokenMain `0x2103E845C5E135493Bb6c2A4f0B8651956eA8682`; BullionNFT `0x67dcC9C33363Cc0e650738528Fe4Fef1d658C7EE`; MTokenMessengerV3 `0x0Be91692750982b4bA92dAbC3985C548098F68C5`; FallbackReserveFeed `0xB2624f7e72788F1EBf1C7877c646732957bbf72E` |
| **BNB Chain** | Token + NFT | MTokenSide `0x23AE4fd8E7844cdBc97775496eBd0E8248656028`; BullionNFT `0xe310Db5FF835127F4ACd858A4e3eF96C1770298b` |
| **Solana** | Token | `5aLhp9VnUEKcsdtkfsf2DUgpJfomx7GmYVny24dHUZoB` (Token-2022) |
| **Sui** | Token | `0x9d29…36a9::xaum::XAUM` |
| **Stellar** | Token | `CC2RBGYNCFBCVENIDL5BFBWPH4OUZM2UA3OD2K2N54GLMWCC4KWPVAGO` |
| **Plume** | Token + NFT | MTokenSide `0xA0C4F78A29ead4ABf6b7f5B3F0d05C0f3EAb8DDf` |
| **Tron** | Token | `TDfX64Ariz5usffBJjtDbiMuCXVpKiDCEb` |
| **HashKey Chain** | Token | `0x2577217c86ae2E8a5f70Abb663B9231E5d47D15a` |
| **Polygon** | Token | `0xA7E22972a19dd924aFeEDf3Db28033B146801081` |

Bridging via https://app.matrixdock.com/xaum/bridge (Chainlink CCIP + LayerZero).

**Live per-chain supply, queried directly on 2026-08-05:**

| Chain | XAUm supply (troy oz) | Method |
|---|---|---|
| BNB Chain | **5,559.1694** | `totalSupply()` via BSC RPC |
| Ethereum | **5,439.7721** | `totalSupply()` via Ethereum RPC |
| Solana | **1,575.2473** | `getTokenSupply` via Solana RPC |
| Polygon | **0.0000** | `totalSupply()` via Polygon RPC — **deployed but empty** |
| Sui / Stellar / Tron / HashKey / Plume | not directly queried — **UNVERIFIED** (rwa.xyz shows Plume at 18.69) | — |
| **Matrixdock published total** | **16,331.179** | https://www.matrixdock.com/xaum |

**XAGm (silver)** — launched on **Ethereum** only so far (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/new-launch-matrixdock-silver-xagm). Physical silver redemption minimum: **2,100 XAGm**, "final silver amount determined based on the applicable **ozPerToken** ratio at the time of redemption" — note XAGm is *not* 1 token = 1 oz; it uses a floating ozPerToken ratio, unlike XAUm.

---

#### 6. TVL / AUM — current, ATH, and the cross-source discrepancies

##### 6.1 STBT

| Metric | Value | Date | Source |
|---|---|---|---|
| **DefiLlama TVL** | **$23,541,013** (Ethereum only) | 2026-08-05 | https://api.llama.fi/protocol/matrixdock-stbt |
| **DefiLlama ATH** | **$164,907,168** | **2026-03-24** | same |
| **% from ATH (DefiLlama basis)** | **−85.72%** | 2026-08-05 | same |
| First tracked | $65.3 M | 2023-04-11 | same |
| **Matrixdock published Total Supply** | **24,255,305.60 STBT** | 2026-08-05 | https://www.matrixdock.com/stbt |
| **Matrixdock published Total Reserves NAV** | **$24,427,033.46** | 2026-08-05 | https://www.matrixdock.com/stbt |
| **On-chain `totalSupply()`** | **24,255,305.60 STBT** | 2026-08-05 | Ethereum RPC, `0x5308…b44a` |
| On-chain `totalShares()` | 20,925,451.90 | 2026-08-05 | same |
| **rwa.xyz market cap** | **$17,310,156** (+2.53% / 30d) | 2026-08-05 | https://app.rwa.xyz/assets/STBT |
| Total distributed interest since launch | **$6,945,149.23** | 2026-08-05 | https://www.matrixdock.com/stbt |
| 30-day avg APY after fees | **3.46%** | 2026-08-05 | https://www.matrixdock.com/stbt |
| Holders | **44 addresses** | 2026-08-05 | https://app.rwa.xyz/assets/STBT |
| 30-day transfer activity | 226 transfers, $464,456 total | 2026-08-05 | https://app.rwa.xyz/assets/STBT |
| Launch date | **18 January 2023** | — | https://app.rwa.xyz/assets/STBT |
| CoinGecko price | **$0.986376**, 24h volume **$284.14** | 2026-08-05 03:10 UTC | CoinGecko simple/price |

> **DISCREPANCY — STBT AUM has three materially different published values on the same day:**
> - **Matrixdock (issuer): $24,427,033.46** NAV / 24,255,305.60 tokens
> - **DefiLlama: $23,541,013** — ~$886k (3.6%) below the issuer
> - **rwa.xyz: $17,310,156** — **$7.1M (29.1%) below the issuer**
>
> The on-chain `totalSupply()` **exactly matches Matrixdock's published figure** (24,255,305.60), so the issuer's number is the correct one for circulating supply. DefiLlama's small gap is consistent with a price/valuation lag. **rwa.xyz's figure is a large outlier and should not be relied on.** Note also that NAV ($24.43M) exceeds token supply ($24.26M) by ~$172k — Matrixdock has a dedicated FAQ entry, "Why do the values of total network supply and total asset NAV differ?", covering accrued-but-not-yet-rebased interest.
>
> **A second discrepancy:** the CoinGecko quote of **$0.986376** implies a ~1.4% discount to the $1.00 peg. **Do not read this as a depeg** — 24-hour volume was **$284**, i.e. the quote is a stale, illiquid print from a near-dead venue. There is no evidence of a real STBT depeg. CoinGecko has no coin page for STBT (`/coins/short-term-t-bill-token` returns HTTP 404) and reports market cap as `-1` (unknown).

##### 6.2 XAUm

| Metric | Value | Date | Source |
|---|---|---|---|
| **DefiLlama TVL** | **$62,296,736** | 2026-08-05 | https://api.llama.fi/protocol/matrixdock-xaum |
| — by chain | Binance $22.67M · Ethereum $22.19M · Sui $10.92M · Solana $6.44M · Plume $76.2k | 2026-08-05 | same |
| **DefiLlama ATH** | **$86,898,877** | **2026-03-02** | same |
| **% from ATH (DefiLlama basis)** | **−28.31%** | 2026-08-05 | same |
| First tracked | — | 2025-06-19 | same |
| **Matrixdock published Market Cap** | **$67.77 M** | 2026-08-05 | https://www.matrixdock.com/xaum |
| **Matrixdock published Total Supply** | **16,331.179 XAUm** | 2026-08-05 | https://www.matrixdock.com/xaum |
| **Matrixdock published Bullion Weight** | **16,331.184 Troy Oz** | 2026-08-05 | https://www.matrixdock.com/xaum |
| **Matrixdock published Bar Count** | **508 bars** | 2026-08-05 | https://www.matrixdock.com/xaum |
| **CoinGecko market cap** | **$67,197,926**; price **$4,114.70**; supply **16,331.179** | 2026-08-05 03:11 UTC | CoinGecko `/coins/matrixdock-gold` |
| CoinGecko 24h volume | **$673,626** | 2026-08-05 | same |
| CoinGecko ATH price | **$5,574.96** | **2026-01-29** | same |
| CoinGecko ATL price | $2,563.55 | 2024-12-19 | same |
| **rwa.xyz total asset value** | **$52,068,471**; NAV $4,052; price $4,072; supply **12,850.07** | 2026-08-05 | https://app.rwa.xyz/assets/XAUM |
| Holders | **52,789** | 2026-08-05 | https://app.rwa.xyz/assets/XAUM |
| Launch date | **16 September 2024** | — | https://app.rwa.xyz/assets/XAUM |

> **DISCREPANCY — XAUm AUM has four different values on the same day, spanning $52M–$68M (a 30% spread):**
> - **Matrixdock (issuer): $67.77M / 16,331.179 oz** ← authoritative
> - **CoinGecko: $67.20M / 16,331.179 oz** — supply matches the issuer exactly; the $0.57M gap is purely the gold-price timestamp
> - **DefiLlama: $62.30M** — **$5.5M (8.1%) low**. Cause is identifiable: DefiLlama tracks only **5 chains** (Binance, Ethereum, Sui, Solana, Plume) and **omits Stellar, Tron, Polygon and HashKey**. $62.30M ÷ $4,114.70 ≈ 15,140 oz vs the issuer's 16,331 oz — a ~1,191 oz / $4.9M gap, consistent with the missing chains.
> - **rwa.xyz: $52.07M / 12,850.07 oz** — **$15.7M (23%) low**, and its supply figure is **3,481 oz below** both the issuer's and CoinGecko's identical numbers. rwa.xyz's own chain table lists Ethereum 5,696.96 + BNB 5,559.17 + Solana 1,575.25 + Plume 18.69 = 12,850.07, with **"Sui: listed but supply data unavailable"** and no Stellar/Tron/Polygon/HashKey. Its per-chain BNB and Solana numbers match my direct RPC reads exactly, so **rwa.xyz is accurate per-chain but materially incomplete in aggregate.**
>
> **Use the issuer's $67.77M / 16,331.179 oz / 508 bars as the headline. Every aggregator undercounts XAUm because none of them index all nine chains.**

##### 6.3 The STBT collapse — investigated and resolved

The brief flagged the fall from $164.9M (2026-03-24) to $23.5M (2026-08-05) as the headline question. **It is real, it is on-chain, and it is not an aggregator artifact.** I verified STBT `totalSupply()` at historical blocks via archive RPC:

| Date | ~Block | On-chain STBT totalSupply |
|---|---|---|
| 2026-03-06 | 24,594,198 | 10,962,787.83 |
| 2026-03-21 | 24,702,198 | **165,930,649.20** |
| 2026-03-24 | 24,723,798 | **165,979,751.32** |
| 2026-04-29 | 24,982,998 | 69,964,465.63 |
| 2026-05-28 | 25,191,798 | 70,156,218.99 |
| **2026-05-29** | 25,198,998 | **6,957,971.94** |
| 2026-06-30 | 25,429,398 | 23,746,623.59 |
| 2026-08-05 | 25,685,981 (head) | **24,255,305.60** |

**The real shape of the event is not a slow bleed from a long-standing ATH — it is a spike-and-unwind.** The DefiLlama daily series shows:

- STBT sat at **$5.9M** on 2026-02-28 after a long dormant period.
- **2026-03-06 → 2026-03-24: +$159M in 18 days.** $5.93M (Mar 5) → $10.89M (Mar 6) → $30.74M (Mar 7) → $50.60M (Mar 10) → $144.99M (Mar 20) → $164.86M (Mar 21) → **ATH $164,907,168 (Mar 24)**.
- Then a four-step unwind: −$9.9M (Mar 27), −$18.3M (Apr 3), **−$32.5M (Apr 18, −23.8%)**, **−$34.8M (Apr 29, −33.4%)**, and finally the decisive one —
- **2026-05-28 → 2026-05-29: $69,385,166 → $6,881,132. A single-day −90.1% / −$62.5M redemption.** Confirmed on-chain: 70,156,218.99 → 6,957,971.94 STBT burned in one day.
- Partial recovery to ~$23.7M by 2026-06-30, flat since.

**Interpretation:** with only **44 holder addresses** and a **$100,000 minimum**, this is a wholesale book. The March run-up and the April–May unwind are consistent with **one or two large institutional mandates subscribing ~$160M and then fully redeeming**, not with retail flow. The product's AUM is effectively a function of a handful of tickets.

**A timing correlation worth flagging (correlation, not established causation):** on **27 May 2026** Matrixdock published "Announcement Regarding Account and Address Interactions" — "In light of recent **sanctions-related developments involving HTX**, fund transfers or on-chain interactions between Matrixdock-related addresses and HTX may be subject to enhanced compliance reviews or restrictive measures. Until further notice, users are advised to refrain from conducting fund transfers or other on-chain interactions with HTX through Matrixdock-related addresses." (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/announcement-regarding-account-and-address-interactions). **The $62.5M single-day redemption landed two days later, on 29 May 2026.** Matrixdock has published no explanation linking the two. → **Causal link UNVERIFIED.**

**Earlier discontinuities in the same series:**
- **2025-06-18 → 2025-06-19: $55,543,252 → $13,206,987 (−76.2%, −$42.3M)** — a prior large redemption event.
- **2023-08-22 → 2023-08-23: $123,726,610 → $80,746,094 (−34.7%, −$43.0M)**.
- **2025-09-04 through ~2025-11-05: DefiLlama reports exactly $0.00** for roughly two months, then resumes at $8.9M on 2025-11-30. A true zero supply is implausible for a live product with continuous rebasing, so this is almost certainly a **DefiLlama adapter outage**, not a real event. I could not confirm via archive RPC (public nodes returned "historical state" errors for that range). → **UNVERIFIED, but treat the Sep–Nov 2025 zeros as bad data, and treat DefiLlama's STBT history as unreliable across that window.**

##### 6.4 The XAUm "decline" is mostly the gold price, not redemptions

This is the mirror image of STBT and deserves separating out. Combining DefiLlama TVL with CoinGecko daily XAUm price:

| Date | XAUm price | DefiLlama TVL | Implied troy oz (DL-tracked chains) |
|---|---|---|---|
| 2025-09-01 | $3,458.62 | $51,061,378 | 14,764 |
| 2025-12-01 | $4,244.15 | $65,487,665 | 15,430 |
| **2026-03-02 (TVL ATH)** | **$5,367.10** | **$86,898,877** | **16,191** |
| 2026-04-01 | $4,637.92 | $73,252,404 | 15,794 |
| 2026-06-01 | $4,533.40 | $70,808,742 | 15,619 |
| 2026-08-04 | $4,051.61 | $62,859,988 | 15,515 |

From the TVL ATH to today, **ounces fell only 16,191 → 15,515 (−4.2%)** while the **gold price fell $5,367.10 → $4,114.70 (−23.3%)**. Against the CoinGecko price ATH of **$5,574.96 (2026-01-29)**, gold is **−26.19%**. And Matrixdock's own all-chain supply today (**16,331.179 oz**) is *higher* than the 16,191 oz implied on the TVL-ATH day.

**Conclusion: XAUm's −28.31% drawdown from ATH is roughly 85% gold price and 15% (or less) net redemptions. In bullion terms XAUm has not shrunk at all — it has slightly grown.** STBT lost 85.7% of its book to actual redemptions; XAUm lost almost none.

---

#### 7. Feature list — what a user can actually do

**STBT**
- Mint STBT with **USDC / USDT / DAI** (min $100k) via the Matrixdock webapp, the **BIT app** (formerly Matrixport App), OTC, or a direct on-chain transfer to the dedicated mint address.
- Redeem to USD-pegged stablecoins (min 5,000 STBT for USDC; 100,000 for USDT/DAI).
- **Earn daily rebased interest automatically** — balance grows in-wallet, no claim step; 30d avg APY after fees **3.46%** (2026-08-05).
- **Wrap → wSTBT** (non-rebasing, for DeFi composability) and unwrap, at https://app.matrixdock.com/stbt/wrap, executed at the latest daily wSTBT/STBT rate.
- **Bridge wSTBT Ethereum ↔ Arbitrum** via Chainlink CCIP at https://app.matrixdock.com/stbt/bridge.
- **Swap on Curve** in the STBT/3CRV pool (whitelisted wallets only) and provide liquidity to earn LP rewards.
- **Borrow against STBT on BIT** — KYC L4 users can borrow USDT/USDC against STBT.
- Manage the whitelist: sign to add addresses, or add manually via the **Satoshi test**.
- Verify: on-chain mint/burn/rebase records on Etherscan, daily NAV, underlying-asset statements with published hashes, and the **Dune dashboard** https://dune.com/matrixdock/stbt-dune-dashboard.

**XAUm**
- **Mint** with USDC/USDT on any of nine chains, with a user-set **max slippage** and a 60-second transfer window; T+3 standard, T+0 under a $5M shared daily quota.
- **Tokenize existing LBMA gold** already held at a partner vault.
- **Redeem** to USDC/USDT (T+3), or **redeem physical gold** (min **32.148 XAUm** = 1 kg bar) by pickup or secured delivery in Hong Kong or Singapore.
- **Pack / unpack** XAUm ↔ **Matrixdock Gold NFT** (ERC-721/BEP-721), where 1 NFT = one specific serial-numbered bar with a fixed, exclusive allocation.
- **Allocation lookup** — inspect the exact physical bar(s) backing your tokens (serial number, physical attributes). Token allocations are *dynamic* and reallocated over time via contract-event analysis; NFT allocations are *fixed*.
- **Bridge across nine chains** via Chainlink CCIP / LayerZero at https://app.matrixdock.com/xaum/bridge.
- **Trade permissionlessly** on DEXs and CEXs (see §9).
- **Use as loan collateral** on BIT, Curve Lend, Avalon, Kinza; **supply/borrow on Morpho**; earn deposit rewards on Sui (AlphaLend, Navi, Suilend) and by simply holding on Plume.
- **Smart-Invest / DCA** and **XAUm + BTC Auto-Invest** products (https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/xaum-use-cases/matrixdock-smart-invest, `.../xaum-+-btc-auto-invest`); a **Leveraged Spot Gold Strategy** page; sub-account management with **on-site vault inspection rights** for large holders.
- Verify: monthly asset statements, on-chain PoR, semi-annual Bureau Veritas audits, Dune dashboard https://dune.com/matrixdock/matrixdock-gold-xaum-dashboard.

---

#### 8. Fee model — how Matrixdock makes money

##### STBT

**Current schedule, effective 28 Apr 2026 (UTC+8)** — https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/stbt-custodian-and-conversion-fee-reduction-and-settlement-optimization:

| Fee | Rate | Notes |
|---|---|---|
| **Custodian fee** | **0.20% p.a.** (reduced from 0.35%) | deducted automatically from the daily interest rebase |
| **Mint fee** | **USDC 0%**, **USDT 10 bps** | currency-conversion fee |
| **Redemption fee** | **0%** | on-chain `redeemFeeRateMap` reads **0.0000% for USDC and USDT**, **0.1000% for DAI** (verified 2026-08-05) |
| Operational service fee | **0.15% p.a. — waived** ("limited-time waiver") | per the earlier comprehensive-upgrade announcement |
| Performance fee | **0%** | per rwa.xyz |

> **DISCREPANCY — Matrixdock's own docs contradict each other on the headline fee:**
> - GitBook **STBT FAQ** (current, unversioned): "a third-party **custodian fee rate of 0.35% APY**, with waived service fee and redemption fee."
> - GitBook **announcement dated 2026-04-28**: "Custodian fee: **reduced from 0.35% to 0.20% p.a.**"
> - **rwa.xyz** (2026-08-05): "Management Fee: **0.30%**"
>
> Three different numbers — **0.20% / 0.30% / 0.35%**. The April 2026 announcement is the most recent primary source, so **0.20% p.a.** is most likely current, but **the FAQ was never updated** and rwa.xyz's 0.30% matches neither. Flagging rather than resolving.

**Economics:** Matrixdock/Prometheus earns the spread between the T-bill yield and the ~0.20% custodian fee plus the (currently waived) 0.15% service fee, and the 10 bps USDT conversion fee. It also captures any "trading losses" pass-through asymmetry on early redemption. The T&C generically states "You are solely responsible for all Fees and other costs and expenses incurred in connection with obtaining or using the STBT Tokens" (§6) without enumerating them — the actual schedule lives only in announcements.

##### XAUm

Per https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/faq:

| Fee | Rate |
|---|---|
| **Minting fee** | **0% — waived until TVL reaches $100 million** |
| **USDC currency fee on mints** | **0%** under the campaign from 13 May 2026 (does **not** apply to USDT mints) |
| **Redemption fee** | **0.25%** per redemption order |
| **Management fee** | **0%** — "there are no management fees for XAUm tokens. However, as there are costs associated with holding and vaulting, the management fee rate **may be subject to change** … with at least **30 days notice**." |
| **Storage / vaulting fee** | **None charged to holders today** — absorbed by Matrixdock. Explicitly flagged as changeable. |
| **Transfer fee** | **0%** (network gas only) |

At $67.77M TVL, XAUm is well short of the $100M threshold at which the minting-fee waiver expires. **Today XAUm's only recurring revenue line is the 0.25% redemption fee** — Matrixdock is paying Brink's/Malca-Amit vaulting and insurance out of pocket while buying market share. The explicit reservation of the right to introduce a management fee on 30 days' notice is the obvious future monetization lever.

The docs also emphasize a **disclaimer of yield**: "XAUm is a **non-yield-bearing token** … Matrixdock does **not** pay interest, dividends, or returns of any kind on XAUm. Access to yield opportunities is provided entirely by **third-party protocols**."

---

#### 9. Customer type and NAMED integrations

##### STBT — institutional/accredited only, and a thin integration list

Customer type: **accredited and institutional investors only**, gated by KYC + AI verification and a $100k minimum. Matrixdock's own copy: "**Exclusively Designed for Accredited Investors** … this focus allows us to provide more targeted and enhanced services." Only **44 holder addresses** exist (rwa.xyz, 2026-08-05).

**Named integrations:**

| Venue | Detail | Status |
|---|---|---|
| **Curve — STBT/3CRV pool** | Pool `0x892D701d94a43bDBCB5eA28891DaCA2Fa22A690b`, factory-v2-279. Composition STBT + USDC + USDT + DAI. **Whitelisted wallets only** can swap. https://curve.fi/#/ethereum/pools/factory-v2-279/swap | **Live but small — I read the pool's STBT balance directly on 2026-08-05: 356,553.81 STBT** (~1.5% of STBT supply) |
| **1inch** | Aggregator route listed in the docs: https://app.1inch.io/#/1/simple/swap/USDT/STBT | Listed |
| **TProtocol** | "RWA Liquidity Hub" / "decentralized RWA lending protocol." Its audit report ships inside Matrixdock's own repo (`/tmp/stbtsrc/audit/TProtocol audit report.pdf`), confirming a deep, formalized relationship | **Effectively dead — see §10** |
| **Zoth** | Ran a **wSTBT vault**; 2,819,088.62 wSTBT force-transferred at Zoth's request on 2025-07-03 | Wound down / migrated |
| **BIT (CeFi)** | "BIT KYC L4 users can borrow USDT/USDC against STBT"; mint/redeem in-app | Live |
| **Ondo** | The brief asked. **I found no evidence of any Ondo↔STBT integration** in Matrixdock's docs, repo, announcements, or DefiLlama metadata. → **UNVERIFIED / no evidence found.** |

Note the **reverse** relationship that does exist with competitors: STBT *holds* BlackRock **BUIDL** and Superstate **USTB** inside its own reserve, rather than being held by them.

##### XAUm — retail-and-DeFi, with a genuinely broad venue list

Customer type: **retail + DeFi-native + CeFi**, KYC only at the primary boundary, permissionless thereafter — **52,789 holders**.

**Secondary trading venues** (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/xaum-now-supported-on-more-secondary-markets and `/gold-token-xaum/secondary-markets`), with live 24h volume from CoinGecko (2026-08-05):

| Venue | Chain / form | 24h vol (USD) |
|---|---|---|
| **KuCoin** (XAUM/USDT spot) | CeFi, ERC-20/BEP-20 | **$430,569** |
| **Bluefin** (Sui) | XAUM/USDC, XAUM/SUI, + one more pair | **$138,903 + $4,946 + $2,175** |
| **Momentum / MMT Finance** (Sui) | XAUM/USDC | **$54,588** |
| **Aquarius** (Stellar DeFi hub) | XAUM/USDC pool `CAXYSVTPAU6JLPI7V6XJWLFWIYMFIHHFF7D7QCFH2YB2Z4BSI3BCGGH4` | **$34,485** |
| **PancakeSwap V3** (BNB Chain) | XAUm/USDT pair `0x497e224d7008fe47349035ddd98bedb773e1f4c5` | **$6,395** |
| **Raydium (CLMM)** (Solana) | XAUM/USDC | **$805** |
| **STEAMM** (Sui) | XAUM/USDC | **$404** |
| **Uniswap V3** (Ethereum) | XAUm/USDT | **$285 + $267** |
| **Rooster Protocol** (Plume) | XAUm pairs | **$63 + $9** |
| **BIT App Swap / BIT Spot** | CeFi, XAUM-USDT | not in CG sample |
| **BitKan Spot** | CeFi, XAUM/USDT | not in CG sample |
| **InvestaX** | Regulated Singapore security-token venue, https://www.investax.io/deals/matrixdock-tokenized-gold-xaum | not in CG sample |

**Total CoinGecko-visible 24h volume: $673,626** — real, but modest, and **Sui + KuCoin dominate**; Ethereum Uniswap liquidity is negligible (~$550/day) despite Ethereum holding a third of supply.

Also: **Bit Swap** supports buying XAUm from **$10** ("Bit Swap officially support XAUm swap: USD10 into gold instantly" — https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/other-announcements/bit-swap-officially-support-xaum-swap-usd10-into-gold-instantly), the retail on-ramp that the $10,000 primary minimum otherwise blocks.

---

#### 10. Known limitations, criticisms, incidents, regulatory exposure

**Regulatory posture — the honest read.** Neither token is a regulated product. STBT explicitly: "this offering is **not regulated by any financial supervisory authority** pursuant to any legislation in Singapore. The STBT Token Product is **not authorised or recognised by the MAS**." XAUm is classified "**Non-Regulated**" by rwa.xyz. Both are BVI-domiciled with BVI governing law and BVI arbitration. The group holds real licences (MAS MPI-DPT, FINMA asset manager, HK DPMS/TCSP/ML, US MSB, UK AR), but **those licences sit at the BIT-group operating level, not over Prometheus Solutions Ltd or Matrix Mining Limited**. **The EU is excluded outright**, so MiCA is dodged, not met.

**Named Matrixport regulatory issues:** I found **no** enforcement action, fine, or regulatory sanction against Matrixport/BIT/Matrixdock in any source I could reach. **UNVERIFIED** — and note this is a *negative* result constrained by tooling: WebSearch was unavailable for this session, so I could only read primary sources and named URLs. The widely-reported January 2024 episode in which a Matrixport research note on Bitcoin ETF approval preceded a sharp market move is **UNVERIFIED here** — I could not reach a citable source. Do not treat the absence of findings as evidence of a clean record.

**STBT-specific issues:**
1. **The collapse itself.** −85.72% from ATH, driven by a $160M spike-and-full-unwind between March and May 2026, including a **single-day −90.1% / −$62.5M redemption on 2026-05-29** (verified on-chain). AUM concentration in **44 addresses** with a $100k minimum means the product's size is hostage to a handful of tickets. See §6.3.
2. **HTX sanctions notice (27 May 2026)** two days before the largest redemption — timing correlation, causation **UNVERIFIED**.
3. **The 10% redemption floor.** T&C §5.3 contractually guarantees only "**at least one tenth**" of contributed value. Extraordinary for a "1:1 USD-pegged" product.
4. **No ownership of the collateral.** §8.3.1 — holders are unsecured creditors of a BVI shell, one intercompany-note hop away from the assets.
5. **Rehypothecation permitted.** §8.1 allows the Affiliate Entity to "**borrow against or lend the Underlying Assets**" at its sole discretion.
6. **Issuer force-transfer is real and exercised.** `controllerTransfer` used on 2025-07-03 to move 2,819,088.62 wSTBT. Legitimate in that instance (Zoth's own request, post-incident), but it establishes that STBT balances are **not** censorship-resistant.
7. **Upgradeable proxy + concentrated roles.** `issuer`, `controller` and `owner` all resolve to the same address (`0x2227…6f99`); `resetImplementation` is `onlyOwner`. Timelock delays are per-selector and configurable at construction.
8. **Negative-yield accounting.** Negative interest is never rebased down; it is accrued off-balance and netted against future positive rebases — so the quoted supply can overstate economic NAV during drawdowns. (Consistent with the observed NAV $24.43M vs supply $24.26M, which currently runs the other way.)
9. **Reverse repos absent** from the live book despite being half the stated mandate (95.90% outright T-bills).
10. **Documentation rot:** the FAQ's fee (0.35%) and settlement (T+2) figures are superseded by the April 2026 announcement (0.20%, T+0/T+2); the T&C still says T+3.
11. **Aggregator data is unreliable:** DefiLlama reported **$0.00 for ~2 months** (Sep–Nov 2025); rwa.xyz is 29% low on AUM, lists the domicile as Seychelles (19 months stale), and mislabels the accreditation regime as U.S.
12. **Dead secondary market:** $284 of 24h CoinGecko volume; the Curve pool holds only 356,554 STBT.

**TProtocol — the relationship and its decline (investigated).** TProtocol was the flagship DeFi venue for STBT; its audit report is bundled in Matrixdock's own contracts repo, which is about as close a relationship as exists. Both versions are now **effectively dead** (DefiLlama, 2026-08-05):

| Protocol | ATH TVL | ATH date | TVL 2026-08-05 | Drawdown |
|---|---|---|---|---|
| **TProtocol** (v1) | $6,278,918 | 2023-05-12 | **$104,357** | **−98.3%** |
| **TProtocol V2** | $4,997,329 | 2023-11-10 | **$31,609** | **−99.4%** |

**Did TProtocol's decline cause STBT's?** **No.** TProtocol peaked at ~$6.3M against an STBT book that peaked at $164.9M — under 4% at best, and it had already decayed to near-zero long before the March 2026 spike and the May 2026 unwind. The causality runs the other way if at all: TProtocol lost its reason to exist as STBT's DeFi footprint shrank. **The 2026 STBT collapse is a redemption event by a small number of large direct holders, not a DeFi contagion.**

**Depegs:** **No verified STBT or XAUm depeg.** The $0.986376 CoinGecko STBT quote is a $284-volume artifact, not a market price. XAUm tracks gold and its NAV/price gap at rwa.xyz ($4,052 NAV vs $4,072 price, 2026-08-05) is a normal ~0.5% premium.

**XAUm-specific issues:**
1. **The unallocated-gold carve-out.** T&C §2.2 permits backing by **unallocated** metal at an unnamed "reputable financial institution," which contradicts the marketing framing of serial-numbered allocated bars. Current unallocated proportion **UNVERIFIED**.
2. **Insurance shortfall.** Last published Brink's coverage is **US$50M as of 2024-11-29** against a **~$67.8M** reserve today — nominally **~74% covered**, and the figure is 20 months stale. Any update is **UNVERIFIED**.
3. **No deposit insurance and an admitted run risk.** T&C §7.10: "There is therefore a **risk of a run** on the Matrix Entities that may be exacerbated during times of stress."
4. **Vault-provider liability fully disclaimed.** §7.9: Matrixdock "disclaim[s] any and all damages, losses or liabilities you may incur as a result of a Vault Provider's actions or omissions," and warns of possible **seizure or forfeiture**.
5. **Legal recognition disclaimed.** §7.8-area language concedes "it is not possible to determine whether the XAUm Token or a transfer of the XAUm Token would be **recognized under applicable law or by any court or regulatory agency**" — i.e. the "document of title" characterization is untested.
6. **Refiners never named**, unlike competitors that publish refiner lists.
7. **Physical redemption is high-friction:** minimum 1 kg (~$132k at $4,115/oz), Telegram/email only, no self-serve flow, collection only in Hong Kong or Singapore.
8. **Audit cadence inconsistency:** docs say "quarterly" Bureau Veritas audits; announcements describe semi-annual (4 audits over 2 years).
9. **Fee model is not yet self-funding** — 0% mint, 0% management, 0% storage, only 0.25% on redemption, with an explicit reservation to introduce management fees on 30 days' notice.
10. **Liquidity is thin and concentrated:** ~$674k/day total, with Ethereum (33% of supply) trading ~$550/day.
11. **Geographic concentration:** all vaults in Singapore and Hong Kong — the docs frame "geographical diversification" as spanning two cities in the same region, both in Asia.

**Positive counterweights (for balance):** four consecutive semi-annual **Bureau Veritas** audits with **all 574 bars individually weighed and reconciled, no discrepancies** (July 2026); genuine on-chain **PoR with a hard mint-budget cap** across nine chains; **Chainlink XAUm Reference Rate** feed on BSC (`0xfa54C1c5F62ea3a5653a0b1b7148E26008eA1501`, https://data.chain.link/feeds/bsc/mainnet/xaum-reference-rate) plus a **Pyth** XAUM/USD feed (`0xd7db067954e28f51a96fd50c6d51775094025ced2d60af61ec9803e553471c88`); a real bankruptcy-remote purpose trust with **named** independent providers (**Appleby Global Services** trustee, **Hamilton Services** enforcer); multiple named smart-contract audits (**Zellic** for STBT, Minter and WSTBT; **BlockSec** v1.0/v1.1) published at https://github.com/Matrixdock-STBT/STBT-contracts/tree/main/audit; and working physical redemption with in-person pickup rights.

---

#### 11. Composability — what actually accepts these tokens today

##### STBT / wSTBT

| Protocol | Market | Status (2026-08-05) |
|---|---|---|
| **Curve** | **STBT/3CRV** stableswap, pool `0x892D701d94a43bDBCB5eA28891DaCA2Fa22A690b` (factory-v2-279) — STBT/USDC/USDT/DAI, **whitelist-gated swaps** | **Live**, holds **356,553.81 STBT** (direct on-chain read) |
| **1inch** | Aggregation route USDT↔STBT | Listed in docs |
| **TProtocol / TProtocol V2** | RWA lending against STBT/wSTBT | **Moribund** — $104,357 and $31,609 TVL respectively |
| **Zoth** | wSTBT vault | Wound down; balance force-transferred 2025-07-03 |
| **BIT (CeFi)** | Borrow USDT/USDC against STBT, KYC L4 | Live |
| Aave / Morpho / Pendle / Euler | — | **No STBT market found. UNVERIFIED / no evidence.** |

**STBT's DeFi composability is essentially one Curve pool plus a CeFi lending desk.** The permissioned transfer hook is the binding constraint: any pool, vault or market that touches STBT must itself be whitelisted, which structurally excludes permissionless money markets.

##### XAUm — genuinely composable

**Lending / collateral** (https://matrixdock.gitbook.io/matrixdock-docs/english/announcements/xaum-as-loan-collateral-on-cefi-and-defi-lending-platforms):

| Protocol | Chain | Role | Max LTV | Borrowable | Oracle |
|---|---|---|---|---|---|
| **Curve Lend** | Ethereum | XAUm ERC-20 collateral, one-way-market-27 | **93%** | crvUSD | Chainlink XAU/USD |
| **Morpho** — Relend XAUm Vault `0x45c1875F1C48622b3D9740Af2D7dc62Bc9a72422` | Ethereum | XAUm as **both supply and borrow** asset; supply earns lending APY + **MORPHO incentives 4–6%** + RELEND units; borrow XAUm at ~2% against crvUSD | **77%** | crvUSD collateral | — |
| **Avalon Finance** | BNB Chain | XAUm BEP-20 collateral | **70%** | USDC, USDT | Chainlink XAU/USD |
| **Kinza Finance** | BNB Chain | XAUm BEP-20 collateral | **70%** | USDC, USDT | Chainlink XAU/USD |
| **BIT App** (CeFi) | — | XAUm collateral, auto-top-up, rollover | **80%** default | USDT, USDC | — |

Docs state the overall LTV range is **70–93%**, "in line if not higher than the most liquid crypto assets and stablecoins ie ETH, (W)BTC, USDT and USDC."

**Deposit-reward venues** (as of 30 Oct 2025, https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/xaum-use-cases/yield-opportunities):
- **Sui: AlphaLend (alphalend.xyz), Navi (app.naviprotocol.io), Suilend (suilend.fi)** — depositing XAUm earns rewards.
- **Plume:** simply **holding XAUm in wallet** earns rewards, no deposit needed.

**DEX liquidity:** Uniswap V3 (Ethereum), PancakeSwap V2/V3 (BNB), Raydium CLMM (Solana), Bluefin + Momentum/MMT + STEAMM (Sui), Aquarius (Stellar), Rooster Protocol V1/V2 (Plume). See §9 for per-venue volumes.

**Brief's hypotheses checked:** **Navi on Sui — confirmed** (plus AlphaLend and Suilend). **Morpho — confirmed** (Relend XAUm Vault, supply *and* borrow). **Curve — confirmed** for both tokens (STBT/3CRV swap pool; Curve Lend market for XAUm). **Cetus (Sui) — no evidence found; UNVERIFIED** (Sui liquidity is on Bluefin, Momentum and STEAMM instead). **Kamino (Solana) — no evidence found; UNVERIFIED** (Solana presence is Raydium CLMM only). **Aave, Pendle, Euler — no evidence found for either token; UNVERIFIED.**

---

#### Appendix — key contract addresses and primary sources

**STBT (Ethereum)**
- Token: `0x530824da86689c9c17cdc2871ff29b058345b44a`
- Minter: `0xca241823d4Bfe8b29610709Db617407FbC9AE02b`
- issuer = controller = owner: `0x22276a1bd16bc3052b362c2e0f65aace04ed6f99`
- Dedicated mint address: `0x5a47DF2aaec5ad2F95A6a353c906559075f94186`
- Dedicated redemption address: `0xDEE9Ed3B19d104ADBbE255B6bEFC680b4eaAAda3`
- wSTBT: `0x288A8005C53632d920045b7C7c2e54A3f1Bc4C83`
- STBT on BNB Chain: `0x88bfaaa980fab8fb57a0c9979e2abc21aa930f82` · on Arbitrum: `0xcc262877981abeb6f261fcae73255ebff8ddf7a5`
- Curve STBT/3CRV pool: `0x892D701d94a43bDBCB5eA28891DaCA2Fa22A690b`
- Source + audits: https://github.com/Matrixdock-STBT/STBT-contracts (audits by Zellic ×3, BlockSec ×3, plus the TProtocol audit report; `whitepaper/STBT White Paper.pdf`)

**XAUm** — see the nine-chain table in §5. Ethereum main `0x2103E845C5E135493Bb6c2A4f0B8651956eA8682`.

**Primary sources used**
- Docs root: https://matrixdock.gitbook.io/matrixdock-docs/v/english/ · index https://matrixdock.gitbook.io/matrixdock-docs/llms.txt · full dump https://matrixdock.gitbook.io/matrixdock-docs/llms-full.txt · English sitemap https://matrixdock.gitbook.io/matrixdock-docs/english/sitemap-pages.xml (87 pages, all retrieved as Markdown)
- STBT T&C PDF (rev. 2025-01-20) and XAUm T&C PDF (rev. 2025-10-21): https://matrixdock.gitbook.io/matrixdock-docs/english/legal/token-terms-and-conditions
- XAUm Whitepaper PDF: https://matrixdock.gitbook.io/matrixdock-docs/english/gold-token-xaum/whitepaper
- Live product pages: https://www.matrixdock.com/stbt · https://www.matrixdock.com/xaum · https://www.matrixdock.com/transparency/underlying-assets
- Company: https://www.bit.com/about-us · https://www.bit.com/security-trust
- Aggregators: https://api.llama.fi/protocol/matrixdock-stbt · https://api.llama.fi/protocol/matrixdock-xaum · https://api.llama.fi/protocol/tprotocol · https://api.llama.fi/protocol/tprotocol-v2 · https://app.rwa.xyz/assets/STBT · https://app.rwa.xyz/assets/XAUM · CoinGecko `matrixdock-gold`
- Dune: https://dune.com/matrixdock/stbt-dune-dashboard · https://dune.com/matrixdock/matrixdock-gold-xaum-dashboard
- Direct on-chain reads (2026-08-05) via `ethereum-rpc.publicnode.com`, `bsc-rpc.publicnode.com`, `polygon-bor-rpc.publicnode.com`, `api.mainnet-beta.solana.com`, incl. archive `eth_call` at historical blocks for the STBT supply history.


---

### Addendum E — Secondary-market pricing, peg behaviour, and a third set of AUM figures

*Appended 2026-08-05. The body and Addendum A both flagged secondary-market pricing as **UNVERIFIED** because the CoinGecko public API returned HTTP 429 on every earlier attempt. It responded successfully later in the session; this section records those reads. **This closes the "no depeg analysis was performed" gap in Addendum A's UNVERIFIED register**, and it surfaces a third, materially different set of AUM figures for the Backed bTokens.*

### E1. Spot prices and market caps — CoinGecko, 2026-08-05

Source: `https://api.coingecko.com/api/v3/simple/price?ids=…&vs_currencies=usd&include_market_cap=true&include_24hr_change=true`, single call, 2026-08-05.

| Token | CoinGecko id | Price (USD) | Market cap (USD) | 24h change | Expected behaviour | Read |
|---|---|---|---|---|---|---|
| **OpenEden USDO** | `openeden-open-dollar` | **$0.995924** | $26,838,068 | null | Fixed at $1.00 (rebasing) | **~0.41% below par** |
| **OpenEden cUSDO** | `compounding-open-dollar` | **$1.054** | $15,768,631 | +0.074% | Accrual — rises over time | Consistent |
| **OpenEden EDEN** | `openeden` | **$0.03820426** | **$38,256,746** | −1.06% | Governance/utility token, floating | — |
| **Matrixdock STBT** | `short-term-t-bill-token` | **$0.984176** | not reported (`-1`) | −0.235% | **Pegged 1:1 to USD, interest rebased daily** | **~1.58% below par — the largest peg deviation found in this batch** |
| **Matrixdock XAUm** | `matrixdock-gold` | **$4,121.77** | **$67,313,385** | +1.57% | 1 token = 1 troy oz LBMA gold | — |
| **Midas mTBILL** | `midas-mtbill` | **$1.068** | **$55,486,053** | +0.010% | Accrual — rises over time | Consistent |
| **Backed bIB01** | `backed-ib01-treasury-bond-0-1yr` | **$121.34** | **$18,888,491** | 0.00% | Tracks iShares $ Treasury Bond 0–1yr UCITS ETF | — |
| **Backed bCSPX** | `backed-cspx-core-s-p-500` | **$819.41** | **$30,210,674** | +1.05% | Tracks iShares Core S&P 500 UCITS ETF | — |

`midas-mbasis` returned no data on this call — the id is either wrong or the listing is inactive. **UNVERIFIED.**

### E2. USDO trades persistently below its $1.00 peg — verified over 90 days

Source: `https://api.coingecko.com/api/v3/coins/openeden-open-dollar/market_chart?vs_currency=usd&days=90&interval=daily` (88 daily points, 2026-08-05).

| Metric | Value |
|---|---|
| **Minimum** | **$0.9938** on **2026-05-12** |
| **Maximum** | **$0.9985** on **2026-06-06** |
| Days closing below $0.99 | **0 of 88** |
| Days closing at or above $1.00 | **0 of 88** |
| Most recent 8 closes | 0.9971, 0.9970, 0.9970, 0.9961, 0.9976, 0.9975, 0.9973, 0.9960 (2026-07-29 → 2026-08-05) |

**Finding: USDO has not traded at or above par once in the last 90 days.** It has held a **persistent 0.15%–0.62% discount** to its stated $1.00 peg, currently ~0.40%.

**This is a soft discount, not a depeg** — it never approached $0.99, let alone broke. But it is a structurally meaningful observation, and it is consistent with the design rather than accidental:

1. **Primary redemption is gated.** Only KYC'd, onboarded, non-US holders with a ≥$100k relationship can redeem USDO for USDC at par. Everyone else must sell on secondary markets. With no permissionless arbitrage path back to par, a small persistent discount is the expected equilibrium — the discount is the price of the KYC gate.
2. **Manual redemption takes T+1 to T+2** and the instant path depends on external BUIDL/Circle liquidity, so even the gated arbitrage carries carry-and-execution risk.
3. **OpenEden explicitly warns about this**: "there is no guarantee that USDO can be obtained on a secondary basis at a rate of 1 USDO : 1 USDC due to market forces of demand and supply" (`https://docs.openeden.com/usdo/faq.md`).

The corollary is worth stating plainly: **a non-onboarded holder who bought USDO at $1.00 cannot get $1.00 back.** The rebase yield accrues, but the exit is at a discount unless they qualify for the primary market.

### E3. Matrixdock STBT is ~1.58% below par — the largest peg deviation found

STBT is documented as *"Pegged 1:1 to USD, interest is rebased to holders' STBT balances daily"* (DefiLlama protocol description, `https://api.llama.fi/protocols`, 2026-08-05). CoinGecko reports it at **$0.984176** on 2026-08-05, i.e. **1.58% below par**, with a −0.235% 24h move.

**Caveats, stated explicitly:**
- **The historical series could not be retrieved.** `https://api.coingecko.com/api/v3/coins/short-term-t-bill-token/market_chart?...` returns `{"error":"coin not found"}` even though the `simple/price` endpoint serves a price for the same id, and a CoinGecko search for "stbt" returns only unrelated Bitcoin-staking tokens. The listing appears to be inactive or delisted from search while retaining a price record. **Whether this 1.58% discount is persistent, transient, or a stale quote on a thin/dead market is UNVERIFIED.**
- CoinGecko reports STBT's market cap as `-1` (i.e. unavailable), which is itself a signal of an incomplete listing.
- STBT is **allowlist-gated with expiring per-address send/receive permissions** (verified from `STBTv2` source in Addendum A5). A token that cannot legally be held by an unapproved wallet has, by construction, an extremely thin secondary market. **A quoted price on such a market should not be treated as a reliable mark**, and this reading should not on its own be reported as "STBT depegged."

**What can be said with confidence:** the only quoted secondary price available for STBT sits meaningfully below its stated 1:1 peg, and no functioning secondary market exists to arbitrage it back. That is a direct, mechanical consequence of the allowlist design.

**And there is a credit reason a discount would be rational, not just a liquidity one.** Addendum D establishes from Matrixdock's own terms that **STBT is an unsecured debt obligation of Prometheus Solutions Ltd — holders have no ownership of the underlying collateral, rehypothecation is permitted, and §5.3 of the terms guarantees only one tenth of contributed value.** A token that is (a) a subordinated unsecured claim, (b) rehypothecable, and (c) contractually guaranteed at 10% of principal is not economically equivalent to a dollar, whatever the "pegged 1:1 to USD" description says. A persistent discount is the correct market response to that structure, not an anomaly. **This materially changes how the 1.58% figure should be read: it is arguably too small, not too large.**

### E4. A third set of AUM figures for the Backed bTokens — the discrepancy is worse than the body records

The body's discrepancy register (row 4) contrasts DefiLlama's whole-protocol `backedfi` figure ($4.05M) against rwa.xyz per-asset pages summing to $16.77M, and concludes "use rwa.xyz." **CoinGecko provides a third set, and it does not agree with either.**

| Token | DefiLlama (2026-08-05) | rwa.xyz (2026-08-05) | **CoinGecko mcap (2026-08-05)** | Spread |
|---|---|---|---|---|
| **bIB01** | — | **$1,694,491** | **$18,888,491** | **11.1x** |
| **bCSPX** | — | **$5,102,127** | **$30,210,674** | **5.9x** |
| **bC3M** | — | $9,968,704 | not queried | — |
| **BackedFi protocol total** | **$4,050,011** | ≥$16,765,322 (3 assets) | **≥$49,099,165** (bIB01 + bCSPX alone) | **≥12.1x vs DefiLlama** |

**bIB01 and bCSPX alone, per CoinGecko, are worth $49.1M — more than 12x DefiLlama's figure for the entire BackedFi protocol, and roughly 3x rwa.xyz's three-asset sum.**

**Assessment:** three independent trackers disagree by an order of magnitude on the same two tokens on the same day. At least two of them are wrong.
- DefiLlama's `backedfi` adapter is near-certainly under-counting — bC3M alone on rwa.xyz ($9.97M) exceeds DefiLlama's whole-protocol total.
- CoinGecko market cap = price × circulating supply, and its circulating-supply figure for a multi-chain bToken may be summing chains that rwa.xyz omits, or may be using total rather than circulating supply.
- rwa.xyz may be tracking only a subset of chains (it lists bIB01 across Arbitrum, Ethereum, Avalanche, Base, Polygon and Gnosis).

**Practical guidance: do not state a bToken AUM figure without naming the source and the date.** The honest range for the bToken book on 2026-08-05 is **$4M to $49M**, and that range is the finding. The one thing all three sources agree on is direction: the bToken line is small, and it is a rounding error next to xStocks (~$369M) regardless of which figure is used.

**This also sharpens the ATH reading in A1.** BackedFi's DefiLlama ATH of $48,333,524 (2023-12-01) and the −91.62% drawdown are computed from the same adapter that is currently under-counting. If the adapter is missing chains today but was not in 2023, the drawdown is overstated; if it has always under-counted equally, the percentage holds. **Which of those is true is UNVERIFIED** — treat the bToken −91.62% figure as directionally right but numerically unreliable, exactly as Addendum A8 ranks it (confidence: Low).

### E5. OpenEden has a listed token — EDEN — not covered in the body

**EDEN, `openeden`, $0.03820426, market cap $38,256,746, −1.06% on the day (CoinGecko, 2026-08-05); CoinGecko market-cap rank 524.**

The body does not mention that OpenEden has a live, liquid governance/utility token. It is issued via the **OpenEden Foundation** and documented separately from the regulated products, with pages covering Overview, Usecases, EDEN Staking, Token Distribution and Token Utility (`https://docs.openeden.com/openeden-foundation/eden/*`), plus campaign pages ("Bills", "PRISM Pre-Launch Campaign").

Two observations worth recording:
1. **EDEN's $38.3M market cap is larger than OpenEden's entire USDO book** ($24.8M on DefiLlama / $19.8M on rwa.xyz / $26.8M on CoinGecko, all 2026-08-05) and roughly 67x the PRISM book ($570,927).
2. **The token's economics, staking mechanics and distribution were not analysed in this pass — UNVERIFIED.** Anyone assessing OpenEden's incentive structure should read `https://docs.openeden.com/openeden-foundation/eden/eden-token-distribution.md` and `.../token-utility.md` directly, because a token-incentivised growth loop would be a material alternative explanation for TBILL's BNB-Chain concentration and for USDO's rise-and-fall shape.

### E6. XAUm — a fourth cross-source gap

| Source | XAUm figure | Date |
|---|---|---|
| DefiLlama `matrixdock-xaum` | **$62,296,736** | 2026-08-05 |
| CoinGecko market cap | **$67,313,385** | 2026-08-05 |
| rwa.xyz (per the body) | **$52,070,000** | 2026-08-05 |

**Spread: $52.07M to $67.31M, a 29% range on the same asset on the same day.** The body attributes the DefiLlama-vs-rwa.xyz gap to Sui ($10.92M), which rwa.xyz omits. CoinGecko sits $5.02M *above* DefiLlama, suggesting a further chain or supply component neither of the other two captures. **Unresolved — UNVERIFIED.** XAUm spot on the day was **$4,121.77 per token** (1 token = 1 fine troy ounce of LBMA gold), +1.57% on the day.

### E7. Updated UNVERIFIED register for this addendum

- **Matrixdock STBT price history** — `market_chart` returns `coin not found`; only a single spot reading ($0.984176, 2026-08-05) is available. Persistence of the 1.58% discount is unknown.
- **Midas mBASIS** — no CoinGecko data returned for `midas-mbasis`; secondary price unverified. (The body already flags a ~38x rwa.xyz-vs-midas.app discrepancy on mBASIS.)
- **Which of DefiLlama / rwa.xyz / CoinGecko is correct on the bTokens** — unresolved; all three disagree by up to 12x.
- **The extra ~$5M in CoinGecko's XAUm market cap** relative to DefiLlama — unexplained.
- **EDEN tokenomics, staking design and distribution schedule** — not analysed.
- **Spiko, Etherfuse and xStocks secondary pricing** — not queried in this pass. Spiko fund shares are allowlist-only and have no meaningful public secondary quote by construction; xStocks per-ticker pricing tracks the underlying equity and was not sampled.

---

### Addendum F — Cross-protocol composability scoreboard

*Appended 2026-08-05. The composability findings are spread across the body and Addenda B–D, each verified independently (live Morpho GraphQL reads, Pendle active-markets API, Euler API, direct on-chain pool balances). This section consolidates them into one comparison so the question "who actually accepts these tokens?" can be answered without cross-referencing five sections. **Every figure here is carried forward from a verified reading elsewhere in this document — nothing new is asserted.***

### F1. Verified live DeFi exposure, by protocol

| Protocol | Token gate | **Verified live DeFi borrowing/collateral** | As % of the protocol's own TVL | Venues confirmed live | Venues checked and found EMPTY or dormant |
|---|---|---|---|---|---|
| **Midas** | Blocklist (permissionless transfer) | **$28,186,352 borrowed on Morpho** across 25 markets | **24.4%** of $115.4M | **Morpho** (3 markets = 97.7% of it: mF-ONE/USDC $17.43M, mM1-USD/USDC $7.64M, mHyperBTC/USDC $2.47M) | **Pendle** — no active markets on chains 1/8453/999; SY repo last updated 2025-04-16. **Euler** — 0 of 9 mainnet vaults match. **Aave** — badged for mGLOBAL, live size unverified. |
| **Matrixdock XAUm** | None (plain ERC-20 / Token-2022 / Sui Coin) | Lending live at **70–93% LTV** across 5 venues (size not aggregated) | — | **Curve Lend** (93% LTV, crvUSD), **Morpho Relend XAUm Vault** `0x45c1875F…72422` (77%, supply *and* borrow), **Avalon** (70%, BNB), **Kinza** (70%, BNB), **BIT** CeFi (80%); deposit rewards on **AlphaLend, Navi, Suilend** (Sui) and hold-to-earn on **Plume**; DEX liquidity on Uniswap V3, PancakeSwap, Raydium CLMM, Bluefin, Momentum, STEAMM, Aquarius, Rooster | **Cetus** (Sui) — no evidence. **Kamino** (Solana) — no evidence. **Aave, Pendle, Euler** — no evidence. |
| **Backed / xStocks** | Sanctions blocklist only (no allowlist) | Live lending + deep DEX liquidity; **~$12.5B of the reported ~$35B lifetime volume was on-chain** (2026-07-02, issuer-reported) | — | **Morpho** (institutional liquidity by **Flowdesk**), **Kamino** (dedicated Backed case study), **Orca**, **Raydium**, **Jupiter** | **Aave, Pendle, Euler, Curve** — no xStocks listing evidenced. |
| **Spiko** | Allowlist (PermissionManager) | **$2,731,400 borrowed** against **$3,080,406** of collateral, one chain, one counterparty stablecoin family | **0.13%** of $2.265B | **Morpho only** — EUTBL→EURCV (96.5% LLTV, $2,720,385 borrowed, live since Sep 2025) and eurSAFO→EURCV (94.5%, $11,015, launched 22 Jul 2026, curated by **Steakhouse Financial**), both against **SG-FORGE** MiCA stablecoins, NAV carried on-chain by **Chainlink** | **USTBL→USDCV markets: both empty**, $0 supplied, $0 borrowed. **Pendle** — 0 markets across chains 1/42161/137/8453. **Aave, Euler, Spark, Curve, Blackfin** — no listing, no announcement, no mention anywhere in Spiko's materials. |
| **Matrixdock STBT** | Allowlist + ERC-1644 controller | One Curve pool holding **356,553.81 STBT** (direct on-chain read) + one CeFi desk | — | **Curve** STBT/3CRV `0x892D701d…A690b` (**whitelist-gated swaps**), **1inch** routing, **BIT** CeFi borrowing (KYC L4) | **TProtocol / TProtocol V2** — moribund, $104,357 and $31,609 TVL. **Zoth** — wound down, balance force-transferred 2025-07-03. **Aave, Morpho, Pendle, Euler** — no STBT market found. |
| **OpenEden** | TBILL allowlist; cUSDO wrapper permissionless | Not quantified | — | **Curve** (cUSDO/USDC, named by OpenEden), **Binance** off-exchange collateral (cUSDO) | **TBILL itself: structurally impossible** — allowlist blocks any pool or market contract. 12 DeFi "Partners" listed on openeden.com/ecosystem (Morpho, Euler, Pendle, Spectra, Napier, Upshift, Term Structure, Doppler, Neutrl, ClearStar, Jigsaw, Solayer) — **none verified at market level**. **Aave** not listed. |
| **Etherfuse** | KYC/KYB at primary | Minimal; one collateral integration referenced | — | Distribution is **B2B2C via API** (on/off-ramp, swaps, embedded wallets), not DeFi money-legos | — |

### F2. What the scoreboard actually shows

**1. The gate design predicts the outcome almost perfectly.** Rank the six by verified DeFi exposure and you recover the allowlist/blocklist split exactly:

| Gate | Protocols | Verified DeFi exposure |
|---|---|---|
| **No allowlist** | Backed/xStocks, Matrixdock XAUm, Midas | Multi-venue lending, real DEX liquidity, billions in volume (xStocks) |
| **Allowlist** | Spiko, Matrixdock STBT, OpenEden TBILL | 0.13% of AUM (Spiko), one gated Curve pool (STBT), structurally zero (TBILL) |

**This is the single cleanest finding in the whole dossier.** Whether a token is composable is not a function of the asset, the jurisdiction, the chain, or the marketing — it is a function of one line in a transfer hook. Every allowlisted token in this batch needed a bespoke, multi-party assembly to reach even one venue; every blocklisted one reached several without asking anyone.

**2. But "composable" does not mean "widely accepted."** Midas has the largest verified DeFi footprint here, and it is dangerously concentrated:
- **97.7% of the $28.19M sits in three markets**, all at **~90% utilisation** — lenders cannot exit without borrowers repaying.
- **Only $682,664 comes from curated public vaults.** The other ~$27.5M is direct, non-curated supply, and **mM1-USD ($7.64M) has zero supplying vaults.** That is a small number of large lenders, not broad market acceptance.
- **91.5% LLTV on mF-ONE** — an asset that is 99.7% off-chain, permissioned for liquidators, and redeemable only at request-time NAV.
- **Midas is simultaneously a large lender to and borrower against Morpho** (mHYPER deploys $17.48M into Morpho V2 on Monad while mTokens back $28.19M of Morpho borrowing). That circularity should be understood before treating the $28M as independent third-party demand.

**3. Pendle is dormant across the entire batch.** Checked live on 2026-08-05 against Pendle's active-markets API: **zero active markets for Midas mTokens** (chains 1, 8453, 999) and **zero for any Spiko fund** (chains 1, 42161, 137, 8453). No STBT, no XAUm, no xStocks market was evidenced either. Several protocols display Pendle integration badges; none of them corresponds to a live market today. **Treat every "Pendle" claim in RWA marketing as requiring independent verification.**

**4. Aave accepts almost nothing here.** The only Aave reference anywhere in this batch is Midas's badge for mGLOBAL, whose live market size is **UNVERIFIED**. Aave appears in no other protocol's verified integration list, and is not even a named partner for OpenEden. For a sector that markets itself on DeFi composability, **absence from the largest lending protocol is the most telling negative result in this document.**

**5. The one genuinely open product is the equity one.** xStocks — no allowlist, no active transfer hook, 61+ tickers, live on Kraken/Bybit/Gate/Bitget/OKX plus Morpho, Kamino, Orca, Raydium and Jupiter — has by far the widest real distribution. **The price of that openness is the control set verified in Addendum A5: a permanent delegate, a freeze authority and a global pause switch, all retained by the issuer, on top of a legal wrapper that confers no shareholder rights and no vote.** Maximum tradability, minimum ownership.

### F3. Composability caveats carried forward

- **OpenEden's 12 named DeFi "Partners" are unverified at the market level.** A logo on an ecosystem page is not a live market. This is the largest unquantified claim remaining in the dossier.
- **Midas's Aave and Euler badges are unverified live**; Euler's public API returned zero Midas matches.
- **Matrixdock XAUm's five lending venues are documented by the issuer** with stated LTVs, but **the aggregate size across them was not summed** — the LTVs are verified, the outstanding balances are not.
- **Etherfuse's composability was not quantified** in any pass.
- **Morpho was the only lending protocol queried exhaustively via API** (by the Midas and Spiko passes, against `https://api.morpho.org/graphql`). A direct sweep attempted from this pass against `https://blue-api.morpho.org/graphql` returned HTTP 400 and was abandoned in favour of the already-verified per-protocol readings. **No exhaustive cross-protocol sweep of Aave, Euler, Curve or Pendle was performed** — the negative results above are per-protocol checks, not a single systematic scan.


## 7. Private credit, on-chain lending and PayFi

The second-largest RWA category on rwa.xyz's measure — **$7.03B distributed value, $36.45B represented, 2,536 assets, 191,142 holders**, down 1.14% over 30 days ([rwa.xyz/private-credit](https://app.rwa.xyz/private-credit), 5 Aug 2026) — and by far the most damaged. It contains both the single largest real-world asset on any chain (Figure's $20.8B HELOC book) and the sector's longest list of write-offs.


### Centrifuge

#### What it actually is

Centrifuge is an institutional tokenization and on-chain asset-management protocol — not, in its current form, a credit underwriter. It began (2017–2023) as **Tinlake**, an Ethereum securitization engine where SME originators minted real-world receivables as NFTs and borrowed against them from a two-tranche pool (junior "TIN" / senior "DROP"). That business is dead. Today's **Centrifuge V3** is a multi-chain hub-and-spoke fund-issuance stack: a regulated asset manager (Janus Henderson, Apollo, NYLIM, S&P Dow Jones Indices) parks a fund's NAV on a "hub" chain, and Centrifuge deploys ERC-20 share tokens plus ERC-7540/ERC-4626 vaults on any number of "spoke" chains. Centrifuge supplies the rails — tokenization, NAV publication, investor whitelisting, cross-chain messaging, on/off-ramping, reporting — and takes a platform fee; the manager supplies the credit and the legal wrapper. Source: https://docs.centrifuge.io/getting-started/introduction, https://docs.centrifuge.io/developer/protocol/architecture/overview

#### Asset classes

Current live V3 products (verified via `api.centrifuge.io` token query, 2026-08-05):

| Token | Product | Asset class | NAV (2026-08-05) |
|---|---|---|---|
| JTRSY | Janus Henderson Anemoy Treasury Fund | US T-Bills, 0–3 month maturity | $881,340,902 |
| JAAA | Janus Henderson Anemoy AAA CLO Fund | **AAA-rated CLO tranches** (collateralized loan obligations) | $684,794,161 |
| ACRDX | Anemoy Tokenized Apollo Diversified Credit Fund | Diversified private/corporate credit (Apollo ACRED feeder) | $43,454,710 |
| deJAAA | JAAA deRWA wrapper | wraps JAAA | $6,733,655 |
| deJTRSY | JTRSY deRWA wrapper | wraps JTRSY | $5,169,747 |
| SPXA | Janus Henderson S&P 500® Fund | Equity index | $3,366,574 |
| deSPXA | SPXA deRWA wrapper | wraps SPXA | $3,245,766 |
| HYB | NYLIM US High Yield Bond Fund | US high-yield corporate bonds | $100,289 |
| deCRDX | ACRDX deRWA wrapper | wraps ACRDX | $99,924 |
| **Sum of live pools** | | | **$1,628,305,728** |

Query used: `POST https://api.centrifuge.io` `{ tokens(limit:200){ items{ name symbol tokenPrice totalIssuance } } }` (2026-08-05). Test/empty tokens (RWAt, deRWAt, DISTRICT, BTC.b, USD.b, USHP, deHYB, and ~25 Arkonix/community sandbox tokens with zero or nonsense issuance) excluded.

**Legacy Tinlake asset classes** (2020–2023, now effectively wound down): freight/trade-finance invoices (ConsolFreight), invoice factoring and supply-chain finance (Harbor Trade Credit), real-estate bridge loans (New Silver), music-streaming royalties (Bling / Paperchain), consumer/SME receivables, and the BlockTower Series 1–4 institutional credit pools. Source: https://docs.centrifuge.io/getting-started/legacy/centrifuge-v1

#### Mechanics

**V3 (current).** A pool is created on a single **hub chain** (source of truth: double-entry accounting, holdings, share-class registry, NAV, request approval). Vaults and share tokens are deployed on any number of **spoke chains** via factory contracts, at identical addresses. Capital flow:

1. Investor is whitelisted (memberlist entry with a validity timestamp, pushed from the hub across all spokes in one transaction).
2. Investor calls `requestDeposit` on a spoke-chain vault (ERC-7540 async) or `deposit` (ERC-4626 sync, for liquid strategies).
3. The pool manager on the hub runs `approveDeposits` → `issueShares` at a published share price, batched per epoch. Redemptions mirror this: `requestRedeem` → `approveRedeems` → `revokeShares` → `claimRedeem`.
4. Assets leave the pool escrow only via the **OnOfframpManager**: on-ramping is permissionless, off-ramping is restricted to designated relayers sending to pre-approved destination addresses. Three independent permission sets (on-ramp assets, relayers, off-ramp destinations) must all align for a withdrawal.
5. NAV/share price is published by the hub manager and pushed to per-chain oracles.

Cross-chain messaging uses **multi-adapter aggregation** — each message is sent with independent proofs across LayerZero, Wormhole, Chainlink and Axelar, with a per-pool configurable confirmation threshold, automatic batching, gas subsidies, retries and repayment. Sources: https://docs.centrifuge.io/developer/protocol/features/chain-abstraction, https://docs.centrifuge.io/developer/security/pool-access-levels

**Tranching.** V3 supports multiple **share classes** per pool with waterfall logic implemented through Hub Managers (e.g. a permissioned senior class for institutions and a permissionless junior class). In practice the live V3 funds are single-share-class; the junior/senior structure is inherited from Tinlake and no longer the dominant pattern. Source: https://docs.centrifuge.io/user/concepts/pools

**Tinlake (legacy) waterfall.** Two tranches: **DROP** (senior, fixed rate, protected) and **TIN** (junior, first-loss, excess yield, minimum ratio enforced on-chain). Assets were NFTs locked as collateral; NAV was a discounted-cash-flow model computed on-chain; overdue assets were written off on a pre-defined schedule (e.g. 30 days overdue → 25% write-off + 3% penalty interest). Redemptions were coordinated through 24-hour **epochs** with a solver that honoured seniority. Sources: https://docs.centrifuge.io/getting-started/legacy/centrifuge-v2, https://docs.centrifuge.io/developer/legacy/tinlake/

**Who underwrites.** V3: nobody at Centrifuge. Underwriting sits with the fund manager — Janus Henderson Investors for JAAA/JTRSY/SPXA, Apollo for ACRDX, New York Life Investment Management for HYB. Tinlake: the pool issuer/underwriter (ConsolFreight, Harbor Trade, New Silver, BlockTower Credit) underwrote, and Centrifuge's DAO Credit Group produced non-binding asset primers.

**Custody & SPV.** JAAA, JTRSY, ACRDX and SPXA are issued by **Anemoy**, a fund manager domiciled in the **British Virgin Islands**, regulated under the BVI Securities and Investment Business Act; Anemoy's LEI is **2549009CBJ86SM12V633**. Sources: https://app.rwa.xyz/assets/JTRSY, https://app.rwa.xyz/assets/JAAA (both 2026-08-05). Anemoy was co-founded by Anil Sood, now Centrifuge Labs' Chief Strategy Officer — i.e. the largest "third-party" issuer on Centrifuge is founder-adjacent (https://docs.centrifuge.io/getting-started/cfg-governance). Janus Henderson's Head of Innovation, **Nick Cherney**, sits on the Centrifuge Network Foundation board — the JAAA/JTRSY relationship is also a governance relationship, not an arm's-length distribution deal (same source). Tinlake used per-pool SPVs, typically Delaware LLCs or comparable bankruptcy-remote vehicles, executed off-chain in a "P2P deal room" before NFT minting; jurisdiction varied per issuer and is **UNVERIFIED** per pool.

**What the token legally represents.** A Centrifuge share token is an ERC-20 claim on a share class of the issuing fund — for JTRSY/JAAA/ACRDX/SPXA, a **share in a BVI-domiciled fund**, i.e. a security. It is price-accruing (balance constant, price rises). It is explicitly not an SPV equity certificate held by the protocol, and Centrifuge itself is not a counterparty. Tinlake DROP/TIN were similarly stated to be securities transferable only to KYC'd accounts.

**deRWA tokens.** A deRWA token (deJAAA, deJTRSY, deCRDX, deSPXA) is a *second* Centrifuge pool whose vault accepts the underlying share token (or USDC) and issues a **freely transferable** wrapper using the "Freely Transferable" transfer hook: memberlist required to deposit/redeem, but the resulting token trades with no whitelist. This is the mechanism by which a BVI fund share becomes DeFi-composable. Note: deRWA NAV is double-counted against the underlying in aggregate TVL figures (~$15.2M as of 2026-08-05).

#### Compliance / identity

- **Token standards:** ERC-20 base; **ERC-1404** (Simple Restricted Token) for transfer-restriction detection; **ERC-2612** (permit); **ERC-4626** (sync vaults); **ERC-7540** (async request-based vaults); **ERC-7575** (multi-asset pooled vaults). Explicitly *not* ERC-3643 — Centrifuge cites its external-call gas overhead as incompatible with DeFi composability. Source: https://docs.centrifuge.io/developer/protocol/features/token-compliance
- **Enforcement:** a per-share-class **transfer hook** contract called on every transfer/mint/burn. Five profiles ship: Full Restrictions, Freely Transferable, Redemption Restrictions, Freeze Only, and No hook. Compliance data is packed into the same 256-bit slot as the balance. Capabilities include whitelist with per-address expiry, per-address freeze, forced transfer (`transferSharesFrom()`) to recover a lost wallet, and per-chain bridging blocks.
- **JTRSY access rules (2026-08-05, https://app.rwa.xyz/assets/JTRSY):** professional investors and non-US accredited investors only; **minimum investment 500,000 USDC**; minimum redemption 0; no redemption fee.
- **JAAA access rules (2026-08-05, https://app.rwa.xyz/assets/JAAA):** must be a "Non-U.S. Investor"; onboarding + wallet whitelisting via Centrifuge; minimum redemption 0.
- Whitelisting is managed centrally from the hub and propagated to all spokes in a single transaction.

#### Chains

**Protocol v3.1.0 is deployed on 9 EVM chains with identical core-contract addresses:** Ethereum, Base, Arbitrum, Avalanche, Plume, BNB Smart Chain, Optimism, HyperEVM, Monad. The protocol also assigns Centrifuge IDs to Solana (7), Stellar (8), Pharos (12) and X Layer (13), and token deployments exist on Solana (JTRSY `JTRu97Z4…`, JAAA `AAAJXeGj…`, ACRDX, deJAAA, deJTRSY), Stellar (deJTRSY, deJAAA as Soroban contracts) and Pharos. DefiLlama reports live TVL on 10 chains: Ethereum $1,255,082,769 · Avalanche $260,805,605 · Base $57,884,795 · Plume $33,487,274 · Monad $15,063,398 · Pharos $4,384,293 · BNB $1,024,950 · Optimism $199,696 · Arbitrum $48,129 · Hyperliquid L1 $0 (https://api.llama.fi/protocol/centrifuge-protocol, 2026-08-05). Legacy: Tinlake on Ethereum only; Centrifuge Chain (Substrate parachain 2031) and Altair (Kusama, 2088) are deprecated.

#### TVL — and why the three numbers disagree

| Source | Figure | Date | What it counts |
|---|---|---|---|
| DefiLlama "Centrifuge Protocol" | **$1,627,980,908** | 2026-08-05 | Sum of live V3 pool NAVs across all spoke chains (`https://api.llama.fi/protocol/centrifuge-protocol`) |
| Centrifuge GraphQL API (my own computation) | **$1,628,305,728** | 2026-08-05 | Same basis, computed as Σ(totalIssuance × tokenPrice); matches DefiLlama to 0.02% |
| centrifuge.io homepage | **"1.8B+ Total Value Locked", 1,768 assets tokenized** | 2026-08-05 | Protocol's own marketing figure; ~$172M above DefiLlama. Rounded/lagging headline, basis not disclosed |
| DefiLlama parent "Centrifuge" | **$1,628,042,214** | 2026-08-05 | Centrifuge Protocol + Tinlake ($61,307). Separately reports $79,403,517 "borrowed" (legacy Tinlake outstanding debt) which is *excluded* from TVL by default |
| DefiLlama "Anemoy Capital" | **$871,161,082** | 2026-08-05 | **Double-count.** This is JTRSY's Ethereum leg only (783.77M JTRSY × $1.1114). It is already inside the $1.628B Centrifuge Protocol figure. Anyone summing DefiLlama RWA protocols will overstate Centrifuge by ~$871M |
| DefiLlama "Tinlake" | **$61,307** | 2026-08-05 | Legacy V1 pools — 99.32% below ATH |
| rwa.xyz platform table (private credit only) | **$746.2M across 4 assets** | 2026-08-05 | Excludes JTRSY (classified as a Treasury product, not private credit). rwa.xyz separately ranks JTRSY as the 5th-largest tokenized treasury at **$881,964,509** with **30 holders** |

**Discrepancy flag — JTRSY NAV:** api.centrifuge.io computes $881,340,902; rwa.xyz shows $881,964,509 (2026-08-05). Δ ≈ $624k (0.07%), consistent with a snapshot-timing difference. **JAAA:** api.centrifuge.io $684,794,161 vs rwa.xyz $690,081,613 — Δ ≈ $5.3M (0.77%).

**ATH (DefiLlama API, `/protocol/centrifuge-protocol`):**
- Centrifuge Protocol ATH **$1,990,956,216 on 2026-04-24**; now **−18.23%** from ATH.
- Parent "Centrifuge" ATH **$1,991,017,514 on 2026-04-24**; now −18.23%.
- Anemoy Capital ATH **$1,518,299,192 on 2026-04-24**; now **−42.62%**.
- Tinlake ATH **$9,044,762 on 2022-04-19**; now **−99.32%**.

#### What a user can do

**Investor:** browse pools on app.centrifuge.io; complete KYC/whitelisting; deposit USDC/USDT/USDS/AUSD (per-vault) on any spoke chain; receive a price-accruing ERC-20 share token; request redemption and claim; bridge share tokens between chains; hold deRWA wrappers and use them in Morpho/Aave/Pendle; read live NAV, share price, token supply and holdings on-chain; generate balance-sheet, P&L and investor-transaction reports via the SDK.
**Issuer:** configure and deploy a pool no-code through the **RWA Launchpad** (asset type, share classes, compliance rules, manager access), deploy vaults per chain, configure on/off-ramps and relayers, publish NAV and share prices, approve/issue/revoke, manage the memberlist, freeze accounts, force-transfer to recover lost wallets.
**Curator:** compose existing vault tokens and DeFi primitives into a new strategy without originating any RWA; delegate constrained execution to strategists via the **MerkleProofManager** (a per-strategist merkle root encoding allowed target contract, selector and parameter values).
**Developer:** `@centrifuge/sdk` (TypeScript), public read-only GraphQL at `api.centrifuge.io`, token price/issuance REST, bridge REST (routes/quote/transfer status).

#### Fee model and actual revenue

- **Fund-level fees (the ones investors pay):** JTRSY **0.25% management fee**, 0% performance, 0% subscription, 0% redemption (https://app.rwa.xyz/assets/JTRSY, 2026-08-05). JAAA **0.50% management fee**, 0% performance, 0% subscription, 0% redemption (https://app.rwa.xyz/assets/JAAA, 2026-08-05).
- **Protocol-level fee schedule:** Centrifuge V3 supports fee and waterfall modules configured per pool; the specific Centrifuge platform take-rate on JAAA/JTRSY is not published in the docs — **UNVERIFIED**.
- **Actual measured revenue (DefiLlama, `https://api.llama.fi/summary/fees/centrifuge`, 2026-08-05):**
  - Fees (total paid by users): 24h **$166,242** · 7d **$1,426,614** · 30d **$5,035,051** · all-time **$59,269,027**
  - Revenue (protocol's cut): 24h **$16,005** · 30d **$480,874** · all-time **$5,405,099**
  - Holders' revenue: **$0** all-time — CFG accrues no direct fee stream.
- Legacy Tinlake: pools charged a management fee to the issuer plus DROP interest; per-pool rates **UNVERIFIED**.

#### Customers — named

**Asset managers / issuers on V3:** Janus Henderson Investors (JAAA, JTRSY, SPXA — via Anemoy), Apollo Global Management (ACRDX, the tokenized Apollo Diversified Credit Fund), New York Life Investment Management (HYB), S&P Dow Jones Indices (index licensing for SPXA). Source: https://docs.centrifuge.io/getting-started/introduction and centrifuge.io "Working with" logo wall (2026-08-05: Janus Henderson, Apollo, Coinbase, S&P Global, Morpho, Sky, Aave).
**Distribution/DeFi counterparties:** Sky (formerly MakerDAO), Aave (including Aave Horizon), Morpho, Pendle, Grove (Kevin Chan, Grove Labs co-founder, sits on the CNF board).
**Historic:** MakerDAO (senior lender into Tinlake pools and to BlockTower — $150M of senior capital into BlockTower's Centrifuge pools in 2022, funding $220M of RWAs), Frax, Gnosis (Centrifuge Prime customers, 2023), BlockTower Credit, ConsolFreight, Harbor Trade Credit, New Silver, Bling/Paperchain, Aave RWA Market.
**Investor count:** JTRSY has **30 holders** (+42.86% over 30d), JAAA has **37 holders** (+15.63% over 30d) — rwa.xyz, 2026-08-05. This is a wholesale, not retail, book.

#### Default history

Centrifuge V3 (2025→) has **no reported credit defaults** — it does not originate credit. All Centrifuge default history is Tinlake-era.

| Date | Pool / borrower | Amount | Outcome |
|---|---|---|---|
| **2023-07-20** | **Harbor Trade Credit (HTC2)** — supply-chain / invoice finance | **$2.1M of loans soured** past due; MakerDAO had minted **$1.5M DAI** against the pool | MakerDAO governance voted **unanimously** to halt all further lending to the pool. Underlying obligor was a consumer-electronics firm that failed to repay. Sources: https://www.coindesk.com/markets/2023/07/20/makerdao-votes-to-halt-lending-to-tokenized-credit-pool-after-2m-loan-default |
| **2023-08-25** | **ConsolFreight (RWA-003 / CF4 DROP)** — freight & trade-finance invoices; $2.7M pool | **$1.84M of MakerDAO DAI at risk of total or partial loss** | Largest borrower **Hanhwa AUS Pty Ltd / Hanwha New Zealand Pty Ltd** placed into liquidation by the Australian Supreme Court over an intellectual-property dispute; the court-appointed liquidator froze all payments to creditors. ConsolFreight's own forum post: "There is a significant risk of total or partial loss of funds related to the amounts owed to us by Hanhwa AUS Pty Ltd and Hanwha New Zealand Pty Ltd." Sources: https://www.coindesk.com/markets/2023/08/25/default-of-tokenized-loans-on-centrifuge-puts-makerdaos-investment-at-risk, https://forum.makerdao.com/t/consolfreight-rwa-003-cf4-drop-default/21745 |

| **2023 (aggregate)** | **Two pools, one of them financing consumer microloans in France** | **~$5.8M of loans went overdue** | The French consumer-microloan pool "ultimately unwound and **ended in litigation**." Reported by The Defiant (2026-06) as Centrifuge "hitting the same wall" as Goldfinch in 2023. The French consumer-lending pool is almost certainly **Bling Series 1**, though the article does not name it — pool attribution **UNVERIFIED**. Source: https://thedefiant.io/news/defi/goldfinch-finance-winds-down-depositors-report-50m-defaults |

**Final recovery amounts on all of these pools are UNVERIFIED.** Tinlake TVL fell from an ATH of $9,044,762 (2022-04-19) to **$61,307** (2026-08-05), a **99.32%** collapse, with **$79,403,517** still booked as outstanding "borrowed" against the legacy contracts on DefiLlama — a figure that has not amortised, which is itself consistent with unresolved legacy exposure. Additional Tinlake pools (New Silver NS2, Bling Series 1, Fortunafi, Databased Finance, Branch Series 3, Cauris Global Fintech) experienced delinquencies and write-offs during 2022–2023; per-pool loss figures are **UNVERIFIED** from the sources available here. BlockTower's $220M of Centrifuge pools were unwound as MakerDAO/Sky rotated out of RWA private credit into treasuries; loss/no-loss outcome **UNVERIFIED**.

#### Composability

**Genuinely composable, deliberately.** This is Centrifuge's structural differentiator versus Maple/Goldfinch:
- The share tokens implement ERC-4626/ERC-7540/ERC-7575, so they slot into standard vault integrations.
- The **deRWA** wrapper class exists specifically to strip the whitelist — deJAAA, deJTRSY, deCRDX, deSPXA are freely transferable ERC-20s on Ethereum, Base, Arbitrum, Avalanche, BNB, Monad, Solana and Stellar.
- Live integrations named in the docs: **Sky, Aave (incl. Aave Horizon), Morpho, Pendle**.
- Compliance is a swappable hook rather than an external registry, chosen explicitly to keep gas low enough for DeFi use.
- Counter-consideration: the *underlying* JAAA/JTRSY remain whitelist-gated BVI fund shares with a $500k minimum on JTRSY. Composability is achieved by wrapping, and the wrapped float is small — $15.2M of deRWA against $1.61B of gated share tokens (0.9%), 2026-08-05.

#### The CFG token

**Two CoinGecko listings — do not confuse them.**

| | New CFG (`centrifuge-2`) | Old CFG (`centrifuge`) |
|---|---|---|
| Price (2026-08-05) | **$0.169561** | $0.169599 |
| Market cap | **$64,471,245** | **$0** (migration closed) |
| FDV | $115,253,125 | $98,090,337 |
| Circulating / total | 380,384,016 / 680,000,000 | 0 / 578,423,119 |
| ATH | **$0.400363 on 2025-08-24** | **$2.19 on 2021-10-14** |
| % from ATH | **−57.65%** | **−92.26%** |
| ATL | $0.067185 on 2026-02-06 | $0.066889 on 2026-02-05 |

Source: CoinGecko API `/coins/centrifuge-2` and `/coins/centrifuge`, 2026-08-05.

**Migration.** Governance proposal **CP149** (March 2025) consolidated legacy Substrate-chain CFG and Wrapped CFG (WCFG on Ethereum) into a single Ethereum-native ERC-20 at **1:1**, building on **CP141**, which moved the protocol itself to native EVM. The migration window ran **2025-05-20 → 2025-12-04**, with a case-by-case review period ending **2026-04-10**. It is **permanently closed** — legacy CFG and WCFG can no longer be exchanged. New contract: `0xcccCCCcCCC33D538DBC2EE4fEab0a7A1FF4e8A94`. Source: https://docs.centrifuge.io/getting-started/token-summary

**Supply.** Total supply **697,164,473** as of June 2026, including 115,000,000 newly minted under CP149 (15M unlocked May 2025; 100M vesting linearly to April 2029). Allocations: Ecosystem 14.3%, Team 12% (vesting to May 2030), locked Incentives 10.5% (vesting to April 2029), Released 54.6%. **3% annual inflation**, all accruing to the Centrifuge Treasury. Source: same.

**What it does.** Historically the gas and governance token of Centrifuge Chain. Following **CP171** (approved by the Centrifuge DAO **2025-11-03**), **active DAO governance is paused**; execution moved to the **Centrifuge Network Foundation** (a Cayman non-profit) with Centrifuge Labs as service provider. Token holders retain the right to reinstate the DAO via a CP0-template proposal, 14-day discussion, 7-day Snapshot vote and a **4,000,000 CFG quorum**. In practice CFG today confers a dormant governance option and no cash flow: DefiLlama records **$0 all-time holders' revenue** for Centrifuge. Sources: https://docs.centrifuge.io/getting-started/cfg-governance, https://api.llama.fi/summary/fees/centrifuge?dataType=dailyHoldersRevenue

**Discrepancy flag:** the baseline brief listed old-CFG FDV at $97.79M; CoinGecko returned **$98,090,337** on 2026-08-05 (intraday drift, same asset).

---

### Maple Finance

#### What it actually is

Maple is an on-chain institutional credit marketplace and, since 2024, an asset manager. Lenders deposit stablecoins into ERC-4626 pools; **Maple Direct**, Maple's in-house credit team, underwrites and originates bilateral loans to crypto-native institutions — trading firms, market makers, funds, brokers, exchanges — secured by liquid digital-asset collateral held in third-party qualified custody. Maple runs two product lines off the same smart-contract base: **Maple Institutional** (permissioned, KYC-gated pools such as Blue Chip Secured and High Yield Secured, sold to accredited/professional allocators) and **Syrup** (open access — syrupUSDC / syrupUSDT / syrupUSDG, single liquid yield-bearing ERC-4626 tokens open to non-US investors, distributed across nine chains). The pivotal fact about Maple is that it is no longer the business it was in 2021–22: it began as the largest **uncollateralized** crypto lender, blew up in the FTX aftermath, and rebuilt as an **overcollateralized** lender running ~138–156% collateral ratios. Sources: https://docs.maple.finance/, https://maple.finance/

#### Asset classes

Not trade finance, not invoice factoring, not emerging-market credit. Maple's book is:

1. **Crypto-collateralized institutional lending** — the core. USDC/USDT/USDG loans to institutions against BTC, ETH and select digital assets in qualified custody. *Maple Blue Chip Secured* accepts only BTC and ETH; *Maple High Yield Secured* accepts a wider set and reinvests collateral into staking and secured lending. Roughly **84% of total collateral was held in BTC** entering the October 2025 liquidation event (https://maple.finance/insights/maple-performance).
2. **US Treasury bills / reverse repo** — the **Cash Management Pool**, a single-borrower structure. Room40 (an institutional crypto fund) established a standalone SPV as sole borrower; it converts USDC to USD, wires to a prime brokerage account, and buys T-bills and repo fully collateralized by T-bills, with weighted average maturity capped at 30 days by the Master Loan Agreement. Targets SOFR net of fees and expenses.
3. **Futures basis trading (cash-and-carry)** and **DeFi liquidity provision** on Ethereum, Solana, Plasma and other chains — supporting strategies inside the Syrup pools.
4. **Bitcoin Yield / lstBTC** — BTC-denominated yield via Core DAO, custody at BitGo, Copper and Hex Trust. This line is now in litigation (see defaults).
5. Historic and dead: the **Maple RWA** pool (DefiLlama slug `maple-rwa`), ATH $45,243,305 on 2025-01-26, **now $0** (2026-08-04) — −100%.

#### Mechanics

**Origination.** A borrower agrees terms off-chain with Maple Direct (term sheet: principal, rate, tenor, origination fee, service fee, initial collateral level, margin-call level, liquidation level, grace period). The Pool Delegate address then funds a `MapleLoan` contract from pool liquidity. Two loan types: **fixed-term loans** (scheduled payments, a `gracePeriod` in seconds after which default can be triggered) and **open-term loans** (callable by the lender with a `noticePeriod`, after which non-repayment is default). Since 2026 borrowers operate through the **Borrower Hub** — email login, multi-user org accounts, wallet only required for on-chain actions; the full Hub became the standard for all borrowers on **2026-05-21**, and the legacy dashboard retires **2026-06-30**.

**Tranching.** There is no senior/junior tranche inside a Maple pool. Risk segregation is by **pool**: each pool is a separate smart contract and a separate legal entity, and losses are confined to the pool that funded the loan. The 2021-era analogue of a junior tranche was **Pool Cover** — first-loss capital posted by the Pool Delegate in a mix of USDC and MPL. Pool Cover proved structurally defective and is gone (see defaults).

**Custody.** Collateral is held in **tri-party qualified custody**, not in the smart contract — named custodians across Maple's products include BitGo, Copper, Hex Trust and Anchorage Digital. This is what lets the borrower avoid rehypothecation risk in the Blue Chip pool, and it is also why the "overcollateralized" claim rests on off-chain custody arrangements rather than on-chain liquidation.

**Default / liquidation waterfall.**
- **Margin call:** three independent price feeds, 24/7/365 monitoring. If collateral hits the Margin Call Level, the borrower is auto-notified and has **24 hours** (or the term-sheet period) to restore the Initial Collateral Level. Cure by topping up collateral or paying down principal.
- **Liquidation:** if collateralization reaches the Liquidation Level, Maple may liquidate immediately even mid-margin-call. Execution is primarily through partnered OTC desks (price agreed instantly, settled after), with CEX/DEX as fallback.
- **Impairment:** Maple can impair a loan *before* technical default when it believes repayment will fail. Impairment marks the loan down immediately, so lenders who exit during the impairment crystallise the loss and forfeit any claim on later recoveries — an explicit anti-bank-run mechanism. Recoveries are pro-rated to lenders who stayed.
- **Default:** after the grace period, `triggerDefault` reduces pool value by outstanding principal plus accrued interest, then sells collateral and credits the proceeds back to the pool. Documented procedure: https://downloads.eth.maple.finance/docs/Maple_Loan_Default_%26_Impairment_Procedure.pdf

**Redemption.** Queue-based `WithdrawalManagerQueue`, strict FIFO as liquidity becomes available. Requests keep earning interest while queued and can be reduced or cancelled (LP shares returned). Maple processes them and pushes funds to the lender's wallet — no second transaction. Stated timing: most under 24 hours, **up to 30 days**. Instant exit alternative: swap syrupUSDC on Uniswap or Balancer.

**SPVs and jurisdictions.** Each Syrup product is a separate segregated portfolio of a **Cayman Islands segregated portfolio company**:
- syrupUSDC → *Maple International Operations SPC* acting for **Secured Loan Segregated Portfolio 1**
- syrupUSDT → *Maple International Operations SPC* acting for **Maple USDT Segregated Portfolio 1**
- syrupUSDG → *Maple International Operations SPC* acting for **Maple USDG Segregated Portfolio 1**

This provides full legal separation between the three Syrup products and from Maple's institutional pools. Separately, **Maple Foundation**, a third-party Cayman entity, acts as **Security Agent** under the Cash Management Pool's Master Loan Agreement, with step-in rights over the borrower's custodial accounts in an event of default. Source: https://docs.maple.finance/ ("Powered by Maple"; "Cash Management Pool: Risks").

**Discrepancy flag:** rwa.xyz records the issuer of syrupUSDC and syrupUSDT as "Maple Protocol Pool Operations", jurisdiction **United States of America**, regulatory status **Non-Regulated** (https://app.rwa.xyz/assets/SYRUPUSDC and /SYRUPUSDT, 2026-08-05). Maple's own documentation describes **Cayman Islands** segregated portfolios. Both are recorded here; the Cayman SPC structure is what appears in Maple's legal documentation.

**What the token legally represents.** A Maple pool LP token / syrupUSDC is an **ERC-4626 vault share** — a claim on the assets of a specific segregated portfolio, i.e. a beneficial interest in a pool of secured loans. It is not equity in the SPC and not a direct note against any individual borrower. Maple states explicitly that "Maple is not a lender" and is a technology services provider; the loan contracts sit between the pool and the borrower.

#### Compliance / identity

- **Permissioned by default.** Lenders complete KYC and are added to Maple's **Global Allowlist**; the `PoolPermissionManager` contract gates deposits. Transfers of permissioned pool LP tokens **revert** unless the recipient is also on the Global Allowlist. Deposits from non-allowlisted addresses revert.
- **Syrup** uses the `SyrupRouter` with an off-chain **authorization signature** flow: query the Maple GraphQL API for `isSyrupLender`; if false, retrieve a signature and pass it into `deposit`. Certain jurisdictions (notably the US) are ineligible to deposit into Syrup; the list is published at maplefinance.gitbook.io/maple/legal/syrupusdc-and-syrupusdt-available-jurisdictions.
- **SYRUP staking and governance are available globally including the US and Australia**; only the *yield from institutional lending* is jurisdictionally restricted.
- **Cash Management Pool** is limited to **Accredited Investors**; onboarding stated at 10–15 minutes.
- **Token standards:** ERC-20; **ERC-4626** (pools, syrupUSD*, stSYRUP); ERC-2612 (permit); ERC-1967 (upgradeable proxies). Not ERC-1404 and not ERC-3643 — permissioning is an external `PoolPermissionManager` contract plus a router signature, not a token-standard extension.
- **Admin controls:** `GovernorTimelock` (schedule → delay → execute) for protocol config; a **Security Admin** can pause every function in the protocol; an Operational Admin holds a narrower set. Contracts are upgradeable but only to versions pre-approved by the Maple DAO.

#### Chains

- **DefiLlama (2026-08-05, https://api.llama.fi/protocol/maple):** Ethereum $2,267,980,504 · Solana $0. Sub-components: staking $29,448,441; borrowed $1,833,565,220.
- **syrupUSDC deployments, per-chain supply** (https://app.rwa.xyz/assets/SYRUPUSDC, 2026-08-05): Ethereum 907.66M · Monad 179.54M · Solana 87.65M · Base 10.90M · Arbitrum 494.78K · Tempo 4.3K · trace amounts on Robinhood chain and Ink. Total supply 1,186,253,089.03.
- **syrupUSDT deployments** (https://app.rwa.xyz/assets/SYRUPUSDT, 2026-08-05): Ethereum 392,159,713.65 (native) · Mantle 40,644,626.79 · Ink 6,742,571.75 · Base 4,241,480.51 · BNB Chain 2,655,373.80. Total supply 446,443,766.50.
- Docs additionally list **Plasma** for syrupUSDT. Cross-chain movement is **Chainlink CCIP** (burn/mint), with a native mint/redeem receiver at `0x02B6A75c5D1F430F0614dc5AC8aD5F9D35fbA2c4` on Ethereum. Deposits/withdrawals from Solana and other non-Ethereum chains are syrupUSDC-only; syrupUSDT support stated for Q2 2026.
- syrupUSDC on Tempo is a **TIP-20** token, not a standard ERC-20.
- All loan and pool logic remains on **Ethereum mainnet**; every other chain holds a bridged representation.

#### TVL — and why the numbers disagree

| Source | Figure | Date | Basis |
|---|---|---|---|
| DefiLlama "Maple" | **$2,267,980,504** | 2026-08-05 | https://api.llama.fi/protocol/maple. Excludes the $1,833,565,220 "borrowed" line by default; includes $29,448,441 staking |
| maple.finance homepage | **AUM $4.31B** | 2026-08-05 | https://maple.finance/. Maple defines AUM = `loansUsd + assetsUsd + assetsInStrategiesUsd + collateralUsd` |
| Maple GraphQL `syrupGlobals` AUM series | loans **$1,544,162,853** · idle assets **$80,915,531** · assets in strategies **$0** · collateral **$1,900,334,396** → Syrup AUM **$3,525,412,780** | 2026-08-04 (latest weekly point, ts 1785715200) | `POST https://api.maple.finance/v2/graphql` |
| Maple GraphQL `syrupGlobals` (spot) | collateralValue **$1,920,640,172** · loansValue **$1,300,514,362** · collateralRatio **147.68%** | 2026-08-05 | same endpoint |
| maple.finance "Maple Institutional" tile | Pool AUM **$774M**, collateral ratio **138.2%** | 2026-08-05 | https://maple.finance/ |
| rwa.xyz platform league table | **$973.9M across 2 assets** | 2026-08-05 | https://app.rwa.xyz/private-credit — counts only syrupUSDC + syrupUSDT as tokenized private credit |
| rwa.xyz syrupUSDC | **$1,066,962,332** (−20.79% / 30d), **8,214 holders** (+3.19% / 30d), NAV $1.18, price $1.1755, 7D APY 0.13%, 30D APY 4.00% | 2026-08-05 | https://app.rwa.xyz/assets/SYRUPUSDC |
| rwa.xyz syrupUSDT | **$296,124,661** (−18.46% / 30d), **2,551 holders** (+7.64% / 30d), NAV $1.14, price $1.1363, 7D APY 4.80%, 30D APY 4.32% | 2026-08-05 | https://app.rwa.xyz/assets/SYRUPUSDT |
| Maple GraphQL Syrup APY | **4.774%** (coreApy 4.774%, boostApy 0%), vs usdBenchmarkApy 3.53% | 2026-08-04 | `syrupGlobals.apyTimeSeries` |

**Why the gap.** Maple's $4.31B AUM headline **adds borrower-posted collateral to loans outstanding**. The $1.90B of collateral secures the $1.54B of loans; counting both roughly doubles the number. Lender capital actually at work is closer to loans outstanding (~$1.5–1.9B) plus idle pool assets. DefiLlama's $2.27B sits between the two because it counts custodied collateral and staking but books the $1.83B of loans as "borrowed" rather than TVL. rwa.xyz's $973.9M is the narrowest cut: syrupUSDC + syrupUSDT only, at token NAV.

**Internal inconsistency in rwa.xyz, flagged:** its own asset pages give syrupUSDC $1,066,962,332 + syrupUSDT $296,124,661 = **$1,363,086,993**, which **exceeds the $973.9M** its platform league table shows for "Maple" on the same day (2026-08-05).

**ATH (DefiLlama API):** Maple ATH **$3,246,043,767 on 2025-10-30**; today **−30.13%**. Series begins 2021-05-20 at $2,006,326. Maple RWA sub-protocol ATH $45,243,305 on 2025-01-26, now $0 (−100%).

**Maple's own reported H1 2026 figures** (Q2 2026 Ecosystem Update, published 2026-07-08, call held that day; https://maple.finance/insights/maple-q2-2026-ecosystem-update): AUM **$4.6B** (+81% YoY); YTD originations **$5.4B**; loans outstanding all-time high **$1.9B** (+123% YoY); Q2 revenue **$4.4M** (+47% YoY); **ARR $17.5M**; deposits **$2.2B** with **$1.03B net inflows**; syrupUSD outyielded major peers by 110bps; the broader DeFi lending market contracted 31% over the same period while Maple grew ~22%. Note AUM has since fallen from $4.6B (H1 close) to $4.31B (2026-08-05), and both syrupUSDC and syrupUSDT are down ~18–21% over the trailing 30 days.

#### What a user can do

**Lender (Syrup):** connect wallet, deposit USDC/USDT/USDG, receive syrupUSD* (ERC-4626, price-accruing); hold on any of nine chains; bridge via CCIP; exit through the FIFO withdrawal queue or instantly by swapping on Uniswap / Balancer / Aerodrome / dYdX; claim partner incentives via Merkl; supply syrupUSDC as collateral on Morpho, Spark, Pendle and ether.fi vaults; access the same yield inside Robinhood Earn.
**Lender (Institutional):** complete KYC onto the Global Allowlist, choose a pool (Blue Chip Secured, High Yield Secured, Cash Management), monitor the borrower's live portfolio and collateral on the Lender Dashboard, download monthly interest statements, request withdrawal.
**Borrower:** onboard through the Borrower Hub (email login, multi-user, multi-entity), view Loan Health / Interest Due / Loan State, accept a new loan, pay interest, accept a refinance, repay a loan, cure a margin call.
**Token holder:** stake SYRUP → stSYRUP (ERC-4626 revenue-distribution token; rewards sunset by MIP-019, unstake any time with no lock-up or penalty); vote on Snapshot (7-day window, quorum-gated) with SYRUP or stSYRUP; monitor the live **Transparency Dashboard** at maple.finance/transparency (financials, buybacks, SSF balances, revenue distribution).
**Developer:** Maple SDK; GraphQL at `https://api.maple.finance/v2/graphql` (Sepolia at `sepolia.api.maple.finance/v2/graphql`); Pyth and Chainlink oracles for syrupUSDC/USDC and syrupUSDT/USDT; Chainlink Data Streams; a Maple Docs MCP server.

#### Fee model and actual revenue

Three fee categories, each split between the **Pool Delegate** and the **MapleTreasury** (naming convention `actorCategoryType`):

1. **Origination fees** (fixed-term loans only) — charged at funding and refinance, deducted from the borrower's drawable principal. `delegateOriginationFee` is a nominal amount set per loan; `platformOriginationFee = platformOriginationFeeRate × principal × (loanTermLength / 1 year)`, with the rate Governor-settable per pool.
2. **Service fees** — paid by the borrower on each payment, added on top of gross interest. Fixed-term: `delegateServiceFee` nominal + `platformServiceFee = platformServiceFeeRate × principal × (paymentInterval / 1 year)`. Open-term: both are annualised rates scaled by 1e6.
3. **Management fees** — a share of gross interest, skimmed after interest lands in the pool: `managementFee = grossInterest × managementFeeRate`. The remainder (net interest) goes to LPs.

Plus a **DeFi strategy performance fee**: `strategyFee = yieldAccrued × strategyFeeRate / 1e6`, snapshot-based, rate set per strategy by protocol admins and changeable at any time, paid to the Maple Treasury.

**Headline product fees to the end user are zero:** syrupUSDC and syrupUSDT both show 0% management, 0% performance, 0% subscription, 0% redemption (rwa.xyz, 2026-08-05). The take is embedded in the spread between what borrowers pay and what LPs receive.

**Actual measured revenue:**
- DefiLlama (https://api.llama.fi/summary/fees/maple, 2026-08-05): fees 24h **$566,514** · 7d **$2,765,144** · 30d **$9,764,060** · all-time **$145,007,280**. Protocol revenue 24h **$61,262** · 30d **$1,132,036** · all-time **$17,754,113**. Holders' revenue 24h **$15,316** · 30d **$283,010** · all-time **$2,641,317**.
- Maple's own: Q2 2026 revenue **$4.4M**; **ARR $17.5M** (2026-07-08).
- **25% of ongoing protocol revenue** is allocated to the Syrup Strategic Fund (SSF) for SYRUP buybacks and DAO balance sheet, per MIP-019. **MIP-021** (to governance 2026-07-13) replaces discretionary buybacks with a rules-based buyback that scales with revenue.

#### Customers — named

**Lender-side / distribution:** Robinhood (institutional credit inside Robinhood Earn), Kraken (on-chain warehouse facility for Kraken's OTC lending — a USDC credit line collateralized by BTC and ETH, June 2026), Morpho, Spark, Pendle, ether.fi (Maple credit strategies power ether.fi DeFi vaults), Bitwise, Anchorage Digital (custody of SYRUP), BitGo, Keyrock, Elwood, Room40 (Cash Management Pool sole borrower / SPV sponsor), and — as 2022-era pool-cover depositors — Nexus Mutual and Sherlock.
**Borrower-side:** current borrowers are not publicly enumerated. Maple is itself a *borrower* in Cantor Fitzgerald's $2B Bitcoin-backed lending programme (Maple and FalconX were the first clients; custody via Anchorage and Copper). Reported borrowing cost on Maple's institutional book is ~6% annualised, and Maple is described as the second-largest global lender against Bitcoin behind Figure (https://genfinity.io/2026/06/04/maple-finance-institutional-credit-on-chain-fee-compression/, 2026-06-04). The Borrower Hub onboarded its first **300 users** in H1 2026.
**Historic borrowers (2021–22 uncollateralized era):** Alameda Research (largest borrower at **$116M** drawn, also a depositor of **$89.17M**, net **$26.37M**), Orthogonal Trading, Auros Global, Babel Finance, Celsius, Amber Group, Wintermute, Framework Labs. Pool Delegates included M11 Credit (a sister company of VC firm Maven 11), Orthogonal Credit, Alameda Research and Celsius.
**Holder base:** syrupUSDC 8,214 holders; syrupUSDT 2,551 holders (2026-08-05) — broad retail-plus-institution, unlike Centrifuge's 30–37.

#### Default history — exhaustive

**1. Babel Finance — July 2022 — Maple's first default.**
Babel Finance defaulted on a **$10,000,000** loan from **Orthogonal Credit's** pool. Creditors booked a **$7.9 million loss**. Because the pool was large at the time, this was only a **3.8% haircut** to LPs. Sources: https://www.coindesk.com/markets/2022/12/12/maple-finances-54m-of-sour-debt-shows-risks-of-crypto-lending-without-collateral, https://medium.com/@orthogonal_trading/confidently-moving-forward-from-babel-loan-liquidation-56b8bd1b7fa4

**2. Auros Global — 2022-11-30 missed payment → 2022-12-20 impairment → 2023-02-15 restructuring → 100% repaid.**
- **2022-11-30:** Auros missed a payment on a **2,400 wETH (~$3.0M)** loan from M11 Credit's wETH pool, attributed to "a short-term liquidity issue as a result of the FTX insolvency."
- Total exposure at the November 2022 restructuring: **7,500,000 USDC and 8,400 wETH** (~$10.7M at then-prices) across M11 Credit pools — **~$18 million distressed** in aggregate.
- **2022-12-20:** M11 Credit **impaired all Auros loans** to protect remaining LPs.
- **2023-02-15:** Auros reached a restructuring with M11 Credit; **55% of outstanding debt repaid** at that point.
- **Final outcome: Auros repaid 100%** of funds to the M11 Credit pools on Maple.
- Sources: https://www.coindesk.com/business/2023/02/15/crypto-trading-firm-auros-global-restructures-18m-in-debt-on-maple-finance, https://medium.com/@M11credit/auros-global-repaid-100-of-funds-to-m11-credit-pools-on-maple-a5509cc1911e, https://medium.com/@M11credit/update-on-auros-100-repayment-of-funds-to-m11-credit-pools-on-maple-expected-over-time-6ec7451f4dc6, https://blockworks.com/news/maple-finances-m11-pool-investors-can-expect-full-debt-repayment

**3. Orthogonal Trading — 2022-12-05 — $36 million across eight loans. The defining event.**
- **Eight loans totalling $36,000,000** defaulted, representing **~30% of all active loans on the entire protocol**.
- Breakdown: **~$31 million in the M11 USDC pool** — a roughly **80% hit** to remaining LPs in that pool — and **~$5 million in the M11 wETH pool** — a **17% hit**. Other pools unaffected.
- Cause: Orthogonal Trading's funds were trapped on bankrupt FTX. Through November 2022 Orthogonal told M11 Credit it had only **minor** FTX exposure; on **2022-12-03** it disclosed the true position and defaulted.
- Maple **severed all ties**: removed Orthogonal Trading as a borrower, removed **Orthogonal Credit** as a Pool Delegate, and shut down Orthogonal's own lending pools. Maple publicly **alleged Orthogonal misrepresented its financial position**.
- Expected recovery at the time: **at least $2.5 million**, from pool cover plus fees Orthogonal had accrued on the platform. Maple also considered seizing a further **$1.2 million** from the Orthogonal-managed pool's insurance fund.
- **Pool Cover failed structurally.** All three M11-managed pools' cover was "mostly depleted", leaving **under $2 million total** across the three troubled pools, of which **~$1.2 million** was M11 Credit's. Pool Cover was denominated in a mix of USDC and MPL, so its value collapsed alongside the token: MPL fell **35% in the week to 2022-12-09** and **50% over the fortnight**, hitting an all-time low. Fundstrat's Walter Teng called it "faulty design"; Arca's Kyle Doane noted that first-loss capital denominated in the protocol's own token "goes lower when the protocol itself is in trouble." Cover providers could also withdraw ahead of a default, depleting it further.
- Named victims: **Nexus Mutual** and **Sherlock** (which expected a **~$4M loss**), plus many retail lenders.
- Sources: https://www.theblock.co/post/192097/maple-finance-default-orthogonal-trading, https://www.coindesk.com/markets/2022/12/05/maple-finance-severs-ties-with-orthogonal-trading-alleging-it-misrepresented-financial-position, https://www.maple.finance/news/maple-severs-all-ties-with-orthogonal-trading/

**4. Aggregate 2022 damage.** As of **2022-12-12**: **$36 million defaulted + $18 million distressed = $54 million of sour debt**, equal to **66% of total outstanding across Maple's four active lending pools**. MPL fell 50% over the fortnight to an all-time low. Source: https://www.coindesk.com/markets/2022/12/12/maple-finances-54m-of-sour-debt-shows-risks-of-crypto-lending-without-collateral

**5. Alameda Research — no default.** Alameda was Maple's largest borrower at **$116 million** drawn against **$89.17 million** deposited (net $26.37M). Maple stopped lending to Alameda before the FTX collapse. Source: https://www.odaily.news/en/post/5179723

**6. Core Foundation v. Maple Finance — BTC Yield / lstBTC — 2025–2026 — ongoing.**
- **Early 2025:** Core Foundation and Maple partnered to build **lstBTC**, announced at Consensus Hong Kong in **February 2025** (partnership announcement dated 2025-02-17), with custody at **BitGo, Copper and Hex Trust**. Governed by a **24-month exclusivity clause**, confidentiality and non-compete terms. Maple's AUM was **under $500M** at partnership start and rose past **$2.8B** on the back of the product.
- **Mid-2025:** Core alleges Maple began using Core's confidential information and resources to develop a competing product, **syrupBTC**, in breach of exclusivity. Core halted lstBTC price-protection subsidies, arguing they were indirectly funding the competitor.
- Core states Maple received **over $150,000,000 of Bitcoin from lenders** through an early OTC version of the BTC Yield product, which was intended to sit in a fully segregated, bankruptcy-remote structure.
- **Maple declared impairments on millions of dollars of that lender Bitcoin.** Core publicly disputed this, arguing the BTC should have been protected by the segregated custody structure. Maple's BTC Yield had been marketed as having "no counterparty risk." **Exact impairment amount: UNVERIFIED.**
- **2025-09-26:** Justice **Jalil Asif KC** of the **Grand Court of the Cayman Islands** granted an injunction (judgment published **2025-10-30**) barring Maple from launching syrupBTC, from using Core's confidential information, and from trading CORE tokens without written consent, pending arbitration. The court found a "serious issue to be tried" and held damages alone insufficient given the head start Maple would gain.
- Core issued notices of termination of the underlying agreements. Core's statement: "We honored every put expiry for months, paying out millions, until Maple's alleged material breaches… We had understood that the Bitcoin was held with reputable custodians."
- **Maple denies all allegations**, states the dispute is "strictly limited to the pilot program conducted in partnership with Core Foundation for BTC Yield", that there is "no impact to our broader business operations", and that it will pursue remedies against Core.
- Market impact: Maple's TVL fell **$107 million** following the announcement.
- Sources: https://financefeeds.com/core-foundation-maple-btc-yield-injunction/, https://www.okx.com/en-us/learn/maple-finance-core-bitcoin-yield-dispute, https://www.ccn.com/news/crypto/core-vs-maple-finance-bitcoin-yield-dispute/

**7. October 10, 2025 liquidation event — no losses.** During the largest liquidation event in crypto history (>$19B unwound market-wide), Maple reported **zero losses and zero liquidations**. Nine margin calls issued, **all cured within 3 hours**, only three of them BTC-backed. **$67 million** of lender redemptions processed instantly through the weekend. Collateral entered the event above **150%**, ~**84% in BTC**. syrupUSDC bottomed at **136%** overcollateralized (156% at time of writing); syrupUSDT bottomed at **140%** (148%). Deposits returned to all-time highs within 48 hours; borrowers proactively swapped altcoin collateral into BTC. Source: https://maple.finance/insights/maple-performance

**Structural lesson.** 2022 losses were confined to the pools that funded the bad loans because each pool is a separate smart contract with no co-mingling — Maple contrasts this explicitly with FTX/Alameda. Maple's docs still state: "Although certain borrowers on the Maple platform experienced credit events in the aftermath of 2022, Maple's infrastructure consistently performed as designed and any losses were confined to their respective pools." The business response was to abandon uncollateralized lending entirely.

#### Composability

**Hybrid — walled at the institutional layer, open at the Syrup layer.**
- Institutional pools are hard-walled: `PoolPermissionManager` plus Global Allowlist, and LP-token transfers **revert** to non-allowlisted addresses. Not composable.
- syrupUSDC / syrupUSDT / syrupUSDG are freely transferable ERC-4626 tokens once minted (jurisdictional gating applies at *deposit*, via the SyrupRouter signature, not at transfer). Live on Uniswap, Balancer, Aerodrome and dYdX; integrated as collateral/liquidity on **Morpho, Spark, Pendle, ether.fi**; distributed across **nine chains** via Chainlink CCIP; priced by **Pyth** and **Chainlink** oracles plus Chainlink Data Streams; surfaced inside **Robinhood Earn**. This is the deepest composability surface of the five protocols here.
- Contracts adopt ERC-20, ERC-1967, ERC-2612 and ERC-4626 explicitly for composability.

#### The token: SYRUP (formerly MPL)

| | Value | Source / date |
|---|---|---|
| Price | **$0.15563** | CoinGecko `/coins/syrup`, 2026-08-05 |
| Market cap | **$193,758,041** | same |
| FDV | **$193,758,041** (effectively fully circulating) | same |
| Circulating / total supply | 1,167,185,889.55 / 1,244,677,492.51 | same |
| ATH | **$0.653229 on 2025-06-25** | same |
| % from ATH | **−76.18%** | same |
| ATL | $0.085229 on 2025-04-06 | same |
| Contracts | SYRUP `0x643C4E15d7d62Ad0aBeC4a9BD4b001aA3Ef52d66` · stSYRUP `0xc7E8b36E0766D9B04c93De68A9D47dD11f260B45` | https://docs.maple.finance/ |

**What it does.** Governance token for both Maple Institutional and Syrup. Both SYRUP and stSYRUP vote (MIP-019). Snapshot votes at `snapshot.org/#/maple.eth`, 7-day window, quorum-gated. **25% of protocol revenue** funds SSF buybacks; **MIP-021** (July 2026) makes buybacks rules-based and revenue-scaled. **Staking rewards were sunset by MIP-019** — stSYRUP still exists as an ERC-4626 revenue-distribution token (built on Maple's Revenue Distribution Token) and can be unstaked at any time with no lock-up or penalty, but emissions-based yield is gone. During the initial 90-day launch, 5,000,000 SYRUP were distributed linearly (~9% APY at 25% of supply staked). The **Drips** rewards programme was phased out; the final claim window (Season 12, Q4 2025) ran 2026-01-18 to 2026-02-18, with unclaimed rewards returning to the treasury.

**MPL → SYRUP migration.** MIP-009 (2023) created SYRUP; **MIP-010** set a one-time **1 MPL = 100 SYRUP** conversion with no dilution; **MIP-011** closed the programme on **2025-04-30**; **MIP-017** granted a final 48-hour extension from **2025-05-19 14:00 UTC to 2025-05-21 14:00 UTC**, after which the converter was **permanently disabled**. All unconverted MPL was deemed unclaimed and an equivalent SYRUP amount was minted to the **Syrup Strategic Fund**. Supply build: 1,000,000,000 new SYRUP + 100,000,000 (initial 10% inflation) + 54,930,000 (inflation to 2024-10-01); projected total **1,267,875,000 by September 2026**. **MPL and xMPL now carry no governance rights, no staking utility, and accrue no protocol value.**

**Discrepancy flag — the "maple" token in the baseline brief.** The baseline listed "maple $0.599581 / $6.00M mcap." On 2026-08-05 CoinGecko returns `{"error":"coin not found"}` for `/coins/maple`, `/coins/maple-finance` and for the MPL contract `0x33349b282065b0284d756f0577fb39c158f935e6`; a CoinGecko search for "maple" returns only **SYRUP**. MPL appears to be delisted from CoinGecko. The $0.5996 figure could not be reproduced and is **UNVERIFIED**. Note also that at the 1:100 conversion ratio one MPL is economically equivalent to ~$15.56 of SYRUP, so $0.5996 is inconsistent with MPL on any basis and most likely refers to a different asset.

---

### Goldfinch

#### What it actually is

Goldfinch is a dead protocol in managed run-off. It launched in 2021 as a decentralized credit protocol whose thesis was that borrowers could prove creditworthiness through "trust through consensus" — the collective staking behaviour of other participants — rather than through crypto collateral, with loans instead collateralized off-chain in the borrower's home jurisdiction. Capital flowed from retail USDC depositors, through a junior tranche ("Backers") and an automatically-levered senior tranche ("Senior Pool"), to off-chain lending businesses in emerging markets, which converted USDC to local fiat and on-lent to end-borrowers. After a run of borrower defaults and failed restructurings, **Warbler Labs (Mike Sall and Blake West, both ex-Coinbase) posted GIP-87 on 2026-06-12** proposing to wind down the successor product Goldfinch Prime and move the protocol into "maintenance mode" solely to collect legacy borrower payments. The Snapshot vote opened 2026-06-20 and closed 2026-06-23 with **1,052,820 GFI cast, 100% YES**, against a 250,000 GFI quorum. Recovery horizon: "two or more years." Sources: https://gov.goldfinch.finance/t/gip-87-maintenance-mode-of-goldfinch-operations-and-wind-down-goldfinch-prime/2202, https://thedefiant.io/news/defi/goldfinch-finance-winds-down-depositors-report-50m-defaults

Blake West, 2026-06-14, in Discord: *"There is no 'good time' to shut down. It's been 6 years since we started Goldfinch. We tried a lot of things. It's pretty clear that normal crypto investors don't really want private credit. And please, can we stop with the accusations of scam or fraud? It's just nonsense."*

#### Asset classes

**Goldfinch V1 (2021–2024) — emerging-market credit, the thing that broke.** Borrowers spanned **18 countries**. Concretely:
- **Motorcycle-taxi asset finance** — Tugende Kenya
- **Fintech / neobank debt funds in Africa, Latin America and Southeast Asia** — Cauris Fund 1–4, Almavest Baskets 1–7, Divibank, Addem Capital, Lend East
- **Payroll-advance lending in Nigeria**
- **Consumer and SME lending across the Global South**
- **Carbon-reduction project finance** (via Almavest)
- **Impact Water** — clean-water systems for schools
- **US credit fund exposure** — Stratos, which on-lent to real-estate tech company REZI and blockchain project POKT
By mid-2022, over **$100 million** deployed to over **200,000 end-borrowers**.

**Goldfinch Prime (2025–2026) — institutional private credit, the pivot that failed to gain traction.** A single diversified portfolio of over **1,000 loans** sourced from non-traded **Business Development Companies (BDCs)** run by major private-credit managers: **Ares** (e.g. the Ares Strategic Income Fund), **Apollo**, **Golub** and others collectively managing over $1T. Investors held **contingent payment notes issued by Heron entities**, backed by equity interests in those third-party BDCs. Heron collected monthly/quarterly cash dividends from the BDCs and paid income out on-chain. Sources: https://docs.goldfinch.finance/ (Goldfinch Prime Introduction and FAQ)

#### Mechanics

**Origination (V1).** A borrower is approved by **Auditors** (a GFI-staked human check — note: the Auditor role was documented but *never went live*), then proposes a **Borrower Pool** smart contract carrying its own terms: interest rate, repayment schedule, tenor. **Backers** conduct due diligence over roughly a week — dataroom, NDA, live video Q&A — then fund the **junior tranche**. The **Senior Pool** then automatically levers the pool, supplying the **senior tranche**.

**Tranching and waterfall.** Junior + senior = 100% of a Borrower Pool.
- **Backers** = junior = **first-loss capital**, receive a **PoolToken NFT** tracking supplied and redeemed amounts (NFT rather than fungible token specifically so no Backer can redeem more than their pro-rata share of repayments received so far).
- **Senior Pool** = senior = **second-loss capital**, funded by Liquidity Providers who receive **FIDU** (ERC-20), redeemable for USDC at Senior Pool NAV minus a **0.5% withdrawal fee**.
- Every borrower repayment is applied **first** to interest and principal owed to the senior tranche, **then** to the junior tranche, **then** to the pool originator's fee.

**Leverage Model.** Senior Pool allocation `A = S × D × L`, where `S` is total Backer capital, `D` is a distribution adjustment on [0,1] based on the **Herfindahl-Hirschman Index** (`D = 1 − Σ sₙ²`) so no single Backer dominates, and `L` scales linearly with the number of Backers `b` from `B_min` to `B_max` up to `L_max`. **The automated Leverage Model was never live** — the docs state it was only in the community-approved roadmap. A typical realised ratio was ~3–4×: the Almavest August 2021 pool drew $540,826 from 72 Backers and $1,622,478 from the Senior Pool (3.0×) for a $2,163,304 raise, funded in 30 minutes.

**Yield split.** With nominal rate `iₙ`, protocol reserve `p = 10%` and junior reallocation `j = 20%`: senior receives `iₙ × (1 − p − j)` = 70% of nominal; Backers receive `iₙ × (1 − p + r×j)`. Worked example from the docs: a 15% pool at 4.0× leverage — Senior Pool earns 10.5%, Backers 25.5%, protocol reserve takes $15K of $150K interest.

**Custody.** None on-chain. There is no on-chain collateral at all. Borrowers drew USDC, wired it to a crypto business account, converted to local fiat, and deployed off-chain. Collateral (where it existed) was held off-chain in each borrower's jurisdiction under bilateral legal agreements between Backers and the borrower — a structure the docs describe as "not explicitly supported by the protocol." **This is the structural reason the losses were unrecoverable.**

**Default waterfall (V1).**
1. Borrower misses a monthly interest payment or breaches an off-chain covenant.
2. **Off-chain: 3–7 day grace period** (negotiated per pool). **On-chain: 45-day grace period** before the loan is marked in default.
3. After **45 days** the loan enters default status on-chain, and the default interest rate applies. For **Senior Pool** investors the loan value is written down **linearly over 120 days**, reversible if repayments resume. For **Backers** no write-down mechanic is needed — the waterfall already handles it. Partial payments go senior first, then junior.
4. If remediation fails, investors pursue **off-chain legal recourse** in the borrower's jurisdiction against whatever off-chain overcollateralization exists.

**Redemption.** Senior Pool LPs submit a **Withdrawal Request** with FIDU; requests are fulfilled **every two weeks**. If the Senior Pool lacks USDC because it is out on loan, available USDC is distributed **pro-rata** across all requesters — which is exactly what happened, permanently. The depositor who publicised the wind-down deposited in September 2021, added capital twice in 2022, **requested withdrawal in August 2023, and had recovered only 30% of principal by June 2026**, estimating a further 10% might return over one to two years.

**Goldfinch Prime mechanics.** Quarterly, best-effort redemption; **no lockup period**; no redemption penalty. Goal is to process withdrawals within one quarter, explicitly not guaranteed — an underlying BDC suspending redemptions delays it.

**SPV structure and jurisdiction.** V1 used per-borrower off-chain facility agreements: a revolving credit facility with facility tranches, a Facility Agent and a Security Agent, a defined Lender of Record, currency-denomination and tax gross-up clauses. **Goldfinch does not publish a single consolidated SPV jurisdiction** — structures varied by borrower and are **UNVERIFIED** per pool. Goldfinch Prime routed through **Heron entities** issuing contingent payment notes; Heron's domicile is **UNVERIFIED** from the documentation available. The Goldfinch Foundation and the DAO treasury sit above the protocol; GIP-87 creates a **new U.S. trust entity** with **Ted Gavin**, Goldfinch's Chief Restructuring Officer, as trustee, to which recovery rights, claims, causes of action, records and the remaining legal-reserve budget are transferred.

**What the token legally represents.**
- **FIDU** — an ERC-20 claim on the net asset value of the Senior Pool. Not a note, not equity; a pro-rata beneficial interest in a pool of unsecured senior tranche positions.
- **Backer PoolToken NFT** — a non-fungible record of a specific junior-tranche position in a specific Borrower Pool, tracking supplied and redeemed amounts.
- **Goldfinch Prime position** — a **contingent payment note issued by a Heron entity**, backed by equity interests in third-party institutional private credit funds. Two layers of indirection from the underlying loans.
- **GFI** — governance token. No claim on assets.

#### Compliance / identity

- **Unique Identity (UID)** — a **non-transferable ERC-1155 NFT** representing on-chain KYC, KYB and/or US accreditation verification, built by Warbler Labs, with no PII stored on-chain. Every Backer, Borrower and Auditor required a UID; UID is also the sybil-resistance mechanism for quadratic governance voting. Verification provider: **Persona**.
- **Goldfinch Prime eligibility:** anyone passing KYC who is not from an unsupported country. **Unsupported: Cuba, North Korea, Iran, Sudan, Syria, Ukraine, Russia, the United Kingdom, and the United States.** Explicitly a non-US product.
- **Token standards:** ERC-20 (GFI, FIDU), **ERC-721** (Backer PoolToken NFTs), **ERC-1155** (UID), built on OpenZeppelin presets. Notably **no ERC-1404, no ERC-3643, no ERC-4626** — Goldfinch predates the RWA token-standard convergence.
- **Governance:** community DAO; Snapshot at `snapshot.org/#/goldfinch.eth` using **quadratic voting** gated by UID; execution by a **6-of-10 Governance Council multisig** whose members included borrower principals (Gautam Ivatury of Almavest, Alexandre Liege of Cauris) alongside Warbler Labs founders — i.e. borrowers sat on the body that executed protocol governance.

#### Chains

- **Goldfinch V1: Ethereum only.** DefiLlama lists `chains: ["Ethereum"]` (https://api.llama.fi/protocol/goldfinch, 2026-08-05).
- **Goldfinch Prime: Base** (USDC on Base is the stated rail), and per The Defiant it launched "across three chains" with partnerships with **Plume** and **R2**. Prime is being shut down and all Prime investors fully redeemed under GIP-87.

#### TVL

| Source | Figure | Date |
|---|---|---|
| DefiLlama TVL | **$1,838,244.72** | 2026-08-05 (https://api.llama.fi/protocol/goldfinch) |
| DefiLlama "borrowed" | **$0** | 2026-08-05 — see the note below |
| DefiLlama TVL, category | RWA Lending, Ethereum only | 2026-08-05 |
| **ATH TVL** | **$53,474,594 on 2022-02-21** | DefiLlama API |
| **% from ATH** | **−96.56%** | 2026-08-05 |
| Series start | 2021-08-26 at $14,796,495 | DefiLlama API |
| Peak "borrowed" | **$103,824,859 on 2022-06-24** | DefiLlama API |

**Critical data note — the $56M that vanished from the chart.** DefiLlama's "borrowed" series for Goldfinch sat at **$56,148,908 on 2026-06-24** and dropped to **$0 on 2026-06-25** — one day after the GIP-87 Snapshot vote closed (2026-06-23) — and has stayed at $0 through 2026-08-05. Monthly readings for 2026: Jan 1 $57,182,007 · Feb 1 $57,167,747 · Mar 1 $57,184,968 · Apr 1 $57,168,686 · May 1 $56,669,867 · Jun 1 $56,135,854 · **Jul 1 $0**. Given GIP-87's stated "two or more years" recovery horizon, **this is an accounting/adaptor change on DefiLlama, not $56M of repayments.** The loans are still outstanding. Anyone reading Goldfinch's DefiLlama page today sees a $1.84M protocol with no borrowings; the real position is a $1.84M residual pool against roughly $54M of non-performing principal.

#### What a user can do (now)

Almost nothing new. Under GIP-87: Prime investors are **fully redeemed** and the Prime app is shuttered; the legacy Goldfinch app at app.goldfinch.finance stays up for at least **six months after the final expected legacy borrower payment**, so users can view pool status and claim whatever repayments trickle in. No new protocol development, no new features, no new pools, no marketing. Warbler Labs receives a **fixed $150,000 USDC** ($100,000 new budget + $50,000 repurposed) for wind-down services and app maintenance "over the next two or more years." Community-management and market-making budgets remain funded through **August 2027**.

Historically a user could: mint a UID; supply USDC to the Senior Pool for FIDU; back individual Borrower Pools for a PoolToken NFT; participate in Callable Deals; stake FIDU-USDC Curve LP positions; earn Senior Pool liquidity-mining GFI; join a Membership Vault (capital + GFI) for Member Rewards; stake GFI on Backers; buy Nexus Mutual cover on the protocol; vote quadratically on Snapshot; access token-gated Discord and password-gated borrower datarooms.

#### Fee model and actual revenue

- **Protocol reserve: 10% of nominal interest** on every Borrower Pool.
- **Junior reallocation: 20%** of the Senior Pool's nominal interest is redirected to Backers as compensation for underwriting and first-loss.
- **Senior Pool withdrawal fee: 0.5%**, charged on FIDU redemption.
- **Origination fee:** a percentage *of the interest*, paid to whoever originated the pool, and structurally **subordinated to everything else** — it sits in the most junior position, paid only after the Senior Pool and Backers are made whole. Worked example from the docs: a $1M pool at 15% with a 10% origination fee pays $12.5K monthly interest of which the originator gets $1.25K.
- **Goldfinch Prime:** **0.5% annual management fee** to the Manager (Heron), taken before on-chain distribution, plus **0.5% withdrawal fee** to the Goldfinch Protocol, charged on-chain at withdrawal. No other fees.

**Actual measured revenue (DefiLlama, https://api.llama.fi/summary/fees/goldfinch, 2026-08-05):**
- Fees: 24h **$96.76** · 7d **$690.67** · 30d **$1,905.67** · **all-time $32,762,790.67**
- Revenue: 24h **$96.76** · 30d **$1,905.67** · **all-time $3,895,533.67**

The protocol generated $32.8M of lifetime fees and now runs at **under $100 a day**.

**Warbler Labs' own capital contributions during the unwind** (per Blake West, June 2026): **$7 million** of Warbler's own money spent to repay lenders; **over $1 million** of revenue returned toward repayments; **over $2 million** of GFI sold from the treasury for the same purpose.

#### Customers — named

**Borrowers (V1):** Tugende Kenya (motorcycle-taxi finance), Stratos (US credit fund; on-lent to REZI and POKT), Lend East (Singapore), Addem Capital, Cauris (Cauris Fund 1–4 plus a standalone pool; CEO Alexandre Liege), Almavest (Baskets 1–7; Managing Partner Gautam Ivatury), Divibank, Greenway (via Almavest), Impact Water, plus fintechs across Nigeria, Kenya and Southeast Asia. Lifetime: **~$113.3 million originated across 24 pools** (Cointelegraph Markets & Research, June 2026).
**Prime asset managers:** Ares (Ares Strategic Income Fund), Apollo, Golub, via non-traded BDCs, intermediated by Heron Finance.
**Investors:** a16z led a **$25 million round in January 2022**; **Coinbase Ventures, SV Angel, BlockTower**, and hedge-fund manager **Bill Ackman** also backed it. Total raised from 60+ early supporters: **$37 million** (21.6% of GFI supply).
**Retail:** 5,157 liquidity providers as of the December 2021 snapshot; 10,182 non-US Flight Academy participants.
**Service providers:** Persona (KYC), Nexus Mutual (cover), Ted Gavin (Chief Restructuring Officer, now trustee of the wind-down trust).

#### Default history — exhaustive

**Aggregate.** Approximately **$100 million** of loans originated through V1 (GIP-87's own figure); **~$113.3 million across 24 pools** over the protocol's life (Cointelegraph Research). **Cumulative losses passed $18 million** across three borrowers alone. As of June 2026: **8 remaining pools, $53.82 million of outstanding principal, and zero performing on original terms.**

**Pool-level status, June 2026** (Cointelegraph Markets & Research, https://x.com/CointelegraphMT/status/2070462265128825004):

| Status | Pool | Outstanding |
|---|---|---|
| **Outright default** | Addem Capital | **$8,000,000** |
| **Outright default** | Lend East | **$7,450,000** |
| **Restructuring** | Almavest Basket 4, Basket 5, Basket 6, Basket 7, Cauris Fund 2, standalone Cauris pool (6 pools) | **$38,370,000 combined** |
| | **Total** | **$53,820,000** |

**Individual credit events, chronological:**

**1. Tugende Kenya — loan October 2021, covenant breach discovered ~2023.** Goldfinch lent **$5,000,000** to Tugende Kenya, a motorcycle-taxi financier. Goldfinch subsequently discovered the borrower had **quietly funnelled $1,900,000 to its struggling Ugandan parent company in breach of the loan terms**. The facility was written down; a restructuring later clawed part of it back. Tugende later went insolvent after violating loan terms. GIP-41 appointed Warbler Labs to act on behalf of the Goldfinch community in resolving the covenant breach. Sources: https://gov.goldfinch.finance/t/gip-41-appoint-warbler-labs-to-act-on-behalf-of-the-goldfinch-community-in-the-resolution-of-tugende-kenya-s-covenant-breach/1566, https://gov.goldfinch.finance/t/update-on-the-tugende-kenya-facility/1809

**2. Stratos — $20,000,000 facility, ~$7,000,000 impaired.** Stratos was a US-based credit fund. Write-downs occurred on **two of three positions**, including real-estate technology company **REZI** and blockchain project **POKT**. Roughly **$7 million impaired**; reported elsewhere as **written to zero**. Sources: https://gov.goldfinch.finance/t/update-on-stratos-pool/1865, https://protos.com/goldfinch-africa-lending-dream-ends-in-defaults-and-99-8-token-crash/

**3. Lend East — April 2024 partial repayment, then default.** Singapore-based. Goldfinch's loan was **$10,150,000**. Lend East **repaid only $4,250,000 in April 2024** and **defaulted on the remainder (~$5.9M)**. As of June 2026 the Lend East pool is in **outright default with $7,450,000 outstanding** (the higher figure reflects accrued interest and default interest). Sources: https://gov.goldfinch.finance/t/update-on-lend-east-pool/1957, https://protos.com/goldfinch-africa-lending-dream-ends-in-defaults-and-99-8-token-crash/

**4. Addem Capital — outright default, $8,000,000** outstanding as of June 2026 (Cointelegraph Research).

**5. Almavest Baskets 4, 5, 6, 7 and Cauris Fund 2 + standalone Cauris — all in restructuring**, $38,370,000 combined as of June 2026 (Cointelegraph Research). Cauris was marketed as African fintech exposure — "Goldfinch's capital would fund fintechs across the continent to expand financial inclusion for tens of millions of disenfranchised borrowers."

**6. Smart-contract exploit — 2025-12-02 — $330,000 USDC stolen.** Anonymous attackers exploited a **five-year-old test contract** (`0x0689aa2234d06Ac0d04cdac874331d287aFA4B43`) deployed in September 2020, before Goldfinch's audits or public launch. The vulnerability had been fixed before public release but the old test contract was never patched. Because the contract was empty, an attacker could make a **false loan repayment** on behalf of a victim's address and collect the "interest," draining up to the victim's outstanding USDC `allowance` — which was set to unlimited by default, standard practice at the time. Warbler upgraded the contract to the zero address to neutralise it. **GIP-85** (posted 2025-12-06) proposed reimbursing **$250,000 (about 75% of total damages)** from the remaining bug-bounty budget (~$400,000 of an original $500,000). Flagged by PeckShield. Sources: https://gov.goldfinch.finance/t/gip-85-goldfinch-hack-response/2183, https://x.com/peckshieldalert/status/1995775873472151643

**Depositor-reported losses.** A large depositor stated on 2026-06-19: *"These idiots mismanaged over $50 million of our money. Out of eight borrowers — two are in default and six in restructuring. Basically money is gone."* Depositors have reported **~70% effective losses** against protocol figures of ~20%. Recovery reported at **30% of principal** after nearly three years, with maybe 10% more expected over one to two years. Sources: https://x.com/edwardmorra_btc/status/2068009385901670479, https://thedefiant.io/news/defi/goldfinch-finance-winds-down-depositors-report-50m-defaults

**The diagnosis, from outside.** Ramneek Ahluwalia, formerly of Cross River Bank, wrote in October 2023: *"Goldfinch takes the worst of FinTech lending and puts it on chain. Just b/c something is on chain doesn't make the underlying activity (lending) less risky."* And in June 2026: the protocol was *"making loans against motorcycle collateral in countries with low governance and no credit bureaus"* with a team that had *"impressive resumes but no actual lending experience"* — *"imagine making a loan against collateral where the borrower can literally flee."*

#### Composability

**Walled garden, and now a closed one.** Every participant class required a non-transferable **UID NFT**. FIDU is a transferable ERC-20 and there was a FIDU-USDC Curve pool with a staking programme, which is the only meaningful external integration Goldfinch ever achieved. Backer positions are ERC-721 NFTs — transferable in principle, but illiquid in practice. UID itself was designed to be "freely usable by any other protocol," an ambition that never materialised at scale. There is no ERC-4626 vault token, no lending-market listing, no cross-chain deployment of the V1 book. Goldfinch Prime added Base plus Plume and R2 partnerships but is being shut down.

#### The token: GFI

| | Value | Source / date |
|---|---|---|
| Price | **$0.03110913** | CoinGecko `/coins/goldfinch`, 2026-08-05 |
| Market cap | **$2,912,522** | same |
| FDV | **$3,561,793** | same |
| Circulating / total / max supply | 93,452,823.62 / 114,285,714 / 114,285,714 | same |
| **ATH** | **$32.94 on 2022-01-11** | same |
| **% from ATH** | **−99.906%** | same |
| ATL | **$0.02910554 on 2026-08-01** — four days before this snapshot | same |
| Peak market cap | **over $390 million** as recently as April 2024 | https://protos.com/goldfinch-africa-lending-dream-ends-in-defaults-and-99-8-token-crash/ |

**What it does.** Governance voting (quadratic, UID-gated, on Snapshot), Auditor staking and vote rewards (never live), community grants, staking on Backers (never live), protocol incentives, and deposit into a Membership Vault for Member Rewards. No fee accrual, no buyback, no revenue share. **Supply cap 114,285,714, no inflation.** Allocations: Early and Future Team 28.4% (4–6 year unlocks), Early Supporters 21.6% (60+ backers who invested $37M, 3-year unlocks), Liquidity Providers 16.2%, Community Treasury 14.8%, Backers 8.0%, Warbler Labs 4.4%, Auditors 3.0% (for a system never launched), Borrowers 3.0% (for a system never launched), Contributors 0.65%.

**Note on the collapse.** GFI has fallen **99.906%** from ATH and market cap from **>$390M (April 2024)** to **$2.91M**, a destruction of over **$387 million** of token value on top of the credit losses. It printed a new all-time low on **2026-08-01**, i.e. the token is still making new lows *after* the wind-down vote.

**Discrepancy flag:** the baseline brief listed GFI at $0.03108 / $2.90M market cap; CoinGecko returned $0.03110913 / $2,912,522 on 2026-08-05 — intraday drift on the same asset, consistent.

---

### TrueFi (now Brila Finance)

#### What it actually is

**TrueFi no longer exists under that name.** On **2026-03-05** it rebranded to **Brila Finance**, and under governance proposal **TFIP-41 — explicitly "the final TFIP under the TrueFi banner"** — the **TrueFi Foundation in the British Virgin Islands was wound down** and replaced with a **new structure of entities in Panama**, with a new token (**BRLA**) replacing TRU. Sources: https://forum.truefi.io/t/tfip-41-truefi-reconstitution-and-transition-to-brila/2883, https://docs.brila.finance/, https://www.kucoin.com/news/flash/brila-launches-treasury-system-to-convert-community-demand-into-reserves

TrueFi launched in November 2020 as the first at-scale **uncollateralized** on-chain lending protocol: TRU stakers voted to approve borrowers, DAO lending pools funded unsecured loans to crypto institutions, and staked TRU was slashable to cover defaults. It has since gone through three distinct lives — (1) 2020–22 DAO-voted unsecured lending, (2) 2022–25 a pivot to a permissioned, manager-run vault platform ("Lines of Credit", "Credit Vaults", "Asset Vaults", "Index Vaults") where third-party portfolio managers, not TRU holders, made credit decisions, and (3) 2026– Brila, a three-vertical holding structure. The lending business is now one-third of a company whose newest flagship product is an **elastic-supply rebasing token**.

Lifetime numbers, from the protocol's own documentation (2026-08-05, https://docs.brila.finance/): **"Since its launch in November 2020, BrilaRWA (formerly TrueFi) has originated more than $1.7bn in loans to >30 borrowers and paid more than $40mm in interest to protocol participants."**

**Brila's three pillars** (TFIP-41):
1. **BrilaRWA** — the legacy TrueFi vault architecture, institutional credit to vetted borrowers.
2. **Cyan** — NFT finance: NFT-backed loans and buy-now-pay-later.
3. **Elara** — treasury management. DefiLlama describes it as "a treasury management product from the Brila ecosystem [giving] treasuries, allocators, institutions, and individual investors a way to earn dollar-denominated yield on stablecoins" (category: *Treasury Manager*, `https://api.llama.fi/protocols`, 2026-08-05; TVL reported as `null`). Elara uses concentrated liquidity plus a **collateralized debt position (CDP)** module.

And separately, **Brila DAT** — launched on **HyperEVM mainnet (chain 999) on 2026-06-19** — an **elastic-supply, rebasing token targeting $1.00 that is explicitly not collateralized**. Twice daily a keeper can trigger a rebase: if the time-weighted DAT/WHYPE price × a WHYPE→USD oracle sits outside a ±5% band around $1.00, **every holder's balance changes proportionally**. Above peg, balances grow and the treasury mints and sells (diluting percentage ownership); below peg, balances shrink. DAT token: `0x9C45701620d8cE4eBd5213FAa2B4BF725fe2BD9c` (ERC-1967 proxy). Owner of token, rebaser and incentivizer at time of writing: a **deployer EOA** (`0x2f8771644015447D9b2946f580f76f9fd5C2C75D`), with transfer to a governance multisig described as "the intended launch hand-off" — i.e. **not yet done as of the docs' 2026-07-23 verification date**. LP-staking emissions run through **2026-09-18**. Source: https://docs.brila.finance/brila-dat/reference/contracts

#### Asset classes

**Historic (TrueFi 2020–22):** **uncollateralized loans to crypto-native institutions** — trading firms, market makers, hedge funds, VC firms — in USDC, TUSD, USDT and BUSD. No collateral of any kind, on-chain or off-chain. Underwriting was by TRU-stake-weighted vote.
**Middle period (2022–25):** manager-run vaults spanning both on-chain credit and off-chain RWA — fintech lending, credit funds, trade receivables. Notably **delt.ai**, a Mexican fintech, ran a long-lived facility with repayment/airdrop claim rounds documented for **Jan 2023, Jul 2023, Oct 2023, Jan 2024, Apr 2024, Nov 2024**.
**Now (Brila):** RWA credit vaults (residual), **NFT-collateralized consumer lending** (Cyan), **stablecoin treasury yield / CDP** (Elara), and an **algorithmic elastic-supply token** (Brila DAT). The private-credit business is no longer the centre of gravity.

#### Mechanics

**Legacy DAO pools (the model that broke).**
- A borrower passed **KYB** and credit review (company background, repayment history, operating and trading history, AUM, credit metrics).
- **stkTRU holders voted on each loan application** on the Stake page. Voters received TRU rewards, claimable once the borrower drew the loan and it went active — i.e. **voters were paid for approving loans and bore no direct downside beyond slashing**.
- Lenders deposited into DAO lending pools and received **LP tokens**; loans were represented by **LoanTokens**.
- **Default handling — the SAFU (Secure Asset Fund for Users).** On default: (1) up to **10% of the staked-TRU pool is slashed** and transferred to the SAFU, sized against the Defaulted Amount (principal + full expected interest); (2) all defaulted LoanTokens move from the lending pool to the SAFU; (3) if SAFU funds are insufficient it may sell TRU for the borrowed asset at its manager's discretion; (4) if still insufficient, the shortfall is quantified as an **"Uncovered Amount"** and the SAFU issues **ERC-20 "Deficiency Claim" tokens** to the affected pool, giving it a first-priority claim on arbitration recoveries; (5) recoveries buy back Deficiency Claims; **(6) any portion never repaid results in the pool's remaining Deficiency Claim tokens being burned, reducing the LP token price.** That final step is where lender losses actually land.
- Note the same structural flaw as Maple's Pool Cover: **first-loss capital denominated in the protocol's own token**, so its value collapses precisely when it is needed.
- Lenders could additionally buy **Nexus Mutual** smart-contract cover.

**Current vault architecture.**
- **Lines of Credit (ALOCs)** — single-borrower pools with an Aave/Compound-style utilization-based interest curve. Borrower sets floor/ceiling rates, kinks and a target utilization (e.g. 90%) so some instant liquidity remains. Each has a hard **`endDate` maturity**; after it, no further draws or deposits and all principal + interest is due. Interest accrues block-by-block and is **not compounded** for the borrower. Denominated in any ERC-20. Created only by a DAO-allowlisted address after a governance vote.
- **Credit Vaults** — single- or multi-tranche on-chain credit, with a **capital formation period**: lenders commit capital and, if the vault fails to meet its requirements in the window, funds are returned **with no fees**.
- **Asset Vaults** — off-chain/RWA activity represented via on-chain **Asset Reports** (attestations) rather than on-chain loans. Supports 100+ instruments in one vault at low gas, floating-rate loans referencing off-chain benchmarks (e.g. SOFR + 200) and amortizing schedules.
- **Index Vaults (beta)** — fund-of-funds allocating across Asset Vaults, Credit Vaults and Lines of Credit. Managers **cannot** disburse to themselves or lend directly to borrowers from an Index Vault.

**Tranching / waterfall (Credit Vaults).** Senior → Junior → Equity. "First, the senior tranche would get its principal plus target interest, then junior would get its principal plus target interest and then equity would get the rest… the equity tranche will absorb most of the performance-based volatility, while the junior tranche will be absorbing default losses if the total losses are going to be larger than the equity tranche." Each tranche accrues its coupon linearly (a $6mm tranche at 6% is owed $6.03mm after 30 days, $6.36mm after 365). Instruments used are **FixedInterestOnlyLoans** and **BulletLoans**.

**Who underwrites.** Originally TRU stakers by vote. Then **Archblock** (formerly TrustToken, the founding company) as underwriter — CoinDesk records that "when TrueFi originated the loan to Invictus, **Archblock was the sole underwriter of the loan**." Now: independent **Portfolio Managers**, onboarded through governance with a forum post disclosing background and plans plus an Ethereum/Arbitrum/Plume address.

**Custody.** None. There is no collateral custody in the legacy model — the loans were unsecured. Vault assets sit in the vault contracts; off-chain RWA is represented by manager attestations.

**Redemption.** Lines of Credit: withdraw from idle funds whenever liquidity exists; withdrawing raises utilization and therefore the rate. Credit Vaults: withdrawals allowed during Capital Formation with LP tokens burned 1:1 to assets under the default strategy; otherwise governed by the vault's withdraw controller and state.

**SPV structure and jurisdiction.** Old: **TrueFi Foundation, British Virgin Islands** — **wound down** under TFIP-41. New: **a structure of entities in Panama** issuing BRLA and acting as "the legal and operational steward of the ecosystem." TFIP-41 notes the governance forum stays open "for creditor-related matters, including ongoing discussions related to **Archblock** and similar legacy items" — i.e. there are unresolved creditor claims involving the founding company. Individual vault-level SPVs are set by each Portfolio Manager and are **UNVERIFIED**.

**What the token legally represents.** Vault LP tokens are pro-rata claims on a specific vault's assets. **BRLA is explicitly nothing:** per TFIP-41, *"BRLA is intended to function as a governance and coordination mechanism within the ecosystem and **does not represent any ownership interest, claim on assets, or entitlement to revenues** generated by the protocol or the Foundation."*

#### Compliance / identity

- Vaults may be **permissionless or permissioned** at the Portfolio Manager's discretion, enforced by a configurable **lender restriction / deposit strategy** (whitelist or signature). Contract-level verifiers include `allowAllLenderVerifier` for open pools.
- KYC for permissioned pools runs through **Keyring Network** (keyring.network/keyring-connect) or another provider set by the manager's policy: ID card, face, biometric and/or document verification, plus proof of address (utility bill, bank statement).
- Some pools are **non-US only** because US regulations impose licensing requirements on managers offering to US persons.
- **Token standards:** ERC-20 (TRU, stkTRU, BRLA, LP tokens, Deficiency Claims), ERC-1967 proxies (Brila DAT). **No ERC-1404, no ERC-3643, and the legacy pools predate ERC-4626.** Compliance is contract-level (deposit/withdraw/transfer controllers), not token-standard-level.
- Governance: legacy TrueFi on **Tally** (`tally.xyz/gov/truefi`) with stkTRU voting on both loans and parameters; Brila governance under the Panama Foundation, described in TFIP-41 as "streamlined governance with improved agility."

#### Chains

Per https://docs.brila.finance/ (2026-08-05): **"Vaults are supported on Ethereum, Arbitrum, Plume, and HyperEVM."** Legacy Line of Credit deployment options were **Ethereum, Arbitrum, Optimism**; legacy contracts are documented on **Arbitrum One**; testnets used Optimism Sepolia/Goerli. **Brila DAT is HyperEVM-only** (chain 999).
DefiLlama reports TrueFi live on **Ethereum and Arbitrum** only (https://api.llama.fi/protocol/truefi, 2026-08-05).

#### TVL

| Metric | Figure | Date / source |
|---|---|---|
| DefiLlama TVL | **$13,824.57** | 2026-08-05, https://api.llama.fi/protocol/truefi |
| — Ethereum | $13,757.45 | same |
| — Arbitrum | $67.12 | same |
| Staking (stkTRU) | $18,436.73 | same |
| **Borrowed (still outstanding)** | **$7,664,783.96** (Ethereum $7,664,782.89 + Arbitrum $1.06) | same |
| **ATH TVL** | **$813,676,297 on 2021-08-15** | DefiLlama API |
| **% from ATH** | **−100.00%** (−99.9983%) | 2026-08-05 |
| Series start | 2020-11-22 at $31,636,685 | DefiLlama API |
| Peak "borrowed" | **$537,362,766 on 2022-01-23** | DefiLlama API |
| DefiLlama fees/revenue | **Not tracked** — `Fees for truefi not found` | 2026-08-05, https://api.llama.fi/summary/fees/truefi |
| Brila / Elara on DefiLlama | **"Elara Finance"** listed, category *Treasury Manager*, **TVL `null`**, no chains recorded | 2026-08-05, https://api.llama.fi/protocols |
| rwa.xyz | TrueFi does **not appear** in the tokenized private-credit platform league table | 2026-08-05, https://app.rwa.xyz/private-credit |

**The shape of the collapse.** TVL fell from **$813.7M (2021-08-15)** to **$13,824 (2026-08-05)** — a **99.998%** decline, effectively total. Simultaneously **$7.66M remains booked as "borrowed"**, i.e. there is roughly **554× more outstanding loan principal than there is TVL**. There is no protocol-level dashboard number to compare against DefiLlama; Brila publishes vault-level figures at app.brila.finance but no consolidated TVL headline was available at the time of research (**UNVERIFIED**).

#### What a user can do

**Lender:** find opportunities at app.brila.finance; onboard/KYC through Keyring if the vault is permissioned; lend with instant 24/7 settlement; monitor activity; redeem when liquidity is available. Lend into a Line of Credit at a utilization-driven floating APY, or into a specific tranche of a Credit Vault, or into an Index Vault fund-of-funds.
**Borrower:** apply through governance, pass KYB, get a Line of Credit allowlisted and deployed, draw idle funds before maturity, repay principal and interest.
**Portfolio Manager:** get onboarded via a governance forum post, create Asset/Credit/Index Vaults, configure tranches, deposit/withdraw/transfer controllers, KYC policy and fees, disburse loans or post Asset Reports.
**Token holder:** legacy — stake TRU for stkTRU, vote on loan applications for TRU rewards, farm TRU rewards, vote on Tally. Current — hold BRLA (governance/coordination only, no economic rights), trade it on Hyperliquid, or hold/LP/stake Brila DAT on HyperEVM.
**Historic and gone:** the TRU→BRLA **Brila Access Portal is closed** (claims ended **Q2 2026**); staking rewards, loan voting and the DAO pool model are legacy.

#### Fee model and actual revenue

- **Protocol fee: 50 bps (0.50%) per annum**, a constant on Lines of Credit, **paid by the lender at withdrawal**, accruing block-by-block and settled on each contract interaction (lend / withdraw / disburse / repay). Worked example from the docs: a $1,000,000 line growing to $1,100,000 over 30 days (average $1,050,000) pays `1,050,000 × 0.50% × 30/365 = 431.51 USDC`.
- **premiumFee** — optional, default 0, configurable by the borrower.
- **Manager fee** — optional per-vault fee to the Portfolio Manager, quoted per annum, accrued continuously.
- Fees flow to the **Brila DAO treasury** (formerly TrueFi DAO treasury) and to the manager.
- **Revenue: not tracked by DefiLlama.** `https://api.llama.fi/summary/fees/truefi` returns *"Fees for truefi not found."* No protocol-published revenue figure was located. **UNVERIFIED.**
- Lifetime interest paid to protocol participants: **"more than $40mm"** since November 2020 (Brila docs, 2026-08-05) — a *cumulative lifetime* figure, not a run rate.
- TFIP-41 states the new model **"will not rely on emissions"**, with "no programmatic inflation," and that protocol revenues accrue to the Foundation treasury for governance-directed deployment.

#### Customers — named

**Borrowers:** **Alameda Research** (TrueFi's largest borrower alongside Amber Group), **Amber Group**, **Blockwater Technologies** (Korean crypto VC), **Invictus Capital** (South African crypto hedge fund, a Terra/LUNA casualty), **delt.ai** (Mexican fintech, multi-year facility with documented airdrop/repayment rounds through November 2024), and over **30 borrowers** lifetime across "leading crypto-focused institutions and 'real world' firms, such as fintech companies, trading firms, and credit funds."
**Underwriter / sponsor:** **Archblock** (formerly TrustToken, issuer of TUSD), which seeded the SAFU and was sole underwriter on at least the Invictus loan. TFIP-41 references unresolved **creditor matters relating to Archblock**.
**Portfolio Managers:** onboarded through governance; the current roster is published only in-app (**UNVERIFIED** here).
**Risk partners:** Nexus Mutual (smart-contract cover), Keyring Network (KYC).

#### Default history — exhaustive

**1. Blockwater Technologies — 2022-10-10 — TrueFi's first-ever declared default.**
- Korea-based crypto VC. Loan: **$3,400,000 denominated in BUSD**.
- Blockwater had made **eight payments totalling $645,405** before missing a scheduled payment; **$2,967,458 remained owed** at the point of default.
- Context: Blockwater had borrowed roughly **$16.8 million** from TrueFi across 2021 and repaid up to **$13.4 million** before seeking a **loan restructuring in August 2022** — the restructuring then failed and it defaulted two months later.
- Sources: https://www.coindesk.com/markets/2022/10/10/crypto-investment-firm-blockwater-technologies-defaults-on-defi-loan, https://www.wsj.com/livecoverage/stock-market-news-today-2022-10-10/card/defi-project-issues-default-notice-to-korean-investment-firm-over-3-4-million-loan-Psix50syxMmfxFLOlh05, https://www.cryptotimes.io/2022/10/10/truefi-issues-default-notice-to-blockwater-over-busd-loan/

**2. Invictus Capital — loan matured 2022-10-30, default notice 2022-11-02 — the second default in a month.**
- South African crypto hedge fund, already crippled by the Terra/LUNA collapse and in liquidation.
- Loan: **$1,000,000 denominated in BUSD**, maturing 2022-10-30, **unsecured** — extended purely on reputation and apparent financial position.
- Prior track record: Invictus had borrowed **$28.8 million** across 2020–2021 and repaid it all with interest before this default.
- **Archblock was the sole underwriter** of the Invictus loan.
- Sources: https://www.coindesk.com/markets/2022/11/01/terra-victim-invictus-capital-defaults-on-1m-truefi-loan, https://www.coindesk.com/markets/2022/11/02/lending-protocol-truefi-issues-notice-of-default-to-invictus-capital-for-failing-to-repay-loan

**3. The un-restructurable restructuring.** CoinDesk's December 2022 analysis of Maple used TrueFi as the cautionary precedent: hopes of restructuring Auros's loans were "dim following similar struggles at rival uncollateralized lending platform TrueFi, with **Blockwater's loan restructured, only to default a few months later**." Source: https://www.coindesk.com/markets/2022/12/12/maple-finances-54m-of-sour-debt-shows-risks-of-crypto-lending-without-collateral

**4. Residual bad debt today.** DefiLlama still books **$7,664,783.96 of outstanding "borrowed"** against a TVL of **$13,824.57** (2026-08-05). Peak borrowed was **$537,362,766 (2022-01-23)**. **Final recovery amounts on Blockwater and Invictus are UNVERIFIED** — no public settlement figure was located.

**5. Structural admission.** TFIP-41 itself gives the cleanest statement of what went wrong, from the protocol's own authors: *"The historical token supply creates overhang… **Prior loan history and reputational complexity introduce friction**… sustainable forward growth requires a clean capital structure and a refreshed governance architecture. TFIP-41 formally **separates the future operating platform from the historical constraints of the prior structure**."* In plain terms: the default history was bad enough that the fix was to wind up the legal entity, retire the token, and rename the company.

#### Composability

**Effectively nil.** The legacy DAO pools are dead; LP tokens for permissioned vaults are gated by transfer controllers; there is no ERC-4626 wrapper, no lending-market listing, no cross-protocol integration of TrueFi vault tokens of any consequence. Historic composability was limited to TRU/stkTRU liquidity and Nexus Mutual cover. Brila DAT trades in a single **DAT/WHYPE Uniswap V2 pair** on HyperEVM (`0x3E0B18bD621304Df40485428eCd20765cF692432`) with a protocol-run LP-staking farm. TFIP-41 explicitly **rejects centralized exchange listings** as "operationally costly, structurally restrictive, and often misaligned with smaller, capital-disciplined projects," anchoring BRLA's liquidity solely on Hyperliquid — a deliberate reduction in distribution.

#### The token: TRU → BRLA

**TRU (legacy), CoinGecko `/coins/truefi`, 2026-08-05:**

| | Value |
|---|---|
| Price | **$0.00086649** |
| Market cap | **$1,089,187** |
| FDV | **$1,089,187** |
| Circulating / total supply | 1,257,020,975.20 / 1,257,020,975.20 |
| **ATH** | **$1.017 on 2021-08-12** |
| **% from ATH** | **−99.915%** |
| ATL | **$0.00053029 on 2026-07-19** |

**The migration — and the trap in it.** Under TFIP-41: **35% of total BRLA supply reserved for existing TRU holders**; **65%** to ecosystem development, operations, balance sheet and growth. A migration portal opened for a **30-day window**; holders deposited TRU and minted BRLA. **The conversion ratio was not fixed** — each user's allocation was their TRU contribution divided by total TRU submitted, applied to a fixed BRLA pool. **TRU not deposited during the window did not convert, and the Brila Access Portal is now permanently closed (claims ended Q2 2026).**

**Internal inconsistency in TFIP-41, flagged:** the proposal states in one sentence that "**35% percent** of the total BRLA supply will be reserved for existing TRU holders," and two paragraphs later that the ratio is "determined based on the total amount of TRU deposited into the portal relative to the **fixed forty percent allocation** reserved for TRU holders." 35% and 40% appear in the same proposal. Source: https://forum.truefi.io/t/tfip-41-truefi-reconstitution-and-transition-to-brila/2883

**TRU still trades at a $1.09M market cap even though it can no longer be converted** — holders who missed the 30-day window hold a token with no migration path, no governance rights in the new Panama structure, and no claim on Brila.

**BRLA:** contract address listed in the Brila documentation as `0x82790bc500d677101986a696d341a156` on one page and **`TBA`** on another (https://docs.brila.finance/brila-protocol/brla-token vs /brla-token/how-to-get-brla, 2026-08-05) — **flagged as an internal documentation inconsistency; the canonical BRLA address is UNVERIFIED from the docs.** "Staked BRLA" is documented as **"To be announced."** BRLA trades on **Hyperliquid**; Coinbase Prime processed the TRU→BRLA migration on **2026-04-02**. Supply, allocation and unlock schedule are published at tokenomics.brila.finance (not retrieved here — **UNVERIFIED**). BRLA carries **no ownership interest, no claim on assets, and no entitlement to revenues**, by its own governing proposal.

**Discrepancy flag:** the baseline brief listed TRU at $0.00086145 / $1.08M market cap; CoinGecko returned $0.00086649 / $1,089,187 on 2026-08-05 — intraday drift, same asset.

---

### Clearpool

#### What it actually is

Clearpool is an on-chain credit marketplace built around **single-borrower pools**: rather than pooling lender capital across many counterparties, each borrower launches its own pool and lenders take direct, named exposure to that one institution. It began in 2021–22 as a **permissionless uncollateralized lending market for crypto trading firms**, with interest set by a utilization curve and governed by a CPOOL-staked **Oracle** system. It has since broadened into a five-product suite — **Dynamic** (permissionless pools to whitelisted institutional borrowers), **Prime** (permissioned, KYC/AML-gated, fixed-term institutional pools), **Credit Vaults / RLOC** (revolving lines of credit that auto-deploy undrawn capital into Aave/Compound), **Fintech Vaults** (receivable-backed lending to payment companies), and the **USDX T-Pool and X-Pool** on Flare (T-bill-backed stablecoin yield and fund-strategy yield, in partnership with Hex Trust). Clearpool's own description (2026-08-05): *"the tokenization engine that turns trillions of dollars in static real-world credit into active, liquid capital… **nearly $1B in total origination since launching in 2021**."* Sources: https://docs.clearpool.finance/, https://clearpool.finance/

#### Asset classes

1. **Uncollateralized institutional crypto lending** — USDC/stablecoin loans to crypto-native trading firms, HFT desks and market makers. The original and still-core book.
2. **Fintech receivables / payments float** — Fintech Vaults deploy stablecoin capital as **short-term, receivable-backed loans to fintech firms via SPVs**, which on-lend to **payment service providers (PSPs), remittance platforms and payment processors** to settle transactions on stablecoin rails. This is the closest thing Clearpool has to classic trade/working-capital finance.
3. **Short-term US Treasury bills** — the **USDX T-Pool** on Flare. **USDX** is a stablecoin issued by **Hex Trust's HT Digital Assets**, backed 1:1 by USD or equivalent short-term assets, **primarily 1–3 month US T-bills**, with reserves at regulated tier-1 financial institutions. Deposit USDX → receive **cUSDX**; ~4% APY in USDX plus bonus FLR rewards; no lock-up.
4. **Market-neutral fund strategies** — **X-Pool** on Flare: structured yield from fund strategies including delta-neutral and basis trading.
5. **Revolving corporate credit** — RLOC Credit Vaults for desks with variable or seasonal liquidity needs.
6. **Coming soon (per clearpool.finance, 2026-08-05):** "Commodities & Currencies RWA — yield generation on Bitcoin, gold, and global currencies."

#### Mechanics

**Dynamic pools (permissionless).**
- A whitelisted institutional borrower launches a single-borrower pool. Lenders deposit and receive **cpTokens** — pool-specific LP tokens that compound interest every block and are redeemable any time subject to pool liquidity. No lock-up.
- Interest is set by a **utilization curve** (higher utilization → higher rate), with the curve's parameters set through **CPOOL Oracle governance**, not by the team.
- Borrowers must **stake CPOOL** to launch a pool.
- Credit assessment is outsourced to **Credora**, which uses privacy-preserving zero-knowledge computation to produce real-time credit ratings and borrow capacity. **15% of open-term pool revenue is paid to Credora.** Clearpool explicitly disclaims the ratings: *"These ratings are external to the Clearpool Protocol and not endorsed by Clearpool."*

**Prime (permissioned).** Fixed terms, fixed rates, fixed durations, agreed at pool creation; interest accrues immediately on execution. **Rolling loans**: the borrower can extend duration up to **48 hours before maturity**, lenders opt in or out, and a reduced origination fee applies to the extension. **Call backs**: lenders can request early withdrawal, but **the borrower is not obliged to repay early**; if it does, interest is prorated to elapsed time. Onboarding via **SecuritizeID** KYC/KYB. **Clearpool never holds custody of lender funds** — loans transfer directly to the borrower's wallet.

**Credit Vaults / RLOC.** A committed line the borrower draws against; **undrawn capital is automatically supplied to a whitelist of approved money markets (Aave, Compound)**, with LP tokens held in the vault and auto-redeemed when the borrower draws. All yield — borrower interest, undrawn fees, external deployment — accrues to the pool. Term mechanics: borrowers may **raise the pool size cap at any time** and lower it (affecting only future deposits); **raise the interest rate at any time with no notice**; but **lowering the rate requires 2 full notice periods' advance request** (e.g. with a 2-month notice period, 4 months' notice), effective at the first repayment date after that. Repayment frequency is fixed at launch and can only be **decreased** in V1. Lenders exit via a **callback withdrawal request** honouring the pool's minimum notice period and repayment frequency; the request mints a **Bond NFT** that keeps accruing interest until the repayment date and is then redeemed for principal plus accrued interest.

**Repayment and penalties (Credit Vaults).** A missed repayment triggers a **5-day grace period** during which **20% penalty interest** accrues on the total borrowed amount, distributed pro-rata to lenders alongside regular interest. Note the borrower's repayment obligation only binds *if* withdrawal requests were submitted within the minimum notice period — if no lender asks to withdraw, no payment is due that cycle.

**Default waterfall — Dynamic pools (utilization-triggered, not payment-triggered).** This is Clearpool's signature design:

| Utilization | Pool status | Time limit |
|---|---|---|
| <95% | Active | ∞ |
| >95% | **High Utilization** — borrower cannot withdraw further liquidity; interest keeps accruing; lenders can still deposit and withdraw | until utilization hits 99% or falls below 95% |
| 99% | **Warning** — **neither borrower nor lenders can withdraw**; 120-hour (5-day) grace period to bring utilization back below 95% | 120 hours |
| Grace period expires | **Default** | — |

**Auction.** On default an auction is triggered for the pool's cpTokens (i.e. the whole debt). Bidders must be **whitelisted via KYC and declaration of Ultimate Beneficial Owner**; **the borrower is excluded from bidding**. The auction runs **120 hours (5 days)**. The minimum bid must exceed the pool's insurance amount.

**Final vote.** All cpToken holders then vote:
- **Reject** the winning bid → each holder redeems cpTokens for a proportionate share of the **pool insurance account** and **retains individual legal rights** to pursue the borrower.
- **Accept** → holders redeem for a proportionate share of the **winning bid**, and **relinquish their legal rights**, which transfer to the winner. The winning bidder receives an **NFT conveying the legal rights to the pool's debt** and the exclusive right to sue the defaulted borrower.

This is a genuinely distinctive mechanism: **the claim against a defaulted borrower is itself tokenized and auctioned**, rather than being resolved by the protocol or the pool delegate.

**Insurance fund.** Every block, a governance-set percentage of each pool's interest is diverted to a per-pool insurance account. **Current approved parameter: 5%.** On default it is claimable by cpToken holders after the auction; when a pool closes normally, the accumulated insurance is transferred to **protocol revenue** and used for CPOOL buybacks.

**Custody and monitoring.** Clearpool never custodies lender funds. In Fintech Vaults, **Cicada Partners** acts as an independent **Monitoring Agent**, tracking borrower performance and verifying repayments. Institutional custody is provided in strategic partnership with **Hex Trust** (a licensed custodian).

**SPV structure and jurisdiction.** Fintech Vault capital is deployed to **Fintech firms (SPV)** — the docs name the structure but not the jurisdictions (**UNVERIFIED**). Prime is governed by a **Master Loan Agreement (MLA)**, published as downloadable legal contracts in the docs; the governing law is not stated in the public docs (**UNVERIFIED**). USDX is issued by **HT Digital Assets**, a Hex Trust entity (Hex Trust is Hong Kong–headquartered and holds licences in Hong Kong, Singapore, Dubai and Italy; specific issuing entity domicile for USDX is **UNVERIFIED** here).

**What the token legally represents.**
- **cpToken** — a pool-specific ERC-20 LP token: a pro-rata claim on one borrower's pool, compounding every block, and after a default the instrument that votes on and redeems the auction outcome. It represents unsecured credit exposure to a single named institution.
- **Bond NFT** — a tokenized withdrawal request that continues to accrue interest to the repayment date.
- **Debt NFT** — issued to the winning auction bidder; conveys the **legal right to pursue the defaulted borrower**.
- **cUSDX** — the T-Pool receipt token for staked USDX.
- **CPOOL** — governance and utility; no claim on assets.

#### Compliance / identity

- **Dynamic** is permissionless on the lender side (anyone can supply) but the **borrower** must be whitelisted. **Prime** is permissioned on both sides: KYB/AML via **SecuritizeID**.
- Individual vaults set their own gate: the **Banxa Credit Vault** requires all LPs to be KYC'd via **Blockpass** (clientId `clearpool_1ccc8`), with a password-protected DocSend data room for due diligence and a downloadable term sheet.
- Default-auction bidders must pass KYC **and declare their Ultimate Beneficial Owner**.
- **Restricted countries (20)**, nationals and residents barred from the Clearpool app: Belarus, Cuba, Crimea, DPRK, Democratic Republic of the Congo, Donetsk People's Republic, Iran, Iraq, Lebanon, Libya, Luhansk People's Republic, Mali, Myanmar, Nicaragua, **People's Republic of China**, Russia, Somalia, South Sudan, Sudan, Syria. Source: https://docs.clearpool.finance/clearpool/terms-and-conditions/restricted-countries. Note the US is **not** on the restricted list — unusual among these five protocols.
- **Token standards:** ERC-20 (CPOOL, cpTokens, cUSDX), **ERC-721** (Bond NFTs and the debt-rights NFT issued to auction winners). **No ERC-1404, no ERC-3643, no ERC-4626.** Permissioning is contract-level whitelisting, not a token standard.
- **Governance** is unusual: CPOOL holders **delegate stake to Oracles**, who vote on interest-rate-model curve parameters each epoch. Votes outside the 1st and 3rd quartile are **discarded**, and the weighted average of the remainder sets the next epoch's parameters. Oracle requirements: **minimum 150,000 CPOOL staked**, vote once every **2 weeks**, **voting power and rewards capped at 15%** of total staked CPOOL, and the Oracle sets its own commission (changeable, effective next epoch). Fall below the minimum stake and the Oracle loses eligibility and rewards.

#### Chains

**Discrepancy flag — three different chain lists on the same day (2026-08-05):**

| Source | Chains |
|---|---|
| docs.clearpool.finance ("What Is Clearpool") | "Originally launched on Ethereum… including **Optimism, Base, Arbitrum, Mantle, Plume Network, and Plasma**" |
| clearpool.finance homepage | **"Live on 7 chains": Flare, Arbitrum, Base, Mantle, Optimism, Polygon, Avalanche** — Ethereum, Plume and Plasma are absent; Flare, Polygon and Avalanche are present |
| DefiLlama `clearpool-lending` | Polygon zkEVM, Ethereum, Flare, Optimism, Polygon, Mantle, Arbitrum, Base, Avalanche |
| DefiLlama `clearpool-tpool` | Ethereum, Flare |
| Contract addresses in docs | CPOOL deployed on **Ethereum, Solana, Polygon, Mantle, Optimism, Polygon zkEVM**; PoolFactory and Auction contracts on Ethereum, Polygon, Polygon zkEVM, Optimism; **X-Pool and T-Pool on Flare** |

CPOOL trades on **Raydium (Solana)** in addition to EVM DEXes, and Clearpool operates a **CPOOL Bridge**.

**Ozean.** Clearpool announced **Ozean** on **2024-08-20** — an **OP Stack Layer 2 on the Optimism Superchain, built with Caldera**, positioned as "the first blockchain for RWA yield," with an optional compliance layer, decentralized identity, a custodial Web2-style wallet, a Velodrome liquidity partnership and Hex Trust involvement. Its **Poseidon testnet** went live. **As of 2026-08-05, Ozean does not appear anywhere in the current Clearpool documentation, is not among the chains listed on clearpool.finance, does not appear in DefiLlama's 461-chain list, and `https://ozean.finance/` returns HTTP 404.** No announcement of a mainnet launch or of a cancellation was located. **Status: UNVERIFIED / apparently shelved.** Sources: https://cryptobriefing.com/rwa-yield-chain-ozean/, https://caldera.xyz/blog/clearpool-builds-ozean-on-caldera-the-dedicated-home-for-rwa-yield-on-the-optimism-superchain, https://x.com/ClearpoolFin/status/1825880491196821806

#### TVL

| Source | Figure | Date |
|---|---|---|
| DefiLlama parent "Clearpool" | **$20,946,695** | 2026-08-05, https://api.llama.fi/protocol/clearpool |
| — **Clearpool TPOOL** (RWA) | **$20,690,476** — Flare $20,541,054 + Ethereum $149,422 | 2026-08-05, `/protocol/clearpool-tpool` |
| — **Clearpool Lending** (Uncollateralized Lending) | **$256,219** — Ethereum $67,881 · Base $103,228 · Polygon $40,039 · Optimism $28,510 · Mantle $16,516 · Avalanche $46 · Arbitrum $0.001 · Flare $0 · Polygon zkEVM $0 | 2026-08-05, `/protocol/clearpool-lending` |
| Staking (Ethereum) | **$999,470** | 2026-08-05 |
| **Borrowed (outstanding)** | **$10,367,249** — Ethereum $10,303,040 · Mantle $49,647 · Optimism $14,562 · Polygon $0.03 | 2026-08-05 |
| **Parent ATH** | **$51,125,276 on 2026-01-05**; now **−59.03%** | DefiLlama API |
| **TPOOL ATH** | **$50,289,422 on 2026-01-05**; now **−58.86%**. Series starts 2024-07-12 at $13,553,521 | DefiLlama API |
| **Clearpool Lending ATH** | **$25,449,839 on 2022-04-12**; now **−98.99%**. Series starts 2022-04-11 at $25,412,090 | DefiLlama API |
| Clearpool's own dashboard | Homepage shows "Total Loans Originated / Total Value Locked / Total Interest Paid" counters that render client-side; the raw HTML serves **$0 M** placeholders and `api.clearpool.finance` is Cloudflare-gated. **Live headline figures UNVERIFIED.** | 2026-08-05 |
| Docs' own origination figure | **"nearly $1B in total origination since launching in 2021"** | 2026-08-05, https://docs.clearpool.finance/ |
| Third-party origination figure | **$937M originated with zero defaults since 2022** | 2026-08-05, https://www.linkedin.com/posts/matt-wells88_clearpool-has-originated-937m-in-institutional-activity-7452829746758909952-MakF (independent analyst, not the protocol) |
| rwa.xyz | Clearpool does **not** appear in the tokenized private-credit platform league table | 2026-08-05, https://app.rwa.xyz/private-credit |

**Read this carefully.** Clearpool's entire remaining TVL is **the T-Pool** — a Hex-Trust-issued, T-bill-backed stablecoin staking product on Flare. **The actual credit business is $256,219.** The original uncollateralized-lending product is down **98.99%** from its April 2022 peak, and the parent's ATH was set only seven months ago (2026-01-05) on the back of the T-Pool, not the loan book. Meanwhile **$10.37M remains booked as borrowed** — roughly **40× the lending TVL**.

#### What a user can do

**Lender:** deposit into a Dynamic pool and receive interest-compounding cpTokens with no lock-up; get whitelisted for a Prime pool or a specific Credit Vault (Banxa via Blockpass, Prime via SecuritizeID) and lend at a fixed rate; stake USDX in the T-Pool for cUSDX at ~4% plus FLR rewards; deposit into X-Pool for fund-strategy yield; request a withdrawal and hold the resulting Bond NFT to keep accruing interest; claim CPOOL LP rewards; in a default, bid in the auction (if whitelisted) or vote as a cpToken holder to accept or reject the winning bid.
**Borrower:** apply via bd@clearpool.finance, pass KYB, stake CPOOL, launch a single-borrower pool with a size cap, rate and repayment frequency; draw and repay; raise the cap or the rate at will; request rate decreases with notice; roll a Prime pool up to 48 hours before maturity.
**Token holder:** delegate CPOOL to an Oracle for staking yield, or run an Oracle (150,000 CPOOL minimum) and vote fortnightly on IRM curve parameters; bridge CPOOL across chains; trade on CEXes and DEXes including Raydium on Solana.

#### Fee model and actual revenue

**Two borrower-paid fees:**
1. **Origination Fee** — paid to the Clearpool Treasury on the borrower's final repayment, calculated on the amount raised on a 360-day year / 30-day month basis:
   `originationFeeAmount = originationFeeFactor × blocksInTenure / blocksPerYear × loanAmount`
   If the loan is repaid via callback, `blocksInTenure` = blocks elapsed to repayment; otherwise the full pool tenure. **Rolling a loan adds 10% of the initial origination fee, annualised, per roll:**
   `rollingOriginationFeeAmount = originationFeeAmount + ((rollingIncrement × originationFeeAmount) × (blocksElapsed / blocksInTenure))`
2. **Protocol Fee** — a governance-approved percentage of pool interest diverted to the treasury at maturity/repayment, applied when the borrower initiates "repay":
   `ProtocolFee = FeeFactor × (loanAmount × borrowAPR × blocksElapsed / blocksPerYear)`
   Penalty interest accrued after a missed repayment date is **not** subject to the interest-rate spread charge.

**Other flows:** **5% of pool interest** is diverted to the per-pool **insurance account** (governance-set); **15% of open-term pool revenue** goes to **Credora** for credit ratings; on normal pool closure, remaining insurance becomes protocol revenue.

**Buybacks — the one hard, audited revenue disclosure in this whole batch.** **50% of protocol revenue** from both permissionless and permissioned pools buys CPOOL on the open market, **once per quarter on randomized dates**. Purchased CPOOL is either added to the rewards pool or burned. Cumulative statistics published in the docs (2026-08-05):

| | |
|---|---|
| Total revenue used for buybacks | **552,766.92 USD** |
| Total CPOOL purchased via buybacks | **7,646,464.96** |
| Total CPOOL burned | **6,441,681.37** |
| Total CPOOL deposited to rewards | **1,343,553.05** |

Every buyback and burn transaction hash is published, quarter by quarter, **Q3 2022 through Q3 2024** — and the table stops there. **No buyback transactions are recorded for Q4 2024 through Q3 2026** in the published table. Since buybacks are 50% of revenue, the implied cumulative protocol revenue over the recorded period is roughly **$1.1M**. Source: https://docs.clearpool.finance/clearpool/token/buybacks

**DefiLlama measured (https://api.llama.fi/summary/fees/clearpool, 2026-08-05):** fees 24h **$1,401** · 7d **$10,371** · 30d **$48,230** · **all-time $1,338,695**. **Revenue and holders' revenue: $0 across 24h, 30d and all-time** — DefiLlama attributes the full fee stream to lenders and books no protocol take, which is inconsistent with the buyback data above. Both figures recorded; **the discrepancy is flagged and unresolved.**

#### Customers — named

**Borrowers, historic and current:** **Jane Street, Flow Traders, Wintermute** (named in Clearpool's own overview as the founding cohort of "top trading firms"), **Wincent**, **Banxa** (a listed fiat-to-crypto payments company with its own dedicated Credit Vault), plus "a diverse range of global fintech originators" — PSPs, remittance platforms and payment processors, reached indirectly through Fintech Vault SPVs.
**Investors / partners listed on clearpool.finance (2026-08-05):** **Sequoia, Arrington Capital, HashKey Group, Wintermute, Jane Street, Flow Traders, Wincent, CoinShares**.
**Infrastructure partners:** **Hex Trust** (licensed institutional custody; issuer of USDX via HT Digital Assets; T-Pool and X-Pool partner), **Credora** (ZK credit ratings, paid 15% of open-term pool revenue), **Cicada Partners** (independent Monitoring Agent for Fintech Vaults), **SecuritizeID** (Prime KYC/KYB), **Blockpass** (vault-level KYC), **Caldera** and **Velodrome** (Ozean, apparently shelved), **Aave and Compound** (whitelisted destinations for undrawn RLOC capital).

#### Default history

**Clearpool has no publicly documented realized default.** This is the honest finding, and it is the single biggest difference between Clearpool and Maple / Goldfinch / TrueFi.

- Clearpool's own documentation describes the default machinery in detail — Warning state, 120-hour grace period, auction, cpToken holder vote, debt NFT, insurance fund — but records **no instance of it being triggered**. There is no default log, no post-mortem, no governance proposal responding to a credit loss anywhere in the docs.
- The **buyback table** implicitly confirms continuous fee collection from Q3 2022 through Q3 2024, including straight through the FTX contagion window, with no interruption or loss disclosure.
- Third-party analysis states **"$937M in institutional loans with zero defaults since 2022"** (https://www.linkedin.com/posts/matt-wells88_clearpool-has-originated-937m-in-institutional-activity-7452829746758909952-MakF, 2026-08-05) and **"zero defaults, and transparent single-borrower pools, avoiding the pitfalls that have plagued peers"** (https://wmwells1988.substack.com/p/clearpool-institutional-unsecured). These are analyst claims, not audited statements.
- **The one credit scare on record is a 2022 Auros near-default.** A video documentary on Clearpool describes "the 2022 Auros near-default (and why the $36M Orthogonal default was Maple, NOT Clearpool)" (https://www.youtube.com/watch?v=DhASLMXRAfc). Auros Global — the same firm that missed payments on Maple's M11 pools in November 2022 — put a Clearpool pool under stress during the FTX contagion, but the event **did not proceed to a triggered default and auction**. **Exact pool, exposure amount and resolution date: UNVERIFIED.**
- **Do not read this as vindication of the model.** Clearpool's default trigger is **utilization-based, not payment-based**: a pool defaults when utilization stays above 95% through a 120-hour grace period. A borrower that keeps repaying interest and keeps utilization below 95% never trips the mechanism regardless of its underlying solvency. And the outcome for lenders in a default is not repayment — it is a proportionate share of a **5% insurance account** or of whatever an auction bidder will pay for the debt. The absence of a default is a fact about the trigger and the borrower list as much as about credit quality.

**Independent risk framing** (https://hindenrank.com/blog/how-does-clearpool-work): the identified failure mode is a whitelisted borrower becoming insolvent in a market crash, producing total loss of deposited capital in that pool, followed by contagion — lenders fleeing other pools even with healthy borrowers, spiking utilization and cascading pools into the Warning state. The single-borrower design contains credit risk but concentrates it, and the utilization trigger makes a *liquidity* run mechanically indistinguishable from a *credit* event.

#### Composability

**Mid-spectrum, and improving in one specific direction.** cpTokens are ERC-20, pool-specific, and freely trackable and importable — the docs note the cpToken address equals the pool address — but there is no ERC-4626 wrapper and no meaningful lending-market or DEX integration of cpTokens. Bond NFTs and debt NFTs are ERC-721 and transferable. The genuinely composable pieces are: **RLOC vaults deploying undrawn capital into Aave and Compound**; **cUSDX** as a liquid, no-lock-up receipt token on Flare; **omni-chain Fintech Vaults** with cross-chain deposits, withdrawals and yield accrual; and **CPOOL** bridged across six chains including Solana. The docs' roadmap language on cpTokens ("Enhanced Risk Management… Greater Optionality") is aspirational, not shipped.

#### The token: CPOOL

| | Value | Source / date |
|---|---|---|
| Price | **$0.01802626** | CoinGecko `/coins/clearpool`, 2026-08-05 |
| Market cap | **$18,027,103** | same |
| FDV | **$18,027,103** (fully circulating) | same |
| Circulating / total supply | 1,000,000,000 / 1,000,000,000 | same |
| **ATH** | **$2.55 on 2021-11-16** | same |
| **% from ATH** | **−99.29%** | same |
| ATL | $0.01599962 on 2023-10-16 | same |
| TGE | **28 October 2021** | https://docs.clearpool.finance/clearpool/token/tokenomics |
| Ethereum contract | `0x66761fa41377003622aee3c7675fc7b5c1c2fac5` | same |
| Other deployments | Solana `AeXrLftu8chuY4ctc6oDeG4dUx6Yr4aqeakUMFNvACdg` · Polygon `0xb08b3603C5F2629eF83510E6049eDEeFdc3A2D91` · Mantle `0x0c8927de225Bb1eD9DB05aA7d641E434B95279d8` · Optimism & Polygon zkEVM `0xc3630b805F10E91c2de084Ac26C66bCD91F3D3fE` | same |

**What it does — three real utilities, which is more than GFI, TRU or CFG can claim:**
1. **Delegated staking to Oracles** — stakers earn yield and, through their Oracle, set the interest-rate-model curve parameters that price every Dynamic pool. Oracle stake minimum 150,000 CPOOL; fortnightly votes; voting power and rewards capped at 15%; commission set by each Oracle.
2. **Borrower staking** — a borrower must meet a CPOOL staking requirement to launch a pool or vault.
3. **Buyback and burn** — 50% of protocol revenue, quarterly, randomized dates, all transactions published: **$552,766.92 of revenue deployed, 7,646,464.96 CPOOL purchased, 6,441,681.37 burned, 1,343,553.05 to rewards** (cumulative through Q3 2024).
Plus LP rewards: liquidity providers earn CPOOL incentives on top of borrower-paid USDC interest.

**Supply and vesting (all schedules commenced at TGE, 2021-10-28):** Seed 3.33% (12-month linear, $15m FDV) · Private 9% (3-month cliff, 12-month linear, $30m FDV) · Public 0.35% (50% at TGE, 50% after 6 months, $40m FDV — now fully vested) · Team 15% (6-month cliff, daily over 24 months) · Partnerships 10% (6-month cliff, daily over 24 months) · Rewards 20% (daily over 50 months) · Ecosystem 10.15% (daily over 24 months) · Liquidity 15% (daily over 12 months) · Reserve 17.17% (daily over 60 months). Team and treasury tokens are held in multi-sig cold storage.

**Discrepancy flag:** the baseline brief listed CPOOL at $0.017997 / $18.00M; CoinGecko returned $0.01802626 / $18,027,103 on 2026-08-05 — intraday drift, same asset.

---

### Cross-protocol notes and unresolved items

**Data-integrity flags raised in this research, collected:**
1. **DefiLlama double-counts Centrifuge.** "Anemoy Capital" ($871,161,082) is JTRSY's Ethereum leg and is already inside "Centrifuge Protocol" ($1,627,980,908). Summing DefiLlama RWA protocols overstates Centrifuge by ~$871M.
2. **Centrifuge deRWA wrappers double-count** ~$15.2M against their underlying share tokens within the same $1.628B figure.
3. **Maple's $4.31B AUM headline adds borrower collateral to loans outstanding** — $1.90B of collateral securing $1.54B of loans, both counted.
4. **rwa.xyz is internally inconsistent on Maple**: syrupUSDC $1,066,962,332 + syrupUSDT $296,124,661 = $1.363B on its asset pages vs $973.9M on its platform league table, same day.
5. **Goldfinch's $56,148,908 "borrowed" line went to $0 on DefiLlama on 2026-06-25**, one day after the wind-down vote closed. The loans were not repaid — GIP-87 sets a "two or more years" recovery horizon.
6. **DefiLlama books $0 protocol revenue for Clearpool all-time**, contradicting Clearpool's own published buyback ledger showing $552,766.92 of revenue deployed into buybacks.
7. **TFIP-41 states both "35%" and "fixed forty percent"** for the BRLA allocation to TRU holders, in the same document.
8. **Brila's BRLA contract address is given as `0x82790bc500d677101986a696d341a156` on one docs page and `TBA` on another.**
9. **Clearpool publishes three different chain lists** (docs / homepage / DefiLlama) on the same day.
10. **MPL is no longer resolvable on CoinGecko**; the baseline's "$0.599581 / $6.00M" for "maple" could not be reproduced and is inconsistent with the 1 MPL = 100 SYRUP conversion.

**Items left UNVERIFIED:**
- Centrifuge's platform take-rate on JAAA/JTRSY; per-pool Tinlake SPV jurisdictions; final Tinlake recovery amounts on ConsolFreight and Harbor Trade; the BlockTower Centrifuge pool unwind outcome.
- The exact Maple BTC Yield impairment amount; the current Maple institutional borrower roster.
- Heron Finance's domicile (Goldfinch Prime issuer).
- Brila's consolidated TVL; the canonical BRLA contract address; BRLA supply/vesting detail; final Blockwater and Invictus recovery amounts; the Archblock creditor matters.
- Clearpool's live origination / TVL / interest-paid headline figures (client-side rendered, API Cloudflare-gated); the Fintech Vault SPV jurisdictions; the Prime MLA governing law; the Auros 2022 near-default exposure and resolution; Ozean's status (no launch and no cancellation announcement located; ozean.finance returns 404).


### Cross-protocol status summary

| Protocol | Status as of 2026-08-05 | Headline number | Source |
|---|---|---|---|
| **Credix** (Solana) | **Crypto product effectively wound down / in runoff; company pivoted to non-crypto B2B credit in Brazil** | On-chain outstanding loans $10,675,108; available liquidity $1.00 | [api.llama.fi/protocol/credix](https://api.llama.fi/protocol/credix) |
| **Untangled Finance** | **Operating, but fully pivoted away from tokenized private credit** into vaults/lending/prediction-market leverage | Combined TVL ≈ $302,842 across three DefiLlama entries | [api.llama.fi/protocols](https://api.llama.fi/protocols) |
| **Polytrade** | **Product dead.** Site is a teaser page; app/docs/marketplace subdomains do not resolve; blog host was suspended | TVL $7.89; TRADE mcap $3,647,947 (−98.8% from ATH) | [api.llama.fi](https://api.llama.fi/protocols), [CoinGecko](https://api.coingecko.com/api/v3/coins/polytrade) |
| **Huma Finance** | **Operating and growing**; largest of the four crypto-native names | TVL $219,355,660; claimed $16.5B cumulative transaction volume | [api.llama.fi/protocol/huma-finance-v2](https://api.llama.fi/protocol/huma-finance-v2), [huma.finance](https://huma.finance/) |
| **Figure / Provenance** | **Operating at very large scale; NASDAQ-listed, profitable** | $26,892,099,658 total assets on Provenance; Q2 2026 consumer loan marketplace volume $4.259B | [service-explorer.provenance.io/api/v2/spotlight](https://service-explorer.provenance.io/api/v2/spotlight), [SEC 8-K 2026-07-07](https://www.sec.gov/Archives/edgar/data/2064124/000149315226032386/ex99-1.htm) |

**Scale context:** Figure alone is roughly 100× the size of the other four combined. Huma is roughly 700× the size of Untangled and Polytrade combined.

---

### ⚠️ Critical disambiguation: "Credix" vs "CrediX"

**These are two entirely unrelated projects and the public record conflates them constantly.**

- **Credix Finance** (`credix.finance`) — the subject of this research. Founded 2021 in Antwerp, Belgium; now headquartered in São Paulo, Brazil. Solana-based emerging-market private credit marketplace. **Never hacked.**
- **CrediX Finance** — a lending protocol on the **Sonic** chain, launched ~July 2025, exploited for **$4.5M in August 2025**, after which the team deleted its X account and website in what is widely described as an exit scam. Halborn's incident report states explicitly: *"CrediX, a decentralized exchange (DEX) hosted on Sonic, was the victim of a hack about a month after its launch"* — [halborn.com](https://www.halborn.com/blog/post/explained-the-credix-hack-august-2025). The attack minted unbacked `acUSDC` in a "Sonic USDC market."

Multiple outlets (including CryptoBriefing, which headlined it *"Solana-based DeFi lender CrediX exploited"*) misattributed the Sonic hack to Solana and therefore to Credix Finance. **The $4.5M exploit did not happen to the protocol described below.** Any downstream analysis that treats "Credix wound down because it was hacked" is working from a factual error.

---

### Credix

#### What it actually is

Credix Finance was a permissioned, Solana-based private-credit marketplace that connected institutional and accredited crypto investors (supplying USDC) with non-bank fintech lenders originating SME and consumer receivables in Latin American emerging markets — principally Brazil, Colombia and Mexico. Investors could either take deal-by-deal exposure to a junior tranche or passive exposure to the senior tranche of a diversified pool; originators drew USDC against pledged receivables held in off-chain special-purpose vehicles. **As of 2026, that business no longer exists in any active form.** The company has redirected entirely into **CrediPay**, a non-crypto B2B embedded-credit / BNPL product for Brazilian sellers, funded through a conventional Brazilian FIDC (receivables investment fund) rather than through on-chain investors. The Solana book is in runoff.

#### Current status — precise, with evidence

This is the most important finding for Credix, so the evidence is laid out in full.

**1. On-chain data shows a pure runoff book with zero new deposits.** From the DefiLlama API ([api.llama.fi/protocol/credix](https://api.llama.fi/protocol/credix), retrieved 2026-08-05):

| Date | Outstanding loans ("borrowed") | Available pool liquidity ("Solana" TVL) |
|---|---|---|
| 2023-05-28 (peak) | **$35,644,188** | $160,579 |
| 2023-12-31 | $22,399,616 | $243,413 |
| 2024-06-30 | $16,752,848 | $190,574 |
| 2024-12-31 | $12,364,609 | $8,576 |
| 2025-06-30 | $11,165,286 | $1 |
| 2025-12-31 | $10,828,967 | $40,604 |
| 2026-03-31 | $10,766,348 | $1 |
| **2026-08-04 (latest)** | **$10,674,476** | **$1** |

Outstanding loans have declined monotonically for 38 months from a $35.6M peak with no new origination, and deployable liquidity is effectively zero. DefiLlama still classifies it `category: "RWA Lending"`, `chains: ["Solana"]`, and has **not** marked it deprecated or dead — so automated dashboards will keep showing ~$10.7M as if it were live.

**2. The investor app is frozen.** `app.credix.finance` still loads and still says *"The information herein is provided to accredited investors… Data and values are current as of **4/15/2025**, and subject to change"* — a stale-data disclaimer more than 15 months old as of this research. The "Opportunities → Open for funding" section renders **empty**: there are no pools open for investment. (Retrieved 2026-08-05.)

**3. The documentation domain now redirects to the new product.** `https://docs.credix.finance/` returns **HTTP 301 → `https://docs.credipay.credix.finance/`**, which is a CrediPay seller/API integration developer hub (in Portuguese and English) covering "Seller portal account setup," "VTEX-specific integration," and "Order lifecycle." The private-credit protocol documentation — tranching, pools, KYC, SPV structure — is **gone from the live web**.

**4. The corporate website contains zero crypto content.** `credix.finance` (retrieved 2026-08-05) is titled *"Credix | B2B Credit to Grow Your Business."* Navigation is Home / CrediPay / Developers / About. Named customers on the homepage: **Praso, Allied, Volvo Trucks, Acer**. Stated metrics: `<2 min` approval time, `100%` credit limit lift, `24/7` support, `99.9%` uptime. The words *blockchain*, *Solana*, *tokenization*, *USDC* and *investor* do not appear anywhere on the homepage, product page, or about page. The About page says *"Raised $100M+ from leading investors"* and shows logos for **Motive Partners, Valor, ParaFi, BTG Pactual**.

**5. The company is alive and publishing — just not about crypto.** The Credix Medium feed's most recent posts are 2026-06-10 ("The Renaissance Engineer"), 2026-06-05 ("I was too busy creating reports I needed to automate"), and 2026-04-14 ("From matrices to finished work: How AI runs Credix") — all engineering/AI-culture posts. The last substantive product posts (early 2025) are about Brazilian electronics distribution and B2B omnichannel credit. ([medium.com/feed/credix](https://medium.com/feed/credix))

**6. Engineering activity confirms the shift.** The `credix-finance` GitHub org's most recently pushed repo is `credipay-rdme-docs` (2026-08-04). Every Solana-related repo is stale: `credix-dex` (2023-03-07), `credix-permissioned-market` (2023-03-07), `credix-client` (2022-02-22), `credix-app-v2` (2022-08-04). ([api.github.com/orgs/credix-finance/repos](https://api.github.com/orgs/credix-finance/repos))

**Conclusion on status:** Credix the company is well-funded and operating. **Credix the Solana private-credit protocol is not accepting capital, not originating new on-chain deals, and is running off a ~$10.7M residual loan book.** I found **no formal wind-down announcement** — the deprecation was silent. **UNVERIFIED:** whether existing LPs can still withdraw, and whether the residual $10.7M is performing or impaired.

#### Asset classes tokenized

- SME working-capital and receivables financing in Latin America (Brazil, Colombia, Mexico).
- Trade/invoice receivables originated by non-bank fintech lenders.
- Agricultural receivables — the flagship late-stage deal was an insured USDC receivables pool lending to **Colombian farmers**, originated in Colombian pesos by **Clave** and its affiliate **Liquitech**, with the receivables **insured by CESCE Colombia**, a subsidiary of the Spanish export credit agency. Initial investors included the **Solana Foundation** and market maker **Keyrock**; the pool was marketed at ~11% yield. ([medium.com/credix](https://medium.com/credix/credix-launches-the-first-of-its-kind-fully-insured-usdc-receivables-pool-with-clave-solana-29b50768225a); [CoinDesk, 2022-11-01](https://www.coindesk.com/business/2022/11/01/defi-debt-marketplace-credix-to-open-a-150m-stablecoin-credit-pool-to-digital-lender-clave) for the earlier $150M Clave facility)
- **Current (non-crypto) product:** short-term B2B trade credit at checkout — 30/60/90-day installment terms for buyers of Brazilian distributors and manufacturers.

#### Mechanics

- **Origination:** A vetted fintech lender ("originator") applies for a credit facility. Credix underwrites, then structures a "deal" on-chain with a defined size, tenor, interest rate, and senior/junior split.
- **Funding:** Investors supply USDC. Two routes: (a) **liquidity pool** — passive, automatically diversified across the **senior tranche** of every deal in the pool, historically marketed at 14–15% with monthly interest payouts; (b) **deal-by-deal** — investors stake directly into the **junior tranche** of a chosen deal, taking first loss for higher yield. ([solanacompass.com/projects/credix-finance](https://solanacompass.com/projects/credix-finance))
- **Custody:** Off-chain. The underlying receivables sit in a bankruptcy-remote SPV; the on-chain token is a claim on the SPV's cash flows, not on the receivables directly. Collateral took the form of receivables, guarantees, or cash reserves.
- **Tranching:** Two-tranche senior/junior. Junior absorbs first loss; senior is paid first.
- **Waterfall / redemption:** Interest distributed monthly; principal returned at deal maturity. Withdrawal from the pool was gated (queue/epoch-style) because the underlying assets are illiquid. **UNVERIFIED:** exact waterfall priority language and exact withdrawal-gate parameters — the source docs are offline and not preserved in the Wayback Machine at a fetchable depth.
- **Legal issuer / SPV:** **UNVERIFIED at entity-name level.** The documentation describing the exact issuing vehicle and its jurisdiction is no longer published, and I was unable to retrieve an archived copy naming it. What is documented: the **Brazil vehicle is a `FIDC` (Fundo de Investimento em Direitos Creditórios)** — a regulated Brazilian receivables-investment fund — sized at **R$300 million**, launched in partnership with **BTG Pactual Asset Management** as of 2025-03-31, funding the CrediPay product. ([startupi.com.br](https://startupi.com.br/credix-lanca-fidc-de-300-milhoes/); [Startups.com.br](https://startups.com.br/negocios/fintech/credix-e-btg-criam-fidc-de-r-300m-voltado-a-pmes/))
- **What the token legally represented:** an on-chain record of a limited-recourse investment position in a specific credit deal or pool, offered only to accredited investors. Not a bearer instrument.

#### Compliance / identity model

- **Permissioned.** KYC/KYB gate with wallet whitelisting; only whitelisted addresses could hold or transfer positions.
- **Accredited investors only** — stated verbatim in the live app disclaimer: *"The information herein is provided to accredited investors and for convenience only."*
- **Token standard:** Native **Solana / SPL** with program-enforced permissioning. The org's `credix-permissioned-market` repo indicates a custom permissioned market implementation on top of Serum-style infrastructure.
- **Jurisdiction:** Company originally Antwerp, Belgium; now São Paulo, Brazil. Investor jurisdiction restrictions: **UNVERIFIED**.

#### Chains

**Solana only.** No multi-chain deployment at any point.

#### TVL / volume

- **Outstanding loans: $10,674,476** (2026-08-04) — [api.llama.fi/protocol/credix](https://api.llama.fi/protocol/credix)
- **Available liquidity: $1.00** (2026-08-04) — same source
- **All-time peak outstanding loans: $35,644,188** (2023-05-28) — same source
- **All-time peak available liquidity: $5,022,080** (2022-06-13) — same source
- Credit extended by the *company* (not the protocol) in the year to ~Nov 2025: **BRL 275 million**, with a stated target of **BRL 1 billion** within 12 months. ([Private Equity Wire](https://www.privateequitywire.co.uk/btg-and-patria-back-credix-in-93m-funding-round/))
- Announced facility: **$60 million** in credit for LatAm fintechs. ([Finsiders Brasil](https://finsidersbrasil.com.br/criptoativos/credix-anuncia-us-60-milhoes-para-fintechs-na-america-latina/))

#### Feature list — what a user can DO

**Historically (Solana protocol, now inert):** connect wallet → complete KYC → invest USDC into a pool (senior) or a deal (junior) → view portfolio → track repayments → request withdrawal. All of these UI surfaces still exist at `app.credix.finance`; none has anything to act on.

**Today (CrediPay):** a *seller* integrates via SDK/API or a VTEX plug-in and gets: configurable 30/60/90-day installment terms; automated payment processing via Brazilian **boleto and Pix** rails ("bolepix"); real-time credit limits and instant limit releases; next-day funding; a seller dashboard with customer management, credit-limit controls and analytics; reconciliation and order-lifecycle tooling. Stated integration time: **4 weeks**. Stated results: **+70% acceptance rate, +10% sales in 3 months**. ([credix.finance/credipay](https://credix.finance/credipay))

#### Fee model

- **Protocol era:** originators paid interest plus fees; Credix took a management/servicing spread between borrower rate and investor yield. A **CRDX** governance/utility token (1 billion initial supply) was designed for staking, governance and fee discounts. **UNVERIFIED:** whether CRDX ever launched publicly — CoinGecko has no listing and DefiLlama records `gecko_id: null` and `mcap: null`.
- **Current era:** merchant-side/embedded-finance economics — a discount on the receivable purchased plus buyer-side installment interest, with the FIDC as the funding vehicle.

#### Customers / counterparties named

- **Originators (protocol era):** Clave and Liquitech (Colombia, agri receivables), with CESCE Colombia as insurer. Broader marketing referenced Brazilian, Colombian and Mexican fintech lenders. Specific named counterparties beyond Clave: **UNVERIFIED**.
- **Investors into pools:** Solana Foundation, Keyrock.
- **CrediPay merchant customers:** Praso, Allied, Volvo Trucks, Acer.
- **Equity/debt investors:** Motive Partners, ParaFi Capital, Valor Capital, Solana Ventures, Delphi Ventures (seed/Series A, $11.25M September 2022); then **$93–93.9M in November 2025** led by **BTG Pactual Asset Management** and **Pátria Investments**, with Valor Capital, ParaFi Capital and Polígono Capital. The equity portion was only **~$6M** (led by Pátria's high-growth unit) — the rest was **debt**. ([Bloomberg](https://www.bloomberg.com/news/articles/2025-11-06/btg-patria-among-investors-in-93-million-credix-funding-round); [LatamList](https://latamlist.com/credix-raises-93-9m-funding-round-for-sme-credit-solution/); [Private Equity Wire](https://www.privateequitywire.co.uk/btg-and-patria-back-credix-in-93m-funding-round/))

#### Limitations, criticisms, incidents

- **Silent deprecation.** No wind-down announcement, no migration notice, no communication to LPs that I could find. The app still presents itself as live to an unsuspecting visitor while showing April-2025 data.
- **Stale third-party data.** DefiLlama still lists Credix as an active RWA Lending protocol with ~$10.7M, which will keep propagating into RWA market-size aggregates.
- **The company abandoned the crypto thesis while keeping the brand.** Credix raised $93.9M in Nov 2025 on the strength of a *non-crypto* Brazilian B2B credit business. Its own marketing no longer mentions blockchain.
- **Structural fragility of the original model.** Peak on-chain exposure was $35.6M — small relative to the "$800 billion private credit market" it targeted, and available pool liquidity never exceeded ~$5M, meaning the senior pool was almost always fully drawn with no buffer for redemptions.
- **Audits:** DefiLlama records 2 audits; the linked audit is **CertiK** ([certik.com/projects/credix](https://www.certik.com/projects/credix)). Third-party writeups also reference Trail of Bits and Kudelski Security engagements. No exploit, no publicly reported default.
- **Not hacked.** See the disambiguation section above — the $4.5M August 2025 exploit belongs to a different project on Sonic.

#### Composability

**Walled garden.** Whitelist-gated SPL positions with no DEX listing, no lending-market integration, no secondary market, and gated withdrawals. Nothing about it was composable with Solana DeFi.

---

### Untangled Finance

#### What it actually is

Untangled Finance began (2023–2024) as an institutional-grade **tokenized private-credit protocol**: it wrapped real-world credit assets (SME loans, invoices, fintech receivables) as NFTs, pooled them into on-chain securitization structures governed by Luxembourg securitization law, and issued two classes of ERC-20 tranche tokens — **SOT** (senior) and **JOT** (junior/first-loss) — to KYC'd investors, with a Chainlink-CCIP-enabled multi-chain footprint across Celo, Polygon and Ethereum. **As of 2026 that product line is retired.** Untangled today is a **vault, lending and risk-oracle infrastructure company** whose live products are OctoVault (cross-chain automated vaults), OctoLend (a Stellar/Soroban curated lending market), OctoGear (a leveraged prediction-market prime brokerage for Polymarket and Hyperliquid), and Credio (a risk-analytics and ZK-proof risk oracle). It is backed by, and largely built around the strategies of, **Fasanara Capital**.

#### Current status — precise, with evidence

- **The company is alive and actively shipping.** GitHub org `untangledfinance`: `credio-docs` pushed 2026-06-21, `untangled-docs` pushed 2026-06-08, `untangled-web` 2026-05-07, `credio-agents` 2026-04-13, `soroban-vault-contract` 2026-01-28. ([api.github.com/orgs/untangledfinance/repos](https://api.github.com/orgs/untangledfinance/repos))
- **The private-credit product is gone from the live site and docs.** `untangled.finance` (retrieved 2026-08-05) is headlined *"Vault and Lending Infrastructure for Stellar and EVMs Asset Management — Your execution layer that connects DeFi to RWA."* The three products listed are OctoVault, OctoLend and Credio. `docs.untangled.finance` describes OctoVault / OctoLend / OctoGear and states: *"Untangled Finance builds and advises on yield strategies through our in-house credit investment management, risk modelling, and smart contract capabilities."* There is no SOT/JOT, no pool, no securitization section in the current docs.
- **The old private-credit docs are archive-only.** The "Onchain Private Credit" documentation category was still present as of a 2025-09-08 Wayback capture and has since been removed from the live navigation. ([Wayback CDX for docs.untangled.finance](http://web.archive.org/cdx/search/cdx?url=docs.untangled.finance/docs/*&output=text&fl=original,timestamp&collapse=urlkey))
- **DefiLlama carries three separate Untangled entries**, which is itself the clearest evidence of the pivot (see numbers below): `untangled-old` (the original Celo credit protocol, now $12), `untangled-vault` (the EVM vault product), and `untangled-rwa` (the new Stellar product).

**Conclusion on status: operating, but no longer a tokenized private-credit protocol.** The pivot was not announced as a wind-down; the old product simply stopped being referenced.

#### Asset classes tokenized

**Original Credit Protocol:** SME loans, invoices/trade receivables, revenue-based financing, fintech consumer and SME lending books, and green/sustainable financing (renewable energy, urban mobility, sustainable agriculture) were the stated target classes. ([Archived docs, 2024-10-06](https://web.archive.org/web/20241006170114/https://docs.untangled.finance/docs/user-documentation/securitization-on-blockchain))

**Actual deployed collateral:** the flagship — and, as far as the public record shows, essentially only — pool was collateralized by **French working-capital receivables originated by Karmen**, a French fintech lender providing instant loans and working capital to small and mid-sized French digital businesses.

**Today:** crypto-native and RWA-adjacent yield assets — stablecoin strategies (`USDyc`, `USDn2` vaults), Ethena products, delta-neutral strategies, and blue-chip L1 collateral (BTC, XRP, XLM) in OctoLend.

#### Mechanics — the original Credit Protocol (documented, now retired)

- **On-chain securitization flow:** Each real-world asset is tokenized as an **NFT** representing the asset on-chain. The NFT is valued, and the originator pledges it as collateral to borrow from a lending pool. On drawdown a **financing token (LAT)** is minted to the pool — *"Each LAT corresponds to each financing and is backed by locked collaterals (collateral assets are segregated in an SPV)."* Repayments route back to the pool; when a financing is fully repaid the **LAT is burned and the locked collateral is returned to the originator off-chain**. ([Archived docs, 2025-09-08](https://web.archive.org/web/20250908052309/https://docs.untangled.finance/docs/category/onchain-private-credit/))
- **Tranching — exact naming and behaviour** ([archived Pool-tranches doc, 2025-07-14](https://web.archive.org/web/20250714172612/https://docs.untangled.finance/docs/user-documentation/Untangled-Pools/Pool-tranches/)):
  - **JOT — Junior Obligation Token.** The junior tranche (or unitranche if only one token is issued). Holders earn *"a variable return based on residual cash flow."* JOT is the **first-loss capital**. *"A pool needs to maintain a minimum JOT amount as a minimum first loss (or first loss buffer)."* First-loss capital can be supplied by anyone, but the Pool Admin can require a minimum JOT contribution **from the originator** to align interests.
  - **SOT — Senior Obligation Token.** The senior tranche. Holders *"earn a fixed interest rate through the increase in SOT token prices (interest accruals)."* Accrued interest is **not** added to the SOT balance — it accrues into the SOT price/exchange rate, and is affected by pool reserve utilization (TradFi "cash drag") and by NAV movements in the underlying collateral.
  - **No maturity.** *"There is no duration for pool tokens, i.e., perpetual — as long as investors keep money in the pool they will earn a return."* Investment periods were enforced through **off-chain agreements**, not on-chain.
  - **Unitranche pools** (JOT only, 100% first-loss ratio) share all income and losses pro rata. Note the documented subtlety: a unitranche pool that holds *tokenized senior tranches of other securitizations* as collateral issues a token that is *"in effect a senior token"* despite being labelled JOT.
- **Default / recovery waterfall:** *"Income from the tranched pool asset will first be accrued to SOT holders at a fixed rate. Any remaining income will go towards JOT investors. If a pool suffers losses from its assets the losses will first be absorbed by JOT tranche before SOT tranche being affected."*
- **Redemption:** **Epoch-based, not first-come-first-served.** *"Withdrawal requests are queued during an epoch and executed at the epoch's end. This distribution mechanic is more equitable compared to 'first come, first serve' as RWAs are illiquid and there isn't a secondary market for tranched tokens."*
- **Valuation:** NAV-driven token pricing, with dedicated docs for "Asset valuation," "Interest Rate Calculation," and "From NAV to token price."
- **Legal issuer / SPV:** the Karmen pool was *"structured under Luxembourg's securitization laws"* with a **debt ceiling of $6 million USDC**. Collateral assets are *"segregated in an SPV."* ([CoinDesk, 2024-05-02](https://www.coindesk.com/business/2024/05/02/tokenized-private-credit-platform-untangled-opens-its-first-usdc-lending-pool-on-celo)) The **exact Luxembourg compartment/vehicle name is UNVERIFIED** — it is not named in any source I could retrieve.
- **What the token legally represented:** a collateralized debt note / tranche interest in a Luxembourg securitization compartment, sold to accredited investors.

#### Compliance / identity model

- **Permissioned.** The archived docs carry a dedicated "Verification Process" page whose summary line is *"What is UID?"* — Untangled used a **UID** (on-chain identity credential) to gate pool participation. Full mechanics: **UNVERIFIED** (page not preserved).
- **Accredited investors only** for the Karmen pool. ([CoinDesk, 2024-05-02](https://www.coindesk.com/business/2024/05/02/tokenized-private-credit-platform-untangled-opens-its-first-usdc-lending-pool-on-celo))
- **Token standard:** **ERC-20** — *"Credit investors who add liquidity into a pool receive a pool-specific ERC-20 token"* — plus **ERC-721 NFTs** for the tokenized assets and the LAT financing tokens. Transfer restriction was enforced through the UID/whitelist layer rather than through ERC-1400 or ERC-3643.
- **Jurisdiction:** company **UK-based**; issuance vehicle **Luxembourg**; docs copyrighted to **"Untangled Foundation."**

#### Chains

- **Original:** launched on **Celo** (early October 2023), with **Polygon** and **Ethereum** planned/delivered via **Chainlink CCIP**.
- **Current, with live contract addresses** ([docs.untangled.finance/docs/Intro/Addresses](https://docs.untangled.finance/docs/Intro/Addresses/)):

| Chain | Contract | Address | Type |
|---|---|---|---|
| Arbitrum | USDn2 | `0x4a3F7Dd63077cDe8D7eFf3C958EB69A3dD7d31a9` | Vault |
| Stellar | USDyc | `CBLC4NWJPBHWPXDL4TTXDZJLVZ2JFWMVZHQNI4MLZRNKYGIKGX6K4DMA` | Vault |
| Celo | USDyc | `0x2A68c98bD43AA24331396F29166aeF2Bfd51343f` | Vault |
| Celo | VaultFactory | `0x73eaCd32271F297C9427Aa29C0517a18daD8dbB6` | Factory |
| Celo | ModuleFactory | `0xbDC819f7c26C02A4954c910D00a51660B08f6155` | Factory |
| Polygon | USDyc | `0x3f48e00cfeba3e713db8bc3e28d634578c553e32` | Vault |
| Polygon | VaultFactory | `0x2562883f006d04cCc2907635E38089fBFc6BE45b` | Factory |
| Polygon | ModuleFactory | `0x974e1F25ae092116314bA02964625deD74a0Bc9e` | Factory |

So: **Celo, Polygon, Arbitrum, Stellar** live today; Ethereum historically.

#### TVL / AUM — exact, three separate DefiLlama entries

All retrieved 2026-08-05 from [api.llama.fi/protocols](https://api.llama.fi/protocols) and the per-protocol endpoints.

| Entry | Slug | Chains | TVL (2026-08-05) | Peak | Listed |
|---|---|---|---|---|---|
| **Untangled old** (original credit protocol) | `untangled-old` | Celo | **$12.02** (borrowed: $6.97) | $267,686 (2024-12-10); borrowed peak $263,611 (2024-09-25) | 2024-05-13 |
| **Untangled Vault** | `untangled-vault` | Celo, Polygon, Arbitrum | **$151,318.22** (Celo $144,459.81; Polygon $5,597.20; Arbitrum $1,261.21) | $300,087 (2026-01-12) | 2025-01-14 |
| **Untangled RWA** | `untangled-rwa` | Stellar | **$151,523.76** | $153,976 (2026-06-05) | 2026-05-28 |

**Combined TVL ≈ $302,842** (derived: sum of the three, 2026-08-05).

The `untangled-old` series tells the story precisely: it first appears 2024-05-13 at $137,530, peaks at $267,686 on 2024-12-10, and by its last meaningful datapoint on 2025-06-11 has collapsed to **$12** — i.e. **the original tokenized private-credit pool was fully redeemed/closed around mid-2025**. Peak outstanding credit through that pool was **$263,611** — well under the $6M Karmen debt ceiling and orders of magnitude below the €100M facility that was discussed.

DefiLlama's own descriptions of the two RWA entries are identical and still describe the old thesis: *"Untangled is an institutional-grade RWA credit protocol for fintechs around the world. The protocol has pioneered the first RWA credit oracle infrastructure, enabling dynamic pricing of RWAs with AI-driven risk models and zero-knowledge proof."* The Vault entry is categorized *"Onchain Capital Allocator."*

#### Feature list — what a user can DO today

- **OctoVault:** deposit stablecoins into non-custodial, cross-chain automated vaults; curators construct and rebalance structured yield strategies mixing RWAs and crypto-natives; on-chain accounting; a single interface aggregating multiple vaults (including third-party ones).
- **OctoLend** (Stellar/Soroban) — three modules per the whitepaper ([docs.untangled.finance/docs/OctoLend/whitepaper](https://docs.untangled.finance/docs/OctoLend/whitepaper)):
  - **Earn Vault (Vault V1):** permissionless, non-custodial, aggregates yield from Stellar protocols, issues a composable **SAC share token**.
  - **Lending Market:** isolated single-collateral/single-loan-asset pools; each market is itself a Soroban vault issuing LP shares; interest, repayment and liquidation fully on-chain. Core parameters (IRM config, liquidation params) set once at initialization; a limited set (oracle, fees, pause state) updatable by an authorized admin.
  - **Interest Rate Model:** utilization-aware controller with an internal *"stress memory"* that escalates rates predictably under stress.
  - **Collateral Delegation:** a dedicated Collateral Vault lets curators **delegate first-loss collateral to trusted borrowers** under on-chain policies (minimum collateral, allocation caps, delegation fees) — explicitly framed as *"decentralizing underwriting"* by separating capital provision from credit selection.
  - Optional reward layer (OCTO or other assets), with off-chain accounting and **Merkle-based** on-chain distribution.
- **OctoGear:** one "Prime Account" to trade, borrow and earn across **Polymarket and Hyperliquid** — leveraged prediction-market trading.
- **Credio** (`credio.network`): risk analytics, real-time monitoring, risk oracles, and reserve validation delivered **via zero-knowledge proof**.
- **Earn (retail-facing):** deposit stablecoins directly or via wallets into risk-matched vaults; BTC/XLM/XRP holders can access borrow products.

#### Fee model

**UNVERIFIED in specifics.** The published model references curator/delegation fees, market-level fee settings adjustable by an authorized admin, and vault management fees. No fee schedule (management %, performance %, delegation fee %) is published in the retrievable documentation. Untangled also states it *"builds and advises on yield strategies"* — i.e. part of the revenue is advisory/asset-management, not protocol fees.

#### Customers / counterparties named

- **Karmen** — French fintech lender; the collateral originator for the flagship Celo pool.
- **Fasanara Capital** — London-based institutional asset manager and fintech-lending investor; **lead investor and strategic backer**; the docs state Untangled is *"Backed by Fasanara Capital"* and specialises in strategies developed with it. Fasanara's network was described as providing access to **"over 130 verified asset originators across 60 countries."** ([tech.eu, 2023-10-11](https://tech.eu/2023/10/11/untangled-finance-to-tokenise-private-credit-assets-with-135m-funding/))
- **The Credit Collective** — Celo ecosystem development organization; early investor in the Karmen pool.
- **Celo Foundation** — ecosystem partner (Isha Varshney quoted at launch).
- **Current partner logos on untangled.finance:** Arbitrum, Celo, **Ethena**, Gami, **Fasanara**, **Moody's**, Polygon, Stake Capital, Thaw Digital, **Stellar**.
- **Founders:** **Quan Le** and **Manrui Tang**. Company UK-based.
- **Funding:** **$13.5M**, announced **2023-10-11**, **led by Fasanara Capital**. Other participants not disclosed in the source. ([tech.eu](https://tech.eu/2023/10/11/untangled-finance-to-tokenise-private-credit-assets-with-135m-funding/))

#### Limitations, criticisms, incidents

- **The private-credit product never achieved meaningful scale.** Peak on-chain credit outstanding: **$263,611** (2024-09-25). Against a **$6M** pool debt ceiling and a discussed **€100 million (~$107M)** senior facility with Karmen that *"remains unfinalised."* The realised business was roughly **0.25%** of the announced ambition.
- **Complete pivot away from the funded thesis.** A company that raised $13.5M in 2023 to tokenize private credit now runs stablecoin vaults, a Stellar lending market, and a **leveraged prediction-market prime brokerage** — a very different risk business.
- **Chain migration churn.** Celo → Polygon/Ethereum via CCIP → now principally Stellar/Soroban. The three overlapping DefiLlama entries are an artifact of repeated re-architecture.
- **Current TVL is negligible** (~$303K total). The Stellar entry ($151.5K) has been essentially flat since listing (+$75 in ten weeks), suggesting seed liquidity rather than organic demand.
- **Perpetual tranche tokens with off-chain-enforced investment periods** were a structural weakness in the original design: on-chain the tokens had no maturity, but the actual lockup lived in side agreements — a mismatch between the on-chain and legal reality.
- **No defaults, exploits, or regulatory actions found.** DefiLlama records 2 audits for the RWA entries and **0 for Untangled Vault**. **UNVERIFIED:** whether the `untangled-old` pool wound down through orderly repayment or through a negotiated exit.

#### Composability

**Split.** The original credit protocol was a **walled garden** (UID-gated, accredited-only, epoch-gated redemptions, no secondary market — the docs state plainly *"there isn't a secondary market for tranched tokens"*). The current products are **genuinely DeFi-composable**: permissionless Earn Vault, a composable SAC share token on Stellar, ERC-4626-style EVM vaults, and integration with Ethena and Polymarket/Hyperliquid.

---

### Polytrade

#### What it actually is

Polytrade launched in 2021 as an invoice-factoring / trade-finance lending protocol on Polygon — SMEs uploaded verified export invoices, insurers and originators underwrote them, and lenders supplied stablecoins to a "Lender Pool" for yield. Over 2023–2024 it abandoned lending and rebuilt as an **RWA marketplace/aggregator** — a single storefront to discover, buy, fractionalize, trade and leverage tokenized real-world assets sourced from other protocols across many chains, powered by its own proposed token standard **ERC-6960 (EIP-6960, "Dual Layer Token")**. **As of 2026-08-05 the product is dead.** The marketplace, docs and app subdomains no longer resolve in DNS, the blog's hosting account was suspended, and `polytrade.finance` serves a single holding page announcing an unreleased, unrelated AI product.

#### Current status — precise, with evidence

- **`polytrade.finance` is now a teaser page.** Retrieved 2026-08-05, the entire page content is: *"Polytrade — est. soon — **Polytrade//Next** — Something new is taking shape — **AI-native from the ground up.** A brand-new Polytrade, built to think. It arrives soon."* Jina reports a page `Published Time` of **2026-07-16**.
- **Core subdomains do not resolve.** DNS queries against 8.8.8.8 on 2026-08-05: `app.polytrade.finance` → **no record**; `docs.polytrade.finance` → **no record**; `market.polytrade.finance` → **no record**. Only `polytrade.finance` (76.76.21.21) and `www.polytrade.finance` (Vercel) resolve. Jina Reader independently returned `Domain 'app.polytrade.finance' could not be resolved` and the same for `docs.polytrade.finance`.
- **The blog host was suspended.** The Wayback Machine's most recent capture of `blog.polytrade.finance` is **`/cgi-sys/suspendedpage.cgi` on 2026-02-14** — a cPanel account-suspended page. The last real blog content captured is from **2026-01-28**.
- **Teardown timeline** (Wayback captures of `polytrade.finance`): full marketplace site live and unchanged on **2026-02-07**; still live on **2026-05-16** but with a new banner reading *"New and improved Polytrade is coming"*; by **2026-07-16** reduced to the "Polytrade//Next" holding page. So the shutdown of the marketplace occurred between **mid-May and mid-July 2026**.
- **Engineering stopped a year earlier.** GitHub org `polytrade-finance` (11 repos): most recent push is `marketplace-sc` on **2025-07-18**; `staking-sc` 2024-11-15; `dual-layer-token` (the ERC-6960 reference implementation) 2023-09-01; `lenderpool-v3` 2023-05-15. ([api.github.com/orgs/polytrade-finance/repos](https://api.github.com/orgs/polytrade-finance/repos))
- **On-chain TVL has been ~$7 for over two years.** DefiLlama `polytrade`: $7.89 on 2026-08-05, and $7 at every quarterly checkpoint back through 2024-06-30. Peak was **$189,781 on 2022-08-05**. ([api.llama.fi/protocol/polytrade](https://api.llama.fi/protocol/polytrade))

**Conclusion on status: the lending protocol died in 2022–2023; the RWA marketplace died in mid-2026.** No wind-down notice, no user communication, no migration path published. I found **no evidence of an exit scam or misappropriation** — the token still trades and the domain is still controlled — but also no evidence of an orderly shutdown.

#### Asset classes tokenized

- **v1 (lending):** export/trade **invoices** and trade receivables from SMEs, insured and originated by third parties.
- **Marketplace era:** an aggregation layer rather than an issuer. The site advertised **"5,000+ RWAs" across "10+ chains"** spanning: Trade Finance, Real Estate, Structured Credit, Collectibles, Treasuries, Equities, Bonds, luxury items, music royalties (via **Anotherblock**), and "Car Loans — Coming Soon." ([Wayback capture 2026-02-07](https://web.archive.org/web/20260207095432/https://polytrade.finance/))
- **Contract-level asset types** (from `marketplace-sc`): **Invoice Assets** (fixed APR + due date, fractionalizable, claimable at maturity), **Property Assets** (created via third-party business logic, due date + property info, issuer settles at a custom price post-maturity), and **Wrapped Assets** (whitelisted ERC-20/721/1155 wrapped into ERC-6960 and fractionalized). ([github.com/polytrade-finance/marketplace-sc](https://github.com/polytrade-finance/marketplace-sc))

#### Mechanics

- **Origination (v1):** an SME uploaded an invoice; it was verified and underwritten; an advance was paid against it; the buyer's payment at maturity repaid the pool.
- **Origination (marketplace):** Polytrade did **not** originate. Asset originators listed assets; per the marketplace's own copy, *"Assets on the marketplace are custodied with the asset originator and protected by a first loss pool provided by the asset originator."* This is the single most important structural fact about the marketplace: **Polytrade held no collateral and provided no credit support — both custody and first-loss sat with the third-party originator.**
- **Funding:** buyers purchased fractions of ERC-6960 assets with ERC-20 tokens through the Marketplace contract, which implemented an on-chain listing mechanism plus **private offers via EIP-712 signatures**.
- **Tranching:** none at the Polytrade level. Any tranching lived inside the underlying originator's structure.
- **Default / recovery waterfall:** delegated entirely to the originator's first-loss pool. Polytrade published no waterfall.
- **Redemption / maturity:** Invoice Assets carry a fixed APR and a due date at which the owner can claim; rewards are pro-rated by the timing of purchase through to the due date. Property Assets settle at a custom price set by the issuer after the due date. Holders of **100% of a wrapped ERC-6960 asset can unwrap back to the original standard permissionlessly**; custody of wrapped assets sits in a *"non-upgradable and audited wrapper contract."*
- **Legal issuer / SPV:** **Polytrade itself was not the issuer.** Two entities appear in its own footers: head office **"2803, JBC5, JLT, Dubai"** (Jumeirah Lakes Towers, UAE) and **"Intershore Chambers, Road Town, Tortola, British Virgin Islands."** The BVI address is the classic registered-agent address used for the token-issuing entity. **UNVERIFIED:** the exact registered company names in either jurisdiction.
- **What the token legally represented:** an ERC-6960 fractional interest in an asset whose legal title and custody remained with a third-party originator. Enforceability against the underlying asset: **UNVERIFIED** — no offering documents are retrievable.

#### Compliance / identity model

- **v1** planned *"Shifting to on-chain KYC — DID"* and non-custodial wallets per the archived Lender V2 GitBook. ([archived polytrade.gitbook.io](https://web.archive.org/web/20230601/https://polytrade.gitbook.io/polytrade/))
- **Marketplace:** *"Whitelist is Open"* — a whitelist gate existed, but the marketplace was marketed to retail worldwide with fractional ownership as the headline benefit, and offered multi-language support (English, Vietnamese, Spanish, Bahasa Indonesia). This is a materially looser posture than Credix/Untangled/Huma Institutional.
- **Token standard: ERC-6960 / EIP-6960 "Dual Layer Token" (DLT)** — Polytrade's own proposed standard. Structure: a **`mainId`** representing the primary asset type and a **`subId`** representing unique attributes or variations, allowing many heterogeneous assets and their sub-variants inside a single contract. Key functions: `setApprovalForAll`, `safeTransferFrom`, `approve`, `subBalanceOf`, `balanceOfBatch`, `allowance`, `isApprovedForAll`. It is **not** a compliance standard — it has no built-in transfer restriction, identity registry, or forced-transfer capability, unlike ERC-1400 or ERC-3643. ([github.com/polytrade-finance/dual-layer-token](https://github.com/polytrade-finance/dual-layer-token))
- **Accredited-investor rules:** none published. **UNVERIFIED.**

#### Chains

- **DefiLlama tracks only Polygon** for the protocol.
- **TRADE token is deployed on five chains** ([CoinGecko](https://api.coingecko.com/api/v3/coins/polytrade), 2026-08-05): Ethereum `0x6e5970dbd6fc7eb1f29c6d2edf2bc4c36124c0c1`; Polygon `0x692ac1e363ae34b6b489148152b12e2785a3d8d6`; Base `0x72e1868f8eb8f9fb86455c10e72aa4b24774a5a3`; BNB Chain `0xb75ba7ef520a5bd0a5d01108060be269642c4601`; Arbitrum `0xe22c452bd2ade15dfc8ad98286bc6bdf0c9219b7`.
- Marketplace claimed **"10+ chains"** of asset coverage; a Horizen EON integration appears in the blog archive. Full list: **UNVERIFIED**.

#### TRADE token — exact

All from [CoinGecko API](https://api.coingecko.com/api/v3/coins/polytrade), retrieved **2026-08-05T02:52:29Z**:

- Price: **$0.03648044**
- Market cap: **$3,647,947**
- FDV: **$3,647,947** (identical — fully circulating)
- Circulating supply: **100,000,000**; total supply **100,000,000**; max supply **100,000,000**
- All-time high: **$3.03 on 2024-04-01** → **−98.80%** from ATH (derived)
- DefiLlama `mcap` for the protocol on the same date: **$3,666,554** (cross-check, consistent)

**Utility:** staking (`staking-sc`), marketplace fee discounts, "Earn XPs" loyalty program, and the Reflections NFT program. Whether any of these still function post-teardown: **UNVERIFIED** (the app that hosted them no longer resolves).

#### TVL / volume

- **Current TVL: $7.89** on Polygon (2026-08-05) — [api.llama.fi/protocol/polytrade](https://api.llama.fi/protocol/polytrade)
- **All-time peak TVL: $189,781** (2022-08-05) — same source
- First datapoint: $3 on 2022-07-07; DefiLlama listing date 2022-12-20.
- **Cumulative invoice volume financed: UNVERIFIED.** Polytrade published cumulative figures in blog posts and marketing decks that are no longer retrievable (blog host suspended, docs domain dead). I decline to state a number.
- **Marketplace volume: UNVERIFIED.** The "5,000+ RWAs / 10+ chains" claim is an inventory count, not a volume figure, and was self-reported.

#### Feature list — what a user could DO (all now inaccessible)

Marketplace (discover / compare / buy / fractionalize / trade / leverage RWAs across chains, plus secondary sales of previously illiquid assets); Loyalty Portal + "Earn XPs"; **RAGMI**; **Option-Style Dibs** (marketed as *"Be Bullish without the downside"*); **DROPS**; **Anotherblock** music-royalty assets; **Reflections NFT**; **$TRADE staking**; RWA raffles; "Become an Asset Originator" onboarding.

#### Fee model

Per the `marketplace-sc` **Fee Manager**: the admin sets fees *"for the initial purchase and trading of all ERC6960 assets through the Marketplace,"* configurable as defaults for a predefined set of assets or specified per `mainId`/`subId`. There is also a `fees.polytrade.finance` subdomain in the archive. **Actual fee rates: UNVERIFIED.**

#### Customers / counterparties named

- **Anotherblock** — music royalties.
- **Horizen EON** — chain integration (from blog archive titles).
- **MTN** — listed as a partner on the marketplace homepage.
- Endorsement quotes on the site from **Sandeep Nailwal** (co-founder, Polygon) and **"Jakob"** (co-founder, unnamed org — likely Jakob Kronbichler of Clearpool, **UNVERIFIED**).
- Blog archive references AMAs with **Goldfinch, Maple, Clearpool** (*"RWAs Assemble: Private Credit Chapter"*).
- **Founder/team:** the commonly cited founder is **Piyush Gupta**. I could **not verify this from a primary source** in this session (the About page is archived but was not retrieved in full, and LinkedIn is not accessible). **UNVERIFIED.**
- **Funding history: UNVERIFIED** — no primary source retrieved.

#### Limitations, criticisms, incidents

- **Two consecutive product deaths.** The v1 lending pool went to ~$7 TVL by 2022–2023 and never recovered; the marketplace pivot then died in mid-2026.
- **TRADE is down 98.8% from ATH** with a $3.6M market cap — the token has no remaining product to accrue value from.
- **Total loss of documentation and disclosure.** With `docs.` and `app.` de-registered and the blog host suspended, holders of any outstanding ERC-6960 positions have **no published redemption path**. This is the most serious criticism: assets were sold as fractional claims and the interface, documentation and support channel have all been removed.
- **No first-loss and no custody at the protocol level.** By its own admission, custody and first-loss sat with each originator. Polytrade was a storefront; if an originator failed, Polytrade had no mechanism to make buyers whole.
- **ERC-6960 has no compliance layer**, yet was used to fractionalize instruments (structured credit, bonds, equities) that are securities in most jurisdictions, marketed to a global retail audience.
- **Silent shutdown.** No announcement; the site went from "New and improved Polytrade is coming" to an unrelated AI teaser.
- **No exploit, hack, default or regulatory action found.** DefiLlama records 2 audits; `marketplace-sc` names **ImmuneBytes** as the auditor.

#### Composability

**Nominally composable, practically not.** ERC-6960 is a permissionless ERC-20/721/1155 hybrid with no transfer restrictions, and the wrapper allows permissionless unwrapping at 100% ownership — genuinely open by design. But no external protocol integrated ERC-6960 at scale, there was never meaningful secondary liquidity, and with the app and docs gone the assets are now effectively stranded.

---

### Huma Finance

#### What it actually is

Huma Finance is a **PayFi network**: an on-chain credit protocol that funds short-duration, real-world *payment* receivables — cross-border settlement pre-funding, card-payment settlement float, trade finance, payroll advances and DePIN receivables — by lending stablecoins to licensed payment institutions against those receivables, and passing the resulting fee income back to liquidity providers as yield. The defining characteristic is **duration**: capital recycles every **1–5 days**, so a modest pool generates very large cumulative transaction volume. It ships in two forms: **Huma 2.0** (permissionless, Solana, retail, launched 2025-04-09) and **Huma Institutional** (permissioned, KYB/KYC + accredited-investor gated, with full structured-finance machinery — senior/junior tranches, 30/360 calendars, and up to 16 layers of first-loss cover).

#### Current status

**Operating and growing.** DefiLlama TVL is at an all-time high on the day of research, the blog published as recently as 2026-06-23, and the protocol executed a significant tokenomics restructuring in April 2026.

- **TVL: $219,355,660** on Solana (2026-08-05) — an **all-time high** on DefiLlama's series, which begins 2026-05-27 at $167,592,451. ([api.llama.fi/protocol/huma-finance-v2](https://api.llama.fi/protocol/huma-finance-v2))
- Growth over the tracked window: $167.6M (2026-05-27) → $180.1M (2026-06-30) → **$219.4M** (2026-08-05); +3.49% in 7 days.
- Recent blog cadence: 2026-06-23 (PST live on Fluid via Chainlink), 2026-04-30 (adopting Chainlink CCIP), 2026-04-17 (tokenomics upgrade), 2026-01-12 and 2026-01-08 (Defensive Looping / Huma Prime).

**⚠️ Access restriction observed directly:** both `app.huma.finance` and `institutional.huma.finance` returned *"**Access Restricted** — Sorry, Huma Finance is not available in your region"* when fetched from this research host on 2026-08-05. The host IP geolocates to **Prayagraj, Uttar Pradesh, India** (106.219.172.40, AS24560 Bharti Airtel) per [ipinfo.io](https://ipinfo.io/json). **India is geoblocked.** Which other jurisdictions are blocked — including whether the US is blocked — is **UNVERIFIED** from this vantage point.

#### Asset classes financed

Per [huma.finance](https://huma.finance/) and [docs.huma.finance](https://docs.huma.finance/llms-full.txt):

1. **Cross-border payment financing** — the core and largest use case. *"Settle cross-border payments instantly without pre-funding, eliminating delays, capital lockups, and unnecessary costs."* Huma advances the settlement amount so the payment institution does not have to park working capital in destination-country accounts.
2. **Stablecoin-backed cards** — card-payment settlement float.
3. **T+0 settlement** for institutions.
4. **Trade finance** — supplier payment acceleration.
5. **DePIN financing** — capital for decentralized physical infrastructure networks.
6. **Payroll advances** (named in the docs' asset list).

#### Mechanics

**Huma Institutional — the full structured-finance stack** ([docs.huma.finance](https://docs.huma.finance/llms-full.txt)):

- **Pool types (three):**
  - **Revolving Credit Line** — borrower approved for a credit limit; borrow and repay repeatedly while staying under limit and paying on time.
  - **Receivable-backed Credit Line** — each drawdown requires presenting a receivable for approval; an **advance rate (<100%)** is applied to the receivable to determine the borrowable amount, which is then added to available credit.
  - **Receivable Factoring Credit** — the borrower factors a receivable and receives an advance payment as a percentage of the invoice amount.
- **Tokenization:** *"Allows real-world assets to be tokenized through **SPV structures**."*
- **Tranching:** senior and junior. *"If there's a default, senior tranche lenders receive payment first. The junior tranche… assumes a higher risk and earns a higher yield when things go smoothly. If there's a default, junior tranche lenders are paid after those in the senior tranche."*
- **First Loss Covers — up to 16 layers.** The initial three types, applied **in this order**: (1) extra collateral from the borrower; (2) insurance (*"listed for future consideration as the market is not yet prepared for comprehensive liquidity insurance"*); (3) a reserve fund provided by the Pool Owner and the Evaluation Agent.
  - **Loss coverage formula (exact):** `min(defaultAmount * firstLossCoverRate, firstLossCoverCap)`.
  - **Recovery waterfall (exact, and note it is the reverse of the loss order):** *"Distribution follows this order: the **senior tranche first, then the junior tranche, and finally, the first loss covers**."*
  - **Coverage sizing:** *"Typical coverage ranges from **2% to 10%** and rarely exceeds this rate."*
  - **Coverage growth mechanism:** a pool cannot be enabled until minimum coverage is met; thereafter **yield produced by first-loss cover must be reinvested into the cover**, and **until coverage reaches maximum, all admin fees (Huma Protocol, Pool Owner, Evaluation Agent) are automatically deposited into the first-loss cover** — explicitly to align admin interests with pool performance.
  - Withdrawals from first-loss cover are blocked unless `readyForFirstLossCoverWithdrawal` is `true`, *"typically only set to true after the pool has been closed."*
- **Modularity:** pluggable **Tranche Policy** (P&L rules between tranches), **Calendar** (TradFi 30/360 vs DeFi second-level accrual), **Yield Manager** (front-loaded, back-loaded, subscription fees), and **First Loss Cover**.
- **Automation — five OpenZeppelin Autotasks, all running every 5 minutes** via a Sentinel service-account wallet: **AutoPay** (pulls payment from borrower wallets for credits due within 2 days if funds and allowance suffice); **Close Epoch** (`processYieldForLenders` on both tranches → `closeEpoch` → `investFeesInFirstLossCover` → `payoutYield` on all first-loss covers); **Refresh Credit**; **Start Committed Credit**; **Submit Redemption Request** (auto-submits redemptions for lenders whose lockup has expired, where `autoRedemptionAfterLockUp` is enabled).
- **Roles:** Pool Owner, Pool Operators, **Evaluation Agent** (the underwriter), First Loss Cover Providers.

**Huma 2.0 — permissionless (Solana):**

- **Access:** no professional-investor status, **no KYC/KYB**. This is the explicit headline difference from Huma 1.0/Institutional.
- **Two modes:**
  | Mode | Stable Yield | Huma Feathers | Target user | LP token |
  |---|---|---|---|---|
  | Classic | **8% APY*** | `$` | Yield maxis | **PST** |
  | Maxi | **0% APY** | `$$$$$` | Huma maxis | **mPST** |

  *"Subject to monthly adjustments based on market conditions."* At launch (2025-04-09) Classic was **10.5% USDC APY**; the docs now show 8%. The homepage advertises **"Real Yield 12%–18%"** — a range that includes token rewards, not just the stable APY. Mode switching is instant and unlimited (gas only).
  **⚠️ mPST/Maxi mode was retired on 2026-04-17** — see Token section.
- **Lockups and multipliers:**
  | Lockup | Redemption | Base multiplier | Promotional (launch) |
  |---|---|---|---|
  | None | Anytime | 1× | 1× |
  | 3-month | After 3 months | 2× | **3×** |
  | 6-month | After 6 months | 3× | **5×** |

  Lockups can only be **extended, never shortened**. Multipliers are earned only via the Huma dApp or officially supported DeFi protocols.
- **Lockup enforcement is unusually strict and explicitly anti-circumvention:** *"Locked positions cannot be redeemed through the Huma DApp. Any attempt to bypass this via direct smart contract calls will be rejected. If redemption somehow occurs despite restrictions, **all Feathers earned from that position will be forfeited**."* Separately, transferring locked tokens — *"including actions like swapping on Jupiter or depositing into platforms like Kamino or RateX"* — retroactively reclassifies the transferred portion as unlocked and **reverts the bonus Feathers**. The docs give a worked example: a $1,000 3-month position at a 3× promo multiplier earning 3,000 Feathers/month, after swapping $700 on Jupiter, is recomputed as ($700 × 1×) + ($300 × 3×) = **1,600 Feathers**, with **1,400 revoked**.
- **Redemption:** no-lockup positions redeemable anytime, first-come-first-served, *"most redemptions completed within 1 business day, though it may take up to 7 days, per our SLA."* There is a **global daily redemption cap**, configurable, resetting at **00:00 UTC**; once hit, further requests that day are **rejected**. A planned future feature will allow paying a fee to bypass the cap. The documented escape hatch: *"LPs can redeem instantly by swapping via the PST-USDC pool on Jupiter / Meteora, as long as sufficient liquidity is available. These redemptions are not subject to Huma's Daily Redemption Cap."*
- **Off-chain infrastructure:** a **Price Oracle** service tracking PST price in real time, plus **off-chain autotasks** for redemption processing (all-or-nothing — *"if the pool lacks sufficient funds to cover a request in full, processing will pause until enough funds are available"*) and oracle refresh, and Web2 services for Feathers accounting.

#### Compliance / identity model

- **Huma 2.0:** permissionless — no KYC, no accreditation, no whitelist. Compliance is enforced **at the perimeter by geoblocking** (confirmed for India, above) rather than by on-chain identity.
- **Huma Institutional:** permissioned — KYB/KYC and professional-investor accreditation required.
- **Token standards:** **SPL** on Solana (PST mint `59obFNBzyTBGowrkif5uK7ojS58vsuWz3ZCvg6tfZAGw`; mPST mint `HUPfpnsaJtJGpJxAPNX1vXah7BgYiQYt1c2JMgMumvPs`) — PST is freely transferable and DEX-tradable, so **no on-chain transfer restriction**. EVM pools use standard ERC-20 tranche tokens (separate `SeniorTranche` and `JuniorTranche` contracts). Soroban contracts on Stellar.
- **Legal:** the only published legal documents are the [Terms of Service and Privacy Policy](https://app.huma.finance/terms-of-service) and the **[PayFi Strategy Memorandum (PSM)](https://agreement.huma.finance/PayFi_Strategy_Memorandum_(PSM).pdf)**. The docs confirm SPV structures are used for tokenization but **name no SPV entity and state no jurisdiction**. **The legal issuer of the Huma 2.0 LP position is UNVERIFIED.** The token issuer for $HUMA is the **Huma Foundation**; its jurisdiction is **UNVERIFIED**.

#### Chains — verified via published contract addresses

- **Solana** (primary): Huma program `HumaXepHnjaRCpjYTokxY4UtaJcmx41prQ8cxGmFC5fn`; Huma Institutional program `EVQ4s1b6N1vmWFDv8PRNc77kufBP8HcrSNWXQAhRsJq9`.
- **EVM** — the documented live pools are the **Arf 3-month** and **Arf 6-month** pools, each with `PoolConfig`, `JuniorTranche`, `SeniorTranche`, `PoolSafe`, `CreditManager` and `Credit` contracts (e.g. Arf 3-month `PoolConfig` `0xebf8D31C5492Dc93FC73a6AD136d47c45AB2C7a5`, `SeniorTranche` `0x4cdCedcF50266aD9ed809048BC9874320EC902bC`, `JuniorTranche` `0x483D02C11f8F1E31C267040A6C86AaB80c428BaB`). **The docs do not state which EVM chain these are on** — historically Celo and Polygon/Scroll. **UNVERIFIED.**
- **Stellar (Soroban):** ContractFactory `CBQHYENQ7ANK5UEUOGEL5CMLZV3LUPS4IVR3EHXMMVYQTNMFOGPTLXBC`, HumaConfig, PoolStorage, PoolManager, Pool, CreditStorage, CreditManager, Credit, and JuniorTranche/SeniorTranche (both listed with the **same address** `CDJ6AO57ZWBIDITDN32URXYQY6MTSFBNF6OFOCENRDE2MUB67UZKLKDP` — either a unitranche configuration or a documentation error; **UNVERIFIED**).
- **$HUMA token** deployed on **Solana** (`HUMA1821qVDKta3u2ovmfDQeW2fSQouSKE8fkF44wvGw`) and **BNB Chain** (`0x92516e0ddf1ddbf7fab1b79cac26689fdc5ba8e6`).
- **Chainlink CCIP** adopted for cross-chain yield on **2026-04-30**.
- DefiLlama tracks **Solana only**.

#### TVL / volume / defaults — exact numbers

| Metric | Value | As of | Source |
|---|---|---|---|
| TVL (DefiLlama) | **$219,355,660** | 2026-08-05 | [api.llama.fi/protocol/huma-finance-v2](https://api.llama.fi/protocol/huma-finance-v2) |
| Total Active Liquidity (self-reported) | **$240.1M** | 2026-08-05 | [huma.finance](https://huma.finance/) |
| Total Transaction Volume (self-reported) | **$16.5B** | 2026-08-05 | [huma.finance](https://huma.finance/) |
| On-chain transactions (docs, stale) | *"over $7 billion"* | undated | [docs.huma.finance](https://docs.huma.finance/llms-full.txt) |
| Monthly volume | **~$1B/month** | 2026-04-17 | [blog.huma.finance](https://blog.huma.finance/huma-build-to-last) |
| Liquidity providers | **100,000+** | 2026-04-17 | same |
| Real Yield range (self-reported) | **12%–18%** | 2026-08-05 | [huma.finance](https://huma.finance/) |
| Classic Mode stable APY (docs) | **8%** | current | [docs.huma.finance](https://docs.huma.finance/llms-full.txt) |
| Classic Mode APY at launch | **10.5%** | 2025-04-09 | [blog.huma.finance](https://blog.huma.finance/introducing-huma-2.0-permissionless-real-yield-on-solana) |

Note the **discrepancy between the homepage ($16.5B) and the docs ("over $7 billion")** — the docs are stale. Also note the April 2026 claim that Huma's ~$1B monthly volume **exceeds Visa's monthly stablecoin volume**.

**Defaults: UNVERIFIED.** Huma is widely described as having a zero-default record, but **I could not verify this from any Huma primary source in this session** — the FAQ page that would carry it is behind the geoblock, and the Dune dashboard ([dune.com/huma-finance/huma-overview](https://dune.com/huma-finance/huma-overview)) returned HTTP 500. I decline to assert a default rate.

**Historical earlier milestones** (single-source, secondary): *"$50 million in USDC deposited into Huma 2.0 by 53,400 depositors since its launch on April 9"* and *"$2.3 billion in credit originated… with $4.5 billion in total transaction volume"* — reported ~mid-2025 ([Chainwire](https://chainwire.org/2025/04/10/huma-finance-2-0-launches-on-solana-bringing-composable-real-yield-to-defi-users/), Messari).

#### $HUMA token — exact

From [CoinGecko API](https://api.coingecko.com/api/v3/coins/huma-finance), retrieved **2026-08-05T02:52:16Z**:

- Price: **$0.01970588**
- Market cap: **$34,166,393**
- FDV: **$197,113,804**
- Circulating supply: **1,733,333,333** — **17.33%** of the 10,000,000,000 total/max supply (derived)
- All-time high: **$0.115647 on 2025-05-26** → **−82.96%** (derived)
- All-time low: **$0.01107715 on 2026-02-26**
- TGE: the ATH date of 2025-05-26 and the tokenomics post's reference to *"shifting the first unlock from May 26 to Nov. 26, 2026"* (a 12→18-month cliff) together indicate a **TGE of 2025-05-26**. Stated as a derived inference, not a directly sourced fact.
- Staking rewards went live **2025-08-27** ([blog.huma.finance/huma-staking-rewards](https://blog.huma.finance/huma-staking-rewards)).

**Tokenomics restructuring, announced 2026-04-17** ([blog.huma.finance/huma-build-to-last](https://blog.huma.finance/huma-build-to-last)) — six changes, verbatim substance:

1. **Investor & team lockup extended by six months** — first unlock moved from **May 26, 2026 → Nov 26, 2026**.
2. **mPST (Maxi Mode) retired.** New deposits and switches disabled; auto-renew off; existing positions safe and redeemable/switchable at any time, with rewards accruing until **May 26, 2026** or lockup end, whichever is later. Stated reason: *"there's only about 2% of our liquidity utilizes it."*
3. **Staking decoupled from PST rewards.** The Staking Multiplier retired; standard HUMA staking yields continue but the PST boost is removed. Explicitly framed as *"to better comply with evolving global regulations."*
4. Vanguard badge merged into OG badge; holders of both get a **1.2× boost for 6 months**.
5. New HUMA utility and **deflationary mechanics** promised through 2026 — **no details published**.
6. **On-chain governance tools by Nov 26, 2026.**

The post cites **the GENIUS Act and CLARITY Act** as drivers. The disclaimer states: *"$HUMA is a utility and governance token intended solely for use within the Huma ecosystem."*

**Feathers → $HUMA conversion ratios** (the loyalty system, rebranded from the earlier rewards program): Season 0 **8.3**, Season 1 **23.5**, Season 2 **30** (subject to adjustment). From **October 2025** the system allocates $HUMA continuously and distributes at each airdrop season's end; **displayed APY is computed from the number of $HUMA rewarded and the 7-day average $HUMA price** — i.e. a material share of advertised "yield" is token-price-dependent, not payment-fee-derived.

#### Feature list — what a user can DO

**Huma 2.0 (retail):** deposit USDC → choose Classic (or, until April 2026, Maxi) → optionally lock 3 or 6 months for a Feathers multiplier → receive PST → extend lockup → switch modes → view portfolio and Feathers → refer friends (10% of referred Feathers for one year) → request redemption (or exit instantly by swapping PST on Jupiter/Meteora) → deploy PST across DeFi (below) → access the Data Room.

**Huma Prime** (announced 2026-01-08): a looping strategy vault built on **Defensive Looping™** — recursive borrowing against PST with three protections: automated leverage/deleverage based on DeFi supply and borrow rates; **primary-market redemptions to reduce liquidations from secondary-market depegs**; and isolated reserve mechanisms (marked "coming soon").

**Huma Institutional:** lenders deposit into senior or junior tranches; borrowers draw on revolving/receivable-backed/factoring credit lines, present receivables, make payments; Pool Owners/Operators configure pools; Evaluation Agents underwrite; First Loss Cover Providers post cover.

#### Fee model

- **Borrower side:** *"a daily fee (typically **6 to 10 basis points**) to access liquidity until it is repaid,"* with capital recycling every **1–5 days**. (Sources: [blog.huma.finance](https://blog.huma.finance/introducing-huma-2.0-permissionless-real-yield-on-solana), [Bybit Learn](https://learn.bybit.com/en/defi/what-is-huma-finance).) A derived illustration: 8bps/day over a 3-day cycle ≈ 24bps per turn; ~100 turns/year is where double-digit LP yields come from.
- **Protocol side:** the Yield Manager supports front-loaded, back-loaded and subscription fees, configurable per pool. Fees accrue to three admin roles — **Huma Protocol, Pool Owner, Evaluation Agent** — and, critically, **are force-reinvested into first-loss cover until coverage caps are reached** rather than being paid out.
- **Exact protocol take-rate / revenue split: UNVERIFIED.**

#### Customers / counterparties named

- **Arf** — the single most important counterparty. Arf is a licensed Swiss cross-border settlement provider that **merged with Huma**; the only EVM pools documented are the **"Arf 3-month Pool"** and **"Arf 6-month Pool."** Huma and Arf are presented as a single commercial entity in announcements. **The precise legal form of the combination (acquisition vs merger) and its date are UNVERIFIED.**
- **Circle** — Huma and Arf joined the **Circle Payments Network (CPN)** as a service provider and *"will become a credit…"* provider, announced **2025-10-10**.
- **Geoswift** — Huma, Arf and Geoswift launched **same-day settlement for marketplace sellers worldwide**, **2025-08-15**.
- **Obligate** and **Tradeflow** — partnership to expand access to **institutional trade finance**, **2025-12-12**.
- **Chainlink** — CCIP for cross-chain yield (2026-04-30); PST on **Fluid** powered by Chainlink (2026-06-23).
- **DeFi integrations:** **Jupiter** and **Meteora** (PST-USDC pool, seeded with initial liquidity by Huma and incentivized); **Kamino** (PST-USDC and mPST-USDC vaults, plus a "Huma Market" where users supply USDC/USDS, deposit PST, or borrow USDC/USDS against PST — with the constraint that *"Each wallet can either supply or borrow, but cannot do both"*; a weekly $HUMA reward budget is allocated and distributed by Kamino); **RateX** (PST → PT/YT structured positions for leverage and hedging, earning **2× Feathers** on all YT/LP activity); **Fluid**.
- **Strategic partners / backers** named in the docs: **Solana, Circle, Stellar Development Foundation, Galaxy Digital**. Homepage backer logos also include **Folius**, **Race Capital**, **Blockchain Founders Fund**, **Santiago Santos**, **Stellar**, and **Distributed Global** (partially legible).
- **Founders:** commonly reported as **Erbil Karaman** and **Richard Liu**. **UNVERIFIED** — not confirmed from a Huma primary source in this session.

#### Limitations, criticisms, incidents

- **Advertised yield is partly token-denominated.** The docs state plainly that APY is computed using the **7-day average $HUMA price**. With $HUMA down **~83% from ATH**, the reward component of headline yield has compressed severely even if the payment-fee component has not. The gap between the docs' 8% Classic APY and the homepage's "12%–18% Real Yield" is exactly this token component.
- **Emissions problem acknowledged by the team.** The April 2026 upgrade explicitly lists *"Reducing Emissions — Significantly"* as an objective, extends insider lockups by six months, and retires the staking multiplier — a set of moves that only makes sense against sustained sell pressure. Circulating supply is only **17.33%** of max, so **8.27 billion HUMA remain to be unlocked**, with the insider cliff now at **2026-11-26**.
- **Maxi Mode failed.** Retired after ~12 months at only **~2% of liquidity**.
- **Redemption is gated in three separate ways** — SLA of up to 7 days, a global daily redemption cap that outright rejects requests once hit, and all-or-nothing processing that pauses when the pool is short. The documented workaround is to sell PST on a DEX, which means **exiting at a market price that may be below NAV** precisely when redemptions are congested. Huma Prime's own design acknowledges this by listing *"primary-market redemptions to substantially reduce liquidations driven by potential depegs in secondary markets"* as a protection layer — i.e. **PST depegging is a recognized, designed-for risk**.
- **Retroactive reward clawback.** Feathers earned via lockups are **revoked** if tokens are transferred, including through the very DeFi integrations Huma promotes. A user can legitimately swap on Jupiter (an official integration) and lose previously accrued rewards.
- **Heavy off-chain dependency.** A centralized **Price Oracle** sets PST's price; five **Autotasks** executed by a single **Sentinel service-account wallet** drive epoch closing, yield payout, autopay and redemption processing. Feathers accounting is Web2. This is materially less trust-minimized than the "permissionless" framing implies.
- **Counterparty concentration.** The only named EVM pools are Arf pools, and Arf is Huma's own affiliate. A large share of the receivable flow appears to run through a related party — the credit risk is substantially **Arf's book**, not a diversified set of independent originators. **The exact concentration is UNVERIFIED.**
- **Opaque legal wrapper.** SPVs are referenced but never named or domiciled; the only investor-facing legal document is a PDF "PayFi Strategy Memorandum." An LP in Huma 2.0 has no identified issuer to look to.
- **Geoblocked** (India confirmed by direct observation, 2026-08-05).
- **Docs are stale** ("over $7 billion" vs a live homepage figure of $16.5B), which undermines their reliability as a disclosure surface.
- **Audits:** DefiLlama records **2**. No exploit or incident found.

#### Composability

**Genuinely DeFi-composable — the most composable protocol in this batch.** PST is a freely transferable SPL token with a seeded Jupiter/Meteora PST-USDC pool, a Kamino lending market (supply/borrow against PST), RateX PT/YT structured products, and a Fluid listing. This is real, functioning composability, not a claim. **Caveat:** using it can retroactively void lockup rewards, so the composability and the incentive design are in direct tension.

---

### Figure Technologies / Provenance Blockchain — deep dive

**By volume this is the largest real RWA operation in existence, and it is not close.** It is also the only one in this batch that is a profitable, SEC-reporting, Nasdaq-listed public company. This section is sourced overwhelmingly from **SEC filings retrieved directly from EDGAR** and **live Provenance chain data**, which is a materially higher evidentiary standard than the rest of the batch.

#### Corporate identity

- **Figure Technology Solutions, Inc.** — CIK **0002064124**; SIC **6163 (Loan Brokers)**; fiscal year end 12-31; auditor **KPMG LLP** (ratified 2026-06-04 by 454,618,693 votes for).
- **Tickers: `FIGR` on Nasdaq** and — uniquely — **`FGRS` on "OTC"** per EDGAR, which the company's own press releases render as **"Nasdaq: FIGR; OPEN: FGRS"**, i.e. its Blockchain Common Stock trading on its own ATS.
- **Business address:** 100 West Liberty St., Suite 600, Reno, **NV**.
- **State of incorporation:** EDGAR metadata records **DE**; however the 2026-06-10 merger 8-K describes the company as *"Figure Technology Solutions, Inc., a **Nevada** corporation."* Both are cited here without reconciliation. ([data.sec.gov/submissions/CIK0002064124.json](https://data.sec.gov/submissions/CIK0002064124.json); [8-K 2026-06-10](https://www.sec.gov/Archives/edgar/data/2064124/000149315226028126/form8-k.htm))
- **Employees:** approximately **602 full-time** as of 2025-12-31.
- **Board (elected 2026-06-04):** Michael Tannenbaum (CEO & Director), Adam Boyden, **Michael Cagney** (co-founder; the "Controlling Party"), David Katsujin Chao, Lesley Goldwasser, Sachin Jaitly, **Daniel Morehead** (Pantera), **June Ou**.
- **Shares outstanding at the 2026-04-09 record date:** 181,663,016 Class A; 37,893,047 Class B; **690,250 Blockchain common**.

#### What it actually is

Figure is a vertically integrated, blockchain-native consumer-credit and digital-asset business. It operates a **Loan Origination System (LOS)** used by itself and 300+ partner lenders to originate HELOCs (and DSCR and personal loans); records every asset natively on **Provenance Blockchain**; registers liens and eNotes in its own **DART** registry (replacing MERS); sells and trades those loans through **Figure Connect**, a blockchain-based whole-loan marketplace; securitizes them; and separately runs **Figure Markets**, an SEC-registered broker-dealer/ATS and digital-asset exchange where it lists **YLDS** (an SEC-registered yield-bearing stablecoin issued by a registered face-amount certificate company), **Democratized Prime** (a peer-to-peer collateralized lending marketplace), and — since February 2026 — **OPEN / Blockchain Common Stock**, natively issued public equity that trades 24/7 on its own ATS.

The company's self-description in the 10-K: *"Figure is building the future of capital markets using blockchain-based technology… we continue to develop dynamic, vertically-integrated marketplaces across the approximately $2 trillion consumer credit market and the rapidly growing approximately $3 trillion cryptocurrency and digital asset market."*

#### Exact cumulative origination volume on Provenance

**The single most-cited number, verbatim from the FY2025 10-K** (filed 2026-03-16, [figr-20251231.htm](https://www.sec.gov/Archives/edgar/data/2064124/000206412426000009/figr-20251231.htm)):

> *"Adoption of our technology has scaled significantly with every asset passing through Figure's system being recorded on Provenance Blockchain, which has accumulated **over $70 billion in both real-world and digital asset transactions since our launch in late 2018**. According to data from RWA.xyz, our real-world assets total value locked is approximately **$14 billion as of December 31, 2025** and our share of tokenized private credit is approximately **75%** based on the value of outstanding loans originated as of December 31, 2025."*

Note carefully: **$70B is cumulative transactions since late 2018** (real-world *and* digital asset, so it includes exchange activity), while **$14B is outstanding TVL at a point in time**. These are frequently conflated.

Other Figure-published cumulative figures:
- **"$19 billion of home equity loans" originated by Figure and partners to date** — IPO-period disclosure, September 2025. ([businesswire, 2025-09-10](https://www.businesswire.com/news/home/20250910400753/en/Figure-Technology-Solutions-Inc.-Announces-Pricing-of-Initial-Public-Offering))
- **"$25B+ in equity unlocked"** and **"253K+ households"** served — [figure.com](https://www.figure.com/) homepage, retrieved 2026-08-05 (undated on the page).

**Third-party cross-check** — [app.rwa.xyz/private-credit](https://app.rwa.xyz/private-credit), retrieved **2026-08-05**:
- **"Figure HELOC Token" ≈ $20.8 billion represented value** on the Provenance network — **the largest single tokenized asset in the market**.
- Whole tokenized-credit market on that date: **Distributed Value $7.03B** (−1.14% over 30 days); **Represented Value $36.45B** (+4.25%); **2,536 assets**; **191,142 holders**.
- Next-largest platforms by value: STOKR $1.3B (4 assets), Maple $973.9M (2), Centrifuge $746.2M (4), Realiz $500.0M (1), Hastra $490.4M (1).

**This is the criticism in numeric form:** Figure's $20.8B is *represented* value, not *distributed* value. The entire market's distributed value is $7.03B. See "Is it real DeFi?" below.

#### Operating metrics — full time series from SEC filings

**FY2025 vs FY2024** (10-K, in thousands):

| Metric | FY2025 | FY2024 | Change |
|---|---|---|---|
| Ecosystem volume | **$9,087,631** | $5,879,147 | +55% |
| Consumer loan marketplace volume | **$8,377,133** | $5,128,460 | +63% |
| — Partner-branded volume | $6,401,396 | $3,447,331 | +86% |
| — Figure-branded volume | $1,975,737 | $1,681,129 | +18% |
| Digital asset marketplace volume | $710,498 | $750,687 | −5% |
| **Figure Connect volume** | **$3,842,222** | $8,144 | **+47,082%** |
| Net revenue | **$506,865** | $340,885 | +49% |
| Net income | **$134,281** | $19,915 | +574% |
| Adjusted net revenue | $514,804 | $339,182 | +52% |
| Adjusted EBITDA | **$251,157** | $101,443 | +148% |

Also FY2025: home equity lending facilitated **~$8.3 billion, +62% y/y**; **307 active partners** at year-end; total stockholders' equity **$1.2 billion**; accumulated deficit **$187.0 million** (down from $320.9M).

**Q1 2026 vs Q1 2025** (10-Q filed 2026-05-15, [figr-20260331.htm](https://www.sec.gov/Archives/edgar/data/2064124/000206412426000029/figr-20260331.htm), in thousands):

| Metric | Q1 2026 | Q1 2025 |
|---|---|---|
| Ecosystem volume | **$3,720,418** | $1,577,710 |
| Consumer loan marketplace volume | $2,902,378 | $1,365,136 |
| — Partner-branded | $2,265,341 | $1,045,059 |
| — Figure-branded | $637,037 | $320,077 |
| Digital asset marketplace volume | $818,040 | $212,574 |
| Figure Connect volume | $1,611,840 | $477,904 |
| **Net take rate** | **3.8%** | 3.6% |
| Net revenue | $167,007 | $84,510 |
| Net income (loss) | **$45,047** | $(613) |
| Adjusted EBITDA | $82,696 | $28,344 |

**Q2/June 2026 preliminary** (8-K Ex-99.1, 2026-07-07, [ex99-1.htm](https://www.sec.gov/Archives/edgar/data/2064124/000149315226032386/ex99-1.htm), $ millions):

| Metric | Jun 2026 | May 2026 | Jun 2025 | Q2 2026 | Q1 2026 | Q2 2025 |
|---|---|---|---|---|---|---|
| Consumer loan marketplace volume | **$1,519** | $1,402 | $596 | **$4,259** | $2,902 | $1,838 |
| $YLDS in circulation | $556 | $557 | $4 | $556 | $598 | $4 |
| DP — Matched offers balance | $392 | $385 | $2 | $392 | $368 | $2 |
| DP — Borrower demand | $414 | $412 | $13 | $414 | $376 | $13 |
| DP — Available lender supply | $522 | $500 | $5 | $522 | $453 | $5 |

Q2 2026 consumer loan marketplace volume **+47% q/q, +132% y/y**.

**Latest weekly dashboard** ([figure.com/investors/metrics](https://figure.com/investors/metrics), as of **2026-08-02**) — Figure now publishes near-real-time metrics, updated **every Tuesday after market close**:

- Consumer loan marketplace volume: **week 2026-W31 $409m** (+14% w/w, +119% y/y); **August 1–2 month-to-date $59.7m**; **Q3 2026 to date $1.76b**
- July 2026: **+12% m/m, +100% y/y**
- **$YLDS in circulation: $630m**
- **Democratized Prime: Matched Offers $540m · Lender Supply $739m · Borrower Demand $548m**

**Loan characteristics, Q1 2026** (10-Q): Partner-branded HELOCs — term 295 months, customer rate 8.7%, FICO 754, average balance $98K. Figure-branded — term 294 months, rate 8.4%, FICO 750, average balance $101K. HELOCs were **over 98% of total loan originations** in FY2025.

**Unit economics:** median time from application to funding **10 days** vs an industry median of ~43 days; average production cost per loan **~$717** vs an MBA-reported mortgage industry average of **$11,109** (as of 2025-09-30).

#### How Figure Connect / the loan marketplace works

- **Launched June 2024.** It is *"an electronic marketplace that employs blockchain technology to directly connect sellers and buyers of loans."*
- **Traction:** **~$3.9 billion in HELOC volume transacted by third parties** and **48 total marketplace participants** (loan originators, buyers and investors) onboarded, as of 2025-12-31. FY2025 Figure Connect volume was **$3,842,222K** vs **$8,144K** in FY2024 — the product went from nothing to nearly half of all consumer loan marketplace volume in eighteen months, and by Q1 2026 it was **$1.61B of $2.90B (56%)**.
- **Commercial terms:** partners sign a contractual agreement for the right to use the LOS and Figure Connect in exchange for fees. Agreements are **fixed-term with auto-renewal**, **non-exclusive**, and **do not obligate partners to use the solutions**. *"The fees we earn from partners are based on the principal balance of each loan originated on our LOS and the principal balance of loans transacted on Figure Connect."*
- **Security interests are contractual, not statutory:** *"security interests reflected on the DART registry are recognized by Figure Connect participants via their assent to uniform **DART Participation Rules**."* Recognition of on-chain liens therefore depends on private rulebook adherence among marketplace members.
- **Guarantor Vehicle — the Sixth Street JV.** In February 2025 Figure formed **Fig SIX Mortgage, LLC** with **Sixth Street Partners**, capitalized **95% Sixth Street equity / 5% Figure equity**, to purchase HELOCs originated through the LOS and sold through Figure Connect. The vehicle *"is expected to wholly own the loans it purchases and subsequently sell these loans into Figure HELOC securitizations."* Combined committed equity: **up to $210.5 million**. As of 2025-12-31 Figure had contributed **$2.5 million** of a **$10.5 million** initial commitment.

#### DART — the electronic lien and eNote registry, and why it matters

**What the 10-K says:** *"DART is an electronic registry that tracks servicing rights and ownership of loans in the United States on Provenance Blockchain."*

**Adoption — the standout metric in the whole filing:** **87% of loans originated through the LOS used DART in FY2025, versus 2% in FY2024.** Loans originated by partners using DART accounted for **88% of Partner-branded loans** and **67% of all loans originated by the LOS** (including wholesale/brokered).

**Structure** (10-K): *"DART is part of a **dual registry** for real property records. **DART Collateral Manager LLC** acts as the **trustee** for platform-originated loans. DART Collateral Manager LLC facilitates and documents subsequent transfers. DART monitors all DART Collateral Manager LLC transactions and automatically updates the DART registry with real-time control changes. All DART records are stored on-chain."*

Note "dual registry": county recorder-of-deeds filings and UCC-1 financing statements remain **off-chain** — *"records of ownership filed with local recorder of deeds offices throughout the United States for real-estate secured loans, including HELOCs and DSCR loans, and the filing of UCC-1 financing statements with secretaries of state."* Everything else is on-chain.

**Why it matters** ([docs.provenance.io/learn/use-cases/dart](https://docs.provenance.io/learn/use-cases/dart)):
- DART is a **combined lien and eNote registry** — *"a universal control platform… to manage any controllable digital asset."*
- **It directly replaces MERS eRegistry**: *"In the traditional loan origination process, MERS eRegistry is used which charges fees for transactions, processing, membership, and renewals. DART directly replaces this software and minimizes registration fees paid out for transactions."* MERS is the incumbent US mortgage registry with effectively monopoly status — this is the most significant piece of financial-market infrastructure any RWA project has actually displaced at scale.
- **The legal basis is explicit:** *"DART's adherence to the safe-harbor control system requirements of **ESIGN**, the **Uniform Electronic Transactions Act (UETA)**, and the **Uniform Commercial Code** makes it not just a technologically advanced solution, but also a legally robust control platform."* This — "control" under UCC Article 9/12 and the ESIGN/UETA safe harbours — is what makes an on-chain lien perfectible rather than decorative.
- **Practical effect:** *"if a lender wishes to lend against a blockchain asset… Instead of placing the asset in a trust, the lender can use DART to perfect their interest and maintain control over the asset,"* enabling *"instantaneously-perfected trades on the Provenance Blockchain as digital tokens"* and same-day (T+0) pledging and sale.

DART is arguably the most important and most under-discussed component of the entire Figure stack: without a legally recognized control registry, tokenized loans cannot be pledged or sold on-chain with certainty of title.

#### Figure Markets exchange — what trades there

- **Regulatory status:** Figure is *"an **SEC-registered broker-dealer with authority to operate an alternative trading system (ATS)**,"* operating under SEC and FINRA rules. It holds **more than 180 lending and servicing licenses** and **48 money transmitter licenses**.
- **Custody model:** *"decentralized custody where investors remain in full control of their assets"* via **MPC wallets** — self/decentralized custody rather than exchange custody.
- **What trades:** BTC, ETH, SOL and other crypto; **YLDS**; **HASH**; tokenized real-world assets including tokenized real estate and credit pools described as *"unique tokenized real-world assets that will be exclusive to Figure Exchange"*; **Blockchain Common Stock (FGRS)**; and via **Democratized Prime**, HELOC-backed lending positions.
- **Products:** Figure Exchange (standard and "Pro Trade" interfaces); crypto-backed loans (fixed rate, 50% LTV, currently 8.91% interest / 9.999% APR); **Flex Rate** (borrow up to 75% LTV against a crypto portfolio, *"no term limits, no credit checks, and no delays"*); Democratized Prime.
- **Geographic restrictions:** crypto trading unavailable in **New York**; crypto loans unavailable in **DC, ID, IL, KY, MD, MS, SD, TX, VT, VA**; available internationally except sanctioned/restricted jurisdictions.
- **Volume:** Digital asset marketplace volume **$710,498K in FY2025** (down 5% y/y) but **$818,040K in Q1 2026 alone** (+285% y/y) — the exchange inflected sharply in 2026.
- **DefiLlama:** "Figure Markets Exchange" TVL **$1,571,823,856** on Provenance (2026-08-05); **peak $1,778,133,419 on 2026-07-23**; first datapoint $90,172,685 on 2025-07-29. So exchange TVL grew **~17× in twelve months**. ([api.llama.fi/protocol/figure-markets-exchange](https://api.llama.fi/protocol/figure-markets-exchange))
- **Revenue candour:** the 10-K states *"we did not generate material revenue from Figure Exchange"* in FY2025.
- **Custodian:** **Anchorage Digital Bank N.A.** under a Master Custody Service Agreement dated 2022-03-11 (amended 2024-01-04) with Figure Lending LLC, Figure Markets Credit LLC and FMC LFV LLC.

#### YLDS — the first SEC-registered yield-bearing stablecoin

##### ⚠️ Two materially different official descriptions exist

This is a genuine, documented conflict in Figure's own public materials, and it matters for anyone modelling the instrument.

**Description A — the SEC filings (authoritative; Figure Certificate Company's own audited/reviewed disclosure).** From FCC's Form 10-Q for the period ended 2026-03-31, filed 2026-05-15 ([fcc-20260331.htm](https://www.sec.gov/Archives/edgar/data/1974395/000197439526000008/fcc-20260331.htm)):

> *"Figure Certificate Company ('FCC' or the 'Company') is registered with the SEC under the Investment Company Act of 1940, as amended, as a **face-amount certificate company**. **Figure Transferable Certificates** ('Certificates') issued by FCC are **interest-bearing debt securities** that entitle the Certificate owner to receive at maturity a stated amount of money and an interest rate equal to **the overnight SOFR rate less 35 basis points, with a minimum of 0.00%**. The Certificates issued by FCC are **not insured by any government agency or other entity**. On **February 20, 2025**, FCC launched the Certificates, called **YLDS**, as digital asset securities that are issued, surrendered and/or transferred using blockchain technology."*

**Description B — Provenance's documentation** ([docs.provenance.io/learn/the-ylds-stablecoin](https://docs.provenance.io/learn/the-ylds-stablecoin), retrieved 2026-08-05):

> *"YLDS is a yield-bearing digital security issued by Figure Digital Asset Registration and Transfer Agent (DART), also known as a **tokenized deposit share**… Designed to represent a **1-to-1 interest in a deposit account at an FDIC-insured U.S. depository institution**, YLDS is backed by funds held in this account, making it redeemable 1:1 for USD, plus any accrued and unpaid interest."*

These cannot both be accurate characterizations of the same instrument: one is an **unsecured debt security of an operating company with no government insurance**, the other is a **1:1 claim on an FDIC-insured bank deposit**. **The SEC filing is the controlling legal document** and is dated later in the reporting cycle. I flag the conflict rather than resolve it; the Provenance doc may describe a restructured or successor product, or may simply be marketing-grade imprecision. **UNVERIFIED which is current as of 2026-08-05.**

##### Exact structure and registrations (Description A)

- **Issuer:** **Figure Certificate Company** (EDGAR name "Figure Certificate Co"), CIK **0001974395**, incorporated in **Delaware on 2023-04-13**, offices at 650 California Street, Suite 2700, San Francisco, CA 94108.
- **Ownership chain:** FCC → wholly owned by **Figure Technologies, LLC** (f/k/a Figure Technologies, Inc.) → wholly owned by **Figure Markets Holding, Inc.** → wholly owned by **Figure Technology Solutions, Inc.** (the Nasdaq issuer).
- **Investment Company Act registration:** file **811-23913**, effected by **Form N-8A filed 2023-10-24**. FCC is a **registered investment company** — a face-amount certificate company — and follows **ASC 946**.
- **Securities Act registration:** **Form S-1, File No. 333-275154**, originally filed **2023-10-24**, amended four times, **declared effective 2025-02-18** (Form EFFECT). Kept current by **POS AM** post-effective amendments (most recent effective 2026-04-24) and a continuous stream of **424B3** prospectus supplements (most recent 2026-06-30) and **497AD** advertising filings.
- **SEC exemptive order:** application **Form 40-APP, file 812-15654, filed 2024-11-07**. Per the parent's 10-K: *"FCC received an exemptive order from the SEC pursuant to **Section 28(c)** of the Investment Company Act that allows FCC to custody reserves maintained with respect to the face-amount certificates that FCC issues with one or more banks… subject to various conditions, including… that any such custodian will maintain such reserves in compliance with **Section 17(f)** and is authorized to **cure any default by FCC** with respect to the face-amount certificates by liquidating all or a portion of such reserves."*
- **Launch date: 2025-02-20.**
- **Yield mechanics:** interest = **overnight SOFR − 35 bps, floor 0.00%**. Interest is **accrued and reinvested as additional certificates** (the cash-flow statement shows "Issuance of certificates for re-invested interest"), and is presented as a **"provision for certificate reserve"** — i.e. an expense of FCC, not a distribution from a fund.
- **Qualified assets / Section 28 coverage** (FCC 10-Q): *"the Company is required to maintain qualified assets with a fair value that exceeds the total of (i) the minimum capital stock requirement of **$250,000** and (ii) a reserve for the future obligations."* As of **2026-03-31**, **qualified assets of $601.5 million exceeded the total reserve requirement of $599.7 million**. As of **2025-12-31**, **$329.5 million** vs **$328.8 million**. Coverage cushion is therefore **~0.3%** — thin by design.
- **Reserve composition:** **100% "Cash and cash equivalents"** — $601,524K at 2026-03-31 and $329,526K at 2025-12-31, with the balance sheet line reading *"Cash and cash equivalents (includes qualified assets of $601,524 and $329,526)."* No Treasuries, repo or money-market holdings are broken out.
- **No installment certificates:** *"No Figure Installment Certificates have been issued since inception."* Only the Transferable Certificates (YLDS) exist.
- **Going concern:** FCC operates on a **parent support letter** — *"The Company has obtained a commitment letter from its Parent for financial support… in the form of allowing invoices to be paid directly by the Parent… and periodically forgiving the Company's intercompany payable."* FCC's own equity is **$292 thousand** at 2026-03-31 against $601.8M of assets, with an accumulated deficit of $(4,638)K and a Q1 2026 net loss of $(963)K.

##### YLDS balance sheet (FCC 10-Q, in thousands)

| Line | 2026-03-31 | 2025-12-31 |
|---|---|---|
| Cash and cash equivalents (qualified assets) | 601,524 | 329,526 |
| **Total assets** | **601,847** | **329,803** |
| Fully paid certificates, **related parties** | **472,990** | **252,282** |
| Fully paid certificates, **third parties** | **125,057** | **75,911** |
| Accrued interest, related parties | 1,221 | 404 |
| Accrued interest, third parties | 438 | 199 |
| **Total certificate reserve** | **599,706** | **328,796** |
| Total stockholder's equity | 292 | 584 |

**⚠️ The most important disclosure in the YLDS filings: approximately 79% of YLDS outstanding is held by related parties** — $474,211K of $599,706K at 2026-03-31 (derived), versus $125,495K held by third parties. At 2025-12-31 the related-party share was ~77%. Q1 2026 gross flows: issuance to related parties **$263,725K**, to third parties **$266,727K**; surrenders by related parties **$45,131K**, by third parties **$218,294K**. There were also intra-period reclassifications: certificate transfers **from related party to third party $(41,899)K** and **from third party to related party $65,811K**.

**YLDS in circulation over time** (Figure's reported metric): $0 at 2024-12-31 → $2.7M at 2025-03-31 → **$328.2M at 2025-12-31** → **$598.0M at 2026-03-31** → **$556M at 2026-06-30** → **$630m at 2026-08-02**. Figure generated **$1.1 million in net interest income from YLDS in FY2025**.

##### YLDS regulatory positioning

- **Not a GENIUS Act payment stablecoin.** The 10-K is explicit: *"the regulatory treatment of fiat-backed stablecoins remains highly uncertain, particularly for stablecoins, such as YLDS, that are **not 'payment stablecoins' subject to the** Guiding and Establishing National Innovation for U.S. Stablecoins Act (the 'GENIUS Act'), which is federal stablecoin legislation that was **enacted on July 18, 2025**."* And: *"At this time, YLDS is not subject to the GENIUS Act, but stablecoins that will be subject to the GENIUS Act may in the future trade on the Figure Exchange."*
- **Its competitive claim rests on being a security:** *"YLDS status as a **registered security** permits institutional investors to hold it, with the increased attractiveness of receiving interest payments"* — plus *"use cases for trade settlement and payments with transferability 24 hours, 7 days a week."*
- **KYC:** *"in connection with the issuance and transfer of YLDS and onboarding to our broker-dealer ATS, we require all participants to complete a know-your-customer ('KYC') and anti-money laundering onboarding process… administered directly by us or through a registered transfer agent or broker-dealer and includes the collection of… name, date of birth, address, social security number, and contact information."* Provenance's docs add that *"Qualified institutional and accredited investors can apply for an account with Figure Markets to mint and redeem YLDS directly from the underlying deposit account."*

#### Democratized Prime / DEMO

**⚠️ Naming note:** I found **no evidence of a token or product ticker "DEMO."** Figure's SEC filings, figure.com and figuremarkets.com refer only to **"Democratized Prime."** DefiLlama's entry is `figure-markets-democratized-prime`. If "DEMO" exists as a ticker it is **UNVERIFIED**.

**Definition (10-K):** *"a newer pillar of our value proposition is the Democratized Prime platform, which disrupts the traditional prime brokerage infrastructure by allowing users to lend their assets or excess cash into the ecosystem at a market-clearing rate. Democratized Prime is a **decentralized, blockchain-based financial ('DeFi') marketplace** connecting sources and uses of capital, where common borrowers face off against common lenders."*

**Mechanics:**
- **Lenders have pro-rata exposure to all borrowers** — it is a shared pool, not bilateral matching. Lenders set their desired interest rate based on (i) collateral liquidity, (ii) collateral volatility, (iii) over-collateralization amount, and (iv) collateral quality.
- **Liquidation mechanism for HELOC collateral is a weekly BWIC:** *"In the case of Figure HELOC loans, there is a weekly **Bid Wanted In Competition ('BWIC')** for these loans that provides liquidity; should there be a breach of loan-to-value ratio, the relevant loans will be liquidated through the BWIC process."* This is a TradFi auction mechanic, not an automated on-chain liquidation.
- **Launched June 2025.**
- **Fee: 50 basis points of outstanding balance, paid by the borrower** (as of 2025-12-31).
- **Revenue candour:** *"As of December 31, 2025, Democratized Prime had not generated material revenue as we have provided the initial assets to support the platform while we build out funding distribution."* — i.e. Figure seeded it itself.
- Marketed to retail as *"Earn up to 9% yield by lending cash or crypto."*

**Scale:**

| Metric | 2025-12-31 | 2026-03-31 | 2026-06-30 | 2026-08-02 |
|---|---|---|---|---|
| Matched offers balance | $206.1M | $367.9M | $392M | **$540M** |
| Borrower demand | $246.4M | $376.4M | $414M | **$548M** |
| Available lender supply | $213.1M | $452.8M | $522M | **$739M** |

**DefiLlama** `figure-markets-democratized-prime` (2026-08-05): supplied TVL **$175,305,050**; **borrowed $540,818,422** (an all-time high on that date); TVL peak $243,106,120 on 2026-01-15; first datapoint $21,539,040 on 2025-07-29.

#### The September 2025 Nasdaq IPO (FIGR)

- **Priced 2025-09-10**; **31,500,000 shares of Class A common stock at $25.00**, raising **$787.5 million** gross.
- **Split:** 23,506,605 primary (Figure) + 7,993,395 secondary (existing stockholders). **Greenshoe:** 30-day option for up to **4,725,000** additional shares.
- **Began trading on the Nasdaq Global Select Market on 2025-09-11** under **FIGR**; offering closed **2025-09-12** (Form 8-K filed 2025-09-12).
- **Bookrunners:** Goldman Sachs & Co. LLC, Jefferies, BofA Securities (joint leads). Counsel: Latham & Watkins (company side, per its own release), Davis Polk.
- **Registration:** Form S-1 File No. **333-289695**, filed 2025-08-18 (as "FT Intermediate, Inc."), amended 2025-08-25 / 09-02 / 09-08 / 09-09 / 09-10; final prospectus **424B4 filed 2025-09-11**.
- **IPO-date disclosure:** *"More than 240 partners use its loan origination system and capital marketplace, and Figure and its partners have originated over $19 billion of home equity loans to date."*
- **At IPO, all outstanding preferred stock and warrants converted into 113,910,905 Class A shares**, and 39,393,047 Class A shares held by the Controlling Party (Michael Cagney) converted to Class B, of which 1,500,000 converted back to Class A and were sold in the IPO.

**Current status** ([stockanalysis.com/stocks/figr](https://stockanalysis.com/stocks/figr/), quote dated **2026-08-04**):

- Share price **$27.64** (+2.83% on the day)
- **Market cap $6.11 billion**
- **52-week range $24.11 – $78.00** — the stock is trading **~65% below its 52-week high** and near the low, despite the operating metrics above
- Shares outstanding 221.10M; TTM revenue **$510.35M** (+74.4%); TTM net income **$107.79M** (+287.6%); EPS $0.58; P/E 47.83
- Analyst consensus (7 analysts): "Buy," average target **$51.00**

**Post-IPO capital markets activity:**
- **2026-02-18: a second 424B4** — a **secondary public offering of 4,375,000 shares of Series A Blockchain Common Stock**. Selling stockholders sold 4,687,500 Class A shares to the underwriters; **the Company raised no proceeds**. Concurrently Figure **repurchased 312,500 Class A shares at $32.00 for ~$10 million**. This offering *"served as the foundational launch of OPEN."*
- **2026-02-25:** board authorized a **$200 million share repurchase program** for Class A and Blockchain common stock over 12 months.
- **2026-06-10:** entered an Agreement and Plan of Merger to acquire **Kiavi, Inc.** (a Delaware corporation; AI-powered real-estate-investor lending platform) for **$532,426,000 in cash**, via Project Mason Merger Sub, Inc. Conditions include supermajority Kiavi equityholder approval and HSR clearance.
- **2026-07-06 → 07-14:** launched, priced and closed a **$600 million offering of 8.500% Senior Notes due July 31, 2031**, Rule 144A to QIBs, senior unsecured, guaranteed by domestic wholly-owned subsidiaries, trustee **Wilmington Trust, N.A.**; interest semiannual each January 31 and July 31 from 2027-01-31; make-whole call before 2028-07-31 plus a 40% equity clawback. **Proceeds fund the Kiavi cash consideration**, general corporate purposes and fees.

#### Provenance Blockchain

##### Architecture — is it a Cosmos SDK chain? Permissioned or public?

- **Yes, Cosmos SDK.** Per [docs.provenance.io](https://docs.provenance.io/): the network is *"built using decentralized, open-source technology, including the robust framework of the **Cosmos SDK** and the battle-tested **CometBFT** consensus engine."*
- **Consensus:** Proof-of-Stake. *"Provenance Blockchain is a distributed, **Proof-of-Stake** Blockchain designed for the Financial Service Industry."* ([docs.provenance.io/learn/about-provenance-blockchain](https://docs.provenance.io/learn/about-provenance-blockchain))
- **Public / permissionless — with a qualification.** Provenance's marketing and third-party listings describe it as *"an open-source, public, permissionless blockchain designed to support regulated financial services and asset tokenisation"* (CoinDesk's HASH page), and Figure's 10-K calls it *"an independent Layer 1 blockchain."* **The chain layer is permissionless: anyone can run a node, stake, and submit governance proposals.** However the **application layer is comprehensively permissioned** — the `attribute` and `marker` modules let asset issuers restrict who may hold or transfer a given marker, and Figure's assets are gated behind KYC and its broker-dealer/ATS. Both statements are true at different layers, and conflating them is the root of most "is it real DeFi" arguments. **I found no evidence of a validator whitelist.**
- **Smart contracts:** CosmWasm, via **ProvWasm** (there is a full "provwasm smart contract tutorial" in the docs with development and deployment sections).
- **Custom modules** (from the SDK docs index): `assets`, `attributes`, `exchange`, `hold`, `ibc-hooks`, `ibc-rate-limit`, `ledger`, `marker`, `metadata`, `msgfees` (message fees), `name`, `oracle`, `quarantine`, `registry`, `rewards`, `sanction`, `trigger`. Note `sanction` and `quarantine` — chain-level compliance primitives that no general-purpose L1 has.
- **Three core functions** per the docs: **Ledger** (immutable transaction record, eliminating reconciliation), **Registry** (*"Asset ownership is determined directly on the blockchain, unifying the acts of recording and conveyance… allows for same-day (T+0) pledging and sales"*), and **Exchange** (built-in on-chain DEX with transparent price discovery). Claimed cost saving: *"can lower costs by over 100bps."*
- **Positioning claim:** *"Unlike many projects that brand themselves as RWA blockchains but create synthetic or wrapped assets, Provenance Blockchain is designed to handle real assets directly on-chain."*
- **Governance** ([docs.provenance.io/community/governance](https://docs.provenance.io/community/governance)): minimum deposit **50,000 HASH**; **48-hour deposit period**; **48-hour voting period**; **quorum 33.4%** of active stake; **threshold 50%** Yes of votes cast; **No-with-Veto 33.4%** kills a proposal and burns deposits. One staked HASH = one vote; validators vote their delegations, but delegators can override.

##### Live chain state — retrieved 2026-08-05T02:48:30Z

From [service-explorer.provenance.io/api/v2/spotlight](https://service-explorer.provenance.io/api/v2/spotlight):

- **Total assets on Provenance (`totalAum`): $26,892,099,658 USD** ← *the headline chain-level number*
- Latest block height **32,661,891**; block hash `49231B57EE…`
- **Average block time 4.367 seconds**
- **Total transaction count 18,967,522**
- **Active validators: 98 of 100 slots**
- **Bonded tokens: 15,753,628,216.35 HASH of 95,000,000,000 HASH** → **bonded ratio 16.58%** (derived)
- Block proposer at time of query: **"Meduza"**

##### HASH token

**From [docs.provenance.io/learn/the-hash-token](https://docs.provenance.io/learn/the-hash-token):**

- **Total supply: 100,000,000,000 HASH.** Denominated on-chain in **nhash** (1 HASH = 1e9 nhash).
- **Distribution:** Investors & Strategic Partners **28%**; Ecosystem Grants (Figure & Prov) **28%**; Community **25%**; DAO Treasury **11%**; Foundation and Team **8%**.
- **Utilities:** fee payment, staking/security, governance, and bidding for assets in HASH Market auctions.
- **Fee model — flat and USD-denominated, which is unusual:** *"Provenance Blockchain eliminates unpredictable gas fees by using a flat, USD-denominated fee model. Fees are calculated in USD and paid in HASH, which is dynamically priced using a **VWAP oracle**."*
  - **Network fees:** e.g. *"a standard token transfer costs a flat $0.025."* Split **60% to validators / 40% to the HASH Market auction pool.**
  - **Settlement fees:** tiered on 30-day volume, *"starts at **3.5 bps** and decreases as volume increases."* **100% funnelled into the HASH Market auction mechanism.**
- **Inflation — dynamic, targeting 60% staked:** *"If **60% or more** of HASH is staked, inflation minimizes to **1%**. If staking falls below 60%, the inflation rate increases, reaching a maximum of **52.5%** if 0% of the supply is staked."* The primary benefit of staking is stated to be *"to **avoid dilution from inflation**."* Unbonding period: **21 days**.
  - **⚠️ Observed bonded ratio is 16.58%, far below the 60% target** (derived from live chain data above) — which places the network well up the inflation curve. The precise implied rate at 16.58% is **UNVERIFIED** (the curve's functional form is not published).
- **Community rewards — the HASH Rank Program:** **Milestone Airdrops 2%** of supply (released on adoption metrics such as growth in total assets and settlement volume) and **Performance Airdrops 15%** of supply (distributed quarterly by usage). Rewarded actions explicitly include *"Funding a HELOC or taking out a Crypto-Backed Loan via Figure Markets"* — i.e. **HASH emissions directly subsidize Figure's own product usage.** Staking applies a multiplier to airdrop rewards.
- **Burn:** the HASH Market auctions assets accumulated from fees. *"When participants bid with HASH to win assets (e.g., USDC), **all winning HASH bids are burned from the supply forever**."*
- **Market data:** the chain's DefiLlama gecko_id is `hash-2`. Live price/market cap: **UNVERIFIED** — I did not retrieve a dated HASH quote in this session. (A CoinDesk snippet observed during research described HASH as *"the native token of the Provenance Blockchain, an open-source, public, permissionless blockchain."*)

**Figure's HASH economics, from the 10-K:** *"We pay a minimal amount in the form of HASH for our use of the Provenance Blockchain… A small amount of HASH is required to complete each transaction, and **we pay these fees on behalf of all participants** for any activity they complete with our assets. The average gas fee has been **less than one HASH since 2018, which is equivalent to approximately $0.02 as of December 31, 2025**."* That implies a HASH price of roughly **$0.02** at 2025-12-31 (derived, approximate). Figure held **$11,691K of digital assets at cost** at 2025-12-31, up $10.2M *"primarily due to a $10.2 million increase in HASH as a result of the settlement of the **Provenance Blockchain Foundation related party loan** in HASH."*

##### Validator set — measured concentration

Computed from all 10 pages of [service-explorer.provenance.io/api/v2/validators/recent](https://service-explorer.provenance.io/api/v2/validators/recent), 2026-08-05. **99 active validators returned; total voting power 15,753,633,622,486.**

| # | Validator | Voting power | Cumulative | Commission | Delegators |
|---|---|---|---|---|---|
| 1 | **Figment** | 6.10% | 6.10% | 0.6 | 96 |
| 2 | **Figure** | 6.07% | 12.17% | 0.6 | 241 |
| 3 | **Blockdaemon** | 5.75% | 17.92% | 0.6 | 90 |
| 4 | NUVA Labs | 4.88% | 22.80% | 0.6 | 58 |
| 5 | Radix | 4.67% | 27.48% | 0.6 | 31 |
| 6 | NUVA Labs 2 | 4.61% | 32.09% | 0.6 | 25 |
| 7 | Little Resonance | 4.50% | **36.59%** | 0.6 | 5 |
| 8 | MP Validator One | 4.13% | 40.72% | 0.6 | 9 |
| 9 | Treestaker | 3.82% | 44.54% | 0.6 | 46 |
| 10 | Provenance West | 3.63% | 48.18% | 0.6 | 67 |
| 11 | Lakestar Europe Tech Solutions | 3.38% | 51.56% | 0.6 | 9 |
| 12 | **arbiter34 \| Figure** | 3.23% | 54.79% | 0.6 | 31 |
| 13 | Provenance East | 3.00% | 57.79% | 0.6 | 66 |
| 14 | Ping | 2.85% | 60.64% | 0.6 | 13 |
| 15 | Validator Prime | 2.74% | 63.38% | 0.6 | 20 |
| 16 | Validation Cloud | 2.51% | 65.89% | 0.6 | 14 |
| 17 | ft-prod-validator | 2.21% | **68.10%** | 0.6 | 14 |
| 18 | HighStakes.ch | 2.21% | 70.31% | 0.6 | 29 |
| 19 | Citadel.one | 1.59% | 71.90% | 0.6 | 49 |
| 20 | ft-prod-validator2 | 1.53% | 73.43% | 0.6 | 5 |

**Derived concentration:**
- **7 validators control >33.4%** — the liveness/halt threshold.
- **17 validators control >66.7%** — the consensus-takeover threshold.
- **Every validator charges 0.6 commission (60%)** — uniform and very high by Cosmos standards (typical is 5–10%).
- **Figure-affiliated validators:** "Figure" (6.07%) + "arbiter34 | Figure" (3.23%) = **9.30%**. If `ft-prod-validator` (2.21%) and `ft-prod-validator2` (1.53%) are Figure Technologies infrastructure — plausible from naming but **UNVERIFIED** — the affiliated total would be **~13.04%**.
- Delegator counts are very small (5–241 per validator), indicating a narrow, institutional staking base rather than a retail one.

##### The OPEN network and Blockchain Common Stock

From the FY2025 10-K and Q1 2026 10-Q:

> *"In February 2026, we launched **On-Chain Public Equity Network ('OPEN')**, a blockchain-based network designed to modernize the infrastructure that supports the issuance, trading, custody and lending of public equity securities. OPEN enables companies to **issue their equity natively on the Provenance Blockchain** and make it available for secondary market trading on our ATS."*

Anticipated capabilities: *"lower costs and capital requirements compared to existing clearing and settlement models, greater access to trading through **self-custody and self-settlement mechanisms that can reduce the need for custodial intermediaries**, portfolio margining across digital and tokenized assets."* Figure also aims to support *"frictionless two-way exchangeability between our securities issued on OPEN and our listed Class A common stock… intended to promote liquidity and prices near par between blockchain securities and securities listed on national exchanges."*

**Blockchain Common Stock:** *"a new class of equity security that trades exclusively on the Company's ATS, allowing for trading 24 hours per day, 7 days per week. The Blockchain Stock provides the ability for holders to **lend their stock transparently and utilize cross-asset collateralization through DeFi protocols**."* 690,250 shares outstanding at the 2026-04-09 record date. Trades under **FGRS**.

This is the first instance of a US public company issuing a class of its own common stock natively on a blockchain and trading it on its own ATS.

#### Compliance, licensing, and legal-entity map

**Licences:** 180+ lending and servicing licences; **48 money transmitter licences**; SEC-registered broker-dealer with ATS authority; SEC-registered investment adviser (**Figure Investment Advisors, LLC**); SEC-registered investment company (**Figure Certificate Company**). HELOCs offered directly in Washington DC and every state except **Hawaii**; digital-asset-secured personal loans in every state except **Idaho, Illinois, Kentucky, Maryland, Mississippi, South Dakota, Texas, Vermont, Virginia**.

**Named entities:**

| Entity | Role |
|---|---|
| Figure Technology Solutions, Inc. (FTS) | Nasdaq/OPEN-listed parent (CIK 2064124) |
| Figure Technologies, LLC (f/k/a Figure Technologies, Inc.) | Intermediate holdco; FCC's direct parent |
| Figure Markets Holding, Inc. (FMH) | Formed 2024-01-25 (DE); digital asset exchange holdco |
| FT Intermediate, Inc. (FTI) | Formed 2024-03-18 (DE); operates through Figure Lending Corp. |
| Figure Lending Corp. | Offers Figure Connect; originates, sells, securitizes and services HELOCs |
| **Figure Lending LLC** (FL LLC) | Licensed lender/servicer/broker/collector |
| **Figure Markets Credit LLC** | Digital-asset-backed personal loans; digital asset trading |
| **Figure Certificate Company** (FCC) | YLDS issuer; registered face-amount certificate company (CIK 1974395) |
| **Figure Investment Advisors, LLC** (FIA) | SEC-registered investment adviser; manages FCC and private funds |
| **Figure Equity Solutions, Inc.** | Holds investor PII off-chain for DART/cap-table records |
| **DART Collateral Manager LLC** | **Trustee** for platform-originated loans; documents transfers |
| **Fig SIX Mortgage, LLC** | Sixth Street JV "Guarantor Vehicle" (95% SS / 5% Figure) |
| Fig SSP Member LLC, FMC LFV LLC | JV/custody-agreement parties |
| **Provenance Blockchain Foundation Inc.** | **Related party**; issued a term note to Figure Technologies, Inc., settled in HASH |
| **Anchorage Digital Bank N.A.** | Third-party custodian |
| **Kiavi, Inc.** | Pending acquisition (DE corp), $532.4M cash |

**Securitization structure:** *"In our sponsored or co-sponsored securitizations, we sell and convey pools of HELOCs to **VIEs**."* The securitizations are *"non-recourse to us and are collateralized by the pool of HELOCs pledged to the relevant securitization issuer,"* and *"the related securitization entities are variable interest entities that are **not consolidated** in our financial statements."* **23 HELOC securitizations for total issuance of $7 billion** as of 2025-12-31. Figure *"generally retained 5% of the total fair value contributed into securitizations, in the form of marketable securities"* (risk retention). FY2025 whole-loan sales UPB **$5 billion**; securitizations of owned loans UPB **$749 million** (FY2024: $4 billion / $456 million). Warehouse facilities aggregate borrowing limit **$1.6 billion** including the REIT, with **21% average utilization** in FY2025 (excluding REIT).

**Data split:** on-chain — asset records, ownership, DART registry, wallet address, asset balance, ownership percentage, share/unit counts, purchase date. Off-chain — investor name, address, contact details, tax identification number, and other PII, held *"within Figure Equity Solutions, Inc.'s proprietary systems"*; plus county deed records and UCC-1 filings.

#### Feature list — what a user can DO

**Consumer:** apply for a HELOC (approval in 5 minutes, funding in as few as 5 days, up to $750,000, rates from 6.80% APR); cash-out refinance; **DSCR loans** (approval on rental income rather than personal income); **crypto-backed loans** against BTC/ETH/SOL (8.91% / 9.999% APR, 50% LTV); **Flex Rate** (up to 75% LTV, no term limits, no credit checks); repayment assistance.

**Figure Markets:** trade crypto and tokenized RWAs on the exchange (standard or Pro Trade); hold assets in **self/decentralized MPC custody**; hold **YLDS** and earn SOFR−35bps; **lend cash or crypto into Democratized Prime** at a self-selected rate (marketed up to 9%); borrow against pooled collateral; cross-collateralize across digital and tokenized assets for portfolio margining; buy and sell **FGRS Blockchain Common Stock 24/7**; **lend Blockchain Stock** and use it as DeFi collateral.

**Institutional/partner:** originate loans on the LOS under your own brand; register liens/eNotes in DART; buy and sell whole loans on **Figure Connect**; participate in weekly BWICs; buy Figure HELOC securitization bonds; issue equity natively via **OPEN**.

#### Fee model — how Figure makes money

Per the 10-K, five revenue lines:
1. **Ecosystem and technology fees** — charged to partners *"based on the principal balance of each loan originated on our LOS and the principal balance of loans transacted on Figure Connect."* This is the highest-margin, most scalable line and the one Figure emphasises.
2. **Origination fees** on Figure-branded loans.
3. **Gain on sale of loans, net** — whole-loan sales and securitizations.
4. **Servicing revenue / gain on servicing asset, net** — the loan servicing asset rose 27.8% to reflect a 20.1% increase in serviced UPB in FY2025.
5. **Net interest income** — including **$1.1 million from YLDS in FY2025**.

**Democratized Prime: 50 bps of outstanding balance, paid by the borrower.** **Net take rate: 3.8% in Q1 2026** (3.6% in Q1 2025), defined as ecosystem + technology fees + origination fees + gain on sale + gain on servicing, less MSR fair-value changes and marketing expense, divided by consumer loan marketplace volume.

#### Criticisms, limitations, incidents, risks

**Is it "real" DeFi or a private ledger with a token bolted on? — the evidence for each side, without a verdict.**

*Evidence that it is substantially a private ledger:*
- **rwa.xyz classifies Figure's $20.8B as "represented" value, not "distributed" value** (2026-08-05). Distributed value across the entire tokenized credit market is only $7.03B. Figure's HELOC token is not freely circulating.
- **Provenance's chain TVL on DefiLlama ($1,571,823,856) is exactly equal to Figure Markets Exchange's TVL** — i.e. no non-Figure protocol contributes measurable TVL to the chain. Both DefiLlama protocols on Provenance are Figure products, under a shared `parent#figure-markets`.
- **Validator concentration:** 7 validators can halt the chain, 17 can control it; Figure-branded validators hold ~9.3% (possibly ~13%); the Provenance Blockchain Foundation is a **related party** of Figure that has extended it a term note.
- **Only 16.58% of HASH is bonded** against a 60% design target.
- **HASH emissions subsidize Figure's own funnel** — the docs list "funding a HELOC or taking out a Crypto-Backed Loan via Figure Markets" as a rewarded action.
- **Every material record that matters legally to a consumer is still off-chain**: county deed filings, UCC-1s, and all investor PII.
- **Democratized Prime liquidates via a weekly BWIC auction**, not an on-chain liquidation engine — a TradFi mechanic wearing a DeFi label, notwithstanding the 10-K calling it *"a decentralized, blockchain-based financial ('DeFi') marketplace."*
- Figure **pays gas on behalf of all participants**, so users never touch HASH.
- **YLDS is ~79% related-party held** (2026-03-31) — the flagship "stablecoin" is mostly held inside the group.
- Access is gated by KYC, a broker-dealer ATS, accreditation for YLDS minting/redemption, and state-by-state licensing.

*Evidence that it is materially real:*
- **$26.89 billion of assets and 18.97 million transactions** on a Cosmos SDK/CometBFT chain with **98 independent-appearing validators** including Figment, Blockdaemon, Citadel.one, Validation Cloud and Ping — professional operators that are not Figure.
- **DART actually displaced MERS** for 87% of Figure's LOS volume in a single year — a real, legally-grounded (ESIGN/UETA/UCC control safe harbour) piece of infrastructure replacement, not a pilot.
- **$7 billion across 23 HELOC securitizations** — rated, sold, non-recourse, to real bond investors.
- **Blockchain Common Stock trades 24/7 and can be lent and used as DeFi collateral** — a genuine novelty in US public equity.
- The chain is open-source, permissionless at the validator layer, has CosmWasm smart contracts, IBC, and public governance with published parameters.

**Other documented risks and criticisms — all from Figure's own 10-K:**
- **Material weaknesses in internal control over financial reporting.** *"We have identified material weaknesses in our internal control over financial reporting."* This is a serious disclosure for a company one year post-IPO.
- **History of losses**; accumulated deficit still **$187.0 million** at 2025-12-31.
- **Extreme product concentration:** *"Substantially all of our revenue is derived from our HELOC product"*; HELOCs were **over 98%** of FY2025 originations. A HELOC-market or housing-value downturn hits nearly all revenue.
- **A specific, existential legal risk:** if a court or regulator determines Figure's HELOCs *"cannot be characterized as a fixed-rate extension of 'open-end credit' under **TILA**,"* the entire book becomes subject to closed-end mortgage rules including TILA-RESPA Integrated Disclosure — *"which would have a material adverse effect."* Figure relies on 12 C.F.R. 1026.2(a)(20).
- **Loans could be rendered unenforceable** if interest/fee limits are exceeded or disclosures are missed, exposing *"our securitization trusts and related entities, and any of their respective assignees"* to litigation.
- **Dual-class control:** *"The dual-class structure of our common stock concentrates voting control with **Michael Cagney**, our co-founder,"* which *"will limit your ability to affect the outcome of key transactions."* Cagney previously departed SoFi; he sits on the board but is not CEO.
- **Blockchain Stock liquidity:** *"An active trading market for the Blockchain Stock does not exist and may not develop."*
- **Technology maturity:** *"Distributed ledger technology is an emerging technology and has been subject to limited testing and usage."*
- **Digital-asset securities-law uncertainty** and CFTC "retail commodity transaction" risk.
- **Stablecoin risk**, with the 10-K citing USDC's March 2023 SVB depeg as precedent and noting YLDS sits **outside** the GENIUS Act.
- **Custody risk**, with the 10-K citing the **2025-02-21 Bybit exploit (>$1 billion)** as a comparator.
- **RESPA** exposure from third-party marketing relationships.
- **Rating-agency contagion:** underperformance in securitization pools *"may influence how rating agencies, warehouse lenders, institutional loan purchasers, or other market participants assess our loan origination and servicing practices."*
- **Digital asset mark-to-market volatility:** FY2025 saw a $3.5M decline in Bitcoin holdings and an $8.4M decline in Ethereum holdings; new **Kamino Liquidity Pool positions of $23.5 million** were added, and Solana holdings fell $7.1M.
- **Stock performance:** −65% from the 52-week high of $78.00 to $27.64 (2026-08-04) despite revenue +74% and net income +288% TTM.
- **Leverage added:** $600M of 8.500% senior unsecured notes to fund a $532M acquisition — a materially different balance sheet from the IPO-era company.
- **Credit performance to date is good:** losses on loan and ABS sales, excluding repurchases and charge-offs, *"have historically been minimal and, as of December 31, 2025, represented **1% of all loans originated since inception**."*
- **No exploit, hack, default or regulatory enforcement action against Figure or Provenance was found.**

#### Composability

**Mixed, and improving.** The consumer lending stack is a **walled garden** — KYC-gated, ATS-intermediated, with the flagship HELOC token "represented" rather than distributed. But Figure Markets offers genuine **self-custody via MPC wallets**, cross-asset collateralization, an on-chain exchange module, IBC connectivity, CosmWasm contracts, and — most significantly — **Blockchain Common Stock that can be lent and used as collateral in DeFi protocols**. Figure also holds **$23.5 million in Kamino Liquidity Pools on Solana**, so it is a DeFi participant on other chains as well as an operator on its own. The direction of travel is toward more openness; the current state is a permissioned application layer on a permissionless chain that essentially only Figure uses.

---

#### Appendix — all primary sources used

**SEC EDGAR**
- Figure Technology Solutions submissions index — https://data.sec.gov/submissions/CIK0002064124.json
- FY2025 Form 10-K (filed 2026-03-16) — https://www.sec.gov/Archives/edgar/data/2064124/000206412426000009/figr-20251231.htm
- Q1 2026 Form 10-Q (filed 2026-05-15) — https://www.sec.gov/Archives/edgar/data/2064124/000206412426000029/figr-20260331.htm
- 8-K 2026-07-07 + Ex-99.1 (June/Q2 2026 preliminary data) — https://www.sec.gov/Archives/edgar/data/2064124/000149315226032386/ex99-1.htm
- 8-K 2026-07-14 ($600M 8.500% Senior Notes closing) — https://www.sec.gov/Archives/edgar/data/2064124/000095010326010619/dp250054_8k.htm
- 8-K 2026-07-06 (notes launch; Kiavi use of proceeds) — https://www.sec.gov/Archives/edgar/data/2064124/000095010326010230/dp249691_8k.htm
- 8-K 2026-07-10 (notes pricing) — https://www.sec.gov/Archives/edgar/data/2064124/000095010326010474/dp249925_8k.htm
- 8-K 2026-06-10 (Kiavi merger agreement, $532,426,000) — https://www.sec.gov/Archives/edgar/data/2064124/000149315226028126/form8-k.htm
- 8-K 2026-06-10 (annual meeting results, board, KPMG) — https://www.sec.gov/Archives/edgar/data/2064124/000149315226028100/form8-k.htm
- 424B4 2026-02-18 (Blockchain Common Stock offering) — https://www.sec.gov/Archives/edgar/data/2064124/000162828026008786/figure-blockchain424b4.htm
- 424B4 2025-09-11 (IPO final prospectus) — https://www.sec.gov/Archives/edgar/data/2064124/000206412425000013/figuretechnologysolutionsi.htm
- Figure Certificate Company submissions index — https://data.sec.gov/submissions/CIK0001974395.json
- FCC Q1 2026 Form 10-Q — https://www.sec.gov/Archives/edgar/data/1974395/000197439526000008/fcc-20260331.htm
- FCC FY2025 Form 10-K — https://www.sec.gov/Archives/edgar/data/1974395/000197439526000006/fcc-20251231.htm
- FCC Form N-8A (2023-10-24), Form S-1 333-275154, Form 40-APP 812-15654, EFFECT 2025-02-18

**Chain / market data**
- Provenance explorer spotlight — https://service-explorer.provenance.io/api/v2/spotlight
- Provenance validators — https://service-explorer.provenance.io/api/v2/validators/recent
- DefiLlama protocols list — https://api.llama.fi/protocols
- DefiLlama per-protocol — https://api.llama.fi/protocol/{credix, huma-finance-v2, figure-markets-exchange, figure-markets-democratized-prime, untangled-rwa, untangled-vault, untangled-old, polytrade}
- DefiLlama chains — https://api.llama.fi/v2/chains
- CoinGecko — https://api.coingecko.com/api/v3/coins/{huma-finance, polytrade}
- rwa.xyz private credit — https://app.rwa.xyz/private-credit
- stockanalysis.com FIGR — https://stockanalysis.com/stocks/figr/

**Protocol documentation and sites**
- https://docs.provenance.io/ · /learn/about-provenance-blockchain · /learn/the-hash-token · /learn/the-ylds-stablecoin · /learn/use-cases/dart · /community/governance
- https://www.figure.com/ · https://www.figuremarkets.com/ · https://figure.com/investors/metrics
- https://docs.huma.finance/llms-full.txt · https://huma.finance/ · https://blog.huma.finance/ (huma-build-to-last, introducing-huma-2.0…)
- https://untangled.finance/ · https://docs.untangled.finance/ · /docs/Intro/Addresses/ · /docs/OctoLend/whitepaper
- https://credix.finance/ (+ /about, /credipay) · https://app.credix.finance/ · https://docs.credipay.credix.finance/
- https://www.polytrade.finance/ · https://github.com/polytrade-finance/{marketplace-sc, dual-layer-token}

**Archive / infrastructure checks**
- Wayback CDX + snapshots for docs.untangled.finance, polytrade.finance, blog.polytrade.finance, market.polytrade.finance
- DNS resolution against 8.8.8.8 for polytrade.finance subdomains
- GitHub API for orgs credix-finance, untangledfinance, polytrade-finance
- https://ipinfo.io/json (geoblock attribution)

**Secondary sources (single-source items, flagged inline)**
- Halborn (CrediX/Sonic hack) · CoinDesk (Untangled Karmen pool; Credix/Clave) · tech.eu (Untangled funding) · Bloomberg / LatamList / Private Equity Wire (Credix $93.9M round) · Startupi / Startups.com.br / Finsiders (Credix FIDC) · Businesswire (Figure IPO pricing) · Chainwire / Messari / Bybit Learn (early Huma metrics) · Medium/@credix

### Hastra

#### What it actually is

Hastra is the **DeFi-composable wrapper for Figure's YLDS**. Its own site states it plainly: *"Hastra
brings real-world asset yield onchain. Buy **wYLDS**, hold it in your wallet, and earn automatically —
no staking, no lock-ups. **Forged by Figure**."* ([hastra.io](https://hastra.io/), retrieved
2026-08-05). DefiLlama describes it as "a decentralized finance protocol on the Solana blockchain that
connects institutional-grade real-world assets with the crypto ecosystem. **Developed in partnership
with the financial services company Figure**, Hastra allows users to earn sustainable yields from
audited, real-world lending operations."
([api.llama.fi/protocol/hastra](https://api.llama.fi/protocol/hastra), 2026-08-05)

**The decisive evidence** — DefiLlama's token-level breakdown for Hastra (2026-08-05) shows its TVL is
composed almost entirely of a single asset, **WYLDS**:

| Chain | Token | USD value |
|---|---|---|
| Ethereum | **WYLDS** | $327,453,518 |
| Ethereum | USDC | $967 |
| Solana | **WYLDS** | $172,816,628 |
| Solana | USDC | $427,756 |
| **Total** | | **$500,698,870** |

So **Hastra is ~99.9% wrapped YLDS**. It takes the SEC-registered face-amount certificate that lives on
Provenance behind a KYC gate and issues a wrapped representation on **Ethereum and Solana** where it
can move through permissionless DeFi. This is why a "top-15 RWA protocol nobody covers" appeared from
nowhere — it is the offshore-composability valve on Figure's $598M YLDS float.

#### Asset class

**Indirect exposure to Figure's US consumer-credit book (predominantly prime HELOCs) via YLDS**, whose
own return is contractually **SOFR − 35bp** rather than the loan pool's yield. Economically the holder
is a creditor of **Figure Certificate Company**, not a direct owner of loans.

#### Mechanics

- **Wrapping:** users acquire **wYLDS**, a wrapped representation of YLDS, and hold it in a normal Ethereum or Solana wallet. Yield accrues **automatically to the holder — "no staking, no lock-ups"** (hastra.io), i.e. a rebasing or accruing-value design rather than a staking contract.
- **Underlying yield source:** the YLDS certificate's SOFR−35bp accrual, funded by FCC's reserve assets (limited to instruments a District of Columbia life insurance company may hold).
- **Redemption/maturity:** ultimately governed by the underlying YLDS — surrenderable to FCC at face ($0.01/certificate) plus accrued interest, no surrender charge, 20-year stated maturity. Whether wYLDS holders can redeem directly with FCC, or must first unwrap into KYC'd YLDS on Provenance, is **UNVERIFIED** — docs.hastra.io returned empty for both `/llms.txt` and `/llms-full.txt` on 2026-08-05.
- **Legal issuer / SPV and jurisdiction of the wrapper entity:** **UNVERIFIED**. The underlying issuer is unambiguously Figure Certificate Company (Delaware, SEC-registered investment company). The Hastra wrapper entity, its jurisdiction, and the exact custody arrangement backing wYLDS were not verifiable from available sources.
- **Tranching / default waterfall:** none disclosed; wYLDS appears to be a single undifferentiated claim on wrapped YLDS. YLDS itself is **unsecured** and backed solely by FCC's assets.

#### Compliance / identity

- The underlying YLDS is **strictly KYC-gated and non-bearer**. wYLDS on Ethereum/Solana appears designed to be **held permissionlessly** — that is the entire point of the wrapper — which creates an interesting tension with FCC's statement that unauthorized transferees "would have no legal claim to the Certificates."
- **Exact token standard: ERC-20 on Ethereum and SPL on Solana** by inference from the chains and DefiLlama's accounting; **not confirmed from primary docs — UNVERIFIED** as to any allowlist/transfer-restriction hooks.
- Audits: DefiLlama records **2 audits**, with a published report at [Hastra vault-mint & vault-stake Solana Programs Summary Audit Report](https://hastra.io/Hastra_vault-mint_&_vault-stake_Solana_Programs_Summary_Audit_Report.pdf). The program names (`vault-mint`, `vault-stake`) corroborate a mint-on-deposit wrapper plus a staking vault.

#### Chains

**Ethereum** and **Solana** (DefiLlama, 2026-08-05). Note DefiLlama's protocol description says "on the
Solana blockchain," but **Ethereum is now the larger deployment ($327.5M vs $172.8M)** — the
description is stale.

#### TVL, ATH, and trajectory

(DefiLlama API, 2026-08-05)

| Metric | Value |
|---|---|
| **Current TVL** | **$500,698,870** |
| — Ethereum | $327,454,486 |
| — Solana | $173,244,385 |
| **ATH** | **$505,435,054 on 2026-08-03** |
| **% from ATH** | **−0.94%** |
| First data point | 2026-01-19 at $205,878,782 |
| Data points | 199 |
| Listed on DefiLlama | 2026-01-19 (listedAt 1768842285) |

Hastra is **at essentially its all-time high**, having grown **~2.4x in under seven months** from a
standing start of $205.9M in January 2026. Cross-check: Figure reported **YLDS in circulation of
$598.0M at 2026-03-31**; Hastra held **~$500.7M of wrapped YLDS at 2026-08-05**. If both are accurate
and YLDS circulation has grown since March, then **the large majority of all YLDS in existence is
wrapped and sitting in Hastra** — i.e. the dominant use of Figure's registered stablecoin is
DeFi composability, not payments. *(Flagging the timing mismatch: the $598.0M figure is 2026-03-31 and
the $500.7M is 2026-08-05; a like-for-like comparison is not available. The inference is directional,
not exact.)*

#### Features / fee model / customers

- **What a user can do:** buy wYLDS on Ethereum or Solana; hold it in a self-custodied wallet and accrue RWA-backed yield automatically without staking or lockups; use it as collateral or liquidity in permissionless DeFi. Privy is used for auth (`auth.privy.io` referenced in the site's permissions policy), implying embedded-wallet onboarding.
- **Fee model: UNVERIFIED.** No fee schedule was obtainable. The economic spread available to a wrapper of this type is the gap between the underlying SOFR−35bp accrual and what is passed through to wYLDS holders, but no figure is published.
- **Customer type:** crypto-native DeFi users and protocols seeking a yield-bearing dollar asset with a registered-security backing. No named counterparties disclosed.

#### Limitations and criticisms

- **Near-total single-asset concentration risk:** ~99.9% of Hastra's TVL is one instrument (wYLDS) issued by one entity (FCC) inside one corporate group (Figure). It is not a diversified RWA protocol; it is a Figure derivative.
- **Yield is not the loan yield:** holders earn SOFR−35bp, not the ~8.4–8.7% HELOC coupon. The spread accrues to Figure.
- **Credit chain:** wYLDS holder → wrapper entity → YLDS certificate → **unsecured** claim on FCC's assets. FCC's reserves are regulated and custodied under an SEC exemptive order, but the certificate is explicitly unsecured and uninsured.
- **Legal/wrapper opacity:** the issuing entity, jurisdiction, redemption path, and transfer-restriction design of wYLDS are not publicly documented at the sources checked (docs.hastra.io returned empty content on 2026-08-05).
- **Enforceability tension:** FCC states that transferees outside its approved-account system have "no legal claim to the Certificates and would not accrue or receive any interest payments." How that reconciles with permissionless wYLDS circulation is the central unanswered legal question about Hastra. **UNVERIFIED.**
- **No known incidents, defaults or regulatory actions** were found as of 2026-08-05.

#### Composability

**This is the composable half of the Figure stack** — genuinely permissionless ERC-20/SPL exposure on
two major chains, in contrast to the KYC-walled Provenance-native products. That is its entire
reason for existing.

---


### Independent cross-check on Figure/Provenance — and a correction to the headline TVL

Figure was researched twice, independently, by two separate passes over SEC EDGAR, the DefiLlama API and the Provenance explorer. The two agreed on the corporate and regulatory facts. The second pass produced three decompositions that materially change how the headline numbers should be read, and they are recorded here because each one corrects a number that appears in league tables.

#### Correction 1 — 93% of Figure Markets' "$1.57B TVL" is customer cash, not on-chain value

DefiLlama reports **Figure Markets Exchange TVL = $1,571,823,856** (Provenance, category "OTC Marketplace", 5 Aug 2026). Decomposed by token from the same API on the same date:

| Token | USD value | Share |
|---|---|---|
| **UUSD.TRADING** — customer US-dollar trading balances | **$1,465,578,566** | **93.2%** |
| UYLDS.FCC (YLDS) | $35,207,251 | 2.2% |
| **FGRS** — Figure Blockchain Stock | $22,106,953 | 1.4% |
| NBTC.FIGURE (wrapped BTC) | $19,366,894 | 1.2% |
| ULRWA.FIGURE (tokenized RWA basket) | $10,498,478 | 0.7% |
| UUSDC.FIGURE | $5,267,331 | 0.3% |
| NHASH | $3,661,573 | 0.2% |
| NETH.FIGURE | $2,430,851 | 0.2% |
| UREIT.FIGURE (tokenized REIT) | $2,430,636 | 0.2% |
| UUSDT.FIGURE | $2,222,263 | 0.1% |
| NSOL.FIGURE | $1,507,503 | 0.1% |
| UXRP.FIGURE | $961,835 | 0.06% |
| UEUR.TRADING | $278,929 | 0.02% |
| NLINK.FIGURE | $163,225 | 0.01% |

**~93% of the headline figure is customer US-dollar cash sitting on an exchange, being reported in a DeFi TVL table.** Actual crypto and tokenized-asset balances on the venue total roughly **$106M**. Comparing Figure Markets' $1.57B against a lending protocol's TVL is not a like-for-like comparison, and the $1.57B should not be added to on-chain RWA totals.

Supporting detail: ATH **$1,778,133,419 on 23 Jul 2026** (now −11.6%); series begins 29 Jul 2025 at $90.2M, so ~17x growth in a year. FY2025 digital-asset marketplace volume **$710.5M** (down from $750.7M in FY2024), but **Q1 2026 alone was $818.0M** — a sharp post-IPO inflection. The 10-K nonetheless states plainly: *"we did not generate material revenue from Figure Exchange"* in FY2025.

#### Correction 2 — Hastra is not an independent protocol; it is wrapped YLDS

The $500.7M "top-15 RWA protocol nobody covers" resolves on inspection. DefiLlama's token-level breakdown for Hastra (5 Aug 2026):

| Chain | Token | USD value |
|---|---|---|
| Ethereum | **WYLDS** | $327,453,518 |
| Solana | **WYLDS** | $172,816,628 |
| Ethereum + Solana | USDC | $428,723 |
| **Total** | | **$500,698,870** |

**Hastra is ~99.9% wrapped YLDS** — Figure's own product, self-described as *"Forged by Figure."* It takes the SEC-registered face-amount certificate that lives on Provenance behind a KYC gate and issues a permissionlessly-holdable wrapper on Ethereum and Solana. It is Figure's DeFi composability valve, not a separate credit protocol, and its value should not be counted independently of YLDS.

Two consequences worth stating. First, **DefiLlama's description of Hastra as "on the Solana blockchain" is stale** — Ethereum is now the larger deployment ($327.5M vs $172.8M). Second, cross-checking Figure's reported **YLDS in circulation of $598.0M at 31 Mar 2026** against Hastra's **$500.7M of wrapped YLDS at 5 Aug 2026** implies **the large majority of all YLDS in existence is wrapped and sitting in Hastra.** The compliance tension is explicit: YLDS itself is strictly KYC-gated and non-bearer, and Figure Certificate Company states unauthorized transferees "would have no legal claim to the Certificates" — yet the wrapper exists precisely so the asset can be held without that gate. **Whether wYLDS holders can redeem directly with FCC, or must first unwrap into KYC'd YLDS on Provenance, is `UNVERIFIED`** (docs.hastra.io returned empty for both `/llms.txt` and `/llms-full.txt` on 5 Aug 2026).

Hastra sits at essentially its all-time high — **$505,435,054 on 3 Aug 2026**, now −0.94% — having grown ~2.4x since first listing at $205.9M on 19 Jan 2026.

#### Correction 3 — Democratized Prime is also entirely YLDS

Figure Markets Democratized Prime ($175.3M) is **100% YLDS**: approximately **$175M idle plus $541M borrowed** against it. Taken together with Hastra and the exchange's UYLDS.FCC line, **YLDS is the single asset underlying most of Figure's on-chain footprint outside the HELOC book itself.**

#### YLDS — precise legal characterisation

Both passes agree, and it matters because YLDS is routinely described as a stablecoin:

- Issuer: **Figure Certificate Company** (own SEC CIK **1974395**), an SEC-**registered investment company** under the Investment Company Act, registered on **Form S-1**, effective **18 Feb 2025**.
- Instrument: a **face-amount certificate** — **legally unsecured**, backed solely by FCC's assets, which are limited to instruments a District of Columbia life insurance company may hold.
- Economics: pays **SOFR − 35bp**, **20-year stated maturity**, **$0.01 per certificate**, surrenderable at face plus accrued interest with no surrender charge.
- Control: **non-bearer**; the transfer agent can reverse on-chain entries.
- Scale: grew from $0 → $328M → **$598.0M** (Q1 2026); a later reading of **$630M on 2 Aug 2026** with **~79% related-party held**.

**A direct documentation conflict stands unresolved: Provenance's own documentation describes YLDS as an FDIC-insured deposit share, while Figure's SEC filings describe an unsecured face-amount certificate.** These are materially different instruments with materially different investor protections.

#### Figure's audited financials (SEC EDGAR, CIK 0002064124)

| Metric | Value |
|---|---|
| FY2025 net revenue | **$506.9M** |
| FY2025 net income | **$134.3M** (6.7x YoY) |
| FY2025 Adjusted EBITDA | $251.2M |
| Q1 2026 net income | $45.0M |
| Cumulative Provenance volume | **>$70B since 2018** |
| DART registry | **80,409 loans, 115 entities, 87% of LOS originations** (up from 2%) |
| IPO (Sept 2025) | priced **$25.00**, **$787.5M** gross |
| Share price 4 Aug 2026 | **$27.64** — **−64.6% from its $78 high** |
| Founder control | Michael Cagney holds **69% of voting power** |

Figure is the only protocol in this entire document that is a **profitable, audited, SEC-reporting public company**. That is the strongest single data point in favour of the RWA thesis anywhere in this research — and it belongs to the operation whose chain is the least decentralised (7 of 98 validators control >33.4% of stake, all at an identical 60% commission).

#### Two smaller corrections carried into the tables above

- **Untangled Finance's remaining $151K sits on Stellar**, not Celo/Polygon — three separate DefiLlama listings totalling ~$303K.
- **Huma Finance's EVM pools are on Scroll**, verified by direct `eth_getCode` calls; Huma's own docs say only "EVM."
- **Credix** now sells off-chain B2B trade credit under the **CrediPay** brand to counterparties including **Volvo Trucks, Acer and Praso**; DefiLlama shows TVL $1 but **$10.7M still recorded as "borrowed"**, which remains unresolved.
- **Polytrade** has repurposed into a **pre-launch AI company**; the token is −98.8% from ATH.

---


## 8. Tokenized equities

The fastest-growing category by holder count and the most contested legally. **$2.28B distributed value, 982,890 holders (+116.88% in 30 days), 3,315 assets, $9.78B monthly transfer volume** ([rwa.xyz/stocks](https://app.rwa.xyz/stocks), 5 Aug 2026).

Note the shape of that data: $2.28B of value against nearly a million holders and $9.78B of monthly transfers. Average position size is roughly $2,300 and the book turns over more than 4x a month. This is retail trading behaviour, not custody behaviour — the opposite of the treasury category, where 62,959 holders sit on $16.17B.

### 8.1 Platform league table (5 Aug 2026)

| Platform | Distributed value | Assets | Holders | 30-day holder growth | Chains | Source |
|---|---|---|---|---|---|---|
| **bStocks** (Binance) | **$574.37M** | 57 | 163,937 | +275.78% | BNB Chain only | [rwa.xyz/platforms/bstocks](https://app.rwa.xyz/platforms/bstocks) |
| **xStocks** (Backed) | **$540.28M** | 655 | 274,872 | — | 10 networks | [rwa.xyz/platforms/xstocks](https://app.rwa.xyz/platforms/xstocks) |
| **Dinari** | **$32.02M** | 275 | 14,001 | — | — | [rwa.xyz/platforms/dinari](https://app.rwa.xyz/platforms/dinari) |
| **Robinhood** | **$28.23M** | **1,917** | **368,445** | **+7,314.87%** | Robinhood network | [rwa.xyz/platforms/robinhood](https://app.rwa.xyz/platforms/robinhood) |

**The single most interesting fact in this table: Robinhood has the most tokenized assets (1,917) and the most holders (368,445) of any platform in the world, but only $28.23M of value — roughly 5% of bStocks' value on more than twice the holders.** Robinhood's average position is about $77. bStocks' is about $3,500. xStocks' is about $1,965. Robinhood has tokenized breadth and distribution without meaningful assets behind it; Binance has depth on 57 tickers.

A widely circulated social-media ranking (attributed to @stacy_muur, 4 Aug 2026) put asset counts at **Robinhood 1,912, alpha_ledger 1,425, MercadoBitcoin 847, xStocksFi 644**. The Robinhood and xStocks figures are consistent with rwa.xyz's 1,917 and 655 on 5 Aug 2026. **The alpha_ledger and MercadoBitcoin figures could not be verified — rwa.xyz platform pages for both returned HTTP 500 on 5 Aug 2026. Marked `UNVERIFIED`.** Note also that asset *count* is close to a vanity metric here: it measures how many tickers a platform has minted a contract for, not how much anyone holds.

### 8.2 Top individual tokenized-equity products (5 Aug 2026)

| # | Product | Value | Platform | Chains |
|---|---|---|---|---|
| 1 | Securitize Corp. (SECZ) | $170.5M | Securitize | Solana, Avalanche |
| 2 | Strategy PP Variable xStock (STRCx) | $133.5M | xStocks | 8 networks |
| 3 | SpaceX (bStocks) (SPCXB) | $102.6M | bStocks | BNB Chain |
| 4 | Circle Internet Group–Ondo (CRCLon) | $87.5M | Ondo | 4 networks |
| 5 | Micron Technology–bStocks (MUB) | $70.7M | bStocks | BNB Chain |
| 6 | iShares Core S&P 500–Ondo (IVVon) | $69.2M | Ondo | 4 networks |
| 7 | SanDisk–bStocks (SNDKB) | $67.4M | bStocks | BNB Chain |
| 8 | Circle Internet Group–bStocks (CRCLB) | $63.7M | bStocks | BNB Chain |
| 9 | Exodus Movement Inc. (EXOD) | $47.6M | Securitize | Algorand |
| 10 | Tesla xStock (TSLAx) | $44.4M | xStocks | 8 networks |

Source: [app.rwa.xyz/stocks](https://app.rwa.xyz/stocks), 5 Aug 2026.

Two structural observations. First, **the largest tokenized equity in the world is Securitize's own stock (SECZ, $170.5M)** — the tokenization company's shares, following its NYSE listing on 2 July 2026. Second, **SpaceX at $102.6M is the third-largest**, which is the tell for what actually drives demand in this category: access to assets retail genuinely cannot buy (private companies, restricted pre-IPO names) rather than tokenized versions of stocks anyone can already buy on any broker.

### 8.3 The legal reality — what a tokenized-stock holder actually owns

This is where the category is weakest, and the documentation is unusually candid about it.

- **Ondo Global Markets**: tokens are **structured notes — debt instruments** issued by *Ondo Global Markets (BVI) Limited*, a bankruptcy-remote SPV 90.01% owned by Flux Finance Inc. and 9.99% by Ondo Finance Inc. Holders have **no shareholder voting rights and no information rights**; they hold a claim backed by the securities with a first-priority perfected security interest via a Security Agent. **One token does not necessarily equal one share** — they are total-return trackers where dividends are reinvested after a **30% US withholding tax** haircut, so a $1 dividend reinvests as $0.70 and the token price deliberately diverges from the share price over time ([docs.ondo.finance](https://docs.ondo.finance/ondo-stocks/legal-and-regulatory)).
- **Backed / xStocks**: issued by **Backed Assets (JE) Ltd, Jersey**, under a Liechtenstein FMA prospectus, Reg S offshore-only. Backed's own documentation concedes holders get **no voting rights, no cash dividends (dividends are force-reinvested), and no claim on the underlying shares**. Fees are **0.50% in and 0.50% out with 0% management** — a creation/redemption spread model rather than an AUM model. Lifetime volume reported at $35B ($12.5B on-chain).
- **Swarm**: could not deliver the underlying stock at all — *"Presently we don't have a license to transfer real underlying stocks directly to token holders"* — redemption paid the USD value in USDC ([docs.swarm.com](https://docs.swarm.com/)).
- **Superstate Opening Bell** is the exception that proves the rule: it puts **actual SEC-registered shares of public companies on-chain** with **standard economic and governance rights**, maintained on an SEC-compliant shareholder registry, and requires **no accreditation**. Galaxy Digital and SharpLink have both migrated existing shares this way. But as of 5 Aug 2026 **no primary capital raise through its Direct Issuance Program has been verified as completed** — the capital-formation thesis remains unproven in production.

So: with one partial exception, "tokenized equities" in 2026 are overwhelmingly **offshore derivative claims on equities, sold to non-US persons, with no shareholder rights and a tax drag on dividends.** That is a materially different product from owning the stock, and the holder counts suggest most buyers are not reading the legal documentation.

### 8.4 Monday Trade

**What it is.** Monday Trade is an all-in-one DEX native to **Monad**, offering spot, perpetuals and RWAs in one venue, and — per the DefiLlama and rwa.xyz datasets reviewed — the principal live RWA trading product on that chain.

**Mechanics.** Its RWA offering is **tokenized US stock trading delivered through a partnership with [Anchored](https://anchored.finance/)**, trading tokenized stocks **backed 1:1 by the underlying asset** with "institutional-grade liquidity and 1-click trading." The initial pairs are **tokenized versions of the top 10 US NASDAQ equities**, with the asset scope stated to grow ([docs.monday.trade](https://docs.monday.trade/)). Monday Trade is the venue; **Anchored is the issuer of the tokenized assets** — so the legal analysis in §8.3 applies to Anchored's structure, not Monday's.

**Architecture.** Hybrid **on-chain central limit order book plus AMM** liquidity in one interface, self-custodial, with **permissionless listings** ("anyone can list any token or pair"). Claims **sub-second block times and 10,000 TPS** on Monad ([monday.trade](https://monday.trade/)).

**Timeline.** Its own blog records **the RWA public launch in April 2026** ("April 2026: Transition to Tokenized RWAs"), with subsequent monthly updates through June 2026 ([monday.trade/post/april-2026-recap](https://monday.trade/post/april-2026-recap)).

**Limitations.** The public site's statistics panel (cumulative volume, daily volume, open interest, total transactions, active traders) **rendered as `--` placeholders on 5 Aug 2026** — no volume or user figures could be read from the primary source. The marketing page simultaneously carries both "Spot, Perps & RWAs are Live" and "Spot & Perps Live. RWAs Coming Soon," an internal inconsistency. **Monday Trade is not listed as a protocol in the DefiLlama dataset pulled on 5 Aug 2026.** Its TVL and volume are therefore **`UNVERIFIED`**. Context: Monad's chain-wide DeFi TVL is $854.6M and RWA TVL on Monad is $161.8M, but that is dominated by Tether Gold, Centrifuge, Midas and Valos rather than by Monday Trade.

**Composability.** Fully on-chain and self-custodial by design, with permissionless listing — the most open venue design in the tokenized-equity category, wrapped around an issuer (Anchored) whose own restrictions still govern the assets.

---

## 9. Pharos Network

**What it is.** Pharos is a modular EVM Layer-1 positioning itself as the "inclusive financial and AI layer" for RealFi — real-world assets, stablecoins, payments and AI agents — **founded by former Ant Group leadership** ([pharos.xyz](https://www.pharos.xyz/)).

**Architecture** (all claims from the project's own site, 5 Aug 2026):
- **Dual VM: EVM + WASM**, with **speculative parallel execution**
- **AsyncBFT consensus**, **sub-second finality**
- Claimed **30,000 TPS** and **2 Gigagas/second**, block time **<1 second**
- **SPNs (Special Processing Networks)** — application-specific networks that integrate with the Pharos mainnet while operating independently, each with **its own execution engine, validator set, restaking incentives and governance**. This is the architectural centrepiece: app-chains that inherit mainnet integration rather than fragmenting away from it.
- **High-performance storage**: Delta-Encoded Multi-Version Merkle Tree plus a Log-Structured Versioned Page Store, claimed to cut storage overhead by 80%, with multi-stage pipelining
- Native cross-SPN and cross-chain communication with atomic execution

**Compliance model — the distinguishing feature.** Pharos advertises **integrated ZK-KYC / AML modules and digital ID at the protocol layer**, combined with the modular SPN architecture, so that compliance is enforced by the chain while "preserving openness and composability." Together with Plume's sequencer-level OFAC screening, this is one of only two chains in this landscape that attempts to put identity and AML *below* the application layer on a public network — but where Plume screens against a sanctions list, Pharos proposes zero-knowledge proof of KYC status, which is a stronger and more privacy-preserving claim. **No independent verification of a live ZK-KYC implementation was obtained; treat the capability as announced rather than demonstrated (`UNVERIFIED`).**

**Backing and traction claims** (from pharos.xyz, 5 Aug 2026 — all self-reported and **`UNVERIFIED`**):
- Strategic investors listed as **Sumitomo Corporation, Flow Traders, SNZ, Hack VC, Faction VC** "and other global financial institutions and infrastructure investors." A funding figure appears on the page as "8M – $52M" in a form too ambiguous to interpret reliably.
- **174M wallet addresses**, **3B testnet users**, **1.5M community followers** — the "3B testnet users" figure is not credible as a user count and is almost certainly testnet transactions or interactions; recorded here only because the site publishes it.
- **Partnered with Ant Digital Technologies**, stated to be "incubating a $1.5B RWA exchange pipeline."
- Official Circle USDC and CCTP support is claimed for the network. **`UNVERIFIED` from Circle's own sources in this pass.**

**Independently measured reality (5 Aug 2026).** Against those claims, the verifiable on-chain numbers are modest:

| Metric | Value | Source |
|---|---|---|
| Pharos chain DeFi TVL | **$10.80M** | [api.llama.fi/v2/chains](https://api.llama.fi/v2/chains) |
| RWA TVL on Pharos | **$135.20M** | [api.llama.fi/protocols](https://api.llama.fi/protocols) |
| Native token | PROS | DefiLlama |

Essentially all of the RWA value on Pharos is a **single protocol — R25 ($130.81M)**, which "builds RWA vault infrastructure that enables automated and curated on-chain yield strategies" ([r25.xyz](https://www.r25.xyz/)). Centrifuge also lists Pharos among its deployment chains, and Ember Protocol has a Pharos deployment. **One protocol accounts for ~97% of RWA value on the chain**, which is the same single-tenant concentration seen on Plume (Nest Credit) and, in a different form, on ZKsync Era (BCAP).

**Limitations.** The gap between the marketing surface (30,000 TPS, 3B testnet users, 174M addresses, $1.5B pipeline) and the measured position ($10.8M chain DeFi TVL, one material RWA protocol) is the largest claim-to-reality gap of any network in this document. The Ant Group founding lineage and the Sumitomo/Flow Traders investor names are genuinely differentiating and the Ant Digital partnership is strategically significant for Asian RWA distribution — but none of it is yet visible on-chain.

---


## 10. Real estate

The category with the biggest gap between narrative and reality. **$202.49M distributed value, 105 assets across 11 countries, 18,680 holders, and 899 monthly active addresses** ([rwa.xyz/real-estate](https://app.rwa.xyz/real-estate), 5 Aug 2026) — down 0.10% over 30 days. Real estate is **0.54% of all distributed RWA value**, and its monthly active address count is smaller than a mid-sized Discord server.

**Important methodology warning.** rwa.xyz's real-estate table **excludes the two largest fractional-property platforms**. Its top five are Reental ($80.0M, Polygon, 58 assets), Groma ($68.6M, Base — a Boston real-estate trust portfolio), DigiShare ($20.0M, Ethereum), Securitize ($16.3M, Ethereum) and RealtyX ($332.1K, Base). Meanwhile DefiLlama independently reports **RealT at $156.8M and Lofty at $100.1M** on the same date. Adding those, real-world tokenized real estate is closer to **$460M** than $202M. Neither source is complete. Both are cited below.

### 10.1 RealT

**What it is.** RealT (RealToken) sells fractional, tokenized ownership of individual US rental properties — predominantly single-family homes, heavily concentrated in Detroit — to a global retail investor base, paying rent weekly in stablecoin.

**Scale (5 Aug 2026).** **$156.81M TVL on Gnosis Chain** ([api.llama.fi/protocols](https://api.llama.fi/protocols)), plus **$29.98M in RealT RMM Marketplace V2**, its Aave-based lending market. RealT's own site reports **65,000+ registered investors** and **$29M+ of income distributed**, advertising **6–16% annual rental yield** ([realt.co](https://realt.co/)).

**Mechanics.** Each property is held in its own US legal entity and tokens represent fractional ownership of that entity. Third-party property managers handle operations; rent is collected, netted of costs, and distributed. **Rental income is paid weekly.** KYC/ID verification is required to open an account. Tokens live on **Gnosis Chain** (with Ethereum origins).

**Composability — genuinely unusual for this category.** RealT operates the **RMM (RealT Market Maker) collateralization platform powered by Aave**, so holders can borrow against tokenized property positions. At **$29.98M** this is one of the few real, functioning DeFi integrations of a physical-asset token anywhere in the landscape — property tokens actually used as collateral, not just held.

**Limitations.** Concentration in Detroit single-family rentals exposes holders to a specific and historically difficult housing market; returns depend entirely on third-party property-manager performance; and the tokens are illiquid relative to their marketed yield. **Specific reports of property-management problems, tenant/vacancy issues, and any litigation or regulatory action could not be verified from primary sources in this research pass and are marked `UNVERIFIED`.**

### 10.2 Lofty

**What it is.** Lofty is an Algorand-based platform for fractional US rental property, distinguished by genuinely low minimums and a continuous secondary market.

**Scale (5 Aug 2026).** **$100.08M TVL on Algorand** ([api.llama.fi/protocols](https://api.llama.fi/protocols)). Its site references **100+ rental properties across roughly 40 US markets**, including single-family, multi-family, vacation and commercial ([lofty.ai](https://www.lofty.ai/how-it-works)).

**Mechanics — the cleanest legal structure in the category.** **Each property is held in its own LLC, and investors become fractional members of that property-specific LLC**, with rights to their share of rental income. This is direct fractional ownership of a property entity, not fund shares and not a derivative claim. Trades settle in **USDC via smart contracts on Algorand**.

- **Minimum: a single share, "often around $50 or less."**
- **Rent is distributed daily** — "rent lands in your account every day around midnight UTC" — from income collected by third-party property managers.
- **Exit: sell any time on a 24/7 exchange at a price you choose.** No holding period, no redemption windows, no sponsor approval.
- **Governance:** owners vote on major repairs, rent changes and sales.
- **Concentration cap: no investor may hold more than 15% of a property's shares.**
- **KYC required**; must be 18+ and not resident in a sanctioned country.

**Fees.** **2.5% purchase fee, 3.0% sale fee, no AUM fee, no upfront fee, no early-withdrawal fee.** Lofty makes money on transaction fees rather than on assets under management — which aligns it with turnover rather than with holding.

**Limitations.** The 24/7 "exchange" is a peer-to-peer marketplace; a stated ability to sell at a price you choose is not the same as liquidity at a fair price. Daily rent distribution is operationally impressive but depends on the same third-party property managers as every competitor. Algorand-only deployment limits composability — unlike RealT, there is no lending market against Lofty positions.

### 10.3 Tangible and the Real USD (USDR) failure

**What it is.** Tangible is a tokenization protocol for physical assets running on **re.al**, its own RWA-focused L2, with **$42.13M** across Polygon, Arbitrum, Optimism, re.al, Base and Ethereum (5 Aug 2026, [api.llama.fi/protocols](https://api.llama.fi/protocols)). Tokenized real estate "sits within an individual SPV (special purpose vehicle) which holds the rights to the title and other agreements" ([docs.tangible.store](https://docs.tangible.store/)). It also issues **USTB**, a Treasury-backed stablecoin that is a wrapped version of Mountain Protocol's USDM.

**Why it matters historically.** Tangible created **Real USD (USDR)**, described in DefiLlama's own protocol record as *"the first stablecoin backed by tokenized, yield-producing real estate,"* with rental income paid to holders **as a daily rebase projected at 10–15% APY**. That design — a stablecoin whose backing was illiquid property, paying a double-digit rebase — is the structural cautionary tale of the entire real-estate RWA category: a redeemable, par-value liability backed by assets that cannot be sold at par on demand.

**Status.** USDR is no longer part of Tangible's documented product line; the current docs describe USTB (Treasury-backed) instead. **The detailed mechanics, date, and loss figures of the USDR depeg could not be confirmed from primary sources in this research pass — the current documentation does not discuss it. Marked `UNVERIFIED` pending primary confirmation.** What is verifiable is the structure that was marketed, from DefiLlama's protocol description, and that the product has been replaced by a Treasury-backed design.

### 10.4 Other real-estate platforms with measurable value (5 Aug 2026)

| Platform | Value | Chain | Note | Source |
|---|---|---|---|---|
| Reental | $80.0M | Polygon | 58 assets — largest on rwa.xyz's table | [rwa.xyz](https://app.rwa.xyz/real-estate) |
| Groma (GRO) | $68.6M | Base | Single asset: a Boston real-estate trust portfolio | [rwa.xyz](https://app.rwa.xyz/real-estate) |
| Vesta Equity | $20.6M | Algorand | Fractionalized **home-equity** investments — a different instrument from rental ownership | [api.llama.fi](https://api.llama.fi/protocols) |
| DigiShare | $20.0M | Ethereum | Single asset | [rwa.xyz](https://app.rwa.xyz/real-estate) |
| Securitize (real estate) | $16.3M | Ethereum | Single asset | [rwa.xyz](https://app.rwa.xyz/real-estate) |
| Estate Protocol | $13.9M | Arbitrum | Global fractional real estate from $50 | [estateprotocol.com](https://www.estateprotocol.com) |
| Binaryx Platform | $8.79M | Polygon | | [api.llama.fi](https://api.llama.fi/protocols) |
| Propbase | $1.35M | Aptos | | [api.llama.fi](https://api.llama.fi/protocols) |
| RealtyX | $1.02M | Base, Plume | | [api.llama.fi](https://api.llama.fi/protocols) |
| Landshare | $621K | BNB Chain | | [api.llama.fi](https://api.llama.fi/protocols) |

---

## 11. Commodities

**$4.58B distributed value, 253,740 holders, 92 assets, $4.23B monthly transfer volume, 82,990 monthly active addresses (+105.89% in 30 days)** ([rwa.xyz/commodities](https://app.rwa.xyz/commodities), 5 Aug 2026). Down 3.65% over 30 days. This is the second-largest RWA category after treasuries and — unlike real estate — it has genuine transfer velocity: nearly its entire market value moves every month.

Gold is the category. But the second-largest commodity token in the world is not gold at all.

### 11.1 League table (5 Aug 2026)

| # | Asset | Ticker | Issuer | Value | Networks |
|---|---|---|---|---|---|
| 1 | Tether Gold | XAUT | Tether Holdings | $2.46B | Monad, Ethereum, BNB, Avalanche, Arbitrum |
| 2 | **JMWH** | JMWH | **Justoken** | **$2.23B** | **XRP Ledger** |
| 3 | Paxos Gold | PAXG | Paxos | $1.79B | Ethereum |
| 4 | JSOY_OIL (soybean oil) | JSOY_OIL | Justoken | $438.17M | Polygon |
| 5 | JSOY (soybean) | JSOY | Justoken | $161.04M | Polygon |
| 6 | Diamonds: AD Collection 1 | DIA-AD-COL1 | Ctrl Alt | $105.20M | XRP Ledger |
| 7 | Pleasing Gold | PGOLD | Pleasing Golden | $79.03M | Arbitrum |
| 8 | AZ Gold Reserve | AZG | BT Asset Hub | $65.51M | Ethereum |
| 9 | Matrixdock Gold | XAUm | Matrixdock | $52.07M | Sui, Solana, Plume, Ethereum, BNB |
| 10 | Diamonds: SD Collection 1 | DIA-SD-COL1 | Ctrl Alt | $46.05M | XRP Ledger |

Source: [app.rwa.xyz/commodities](https://app.rwa.xyz/commodities), 5 Aug 2026.

**Two findings worth flagging.** First, **Justoken alone accounts for $2.83B across JMWH, JSOY_OIL and JSOY** — more than PAXG and XAUm combined, on XRP Ledger and Polygon, and it is essentially absent from Western RWA coverage. Second, **Ctrl Alt has $151M of tokenized diamonds on XRPL**, a genuinely novel collateral type. Both are examples of the market's centre of gravity having moved somewhere the standard narrative does not look.

### 11.2 Tether Gold (XAUT) vs Paxos Gold (PAXG)

| | **Tether Gold (XAUT)** | **Paxos Gold (PAXG)** |
|---|---|---|
| Token = | 1 fine troy ounce of physical gold | **1 fine troy ounce of a London Good Delivery gold bar** |
| Issuer entity | Tether Holdings-affiliated issuer — **exact entity `UNVERIFIED`** (site is JS-rendered; primary detail not retrievable 5 Aug 2026) | **Paxos Trust Company, N.A.** |
| Regulator | **`UNVERIFIED`** | **US Office of the Comptroller of the Currency (OCC)** |
| Vault | **`UNVERIFIED`** from primary source | **LBMA vaults in London** |
| Storage fee | **`UNVERIFIED`** | **Zero storage fees** |
| On-chain transfer fee | **`UNVERIFIED`** | **Zero on-chain transfer fees** |
| Attestation | Gold allocation lookup tool published by address | **Monthly attestation reports**; allocated gold audited monthly |
| Chains | Ethereum, Monad, Plasma, Avalanche, Arbitrum, Celo, Ink, Polygon | **Ethereum and Solana** |
| Market cap (CoinGecko, 5 Aug 2026) | **$2,517,355,630** at **$4,107.80** | **$1,819,605,523** at **$4,117.47** |
| Value (rwa.xyz, 5 Aug 2026) | $2.46B | $1.79B |
| Value (DefiLlama, 5 Aug 2026) | $2.90B | $1.80B |

Sources: [paxos.com/pax-gold](https://www.paxos.com/pax-gold), [gold.tether.to](https://gold.tether.to/), [CoinGecko](https://api.coingecko.com/api/v3/simple/price), [rwa.xyz/commodities](https://app.rwa.xyz/commodities), [api.llama.fi/protocols](https://api.llama.fi/protocols).

**The material difference is disclosure quality, not product design.** Paxos publishes its issuing entity, its regulator (a US national trust bank charter supervised by the OCC), its vault location, its fee schedule and a monthly attestation cadence, all retrievable from the primary source. Tether Gold's equivalent details were **not retrievable from its own website**, which renders its key figures (market cap, gold bars, kilograms) as client-side JavaScript placeholders; the product publishes a per-address gold allocation lookup instead. XAUT is the larger token by roughly 38%; PAXG is the more verifiable one. **Note the DefiLlama–rwa.xyz gap on XAUT: $2.90B vs $2.46B, an unexplained ~$440M discrepancy. Flagged.**

Note also that PAXG is now on **Solana as well as Ethereum**, and that the OCC — rather than NYDFS — is named as Paxos Trust Company's regulator on its own product page as of 5 Aug 2026.

### 11.3 Other commodity tokens with measurable value (5 Aug 2026)

| Token | Value | Chains | Note |
|---|---|---|---|
| MatrixDock XAUm | $62.30M (DefiLlama) / $52.07M (rwa.xyz) | BNB, Ethereum, Sui, Solana, Plume | 99.99%-purity LBMA gold, 1 troy oz/token, **vaulted in Asia**, audited by **Bureau Veritas**, physical redemption offered, both permissionless and permissioned access modes ([matrixdock.com](https://www.matrixdock.com/xaum)) |
| GoldFinger | $23.80M | BNB Chain | |
| Meld Gold | $9.25M | Algorand | |
| **Uranium.io** | $7.42M | Etherlink | Tokenized uranium — a genuinely distinctive collateral type |
| Aurus | $7.21M | Ethereum | |
| VNX | $5.42M | Solana, Base, ICP, Avalanche, Ethereum, Celo, Polygon, Stellar | Gold and multi-asset |
| ComTech Gold | $3.15M | XDC | |
| Oro Finance | $2.49M | Solana | |
| GOLDSTATION RWA | $554K | Klaytn, Avalanche | |
| CACHE.Gold | $525K | Ethereum | |
| Gold DAO | $432K | ICP | |
| **Toucan Protocol** | **$535K** | Polygon, Celo, Base, Regen | Tokenized carbon — the leading carbon protocol, now negligible |
| **KlimaDAO** | **$13.1K** | — | Tokenized carbon — effectively dead |
| CANA Holdings California Carbon | $914K | Ethereum | Tokenized carbon |

Source: [api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026.

**The tokenized-carbon thesis has failed.** Toucan at $535K and KlimaDAO at $13.1K, against a 2021–22 period when this was among the most-funded RWA narratives in crypto, is as close to a complete category wipe-out as the dataset contains.

---

## 12. Synthetic RWA and RWA derivatives

A distinct model: rather than tokenizing the asset, tokenize the *price*. No custody, no issuer, no redemption — and no ownership. These are derivatives venues, and they are regulated (or not) as such.

### 12.1 Parcl

**What it is.** Parcl v3 is a **perpetual futures exchange for real-estate price indices on Solana** — traders take leveraged long or short exposure to a city's housing market without ever touching a property. Design is explicitly "heavily influenced by Synthetix perps."

**Mechanics** ([docs.parcl.co](https://docs.parcl.co/)):
- **Price feeds** come from **Parcl Labs**; the Parcl team operates **Pyth oracles** to stream those feeds on-chain. The index is the entire product — there is no underlying asset in the system.
- **One LP pool per exchange.** LPs are the counterparty to every trade on that exchange's markets: they underwrite and clear all trades, collect the majority of trading fees (split with the protocol), and act as the insurance fund. The docs describe it as the LP pool holding "a monopoly market-making privilege."
- **Funding** uses a velocity model: `Δrate = clamp(skew/skewScale, −1, 1) × maxFundingVelocity × daysElapsed`. Funding taxes the majority side and pays the minority side, flowing through the LP pool.
- **Price impact:** every fill price is adjusted linearly by the trade's effect on skew, so trades that reduce skew get a discount and trades that widen it pay a premium.
- **Trading fees** blend a maker and taker rate — where "maker" means *reduces* skew and "taker" means *widens* it, the inverse of normal exchange parlance.
- **Liquidations are full account closures.** If an account falls below its total required margin it is fully liquidated and **all posted collateral goes to the LP pool**. The docs are explicit about why: traders do not borrow an asset, they "borrow potential PnL at the expense of the exchange's LPs," so partial liquidation would leave the LP pool exposed.
- Cross-margined, with an authorized liquidator that can bypass liquidation epoch capacity, and MEV protection.

**Markets (27 live).** New York, Miami Beach, San Francisco, Austin, Las Vegas, Brooklyn, Los Angeles, Chicago, Atlanta, Denver, Washington DC, Boston, San Diego, Miami, Pittsburgh, Charlotte, Tampa, Nashville, **United States of America (national index)**, **Dubai**, plus **five rental-index markets** (USA, Chicago, Denver, Boston, Brooklyn) and **SOL and BTC** markets.

**Scale (5 Aug 2026).** **Parcl V3 TVL $1,116,834; Parcl V2 $5,359** ([api.llama.fi/protocols](https://api.llama.fi/protocols)). **PRCL token $0.00590109, market cap $5,901,073** ([CoinGecko](https://api.coingecko.com/api/v3/simple/price)).

**Compliance.** No KYC is documented for on-chain access; this is a permissionless Solana program. That is also its regulatory exposure — leveraged derivatives on US housing indices offered without registration.

**Limitations.** The protocol is technically well-specified and audited (**OtterSec, before launch in 2023**) but commercially marginal: at $1.1M of TVL the LP pool that must underwrite every trade is too thin to support meaningful size, and the token is down to a $5.9M market cap. The index-oracle design also means the entire product depends on a single proprietary data vendor (Parcl Labs) — if the index is wrong or manipulable, there is no arbitrage path to an underlying asset to correct it, because there is no underlying asset.

**Composability.** Permissionless Solana program, so technically composable; in practice too small to be used as a building block.

### 12.2 Ostium

**What it is.** Ostium is an **on-chain perpetuals protocol for real-world assets on Arbitrum** — leveraged long/short exposure to **stocks, commodities, indices, forex, ETFs and crypto** from a self-custodial wallet, with no broker, no account freezes and no settlement delay.

**Mechanics** ([docs.ostium.com](https://docs.ostium.com/), [ostium.io](https://www.ostium.io/)):
- Pricing and liquidity are drawn **from the underlying markets themselves**, which is how it targets tight spreads and deep top-of-book liquidity rather than relying purely on an internal AMM curve.
- **Rollover fees reflect real-world financing rates** rather than a synthetic funding mechanism — a deliberate design choice to make carry costs match the real instrument.
- **Ostium Liquidity Pool (OLP):** LPs deposit **USDC** and earn yield by powering settlement.
- **Positions from $5**, fractional, with leverage; named tradeable examples include **Gold, US100, USD/JPY, NVDA and BTC**.
- Dynamic spreads, multiple order types, a dedicated stocks/day-trading mode, referrals, and **builder codes** for third-party front-ends.
- Developer surface: REST and WebSocket APIs (`/v1/prices`, `/v1/ohlc`, `/v1/trade`, subgraph, price streaming), an SDK, **gasless trading via a sponsored Pimlico bundler on Arbitrum One**, and delegated-key execution so a backend can trade on a user's behalf after USDC approval.

**Scale (5 Aug 2026).** **TVL $18,124,160 on Arbitrum** ([api.llama.fi/protocols](https://api.llama.fi/protocols), category Derivatives). This makes Ostium roughly **16x the size of Parcl V3** and the largest genuine RWA-derivatives venue in the dataset.

**Compliance.** Self-custodial, wallet-connect, no documented KYC — the same unregistered-derivatives exposure as Parcl, on a broader and more liquid asset set (including single-name US equities like NVDA).

**Limitations.** Its own legacy documentation site is deprecated and redirects to `docs.ostium.com`; the fee-schedule page returned rate-limit errors during this research pass, so **exact opening/closing fee rates, maximum leverage per asset class, and liquidation parameters are `UNVERIFIED`**. As with any LP-underwritten perps venue, an $18M pool constrains position size, and offering leveraged exposure to US-listed single stocks without registration is a live regulatory question the protocol does not address publicly.

**Composability.** Permissionless Arbitrum contracts with a public SDK, builder codes and gasless execution — designed to be integrated into other front-ends, and the most developer-accessible RWA venue in this document.

### 12.3 Other synthetic and structured RWA exposure

| Protocol | TVL (5 Aug 2026) | Category | What it is |
|---|---|---|---|
| **Falcon Finance (USDf)** | $1,252,952,463 | Basis Trading | Synthetic dollar; FF token $0.996939, mcap $1.419B |
| **Re** | $261,014,711 | RWA | **Decentralised reinsurance** — pools stablecoins, issues reUSD/reUSDe, allocates into regulated reinsurance contracts; returns from underwriting premiums ([re.xyz](https://app.re.xyz)) |
| **OnRe** | $250,156,333 | RWA | On-chain capital into **real-world reinsurance risk**, Solana |
| **USD AI** | $172,682,738 | RWA Lending | Synthetic dollar backed by **AI/compute infrastructure assets**, Arbitrum ([usd.ai](https://usd.ai/)) |
| **Avant (avUSD)** | $122,850,836 | Basis Trading | |
| **GAIB** | $20,062,489 | RWA | **GPU-backed assets** turned into yield; AID synthetic dollar ([aid.gaib.ai](https://aid.gaib.ai)) |

Source: [api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026.

**Reinsurance is quietly the third-largest genuinely-new RWA asset class**, at **$511M across Re and OnRe** — larger than all tokenized real estate on rwa.xyz's table, and almost entirely absent from mainstream RWA coverage.

---


## 13. MANTRA ($OM) — full post-mortem

The largest RWA-branded failure on record, and the most instructive object in this document. A project whose entire pitch was *regulatory-grade compliance infrastructure for real-world assets* lost more than 90% of its value in a single day and has since lost more than 99.9% from its peak. Because the sector's core proposition is institutional trust, this failure is not incidental to the RWA thesis — it is a direct test of it.

### 13.1 What was claimed

MANTRA positioned itself as a purpose-built **RWA Layer 1**: an EVM-compatible Cosmos-SDK chain with dual Cosmos-VM/EVM execution ("capable of adherence to real world regulatory requirements"), paired with a Middle East regulatory strategy centred on a **Dubai VARA licence**, and a pipeline of tokenized real-world assets — most prominently a widely publicised agreement with **DAMAC**, the Dubai property developer, reported at up to **$1 billion** of assets to be tokenized. Source for the technical claims: [docs.mantrachain.io](https://docs.mantrachain.io/).

**Important caveat on the partnership narrative.** The substance of the announced deals — what was contractually committed versus what was a memorandum of understanding, how much was ever actually tokenized, and the post-collapse status of the DAMAC agreement — **could not be confirmed from primary sources in this research pass and is marked `UNVERIFIED`.** This matters: in this sector a headline "$1B tokenization partnership" is frequently a non-binding MOU, and the distinction is precisely what a reader needs. What can be verified is the market data below.

### 13.2 What happened — the price record

Verified daily and weekly close data from the DefiLlama coins API ([coins.llama.fi/chart/coingecko:mantra-dao](https://coins.llama.fi/chart/coingecko:mantra-dao), confidence 0.99, pulled 5 Aug 2026):

| Date (UTC) | OM price | Note |
|---|---|---|
| 2025-01-20 | $3.59 | |
| 2025-02-24 | **$8.48** | peak week — CoinMarketCap records the **all-time high at $9.04 on 23 Feb 2025** |
| 2025-03-31 | $6.25 | |
| 2025-04-07 | $5.74 | |
| **2025-04-08** | **$6.27** | |
| 2025-04-09 | $6.20 | |
| 2025-04-10 | $6.81 | local high |
| 2025-04-11 | $6.42 | |
| 2025-04-12 | $6.40 | |
| **2025-04-13** | **$6.26** | last normal print |
| **2025-04-14** | **$1.018** | **the collapse — −83.7% in a single daily interval** |
| 2025-04-15 | $0.594536 | **−90.5% from 13 Apr; −91.3% from the 10 Apr local high** |
| 2025-04-16 | $0.802082 | dead-cat bounce |
| 2025-04-27 | $0.520641 | |

The break is unambiguous and it is a single event, not a decline: six consecutive daily closes between $6.20 and $6.81, then $1.018. On a peak-to-trough basis against the February all-time high of $9.04, the drawdown reached roughly **−93.4%** within eight weeks and kept going.

### 13.3 The slow bleed afterwards

The collapse was not followed by recovery. Weekly closes from the same source:

| Date | Price | | Date | Price |
|---|---|---|---|---|
| 2025-05-04 | $0.3916 | | 2025-11-23 | $0.0727 |
| 2025-06-22 | $0.2020 | | 2025-12-21 | $0.0687 |
| 2025-08-03 | $0.2503 | | 2026-02-09 | $0.0452 |
| 2025-09-28 | $0.1714 | | 2026-03-15 | $0.0152 |
| 2025-10-13 | $0.1128 | | 2026-06-15 | $0.00894 |

**From $8.48 (24 Feb 2025) to $0.00894 (15 Jun 2026) is a decline of 99.89%.**

### 13.4 Where it trades now — and an unresolved data conflict

| Source | Price | Market cap | Note |
|---|---|---|---|
| [CoinGecko](https://api.coingecko.com/api/v3/simple/price) (`mantra`), 5 Aug 2026 | **$0.00545266** | **$30,089,970** | −0.07% /24h |
| [CoinMarketCap](https://coinmarketcap.com/currencies/mantra/), 5 Aug 2026 | **$0.057223** | **$68.12M** | circulating supply 1.19B (self-reported); ATH $9.04 on 23 Feb 2025; **−99.37% from ATH** |

**The two trackers disagree by roughly 10x on price and 2.3x on market cap.** The cause is identifiable in the price series: from March 2026 onward the DefiLlama/CoinGecko feed oscillates between roughly $0.067 and $0.008 on adjacent weekly prints (e.g. 2026-04-05 $0.0672, 2026-04-12 $0.0219, 2026-04-19 $0.0669, 2026-05-03 $0.0079). That pattern is the signature of **a token migration being partially indexed** — CoinMarketCap states that **"MANTRA (OM) has rebranded to MANTRA (MANTRA) and undergone a 1:4 swap."** The trackers are pricing different contracts. **Neither figure is treated as authoritative here; both are reported and the conflict is flagged as unresolved.**

What is not in dispute: the asset is worth somewhere between $30M and $68M against a peak that CoinMarketCap puts at $9.04/token, and the chain is not a material venue for RWA activity. **MANTRA chain TVL is $559,117** ([api.llama.fi/v2/chains](https://api.llama.fi/v2/chains), 5 Aug 2026); MANTRA Swap holds $4,899 and MANTRA DAO $2,366 ([api.llama.fi/protocols](https://api.llama.fi/protocols), same date).

### 13.5 Competing explanations

Two accounts circulated at the time and neither was conclusively settled in public:

1. **Forced liquidation.** MANTRA's own position was that a large holder's position was force-closed by an exchange into thin weekend liquidity, cascading into the order book. This is consistent with the single-interval shape of the break.
2. **Insider distribution.** Critics pointed to token concentration and to movements from wallets associated with the project and its counterparties in the run-up, arguing the supply was distributed into the market ahead of the fall.

**The on-chain forensics, the identity of the liquidated counterparty, MANTRA's full official statement, and any subsequent investigation or legal outcome could not be retrieved from primary sources in this research pass. All of §13.5 is `UNVERIFIED` and is recorded only as the two hypotheses that were publicly advanced.**

A widely circulated investor account describes a position falling from roughly **$3.5M to $200K** in the event. This is **a reported anecdote, not a verified figure** — it is included because it illustrates the retail impact, not as data.

### 13.6 What the failure actually demonstrates

Three points survive the unverified parts, because they rest on the price record alone:

- **A compliance narrative is not a compliance guarantee.** MANTRA held a real regulatory licence and marketed institutional-grade compliance. Neither prevented — nor was designed to prevent — a catastrophic token failure. Licensing governs the *asset issuance* business; it says nothing about the *network token's* market structure.
- **The network token and the RWA product are separable risks, and the sector conflates them.** Chains in this category fund themselves by selling a token whose value is unrelated to the assets they host. MANTRA's tokenized-asset pipeline was never the thing that collapsed; the financing instrument was.
- **Token collapse destroys the security budget of a proof-of-stake RWA chain.** A Cosmos L1 secured by a token that has lost 99.9% of its value cannot credibly claim to be a safe settlement layer for institutional assets, regardless of the quality of its code. This is the specific reason the failure is structural rather than merely reputational.

For comparison within this document: the two other chains that raised on an RWA thesis are **Plume** (PLUME market cap $65.94M against $149.7M of RWA value hosted) and **Pharos** ($10.8M chain DeFi TVL against a large claim surface). Canton is the outlier, at a **$4.275B** Canton Coin market cap — larger than every other RWA-sector token combined.

---


## 14. Gap sweep — everything else with meaningful value

Protocols not covered above that hold material assets. All figures [api.llama.fi/protocols](https://api.llama.fi/protocols), 5 Aug 2026 unless stated.

### 14.1 Allocators and stablecoin issuers backed by RWAs

These are the largest single flows in the sector and they rarely appear in "RWA" league tables because DefiLlama files them elsewhere.

| Protocol | TVL | Category | What it is |
|---|---|---|---|
| **Grove Finance** | **$2,429,264,164** | Onchain Capital Allocator | Capital-allocation protocol inside the **Sky (ex-MakerDAO) ecosystem, launched June 2025**. Deploys into tokenized RWAs, Aave, Morpho vaults and Curve LPs across Ethereum, Base, Avalanche and Plume ([data.grove.finance](https://data.grove.finance/)). At $2.43B it is larger than every protocol in DefiLlama's RWA category except BUIDL and USYC — and it is essentially the Sky ecosystem's RWA allocation arm. |
| **Spark Liquidity Layer** | $1,582,619,513 | Onchain Capital Allocator | The other Sky-ecosystem allocator, across Ethereum, Arbitrum, Base, Optimism, Unichain, Avalanche |
| **Falcon Finance (USDf)** | $1,252,952,463 | Basis Trading | Synthetic dollar; FF token **$0.996939, market cap $1,419,200,497** ([CoinGecko](https://api.coingecko.com/api/v3/simple/price)) |
| **Ethena USDtb** | $352,964,845 | RWA | BUIDL-backed digital dollar on Ethereum ([usdtb.money](https://usdtb.money)). **Down 80.8% from its ATH of $1,842.8M on 6 Nov 2025** — the clearest demonstration that BUIDL's own AUM is partly a function of downstream protocol health |
| **Aave Horizon RWA** | $257,475,519 | RWA Lending | A **specialised Aave market on Ethereum where institutions borrow stablecoins against tokenized RWAs** — the single most important "RWA meets DeFi" venue in production ([app.aave.com](https://app.aave.com/markets/?marketName=proto_horizon_v3)) |
| **Usual (USD0)** | $94,874,164 | RWA | USD0 liquid deposit token + USUAL revenue token ([usual.money](https://usual.money)). **Down 94.9% from its ATH of $1,870.9M on 7 Jan 2025.** USUAL trades at $0.00804717, market cap $14,954,505. Its January 2025 USD0++ redemption-term change and subsequent depeg is the event that took USYC's AUM down 87.6% — see §5 |
| **Sky RWA** | $79,311,007 | RWA | The legacy Maker Protocol RWA collateral line, requiring legal entities to represent the DAO with real-world counterparties ([sky.money](https://sky.money/)) |
| **Frax USD** | $109,715,559 | RWA | |
| **Reservoir Protocol** | $31,149,348 | CDP | |
| **Anzen (USDz) V2** | $7,936,706 | RWA | Base, Ethereum, Manta, Arbitrum, Blast |
| **Elixir** | **$13** | Yield | **Effectively zero.** Recorded here because Elixir's deUSD was a significant RWA-adjacent synthetic dollar; it is now a complete write-off |

### 14.2 Traditional asset managers on-chain (beyond BlackRock and Franklin)

| Product | TVL / value | Chains | Notes |
|---|---|---|---|
| **Blockchain Capital (BCAP)** | **$960,005,459** | ZKsync Era | **The 8th-largest RWA protocol in the world and almost never discussed.** BCAP is "an Ethereum-based smart contract digital token representing an indirect fractional non-voting economic interest in the sole limited partnership interest in Blockchain III Digital Liquid Venture Fund," issued by **Blockchain Capital TokenHub Pte. Ltd** ([blockchaincapital.com](https://www.blockchaincapital.com/)). Note the structure: an *indirect, fractional, non-voting economic interest* — three layers of separation from the fund itself |
| **WisdomTree** | $775,747,189 | Ethereum, Stellar | WTGXX is the 8th-largest tokenized treasury at $765M |
| **Anemoy Capital** | $871,161,082 | Ethereum, Celo, Base | The Centrifuge-affiliated fund manager behind **Janus Henderson JTRSY** ($882M, the 5th-largest tokenized treasury) and JAAA |
| **VanEck Treasury Fund (VBILL)** | $193,061,882 | Avalanche, Ethereum, BNB, Solana | Issued via Securitize |
| **Apollo Diversified Credit (ACRED)** | $115,276,096 | Ethereum, Solana, Aptos, Sei, Ink, Avalanche, Polygon | Securitize-issued; structured credit. Reaches Morpho via the sACRED wrapper |
| **Securitize Tokenized AAA CLO Fund** | $102,850,035 | Ethereum | AAA-rated CLO tranches, **services provided by BNY** ([bny.com](https://www.bny.com/corporate/global/en/about-us/newsroom/company-news/securitize-launches-tokenized-aaa-clo-fund-with-services-provided-by-bny-bringing-institutional-structured-credit-on-chain.html)) |
| **Sygnum FIUSD Liquidity Fund** | $23,872,903 | ZKsync Era | **Fidelity International's Institutional Liquidity Fund USD Class G**, tokenized by Sygnum Bank — how a Fidelity fund reached chain |
| **Hamilton Lane Senior Credit Opportunities** | $4,291,484 | Polygon, Ethereum, Optimism | Private-markets giant; tiny on-chain footprint |
| **Mantle Index Four Fund** | $117,624,050 | Mantle | Securitize-issued crypto index fund — market-cap-weighted L1/L2 basket, quarterly rebalanced ([securitize.io](https://securitize.io/primary-market/mantle-index-four-fund)) |
| **JPMorgan JLTXX** | $797M | Ethereum | Kinexys Digital Assets; 6th-largest tokenized treasury |
| **Libeara ChinaAMC (CUMIU)** | $551M | Ethereum | Standard Chartered-incubated; 10th-largest tokenized treasury |

### 14.3 New and fast-growing protocols worth naming

| Protocol | TVL | Chains | What it is |
|---|---|---|---|
| **Hastra** | **$500,698,870** | Ethereum, Solana | **From zero to half a billion dollars in under a year** — did not exist on 1 Jan 2026. A Solana-based protocol "developed in partnership with Figure" connecting institutional-grade real-world assets to crypto, yielding from audited real-world lending operations ([hastra.io](https://hastra.io/)). One of the most significant under-covered entrants in the sector |
| **OpenTrade** | $262,365,049 | Avalanche, Plume, Ethereum | Powers stablecoin yield products for fintechs ([opentrade.io](https://www.opentrade.io)) |
| **Re** | $261,014,711 | Ethereum, Base, Arbitrum, Avalanche | Decentralised **reinsurance**; issues reUSD/reUSDe against regulated reinsurance contracts |
| **OnRe** | $250,156,333 | Solana | On-chain capital into real-world **reinsurance risk** |
| **Pareto Credit** | $234,069,671 | Ethereum, Polygon, Arbitrum, Optimism | Private-credit marketplace connecting institutional lenders and borrowers ([pareto.credit](https://pareto.credit/)) |
| **Huma Finance V2** | $219,355,660 | — | PayFi / receivables financing; HUMA $0.01968466, market cap $34,120,071 |
| **USD AI** | $172,682,738 | Arbitrum | Synthetic dollar backed by **AI infrastructure** assets ([usd.ai](https://usd.ai/)) |
| **DigiFT** | $160,734,769 | Ethereum, Plume, Arbitrum, BNB | **MAS-licensed Recognised Market Operator with a Capital Markets Services licence** — a genuinely regulated on-chain exchange with AMM liquidity ([digift.io](https://www.digift.io/)) |
| **R25** | $130,814,908 | Pharos | RWA vault infrastructure; ~97% of all RWA value on Pharos ([r25.xyz](https://www.r25.xyz/)) |
| **Avant (avUSD)** | $122,850,836 | — | Basis-trading synthetic dollar |
| **Nest Credit** | $112,286,047 | Plume, Solana, Ethereum | Native RWA yield on Plume ([nest.credit](https://nest.credit/)) |
| **Valos** | $109,947,068 | Monad | Institutional digital-asset yield; the largest RWA protocol on Monad |
| **RAAC** | $108,121,905 | Ethereum | |
| **Theo Network thBill** | $69,138,032 | Arbitrum, Solana, Ethereum | |
| **stUSDT** | $62,251,416 | Tron, Ethereum | The Tron ecosystem's RWA yield product — the only material RWA presence on Tron |
| **ORIGYN** | $51,253,876 | Internet Computer | |
| **KAIO (ex-Libre Capital)** | $42,560,013 | Sei, Immutable zkEVM, Aptos, Sui, Near, Avalanche, Solana, Polygon, Ethereum + | Regulated RWA access across many chains ([kaio.xyz](https://www.kaio.xyz/)) |
| **Brickken** | $42,369,561 | BNB, Ethereum, Base, Avalanche, Polygon | White-label token issuance for businesses ([brickken.com](https://www.brickken.com)) |
| **GAIB** | $20,062,489 | Ethereum, Base, Arbitrum, BNB | **GPU-backed assets** → yield; AID synthetic dollar ([aid.gaib.ai](https://aid.gaib.ai)) |
| **Asseto** | $23,804,856 | Avalanche, **HashKey Chain** | Tokens backed 1:1 by Class C shares of underlying funds — the main HashKey-ecosystem RWA presence ([asseto.finance](https://asseto.finance/product)) |
| **Stobox** | $13,952,059 | Arbitrum, BNB, Polygon | Turnkey regulated tokenization infrastructure |
| **cSigma Finance** | $21,598,529 | Arbitrum, Ethereum, Hedera, Base | RWA lending |
| **3F** | $29,122,801 | Ethereum | RWA lending |
| **Kasu** | $11,047,080 | Base, XDC, Plume | RWA lending |

### 14.4 Asia-Pacific RWA infrastructure

A separate ecosystem that Western coverage systematically under-weights, and where several of the largest single assets sit:

- **Justoken** — **$2.83B** across JMWH ($2.23B, XRP Ledger), JSOY_OIL ($438.17M, Polygon) and JSOY ($161.04M, Polygon) per [rwa.xyz/commodities](https://app.rwa.xyz/commodities), 5 Aug 2026. Larger than PAXG. Almost entirely absent from mainstream RWA analysis.
- **Libeara** (Standard Chartered-incubated) — ChinaAMC USD Digital Money Market Fund, **$551M**, the 10th-largest tokenized treasury.
- **Ant Digital Technologies** — partnered with **Pharos**, stated to be incubating a "$1.5B RWA exchange pipeline" ([pharos.xyz](https://www.pharos.xyz/)). **`UNVERIFIED`.**
- **HashKey Chain** — hosts Asseto's fund-backed tokens.
- **DigiFT** (Singapore, MAS-licensed) — $160.7M, and the Franklin Templeton institutional BENJI distribution partner.
- **OpenEden** (Singapore) — describes itself as the largest tokenized-Treasury issuer in Asia and Europe; TBILL $255.5M.
- **Matrixdock / Matrixport** (Singapore) — STBT $23.5M and XAUm $62.3M, gold vaulted in Asia.
- **Ctrl Alt** — **$151.25M of tokenized diamonds** on XRP Ledger.

### 14.5 Latin America and emerging markets

- **Etherfuse** — Stablebonds giving on-chain access to Mexican CETES and other sovereign debt on Solana. **$973,669** (DefiLlama, 5 Aug 2026), down from $18.17M six months earlier — a **−95%** collapse. The batch-2 research flagged a **19x source discrepancy** (~$1M vs ~$19M), most likely DefiLlama missing the Stellar deployment; treat the true figure as **`UNVERIFIED`** in a range of roughly $1M–$19M.
- **Mercado Bitcoin** — reported among the largest tokenized-asset issuers by asset count (847 assets, per a social-media ranking dated 4 Aug 2026). **rwa.xyz platform pages returned HTTP 500 on 5 Aug 2026; `UNVERIFIED`.**
- **Reental** — $80.0M of tokenized property on Polygon across 58 assets, the largest platform on rwa.xyz's real-estate table.

---


## 15. Cross-cutting findings

Observations that fall out of the data above. These are descriptive, not prescriptive.

### 15.1 Almost no issuer uses a security-token standard — and *zero* use ERC-3643

Across the major tokenized-treasury issuers examined — **BUIDL, USYC, Ondo OUSG/USDY, Franklin BENJI/iBENJI, Superstate USTB/USCC, OpenEden TBILL, Spiko, Midas, Backed, VanEck VBILL** — **not one uses ERC-3643, and only one uses ERC-1400.** Almost every issuer enforces compliance with **plain ERC-20 (or BEP-20, SPL Token-2022, Aptos-FA, Stellar SAC) plus a centrally administered allowlist**, or at the off-chain transfer-agent registry.

**Correction, verified from deployed contract source rather than documentation: Matrixdock's STBT genuinely implements ERC-1400** — specifically **ERC-1594 + ERC-1643 + ERC-1644** — and its **`isControllable()` hard-returns `true`**, which gives the issuer unconditional force-transfer and force-burn power over any holder. STBT is the single counter-example, and it is a real one. An earlier pass of this research asserted that no major issuer used ERC-1400; that was wrong, and the error came from trusting documentation over bytecode. Every standard claim in this section was subsequently re-checked against deployed source.

Two further findings from that source-level verification:

- **Allowlist vs blocklist is the real dividing line, not the token standard.** OpenEden, Spiko and Matrixdock STBT use **allowlists** (you must be approved to hold). Midas and Backed use **blocklists** (you may hold unless excluded). This single choice, not the ERC number, determines whether an asset can reach DeFi.
- **Backed has no KYC gate at all on the token** — only a Chainalysis sanctions screen. That is the loosest compliance posture of any issuer in this document, and it is what makes xStocks tradeable across ten networks.
- **xStocks on Solana carries `permanentDelegate` plus freeze authority plus pause.** The issuer can move any holder's tokens at will. This hardens the "no shareholder rights" criticism well beyond the legal wrapper: the holder does not control the asset either.

Meanwhile the ERC-3643 ecosystem claims **$32B tokenized** (undated, [erc3643.org](https://www.erc3643.org/)), and Tokeny claims the same $32B with 120+ customers. Those two figures appear to describe the same body of assets and cannot be reconciled with any independently measured on-chain total.

The practical reading: **the standard solved a problem that large issuers solve with a transfer agent instead.** Where the issuer already holds the legally authoritative share register (Securitize, Franklin, Superstate), on-chain identity infrastructure is redundant — the chain only needs a binary "is this address permitted" check. ERC-3643's person-level identity model wins where there is no transfer agent, which is mostly European issuance and mid-market private assets.

### 15.2 Two architectures, and the composability question turns entirely on which one is chosen

| Model | Mechanism | Examples | DeFi reachable? |
|---|---|---|---|
| **Walled garden** | Both mint *and* transfer are allowlisted | BUIDL, USYC, OpenEden TBILL, Matrixdock STBT, Spiko, Franklin BENJI | **No.** Every integration must be individually whitelisted. Composability is achieved only by *wrapping* (Ethena USDtb over BUIDL), *stacking* (Ondo OUSG holding BUIDL), or an *atomic off-ramp* (Circle's USDC contract for BUIDL) |
| **Gated mint, free transfer** | Minting is permissioned; the token then circulates freely | Midas, Backed/xStocks, Swarm (post-issuance) | **Yes.** These reach Morpho, Aave, Pendle, Euler, Curve and Kamino |
| **Chain-level permissioning** | Eligibility enforced by the ledger | Canton, Provenance, Polymesh | **No** — by design |
| **Chain-level screening** | Anyone may participate unless sanctioned | Plume (Forta/OFAC at the sequencer), Pharos (ZK-KYC, announced) | **Yes**, in principle |
| **Fully permissionless** | No identity layer at all | Ostium, Parcl, RealT's RMM market | **Yes** — and correspondingly exposed on the regulatory axis |

The single most consequential design decision in this sector is whether transfer is gated. Everything downstream — whether the asset can be collateral, whether it can be pooled, whether it has a secondary market — follows from it.

**And the measured outcome confirms it — but the absolute numbers are tiny.** Gate design predicts DeFi presence almost perfectly, yet even the winners place a rounding error of their AUM on-chain (all 5 Aug 2026):

| Protocol | Gate design | Actual DeFi deployment | As % of AUM |
|---|---|---|---|
| **Midas** | Blocklist (free transfer) | **$28.19M on Morpho** — but **97.7% sits in just 3 markets at ~90% utilisation**, and only **$683K** comes from curated vaults | ~24% of $115.4M |
| **Spiko** | Allowlist | **$2.73M** | **0.13%** of $2.27B |
| **Matrixdock STBT** | Allowlist + ERC-1400 controller | One gated Curve pool | negligible |
| **OpenEden TBILL** | Allowlist | **Structurally zero** | 0% |

**Pendle is dormant across all six challengers, and Aave accepts almost nothing.** The recurring claim that tokenized treasuries are "composable collateral for DeFi" is, on the measured evidence, true for one protocol (Midas) in three concentrated Morpho markets — and false everywhere else.

### 15.3 Holder concentration is extreme at the top and is invisible in league tables

| Product | Value | Holders | Value per holder |
|---|---|---|---|
| Circle USYC | $3.01B | **38** | ~$79M |
| Franklin iBENJI | $1.74B | **37** | ~$47M |
| Ondo OUSG | $451M | **60** | ~$7.5M |
| BlackRock BUIDL | $2.67B | **114** | ~$23M |
| Superstate USTB | $774M | **104** | ~$7.4M |
| Superstate USCC | $43M | **48** | ~$0.9M |
| OpenEden TBILL | $256M | **48** | ~$5.3M |
| Matrixdock STBT | $23.5M | **44** | ~$0.5M |
| — | — | — | — |
| Ondo USDY | $2.15B | 15,559 | ~$138K |
| Franklin BENJI (FOBXX) | $721M | 1,126 | ~$640K |
| Robinhood tokenized equities | $28.2M | **368,445** | **~$77** |

The tokenized-treasury market is roughly **$16.17B held by 62,959 addresses**, and its largest products are held by *dozens* of counterparties. A handful of redemption decisions can move the entire category. Against that, the tokenized-equity market is **$2.28B held by 982,890 addresses**. These are two completely different markets wearing the same "RWA" label.

### 15.4 Chain choice has decoupled from DeFi activity

On **Stellar, Aptos, Sei, XRPL and Avalanche, RWA value exceeds the chain's entire general DeFi TVL** — in Aptos's case by roughly 14x, in Stellar's by roughly 9x. These chains won issuance mandates without an ecosystem to use the assets in. Ethereum is the inverse: $14.12B of RWA value inside a $41.01B DeFi economy.

Two further concentration facts:
- **97% of Circle USYC — the world's largest tokenized treasury — sits on BNB Chain** ($2.92B of $3.00B).
- **99.2% of Superstate's USTB sits on Ethereum**; its Solana ($4.7M) and Plume ($2.0M) deployments are rounding errors despite full technical support.

Multi-chain deployment in this sector is largely nominal. The assets sit where their single largest counterparty wants them.

### 15.5 Consolidated failure log

Every documented failure, collapse or write-off found in this research, with figures and dates.

| Event | Scale | Date | Status |
|---|---|---|---|
| **MANTRA OM collapse** | $6.26 → $1.018 in one daily interval; −99.89% from peak to Jun 2026 | 13–14 Apr 2025 | Cause **UNVERIFIED** (forced liquidation vs insider distribution) |
| **Usual USD0** | $1,870.9M → $94.9M (**−94.9%**) | ATH 7 Jan 2025 → 5 Aug 2026 | Triggered by a USD0++ redemption-term change |
| **Circle USYC AUM** | $1.64B → $203.7M (**−87.6%**), then recovered to $3.0B | Jan–Aug 2025 trough; ATH 26 Jun 2026 | Caused by the Usual unwind — USYC was its collateral |
| **Ethena USDtb** | $1,842.8M → $353.0M (**−80.8%**) | ATH 6 Nov 2025 → 5 Aug 2026 | BUIDL-backed |
| **Superstate USCC** | $267M → $43.0M (**−83.9%**) | 30 Apr → 5 Aug 2026 | Coincided with basis compression (7d APY 0.32%) and manager transition to Bitwise |
| **Credix** | $35.6M peak (28 May 2023) → **$10.67M outstanding, $1.00 available liquidity** | — | In runoff; company pivoted to non-crypto Brazilian B2B credit and raised $93.9M (Nov 2025). **NOT hacked** — the $4.5M Aug-2025 "CrediX" exploit was a different protocol on Sonic, widely misreported as Credix |
| **Polytrade** | → **$7.89**; TRADE **−98.8% from ATH** | — | Product dead: app/docs/marketplace subdomains do not resolve; blog host suspended 14 Feb 2026 |
| **Untangled** | Original Celo pool $267,686 peak → **$12** | — | Pivoted to OctoVault/OctoLend/OctoGear; combined ~$303K |
| **TrueFi** | → **$13,825** | — | Effectively dead |
| **Elixir** | → **$13** | — | Total write-off |
| **Swarm Markets** | → **$30,661** | — | Dormant despite full BaFin licensing |
| **Goldfinch — formal wind-down** | **GIP-87 passed 23 Jun 2026** (1,052,820 GFI, **100% YES**). **8 pools, $53.82M outstanding, ZERO performing.** ~$113.3M originated over 24 pools | 23 Jun 2026 | Defaults: **Addem Capital $8M** and **Lend East $7.45M** outright; **Almavest 4–7 + 2 Cauris pools in restructuring ($38.37M)**. Earlier: Tugende $5M (**$1.9M diverted to parent**), Stratos $20M (~$7M impaired), Lend East $10.15M ($4.25M repaid) — **>$18M cumulative**. Plus a **$330K hack on 2 Dec 2025** |
| **TrueFi — ceased to exist** | Rebranded **Brila Finance** 5 Mar 2026; TFIP-41 wound up the BVI Foundation, formed Panama entities, TRU→BRLA pro-rata swap. **Swap portal closed Q2 2026 — unmigrated TRU is stranded** | 5 Mar 2026 | Prior defaults: **Blockwater $3.4M** (10 Oct 2022, $2.97M owed), **Invictus $1M** (2 Nov 2022). **$7.66M still booked as borrowed** |
| **Maple 2022 defaults — exact** | **Babel $10M** ($7.9M loss, Jul 2022); **Orthogonal $36M across 8 loans** (5 Dec 2022, ~30% of the protocol, **80% hit to M11 USDC LPs**; Pool Cover depleted to <$2M **because it was denominated in MPL**); **Auros $18M** distressed, restructured, **100% repaid**. **Total $54M = 66% of outstanding** | 2022 | Drove the permanent pivot to overcollateralised lending |
| **Maple — LIVE litigation** | **Core Foundation won a Cayman injunction on 26 Sep 2025** over syrupBTC, alleging Maple impaired **$150M+ of lender BTC** | ongoing | Unresolved as of 5 Aug 2026 |
| **Centrifuge legacy defaults** | **Harbor Trade $2.1M**; **ConsolFreight $1.84M** of MakerDAO DAI; **~$5.8M across two 2023 pools ending in litigation** | 2022–23 | Tinlake-era; V3 is a different business |
| **Tinlake** (Centrifuge legacy) | → **$61,307** | — | Superseded by Centrifuge V3 |
| **Clearpool loan book** | Actual uncollateralised loan book **$256,219, −98.99% from ATH**; the visible $20.69M is a Flare T-bill pool | — | **Notably: no publicly documented realized default** — only a 2022 Auros near-miss |
| **KlimaDAO / Toucan** | $13.1K / $535K | — | Tokenized-carbon category collapse |
| **Etherfuse** | $18.17M → ~$0.97M (**−95%**) | Feb → Aug 2026 | Figure disputed (19x source gap) |
| **Midas** | $274.6M → $115.4M (**−58%**) | Jan → Aug 2026 | |
| **OpenEden USDO** | −69% over 6 months | Feb → Aug 2026 | |
| **Backed bTokens** | −68% over 6 months | Feb → Aug 2026 | Original bToken line; xStocks grew instead |
| **Matrixdock forced transfer** | **2,819,088 wSTBT force-transferred via `controllerTransfer`** | 3 Jul 2025 | Zoth. Demonstrates the capability is unconditional and real |
| **Tangible Real USD (USDR)** | Real-estate-backed rebasing stablecoin, replaced by Treasury-backed USTB | — | Depeg details **UNVERIFIED** |

Two patterns recur. First, **RWA products fail through their downstream consumers, not through their underlying assets** — USYC's Treasuries never impaired; its largest customer (Usual) broke and took 87.6% of the fund with it. Second, **regulatory licensing did not prevent commercial failure** in a single case: Swarm was BaFin-licensed, MANTRA held a VARA licence, Goldfinch ran KYC'd accredited pools.

### 15.6 The whole category is below its 2026 peak

Every product in the treasury batch, measured against its own all-time high on DefiLlama's series (5 Aug 2026): BUIDL −5.3% (ATH 15 Jul 2026), USYC −4.1% (ATH 26 Jun 2026), Ondo Yield Assets −23.7% (ATH 12 May 2026), Ondo Global Markets −21.6% (ATH 1 Jun 2026), USTB −14.8% (ATH 28 Apr 2026), USCC −83.9%.

**The category peaked between late April and mid-July 2026** even as the year-on-year growth rate remained +150%. Both facts are true simultaneously and the headline growth numbers conceal the recent turn.

### 15.7 Protocol tokens and protocol fundamentals have fully decoupled

Across the sector, tokens are 83–99% off their highs while the protocols themselves set records. Three cases measured on the same day:

| Protocol | Fundamental | Token |
|---|---|---|
| **Figure / Provenance** | FY2025 net income **$134.3M, up 6.7x YoY**; >$70B cumulative volume | **HASH hit its all-time low on 3 Aug 2026, −87%** |
| **Huma Finance** | TVL **$219.4M — an all-time high** | **HUMA −83% from ATH on the same day** |
| **Maple** | $2.27B TVL, second-largest RWA-adjacent protocol | SYRUP market cap $194.7M — under 9% of assets managed |
| **Centrifuge** | $1.63B TVL | CFG market cap $64.4M — under 4% of assets |
| **Plume** | $149.7M RWA hosted | PLUME market cap $65.9M — **less than the assets on the chain** |

Whatever these tokens capture, it is not the growth of the businesses they are attached to. The one entity in this document whose equity does track its fundamentals is **Figure — and that value accrues to Nasdaq-listed FIGR stock, not to HASH.** This is the clearest structural statement in the dataset about where RWA value has actually accrued: to regulated equity, not to protocol tokens.

### 15.8 Data quality in this sector is poor, and that is itself a finding

Documented cross-source conflicts found in this research:

| Item | Conflict |
|---|---|
| **BUIDL AUM** | rwa.xyz $2.67B vs DefiLlama $3.49B — **$819M gap isolated entirely to the Aptos line** (DefiLlama $821.9M vs rwa.xyz $16.2M). Unresolved. CoinDesk's independent "~$2.5B" (3 Aug 2026) favours rwa.xyz |
| **USYC AUM** | Two independent sources agree at ~$3.00B; **Circle's own website shows $312.9M** — roughly 10x too low, and close to USYC's actual mid-2025 value. The issuer's own disclosure is stale by over a year |
| **Midas** | DefiLlama $115.4M vs Midas's own site $581.6M — a 5x gap |
| **Etherfuse** | ~$0.97M vs ~$19M — a 19x gap, likely a missing Stellar deployment |
| **MANTRA token** | CoinGecko $0.00545/$30.1M vs CoinMarketCap $0.0572/$68.1M — ~10x on price, from a partially-indexed 1:4 token swap |
| **xStocks** | rwa.xyz $540.3M vs DefiLlama $369.4M |
| **Tether Gold** | rwa.xyz $2.46B vs DefiLlama $2.90B — ~$440M unexplained |
| **iBENJI** | ~$734M (mid-2026 press) vs $1.74B (rwa.xyz, 5 Aug 2026) |
| **Franklin "BENJI" press figures** | Routinely quoted at $2.5B when the named registered fund (FOBXX) is $721–753M — the $2.5B is the whole Benji *platform* |
| **USDY issuer** | Ondo's docs say **Ondo Global Markets (BVI) Limited** since 15 Dec 2025; rwa.xyz still shows a **US** issuer — an aggregator being wrong about legal structure, not just size |
| **USYC domicile** | Circle's own page names a **Cayman** fund and a **Bermuda** regulator in the same document |
| **Real-estate total** | rwa.xyz's table ($202.5M) **excludes RealT ($156.8M) and Lofty ($100.1M)**, both of which DefiLlama tracks |
| **rwa.xyz internal** | Home page $37.38B vs networks page $37.45B on the same day |
| **Maple's own AUM** | Maple's site reports **$4.31B** by adding **$1.90B of borrower collateral** to **$1.54B of loans**. DefiLlama reports $2.27B. Collateral posted *against* a loan is not assets under management |
| **Goldfinch's "borrowed" line** | DefiLlama's $56.1M borrowed figure **dropped to $0 on 25 Jun 2026 — one day after the wind-down vote.** That is an accounting change, not repayment. $53.82M remains outstanding and none of it is performing |
| **Clearpool TVL composition** | $20.95M headline is **98.8% a Flare T-bill pool**; the credit business it is known for is $256,219 |
| **Spiko's "growth"** | Not organic. TVL rose **+82.2% in a single day** (24 Jul 2026, +$1,009,936,949) when DefiLlama started counting the SAFO fund. Spiko's own blog shows Smart Cash already held >$1B two days earlier — the jump is an adapter change, not an inflow. **51.11% of "Spiko" is an Amundi/BNP total-return-swap fund, not Treasuries** |
| **Midas's "−87.56%" drawdown** | Mostly a **DefiLlama adapter rewrite on 3 Dec 2025**; like-for-like decline is **−60.9%** |
| **OpenEden USDO peak** | An earlier pass recorded a peak of ~$80M; the true ATH is **$298.9M (16 Jul 2025)**, making the real drawdown **−91.69%**, not what was first written |
| **Figure YLDS** | **Provenance's own documentation describes YLDS as an FDIC-insured deposit share; Figure's SEC filings describe it as a legally *unsecured* face-amount certificate** (ICA file 811-23913, S-1 333-275154). These are materially different instruments with materially different investor protections. Also: ~79% of the $630m outstanding (2 Aug 2026) is **related-party held** |
| **Figure incorporation** | EDGAR metadata records Delaware; the 2026-06-10 merger 8-K describes a **Nevada** corporation |
| **"TVL" that is not TVL** | **93% of Figure Markets' $1.57B DefiLlama TVL is customer US-dollar cash** (`UUSD.TRADING`), not on-chain value. Real crypto/RWA on the venue ≈$106M. A custodial balance is being reported in a DeFi TVL table |
| **Double-counting** | **Hastra ($500.7M) is ~99.9% wrapped YLDS**, and **Democratized Prime ($175.3M) is 100% YLDS**. Counting Hastra, DEMO and YLDS separately triple-counts the same instrument |
| **Hastra chain description** | DefiLlama calls it "on the Solana blockchain"; Ethereum is now the larger deployment ($327.5M vs $172.8M) |

For a sector whose entire value proposition is transparency and verifiable ownership, the headline numbers are not cleanly knowable from public sources — including, in two cases, from the issuers' own websites.

---

## 16. Open items and explicitly unverified claims

Recorded so that no figure in this document is mistaken for a verified one.

**Structural / legal**
1. **BUIDL's true AUM** — the ~$819M Aptos discrepancy is unresolved.
2. **USYC's current legal issuer and domicile** — Cayman vs Bermuda conflict inside Circle's own page.
3. **Tether Gold (XAUT)**: issuing entity, jurisdiction, regulator, vault location, custodian, fee schedule and minimum redemption — **none retrievable from the primary source**, which renders its key figures as client-side JavaScript.
4. **Republic's Mirror Token structure** — issuing entity per token, redemption mechanics, fee schedule. republic.com returned HTTP 403.
5. **INX** — current AUM, trading volume, and the precise terms of its relationship with Republic.
6. **iBENJI** — exemption relied upon; **gBENJI** — full legal structure.
7. Custodian/auditor identities: Ondo OUSG's bank custodian and audit firm; USYC's bank custodian; Ondo Stocks' "regulated custodial broker-dealer".

**Events**
8. **MANTRA April 2025** — on-chain forensics, the liquidated counterparty's identity, MANTRA's full official response, any investigation outcome, and the post-collapse status of the DAMAC agreement. Also whether the announced partnerships were binding contracts or MOUs.
9. **The reported $3.5M → $200K investor loss** in the MANTRA collapse is an anecdote, not verified data.
10. **Tangible / Real USD (USDR)** — depeg date, mechanics and loss figures. Current docs do not discuss it.
11. **Cause of Superstate USCC's −83.9% collapse** — basis compression strongly implied by the 0.32% 7-day APY, not directly sourced.
12. **Exact Usual USD0++ redemption-term change mechanics** of January 2025.
13. **RealT** — reported property-management problems, Detroit-portfolio criticism, and any litigation or regulatory action.

**Figures**
14. **Etherfuse TVL** — true value somewhere in a $1M–$19M range.
15. **Monday Trade** — all volume, TVL and user figures; the site renders them as `--` placeholders and DefiLlama does not list the protocol.
16. **Pharos** — the "$52M" funding figure (ambiguous on the site), "174M wallet addresses", "3B testnet users", the "$1.5B RWA exchange pipeline", official Circle USDC/CCTP status, and whether ZK-KYC is live or announced.
17. **alpha_ledger and MercadoBitcoin** asset counts (1,425 / 847 per a 4 Aug 2026 social-media ranking) — rwa.xyz platform pages returned HTTP 500.
18. **Ostium** — exact opening/closing fee rates, maximum leverage per asset class, liquidation parameters (docs rate-limited).
19. **ERC-3643 / Tokeny "$32B tokenized"** — published without a date and not independently reconcilable.
20. **Specific venues accepting BUIDL and USYC as collateral** (Deribit, Crypto.com, FalconX, Komainu are widely reported but were not re-verified).
21. **Whether any Superstate Direct Issuance primary capital raise has completed** as of 5 Aug 2026.
22. **Canton** — the network's actual asset totals are unverifiable by design; every figure about what it holds comes from participants.

**Research constraint note.** The session's WebSearch budget (200 calls) was exhausted partway through this research. All subsequent findings were obtained via direct WebFetch of known URLs, Jina Reader for JavaScript-rendered pages, the DefiLlama REST API (`api.llama.fi`, `coins.llama.fi`), the CoinGecko API, and SEC EDGAR. This biases the document toward primary sources — which is preferable — but it means **"no incident found" should be read as absence of evidence rather than as a verified clean record**, particularly for the criticisms and incidents sections.

---
