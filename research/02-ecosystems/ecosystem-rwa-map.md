# Ecosystem RWA Map

**Where real-world-asset activity actually lives, ecosystem by ecosystem.**

Research date: **2026-08-05**. Every figure below carries a source and an as-of date. Where a chain's own marketing number conflicts with third-party data, both are reported and the gap is flagged. Nothing in this document is a recommendation — it is a data map.

### Contents

| § | Ecosystem | § | Ecosystem |
|---|---|---|---|
| [0](#0-read-this-before-any-number) | Methodology — read first | [12](#12-plume-network) | Plume Network *(priority)* |
| [1](#1-comparison-table--all-20-ecosystems) | Comparison table, all 20 | [13](#13-canton-network) | Canton Network *(priority)* |
| [2](#2-ethereum-mainnet) | Ethereum mainnet | [14](#14-provenance-blockchain) | Provenance Blockchain *(priority)* |
| [3](#3-arbitrum) | Arbitrum | [15](#15-stellar) | Stellar |
| [4](#4-base) | Base | [16](#16-xrp-ledger) | XRP Ledger |
| [5](#5-polygon) | Polygon | [17](#17-algorand) | Algorand |
| [6](#6-avalanche--including-evergreen-subnets--avalanche-l1s) | Avalanche + Evergreen *(priority)* | [18](#18-tezos-and-etherlink) | Tezos + Etherlink |
| [7](#7-bnb-chain) | BNB Chain | [19](#19-hedera) | Hedera |
| [8](#8-solana) | Solana | [20](#20-chainlink--cross-chain-rwa-infrastructure) | Chainlink *(infrastructure)* |
| [9](#9-aptos) | Aptos | [21](#21-comparison--who-competes-on-what-where-the-concentration-is-who-gained-and-lost) | **Comparison & synthesis** |
| [10](#10-sui) | Sui | [22](#22-explicitly-unverified--do-not-treat-as-established) | Unverified / method caveats |
| [11](#11-injective) | Injective *(priority)* | | |

---

## 0. Read this before any number

Three measurement systems disagree about "how much RWA is on chain X", and they disagree for structural reasons. Mixing them produces nonsense.

| Source | What it counts | Global total | As of |
|---|---|---|---|
| rwa.xyz **Distributed** | Tokens investors can hold in their own wallets/custodians and transfer peer-to-peer. Excludes stablecoins. | **$37.45B** | 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks) |
| rwa.xyz **Represented** | Assets whose authoritative record lives off-chain and is mirrored on-chain; cannot leave the issuing platform. A recordkeeping layer. | **$419.71B** | 2026-08-05 — same |
| rwa.xyz **stablecoins** | Tracked separately from RWAs | **$295.85B** | 2026-08-05 — same |
| DefiLlama **RWA category** | ~153 protocols DefiLlama tags "RWA". Excludes most stablecoins; excludes Canton and Provenance entirely. | **$26.78B** | 2026-08-05 — [defillama.com/protocols/RWA](https://defillama.com/protocols/RWA) |

Also from rwa.xyz on 2026-08-05: **1,589,077 total RWA holders** (+52.51% in 30d), **280.57M stablecoin holders**, **38 networks tracked**.

**The Distributed/Represented split is the single most important methodology fact in this document.** rwa.xyz introduced it on 2025-11-21 ([A New Framework for Tokenized Assets](https://app.rwa.xyz/blog/a-new-framework-for-tokenized-assets-distributed-and-represented)). Before that date it published one blended "RWA Total Value" column. Any Aug-2025 → Aug-2026 comparison therefore compares a blended number against a split one, and the distortion is severe on exactly the chains whose headline numbers look most impressive (Canton, Provenance, Avalanche, XRPL, Aptos, ZKsync Era).

Three headline numbers in the public discourse are, on inspection, not what they appear to be:

- **Canton's $379.44B** is one asset (Broadridge DLR), zero holders, zero transfer volume — and the number is Broadridge's *daily repo turnover*, a one-day flow, displayed in a field where every other chain reports a stock of assets.
- **Avalanche's $11.41B "Represented"** is 83% one asset: the DOM X Arizona Copper-Gold Project (AZX1), $11.06B, issued by DOMEBRIDGE AZ LLC via Bridgetower — a mining-claim valuation, not institutional adoption.
- **Provenance's $20.80B "Represented"** is Figure's own loan book mirrored on Figure's own chain. Distributed value is $21.8M — 0.1%.

Strip represented value and the picture inverts completely. **Distributed value is where investors actually hold transferable tokenized assets, and it is overwhelmingly concentrated on Ethereum.**

---

## 1. Comparison table — all 20 ecosystems

Ranked by rwa.xyz **Distributed** RWA value, 2026-08-05, from [app.rwa.xyz/networks](https://app.rwa.xyz/networks). "—" means rwa.xyz reports no value in that column; "n/t" means the chain is not tracked by rwa.xyz at all.

| # | Ecosystem | Distributed | Represented | % Dist. | Total excl. stables | RWA count | RWA holders | Stablecoin mcap |
|---|---|---|---|---|---|---|---|---|
| 1 | **Ethereum** | $17,105,072,765 | $97,409,549 | 99.4% | $17.20B | 1,737 | 221,475 | $155.10B |
| 2 | **BNB Chain** | $5,835,001,227 | — | 100.0% | $5.84B | 1,196 | 309,680 | $12.94B |
| 3 | **Solana** | $3,687,602,030 | $125,856,305 | 96.7% | $3.81B | 2,595 | 325,671 | $16.00B |
| 4 | **Stellar** | $3,066,679,916 | $78,617,487 | 97.5% | $3.15B | 70 | 19,191 | $389.67M |
| 5 | **Avalanche** | $1,922,086,452 | $11,406,846,403 | 14.4% | $13.33B | 354 | 9,223 | $870.56M |
| 8 | **Arbitrum** | $818,384,834 | $21,171,334 | 97.5% | $839.56M | 2,756 | 9,290 | $3.92B |
| 9 | **Polygon** | $495,428,484 | $676,670,770 | 42.3% | $1.17B | 405 | 22,524 | $3.05B |
| 10 | **Monad** *(us)* | $465,546,606 | — | 100.0% | $465.55M | 22 | 1,269 | $591.97M |
| 11 | **XRP Ledger** | $368,820,221 | $4,057,534,447 | 8.3% | $4.43B | 373 | 4,064 | $901.46M |
| 12 | **Base** | $347,626,689 | $23,000,000 | 93.8% | $370.63M | 396 | 36,659 | $4.50B |
| 15 | **Plume** | $117,990,605 | $32,993,416 | 78.1% | $150.98M | 486 | 249,245 | $10.62M |
| 16 | **Hedera** | $78,011,226 | $72,030,028 | 52.0% | $150.04M | 82 | 315 | $32.85M |
| 17 | **Aptos** | $69,653,494 | $570,239,261 | 10.9% | $639.89M | 14 | 10 | $1.32B |
| 19 | **Algorand** | $47,620,500 | — | 100.0% | $47.62M | 2 | — | — |
| 23 | **Provenance** | $21,844,623 | $20,796,314,496 | 0.1% | $20.82B | 2 | 189 | $594.17M |
| 27 | **Sui** | $14,328,080 | — | 100.0% | $14.33M | 4 | — | — |
| 35 | **Canton** | — | $379,435,134,965 | 0% | $379.44B | 1 | — | — |
| — | **Injective** | **$0.00** | **$0.00** | — | **$0** | **0** | **0** | $15.13M (DefiLlama) |
| — | **Tezos** | n/t | n/t | — | n/t | n/t | n/t | — |
| — | **Chainlink** | n/a — infrastructure | n/a | n/a | n/a | CCIP: 266 tokens | n/a | n/a |

**Chainlink is infrastructure, not a chain.** CCIP is live on **77 mainnet networks carrying 266 tokens** ([docs.chain.link/ccip/directory/mainnet](https://docs.chain.link/ccip/directory/mainnet), 2026-08-05) — **including Monad, at 24 lanes and 22 tokens.** Full per-chain availability matrix in §20.7.

Rank column is rwa.xyz's own ordering across all 38 networks, which sorts by **distributed** value — this is why Canton sits at #35 and Provenance at #23 despite carrying the two largest headline totals in the industry.

Not in scope but present in the table for context: Liquid Network #6 ($1.33B), ZKsync Era #7 ($960.67M distributed / $2.20B represented), SEI #13 ($289.04M), Mantle #14 ($194.89M), Pharos #18 ($65.43M), Robinhood #20 ($28.23M, 367,028 holders), Optimism #21, Ink #22, Tempo #24, XDC #25, Noble #26, NEAR #28, Gnosis #29, HyperEVM #30, MANTRA #31 ($369K distributed / $117.66M represented), TRON #32, Plasma #33, Celo #34, Rootstock #36.

### 1b. Concentration, in one line

The top 4 chains by distributed value — Ethereum, BNB Chain, Solana, Stellar — hold **$29.69B of $37.45B, or 79.3%** of all distributed RWA value on 2026-08-05. Ethereum alone holds **45.7%**.

---

## 2. Ethereum mainnet

### 2.1 Total RWA value

- **$17,202,482,314** excl. stablecoins = $17,105,072,765 distributed + $97,409,549 represented. 1,737 RWA assets, 221,475 RWA holders. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- Network page detail: RWA 30D transfer volume **$12.23B (−58.51%)**; stablecoin market cap **$155.37B (−1.07%)**; stablecoin 30D transfer volume **$1.64T**; 25.94M stablecoin holders. **Distributed value −8.33% over 30d.** — [app.rwa.xyz/networks/ethereum](https://app.rwa.xyz/networks/ethereum)
- DefiLlama RWA category: **$13,598,607,579**, 50.78% of all RWA TVL — [api.llama.fi/protocols](https://api.llama.fi/protocols), 2026-08-05
- Total Ethereum chain TVL **$41.01B** — [api.llama.fi/v2/chains](https://api.llama.fi/v2/chains), 2026-08-05
- Ethereum Foundation's institutional site claims "**41% of all onchain RWAs deployed on Ethereum and its L2s, and $167B in stablecoin TVL**" — [institutions.ethereum.org](https://institutions.ethereum.org/) (undated, © 2026)

**Largest non-stablecoin assets on Ethereum** (rwa.xyz, 2026-08-05):

| Asset | Platform | Class | Value | Holders |
|---|---|---|---|---|
| Tether Gold (XAUT) | Tether Holdings | Commodities | $2,394,003,803 | 60,262 |
| Paxos Gold (PAXG) | Paxos | Commodities | $1,790,683,911 | 81,307 |
| Staked USDe (sUSDe) | Ethena | Active strategies | $1,558,610,024 | 10,431 |
| Ondo USDY | Ondo | Treasuries | $1,109,319,583 | 1,060 |
| BlackRock BUIDL | Securitize | Treasuries | $963,950,997 | **8** |
| Janus Henderson JTRSY | Centrifuge | Treasuries | $871,287,533 | **17** |
| **JPMorgan JLTXX** | Kinexys | Treasuries | $797,011,777 | **5** |
| Invesco USTB | Superstate | Treasuries | $769,127,139 | 91 |
| WisdomTree WTGXX | WisdomTree | Treasuries | $751,995,124 | 58 |
| Syrup USDC | Maple | Asset-backed credit | $739,475,068 | 3,271 |
| ChinaAMC CUMIU | Libeara | Treasuries | $550,768,723 | **1** |

Stablecoins for scale: USDT $83.47B, USDC $47.37B, USDS $6.50B, DAI $4.03B, USDe $3.31B, PYUSD $1.78B, USD1 $1.54B, USDf $1.26B, GHO $649.0M, RLUSD $644.7M, USDG $469.3M, USDtb $353.2M, EURC $333.0M.

Platform league table (incl. stablecoins): Tether Holdings $85.8B, Circle $47.8B, Sky $6.5B, Ethena $4.9B, Paxos $4.1B, MakerDAO $4.0B, Ondo $1.9B (442 assets), BitGo $1.6B, Securitize $1.4B (14 assets), Falcon Finance $1.3B.

**Tokenized treasuries by network** (rwa.xyz, 2026-08-05, [app.rwa.xyz/treasuries](https://app.rwa.xyz/treasuries)): Ethereum **$7.2B**, BNB Chain $4.8B, Stellar $1.2B, Solana $1.1B, Avalanche C-Chain $833.6M, XRP Ledger $283.0M. Arbitrum, Base and Polygon do not make the top six — each holds under $283M.

Global asset-class totals, rwa.xyz 2026-08-05: U.S. Treasury funds $16.17B distributed / $83.47M represented, 85 assets, 62,959 holders, 7D APY 3.28% ([treasuries](https://app.rwa.xyz/treasuries)); Commodities $4.58B / $3.15B, 253.74K holders ([commodities](https://app.rwa.xyz/commodities)); Active strategies $3.54B / $283.97M, 47 assets ([active-strategies](https://app.rwa.xyz/active-strategies)); PE/VC $2.29B, 30 assets, 7,240 holders ([private-equity-venture-capital](https://app.rwa.xyz/private-equity-venture-capital)); Tokenized stocks $2.28B / $20.56M, **982,890 holders** ([stocks](https://app.rwa.xyz/stocks)).

### 2.2 What is deployed and what it tokenizes

**Tokenized treasuries / MMFs.** BlackRock **BUIDL** (Securitize) $3,493,655,783 total across Ethereum, Aptos, Solana, Avalanche, BNB Chain, Optimism, Arbitrum, Polygon — Ethereum leg $963.95M. Circle **USYC** (ex-Hashnote) $3,004,114,878 across BNB Chain, Ethereum, Noble, Near. **Ondo** Yield Assets $2,528,148,439 (Ethereum, Stellar, Sei, XRPL, Solana, Mantle, Noble, Sui, Aptos, Arbitrum, Polygon, Plume); USDY $2,152,649,158; OUSG $450,853,995; **Ondo Global Markets** $943,168,824 (Ethereum, BNB Chain, Solana only); Ondo Stocks TVL $993.97M across 440+ assets, marked "Not Available in US" ([ondo.finance](https://ondo.finance/), 2026-08-05). Franklin Templeton **iBENJI** $1,731,124,250 (BNB Chain, Ethereum) and **BENJI** $721,132,082 (8 chains). Superstate **USTB** $786,818,986 (Ethereum, Solana, Plume only). **WisdomTree** $775,747,189; WTGXX $765,302,441. **Centrifuge** $1,627,980,909 (Ethereum, Avalanche, Base, Plume, Monad, Pharos, BNB Chain, Optimism, Arbitrum, HyperEVM) — JTRSY $881.7M, JAAA $690.1M. **Kinexys (JPMorgan)** JLTXX $797,011,777 and MONY $102,219,350, **Ethereum only**. **Libeara (Standard Chartered)** CUMIU $550.77M, BELIF $102.95M, CUMBU $31.18M, CUMFU $15.50M. **OpenEden** TBILL $255,532,127, USDO $24,841,353. **VanEck VBILL** $191,819,467. **Fidelity** FDIT $59,597,409 (represented), FILQ $75,544,734 via Sygnum, FIUSD $23,868,098 on ZKsync Era. **UBS uMINT** $16,213,427. **Spiko** $2,265,146,183 across Stellar, Arbitrum, Ethereum, Polygon, Base, Starknet, Etherlink. **Midas** $115,443,517 across 31 chains. Matrixdock STBT $23,541,013 and XAUM $62,296,736. State Street Galaxy SWEEP $160.77M (Solana). Guggenheim DCP (Zeconomy) $40.36M.

**Private credit.** Maple **syrupUSDC** $1,387,446,748 (Arbitrum, Base, Ethereum, Ink, Monad, Robinhood, Solana, Tempo) and **syrupUSDT** $504,970,889. Securitize AAA CLO (STAC) $354,188,100. Apollo **ACRED** $115,276,096 (Ethereum, Solana, Aptos, Sei, Ink, Avalanche, Polygon). Tradable ~$519M in three notes, **all on ZKsync Era**. Hastra PRIME $492.17M. Pareto/FalconX Credit Vault $180.54M. Asseto $206.67M. Huma PST $218.88M (Solana). PACT Berkeley Square EM portfolios $328M (Aptos). Clearpool TPOOL $20,690,476. Nest Credit $112.29M (Plume, Solana, Ethereum). **Goldfinch is winding down** — GIP-87 passed 2026-06-23. **TrueFi is now Brila Finance.**

**Tokenized equities.** Backed/**xStocks** $369,422,569 (Solana, Arbitrum). Dinari (Kinto, Plume, Ethereum, Blast, Arbitrum, Base). st0x on Base. Ondo tokenized equities (SPY, QQQ, NVDA, TSLA, GOOGL, MSTR, HIMS, CRCL, MU, INTC, PDD) on Ethereum, BNB Chain, Solana. Securitize Corp. (SECZ) $163,842,687 (Avalanche, Solana). Exodus Movement Class B (EXODB) $101,086,699 on **Arbitrum**.

**Commodities.** Tether Gold $2,903,379,953 (Ethereum, Monad, Plasma, Avalanche, Arbitrum, Celo, Ink, Polygon). Paxos Gold $1,800,983,799 **Ethereum only**. Pleasing Gold $79,034,260 (Arbitrum). Justoken JSOY_OIL $425,470,647 + JSOY $161,486,518 (Polygon).

**Real estate.** RealT $156,807,567 **Gnosis only**. Lofty $100,082,859 **Algorand only**. Groma GRO $68,584,902 (Base). T-RIZE Vision 87 $23,000,000 (Base). Reental $80.0M / 58 assets and Binaryx $8,793,697 (Polygon). Estate Protocol $13,949,296 (Arbitrum).

**PE/VC.** Blockchain Capital BCAP $957,287,820 (Ethereum, ZKsync Era) — largest tokenized VC fund. Ctrl Alt Titan III $362.18M and Hera I $342.18M (Solana). Mubadala Capital MCAS-TA $15.86M + MCAS-TD $10.0M via KAIO/Tokeny-by-Apex on **Base**. KKR, Hamilton Lane, ParaFi via Securitize. Republic Note $12,407,208 (Avalanche).

### 2.3 Ecosystem RWA infrastructure

**Standards.** ERC-20 base. **ERC-3643 / T-REX** is the dominant permissioned-security standard — "over **$32 billion**" tokenized, audited by Hacken; association founding members include Apex Group, Archax, Bitstamp, Capgemini, CMS Law, DLA Piper, Invesco, Norton Rose Fulbright **and Polygon** ([erc3643.org](https://www.erc3643.org/), 2026-08-05). Tokeny reports the same $32B across 120+ customers since 2017 ([tokeny.com](https://tokeny.com/)). **This is the most important competitive fact in the standards layer: $32B of permissioned RWA runs on a free, open, chain-agnostic standard.**

**ERC-7943 (uRWA)** reached **Final status 2026-05-26** ([erc7943.org/news](https://www.erc7943.org/news); EIP submitted 2025-06-10, [eips.ethereum.org/EIPS/eip-7943](https://eips.ethereum.org/EIPS/eip-7943)). Defines `canSend`/`canReceive`/`canTransfer`/`getFrozenTokens`/`forcedTransfer`/`setFrozenTokens` over ERC-20/721/1155/6909 — deliberately more minimal than ERC-3643, naming-compatible with it. Public launch 2025-09-10 with 11 founding orgs; Casper Network joined 2025-12-02; 15+ backers including Brickken, Stobox, DigiShares, Propchain, RealEstate.Exchange, Hacken, QuillAudits, CMTA Swiss, Compellio, Zoth.

**Identity/compliance.** ONCHAINID (Tokeny) pairs with ERC-3643. Privado ID (ex-Polygon ID) exists but is a Polygon spin-out. Verite/Circle Verite and Quadrata current status: **unverified**.

**Oracles.** Chainlink **SmartData** = Proof of Reserve + **NAVLink** (NAV for tokenized funds) + **SmartAUM** ([docs.chain.link/data-feeds/smartdata](https://docs.chain.link/data-feeds/smartdata)). Chainlink went live on **Canton** as a super-validator with PoR, NAVLink and CCIP on **2026-02-25** ([PR Newswire](https://www.prnewswire.com/news-releases/chainlink-now-live-on-canton-accelerating-institutional-grade-tokenization-at-scale-302696344.html)).

**Transfer agents / platforms live on Ethereum:** Securitize (14 assets, $1.4B), Tokeny/Apex, WisdomTree, Libeara, Sygnum Bank, Archax, Zeconomy, OpenTrade, Asseto, DigiFT, Kinexys.

**Custody.** BNY Mellon is named custodian of BUIDL; Clear Street custodian of OUSG. Anchorage Digital issues USDtb ($353,224,378, GENIUS Act framework). BitGo issues USD1 ($1,539,248,231). Fireblocks markets a tokenization product ([fireblocks.com/products/tokenization](https://www.fireblocks.com/products/tokenization)) without enumerating chains.

### 2.4 Official ecosystem RWA programs

- **[institutions.ethereum.org](https://institutions.ethereum.org/)** — an Ethereum Foundation-run institutional property positioning Ethereum as "The Institutional Liquidity Layer." Case studies (BlackRock via Securitize, Coinbase Base, Visa, eToro); resource library (RedStone on Securitize and DeFi-ready RWAs, 2026-02-26; IPTF "Public Rails vs Private Ledgers," 2026-01-30; Fusaka docs, 2025-12-09). Displayed logos: BlackRock, Citi, Coinbase, eToro, Fidelity, JPMorgan, Mastercard, Robinhood, Sony, Standard Chartered, SWIFT, UBS.
- **Etherealize** — institutional go-to-market arm. **Raised $40M, announced 2025-09-03**, backed by Electric Capital and Paradigm ([etherealize.com](http://www.etherealize.com/)). Three stated capabilities: tokenization of multi-trillion-dollar assets, Ethereum-native settlement engines, institutional-grade privacy environments.
- **Ethereum privacy roadmap** ([ethereum.org/roadmap/privacy](https://ethereum.org/roadmap/privacy/), page updated 2026-07-30). Three pillars: private reads (anonymous RPC, PIR), private writes (Frame Transactions EIP-8141, FOCIL EIP-7805, keyed nonces EIP-8250, shielded pools EIP-8182), private proving (ZK + FHE selective disclosure). Proposals under consideration for the **Hegotá** upgrade (after Glamsterdam); "timelines are targets, not guarantees." Explicitly frames compliance-aware privacy (privacy pools requiring proofs of non-intersection with known malicious addresses).
- Enterprise Ethereum Alliance / InterWork Alliance / GBBC current activity: **unverified**.

### 2.5 What Ethereum pitches to RWA issuers

Verbatim from [institutions.ethereum.org](https://institutions.ethereum.org/), 2026-08-05:

- "**The Institutional Liquidity Layer.**"
- **Resilience** — "Zero downtime through 15+ successful network upgrades." **Flexibility** — "Complete freedom from lock-in to any single vendor." **Credible Neutrality** — "**No single point of failure, no central coordinator, no pause button.**" **Decentralization** — "$78.1B+ in economic security distributed across geographies." **Deep Liquidity** — "$2.08B+ in daily DEX volume."
- Geoffrey Kendrick (Standard Chartered), quoted on the page: "**All of this growth will happen on Ethereum because TradFi trusts Ethereum.**" Tom Zschach (SWIFT CIO): "**Banks aren't building on 2015 Ethereum, they're using today's Ethereum stack.**"
- Cited stats: 41.7M ETH / $78.1B securing the network; 11 years uninterrupted uptime; $41B DeFi TVL (63%+ of all blockchains); 53%+ of global stablecoin supply; 41% of all onchain RWAs on Ethereum + L2s; $167B stablecoin TVL; Kendrick's $34B→$300B RWA projection.

Note: "**no pause button**" is precisely the property a compliance-native design exists to provide, and Ethereum markets its absence as a virtue. That is the cleanest statement of the architectural fork in this entire document.

### 2.6 Institutional partnerships and real-world issuers

- **BlackRock** — BUIDL $963,950,997 Ethereum leg (global $2,673,461,059), via Securitize, BVI-domiciled, Reg D, custodian BNY Mellon, $5,000,000 minimum, 0.20–0.50% mgmt fee. Largest single 30D net inflow globally: **+$447M**.
- **JPMorgan / Kinexys** — JLTXX $797,011,777 and MONY $102,219,350, both Ethereum-only, both '40 Act / SEC-regulated. Separately, **JPMD deposit token launched on Base**, not Ethereum.
- **Franklin Templeton** — iBENJI $1,731,124,250, BENJI $721,132,082.
- **Fidelity** — FDIT $59,597,409; FILQ $75,544,734 via Sygnum. **UBS** — uMINT $16,213,427. **Standard Chartered / Libeara** — $700.4M across four funds.
- **Invesco** (Superstate USTB) $769,127,139; **WisdomTree** WTGXX $751,995,124; **Janus Henderson** (Centrifuge) JTRSY $871,287,533 + JAAA; **VanEck** VBILL; **Apollo** ACRED; **Hamilton Lane, KKR, ParaFi** via Securitize.
- **Blockchain Capital BCAP** $957,287,820 — largest tokenized VC fund.
- **Société Générale / SG-FORGE** — CoinVertible live ([sgforge.com](https://www.sgforge.com/product/coinvertible/), 2026-04-08); **2026-05-13** announced bringing CoinVertible to **Canton** ([sgforge.com](https://www.sgforge.com/sg-tokenized-finance-and-bring-coinvertible-to-canton/)); **2026-02-18** EURCV expanded to **XRP Ledger**; **2026-05-25** first tokenized bond issued in the U.S.; **2026-01-15** working with SWIFT to settle tokenized bonds ([CoinDesk](https://www.coindesk.com/business/2026/01/15/societe-generale-works-with-swift-to-settle-tokenize-bonds-using-cash-and-stablecoins)). **SG-FORGE's 2026 direction of travel is toward Canton and XRPL, not Ethereum mainnet.**

### 2.7 What is conspicuously missing on Ethereum

- **No protocol-level permissioned transfer enforcement.** Compliance is entirely application-layer (ERC-3643, ERC-7943, ONCHAINID). ERC-7943 only reached Final 2026-05-26 and its named adopters are small platforms (Brickken, Stobox, DigiShares) — not BlackRock or JPMorgan.
- **No native privacy.** The privacy roadmap's core EIPs (8141, 7805, 8250, 8182) are still under consideration for Hegotá with no dates. Every institutional position size, holder count and redemption is public — BUIDL's 8 holders and JLTXX's 5 holders are visible to anyone.
- **Cost and throughput.** Ethereum's own answer is L2s, which fragments the RWA base rather than concentrating it.
- **Holder concentration = no real secondary market.** BUIDL 8 holders, JTRSY 17, JLTXX 5, WTGXX 58, USTB 91, CUMIU 1, MONY 5. This is distribution, not trading.
- **Transfer volume is contracting.** RWA 30D transfer volume −58.51%, stablecoin 30D volume −32.59%, distributed value −8.33% over 30 days.
- **The two biggest RWA numbers in the industry are not here.** Figure's $20.8B HELOC token is on Provenance; Canton carries $379.4B of represented value. Both are purpose-built permissioned ledgers that chose not to use Ethereum.
- **KYC is off-chain.** Eligibility (Qualified Purchaser, Reg D, $100k–$5M minimums) is enforced by the transfer agent, not the chain.

### 2.8 Twelve-month trend

| Metric | 2025-08-06 | 2026-08-05 | Change |
|---|---|---|---|
| rwa.xyz RWA value (excl. stables) | $7,066,337,403 | $17,202,482,314 | **+143%** |
| Share of all-network RWA | 54.4% | **45.7%** | **−8.7pp** |
| RWA asset count | 341 | 1,737 | +409% |
| RWA holders | 82,313 | 221,475 | +169% |
| Stablecoin market cap | $140,478,474,938 | $155,098,534,306 | +10.4% |
| DefiLlama RWA-category TVL | $9,402,191,492 | $13,535,600,511 | +44% |

Sources: [Wayback snapshot of app.rwa.xyz/networks, 2025-08-06](http://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks); [app.rwa.xyz/networks](https://app.rwa.xyz/networks) 2026-08-05; DefiLlama per-protocol history.

**Read:** Ethereum grew RWA value 2.4x but **lost ~9 points of share**. The global pool grew faster (+183%), pulled by BNB Chain, Solana, Stellar and Avalanche. DefiLlama shows Ethereum essentially flat Feb→Aug 2026 ($13.38B → $13.54B) — the growth happened in H2 2025.
---

## 3. Arbitrum

### 3.1 Total RWA value

- **$839,556,168** excl. stablecoins = $818,384,834 distributed + $21,171,334 represented. **2,756 RWA assets** (2nd-highest asset count of any chain) but only **9,290 RWA holders**. Rank #8. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- Network page: distributed **−4.65% 30d**, represented −6.99%, RWA 30D transfer volume $193.94M (−11.30%), stablecoin mcap $3.92B (−3.75%), 11.47M stablecoin holders — [app.rwa.xyz/networks/arbitrum](https://app.rwa.xyz/networks/arbitrum)
- DefiLlama RWA category: **$565,062,133**, 2.11% share. Total Arbitrum chain TVL $1.19B.
- Arbitrum's own H1 2026 report claims "**RWA AUM ~$850M (3x YoY growth)**" and "2,000+ RWA assets" — [blog.arbitrum.foundation](https://blog.arbitrum.foundation/arbitrum-h1-2026-the-programmable-economy-is-accelerating/), 2026-07-14. Consistent with rwa.xyz.

| Asset | Platform | Class | Value | Holders |
|---|---|---|---|---|
| Spiko EU T-Bills (EUTBL) | Spiko | Non-U.S. govt debt | $342,852,282 | 669 |
| Exodus Movement Class B (EXODB) | Securitize | Private equity | $101,086,699 | **1** |
| Pleasing Gold (PGOLD) | Pleasing Golden | Commodities | $79,034,260 | 241 |
| Spiko Amundi Overnight EUR (eurSAFO) | Spiko | Active strategies | $78,848,680 | 333 |
| Franklin Templeton BENJI | FT Benji | Treasuries | $49,706,532 | 7 |
| Delta Wellington Ultra Short Treasury (ULTRA) | Libeara | Treasuries | $38,110,094 | 2 |
| Spiko US T-Bills (USTBL) | Spiko | Treasuries | $27,549,711 | 217 |
| BlackRock BUIDL | Securitize | Treasuries | $24,527,894 | 4 |
| WisdomTree WTGXX | WisdomTree | Treasuries | $11,218,250 | 4 |
| WisdomTree Floating Rate (USFR.d) | Dinari | Treasuries | $7,201,882 | 30 |
| Ondo USDY | Ondo | Treasuries | $5,644,604 | 615 |

Platform league table (incl. stablecoins): Circle $2.6B, Arbitrum L1 Custom Gateway $871.7M, **Spiko $467.2M**, Paxos $224.2M, USDai Protocol $175.7M, Securitize $125.6M, Pleasing Golden $79.0M, Franklin Templeton $49.7M, Libeara $38.1M, Multipli $32.2M.

### 3.2 What is deployed

DefiLlama Arbitrum-leg TVL (2026-08-05): Spiko $463,473,061; Theo thBILL $37,092,643; BUIDL $24,530,035; Stobox $13,952,059; Estate Protocol $13,949,296; Ondo Yield Assets $5,644,792; Midas $5,219,603; Tether Gold $631,300; DigiFT $368,055; Anzen V2 $75,687; Centrifuge $48,129; Mountain Protocol $47,302; OpenEden TBILL $12,680; Re $6,895; GAIB $4,414; xStocks $3,410; BackedFi $1,032. Plus from rwa.xyz: Securitize (EXODB, BUIDL), Franklin Templeton BENJI, Libeara ULTRA, WisdomTree WTGXX, Dinari, Pleasing Golden, Paxos PYUSD ($224.26M), Maple syrupUSDC, Janus Henderson JAAA/JTRSY via Centrifuge, Bitso MXNB.

**Notably absent from Arbitrum:** Superstate, Circle USYC, Ondo Global Markets, Ondo OUSG, VanEck VBILL, Apollo ACRED, Kinexys, Fidelity, UBS.

### 3.3 Ecosystem RWA infrastructure

**Arbitrum's stated compliance posture is "bring your own stack," not native primitives.** From [arbitrum.io/solutions/finance](https://arbitrum.io/solutions/finance): "Arbitrum lets you bring your existing compliance stack onchain. **Encode business rules, from KYC/AML and OFAC screening to custom compliance logic, using the providers and workflows you already trust.**" There is no Arbitrum-native identity registry, attestation service or permissioned token standard.

**Orbit / dedicated chains as the compliance answer:** "Move fast and get your app live on Arbitrum One with onchain liquidity, then **scale to your own chain with end-to-end control over product design, implementation details, fee models, and access controls**."

**Stylus** (Rust/C/C++ contracts) actively promoted in 2026 (Stylus Hardhat plugin, Builder's Block #022, 2026-07-30). **Chainlink CCIP** is the transport for Maple's syrupUSDC into Arbitrum/Base. Token standards in use are plain ERC-20 wrappers of off-chain-registered securities; **ERC-3643 deployment on Arbitrum: unverified** — the ERC-3643 association names Polygon, not Arbitrum, as a member.

### 3.4 Official ecosystem RWA programs — the most explicit of any L2

**STEP — Stable Treasury Endowment Program.** Source of record: [forum.arbitrum.foundation](https://forum.arbitrum.foundation/t/non-constitutional-stable-treasury-endowment-program-2-0/26819)

- **STEP 1** (proposal Jun 2024, deployed mid-2024): **35M ARB ≈ $30M** across six providers — Securitize/BlackRock **BUIDL $9.57M**, Ondo **USDY $5.22M**, Superstate **USTB $5.22M**, Mountain Protocol **USDM $3.48M**, OpenEden **TBILL $3.48M**, Backed **bIB01 $3.48M**. Yield ~$162,500 as of Dec 2024, est. $875k annually; **$450K** to Feb 2025 ([crypto.news](https://crypto.news/arbitrum-dao-commits-15-5m-to-tokenized-rwas-in-latest-treasury-move/)); "**nearly $700,000 in passive yield**" by May 2025 ([PR Newswire](https://www.prnewswire.com/news-releases/arbitrumdao-selects-franklin-templeton-spiko-and-wisdomtree-for-step-2-to-expand-rwa-adoption-on-chain-302449513.html)).
- **STEP 2.0**: proposal 2024-09-17; **35,000,000 ARB (≈$15.5M at $0.44/ARB)** plus 125,000 ARB for committee ops. Committee: GFX Labs, Northlake Legal, Nethermind, Entropy Advisors, Karpatkey. Timeline: Snapshot Jan 2025 → Tally 2025-01-28 → applications 2025-02-20 to 03-20 → review to 04-20 → DAO ratification 2025-05-01. **Winners announced 2025-05-08: Franklin Templeton FOBXX/BENJI 35%, Spiko USTBL 35%, WisdomTree WTGXX 30%.**
- **Cumulative DAO commitment:** "**over $45 million across eight issuers**, with over **$240 million in RWAs currently on Arbitrum-based platforms — a 50x increase over the past year**" (PR Newswire, 2025-05-08). Round breakdown: STEP 1.0 35M ARB (Jun 2024) + STEP 2.0 35M ARB (Feb 2025) + Treasury Management 15M ARB = **85M ARB total**.
- **Arbitrum Foundation treasury 2026:** "$125M+ in non-native assets (ETH, RWAs, stablecoins)" (H1 2026 recap, 2026-07-14). Third-party: "$100M portfolio earning $2M interest via Aave, Morpho and BlackRock" ([onchaintreasury.org](https://onchaintreasury.org/2026/01/22/arbitrum-dao-treasury-strategy-100m-portfolio-earning-2m-interest-via-aave-morpho-and-blackrock), 2026-01-22). **A STEP 3 round: not found — unverified.**
- **Robinhood Chain** — Arbitrum Orbit chain, **mainnet live July 2026**. Robinhood has 28M users / $307B AUM; the chain hit **$600M TVS within 2 weeks**, **$808M+ 24h DEX volume** (3rd-largest chain), **$800K+ weekly revenue (~$23M annualized)**, and **returns 10% of net revenue to the Arbitrum ecosystem**. rwa.xyz treats "Robinhood" as its own network: $28,231,565 RWA value, 97 assets, **367,028 holders**.
- **Converge** (Ethena + Securitize) — announced 2025-03-17, detailed 2025-04-17 as built on **Arbitrum technology + Celestia DA** ([The Block](https://www.theblock.co/post/351186/ethena-securitize-arbitrum-celestia-converge-blockchain-real-world-assets)). The current site ([convergeonchain.xyz](https://www.convergeonchain.xyz/)) cites Securitize's "$4 billion in tokenized assets," Ethena's "$5 billion investor base," and clients Apollo, BlackRock, Hamilton Lane, KKR, VanEck — **but no longer states the Arbitrum/Celestia stack and gives no mainnet date or TVL. Status: unverified.**
- **No RWA or tokenization post appears on blog.arbitrum.foundation between 2026-04-29 and 2026-07-30.**

### 3.5 What Arbitrum pitches

Verbatim from [arbitrum.io/solutions/finance](https://arbitrum.io/solutions/finance), 2026-08-05:

- "**Where Finance Moves at Scale** … Arbitrum is your **enterprise-grade infrastructure for global finance**."
- Docs self-description: "Arbitrum is the **finance-native** blockchain platform providing infrastructure for applications, tokenization, and dedicated blockchain environments" ([docs.arbitrum.io](https://docs.arbitrum.io/get-started/arbitrum-introduction), 2026-07-29).
- **Asset Tokenization:** "Tokenize assets and bonds onchain to enable **instant settlement, expand collateralization options, and attract new liquidity**."
- **Enterprise Compliance & Safety:** "Arbitrum lets you **bring your existing compliance stack onchain**."
- Cost claim: "**10x lower costs** while inheriting Ethereum's security model."
- Logos on the finance page: Aave, Pendle, GMX, Variational, Ostium, **Franklin Templeton**, USD.AI, USDC, USDT0, Morpho, Camelot, Uniswap, **Plume**, **Robinhood**, Fluid, Compound, **Wellington Management**, **Spiko**, **Securitize**, **WisdomTree**.

### 3.6 Institutional issuers

**Spiko** dominates: **$467.2M across 9 products** (French UCITS). **Franklin Templeton** BENJI $49.7M (7 holders). **WisdomTree** WTGXX $11.2M (4 holders). **BlackRock/Securitize** BUIDL $24.5M (4 holders) plus **EXODB $101,086,699** — an SEC-registered listed-equity token, the largest single non-Spiko RWA on Arbitrum. **Standard Chartered / Libeara + Wellington** ULTRA $38.1M (MAS-regulated, Singapore). **Paxos** PYUSD $224.3M. Plus OpenEden, Backed/xStocks, Dinari, Ondo USDY, Theo, Stobox, Estate Protocol, DigiFT, Midas, Tether Gold, Bitso MXNB, Pleasing Golden. **Robinhood Chain** on Orbit. Mastercard, PayPal PYUSD (peaked $428M in Q1 2026), Cash App, LG Electronics per the H1 2026 recap.

### 3.7 What is conspicuously missing on Arbitrum

- **Extreme issuer concentration.** Spiko alone is ~57% of distributed RWA value. Remove Spiko and Arbitrum drops to ~$350M.
- **Holder count is the outlier.** 2,756 assets, only **9,290 holders** — ~3 holders per asset. Ethereum: 1,737 assets / 221,475 holders. Base: 396 / 36,659. Arbitrum's asset count is inflated by long-tail tokenized-equity tickers with **zero listed holders**.
- **No native compliance or identity layer at all.** The official pitch is explicitly "bring your existing compliance stack." No ERC-3643 membership, no attestation service, no permissioned standard, no zk-KYC.
- **No U.S.-treasury depth.** Total treasury exposure ≈ **$164M** (BENJI + ULTRA + USTBL + BUIDL + WTGXX + USFR.d + USDY).
- **RWA value is shrinking month-over-month** (−4.65% distributed, −11.30% transfer volume) even as the annual number is up 3x.
- **The DAO is the anchor investor.** STEP is ~$45M of ~$840M — DAO treasury money buying its own chain's RWAs, not external demand.
- **Institutional flagships absent:** no Superstate, USYC, OUSG, VanEck, Apollo, JPMorgan, Fidelity, UBS.
- **The RWA story is migrating off Arbitrum One onto Orbit chains** (Robinhood Chain, Converge), which rwa.xyz counts as separate networks.

### 3.8 Twelve-month trend

| Metric | 2025-08-06 | 2026-08-05 | Change |
|---|---|---|---|
| rwa.xyz RWA value (excl. stables) | $316,089,466 | $839,556,168 | **+166%** |
| Share of all-network RWA | 2.4% | 2.19% | ~flat |
| RWA asset count | 121 | 2,756 | +2,178% |
| RWA holders | 3,140 | 9,290 | +196% |
| Stablecoin market cap | $7,977,032,987 | $3,916,776,983 | **−51%** |
| DefiLlama RWA-category TVL | $270,146,558 | $568,930,102 | **+111%** |

**Read:** Arbitrum roughly tripled RWA value and doubled DefiLlama RWA TVL — the strongest DefiLlama-measured growth of the four Ethereum-family chains. But its **share of the global pool did not move**, and its **stablecoin base halved**, a material negative for settlement-currency depth beneath any RWA market.

---

## 4. Base

### 4.1 Total RWA value

- **$370,626,689** excl. stablecoins = $347,626,689 distributed + $23,000,000 represented. **396 RWA assets, 36,659 RWA holders** — 4x Arbitrum's holder count on 1/7th the asset count. Rank #12. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- Network page: distributed **+12.64% 30d** — the only Ethereum-family chain with double-digit growth. RWA 30D transfer volume $247.13M (−8.46%); stablecoin mcap $4.50B (−2.73%); stablecoin holders 7.23M (**+6.62%**); stablecoin 30D transfer volume $1.16T — [app.rwa.xyz/networks/base](https://app.rwa.xyz/networks/base)
- DefiLlama RWA category: **$134,982,559**, 0.50% share. The gap vs. rwa.xyz is because DefiLlama does not count Groma, KAIO/Mubadala, Coinbase Bitcoin Yield Fund, Streamex or st0x.
- Base total chain TVL **$4,585,947,478** — RWA is ~3–8% of Base TVL depending on source.

| Asset | Platform | Class | Value | Holders |
|---|---|---|---|---|
| GromaCoin (GRO) | Groma | Real estate | $68,584,902 | 204 |
| Franklin Templeton BENJI | FT Benji | Treasuries | $59,421,643 | 4 |
| Janus Henderson AAA CLO (JAAA) | Centrifuge | Corporate credit | $50,296,305 | 3 |
| Midas Fasanara Global Open (mGLO) | Midas | Asset-backed credit | $40,282,618 | 6 |
| Vision 87 (VIZI) | T-RIZE | Real estate (repr.) | $23,000,000 | 1 |
| **Coinbase Bitcoin Yield Fund (CBYF)** | Tokeny by Apex | Active strategies | $18,914,010 | **1** |
| Spiko EU T-Bills (EUTBL) | Spiko | Non-U.S. govt debt | $18,828,344 | 156 |
| **Mubadala Capital MCAS-TA** | KAIO | Private equity | $15,864,000 | **1** |
| Spiko Amundi Overnight EUR | Spiko | Active strategies | $13,541,760 | 84 |
| Syrup USDC | Chainlink CCIP / Maple | Asset-backed credit | $12,818,199 | 699 |
| Streamex GLDY | Streamex | Commodities | $12,747,961 | 19 |
| **Mubadala Capital MCAS-TD** | KAIO | Private equity | $10,000,000 | **1** |
| Janus Henderson S&P500 (SPXA) | Centrifuge | Stocks | $3,318,179 | 3 |
| SPXA deRWA (deSPXA) | Centrifuge | Stocks | $3,199,124 | 528 |

Stablecoins: USDC $4,189,848,403 (5.21M holders), rwaUSDi $123,817,261, cgUSD $71,742,485, EURC $57,812,877, satUSD $32,670,951, tGBP (BCP Technologies, FCA-registered) $7,396,882, USDz $6,695,169, ZCHF $2,857,417.

### 4.2 What is deployed

DefiLlama Base-leg TVL: Centrifuge $57,884,795; Spiko $36,223,429; T-RIZE $23,000,000; Anzen V2 $6,543,871; Brickken $5,141,936; Re $4,359,365; VNX $1,003,984; RealtyX $549,627; Etherfuse $104,787; Midas $47,412; BackedFi $35,626; LiveArt $34,513; Toucan $34,214. Plus from rwa.xyz: Groma, Franklin Templeton BENJI, Tokeny-by-Apex (Coinbase Bitcoin Yield Fund), KAIO (Mubadala), Streamex, Maple/Syrup via Chainlink CCIP, st0x, WisdomTree, Anemoy Capital, Dinari, Cygnus, Multipli, River, BCP Technologies. Also Backed bTSLA/bMSTR/bCOIN, Etherfuse KTB/CETES/TESOURO, Danube/BAYZ Dubai real estate.

**Absent from Base:** BlackRock BUIDL, Ondo (all products), Superstate, Circle USYC, VanEck VBILL, Apollo ACRED, **Securitize (any product)**, Kinexys, Tether Gold, Paxos Gold, xStocks proper.

### 4.3 Ecosystem RWA infrastructure — the only Ethereum-family chain building RWA primitives into the chain itself

**B20 native token standard.** Introduced in the **Beryl upgrade** (Base Sepolia first; **mainnet activation 2026-06-25**), with B20 itself **activated 2026-07-08 at 18:00 UTC**. Implemented as "**Rust precompiles — native code embedded directly into Base's node software**," giving faster execution and lower gas than ERC-20 contracts while staying **fully compatible with existing ERC-20 tooling, wallets and DEXs**. Two variants: an **Asset variant** (configurable decimals, rebasing support) and a **Stablecoin variant** (fixed 6-decimal precision). Built-in compliance features: "**role-based access controls for minting, burning, pausing, and metadata updates; optional supply caps; granular transfer policies**" plus **freeze-and-seize mechanisms**. Stated purpose: "The introduction of the B20 standard will enable the **direct issuance of native tokens for stablecoins, real-world assets (RWAs), and other financial instruments directly on the blockchain**." Sources: [Crowdfund Insider, 2026-06-20](https://www.crowdfundinsider.com/2026/06/286763-base-coinbases-ethereum-l2-network-prepares-for-beryl-upgrade-mainnet-launch-introducing-native-b20-token-standard/); [Crypto Briefing, 2026-07-08](https://cryptobriefing.com/base-to-activate-b20-standard-for-stablecoins-and-rwas-on-july-8-2026/). Beryl also cut L2→L1 withdrawal delay from 7 days to 5 and integrated Reth V2. **Cobalt upgrade planned September 2026.**

**Base public mainnet 2026-08-09** — transition from developer access to broad public availability, shipping **B20 + Flashblocks**, repositioning Base toward "**tokenization, stablecoins, credit, prediction markets, institutional markets, and agentic commerce**," with plans to "**launch 1:1-backed tokenized US equities soon**" ([Crypto Briefing, 2026-07-16](https://cryptobriefing.com/coinbases-base-invites-developers-ahead-of-august-2026-mainnet-launch/)).

**Identity/attestations — two distinct systems; do not conflate them:**
- **EAS (Ethereum Attestation Service) is deployed on Base mainnet** — explorer at [base.easscan.org](https://base.easscan.org/attestations). Coinbase Verifications issues EAS attestations ([github.com/coinbase/verifications](https://github.com/coinbase/verifications)).
- **"Base Verify Onchain"** is a newer, different design that **does not use EAS**: "The Base Verify backend signs a short-lived **EIP-712 verification** that your contract checks in the same transaction," against a stateless **SignerRegistry at `0x4f15593fbF7e3491d15080e1610E7AF8deBA1a02`**. Providers supported: **X (Twitter), Coinbase (Coinbase One membership/billing status), Instagram, TikTok** — i.e. **social/Sybil signals, not KYC or accreditation**. Status: "**Live on Base Sepolia (84532)**," no mainnet deployment mentioned — [docs.base.org/apps/guides/verify-onchain](https://docs.base.org/apps/guides/verify-onchain), 2026-08-05.

**Decentralization:** Base reached **Stage 1** (permissionless fault proofs + security council) — [base.org](https://www.base.org/@base-8/base-has-reached-stage-1-decentralization). Fault proofs live on mainnet since Oct 30. Base is transitioning from Optimism's OP Stack toward in-house infrastructure (CoinDesk, 2026-03-31). Free contract monitoring via Hexagate. Flashblocks, Smart Wallet Sub Accounts and Base Appchains introduced Feb 27.

### 4.4 Official ecosystem programs

- **Base's 2026 strategy, three pillars** ([CoinDesk, 2026-03-31](https://www.coindesk.com/tech/2026/03/31/coinbase-s-base-to-focus-on-tokenized-markets-stablecoins-developers-this-year)): (1) **Tokenized markets & RWAs** — infrastructure for tokenized equities, commodities, perps and prediction markets; Base App as a multi-asset trading venue. (2) **Stablecoin payments** — privacy features, stablecoin-denominated gas, multi-currency liquidity. (3) **Developer ecosystem.**
- **JPMorgan JPMD** — proof-of-concept June 2025; **general availability to institutional clients 2025-11-12** ([jpmorgan.com](https://www.jpmorgan.com/payments/newsroom/jpm-coin-usd-deposit-token-institutional-clients)). USD **deposit token** (a digital representation of a bank deposit, not a stablecoin), **on Base**, explicitly on a public rather than permissioned chain. Named counterparties: **B2C2, Coinbase, Mastercard**. Naveen Mallela (Global Co-head of Kinexys): "JPM Coin delivers the **security of bank-backed deposits and settlement**, combined with the speed and innovation of 24/7, near real-time blockchain transactions." **No size disclosed; JPMD does not appear as a tracked asset on rwa.xyz's Base page as of 2026-08-05.**
- **Coinbase Project Diamond** — institutional platform for digitally native assets, run out of the **ADGM RegLab in Abu Dhabi**. Chainlink CCIP integration announced 2024-12-10. Greengage executed the first external debt transaction 2024-11-25. Sustainable Bitcoin Protocol completed the first onchain energy-transition asset auctions 2025-12-11 and the first tokenized energy-transition asset in Abu Dhabi 2026-02-26. **Whether Project Diamond settles on Base specifically: unverified.**
- **Coinbase Bitcoin Yield Fund (CBYF)** tokenized on Base via **Tokeny by Apex**, $18,914,010, 1 holder, Cayman Mutual Funds Act / CIMA.
- **Base Batches** is the named developer program; **no RWA-specific grant track found**. **Base has no token and no DAO**, so there is no STEP equivalent.

### 4.5 What Base pitches

Verbatim from [base.org](https://www.base.org/), 2026-08-05:

- "**The blockchain for global finance.**"
- "**Built by Coinbase, trusted by leading institutions, and open to all.**"
- "**Trusted by 1,000+ businesses**" — logos named: **JP Morgan, Citi, PNC, American Express, Stripe, Visa, Coinbase, Shopify, Circle**, plus 0x, Aave, Chainlink, MetaMask, Phantom.
- "**Sub-second transactions for fractions of a cent. Always on, always fast.**"
- "Built on Ethereum with **the same focus on security powering Coinbase products**."
- Base's own headline stat tiles failed to render on capture (`$0B+ TVL` etc.) — **Base's self-reported statistics are unverified from that page.** DefiLlama gives Base TVL $4.59B.

### 4.6 Institutional issuers

**JPMorgan** JPMD (GA 2025-11-12) — the single most significant bank commitment to any Ethereum L2. **Franklin Templeton** BENJI $59,421,643 (larger than its Arbitrum leg). **Janus Henderson via Centrifuge** JAAA $50,296,305 + SPXA. **Mubadala Capital via KAIO / Tokeny by Apex** MCAS-TA $15,864,000 + MCAS-TD $10,000,000 (Cayman/CIMA) — a sovereign-wealth-linked manager tokenizing on Base. **Coinbase Asset Management** CBYF $18,914,010. **Fasanara via Midas** mGLO $40,282,618 (Luxembourg Securitisation Law / CSSF). **Groma** GRO $68,584,902 (US real estate, Reg D 506(c)) — the largest single RWA on Base. **T-RIZE** VIZI $23,000,000 (Canada, Reg D 506(c)). Plus Spiko $36.1M, Maple/Syrup $17.6M, Streamex $12.7M, BCP Technologies tGBP $7.4M (FCA MLR-registered), Anzen USDz, st0x tokenized ETFs, Etherfuse (Mexican CETES, Brazilian TESOURO, Korean KTB), Backed, Danube/BAYZ Dubai real estate. **Circle** USDC $4.19B native, 5.21M holders.

### 4.7 What is conspicuously missing on Base

- **No U.S. Treasury depth.** Base's entire tokenized-treasury book is BENJI $59.4M + USTBL $2.5M + wtSGOV $0.13M ≈ **$62M**. No BUIDL, OUSG, USTB, USYC or VBILL.
- **Securitize is absent.** The largest RWA transfer agent (14 assets / $1.4B on Ethereum) has **no product on Base** — which also means no BlackRock, no Apollo, no VanEck, no Hamilton Lane, no KKR.
- **Ondo is absent entirely.**
- **The compliance primitive is brand new and unproven.** B20 activated **2026-07-08 — four weeks before this research date**. No named RWA issuer has been confirmed using B20's freeze/seize or transfer-policy features.
- **Identity is social, not financial.** Base Verify Onchain's providers are X, Instagram, TikTok and Coinbase One membership — useful for Sybil resistance, useless for accreditation or qualified-purchaser gating. It is also **testnet-only** per the docs.
- **Extreme single-holder concentration.** CBYF 1 holder, MCAS-TA 1, MCAS-TD 1, VIZI 1, BENJI 4, JAAA 3, SPXA 3, mGLO 6. There is essentially no secondary market for institutional product on Base.
- **JPMD is not visible in RWA trackers**, so its circulating size is unverified.
- **Sequencer centralization / Stage 1**, and the ongoing migration off the OP Stack, are open operational questions for multi-year instruments.

### 4.8 Twelve-month trend — fastest riser on rwa.xyz, and the one that shrank on DefiLlama

| Metric | 2025-08-06 | 2026-08-05 | Change |
|---|---|---|---|
| rwa.xyz RWA value (excl. stables) | $70,458,020 | $370,626,689 | **+426%** |
| Share of all-network RWA | 0.5% | 0.93% | +0.4pp |
| RWA asset count | 118 | 396 | +236% |
| RWA holders | 743 | 36,659 | **+4,834%** |
| Stablecoin market cap | $4,036,054,485 | $4,497,528,469 | +11.4% |
| DefiLlama RWA-category TVL | $141,722,658 | $135,114,949 | **−4.7%** |

**The two sources disagree sharply and the reason matters:** DefiLlama's Base RWA line in Aug 2025 was dominated by **Anzen V2 at $112,903,194**, since collapsed to $6,543,871 — a −94% single-protocol drawdown masking everything else. Strip Anzen and DefiLlama's Base book went ~$29M → ~$128M (+341%), consistent with rwa.xyz.

**Read:** Base is the fastest riser in percentage terms off the smallest base, and its **holder growth (743 → 36,659) is the standout number across all four Ethereum-family chains** — real distribution, not just AUM. But it is still the smallest of the four in absolute RWA value, and it grew while its institutional treasury footprint stayed near zero.

---

## 5. Polygon

### 5.1 Total RWA value

- **$1,172,099,254** excl. stablecoins = $495,428,484 distributed + **$676,670,770 represented**. 405 RWA assets, 22,524 RWA holders. Rank #9. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- **The represented figure is almost entirely two commodity tokens from one issuer:** Justoken **JSOY_OIL $425,470,647** and **JSOY $161,486,518** = $586.96M, both Polygon-only. **Excluding them, Polygon's RWA book is ~$585M.**
- Network page: distributed −0.87% 30d; RWA holders 22,498 (**−0.48%**); **RWA 30D transfer volume $46.88M (−43.28%)** — the lowest of the four by a wide margin; stablecoin mcap $3.05B (**−7.97%**) — [app.rwa.xyz/networks/polygon](https://app.rwa.xyz/networks/polygon)
- DefiLlama RWA category: **$232,502,634**, 0.87% share.
- **Polygon's own tokenization page cites stale numbers:** "$824M Represented Asset Value; 307 total RWA count; 8,566 RWA Holders; 3.4 Billion in Stablecoin Supply; 17.71 Million Stablecoin Holders" and "more than $800M in tokenized assets" — [polygon.technology/tokenization](https://polygon.technology/tokenization), retrieved 2026-08-05. rwa.xyz's live figures the same day are $676.67M represented, 405 assets, 22,524 holders, $3.05B stablecoins, 20.47M stablecoin holders.
- **Polygon total chain TVL $799,890,382** — Polygon's RWA book is now larger than its entire DeFi TVL.

Platform league table (incl. stablecoins): Polygon Bridge $1.6B, USDT0 $839.9M, Circle $632.7M, **Spiko $151.2M (9 assets)**, **Cashlink $119.2M (4)**, **Reental $80.0M (58)**, **Beself Brands SA $47.4M (1)**, **Securitize $33.2M (5)**, **Franklin Templeton BENJI $32.0M (1)**, **EVIDENT $17.0M (3)**.

### 5.2 What is deployed

DefiLlama Polygon-leg TVL: **Spiko $159,675,032**; Tangible RWA $42,127,810; BlackRock BUIDL $13,462,103; Binaryx $8,793,697; **Hamilton Lane SCOPE $4,089,474**; OpenEden USDO $2,456,164; **Apollo ACRED $904,195**; Toucan $316,452; KAIO $258,179; Boson $227,442; Etherfuse $135,077; VNX $16,041; KlimaDAO $13,061; Tether Gold $12,143; Aktionariat $9,467; BackedFi $3,092; Mountain Protocol $2,066; KUMA $1,051.

From rwa.xyz additionally: **Justoken** (JSOY/JSOY_OIL), **Cashlink** (German e-securities), **Reental** (Spanish real estate, 58 assets), **Beself Brands SA**, **Securitize** (5 assets), **Franklin Templeton BENJI**, **EVIDENT** (incl. **State Street USD Liquidity Fund SSGUSD $10,713,600**), **Swarm** (iShares treasury-ETF tokens).

**Absent from Polygon:** Circle USYC, Superstate, Ondo USDY, VanEck VBILL, Centrifuge/Janus Henderson, Maple/Syrup, WisdomTree, Libeara, Kinexys, Fidelity, UBS, xStocks, st0x, Dinari.

### 5.3 Ecosystem RWA infrastructure

- **ERC-3643 / T-REX** — Polygon is a **founding member of the ERC-3643 Association** ([erc3643.org](https://www.erc3643.org/)), and the standard's site explicitly lists "EVM-compatible with support for Polygon."
- **T-REX Ledger** — announced **2026-03-19** by **Tokeny (Apex Group) + Polygon Labs**. A dedicated **compliance blockchain** acting as a shared source of truth for investor eligibility and transfer rules **across multiple chains**. Built with **Polygon CDK**, connected to **AggLayer**, operating as a sovereign CDK network, with settlement on external networks such as Ethereum or Polygon. Built on **ERC-3643**. Supports bonds, funds, equities and structured products. **Apex Group manages over $3 trillion in assets**; initial target of **facilitating $100 billion in tokenized assets by June 2027**. Joachim Lebrun's framing: the ledger turns other blockchains into "**distribution channels**." Sources: [coinalertnews.com, 2026-03-19](https://coinalertnews.com/news/2026/03/19/apex-polygon-launch-compliance-chain-rwa); [TipRanks, 2026-03-20](https://www.tipranks.com/news/private-companies/polygon-labs-highlights-compliance-focused-rwa-infrastructure-for-potential-100b-tokenization). **This is the closest existing product to a dedicated compliance-layer chain, and it is explicitly designed to be chain-agnostic rather than to make Polygon the venue.**
- **Privado ID (formerly Polygon ID)** — **spun out of Polygon Labs**, later merged with Disco for multichain identity. Docs still branded "Introduction to Privado ID (prev. Polygon ID)" ([docs.privado.id](https://docs.privado.id/docs/introduction/), 2026-01-27). **No longer a Polygon-owned or Polygon-exclusive primitive.**
- **Polygon Open Money Stack (OMS)** — the current product frame: Polygon Chain (settlement), Trails (crosschain interop), Wallet Infrastructure, On/Off-ramps (Coinme), Polygon CDK, AggLayer, Vaultbridge.
- **Ithaca upgrade** live **2026-07-30** — framed entirely around payments reliability, not tokenization ([polygon.technology](https://polygon.technology/blog/ithaca-upgrade-is-live-payments-on-polygon-chain-are-more-reliable-than-ever)).

### 5.4 Official programs — and a strategic retreat

- **T-REX Ledger with Tokeny/Apex** (2026-03-19) is Polygon's flagship RWA infrastructure initiative. Target: $100B tokenized by June 2027.
- **Polygon's tokenization funnel** ([polygon.technology/tokenization](https://polygon.technology/tokenization)) offers direct collaboration on "integration, compliance design, technical support, and go-to-market strategy," advertising "**permissioned RWA deployments**" with "**transfer restrictions, allowlists, and role-based controls**."
- **R25** launched an "institutional-grade RWA protocol on Polygon" with a yield-bearing rcUSD token, 2025-11-14. (DefiLlama shows R25 at $130,814,908 on **Pharos**, not Polygon, as of 2026-08-05 — **current deployment chain unclear**.)
- **Polygon Labs has explicitly repositioned as a payments company, not a tokenization company.** CEO Marc Boiron: the company is transforming "**from a blockchain foundation into a blockchain-enabled payments company**," targeting profitability in 2027 ([Yahoo Finance, 2026-07-17](https://finance.yahoo.com/markets/crypto/articles/polygon-layoffs-1inch-founder-exit-184511835.html)). Layoffs: ~100 roles (2023), ~60 (2024), **~60 (2026-01-16, after a $250M acquisition of Coinme and Sequence)**, and a further round 2026-07-16/17. Polygon Labs disputed a "30% workforce reduction" characterisation, saying headcount is ~200 post-integration ([CoinDesk, 2026-01-16](https://www.coindesk.com/business/2026/01/16/polygon-labs-said-to-have-laid-off-60-staff-following-new-usd250-million-acquisition)). **Whether RWA/tokenization teams were cut: unverified.**
- **Colin Butler**, Polygon Labs' Global Head of Institutional Capital in 2023–24 announcements, now appears in third-party profiles at Movement Labs. **Departure date and successor unverified.**
- **Polygon blog RWA cadence, 2026:** the five trending posts as of 2026-08-05 are custodial wallets, the Ithaca payments upgrade, Mento local-currency stablecoins, PayPal USD landing on Polygon (2026-07-09), and Credible passing $152M payments volume. **Zero RWA posts in the visible trending set.**

### 5.5 What Polygon pitches

Verbatim from [polygon.technology/tokenization](https://polygon.technology/tokenization), 2026-08-05:

- "**Bring real-world assets onchain with compliant, programmable infrastructure.**"
- "Transaction fees are **consistently fractions of a penny**, with **high throughput and near-instant finality**."
- Supports "**permissioned RWA deployments**" with "**transfer restrictions, allowlists, and role-based controls**."
- "**Institutional-grade infrastructure**" combining "**Ethereum security, Polygon efficiency, and full compliance**."
- Named partners on the page: **Stripe, Revolut, Polymarket, Courtyard, Google, Reddit, Nexo, Securitize, Tazapay, Mastercard, Calastone, Flutterwave, Rain.**

From the **Open Money Stack vision** ([polygon.technology/vision-open-money-stack](https://polygon.technology/vision-open-money-stack)): Polygon Chain has "facilitated over two trillion dollars in onchain value transfer"; tokenization & RWAs are listed as one use case among payments, stablecoins, payroll, treasury and dollar access. Corroborating payments metrics: stablecoin supply $3.36B (8th-largest of any chain); June 2026 transaction volume $9.12B (record); Visa added Polygon to its stablecoin settlement program in 2026; **POL at $0.0838, down 64% year-on-year**.

### 5.6 Institutional issuers

- **Hamilton Lane** — **Equity Opportunities Fund V ($2.1B)** tokenized feeder on Polygon via Securitize, **2023-01-31**, cutting the minimum from ~$5M to **$20,000** ([polygon.technology](https://polygon.technology/blog/hamilton-lanes-2-1-billion-fund-opens-to-individual-investors-on-polygon-via-securitize)). Hamilton Lane AUM/AUS at the time $823.9B. **Senior Credit Opportunities Fund (SCOPE)** followed. **SCOPE's on-chain value today: $4,291,484 total, $4,089,474 on Polygon** — the flagship 2023 institutional deal produced ~$4M of live on-chain value three years later.
- **Siemens** — **€60M digital bond on Polygon**, 2023 ([Siemens press](https://press.siemens.com/global/en/pressrelease/siemens-issues-first-digital-bond-blockchain)). Subsequent issuances' chains unverified.
- **Libre** (Nomura's **Laser Digital** + WebN) — launched 2024-03-19, "currently EVM-based on **Polygon**," with **Libre Gateway built using Polygon CDK**. Funds: **BlackRock money market funds, Brevan Howard, Hamilton Lane**. No sizes disclosed.
- **Franklin Templeton BENJI** $32.0M. **BlackRock BUIDL** $13,462,103. **State Street USD Liquidity Fund (SSGUSD) via EVIDENT $10,713,600**. **Apollo ACRED** $904,195. **Spiko** $151.2M across 9 products — the largest single RWA issuer on Polygon. **Cashlink** $119.2M (German e-securities). **Reental** $80.0M / 58 assets. **Justoken** $587M in soy/soy-oil commodity tokens (represented).
- **Mercado Bitcoin's reported $200M Polygon RWA plan: unverified** — only secondary aggregators. **Polygon–Cathay: unverified.**
- Payments-side (not RWA): PayPal USD launched on Polygon 2026-07-09; Visa stablecoin settlement; Mento local-currency stablecoins; Stripe, Revolut, Mastercard, Calastone, Flutterwave, Rain, Coinme, Sequence.

### 5.7 What is conspicuously missing on Polygon

- **The headline number is one issuer's commodity tokens.** $586.96M of $1.17B — **50%** — is Justoken's JSOY_OIL + JSOY, both represented, both from a single issuer, on no other chain.
- **Polygon Labs has explicitly repositioned as a payments company.** Four rounds of layoffs in three years. The blog's trending posts contain no RWA content. The tokenization page's own statistics are stale by a wide margin.
- **Identity was spun out.** Polygon ID → Privado ID is now independent and multichain. **Polygon no longer owns its identity primitive.**
- **The compliance play is not on Polygon PoS.** T-REX Ledger is a **separate sovereign CDK chain** whose settlement happens "on external networks like Ethereum or Polygon," and whose explicit design goal is to make chains into interchangeable "distribution channels."
- **Issuers have shrunk their Polygon positions.** DefiLlama Polygon legs, 2025-08-05 → 2026-08-04: **BUIDL $68,310,689 → $13,462,103 (−80%)**; **OpenEden USDO $55,829,163 → $2,456,164 (−96%)**; **KAIO $21,523,399 → $258,179 (−99%)**; KlimaDAO $3,357,962 → $13,061; Denario $1,084,363 → $0. Only Spiko grew ($147.1M → $159.7M).
- **Activity is collapsing.** RWA 30D transfer volume −43.28%, holders −0.48%, stablecoin market cap −7.97% in 30 days. 22,524 holders across 405 assets moved only **$46.88M** in 30 days.
- **No tokenized-treasury presence to speak of.** BENJI $32.0M + SSGUSD $10.7M + BUIDL $13.5M ≈ $56M — below Base.
- **POL down 64% year-on-year**, constraining any STEP-style ecosystem balance-sheet program. **Polygon has no STEP equivalent.**

### 5.8 Twelve-month trend — the one chain where the two datasets tell opposite stories

| Metric | 2025-08-06 | 2026-08-05 | Change |
|---|---|---|---|
| rwa.xyz RWA value (excl. stables) | $365,764,332 | $1,172,099,254 | **+220% headline** |
| …distributed only | n/a (no split then) | $495,428,484 | **+35% like-for-like** |
| …ex-Justoken | — | ~$585M | ~+60% |
| Share of all-network RWA | 2.8% | **1.32%** | **−1.5pp** |
| RWA asset count | 260 | 405 | +56% |
| RWA holders | 1,316 | 22,524 | +1,612% |
| Stablecoin market cap | $2,583,355,262 | $3,053,944,749 | +18.2% |
| DefiLlama RWA-category TVL | $303,895,298 | $224,047,279 | **−26%** |

**The reconciliation is the finding:** rwa.xyz's +220% is an artefact of adding a new "Represented" category populated by a single new issuer. On the like-for-like measure Polygon grew ~35%; on DefiLlama's measure it **shrank 26%**; and its share of the global RWA pool **halved**.
---

## 6. Avalanche — including Evergreen subnets / Avalanche L1s

*Flagged in the brief as one of the two institution-focused permissioned models closest to a compliance-native chain layer. Treated in depth.*

### 6.1 Total RWA value

From [app.rwa.xyz/networks/avalanche](https://app.rwa.xyz/networks/avalanche), page-stamped 2026-08-05:

| Metric | Value | 30-day change |
|---|---|---|
| Distributed Asset Value | **$1.92B** | **+20.41%** |
| Represented Asset Value | **$11.41B** | — |
| RWA Total (excl. stablecoins) | **$13.33B** | — |
| **% Distributed** | **14.4%** | — |
| RWA Count | 354 | — |
| RWA Holders | **9,208–9,223** | ▼ |
| RWA 30D Transfer Volume | $312.48M | +123.66% |
| Stablecoin Market Cap | $871.66M | +0.91% |
| Stablecoin Holders | 3.01M | +0.22% |
| Stablecoin 30D Transfer Volume | $14.35B | −27.69% |

Rank **#5 by distributed value** behind Ethereum, BNB Chain, Solana and Stellar.

**The single most important caveat in this section:** Avalanche's $11.41B represented figure is not diversified institutional adoption. rwa.xyz's definitions ([framework post, 2025-11-21](https://app.rwa.xyz/blog/a-new-framework-for-tokenized-assets-distributed-and-represented)): **Distributed** = "tokenized assets that can be moved to wallets outside the issuing platform and transferred between wallets"; **Represented** = "tokenized assets that *cannot* be moved to wallets outside the issuing platform or transferred between wallets… a recordkeeping and reconciliation layer."

Avalanche's represented value is dominated by **one asset**: [DOM X Arizona Copper-Gold Project (AZX1)](https://app.rwa.xyz/assets/AZX1), issued by DOMEBRIDGE AZ, LLC via Bridgetower. Asset page: total value **$11,059,999,650**, represented $10,728,199,560, distributed $331,800,090, NAV $105, supply 105,000,000, **holders: 3**, **monthly transfer count: 0**, **monthly transfer volume: $0**, inception **2026-04-01**. The distributed tranche uses **ERC-3643**.

**~94% of Avalanche's headline "$13.3B RWA" is a single Arizona copper-gold mining token held by three wallets that has never moved.**

**Top assets on Avalanche** (rwa.xyz asset table, 2026-08-05):

| Asset | Platform | Value | Holders |
|---|---|---|---|
| DOM X Arizona Copper-Gold (represented) | Bridgetower | $10,728,199,560 | 1 |
| **BlackRock BUIDL** | Securitize | **$631,089,019** | **6** |
| USDC | Circle | $411,610,767 | 1,791,213 |
| **FIS-FLB1-CRE2025-1** (ABS) | **Intain** (own L1) | **$338,956,953** | — |
| DOM X Arizona (distributed) | Bridgetower | $331,800,090 | 2 |
| Tether USDt | Tether | $324,285,828 | 1,198,741 |
| **Janus Henderson AAA CLO (JAAA)** | Centrifuge | **$260,832,811** | **3** |
| Legion Strategies, Ltd. | Tokeny by Apex | $217,928,797 | **1** |
| **Securitize Corp. (SECZ)** | Securitize | $169,440,940 | 18 |
| **VanEck VBILL** | Securitize | $136,023,253 | **2** |
| Avant USD | Avant Protocol | $122,200,683 | 1,035 |
| Digital Macro Fund LTD | Tokeny by Apex | $66,043,591 | 1 |
| FIS-FLB1-Aviation2025-1 | Intain | $55,717,502 | — |
| Sierra Liquid Vault Token | Sierra | $48,450,032 | 690 |
| Diversified Fixed Income Vault 2 | OpenTrade | $44,133,453 | 1 |
| **Franklin Templeton BENJI** | FT Benji | $37,131,102 | **4** |
| **Galaxy CLO 2025-1 Class B** | Galaxy Digital | $27,642,241 | 2 |
| **Re Member Fund LP** | Securitize | $14,812,299 | 1 |
| **Republic NOTE** | Republic | $11,972,751 | **7,580** |

Platform league table: Securitize $970.8M (7 RWAs) · Circle $416.5M · Bridgetower $331.8M · Tether $324.0M · Centrifuge $260.8M · OpenTrade/Perimeter $242.5M (24) · Avant $122.0M · Franklin Templeton $37.1M · Galaxy $27.6M · Asseto $16.5M.

**Holder counts are the story.** BUIDL 6, JAAA 3, VBILL 2, BENJI 4, Legion Strategies 1, AZX1 3. **Republic NOTE — a retail asset from 2021 — is the only Avalanche RWA with meaningful distribution at 7,580 holders, and it is shrinking.**

### 6.2 Evergreen — the program

**What it is / when.** Ava Labs announced Evergreen Subnets on **2023-04-06** ([Medium](https://medium.com/avalancheavax/avalanche-launches-evergreen-subnets-for-institutional-blockchain-deployments-8cb75cfcc151); [CoinDesk](https://www.coindesk.com/business/2023/04/06/avalanches-new-subnet-to-offer-blockchain-customization-for-financial-institutions)). Official framing: chains with "the scale of public blockchains, with the security and control of private blockchains." Morgan Krupetsky (then Director of BD for Institutions, Ava Labs): *"Financial institutions' enterprise blockchain applications have been hindered by a walled-garden approach that restricts liquidity and interoperability."*

Official site: **[evergreen.avax.network](https://evergreen.avax.network/)** — tagline "Scale Without Limits." Feature list, quoted:
- User/validator permissioning with **KYC/KYB standards and jurisdictional geofencing**
- **Custom gas tokens** — "deploy with any token or valueless token"
- Gasless transactions via relayers
- EVM compatibility out of the box; custom execution environments available
- **Stateful precompiles** — "blockchain-level customizations without writing smart contracts"
- Dedicated blockspace; independent state/execution thread; zero Primary Network traffic impact
- Native Avalanche Interchain Messaging for L1↔L1 communication
- Minimum 5–8 validators recommended for mainnet

#### Named Evergreen deployments

**Spruce** — launched **2023-04-12** ([avax.network](https://www.avax.network/about/blog/financial-institutions-join-avalanche-evergreen-subnet-spruce-to-drive-on-chain-finance-innovation); [Businesswire](https://www.businesswire.com/news/home/20230412005012/en/Financial-Institutions-Join-Avalanche-Evergreen-Subnet-Spruce-to-Drive-On-Chain-Finance-Innovation)). Initial cohort: **T. Rowe Price Associates, WisdomTree, Wellington Management, Cumberland (DRW)** — collectively ~$3T AUM. Use cases: FX swaps and interest-rate swaps with **valueless tokens**. Access control: KYC/KYB then non-transferable tokens (NTTs) + wallet allowlist. Onboarding by **Quadrata**; custody support announced by **Fireblocks**.
- **Spruce is a testnet and no evidence was found that it ever reached mainnet.** The official avax.network URL slug itself reads "Financial Institutions Join Avalanche Evergreen **Testnet**, called 'Spruce'." Ava Labs framed it at launch as "just a starting point… eventually push out mainnet iterations." **Mainnet Spruce: unverified — no source found either way.**

**Citi private-markets pilot on Spruce** — **February 2024** ([Citi press release](https://www.citigroup.com/global/news/press-release/2024/citi-collaborates-with-wellington-management-and-wisdomtree-to-explore-tokenization-of-private-markets); [Ava Labs writeup](https://www.avax.network/about/blog/citi-tests-benefits-of-private-markets-tokenization-with-avalanche-evergreen-subnet-spruce); [CoinDesk](https://www.coindesk.com/markets/2024/02/14/citi-bank-tests-tokenization-of-private-equity-funds-on-avalanche)). Partners: **Wellington Management, WisdomTree, ABN AMRO, DTCC Digital Assets, Tokeny**. Three use cases: end-to-end tokenized PE fund transfer with embedded compliance; secondary trading between WisdomTree clients using WisdomTree-issued identity credentials; securities lending against smart-contract collateral using **DTCC Digital Assets Composer**. Citi's stated conclusion: tokenization "unlocks the value in traditional markets to new use-cases and digital distribution channels," while identifying gaps in **on-chain data flows, transaction-level privacy, consistent token standards, and asset-servicing rails**. Mark Garabedian (Wellington): *"The Avalanche Spruce test network has proven to be an ample technical sandbox environment."* **No migration to production is stated.**

**Intain / IntainMARKETS** — the one Evergreen-model deployment with real assets. Launched **January 2023** (before the Evergreen brand), first institutional subnet on Avalanche ([Ledger Insights](https://www.ledgerinsights.com/intain-tokenized-asset-backed-security-avalanche-blockchain/); [CoinDesk](https://www.coindesk.com/business/2023/01/31/structured-finance-platform-intain-opens-tokenized-marketplace-for-asset-backed-securities)). IntainADMIN administers **$5.5B+ across 25+ deals**.
- Live on-chain today, per [app.rwa.xyz/networks/intain](https://app.rwa.xyz/networks/intain): **Represented $394.67M, Distributed $0.00, RWA count 2, RWA Holders 0, 30D transfer volume $0.00.** The two assets are FIS-FLB1-CRE2025-1 ($338,956,953) and FIS-FLB1-Aviation2025-1 ($55,717,502).
- **Read plainly: the flagship Evergreen-style institutional L1 has ~$395M of ABS recorded on it, zero holders, zero transfers. It is a recordkeeping ledger, not a market.**

**JPMorgan Onyx / Kinexys + Apollo** — Nov 2023 proof-of-concept under MAS **Project Guardian** ([Ava Labs case study](https://www.avax.network/case-studies/in-focus-onyx-by-j-p-morgan/); [The Block](https://www.theblock.co/post/263109/jpmorgan-apollo-axelar-oasis-pro-provenance-blockchain-interoperability); [JPM/Kinexys PDF](https://www.jpmorgan.com/kinexys/documents/portfolio-management-powered-by-tokenization.pdf)). Participants: Onyx by J.P. Morgan, **Apollo, WisdomTree**, Avalanche, Oasis Pro, Provenance, Biconomy, **LayerZero, Axelar**. LayerZero connected Onyx Digital Assets to a **permissioned Avalanche Evergreen Subnet** handling subscriptions/redemptions for WisdomTree funds. **PoC only.** Onyx has since rebranded to **Kinexys**. On rwa.xyz's global platform table, [Kinexys Digital Assets](https://app.rwa.xyz/platforms) shows $899,231,127 across 2 assets with **8 holders — all on Ethereum, none on Avalanche.**

**Deloitte** — cited in the Evergreen launch post as a subnet for "more efficient FEMA fund disbursements." **Current status unverified** — no follow-up announcement, live chain, or on-chain data found. Treat as a 2023 announcement only.

**Dexalot** — named on evergreen.avax.network as an on-chain CLOB subnet. Not RWA. **DeFi Kingdoms** is the other canonical subnet-model demo (gaming).

**Nomura / Laser Digital / Zodia Custody on Avalanche Evergreen — unverified, and evidence points the other way.** No source connects either to an Avalanche Evergreen deployment. Laser Digital's publicly announced chain-adoption fund is for **Polygon**, not Avalanche ([Laser Digital](https://www.laserdigital.com/company-news/nomura-backed-laser-digital-launches-institutional-focused-polygon-adoption-fund/)). **Do not carry this claim forward.**

**ANZ (A$DC)** — real, but **not Evergreen**. Sept 2023: ANZ + Chainlink CCIP settled a cross-chain purchase — a customer bought ANZ-issued NZ$DC on **Avalanche**, then bought tokenized Australian nature-based assets denominated in **A$DC on Ethereum** ([Ava Labs](https://www.avax.network/about/blog/anz-leverages-avalanche-and-chainlink-in-tokenized-asset-settlement-project)). Simulated transaction, cross-chain settlement demo.

### 6.3 How Evergreen works technically

**Permissioning precompiles** ([customization docs](https://build.avax.network/docs/avalanche-l1s/upgrade/customize-avalanche-l1); [permissions docs](https://build.avax.network/docs/avalanche-l1s/evm-configuration/permissions)):

| Precompile | Address | Function |
|---|---|---|
| Contract Deployer AllowList | `0x0200…0000` | "Restricts who has the ability to deploy contracts on your Avalanche L1" |
| Contract Native Minter | `0x0200…0001` | Mint native gas coin via precompile |
| Transaction AllowList | `0x0200…0002` | "Restricts which addresses may submit transactions on chain" |
| Fee Manager | `0x0200…0003` | "Configure the parameters of the dynamic fee algorithm on chain" |
| Reward Manager | — | Fee-recipient control |

AllowList roles: **Admin (2)** add/remove any role; **Manager (3)** add/remove Enabled only; **Enabled (1)** use the precompile; **None (0)**. Functions: `setAdmin()`, `setManager()`, `setEnabled()`, `setNone()`, `readAllowList()`. Configured at genesis or via `upgrade.json` network upgrades. **Critically: the docs supply the access-control primitive; KYC itself is off-chain.** Institutions map KYC'd identities to allowlisted addresses — Spruce did this via Quadrata + non-transferable tokens.

**Interoperability — AWM / ICM** ([ICM overview](https://build.avax.network/docs/cross-chain/avalanche-warp-messaging/overview)): *"Avalanche Interchain Messaging (ICM) enables native cross-Avalanche L1 communication and allows Virtual Machine developers to implement arbitrary communication protocols between any two Avalanche L1s."* Four steps: **sign** (validators sign with BLS private keys) → **aggregate** (BLS multi-signature) → **deliver** (no central protocol — *"It is up to the Avalanche L1s and their users to determine how they want to transport data,"* which is what lets private chains message privately) → **verify** (destination checks BLS pubkeys and stake weights recorded on the **P-Chain**; chains set custom thresholds, e.g. 70% or 90% of stake). Because validator sets live on the P-Chain, *"the Avalanche L1s do not need to communicate with each other about changes in their respective sets of validators."*

**Avalanche9000 / Etna** — activated **2024-12-16** ([L1 validator fee](https://build.avax.network/blog/l1-validator-fee); [Etna changes](https://build.avax.network/blog/etna-changes)):
1. Subnets renamed/restructured into sovereign **Avalanche L1s**
2. **2,000 AVAX stake per validator replaced by a continuous fee: 512 nAVAX/sec ≈ 1.33 AVAX/month** (while validator count is below the 10,000 target). Worked example: a 20-validator subnet previously locked 40,000 AVAX; now pays 26.6 AVAX/month — **125+ years of fees to equal the old stake.**
3. C-Chain minimum base gas fee cut **25 nAVAX → 1 nAVAX (−96%)**
4. L1 validators no longer sync the Primary Network's X- or C-Chain — only the latest P-Chain state

**The trade-off, stated honestly:** *"Avalanche L1 needs to be responsible for its own security, with the mainnet becoming a coordination layer without providing security support, similar to the relationship between Ethereum and sidechains"* ([Foresight News via WEEX](https://www.weex.com/news/detail/avalanche-stealthily-transforms-into-rwa-public-chain-or7oo62s13wlmlcz2e75f6ka)). **Institutions get sovereignty; they do not inherit Primary Network security.**

**Granite upgrade** — completed roughly a year after Avalanche9000, adding dynamic block times, biometric logins, cheaper cross-chain messaging, and sub-second finality. **Exact activation date unverified** — the official avax.network Granite post 404'd.

### 6.4 Official Avalanche RWA / institutional programs

**Avalanche Vista** — announced **2023-07-25**, *"up to $50 million"* of the Foundation's balance sheet to **purchase** tokenized RWAs minted on Avalanche ([TechCrunch](https://techcrunch.com/2023/07/25/avalanche-foundation-to-invest-50m-in-asset-tokenization-on-its-blockchain/); [CoinDesk](https://www.coindesk.com/markets/2023/07/25/avalanche-foundation-commits-50m-to-bring-more-tokenized-assets-to-blockchain)). Scope: equity, credit, real estate, commodities plus blockchain-native assets. John Wu (President, Ava Labs): *"Our mission is to tokenize the world's assets."* He also named the real bottleneck: *"the hardest part of tokenization right now is liquidity… the weakest link in that tripod was the liquidity aspect."*
- **What Vista actually bought: unverified.** No deployment report, no portfolio disclosure, no wind-down notice, three years on. A conspicuous gap.

**Grants** ([build.avax.network/grants](https://build.avax.network/grants)):
- **Retro9000** — **$40M** retroactive grants for teams shipping Avalanche L1s and infra on mainnet. Per [Nansen's Avalanche Q1 2026 report](https://nansen.ai/post/avalanche-q1-2026-report), the C-Chain round is sized "up to $40M" and has **awarded $1.25M+ since inception — ~3% deployed.**
- **Blizzard Fund** — $200M+ ecosystem fund. **Codebase** — $50K + mentorship, chance at $400K. **Build Games** — $1M prize pool, launched 2026-01-20.
- **Avalanche Rush** was a 2021 DeFi liquidity-mining program, **not** institutional/RWA. Any RWA framing of Rush is unverified.

**Avalanche Payments Collective** — launched **2026-06-18**, 28 organizations ([avax.network](https://www.avax.network/about/blog/avalanche-payments-collective)). Members include **Franklin Templeton, VanEck, WisdomTree, Paxos, Kraken, Anchorage Digital, Fireblocks, Galaxy, Wintermute, Ethena, Agora, Rain, Axiym, Tassat, Nonco, SETTL, Zerohash, Core, OatFi, Rise, OpenTrade, NHN KCP, Request Finance, Grove, Dakota**, and the **Wyoming Stable Token Commission**. Claimed reach: 150+ countries, 96 currencies, ~22 billion payout endpoints. First output: a **Hyundai Motor America → Hyundai Motor Mexico** cross-border settlement PoC via Axiym — **$20,000** converted to USDT and back, ~7 minutes end-to-end vs 3–4 hours interbank.

### 6.5 Real deployments — C-Chain and dedicated L1s

**Securitize is the anchor of the entire Avalanche RWA stack** — $970.8M across 7 RWAs on Avalanche; **$4.89B / 24 assets / 1,862 holders globally**, the #1 tokenization platform on [rwa.xyz/platforms](https://app.rwa.xyz/platforms).
- **BlackRock BUIDL** $631,089,019 on C-Chain, ERC-20, native (not bridged), **6 holders**. Per-chain: Ethereum $963.95M, Solana $646.50M, Avalanche $631.09M, BNB Chain $110.80M — **Avalanche is BUIDL's #3 chain.**
- **VanEck VBILL** $136,023,253, **2 holders** ([PRNewswire](https://www.prnewswire.com/news-releases/vaneck-launches-first-tokenized-fund-vbill-on-securitize-302453863.html)).
- **Securitize Corp. (SECZ)** $169,440,940, 18 holders. Securitize IPO'd on NYSE and **tokenized its own stock on day one, on Solana and Avalanche** — ~$295M ([CoinDesk, 2026-07-02](https://www.coindesk.com/business/2026/07/02/securitize-tokenizes-usd295-million-of-its-own-stock-on-solana-and-avalanche-amid-nyse-debut)).
- **Securitize EU DLT Pilot Regime authorization — November 2025**, to issue/trade/settle tokenized securities at market-infrastructure level; **Securitize selected Avalanche for this deployment** ([The Block](https://www.theblock.co/post/380639/securitize-eu-approval-operate-tokenized-trading-system-avalanche)). **This is arguably the single strongest regulatory endorsement Avalanche has.**
- **KKR Health Care Strategic Growth Fund II** — tokenized **September 2022**, the original Avalanche institutional proof point ([TechCrunch](https://techcrunch.com/2022/09/13/kkr-dives-into-avalanche-blockchain-to-tokenize-and-democratize-financial-services/)). **Does not appear in the current rwa.xyz Avalanche top-25 — no live value found.**
- **Apollo ACRED, Hamilton Lane, ParaFi** — named as sources of Avalanche's RWA total, but **none appear individually in the Avalanche asset table**. Securitize's Avalanche total is $970.8M across 7 assets, of which BUIDL + SECZ + VBILL + Re = $951.4M — leaving ~$19M for everything else. **Individual sizes unverified and evidently small.** Securitize took ACRED to **Sei** via Wormhole. Minimum subscription on Avalanche/BNB/Solana is $100,000 vs $1,000,000 on Ethereum.

**Progmat (Japan) — the biggest institutional migration.** Announced **February 2026**, completed by **end of June 2026**. Japan's largest security-token platform, founded by **MUFG**, migrating from **Corda 5** to a dedicated **Avalanche L1 deployed via AvaCloud** ([Ledger Insights](https://www.ledgerinsights.com/tokenized-securities-platform-progmat-pivots-to-avalanche-blockchain/); [AvaCloud](https://avacloud.io/blog/progmat-migrates-over-1b-in-tokenized-securities-with-avacloud-to-power-japan-s-digital-asset-future); [Fintech Observer](https://www.fintechobserver.com/progmat-completes-avalanche-migration-transitioning-jpy-452bn-in-tokenized-assets-to-evm-environment/)). Size: **¥452 billion ≈ $2.7–2.8B** in real estate and corporate bonds. Progmat claims **63% of Japan's cumulative security-token issuance** and over half the national ST market. AvaCloud carries **SOC 1 and SOC 2 Type II** certifications — cited as the reason it cleared institutional security review. **These assets do not appear in rwa.xyz's Avalanche network totals**, so Avalanche's true institutional footprint is larger than $13.3B — but likewise non-transferable.

**Balcony — US public land records.** Announced **2025-05-28**: Bergen County, NJ signs a **five-year** agreement to digitize **370,000+ property deeds ≈ $240B** in real estate value across all **70 municipalities** ([Ava Labs](https://www.avax.network/about/blog/240b-in-real-estate-is-coming-on-chain-with-balcony-and-avalanche); [PRNewswire](https://www.prnewswire.com/news-releases/bergen-county-to-tokenize-240-billion-in-property-on-balconys-platform-marking-largest-blockchain-deed-initiative-in-us-302467302.html); [CoinDesk](https://www.coindesk.com/business/2025/05/28/new-jerseys-bergen-county-to-tokenize-240b-in-real-estate-deeds-on-avalanche-network)). Built on a **dedicated Avalanche L1 via AvaCloud**. Claimed effect: deed settlement 90 days → 1 day. Expansion to Camden, Orange, Morristown, Fort Lee — combined **460,000+ properties, ~$290B**.
- **Framing caution: this is records digitization, not tradeable tokenization.** $240B is assessed value of underlying real estate, not on-chain AUM. It appears nowhere in rwa.xyz's Avalanche figures.

**Re (reinsurance)** — first open-ended reinsurance fund on Avalanche, **2024-05-14**, with a **$15M commitment from Nexus Mutual** ([CoinDesk](https://www.coindesk.com/business/2024/05/14/rwa-platform-re-debuts-tokenized-reinsurance-fund-on-avalanche-with-15m-commitment-from-nexus-mutual)). Premiums $80M (2024) → $168M (2025) per [Delphi Digital](https://members.delphidigital.io/reports/scaling-real-world-assets-on-avalanche). As of June 2026: ~$465.69M TVL = $80.37M on-chain capital + $177.45M off-chain capital + $207.87M premium receivables. **Only $80.37M is actually on-chain**; the rwa.xyz "Re Member Fund LP" line is $14.8M.

**Galaxy CLO 2025-1** — **$75M** tokenized CLO issued on Avalanche in early 2026, with a **$50M anchor investment from Grove**. Class B tranche currently $27,642,241 with **2 holders**.

**Grove / Janus Henderson** — Delphi (2025-10-07) reports **$250M** in credit products brought to Avalanche. Today **JAAA** sits at $260,832,811 via **Centrifuge**, with **3 holders**. Delphi also notes **Skybridge: $300M**.

**Bridgetower** — **2026-07-13**, announced **$11B+** in "production-linked real-world assets" tokenized on Avalanche using Chainlink infrastructure ([crypto.news](https://crypto.news/avalanche-lands-11b-bridgetower-deal-rwa-assets-2-1b/)). As established above, this is AZX1: 3 holders, zero transfers.

**Tokeny by Apex** — quietly the #2 issuance platform by value on Avalanche: Legion Strategies Ltd. $217.9M (1 holder) + Digital Macro Fund LTD $66.0M (1 holder) = $284M.

**Aave V4** — Avalanche chosen as the **first stop** for Aave V4's multi-chain deployment, announced **2026-07-15**, explicitly targeting lending against **tokenized Treasuries, money market funds, private credit, and corporate bonds** via a Hub-and-Spoke architecture ([crypto.news](https://crypto.news/aave-pushes-beyond-ethereum-with-avalanche-rwa-lending/)). Stani Kulechov: one of the first markets will focus on "lending against tokenized assets." **This is the most credible answer to Avalanche's composability problem — but it is prospective.**

**Other deployments** ([Delphi, 2025-10-07](https://members.delphidigital.io/reports/scaling-real-world-assets-on-avalanche)): **Dinari** tokenized equities launching an Avalanche appchain with validators including **Gemini, BitGo, VanEck**; **Wyoming FRNT**, the first US state-backed stablecoin (government payments pilot cut settlement 45 days → seconds, with **Hashfire** providing tokenized contract automation); **OpenTrade** at $58M TVL then, **97% on Avalanche**, now $242.5M across 24 vaults — the most *diversified* RWA issuer on the chain; consumer distribution via **Buenbit** (800k users, Argentina), **Littio** (80k, Colombia), **Belo** (3M users, 18 countries), **Criptan** (85k, Spain); **Inversion**, an Avalanche L1 acquiring real-world businesses, **$26.5M seed** (Dragonfly, VanEck, ParaFi). Other announced L1s: **NHN KCP** (South Korean PSP, April 2026 MoU) and **NEC** (Japan, July 2026, biometric digital identity with biometric data off-chain and only verification proofs on-chain).

**Not found / no data:** Ava Labs + Stripe/Bridge, Uptick, Opulous, MELD, Zeebu on Avalanche — **all unverified**. Note **Tempo** (Stripe's chain) exists as a separate rwa.xyz network at $17.01M distributed, 16 holders — unrelated to Avalanche.

### 6.6 RWA infrastructure on Avalanche

- **Token standards.** **ERC-3643 (T-REX) is live on Avalanche** — confirmed at asset level: AZX1's distributed tranche is explicitly `ERC-3643` on its [rwa.xyz asset page](https://app.rwa.xyz/assets/AZX1). **Tokeny** supports Avalanche C-Chain and is listed on the [Avalanche Builder Hub integrations page](https://build.avax.network/integrations/tokeny). An **ISO standardization initiative for T-REX/ERC-3643 is underway** ([erc3643.org](https://www.erc3643.org/news/iso-standardization-initiative-for-the-t-rex-erc-3643-permissioned-tokens)). Securitize uses equivalent `isVerified()` / `preTransferCheck` registry logic without formally signalling ERC-3643. Most Avalanche RWAs are plain ERC-20 (BUIDL is ERC-20 on Avalanche).
- **Identity/compliance.** Subnet-level allowlists + off-chain KYC (Spruce used **Quadrata** + non-transferable tokens). **Tokeny/ONCHAINID** via ERC-3643. WisdomTree issued identity credentials in the Citi pilot. Circle Verite status: unverified.
- **Oracles.** **Chainlink** is primary — price feeds, **CCIP** (live on Avalanche from July 2023, used in the ANZ settlement), and the infrastructure layer for Bridgetower. Chainlink Proof-of-Reserve specifically on Avalanche: unverified. **RedStone** is active in the Securitize ecosystem ([RedStone blog, 2026-07-06](https://blog.redstone.finance/2026/07/06/tokenize-the-world-redstones-role-in-the-securitize-ecosystem/)).
- **Custody.** Fireblocks (announced Spruce support; Payments Collective member), Anchorage Digital, BitGo (a Dinari appchain validator), Gemini and VanEck (Dinari validators), Galaxy, Wintermute. Copper and Zodia: unverified.
- **Transfer agent / fund admin.** Securitize operates a registered US digital **transfer agent**, broker-dealer and ATS, and holds **EU DLT Pilot Regime authorization deployed on Avalanche** (Nov 2025).
- **Avalanche-specific tooling.** **AvaCloud** — managed L1-as-a-service, **SOC 1 + SOC 2 Type II**, the delivery vehicle for Progmat, Balcony and NHN KCP. Also Core wallet, Snowtrace explorer.

### 6.7 What Avalanche pitches to RWA issuers

From [evergreen.avax.network](https://evergreen.avax.network/): *"Scale Without Limits"* — permissioning with KYC/KYB and jurisdictional geofencing; custom gas tokens including valueless tokens; gasless via relayers; EVM out of the box; stateful precompiles for chain-level customization without smart contracts; dedicated blockspace with zero Primary Network traffic impact; native ICM.

From the Evergreen launch (Morgan Krupetsky): institutions can *"pursue their blockchain strategies in private, permissioned chains"* while retaining broader interoperability — explicitly positioned against the *"walled-garden approach that restricts liquidity and interoperability."*

Economics: **1.33 AVAX/month per validator** replacing a 2,000 AVAX stake; C-Chain base fee cut 96%; sub-second finality post-Granite.

The competitive argument as articulated by [Foresight News](https://www.weex.com/news/detail/avalanche-stealthily-transforms-into-rwa-public-chain-or7oo62s13wlmlcz2e75f6ka): Avalanche is the most cost-effective EVM chain with **L1-native finality** — Base/Arbitrum/Optimism have comparable costs but their finality waits on Ethereum block production; Ethereum and BNB Chain cost more. That is a genuine, defensible technical claim.

### 6.8 What is conspicuously missing on Avalanche

1. **Distribution is essentially zero.** 9,208 RWA holders vs **309,680 on BNB Chain** (33× fewer) and 325,671 on Solana. Asset-level: BUIDL 6, JAAA 3, VBILL 2, BENJI 4, Legion Strategies 1, AZX1 3. Avalanche's RWA holder count is **declining** while BNB's is +92.24% in 30 days.
2. **85.6% of the RWA value cannot move.** Only **14.4% distributed** vs 100% on BNB Chain, 99.4% Ethereum, 96.7% Solana. The represented portion is one asset with $0 monthly transfer volume.
3. **The flagship Evergreen chain is a dead ledger.** Intain L1: $394.67M represented, **0 holders, $0 30-day transfer volume**.
4. **Pilots that never scaled.** Spruce (2023) still reads as a testnet with no mainnet successor found. Citi (Feb 2024) explicitly a PoC. JPMorgan/Onyx-Kinexys (Nov 2023) a PoC — and Kinexys' $899M of live assets today sits on **Ethereum, not Avalanche**. Deloitte's FEMA subnet has no traceable follow-up. KKR's 2022 fund does not register in current data.
5. **DeFi liquidity has collapsed — precisely the composability RWAs need.** DefiLlama Avalanche chain TVL ([API](https://api.llama.fi/v2/historicalChainTvl/Avalanche)): **$1,870.4M (2025-08-01) → $2,182.6M peak (2025-10-01) → $441.4M (2026-08-05)** — down **76% YoY and 80% from peak**. **Avalanche now has less DeFi TVL ($441M) than its own RWA distributed value ($1.92B). There is nowhere on-chain to actually use these assets.**
6. **The stablecoin base is too small to settle against.** $871.66M (rwa.xyz) / $1,586.5M (DefiLlama) vs BNB Chain's $12.9–17.4B. Avalanche stablecoins are roughly flat YoY (−5.4%) while BNB's grew +58%. Stablecoin 30-day transfer volume −27.69%.
7. **Extreme issuer concentration.** Securitize alone is $970.8M of $1.92B (**50.5%**). Add Bridgetower and the top two are 68%. Securitize has already taken Apollo ACRED to Sei.
8. **Vista's outcome is undisclosed** three years on — a $50M purchase commitment aimed explicitly at the liquidity problem, with no published portfolio or results.
9. **Retro9000 has deployed ~3% of its budget** — $1.25M+ of "up to $40M."
10. **The L1 model sacrifices shared security.** Post-Avalanche9000, L1s secure themselves; the Primary Network is a coordination layer only.
11. **The economics don't accrue to AVAX.** Avalanche L1s "do not require AVAX as gas fees"; EIP-1559 burn has retired only ~5.1M AVAX, **<1% of the 720M supply**.
12. **Avalanche lost ground to chains it once led.** By end-2025, ZKsync and Polygon ranked second only to Ethereum in total tokenized RWA value, surpassing Avalanche — current data confirms ZKsync Era at $3.16B total vs Avalanche's $1.92B distributed.

### 6.9 Twelve-month trend

| Date | Metric | Value | Source |
|---|---|---|---|
| 2025-08-01 | DeFi TVL | $1,870.4M | [DefiLlama](https://api.llama.fi/v2/historicalChainTvl/Avalanche) |
| 2025-08-01 | Stablecoin mcap | $1,676.8M | [DefiLlama](https://stablecoins.llama.fi/stablecoincharts/Avalanche) |
| 2025-10-01 | DeFi TVL (peak) | $2,182.6M | DefiLlama |
| 2025-10-07 | RWA value | **$740M** across 41 assets, 7,700 wallets | [Delphi Digital](https://members.delphidigital.io/reports/scaling-real-world-assets-on-avalanche) |
| 2025-11 | Securitize wins EU DLT Pilot authorization, picks Avalanche | — | [The Block](https://www.theblock.co/post/380639/securitize-eu-approval-operate-tokenized-trading-system-avalanche) |
| 2025-12-31 | RWA TVL | **$1.33B**, +68.6% QoQ, **+949.3% YoY** | [Messari State of Avalanche Q4 2025](https://messari.io/report/state-of-avalanche-q4-2025) |
| 2026-02 | Progmat announces migration | ~$2B+ | [Ledger Insights](https://www.ledgerinsights.com/tokenized-securities-platform-progmat-pivots-to-avalanche-blockchain/) |
| 2026-Q1 | Galaxy CLO $75M; Fosun FUSD launch; USDC txns −20% QoQ | — | [Nansen](https://nansen.ai/post/avalanche-q1-2026-report) |
| 2026-04-01 | AZX1 inception | — | [rwa.xyz](https://app.rwa.xyz/assets/AZX1) |
| 2026-06-30 | Progmat migration completes | ¥452bn ≈ $2.7B | [Fintech Observer](https://www.fintechobserver.com/progmat-completes-avalanche-migration-transitioning-jpy-452bn-in-tokenized-assets-to-evm-environment/) |
| 2026-07-13 | RWA distributed | **$2.1B**, +60.47% 30d, rank #5 | [crypto.news](https://crypto.news/avalanche-lands-11b-bridgetower-deal-rwa-assets-2-1b/) |
| 2026-07-15 | Aave V4 picks Avalanche as first deployment | — | [crypto.news](https://crypto.news/aave-pushes-beyond-ethereum-with-avalanche-rwa-lending/) |
| **2026-08-05** | **RWA distributed / represented** | **$1.92B / $11.41B**; 354 assets; 9,208 holders | [rwa.xyz](https://app.rwa.xyz/networks/avalanche) |
| 2026-08-05 | DeFi TVL | **$441.4M (−76% YoY)** | DefiLlama |

**Net read:** RWA distributed value roughly **2.6×** (Oct 2025 $740M → Aug 2026 $1.92B) and holders +20% (7,700 → 9,208), while **DeFi TVL fell 76%** and stablecoins were flat. Growth came almost entirely from a handful of large institutional tickets, not from users.

**Unreconciled discrepancies:** (a) $2.1B on 2026-07-13 vs $1.92B on 2026-08-05, yet rwa.xyz shows +20.41% over 30 days. (b) rwa.xyz Avalanche stablecoin mcap $871.66M vs DefiLlama $1,586.5M — different bridged-asset treatment. (c) Summing the asset table exceeds the $1.92B headline; rwa.xyz's headline excludes some categories.

---

## 7. BNB Chain

### 7.1 Total RWA value

From [app.rwa.xyz/networks/bnb-chain](https://app.rwa.xyz/networks/bnb-chain), 2026-08-05:

| Metric | Value | 30-day change |
|---|---|---|
| Distributed Asset Value | **$5,835,001,227** | **+39.29%** |
| Represented Asset Value | **$0 — 100% distributed** | — |
| RWA Count | 1,196 | — |
| RWA Holders | **309,678–309,680** | **+92.24%** |
| RWA 30D Transfer Volume | **$10.75B** | **+556.73%** |
| Stablecoin Market Cap | $14.36B (page) / $12.94B (networks table) | −2.35% |
| Stablecoin Holders | **77.46M** | +4.87% |
| Stablecoin 30D Transfer Volume | **$233.13B** | +5.94% |

**Rank #2 globally**, behind Ethereum and ahead of Solana. **100% distributed** — every dollar of BNB Chain's RWA value is in transferable tokens. **This is the structural inverse of Avalanche.**

| Asset | Platform | Value | Class |
|---|---|---|---|
| Tether USDt | Binance Bridge | $9,184,992,129 | stablecoin |
| **Circle USYC** | Circle | **$2,916,189,081** | treasuries |
| Binance-Peg BUSD | Binance Bridge | $1,687,804,846 | stablecoin |
| USDC | Binance Bridge | $1,588,999,877 | stablecoin |
| **Franklin Templeton iBENJI** | FT Benji | **$1,517,025,854** | treasuries |
| USD1 | BitGo | $1,410,267,693 | stablecoin |
| **OpenEden TBILL Vault** | OpenEden Digital | $201,238,186 | treasuries |
| **BlackRock BUIDL** | Securitize | $110,797,404 | treasuries |
| bStocks (largest single) | bStocks | $102,550,508 | stocks |
| **Colb Revolut** | Colb Finance | $88,094,715 | PE/VC |
| Ondo tokenized stock (largest) | Ondo | $76,539,930 | stocks |
| **Tether Gold (XAUt)** | Tether | $52,915,395 | commodities |
| **Ondo USDY** | Ondo | $39,543,382 | treasuries |

Platform league table: Binance Bridge $11.0B (3) · Circle $2.9B (1) · Franklin Templeton $1.5B (1) · BitGo $1.4B (1) · **bStocks $574.4M (57 assets)** · **Ondo $345.4M (441 assets)** · OpenEden $201.4M (3) · Securitize $132.3M (2) · Falcon $114.0M (1) · Colb $97.2M (3).

**Concentration risk is real here too:** USYC $2.92B + iBENJI $1.52B = **$4.43B = 76%** of BNB's RWA value. Two assets.

**bStocks ($574.4M, 57 assets, 163,937 holders) is BNB Chain-exclusive** — it exists on no other network. Ondo is the #2 platform globally ($3.58B, 441 assets, **192,056 holders**).

### 7.2 What is deployed

- **Circle USYC** — $2.92B, the single largest RWA on BNB Chain. Supply grew **+81%** in Q1 2026.
- **Franklin Templeton BENJI/iBENJI** — $1.52B. BNB Chain calls it *"the first U.S.-registered mutual fund to natively use a public blockchain"* ([institutions page](https://www.bnbchain.org/en/solutions/institutions)). Franklin Templeton's global total is $2.55B across 4 assets — **BNB Chain holds ~60% of it**, vs $37.1M on Avalanche.
- **BlackRock BUIDL** — $110,797,404, BEP-20, native, live since 2025 via Securitize.
- **VanEck VBILL** — live via Securitize; Securitize's BNB total is $132.3M across 2 assets, so VBILL ≈ $21.5M after BUIDL.
- **xStocks / Backed Finance** — launched on BNB Chain **July 2025** with Kraken ([CoinDesk](https://www.coindesk.com/business/2025/07/09/kraken-and-backed-expand-tokenized-stocks-to-bnb-chain-as-rwa-momentum-accelerates)), expanded **2026-04-30** to 50+ tokenized US stocks and ETFs with 100+ to follow ([xStocks](https://xstocks.fi/us/news/xstocks-launches-on-bnb-chain)). Tradeable on **PancakeSwap and CoW Swap** with USDC, min ~$10, 24/5. xStocks all-chain volume ~$30B cumulative, 100k+ onchain holders. The BNB deployment (**bStocks**) = $574.4M / 57 assets / **163,937 holders**.
- **Ondo** — **USDY live on BNB Chain, announced 2026-08-04** with **instant mint/redeem for the first time** plus cross-chain bridging; integrated with 1inch, PancakeSwap, CowSwap, Li.Fi, Trust Wallet, Ledger, LayerZero ([Ondo blog](https://ondo.finance/blog/usdy-is-live-on-bnb-chain)). **Ondo Global Markets** tokenized equities launched late 2025 — NVDA, AAPL, META, SPY, QQQ held with licensed US broker-dealers; $345.4M across 441 assets on BNB, up **>400% in one quarter**.
- **OpenEden TBILL Vault** $201,238,186. **Tether Gold (XAUt)** $52,915,395; **Matrixdock Gold (XAUm)** also present. **Lista DAO (lisUSD)** $75,127,871.
- **Colb Finance** — $97.2M across 3 assets including **Colb Revolut** ($88.1M) and **Colb SpaceX**. Tokenized pre-IPO equity — genuinely differentiated. **SpaceX (bStocks)** also appears.
- **Falcon USD** $114.4M · **Satoshi Stablecoin (River)** $81.4M · **StandX DUSD** $71.4M · **First Digital USD** $55.6M · **Unitas USD (Accountable)** $42.8M · **Nest BlackOpal LiquidStone II Vault**.
- **Avalon Finance, Brickken, Bitbond, Paimon HYD, Centrifuge** — named in official BNB Chain RWA posts; individual sizes unverified.
- **Unverified:** Solv Protocol's BNB-specific RWA figure; BounceBit, MANTRA, Plume bridge, StraitsX XSGD, Matrixdock STBT, Pendle RWA pools, Binance Earn RWA products, Helio, Binance's own tokenized products; **Binance/Ceffu using BUIDL or USYC as off-exchange trading collateral** (Ceffu is a listed custody partner, but the tokenized-collateral programme could not be verified).

### 7.3 Infrastructure

Per the official [BNB Chain RWA solutions page](https://www.bnbchain.org/en/solutions/tokenization/rwa-real-world-assets) and [state-of-RWA post](https://www.bnbchain.org/en/blog/the-state-of-real-world-assets-on-bnb-chain) (2025-05-30):

- **Tokenization platforms:** Securitize, Centrifuge, Ondo, Backed Finance, Brickken, Matrixdock
- **Custody:** **Ceffu** (Binance's institutional custody), Fireblocks, Cobo, BitGo
- **Identity/verification:** zkPass, Sign Protocol, **BAS (BNB Attestation Service)**
- **Oracles:** Chainlink, RedStone, DIA, APRO
- **Cross-chain:** Wormhole, LayerZero
- **Compliance/screening:** Chainalysis, TRM Labs
- **DeFi venues:** PancakeSwap, Venus, Lista, Gearbox
- **Token standards:** BEP-20 for most; **ERC-3643 works on BNB Chain** (EVM-compatible)

BNB Chain published a genuinely rigorous [technical analysis of stock tokenization](https://www.bnbchain.org/en/blog/a-deep-dive-into-stock-tokenization) (2025-08-01, reviewed by Securitize and Backed) laying out the **"tokenized-stock trilemma"** — compliance, ownership, composability; you get two of three — and dissecting ERC-3643 registry-based whitelisting vs custodial mint/burn control. Better technical honesty than most chain marketing.

**Official performance claims** ([institutions page](https://www.bnbchain.org/en/solutions/institutions)): block time **0.45s** (from 3s), finality **650ms** (from 7.5s), **2,500+ TPS**, tx cost **$0.001**, **3.4M+ daily active users** ("largest in EVM"). *"Full-stack RWA infrastructure for financial institutions, covering compliant issuance, on-chain settlement, and DeFi liquidity access"* with *"built-in KYC, AML controls, and investor whitelisting for fully compliant token issuance"* and *"no need to rebuild existing tech stacks."*

### 7.4 Official BNB Chain RWA programs

- **RWA Incentive Program** — launched **2025-05-29**, still open ([BNB Chain](https://www.bnbchain.org/en/blog/bnb-chain-launches-exclusive-incentive-program-for-real-world-asset-rwa-projects)). Offers "Technical & Compliance Guidance," "Liquidity Seeding & TVL Incentives," "Growth-Focused Funding & Marketing," "Customized Roadmaps for Scalability." Open to all RWA sub-sectors; reapplication allowed; recommends DefiLlama integration to improve selection odds. **Total fund size is not disclosed.**
- **$1B Builder Fund** — YZi Labs + BNB Chain, explicitly covering **RWA** among Trading, AI, DeSci, DeFi, Payments, Wallets.
- **MVB (Most Valuable Builder)** — 4-week accelerator with YZi Labs and CMC Labs; moved from quarterly to **rolling applications**; MVB 10 began July 2025; **200+ projects across ten seasons**.
- **BNB Incubation Alliance (BIA)**, **Kickstart**, **BNB Chain Grants**.
- **2026 Tech Roadmap** ([BNB Chain](https://www.bnbchain.org/en/blog/tech-roadmap-2026)): 20,000 TPS with sub-second finality; a next-gen trading chain targeting **~1M TPS** and **150ms** confirmation (2026–2028); a **configurable, compliance-friendly privacy framework** "for high-frequency trading and everyday transfers" without sacrificing composability; dual-client strategy (Geth + Reth); parallel execution via **EIP-7928 (BAL)**. Phase 0 = architecture definition (0–6 months); Phase 1 = MVP (0–12 months). **Fermi hard fork** activated mid-January 2026 → 0.45s block times, tx costs cut ~half.

### 7.5 Institutional partnerships

Official list: *"trusted by BlackRock, Franklin Templeton, VanEck, and Ondo"* plus Ethena, First Digital, Securitize. Circle (USYC), Kraken + Backed (xStocks), OpenEden, BitGo (USD1), Colb (Revolut/SpaceX pre-IPO equity), Tether (XAUt).

Notably **absent**: no bank-run permissioned chain, no central-bank pilot, no government land-registry deal, no MAS Project Guardian participation, no EU DLT Pilot Regime authorization. **BNB Chain's institutional story is asset issuers distributing to retail, not banks rebuilding market infrastructure.** That is the cleanest structural contrast with Avalanche.

### 7.6 What is conspicuously missing on BNB Chain

1. **Two assets = 76% of the total.** USYC + iBENJI = $4.43B of $5.84B. Everything below the top two is under $600M, most under $110M.
2. **Most of the RWA value is a money-market wrapper.** Treasuries/MMFs ≈ $4.76B of $5.84B (~82%). Real estate, private credit and commodities are marginal: XAUt $52.9M, Colb PE $88M, no meaningful tokenized real estate found.
3. **No permissioned-chain option.** BNB Chain has one shared public execution environment. There is no Evergreen/L1 equivalent for an institution needing its own validator set, jurisdictional geofencing or a valueless gas token. The 2026 roadmap's "configurable privacy framework" is the intended answer and is **still at Phase 0/1** — nothing shippable today.
4. **Compliance is mostly custodial choke-points, not on-chain.** BNB Chain's own [analysis](https://www.bnbchain.org/en/blog/a-deep-dive-into-stock-tokenization) concedes the custodial model "creates a choke-point; users depend on the custodian's uptime and legal domicile," and that its flagship equities product (xStocks) is a **collateral-backed wrapper** where users "do not own the underlying stock."
5. **DeFi TVL is falling.** [DefiLlama BSC](https://api.llama.fi/v2/historicalChainTvl/BSC): $6,706.9M (2025-08-01) → $8,302.4M peak (2025-11-01) → **$4,897.3M (2026-08-05)**, −27% YoY and −41% from peak.
6. **Chain revenue is falling** as memecoin activity fades — Q1 2026 quarterly revenue **$43.4M**. BNB fell 35% in Q1 2026 despite a 1.37M-token quarterly burn worth >$1B.
7. **The +556.73% 30-day transfer-volume spike and +92.24% holder jump are unexplained** and worth treating cautiously — such moves usually reflect one integration or incentive campaign, not organic adoption.
8. **Regulatory posture is the elephant.** The institutional pitch rests on Binance-adjacent infrastructure (Ceffu custody, Binance Bridge assets, YZi Labs funding). Avalanche's Securitize/EU-DLT and MUFG/Progmat relationships have no equivalent here.
9. **Internal data inconsistency at rwa.xyz** — BNB stablecoin mcap reads $14.36B on the network page but $12.94B in the networks table; DefiLlama says $17.45B.

### 7.7 Twelve-month trend

| Date | Metric | Value | Source |
|---|---|---|---|
| 2025-08-01 | DeFi TVL | $6,706.9M | [DefiLlama](https://api.llama.fi/v2/historicalChainTvl/BSC) |
| 2025-08-01 | Stablecoin mcap | $11,049.6M | [DefiLlama](https://stablecoins.llama.fi/stablecoincharts/BSC) |
| 2025-07 | xStocks launches on BNB with Kraken | — | [CoinDesk](https://www.coindesk.com/business/2025/07/09/kraken-and-backed-expand-tokenized-stocks-to-bnb-chain-as-rwa-momentum-accelerates) |
| 2025 year-end | **RWA total** | **>$1.8B** | [BNB Chain 2025 recap](https://www.bnbchain.org/en/blog/bnb-chain-in-2025-making-scale-the-standard) |
| 2026-01 | Fermi hard fork → 0.45s blocks | — | Criptolog |
| 2026-03 | RWA | **$3.0B** | [cryptobriefing](https://cryptobriefing.com/bnb-chain-rwa-tvl-all-time-high/) |
| 2026-Q1 | Treasuries supply +65%; USYC +81%; tokenized stocks $371M; Ondo +400% QoQ | $3.6B | Criptolog |
| 2026-04-30 | xStocks expands to 50+ stocks/ETFs | — | [Crypto Times](https://www.cryptotimes.io/2026/04/30/xstocks-expands-to-bnb-chain-with-50-tokenized-stocks-and-etfs/) |
| 2026-05 | RWA | **$4.0B** | cryptobriefing |
| 2026-07 (mid) | RWA ATH | **$5.2B**, +32.26% 30d, 665 assets | cryptobriefing |
| 2026-08-04 | Ondo USDY live on BNB with instant mint/redeem | — | [Ondo](https://ondo.finance/blog/usdy-is-live-on-bnb-chain) |
| **2026-08-05** | **RWA distributed** | **$5.84B**, +39.29% 30d, 1,196 assets, **309,678 holders** | [rwa.xyz](https://app.rwa.xyz/networks/bnb-chain) |
| 2026-08-05 | DeFi TVL | $4,897.3M (−27% YoY) | DefiLlama |
| 2026-08-05 | Stablecoin mcap | $17,449.5M (**+58% YoY**) | DefiLlama |

**Net read:** RWA value roughly **3.2×** ($1.8B → $5.84B), holders and transfer volume exploding, stablecoins +58% — but DeFi TVL −27% and chain revenue falling. Growth is issuance-led and concentrated in two treasury products. **BNB Chain is the single biggest share gainer of the last twelve months.**

### 7.8 Avalanche vs BNB Chain, head to head

| | **Avalanche** | **BNB Chain** |
|---|---|---|
| RWA distributed | $1.92B (#5) | **$5.84B (#2)** |
| RWA represented | $11.41B | $0 |
| % distributed | **14.4%** | **100%** |
| RWA holders | 9,208 (▼) | **309,678 (+92%)** |
| RWA 30D transfer vol | $312M | **$10.75B** |
| RWA asset count | 354 | 1,196 |
| Stablecoin mcap | $872M / $1.59B | $12.9–14.4B / $17.4B |
| DeFi TVL | **$441M (−76% YoY)** | $4.90B (−27% YoY) |
| Top-2 concentration | Securitize + Bridgetower 68% | USYC + iBENJI 76% |
| Permissioned-chain option | **Yes — Evergreen / Avalanche L1, mature** | **No** — privacy framework at Phase 0 |
| Validator cost for own chain | 1.33 AVAX/month | n/a |
| Bank/sovereign wins | MUFG-Progmat ($2.7B), Bergen County ($240B records), Citi/JPM pilots, Securitize EU DLT | none found |
| Retail distribution | negligible | strong (bStocks 164k holders, Ondo 192k) |
| Official RWA fund | Vista $50M (2023, outcome undisclosed) | RWA Incentive Program (2025, size undisclosed) + $1B Builder Fund |

**The one-line structural read:** Avalanche wins where an institution wants its own chain and a private ledger — and its numbers reflect exactly that: enormous nominal value, almost no holders, almost no transfers. BNB Chain wins where an issuer wants to distribute a product to hundreds of thousands of wallets and have it trade — and its numbers reflect that too: 100% distributed, 33× the holders, 34× the transfer volume, but nothing a bank would call market infrastructure.
---

## 8. Solana

### 8.1 Total RWA value

- **$3,813,458,335** = $3,687,602,030 distributed + $125,856,305 represented. Rank **#3**. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- Cross-check: DefiLlama says **$3.814b** active mcap / $3.849b onchain mcap — [defillama.com/rwa/chain/solana](https://defillama.com/rwa/chain/solana). **The two sources agree to within 0.02%, unusually tight.**
- Network page: **2,595 RWAs, 324,219 holders, $3.26B 30-day transfer volume**, stablecoin mcap $16.01B (11.46M holders, $455.00B 30d stablecoin transfer volume) — [app.rwa.xyz/networks/solana](https://app.rwa.xyz/networks/solana)
- DefiLlama **RWA-in-DeFi TVL: $479.59m** — i.e. Solana is the only non-Ethereum chain where tokenized assets are actually used as collateral at scale.

**Top individual RWAs** (DefiLlama, 2026-08-05):

| Asset | Group | Active mcap on Solana | Platform |
|---|---|---|---|
| BlackRock BUIDL | Bonds (MMF) | $676.49m | Securitize |
| OnRe ONyc | Reinsurance | $249.92m | OnRe |
| Janus Henderson Anemoy AAA CLO (JAAA) | Bonds | $201.25m | Centrifuge |
| Ondo USDY | Bonds (MMF) | $179.2m | Ondo |
| Hastra PRIME | Private credit | $168.18m | Hastra |
| Syrup USDC | Private credit | $90.43m | Maple |
| Tesla xStock (TSLAx) | Public equities | $74.58m | xStock / Backed |
| SP500 xStock (SPYx) | Equity indices | $74.04m | xStock |
| NVIDIA xStock (NVDAx) | Public equities | $69.27m | xStock |
| SpaceX xStock (SPCXx) | Public equities | $65.37m | xStock |
| Nasdaq xStock (QQQx) | Equity indices | $61.05m | xStock |
| Alphabet xStock (GOOGLx) | Public equities | $60.95m | xStock |
| Robinhood xStock (HOODx) | Public equities | $55.55m | xStock |

**By asset class** (reconstructed from rwa.xyz platform pages — rwa.xyz does not expose a per-network category split without login):
- **Treasuries / MMFs:** BUIDL $646.5m + JAAA $201.25m + USDY ~$178.8m + OUSG ~$72.5m + Superstate $15.0m + Circle USYC, VanEck VBILL, Baillie Gifford BAGEY, Spiko SAFO, WisdomTree suite. **Roughly $1.1B+.**
- **Private credit:** Hastra PRIME $178.3m (Solana is $178.3m of Hastra's $490.39m total) + Maple syrupUSDC $103.0m + Apollo ACRED. **~$280m+.**
- **Reinsurance:** OnRe ONyc **$245.4m — 100% of OnRe's assets are on Solana**, 7,743 holders, $408.59M monthly transfer volume.
- **Tokenized equities:** xStocks **$340.8m across 641 assets on Solana** + Ondo $295.9m across 442 RWAs + Securitize SECZ $170.5m + Backpack/bStocks SPCX. **~$800m+.**
- **Commodities:** Matrixdock XAUm $6.4m + Ondo's iShares Silver/Gold Trust tokens ~$12–23m each. **~$40m.** **PAXG and XAUT are not on Solana.**
- **Real estate: effectively zero.** The [rwa.xyz real-estate page](https://app.rwa.xyz/real-estate) ($202.49M distributed, 105 assets, 11 countries) shows **no Solana presence**.
- **Alternative funds / PE:** KAIO $18.8m. Ctrl Alt shows 3 assets / **$724.4M on Solana** ([Ctrl Alt platform](https://app.rwa.xyz/platforms/ctrl-alt)) — **but DefiLlama shows Ctrl Alt with $0 active mcap and all its assets with blank/zero market caps** ([defillama.com/rwa/platform/ctrl-alt](https://defillama.com/rwa/platform/ctrl-alt)). **This is an unresolved $724M discrepancy and the largest single uncertainty in Solana's number (~19% of its total). Do not treat it as confirmed.**

### 8.2 Tokenized-stock volumes — the strongest growth story in RWA

- **Q2 2026: $5.77B** spot tokenized-asset volume, an all-time high — "over 7 times the $775 million accumulated in the second half of 2025" ([Crypto Economy, 2026-07-06](https://crypto-economy.com/solana-hits-5-77b-in-q2-tokenized-asset-volume-marking-a-new-all-time-high/)).
- **Tokenized-equity volume: $1.34 million → $3.32 billion year-over-year, ~2,400×** ([BeInCrypto, 2026-07-24](https://beincrypto.com/solana-tokenized-equities-volume-surges/)).
- Equities alone rose **$670M (April 2026) → $3.3B (June 2026)**. Tokenized stocks totalled **$4.9B in H1 2026 vs $775M in H2 2025**.
- **2026-06-15 to 06-21: Solana processed $1.298B of $1.324B global weekly tokenized-stock volume = 95% market share.** 2026-06-24 set a record **$644M single-day** volume. June 2026 exceeded **$2B monthly** tokenized equity volume — highest single month on any chain. **For the first time, stock-linked instruments surpassed memecoins' share of Solana spot volume.**
- **Solana Foundation (May 2026): 97% of cumulative spot tokenized-stock volume, maintained for 54 consecutive weeks.**
- xStocks platform-wide: $540.28M distributed, 655 assets, 274,872 holders, $1.74B monthly transfer volume (**−73.45% MoM**), Solana = 641 assets / $340.8M vs Ethereum $170.9M. Kraken reports xStocks **surpassed $25 billion in total transaction volume** ([blog.kraken.com](https://blog.kraken.com/product/xstocks/25-billion-in-total-transaction-volume)).
- Global tokenized-stocks category (all chains): $2.28B distributed, 3,315 assets, 982.89K holders, $9.78B monthly transfer volume; platform leaders Ondo $839.4M, bStocks $574.4M, xStocks $532.0M, Securitize $233.3M, Robinhood $27.8M ([app.rwa.xyz/stocks](https://app.rwa.xyz/stocks)).

**Caveat to carry forward:** a widely-cited industry finding is that "roughly half of the broader tokenization market shows no weekly trading activity at all" ([BeInCrypto, 2026-07-24](https://beincrypto.com/solana-tokenized-equities-volume-surges/)).

### 8.3 What is deployed — verified item by item

| Product | Tokenizes | Evidence |
|---|---|---|
| **BlackRock BUIDL** | Treasury/MMF | $646,503,177 on Solana — **BUIDL's #2 network**, ahead of Avalanche. Live March 2025 |
| **Ondo USDY / OUSG** | Treasuries | USDY ~$178.8M (Solana is #4 network); OUSG ~$72.5M |
| **Ondo Global Markets / "Ondo Stocks"** | 200+ → 250+ US stocks & ETFs | Launched on Solana **2026-01-21** ([CoinDesk](https://www.coindesk.com/business/2026/01/21/ondo-finance-brings-200-tokenized-u-s-stocks-and-etfs-to-solana)). Became **largest RWA issuer on Solana by asset count, ~65% of all live Solana RWAs**. Renamed "Ondo Stocks" as tokenized equities crossed $1B. Now $295.9M / 442 RWAs |
| **Backed Finance xStocks** | 60+ equities/ETFs | Launched **2025-06-30**, Kraken + Bybit + Solana. $340.8M on Solana |
| **Superstate Opening Bell** | SEC-registered public equity | Superstate is the **SEC-registered transfer agent**; issuers "tokenize stock on Ethereum and Solana… with an onchain Direct Issuance Program" ([superstate.com/opening-bell](https://superstate.com/opening-bell)) |
| **Galaxy Digital GLXY** | Nasdaq-listed Class A shares | **September 2025** — first SEC-registered shares of a Nasdaq-listed company tokenized on a major public blockchain; Superstate updates Galaxy's shareholder registry in real time ([PR Newswire](https://www.prnewswire.com/news-releases/galaxy-and-superstate-launch-glxy-tokenized-public-shares-on-solana-302544834.html); [SEC filing](https://www.sec.gov/Archives/edgar/data/1859392/000185939225000052/galaxyxsuperstateoblaunchf.htm)) |
| **Securitize SECZ** | Securitize's own stock | NYSE trading began **2026-07-02** and "simultaneously made tokenized SECZ available on Solana and Avalanche" — **first newly public company to bring its own stock onchain at IPO**. $170.5M |
| **Superstate USTB / USCC** | Short-duration Treasuries / crypto carry | USTB total $774.2M, of which Solana holds only ~$2.5M. Superstate all-in on Solana = $15.0M vs $799.0M on Ethereum. **USCC was taken over by Bitwise** (~$259–267M) in May 2026 |
| **Apollo ACRED** (Securitize) | Private credit | Launched Jan 2025 on Aptos, Avalanche, Ethereum, Ink, Polygon and Solana. **sACRED powers the first leveraged looping strategies on Solana via Kamino Multiply and Drift Institutional** |
| **Maple / syrupUSDC** | Private credit | $103.0M on Solana; DefiLlama shows **83.26% DeFi utilization** |
| **Etherfuse Stablebonds / CETES** | Mexican sovereign T-bills (+ US, UK, Brazil, Europe) | **Mexican regulators issued a no-action letter determining the tokens are not securities** ([solana.com case study](https://solana.com/news/case-study-etherfuse)). Accepted as collateral in Falcon Finance |
| **Figure / Hastra wYLDS + PRIME** | SEC-registered yield security, private credit | YLDS brought to Solana **Nov 2025**. Hastra PRIME $178.3M on Solana, **87.13% DeFi utilization** |
| **KAIO (formerly Libre Capital)** | Brevan Howard, BlackRock ICS, Hamilton Lane feeders | "created by WebN Group and Nomura's Laser Digital." **$18.8M on Solana** of $142.98M total. The Libre→KAIO rename is strong inference but **unverified as a formal rebrand** |
| **Matrixdock XAUm** | LBMA gold | Expanded to Solana **2026-02-09**. $6.4M |
| **OnRe ONyc** | Reinsurance ($750bn+ market) | $245.4M, **100% on Solana**, 7,743 holders |
| **Backpack Securities SPCX** | Pre-IPO equities (SpaceX) | Launched June 2026; "**six Backpack-issued securities generated $1.5 billion in trading volume**" in month one. SpaceX tokenized shares ~$770M June volume. **Do not conflate with BNB-based bStocks** |
| **Spiko SAFO (Amundi)** | UCITS money market fund | Launched natively on Solana **2026-07-02**; Amundi manages €2.4 trillion |
| **R3 Corda ↔ Solana** | Institutional settlement layer | R3 building an **enterprise consensus service directly on Solana L1**. Corda networks manage **$10B+ (some reports $17B) in tokenized regulated assets across 200+ banks** incl. **HSBC, SDX, Euroclear**. Explicitly "leveraging Solana's Token-2022 standards and built-in privacy and compliance tooling." Announced Dec 2025 / Jan 2026 ([r3.com](https://r3.com/r3-signals-strategic-shift-to-lead-the-convergence-of-public-and-private-blockchains-to-deliver-internet-capital-markets-through-collaboration-with-solana-foundation/); [Ledger Insights](https://www.ledgerinsights.com/r3-pivots-to-public-blockchain-with-solana-partnership/)) |
| **Securitize on Solana** | Multiple | 6 assets, **$952.9M** — Securitize's #4 network of 10 |
| **Orca permissioned pools** | RWA trading venue | Launched **2026-05-27**; KYC-gated pools, **issuer-set eligibility enforced onchain**, US-focused. First issuer **Streamex**, inaugural asset **GLDY** ([CoinDesk](https://www.coindesk.com/business/2026/05/27/solana-dex-orca-launches-new-marketplace-for-tokenized-real-world-assets)) |
| **WisdomTree** | Full tokenized fund lineup | Brought to Solana **2026-01-28** |
| **Allfunds** | Tokenized funds distribution | Expanded to Solana **2026-06-23**, targeting a $1.8 trillion network |
| **SurancePlus / Oxbridge Re** | Tokenized reinsurance securities | Closed **five RWA offerings on Solana raising $7.1M** (2026-07-07) |

Also named live by the Solana Foundation ([solana.com](https://solana.com/news/overview-of-institutional-real-world-assets-on-solana), late July 2026): VanEck VBILL (May 2025), Circle USYC (Oct 2025), Baillie Gifford BAGEY (June 2026 — "first publicly available, fully native UK-regulated tokenized bond fund issued on public blockchains"), Hamilton Lane SCOPE (July 2024), Bullish/Equiniti tokenized cap table (151M shares), **J.P. Morgan–Galaxy $50M commercial paper (Dec 2025)**, State Street/Galaxy SWEEP (May 2026), **Bhutan/Matrixdock TER sovereign gold token**.

**Negative findings — read carefully:**
- **Franklin Templeton BENJI on Solana is functionally dead.** BENJI's Solana supply is **354.97 tokens ≈ $355** vs Aptos 19,615,341 ($19.6M) and Stellar 474,926,766. **Aptos beats Solana ~55,000× on BENJI.**
- **Parcl** describes real-estate *data*, indices and prediction-market resolution; it "does not create, list, or offer any prediction markets" and does not custody or tokenize real estate. **Not an RWA issuer.**
- **Dinari** is real (dShares, 350+ stocks, 85+ jurisdictions) but does not name supported chains; **Solana support unverified**. "Remora" appears nowhere on its site.
- **Homebase, Credix, Baxus — unverified.** No 2025–26 coverage found; not in DefiLlama's Solana RWA top assets.
- **Hylo** is a CDP/yield stablecoin protocol, **not an RWA issuer**.
- **Zeus / BitGo** — BitGo's $1.2B on Solana is **stablecoin market cap, not RWA**. Zeus Network: unverified.
- **Agora AUSD on Solana, Ripple RLUSD on Solana, SOL Strategies on Opening Bell — all unverified.**

### 8.4 Ecosystem RWA infrastructure — Token-2022 is the most complete native compliance stack of any major chain

Full extension list ([solana-program.com/docs/token-2022/extensions](https://www.solana-program.com/docs/token-2022/extensions)):

- **Transfer Hook** — the key compliance primitive. "During transfer, Token-2022 calls into the program with the accounts specified at a well-defined program-derived address for that mint and program id." The callback runs *after* transfer logic, reflecting end state, and "any extra accounts that the program may require are automatically resolved on-chain." This lets issuers "run custom compliance logic on every transfer, including whitelist or KYC checks" — **without freezing tokens or requiring a proxy layer**. Ondo Global Markets uses exactly this: "Compliance is intended to travel with the asset, using Solana Token Extensions such as Transfer Hooks to enforce eligibility and transfer restrictions" ([solana.com](https://solana.com/news/ondo-global-markets-tokenized-stocks-etfs-solana)).
- **Confidential Transfers** — "the ability to mask token balances and the amounts of token transfers, with auditability from the issuer of the token." Mechanically: amounts are hidden publicly, and the extension supports a **global auditor — an ElGamal public key stored on the mint**; when set, "every confidential transfer must additionally encrypt its amount under the auditor's key, allowing the holder of the corresponding secret key to decrypt all transfer amounts for that mint" ([solana-program.com/docs/confidential-balances](https://www.solana-program.com/docs/confidential-balances)). **Live on mainnet.**
- **Permanent Delegate** — "unlimited delegate privileges… for burning or transferring any amount, enabling use cases like sanctions enforcement." The forced-transfer / clawback primitive transfer agents require.
- **Default Account State** — "forces all new token accounts to start in a frozen state." Native allowlist-by-default.
- **Metadata & Metadata Pointer** — metadata in the mint; pointer designates canonical source "to prevent fraudulent claims."
- **Scaled UI Amount** — adjusts displayed quantities via a multiplier, "useful for **stock splits or dividend distributions** without minting new tokens." Purpose-built for tokenized equities.
- **Pausable**, **Permissioned Burn**, **Transfer Fees**, **Immutable Owner**, **Non-Transferable** (soulbound), **Required Memo on Transfer** ("satisfying banking compliance requirements"), **Interest-Bearing**, **Mint Close Authority**, **Group/Member**.

Solana markets these as "built in collaboration with large institutions" providing "native support for enterprise features — without third party tooling" ([solana.com/solutions/token-extensions](https://solana.com/solutions/token-extensions)).

**Identity/compliance.** **Solana Attestation Service (SAS)** — "the decentralized credential system for Solana," with an Issuer / SAS Program / Holder / Verifier architecture and schemas defining credential structures. "Trusted by Civic, Range, SumSub, and more" ([attest.solana.com](https://attest.solana.com/)). Token-2022 integration is not documented on the landing page — **unverified**. Also **Permissioned Environments** for "KYC-gated, regulated venues." VeryAI raised $10M led by Polychain for a palm-scan identity system on Solana (2026-03-12).

**Oracles.** Pyth (Solana/SVM confirmed; "Pyth Core upgrades on 2026-08-18"); Switchboard (Solana-native, "go-to data provider for Kamino, Jito, MarginFi, Drift… across 10+ blockchains"); Chainlink (xStocks Alliance member); RedStone (powers sACRED).

**Transfer agents — the deepest stack of any non-Ethereum chain.** **Superstate is a registered transfer agent** with "ownership updates happening onchain as tokens move between wallets." **Bullish acquired Equiniti**, "a transfer agent serving nearly 3,000 public companies including more than 30% of the S&P 500."

**Custody.** Anchorage Digital Bank, BitGo, Paxos, Circle all present on-chain. Fireblocks/Copper/Coinbase Custody Solana support is standard but unverified against a primary source.

### 8.5 Official programs

- **Solana Foundation grants:** milestone-based grants, convertible grants and RFPs. **500+ projects funded, $100M+ total across 6 continents** ([solana.org/grants-funding](https://solana.org/grants-funding)). **No dedicated RWA or institutional grant track is documented** — a notable gap relative to the volume of RWA activity.
- **Project Open (Solana Policy Institute)** — the most substantive regulatory initiative of any chain in this document. Submitted by SPI with **Superstate Inc., Orca Creative, Phantom, Streamex and Lowenstein Sandler LLP**. Proposes an **18-month SEC exemptive pilot** letting a cohort of issuers register and trade equity securities as "Token Shares" on public blockchains, with SEC registration and standard disclosure, mandatory investor education, **SEC-registered transfer agents maintaining ownership records on-chain**, and instantaneous wallet-to-wallet settlement. Unveiled **2025-04-30**; 20+ page legal framework submitted to the SEC's crypto task force **2025-06-18** ([solanapolicyinstitute.org/project-open](https://www.solanapolicyinstitute.org/project-open); [SEC filing PDF](https://www.sec.gov/files/project-open-061725.pdf)). CEO Miller Whitehouse-Levine framed it as creating "internet capital markets." **No evidence of an SEC decision, grant of relief, or pilot launch as of 2026-08-05 — the outcome appears still pending.**
- **SBI Holdings ↔ Solana Foundation** — announced **2026-07-13**. The Solana Foundation is joining SBI R3 Japan, to be **renamed SBI Solana Global**, with Sumitomo Mitsui Financial Group also a shareholder. Scope covers the **JPYSC yen-pegged stablecoin plus tokenization of corporate bonds, commercial paper, investment funds and real estate**.
- Solana Foundation CPO Vibhu Norby at Consensus Miami 2026: RWAs on Solana "have grown roughly 1,000% since early last year."

### 8.6 What Solana pitches

From [solana.com/solutions/real-world-assets](https://solana.com/solutions/real-world-assets) (the page cites $6.3B tokenized value indexed / 2,590 assets / $207M 24h RWA volume — **note the $6.3B conflicts with rwa.xyz's $3.81B; Solana's page appears to use a broader definition**):

- "24/7 market access" with "tokenized treasuries, ETFs, metals, and stocks" live
- "**Transfer hooks enforce allowlists and per-wallet eligibility**"
- Token Extensions: "transfer hooks, permanent delegate, and default account state"
- Permissioned Environments for "**KYC-gated, regulated venues**"
- Confidential transfers for "**encrypted balances and amounts**"
- Named on-page: Franklin Templeton, BlackRock, Apollo, Hamilton Lane, Brevan Howard, WisdomTree, Ondo; infrastructure Jupiter, Kamino, Raydium, Loopscale, xStocks

Citigroup piloted tokenized Bill of Exchange settlement on Solana in February 2026, citing "low transaction fees and rapid processing speed."

### 8.7 Institutional timeline

Jul 2024 Hamilton Lane SCOPE · Jan 2025 Apollo/Securitize ACRED · Feb 2025 Franklin Templeton BENJI · Mar 2025 BlackRock BUIDL · May 2025 VanEck VBILL · Jun 2025 (30th) Backed xStocks + Kraken + Bybit · Sep 2025 Galaxy GLXY via Superstate · Oct 2025 Circle USYC · Nov 2025 Figure YLDS · Dec 2025 J.P. Morgan–Galaxy $50M commercial paper; R3 Corda announcement · Jan 2026 Ondo Global Markets (21st); WisdomTree full suite (28th) · Feb 2026 Citigroup Bill of Exchange pilot; Matrixdock XAUm (9th) · May 2026 State Street/Galaxy SWEEP; Orca permissioned pools + Streamex GLDY (27th) · Jun 2026 Baillie Gifford BAGEY; Backpack SPCX; Allfunds (23rd) · Jul 2026 Securitize SECZ NYSE + onchain (2nd); Spiko/Amundi SAFO (2nd); SurancePlus $7.1M (7th); SBI Solana Global (13th).

### 8.8 What is conspicuously missing on Solana

1. **Tokenized real estate: zero.** The [real-estate category](https://app.rwa.xyz/real-estate) ($202.49M, 105 assets, 11 countries) has **no Solana presence at all**. Polygon, Base, Stellar, Hedera and XRPL own this category.
2. **The regulatory ask is still unanswered.** Project Open was filed with the SEC in June 2025 with **no evidence of relief 14 months later**. Every tokenized equity on Solana today is either offshore (xStocks/Backed, Jersey), economic-exposure-only (Ondo GM holders "receive economic exposure rather than shareholder rights"), or a bespoke single-issuer structure (GLXY, SECZ).
3. **Franklin Templeton BENJI is present in name only** ($355 of supply). Solana is not winning the incumbent-MMF category the way it is winning equities.
4. **PAXG and XAUT are absent.** The two dominant tokenized-gold products (~$4.25B combined) are elsewhere. Solana's gold exposure is $6.4M.
5. **Volume concentration risk.** xStocks' monthly transfer volume fell **−73.45%** and its distributed value **−9.18%** over 30 days. The trend is not monotonic.
6. **The $724M Ctrl Alt discrepancy** is unresolved and is ~19% of Solana's reported total.
7. **No dedicated RWA grant program** despite the ecosystem's scale.

### 8.9 Twelve-month trend

| | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| RWA total value | **$482,065,084** | **$3,813,458,335** | **+691%** |
| Rank among chains | #4 | **#3** | ↑1 |
| Share of all RWA | 3.7% | ~10% | ~2.7× |
| RWA asset count | 91 | 2,595 | +2,752% |
| RWA holders | 64,640 | **324,219** | +402% |
| Stablecoin mcap | $10.20B | $16.01B | +56% |

Sources: [archived rwa.xyz networks page, 2025-08-06](http://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks); [archived Solana network page, 2025-08-24](http://web.archive.org/web/20250824161747/https://app.rwa.xyz/networks/solana); current [app.rwa.xyz/networks](https://app.rwa.xyz/networks).

**Waypoints:** Jan 2026 ~$873M–$1B (three published January figures conflict; the ~$873M–$1B range is better supported) → Q1 2026 $1.66–2.01B → May 2026 ATH $2.8B → early July 2026 ATH **$3.62B**, +27.92% in 30 days, **$967M net inflows in 30 days — the highest of any chain, while Ethereum saw $202M net outflows** ([SolanaFloor](https://solanafloor.com/news/solanas-rwa-market-hits-record-3-62-b)) → mid-July 2026 300K+ holders, **#1 of all chains by holder count** → 2026-08-05 $3.81B.

**Solana is the single most important share gainer of the last twelve months alongside BNB Chain, and it is the only chain winning on distribution, trading volume and DeFi utilization simultaneously.**

---

## 9. Aptos

### 9.1 Total RWA value

- **$639,892,755** total — but the composition is the story: **distributed $69,653,494 (10.9%) vs represented $570,239,261 (89.1%)**. Rank **#17**. 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- **DefiLlama disagrees sharply: $42.33m active mcap, DeFi active TVL $0** ([defillama.com/rwa/chain/aptos](https://defillama.com/rwa/chain/aptos)), tracking only three assets: Apollo ACRED $18.36m, BlackRock BUIDL $16.15m, Ondo USDY $7.82m.
- **Reconciling:** DefiLlama's $42.33m ≈ rwa.xyz's $69.65m distributed; rwa.xyz's extra **$570.24m represented is entirely PACT**. **The honest reading: Aptos has roughly $42–70M of actually-circulating tokenized assets, plus a ~$570M claim on an off-chain emerging-market micro-loan book. Quoting "$640M" without that split is misleading.**
- Network page: **14 RWAs, 10 RWA holders**, **30-day RWA transfer volume $15.76M, down 94%**, stablecoin mcap $1.32B (793.84K holders, −14.18%) — [app.rwa.xyz/networks/aptos](https://app.rwa.xyz/networks/aptos)

Platform league table (mixes stablecoins): Tether $1.1B, Circle $241.1M, Securitize $34.5M (2), Franklin Templeton BENJI $19.6M, BitGo $16.5M, Ondo $7.8M, KAIO $7.7M (3), LayerZero Aptos Bridge $4.7M, Portal $459.1K, BDACS $20.1K. **Stripping stablecoins leaves roughly $70M of genuine RWA.**

**By asset class:** Treasuries/MMFs ≈ **$43.6M** (BUIDL $16.15M + BENJI $19.6M + USDY $7.81M). Private credit: Apollo ACRED $18.36M distributed + **PACT $570.24M represented across 7 RWAs**. Alternative funds: KAIO $7.7M. **Tokenized equities: ZERO. Commodities: ZERO. Real estate: ZERO.**

**PACT** is the single most important Aptos RWA entity and almost nobody counts it correctly: "a consortium of regulated financial institutions and service providers dedicated to bridging **micro-lending origination in emerging markets** with capital access in developed markets." **$570.24M on Aptos, 7 RWAs, −0.06% over 30 days** ([app.rwa.xyz/platforms/pact](https://app.rwa.xyz/platforms/pact)). Entirely represented value — the underlying loan book, not circulating tokens.

### 9.2 What is deployed

**Confirmed:** Ondo USDY ($7.81M). BlackRock BUIDL via Securitize ($16.15M). **Franklin Templeton BENJI — $19,615,341, Aptos is BENJI's #7 network and ~55,000× larger than BENJI on Solana. This is Aptos's one genuine win over Solana.** Apollo ACRED ($18.36M, launched Jan 2025). Securitize on Aptos (2 assets, $34.5M; **Aptos is Securitize's #9 of 10 networks**). PACT ($570.24M represented). KAIO/Libre feeders ($7.7M / 3 assets). BDACS ($20.1K — real but de minimis).

- **Archax integration** — announced **2026-03-19**. Archax is "the first FCA-regulated digital securities exchange, broker, and custodian." CEO Graham Rodford: *"Every security that Archax has access to — over 100 funds, every equity, every debt that Archax can custody — we can now bring to Aptos."* First asset: **MembersCap Tokenized Global Reinsurance Income Fund**, listed on the LSE's Digital Market Infrastructure. **The Aptos Foundation is itself a general partner in that fund** ([Aptos Labs Medium](https://aptoslabs.medium.com/from-money-markets-to-a-30-trillion-dollar-migration-by-2030-53754f8e6979)).
- **tZERO** — **2026-05-12**, added Aptos as its **preferred execution layer** for tokenized assets, connecting to tZERO's ATS and institutional custody ([Crowdfund Insider](https://www.crowdfundinsider.com/2026/05/278725-tzero-adds-aptos-in-boost-for-tokenization/)).
- **Chainlink CCIP** — live on Aptos **2025-09-09**; Aave's GHO natively available as a Cross-Chain Token.
- **HKMA Project e-HKD+ Phase 2** — Aptos participated with **BCG and Hang Seng Bank**, and was "the only company focused on public blockchain development" selected. Results: "sub-second settlement, low transaction costs, embedded controls, and confidentiality protections — without sacrificing interoperability" ([Aptos Labs Medium, 2026-02-09](https://medium.com/aptoslabs/the-end-of-the-long-proof-of-concept-with-hkma-bcg-09619fa1356a)).

**Corrections:** **Bitwise on Aptos is unverified and probably a misattribution** — Bitwise's tokenized-fund entry was taking over Superstate's USCC, an Ethereum/Solana product. **Echelon, Thala, Amnis and Aries are NOT RWA protocols** — they are Aptos-native DeFi and should not appear in an RWA inventory. **"Aptos Ascend"** — announced April 2024 with Microsoft (Azure + Azure OpenAI), Brevan Howard, SK Telecom and BCG, offering "a permissioned network and Digital Asset Controls" — **no 2025 or 2026 follow-through coverage found. It appears to have gone quiet.**

### 9.3 Ecosystem RWA infrastructure

**Move Fungible Asset (FA) standard** ([aptos.dev/build/smart-contracts/fungible-asset](https://aptos.dev/build/smart-contracts/fungible-asset)):
- Two Move Objects: **Metadata Object** (`Object<Metadata>`) and **FungibleStore Object** (`Object<FungibleStore>`). Rationale: "Move Objects are more customizable and extensible via smart contract" than the legacy coin module.
- Three capability refs, all of which **must be generated at object creation** ("that is the only time you can generate an Object's `ConstructorRef`"): **MintRef**, **TransferRef**, **BurnRef**.
- **Account freezing:** `fungible_asset::set_frozen_flag()` via TransferRef restricts an account's transfers while letting authorized actors bypass the freeze — the core compliance lever.
- **Dispatchable Fungible Assets** = Aptos's answer to transfer hooks: issuers register custom deposit/withdraw hook functions that the framework invokes instead of default behaviour, enabling "customized access control." Constraint: hooks must use `with_ref` APIs only; calling standard `deposit`/`withdraw` inside a hook causes reentrancy errors.
- **Digital Asset (DA) standard** exists for non-fungibles — cited but not independently verified.

**Oracles:** Pyth confirmed; Chainlink CCIP live since 2025-09-09; Switchboard unverified for Aptos. **Custody:** BDACS, Archax (FCA-regulated custodian), tZERO institutional custody, BitGo. **Transfer agents:** Securitize acts as transfer agent for BUIDL/ACRED; no Aptos-specific transfer-agent infrastructure found.

### 9.4 Official programs

- **Aptos Foundation has distributed over $150 million in grants** (figure from the tZERO release). **A dedicated RWA grant track is unverified.**
- **Aptos Ascend** — April 2024; no visible 2025–2026 activity.
- **Aptos Foundation as fund GP** — a genuinely unusual move: the Foundation is a **general partner in the MembersCap reinsurance fund** it helped bring onchain.
- **HKMA e-HKD+ Phase 2** participation. Flipster ↔ Aptos Foundation stablecoin partnership (2025-06-20).

**Source caveat:** `aptosfoundation.org` and `aptosnetwork.com` are behind a **Vercel Security Checkpoint returning HTTP 429** to every request, via both WebFetch and Jina, across many attempts. **Aptos's own official RWA, institutional and grants pages could not be read.** Everything above comes from Aptos Labs' Medium, partner press releases and third-party data. This is a coverage gap, not evidence of absence.

### 9.5 What Aptos pitches

- Aptos Labs Head of Structured Finance Ryan Zega: *"We're looking to expand the set of RWAs that are accessible via Aptos… We're going to be doing similar types of partnerships globally in different asset classes where there is this need to be nimble, but still address the broader capital markets."*
- Regulatory posture is the loudest pitch: **the only phase-two L1 working with the HKMA on e-HKD+**, delivering "sub-second settlement, low transaction costs, embedded controls, and confidentiality protections."
- Archax's Rodford on why the chain mattered: *"The chain needs to be capable of dealing with fast transactions, needs to be an institutional network and understand the power of securities and not just one aimed at crypto."*
- Aptos Labs cites its own investor research: **97% of investors interested in tokenized fund features; 61% would double allocations if available; 95% willing to adopt regulated digital money.**
- Move safety / Block-STM / formal verification: **unverified against a primary Aptos source** — the `aptos.dev` pages fetched contained **no quantitative TPS, finality, fee or formal-verification claims**. Aptos's own docs are notably quieter on performance marketing than Solana's or Sui's.

### 9.6 What is conspicuously missing on Aptos

1. **Ten RWA holders.** Not ten thousand — **ten**. Solana has 324,219. **This single number reframes every "Aptos is an RWA leader" claim.**
2. **RWA DeFi utilization is exactly $0.** None of Aptos's tokenized assets are used as collateral, in vaults, or in lending. Compare Solana's $479.59M. Archax's Rodford named this as the industry's core failure: *"If you haven't got that kind of velocity, it's a sign that there's probably not much utility there."*
3. **30-day RWA transfer volume collapsed 94%** to $15.76M. Solana did $3.26B.
4. **Zero tokenized equities, zero commodities, zero real estate.** Treasuries + private credit only.
5. **89% of the headline number is represented, not circulating** — a single micro-lending consortium (PACT), flat over 30 days.
6. **Aptos Ascend appears dormant** — a flagship April 2024 institutional platform with Microsoft and SK Telecom, no traceable follow-through.
7. **Official web properties are unreachable behind aggressive rate limiting**, itself a poor signal for an ecosystem courting institutional issuers.

### 9.7 Twelve-month trend — Aptos went backwards

| | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| RWA total value | **$720,855,469** | **$639,892,755** | **−11.2%** |
| Rank among chains | **#3** | **#17** | **−14 places** |
| Share of all RWA | 5.5% | ~1.7% | −69% |
| RWA asset count | 14 | 14 | **0** |
| RWA holders | 2,434 | **10** | **−99.6%** |
| Stablecoin mcap | $1.224B | $1.32B / $1.159B | ~flat |

Sources: [archived rwa.xyz networks page, 2025-08-06](http://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks); [archived Aptos network page, 2025-08-07](http://web.archive.org/web/20250807012042/https://app.rwa.xyz/networks/aptos).

**In August 2025 Aptos was #3 and ahead of Solana ($720.9M vs $482.1M). Twelve months later Solana is 6.0× larger and Aptos has fallen to #17.** Corroborating contemporary coverage: *"Aptos (APT) overtakes Solana and Stellar in real-world assets with $719M TVL"* (2025-08-05).

**Aptos's own peak claim: $1.2 billion RWA TVL in late 2025 / early 2026**, cited by Aptos Labs and repeated by the tZERO release in May 2026. **Against today's $639.9M, that is a ~47% drawdown from peak — and the May 2026 tZERO release was still quoting $1.2B well after it had ceased to be current. Treat vendor-quoted Aptos RWA figures with caution.** Aptos's stablecoin market cap "tripled in 2025 to $1.8 billion" per Aptos Labs — but rwa.xyz now shows $1.32B and DefiLlama $1.159B, so stablecoins on Aptos have also contracted ~30% from that peak.

---

## 10. Sui

**Short version: on the standard measures, Sui's RWA presence is a single asset. The honest answer is "very little," and here is the proof.**

### 10.1 Total RWA value

- **$14,328,080**, all distributed, $0 represented. Rank **#27**. **Down 37.56% over 30 days.** 2026-08-05 — [app.rwa.xyz/networks](https://app.rwa.xyz/networks)
- **DefiLlama independently confirms $14.34m and lists exactly ONE asset** ([defillama.com/rwa/chain/sui](https://defillama.com/rwa/chain/sui)): Ondo USDY, $14.34m active mcap, $3.03m DeFi TVL, **21.09% DeFi utilization**.
- rwa.xyz agrees on the platform: **Ondo, 1 RWA, $14.3M — 100% market share of Sui RWAs.** rwa.xyz says "RWA count 4"; the extra three carry no value.
- **Context:** $14.33M is **0.38% of Solana's RWA value** and **0.083% of Ethereum's**.
- **By asset class:** Treasuries/MMF $14.34M (100%). Private credit $0. Equities $0. Commodities $0. Real estate $0. Funds $0.
- **One genuinely positive signal:** Sui's single RWA has **21.09% DeFi utilization** — a higher utilization rate than most of Solana's assets and infinitely better than Aptos's 0%. **Sui's problem is supply, not plumbing.**
- **Fair-comparison note:** rwa.xyz reports Sui stablecoin market cap as **$0.00 with 0 holders — this is a data gap in rwa.xyz, not reality.** DefiLlama shows **$436,379,469**, and Sui reports **$1 trillion in cumulative stablecoin transfer volume since August 2025** ([AOL/Sui, 2026-05-20](https://www.aol.com/articles/sui-launches-gasless-stablecoin-transfers-210000000.html)). **Sui's stablecoin business is real and material; its RWA business is not.**

### 10.2 What is deployed

**Confirmed:** Ondo USDY ($14.34M, Sui is Ondo's #9 of 10 networks). Agora AUSD (stablecoin, not RWA). **Fireblocks** integrated Sui's gasless stablecoin transfers ahead of the 2026-05-20 rollout. **Sygnum** launched regulated SUI custody. **DeepBook** — "Sui's native liquidity layer, providing a central limit order book for spot trading, margin trading, and prediction markets" — real, and the natural venue for RWA trading, but currently has no RWAs to trade. **Confidential Transfers** public beta on **Devnet** as of 2026-06-08. **Nautilus** (TEE verifiable offchain compute), **Seal**, **Walrus**, **zkLogin**, **SuiNS**, **Mysticeti**, **Hashi** (Bitcoin collateralization, testnet 2026-07-22, with Cumberland, Fluid and SwissBorg joining an institutional coalition 2026-06-23). **Remi** — "compliance-native interbank clearing and settlement network" built on Sui (2026-06-16). **Merkle Science** — a design partner for confidential transfers.

**Announced but not visible in the data — the critical section:**
- **Figure YLDS on Sui** — announced **2025-10-14**: "Figure Certificate Company will deploy YLDS natively on the Sui blockchain to support DeepBook's margin trading infrastructure." Mike Cagney: *"Issuing YLDS on Sui represents the beginning of a broader initiative to deploy SEC-compliant, yield-bearing security tokens across multiple blockchain networks."* **Sui's own institutional page still lists Figure/YLDS as a partner today. But YLDS does not appear on Sui in either rwa.xyz or DefiLlama — and Figure's own rwa.xyz platform page shows networks Provenance and Stellar only, no Sui** ([Figure platform](https://app.rwa.xyz/platforms/figure)). **Ten months after announcement, either it never shipped at scale or it has since gone to zero.** By contrast Figure's Solana YLDS deployment (Nov 2025, one month later) grew into Hastra PRIME at $178.3M.
- **Matrixdock XAUm on Sui** — Sui's institutional page names MatrixDock/XAUm as an asset issuer. **But Matrixdock's own rwa.xyz platform page lists only Ethereum, BNB Chain, Solana and Plume — no Sui**, and Matrixdock's 2026 expansion press releases cover **Solana (2026-02-09)** and **Stellar (2026-06-24)**, never Sui. **XAUm on Sui is unverified and contradicted by the issuer's own network list.**

**Not present:** **Backed xStocks** (its 10 networks do not include Sui). **Ondo OUSG** (XRPL, Ethereum, Solana, Polygon only). **Franklin Templeton** — sui.io names it as a partner, **but BENJI's network list contains no Sui**; the partnership may be non-RWA. **BlackRock BUIDL** — not present. **Securitize** — not present. **Tokenized real estate** — none. **"Sudo"** — unverified. **Ika** — could not be verified ([ika.xyz](https://www.ika.xyz/) returned HTTP 522 on every attempt). **Alibaba Cloud ↔ Sui — unverified; no coverage found. Do not repeat this claim without a source.**

**Sui institutional vehicles that are NOT RWA:** Mill City Ventures (Nasdaq-listed SUI treasury), Grayscale SUI Trust, 21Shares ETF, Canary Capital ETF filing. **Four SUI ETPs launched in 2026.** These are products tracking SUI, not RWAs on Sui — a distinction Sui's own marketing blurs.

### 10.3 Ecosystem RWA infrastructure

Sui's compliance primitives are genuinely well-designed — arguably the most coherent of the three Move/high-throughput chains on paper. **The problem is nobody is using them for RWAs.**

From [docs.sui.io/standards](https://docs.sui.io/standards):
- **Permissioned Asset Standard (PAS)** — "Enforces restricted asset movement on Sui through **Accounts, Policies, and programmable approval logic**." Sui's direct analogue to Token-2022 transfer hooks, explicitly built for regulated assets. (The detail page `docs.sui.io/standards/permissioned-asset-standard` returned 404 and the sitemap returned no `/standards/` URLs — **deeper mechanics unverified**.)
- **Closed-Loop Token** (`sui::token`) — lets developers "limit the applications that can use the token and set up custom policies for transfers, spends, and conversions." Key ability difference: Coin has `key + store` (wrappable, publicly transferable); **Token has only `key`, so it "can only be owned by an account and can't be stored in an application."** Protected actions (transfer, conversion, spending) are "**disabled by default** but you can enable them in a `TokenPolicy`," resolved through an `ActionRequest`. Rules are "custom programmable restrictions… for any request authorization or validation logic." **Allowlist/denylist are not built in — they must be implemented as custom rules** ([docs.sui.io/standards/closed-loop-token](https://docs.sui.io/standards/closed-loop-token)).
- **Regulated coins** — `coin::create_regulated_currency_v2` returns a **`DenyCapV2`**. Restricted addresses live in a system-created **`DenyList` shared object at `0x403`**; `coin::deny_list_v2_add` / `_remove` manage them, and "any address on the list for your coin cannot use the coin as an input to transactions **starting immediately** upon being added." **Global pause**: with `allow_global_pause` set, `coin::deny_list_v2_enable_global_pause` lets the DenyCapV2 bearer "pause coin activity indefinitely" ([docs.sui.io/standards/coin](https://docs.sui.io/standards/coin)). The docs name no specific issuers using it.
- Also: Currency Standard, Kiosk, **Payment Kit Standard**, Display, DeepBook.

**Privacy:** Confidential transfers — "balances and transfer amounts can be kept confidential onchain, while **senders, receivers, and auditability remain visible and enforceable**." Role separation: issuers set access policies, analytics providers support compliance, applications get no automatic privileged access. Issuers "hold the view key," "approve access when appropriate," and "can freeze assets when necessary." Regulators access data via "scoped, authorized, and auditable processes." **Devnet public beta as of 2026-06-08** ([sui.io/blog/confidential-transfers-public-beta](https://www.sui.io/blog/confidential-transfers-public-beta)). **Solana's equivalent is live on mainnet Token-2022; Sui's is on Devnet — Sui is roughly a generation behind here.**

**Oracles:** Pyth confirmed. Switchboard and Chainlink on Sui: unverified. **Custody:** Fireblocks, Sygnum confirmed. **Transfer agents: none found on Sui. This is a structural blocker for registered US securities** — precisely the capability Solana has via Superstate and Equiniti/Bullish.

### 10.4 Official programs

Sui Foundation explicitly de-emphasises grants: it describes "connecting serious founders with meaningful, long-term support — **not grants**" ([sui.io/programs-funding](https://www.sui.io/programs-funding)). Programs: **Hydropower Accelerator** (mentorship + capital, no upfront equity); **Academic Research Awards** ($25,000 per award); **Direct Investment from Sui Foundation**; **Requests for Proposals**.

**There is no RWA-specific track, no RWA accelerator, and no disclosed aggregate funding figure.** Compare Solana Foundation $100M+/500+ projects and Aptos Foundation $150M+.

### 10.5 What Sui pitches

From [sui.io/institutions-capital-markets](https://www.sui.io/institutions-capital-markets) — the page contains **no TPS, finality-time or fee numbers at all**:
- "**Parallel processing and object-centric design ensure limitless throughput and predictable low fees.**"
- "**Enable instant, risk-free settlement where assets and payments move together, reducing exposure and capital requirements.**"
- "**Strongly typed smart contracts enforce asset safety in code, preventing vulnerabilities and ensuring institutional-grade security.**"
- Programmable Transaction Blocks: "Execute complex financial agreements atomically with **over 1,024 instructions**."

Site-wide TVL figure shown on [sui.io](https://www.sui.io/): **$380,000,000**. On privacy: *"Every balance, every transfer, and every amount is publicly visible by anyone… Competitors can see what you pay a supplier compared to what they pay, renegotiate contracts, or use that information to gain a competitive advantage"* ([sui.io/blog, 2026-07-28](https://www.sui.io/blog/rethinking-privacy-for-institutional-finance)).

**Gasless stablecoin transfers** (2026-05-20) are Sui's strongest concrete institutional pitch — protocol-level zero-fee P2P stablecoin transfers with no SUI needed for gas, stressed as "**not a subsidy, sponsorship program, or temporary promotional initiative**" but a structural change.

### 10.6 What is conspicuously missing on Sui

1. **Everything except one Ondo product.** One issuer, one asset, $14.34M.
2. **Zero RWA holders reported** by rwa.xyz.
3. **Zero 30-day RWA transfer volume.** The asset exists; it does not move.
4. **Announced ≠ shipped.** Figure/YLDS (Oct 2025) and MatrixDock/XAUm are both still advertised on Sui's own institutional page but appear in **neither** rwa.xyz nor DefiLlama, and are contradicted by the issuers' own network lists. **This is the most important due-diligence finding for Sui.**
5. **No transfer agent.** Structural blocker for registered US securities.
6. **Confidential transfers are on Devnet**, not mainnet.
7. **No RWA grant program and no disclosed ecosystem funding total.**
8. **Sui conflates "institutional" with "RWA" in its marketing.** ETFs on SUI, SUI treasury companies and SUI custody are institutional adoption *of the token*, not tokenization *on the chain*.

### 10.7 Twelve-month trend — Sui shrank

| | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| RWA total value | **$17,699,555** | **$14,328,080** | **−19.0%** |
| Rank among chains | #18 | #27 | −9 places |
| Share of all RWA | 0.1% | ~0.04% | −60% |
| RWA asset count | 1 | 4 (rwa.xyz) / 1 (DefiLlama) | +0 by value |
| RWA holders | not reported | 0 | — |
| Platform concentration | Ondo, 100% | Ondo, 100% | unchanged |

Sources: [archived rwa.xyz networks page, 2025-08-06](http://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks); [archived Sui network page, 2025-08-24](http://web.archive.org/web/20250824102432/https://app.rwa.xyz/networks/sui).

**Sui's RWA profile is identical in structure to a year ago — one Ondo product, zero holders — only ~19% smaller. Nothing landed in twelve months, including the Figure/YLDS deployment announced in October 2025.** The recent −37.56% in 30 days appears to be a **redistribution of USDY away from Sui** (USDY's *global* value moved only −0.24% over the same window, and USDY launched on BNB Chain on 2026-08-04), not a shrinking USDY. Exact cause unverified.
---

## 11. Injective

*Flagged in the brief as one of two chains positioning hardest on RWA. Treated in depth. The findings do not match the positioning.*

### 11.1 The single most important finding

**rwa.xyz tracks Injective and reports literally zero tokenized RWA on it.** [app.rwa.xyz/networks/injective](https://app.rwa.xyz/networks/injective), as of 2026-08-05: Distributed Asset Value **$0.00**, Represented Asset Value **$0.00**, RWA Holders **0**, RWA Count **0**, RWA 30D Transfer Volume **$0.00**, Stablecoin Market Cap $0.00, "No Results Found." Injective does not appear in the ranked 38-network table at [app.rwa.xyz/networks](https://app.rwa.xyz/networks). Archive check: the [2025-08-06 snapshot](https://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks) contains **zero** occurrences of "Injective" (vs 15 of "Plume") — **it has never been ranked.**

**This was verified independently on-chain.** Querying Injective's own LCD (`https://sentry.lcd.injective.network/cosmos/bank/v1beta1/supply/by_denom`) for every tokenized-RWA denom with a live Helix market:

| Asset | Issuer | On-chain supply on Injective | Approx. USD |
|---|---|---|---|
| **USDY** (`ibc/93EAE5F9…8A9`) | Ondo | **523.90** | **~$598** |
| **wUSDM** (`peggy0x57F5E098…`) | Mountain | 471.68 | ~$472 |
| **wUSDL** (`peggy0x7751E2F4…`) | Paxos Lift Dollar | 16,915.97 | ~$17K |
| **USD1** (`peggy0x8d0D000E…`) | World Liberty Financial | 42.76 | ~$43 |
| AUSD (`factory/inj1n636…/ausd`) | Agora | 4,200,327.81 | ~$4.2M (**being wound down**) |
| USDT (peggy) | Tether | 5,223,105.95 | ~$5.2M |

**DefiLlama independently computes Injective's "RWA Active Mcap" as $598** — exactly 523.90 USDY × $1.1408. Two independent sources converge on the same number. **The total value of real, custodied, tokenized RWA on Injective is roughly six hundred dollars.**

Meanwhile Injective's own marketing page says: *"Over $11 billion in assets have been issued on Injective"* ([injective.com/solutions/tokenization](https://injective.com/solutions/tokenization)). That is cumulative notional/issuance, not assets held. **Gap flagged: $11,000,000,000 claimed vs $598 measurable.**

Context figures: DefiLlama chain TVL **$9.55M**; chain fees 24h **$9,810**; DEX volume 24h $278,004; stablecoins on chain $15.13M; INJ **$4.82**, market cap **$482.3M** (CoinGecko rank #101), **−90.8% from ATH** ($52.62, 2024-03-14), **−64.1% over one year**. Chain TVL Aug 2025 → Aug 2026: **$23.67M → $9.47M (−60%)**.

### 11.2 The RWA module — what it actually is

Injective markets an "RWA module." In the Cosmos SDK app it is the **`permissions` module**, tightly coupled to `tokenfactory`. Docs: [docs.injective.network/developers-native/injective/permissions/01_concepts](https://docs.injective.network/developers-native/injective/permissions/01_concepts).

Verbatim: *"The `Permissions` module enables the creation of permissioned assets through an RBAC (Role-Based Access Control) system. The module serves as a primitive to launch any asset requiring varying levels of permissions such as stablecoins…, tokenized Treasuries, and other RWAs."*

**Mechanism, precisely — this is a genuinely well-designed compliance primitive and worth understanding in full:**
- **Order of operations:** create a `TokenFactory` denom first, then create a `Permissions` **namespace** for that denom. The namespace creator must be the `TokenFactory` admin. One namespace per denom. The TokenFactory admin must NOT be set to the null address or the namespace breaks.
- **Namespace contains:** Denom, Actions, Roles, Role Managers, Role Actors, Policy Statuses, Policy Managers, Wasm Contract Hook.
- **Actions (bitmask integers):** `MINT`=1, `RECEIVE`=2, `BURN`=4, `SEND`=8, **`SUPER_BURN`=16 (burn from anyone else's wallet)**, `MODIFY_POLICY_MANAGERS`=134217728, `MODIFY_CONTRACT_HOOK`=268435456, `MODIFY_ROLE_PERMISSIONS`=536870912, `MODIFY_ROLE_MANAGERS`=1073741824. A role's permission set is the base-10 sum (e.g. 14 = receive+burn+send).
- **`EVERYONE` role** is mandatory at creation and applies to any address with no other role; it may only hold SEND/RECEIVE/BURN. **Blacklist role** = any role with zero permitted actions; it supersedes all other roles and is reversible.
- **Policy statuses:** each action has `IsDisabled` and `IsSealed` booleans. Sealing a user action makes it permanent; sealing a *management* action permanently disables it.
- **Wasm contract hook** fires on receive, passing `fromAddr, toAddr, action, amount` — the extensibility point for jurisdiction/KYC logic.
- **Messages:** `MsgCreateNamespace`, `MsgUpdateNamespace`, `MsgUpdateActorRoles`, `MsgClaimVoucher`. The voucher mechanism holds funds in a module account when a module-originated transfer fails for lack of `RECEIVE` permission; EOA→EOA transfers just revert.
- **Governance** cannot edit a namespace by default — the gov module address must be explicitly granted roles.
- **EVM extension:** permissioned MultiVM Token Standard (MTS) tokens implement `IPermissionsHook.isTransferRestricted(from, to, amount)` from [PermissionsHook.sol](https://github.com/InjectiveLabs/solidity-contracts/blob/master/src/PermissionsHook.sol); the namespace JSON then uses `"denom": "erc20:0x…"` + `"evm_hook": "0x…"` ([permissioned-multivm-token](https://docs.injective.network/developers-evm/permissioned-multivm-token)).

**Market-level authorization** lives in the `exchange` module: spot and derivative market structs carry an `Admin` field, and `AtomicMarketOrderAccessLevel` gates atomic market orders (`Nobody` / `BeginBlockerSmartContractsOnly` / `SmartContractsOnly` / `Everyone`).

**Who can create RWA classes:** anyone. TokenFactory denom creation and namespace creation are permissionless at the protocol level; **the *asset* is permissioned, not the *right to issue*.**

### 11.3 iAssets — Injective's own docs say they are synthetic

This is the crux of the "is it real RWA?" question, and Injective answers it in its own documentation. From [docs.injective.network/defi/trading/derivatives-iassets](https://docs.injective.network/defi/trading/derivatives-iassets):

> *"iAssets **do not require pre-funding or wrapping of the underlying asset**. Instead, they exist **purely as synthetic derivatives**, powered by Injective's on-chain perpetual futures engine and decentralized oracle infrastructure."*
> *"Margin is posted in USDT (or other supported stablecoins) … Positions are **USDT-settled, not physically delivered**."*

Leverage: ~25× equities, 50× commodities, 100× FX. Whitepaper: [injective.com/iAssets_Paper.pdf](https://injective.com/iAssets_Paper.pdf).

**Price feeds:** 24/5 equity pricing is built by **SEDA** aggregating four **Pyth** session feeds (pre-market / regular / after-hours / overnight) into one stream refreshed ~every 2s ([24-5-equity-feeds](https://docs.injective.network/defi/trading/24-5-equity-feeds)).

**Live market census (Injective indexer, 2026-08-05):**
- **285 active derivative markets**, all USDC-quoted. ~110 are equity perps (AAPL, AMZN, ASML, AVGO, BABA, BLK, BX, COIN, COST, CRCL, CRM, GLXY, GS, HOOD, JPM, KKR, LLY, META, MSFT, MSTR, NFLX, NVDA, ORCL, PLTR, TSLA, TSM, UBER, V, WMT …), **11 FX pairs**, **8 commodities** (XAU, XAG, XPD, XPT, WTI, BRENT, XAUT, PAXG), indices (SPX, TRADFI, TTI), and pre-IPO names **SPCX** (SpaceX), **GRAM**, **PSKY**, **TEM**, **STRC**.
- Oracle types: equities → `sedafast`; FX/commodities/indices → `pythpro`; XRP → `chainlinkdatastreams`.
- **127 active spot markets — and essentially none of them are tokenized RWAs.** The complete RWA-adjacent spot list is USDY/USDT, wUSDM/USDT, wUSDL/USDT, AUSD/USDC, USD1/USDT, USDi/USDT. **There is not one spot market for a tokenized stock, treasury fund, or credit fund on Helix.**
- **114 paused markets**, where the marketing history is buried: `OPENAI/USDT PERP`, `SPACEX/USDT PERP`, `ANTHROPIC/USDT PERP`, **`BUIDL/USDT PERP`**, `H100/USDT PERP`, `2024ELECTION PERP`, `PLUME/USDT PERP`, plus all USDT-quoted equity perps. **OpenAI and Anthropic perps are not currently live in any form; only SPCX (SpaceX) is active.**

**Measured iAsset volume (independent 24h census via the public sentry indexer, 2026-08-05 ~03:30 UTC):** **iAsset 24h notional ≈ $6,103,787** — equities (incl. indices, ex pre-IPO) $3,697,761 (60.6%), FX $1,809,333 (29.6%), pre-IPO $277,039 (4.5%), commodities $265,175 (4.3%), indices $54,479 (0.9%). Largest single markets: AAPL $716,541 · USDSEK $610,667 · USDNOK $448,621 · USDHKD $383,013 · TSLA $375,666 · AMZN $320,159 · SPCX $206,453 · META $199,775.

**Two red flags in that data.** (1) Order sizes are token: last NVDA print 0.005 shares (~$1.08), TSLA 0.004 (~$1.30) — machine-quoting, not investor flow. (2) The top three "iAsset" markets by dollar volume are **USDSEK, USDNOK and USDHKD** — exotic FX crosses that printed $1.44M of combined notional on **26 total trades**. Huge notional on single-digit trade counts is characteristic of inventory/wash prints, not organic demand.

**Volume figures conflict badly across sources — all reported:**

| Source | Injective perp volume | Note |
|---|---|---|
| DefiLlama chain page, "Perps Volume 24h" | **$215.17M** (7d $297.1M) | adapter = "Injective Orderbook" |
| DefiLlama, protocol "Helix" perp adapter | **$65,794** 24h, $1.32M 30d | [same page](https://defillama.com/perps/chain/injective) |
| Direct indexer census | **≥$14.4M** 24h all-markets (iAssets $6.10M) | crypto bucket is a floor |
| Injective's own fee take | chain fees 24h **$9,810** | at a ~5bp taker fee this implies ~$20M/day of taker volume, not $215M |

**DefiLlama's $215M/day for Injective is ~15× the measured figure and ~3,300× its own "Helix" adapter for the same chain on the same page. The fee data corroborates the low number. Do not use $215M without a caveat.**

**Cumulative RWA volume — and the flat-line since Nov 2025:**
- **Messari, 2025-09-12** ([report](https://messari.io/report/injective-rwa-perpetual-activity-intensifying)): cumulative RWA perp volume **$1.68B** as of 2025-08-20.
- **Messari, 2025-11-25** ([report](https://messari.io/report/injective-building-the-infrastructure-layer-for-onchain-rwa-derivatives)): **"$6 billion in cumulative RWA perp volume — up 221% in ten weeks."** Messari's own framing: *"Synthetic markets are redefining access to traditional assets."*
- **Injective/CoinGecko, data as of 2026-06-18** ([CoinGecko 2026 Convergence Report](https://www.coingecko.com/learn/injective-2026-convergence-report)): RWA cumulative **$6.8B** (fees $629K, 3.34M trades) out of $34.4B total derivatives since Jan 2025.
- **Implication: RWA perp volume went from $6.0B (Nov 2025) to $6.8B (Jun 2026) — roughly +$0.8B in ~7 months, i.e. ~$3.8M/day, against ~$1B/month at the Oct-2025 peak.** The measured $6.1M today is consistent with the post-peak regime.
- Injective's top RWA markets *cumulative* since Jan 2025 (Injective's own data): EUR perp $490M · GBP $462M · XAG $398M · TTI $392M · XAU $378M · TSLA $334M · AAPL $323M · COIN $317M.

### 11.4 Real deployments — verified

| Deployment | Date | What it actually is |
|---|---|---|
| **Ondo USDY** | live | Bridged via Injective Hub. **523.90 tokens on chain (~$598).** Ondo's own disclaimer on that page: *"Neither Ondo Finance Inc. nor OndoUSDY LLC endorses the Injective Hub or USDY on Injective bridged via the Injective Hub whatsoever"* ([ondo.finance](https://ondo.finance/blog/bridged-usdy-is-now-available-on-injective)) |
| **Agora AUSD** | launched 2024-10-31 | **BEING WOUND DOWN.** From 2026-04-03 no new AUSD minting on Injective, no rewards; 1:1 redemption until **2026-09-28**. Current supply 4,200,328 |
| **Libre Capital** (BlackRock ICS MMF, Brevan Howard, Hamilton Lane SCOPE) | 2025-03-05/06 | Accredited-investor access through Libre's dApp. **Not visible in Injective's bank supply or on rwa.xyz** ([The Block](https://www.theblock.co/post/345029/omnichain-tokenization-libre-institutional-funds-blackrock-nomura-injective)) |
| **BlackRock BUIDL** | Sept 2024 | **A perpetual futures index tracking BUIDL's *supply*** — zero BUIDL custody, zero BlackRock relationship. Enabled by the Stork oracle. `BUIDL/USDT PERP` is now **paused** |
| **Paxos wUSDL** | 2024-10-16 | 16,915.97 tokens (~$17K) |
| **Republic** | 2025-08-21 | Republic Wallet support + launchpad + "Mirror Tokens" tracking SpaceX etc. |
| **Canary Staked INJ ETF** | S-1 2025-07-17, S-1/A 2025-12-17, S-1/A 2026-06-25 | **Not effective, not launched.** Ticker INJS, BitGo custody. EDGAR CIK 2073616, file 333-288721 |
| **21Shares Injective ETF** | S-1 2025-10-20, file 333-290955 | Single filing, no amendments |
| **REX-Osprey INJ** | claimed | **Could not verify in EDGAR** |
| **Bitnomial INJ futures** | 2026-04-15 | CFTC-licensed DCM. Under the SEC's Sept-2025 generic listing standards, first ETP-eligible date = **2026-10-15** |
| **Nivara upgrade (IIP-494)** | 2025-02-18 | RWA oracle support, "modernized RWA module," expanded authorization framework, exchange-module security, bridge security |
| **Native EVM mainnet / MultiVM** | **2025-11-11** | EVM+WASM over one shared state, MultiVM Token Standard, 30–40 launch dApps, fees ~$0.00008 |
| **Native USDC + Circle CCTP V2** | **2026-05-07** | **Circle's first MultiVM USDC issuance.** Cosmos Hub adopted it as reference USDC four days later under a ≥4-year commitment. Genuinely significant ([circle.com](https://www.circle.com/blog/now-available-native-usdc-cctp-on-injective)) |
| **POSCO International + LG CNS** | **2026-07-26/27** | **Pilot.** Live trade receivables from POSCO ($22.2B revenue) tokenized on Injective with AI document review. Newest and most credible institutional item ([CoinDesk](https://www.coindesk.com/business/2026/07/26/south-korea-trading-giant-puts-receivables-onchain-in-tokenization-test-with-lg-cns)) |
| **SEC transfer agent filing** | announced 2026-07-16 | **UNVERIFIABLE — see below** |

**The Pineapple Financial deal — primary source, and it is not what the headline says.** Headline: *"Pineapple Financial Announces the Launch of $100M Injective Digital Asset Treasury Strategy"* (2025-09-02). The **Schedule 13D filed by Injective Foundation** (EDGAR CIK 0002094853, accession 0001493152-26-000376, filed 2026-01-05, [primary_doc.xml](https://www.sec.gov/Archives/edgar/data/2094853/000149315226000376/primary_doc.xml)) shows:
- Injective Foundation bought **9,615,385 subscription receipts at $4.16 each = $40,000,001.60**, paid **in INJ tokens — 2,877,697 INJ**, priced at $13.90 (30-day TWAP as of 2025-08-31).
- Injective Foundation now beneficially owns **9,615,385 common shares = 36.99% of Pineapple Financial.**
- **So the chain's own foundation funded 40% of the "$100M INJ treasury" with its own token, and took a 37% equity stake in the buyer.** At today's $4.82, those 2,877,697 INJ are worth ~$13.9M against $40.0M booked.

**Pineapple's mortgage "tokenization" is a data-migration project, not securities issuance.** Its own press release (2025-12-10) is titled *"…Bringing Real-World Mortgage **Data** On-Chain"*; CoinDesk described it as having "started migrating its loan records onchain." CoinGecko/Injective quantify it as **$1.2B of mortgages, 2,079 loan records**, against a $10B target. **Loan records, not transferable tokens. Nothing tradable, nothing in the bank module.**

**The SEC transfer-agent filing does not appear in EDGAR.** Injective announced on 2026-07-16 that it filed Form TA-1. It could not be found: EDGAR full-text search `forms=TA-1` + "injective" returns **0 hits**; every TA-1 filed 2026-07-01 → 2026-08-05 was checked individually (BNY Mellon Transfer Inc, BNY Mellon International Operations India, MUFG Investor Services US, Atlantic Shareholder Services, ClearTrust LLC, Texture Transfer Services, VStock Transfer, Opacity TA LLC) — none is Injective-affiliated; EDGAR company search returns only Injective Foundation (CIK 0002094853) and Injective Labs Inc. (CIK 0001846036, one Form D in 2021), neither with a TA filing. **Caveat:** the filing could sit under an unrelated subsidiary name, or EDGAR could lag. **But as of 2026-08-05 it is not verifiable — and Plume's equivalent filing is.**

### 11.5 Infrastructure

**Oracle module** ([docs](https://docs.injective.network/developers-native/injective/oracle/index)). Supported oracle types with dedicated state prefixes: **Band** (`0x01`), **Band IBC** (`0x31–0x35`), **Coinbase** (`0x21`), **PriceFeed**, **Provider** (`0x61–0x63`), **Pyth** (`0x71`), **Stork** (`0x81/0x82`). New feeders need a governance grant; privileges are revocable by governance. **There is no native Chainlink oracle type in the module** — Chainlink arrived via the EVM (IIP-619, 2026-02-19, "tightened the Chainlink price-feed integration"); one active market (`XRP/USDC PERP`) uses `chainlinkdatastreams`. June 2026's **Vulcan** upgrade rebuilt the oracle engine, cutting oracle gas ~90% and adding a precompile piping canonical Injective prices into EVM contracts.

**On-chain orderbook as RWA secondary venue.** Protocol-level CLOB with frequent batch auctions in `EndBlocker`, concurrent split-apply-combine matching, MEV-resistant block construction, atomic market orders, and stake-based fee-discount tiers with grantable stake. **Architecturally this is the strongest RWA secondary-market venue design in crypto. It has no tokenized RWA listed on it.**

**Chain stats** (2026-08-05): 1,680,338 addresses · 2,737 assets · 3,017,506,265 total txs · 1,395,706 txs/24h · 143,242 blocks/24h · block height 177,235,110.

**INJ supply discrepancy — flagged.** On-chain bank supply of `inj` is **121,925,375 INJ**, of which **56,989,457 bonded (46.7%)**. CoinGecko and DefiLlama both report circulating = total = **100,000,000**. **Both trackers therefore understate INJ market cap by ~18%: true mcap ≈ $588M, not $482–485M.**

**AI stack:** iAgent SDK (Nov 2024) → **iBuild** no-code AI app platform (2025-11-05) → MCP server for AI perp trading (Feb 2026) → AI Developer Toolkit (Mar 2026) → Injective Agents with verifiable on-chain identity (Apr 2026).

**Institutional validators:** Deutsche Telekom MMS (2025-02-27); Google Cloud (2025-03-26).

### 11.6 Official programs

- **$150M Ecosystem Fund** — announced **2023-01-25**, not 2025 ([TechCrunch](https://techcrunch.com/2023/01/25/injective-launches-150m-ecosystem-fund-to-accelerate-interoperable-infra-and-defi-adoption/)). Backers: Pantera, Kraken Ventures, KuCoin Ventures, Jump Crypto, IDG Capital, Gate Labs, Delphi Labs, Flow Traders. **No public accounting of deployment, and no dedicated RWA grant program.** The only verifiable current incentive is the MultiVM Ecosystem Campaign (Dec 2025–Jan 2026, **5,000 INJ** total — ~$24K).
- **Injective Council**, launched **2025-07-12**: Google Cloud, Deutsche Telekom, BitGo, Republic, Galaxy, NTT Digital, Korea Digital Asset Custody (KDAC).
- **Burn auction → Community BuyBack.** Renamed and moved from weekly-winner to monthly group format in Oct 2025. Lifetime **7.1M+ INJ burned ≈ $36.6M**; current pace **~567,000 INJ/yr**. Recent rounds: #230 (2026-06-10) 39,300 INJ / $203,220 · #229 41,999.83 / $201,031 · #228 50,999.03 / $151,915 · #227 49,000 / $158,367 · #226 54,999.92 / $170,750.
- **IIP-617 "INJ Supply Squeeze"** passed Jan 2026 with 99.96% support — halves issuance, raises burn rate to 8%; a March 2026 vote passed 99.89% to double deflation and burn an additional 6.85M INJ.
- **Revenue:** TTM protocol revenue **$3.41M**, ranked #10 among all L1s.

### 11.7 The pitch, and what is conspicuously missing

**The pitch** ([injective.com/solutions/tokenization](https://injective.com/solutions/tokenization)): day-one utility (issue → trade → margin → lend → hedge on one chain), day-one liquidity from the shared orderbook, private/permissioned pilot environments with **protocol-level KYC and jurisdiction rules**, fully configurable market parameters. **It is a genuinely good pitch and the technical substrate is real.**

**What is missing:**
1. **Any tokenized RWA in custody.** $598. rwa.xyz: $0. No treasury fund, no money-market fund, no credit fund, no tokenized equity actually issued and held on Injective at scale.
2. **A spot market for a single RWA.** 127 spot markets, zero tokenized securities.
3. **A registered transfer agent** — announced but not findable in EDGAR.
4. **A broker-dealer or ATS.** Claimed by neither.
5. **An ETF.** Three filings, zero effective; earliest generic-standards eligibility 2026-10-15.
6. **Retention.** Agora AUSD, its flagship native stablecoin partner, is exiting (redemption window closes 2026-09-28). BUIDL, OpenAI, Anthropic and every USDT-quoted equity perp are paused.
7. **Chain economics.** TVL $9.55M, chain fees $9,810/day, TTM revenue $3.41M. Injective's counter-argument (in its own sponsored report) is that *"volume and revenue, not TVL, are the gauges that fit."*

**Verdict on the core question, with evidence:** Injective's "RWA" is **~100% synthetic USDT/USDC-settled perpetuals on RWA price feeds** — by Injective's own documentation (*"purely as synthetic derivatives… not physically delivered"*), by Messari's characterisation (*"synthetic markets"*), by the paused BUIDL-supply-index perp, by the absence of any RWA spot market, and by a measured $598 of tokenized RWA in the bank module confirmed independently by DefiLlama and rwa.xyz.

### 11.8 Twelve-month trend

| Metric | Aug 2025 | Aug 2026 | Δ |
|---|---|---|---|
| DefiLlama chain TVL | $23.67M | $9.47M | **−60%** |
| INJ price | ~$13.44 | $4.82 | **−64%** |
| Cumulative RWA perp volume | $1.68B (Messari, 2025-08-20) | $6.8B (2026-06-18) | +$5.1B, but **~$5.0B of it landed by Nov 2025** |
| rwa.xyz tracked RWA | not ranked / absent | **$0.00** | unchanged |
| Chain TVL vs all-time high | ATH $71.33M (2024-06-06) | $9.47M | **−87% from ATH** |

Full DefiLlama monthly series: 2025-08 $23.7M · 09 $31.4M · 10 $32.5M · 11 $25.3M · 12 $13.2M · 2026-01 $14.1M · 02 $16.4M · 03 $12.7M · 04 $15.3M · 05 $14.6M · 06 $11.9M · 07 $8.1M · 08-05 $9.47M.

---

## 12. Plume Network

*The other chain positioning hardest on RWA. It has more real substance than Injective — and a bigger gap between claim and delivery.*

### 12.1 What Plume actually is — architecture question answered

**It never migrated off Arbitrum.** Plume's own changelog ([docs.plume.org/plume/more/changelog](https://docs.plume.org/plume/more/changelog)) documents an **ArbOS 51 (Dia) / ArbOS 40 (Callisto)** migration completed on **Plume Mainnet 2026-02-05**, requiring node operators to run `offchainlabs/nitro-node:v3.9.5`. It is an **Arbitrum Nitro chain with Celestia data availability**. RPC `eth_chainId` returns `0x18232` = **98866**. L2Beat has no page at `/scaling/projects/plume` (404).

**Yet rwa.xyz's Plume description, supplied by Plume, says "the first full-stack L1 RWA Chain."** Its docs say "a public, EVM-compatible blockchain." **Flag: Plume markets itself as an L1 while running Arbitrum Nitro + Celestia DA.**

**Mainnet: Plume Genesis launched 2025-06-05** ([plume.org/blog/genesis](https://plume.org/blog/genesis); [CoinDesk](https://www.coindesk.com/tech/2025/06/05/plume-launches-genesis-mainnet-to-bring-real-world-assets-to-defi)).

**Corporate identity** (from [plume.org/media-kit](https://plume.org/media-kit)): operated by **Kimber Labs Inc. (dba Plume Network)**, HQ New York. **Networks listed: "Ethereum, Solana, Plume"** — Plume now presents its own chain as one of three. Leadership: Chris Yin (Co-founder/CEO), Teddy Pornprinya (Co-founder/CBO), **Salman Banaei (General Counsel, ex-SEC/CFTC/Uniswap Labs/Chainalysis/IHS Markit)**. Positioning has shifted from "RWAfi L1" to **"the Institutional Open Finance platform."**

**Product stack:**
- **Plume Arc** — open-source tokenization engine. Announced **2025-01-07** as *"Superapp to Tokenize Over $4B of Plume's committed assets."* Docs still read *"Currently under development… will be made available in Q1 2025"* ([docs.plume.org/plume/arc/overview](https://docs.plume.org/plume/arc/overview)) and [arc.plume.org](https://arc.plume.org/) still says *"Full product coming Q3 2024."* **The $4B committed-assets claim vs. $151M actually on rwa.xyz is the single largest promise/delivery gap on Plume.**
- **Plume Passport** — smart wallet, announced 2025-01-10, live at [plumepassport.app](https://www.plumepassport.app/). But the architecture doc still lists it as **"(coming soon)"** and is stamped *"Last updated 1 year ago."*
- **Plume Nexus** — "data highway," off-chain data pipeline.
- **SkyLink** — cross-chain RWA yield distribution built on **LayerZero**, announced 2024-11-14; **16-network cohort announced 2025-01-24** (Solana, Movement, **Injective**, Omni, Zircuit, Ape Chain, Core, Polyhedra, Gravity by Galxe, Merlin, Xion, Rome, Echelon, D3, Hemi, Memento). TRON added 2025-07-07.
- **Nest / Plume Vaults** — flagship asset-management protocol, developed by Kimber Labs Inc. Rebranded "Meet the New Nest" 2025-11-04. Original vault line was nALPHA/nBASIS/nCREDIT/nINSTO/nTBILL; **the current live vault set is different** (below).

### 12.2 The three-source number problem — every current figure, discrepancies flagged

**Every one of these is a current, sourced "Plume RWA/TVL" number, and they span 33×:**

| Source | Figure | URL |
|---|---|---|
| DefiLlama chain TVL, `Plume Mainnet` | **$6.66M** | [defillama.com/chain/plume-mainnet](https://defillama.com/chain/plume-mainnet) |
| DefiLlama `/chain/Plume` | **$0** — this is the **deprecated** chain (chainId 98865); the live chain is 98866 | [defillama.com/chain/plume](https://defillama.com/chain/plume) |
| DefiLlama "RWA Active Mcap" (Plume Mainnet) | **$77.44M** | same page |
| DefiLlama legacy `/charts` series | **$58.56M** | api.llama.fi/charts/Plume%20Mainnet |
| **Sum of every protocol's `chainTvls["Plume Mainnet"]`** | **$220,810,788** across 38 protocols | api.llama.fi/protocols |
| rwa.xyz, Distributed | **$117,990,605** | [app.rwa.xyz/networks/plume](https://app.rwa.xyz/networks/plume) |
| rwa.xyz, Represented | **$32,993,416** | same |
| rwa.xyz, Total excl. stablecoins | **$150,984,020** | [app.rwa.xyz/networks](https://app.rwa.xyz/networks) |
| **Plume's own vault page**, summed | **≈$127.4M** — but explicitly *"Available on Ethereum, Solana, BNB Chain and Plume"*, i.e. **not all on Plume chain** | [plume.org](https://plume.org/) |

**Flagged discrepancies:**
1. DefiLlama chain TVL ($6.66M) is **33× smaller** than the sum of protocol TVLs attributed to Plume Mainnet ($220.8M). Almost the entire "Plume DeFi TVL" is in categories DefiLlama excludes from headline chain TVL.
2. **Plume's own $127M of vaults is multichain**, so it is not a Plume-chain number at all.
3. The commonly-cited URL `defillama.com/chain/Plume` shows **$0** because it points at the dead chainId-98865 entry. **Anyone citing it gets a wrong number.**

**Plume's biggest marketing claim fails against rwa.xyz's own data.** Press kit: *"Plume is the Institutional Open Finance platform, **serving more than half of all real-world asset holders**."* rwa.xyz right now: **Total RWA Holders 1,589,077; Plume 249,245 = 15.7%.** Solana (325,671), Robinhood (367,028) and BNB Chain (309,680) each have more holders than Plume. A related influencer claim — *"263,000 HOLDERS. MORE THAN ETH AND SOLANA COMBINED"* (Mar 2026) — is also false: Ethereum 221,475 + Solana 325,671 = 547,146 vs Plume 249,245.

**Plume published its own metric-substitution argument.** [plume.org/blog/tvl-is-meaningless](https://plume.org/blog/tvl-is-meaningless) and [part two](https://plume.org/blog/tvl-is-meaningless-part-two), both 2025-08-22, argue TVL is a vanity metric and holders are the real one — **published in the same month its TVL peaked and began falling.**

**The holders metric is itself weak.** Plume: 249,245 holders / $117.99M distributed = **~$473 average per holder**. Ethereum: 221,475 holders / $17.11B = **~$77,250 average**. Plume's holder count is a legacy of airdrop farming, not institutional distribution.

### 12.3 What the TVL chart actually shows — and what caused the cliff

DefiLlama `Plume Mainnet` monthly series: 2025-05 $37.5K · 06 $18.4M · 07 $98.1M · **08 $186.3M** · 09 $237.6M · **ATH $299,311,734 on 2025-10-09** · 11 $236.7M · 12 $154.9M · **2026-01 $20.3M** · 02 $17.4M · 03 $22.0M · 04 $15.0M · 05 $9.7M · 06 $13.0M · 07 $11.9M · **08-05 $6.66M**.

**There is a single-day −88% cliff: 2025-12-29 $166,460,687 → 2025-12-30 $20,439,441.** Traced:
- **Not** market-wide: Ethereum ($68.54B → $67.31B) and Arbitrum ($2.832B → $2.817B) were flat.
- **Not** any RWA protocol: Centrifuge, Nest Credit, Nucleus, Bitwise USCC, Morpho Blue, Solera, Mystic, DigiFT, Invesco USTB — **all flat**.
- **It was entirely one protocol: Pell Network, a Bitcoin restaking protocol, went from $145,991,701 → $0 on 2025-12-30.**

**Pell Network peaked at $187,751,877 on Plume on 2025-10-07, against Plume's chain ATH of $299,311,734 on 2025-10-09. Roughly 63% of Plume's all-time-high "RWA chain" TVL was a Bitcoin restaking protocol with no RWA content whatsoever.** This is the most important structural fact about Plume's peak numbers.

### 12.4 Plume's live vaults — Plume's own data, 2026-08-04/05

| Vault | APY | TVL | Note |
|---|---|---|---|
| BlackOpal LiquidStone II (Brazilian credit-card receivables, FX-hedged) | 12.2% | **$57.1M** | largest by far |
| FALX Structured Credit Facility (FalconX prime brokerage credit) | 7.3% | $28.7M | |
| iShares AAA CLO | 4.3% | $14.4M | |
| Alpha | 9.6% | $13.6M | |
| AXI | 11.5% | $5.4M | At capacity |
| WisdomTree | 6.0% | $2.8M | |
| nTBILL | 3.7% | $2.4M | |
| Liquid Credit | 20.8% | $2.1M | At capacity |
| Basis | 2.8% | $812.9K | |
| **ACRDX (Apollo)** | 2.0% | **$100.1K** | |
| **Credit** | 8.0% | **$40.7K** | |

**Two-thirds of Plume's flagship product is one Brazilian receivables vault plus one crypto-prime-broker credit facility. The marquee institutional name — Apollo's ACRED — holds $100,100. The vault literally named "Credit" holds $40,700.**

Composability layer, all live: **Morpho** (borrow/lend pUSD, up to **6.7× looping**) and **Pendle** (PT/YT yield trading on the Opal vault).

### 12.5 Platform league table and deployed issuers

rwa.xyz Plume platforms (2026-08-05): OpenTrade/Perimeter 4 assets $37.1M · Centrifuge 2 $33.5M · **Nest 13 $23.6M** · Dinari 274 $14.4M · Circle 1 $5.2M · Nucleus 1 $4.7M · Mineral Vault 1 $3.3M · **Superstate 2 $3.2M** · WisdomTree 14 $2.8M · Stargate 2 $676.4K.

Named assets rwa.xyz lists on Plume: Anemoy Tokenized Apollo Diversified Credit Fund, FalconX Prime Brokerage DeFi Lending, Nest BlackOpal LiquidStone II, BlackRock ETF Trust II iShares AAA CLO Active ETF, Nest Alpha, USDC PayFi Lending Vault, Mineral Vault I Security Token, WisdomTree Private Credit & Alternative Income Digital Fund, Nest Treasury, Invesco Short Duration US Govt Securities Fund, Bitwise Crypto Carry Fund, Janus Henderson Treasury Fund, Nest Apollo ACRDX, Matrixdock Gold, Nest Basis, Nest Credit, Hamilton Lane Senior Credit Opportunities Securitize Fund, Nest WisdomTree, Nest Institutional, Janus Henderson B-BBB CLO ETF, Midas mMEV/mBASIS, Nest Elixir, YieldMax funds, Nest ETF, Nest PayFi, Fidelity Total Bond ETF, Janus Henderson AAA CLO ETF, State Street Blackstone Senior Loan ETF, Nest Perena, Ondo USDY, 10 WisdomTree Digital Funds, and Dinari equity mirrors (AAPL, GOOGL, AMZN, TSLA, MSFT, META, MSTR).

DefiLlama protocol view (`chainTvls["Plume Mainnet"]`): Nest Credit $68.60M · OpenTrade $37.14M · Centrifuge $33.49M · Grove Finance $32.84M · Bitwise USCC $13.10M · DigiFT $7.35M · Morpho Blue $6.45M · Solera $5.00M · Mystic Finance $5.00M · Re7 Labs $4.98M · Nucleus $3.42M · Invesco USTB $1.97M · HARVEST FLOW $511K · RealtyX $470K · MatrixDock XAUM $76K · Midas RWA $66K · Rooster $102K combined · Royco $49K · Curve $5.1K. **Ondo Yield Assets, Dinari, Kasu, Napier, Reservoir, Pell Network, Credbull, DeSyn, Skate, Satori Perp: all $0.**

**Individually verified deployments:**

| Item | Date | Status |
|---|---|---|
| Elixir deUSD/sdeUSD institutional gateway | 2025-01-16 | announced |
| Mercado Bitcoin **$40M** | 2025-02-12 | peaked at **$67.4M / 170 assets** (Nov 2025) → **absent from the Aug 2026 top-10** |
| Mercado Bitcoin **$500M over 5 years** | 2025-08-07 | see above |
| Superstate USTB + USCC | announced 2025-02-12; **live 2025-07-22** | **$55.9M (Aug 2025) → $3.2M (Aug 2026), −94%** |
| Mineral Vault (Allegiance Oil & Gas, >$1B AUM) — oil & gas mineral royalties | announced 2024-09-11 | **$3.3M** live |
| PayPal PYUSD PayFi vault | 2025-03-04 | rwa.xyz lists "USDC PayFi Lending Vault"; **PYUSD not visible** |
| Goldfinch private credit | 2025-03-21 | **not present in any current DefiLlama or rwa.xyz Plume listing** (note: Goldfinch is winding down globally, GIP-87, 2026-06-23) |
| Apollo ACRED / Anemoy | live | **Nest ACRDX vault = $100.1K** |
| Centrifuge | live | **$33.5M — 2nd-largest platform on Plume** |
| Ondo USDY | listed on rwa.xyz | DefiLlama "Ondo Yield Assets" on Plume = **$0** |
| TRON / Justin Sun (SkyLink) | 2025-07-07 | integration announced |
| EtherFi **$100M** into Plume Vaults | 2026-06-04 | largest 2026 inflow claim ([The Block](https://www.theblock.co/post/403681/ether-fi-allocates-100-million-plume-rwa-vault-yield)) |
| Bybit RWA Earn (PIMCO, CMBI fixed income) | live | live |
| **Dinero acquisition** | **2025-10-08** | **VERIFIED.** ipxETH had **$125M TVL** at announcement. Note: this is an **ETH-staking** acquisition, not an RWA one |
| Solar farms, uranium, GPUs, durian farms | docs claim | **rhetorical only — none appear in rwa.xyz's 486-asset Plume list or DefiLlama** |

### 12.6 Regulatory posture — the strongest part of the story, verified from primary documents

**SEC transfer agent — VERIFIED, with important nuance.**
- Registrant: **Kimber Transfer Agency LLC**, CIK **0002083132**, SEC file number **084-07011**, 350 Fifth Avenue Suite 7700, New York NY 10118.
- **Form TA-1 filed 2025-08-29** (accession 0000947871-25-000802, [primary_doc.xml](https://www.sec.gov/Archives/edgar/data/2083132/000094787125000802/primary_doc.xml)). Parent listed as **Plume Network Inc.**, 100% voting security owner, since 2025-06-05. Officers: James Huang (CEO), Alex Palmer (CPO), Salman Banaei (General Counsel).
- **EDGAR "EFFECT" notice 2025-09-26** — registration became effective.
- Plume announced it as *"Plume Earns SEC Approval as Registered Transfer Agent"* on **2025-10-06**; PLUME rose +31% to $0.1342 on the news.
- **Two caveats.** (a) **The SEC does not "approve" transfer agents** — TA-1 registration becomes effective automatically 30 days after filing under Exchange Act §17A(c) unless the SEC institutes proceedings. "Approval" is the company's word, not the statute's. (b) **No Form TA-2 annual report has been filed by Kimber as of 2026-08-05**, consistent with an entity that has not yet serviced issues at scale.

**SEC Crypto Task Force** — Plume submitted written input on **2025-05-05**; the document is live on sec.gov: [sec.gov/files/ctf-written-input-plume-050525.pdf](https://www.sec.gov/files/ctf-written-input-plume-050525.pdf).

**Congressional testimony** — General Counsel Salman Banaei spoke to the House Financial Services Committee, **March 2026** ([Forbes, 2026-03-27](https://www.forbes.com/sites/jasonbrett/2026/03/27/plume-counsel-urges-sec-to-accelerate-tokenization-rules/)).

**Bermuda** — **Class M Digital Asset licence from the Bermuda Monetary Authority**; Plume claims "the world's first regulated onchain vault operator" ([plume.org/regulation](https://plume.org/regulation)). Also filed a public letter to the BMA on asset tokenization, 2026-01-12.

**Broker-dealer / ATS** — Plume states: *"Broker-dealer and ATS registrations **filed and under review** by US regulators."* **Not yet granted.**

### 12.7 Infrastructure

- **Token standard: ERC-3643.** Plume joined the **ERC-3643 Association** and uses permissioned tokens with on-chain identity registries; its BMA letter recommends "modular token standards (e.g. ERC-3643 extensions) for configurable compliance."
- **Identity/KYC — a documented weakness.** [docs.plume.org/plume/arc/identity-verification](https://docs.plume.org/plume/arc/identity-verification) is still written in the future tense more than a year after mainnet: *"Plume **will be** integrating with a variety of different identity verification providers **for our mainnet launch**"* and *"Plume **is in active discussions** with…"* — listing **Persona, Sumsub, Parallel Markets, Quadrata, Gateway, Ankr Verify, zkMe**. **Neither Predicate nor Keyring appears anywhere in Plume's public docs. No provider is documented as actually integrated.**
- **Architecture components** (docs, *"Last updated 1 year ago"*): Arc, **Passport (marked "coming soon")**, Nexus.
- **Chain activity** ([explorer.plume.org/api/v2/stats](https://explorer.plume.org/api/v2/stats), 2026-08-05): 214,037,451 total txs · **1,584,709 addresses** · 85,376,416 blocks · **410,839 txs in the last day** (range 322K–417K/day over the prior three weeks) · **network utilization 1.9 × 10⁻⁹**. **That is ~400K transactions/day producing $54/day of chain fees — effectively empty blocks.** DEX volume 24h $7,956 (7d $122,163, −71.1% w/w); app revenue 24h $1,570; USDC dominance of stablecoins 99.7%.
- **pUSD** — Plume's native stablecoin. Total Plume-chain stablecoins are only $5.86–10.62M.

### 12.8 Funding — verified against SEC Form D filings

**Kimber Labs / Plume Network, Inc.** — EDGAR CIK **0002010369**, Delaware, incorporated **2023**.

| Form D filed | Total offering | **Amount actually sold** | First sale |
|---|---|---|---|
| 2024-02-01 | $1,600,000 | **$1,600,000** | 2024-01-16 |
| 2024-05-24 | $8,250,000 | **$8,000,000** | 2024-05-22 |
| 2024-12-23 | $20,000,000 | **$10,500,000** ($9.5M remaining) | 2024-12-17 |

**Total verified equity raised via Reg D: $20.1M.** The widely reported "$20M Series A" (Dec 2024) had only **$10.5M closed** at the time of filing. **No Form D has been filed since 2024-12-23.**

**Investors** (Plume press kit): Brevan Howard, **Apollo**, Galaxy, YZi Labs, Haun Ventures, Lightspeed Faction, Superscrypt, HashKey, Laser Digital (Nomura), Selini, 280 Capital, a_capital, SVA, Animoca Ventures, Portal Ventures, F Prime. Apollo's strategic investment: [The Block, 2025-04-08](https://www.theblock.co/post/349989/apollo-global-invests-in-tokenized-real-world-assets-firm-plume-network). **No valuation disclosed in any filing or press release.**

### 12.9 PLUME token

- **TGE / airdrop: 2025-01-21**; second airdrop guide at Genesis, 2025-06-05.
- **Unlock schedule: 2025-01-21 → 2028-01-21, 36 months, 37 unlock events, 10,000,000,000 total.**
- Price **$0.0106186**. Circulating **6,181,909,938** of 10B (61.8%). Mcap $65.53M, FDV $106.0M.
- **ATH $0.247537 on 2025-03-19 (−95.7%). ATL $0.00854877 on 2026-02-28. 1-year −88.7%.**

### 12.10 What is conspicuously missing on Plume

1. **Arc, the tokenization engine that is the entire product thesis, has never shipped as documented.** Promised Q3 2024, then Q1 2025; docs still say "under development"; the $4B "committed assets" never materialised ($151M on rwa.xyz today).
2. **Passport is still "(coming soon)" in the architecture doc** a year after a working app existed. The docs are ~5–12 months stale across the board.
3. **No KYC provider is documented as live.** Compliance pages remain pre-mainnet drafts.
4. **The institutional names are present but empty.** Apollo ACRDX $100.1K. Superstate down 94% YoY. Mercado Bitcoin gone from the top-10. Goldfinch nowhere. The real money is in a Brazilian receivables vault ($57.1M) and a crypto prime-broker credit facility ($28.7M).
5. **The chain is nearly dead as a chain.** $6.66M TVL, $54/day fees, $7,956/day DEX volume, ~2 × 10⁻⁹ block utilization — while processing 400K txs/day that generate almost nothing.
6. **Plume has effectively conceded this** by repositioning as a multichain "Institutional Open Finance platform" whose networks are "Ethereum, Solana, Plume," and by publishing "TVL Is Meaningless" — then adopting a holders metric it also cannot substantiate.
7. **The chain's peak was inflated by a Bitcoin restaking protocol** (Pell Network, 63% of the ATH).
8. **The rwa.xyz series itself has an unexplained spike.** $99.55M (2026-01-24) → **$623.22M (2026-05-16, +82.87% in 30 days)** → $117.99M (2026-08-05). A 6× rise and 5× collapse in under six months, while Ethereum moved −8.8% over the same window, is far more likely a counting artifact than real flow. **Do not cite the $623M figure without this caveat.**
9. **Independent corroboration of the decline:** an outside analysis in June 2026 recorded $12.42M TVL, $54.97M RWA active mcap, $61/day chain fees, and framed it as *"Plume raised from Brevan Howard. It became the first blockchain the SEC registered as a transfer agent for tokenized securities. Today its chain earns 61 dollars a day in fees and holds 12 million dollars in total value, down from roughly 300 million at its peak"* ([daniilkozin.com, 2026-06-15](https://daniilkozin.com/blog/plume-network-rwa-roast-june-2026/)).
10. **Real institutional issuers vs. crypto-native wrappers:** Superstate/Invesco USTB, WisdomTree, Janus Henderson, iShares AAA CLO, Fidelity, State Street/Blackstone, Apollo/Anemoy and Hamilton Lane are all genuinely present as *listed assets* — but with $100K–$14M behind them. **The money is in crypto-native structures** (BlackOpal receivables, FalconX credit, Bitwise basis, Nucleus, Grove, Morpho looping at 6.7×, Pendle yield stripping). **The institutional names supply the brand; the crypto-native yield stack supplies the balance.**

### 12.11 Twelve-month trend

| Date | Distributed | Represented | RWA Holders | RWA Count | Stablecoin Mcap |
|---|---|---|---|---|---|
| **2025-08-02** | **$164.84M** (+40.34% 30d) | — | 169,546 | 94 | **$139.41M** |
| 2025-11-13 | $143.97M (+27.55% 30d) | $67.42M | **280,002** | 198 | $128.43M |
| 2026-01-24 | $99.55M (−21.09% 30d) | $48.45M | **287,225** (peak) | 201 | $24.87M |
| 2026-05-16 | **$623.22M** (+82.87% 30d) ⚠️ artifact | $36.00M | 254,614 | 210 | $13.01M |
| **2026-08-05** | **$117.99M** (−3.10% 30d) | $32.99M | 249,245 | 486 | **$10.62M** |

Archive URLs: [2025-08-02](https://web.archive.org/web/20250802073922/https://app.rwa.xyz/networks/plume) · [2025-11-13](https://web.archive.org/web/20251113000116/https://app.rwa.xyz/networks/plume) · [2026-01-24](https://web.archive.org/web/20260124213936/https://app.rwa.xyz/networks/plume) · [2026-05-16](https://web.archive.org/web/20260516091344/https://app.rwa.xyz/networks/plume).

**The cleanest, least-gameable metric in the whole dataset: stablecoins on Plume fell from $139.41M to $10.62M in twelve months — −92.4%.** That is capital physically leaving, and it cannot be explained by any tracker methodology change. RWA holders peaked at 287,225 in Jan 2026 and have declined every reading since. Platform churn over the year: Nest $63.2M → $23.6M; Superstate $55.9M → $3.2M; Mercado Bitcoin $45.6M → $67.4M → out of top 10; Stargate $38.8M → $676K.

### 12.12 Injective vs Plume — the three facts that matter most

1. **Injective has ~$598 of tokenized RWA on it.** rwa.xyz reports $0 across every field; DefiLlama's RWA Active Mcap is $598; the on-chain bank module holds 523.90 USDY. Its "RWA" business is USDC-settled synthetic perpetuals on RWA price feeds — stated as such in Injective's own docs — running ~$6.1M/day in iAsset notional against an $11B "assets issued" marketing claim.
2. **Plume has real tokenized assets ($118M distributed) and a real, primary-source-verifiable SEC transfer-agent registration (Kimber Transfer Agency LLC, effective 2025-09-26) — but its chain is nearly dead** ($6.66M TVL, $54/day fees), its stablecoin base fell 92% in a year, its peak TVL was 63% Bitcoin restaking, and its flagship Apollo vault holds $100,100.
3. **Both chains have abandoned the metric they can't win on.** Plume published "TVL Is Meaningless" the month its TVL peaked; Injective's sponsored research argues "volume and revenue, not TVL, are the gauges that fit." Both then cite a replacement metric that a third-party tracker contradicts — Plume's ">half of all RWA holders" (actually 15.7%), Injective's "$11B issued" (actually $598 held).
---

## 13. Canton Network

*Flagged in the brief as one of two institution-focused permissioned models closest to a compliance-native chain layer. Treated in depth.*

### 13.1 The headline number, and what it actually is

[app.rwa.xyz/networks/canton](https://app.rwa.xyz/networks/canton), 2026-08-05:

| Metric | Value |
|---|---|
| **Distributed Asset Value** | **$0.00** |
| **Represented Asset Value** | **$379.44B** (+105.93% 30d) |
| RWA Count | **1** |
| RWA Holders | **0** |
| RWA 30D Transfer Volume | **$0.00** |
| Stablecoin Market Cap | $0.00 |

League table: **one entry** — "Broadridge DLR", 1 asset, $379.4B, **100.00% market share**.

**Canton's $379.44B is 90.4% of rwa.xyz's entire global "Represented" total. It is one asset, from one company, held by zero holders, with zero transfer volume.**

**What the $379.44B actually measures.** The underlying asset page, [app.rwa.xyz/broadridge-dlr](https://app.rwa.xyz/broadridge-dlr), shows **Daily Repo Par Value $403.09B** and **Daily Repo Turnover $379.44B**. The $379.44B is Broadridge's **daily repo turnover — a one-day flow figure**, displayed in the "Represented Asset Value" field of an RWA registry where every other network's number is a stock of assets. **This is not $379B of tokenized assets sitting on Canton. It is one day of repo churn on one platform.** Named participants: UBS, HSBC, Société Générale, DRW.

**rwa.xyz's own definitions** ([docs.rwa.xyz/frameworks/tokenization-type](https://docs.rwa.xyz/frameworks/tokenization-type); framework post 2025-11-21): **Distributed** = "tokenized assets that **can** be moved to wallets outside the issuing platform and transferred between wallets, including those with whitelist or eligibility controls." **Represented** = "tokenized assets that **cannot** be moved to wallets outside the issuing platform or transferred between wallets, whether due to design or regulatory constraints." **Canton has $0.00 Distributed. By rwa.xyz's own definition, nothing tokenized on Canton that they track can leave its issuing platform.**

**Historical check.** [Wayback, 2025-11-12](https://web.archive.org/web/20251112225850/https://app.rwa.xyz/networks/canton): "Distributed Asset Value **$0.00** — **Isolated Asset Value $395.94B** — RWA Holders 0 — RWA Count 1 — Broadridge DLR 100.00%." The category was originally called **"Isolated"** and later renamed "Represented"; and the value was **higher** nine months ago ($395.94B → $379.44B). **Canton's tracked RWA figure has not grown — it oscillates with daily repo volume. Distributed has been $0.00 the entire time.**

**DefiLlama — the other number.** [api.llama.fi/v2/chains](https://api.llama.fi/v2/chains), 2026-08-05: **Canton chain TVL $197,650.** Protocols tracked: Pool Party (DEX) $197,650; wCC (Bridge) $432,999. DefiLlama only began tracking Canton on 2026-05-09 ($312,871); peak $1,032,887 on 2026-06-03; now $198,893.

**The gap: rwa.xyz says $379,440,000,000. DefiLlama says $197,650. A ratio of roughly 1.9 million to one.** They measure different things — rwa.xyz counts a bank's daily repo notional, DefiLlama counts capital actually locked in on-chain protocols — but the divergence is the story.

### 13.2 The marketing claims, checked

| Claim | Verdict |
|---|---|
| "**$280B+ monthly volume**" | **Wrong by ~21× — and understated.** Broadridge's [press release, 2025-09-10](https://www.broadridge.com/press-release/2025/billions-in-average-daily-processed-trade-volumes-on-broadridge-dlt-repo-platform) states **$280 billion in average *daily* repo**, totalling **$5.9 trillion for August 2025**. Not monthly. |
| "**$4 trillion+ of tokenized RWAs**" | Traced only to a **social-media post relayed 2025-10-24**. **No primary Digital Asset source found.** |
| "**$3.6T in assets**" | **Could not verify. Do not use this figure.** |
| "**Over $8 trillion in onchain RWAs since mainnet launch in May 2024**" | **Verified as an official joint claim** — [Chainlink/Canton PR, 2026-02-25](https://www.prnewswire.com/news-releases/chainlink-now-live-on-canton-accelerating-institutional-grade-tokenization-at-scale-302696344.html). Note the wording: "**supported since mainnet launch**" — cumulative flow, not assets held. Same release: "~$350 billion in daily U.S. Treasury repo." |
| "$6 trillion across 600+ institutions" | Third-party outlets only. Not traced to a primary source. |

**Every large Canton number is a cumulative or daily *flow* of notional value across participating institutions' existing systems — not a stock of assets custodied on-chain.**

**Broadridge DLR volume timeline (the actual engine):**

| Period | Monthly | Daily avg | Source |
|---|---|---|---|
| Aug 2024 | ~$1T | — | [fi-desk.com](https://www.fi-desk.com/broadridges-dlt-repo-platform-volumes-boom/) |
| Aug 2025 | $5.9T | $280B | [Broadridge PR](https://www.broadridge.com/press-release/2025/billions-in-average-daily-processed-trade-volumes-on-broadridge-dlt-repo-platform) |
| Dec 2025 | ~$9T | $384B | kucoin.com |
| Mar 2026 | ~$8T | — | canton.wiki |
| Apr 2026 | $7.7T | $368B | Tiger Research |
| Jun 2026 | $7.5T | $357B | [Canton Network LinkedIn](https://www.linkedin.com/posts/canton-network_kaiko-brings-broadridges-75-trillion-dlr-activity-7480262106433490945-aoAz) |

**Volume peaked around Dec 2025 (~$9T) and has drifted down through 2026** ($8T → $7.7T → $7.5T).

### 13.3 Canton Coin (CC)

[CoinGecko](https://api.coingecko.com/api/v3/coins/canton-network), 2026-08-05 04:06 UTC: price **$0.108861**; market cap **$4,273,675,444** (**rank #22**); circulating = total = 39,257,889,732; no max supply; FDV = mcap; 24h volume $18,670,750; **ATH $0.194152 (2026-02-03)**; ATL $0.059024 (2025-12-06); 200d change **−13.38%**.

**Listing:** CC began spot trading **2025-11-10 across 11 exchanges** (Bybit, MEXC, KuCoin, Kraken). CoinGecko price history starts 2025-11-10 at $0.1357 / $5.10B mcap — so **CC is down ~20% since listing**.

**Live chain metrics** ([cantonscan.com](https://www.cantonscan.com/), 2026-08-05): 151,454 active addresses (24h, +21.52%). **Sampled transfers are overwhelmingly `TransferFactory.Transfer` between validator and console wallets in fractions of a CC — reward-cycling traffic, not institutional settlement.**

**Tokenomics:** burn-mint equilibrium — users burn CC for synchronizer traffic; validators, Super Validators and app providers mint CC for infrastructure/usage/liveness contributions ([docs.canton.network](https://docs.canton.network/global-synchronizer/understand/overview)). canton.wiki reports ~12.2M CC/day burned (~$1.93M/day).

**A public CC treasury company exists:** Canton Strategic Holdings (NASDAQ: **CNTN**), $545M private placement Nov 2025.

### 13.4 Architecture and privacy — the genuinely differentiated part

**Canton is not a single chain.** It is a network of independent participant nodes synchronized by one or more **synchronizer domains**, with the **Global Synchronizer** as the public backbone. From [docs.canton.network/overview/understand/global-synchronizer](https://docs.canton.network/overview/understand/global-synchronizer):

> "a synchronizer instance (BFT configuration of several sequencer + mediator nodes)… It is **not** a separate blockchain, nor does it serve as a storage layer — validators maintain their own state independently."

**Privacy model** ([canton.network blog](https://www.canton.network/blog/how-canton-network-delivers-institutional-grade-privacy)):
- **Sub-transaction privacy** — "smart contracts ensure each party only receives and records the parts of a transaction that apply to them, sharing data only on a need-to-know basis."
- **Proof-of-stakeholder consensus** — "only the parties involved in a transaction (the stakeholders) are responsible for validating it." **There is no global validator set re-executing everything.**
- **What the synchronizer sees:** "limited metadata needed to ensure ordering and consistency, such as transaction status and the parties involved." Not contents.
- Worked DvP example: bank sees the cash leg only; registrar sees the share leg only; the Global Synchronizer finalizes atomically.
- **No global state.** There is no chain-wide balance sheet anyone can read.

**Daml authorization model** ([docs.daml.com](https://docs.daml.com/concepts/ledger-model/ledger-privacy.html)):
- **Signatories** — authority required to create/modify a contract
- **Observers** — can see, cannot exercise
- **Controllers** — authorized to exercise specific choices
- **Stakeholders** — signatories + observers
- Parties receive **projections** — only the sub-transactions where they are a stakeholder

**This is how compliance is natively encoded.** A regulator, transfer agent or eligibility gate is expressed as a **signatory or controller on the contract itself**; the transfer is *not possible* without their authorization **at the ledger level, not the app level**. Participant nodes are known legal entities KYC'd at onboarding.

**The direct trade-off: the same design that gives institutions privacy removes public verifiability. Nobody outside a transaction can independently audit it.**

### 13.5 Governance

- **Global Synchronizer Foundation (GSF)** created in partnership with the **Linux Foundation** — verified. Linux Foundation "supports the GSF under an open governance model that fosters trust and neutrality" ([LF press release, 2025-03-19](https://www.linuxfoundation.org/press/largest-financial-institutions-join-the-global-synchronizer-foundation), announcing Goldman Sachs, Hong Kong FMI Services and Moody's Ratings joining; 30+ members incl. Broadridge, Tradeweb, Digital Asset).
- **Renamed "Canton Foundation" on 2025-09-22** ([canton.foundation](https://canton.foundation/the-gsf-is-now-canton-foundation/)).
- **DTCC and Euroclear are co-chairs** (DTCC joined as co-chair Dec 2025). **BNP Paribas and HSBC** later joined.
- **Super Validators** form the **Decentralized Synchronizer Operator (DSO)**: operate sequencer/mediator nodes, vote, sponsor validators, distribute rewards.

**Super Validator count is contradictory across sources:** **13** ([cantonscan.com/supervalidators](https://www.cantonscan.com/supervalidators), live — Global-Synchronizer-Foundation, Digital-Asset-1/2, Cumberland-1/2, SV-Nodeops, Orb-1-LP-1, Tradeweb-Markets-1, MPC-Holding, C7-Technology, Liberty-City-Ventures-1, Five-North-1, Proof-Group-1) vs **45+** (communityone.io, 2026-04-04) vs **50+** incl. Visa, Circle, Chainlink, Ledger (canton.wiki mid-2026). Validator node count also conflicts: **876 / 800+ / 600+ / 1,000**. **Irreconcilable.**

**Canton Improvement Proposals (CIPs)** ([docs](https://docs.canton.network/overview/reference/cip-index); [github.com/canton-foundation/cips](https://github.com/canton-foundation/cips)). Four categories: Standards Track, Tokenomics, Process, Governance. 60+ governance CIPs. Notable: CIP-0056 (Canton Network Token Standard), CIP-0112 (Token Standard V2), CIP-0117 (Logical Synchronizers), CIP-0078 (Canton Coin Fee Removal), CIP-0082 (5% Development Fund), CIP-0114 (Digital Asset Treasury Program). **The voting threshold is contradictory: canton.wiki reports a 9-of-9 Super Validator threshold; cantonnews.org claims 117 approved proposals and a two-thirds supermajority.**

### 13.6 Funding — with a date correction

**The $135M raise was 2025-06-24, not January 2025.** Primary source: [canton.network press release](https://www.canton.network/canton-network-press-releases/digital-asset-raises-135-million-to-accelerate-adoption-of-canton-network).
- **Leads:** DRW Venture Capital, Tradeweb Markets
- **Participants:** BNP Paribas, Circle Ventures, Citadel Securities, DTCC, Goldman Sachs, IMC, Liberty City Ventures, Optiver, Paxos, Polychain Capital, QCP, Republic Digital, 7RIDGE, Virtu Financial
- Stated use: "rapidly expand the integration of **hundreds of billions** of real-world assets onto Canton." Cited ~400 ecosystem participants at the time.

### 13.7 Who is actually on Canton — verified vs. not

**Verified live / production:**
- **Broadridge DLR** — **the only material production workload.** Repo.
- **Circle — USDCx, live 2025-12-04. Important correction: this is NOT native USDC.** Per [circle.com](https://www.circle.com/blog/usdcx-on-canton-now-available-via-circle-xreserve), USDCx is "a dollar-denominated stablecoin created by a decentralized protocol on Canton" — you deposit USDC into xReserve on Ethereum, and the protocol mints USDCx on Canton. **A backed representation**, interoperable via Circle Gateway/CCTP. Circle also joined as a Super Validator. 15+ day-1 participants (Bron, Cantor8, CertiK, Cumberland DRW, Digital Asset).
- **Chainlink** — strategic partnership [2025-09-24](https://www.canton.network/canton-network-press-releases/canton-network-and-chainlink-enter-into-strategic-partnership-to-accelerate-institutional-blockchain-adoption-); **live 2026-02-25** with Data Streams and SmartData (NAV/AUM, Proof of Reserve). Chainlink Labs is a Super Validator. **CCIP was NOT live** as of that announcement — "will also go live… in the near future."
- **Moody's Ratings** — first credit rating agency to operate a node; launched Token Integration Engine (TIE), March 2026.
- **Goldman Sachs** — GS DAP is built on Canton (Digital Asset is the technology provider). Goldman announced intent to **spin GS DAP out** on 2024-11-18; as of Oct 2025 targeting mid-2026.
- **First on-chain UST repo vs USDC**, [2025-08-12](https://www.canton.network/canton-network-press-releases/digital-asset-complete-on-chain-us-treasury-financing) — Bank of America, Circle, Citadel Securities, Cumberland DRW, Digital Asset, DTCC, Hidden Road, Société Générale, Tradeweb, Virtu. Executed on Tradeweb, on a Saturday. **Size not disclosed.**
- **First private institutional payroll**, 2026-02-10 — with Toku and Cantor8.
- **QCP Group** — Super Validator.

**Announced / pending, NOT yet live:**
- **DTCC** — [2025-12-17](https://www.dtcc.com/news/2025/december/17/dtcc-and-digital-asset-partner-to-tokenize-dtc-custodied-us-treasury-securities): partnership to tokenize DTC-custodied U.S. Treasuries via **ComposerX**; DTCC becomes Canton Foundation co-chair. Live trading and full rollout targeted **mid-October 2026**. **Not live as of 2026-08-05.**
- **HSBC** — tokenised deposits: **a pilot**, 2026-04-13, explicitly "simulated issuing, moving and settling." Not production.
- **Clearstream / DTCC / Euroclear** interoperability announcement, 2026-03-04.

**Pilot-only or unverified as live:** BNY Mellon, BNP Paribas, Standard Chartered, State Street, Nomura, abrdn, Harvest Fund Management, Paxos, Tradeweb, DTCC all appear in the **March 2024 pilot participant list** and/or the June 2025 investor list. **Being an investor or a 2024 pilot participant is not evidence of production usage.** No primary source confirming live production deployments was found for most of these. Deutsche Börse D7 and Euroclear D-FMI appear in technical architecture write-ups but with no primary press release confirming production. 3iQ — not verified.

**Correction: Fidelity International's tokenized MMF is NOT on Canton.** Its USD Digital Liquidity Fund was issued via Sygnum's Desygnate platform, **initially on Ethereum with ZKsync to follow** ([Ledger Insights](https://www.ledgerinsights.com/fidelity-international-issues-tokenized-mmf-partnering-sygnum/)).

**The 2024 pilot.** [2024-03-12](https://www.canton.network/canton-network-press-releases/the-canton-network-completes-the-most-comprehensive-blockchain-pilot-to-date-for-tokenized-real-world-assets): **45 institutions** (15 asset managers, 13 banks, 4 custodians, 3 exchanges, 1 FMI), **22 DLT applications**, **"over 350 simulated transactions" over four days, on TestNet.** Named: abrdn, Baymarkets, BNP Paribas, BOK Financial, BNY Mellon, Broadridge, Cboe, Commerzbank, DRW, DTCC, EquiLend, Fiùtur, Generali Investments, Goldman Sachs, Harvest Fund Management, IEX, Nomura, Northern Trust, Oliver Wyman, Paxos, Pirum, Standard Chartered, State Street, Visa, Wellington Management. **350 simulated transactions in four days is a demo, not throughput.**

### 13.8 What is conspicuously missing on Canton

- **Retail access: essentially nil.** CC is tradeable on exchanges, but the institutional applications are gated behind participant nodes that are KYC'd legal entities. RWA holders on rwa.xyz: **0**.
- **DeFi composability: nearly nonexistent.** Total DefiLlama TVL **$197,650** across two protocols (a DEX called Pool Party and a wCC bridge). For a chain with a $4.27B token market cap, that is a TVL/mcap ratio of about **0.005%**.
- **Public verifiability: absent by design.** No global state; the synchronizer sees only ordering metadata. **You cannot independently audit the $379B, or the $8T, or anything else. You take Broadridge's word, relayed through Kaiko's data app, into rwa.xyz.**
- **Permissionless innovation:** Canton markets itself as "public, permissionless," but Super Validator participation **requires a CIP and a governance vote** ([intro.canton.foundation](https://intro.canton.foundation/super-validator.html)), and validators are **sponsored** by existing SVs.
- **Daml learning curve:** a bespoke functional contract language with a signatory/observer/controller authorization model. Not Solidity; the developer pool is small and mostly enterprise-consultancy shaped.
- **Token liquidity:** $18.67M 24h volume on a $4.27B cap (~0.44% turnover). Thin for a top-25 asset.
- **Independence of the volume from legacy systems — the core question.** rwa.xyz's Canton page lists **exactly one asset with 100.00% market share: Broadridge DLR. Strip out Broadridge and Canton's tracked RWA value is zero.** Broadridge's DLR was a working DLT repo platform before and independent of Canton; Canton is the synchronization layer it now uses. **Nearly the entire headline number is one incumbent's pre-existing repo book.**

**Named criticism:** researcher **Justin Bons** publicly disputed Canton's TVL legitimacy, citing invitation-only validators and tiered fees. **The Chopping Block** devoted an episode to whether Canton is "a real blockchain or effectively a permissioned ledger." Developers criticized DTCC's selection over transparency. Digital Asset CEO **Yuval Rooz** responded by calling critics "crypto ideologues."

### 13.9 Twelve-month trend

| Metric | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| rwa.xyz Represented | $395.94B (Nov 2025, earliest snapshot) | $379.44B | **−4%** |
| rwa.xyz Distributed | $0.00 | $0.00 | flat |
| rwa.xyz RWA count | 1 | 1 | flat |
| Broadridge DLR monthly | $5.9T (Aug 2025) | $7.5T (Jun 2026) | +27%, but **down from $9T peak Dec 2025** |
| CC market cap | not yet listed | $4.27B | listed 2025-11-10 at $5.10B → **−16%** |
| CC price vs ATH | — | $0.1089 | **−44% from ATH** |
| DefiLlama TVL | not tracked | $197,650 | peak $1.03M (Jun 2026) → **−81%** |

**Read: enormous institutional *commitment* growth (DTCC, Euroclear, Chainlink, Circle, Moody's, HSBC, BNP all arrived in this window) with flat-to-declining measured on-chain activity. The logos grew; the numbers did not.**

---

## 14. Provenance Blockchain

*The second institution-focused permissioned-style model in the brief. Structurally the opposite of Canton: smaller and unglamorous, but with real, growing on-chain TVL and the most complete compliance-native module stack of any chain in this document.*

### 14.1 What it is

Public, open-source **Cosmos SDK + CometBFT** proof-of-stake L1, purpose-built for financial services, launched by Figure in 2018 and rebuilt as a public chain in 2021 ([docs.provenance.io](https://docs.provenance.io/)). Native token **HASH**. Governed by the **Provenance Blockchain Foundation**. **70+ validators**. **Fixed flat fees rather than variable gas** ([provenance.io/whitepaper-tokenomics](https://provenance.io/whitepaper-tokenomics)).

### 14.2 The numbers

**rwa.xyz** — [app.rwa.xyz/networks/provenance](https://app.rwa.xyz/networks/provenance), 2026-08-05:

| Metric | Value | 30d |
|---|---|---|
| **Distributed Asset Value** | **$21.84M** | **−90.85%** |
| **Represented Asset Value** | **$20.80B** | +6.53% |
| RWA Count | 2 | |
| RWA Holders | **189** | +2.72% |
| RWA 30D Transfer Volume | **$2.08M** | **−98.91%** |
| Stablecoin Market Cap | $594.68M | +16.39% |
| Stablecoin Holders | 3,821 | +2.41% |

League table: **Figure**, 2 RWAs, **$616.0M**.

**Two data-quality flags:** (1) The league table shows **$616.0M** while the header shows **$20.80B Represented** — rwa.xyz does not reconcile these publicly and the discrepancy could not be resolved. (2) **Distributed collapsed −90.85% and transfer volume −98.91% in 30 days** — something material changed in July 2026 that rwa.xyz does not explain publicly.

**Ratio: Distributed / Represented = $21.84M / $20.80B = 0.105%. Roughly one dollar in a thousand of Provenance's headline RWA value is in a token that can actually move.** Third-party corroboration ([daniilkozin.com, May 2026](https://daniilkozin.com/blog/figure-rwa-roast-may-2026/)): "$17.05 billion in 'represented' tokenized assets on Provenance. RWA.xyz says $21.24 million is actually distributed. 163 holders. 36 monthly active addresses."

**DefiLlama — real growth, and it is genuine.** [api.llama.fi/v2/historicalChainTvl/Provenance](https://api.llama.fi/v2/historicalChainTvl/Provenance):

| Date | Chain TVL |
|---|---|
| 2025-08-05 | **$101,163,898** |
| 2025-11-01 | $179,905,542 |
| 2026-01-15 | $877,539,945 |
| 2026-04-01 | $1,571,097,642 |
| **2026-07-23 (peak)** | **$1,778,133,420** |
| 2026-08-05 | **$1,572,328,389** |

**15.5× growth in twelve months. This is the single strongest metric either institutional chain produced, and unlike Canton's $379B it measures capital actually in on-chain protocols.** Protocol breakdown: Figure Markets Exchange (OTC Marketplace) **$1,571,823,856**; Figure Markets Democratized Prime (RWA Lending) **$175,305,050**; NUVA (Yield) $6,325,240. **But essentially 100% of it is Figure's own venue** — corroborated by [The Defiant](https://thedefiant.io/news/blockchains/provenance-blockchain-tvl-hits-all-time-high-of-usd1-2-billion): "Figure Markets is currently the only protocol tracked on Provenance."

**HASH token — the weakest datapoint in this document.** [CoinGecko](https://api.coingecko.com/api/v3/coins/hash-2), 2026-08-05: price **$0.00763899**; market cap **$428,374,643** (rank #105); FDV $725,124,362; circulating 56,109,507,034 of 100B max; **24h volume $4,225.33**; ATH **$0.060147 (2025-09-14 — Figure IPO week)**; **ATL $0.00606219 (2026-08-03 — two days before this research)**; 1y change **−78.11%**.

**$4,225 of 24-hour trading volume on a $428M market cap — a turnover ratio of 0.001%. HASH is, for practical purposes, not liquid. The divergence between Provenance's TVL (+1,454%) and HASH (−78%) over the same twelve months is the defining fact about this token.**

### 14.3 Cumulative originations vs. on-chain value — routinely conflated

| Figure/Provenance claim | What it actually is |
|---|---|
| "**~$29 billion** of home equity originated to date… 380+ partners… largest non-bank provider of HELOCs" ([investors.figure.com](https://investors.figure.com/)) | **Cumulative lifetime originations since 2018.** Not a balance. Loans amortize, get sold, get securitized off-platform. |
| "**over $16 billion** in HELOCs from late 2018 to June 30, 2025" (IPO prospectus) | Same metric, prior cut |
| "**over $20 billion** in loans originated on public blockchain" (OPEN launch, 2026-01-14) | Same metric, different cut |
| "$16B+ TVL" (nuvalabs.com, Sept 2025) | Marketing "TVL" ≠ DefiLlama TVL ($180M same month). **~89× gap** |
| DefiLlama TVL $1.57B | Capital in on-chain protocols now |
| rwa.xyz Distributed $21.84M | Tokens that can actually move |

**The honest framing: ~$29B has been *originated through* Provenance over eight years; ~$1.57B of value currently sits in on-chain protocols; ~$21.8M is in freely transferable form.**

**Figure operating data — Q2 2026** ([2026-07-07 release](https://investors.figure.com/news-releases/news-release-details/figure-technology-solutions-reports-preliminary-june-q2-2026)):

| $M | Q2 2026 | Q1 2026 | Q/Q | Q2 2025 | Y/Y |
|---|---|---|---|---|---|
| Consumer Loan Marketplace Volume | **$4,259** | $2,902 | +47% | $1,838 | **+132%** |
| $YLDS in Circulation | $556 | $598 | −7% | $4 | n.m. |
| Democratized Prime — Matched Offers | $392 | $368 | +6% | $2 | n.m. |
| Democratized Prime — Lender Supply | $522 | $453 | +15% | $5 | n.m. |

June 2026 alone: $1,519M volume (+8% MoM, **+155% YoY**). Figure moved to a **weekly** metrics dashboard at [figure.com/investors/metrics](https://figure.com/investors/metrics) — unusually high disclosure cadence. **The business is growing fast and real. The token is not participating.**

### 14.4 Figure IPO and 2026 stock performance

Filed Aug 2025; initially sought **$4.13B** valuation at $18–20. **Priced at $25** (above a revised $20–22 range), **31.5M shares**, raised **$787.5M**, valuation **~$5.3B**. **Debut 2025-09-11**, Nasdaq: **FIGR**. Profitable at IPO: **net income $36M on revenue $376M** for the 12 months ended 2025-06-30.

Stock history (Yahoo Finance, FIGR): debut close $31.11 (2025-09-11) → $37.82 (2025-10-01) → $43.74 (2026-01-02) → **peak $73.91 (2026-01-16)** → $29.72 (2026-03-02) → $33.41 (2026-06-01) → **period low $24.91 (2026-07-31)** → **$27.64 (2026-08-04)**. 52-week range $24.11–$78.00. **Down ~63% from the January 2026 peak, and below its first-day close. The stock round-tripped its entire 2026 run.**

### 14.5 What is on Provenance

- **Figure Lending HELOCs** — the founding workload. ~$29B cumulative.
- **Figure Connect** — blockchain-native loan marketplace. **Figure Markets** — exchange, self-custody, crypto-backed loans.
- **YLDS** — launched **2025-02-20**. **First SEC-registered interest-bearing stablecoin native to a public blockchain.** Issued by **Figure Certificate Company**, a registered **face-amount certificate company** under the Investment Company Act. Form S-1 **Reg. No. 333-275154, effective 2025-02-18** ([SEC EDGAR CIK 1974395](https://www.sec.gov/Archives/edgar/data/1974395/000094787125000192/ss4462725_s1a.htm)). Pays **SOFR minus 0.35%**. Figure Equity Solutions is the SEC-registered transfer agent. **Size: $556M outstanding, June 2026.**
- **Democratized Prime** — launched June 2025. Dutch-auction lend/borrow against pools of tokenized Figure RWA loans, up to ~8.5–9% yield. $175M DefiLlama TVL.
- **DART (Digital Asset Registration Technologies)** — combined lien + eNote registry, explicitly built "**in place of the 'MERS' databases**" ([figure.com/dart](https://www.figure.com/dart/)). Opened to third-party lenders in 2022; Blue Sage Solutions and Docutech (First American) integrated. **Apollo** executed the first mortgage ownership transfers on it.
- **OPEN (On-chain Public Equity Network)** — launched **2026-01-14** on Provenance. Equities are "**blockchain registered, not a tokenized version of DTCC**" instruments. BitGo and Jump Trading signed on. Includes **Figure ATS**, a regulated electronic trading venue running on Provenance.
- **FGRS** — Figure's own blockchain-native common stock, launched **2026-02-19**, "**first SEC-registered blockchain-native stock**." Figure now trades as **"Nasdaq: FIGR; OPEN: FGRS."** First tokenized equity trades completed with BitGo.
- **Securitizations** — the FIGRE Trust shelf. **FIGRE 2026-HE6 is the 27th rated HELOC securitization by Figure** ([Morningstar DBRS](https://dbrs.morningstar.com/research/484398)); by the **10th ABS deal of 2026** the total rated count passed **30**, from a first $149M deal in 2020. Rated by **Morningstar DBRS and S&P Global**. 2026 deals: HE2 $504M+ (priced 3/5), HE4 $383.4M, HF3 $335.7M, a $300M prefunded deal in July 2026. **Figure's issuance pushed 2026 home-equity bond issuance past $25B.**
- **Sixth Street** — joint venture bringing **$2B+ of liquidity** to the non-agency mortgage market as an "always-on" programmatic bid for Figure assets.
- **Hamilton Lane** — **partially verified.** Figure and Hamilton Lane launched three share classes of a '40 Act registered private-markets fund on Provenance via Figure's Digital Fund Services. **Caveat: Hamilton Lane's more recent and larger tokenization work is on other rails** — Allfunds Blockchain/Apex (Dec 2024), Securitize/Solana, TRON, Wormhole. **Provenance is not their primary chain.**
- **Third-party issuers (thin but real)** — via NUVA Labs: **infineo** (life insurance, **$625M+ on-chain policies**), **Vesta Equity** (on-chain home equity investment), Dream Payments; "more than a dozen issuers."
- **USDF Consortium** — no current live USDF activity on Provenance in 2025–26 could be verified. **Do not assert it.**

### 14.6 Infrastructure — the most complete compliance-native module stack in this document

All from [docs.provenance.io](https://docs.provenance.io/) / [developer.provenance.io](https://developer.provenance.io/).

**Marker module** — [docs.provenance.io/build/sdk/marker-module](https://docs.provenance.io/build/sdk/marker-module). Native permissioned-token standard.
- **Two types:** `COIN` (freely transferable) and **`RESTRICTED_COIN`** — "the bank module `send_enabled` status for the coin is set to false," so **no peer-to-peer transfer occurs without a designated transfer agent**.
- **Eight access grants** attached to specific addresses via `AccessGrant`: **Mint, Burn, Deposit, Withdraw, Delete, Admin, Transfer** (restricted only), **Force Transfer** (restricted only, requires `allow_forced_transfer`). **Force Transfer moves coins from a third party's account without their signature — a native seizure/clawback primitive, exactly what securities regulators require.**
- **Required Attributes:** restricted markers can mandate account attestations. "Accounts that possess all of the required attributes are considered authorized by the Transfer Authority to receive the token from normal bank send operations." **Wildcard matching** supports hierarchies (e.g. `*.provenance.io`).
- **Supply:** fixed (invariant-enforced, auto-corrected at block init) or floating. **Lifecycle:** Proposed → Finalized → Active → Cancelled → Destroyed. **Authorizations** via `MarkerTransferAuthorization` (authz) with transfer limits and destination restrictions.

**Attribute module + Name module** — [developer.provenance.io/docs/sdk/attribute](https://developer.provenance.io/docs/sdk/attribute/). Native identity/attribute primitive. **"A registry that allows an Address to store `<Name, Value>` pairs."** Every attribute name must first be **registered through the Name Module** — so the namespace itself is governed. A name can hold multiple values; **values are typed**.

**This is the compliance-native core, and it is the single most relevant prior art in this document for a compliance-layer design:** a KYC provider registers a root name (e.g. `kyc.pb`), issues `buyer.kyc.pb` attributes to verified accounts, and a restricted marker requires `*.kyc.pb`. **Eligibility is then enforced by the chain at transfer time, not by an application. No smart contract needed.**

**Metadata module** — [developer.provenance.io/docs/sdk/metadata](https://developer.provenance.io/docs/sdk/metadata/). "A system for referencing off-chain information. It can be used to record and validate information as well as the processes that create the information." **Scopes** (containers) → **Sessions** (instances) → **Records** (entries). **Specifications:** Scope Specs, Contract Specs, Record Specs — templates and validation rules. **Object Store Locators** connect on-chain records to off-chain encrypted data. This is how a HELOC lives on Provenance: loan documents in encrypted off-chain object storage; hashes and the process that produced them on-chain; ownership via a marker.

**Exchange module** — [docs.provenance.io/build/sdk/exchange-module](https://docs.provenance.io/build/sdk/exchange-module). Native on-chain exchange.
- **Markets are created only by governance proposal** (`MsgGovCreateMarketRequest`) — you cannot permissionlessly spin up a market.
- Ask/bid orders with **holds** on assets, price and fees; partial fills allowed for the final order only.
- Settlement: assets seller→buyer, price buyer→seller, fees to market, atomically via `MarketSettle`; **quarantine and sanctions module restrictions still apply**.
- Four fee types; **eight market permissions** (SETTLE, SET_IDS, CANCEL, WITHDRAW, UPDATE, PERMISSIONS, ATTRIBUTES).
- **Markets can require account attributes for order creation, with leading wildcards (`*.kyc.pb`).**

**HASH tokenomics:** flat fixed fees, no variable gas. Max 100B; total 94.98B; circulating 56.11B. Staking/delegation via Cosmos. The Foundation ran a delegation program, delegating **~$2.41B of its HASH treasury** in Q1 2025.

### 14.7 Governance — Figure took the Foundation

**The most consequential 2026 development for the "is this a network or Figure's ledger" question.** On **2026-01-14**, a community vote approved Figure's proposal for **Figure Technology Solutions to provide operational, technical and administrative resources to the Provenance Blockchain Foundation** and to execute community directives. Announced 2026-01-21/22. The Foundation remains a nominally independent entity with on-chain governance by HASH holders ([The Block](https://www.theblock.co/post/386526/figure-operational-role-provenance-blockchain-foundation-community-structure)).

Figure also committed to "**strengthen the tokenomics of… HASH**" so "validators and delegators are sufficiently compensated." **As of 2026-08-05, HASH is at its all-time low — that commitment has not yet produced a price effect.**

Separately, **Provenance Blockchain Labs rebranded to NUVA Labs on 2025-09-30**, citing "expanded focus on **multi-chain** asset distribution" beyond Provenance. **Mike Cagney (Figure Executive Chairman) sits on NUVA Labs' board.**

### 14.8 What is conspicuously missing on Provenance

- **Single-tenant Figure dominance is close to total.** rwa.xyz league table: **one platform — Figure**. DefiLlama: essentially all TVL is Figure Markets Exchange. **Figure built the chain, is the dominant issuer, runs the exchange, runs the ATS, issues the stablecoin, issues its own stock on it, and as of Jan 2026 operates the Foundation.**
- **Third-party issuance is thin.** infineo ($625M), Vesta Equity, "a dozen" NUVA issuers. Real, but a rounding error against Figure's $29B.
- **Minimal DeFi.** Three protocols on DefiLlama, two of them Figure's own, the third $6.3M.
- **HASH liquidity is effectively zero.** **$4,225 in 24-hour volume**, at all-time low, −78% YoY, while TVL grew 15.5×. **The token captures none of the network's economic growth.**
- **Low developer ecosystem.** Grants exist ([provenancelabs.org/build](https://provenancelabs.org/build)) but the modules are Cosmos-Go, the docs live across two competing sites (docs.provenance.io and developer.provenance.io) with URL drift, and there is no visible independent builder cohort.
- **"Network" or private ledger?** The strongest counterargument to "it's Figure's private ledger": it is genuinely open-source, permissionless-to-validate, 70+ validators, HASH-holder on-chain governance, and third parties *can* and do issue. The strongest argument for: Figure originates the assets, buys them, trades them, rates them into its own securitizations, provides the stablecoin, runs the ATS, and now staffs the Foundation. **Technically a public chain; economically a single-tenant one.**
- **The tell that matters most:** when Figure wanted retail distribution for its RWA yield, it launched **PRIME on Solana**, not Provenance — with Kamino Finance as exclusive on-chain credit partner, via the Hastra liquidity protocol, monetizing "$1B+ a month in on-chain loan originations" ([investors.figure.com](https://investors.figure.com/news-releases/news-release-details/figure-and-leading-crypto-partners-launch-rwa-consortium-onchain)). **Figure's own choice, for its own distribution problem, was another chain.**

### 14.9 Twelve-month trend

| Metric | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| DefiLlama chain TVL | $101.2M | **$1.572B** | **+1,454%** |
| HASH price | $0.0293 (2025-08-06) | $0.00764 | **−74%** |
| HASH 24h volume | — | **$4,225** | ~zero |
| rwa.xyz Distributed | — | $21.84M | **−90.85% in last 30d** |
| rwa.xyz Represented | — | $20.80B | +6.53% 30d |
| Cumulative originations | ~$16B (to Jun 2025) | ~$29B | **+81%** |
| Quarterly marketplace volume | $1,838M (Q2 25) | **$4,259M (Q2 26)** | **+132%** |
| YLDS outstanding | $4M (Jun 25) | **$556M** | **+13,800%** |
| Democratized Prime lender supply | $5M (Jun 25) | $522M | +10,340% |
| FIGR stock | IPO $25 (Sep 11) | $27.64 | +11% vs IPO, **−63% from Jan peak** |
| Rated HELOC securitizations | — | **30+** | 10 deals in 2026 alone |
| Foundation control | independent | **Figure-operated (Jan 2026)** | — |

**Read: the *business* had an outstanding year. The *token* had a catastrophic one. The chain got less independent, not more.**

### 14.10 Canton vs Provenance, head to head

| | **Canton** | **Provenance** |
|---|---|---|
| rwa.xyz Represented | **$379.44B** | $20.80B |
| rwa.xyz **Distributed** | **$0.00** | **$21.84M** |
| rwa.xyz RWA holders | **0** | 189 |
| rwa.xyz 30d RWA transfer vol | **$0.00** | $2.08M |
| **DefiLlama chain TVL** | **$197,650** | **$1,572,328,389** |
| Protocols on DefiLlama | 2 | 3 |
| Token mcap | **$4.27B** (#22) | $428M (#105) |
| Token 24h volume | $18.67M | **$4,225** |
| Token vs ATH | −44% | **−87%** |
| Consensus | BFT synchronizer, proof-of-stakeholder | Cosmos SDK / CometBFT PoS |
| Contract language | Daml | Cosmos modules + CosmWasm |
| Public verifiability | **None by design** | Full (standard Cosmos explorer) |
| Governance | Canton Foundation (Linux Fdn), DTCC + Euroclear co-chairs, 13–50 SVs | HASH holders on-chain; **Foundation operated by Figure since Jan 2026** |
| Concentration | Broadridge = 100% of tracked RWA | Figure ≈ 100% of TVL |

**Canton's token is 10× more valuable than Provenance's. Provenance's chain has ~7,950× more measurable on-chain TVL. Both are ~100% dependent on a single institution.**

**Canton** is the better-funded, better-connected, more institutionally credentialed network — DTCC, Euroclear, Goldman, Circle, Chainlink, Moody's, HSBC and BNP all arrived within twelve months, and its Daml sub-transaction privacy model is a genuine technical answer to why banks will not use Ethereum. But its measurable on-chain footprint is **one Broadridge repo feed, zero holders, zero transfer volume, and $197,650 of DefiLlama TVL**, and its $379B headline is a **daily flow figure sitting in an asset-value field**. Everything institutional is either a pilot, an investment, or a 2026 go-live date.

**Provenance** has the opposite profile: a smaller, unglamorous, single-tenant chain that nevertheless grew real TVL **15.5× in twelve months**, runs a genuinely compliance-native module stack (Marker + Attribute + Name + Metadata + Exchange) that encodes KYC and transfer restrictions at the protocol layer, and carries an actual profitable public company with $29B of lifetime originations, 30+ rated securitizations, an SEC-registered stablecoin at $556M, and the first SEC-registered blockchain-native stock. Its problems are that Figure **is** the network — and got more so in January 2026 — its token is at all-time lows with **$4,225 of daily volume**, and Figure took its own retail RWA product to Solana.
---

## 15. Stellar

*The ledger-level-compliance chains (Stellar, XRPL, Algorand) are grouped next. All three encode transfer control in the ledger itself rather than in application code — the closest architectural precedent to a compliance-native design, and the clearest evidence of what that does and does not buy you.*

### 15.1 Total RWA value and composition

**$3,066,679,916 distributed / $78,617,487 represented / 70 assets / 19,191 holders / stablecoin mcap $389,671,995** — [app.rwa.xyz/networks/stellar](https://app.rwa.xyz/networks/stellar), 2026-08-05. Rank **#4, 8.19% of global distributed RWA**. RWA 30D transfer volume **$396.10M, down 52.59%** — value is accumulating faster than it moves. The `transferability` field confirms `pct_transferable: 0.975`.

| Asset class | Assets | Holders | Value |
|---|---|---|---|
| U.S. Treasury Debt | 16 | 5,305 | $1,166,387,419 |
| Active Strategies | 6 | 6,989 | $827,560,475 |
| Corporate Credit | 4 | 1,700 | $513,210,469 |
| non-US Govt Debt | 6 | 3,685 | $481,817,997 |
| Stablecoins | 17 | 678,717 | $390,052,445 |
| Real Estate (Represented) | 7 | **0** | $71,712,800 |
| Asset-Backed Credit | 21 | 16 | $37,196,750 |
| Stocks | 6 | 621 | $26,760,216 |
| Private Equity | 1 | 100 | $17,121,200 |
| Commodities | 1 | 657 | $1,959,673 |
| Diversified Credit | 2 | 118 | $1,570,404 |

Platform league table: **Spiko 9 assets $1,345,696,562 (43.88%)** · Franklin Templeton (BENJI+gBENJI+sgBENJI) 3 $559,782,147 (18.25%) · Ondo USDY 1 $533,740,284 (17.40%) · **Realiz 1 $500,000,000 (16.30%)** · Circle 2 $332,042,447 · RedSwan 7 $71,712,800 · WisdomTree 16 $38,002,249 · Figure 1 $25,102,393 · Rivool Finance 4 $24,447,266 · Centrifuge 4 $20,257,751 · Etherfuse 5 $17,651,188 · SG-FORGE 1 $17,296,087.

**Top four platforms = 95.84% of Stellar's distributed RWA.**

**Correcting a common premise: Stellar is no longer BENJI-concentrated.** BENJI's Stellar supply verified at **474,926,766.48 tokens at NAV $1.00** ([app.rwa.xyz/assets/BENJI](https://app.rwa.xyz/assets/BENJI)); independently confirmed on-chain via stellar.expert at 474,715,749.99 for issuer `GBHNGLLIE3KWGKCHIKMHJ5HVZHYIK7WTBE4QF5PLAKL4CJGSEU7HZIW5` (a 0.04% difference).
- **BENJI alone = 15.49% of Stellar's distributed RWA**; the full Franklin suite = 18.25%.
- Stellar holds **65.9% of BENJI's $720,803,558 global supply**, but **Stellar is no longer Franklin's largest chain**: BNB Chain holds $1,517,025,854 (59.6%) vs Stellar $559,782,147 (22.0%).
- **Spiko is the real concentration story at 43.88%.** DefiLlama independently reports Spiko at **$1,381,367,412 on Stellar** out of $2,266,265,803 globally — **61% of Spiko's worldwide book is on Stellar**. Spiko's own dashboard shows $2.27B AUM, 11,738 users ([data.spiko.io](https://data.spiko.io/)).
- Spiko's largest product, **eurSAFO** (Spiko × **Amundi** Overnight Swap Fund, EUR), is **$718,888,980 with 6,592 holders**, inception **2026-03-19** — five months old and already Stellar's biggest asset.

**The $500M single-holder asset.** Realiz's **"VuMe Bond 2030" (TPT30): $500,000,000, NAV $1.00, 500,000,000 tokens, exactly 1 holder, 0 monthly transfers, $0 monthly volume, 1 active address** ([app.rwa.xyz/assets/TPT30](https://app.rwa.xyz/assets/TPT30)). Inception **2026-02-23**. ISIN CH1509100140. Token standard **SEP-41**. Luxembourg Securitisation Law / CSSF. Min investment $100,000, non-U.S. accredited only. Crypto custodian **Bank Frick**. Underlying is corporate credit tied to **TPT Global Tech Inc. (OTC: TPTW)**, an OTC microcap. **This is 16.30% of Stellar's headline RWA number, held by one wallet, that has never moved. Ex-TPT30, Stellar's distributed RWA is ~$2.57B.**

**Stablecoin discrepancy resolved:** DefiLlama reports $898,184,800 peggedUSD on Stellar vs rwa.xyz's $389.7M. The gap is that **DefiLlama classifies Ondo USDY ($532.8M) and YLDS ($25.1M) as stablecoins** while rwa.xyz counts them as RWAs. Netting those out reconciles the two. Stellar DefiLlama chain TVL $213–218M.

### 15.2 What is deployed

**Money market / treasury funds.** **Spiko** (9 funds, France, UCITS 2009/65/EC): eurSAFO $718,888,980 / 6,592 holders; EUTBL $460,094,099 / 2,304; SAFO (USD) $77,955,423 / 255; USTBL $41,634,458 / 333; gbpSAFO $28,307,643 / 129; UKTBL $16,407,530 / 358; plus Cash & Carry EUR/USD and chfSAFO. The SAFO family generates yield via "fully collateralized total return swaps with Tier 1 bank counterparties." Spiko works with **Crédit Agricole** for fund safekeeping.

**Franklin Templeton**: BENJI ($474.9M, 1,101 Stellar holders, inception 2021-04-06, '40 Act/SEC); **gBENJI** ($54.7M, 9–12 holders, inception 2025-02-12, Luxembourg UCITS/CSSF, min $1,000,000); **sgBENJI** ($30.1M, 11 holders, inception 2025-10-18, Singapore SFA/MAS, min $20). Franklin launched "the first tokenized UCITS fund in Luxembourg (2024) and first retail tokenized fund in Singapore (2025), **both on Stellar**" ([stellar.org](https://stellar.org/press/franklin-templeton-stellar-development-foundation-mark-five-years-of-benji-the-first-u-s-registered-tokenized-money-market-fund), 2026-04-30). BENJI suite AUM **$1.98B as of 2026-04-29**; cumulative P2P transfer volume $211M as of 2026-03-31.

**Ondo USDY** $533,740,284, 1,535 holders; Stellar asset record created 2025-08-28; **Stellar is Ondo's #2 chain**. OUSG is not on Stellar. **WisdomTree** 16 funds, $38,002,249 — the most assets of any chain but only 4.7% of WisdomTree's $804.7M; flagship WTGXX has **<0.2% of its $765M on Stellar**; uses Stellar's **Regulated Assets** standard, partnered with **DTCC Digital Assets** and **Fireblocks**. **Centrifuge / Janus Henderson Anemoy**: JAAA and JTRSY plus **deJAAA/deJTRSY** — "deRWA tokens: a freely transferable, fully onchain wrapper… composable across DeFi" — launched on Stellar 2025-09-17 with a **$20M anchor investment**.

**Sovereign / EM debt.** **Etherfuse** (5 assets, $17.65M, 1,667 holders; **Stellar is Etherfuse's #1 chain at 94% of value**): USTRY $12.33M, CETES (Mexican treasury certificates), TESOURO (Brazil), KTB, EUROB. **Anchorage Digital added institutional custody for CETES on Stellar 2026-06-15.** **USDM1 — Republic of the Marshall Islands sovereign bond**, "the first digital secured sovereign debt instrument issued natively on the blockchain, backed one-to-one by short-dated U.S. Treasuries… issued under New York law, with collateral held by an independent US-based trustee." Structured by **Cleary Gottlieb** as a fully collateralized Brady bond with waiver of sovereign immunity. Custodian **Anchorage Digital Bank**. Total $1,278,271, 480 holders. Used for **quarterly Universal Basic Income disbursements** — December 2025 saw "the world's first nationwide onchain universal basic income disbursement."

**Credit / real estate.** Realiz VuMe Bond 2030 (above). **RedSwan Digital Real Estate** — 7 tranches, $71,712,800, **0 holders each**, all classified Represented; this is the bulk of Stellar's represented bucket. **Rivool Finance** — Brazilian agribusiness credit, 4 assets, $24,447,266, **14 holders total, $0.00 monthly transfer volume**. **Figure YLDS** — $25,102,393 on Stellar but only **7 holders**; **237 trustlines exist but only 9 are authorized**; launched 2026-05-05. **Figure's Provenance-based assets (FIGR_HELOC $20.8B, FGRS) are not on Stellar — Stellar gets exactly one Figure product.** **SpaceX Bond (Cometum/NYALA)** — $17,121,200, 100 holders, Stellar-only, inception 2026-03-10, German eWpG, custodian **Tangany**.

**Stablecoins / payments.** **USDC $328,423,931 / 655,193 holders** (2,313,351 trustlines, 110,156,091 lifetime payments); Stellar = 0.46% of USDC's global supply; **Circle CCTP went live on Stellar 2026-05-19.** PYUSD $7,902,125 / 5,338 holders; EURCV (SG-FORGE) $17,296,087 / **5 holders**; AUDD $4,620,844; **EURAU** (AllUnity — a DWS / Flow Traders / Galaxy JV) launched 2026-04-13. **USDG / Global Dollar is NOT on Stellar** — Paxos's realized Stellar deployment is PYUSD. **MoneyGram**: ~500,000 retail locations, 200+ countries, 50M+ customers; launched its own **MGUSD** stablecoin on Stellar ~2026-06-10 and became a **Tier 1 Stellar validator 2026-07-16**. **Matrixdock XAUm** confirmed 2026-06-24, LBMA gold, custodians Brink's and Malca-Amit, reserves audited by Bureau Veritas; **SDF made a direct investment in XAUm as treasury diversification**; realized on-chain size so far **$131,856**. **Stellar Aid Assist / UNHCR** live for Ukraine cash assistance; fees "approximately 1 US cent per 10,000 transactions."

**Unverified:** Mykobo, Cowrie, Fasanara — no press release, news item or rwa.xyz entry found for any of the three. **Untangled Finance** is present but negligible at $151,524.

### 15.3 Ledger-level compliance primitives

**Asset authorization flags**, set on the *issuing account* via `set_options` — [developers.stellar.org/docs/tokens/control-asset-access](https://developers.stellar.org/docs/tokens/control-asset-access):

- **`AUTH_REQUIRED_FLAG` (0x1)** — *"an issuer must approve an account before that account can hold its asset."* The holder creates a trustline; the issuer approves it via `SetTrustLineFlags`. Two authorization levels: `AUTHORIZED_FLAG` (transact freely, place orders, deposit to liquidity pools) and `AUTHORIZED_TO_MAINTAIN_LIABILITIES_FLAG` (maintain/cancel existing orders, withdraw from pools, but not otherwise transact).
- **`AUTH_REVOCABLE_FLAG` (0x2)** — *"an issuer can revoke an existing trustline's authorization, thereby freezing the asset held by an account… and cancels the account's open orders."* Downgrading to limited authorization freezes transfers *without* cancelling open orders — *"useful for issuers of regulated assets who need to authorize transactions on a case-by-case basis."*
- **`AUTH_CLAWBACK_ENABLED_FLAG` (0x8)** — *"any subsequent trustlines established with this account will have clawbacks enabled."* **Requires `AUTH_REVOCABLE` also set.** Applies only to trustlines created after the flag is set.
- **`AUTH_IMMUTABLE_FLAG` (0x4)** — locks out the other flags permanently and prevents account merge.

**The documented "authorization sandwich"** for per-transaction approval: the issuer wraps a payment in `SetTrustLineFlags` operations — authorize A, authorize B, payment, downgrade B, downgrade A — all atomic in one transaction, so *"A and B are only authorized for the specific, pre-approved payment operation."*

**Verified on-chain — who actually uses these flags:**

| Issuer | auth_required | auth_revocable | clawback_enabled |
|---|---|---|---|
| **Franklin Templeton BENJI** (`GBHNG…HZIW5`) | **true** | **true** | **true** |
| **Circle USDC** (`GA5ZS…KZVN`) | false | true | false |

Franklin Templeton uses the full stack — plus **15 signers with a high threshold of 6** on the issuing account. Circle can freeze but cannot claw back and does not gate holding.

**Asset-code squatting is a real, unmitigated problem.** A stellar.expert search for `BENJI` returns **10 distinct issuers** of that code — including impostors on domains `etfs.stellarlistings.org`, `stellarhub-network.com`, `lobstr.co`, and `franklintempleton.reallumens.com` (deliberately mimicking Franklin's domain). One fake has 1,124 trustlines. **Stellar has no ledger-level namespace protection**; assets are identified only by code+issuer, and wallets must rely on curation.

**SEP-8 Regulated Assets** — [stellar.org/protocol/sep-8](https://stellar.org/protocol/sep-8) (Active, v1.7.4). *"Regulated Assets are assets that require an issuer's approval (or a delegated third party's approval, such as a licensed securities exchange) on a per-transaction basis."* Requires an issuer with `AUTH_REQUIRED` **and** `AUTH_REVOCABLE`, a SEP-1 `stellar.toml` advertising `regulated=true` / `approval_server` / `approval_criteria`, and an **Approval Server** returning one of five responses: **Success, Revised** (*"an approval service could respond with a different transaction"*), **Pending**, **Action Required**, **Rejected**. WisdomTree is the named production user.

**SEP-12 KYC API** — [stellar.org/protocol/sep-12](https://stellar.org/protocol/sep-12) (Active, v1.15.0). Standard REST interface for uploading KYC data to anchors; uses SEP-9 field definitions, SEP-10/SEP-45 auth; supports binary/image data and **complete data erasure**. **SEP-24** (interactive deposit/withdrawal) and **SEP-31** (payments between two financial accounts outside Stellar) consume it.

**Trustlines** are the base primitive: an account must explicitly opt in to hold an asset (no unsolicited token spam), each trustline carries a limit and authorization state, and each costs a base reserve.

**Soroban / Stellar Asset Contract** — [developers.stellar.org/docs/tokens/stellar-asset-contract](https://developers.stellar.org/docs/tokens/stellar-asset-contract). Every classic asset has a reserved SAC address; the issuer becomes the initial admin. It implements **SEP-41** (ERC-20-like). Critically, **classic compliance semantics carry into smart contracts**: transfers only succeed if `AUTHORIZED_FLAG` is set; clawback requires `TRUSTLINE_CLAWBACK_ENABLED_FLAG`; for contract addresses, if the issuer has `AUTH_REQUIRED_FLAG` the contract must be explicitly authorized via `set_auth` before receiving a balance — *"allowing asset issuers to have the same control in Soroban as they do in Stellar classic."* As of **Protocol 26 ("Yardstick", CAP-73)** the SAC's `trust` function lets a contract create a missing trustline mid-invocation.

**Token-standard fragmentation is real:** BENJI-suite, Spiko, deRWA, JAAA and USDM1 use the SAC; JTRSY and TPT30 use SEP-41; USDC is a classic asset. **There is no single RWA token standard on Stellar.**

**Custody verified:** Anchorage Digital (CETES, USDM1), Tangany (SpaceX Bond), Fireblocks (WisdomTree via DTCC Digital Assets), Bank Frick (TPT30). Regulated venue: **21X** (EU DLT Pilot Regime) integrated 2025-12-18. Transfer agents: NYALA (SpaceX Bond), MI Financial Services DAO LLC (USDM1). **Stellar has no native on-chain identity standard — SDF instead invested $1M in Ascend (2026-05-04) to port Ethereum's ERC-3643 to Stellar.**

### 15.4 Ecosystem programs and funding

- **Stellar Community Fund** — **42M XLM awarded cumulatively, 656 awarded submissions, 242 Startup Camp teams** ([communityfund.stellar.org](https://communityfund.stellar.org/)). Build Award up to **$150,000 in XLM**; Soroban projects get free audits via the Soroban Audit Bank. Rounds 42–43 allocated **$5.5M across 55 companies**. **No RWA-specific track.**
- **Grants menu** ([stellar.org/grants-and-funding](https://stellar.org/grants-and-funding)): **Matching Fund up to $500,000**; Marketing grants up to $500,000; Academic research grants up to $150,000; bug bounty up to $250,000 XLM.
- **SDF Enterprise Fund** — *"our portfolio totaling over $100m."* No application process. Published portfolio: Puntored, Aku Fintech, Shift Markets, **Etherfuse**, Chipper Cash, Bitwave, Arf, Huma Finance — **Etherfuse is the only RWA issuer on the list**. Named deals: NetXD $10M (2022-10-28), Arf (2023-03-21), Allbridge (2023-07-11). SDF investments in Bitbond, Mykobo, Fasanara: **unverified**.
- **RWA-specific SDF investments (2026):** **Ascend — $1,000,000 (2026-05-04)**, for ERC-3643 identity-aware permissioned credit vaults; **Matrixdock XAUm — direct investment (2026-06-24)**, amount undisclosed.

### 15.5 What Stellar pitches

[stellar.org/use-cases/tokenization](https://stellar.org/use-cases/tokenization) — note **stellar.org/rwa returns 404**:

> "Explore tokenized treasuries, stablebonds, and payment assets from leading issuers on the Stellar network. **The Stellar blockchain has been trusted for over a decade** to provide stable and more secure access to the global financial system."
> "With a **global distribution ecosystem that reaches 180 countries**…"
> **Native asset controls** — "Manage transactions with built-in controls for approving, revoking, and freezing assets."
> **Global distribution channels** — "Expand your asset's reach… through a global ecosystem of off-ramps, wallets, and banking partners."
> "The **Stellar connector for Hyperledger Cacti** provides a seamless and powerful bridge that brings controlled access, enhanced privacy, and compliance to a public blockchain."
> "**Stellar Asset Sandbox** — makes it easy for issuers to explore the tokenization process on the Stellar testnet, **with no code required**."

Testimonials: Charles Cascarilla (Paxos CEO), Guillaume Chatain (SG-FORGE CRO), Rachel Mayer (Circle VP Product). Site-wide banner on every stellar.org page: **"DTCC chose Stellar — The backbone of U.S. securities settlement is tokenizing real-world assets on the Stellar network."** Denelle Dixon (SDF CEO): *"Stellar is the network regulated institutions choose to tokenize real-world assets"* (2026-07-15). SDF blog theses: **"Distribution is the last constraint"** (2026-06-24) and **"Boring is a feature"** (2026-07-28, citing *"99.998% availability across twelve years"*).

### 15.6 Institutional partnerships

**DTCC — the largest item.** Announced **2026-05-27** ([stellar.org/case-studies/dtcc](https://stellar.org/case-studies/dtcc)); corroborated by PR Newswire, Finextra, Traders Magazine and CoinDesk the same day.
- Builds on the **SEC No-Action Letter DTC received in December 2025** authorizing it to tokenize DTC-custodied assets.
- **DTC-tokenized assets expected on Stellar in H1 2027.**
- Asset classes under evaluation: **Russell 1000 constituents, ETFs tracking major indices, U.S. Treasury bills/bonds/notes.**
- **Nadine Chakar, MD & Global Head of DTCC Digital Assets:** *"Stellar's proven track record with institutional assets onchain is an important factor in our evaluation of blockchain networks. Its emphasis on compliance, transaction throughput, and low-cost operations meets our rigorous standards."*
- The release title says **"as DTC Advances its Multi-Chain Strategy"** — **Stellar is not exclusive.**

Other dated milestones: 2025-08-28 Ondo USDY record created · 2025-09-17 Centrifuge deRWA debuts with $20M anchor · 2025-09-18 RedSwan $100M tokenized real estate · 2025-12-18 **21X** integrated (EU DLT Pilot Regime venue) · Dec 2025 Marshall Islands ENRA nationwide onchain UBI via USDM1 · 2026-02-11 Franklin Templeton × Binance off-exchange collateral using tokenized MMFs · 2026-02-23 VuMe Bond 2030 ($500M, 1 holder) · 2026-02-25 **Kenanga Group launches Malaysia's first tokenised money market funds on Stellar** · 2026-03-10 SG-FORGE EURCV on Stellar · 2026-03-19 Spiko × Amundi inception · 2026-04-13 EURAU launches · 2026-04-30 Franklin/SDF mark 5 years of BENJI ($1.98B suite AUM) · 2026-05-04 SDF invests $1M in Ascend · 2026-05-05 Figure launches YLDS · **2026-05-12 Stellar to power Bermuda's plan to become the world's first fully onchain economy** · 2026-05-19 Circle CCTP live · **2026-05-27 DTCC** · 2026-06-15 Anchorage adds CETES custody · 2026-06-24 Matrixdock XAUm + SDF investment · **2026-07-15 Tradable agrees to bring up to $1 BILLION in tokenized private credit to Stellar** · 2026-07-16 MoneyGram, Figure Markets and Range join as Tier 1 validators · **H1 2027 DTC-tokenized assets expected live.**

Also: **Nonco** executed "an industry-first derivatives transaction" using **BENJI as tokenized collateral** with SwapGlobal.

SDF's own trajectory: RWA **$785M (YE 2025) → $1B (Jan 2026) → $2B (Apr 2026) → $3B (Jun 2026)**; Q2 2026 stablecoin transfer volume $11.4B, up 72% QoQ; 10.7M active accounts; 2,968 monthly active developers.

### 15.7 What is conspicuously missing on Stellar

1. **RWA is held, not used — composability is near zero.** Verified on-chain lifetime DEX trades: **BENJI 0. sgBENJI 0. YLDS 0.** Only USDY has real activity (340,686 trades).
2. **No lending market accepts tokenized funds as collateral.** Blend Pools V2's entire $127.5M reserve set is XLM $113,669,050 · USDC $12,974,143 · EURC $831,039 · CETES $53,859 · TESOURO $13,941 · AQUA $2,687 · PYUSD $248 · USDGLO $67. **No BENJI, USDY, JAAA, JTRSY, deJAAA, deJTRSY, YLDS, WTGXX, EUTBL or eurSAFO in any pool. RWA collateral = $67,800, i.e. 0.05% of Blend's TVL.** And **89% of Blend is just XLM** — Stellar DeFi is largely XLM recursion.
3. **~0.11% of Stellar's RWA has any DEX liquidity.** Aquarius RWA-related pool assets total ≈$3.36M against $3.15B outstanding.
4. **Centrifuge built deRWA wrappers explicitly to fix this** — and they hold only $4.87M and $4.90M on Stellar, appearing in zero lending pools.
5. **Microscopic holder counts on the largest assets:** TPT30 **1**, gBENJI **9**, sgBENJI **11**, YLDS **7**, EURCV **5**, RedSwan tranches **0 each**. Platform-level monthly active addresses: Franklin **26**, WisdomTree **27** (with $8,217 monthly transfer volume, −88.56%), Rivool **$0.00**, Realiz **$0.00**.
6. **Securitize has never deployed on Stellar.** Its network list spans 17 chains including Algorand, Aptos and TRON — but no Stellar. **This structurally excludes BlackRock BUIDL from Stellar.** Also absent: **Superstate**, **Paxos USDG**, Hashnote.
7. **Tradable's $1B is an agreement, not a deployment.** rwa.xyz still shows Tradable's 48 assets / $2.18B entirely on **ZKsync Era**, with zero Stellar presence.
8. **No native identity standard** — SDF paid $1M to port Ethereum's ERC-3643. **Confidential Tokens were still a "Developer Preview" as of 2026-06-29.**
9. **Asset-code squatting** — 10 issuers of "BENJI," several deliberately impersonating Franklin Templeton.
10. **DeFi TVL $218M is 14.4× smaller than the RWA sitting on top of it.**
11. **No RWA grant track exists.**

### 15.8 Twelve-month trend

Archived baseline ([2025-08-06](http://web.archive.org/web/20250806233549/https://app.rwa.xyz/networks)): Stellar **#5: 9 RWA assets, $450,507,702 excl. stablecoins, 3.5% market share, 2,285 RWA holders; 7 stablecoins, $208,694,989, 526,467 stablecoin holders.**

| Metric | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| Rank | #5 of 27 | **#4 of 38** | ↑1 |
| RWA value (ex-stables) | $450,507,702 | $3,145,297,403 | **+598.2%** |
| RWA assets | 9 | 70 | +678% |
| RWA holders | 2,285 | 19,191 | **+740%** |
| Market share | 3.5% | 8.19% | +134% |
| Stablecoin mcap | $208,694,989 | $389,671,995 | +86.7% |
| Stablecoin holders | 526,467 | 678,717 | +28.9% |
| DefiLlama TVL | $127,913,011 | $213,042,717 | **+66.6%** |

**Stellar is the only one of the four ledger-compliance chains that grew on every axis.** Caveat: ~$500M of the increase is TPT30 (1 holder, 0 transfers) and ~$1.35B is Spiko, whose largest fund is five months old.

---

## 16. XRP Ledger

### 16.1 Total RWA value and composition

**$368,820,221 distributed / $4,057,534,447 represented / 373 assets / 4,064 RWA holders / stablecoin mcap $901,455,409** — [app.rwa.xyz/networks/xrp-ledger](https://app.rwa.xyz/networks/xrp-ledger). **Only 8.33% of XRPL's RWA is transferable** (`pct_transferable: 0.0833`). RWA 30D transfer volume **$18.15M, down 96.88%**.

| Asset class | Assets | Holders | Value |
|---|---|---|---|
| **Commodities** | 10 | **23** | **$2,509,845,555** |
| Asset-Backed Credit | 330 | 41 | $1,208,341,968 |
| Stablecoins | 7 | 60,244 | $901,403,439 |
| Corporate Credit | 12 | 19 | $337,487,192 |
| US Treasury Debt | 4 | 12 | $283,038,747 |
| Private Equity | 2 | 15 | $58,735,698 |
| Active Strategies | 2 | 2 | $21,302,505 |
| Real Estate | 12 | **3,951** | $7,603,001 |

Platform league table: Justoken $2,229,136,800 (1 asset) · CRX Digital Assets $1,018,984,504 (88) · RLUSD $850,688,750 (1) · VERT Capital $438,289,828 (9) · Ctrl Alt $288,311,757 (21) · Ondo $212,575,136 (1) · Mercado Bitcoin $88,554,828 (244) · Archax $55,385,698 (3) · Zeconomy $40,356,901 (1) · Braza Crypto $35,224,209 (2) · OpenEden $30,106,711 (1) · Asseto $24,652,505 (3).

**Critically: 3,951 of XRPL's 4,064 RWA holders (97%) are Ctrl Alt Dubai real-estate holders. The entire rest of XRPL's RWA base is 113 addresses.**

### 16.2 What the $4.06B "represented" actually is — one issuer

**JMWH by Justoken = $2,229,136,800 = 54.94% of represented value and 50.36% of all XRPL RWA.** It is **tokenized megawatt-hours of Latin American electricity**. rwa.xyz verbatim: *"JWMH is a digital asset where each token represents one real megawatt-hour (MWh) of energy backed by the energy companies… green energy traceability backed by real-world."*

**Verified directly on XRPL mainnet** (`gateway_balances` on issuer `r976xbKc6om7WYTFwZHByvxnYFi1y5hJXH`, ledger 106080633):
- Obligations `{"4A4D5748…": "37152280"}` — hex `4A4D5748` = ASCII **"JMWH"**. **37,152,280 tokens outstanding, matching rwa.xyz exactly.**
- **Implied unit price = $2,229,136,800 ÷ 37,152,280 = exactly $60.00/MWh.**
- **37.15 TWh notional.** For scale, **Argentina's total annual electricity production is 153.13 TWh. This single token represents ~24% of Argentina's entire yearly national power output.**
- `account_lines`: **65 trustlines, of which exactly 19 carry a nonzero balance.** Top holder holds 23.01%; top 5 hold 73.08%.
- Issuer flags: `lsfDefaultRipple` + `lsfAllowTrustLineClawback`. **No `lsfRequireAuth` — a $2.23B asset with no ledger-level allowlist.** OwnerCount 0, no Domain set.
- **Zero transfers, ever.** 0 monthly transfers, $0 volume, 1 active address, 0 DEX sell offers, **130 lifetime issuer transactions.**

**Justoken is a real company — and this is the Algorand link.** `agrotoken.com` now **301-redirects to `https://www.justoken.com/`** (verified). **Justoken is Agrotoken's successor** — the same Agrotoken that was one of Algorand's flagship RWA projects. Its site says *"Building on the legacy of Agrotoken"*, claims "1M+ tons tokenized across 11 commodities," and names customers with on-record executive quotes from **Bunge**, **YPF Luz**, **Broto (Bradesco)** and **Landtoken**. Legal entity **UNIVERSAL DEMETER LIMITED, UK company no. 13619598**, incorporated 2021-09-14, SIC 64209 (holding company). Corroborated by El Cronista (2026-03-12): **"YPF Luz tokeniza activos energéticos por más de u$s 800 millones"** — YPF Luz, the generation arm of Argentina's state oil major, launched **Enertoken** on the XRP Ledger.

**What cannot be verified about JMWH:** no reserve attestation or audit report exists publicly; rwa.xyz names **CAMMESA** (Argentina's wholesale electricity market administrator) as "Auditor" but no CAMMESA publication or endorsement could be found; **CNV Resolución 1058/2025** authorization could not be retrieved from any primary source; the flat **$60.00/MWh** valuation has no published methodology, oracle or price source; and there is no independent confirmation that 37.15 TWh of generation is contractually committed. Growth per press: **$861M (Feb 2026) → $1.763B (Apr) → $2.229B (Aug)**.

**The rest of the represented bucket is Brazilian structured credit:** CRX Digital Assets $1,018,984,504 (88 assets, domicile **Spain**, framework "Brazilian Virtual Assets Law/BCB") + VERT Capital $438,289,828 + Mercado Bitcoin $88,554,828 = **$1,545,829,160 (34.92% of all XRPL RWA)**, with individual assets having **1–4 holders each**. **Ctrl Alt's "Diamonds" collections add $225,065,947** across 4 assets, all "Non-Regulated," no domicile, 1–2 holders.

**JMWH + CRX + VERT + Ctrl Alt diamonds = $3.45B, or 85% of represented value, from ~25 of 420 asset rows.**

**The genuinely transferable $368.8M** (excluding RLUSD, which counts in stablecoins) is just six platforms: **Ondo OUSG $212.6M (57.6%)**, Archax $55.4M, Zeconomy $40.4M, OpenEden $30.1M, Asseto $24.7M, Ctrl Alt DLD real estate $5.7M.

On-chain cross-checks: RLUSD obligations **853,057,661.66** (rwa.xyz $850,688,750; DefiLlama $853,049,655 — all agree). OUSG on XRPL **1,830,842.44 tokens** → $116.11/token, consistent with NAV. **USDC on XRPL 4,675,187.53 — about 0.005% of USDC's global supply, 14 months after launch.**

### 16.3 What is deployed

- **Ripple RLUSD** — launched **2024-12-17**; global market cap **$1,495,476,071**; XRPL 850,688,750 (56.9%) / Ethereum 644,746,284 (43.1%); 60,918 holders; monthly transfer volume $9.50B. Issuer of record **Standard Custody & Trust Company** under a **NYDFS limited purpose trust charter**. **BNY selected as primary custodian of reserves 2025-07-09**; **Deloitte** confirmed full reserve backing 2026-03-26.
- **Ondo OUSG** — launched on XRPL **2025-01-28**; $212,575,136; **5 holders**; BVI SIBA/FSC. Up **+293% since January 2026**.
- **OpenEden TBILL** — launched 2024-08-01; $30,106,711; **3 holders**; Moody's **"A"** rating. Ripple allocated **$10M** into TBILL.
- **Archax** — UK's first FCA-regulated digital securities exchange. 3 assets, $55,385,698 — but **99.99% of it is MGL**, the equity of **Montis Group Limited** (an affiliated Luxembourg CSD/post-trade company), with **2 holders and 0 monthly transfers**. **Archax's tokenized BlackRock ICS US Treasury, Fidelity ILF USD, State Street LVNAV and LGIM funds are all on Hedera and XDC — none on XRPL.**
- **Zeconomy / Guggenheim Treasury Services DCP** — announced 2025-06-10; tokenized commercial paper backed by U.S. Treasuries, **Moody's Prime-1**, maturities up to 397 days, **>$280M issued since its Sept-2024 launch**, via bankruptcy-remote SPV **Great Bridge Capital Company**, Reg D, QIBs/QPs only. Current XRPL value **$40,356,901, 2 holders**.
- **Dubai Land Department × Ctrl Alt** — announced 2025-07-15. Reece Merrick (Ripple MD MEA): *"This is the first time a government real estate registration authority in the Middle East has tokenized property title deeds on a public blockchain."* 10 DLD property tokens totalling **$5.7M**. Prypco Mint sold out a Dh1.75M villa in under 5 minutes. **Phase Two secondary market launched 2026-02-20.** Ctrl Alt holds VARA VASP licensing. **Note: Ctrl Alt puts $724.4M on Solana vs $5.7M on XRPL — 127× more.**
- **SG-FORGE EURCV** — 2026-02-18 confirmed, XRPL as its third chain after Ethereum and Solana; MiCA-compliant; $11.5M.
- **Braza Crypto** BBRL + USDB $35.2M. **Asseto** 3 assets $24.7M (HashKey/Pharos-backed). **Circle USDC** natively 2025-06-12, $3.3M.
- **Ripple acquisitions/investments:** Metaco (2023-05-17) · Standard Custody (2024-02-13) · **Hidden Road $1.25B (2025-04-08 → rebranded Ripple Prime)** · **Rail $200M (2025-08-07)** · **GTreasury $1B (2025-10-16)** · Palisade (2025-11-03) · Solvexia (2026-01-06) · **ZILO + Licuido equity stakes (2026-08-03)** — ZILO is "global transfer agency asset technology," Licuido "a tokenization solution and trading platform." **Total disclosed M&A ≈ $2.45B.** Capital raise: **$500M led by Fortress and Citadel Securities at a $40B valuation (2025-11-05)**.
- **Charter status — correcting a common framing: the OCC charter was GRANTED, not pending.** OCC **conditionally approved** a national trust bank charter on **2025-12-12** (Ripple National Trust Bank, managing RLUSD reserves under dual OCC + NYDFS oversight); the charter **went live ~2026-04-03**. **Risk:** Senator Elizabeth Warren wrote to the OCC on 2026-05-18 calling the charters granted to nine crypto firms "illegal under the National Bank Act," with a 1 June 2026 response deadline — **outcome unverified**. A Federal Reserve master account application is **unverified**.
- **XRPL EVM sidechain** — mainnet 2025-06-30, built by Peersyst, Ripple, Axelar, Cosmos, Common Prefix and XRPL Commons (Cosmos SDK + CometBFT, bridged via Axelar). **TVL $24,756.91.** VERT Capital uses it for smart contracts/metadata while settling on XRPL. **Midas mTBILL/mBASIS on XRPL EVM: unverified** — DefiLlama lists XRPL EVM among Midas's chains but reports no TVL, and rwa.xyz does not track XRPL EVM at all.

### 16.4 Ledger-level compliance primitives

Amendment statuses from [xrpl.org/resources/known-amendments](https://xrpl.org/resources/known-amendments), 2026-08-05:

| Amendment | Spec | Status |
|---|---|---|
| **Clawback** | XLS-39 | **Enabled 2024-02-08** |
| **DeepFreeze** | XLS-77 | **Enabled 2025-05-04** |
| **Credentials** | XLS-70 | **Enabled 2025-09-04** |
| **MPTokensV1** | XLS-33 | **Enabled 2025-10-01** |
| **PermissionedDomains** | XLS-80 | **Enabled 2026-02-04** |
| **TokenEscrow** | XLS-85 | **Enabled 2026-02-12** |
| **PermissionedDEX** | XLS-81 | **Enabled 2026-02-18** |
| SingleAssetVault | XLS-65 | Open for Voting — 40.00% |
| LendingProtocol | XLS-66 | Open for Voting — 37.14% |
| ConfidentialTransfer | XLS-96 | In Development |
| DynamicMPT | XLS-94 | In Development |
| PermissionDelegation | XLS-75 | **Obsolete — removed in 2.6.1 due to a bug** |
| Batch | XLS-56 | **Obsolete — removed in 3.1.1 due to a bug** |
| PriceOracle | XLS-47 | Enabled 2024-11-02 |
| DID | — | Enabled 2024-10-30 |

**Three token standards** ([xrpl.org/docs/concepts/tokens](https://xrpl.org/docs/concepts/tokens)): **trust line tokens** ("version 1," full production, DEX-tradeable, but with "edge cases"); **Multi-Purpose Tokens (MPTs)** ("version 2… in active development, but do not have full feature parity with trust line tokens"); and NFTs.

**Freezes** ([xrpl.org/docs/concepts/tokens/fungible-tokens/freezes](https://xrpl.org/docs/concepts/tokens/fungible-tokens/freezes)) — four settings:
- **Individual Freeze** (per trustline): the counterparty "can no longer decrease its balance… except in direct payments to the issuer," and their sell offers become unfunded. **They can still receive payments.**
- **Deep Freeze** (XLS-77): "further freeze one counterparty, so that they cannot **receive** those tokens, either."
- **Global Freeze** (per account, all issued tokens): cannot be scoped to one currency code — *"If you want to have the ability to freeze some tokens and not others, you should use different addresses."*
- **No Freeze**: permanent, irreversible surrender of individual-freeze and global-unfreeze ability; **can only be set with the account's master key**.
- For MPTs the equivalent is called **"locking," and individual freezes always function like deep freeze.**

**MPTs (XLS-33)** add ledger entries `MPToken` and `MPTokenIssuance`; transactions `MPTokenIssuanceCreate/Destroy/Set/Authorize`; `Payment` and `Clawback` extended to MPTs; API method `mpt_holders`. Designed to *"avoid some of the complexity inherent to the XRP Ledger's existing fungible tokens which are stored in bidirectional trust lines."*

**Credentials (XLS-70)** add `CredentialCreate` / `CredentialAccept` / `CredentialDelete`, a `Credential` ledger entry, a `CredentialIDs` field on Payment/EscrowFinish/PaymentChannelClaim/AccountDelete, and extend `DepositPreauth` to credential-based authorization. **This is XRPL's on-ledger KYC attestation primitive.**

**Permissioned Domains (XLS-80)** — *"controlled environments within the broader ecosystem… Domains do nothing on their own, but features such as Permissioned DEXes and Lending Protocols can use domains to restrict access, so that traditional financial institutions can offer services on chain while complying with various compliance rules."*

**Permissioned DEXes (XLS-81)** — *"Trading in a permissioned DEX works like trading in the open DEX, except that a permissioned domain controls who can place and accept offers."*

**Clawback** is opt-in and irreversible-to-enable: *"Clawback is disabled by default. To use clawback, you must set the `lsfAllowTrustLineClawback` flag using an `AccountSet` transaction."*

**Verified on-chain — which XRPL RWA issuers actually use these:**

| Issuer | RequireAuth (allowlist) | Clawback | Other |
|---|---|---|---|
| **Ondo OUSG** | **yes** | **yes** | Domain `ondo.finance` |
| **Ctrl Alt (Diamonds)** | **yes** | **yes** | — |
| **RLUSD** | no | **yes** | DisableMaster, RequireDestTag, DisallowXRP |
| **Justoken JMWH** ($2.23B) | **no** | yes | DefaultRipple; OwnerCount 0, no Domain |
| **Guggenheim DCP** | no | yes | — |
| **OpenEden TBILL** | no | **no** | DisableMaster only |

Ondo is the model configuration. **RLUSD is permissionless to hold** but clawback-enabled. **XRPL's single largest RWA has no allowlist.**

**Are the new primitives actually used?** 24/7 Wall St, 2026-02-27: *"The permissioned DEX is live but empty."* The one confirmed production use since is **MXNB for USD/MXN settlement (2026-06-24)**. A direct `ledger_data` scan for `credential`, `permissioned_domain` and `mpt_issuance` objects returned zero on the first page with pagination markers — **not conclusive**, but no usage could be established.

**Custody:** Ripple Custody (ex-Metaco), Standard Custody, Palisade, BNY Mellon (RLUSD reserves), Komainu (Aviva fund). **Transfer agency: ZILO** (Ripple equity stake, 2026-08-03). Prime brokerage: **Ripple Prime**, which secured a $200M debt facility from Neuberger (2026-05-11) and whose revenue tripled by 2026-07-21.

### 16.5 Ecosystem programs

- **XRPL Grants** ([xrplgrants.org](https://xrplgrants.org/)) — the four current priority use cases are explicitly *"Decentralized Finance (DeFi), **Real World Asset Tokenization (RWA)**, Payments, and Trade Finance."* Named funds: Brazil Fund, Artificial Intelligence Fund, Onchain Finance, Japan/Korea Fund. Open accelerators: **Brinc Hong Kong** and **Tenity Singapore**. Published funding level: **"$50,000 (grant) + pitch for venture funding."**
- **Total XRPL Grants funding awarded, wave count and wave dates are NOT published — unverified.** **No headline "$XXX million XRPL fund" could be verified.** The only documented dedicated fund is the **XRPL Japan & Korea Fund (2024-06-11)**: *"a significant portion of the 1B XRP will be targeted… amounting to tens of millions of dollars over time"* — no fixed figure.
- **Ripple's direct RWA balance-sheet allocations:** $10M into OpenEden TBILL (Aug 2024); $5M into abrdn Lux fund tokens via Archax (Nov 2024).
- **Institutional DeFi roadmap (2026-02-06, CoinDesk):** live = MPT standards, permissioned domains, credential-backed access; upcoming = XLS-65/66 lending, confidential transfers, EVM sidechain via Axelar. Verbatim: *"XRPL's approach has been to embed identity and control primitives at the protocol layer."*

### 16.6 What XRPL pitches

[xrpl.org/docs/use-cases/tokenization/real-world-assets](https://xrpl.org/docs/use-cases/tokenization/real-world-assets):

> "**Issue, manage, and trade real-world assets without needing to build smart contracts.**"
> **Native Compliance Capabilities** — "Automatically check investor credentials, control who can transfer assets, and keep a full record of every transaction."
> **Delegated Token Management** — "Use a robust permission system to let trusted third parties manage the token on your behalf."
> **Fast Settlement and Low Fees** — "Settle transactions in 3-5 seconds for a fraction of a cent."
> **Purpose-Built for Finance** — "out-of-the-box institutional-grade functionality, reducing development overhead and **eliminating the need for smart contracts**."
> **Proven Open-Source Technology** — "With over **3.9B transactions** processed."

Logo wall "Trusted by Leaders in Real-World Asset Tokenization": Archax, Zoniqx, Axiology, Palisade, OpenEden, Ondo, Ripple, Meld Gold, Hidden Road.

**Two notable gaps in the marketing:** (1) **ripple.com/solutions/tokenization returns HTTP 404** — Ripple's own solution line-up is Payments, Custody, Stablecoin, Prime Brokerage, Treasury Management. **Tokenization is a protocol-level pitch on xrpl.org, not a Ripple product.** (2) The general xrpl.org tokenization landing page is still NFT-centric — stats read *"20K NFTs minted"*, featured projects are xrp.cafe, onXRP and Xaman, and the newest "Related Article" is from **November 2023**.

### 16.7 Institutional partnerships

2025-09-18 **DBS** and **Franklin Templeton** to launch trading/lending powered by tokenised MMFs + RLUSD · 2025-09-23 Ripple + **Securitize** enable RLUSD functionality for **BlackRock BUIDL** and **VanEck VBILL** — *on Ethereum, not XRPL* · 2025-11-05 Mastercard / WebBank / Gemini RLUSD settlement pilot; $500M raise at $40B valuation · 2025-12-12 OCC conditional approval of Ripple National Trust Bank · 2025-12-11 Ripple–Archax publicly target **$1B+ tokenized on XRPL by mid-2026** · 2026-01-13 JMWH launches, adding $861M · 2026-01-27 XRPL crosses $2B tokenized RWA · 2026-02-11 **Aviva Investors** seeks to tokenise products on XRPL · 2026-02-18 SG-FORGE EURCV live; Permissioned DEX activated · Feb 2026 **Deutsche Bank** integrates Ripple's tech stack (clarified it will not use XRP directly); **SBI Holdings** issues a **$65M on-chain bond** · 2026-03-12 YPF Luz + Justoken >$800M · 2026-04-02 Permissioned Domains activated · 2026-04-15 Ripple + **Kyobo Life Insurance** — **Korea's first tokenised government bond settlement on blockchain** · 2026-05-03 XRPL crosses $3B · **2026-05-06 Ondo + J.P. Morgan Kinexys + Mastercard + Ripple complete the first cross-border redemption of tokenized U.S. Treasuries, settled on XRPL in 5 seconds** · 2026-07-06 Ripple receives full MiCA CASP authorisation · **2026-07-29/30 Central Bank of Ireland clears the first public-chain fund on XRPL** — Ripple and **Aviva Investors** went live with a tokenized share class of the Aviva Investors USD Liquidity Fund; custodian **BNY Mellon**, digital-asset custody **Komainu**, tokenization by **Licuido**; billed as setting an **EU compliance template** · 2026-08-03 Ripple takes equity stakes in ZILO and Licuido.

Licences: Central Bank of Ireland VASP (2023-12), DFSA UAE (2025-03), Singapore MPI (2025-12), **FCA UK (2026-01-09)**, EU EMI Luxembourg (2026-02), Australia AFSL (2026-03-11), **MiCA CASP full (2026-07-06)**.

### 16.8 What is conspicuously missing on XRPL

1. **91.7% of the headline number is not transferable.** 24/7 Wall St, 2026-02-27: *"Most of what's recorded on XRPL isn't even tradeable… **XRPL is being used as plumbing, not as a marketplace.**"*
2. **Extreme single-asset dependency.** Strip JMWH and XRPL's total RWA falls from $4.43B to **$2.20B**. Four issuers account for 85% of represented value.
3. **RWA transfer volume collapsed 96.88% in 30 days**, to $18.15M.
4. **Holder counts are microscopic.** 4,064 total, but **3,951 (97%) are Dubai real-estate holders**. Ondo OUSG has 5. OpenEden 3. Guggenheim 2. Archax MGL 2. Nearly every CRX/VERT Brazilian asset has exactly 1.
5. **Zero DeFi.** DefiLlama tracks **no XRPL protocol above $100,000**. Chain TVL $32.0M, down **73.3%** from its $119.9M peak (2025-07-18). The EVM sidechain holds **$24,757**.
6. **No general smart contracts on mainnet — and this is marketed as a virtue.** Programmability lives on a sidechain with $24.7K of TVL. Reliability note: **PermissionDelegation was removed in v2.6.1 due to a bug, and Batch was removed in v3.1.1 due to a bug.**
7. **Announced targets missed badly.** Ripple–Archax targeted "$1B+ by mid-2026"; actual is **$55.4M — an 18× shortfall** — and 99.99% of that is an affiliated company's own equity.
8. **Major RWA platforms absent:** Securitize, BlackRock BUIDL, Franklin Templeton, WisdomTree, Superstate, Hashnote, Centrifuge, Maple, Fidelity, State Street, LGIM. Where these firms touch Ripple, they do so via **RLUSD as a settlement asset on other chains**, not by issuing on XRPL. **Even Archax puts its BlackRock/Fidelity/State Street/LGIM funds on Hedera and XDC.**
9. **The largest asset has no allowlist, no attestation, no auditor report, no price oracle, no secondary market, and 19 holders.**

### 16.9 Twelve-month trend

Archived Aug-2025 row: **XRP Ledger #11: 10 RWA assets, $158,767,457 excl. stablecoins, 1.2% share, 12 RWA holders; 3 stablecoins, $65,909,543, 30,806 stablecoin holders**; 30d transfer volume $108,133,036.

| Metric | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| Rank | #11 of 27 | **#11 of 38** | flat |
| RWA value (ex-stables) | $158,767,457 | $4,426,354,668 | **+2,688%** |
| — of which transferable | (n/a) | $368,820,221 | **+132% like-for-like** |
| RWA assets | 10 | 373 | +3,630% |
| RWA holders | 12 | 4,064 | +33,767% |
| Stablecoin mcap | $65,909,543 | $901,455,409 | **+1,268%** |
| RWA 30D transfer volume | $108,133,036 | $18,150,000 | **−83.2%** |
| DefiLlama TVL | $101,310,689 | $32,062,617 | **−68.4%** |

**The honest read:** the +2,688% headline is almost entirely the arrival of "represented" registry entries — JMWH alone is $2.23B of it. On the transferable measure the growth is a respectable but far smaller **+132%**, driven by Ondo OUSG. Meanwhile transfer volume fell 83% and DeFi TVL fell 68%.

---

## 17. Algorand

### 17.1 Total RWA value

**$47,620,500 distributed / $0 represented / 2 assets / no holders reported / $0 monthly transfer volume** — rank **#19, 0.13% share**, `pct_transferable: 1.0`. [app.rwa.xyz/networks/algorand](https://app.rwa.xyz/networks/algorand).

**The league table has exactly one platform: Securitize, 1 asset, $47.6M.** That asset is **Exodus** ([app.rwa.xyz/assets/EXOD](https://app.rwa.xyz/assets/EXOD)): Exodus Movement Inc., CUSIP 30209R106, ISIN US30209R1068, type Equity, framework SEC-registered Security, USA. **Inception 2024-12-18. Token supply 8,985,000.00 · NAV/price $5.30 · total $47,620,500. Monthly transfer count 0 · monthly transfer volume $0 · holders —.** Algorand-only. Every service-provider field (manager, custodian, auditor, transfer agent, fund administrator, broker) is **blank**.

**Algorand's entire rwa.xyz RWA footprint is one tokenized common stock that has not moved in a month.**

**rwa.xyz materially undercounts Algorand.** DefiLlama tracks RWA on Algorand that rwa.xyz does not count at all: **Lofty $100,080,132** (Algorand only), **Vesta Equity $20,634,337** (Algorand only), **Meld Gold $9,356,436** (Algorand only) = **$130,070,905 — 2.7× rwa.xyz's $47.6M**. Algorand DefiLlama chain TVL **$30,169,016**; the largest single entry is the **Portal bridge at $249,467,364**, not an application.

### 17.2 What is deployed

- **Exodus (EXOD) via Securitize** — the only asset rwa.xyz counts. Securitize's own network table shows **Algorand as its 8th-largest chain at $47,620,500 / 1 asset**, far behind Ethereum $1.44B, Avalanche $970.8M, ZKsync Era $960.7M and Solana $952.9M.
- **Lofty (lofty.ai)** — fractional U.S. rental real estate. Alive and substantial: homepage reports **$100M+ total invested, $5.2M+ distributed, 40K+ investors, 100+ properties**, Y Combinator-backed. **But its public materials have gone chain-silent:** the homepage contains **no mention of Algorand**, and `lofty.ai/llms-full.txt` (its own machine-readable description) contains **zero occurrences of "Algorand" and zero of "blockchain."** Whether Lofty is still actively issuing on Algorand is **unverified**.
- **Vesta Equity** — home-equity tokenization, Algorand-only, **$20,634,337**. Site is live but **does not mention Algorand** on its homepage.
- **Meld Gold / ASA.Gold — winding down.** meld.gold carries a banner: **"Phase out of MCAU & MCAG certificates & BTC Markets delisting."** The notice (2025-06-23) states that from 2025-06-24 BTC Markets users cannot buy/sell/deposit MCAU; that **"Meld Gold will not sell new Meld Gold Certificates"**; and that residual holders are cashed out around **2026-06-30** at spot + 1%. **Meld Gold has stopped issuing.**
- **Agrotoken — GONE, and it went to XRPL.** `agrotoken.com` **301-redirects to `justoken.com`** (verified with `curl -L`). Justoken says it is *"building on the legacy of Agrotoken"* and **makes no mention of Algorand**. Justoken now issues on **XRPL and Polygon**, and **its JMWH token is XRPL's single largest RWA at $2.23B. This is a direct, documented migration of a flagship Algorand RWA project onto XRPL.**
- **Tether USDT — discontinued.** Tether announced (~2025-07-11) it would halt USDT support on Omni, Bitcoin Cash SLP, Kusama, EOS and **Algorand effective 2025-09-01**. Residual supply today: **$840,723**.
- **Circle USDC on Algorand: $35,434,457** — still live, no deprecation found. Quantoz EURQ $758,172 / USDQ $88,298; STBL $199,916; Stasis EURS $78,021.
- **Folks Finance** lending $21,935,869; xALGO liquid staking $24,774,881.
- **HesabPay, Koibanx, Republic, Travel X, World Bank/IMF pilots, Banca Sella: unverified.** **FIFA** migrated off Algorand to its own Avalanche chain.

### 17.3 Ledger-level compliance primitives

**Algorand Standard Assets (ASAs)** are protocol-native — no smart contract required ([dev.algorand.co/concepts/assets/overview](https://dev.algorand.co/concepts/assets/overview)).

**Eight immutable parameters** set at creation: `Sender` (creator), `AssetName` (≤32 bytes), `UnitName` (≤8 bytes), `Total`, `Decimals` (0–19), **`DefaultFrozen`**, `URL` (≤96 bytes), `MetaDataHash` (32 bytes).

**`DefaultFrozen`** is the key compliance lever and is **immutable**: *"If `true`, asset holdings are frozen by default in every account."*

**Four mutable control addresses**, verbatim from the docs:
- **Manager Address** — *"authorizes transactions that reconfigure or destroy an asset… it can later update the control addresses shown in this section."*
- **Reserve Address** — *"holds non-circulating units of the asset instead of the creator account."* Explicitly: *"The reserve address is an informational designation and is **not a protocol-enforced supply control mechanism**."*
- **Freeze Address** — *"can freeze or unfreeze asset holdings for specific accounts. Frozen accounts cannot send or receive the asset. If `DefaultFrozen` is set to `true`, accounts must be explicitly unfrozen before they can transfer the asset. This can be useful for workflows such as **KYC/AML approval** before allowing trading."*
- **Clawback Address** — *"can transfer assets from one account to another, provided both accounts have opted in… **often used to enforce compliance rules or recover assets when contractual conditions are violated**."*

Setting a control address to the zero address permanently renounces that power. **Opt-in is mandatory:** *"Before a new asset can be transferred to a specific account, the receiver must opt-in."* Each asset held costs the account a **0.1 ALGO minimum-balance increase**.

**Architectural contrast worth noting:** Algorand's freeze is *symmetric* (a frozen account can neither send nor receive) — equivalent to XRPL's **Deep Freeze**, which XRPL only gained in May 2025. Combined with `DefaultFrozen: true` + a Freeze Address, **Algorand has had a native allowlist model since 2019**, and its clawback is a first-class primitive rather than XRPL's opt-in flag or Stellar's trustline-scoped, forward-only version.

**ARC standards** ([dev.algorand.co/arc-standards](https://dev.algorand.co/arc-standards/)): **ARC-3** asset metadata/JSON conventions (Final); **ARC-19** *"a template substitution for URLs in ASAs… allowing mutable CID replacement"* (Final) — mutable metadata pointers, useful for documents whose contents change; **ARC-200** *"an interface for tokens to be implemented on Algorand **as smart contracts**"* (Living) — the contract-based alternative to ASAs. Others: ARC-59 (asset inbox), ARC-62 (circulating supply), ARC-73/76/83, ARC-90. **AVM box storage** is the on-chain key-value store for per-holder compliance state at scale.

**Identity/custody/oracles on Algorand: unverified.**

### 17.4 Programs and strategy

- **The Algorand Foundation's flagship 2026 announcement is post-quantum security, not RWA.** June 2026: a roadmap targeting *"broad quantum resilience by 2027,"* covering wallets, tooling and consensus, with milestones from **Q3 2026**. Headline: *"Algorand Wants to Be Quantum-Proof by 2027, Three Years Before the NSA"* (2026-06-19).
- **xGov portal** is the live community governance/funding mechanism; **AlgoKit 3.0** the developer stack; **AlgoBharat** the India program; the **Global x402 Challenge** the current hackathon.
- **No RWA-specific grant program was found.** Historical figures (the $500M Viridis fund, accelerator sizes, current grant budgets): **unverified**.

### 17.5 What Algorand pitches

[algorand.co/solutions/tokenization](https://algorand.co/solutions/tokenization) — **"Asset tokenization on Algorand · Powering a more open financial system"**:

> "Algorand provides the **institutional-grade infrastructure** to bring real-world assets (RWAs) like bonds, equities, funds, real estate, and structured products on-chain securely, efficiently, and at scale."
> "**Why tokenize on Algorand?** Many blockchains support tokens, but few can support the rigors of institutional finance."
> **Protocol-native asset issuance** — "Algorand Standard Assets (ASAs) enable asset issuance directly at the protocol layer – **without reliance on custom smart contract workarounds**. This reduces complexity and risk while enabling built-in controls, predictable fees, and security inherited from the core network."
> **Built for regulated environments** — "On Algorand, transparency and control are not trade-offs; they coexist. Assets issued on Algorand can incorporate: **Transfer restrictions / Compliance controls / Asset freezing and clawback capabilities**"
> **Performance that supports real scale** — "instant finality, high throughput (**10,000 TPS+**), and fixed **0.001 ALGO** fees."
> **Reducing risk, now and in the future** — "seamless atomic swaps for real-time, counterparty-safe settlement—strengthened by **quantum-resilient cryptography**."

**This is a genuinely strong, institution-directed pitch — and it is the sharpest contrast in this entire document against a realized footprint of one static equity token.**

### 17.6 What is conspicuously missing on Algorand

1. **One asset, zero movement.** 2 assets with one carrying value, **no holders reported**, **$0 monthly transfer volume**.
2. **Departures are the story.** **Tether left** (effective 2025-09-01). **Agrotoken left and became Justoken on XRPL**, where it is now the single largest RWA on that chain. **Meld Gold stopped issuing** in June 2025 and is cashing holders out. **FIFA** left for its own Avalanche chain.
3. **Chain-silence among survivors.** Lofty ($100M+) and Vesta Equity ($20.6M) — the two largest genuine RWA operations on Algorand — **no longer mention Algorand or blockchain anywhere in their public marketing or machine-readable documentation.**
4. **No tokenized treasury or money-market fund of any kind.** No BlackRock, Franklin Templeton, WisdomTree, Ondo, Superstate, Spiko, Janus Henderson or OpenEden. Securitize is present but with **one legacy asset**, on its 8th-largest chain.
5. **Aggregators disagree by 2.7×** — rwa.xyz $47.6M vs DefiLlama $130.1M. **Any single-source figure for Algorand is unreliable.**
6. **DeFi TVL down 60.2%** year-over-year to $30.17M.
7. **Strategic attention has moved to post-quantum cryptography and agentic commerce/x402**, not RWA — despite RWA marketing copy stronger than either Stellar's or XRPL's.
8. **The compliance primitives are excellent and almost unused.** Algorand has had `DefaultFrozen` + Freeze + Clawback since 2019 — a feature set XRPL only completed in 2025 — with essentially no institutional RWA issuance to show for it.

### 17.7 Twelve-month trend

Archived Aug-2025 row: **Algorand #8 of 27: 1 RWA asset, $259,666,500, 2.0% market share, no RWA holders, no stablecoins listed.** Issuer **Exodus**, protocol **Securitize**, asset class Public Equity.

| Metric | Aug 2025 | Aug 2026 | Change |
|---|---|---|---|
| Rank | **#8 of 27** | **#19 of 38** | **↓11** |
| RWA value | $259,666,500 | $47,620,500 | **−81.66%** |
| Market share | 2.0% | 0.13% | **−93.5%** |
| DefiLlama TVL | $75,808,028 | $30,169,016 | **−60.2%** |
| USDT supply | (live) | $840,723 | discontinued 2025-09-01 |

**Critically, the −81.66% is a share-price move, not redemptions.** The token count is **unchanged at 8,985,000**; $259,666,500 ÷ 8,985,000 = **$28.90/share in Aug 2025** vs **$5.30 today** — an **81.7% decline in EXOD's stock price**, exactly matching the RWA decline. (Labelled as inference: an independent EXOD price history could not be retrieved.)

**Algorand is the only one of these four chains that fell in rank, and it fell furthest — from #8 to #19.**

---

## 18. Tezos (and Etherlink)

### 18.1 Total RWA value

**Tezos is not tracked by rwa.xyz. Neither is Etherlink.** Confirmed by parsing the networks JSON directly — the 38 records are Algorand, Aptos, Arbitrum, Avalanche, Avalanche C-Chain, BNB Chain, Base, Canton, Celo, Ethereum, Gnosis, Hedera, HyperEVM, Ink, Intain, Liquid Network, MANTRA, Mantle, Monad, NEAR, Noble, Optimism, Pharos, Plasma, Plume, Polygon, Provenance, Robinhood, Rootstock, SEI, Solana, Stellar, Sui, TRON, Tempo, XDC, XRP Ledger, ZKsync Era. **Chains far smaller and newer than Etherlink — Pharos, Tempo, Ink, Rootstock, Intain — are tracked. Etherlink is not.** It was also absent from the Aug-2025 27-network snapshot. Worse, **rwa.xyz omits Etherlink even where assets provably exist**: the Midas platform page lists six networks down to **$0.20 on Robinhood Chain**, but not Etherlink's $126,575.

**DefiLlama (2026-08-05):**

| | Tezos L1 | Etherlink |
|---|---|---|
| Chain TVL | $18,727,522 (rank 54/461) | $15,713,993 (rank 60/461) |
| Stablecoins | $48,619,041 | $19,126,709 |
| Protocols tagged "RWA" | **0** | **3** |

**Total RWA-tagged TVL across both chains: $12,443,700** — Uranium.io $7,419,633 + Spiko $4,897,492 + Midas $126,575. **All of it is on the L2. None is on the L1.**

### 18.2 What is deployed

**Tezos L1 — a graveyard.**
- **Société Générale FORGE issued exactly one thing on Tezos: a EUR 5 million autocall EMTN structured product on 2021-04-15**, fully subscribed by Societe Generale Assurances ([sgforge.com](https://www.sgforge.com/societe-generale-issues-the-first-structured-product-on-public-blockchain/)). For scale, SG's two prior covered-bond issuances were **EUR 100m (2019) and EUR 40m (2020) — both on Ethereum**. A full read of all four pages of SG-FORGE's news archive found **no Tezos announcement since 2021**, and every subsequent multichain expansion (Solana 2024-09, XRPL 2024-11 & 2026-02, Stellar 2025-02 & 2026-03, Broadridge 2025-11, Swift 2026-01, MetaMask 2026-04, **Canton 2026-05**, Boerse Stuttgart 2026-05) **excludes Tezos**. **CoinVertible (EURCV/USDCV) has never been on Tezos.**
- **BTG Pactual / ReitBZ** (2019 "$1B STO", $3.3M raised): **no news of any kind after 2019**; absent from DefiLlama and rwa.xyz. **Effectively dead.** **Elevated Returns / Aspen Coin**: no trace in 2026. **Lugh (EURL)**: dead. **RealT**: never on Tezos. **Sygnum, Taurus, Tokeny, Vertalo, Equisafe**: no live Tezos RWA evidenced in 2025–26.
- The only surviving real-world-referenced asset on Tezos L1 is **Tether USDT ($42.2M)**.
- **What Tezos L1 is actually used for:** the top 25 L1 tokens by holder count (TzKT) are **almost entirely NFT collectibles** — **"McLaren F1 Collectible" editions occupy 20 of the top 25 slots** (top entry: 210,885 holders). The Foundation's own H2 2025 report states *"Gaming now drives more than **80% of active users** across the Tezos ecosystem."*

**Etherlink — where the actual RWA is.** EVM L2 on Tezos Smart Rollups, chainId 42793, built by Trilitech + Nomadic Labs + Functori; sub-500ms soft confirmations, ~$0.001 ERC-20 transactions.
- **Uranium.io / xU3O8 — the one genuinely differentiated RWA in the entire Tezos family.** Launched **2024-12-04**. *"Each xU3O8 represents a unit of ownership of U3O8 held by **Archax** as a custodian for investors."* Partners: **Curzon Uranium** (trader, >$1B transacted), **Cameco** (depository), **Archax** (custodian), built by Trilitech. Fees up to 1.1% p.a. Live: **market cap $8,613,502 · 3,149 holders · 1,600,000 oz · $5.38/oz · 24h volume $529,704**. Milestones: world's first uranium spot-price oracle (Sep 2025); **xU3O8 lending live via Morpho** (Nov 2025); Benzinga Global Fintech Award (Nov 2025); Trilitech joined the **World Nuclear Association** (Aug 2025). **Important: a TzKT query for `metadata.symbol=xU3O8` on Tezos L1 returns `[]` — the uranium is an ERC-20 on Etherlink, not on Tezos L1, despite "Powered by Tezos" marketing.**
- **Metals.io** — successor product launched **2026-03-30** by Trilitech: **xU3O8** (uranium), **VNXAU** (VNX Gold, vaulted in Liechtenstein; $5,856,255 mcap but only **110 holders**), **RARE** (a basket of hafnium, rhenium, indium, neodymium oxide, praseodymium oxide; **42 holders**), plus **xCo cobalt (27 holders)** and **xNi nickel (24 holders)**, added 2026-06-24.
- **Spiko on Etherlink** — **$4,897,492**, down from a **$14,889,903 peak on 2026-03-07 (−67.1%)**. **Etherlink is 0.216% of Spiko's $2.27B global book; Stellar is 282× larger.** Spiko's 2026 expansion went to Base/Coinbase Payments and Solana, not Etherlink.
- **Midas on Etherlink** — mMEV and mRe7YIELD launched 2025-07-15/16. TVL went **$8,346,888 (Aug 2025) → $18,293,283 peak (2025-10-30) → $126,575 today: −99.3% from peak, −98.5% YoY.** Etherlink is 0.11% of Midas's book. **This is a withdrawal, not a drawdown.**
- **Superlend — WOUND DOWN.** Markets frozen 2026-03-24; current TVL **$6,659**. **Etherlink's own official "T-Bill Savings" guide still instructs users to "Supply mTBILL on Superlend" — that guide is broken.**
- **Apple Farm** incentive programme: homepage advertises *"Season 2 is now live with over $3,000,000 in rewards"* while the **Opportunities page renders "No opportunity yet :)" — zero live incentivized pools.**

### 18.3 Compliance primitives — and the standard that was withdrawn

**There is no ledger-level freeze, clawback, or whitelist on Tezos. Confirmed against the specifications.**

**TZIP-7 (FA1.2), "Approvable Ledger"** — Final, created 2019-06-20. The complete required entrypoint set is `%transfer`, `%approve`, `%getAllowance`, `%getBalance`, `%getTotalSupply`. **No freeze. No clawback. No pause. No whitelist. No transfer restriction.** It is an ERC-20-equivalent allowance model.

**TZIP-12 (FA2)** — permissioning is explicitly *contract-level*, not ledger-level: *"FA2 allows the contract developer to choose and customize from a variety of permissions behaviors"*; *"Transfer implementations MUST apply transfer permission policy logic."* Its error surface (`FA2_TX_DENIED`, `FA2_NOT_OPERATOR`, `FA2_OPERATORS_UNSUPPORTED`, …) shows the policy is implemented in Michelson by each issuer.

**The decisive finding: the only Tezos standard ever written for permissioned securities was WITHDRAWN.** **TZIP-15, "A2 — Token Transferlist Interface"** (created 2020-05-14) — status **Withdrawn**. Verbatim: *"TZIP-015 proposes a standard for a transferlist interface: a lightweight permission schema suitable for asset allocation and transfer… Token contracts often need to control which users can perform transfers, **especially when representing permissioned assets such as digital securities.**"* **Tezos wrote the whitelist standard for security tokens and abandoned it, with no replacement. There is no Tezos equivalent to ERC-1400 or ERC-3643.**

**The standards track itself is stale.** Final — TZIPs 1, 2, 3, 5, 7, 10, 16, 21, 22. **Withdrawn — 8, 9, 11, 13 (FA1.3), 14, 15 (Transferlist), 18 (Upgradeable Contracts), 19 (DID Manager).** Deprecated — 4, 6, 20. **Last commit to the TZIP repository: 2024-12-03 — roughly 20 months ago.** Note **TZIP-19 (DID Manager) was also withdrawn — so Tezos has neither a permissioned-token standard nor an identity standard.**

**On-chain governance** remains Tezos's genuine differentiator: self-amending protocol with on-chain voting (198 bakers, 3,007 stakers, 138,846 delegators). **Ushuaia** L1 upgrade activated 2026-06-29. **Etherlink 7.0 "Ganesha"** announced 2026-07-31. **Tezos X** ([tezos.com/tezos-x](https://tezos.com/tezos-x)): testnet live May 2026; **mainnet activation planned Q3 2026 — delivered as an upgrade OF ETHERLINK, not of the L1**. **The Tezos X page contains no mention of RWA, tokenization, institutions, compliance, or capital markets.**

### 18.4 Foundation programs and money

From the **Tezos Foundation Activity Report, July–December 2025** ([PDF](https://tezos.foundation/wp-content/uploads/2026/01/Tezos_Foundation_Activity_Report_July_2025_December_2025.pdf)):
- **Treasury as of 2025-12-31: USD 530 million** — *"cash USD 29 million, bitcoin USD 230 million, XTZ USD 76 million, stability fund USD 67 million, and other assets USD 128 million."* **The Foundation holds 3× more Bitcoin than XTZ.**
- **Grants H2 2025: 20 applications approved, USD 3.1 million total** — Infrastructure $2.1M · DeFi $0.39M · Arts & Culture $0.1M · Other $0.51M. **There is no RWA line item.**
- Investments: 44 deals, USD 36M equity + USD 64M loans.
- The one genuine RWA commitment is organizational, verbatim: *"we oversaw the **evolution of the DeFi vertical into a new Capital Markets vertical**, a change that reflects the increasing institutional focus on real-world assets (RWAs)."* **A vertical rename with no disclosed budget.**

The grants page ([tezos.foundation/grants](https://tezos.foundation/grants/)) contains **zero occurrences of "RWA," "real-world," or "tokeniz."** Reporting has degraded: `tezos.foundation/annual-report/` 404s; the latest report is H2 2025 with no H1 2026; and the news page has had **two posts in ~22 months**.

### 18.5 What Tezos pitches to RWA issuers

**There is none. No RWA landing page exists on either domain.** [etherlink.com](https://www.etherlink.com/) is pitched entirely at retail DeFi: *"The fast, fair and (nearly) free L2"*, *"Ultrafast transactions — Soft confirmations in less than 500ms"*, *"(Nearly) free — At only a fraction of a cent."* **No mention of RWA, tokenization, institutions, compliance, custody, or capital markets anywhere on the homepage.** The `/defi` page frames the two RWA-adjacent strategies for retail yield-seekers: **"T-Bill Savings"** (whose steps route through the frozen Superlend) and — revealingly — **"Nuclear Speculation — Tokenized uranium unique to Etherlink,"** filed under *Speculation* alongside *"Community Speculation — These are highly risky and speculative assets."* tezos.com's ecosystem navigation is Gaming, Arts & Culture and DeFi. The Etherlink ecosystem directory has categories Infra, KYC, Dev Tools, Defi, Wallet, Social — **no "RWA" category**.

### 18.6 Institutional partnerships

**Zero new institutional RWA issuers, fund managers, banks, custodians, transfer agents or regulated venues joined Tezos or Etherlink in the last 12 months.** The only genuinely new RWA product in the period is **Metals.io — Trilitech building for itself.**

### 18.7 What is conspicuously missing on Tezos

1. **Not tracked by rwa.xyz at all** — and omitted even where assets provably exist.
2. **Zero RWA on Tezos L1.** Every "Tezos RWA" asset lives on Etherlink. "RWA on Tezos" means "RWA on an EVM L2 that settles to Tezos."
3. **No tier-one issuer anywhere.** Absent: BlackRock, Franklin Templeton, Ondo, Superstate, Hashnote, Centrifuge, Maple, Figure, Securitize, WisdomTree, Janus Henderson, Apollo, Hamilton Lane, Paxos, Backed. The two real issuers present — Spiko and Midas — treat Etherlink as **0.216%** and **0.11%** of book, and are **shrinking there while expanding on Solana, Base, Stellar and Monad**.
4. **Zero tokenized private credit, equities, real estate, or corporate/municipal bonds.** The entire non-treasury RWA surface is five commodity tokens from one company, three of which have **under 45 holders each**.
5. **No compliance primitive, and the standard was abandoned** — TZIP-15 Withdrawn, TZIP-19 (DID) Withdrawn, TZIP repo untouched since 2024-12-03.
6. **The bank left and never came back.** SG-FORGE: EUR 5m in April 2021, then five years of multichain expansion with zero Tezos.
7. **$530M treasury, $390K to DeFi in a half-year, $0 to RWA.** The response to institutional RWA interest was a vertical rename.
8. **Documentation is rotting.** Dead links include `tezos.foundation/annual-report/`, `docs.etherlink.com/network/history`, `/upgrades`, `metals.io/assets/`. Etherlink's own T-Bill guide routes users to a frozen market.
9. **Stated fairly, what works:** tokenized uranium is genuinely differentiated — real custody (Cameco depository, Archax custodian), a real trader (Curzon), 3,149 holders, $530K/day volume, an industry award, WNA membership, a working Morpho lending market, and **it grew ~10% while everything around it fell 57%. It is also worth $8.6 million.**

### 18.8 Twelve-month trend

| Metric | 2025-08-05 | 2026-08-05 | Change |
|---|---|---|---|
| **Tezos chain TVL** | $43,592,607 | $18,727,521 | **−57.0%** |
| **Etherlink chain TVL** | $36,900,627 | $15,713,993 | **−57.4%** |
| Etherlink vs ATH ($83,335,898, 2025-11-02) | — | — | **−81.1%** |
| Tezos stablecoins | $53,892,016 | $48,618,773 | −9.8% |
| **Uranium.io** | $6,758,046 | $7,419,632 | **+9.8%** |
| **Spiko (Etherlink)** | $8,572,704 | $4,897,492 | **−42.9%** |
| **Midas (Etherlink)** | $8,346,888 | $126,575 | **−98.5%** |
| **Total Etherlink RWA-tagged TVL** | $23,677,638 | $12,443,700 | **−47.4%** |
| XTZ price | — | $0.1974 | −97.8% from $9.12 ATH |

**The shape of the year:** Etherlink built a real RWA stack through mid-2025, peaked in November 2025 at $83M on the back of Apple Farm Season 2 incentives plus Curve/Gearbox/Morpho, then gave back 81% as incentives wound down. Midas left almost entirely; Spiko is two-thirds out. **Every headline number in the Foundation's own H2 2025 report is now substantially lower.** The single asset that survived is tokenized uranium — because it is a spot commodity holding rather than an incentive-chasing liquidity position.
---

## 19. Hedera

### 19.1 Total RWA value and composition

From [app.rwa.xyz/networks/hedera](https://app.rwa.xyz/networks/hedera), 2026-08-05 (the page is labelled **"Hedera BETA"** by rwa.xyz):

| Metric | Value | 30d |
|---|---|---|
| Distributed Asset Value | **$78.01M** | **−14.04%** |
| Represented Asset Value | **$72.03M** | −1.85% |
| RWA Holders | **301** | — |
| RWA 30D Transfer Volume | **$125.26K** | +60.14% |
| RWA Count | 82 (asset table paginates 93 rows) | — |
| Stablecoin Market Cap | $32.87M | **−13.71%** |
| Stablecoin Holders | 11.41K | +0.86% |
| Stablecoin 30D Transfer Volume | **$352.19M** | +1.31% |

Rank **#16** on the networks table (which reports 315 holders and $32,850,199 stablecoins — the per-network page says 301 and $32.87M; a minor internal inconsistency).

**Stablecoin activity dwarfs RWA activity by ~2,800×: $352.19M of stablecoin transfers in 30 days against $125.26K of RWA transfers.**

**Top assets** (rwa.xyz Hedera asset table, 2026-08-05):

| Asset | Platform | Class | Value | Holders | Type | Token |
|---|---|---|---|---|---|---|
| USDC | Circle | Stablecoin | $32,828,114 | 11,395 | Distributed | `0.0.456858` |
| **Altus Opportunity Fund (ALTUS)** | RedSwan | Real Estate | **$25,000,000** | **1** | Represented | `0x3b7…64e3e7` |
| **Canary HBAR ETF (Tokenized) (HBR)** | **Archax** | — | **$21,076,000** | **6** | Distributed | `0.0.10081628` |
| **abrdn Liquidity Fund (Lux) US Dollar (AAULF)** | Archax | Treasuries | $16,083,984 | 10 | Distributed | `0.0.9379434` |
| **Fidelity ILF – US Dollar Fund (AFULF)** | Archax | Treasuries | $10,528,774 | 2 | Distributed | `0.0.9379189` |
| Laser Digital Tokenised Carry Fund A (VOLTx) | KAIO | Active Strategies | $6,215,895 | 1 | Distributed | `0.0.9265302` |
| **BlackRock ICS US Treasury Fund (ABUTF)** | Archax | Treasuries | $5,567,686 | 2 | Distributed | `0.0.9379166` |
| Sedona Ranch Equity Tranche 1 (RSR) | RedSwan | Real Estate | $5,468,000 | 1 | Represented | `0.0.9939293` |
| **State Street USD Liquidity LVNAV (ASULF)** | Archax | Treasuries | $5,285,650 | 2 | Distributed | `0.0.9379174` |
| **LGIM US Dollar Liquidity Fund (ALULF)** | Archax | Treasuries | $5,283,280 | 1 | Distributed | `0.0.9379157` |
| LDV at the Maidstone (LDVM) | RedSwan | Real Estate | $4,213,600 | 1 | Represented | `0.0.9936587` |
| abrdn Liquidity Fund (Lux) Sterling (AAGLF) | Archax | Non-US Govt Debt | $3,440,674 | 1 | Distributed | `0.0.9350212` |
| The Carmen Hotel (RSC) | RedSwan | Real Estate | $3,000,000 | 1 | Represented | `0.0.9938077` |
| Sea Horse Resort (SHR) | RedSwan | Real Estate | $2,686,000 | 1 | Represented | `0.0.9934130` |
| Capri Hotel Southampton (CHS) | RedSwan | Real Estate | $2,670,000 | 1 | Represented | `0.0.9934343` |
| BlackRock ICS USD Liquidity Fund (CASHx) | KAIO | Treasuries | $2,087,269 | 1 | Distributed | `0.0.9263363` |
| Brevan Howard PT Fund Limited (MACROx) | KAIO | Active Strategies | $2,066,566 | 1 | Distributed | `0.0.9265281` |
| Maidstone New Orleans (MNO) | RedSwan | Real Estate | $1,200,000 | 1 | Represented | `0.0.9938395` |
| BILLOR09 | Mercado Bitcoin | Specialty Finance | $1,028,178 | — | Represented | `0xD91…e52280` |

**A data-quality finding worth flagging: every RedSwan tranche appears TWICE in rwa.xyz's Hedera table under two different token IDs at identical values** — RSR (`0.0.9939293` and `0.0.9939522`), LDVM (`0.0.9936587` / `0.0.9936625`), RSC (`0.0.9938077` / `0.0.9938080`), SHR (`0.0.9934130` / `0.0.9934158`), CHS (`0.0.9934343` / `0.0.9936532`), MNO (`0.0.9938395` / `0.0.9938463`). If these are duplicates rather than genuinely distinct tranches, **Hedera's $72.03M represented value is overstated by roughly $19.2M**, i.e. ~27%.

**The structural read:** Archax is essentially the whole of Hedera's *distributed* RWA — Canary HBAR ETF $21.08M + abrdn USD $16.08M + Fidelity ILF $10.53M + BlackRock ICS $5.57M + State Street $5.29M + LGIM $5.28M + abrdn Sterling $3.44M ≈ **$67.3M of $78.01M (86%)**. RedSwan is essentially the whole of the *represented* value. KAIO (the Libre/Nomura Laser Digital vehicle) adds ~$10.4M. **Nine of the eleven largest non-stablecoin holdings have between 1 and 10 holders.**

**Archax on Hedera is genuinely the most institutionally credentialed single-chain RWA book in this document at its size** — abrdn, Fidelity, BlackRock, State Street and LGIM money-market funds, all MiFID II under CSSF or the Central Bank of Ireland, all as native **HTS tokens** (`0.0.x` token IDs, not EVM contracts). But **Archax's newest large issuance — the $55.4M Montis Group equity — went to XRP Ledger, not Hedera**, and XRPL now holds 45% of Archax's tracked value. Archax's own ">$300 million" marketing claim does not reconcile with rwa.xyz's $123.03M all-network figure for the platform.

**Stablecoins — three sources, three answers:** rwa.xyz **$32,850,199** (USDC alone $32,828,114) · DefiLlama **$36,695,499** · Circle's own multi-chain page **$36.49M USDC on Hedera** "as of August 5, 2026." **DefiLlama and Circle agree to within 0.6%; rwa.xyz is the outlier, ~10% low** — it tracks USDC + XSGD + AUDD but not USDT or HCHF. Full breakdown: **USDC $36,473,787 (99.4%)**, USDT $100,504 (**"Hashport Bridged USDT" — and since the hashport bridge died on 2026-05-31, that $100.5K is unredeemable**), HCHF 81,344 CHF (crypto-backed), XSGD 39,021 SGD, AUDD 843 AUD. **USDC is natively issued on Hedera by Circle** — HTS token `0.0.456858`, created 2021-09-20, total minted supply 450,010,110.

**Hedera DeFi TVL $24.05M total:** SaucerSwap V2 $10.21M + V1 $8.34M, **Kea Credit $2.98M (RWA)**, Bonzo Lend $2.84M, ICHI $2.73M, HbarSuite $2.26M, DaVinciGraph $1.85M, **Byzanlink RWA Markets $1.16M**, **Isle Finance $0.92M (RWA Lending)**, Bonzo Vaults $0.43M, Hashport $0.22M (dead), HLiquity $0.18M, HeliSwap $0.09M, **cSigma Finance $2,025 (RWA Lending)**. **Total DEX liquidity ≈ $20.9M. RWA-category DeFi ≈ $5.07M, and none of those protocols except cSigma appear in rwa.xyz's Hedera asset list.**

### 19.2 HTS — the native compliance primitive

Hedera's differentiator is that **tokens are a first-class protocol service, not smart contracts**. From [docs.hedera.com/hedera/core-concepts/tokens](https://docs.hedera.com/hedera/core-concepts/tokens): *"HTS provides a high-performance, native tokenization framework that operates directly on Hedera's core consensus layer. Unlike smart contract-based tokenization, HTS offers faster transactions and reduced costs by eliminating the need for Solidity smart contracts."*

**The key model.** A token is created with an optional set of cryptographic keys, each granting one class of authority ([docs.hedera.com/hedera/sdks-and-apis/sdks/token-service/define-a-token](https://docs.hedera.com/hedera/sdks-and-apis/sdks/token-service/define-a-token)):

| Key | Authority |
|---|---|
| **Admin Key** | Update or delete the token definition |
| **Supply Key** | Mint and burn |
| **KYC Key** | **Grant or revoke KYC status on an account for this token.** An account without granted KYC cannot transact the token |
| **Freeze Key** | Freeze/unfreeze a specific account's holding of this token |
| **Wipe Key** | **Destroy tokens held in a third party's account** |
| **Pause Key** | Halt all transfers of the token |
| **Fee Schedule Key** | Change the token's custom-fee schedule |
| **Metadata Key** | Update token metadata |

Plus **`freezeDefault`** (`setFreezeDefault(<boolean>)`) — the Hedera analogue of Algorand's `DefaultFrozen`: **when true, every new association starts frozen, so the Freeze Key becomes an allowlist gate.**

**Two hard, permanent constraints stated in the docs:** *"If any of the token key types (KYC key, Wipe key, Metadata key, etc) are not set during the creation of the token, you will not be able to update the token and add them in the future"* and *"If any of the token key types are set during the creation of the token, you will not be able to remove them in the future."* **Compliance capability is fixed at genesis and is irreversible in both directions.**

**Fees are flat and USD-denominated, not gas-priced** ([docs.hedera.com/networks/fees](https://docs.hedera.com/networks/fees), fee schedule in system file `0.0.113`): TokenCreate **$1.00** · TokenCreate with custom fees $2.00 · TokenAssociate **$0.05** · **TokenTransfer $0.001** · TokenMint fungible $0.001 · **TokenGrantKyc / TokenRevokeKyc $0.001 each** · TokenFreeze / TokenUnfreeze $0.001 · TokenPause / TokenUnpause $0.001 · **TokenWipe $0.001** · CryptoTransfer $0.0001 · ConsensusSubmitMessage $0.0008 (raised from $0.0001 in Jan 2026 per HIP-991) · ContractCreate $1.00 · **ContractCall $0.00 (gas-priced)**.

**A new qualification on the "no gas market" pitch:** **HIP-1313 High-Volume Entity Creation** (Final, v0.73.0) adds `setHighVolume(true)` with a **variable-rate multiplier**. From the fee docs: *"High-volume fees can be significantly higher than the standard fees… **The multiplier scales with how much of the high-volume throttle capacity is currently in use — from 1.0× at idle to a governance-configured maximum at full utilization.**"* That is congestion pricing. Opt-in, but "fixed USD pricing, no surprises" is now a qualified claim.

**Hedera's own blunt statement on ERC-3643**, [docs.hedera.com/evm/tokens/erc3643.md](https://docs.hedera.com/evm/tokens/erc3643.md):
> *"**Note**: Hedera's system contract functions do not natively support `ERC-3643` functionalities on HTS tokens. However, standard `ERC-3643` functions can still be implemented within a smart contract and deployed on the network, similar to other EVM-compatible chains."*

**An ERC-3643 token on Hedera is an ordinary Solidity contract paying EVM gas. It is not an HTS token and gets none of the native fee, speed or key benefits.** Hedera's own comparison table concedes the trade-off: HTS native = *"Built-in compliance tools (KYC, freeze, pause)"* but *"Limited customization"*; ERC/EVM = *"No built-in compliance, requires smart contract logic"* but *"Highly customizable."*

### 19.3 Asset Tokenization Studio — the official framework, and its gap

**ATS** ([github.com/hashgraph/asset-tokenization-studio](https://github.com/hashgraph/asset-tokenization-studio)) is Hedera's official open-source securities-tokenization framework. Its standard stack:
1. **ERC-1400 family first** — ERC-1410 (partitions), ERC-1594 (transfer restrictions), ERC-1643 (documents), ERC-1644 (controller/forced transfer).
2. **ERC-3643 formally integrated Nov 2025.** Hedera's framing: *"ERC-3643 provides a global, modular framework for non-US jurisdictions and cross-border operations, while ERC-1400 remains a trusted standard for US-based equity and bond issuers"* ([hedera.com/blog](https://hedera.com/blog/hedera-integrates-erc-3643-token-standard-into-asset-tokenization-studio)).
3. **EIP-2535 Diamond pattern** with a Hedera-specific twist: a **Business Logic Resolver (BLR)** proxy acts as a versioned facet registry, and each token is a `ResolverProxy` diamond whose fallback routes through the BLR — so **all tokens from one Factory can be upgraded centrally**.

Roughly **99 facet modules** ship, including `clearing`, `hold`, `lock`, `freeze`/`batchFreeze`, `controller`, `recovery`, `snapshot`, `voting`, `dividend`, `coupon`, `amortization`, `maturity`, `kpiLinkedRate`, `protectedPartition`, `externalControlListManagement`, `externalKycListManagement`, `ssiManagement`. **40 hashed `bytes32` role constants** including `AGENT`, `ISSUER`, `CONTROLLER`, `KYC`, `INTERNAL_KYC_MANAGER`, `SSI_MANAGER`, `PAUSER`, `FREEZE_MANAGER`, `LOCKER`, `CLEARING_VALIDATOR`, `CORPORATE_ACTION`, `TREX_OWNER`, `WILD_CARD`.

**Compliance modules actually shipped:** allowlist + blocklist (one `ControlList` facet with a configurable list *type*, plus `ExternalControlListManagement` to delegate); **KYC in three modes** — *Internal* (an on-chain registry of **W3C Verifiable Credentials** with validity periods and credential IDs, issued via **Terminal 3**), *External*, or *Both*, with the caveat that **"once internal KYC is activated it cannot be deactivated without redeploying the token"**; lockups (`lock`, `lockByPartition`, `transferAndLock`); full freeze, **partial freeze**, `batchFreeze`, and `ExternalPauseManagement`.

**Jurisdictional rules are hard-coded for the US only**, in `constants/regulation.sol`:
```
RegulationType    { NONE, REG_S, REG_D }
RegulationSubType { NONE, REG_D_506_B, REG_D_506_C }
REGS:        accreditation required, max 0 non-accredited, international ALLOWED,
             resale hold NOT_APPLICABLE
REGD_506_B:  accreditation required, max 35 non-accredited, international NOT_ALLOWED,
             resale hold 6 MONTHS–1 YEAR
REGD_506_C:  accreditation required, max 0 non-accredited, international NOT_ALLOWED,
             resale hold 6 MONTHS–1 YEAR
```
Plus `AdditionalSecurityData { bool countriesControlListType; string listOfCountries; }`. **Docs state "USA supported" — no other jurisdiction is implemented.**

**Bonds vs equity:** equity gets share classes as partitions, voting with record-date snapshots, dividends with eligibility tracking, stock splits via scheduled balance adjustments, per-class supply caps. Bonds get coupon config, **fixed / floating / KPI-linked rates** (sustainability-linked bonds are a first-class primitive), maturity + auto-redemption, nominal value tracked separately from price, partial/early redemption, amortization, loan-portfolio storage. Settlement gets **Hold/escrow** (create → execute → release → reclaim on expiry) and **two-phase Clearing** (initiate → approve → execute/cancel), explicitly supporting **DvP**, clearing-house approval and collateral management.

**The architecturally important point: ATS is pure Solidity/EVM.** Its architecture diagram shows `Smart Contracts ERC-1400 / ERC-3643 → Hedera Mirror Node + RPC Node`; HTS appears only on the Mass Payout side. **Stablecoin Studio is the opposite — HTS-first.** So **Hedera ships two divergent tokenization stacks, and Archax — the only issuer with real value on Hedera — uses neither.** Every Archax asset on rwa.xyz is a `0.0.x` HTS token minted through Archax's own Tokenisation Engine; RedSwan and Mercado Bitcoin use `0x…` EVM contracts. **Hedera's official RWA framework is not what its flagship RWA issuer runs on.**

**ATS has no documented Hedera mainnet deployment.** The [deployed-addresses doc](https://github.com/hashgraph/asset-tokenization-studio/blob/main/docs/ats/developer-guides/contracts/deployed-addresses.md) lists **only Hedera Testnet** (v4.0.0: ProxyAdmin `0.0.7707872`, BLR Proxy `0.0.7707874`, Factory Proxy `0.0.7708432`, released 2026-01-22). The `deployments/` directory contains `hedera-testnet/` and `hedera-hashsphere/` (Hashgraph's private permissioned network) — **no `hedera-mainnet/`**. Audited by **A&D Forensics**. Custody integrations at SDK level: **Dfns, Fireblocks, AWS KMS**. **Release cadence: five major versions in six months** (v2.0.0 2025-12-03 → v8.0.0 2026-06-24).

### 19.4 Governing Council — 34 members

Governance lives at **[hederacouncil.org](https://hederacouncil.org)**. Current members (34): **Aberdeen (abrdn)** · Accenture · Arrow Electronics · **Australian Payments Plus (AP+)** · Avery Dennison · **BitGo** · Blockchain For Energy · **Chainlink Labs** · Dell · Dentons · Deutsche Telekom · DLA Piper · EDF · FedEx · **Google** · Hitachi · **IBM** · IIT Madras · LG · **LSE** · Magalu · McLaren Racing · Mondelēz · **NSE** · **Nomura** · Repsol · ServiceNow · **Shinhan Bank** · **Standard Bank** · Swirlds · Tata Communications · Ubisoft · Wipro · Zain.

**Two identity corrections that matter:**
- **"LSE" = London School of Economics, not the London Stock Exchange.** The sector field is literally `"Academia"`. **There is no exchange-operator seat from the UK.**
- **"NSE" = Nairobi Securities Exchange, not the National Stock Exchange of India** (HQ field: "Nairobi, Kenya").

**Financial institutions: 7 of 34 (~21%)** — Aberdeen (asset manager), Australian Payments Plus (the merged eftpos + BPAY + NPP Australia scheme), BitGo (institutional custodian), Nairobi Securities Exchange (an actual exchange operator), Nomura, Shinhan Bank, Standard Bank. **No Mastercard, no Visa, no DBS, no Worldpay/FIS.**

**Independent on-chain cross-check:** the Hedera mirror node ([mainnet.mirrornode.hedera.com/api/v1/network/nodes](https://mainnet.mirrornode.hedera.com/api/v1/network/nodes)) returns **29 active mainnet consensus nodes**, each with a named operator. **Five council members do not currently run a node: Avery Dennison, Hitachi, ServiceNow, Standard Bank, Wipro.** Node IDs 2, 3, 8, 13, 14, 16, 23, 24, 27, 28 and 29 are vacant — the slots of departed members.

**Departures, verified by diffing Wayback snapshots:** **DBS Bank** (last seen 2024-06-03, absent by 2024-12-02) · **Boeing** (Dec 2024–Mar 2025) · **UCL** (Dec 2024–Mar 2025) · **Worldpay/FIS** (May–Sep 2025) · **COFRA Holding** (Mar–Jun 2026). **Hedera has never issued a departure press release for any of these — the exits are visible only as logo removals.** The `what-is-hedera` doc still names **Boeing** as an example member more than a year after it left. **Three different Hedera surfaces give three different member counts: 39 (docs), 31 (About page), 34 (live member data). 34 is correct.**

**Term model and the permissionless question**, verbatim from [hederacouncil.org/about](https://hederacouncil.org/about):
> *"Hedera Council members serve **up to two consecutive three-year terms**…"*
> *"**While only Hedera Council members run network nodes, approve updates of the network's technology, and have voting rights**, there are additional opportunities for Council participation."*
> *"The Hedera codebase is fully open-source and managed by the Linux Foundation Decentralized Trust as Project Hiero… **HIPs are initially reviewed by Hedera Council before being passed to the LF Decentralized Trust.**"*

**Consensus nodes are still permissioned, with no shipped or dated plan to change that.** [docs.hedera.com/operators/consensus-node](https://docs.hedera.com/operators/consensus-node): *"The Hedera Mainnet **consensus nodes are currently permissioned; operated by the Hedera Council**… **Mirror nodes are permissionless**."* The requirements page carries a red callout: *"This documentation applies only to permissioned consensus nodes… **It does not cover Hedera's transition to a permissionless network.**"* **HIP-869 "Dynamic Address Book – Stage 1"** (Final) added `NodeCreate`/`NodeUpdate`/`NodeDelete` and is framed as a *"core building block to support eventual support for community and permissionless nodes"* — but **Stage 2 has no published HIP and no release**. **HIP-690 "Identify Community Nodes in Address Book" was Rejected (2023-05-17).** Core node code moved to the Linux Foundation as **Hiero** in Sept 2024.

Note that the homepage says **"permissioned model"** while [docs.hedera.com/learn/getting-started/what-is-hedera](https://docs.hedera.com/learn/getting-started/what-is-hedera) says **"public, permissionless network"** — both on Hedera properties.

### 19.5 Institutional programs, funds and CBDC work

**Funds.** 2021-09-16: *"Hedera Governing Council to Allocate **$5 Billion in HBAR** to Independent Foundation and Ecosystem Development Initiatives."* **The HBAR Foundation** ran four named funds — Sustainable Impact, Payments & Fintech, Crypto Economy, Metaverse. **Only one fund size was ever published: the Crypto Economy Fund's "$155M over the course of 2022."** THF's own counter showed **$317,074,641 allocated / 127 grants** (2022-07-26) rising to **$408,164,445 / 225 grants** (2023-06-06, unchanged as of 2024-03-04). THF has been succeeded by **The Hedera Foundation** ([hedera.foundation](https://hedera.foundation)), which publishes **no fund names and no dollar figures**. Its RWA framing: *"We accelerate the deployment of Real World Assets (RWAs) across tokenized funds, real estate, and sustainable finance. With open-source tools like **Asset Tokenization Studio, Hedera Guardian, and Stablecoin Studio**…"*

**Project Acacia (Reserve Bank of Australia + DFCRC) — CONFIRMED.** [rba.gov.au](https://www.rba.gov.au/media-releases/2025/mr-25-18.html) (2025-07-10): *"24 innovative use cases… have been conditionally selected… 19 pilot use cases, which will involve **real money and real asset transactions**… **Issuance of pilot wholesale CBDC… will occur on a range of private and public-permissioned DLT platforms, including Hedera, Redbelly Network, R3 Corda, Canvas Connect and other EVM-compatible networks.**"* Participants include Hedera Council member **Australian Payments Plus**, plus ANZ, CBA, Westpac, Northern Trust, Fireblocks, Zerocap. ASIC granted regulatory relief (F2025L00831). **The findings report expected Q1 2026 was not located.**

**Bank of England + BIS Innovation Hub DLT Innovation Challenge — CONFIRMED.** [hedera.com/blog](https://hedera.com/blog/hedera-participates-in-the-bank-of-england-and-bis-innovation-hubs-dlt-innovation-challenge/) (2025-10-28): *"This challenge explores how **wholesale central bank money** could be transacted and settled on external programmable ledgers not operated by the Bank… Hedera participated in the Challenge and joined the showcase event hosted by the Bank of England and BISIH in October 2025."*

Other verified items: **EMTECH** central-bank infrastructure partnership (2021-10-08); **Shinhan Bank** stablecoin remittance PoC (2021-11-29); **Standard Bank Group** established "Africa's first Hedera network node" (2021-02-19); **EQTY Lab + NVIDIA Blackwell + Accenture** registering AI behavior and compliance proofs on Hedera; **Verra** five-year Guardian partnership.

**Explicit non-findings — do not repeat these claims:**
- **"Hedera CBDC playground" — does not exist.** No such page, product or repo. CBDC appears only as an unnamed use-case assertion.
- **SWIFT ↔ Hedera — unverified.** Swift's CBDC interlinking sandbox Phase 2 concluded March 2024 with 38 institutions, but **no primary source confirms Hedera as one of the connected ledgers**. Hedera's blog index contains no Swift/CBDC post.
- **DTCC ↔ Hedera tokenization pilot — does not exist.** The only verified DTCC link is spot HBAR ETFs added to **DTCC's NSCC eligibility list on 2025-09-11** — ETF plumbing.
- **ISO 20022 — unsubstantiated.** The only mention on any Hedera property is an **uncited glossary sentence**.
- **Goldman Sachs tokenized real-estate fund with Apex and Archax (2026-06-03)** — reported, but the chain is **not confirmed as Hedera**.
- **Guardian carbon-credit volumes, DOVU, Tolam Earth, ServiceNow and UNFCCC involvement — all unverified.** No tonnage or issuance count confirmed. **Ownera, Zoniqx, Suku, Zeal/Standard Custody, LimeChain — unverified.** **Prypco Mint / Dubai Land Department is NOT Hedera.**

### 19.6 What Hedera pitches

From [hedera.com/tokenization](https://hedera.com/tokenization) (note `hedera.com/rwa` returns **404**):
> **"Leading institutions trust Hedera for asset tokenization"**
> **"Built for regulated markets and real-world assets** — Hedera's combination of performance, governance, and compliance is a strong fit for regulated industries… It's ideal for regulated markets where tokenized assets, including equities, bonds, real estate, and derivatives, require high volume, fast settlement, and real-time reconciliation."
> **"Proven scalability** — With **finality in 2.9 seconds**…"
> **"Institutional compliance** — Hedera is governed by leading global enterprises, many of which run a network node… alongside **built-in token compliance features**."
> **"Predictable costs at every step** — **A typical token mint and transfer on Hedera costs just $.0008 USD**… **there is no gas market volatility**."
> **"Fairness built into the network** — …transaction ordering is tamper-resistant and **front-running is virtually impossible.**"
> **"Token standard optionality"** — "…**without being locked into one token standard**."

From [hedera.com/service/token-service](https://hedera.com/service/token-service): **"Settle in seconds. Scale without limits."** *"On most blockchains, tokens rely on smart contracts. That means higher fees, slower speeds, and added complexity. Hedera is built differently. Tokens are native, with dedicated APIs…"* *"**No gas = no guesswork**."*

Headline claims from [docs.hedera.com/learn/getting-started/what-is-hedera](https://docs.hedera.com/learn/getting-started/what-is-hedera): throughput **~10,000 TPS**; finality **3–5 seconds (absolute)**; average fee **~$0.0001**; consensus **aBFT** — "the highest security grade in distributed systems theory"; *"a directed acyclic graph (DAG) with Hashgraph consensus, not a chain of blocks"*; carbon **"Negative (certified)"**; *"Hedera uses only 0.00017 kWh per transaction."*

**Two internal inconsistencies:** **finality is quoted three different ways on Hedera's own properties — 2.9s (tokenization page), 2.5–3.5s (BoE/BIS blog), 3–5s absolute (docs)**; and carbon-negativity is achieved **via purchased offsets** ("assessments determined by third-party provider Terrapass"), which the docs word as "certified."

### 19.7 What is conspicuously missing on Hedera

1. **No Chainlink Proof of Reserve and no NAVLink on Hedera — zero of each** — despite Hedera having 27 Chainlink price feeds, live Data Streams and live CCIP. Every Chainlink feed on Hedera is crypto or fiat FX. **A tokenized MMF, a Diamond Standard coin or an ETF wrapper on Hedera cannot get an on-chain NAV or reserve attestation from Chainlink today. This is the single sharpest gap for RWA on the chain.**
2. **No ACE.** ACE Beta is EVM-only on 5 mainnets; Hedera is not among them and Hedera's EVM is not on the list.
3. **The canonical bridge is dead.** Hashport shut down permanently on **2026-05-31** with wrapped assets unredeemable and ~$1.02M stranded. Remaining paths are CCIP (7 lanes, 1 token), LayerZero/USDT0 and Axelar. **Any RWA that needs to leave Hedera has a materially worse path than a year ago.**
4. **Secondary-market liquidity is ~$20.9M of DEX depth against ~$150M of tokenized RWA.**
5. **No native ERC-3643 ecosystem** — Hedera's own docs state system contracts do not natively support it on HTS tokens; ERC-3643 on Hedera is plain Solidity paying gas, with no shared compliance state with HTS. **ATS has no documented Hedera mainnet deployment.**
6. **No on-chain identity registry, and no vLEI.** **Zero occurrences of "vLEI" anywhere** on Hedera properties; **ONCHAINID appears exactly twice**. Hedera has a *different* identity stack (W3C DIDs + VCs anchored on HCS: HIP-19, HIP-27, HIP-945, HIP-1219, HIP-762, HIP-1292; HIP-22 ZKP selective disclosure is **Stagnant**), but **these are all `Application`-category HIPs and none are wired into HTS. There is no way for the KYC key to consult a DID or VC.**
7. **No partitions, tranches or native lock** — HIP-796 was reverted in services 0.57; HIP-14 is `Replaced`. Lockups, vesting, escrow, tax lots and Reg-D/Reg-S tranching are contract-layer only, with no roadmap.
8. **No programmable transfer rules** — HIP-1195 hooks are Approved but not on mainnet, disabled by default, and expose only an account allowance hook during `CryptoTransfer`, not a token-transfer validation hook.
9. **Wipe burns rather than force-transferring** — no ERC-1644 `controllerTransfer` / ERC-3643 `forcedTransfer` equivalent at the HTS layer.
10. **Allowlisting is one transaction per investor**, with no batch KYC/freeze primitive and no mirror-node "compliance view" query.
11. **Compliance capability is fixed at token genesis and irreversible** in both directions.
12. **Institutional custody is present but shallow.** Confirmed: BitGo (council member), **Anchorage Digital** (HBAR custody, 2026-02-24), Fireblocks / Dfns / AWS KMS as ATS SDK integrations. Friction: the **Rust, C++ and Swift SDKs cannot use `setECDSAKeyWithAlias()` in HSM flows**. Copper and Zodia: no evidence either way.
13. **Consensus is permissioned with no dated path out** — HIP-690 Rejected, Dynamic Address Book Stage 2 has no HIP and no date. **Five members exited in ~20 months with no public announcement.**
14. **No RWA issuer has publicly left Hedera — but Hedera disappeared from rwa.xyz's networks table entirely in Jan–Feb 2026**, and **Archax's newest large issuance went to XRP Ledger, not Hedera**.
15. **EVM-equivalence gaps.** Token association has no Ethereum analogue; HTS tokens need `redirectForToken` facade shims (HIP-218/376/719) to look like ERC-20s; `ContractCall` and `EthereumTransaction` are gas-priced while HTS ops are flat-priced, so **the two token models have incompatible cost curves**.
16. **100-byte caps** on token memo and NFT metadata — ERC-1643-style legal-document attachment must be emulated via HCS or ATS.
17. **Rent is announced but not enforced** — a latent liability for a long-dated instrument.

### 19.8 Twelve-month trend

**No Aug-2025 rwa.xyz value for Hedera exists** — Hedera was not in the 27-network Aug-2025 snapshot, and it **disappeared from rwa.xyz's networks table entirely in Jan–Feb 2026** before reappearing. **Any "Hedera RWA grew X% YoY" claim sourced to rwa.xyz is fabricated.** The measurable direction of travel over the last 30 days is negative on every axis that matters: **distributed −14.04%, stablecoin market cap −13.71%**, against RWA 30D transfer volume of **$125.26K** on a $150M book.

---

## 20. Chainlink — cross-chain RWA infrastructure

*Not a chain. A dependency for most of the chains above, and the only chain-agnostic compliance stack in this document.*

**Method note.** Chainlink's directory and address pages are client-rendered — plain fetches return "Loading…" or only the first ~14 cards. The counts below come from two machine-readable sources: the **JSON-LD `Dataset` graph** embedded in the raw HTML of [docs.chain.link/ccip/directory/mainnet](https://docs.chain.link/ccip/directory/mainnet) (one entry per network, yielding exactly 77, matching the page header), and Chainlink's **Reference Data Directory** — one JSON per network at `https://reference-data-directory.vercel.app/feeds-<network>.json`. **Chainlink publishes no official PoR count, NAVLink count, or cumulative CCIP transfer figure**, so every such number here is derived.

### 20.1 CCIP

**What it is.** Cross-chain messaging secured by Chainlink DONs, with three capabilities: **Token Transfers**, **Data Transmission**, and **Programmable Token Transfers** (tokens + execution instructions in one atomic message). Architecture: an immutable **Router** per chain; **OnRamp** on source, **OffRamp** on destination; off-chain **Committing DON** + **Executing DON**; **RMN (Risk Management Network)** as an independent verification layer. Token handling modes: Burn-and-Mint, Lock-and-Mint, Burn-and-Unlock, Lock-and-Unlock ([docs](https://docs.chain.link/ccip/concepts/architecture/overview.md)).

**Five chain families**, each with its own on-chain architecture and API: **EVM, SVM (Solana), Aptos/Move, TON, Canton.**

Security posture: **every CCIP lane is secured by 16 independent, security-reviewed node operators**; CCIP has **native rate limits acting as circuit breakers**; **CCIP is SOC 2 Type 2 compliant** — Deloitte & Touche LLP completed the SOC 2 Type 2 examination for CCIP and Data Feeds in Q1 2026, and Chainlink also holds SOC 2 Type 1 and **ISO/IEC 27001:2022** ([Q1 2026 review](https://chain.link/blog/quarterly-review-q1-2026)). Billing: `fee = blockchain fee + network fee`, paid once on the source chain, gas-locked — but **unspent user-set `gasLimit` is not refunded** ([billing docs](https://docs.chain.link/ccip/billing.md)).

**Scale: 77 mainnet networks, 266 registered Cross-Chain Tokens** (directory-verified 2026-08-05). **Chainlink's own marketing surfaces disagree with each other and with the directory** — chain.link/cross-chain's hero says "70+", its body says "60+", ccip.chain.link says "75+". **77 is the directory-verified number.** Testnet covers 69 networks, including **Arc Network Testnet** (Circle's USDC-gas L1).

Per-chain lanes and tokens for the ecosystems in this document:

| Chain | Lanes | Tokens |
|---|---|---|
| Ethereum | 76 | 201 |
| Base | 47 | 143 |
| BNB Chain | 42 | 94 |
| Arbitrum One | 41 | 90 |
| Avalanche | 34 | 43 |
| Solana | 25 | 45 |
| **Monad** | **24** | **22** |
| Plasma | 20 | 13 |
| Aptos | 14 | 4 |
| Polygon | — | 39 |
| **Etherlink** (Tezos L2) | 11 | 1 |
| **Plume** | 7 outbound | 3 |
| **Hedera** | 7 outbound | 1 |
| **Canton** | 1 outbound | 1 |

**Canton on CCIP went live 2026-07-14** — a status change against the widely-cited February baseline. The 2026-02-25 launch brought Data Streams, SmartData NAV/AUM and Proof of Reserve, and stated CCIP *"will also go live on Canton in the near future."* It did, per the changelog: *"This release continues CCIP's expansion to non-EVMs by adding support for the Canton blockchain. Canton is now interoperable with Ethereum using the latest CCIP architecture"* ([dev.chain.link/changelog/ccip-on-canton](https://dev.chain.link/changelog/ccip-on-canton)). Daml-native components include `PerPartyRouter`, `CCIPSender`/`CCIPReceiver`, a **Committee Verifier**, an **Explicit Disclosure Server**, and **CIP-56 TransferInstruction** for token custody. **Material limitation, in Chainlink's words:** *"When Canton is the destination, Chainlink does not automatically execute incoming messages. The receiver (or a party they authorize via disclosures) must manually execute each message after proofs are on the indexer. **This is a core integration requirement on Canton — not an error-recovery path** like manual execution on EVM chains."*

**Hedera's own docs contradict Chainlink's directory.** Hedera still states *"Cross-Chain Token (CCT) transfers on Hedera are currently in progress on testnet"* while Chainlink's directory shows seven live mainnet outbound lanes (Arbitrum, Avalanche, Base, Ethereum, OP, Polygon, Solana) and one registered mainnet CCT (**xGold**).

**Cross-Chain Token (CCT) standard.** Self-serve and permissionless: deploy pre-audited token pools to make any ERC-20-compatible token cross-chain, with **CCIP contracts verifying token-contract ownership on-chain** to prevent fragmentation. Properties: full developer ownership of token and pools, **zero-slippage** transfers, **no liquidity pools required** (burn-and-mint), configurable per-lane rate limits, and **Token Developer Attestation** — external verifiers the developer controls that attest to burn/lock events before mint/release. Chainlink's own framing: *"especially useful for stablecoins, wrapped assets, staking derivatives, and tokenized real-world assets (RWAs) to enable more robust security models and address compliance needs."* CCT is being repositioned as a universal connector with three extensions: **CCT Compliance Extension** (connector to CCID + Policy Manager), **CCIP Extension**, and **Data Link extension** (pricing, NAV, PoR enrichment).

**CCIP Private Transactions and the Blockchain Privacy Manager** (announced 2024-10-22). The **Blockchain Privacy Manager** is off-chain infrastructure run by the private-chain operator, enforcing fine-grained read/write access policies and **RPC-level data redaction** — it lets an institution authorize specific Chainlink oracle networks to write to specific contracts on a private chain *without* node operators reading or writing anything else. **CCIP Private Transactions** add on-chain symmetric encryption: a contract on each private chain encrypts sensitive fields of outbound messages and decrypts inbound ones. **Keys are generated and held by the institution and are unique per chain-lane**, so different counterparties get different keys. End-to-end encryption hides **token amounts, sender/receiver addresses and data instructions** from Chainlink node operators. Keys can be selectively shared with counterparties, auditors or regulators; transactions stay visible on the public CCIP explorer with sensitive fields hidden. Stated regulatory drivers: **GDPR and MiFID II**. **ANZ** is named as *"among the first financial institutions to pilot the capability… under MAS Project Guardian."* The third leg of the suite is **DECO** (zkTLS); all three are now packaged as the **Chainlink Privacy Standard** ([chain.link/privacy](https://chain.link/privacy)).

**ANZ detail, with an important caveat.** The A$DC / CCIP tokenized-RWA case study is dated **September 2023** and is **explicitly a testnet demo**: *"Case study transactions were conducted in a testnet environment with simulated forms of the relevant tokenized assets and stablecoins."* Flow: customer buys NZ$DC via ANZ's DAS Portal → buys tokenized Australian nature-based assets issued as NFTs, priced in A$DC → NZ$DC burned, A$DC minted at ANZ's FX rate → **CCIP Programmable Token Transfer** moves A$DC with instructions → atomic cross-chain DvP. ANZ's DAS Portal uses **Fireblocks**; the tokenization engine uses **ERC-1155**. Separately, **ANZ + ADDX + Chainlink** tokenized commercial paper under MAS Project Guardian on **2024-11-06**, using CCIP Private Transactions.

**Value figures — reported in full, including the conflict.** From [metrics.chain.link](https://metrics.chain.link/), stamped "Updated August 2026": **Total Cross-Chain Token Value $62.04B · Transaction Value Enabled (TVE) $33.34T · Total Value Secured (TVS) $48.32B · Total Verified Messages 19.68B.**

TVE progression is monotonic and internally consistent across dated primary sources: $16T+ (2024-10-22) → $15T (2024-10-30) → "over $25 trillion" (2025-10-14, S&P Global PR) → "more than $27 trillion" (2025-12-11, Coinbase PR) → "over $28 trillion" (2026-02-25, Canton PR) → "more than $31 trillion" (2026-07-01, Robinhood Chain PR) → **"$32+ trillion" and "approximately 70% of DeFi" secured** (2026-07-09) → **$33.34T** (Aug 2026).

**THE TVS CONFLICT — unresolved.** Chainlink's Q2 2026 review (2026-07-24) says TVS reached **$110 billion**; **metrics.chain.link (Aug 2026) says $48.32B**. TVS is mark-to-market so a drawdown is plausible, but a ~56% move in two weeks is unverified and **the two Chainlink-published numbers cannot both be current. Do not cite "$110B TVS" as present tense.**

**CCIP period volume:** Q2 2026 quarterly volume **$4.90B, +353% YoY**; over **$7B** of cross-chain token value migrated *to* CCIP during Q2 2026; **84 new CCT tokens** in Q2. Named migrations: Mantle **$2.5B+**, KelpDAO **$1.5B** (after its legacy bridge was exploited), Lombard **$1B+**, Virtuals **$700M+**, Solv **$700M+**, Re **$475M**, Kraken **$330M+**. Coinbase Wrapped Assets (cbBTC, cbETH, cbDOGE, cbLTC, cbADA, cbXRP) ≈ **$7B aggregate market cap with CCIP as the exclusive bridge**.

**RWA issuers and institutions using CCIP:** UBS (uMINT, in production) · ANZ (A$DC, carbon NFTs, HKMA e-HKD) · Fidelity International (HKMA e-HKD Phase 2 tokenized fund purchase over CCIP) · Ondo (OUSG on Ondo Chain testnet in the Kinexys DvP) · Sygnum Bank · Apex Group / Tokeny · **Bridgetower (2026-04-23) — CCIP + PoR + NAVLink + CRE to tokenize the $11B+ DOM X Arizona copper-gold project on Avalanche** · FinChain (FUSD) · EPOCH + Synthesys · CMTA (CMTAT tokens registrable with CCIP without codebase modification) · Backed Finance · Aave (GHO), Lido (wstETH), Lombard, Solv. Note that **Maple's syrupUSDC and syrupUSDT list "Chainlink CCIP" as their platform of record on Base in rwa.xyz's own data** — CCIP is the distribution rail for a $1.9B private-credit product.

Chainlink's current institutional boilerplate: *"Many of the world's largest financial services institutions have also adopted Chainlink's standards and infrastructure, including **Swift, Euroclear, Mastercard, Fidelity International, UBS, S&P Dow Jones Indices, FTSE Russell, WisdomTree, ANZ**."*

### 20.2 Proof of Reserve

**Structural note: PoR is now a sub-product of SmartData.** `docs.chain.link/data-feeds/proof-of-reserve` serves the SmartData page, and the PoR addresses page 301-redirects to the SmartData addresses page.

Docs definition: *"Proof of Reserves feeds provide the status of reserves for stablecoins, wrapped assets, and real world assets… but provide answers in units of measurement such as ounces (oz) or number of tokens."*

**Two feed shapes:** single-value SmartData feeds read via `AggregatorV3Interface`, and **Multiple-Variable Response (MVR) feeds** that bundle multiple typed values via `BundleAggregatorProxy`, read with `latestBundle()`.

**Reserve-sourcing taxonomy — this is the risk model, quoted:**
- **Off-chain reserves** via an external adapter: *Third-party* (an auditor verifies), *Custodian* (pulled from the bank/custodian), or ***Self-reported*** — flagged with a warning: *"Chainlink Labs is not responsible for the accuracy of self-reported reserves data. Users must do their own risk assessment for asset issuer risk."*
- **Cross-chain reserves** sourced from the chain where reserves sit: *Wallet address manager* (issuer self-reports owned addresses via the `IPoRAddressList` contract) or *Wallet address* (self-hosted API).

**Documented manipulation risk, in Chainlink's own words:** *"If the wallet address manager is self-reporting, these feeds might include reserve balances from onchain addresses that have not been cryptographically verified to show ownership or control… **there is a risk that token issuers could manipulate the value of a Proof of Reserve feed by adding more addresses to the address list even if they do not directly control these addresses.**"*

**Derived feed counts (Chainlink publishes none):** **88 on-chain PoR Data Feeds** across **13 mainnet chains**, plus **23 PoR-type Data Streams** = **111 total PoR entries**.

**PoR feeds per chain:** Ethereum 23 · OP 13 · Avalanche 11 · Base 10 · Polygon 8 · Arbitrum 7 · BNB Chain 5 · X Layer 5 · **Monad 2** · Aptos 1 · HyperEVM 1 · Ink 1 · Plasma 1.

**Zero PoR feeds on:** Celo, Gnosis, **Hedera**, Katana, Linea, Mantle, MegaETH, Metis, Polygon zkEVM, Robinhood Chain, Ronin, Scroll, **Solana**, Soneium, Sonic, Starknet, Tempo, TRON, Unichain, ZKsync Era, Botanix, BOB.

**Issuer-by-issuer verdicts — several widely-assumed integrations do not exist:**

| Issuer / asset | Live? | Detail |
|---|---|---|
| **Paxos PAXG** | **NO — was live, removed** | `PAXG / RESERVES` (`porAuditor: "Self"`) present in Wayback RDD snapshots 2022-12-10 and 2023-07-23; **absent from 2024-01-16 onward** |
| **Paxos USDP** | **NO — was live, removed** | Same window. Only the USDP/USD price feed remains |
| **Paxos PYUSD** | **NO** | Price feeds only |
| **OpenEden USDO** | **YES** | Base, cross-chain / Wallet Address Manager |
| **OpenEden PRISM** | **YES** | **Monad**, off-chain, auditor **Accountable** |
| **OpenEden TBILL** | NAVLink only | Ethereum; **`issuer` is null in the RDD** |
| **Backed Finance** | **YES — 5 feeds** | Polygon: bIB01, bCSPX, bC3M, bIBTA, bNVDA — auditor **LedgerLens** |
| **TrueUSD** | **YES** | Ethereum, auditor **MooreHK** |
| **Hashnote USYC** | NAVLink only | `issuer` null |
| **Wrapped BTC (BitGo)** | **YES — verified on-chain** | `0xa81FE04086865e63E12dD3776978E49DEEa2ea4e`; live `eth_call` returned **116,146.98865665 WBTC**, `updatedAt` 2026-08-04 |
| **21Shares ARKB / TETH** | **YES** | **Base** (moved from Ethereum), Custodian API |
| **Cache Gold CGT** | **YES** | **Polygon**. The Ethereum-side feed (auditor GramChain) existed through 2025-05-28 and is **gone** |
| **Ondo** | **NO PoR, no NAVLink** | Appears only as a **price data source** |
| **Ripple RLUSD** | **NO** | Price feeds only, on Ethereum/Base/Arbitrum |
| **Agora AUSD, Sky/Maker, Swarm** | **NO** | — |
| **Solv** | **YES — 4 PoR + 10 NAVLink** | BNB, Ethereum + 9 chains |
| **Lombard** | **YES — 2** | Ethereum, Avalanche |
| **Ethena** | **NO true PoR** | One mislabelled exchange-rate stream — a metadata artifact |

Other clusters: 13 **Virtune** ETP feeds on OP · 5 **OKX** wrapped-asset feeds on X Layer · 7 **Ava Labs** bridged-asset feeds · `M Reserves` (M^0, LedgerLens) · `KAG`/`KAU` (Kinesis, Bureau Veritas) · `Re Offchain Reserves` (asset class **Reinsurance**) · **10 Uranium Digital tokenized-equity PoR streams** (AAPLx, TSLAx, NVDAx, METAx, GOOGLx, MSTRx, COINx, CRCLx, SPYx, QQQx), all auditor LedgerLens · `SOL/Pantera-POR` (auditor **Anchorage**).

**Secure Mint is no longer a standalone Data Feeds contract — it is productized inside ACE as `SecureMintPolicy`.**

### 20.3 SmartData — NAVLink and SmartAUM

*"A suite of onchain data offerings designed to unlock the utility, accessibility, and reliability of tokenized real-world assets (RWAs). By providing secure minting assurances alongside essential real-world data such as reserves, Net Asset Value (NAV), and Assets Under Management (AUM) data…"* ([docs](https://docs.chain.link/data-feeds/smartdata.md))

Exactly three categories: **Proof of Reserve**, **NAVLink** (*"real-time, tamper-proof data on the Net Asset Value of tokenized assets, funds, or portfolios"* — used for rebalancing, minting and redemption), and **SmartAUM**. **"SmartTVL" does not exist** — zero results across Chainlink's documentation repo and zero RDD entries.

**Derived counts:**

| Product | On-chain Data Feeds | Data Streams | Chains |
|---|---|---|---|
| Proof of Reserve | **88** | 23 | 13 |
| **NAVLink** | **58** | 12 | **13** |
| **SmartAUM** | **1** | 1 | **1** |
| **SmartData total** | **147** | **36** | 18 |

**NAVLink per chain:** Ethereum 30, Arbitrum 6, BNB Chain 5, **Monad 3**, Polygon 3, Base 2, Linea 2, ZKsync Era 2, Avalanche 1, BOB 1, Ink 1, Soneium 1, Sonic 1. **SmartAUM is a single on-chain feed** — `cUSD AUM`, issuer **Cap**, Ethereum.

**Who publishes NAV via Chainlink:**

| Fund / issuer | Feed | Auditor / source |
|---|---|---|
| **VanEck (via Securitize)** | `VBILL NAV` + LlamaGuard variant | Securitize; US Treasuries |
| **Apollo / Securitize** | `ACRED NAV` + variant | Securitize; Institutional Funds |
| **WisdomTree** | `WTGXX NAV`, `CRDYX NAV` | **Ernst & Young** |
| **Spiko** (4 feeds) | USTBL, EUTBL, SAFO, EURSAFO NAV | **Caceis**, Fund Administrator |
| **Centrifuge / Anemoy** | `JTRSY NAV`, `JAAA NAV` + variants | Centrifuge |
| **Superstate** | `USTB NAV per Share`, `USCC NAV per Share` | Superstate, Asset Manager API |
| **EPOCH** | `Treasury+ NAV` | **KPMG Cayman** |
| **Fasanara** | `mGLOBAL NAV` | Midas |
| **M^0** | `M NAV` (also Arbitrum, Linea) | M^0 Labs |
| **AlloyX** | `RYT NAV` (Arbitrum, Polygon) | **Standard Chartered Bank**, Custodian |
| **Matrixdock** | `XAUM Reference Rate` (BNB) | Asset Issuer API |
| **Fidelity (unattributed)** | `Fidelity USD NAV` (**ZKsync Era**) | **`issuer` null** |

**Verdicts on named funds:** **ARK 21Shares — no NAV/AUM feed** (ARKB and TETH on Base are PoR, not NAVLink). **Fidelity International — confirmed**: Chainlink published on-chain NAV for its **$6.9 billion Institutional Liquidity Fund** from **2024-07-03** via Sygnum, and **FILQ launched 2026-05-13** with a **Moody's AAA-mf** assessment, Chainlink supplying on-chain NAV and **JPMorgan providing the approved daily NAV data**. **Grayscale — not present anywhere**; zero matches across all 35 mainnet RDDs. **Superstate has the most complete integration** — on-chain NAVLink, Data Streams, and an **MVR PoR feed** bundling `NetAssetValue`, `AssetsUnderManagement`, `OutstandingShares` and `NetIncomeExpenses` — **but its `supportedChains` is Arbitrum Sepolia testnet only.** **Franklin Templeton — no BENJI feed exists**; its involvement is limited to the DTCC Smart NAV pilot.

Data Streams SmartData covers private/pre-IPO assets too: Tessera `tSpaceX`, `tKalshi`, `T-OpenAI Reserves`; Janus Henderson Anemoy `deJTRSY` and `deJAAA`.

### 20.4 ACE — the Automated Compliance Engine

The single most relevant product in this document to a compliance-layer design — and its shipped surface is far narrower than its marketing surface.

**Timeline and status:**

| Date | Event |
|---|---|
| **2025-06-30** | ACE launch + technical-overview blogs; *"currently in the **early access** phase"*; launched with **Apex Group, GLEIF, ERC-3643 Association** |
| 2025-10-06 | Public repo `smartcontractkit/chainlink-ace` created (BUSL-1.1) |
| 2026-02-06 | Contracts v1.0.0 |
| **2026-04-15** | **ACE Beta private release — testnet only** |
| 2026-04-20 | Full ACE documentation published |
| **2026-05-26** | **ACE Beta live on mainnet: Ethereum, Arbitrum, Avalanche, Base, Polygon** |
| 2026-07-23 | Contracts v1.2.0 |

**PRODUCTION STATUS — precisely: a gated PRIVATE BETA on 5 EVM mainnets.** [docs.chain.link/ace/beta-scope](https://docs.chain.link/ace/beta-scope) states verbatim: *"ACE is currently available in **private beta**. To request access or schedule a demo, contact us."* Getting started is a contact form, not a signup.

**The five mainnets**, from [docs.chain.link/ace/supported-networks](https://docs.chain.link/ace/supported-networks) (page last updated 2026-05-26): **Ethereum (1), Arbitrum (42161), Avalanche (43114), Base (8453), Polygon (137)**. Testnets: Ethereum Sepolia, Arbitrum Sepolia, Avalanche Fuji, Base Sepolia, Polygon Amoy.

**ACE is EVM-only.** The overview page opens: *"Chainlink Automated Compliance Engine (ACE) is a compliance layer for **EVM smart contracts**."* CCID is described as *"a portable identity system **for EVM chains**."*

**Architecture as shipped** ([docs.chain.link/ace/concepts/architecture](https://docs.chain.link/ace/concepts/architecture)): two on-chain contract sets (**Policy Management** and **Cross-Chain Identity**); three managers — **Policy Manager** (UI + API), **Identity Manager** (UI + API), and **Reporting Manager (API-only — no reporting UI in Beta)**. The write path runs through **CRE Connect** into your organization's **CRE Connect Wallet on-chain, which owns all your ACE contracts**. The read path: PolicyEngines emit `PolicyRunComplete`, Chainlink indexes it, the Reporting API serves it.

**Policy execution model** ([docs](https://docs.chain.link/ace/concepts/policy-management)). Contracts: `IPolicyProtected` (base contract providing the `runPolicy` modifier), `IPolicyEngine` (orchestrator), `IPolicy` (implements `run()` and optionally `postRun()`), `IExtractor` (parses raw calldata into **named parameters**, one per function signature), `IMapper` (optional transform before a specific policy).

Flow: **Invocation** → **Extraction** (decode calldata into `from`, `to`, `amount`; runs once per transaction) → **Parameter mapping** (each policy receives only the named subset it needs) → **Policy execution** in configured order → **Result processing**, with three outcomes:
- **Reject** — reverts with `PolicyRejected` + reason. Final. `postRun()` **not** called.
- **Allow** — final approval. **All subsequent policies skipped.** `postRun()` **is** called.
- **Continue** — passed, decision deferred.
If the last policy returns Continue, the engine applies a **configurable default** (allow or reject), set per target contract and globally per engine.

Chainlink's own caution: *"Because Allow skips all subsequent policies, place permissive policies (like admin bypass) with extreme care. **A misplaced Allow can inadvertently bypass critical security checks.**"*

A **`context` parameter** (`bytes`) is passed to every `run()`/`postRun()` for off-chain signatures, **Merkle proofs of membership in a large off-chain allowlist**, or dynamic risk scores — delivered either directly via `runPolicyWithContext` or via a two-step `setContext(bytes)` + protected call **in the same atomic transaction**. Context is Solidity-only, invisible to the Platform UI and API.

**Cross-Chain Identity (CCID) — technical** ([docs](https://docs.chain.link/ace/concepts/cross-chain-identity)):
- A **CCID is a `bytes32` value** representing one identity across all EVM chains; one CCID → many addresses. Generated **off-chain by the Credential Issuer** (the IDV provider), then registered on-chain.
- **IdentityRegistry** maps address → CCID. **CredentialRegistry** holds credential records: a **type identifier** (`bytes32`), an **expiration timestamp**, and optional **credential data** (a hash or minimal reference, **never PII**).
- **Both registries are themselves protected by a PolicyEngine**, so write access is policy-governed.
- **Standard credential types** use a reserved `common.` prefix, computed as `keccak256("namespace.requirement_name")`: **`common.kyc`, `common.kyb`, `common.aml`, `common.accredited`**. Custom types use your own namespace.
- **Credential Sources** map credential types to {IdentityRegistry, CredentialRegistry, optional Credential Data Validator}, and the application specifies **how many sources must validate — n-of-m corroboration across IDV providers**. Limits: **8 sources per credential type, 8 requirements total, 32 credential types per requirement.**
- Requirements carry an **`Invert` flag** — when true the check passes if the credential does **not** exist, which is how "must not be sanctioned" is modelled.
- **Privacy caveat, Chainlink's own docs:** *"Because CCID-to-address mappings are publicly readable onchain, anyone can see which addresses belong to the same identity. **This is by design.**"* Mitigation is multiple CCIDs per user across application domains.
- CCID is *"compatible with existing identity standards, such as **LEI/vLEI, ONCHAINID, and DIDs**."*

**The full policy library — 13 pre-built, audited policies** ([reference](https://docs.chain.link/ace/reference/policy-library)). This is the entire expressible surface in Beta:

| Policy | Behaviour |
|---|---|
| **AllowPolicy** | Allowlist — rejects if any checked address is **not** on the list |
| **BypassPolicy** | If **all** checked addresses are on it, immediately allows and **skips all remaining policies** |
| **RejectPolicy** | Denylist |
| **OnlyAuthorizedSenderPolicy** | Rejects unauthorized `msg.sender` |
| **RoleBasedAccessControlPolicy** | Maps roles → function selectors |
| **MaxPolicy** | Rejects if a value exceeds a maximum |
| **VolumePolicy** | Rejects outside a min/max band |
| **VolumeRatePolicy** | Cumulative volume per account per time period (uses `postRun()`) |
| **SecureMintPolicy** | **Reads a Chainlink PoR feed; rejects if minting would push supply beyond verified reserves** |
| **IntervalPolicy** | Repeating slot-based time windows |
| **PausePolicy** | Global toggle |
| **CredentialRegistryIdentityValidatorPolicy** | Resolves address → CCID, validates credentials from trusted sources |
| **CertifiedActionDONValidatorPolicy** | Validates DON-issued permits via the Keystone Forwarder |

`SecureMintPolicy` configuration: feed address, token address + decimals (validated against on-chain `decimals()`), a **reserve margin** with five modes (`None`, `PositivePercentage`, `PositiveAbsolute`, `NegativePercentage`, `NegativeAbsolute`; basis points), and a **staleness threshold** (set to `0` to disable the check entirely).

**Off-chain policy execution** ([docs](https://docs.chain.link/ace/concepts/off-chain-policies)): *"Off-chain policy setup is **managed by Chainlink during Beta**."* Flow: your app sends an action request to the DON → a DON workflow evaluates a pipeline, calling **your HTTP policy endpoint** (which can query risk-scoring APIs, sanctions databases or internal engines) → the DON generates a signed **permit** → delivered on-chain via the **Keystone Forwarder** and stored by `CertifiedActionDONValidatorPolicy` → the user calls the protected function, which verifies the permit or reverts. **Each permit is scoped to a specific caller, function and parameter set, with configurable expiration and usage limits.**

**How an issuer integrates ACE:** request access (contact form) → Chainlink provisions your organization and creates your CRE Connect Wallet → via the Platform UI at app.chain.link or the Coordinator API, deploy and configure **PolicyEngine** instances per network, create policy instances, register target contracts and attach protections to **specific function selectors** → make your contract inherit `PolicyProtected` and add `runPolicy` to gated functions (**reference implementations ship for ERC-20 and ERC-3643 T-REX**) → use Identity Manager to create registries and issue credentials → query the **Reporting API** for Transactions, Policies, Targets and Identities, with **point-in-time historical queries via an `as_of` timestamp**, so you can prove what rules were in force at the moment of a given transaction.

**Named adopters.** Launch partners: **Apex Group** (*"services over $3.4 trillion in assets"*, had recently acquired **Tokeny**; integration centres on ACE + ERC-3643 starting with **ONCHAINID**); **GLEIF** (brings **verifiable LEI (vLEI)** data on-chain "for the first time"); **ERC-3643 Association**. Ecosystem members on the ACE page: **Apex Group, GLEIF, ERC3643, Tangem, Sumsub, Persona, Caliber, Bridgetower, Turtle.**

**The documented vLEI flow** is the most complete institutional identity pipeline anyone has shipped: a **Qualified vLEI Issuer (QVI)** issues a vLEI to a Trusted Attester → the Trusted Attester issues **Engagement Context Role (ECR)** credentials to the investor → the investor onboards with a broker and presents the ECR → Identity Manager **verifies it against the KERI (Key Event Receipt Infrastructure) witness network**, parses it, and writes verified credentials to the CCID → on subscription, the asset contract calls Policy Manager, which fetches from CCID and approves or rejects.

**Dated adopter announcements:** 2026-03-30 FinChain adopts the Chainlink standard for tokenized-asset distribution across Asia · 2026-05-05 **Persona** partners with Chainlink for compliant identity credentials · **2026-05-06 Bermuda Monetary Authority Embedded Supervision Solution completed** with Chainlink, **Apex Group, Bluprynt and Hacken** — Bluprynt KYI feeds ACE policy logic, PoR + Secure Mint enforce reserve-backed minting, CCIP preserves compliance metadata cross-chain, Hacken detection latency **250–500 ms** · 2026-07-02 **Caliber (Nasdaq: CWD)** announced the next phase of its fund-tokenization strategy naming ACE — **language is forward-looking**: *"is now working to apply Chainlink-enabled infrastructure."*

**ACE in production stacks:** **UBS uMINT** (2025-11-04) lists ACE among the components in a world-first in-production tokenized fund workflow; **Aave Horizon** adopted ACE alongside NAVLink; **ANZ + Fidelity International** used ACE for on-chain identity verification under **HKMA e-HKD Phase 2**; and the **MAS Global Layer One (GL1) Programmable Compliance white paper (2026-06-22**, with BIS Innovation Hub, IMF and MAS contributions) **highlights ACE as a compatible modular compliance framework**.

**On Sygnum, Fireblocks and Coinbase specifically: none is a named ACE integration.** Sygnum is a Chainlink NAV customer. Fireblocks appears as ANZ's custody provider. Coinbase is a DataLink data provider and CCIP user.

**ACE Beta limitations — verbatim from Chainlink** ([beta-scope](https://docs.chain.link/ace/beta-scope)):
1. **No custom policies, extractors or mappers** through the platform. *"Because custom extractors are not available, the platform supports **ERC-20 and ERC-3643 function signatures only**… If you are building a different type of contract (vault, DEX, lending protocol), making it ACE-compatible could require custom extractors."*
2. **Self-deployed contracts are invisible to the platform.** *"Self-deployed PolicyEngines, policies, registries, and extractors function onchain but will not appear in the UI, API responses, or reporting dashboards."*
3. **Credential checks are attestation-only.** Credential Data Validators are not configurable in Beta.
4. **Reporting is API-only, and the audit trail is incomplete by construction:** *"**Only successful transactions are indexed, since the `PolicyRunComplete` event is only persisted on-chain when the transaction succeeds.**"* **Rejected transactions do not appear in the ACE audit trail — the exact record a regulator would ask to see.**

### 20.5 CRE — the Chainlink Runtime Environment

*"The all-in-one orchestration layer unlocking institutional-grade smart contracts — data-connected, compliance-ready, privacy-preserving, and interoperable across blockchains and existing systems."* **ACE runs on CRE.**

You write **Workflows** using the **CRE SDK (Go and TypeScript)**, compile them to **WebAssembly** with the CRE CLI, and deploy them across a DON. Model: trigger-and-callback (`cre.Handler(trigger, callback)`). A **Workflow DON** orchestrates; specialized **Capability DONs** execute individual capabilities (HTTP fetch, chain read, chain write), each returning a `Promise` so calls pipeline in parallel. **Every capability execution automatically includes BFT consensus** — multiple independent nodes perform the operation and results are validated and aggregated, so *"your entire workflow — not just the onchain parts — benefits from the same security and reliability guarantees as blockchain transactions."* Signed outputs are **Reports**; on-chain writes go through the **Keystone Forwarder**.

**Availability is two-tier:** **build and simulate is available now with no approval** (simulation compiles to WASM and runs locally but makes **real calls to live APIs and public EVM blockchains**); **deploy is Early Access** via `cre account access`. CRE expanded to **9 new mainnets in Q2 2026** (Celo, Gnosis, Ink, Linea, Mantle, MegaETH, Plasma, Scroll, Sonic). A separate product, **CRE Connect**, is in private beta.

**CRE ships a Digital Transfer Agent (DTA) Technical Standard**, positioned at three audiences: *"Asset Managers: Capture the tokenized asset opportunity… **Transfer Agents: Become infrastructure providers for the tokenized economy without upgrading existing systems.** Fund administrators: Strengthen operations by monetizing data across multiple blockchain networks."*

**Fund-tokenization workflows built on CRE:**
- **SBI Digital Markets + UBS Asset Management + Chainlink**, 2024-11-18 — automated fund administration and transfer agency under MAS Project Guardian; share register on one chain, subscriptions/redemptions on another via CCIP.
- **Swift + UBS Tokenize + Chainlink DTA**, 2025-09-30 — subscriptions/redemptions on a UBS tokenized fund smart contract **triggered by ISO 20022 messages** through CRE + Swift infrastructure.
- **Kinexys by J.P. Morgan + Ondo + Chainlink DvP**, 2025-05-14 — CRE orchestrated end-to-end.
- **Corporate actions Phase 2** — CRE produced ISO 20022 messages to the Swift network; CCIP distributed records across DTCC's blockchain ecosystem.
- **DTCC Collateral AppChain** will leverage CRE + the Chainlink data standard, **go-live targeted Q4 2026**.

### 20.6 The per-chain availability matrix

Sources: CCIP directory JSON-LD (77 mainnets); Reference Data Directory (35 Data Feeds mainnets, per-feed PoR/NAV classification); `StreamsNetworksData.ts` (52 Data Streams mainnets); [docs.chain.link/ace/supported-networks](https://docs.chain.link/ace/supported-networks) (5 ACE mainnets). All 2026-08-05.

| Chain | CCIP | Data Feeds | Data Streams | PoR | NAVLink | **ACE** |
|---|---|---|---|---|---|---|
| **Monad** | **LIVE** — 24 lanes, 22 tokens | **LIVE — 96 feeds** | **LIVE** | **LIVE — 2** | **LIVE — 3** | **NO** |
| **Ethereum** | LIVE — 76 lanes, 201 tokens | LIVE — 290 feeds | LIVE | **LIVE — 23** (most of any chain) | **LIVE — 30** | **LIVE** |
| **Arbitrum** | LIVE — 41/90 | LIVE — 262 feeds | LIVE | LIVE — 7 (+23 PoR streams delivered here) | LIVE — 6 | **LIVE** |
| **Base** | LIVE — 47/143 | LIVE — 183 feeds | LIVE | LIVE — 10 | LIVE — 2 | **LIVE** |
| **BNB Chain** | LIVE — 42/94 | LIVE — 175 feeds | LIVE | LIVE — 5 | LIVE — 5 | **NO** |
| **Polygon** | LIVE — 39 tokens | LIVE — 126 feeds | LIVE | LIVE — 8 | LIVE — 3 | **LIVE** |
| **Avalanche** | LIVE — 34/43 | LIVE — 91 feeds | LIVE | LIVE — 11 | LIVE — 1 | **LIVE** |
| **Solana** | LIVE — 25/45 | LIVE — 11 feeds (price only) | LIVE | **NO** | **NO** | **NO** |
| **Aptos** | LIVE — 14/4 | LIVE — 16 feeds | LIVE | LIVE — 1 | NO | **NO** |
| **Hedera** | LIVE — 7 lanes, 1 token (xGold) | LIVE — 27 feeds | LIVE | **NO — zero** | **NO — zero** | **NO** |
| **Plume** | **LIVE — 7 lanes, 3 tokens** | NO | NO | NO | NO | **NO** |
| **Etherlink** (Tezos L2) | **LIVE — 11 lanes, 1 token** | NO | NO | NO | NO | **NO** |
| **Canton** | **LIVE since 2026-07-14** — 1 lane, 1 token | NO (not an EVM state model) | **LIVE since 2026-02-25** | **LIVE via Data Streams** | **LIVE via Data Streams** | **NO** |
| **Injective** | **NO** (absent from mainnet and testnet) | **NO** | LIVE — Injective EVM Mainnet | NO | NO | **NO** |
| **Stellar** | **NO** | **NO** | **LIVE** — Soroban verifier, with dedicated docs | NO | NO | **NO** |
| **XRP Ledger** | **NO** | **NO** | **NO** | NO | NO | **NO** |
| **Sui** | **NO** | **NO** | **NO** | NO | NO | **NO** |
| **Algorand** | **NO** | **NO** | **NO** | NO | NO | **NO** |
| **Tezos L1** | **NO** | **NO** | **NO** | NO | NO | **NO** |
| **Provenance** | **NO** | **NO** | **NO** | NO | NO | **NO — absent from every Chainlink config and the global docs chain registry. No Chainlink support of any kind.** |

**Monad, stated explicitly since it matters most here: Monad is LIVE on CCIP, Data Feeds, Data Streams, Proof of Reserve AND NAVLink. It is NOT on ACE.** It is one of only **13 chains worldwide with on-chain PoR feeds**, and one of only **13 with NAVLink**. Details: CCIP Router `0x3356…CaDB`, chain selector `8481857512324358265`, RMN `0x99dF…2AcD`, Committee Verifier `0x2CaA…C03b`, Token Admin Registry `0x11AC…195f`; fee tokens **GHO**, **LINK**, **WMON** and native MON; **24 lanes** (0G, Arbitrum One, Avalanche, Base, Berachain, BNB Chain, Ethereum, Etherlink, Gnosis, HyperEVM, Ink, Katana and more); **96 Data Feeds**; **2 PoR feeds** (Multipli rwaUSDi; OpenEden PRISM, off-chain, auditor Accountable); **3 NAVLink feeds** (BTC+ NAV, USPC NAV, rwaUSDi NAV); Data Streams verifier `0xEd813D895457907399E41D36Ec0bE103E32148c8`. A 2026-07-26 changelog entry added new SmartData (USPC) and Data Feeds to Monad.

**Full Data Feeds mainnet list — 35 networks, 2,077 on-chain feeds total** (counts): Ethereum 290 · Arbitrum 262 · Base 183 · BNB Chain 175 · OP 158 · Polygon 126 · **Monad 96** · Avalanche 91 · Robinhood Chain 56 · Linea 44 · Sonic 42 · Plasma 39 · HyperEVM 37 · MegaETH 35 · Mantle 34 · Gnosis 33 · Scroll 33 · Celo 32 · ZKsync Era 32 · Katana 31 · **Hedera 27** · X Layer 26 · Ink 22 · TRON 22 · Botanix 20 · Soneium 20 · BOB 18 · Aptos 16 · Metis 13 · Unichain 12 · Solana 11 · Polygon zkEVM 11 · Ronin 10 · Starknet 10 · Tempo 10. **Three chains have every feed flagged `deprecating`: Botanix (20/20), Polygon zkEVM (11/11), Ronin (10/10).**

**Data Streams — 52 mainnets.** **17 chains have Data Streams but no Data Feeds**, including **Canton, Injective, Sei, Pharos, Berachain and World Chain**. Report schemas include **v8 (RWA Standard), v11 (RWA Advanced), v9 (SmartData), v10 (Tokenized Asset), v7 (Redemption Rates)**, plus 24/5 US Equities and APAC Equities. **Streams Trade** is available on only **7 chains**: Arbitrum, Avalanche, Base, BNB Chain, Ethereum, OP, Polygon.

**How a new chain plugs in — there is no permissionless path.** The commercial on-ramp is the **Chainlink Scale program**: *"The Scale program helps blockchain ecosystems accelerate growth by providing reliable access to core data and services with **subsidized costs**. Through this model, **participating networks offset certain operating expenses**…"* ([chain.link/use-cases/blockchain-ecosystem](https://chain.link/use-cases/blockchain-ecosystem)). The dedicated `chain.link/economics/scale` page now **404s**; the entry point is a sales contact form. Named Scale participants include **Solana Foundation, ZKsync/Matter Labs, Aptos Foundation, TRON DAO, HBAR Foundation, Unichain, Arc and Ink**. The observed adoption ladder is **Data Feeds/Data Streams → CCIP → SmartData → ACE**, with ACE last and EVM-only.

### 20.7 What is conspicuously missing / limits of Chainlink for RWA compliance

**ACE-specific:**
1. **Not generally available.** Private beta, access by contact form, **5 EVM mainnets only** — 15 months after the June-2025 announcement.
2. **EVM-only.** No ACE on Solana, Aptos, TON or **Canton** — compliance cannot follow the asset onto the non-EVM chains CCIP has expanded to, **including the institutional chain**.
3. **Only ERC-20 and ERC-3643 function signatures are supported**, because custom extractors are unavailable. Vaults, DEXs and lending protocols are not covered.
4. **No custom policies, extractors or mappers** in Beta. The 13 pre-built policies are the entire expressible surface.
5. **Attestation-only credentials.** Investor tiers, jurisdiction codes and risk scores cannot be evaluated on-chain in Beta.
6. **Self-deployed contracts are invisible** to the UI, API and reporting.
7. **The audit trail is incomplete by construction — denied transactions leave no ACE-queryable record.**
8. **CCID-to-address mappings are publicly readable**, making all of a user's addresses across all chains publicly correlatable. Documented as by-design.
9. **The write path runs through Chainlink infrastructure** — every management action routes through CRE Connect and executes via a **CRE Connect Wallet that owns all your ACE contracts**. A live operational dependency, not a self-custodied deployment.
10. **Off-chain policy execution is Chainlink-configured during Beta**, so the most flexible policy path is not self-serve.
11. **The 2025 marketing surface exceeds the 2026 shipped surface** — Compliance Sandbox, "12 audited templates," "any public or private blockchain."
12. **No dated production deployment by a named RWA issuer.** UBS uMINT lists ACE in its stack; Bermuda's BMA solution is "completed"; Caliber is "working to apply."
13. **Gas cost of on-chain policy chains** is borne per protected call, and `BypassPolicy`/`Allow` ordering mistakes silently skip every downstream check.

**PoR / data-specific:**
14. **Self-reported reserves dominate cross-chain PoR**, and Chainlink explicitly disclaims responsibility. The `IPoRAddressList` manipulation risk is documented by Chainlink itself.
15. **PoR is thin: 88 on-chain feeds across only 13 of 35 Data Feeds chains.** **NAVLink is concentrated on Ethereum** (30 of 58). **SmartAUM is a single feed.**
16. **PoR and NAVLink are absent on exactly the chains that most need them.** Hedera — whose entire distributed RWA book is Archax-issued tokenized MMFs from abrdn, Fidelity, BlackRock, State Street and LGIM — has **zero** PoR and **zero** NAV feeds. Solana, with $3.81B of RWA, has zero PoR.
17. **Notable absences:** Grayscale (zero matches anywhere), Franklin Templeton BENJI, Ondo as a PoR/NAV publisher, Ripple RLUSD reserves, Agora, Sky/Maker, Swarm. **Paxos PAXG and USDP PoR feeds existed and were removed** between July 2023 and January 2024.
18. **Issuer attribution is null in the RDD** for `TBILL NAV`, `USYC NAV`, `Fidelity USD NAV`, `goUSD Reserves`, `rcUSD+ NAV`, Arbitrum `aBTC PoR`, BNB `JAAA`/`JTRSY NAV`, and most Data Streams PoR entries.
19. **Metadata quality issues:** `SUSDE/USDE-Streams-ExchangeRate` is tagged `productType: "Proof of Reserve"`; the docs' `smartData` chain filter misses 8 live feeds on 4 chains and includes one empty chain.

**CCIP / cross-chain-specific:**
20. **Canton, the institutional chain, has one lane, one token (LINK), and requires manual execution on receipt.** Not a settlement primitive institutions can run unattended today.
21. **Hedera has 7 lanes and exactly 1 registered CCT.** Plume has 7 lanes and 3 tokens. **The long-tail chains have thin lane graphs and near-zero token coverage.**
22. **The chains with the best native compliance primitives are the chains Chainlink does not reach.** Stellar has Data Streams but no CCIP, no feeds, no PoR. XRP Ledger, Algorand, Sui and Tezos L1 have **nothing**. **Provenance has no Chainlink support of any kind.**
23. **Marketing numbers are internally inconsistent** — 60+/70+/75+/77 chains across four Chainlink surfaces; TVS $110B vs $48.32B two weeks apart; "$21 trillion" still quoted in partner docs while the dashboard says $33.34T.
24. **Chainlink's own framing overstates its role in at least two verified cases** — the Swift Jan-2026 tokenised-bond trial (Swift does not name Chainlink) and the DTCC July-2026 JPM↔CME tokenized-Microsoft-collateral trade (absent from DTCC's release).
25. **Unspent `gasLimit` on CCIP messages is not refunded.**
26. **A new chain cannot self-onboard.** Chainlink Scale is a commercial arrangement in which the chain subsidizes oracle operating costs.
---

## 21. Comparison — who competes on what, where the concentration is, who gained and lost

### 21.1 The concentration, stated four ways

**By distributed value.** The top 4 chains — Ethereum, BNB Chain, Solana, Stellar — hold **$29.69B of $37.45B, or 79.3%**. Ethereum alone holds **45.7%**. The bottom 20 of the 38 tracked networks hold, collectively, under 1%.

**By single asset.** Five chains have a single asset worth ≥16% of their entire RWA book:

| Chain | Single asset | Value | Share of chain's RWA | Holders | 30d transfers |
|---|---|---|---|---|---|
| **Canton** | Broadridge DLR | $379.44B | **100%** | **0** | **$0** |
| **Provenance** | Figure FIGR_HELOC | $20.81B | **~100%** | — | — |
| **Avalanche** | DOM X Arizona Copper-Gold (AZX1) | $11.06B | **83%** | **3** | **$0** |
| **XRP Ledger** | Justoken JMWH (LatAm electricity MWh) | $2.23B | **50.4%** | **19** | **0 ever** |
| **Polygon** | Justoken JSOY + JSOY_OIL | $586.96M | **50%** | — | — |
| **Stellar** | Realiz VuMe Bond 2030 (TPT30) | $500M | **16.3%** | **1** | **$0** |

**Two of those six are the same issuer.** Justoken — the successor to Agrotoken, which was one of Algorand's flagship RWA projects — is simultaneously the largest single RWA on XRP Ledger and half of Polygon's RWA book. `agrotoken.com` 301-redirects to `justoken.com`.

**By platform.** Securitize is $4.89B across 24 assets on 10 networks and is the #1 tokenization platform overall; it is 50.5% of Avalanche's distributed value and Solana's #4 platform. Spiko is $2.27B globally, 61% of it on Stellar and 57% of Arbitrum's distributed value. Ondo is #2 globally at $3.58B / 441 assets / 192,056 holders. **Removing any one of these three would materially reshape three different chains' league tables.**

**By what the money actually is.** Across all 20 ecosystems, **tokenized treasuries and money-market funds are ~$16.17B of $37.45B distributed (43%)**, commodities $4.58B, active strategies $3.54B, PE/VC $2.29B, tokenized stocks $2.28B. Real estate is **$202.49M globally — 0.54%** — across 105 assets in 11 countries. **The RWA market is, overwhelmingly, a tokenized-cash-management market.**

### 21.2 Gainers and losers over twelve months

rwa.xyz total RWA value excl. stablecoins, Aug 2025 → Aug 2026. The global pool went from **$13.21B (blended) to $37.45B distributed, +183%** — so a chain needed to roughly triple just to hold share.

| Ecosystem | Aug 2025 | Aug 2026 | Change | Share move | Verdict |
|---|---|---|---|---|---|
| **BNB Chain** | ~$1.8B (YE 2025) | **$5,835,001,227** | **+224%** | → **#2** | **Biggest gainer.** 100% distributed, 309,680 holders (+92% in 30d) |
| **Solana** | $482,065,084 (#4) | **$3,813,458,335 (#3)** | **+691%** | 3.7% → ~10% | **Biggest gainer by rate.** 324,219 holders; 95% of global tokenized-stock volume |
| **Stellar** | $450,507,702 (#5) | **$3,145,297,403 (#4)** | **+598%** | 3.5% → 8.19% | Grew on every axis; ~$500M is a 1-holder asset |
| **XRP Ledger** | $158,767,457 (#11) | $4,426,354,668 (#11) | +2,688% headline / **+132% transferable** | flat rank | Headline is registry entries; **transfer volume −83%, DeFi TVL −68%** |
| **Base** | $70,458,020 | $370,626,689 | **+426%** | 0.5% → 0.93% | Holders 743 → **36,659 (+4,834%)** — best distribution growth anywhere |
| **Avalanche** | $740M (Oct 2025) | $1.92B distributed | +160% | #5 | Grew on institutional tickets; **DeFi TVL −76%** |
| **Monad** | not tracked | **$465,546,606 (#10)** | new | 0 → 1.24% | **New entrant, straight into the top 10** |
| **Arbitrum** | $316,089,466 | $839,556,168 | +166% | 2.4% → 2.19% | Grew but held share flat; **stablecoins −51%** |
| **Ethereum** | $7,066,337,403 | $17,202,482,314 | +143% | **54.4% → 45.7%** | **Grew 2.4× and still lost 9 points of share** |
| **Polygon** | $365,764,332 | $1,172,099,254 | +220% headline / **+35% like-for-like** | **2.8% → 1.32%** | DefiLlama measure **−26%**; issuers cut positions 80–99% |
| **Plume** | $164.84M | $117.99M distributed | **−28%** | falling | **Stablecoins −92.4%**; chain fees $54/day |
| **Aptos** | $720,855,469 (**#3**) | $639,892,755 (**#17**) | **−11%** | 5.5% → 1.7% | **Fell 14 places. RWA holders 2,434 → 10.** |
| **Sui** | $17,699,555 (#18) | $14,328,080 (#27) | **−19%** | 0.1% → 0.04% | Fell 9 places; still one Ondo asset |
| **Algorand** | $259,666,500 (**#8**) | $47,620,500 (**#19**) | **−82%** | 2.0% → 0.13% | **Fell 11 places** — the steepest rank decline. Decline is EXOD's share price, not redemptions |
| **Tezos / Etherlink** | not tracked | not tracked | TVL **−57%** each | — | Etherlink −81% from its Nov-2025 peak |
| **Injective** | not ranked | **$0.00** | unchanged | — | Never ranked. Chain TVL −60% |
| **Canton** | $395.94B (Nov 2025) | $379.44B | **−4%** | — | Logos grew; numbers did not |
| **Provenance** | DefiLlama TVL $101.2M | **$1.572B** | **+1,454%** | — | **Strongest real-TVL growth of any chain.** HASH **−78%** over the same period |
| **Hedera** | no baseline | $150.04M | n/a | — | −14% distributed in 30 days |

**The pattern in one line:** the winners of the last twelve months were the chains with **distribution** (BNB Chain 309K holders, Solana 324K, Base 36K), not the chains with compliance primitives. **The three chains with the most complete ledger-level compliance stacks — Algorand, XRPL and Tezos — placed −82%, +132% transferable, and −57% respectively.**

### 21.3 Which ecosystems compete on what

The 20 ecosystems fall into five competitive groups that barely overlap.

**Group 1 — Liquidity and composability incumbency (Ethereum, and its L2s as satellites).**
Compete on: deepest issuer roster, $155B of stablecoins, ERC-3643's $32B network effect, credible neutrality. Ethereum's own pitch is explicitly *"no single point of failure, no central coordinator, **no pause button**."* Arbitrum and Base compete for the same issuers with cost and, in Base's case, a native token standard. **Weakness: no protocol-level compliance, no privacy, and holder concentration so extreme (BUIDL 8 holders, JLTXX 5) that there is no secondary market.**

**Group 2 — Retail distribution at scale (BNB Chain, Solana, Base).**
Compete on: getting a product into hundreds of thousands of wallets and having it trade. BNB Chain 309,680 RWA holders and $10.75B of 30-day transfer volume; Solana 324,219 holders, 95% of global tokenized-stock volume, and **$479.59M of RWA actually used as DeFi collateral** — the only chain where that number is material. **Weakness: almost everything is a wrapper. BNB's own analysis concedes xStocks holders "do not own the underlying stock"; Ondo GM holders "receive economic exposure rather than shareholder rights."**

**Group 3 — Ledger-level compliance primitives (Stellar, XRPL, Algorand, Hedera).**
Compete on: transfer control encoded in the ledger, no smart contract required. XRPL's pitch is the sharpest: *"Issue, manage, and trade real-world assets **without needing to build smart contracts**… eliminating the need for smart contracts."* Algorand's is the strongest on paper. Hedera's HTS keys are the most granular. **Weakness — and this is the single most important finding in this document: the primitives are excellent and almost entirely unused.** XRPL's permissioned DEX is *"live but empty."* Algorand has had `DefaultFrozen` + Freeze + Clawback since 2019 and has one static equity token. Stellar's BENJI, sgBENJI and YLDS have **zero lifetime DEX trades**, and RWA collateral in Stellar's largest lending market is **$67,800 — 0.05% of TVL**. Tezos wrote the standard (TZIP-15) and **withdrew it**.

**Group 4 — Permissioned institutional ledgers (Canton, Provenance, Avalanche Evergreen, Intain).**
Compete on: privacy, known counterparties, atomic DvP inside existing market infrastructure. Canton's Daml model encodes compliance as **signatories and controllers on the contract itself** — the transfer is *impossible* without authorization at the ledger level. Provenance's Marker + Attribute + Name + Exchange modules do the same thing on Cosmos, with a **native `*.kyc.pb` attribute registry** the chain consults at transfer time. Avalanche's Evergreen offers per-chain validator permissioning and jurisdictional geofencing at **1.33 AVAX/month per validator**. **Weakness: essentially zero distribution and zero composability.** Canton: 0 holders, $0 transfer volume, **$197,650 of DefiLlama TVL against a $4.27B token**. Provenance: 189 holders, distributed value **0.105%** of headline. Intain: **0 holders, $0 volume**. Avalanche: 9,208 holders and **less DeFi TVL ($441M) than its own RWA distributed value ($1.92B)**.

**Group 5 — RWA-narrative chains (Injective, Plume, and, differently, Aptos/Sui).**
Compete on: being *the* RWA chain in positioning. **Both flagships failed on inspection.** Injective has **$598** of tokenized RWA against an "$11 billion issued" marketing claim; its business is USDC-settled synthetic perps on RWA price feeds, as its own docs state. Plume has real assets ($118M) and a real, primary-source-verifiable SEC transfer-agent registration — but a chain earning **$54/day in fees**, stablecoins down **92.4%**, and an Apollo vault holding **$100,100**. Aptos fell from #3 to #17 with **10 RWA holders**; Sui has one Ondo asset and zero holders.

**Cross-cutting infrastructure (Chainlink).** Not a competitor to any of them — a dependency for most. **CCIP spans 77 mainnet networks and 266 tokens**, including Monad, Solana, BNB Chain, Base, Arbitrum, Avalanche, Aptos, Hedera, Plume, Etherlink and (since 2026-07-14) Canton. ACE is the only chain-agnostic compliance engine with GLEIF vLEI and ERC-3643 Association integration — but it is **private beta, EVM-only, on 5 mainnets**, and **not on Canton, Solana, Aptos or Monad**. **Chainlink reaches almost none of the ledger-compliance chains: Stellar has Data Streams only; XRP Ledger, Algorand, Sui and Tezos L1 have nothing; Provenance has no Chainlink support of any kind.**

### 21.4 The compliance-primitive landscape, side by side

The most decision-relevant cut. "Native" means enforced by the protocol without a smart contract; "app-layer" means implemented in contract code.

| Ecosystem | Transfer control | Identity / KYC | Forced transfer / clawback | Privacy | Real usage |
|---|---|---|---|---|---|
| **Ethereum** | app-layer (ERC-3643, ERC-7943 Final 2026-05-26) | ONCHAINID (app-layer) | via standard | roadmap only, pre-Hegotá | **$32B on ERC-3643 — the largest by far** |
| **Arbitrum** | none — *"bring your existing compliance stack"* | none | none | none | — |
| **Base** | **B20 native precompile** — role-based access, transfer policies, **freeze-and-seize**, live 2026-07-08 | EAS on mainnet; Base Verify = **social signals, Sepolia only** | freeze-and-seize | none | **no named RWA issuer confirmed using it** |
| **Polygon** | ERC-3643 founding member; **T-REX Ledger is a separate CDK chain** | **Privado ID spun out**, now independent | via standard | none | T-REX Ledger targets $100B by Jun 2027 |
| **Avalanche** | **subnet allowlist precompiles** (`0x0200…0000/0002`) — deployer + tx allowlists, Admin/Manager/Enabled roles | **off-chain**; Spruce used Quadrata + NTTs | — | privacy by chain isolation | Evergreen; Intain L1 has 0 holders |
| **BNB Chain** | none native; BAS attestation service | zkPass, Sign Protocol, BAS | none | roadmap **Phase 0** | — |
| **Solana** | **Token-2022**: Transfer Hooks, Default Account State (frozen), Permanent Delegate, Pausable, Permissioned Burn | Solana Attestation Service (Civic, Range, SumSub) | **Permanent Delegate** | **Confidential Transfers LIVE on mainnet**, with an ElGamal auditor key on the mint | **Ondo GM uses transfer hooks in production**; R3 cited Token-2022 explicitly |
| **Aptos** | Fungible Asset `TransferRef` freeze + **Dispatchable FA hooks** | none | via TransferRef | none | **RWA DeFi utilization $0** |
| **Sui** | **Permissioned Asset Standard**, Closed-Loop Token (`key` only, actions disabled by default), regulated coins with `DenyCapV2` + system `DenyList` at `0x403` + **global pause** | none | deny list | Confidential Transfers **Devnet only** | **no RWA issuer using any of it** |
| **Injective** | **`permissions` module** — RBAC namespaces, bitmask actions incl. **`SUPER_BURN`**, wasm contract hook, EVM `isTransferRestricted` | none | `SUPER_BURN` | none | **zero tokenized RWA uses it** |
| **Plume** | ERC-3643 (app-layer) | **no provider documented as live**; docs still future-tense | via standard | none | 486 assets |
| **Canton** | **Daml signatories / observers / controllers** — authorization at the ledger level; transfer impossible without it | **participant nodes are KYC'd legal entities** | via contract | **sub-transaction privacy; no global state** | 1 asset, 0 holders |
| **Provenance** | **Marker `RESTRICTED_COIN`** (`send_enabled=false`), 8 access grants, **Required Attributes with wildcard matching**; Exchange module can require attributes for order creation | **native Attribute + Name modules** — `*.kyc.pb` registry the chain consults at transfer time | **Force Transfer** (moves coins without the holder's signature) | encrypted off-chain object store + on-chain hashes | **Figure only** |
| **Stellar** | `AUTH_REQUIRED` / `AUTH_REVOCABLE` / `AUTH_CLAWBACK_ENABLED`; **SEP-8** per-transaction approval server | **SEP-12 KYC API** (anchor-side); no on-chain identity — SDF paid **$1M to port ERC-3643** | clawback (forward-only) | Confidential Tokens = **Developer Preview** | **Franklin Templeton uses all three flags**; WisdomTree uses SEP-8 |
| **XRP Ledger** | trust lines, Freeze + **Deep Freeze**, MPTs, **Permissioned Domains (XLS-80)**, **Permissioned DEX (XLS-81)** | **Credentials (XLS-70) — native on-ledger KYC attestation** | Clawback (opt-in, irreversible to enable) | ConfidentialTransfer XLS-96 **In Development** | **Ondo OUSG uses RequireAuth + Clawback. The $2.23B JMWH has no allowlist.** Permissioned DEX *"live but empty"* |
| **Algorand** | **ASA `DefaultFrozen` (immutable) + Freeze Address** — symmetric freeze since 2019 | none | **Clawback Address** — first-class | none | **essentially none** |
| **Tezos** | **NONE.** TZIP-15 transferlist **Withdrawn** | **NONE.** TZIP-19 DID **Withdrawn** | none | none | zero |
| **Hedera** | **HTS keys: KYC, Freeze, Wipe, Pause, Supply, Admin + `freezeDefault`** — but **fixed at token genesis and irreversible in both directions** | DIDs/VCs exist as Application HIPs but **are not wired into HTS** | **Wipe burns; no force-transfer** | none | Archax uses HTS natively |
| **Monad** *(target chain)* | none native today | none native today | — | none | Chainlink **CCIP + 96 Data Feeds + Data Streams + 2 PoR + 3 NAVLink all live**; Chronicle Verified Asset Oracles live; tokenized equities live via Anchored Finance / Monday Trade |
| **Chainlink ACE** | **chain-agnostic Policy Manager**, 13 prebuilt audited policies (Allow/Deny, Volume Rate, RBAC, Interval, Pause, **SecureMint** reading a PoR feed) | **CCID** — `bytes32` identity across EVM chains, reserved `common.kyc/kyb/aml/accredited` types, **n-of-m corroboration across IDV providers**, `Invert` flag for "must not be sanctioned"; compatible with **ONCHAINID, EAS, LEI/vLEI, DIDs** | via CCT Compliance Extension | policies enforced on- or off-chain via DON permits | **Private beta, EVM-only, 5 mainnets** (Ethereum, Arbitrum, Avalanche, Base, Polygon). Named: **Apex Group, GLEIF, ERC-3643 Association, Sumsub, Persona, Tangem, Caliber, Bridgetower, Turtle** |

**Three observations fall straight out of that table.**

1. **Ledger-level compliance is not scarce — adoption of it is.** Nine of the twenty ecosystems ship some form of native transfer control. Only three have a named production RWA issuer using it: Stellar (Franklin Templeton), XRPL (Ondo), Hedera (Archax). Everywhere else the primitives sit unused while issuers default to app-layer ERC-3643.
2. **The winner in standards is a free, open, chain-agnostic one.** ERC-3643 carries **~$32B across 120+ customers on a standard nobody owns**, with an ISO standardization initiative underway. Polygon is a founding association member; Plume joined; Avalanche's largest asset uses it; Chainlink ACE integrates it; Hedera bolted it into ATS in Nov 2025. **No chain has captured value from a proprietary compliance standard.**
3. **Identity is the actual gap, not transfer control.** Every chain in the table can freeze, seize or gate a transfer. Almost none can tell the chain *who* the counterparty is. Stellar has no on-chain identity and paid to import Ethereum's. Hedera has DIDs that its own token service cannot read. Tezos withdrew its DID standard. Base's identity layer verifies X and TikTok accounts. **Provenance's Attribute + Name modules and XRPL's Credentials are the only two native, production identity registries a transfer check can consult — and Chainlink CCID is the only cross-chain one.**

### 21.5 Patterns that repeat across all twenty

**1. Headline numbers are flow figures, stock figures and marketing figures, mixed indiscriminately.** Canton's $379.44B is Broadridge's *daily repo turnover* in an asset-value field. Figure's "$29B" is *cumulative lifetime originations* since 2018. Injective's "$11B issued" is cumulative notional against $598 held. Plume's Arc promised "$4B of committed assets" against $151M delivered. **rwa.xyz's global "Represented" total is 90.4% one company's daily repo book.** Anyone quoting "the RWA market is $400B+" is quoting that.

**2. Holder counts are the tell, and they are tiny.** BUIDL 8 on Ethereum, 6 on Avalanche, 4 on Arbitrum. JLTXX 5. CUMIU 1. Coinbase Bitcoin Yield Fund 1. Mubadala MCAS-TA 1. Realiz TPT30 1. Justoken JMWH 19. Aptos **10 across the entire chain**. Canton **0**. Sui **0**. Against that: BNB Chain 309,680, Solana 325,671, Robinhood 367,028. **The institutional-grade assets have no holders; the assets with holders are wrappers.**

**3. Assets are parked, not used.** Stellar: BENJI, sgBENJI and YLDS have **zero lifetime DEX trades**; RWA collateral in Blend is 0.05% of TVL. Aptos: RWA DeFi utilization **exactly $0**. XRPL: no protocol above $100,000. Canton: $197,650. Algorand: $0 monthly transfer volume on its only tracked asset. **Solana is the outlier at $479.59M of RWA-in-DeFi, and Sui — with one asset — has the highest utilization *rate* at 21.09%.** The industry-wide figure cited by BeInCrypto is that *"roughly half of the broader tokenization market shows no weekly trading activity at all."*

**4. Chains abandon the metric they cannot win.** Plume published *"TVL Is Meaningless"* (2025-08-22) the same month its TVL peaked, then adopted a holders metric it overstates by 3.4×. Injective's sponsored research argues *"volume and revenue, not TVL, are the gauges that fit."* Both then cite replacement metrics a third-party tracker contradicts.

**5. Aggregators disagree materially, and single-source figures are unsafe.** rwa.xyz vs DefiLlama differ by **2.7× on Algorand** (Lofty/Vesta/Meld uncounted), **2.3× on Stellar stablecoins** (USDY classified differently), **~1.9 million to one on Canton**, and **33× on Plume** internally. rwa.xyz omits Etherlink entirely despite provable assets, publishes 4,064 and 199 simultaneously as XRPL's holder count, and shows Provenance's league table at $616.0M against a $20.80B header. DefiLlama's Injective perps figure is 3,300× its own Helix adapter on the same page.

**6. Announced ≠ shipped, at a remarkably high rate.** Figure/YLDS on Sui (Oct 2025) — never appeared. MatrixDock/XAUm on Sui — contradicted by the issuer's own network list. Goldfinch on Plume — absent. PayPal PYUSD on Plume — not visible. Aptos Ascend (Microsoft, SK Telecom, BCG, April 2024) — no follow-through. Avalanche Spruce — still a testnet three years on. Deloitte's FEMA subnet — no trace. Ripple–Archax's "$1B+ by mid-2026" — delivered $55.4M, an 18× shortfall, 99.99% of it an affiliate's own equity. **Injective's announced SEC transfer-agent filing could not be found in EDGAR at all.**

**7. Issuers are consolidating onto fewer chains, and they are voting with their feet.** Securitize took Apollo ACRED to Sei. Figure took its retail RWA product to **Solana**, not its own Provenance. Archax's newest large issuance went to **XRPL**, not Hedera. Agrotoken left Algorand and became Justoken on **XRPL and Polygon**. Tether left Algorand. Midas withdrew 98.5% of its Etherlink position. Spiko's 2026 expansion went to Base and Solana, not Etherlink. Superstate is down 94% on Plume. **Hamilton Lane's flagship 2023 Polygon deal produced ~$4M of live on-chain value three years later.**

**8. Every permissioned model trades distribution for control, and the trade is visible in the data.** The correlation across the twenty is close to perfect: the more control a chain gives issuers, the fewer holders its assets have. Canton (maximum control) → 0 holders. Provenance → 189. Avalanche → 9,208. Aptos → 10. Against BNB Chain (minimum control) → 309,680. **No ecosystem in this document has yet demonstrated both.**

### 21.6 What is conspicuously missing across the entire landscape

Not chain-specific — these gaps recur on all twenty:

- **No cross-chain identity that issuers actually use.** ONCHAINID is app-layer and Ethereum-centric. Privado ID was spun out of Polygon and is now independent. Stellar has none and paid $1M to import Ethereum's. Hedera's DIDs cannot be read by its own token service. **Chainlink's CCID is the only chain-agnostic attempt — and it is private beta on 5 EVM mainnets, its credential checks are attestation-only, its address mappings are publicly correlatable by design, and its named users are compliance vendors and small issuers, not BlackRock.**
- **No compliance audit trail that records denials.** Chainlink ACE — the most advanced compliance engine in the landscape — **indexes only successful transactions**, because its `PolicyRunComplete` event only persists on success. **A rejected transfer leaves no queryable record.** Every ledger-level scheme in the table has the same property: a transfer that fails an authorization check simply reverts, and nothing durable records why.
- **No native privacy on any public chain with real RWA volume.** Solana's confidential transfers are live but no RWA issuer is confirmed using them. Sui's are on Devnet. Ethereum's are pre-Hegotá with no dates. XRPL's XLS-96 is In Development. **Canton has it, and Canton has zero holders** — the only chain that solved privacy solved it by removing public verifiability entirely.
- **No secondary market for institutional product anywhere.** Injective built the best CLOB design in crypto and listed zero tokenized RWAs on it. Sui's DeepBook has no RWAs to trade. XRPL's permissioned DEX is empty. Orca's permissioned pools (May 2026) and Figure ATS are the two working exceptions, both very new.
- **No jurisdictional coverage beyond the US.** Hedera's ATS hard-codes Reg S / Reg D 506(b) / 506(c) and states "USA supported" with no other jurisdiction implemented. Every other chain leaves jurisdiction to the issuer's off-chain transfer agent.
- **No resolution of the "represented vs distributed" problem.** ~92% of the industry's headline value cannot move. The chains with the largest numbers (Canton, Provenance, Avalanche, XRPL, Aptos) are the chains where the assets are least able to leave their issuing platform.
- **No RWA-specific grant program on most major chains.** Solana Foundation ($100M+, 500+ projects) has none. Sui Foundation has none and discloses no total. Aptos's is unverified. Tezos's grants page contains zero occurrences of "RWA" or "tokeniz". Only **Arbitrum's STEP** (~$45M across 8 issuers) and **BNB Chain's RWA Incentive Program** (size undisclosed) are explicit — and STEP is DAO treasury money buying its own chain's RWAs.

---

## 22. Explicitly unverified — do not treat as established

Recorded so nothing in this document is mistaken for confirmed fact.

**Cross-cutting.** Per-chain support matrices for Chronicle, RedStone and Pyth beyond what is cited. Per-chain custody support for Fireblocks, Anchorage, BitGo, Copper, Coinbase Custody/Prime, Zodia and Komainu, except where individually noted. Verite / Circle Verite and Quadrata current status on any chain.

**Ethereum family.** Current status/chains of Credix, Untangled (beyond $151k on Stellar), Pact, Huma (beyond Solana), M^0, INX, ADDX, Parcl, Swarm (values shown as "—"). **Ondo Chain / "Ondo Network"** mainnet status (announcement dated 2026-07-27, no launch confirmation). **Converge** mainnet status, stack and TVL. Whether **Coinbase Project Diamond** settles on Base. **JPMD's circulating supply.** **Mercado Bitcoin's reported $200M Polygon plan**; **Polygon–Cathay**; Colin Butler's exit date. Whether Polygon Labs' 2026 layoffs touched its RWA team. Existence of an **Arbitrum STEP 3**. EIB, Goldman GS DAP, City of Lugano and KfW on Ethereum mainnet; the exact chains of SG-FORGE's 2026 issuances.

**Avalanche / BNB.** Mainnet status of **Spruce**. What **Avalanche Vista** actually purchased. **Deloitte's FEMA subnet** current status. **Nomura/Laser Digital and Zodia on Evergreen — no supporting evidence was found at all; do not repeat this claim.** Current KKR / Apollo ACRED / Hamilton Lane / ParaFi sizes on Avalanche specifically. Ava Labs + Stripe/Bridge; Uptick, Opulous, MELD, Zeebu. Exact **Granite** activation date. **Chainlink Proof-of-Reserve on Avalanche.** On BNB: BounceBit, MANTRA, Plume bridge, StraitsX XSGD, Matrixdock STBT, Pendle RWA pools, Helio, Binance Earn RWA products; **Binance/Ceffu tokenized-treasury off-exchange collateral**; Solv's BNB-specific RWA figure; the total size of the RWA Incentive Program.

**Solana / Aptos / Sui.** The **$724M Ctrl Alt discrepancy** on Solana (rwa.xyz vs DefiLlama) — ~19% of Solana's total, unresolved. The **Libre → KAIO rename** as a formal rebrand. Homebase, Credix, Baxus, Zeus Network, Agora AUSD on Solana, RLUSD on Solana, SOL Strategies on Opening Bell, Dinari's Solana support. **Bitwise on Aptos** (probably a misattribution). Aptos Foundation's RWA grant track — **aptosfoundation.org and aptosnetwork.com were unreachable behind a Vercel 429 checkpoint across every attempt**, so Aptos's first-party copy is under-covered. Sui's Permissioned Asset Standard detail page 404s; ika.xyz returned HTTP 522 throughout; **Alibaba Cloud ↔ Sui could not be corroborated at all.**

**Injective / Plume.** **Injective's SEC transfer-agent filing** — announced 2026-07-16, **not present in EDGAR** under any search. **REX-Osprey INJ ETF** — no matching registrant found. **Injective's $150M Ecosystem Fund deployment** — no public accounting. **DefiLlama's $215.17M/24h Injective perps figure** — irreconcilable with the indexer census (~$14M), with DefiLlama's own Helix adapter ($65,794), and with $9,810/day of chain fees. `USDi` (100,009,951 units in Injective's bank module) — identity and value unestablished, excluded from all totals. **Plume's valuation** at any round. Plume's Goldfinch, PayPal PYUSD, uranium, solar, GPU and durian assets. Messari's two Injective reports were read via indexed snippets only (Vercel bot challenge).

**Canton / Provenance.** Digital Asset's **"$3.6T in assets"** — no primary source; **do not use**. **"$4 trillion+ of tokenized RWAs"** — traced only to a relayed social post. Canton's **Super Validator count** (13 live vs 45+ vs 50+) and **validator count** (600 / 800+ / 876 / 1,000) — irreconcilable. Canton **CIP voting threshold** (9-of-9 vs two-thirds) — contradictory. rwa.xyz's **Provenance league table $616.0M vs $20.80B header** — unexplained. Provenance **Distributed −90.85% / transfer volume −98.91% in 30 days** — no public explanation. **USDF Consortium** activity on Provenance. **3iQ** on Canton. Deutsche Börse/Clearstream and Euroclear **live production** on Canton.

**Stellar / XRPL / Algorand / Tezos.** SDF investments in Bitbond, Mykobo, Fasanara — none appear in the published portfolio. MoneyGram's on-chain MGUSD supply. Franklin Templeton × Binance sgBENJI linkage. **JMWH's reserve attestation, CAMMESA endorsement, CNV Resolución 1058/2025 authorization, and the flat $60.00/MWh valuation methodology — none could be retrieved.** Whether XRPL's Credentials, Permissioned Domains and MPT objects are used at all (a `ledger_data` scan was inconclusive). Total XRPL Grants funding awarded. Ripple's Federal Reserve master-account application. The outcome of Senator Warren's 2026-05-18 OCC letter. Whether Lofty is still actively issuing on Algorand. Algorand's historical program figures (the $500M Viridis fund, accelerator sizes). Whether SG-FORGE's 2021 Tezos EUR 5m contract is still live on-chain. Bitcoin Suisse and Tezos Israel / Bank Leumi.

**Hedera.** **No Aug-2025 rwa.xyz value for Hedera exists — any "Hedera RWA grew X% YoY" claim sourced to rwa.xyz is fabricated.** Guardian carbon-credit volumes, DOVU, Tolam Earth, ServiceNow and UNFCCC involvement. Ownera deployments. Zoniqx, Suku, Zeal/Standard Custody, LimeChain. **Archax's ">$300 million" claim does not reconcile** with rwa.xyz's $123.03M. Rows 26–93 of the Hedera asset table could not be enumerated. HBAR Foundation fund sizes beyond the Crypto Economy Fund's $155M. Exact departure dates for Boeing, DBS, UCL, Worldpay and COFRA. Project Acacia's Q1-2026 findings report. **SWIFT ↔ Hedera and DTCC ↔ Hedera tokenization — actively refuted, not merely unverified.**

**Method caveats to carry forward.**
1. **rwa.xyz changed its taxonomy on 2025-11-21**, splitting Distributed from Represented (originally "Isolated"). Every Aug-2025 → Aug-2026 comparison in this document crosses that boundary and is **not strictly like-for-like**. Polygon's and XRPL's headline growth are largely artefacts of it.
2. **DefiLlama year-ago figures backfill today's protocol set through history**, biasing 2025 baselines low and growth rates high. Where cross-checked against archived rwa.xyz, the two agree within ~15% for Ethereum, Arbitrum and Polygon, but diverge 2× for Base (Anzen V2).
3. **rwa.xyz gates several columns behind login**, so some 30D and market-share cells could not be read.
4. **Chain attributions come from two places** — rwa.xyz's per-asset network tags and DefiLlama's per-protocol `chains` array — and they occasionally disagree (e.g. R25: Polygon per Polygon's blog, Pharos per DefiLlama).
5. **The WebSearch quota for this research session was exhausted (200/200) partway through.** Later work ran through direct WebFetch, `r.jina.ai` retrieval of known URLs, Bing News RSS, public APIs (DefiLlama, CoinGecko, XRPL JSON-RPC, Stellar Horizon, Algorand indexer, TzKT, Hedera mirror node, Etherlink Blockscout) and SEC EDGAR. Items marked unverified above are gaps in coverage, not negative findings — except where explicitly stated as refuted.
