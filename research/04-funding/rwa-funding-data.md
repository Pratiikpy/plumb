# RWA Funding Data — Feb 2026 to Aug 2026 (with 2025 trend context)

**Compiled:** 2026-08-05
**Window of focus:** Feb 2026 – 5 Aug 2026. Trend context extends back to Jan 2025.
**Nature of this document:** Data gathering only. No recommendations, no decisions. Descriptive analysis only.

---

## 0. Method, coverage and confidence

**What is in scope.** Every funding round I could verify in real-world-asset tokenization *plus* the adjacent categories that underwrite the same thesis: tokenization infrastructure, on-chain identity/KYC, compliance and Travel Rule tooling, stablecoin infrastructure and payment rails, institutional custody, transfer agents, on-chain private credit, and tokenized treasuries/MMFs.

**Primary sources used.** CryptoRank quarterly fundraising reports; CoinGecko H1 2026 crypto VC report and RWA Report 2026; the *Capital on Chain* "OnChainFi Deals of the Week / Monthly" series (a systematic week-by-week deal tracker for on-chain finance — the single densest source found, cited throughout); CoinDesk; The Block; Fortune; Forbes; RootData monthly summaries; company press releases; rwa.xyz-derived market data; Crunchbase News.

**Confidence conventions used throughout:**
- Amounts and dates without a qualifier are reported by at least one named primary outlet.
- `UNCONFIRMED` = reported as in-progress, rumoured, single-sourced, or contested.
- `undisclosed` = the round is real and confirmed but the amount was not published.
- Where two sources disagree on an amount, both figures are given.

**Known gaps — stated plainly:**
1. Web-search quota was exhausted partway through collection; the last ~20% of gap-filling was done via direct page fetches and alternate search engines. Coverage of very small (<$3M) rounds in Feb–Mar 2026 is therefore thinner than for Apr–Aug 2026.
2. The *Capital on Chain* archive does not expose posts before roughly June 2026 through its public archive index; individual weekly posts for weeks 5–14 (late Jan–early Apr 2026) were retrieved by direct URL, but weeks 4, 13 and 15–20 returned 404 or were not reachable. April and May are covered by that source's monthly roll-ups instead. **Late March 2026 (approx. 23–29 Mar) is the weakest week in this dataset.**
3. DefiLlama's `/raises` endpoint returns HTTP 403 to automated fetches, so its raw category-tagged dataset could not be pulled directly. Its data is reflected only indirectly via secondary reporting.
4. Several 2026 rounds are known to exist but had no amount published (Corastone, Republic, Centrifuge/Coinbase, TruFin, Splyce, Libeara's April tranche, FairSquare Lab, Notabene/Ripple, Tenor). They appear in the tables with `undisclosed`.
5. Quarterly RWA-specific capital totals in §9.2 are a **bottom-up tally of the rounds in this document**, not an authoritative market total. They are systematically *understated* relative to reality because undisclosed rounds contribute zero. This is flagged again at the point of use.
6. **Section 9.2's RWA-only quarterly series has no authoritative public equivalent.** No source I found publishes a clean RWA-only quarterly funding series. The closest public anchors are "RWA attracted >$2.5B in VC commitments across 2025" and RootData's "RWA/DePIN ≈ 8.6% of June 2026 deal capital." My tally is built from named rounds and should be read as a floor.
7. **Cleanverse International Pte. Ltd.: no funding is findable at all** (§5). That is a verified negative, not an unsearched gap — see the entry for exactly what was checked.
8. **A discrete, sized Monad ecosystem fund could not be verified** (§5). Monad's own authoritative `llms.txt` names no such fund. Cumulative Monad funding totals conflict across three sources; all three are recorded rather than one being chosen.

**On de-duplication.** A handful of companies legitimately span categories (a transfer agent that is also an issuer; a custodian that is also stablecoin infrastructure). Where the *same round* would otherwise appear in two master tables, it has been kept in **one** table only — the one matching its primary category — and the richer detail folded into that single row. Seven such duplicate rows were removed during compilation. Where a company appears more than once it is because it genuinely raised more than once (e.g. Superstate Jan + Apr 2026; Augustus May + Jul 2026; JPYC Feb + Apr 2026; Turnkey Jun 2025 + May 2026; Digital Asset Jun + Jul 2026; Elliptic May + Jul 2026).

**On the two research streams.** Adjacent-category coverage (stablecoin infrastructure; identity/compliance/custody/transfer agents) was gathered as a separate parallel research pass and merged into this document. Where that pass **corrected** an earlier figure, the correction is marked inline in bold — notably: **Anchorage's $100M was a secondary/tender offer, not primary capital**; **Elliptic's Series D was led by One Peak at a $670M valuation**; **Slash's Series C was led by Ribbit Capital at $1.4B**; **Digital Asset's $355M was a Series D at ~$2B**. Three items that circulate widely were checked and **rejected as belonging to this window**: Chainalysis' $170M (2022, not Dec 2025), Hex Trust's $88M (2022), and a "$12.5M Texture" round (wrong company).

---

## 1. MASTER TABLE — Core RWA / tokenization / transfer agent / on-chain credit

Sorted by date, newest first. "Category" uses the requested taxonomy: infra / issuance / compliance / custody / marketplace / application.

| Company | Date | Stage | Amount | Lead investor | Category | Chain / ecosystem |
|---|---|---|---|---|---|---|
| Beezie | 2026-07-27 | Undisclosed round | $4.0M | not disclosed | marketplace (physical collectibles/TCG) | not disclosed |
| Tenor | 2026-07-26 | Seed | undisclosed | Variant | infra (fixed-rate lending) | EVM |
| Notabene | 2026-07-25 | Strategic | undisclosed | Ripple | compliance (Travel Rule) | multi-chain |
| Digital Asset (Canton) | 2026-07-21 | Strategic extension | $10M | Shinhan Financial Group; Standard Chartered Ventures | infra (privacy L1) | Canton Network |
| Alpaca | 2026-07-16 | Series E | $135M equity (+ up to $300M debt) | Peak XV | infra (tokenized-equity clearing/custody) | multi-chain |
| Glacis Labs / ZeroDelta | 2026-07 | Seed | $6.8M | Lightspeed Faction | infra (multichain clearinghouse) | multi-chain |
| Gauntlet | 2026-07 (wk 06–12) | Series C | $125M | SBI Holdings | infra (risk/yield for asset issuers) | multi-chain |
| EDX Markets | 2026-07 (wk 06–12) | Series C | $76M | SBI Holdings | infra (institutional trading/clearing/settlement) | n/a |
| M1X Global | 2026-07 (wk 06–12) | Seed | $5.5M | Paradigm; Breed VC | issuance (on-chain sovereign debt) | not disclosed |
| KOR Protocol | 2026-07 (wk 06–12) | Series A | $7.5M | 1kx; Blockchain Capital | marketplace (IP-rights clearinghouse) | Base |
| Figure Technology Solutions | 2026-07 (wk 06–12) | Debt (senior notes) | $600M | institutional buyers | application (blockchain consumer lending) | Provenance |
| Securitize (SECZ) | 2026-07-02 | De-SPAC / NYSE listing | ~$400M gross | Cantor Equity Partners II | issuance + transfer agent | Ethereum, Solana, Avalanche |
| Byzanlink | 2026-06 | Private placement | $1.0M | not disclosed | infra (Dubai RWA) | not disclosed |
| Renaiss Protocol | 2026-06-18 | Seed | $1.5M | not disclosed | infra | not disclosed |
| Multipli | 2026-06-18 | Strategic | undisclosed | Coinbase Ventures (Base Ecosystem Fund) | application (tokenized credit / RWA yield) | Base |
| Re | 2026-06 | Strategic | undisclosed | Coinbase Ventures | application (on-chain reinsurance capital market) | Base |
| Libeara | 2026-06 | Strategic | $14M | GSR | infra (institutional tokenization) | multi-chain |
| Allium | 2026-06 | Series B | $40M | Amplify Partners | infra (institutional blockchain data) | multi-chain |
| Cambrian | 2026-06 | Seed | $6M ($11.9M total) | Polychain Capital; Franklin Templeton | infra (yield/liquidity/risk data) | multi-chain |
| Ground | 2026-06 | Pre-seed | $3.6M | Bain Capital Crypto; ParaFi | infra (embedded on-chain yield API) | multi-chain |
| Receipts Depositary Corporation | 2026-06 | Round | $7M | LiveOak Ventures | infra (depositary receipts for digital assets) | n/a |
| Vinyl Equity | 2026-06 (wk 08–14) | Series A | $20M | Jump Capital | infra (transfer agent / shareholder records) | n/a |
| Digital Asset (Canton) | 2026-06-11 | **Series D** | $355M @ **~$2B val** | a16z crypto | infra (privacy L1 for regulated markets) | Canton Network |
| Morpho | 2026-06-09 | Growth round | $175M @ ~$2B val | Paradigm, a16z crypto, Ribbit (co-leads) | infra (on-chain credit network, RWA-backed lending) | Ethereum, Base |
| Figure → Kiavi | 2026-06 | M&A | $717M | Figure (w/ Sixth Street) | application (real-estate lending) | Provenance |
| Inveniam → MANTRA | 2026-06 | M&A (pending) | undisclosed | Inveniam Capital Partners | infra (private-market data + tokenization) | MANTRA Chain |
| XEFFY | 2026-06 | Angel/private | $20M | undisclosed strategics | infra (vault mgmt + on-chain RWA) | not disclosed |
| Ethena | 2026-06 (x2) | Strategic | undisclosed | Janus Henderson (one tranche) | issuance (synthetic dollar) | Ethereum |
| Jia | 2026-05-21 | Seed / extended seed | $3M | Coinbase Ventures | application (SME working capital) | Stellar |
| Centrifuge | 2026-05 | Strategic | undisclosed | Coinbase | infra (tokenized private credit) | Centrifuge / Ethereum |
| OnRe | 2026-05-05 | Series A | $5M | not disclosed | application (tokenized reinsurance) | Solana |
| Bullish → Equiniti | 2026-05-05 | M&A | $4.2B ($1.85B assumed debt + ~$2.35B stock) | Bullish | transfer agent | n/a |
| Functional Brands → Alchemy | 2026-05 | M&A (all-stock, pending) | $142.9M | Functional Brands | infra (gold-backed settlement) | not disclosed |
| Elliptic | 2026-05 | Series D | $120M | not disclosed | compliance (analytics/AML) | multi-chain |
| KAIO | 2026-04-20 | Strategic | $8M (total funding $19M) | Tether | issuance + distribution (institutional funds) | not disclosed |
| Pharos Network | 2026-04-08 | Series A | $44M @ $1B val (total $52M) | no single lead; Sumitomo Corp VC, SNZ, Chainlink, Flow Traders | infra (RWA L1) | Pharos L1 |
| AI Financial → Block Street | 2026-04 | M&A | $43M | AI Financial | issuance (token issuance + RWA tokenization) | not disclosed |
| Fence | 2026-04 | Round | $20M | not disclosed | infra (asset-backed finance, collateral monitoring) | not disclosed |
| SimpleChain | 2026-04 | Seed | $15M | not disclosed | infra (institutional RWA tokenization) | SimpleChain |
| Brix | 2026-04 | Round | $5.5M | not disclosed | application (tokenized EM yield) | not disclosed |
| Nuva Digital / Nuva Finance | 2026-04 | Seed | $5.2M | not disclosed | marketplace (tokenized RWA yield) | not disclosed |
| BlockInvest | 2026-04 | Strategic | €4M | UniCredit | issuance (tokenized securities, Italy) | not disclosed |
| 3F Labs | 2026-04 | Pre-seed + seed | $4M | not disclosed | infra (leveraged tokenized RWA exposure) | not disclosed |
| Brickken | 2026-04 | Pre-Series A | €3M (~$3.2M) | Dedagroup; GRX | issuance (tokenization platform) | multi-chain |
| Libeara | 2026-04 | Strategic | undisclosed | GSR | infra (regulated tokenization) | multi-chain |
| HQLAx | 2026-04 | Series C-1 | undisclosed | Broadridge | infra (collateral mobility, securities finance) | Corda |
| Splyce Finance | 2026-04 | Strategic | undisclosed | not disclosed | application (on-chain lending/yield) | not disclosed |
| Superstate | 2026-04 | Strategic (follow-on) | undisclosed | Invesco (expanded partnership) | issuance (tokenized funds) | Ethereum, Solana |
| Franklin Templeton → 250 Digital | 2026-04-01 | M&A | undisclosed (incl. BENJI tokens) | Franklin Templeton | issuance (asset manager) | multi-chain |
| Midas | 2026-03-30 | Series A | $50M (total $58.75M incl. $8.75M 2024 seed) | RRE Ventures; Creandum | issuance (tokenized yield products) | Ethereum + L2s |
| Valinor | 2026-03-30 | Seed | $25M | Castle Island Ventures | application (private credit on-chain) | not disclosed |
| Keyrock | 2026-03-31 | Series C | undisclosed @ $1.1B val | SC Ventures | infra (liquidity/market structure) | multi-chain |
| Republic | 2026-03 | Strategic | undisclosed | Hamilton Lane | marketplace (private-market tokenization) | multi-chain |
| Ironlight | 2026-03 (wk 16–22) | Series A | $21M | Greg Braca; Sei Development Foundation; Laidlaw PE | issuance + marketplace (tokenized securities) | Sei |
| Corastone | 2026-03 | Growth | undisclosed | Fidelity Investments; Future Standard; Hamilton Lane | infra (private-markets tokenization) | permissioned |
| Real Finance | 2026 (Q1, exact date unclear) | Private | $29M (incl. $25M commitment) | Nimbus Capital | infra (RWA infrastructure layer) | not disclosed |
| Better (mortgage credit) | 2026-02-23 | Credit deployment | $500M | Framework Ventures (partner) | application (tokenized mortgage credit) | Sky / Ethereum |
| Kresus | 2026-02 (wk 16–22) | Strategic | $13M | Hanwha Investment & Securities | infra (enterprise wallet + RWA workflows) | multi-chain |
| TruFin | 2026-02 (wk 23–01) | Strategic | undisclosed | SC Ventures | infra (institutional on-chain yield / RWA yield) | Ethereum |
| t54 Labs | 2026-02 (wk 23–01) | Seed | $5M | Anagram; PL Capital; Franklin Templeton | infra (identity/credit for AI agents) | multi-chain |
| Penguin Securities | 2026-02 (wk 02–08) | Pre-Series A | $18M | Mint Startup Fund II | issuance (institutional RWA products) | not disclosed |
| TRM Labs | 2026-02 (wk 02–08) | Series C | $70M @ $1B val | Blockchain Capital | compliance (blockchain intelligence) | multi-chain |
| Birch Hill Holdings | 2026-02 (wk 09–15) | Pre-seed | $2.5M | ParaFi Capital; Castle Island Ventures (co-leads) | infra (institutional on-chain lending / tokenized assets) | not disclosed |
| Inveniam + MEASA Partners | 2026-02 (wk 09–15) | Merger | undisclosed | n/a | infra (RWA data + institutional access) | n/a |
| Open World + VerifyMe | 2026-02 (wk 09–15) | Merger (Nasdaq vehicle) | undisclosed | n/a | issuance (public RWA tokenization vehicle) | not disclosed |
| Zoth | 2026-02 (wk 09–15) | Strategic | undisclosed | Taisu Ventures | application (stablecoin/RWA neobank) | multi-chain |
| Tenbin Labs | 2026-01-26 → 02-01 | Seed | $7.1M | Galaxy Ventures | infra (tokenized commodities/FX ↔ derivatives middleware) | not disclosed |
| Superstate | 2026-01-22 | Series B | $82.5M (total >$100M) | Bain Capital Crypto; Distributed Global (co-leads) | issuance + **SEC-registered transfer agent AND investment adviser** (FundOS, USTB, USCC, CUSHY) | Ethereum, Solana |
| Alpaca | 2026-01 | Series D | $150M @ $1.15B val | not disclosed | infra (brokerage/clearing for tokenized equities) | multi-chain |
| Propy | 2026-01 | Credit facility | $100M | Metropolitan Partners Group | application (on-chain real-estate settlement) | Ethereum/Base |
| Streamex (STEX) | 2026-01 | Public offering | $35M | Needham; Siebert Williams Shank (underwriters) | issuance (tokenized commodities) | not disclosed |
| Openmarkets Group | 2026-01 | De-SPAC (Nasdaq) | ~$300M | Lake Superior Acquisition Corp | infra (tokenized ↔ traditional equity bridge) | n/a |
| BitGo | 2026-Q1 | IPO | $212.8M @ ~$2.08B val | n/a | custody | multi-chain |
| OpenEden | 2025-12-03 | Strategic | undisclosed | Ripple (+ Lightspeed Faction, Gate Ventures, FalconX, Anchorage Digital Ventures, Flowdesk, P2 Ventures, Selini, Kaia Foundation, Sigma) | issuance (tokenized T-bills) | multi-chain (incl. XRPL, Kaia) |
| Spiko | 2025-07-17 | Series A | $22M | Index Ventures | issuance (tokenized MMFs, EU) | Ethereum, Polygon, Arbitrum, Base |
| Dinari | 2025-05-01 | Series A | $12.7M (total $22.65M; $32.4M all-time) | Hack VC; Blockchange Ventures (co-leads) — VanEck Ventures, F-Prime, Blizzard/Avalanche Fund; reportedly profitable | issuance (tokenized US equities) | Arbitrum, Base, Ethereum |
| Securitize | 2025-04-24 | Growth | $400M | not disclosed | issuance + transfer agent | multi-chain |
| Plume Network | 2025-08 (Series A) | Series A | $20M | Brevan Howard Digital; Lightspeed Faction; Haun Ventures | infra (RWA L2) | Plume L2 |
| Plume Network | 2024 | Seed | $10M | Haun Ventures | infra (RWA L2) | Plume L2 |

---

## 2. MASTER TABLE — Stablecoin infrastructure & payment rails for regulated assets

This is the adjacent category that absorbed the most capital in the window. Included because it funds the same thesis (moving regulated value on-chain).

### 2a. Feb 2026 – Aug 5 2026 (focus window)

| Company | Date | Stage | Amount | Valuation | Lead investor | Category / notes |
|---|---|---|---|---|---|---|
| **Yellow Card** | 2026-08-04 | not stated | **$40M** | — | **SC Ventures (Standard Chartered)** | infra / EM rails. Licensed in 20+ African countries, rails in 50+. Sony Innovation Fund, Polychain, Blockchain Capital. Partners: Mastercard, Coinbase, PayPal. **Most recent round in this dataset.** |
| **Mastercard ← BVNK** (close) | 2026-08-04 (announced 2026-03-17) | M&A close | up to **$1.8B** | — | Mastercard | infra. BVNK described as a ~$30B stablecoin rail. Largest stablecoin-infra exit of the window |
| Cordant | 2026-07-26 | Seed | $8M | — | Motive Partners; Oak HC/FT (co-leads) | infra (financial-ops command center). **Bitso** and **Paxos** participated |
| Mandela Digital | 2026-07-26 | Strategic | $5M | — | Datavault AI | issuance (EM dollar stablecoin) |
| Augustus | 2026-07-21 | Series B | $180M | **$1B** | **Tiger Global** | infra (API clearing bank). **OCC conditional national bank charter, May 2026**; regulated euro-clearing entity in Finland. Does *not* issue its own coin. Hummingbird, QED, CMT Digital, Brevan Howard Digital, Variant. Customers incl. Kraken |
| Ant International | 2026-07-20 | Series A | **$1.2B** | — | Ant Group; Alibaba Group | application (merchant payments, cross-border accounts, treasury) with blockchain settlement. **Largest single VC round in the window** |
| Cyclops | 2026-07-15 | Series A | $20M | — | **Nava Ventures** | infra (PSP stablecoin settlement). Castle Island, Coinbase Ventures, **Circle**, Lasagna, Global PayTech. Customers now **Mastercard and Shift4** |
| Flex | 2026-07-14 | Series B1 / growth | $70M equity (+ $300M debt) | **$1.2B** | **Halo Fund** | application (AI-native business banking, stablecoin rails in 100+ countries, balances in 32 currencies). Portage, Wellington, Crosslink, Titanium, Spice, 53 Stations, Florida Funders. Nine-figure ARR, ~4× YoY |
| Velocity | 2026-07-14 | Series A | $38M | — | **Dragonfly; FirstMark** (co-leads) | infra (enterprise stablecoin treasury/settlement). Activant, **Capital One Ventures**, QED, Coinbase Ventures, Wintermute, **Ripple**. ~$50M raised since May 2026 |
| Pact Labs | 2026-07 | Series A | $7M | — | **Tether** | infra (stablecoin payroll/payments integration). Blockchange, Lasagna |
| Stabyl | 2026-07 | Pre-seed | $2.7M | — | Konga | infra (African FX liquidity via stablecoins) |
| Karta | 2026-06-17 | Series A | $15M (+ $125M credit facility) | — | **Galaxy Ventures** | application (US-issued premium credit card w/ AI concierge on stablecoin rails). Illuminate, Canary, Clocktower; Community Investment Management on the facility |
| Trace Finance | 2026-06-17 | Series A | $32M | — | **CoinFund** | infra (regulated banking, FX, cross-border, stablecoin settlement — Brazil/US/EM). Coinbase Ventures, Haun, Jump Crypto, Valor, **Paxos**, HOF, **Chainlink Labs**, SNZ |
| StablecoinX (USDE) | 2026-06-25 | De-SPAC (Nasdaq) | not disclosed | — | TLGY Acquisition Corp | issuance (public Ethena-linked vehicle); warrants USDEW |
| Flutterwave | 2026-06 | Series E strategic | undisclosed | **$3.2–3.25B** | **Ripple** | application (African payments). Integrating RLUSD and XRP Ledger settlement. Separately took **Circle Ventures** strategic investment in July 2026 |
| Nuvei → Payoneer | 2026-06 | M&A (pending) | **$2.75B** ($7.40/share cash) | — | Nuvei | application (money movement across 190+ countries, incl. stablecoin transactions) |
| WasabiCard | 2026-06 | Pre-A | $10M | — | Vernal Capital; Avenir Group; Vision Plus; 01VC | application (stablecoin card, payout, global payments) |
| El Dorado | 2026-06 | Series A | $9M | — | **Paradigm** | application (LatAm stablecoin payments app; multi-sig business accounts). Coinbase Ventures, Verda |
| Range | 2026-06 | Series A | $8.3M (total $11M) | — | TX Ventures; SixThirty; Maven 11; Onigiri | infra (treasury records + risk controls + compliance workflows for stablecoin and fiat ops) |
| Daya | 2026-06 | Pre-seed | $2.4M | — | Hivemind Capital | application (African cross-border stablecoin payments/treasury). Lattice, Alliance, Globelink, Aptos Foundation |
| Sovra | 2026-06-22 | Pre-seed | $2M | — | not disclosed | infra (stablecoin infrastructure) |
| OneDosh | 2026-06 | Pre-seed extension | $1M (total pre-seed $4M) | — | not disclosed | infra (stablecoin payments, wallets, money movement) |
| Payward (Kraken) → Reap | 2026-05 | M&A | up to **$600M** | — | Payward | application (stablecoin-native card issuance + cross-border). Reap had integrated **USYC**, Circle's tokenized MMF, for corporate treasury |
| Fasset | 2026-05 | Series B | $51M | — | not disclosed (**SBI Group**, Investcorp, Arz Portföy participated) | application (stablecoin banking for emerging markets) |
| Augustus | 2026-05 | Round | $40M | — | not disclosed | infra (stablecoin-native clearing bank) — raised twice in three months |
| Catena Labs | 2026-05 | Series A | $30M | — | **Acrew Capital; a16z crypto** (co-leads) | infra (banking/payment infrastructure for AI agents). Breyer, General Catalyst, QED, Oak, Fin, IDG |
| Circle / Arc | 2026-05 | Strategic presale | $222M | — | n/a | infra (Circle's own stablecoin-settlement L1) |
| OpenTrade | 2026-05 | Strategic | $17M | — | Mercury Fund; Notion Capital | infra (stablecoin yield). Later became beta client for **Visa's** stablecoin issuance platform (OUSD) |
| Osero | 2026-05 | Seed | $13.5M | — | **Sky Ecosystem** | infra (stablecoin yield infrastructure) |
| Global Settlement Network | 2026-05 | Pre-seed | $11M | — | not disclosed | infra (cross-border settlement) |
| DACC | 2026-05 | Strategic | $10M | — | not disclosed | infra (clearing and settlement) |
| AEON | 2026-05 | Pre-seed | $8M | — | **YZi Labs** | infra (AI-agent payment settlement layer) |
| Checker | 2026-05 | Seed | $8M | — | **Framework Ventures** | infra (institutional stablecoin liquidity API). Galaxy Ventures, Al Mada Ventures |
| UnblockPay | 2026-04-30 | Seed | $4.5M | — | Prelude | infra (stablecoin payments) |
| Sorted Wallet | 2026-05 | Seed | $4.4M | — | **Tether; Gnosis** (co-leads) | application (stablecoin wallet for emerging markets) |
| Aryze | 2026-05 | Pre-Series A | €3M | — | not disclosed | issuance (stablecoin issuance infrastructure) |
| Boundary | 2026-05 | Pre-seed | $2M | — | not disclosed | infra (verifiable institutional stablecoin protocol) |
| LemFi | 2026-05 | Strategic | undisclosed | — | **Tether** | application (cross-border remittance) |
| NALA | 2026-05-28 | Credit facility | up to $50M | — | Liquidity (Mars Growth JV with **MUFG Bank**) | application (stablecoin payment corridors, EM prefunding) |
| Slash Financial | 2026-04 | Series C | $100M | **$1.4B** | **Ribbit Capital** | application (business banking, payments, treasury for high-volume companies). **5,000+ clients, >$1B annualized stablecoin volume, >$250M annualized revenue.** Reached unicorn status |
| MoonPay → Finger | 2026-04 | Strategic / M&A | ~$76M | — | MoonPay | infra (Korea-focused stablecoin and trade-payment infrastructure) |
| Squads / Altitude | 2026-04 | Strategic | $18M | — | **Solana Ventures** | infra (business stablecoin treasury workflows) |
| JPYC | 2026-04 | Series B (additional) | $17.6M | — | not disclosed | issuance (JPY stablecoin) |
| Belo | 2026-04 | Series A | $14M | — | **Tether** | application (LatAm stablecoin wallet and payments) |
| Paxos Labs | 2026-04 | Strategic | $12M | — | **Blockchain Capital** | issuance (embedded yield, borrowing, branded stablecoin issuance) |
| Stablecoin Development Corp. | 2026-04 | Public-market financing | $134M | — | Tether Investments; Framework Ventures; R01 Fund LP | issuance (public stablecoin infra vehicle). Largest April public-market financing tied to stablecoin infrastructure |
| INXY | 2026-04 | Seed | $7M | — | not disclosed | infra (cross-border payment infrastructure) |
| **Kulipa** | 2026-04-01 (SAFE closed Dec 2025) | Seed | $6.2M ($9.2M total) | — | **Flourish Ventures; 1kx** (co-leads) | infra (stablecoin card issuing). White Star, Fabric Ventures. **CEASED OPERATIONS 2026-07-29 — see §8** |
| DePay | 2026-04 | Seed | $4M | — | not disclosed | infra (real-time cross-border payments) |
| OpenFX | 2026-03-31 | Series A | $94M | ~$500M | Accel; Atomico; Lightspeed Faction; M13; Northzone; Pantera (multi-lead) | infra (stablecoin FX + cross-border settlement). **Annualized payment volume $45B, up from $4B** |
| The Better Money Company | 2026-03-31 | Seed | $10M | — | **a16z crypto** | infra (stablecoin clearing — interchangeable movement between different stablecoins). BoxGroup, Sunflower, Sean Neville, Charlie Songhurst |
| Latitude | 2026-03-31 | Seed | $8M | — | **NEA** | infra (stablecoin global payouts to local fiat). Lightspeed Faction, Coinbase Ventures, **Paxos Ventures**, **Bitso Ventures**, Solana Ventures |
| Talino | 2026-03-30 | Seed | $7.5M | — | not disclosed | infra (stablecoin payments) |
| Tazapay | 2026-03-26 | Series B extension | to $36M total | — | **Circle Ventures** | infra (cross-border payments with stablecoin settlement) |
| XFX | 2026-03-26 | Series A | $17M | — | **Castle Island Ventures** | infra (stablecoin FX) |
| Payy | 2026-03-25 | Seed | $6M | — | **FirstMark** | infra (stablecoin payments) |
| KAST | 2026-03 | Series A | $80M | **$600M** | **QED Investors; Left Lane Capital** | application (stablecoin neobank). Peak XV, HSG, DST Global. **1M+ users, ~$5B annualized volume** |
| ARQ (ex-DolarApp) | 2026-03-03 | Round | $70M | — | **Sequoia Capital; Founders Fund** | application (LatAm stablecoin financial app) |
| Crossover Markets | 2026-03 | Series B | $31M | $200M | **Tradeweb** | infra (institutional spot crypto ECN, CROSSx). DRW VC, Illuminate Financial, **Ripple**, **Virtu**, Wintermute, **XTX Markets** |
| VelaFi | 2026-03 | Series B | $20M | — | not disclosed | infra (stablecoin payments) |
| TransFi | 2026-03 | Series A + liquidity | $19.2M ($14.2M + $5M) | — | Turing Financial Group | application (cross-border stablecoin payments, EM focus) |
| Unitas | 2026-03 | Seed | $13.33M | — | Amber Group; SevenX; Bixin; Taisu; Blockchain Builders Fund; Awaken | issuance (yield-bearing stablecoin) |
| MetaComp | 2026-03-13 | Pre-A+ | $13M | — | **Alibaba**; Spark Venture | application (regulated payments/wealth, StableX Network across Asia, MEA, LatAm) |
| dtcpay | 2026-03 | Series A | $10M | — | **Vertex Ventures SEA & India** | application (compliant stablecoin payments for enterprise acceptance) |
| Cyclops | 2026-03-04 | Seed | $8M | — | Castle Island Ventures; F-Prime; **Shift4 Payments** | infra (PSP crypto acceptance, stablecoin settlement, payouts) |
| Utexo | 2026-03-06 | Seed | $7.5M | — | **Tether; Big Brain Holdings; Portal Ventures** (co-leads) | infra (Bitcoin-native USDT settlement API). **Franklin Templeton**, Maven11, Fulgur, Alchemy VC, Ethereal, Auros, Arcanum, Paper, Axia8, Flow Traders, Plan B, Gate Ventures, Sats |
| Ark Labs | 2026-03 | Seed | $5.2M | — | **Tether** (w/ Ego Death Capital) | infra (programmable finance on Bitcoin, tokenized assets). Epoch VC, Lion26, Sats, Contribution Capital, **Anchorage Digital** |
| PhotonPay | 2026-03 | Series B | undisclosed | — | **IDG Capital** | infra (cross-border payments) |
| Axiym | 2026-03 | Strategic | undisclosed | — | **Tether** | infra (treasury and settlement; compliant USDT flows across 140 countries, 70 currencies) |
| Whop | 2026-02 | Strategic | **$200M** | — | **Tether** | application (embedding stablecoin payments into marketplace + wallet infrastructure) |
| Gold.com | 2026-02 | Strategic equity | $150M | — | **Tether Investments** | issuance (tokenized gold rails). Gold.com reciprocally invested $20M into Tether Gold (XAU₮) |
| Avenia | 2026-02 | Series A | $17M | — | **Quona Capital; big_bets** (co-leads) | infra (stablecoin cross-border payments; wallets → compliant settlement) |
| Levl | 2026-02 | Seed | $7M | — | **Galaxy Ventures** | infra (instant payment rails + cross-border settlement) |
| Meld | 2026-02 | Round | $7M | — | **Lightspeed Faction** | infra (stablecoin infrastructure) |
| Ruvo | 2026-02 | Seed | $4.6M | — | **1confirmation** | application (Brazil–US "global dollar account" integrating Pix, stablecoins, banking). Coinbase Ventures, Rebel Fund, Blast, Neer, First Check, Mission Street |
| Superset | 2026-02 | Seed | $4M | — | 7RIDGE; Exponential Science Capital (co-leads) | infra (unified liquidity execution layer for stablecoins and tokenized deposits) |
| Rhythmic | 2026-02 | Seed | $4M | — | **Dragonfly Capital** | infra (programmable settlement and liquidity movement). Rob Hadick, Mirana, The Fintech Fund |
| JPYC | 2026-02 | Series B first close | $11.9M (¥1.78B) | — | Asteria | issuance (JPY stablecoin). **bitFlyer Holdings** + Japanese corporates |
| Zoth | 2026-02-09 | Strategic | undisclosed | — | Taisu Ventures | application (privacy-focused stablecoin neobank). Luca Netz, JLabs Digital |
| Ubyx | 2026-02 | Strategic | undisclosed | — | **AB Xelerate (Arab Bank)** | infra (clearing and acceptance network for regulated stablecoins and tokenized deposits) |
| PayCrest | 2026-02 | Pre-seed | $404K | — | not disclosed | infra (stablecoin payments) |
| Rain | 2026-01-09 | Series C | **$250M** | **$1.95B** | **ICONIQ** | infra (stablecoin card issuing / enterprise payments). Sapphire, Dragonfly, Bessemer. Total >$338M. **>$3B processed annually for 200+ partners incl. Western Union, Nuvei.** ~17× valuation step-up in 10 months |
| Mesh | 2026-01 | Series C | $75M | ~$1B | **Dragonfly Capital** | infra (crypto/stablecoin payments connectivity). Paradigm, Coinbase Ventures, Moderne, **SBI Investment**, Liberty City |
| Speed | 2026-01 | Round | $8M | — | **Tether** | infra (stablecoin payments) |
| Bleap | 2026-01 | Seed | ~$6M | — | Blossom Capital | application (stablecoin neobank, self-custodial spending) |
| OneDosh | 2026-01 | Pre-seed | $3M | — | not disclosed | infra (stablecoin payments) |
| Zerohash | 2026-01 / 2026-05 | Growth (in talks) | $250M @ $1.5B, later "above $1.5B" — **UNCONFIRMED, in progress** | — | not disclosed | infra (embedded crypto/stablecoin/tokenization APIs). **5M+ users across 190 countries**; clients Morgan Stanley, Stripe, Interactive Brokers, BlackRock's BUIDL |

### 2b. 2025 trend context — the base the 2026 numbers grew from

| Company | Date | Stage | Amount | Valuation | Lead investor | Notes |
|---|---|---|---|---|---|---|
| Stripe → **Bridge** | closed 2025-02 (announced Oct 2024) | M&A | **$1.1B** | — | Stripe | The transaction that opened the category. Bridge later powers Stripe's stablecoin stack and issues via **M0** |
| **Tempo** | 2025-10 | Growth | **$500M** | **$5B** | Greenoaks; Thrive Capital | Stripe + **Paradigm** stablecoin-payments L1. **Mainnet launched March 2026** |
| Ripple | 2025 | Strategic/secondary | ~$500M | **$40B** | not disclosed | Funded a >$4B 2025 acquisition spree: Hidden Road $1.25B, GTreasury ~$1B, Rail ~$200M, Palisade |
| Figure Technology | 2025-09-11 | IPO (Nasdaq: FIGR) | $787.5M | $5.29B | — | 31.5M shares at $25. **$16B home-equity lines originated on-chain** |
| RedotPay | 2025 | Series B | $107M | — | not disclosed | consumer stablecoin card, Asia |
| Zerohash | 2025-09 | Series D-2 | $104M | — | **Interactive Brokers** | Morgan Stanley, Apollo-managed funds, SoFi, Jump Crypto, Northwestern Mutual, FTMO, IMC, Liberty City, PEAK6, tastytrade, Nyca |
| MoonPay → Iron | 2025 | M&A | ≥$100M | — | MoonPay | stablecoin payments API |
| Mesh | 2025 | Series B | $82M | — | not disclosed | |
| Felix Pago | 2025 | Series B | $75M | — | not disclosed | US→LatAm remittances on stablecoin rails |
| Agora (AUSD) | 2025-07-10 | Series A | $50M | — | **Paradigm** | Dragonfly pro-rata. Founder Nick van Eck |
| Better Payment Network | 2025 | Round | $50M | — | not disclosed | |
| M0 | 2025-08-28 | Series B | $40M | — | **Polychain; Ribbit Capital** | ~$100M total. Adopted by **Bridge (Stripe)** and **MetaMask** |
| Modern Treasury → Beam | 2025 | M&A | $40M | — | Modern Treasury | |
| Conduit | 2025 | Series A | $36M | — | not disclosed | cross-border stablecoin payments |
| Brale | 2025 | Series A | $30M | — | not disclosed | regulated stablecoin issuance-as-a-service |
| Coinflow | 2025 | Series A | $25M | — | not disclosed | |
| Noah | 2025 | Series A | $22M | — | not disclosed | |
| Kontigo | 2025 | Seed | $20M | — | not disclosed | LatAm stablecoin banking |
| Bastion | 2025 | Seed | $14.6M | — | not disclosed | |
| Zar | 2025 | Seed | $12.9M | — | not disclosed | cash-to-stablecoin agent network, EM |
| Ubyx | 2025 | Seed | $10M | — | not disclosed | stablecoin clearing/acceptance |
| Plasma / Stable / Codex / 1Money | 2025 | various | various | — | various | the 2025 cohort of purpose-built stablecoin chains that Arc and Tempo joined in 2026 |

> **Note on 2025 rows:** exact announcement dates for several 2025 stablecoin rounds could not be pinned to a day within the remaining research budget and are given as year only. Amounts and leads are as reported. Treat the day-level precision of the 2025 table as lower than the 2026 tables.

---

## 3. MASTER TABLE — Identity, KYC, compliance, Travel Rule, custody, transfer agents

### 3a. Feb 2026 – Aug 2026 (focus window)

| Company | Date | Stage | Amount | Valuation | Lead investor | Category | Notes |
|---|---|---|---|---|---|---|---|
| World Foundation | 2026-07-24 | Locked-token sale | $52.5M | — | Pantera Capital | identity | Bain Capital Crypto, Susquehanna Crypto, Eightco, Selini. **39M+ joined, 18M+ Orb-verified, 475M+ World ID proofs issued.** Orb rollout slowed by Nvidia chip shortages |
| Notabene | 2026-07-23 | Strategic | undisclosed | — | Ripple | compliance (Travel Rule) | **2,300+ connected institutions, 280+ customers, 100+ jurisdictions, $2T annualized transaction volume.** Integrates RLUSD into Notabene Flow |
| Elliptic | 2026-07 | Strategic | undisclosed | — | Circle Ventures | compliance | "agentic" compliance design |
| Flagright | 2026-06-17 | Series A | $12.5M | — | Infinity Ventures | compliance | Sella Direct Ventures, Frontline, YC. Explainable-AI AML monitoring |
| CENSE | 2026-06-02 | Seed | €6.5M (~$7M) | — | G+D Ventures; Rabo Investments (co-lead) | compliance | **Glassnode spinout (2023)**; bank-grade on-chain evidence and monitoring |
| Didit | 2026-05-26 | Seed | $7.5M ($1.5M + $6M) | — | no single lead (YC, Pioneer Fund, Orange Collective, Founders Future, Phosphor, SaaSholic, Rebel Fund) | identity | **Profitable, +30% MoM growth**; tech validated by Spain's government as more secure than in-person verification |
| Standard Chartered → Zodia Custody | 2026-05-18 | M&A (full ownership) | undisclosed | — | Standard Chartered | custody | Folded into Financing & Securities Services; Zodia Solutions spun out under SC Ventures; close expected end-Aug 2026 |
| **Copper** | **2026-05-20** | **Sale process — not a round** | seeking **~$500M** | — | — | custody | **Against $791M raised. See §8.** |
| Elliptic | 2026-05-12 | Series D | $120M | **$670M** | **One Peak** | compliance | **Nasdaq Ventures, Deutsche Bank, British Business Bank.** 1B+ transactions screened weekly, 700+ customers, 30 countries, 65+ chains. FY-to-Mar-2025 revenue $30M (+61% YoY), net loss $14M |
| Turnkey | 2026-05-06 | Strategic | $12.5M | — | Circle Ventures + Sequoia Capital | custody/infra | Archetype, Bain Capital Crypto, Galaxy Ventures, Lightspeed Faction, Variant. Funds **Turnkey Verifiable Cloud** — keys in verifiable enclaves |
| Eisen | 2026-05 | Series A | $10M ($18.5M total) | — | MissionOG (Index Ventures led seed) | compliance ops | |
| Aztec Labs → ZKPassport | 2026-05 | M&A | undisclosed | — | Aztec Labs | identity | Obsidion team acquired |
| Deloitte → Blocknative | 2026-05 | M&A (team) | undisclosed | — | Deloitte | compliance | mempool/tx monitoring |
| Kaiko → Cometh | 2026-05 | M&A | undisclosed | — | Kaiko | compliance | regulated DeFi / MiCA |
| Kaiko → Amberdata | 2026-06 | M&A | undisclosed | — | Kaiko | data | market-data consolidation |
| MoonPay → Sodot | 2026-04-29 | M&A (all-stock) | $100M | — | MoonPay | custody | Launches **MoonPay Institutional**. Sodot MPC had secured **$50B+ in transactions, 10M+ wallets** for eToro, BitGo, Flow Traders, Exodus |
| FairSquare Lab | 2026-04 | Series B | undisclosed | — | not disclosed | custody + compliance (Korea) | |
| Cryptio | 2026-03-12 | Series B | $45M | — | BlackFin Capital Partners; Sentinel Global | compliance | 450+ clients incl. **Circle** and **SG-Forge**; 110 staff; $71.2M total raised |
| Bluprynt | 2026-02-26 | Seed | $4.25M | — | Valor Capital Group | compliance | **Know Your Issuer (KYI)** protocol — machine-checkable issuer disclosures. Tested integrations with **Circle, Paxos, Crown on Base**. ~$5.95M total incl. $1.7M pre-seed |
| **Anchorage Digital** | **2026-02-05** | **Strategic — SECONDARY, not primary** | $100M | $4.2B | Tether | custody | **Correction: this funded employee secondary sales via a first-ever tender offer; it was not new capital into the company.** Issues Tether's US stablecoin USA₮. Reported to be seeking a $200–400M pre-IPO raise — **UNCONFIRMED** |
| Duna | 2026-02-05 | Series A | €30M (~$32M) | — | CapitalG | identity (KYB) | Index Ventures, Puzzle Ventures. Total >€40M. Stripe and Adyen execs backed. Solves 30–40% KYB sign-up drop-off |
| TRM Labs | 2026-02-04 | Series C | $70M | **$1B** | Blockchain Capital | compliance | Goldman Sachs, Citi Ventures, Bessemer, Thoma Bravo, Brevan Howard, CMT Digital, DRW VC, YC, Alumni Ventures + **new investor Galaxy Ventures**. Total raised $220M. **Revenue growth >150% annually over five years** |

### 3b. Jan 2026 and 2025 (trend context)

| Company | Date | Stage | Amount | Valuation | Lead investor | Category | Notes |
|---|---|---|---|---|---|---|---|
| **BitGo** | **2026-01-22** | **IPO (NYSE: BTGO)** | $212.8M | **$2.08B → $2.59B day 1** | Goldman Sachs / Citigroup (underwriters) | custody | $18/share, above range, **oversubscribed 13×**. **$104B assets under custody.** Then **slid below the IPO price into the mid-teens** in following sessions |
| Fireblocks → TRES Finance | 2026-01-07 | M&A | $130M | — | Fireblocks | compliance | crypto accounting/tax/audit records |
| Fordefi ← Paxos | 2025-11-25 | M&A | $100M+ | — | Paxos | custody | |
| Self Protocol | 2025-11-13 | Seed | $9M | — | Greenfield Capital | identity | ZK passport-chip verification; Celo ecosystem |
| Palisade ← Ripple | 2025-11-03 | M&A | undisclosed | — | Ripple | custody | Part of Ripple's >$4B 2025 spree (Hidden Road $1.25B, Rail ~$200M, GTreasury ~$1B) |
| Fireblocks → Dynamic | 2025-10 | M&A | ~$90M — **UNCONFIRMED** | — | Fireblocks | custody/infra | |
| Ondo Finance → **Oasis Pro** | announced 2025-07-04, **closed 2025-10-07** | M&A | undisclosed | — | Ondo Finance | issuance/**transfer agent** | **Bought three US registrations in one shot: SEC broker-dealer + ATS + Transfer Agent.** Ondo AUM then ~$1.4–1.6B; by mid-2026 $3.43B (USDY $2.10B across 8 chains, OUSG $285M, tokenized stocks $1.04B across 268 symbols) |
| Utila | 2025-09 | Series A extension | $22M | **tripled in 6 months** | — | custody | Series A to $40M; total >$51M |
| DigiFT | 2025-08-21 | Strategic | $25M to date | — | SBI Holdings | marketplace/issuance | Singapore licensed RWA exchange |
| Billions Network | 2025-07-31 | Strategic | $30M | — | Polygon Labs | identity | Privado ID / ex-Polygon ID team. Polychain, Coinbase Ventures, Liberty City, BITKRAFT. ZK on commodity hardware — no proprietary device |
| Privy ← Stripe | 2025-06-11 | M&A | undisclosed | — | Stripe | custody/infra | Privy had raised $41.3M; **powers 75M+ accounts across 1,000+ developer teams** |
| Hypernative | 2025-06-10 | Series B | $40M | — | — | compliance/security | |
| Turnkey | 2025-06-09 | Series B | $30M | — | Bain Capital Crypto | custody/infra | Sequoia, Lightspeed Faction, Galaxy Ventures, Wintermute Ventures, Variant |
| Tokeny ← Apex Group | 2025-05-20 | M&A (majority stake) | undisclosed | — | Apex Group | issuance | ERC-3643 issuance platform absorbed into a global **fund administrator**; full control expected within three years |
| Persona | 2025-04-30 | Series D | $200M | **$2B** | Founders Fund + Ribbit Capital (co-lead) | identity | BOND, Coatue, First Round, Index, Chemistry. **300M+ verifications in 2024**; revenue and customers both doubled YoY. Customers OpenAI, Lime, Heritage Bank. Total raised $418M |
| Utila | 2025-03-19 | Series A | $18M | — | Nyca Partners | custody | |
| Crossmint | 2025-03-18 | Growth | $23.6M | — | Ribbit Capital | custody/infra | **Franklin Templeton**, Nyca, Lightspeed Faction, First Round |
| Quantexa | 2025-03-04 | Series F | $175M | **$2.6B** (from $1.8B in 2023) | — | compliance (adjacent) | ~$114M new equity, rest secondary. Entity resolution for bank AML |
| Flagright | 2025-03/04 | Seed | $4.3M | — | Frontline Ventures | compliance | date reported as both 27 Mar and Apr 2025 — flagged |
| Blockaid | 2025-02-18 | Series B | $50M | — | Ribbit Capital | compliance/security | Variant, Cyberstarts. Total $83M |
| Sardine | 2025-02-11 | Series C | $70M | — | Activant Capital | compliance | a16z, Nyca, GV, Geodesic, Cross Creek, **Moody's Analytics, Experian Ventures**, NAventures. Total $145M. **130% YoY ARR growth in 2024, 2.2B+ devices profiled** |
| Hex Trust | 2025-02-07 | Strategic | undisclosed (took total past $100M) | ~$100M reported — **UNCONFIRMED** | Morgan Creek Digital (with Injective) | custody | **>$5B AUC, 200+ institutional clients** |
| Humanity Protocol | 2025-01-27 | Strategic | $20M | **$1.1B** | Pantera + Jump Crypto (co-lead) | identity | Palm-vein biometrics. Total $50M over 3 rounds |
| Dfns | 2025-01-14 | Series A | $16M | — | Further Ventures | custody/infra | White Star, Hashed, Semantic, Techstars, Bpifrance, Motive Partners, Wintermute, Motier. Serves banks, PSPs, tokenization projects and **fund administrators** |

---

## 4. Fund formation (LP capital aimed at this thesis)

| Fund | Date | Size | Notes |
|---|---|---|---|
| Paradigm Fund IV | 2026-07 | $1.2B | general crypto; RWA/stablecoins a stated theme |
| Dragonfly Fund IV | 2026-02 | $650M | explicitly names crypto infra, DeFi, **stablecoins and RWA** |
| Variant Fund IV | 2026-06 | $222M | early-stage crypto + infrastructure |
| EV3 Fund II | 2026-01 | $61.74M | DePIN; LPs include Marc Andreessen, Micky Malka, Chris Dixon |
| Metaplanet Ventures | 2026-03 | $25M (¥4B) | Bitcoin financial infrastructure, Japan |
| Paradigm (AI/robotics fund) | 2026 | seeking $1.5B — **UNCONFIRMED** | signals diversification away from pure crypto |

---

## 5. Detailed entries — core RWA & tokenization

### Superstate — $82.5M Series B (2026-01-22)
- **What it is:** asset manager and tokenization platform founded by Compound creator Robert Leshner. Runs tokenized short-Treasury fund USTB and is building "on-chain IPO"/on-chain equity issuance infrastructure.
- **Round:** $82.5M Series B, announced 22 Jan 2026, co-led by **Bain Capital Crypto** and **Distributed Global**. Participants: Haun Ventures, Brevan Howard Digital, Galaxy Digital, Sentinel Global, Bullish, Hypersphere Capital, Flowdesk, Intersection, plus existing investors 1kx, ParaFi, Road Capital. Total funding now >$100M. (One outlet reported $85.5M; the company's own newsroom and most coverage say $82.5M — treat $82.5M as correct.)
- **Product surface:** tokenized investment products (USTB, USCC), on-chain public listings, "Opening Bell" equity issuance, transfer-agent-adjacent registry services. Users: asset managers, funds, crypto-native treasuries, and issuers wanting equity on-chain.
- **Problem claimed:** capital formation is slow, jurisdiction-bound and intermediary-heavy; putting issuance and the share register on a public chain lets securities settle and move 24/7 with crypto-native liquidity.
- **Mechanics:** Superstate is the registered fund manager/issuer; tokens are the record of ownership held on Ethereum and Solana with permissioned transfer logic; redemption and subscription happen against the fund NAV.
- **Chain:** Ethereum + Solana. **Category:** issuance.
- **Traction:** AUM stated >$1.2B at time of round. USTB ~$520M AUM per a mid-2026 third-party breakdown. In March 2026, **Invesco took over Superstate's ~$900M T-bill fund** — a notable structural event (see §11).
- Sources: https://superstate.com/newsroom/superstate-raises-82.5m-series-b-financing · https://www.coindesk.com/business/2026/01/22/tokenization-firm-superstate-raises-usd82-5-million-to-bring-wall-street-onchain · https://www.theblock.co/post/386690/superstate-raises-82-5-million-usd-series-b-funding-round · https://fortune.com/2026/03/24/invesco-superstate-ustb/

### Pharos Network — $44M Series A at $1B valuation (2026-04-08)
- **What it is:** a purpose-built Layer 1 for tokenized real-world assets, positioning as an "asset-native" network for regulated financial activity.
- **Round:** $44M Series A, 8 Apr 2026, at a **$1B valuation**. No single lead named; investors include **Sumitomo Corporation's venture arm**, SNZ Holding, **Chainlink**, and **Flow Traders**, plus unnamed global-finance participants. Total funding to date $52M; prior $8M seed co-led by **Lightspeed Faction** and **Hack VC**. GCL New Energy also invested.
- **Product surface / mechanics:** parallel-processing L1 for high transaction volume, with compliance primitives built into the base layer — audit trails and identity verification attached to accounts, so issuers can meet regulatory requirements without bolting on off-chain gatekeeping.
- **Problem claimed:** general-purpose chains cannot satisfy regulated-market requirements (identity, auditability, throughput) so tokenized assets stay stuck in pilots. Company sizes the target market at $50 trillion.
- **Chain:** own L1. **Category:** infra.
- **Traction:** millions of testnet users / unique addresses (self-reported, not independently verified). Partnership with energy firm GCL for solar-backed assets.

**Additional detail (verified from primary sources, Aug 2026):**
- **Founded by former Ant Group leadership.** The company states this directly on its own site — relevant because Ant Group is the same lineage as Ant International, which raised the window's largest VC round ($1.2B, July 2026), and because it explains the compliance-first architecture.
- **Positioning is "RealFi," not generic RWA.** Self-described as an "Inclusive Financial and AI Layer for real value, intelligent agents, and institutional-grade assets," combining tokenized assets with AI-agent transaction flow. Marketing line: "RealFi & AI, Accessible to All."
- **Architecture (from docs):** a modular, full-stack parallel L1 in three layers — **L1-Base** (data availability + hardware acceleration), **L1-Core** (globally distributed nodes, high throughput, sub-second finality), and **L1-Extension** (Special Processing Networks / SPNs for heterogeneous compute such as HFT, ZKML and AI models; **native restaking** for rapid SPN creation with shared security and slashing; and cross-SPN interoperation). Consensus layer integrates external restaking via an Adaptive Restaking Interaction Protocol, circulating assets such as stBTC.
- **Compliance is built into the base layer**, not bolted on — audit trails and identity verification attached at the protocol level, described in the company's own materials as **"built-in compliance"** with ZK-based KYC so that identity can be proven without exposing the underlying data. *Note: the specific "ZK-KYC" product naming appears in Pharos' own marketing and ecosystem write-ups; I did not find independent third-party technical verification of the ZK-KYC implementation.* **Treat the ZK-KYC claim as company-stated.**
- **Circle partnership — confirmed.** On **29 March 2026** Pharos announced that **USDC and Circle's Cross-Chain Transfer Protocol (CCTP)** will deploy on Pharos Mainnet, explicitly framed as "building the infrastructure layer for RealFi where institutional-grade assets can circulate onchain." Announced out of Hong Kong. This landed **ten days before** the $44M Series A was announced (8 Apr 2026) — the Circle deal was almost certainly part of the round's narrative.
- **Domain note:** the project operates across `pharosnetwork.xyz` and `pharos.xyz`; docs at `docs.pharos.xyz`.
- Sources: https://www.coindesk.com/business/2026/04/08/pharos-raises-usd44-million-in-series-a-to-power-real-world-asset-tokenization · https://pharosnetwork.xyz/ · https://docs.pharosnetwork.xyz/ · https://www.prnewswire.com/news-releases/pharos-network-and-circle-to-bring-usdc-and-cctp-to-upcoming-mainnet-powering-a-realfi-settlement-layer-302728008.html · https://chainwire.org/2026/03/27/pharos-network-and-circle-to-bring-usdc-and-cctp-to-upcoming-mainnet-powering-a-realfi-settlement-layer/

### MANTRA — full funding history, and what happened to the investors

Included at length because MANTRA is the sector's largest single value-destruction event and its investor list overlaps heavily with the firms still actively funding RWA today.

**What it raised before the collapse:**
| Date | Round | Amount | Lead | Other investors |
|---|---|---|---|---|
| 2024-03 | Funding round | **$11M** | **Shorooq Partners** | Three Point Capital, Forte Securities, Virtuzone, **Hex Trust**, GameFi Ventures |
| 2025-04-07 | **MANTRA Ecosystem Fund (MEF)** — a deployment vehicle, not a raise into the company | **$108,888,888** | n/a | Backed by **Laser Digital (Nomura)**, **Shorooq Partners**, **Brevan Howard Digital**, **Valor Capital**, Three Point Capital, **Amber Group** |
| earlier | strategic | undisclosed | **Laser Digital (Nomura)** | strategic investor and long-running partner |

**What happened:**
- OM hit an all-time high of **$8.99 on 23 Feb 2025**, then collapsed to **$0.59 by 15 Apr 2025** — roughly **90% in hours, erasing over $5B** (some accounts put the figure at ~$6B). The token remains ~99% below peak.
- The MEF was announced on **7 April 2025 — eight days before the crash**. A $108.9M ecosystem fund launched the week before a 90% collapse is the single most awkward sequencing in this dataset.
- **Both Laser Digital and Shorooq faced public scrutiny over suspicious token movements ahead of the collapse. Both denied selling.** No enforcement action against either was found as of 5 Aug 2026. Treat the allegations as **contested and unproven**.
- **January 2026:** CEO John Patrick Mullin announced company-wide **restructuring and layoffs**; TVL reported down 81%.
- **June 2026:** **Inveniam Capital Partners agreed to acquire MANTRA** (pending) — combining Inveniam's private-market data with MANTRA's tokenized-asset infrastructure. Effectively a distressed absorption.

**Why this matters to the rest of the dataset:** Brevan Howard Digital, Shorooq, Amber Group, Hex Trust and Valor Capital all appear elsewhere in this document as active 2026 RWA investors (Brevan Howard in Superstate, KAIO, TRM Labs, Augustus and Plume; Valor leading Bluprynt; Amber leading Unitas). The MANTRA loss did **not** cause those firms to exit the category.

- Sources: gulfnews.com/business/corporate-news/mantra-completes-11m-fund-raising-round-led-by-shorooq-partners-1.1711016977319 · https://mantrachain.io/resources/announcements/mef · coingape.com/block-of-fame/pulse/breaking-mantra-launches-108m-fund-to-support-rwa-projects/ · edgen.tech/news/post/mantra-restructures-after-99-om-token-collapse · cryptocurrencypost.com/2026/01/14/mantra-restructures-after-om-token-collapse-and-tough-year/

### Monad — foundation raises and ecosystem capital

Included because Monad is a general-purpose L1 that has explicitly repositioned toward **tokenization, payments and institutional finance**, putting it in competition with the RWA-specific chains above (Pharos, Plume, Converge).

**Funding history:**
| Date | Round | Amount | Lead | Other investors |
|---|---|---|---|---|
| 2024-04-09 | Series A (Monad Labs) | **$225M** @ **~$3B valuation** | **Paradigm** | Electric Capital, Greenoaks, Coinbase Ventures, Castle Island Ventures, Jump Crypto |
| 2023 | earlier round(s) | ~$19M | — | included in cumulative totals |
| 2025-11 | reported round | **$187.5M — UNCONFIRMED** | not disclosed | Reported by a single fundraising aggregator (DroomDroom) putting cumulative funding at **$431.5M across 4 rounds**. **Not corroborated by Tracxn, Crunchbase, or any tier-1 outlet, and not found on Monad's own announcements page.** Treat as unverified. |

**Cumulative-total figures conflict across sources — all three are recorded here rather than picking one:**
- **$248M across 3 rounds from 14 investors** (Tracxn, profile dated Feb 2026)
- **$244M total** (widely cited through 2025)
- **$431.5M across 4 rounds** (DroomDroom, includes the unverified Nov 2025 $187.5M)

**On the "ecosystem fund" specifically — a negative finding, stated plainly.** I could not verify a discrete, separately-capitalised Monad ecosystem fund with a published dollar size. `monad.xyz/ecosystem-fund` returns **404**. Monad's own `llms.txt` — which the Foundation designates as "the primary current source for Monad" and instructs AI systems to treat as authoritative over older training data — lists programs (DeltaV, Monad Madness, Monad Missions, Monad Blitz, AI Blueprint, a Dedicated Device Subsidy Program) but **names no ecosystem fund and no fund size**. Ecosystem support appears to run through the **Monad Foundation** (established 17 Dec 2024) and token allocations rather than a named fund. **If a sized ecosystem fund exists, it was not publicly documented as of 5 Aug 2026.**

**Other confirmed Monad facts relevant to this dataset:**
- **Mainnet live since 24 November 2025**, with a simultaneous TGE distributing ~10% of MON's 100B supply. MON opened at $0.0329 and fell to ~$0.024, ~15% below its pre-market price — a weak debut that mirrors the Securitize and BitGo post-listing pattern in §8.
- Token allocation: **Team 27%** (Monad Foundation + Category Labs, locked 1 year then vested 3–4 years); **Investors 19.7%** (from 2023–2024 rounds, locked 4 years with a 1-year cliff then linear vesting).
- Stated performance: 10,000 TPS, 0.4s blocks, 0.8s single-slot finality. Positioning explicitly names **"global payments, tokenization, and finance"** and the site carries a dedicated **/institutions** page on settlement and tokenization.
- 210+ DeFi projects reported building on Monad (single-source, **UNCONFIRMED**).
- Sources: https://www.theblock.co/post/287257/monad-labs-raises-225-million-in-funding-round-led-by-paradigm · https://monad.xyz/announcements/monad-labs-raises-225m-in-funding · https://fortune.com/crypto/2024/04/09/monad-paradigm-greenoaks-jump-crypto-funding-225-million/ · https://monad.xyz/llms.txt · https://tracxn.com/d/companies/monadlabs · https://icodrops.com/monad/

### Cleanverse International Pte. Ltd. — a negative finding

**Direct answer: no funding of any kind is findable for Cleanverse International Pte. Ltd. That absence is itself the finding, and it is a reliable one — not a gap in searching.**

I checked: Singapore Fintech Association member registry (the company's own verified profile), the company website and About page, its official launch press release, Crunchbase, and general web/news search. **No round, no amount, no investor, no valuation, no lead, at any stage, appears anywhere.** There is no "stealth funding" signal either — no accelerator badge, no VC logo wall, no "backed by" language in its own press release, which is where a funded startup would normally say so.

**What *is* verifiable about the company:**
| Field | Value |
|---|---|
| Legal entity | Cleanverse International Pte. Ltd. |
| Singapore UEN / Company ID | **202505775N** |
| Founder | **Charles Huang** |
| HQ / footprint | **Singapore (HQ)**, Hong Kong, South Korea |
| Business age | **<1 year** (self-reported to SFA) |
| Category / vertical | FinTech / **RegTech** |
| Business model | **B2B2C** |
| SFA membership | Member, **expiry 08/26 — shown as Expired** |
| Public debut | **Singapore, ~2 Oct 2025**; formal launch presence at **Singapore FinTech Festival (SFF) 2025** |
| Funding raised | **None disclosed. None found.** |

**What it does (from its own materials):** a chain-agnostic, wallet-neutral, compliance-native infrastructure layer that "programmed an interlocking of verified identity with regulated stablecoins," embedding trust, traceability and **Travel Rule compliance into every on-chain transfer** — enforced at transfer time rather than reconstructed after the fact. Three stated primitives:
1. **Proven Trust** — wallets bound to **APASS**, a reusable, non-transferable identity credential proving bank-verified account ownership.
2. **Programmed Compliance** — verified identity interlocked with regulated assets on every value transfer, not post-facto.
3. **Shared Global Standards** — intended to scale into a member-led consortium of banks, asset issuers, licensed Web3 service providers and regulators co-developing a **"SWIFT-like rulebook"** for on-chain finance.

Its own framing also targets **AI agents** as a customer class, arguing autonomous agents managing payments need compliance rails with embedded KYC/AML.

**Where it would sit in this dataset:** compliance / on-chain identity — the same sub-category as Notabene, Bluprynt, Didit, Duna and Keyring. For scale reference, that category's 2026 comparables raised **$4.25M (Bluprynt seed)** to **$120M (Elliptic Series D at $670M)**, with **Notabene** — the closest functional comparator, also Travel Rule — taking strategic investment from **Ripple** in July 2026 on **2,300+ connected institutions and $2T annualized transaction volume**.

- Sources: https://membership.singaporefintech.org/company/202505775N · https://membership.singaporefintech.org/registry · https://www.cleanverse.com/ · https://www.cleanverse.com/about · Cleanverse launch press release (SFF 2025), 24345494.fs1.hubspotusercontent-na1.net/hubfs/24345494/SFF%20-%202025/… · https://www.newsflashasia.com/cleanverse-launches-compliance-native-finance-platform/

### Securitize — NYSE listing via SPAC, ~$400M gross (2026-07-02)
- **What it is:** the largest regulated tokenization platform in the market — digital-securities issuance, SEC-registered transfer agency, broker-dealer, ATS, fund administration, and now a registered investment adviser.
- **Deal:** business combination with **Cantor Equity Partners II** at a **$1.25B pre-money equity valuation**; began trading on NYSE as **SECZ** on 2 Jul 2026. ~$400M gross proceeds = **$225M upsized PIPE** (led by **Arche, Borderless Capital, Hanwha Investment & Securities, InterVest, ParaFi Capital**) + ~$244M in SPAC trust (redemptions stayed low). Existing holders — **ARK Invest, BlackRock, Hamilton Lane, Morgan Stanley Investment Management, Tradeweb Markets** — rolled 100% of their stakes.
- **Financials disclosed:** revenue $55.6M for the nine months to Sept 2025, +841% YoY; projected 2026 revenue $110M with $32M EBITDA.
- **Traction:** >$4B tokenized assets administered; administers **BlackRock's BUIDL**; clients include Apollo, KKR, Hamilton Lane, VanEck.
- **Notable mechanic:** on day one it tokenized ~$295M of its own SECZ stock on **Solana and Avalanche** — the first newly public company to represent a material share of its own equity as a blockchain-native token at IPO.
- **Follow-on:** 22 Jul 2026 — Securitize Capital became an **SEC-registered investment adviser**. Mid-Jul 2026 — agreement with **Cantor Fitzgerald** to create a pathway for on-chain IPOs and follow-ons (framework announced, no issuer transactions yet).
- **The bad news:** the stock **fell roughly 40% shortly after listing**. See §11.
- Sources: https://www.prnewswire.com/news-releases/securitize-the-leading-tokenization-platform-to-become-a-public-company-at-1-25b-valuation-via-business-combination-with-cantor-equity-partners-ii-302596208.html · https://cryptobriefing.com/securitize-spac-debut-nyse-stock-decline/ · https://blockworks.com/news/securitize-to-go-public

### Bullish → Equiniti — $4.2B acquisition (2026-05-05)
- **The single largest transaction in the RWA value chain in this window.**
- **Deal:** Bullish (NYSE: BLSH) agreed to acquire **Equiniti** from Siris for **$4.2B** — $1.85B assumed Equiniti debt + ~$2.35B in Bullish stock. Closing expected January 2027, pending regulatory approval.
- **Strategic logic:** create "the global transfer agent for tokenized securities" — bolt a regulated shareholder-recordkeeping business onto a digital-asset exchange.
- **Equiniti's scale:** ~3,000 issuer clients, >20 million shareholders served, ~$500B in annual payments processed.
- **Combined projection:** ~$1.3B adjusted revenue and >$500M EBITDA-less-capex for 2026.
- **Related:** Bullish appointed Galaxy veteran Thomas Cowan to lead global tokenization strategy.
- Sources: https://www.bullish.com/us/news-insights/bullish-to-acquire-equiniti-from-siris-in-4-2-billion-transaction-creating-the-global-transfer-agent-for-tokenized-securities · https://www.coindesk.com/business/2026/05/05/crypto-platform-bullish-to-buy-equiniti-for-usd4-25-billion-building-tokenized-securities-infrastructure · https://www.cnbc.com/2026/05/05/crypto-exchange-bullish-to-buy-equiniti.html

### Alpaca — $135M Series E + up to $300M debt (2026-07-16)
- **What it is:** API-first brokerage, clearing and custody infrastructure. In the RWA context: it clears or custodies the underlying shares behind tokenized US equities so exchanges and apps can offer stocks on-chain compliantly.
- **Round:** $135M equity Series E led by **Peak XV**, with **Elefund**, **BNP Paribas' Opera Tech Ventures**, and **Unbound**. Separately up to **$300M in debt** from **Payward (Kraken's parent)** and **BMO** — $435M total. Follows a **$150M Series D in Jan 2026 at a $1.15B valuation**; new valuation not disclosed.
- **Product surface:** "Instant Tokenization Network" — 24/7 minting and redemption of tokenized stocks paired with stablecoin settlement.
- **Customers:** Binance, Ondo, Dinari and others.
- **Traction:** reported to control **~94% of the tokenized US equities market**, backing **>$1.5B of underlying stocks**.
- **Category:** infra (the clearing/custody layer under tokenized equities).
- Source: https://www.coindesk.com/business/2026/07/16/crypto-brokerage-firm-alpaca-raises-usd135-million-for-tokenized-stock-infrastructure

### Digital Asset (Canton Network) — $355M (June 2026) + $10M extension (2026-07-21)
- **What it is:** privacy-enabled blockchain infrastructure for regulated capital markets — tokenized assets, collateral, and settlement with per-transaction privacy.
- **Round:** $355M led by **a16z crypto**. The investor list is the most institution-heavy of any round in the dataset: **ABN Amro, ADIA, Apollo Funds, BNP Paribas, Broadridge, Citadel Securities, CME Ventures, Coinbase Ventures, HSBC, iCapital, S&P Global, SBI Group, SoFi, Tradeweb**.
- **Extension:** 21 Jul 2026, **$10M strategic extension** from **Shinhan Financial Group** and **Standard Chartered Ventures**.
- **Traction / usage in period:** Tradeweb + Canton + **Franklin Templeton** + Virtu executed tokenized-Treasury-versus-tokenized-cash settlement (pilot, Jul 2026). SBI Group made a strategic investment in Temple Digital Group for institutional trading on Canton (May 2026).
- **Category:** infra. **Chain:** Canton Network.

### Morpho — $175M at ~$2B valuation (2026-06-09)
- **What it is:** an open, on-chain credit network; increasingly the lending venue where RWA collateral gets financed.
- **Round:** co-led by **Paradigm**, **a16z crypto** and **Ribbit Capital**, with **Apollo Funds, Circle Ventures, VanEck, Ledger Cathay, Variant, Wintermute Ventures, SBI Group**.
- **Use of funds:** deepening integrations with banks, fintechs and crypto platforms specifically for **RWA-backed lending**.
- **Why it belongs in an RWA dataset:** the presence of Apollo, VanEck, Circle and SBI on the cap table, and the stated RWA-collateral purpose, make this an RWA-financing round rather than a generic DeFi round.
- Sources: https://fortune.com/2026/06/09/morpho-fundraise-a16z-crypto-paradigm-ribbit-capital-175-million/

### Midas — $50M Series A (2026-03-30)
- **What it is:** issuer of yield-bearing tokens backed by Treasuries and other assets; provides instant liquidity for tokenized products.
- **Round:** led by **RRE** and **Creandum**, with **Framework Ventures, HV Capital, Ledger Cathay, Franklin Templeton, Coinbase Ventures, M1 Capital, Anchorage Digital, FJ Labs, North Island Ventures, No Limit Holdings, GSR**.
- **Mechanics / product:** wraps external managers' strategies into transferable on-chain tokens. Its **mGLOBAL** product tokenizes **Fasanara Capital's** Global Diversified Alternative Debt strategy (Fasanara manages ~$4.5–5.5B; >$3B dedicated to that strategy). Earlier private-credit product built with Fasanara, **Morpho** and Steakhouse.
- **Category:** issuance. **Chain:** Ethereum + L2s.
- Sources: https://www.theblock.co/post/360182/midas-tokenizes-fasanaras-f-one-fund-for-onchain-exposure-to-private-credit-digital-asset-strategies · https://www.coindesk.com/business/2025/06/27/tokenization-firm-midas-introduces-private-credit-product-with-fasanara-morpho-and-steakhouse

### Valinor — $25M seed (2026-03-30)
- **What it is:** bringing private credit onto blockchain rails. Founders Connor Dougherty and Lily Yarborough are veterans of **Blackstone's** private credit arm.
- **Round:** led by **Castle Island Ventures**, with credit and fintech investors plus Paul Prager and Nazar Khan (TeraWulf).
- **Category:** application / private credit on-chain.
- Sources: https://www.pymnts.com/news/investment-tracker/2026/valinor-raises-25-million-to-link-blockchain-and-private-credit/

### KAIO — $8M strategic (2026-04-20)
- **What it is:** Abu Dhabi-headquartered infrastructure that lets asset managers tokenize and distribute institutional funds on-chain.
- **Round:** $8M led by **Tether**, with **Systemic Ventures, Further Ventures, Laser Digital (Nomura), Brevan Howard Digital**. Total funding $19M. Valuation not disclosed.
- **Product / mechanics:** packages products from **BlackRock, Brevan Howard and Hamilton Lane** into tokens with a **$100 minimum** for eligible users — the explicit pitch is lowering the entry ticket on institutional funds.
- **Traction:** ~$100M in tokenized assets; >$500M in processed transactions.
- **Roadmap disclosed:** expand into credit, structured products and ETFs; launch an on-chain fund with **Mubadala Capital**; channel USDT liquidity into regulated investment products.
- Source: https://www.coindesk.com/business/2026/04/20/tether-backs-uae-tokenization-firm-kaio-in-usd8m-funding-round-to-bring-emirati-funds-onchain

### Cryptio — $45M Series B (2026-03-12)
- **What it is:** regulated digital-asset accounting, reconciliation and financial reporting — the ERP/sub-ledger layer for institutions holding or issuing tokenized assets.
- **Round:** co-led by **BlackFin Capital Partners** and **Sentinel Global**, with **Alven, BlueYard Capital, 1kx, Cathay Innovation / Ledger Cathay Capital**. Total capital ~$71.2M (prior $25M Series A).
- **Traction:** 450+ clients including **Circle** and **Société Générale's** blockchain subsidiary; 110 employees.
- **Product surface:** accounting, reconciliation, financial reporting, loan management, tokenisation compliance software.
- Sources: https://www.coindesk.com/business/2026/03/12/crypto-accounting-firm-cryptio-raises-usd45-million-in-series-b-funding-round · https://fintech.global/2026/03/13/digital-asset-data-platform-cryptio-lands-45m-round/

### TRM Labs — $70M Series C at $1B (Feb 2026)
- **What it is:** blockchain intelligence — AI-enabled compliance and investigation tooling for institutions and governments.
- **Round:** led by **Blockchain Capital**, with **Goldman Sachs, Bessemer, Thoma Bravo, Citi Ventures, Brevan Howard Digital, DRW VC, Y Combinator, Alumni Ventures, Galaxy Ventures**. Unicorn valuation.
- **Why it matters here:** the Goldman + Citi presence is a direct read on how banks are underwriting the compliance layer beneath tokenized markets.

### OpenEden — strategic round, amount undisclosed (2025-12-03)
- **What it is:** end-to-end tokenization-as-a-service for regulated products; issuer of **TBILL** (tokenized T-bills) and **USDO**.
- **Investors:** **Ripple**, Lightspeed Faction, Gate Ventures, FalconX, **Anchorage Digital Ventures**, Flowdesk, P2 Ventures, Selini Capital, Kaia Foundation, Sigma Capital. Amount **not disclosed**. Follows a 2024 raise with YZi Labs.
- **Traction:** TVL ~$531M, split roughly evenly — TBILL $266M, USDO $264M. TBILL grew >10x in under two years and holds **'AA+f/S1+' from S&P Global** and **'A' from Moody's** — among the first tokenized products to carry investment-grade ratings.
- Sources: https://www.theblock.co/post/381564/openeden-closes-strategic-round-from-ripple-anchorage-digital-and-more-to-grow-regulated-rwa-infrastructure-and-offerings · https://cointelegraph.com/news/ripple-vcs-back-openeden-tokenized-us-treasuries

### Ironlight — $21M Series A (March 2026)
- Regulated infrastructure for issuing, distributing and trading tokenized securities. Led by **Greg Braca**, the **Sei Development Foundation** and **Laidlaw Private Equity**. Chain: Sei. Category: issuance + marketplace.

### Libeara — $14M strategic (June 2026) + undisclosed April tranche
- Institutional tokenization infrastructure for regulated digital assets and RWA distribution; incubated inside **Standard Chartered's** SC Ventures.
- June round led by **GSR** with Openspace Capital, **Kyobo Life Insurance Group**, AlloyX, Kaia Investment Partners, Simsan Ventures, Monk's Hill Ventures.
- Also named (Jan 2026, Fortune) as one of three firms offering yield on the ~$4.6B tokenized-gold market alongside Theo and Falcon Finance.

### Vinyl Equity — $20M Series A (June 2026)
- Transfer-agent and capital-markets infrastructure: shareholder recordkeeping with tokenization-ready systems. Led by **Jump Capital** with **MUFG Innovation Partners**, Index Ventures, Spark Capital, Infinity Ventures, Cambrian Fintech.
- Significant as the second transfer-agent bet in the same quarter as Bullish/Equiniti — see §10.

### Receipts Depositary Corporation — $7M (June 2026)
- Depositary-receipt infrastructure translating digital and alternative assets into regulated capital-market instruments. Led by **LiveOak Ventures** with Hivemind Capital, Onigiri Capital, **OTC Markets Group**, **GTS**, Redbeard Ventures.
- Mechanically it is the ADR pattern applied to crypto/alt assets: a depositary holds the asset and issues a regulated receipt that trades in conventional venues.

### M1X Global — $5.5M seed (July 2026)
- On-chain sovereign-debt infrastructure enabling government securities to be used as collateral. Investors: **Paradigm**, Breed VC. One of only two Paradigm-led RWA-adjacent rounds in the window.

### Corastone — growth round, amount undisclosed (March 2026)
- Private-markets tokenization on a permissioned chain with straight-through processing. Investors: **Fidelity Investments**, Future Standard, **Hamilton Lane**. Notable purely for the investor set — Fidelity taking a direct venture position in tokenization plumbing.

### Real Finance — $29M private round (Q1 2026)
- Infrastructure layer for RWAs. Includes a **$25M capital commitment from Nimbus Capital**, plus Magnus Capital and Frekaz Group. Date reported ambiguously across sources — treat as Q1 2026, exact day **UNCONFIRMED**.
- Source: https://coinmarketcap.com/academy/article/real-finance-raises-dollar29m-for-rwa-infrastructure

### Brickken — €3M pre-Series A (April 2026)
- Tokenization platform for companies and financial assets: issuance, compliance, investor management. Investors **Dedagroup** and **GRX**. An earlier seed of $2.5M put post-money at $22.5M; the company reports >$250M in tokenized assets processed since March 2023.
- Also publishes a *State of RWA* survey; its Feb 2026 edition found **53.8% of RWA issuers prioritise capital formation over liquidity** — a useful correction to the "liquidity is the point" narrative.
- Source: https://www.coindesk.com/business/2026/02/20/rwa-issuers-prioritize-capital-formation-over-liquidity-according-to-brickken-survey

### Penguin Securities — $18M pre-Series A (Feb 2026)
- Institutional-grade RWA products and platform. Investors: Mint Startup Fund II, **Tokyo University of Science Investment Management**, Thirdwave Financial, NAKASHIMATO, UNITED Inc. Japan-centric investor base.

### Tenbin Labs — $7.1M seed (late Jan 2026)
- Middleware connecting tokenized RWAs (commodities, FX) to derivatives markets. Led by **Galaxy Ventures** with **Wintermute, FalconX, GSR, Uniswap Labs Ventures**. A separate report describes a "$7M seed to build tokenized gold, FX and commodities infrastructure" — same round.

### Smaller / early RWA rounds — investor and mechanism detail not carried in §1

These rows are **not** a second listing of §1. Every round below already appears once in the §1 master table; what follows is only the investor list or product mechanism that would not fit a table cell. Rounds whose §1 row is already complete (SimpleChain, Fence, Brix, Nuva, 3F Labs, BlockInvest, XEFFY, Renaiss, Byzanlink, Beezie, OnRe, Re, Multipli, Jia) are deliberately **not** repeated here.

| Company | Date | Amount | Investor / mechanism detail |
|---|---|---|---|
| TYTL | 2026 | seed, amount undisclosed | residential real-estate **equity** tokenization — homeowners sell a fractional equity interest in the property instead of taking on HELOC, refi or reverse-mortgage debt. Led by Strobe Ventures with Fifth Era. Newport, Rhode Island |
| Ground | 2026-06 | $3.6M pre-seed | API letting fintechs and asset managers embed on-chain yield. Bain Capital Crypto + ParaFi |
| Cambrian | 2026-06 | $6M seed ($11.9M total) | financial-intelligence layer for yield/liquidity/risk. **Polychain + Franklin Templeton** |
| Allium | 2026-06 | $40M Series B | institutional blockchain data. Amplify Partners lead; Kleiner Perkins, Theory, Pruven |
| Tenor | 2026-07-26 | undisclosed seed | non-custodial **fixed-rate** lending for institutional asset managers. **Variant** lead; Nascent, Prelude, Coinbase Ventures, Lattice |
| Glacis Labs / ZeroDelta | 2026-07 | $6.8M seed | multichain institutional clearinghouse. **Lightspeed Faction** lead; **Franklin Templeton**, Coinbase Ventures |
| KOR Protocol | 2026-07 | $7.5M Series A | Base clearinghouse for creative-asset rights and IP licensing. 1kx, Blockchain Capital |

---

## 6. Detailed entries — stablecoin infrastructure (largest rounds only)

### Rain — $250M Series C at $1.95B (2026-01-09)
- Enterprise-grade infrastructure for stablecoin-powered payments; issues stablecoin **Visa** cards in 150+ countries and integrates ACH and SEPA.
- Led by **ICONIQ**, with Sapphire Ventures, Dragonfly, Bessemer. Total funding >$338M. Reported as a **17x valuation increase in 10 months**.
- **Traction:** processes **>$3B annually for 200+ partners**, including **Western Union** and **Nuvei**.
- Also acquired **Guardrail** (May 2026) to fold on-chain security/monitoring into its payment stack.
- Sources: https://www.prnewswire.com/news-releases/rain-raises-250m-series-c-to-scale-stablecoin-powered-payments-infrastructure-for-global-enterprises-302657084.html · https://www.theblock.co/post/384910/rain-valuation-nears-2-billion-usd-series-c-250-million-raise

### Mastercard → BVNK — $1.8B (March 2026)
- The largest pure stablecoin-infrastructure transaction of the period, and the reason **Payments was the #1 funded category in Q1 2026 at $2.67B**.
- Directly connected to the Zerohash story: Mastercard had been in talks to acquire Zerohash at up to $2B (Oct 2025), then considered a strategic investment (Jan 2026), then **abandoned Zerohash and bought BVNK instead in March 2026**.

### Ant International — $1.2B Series A (2026-07-20)
- Global fintech platform spanning merchant payments, cross-border accounts and treasury management, with blockchain settlement. Backed by **Ant Group** and **Alibaba Group** plus undisclosed international institutions. The largest single VC round in the window.

### Augustus — $40M (May 2026) then $180M Series B (2026-07-24)
- API clearing bank connecting international banks to dollar **and** stablecoin rails. July round led by **Tiger Global** with Hummingbird, QED, CMT Digital, **Brevan Howard Digital**, **Variant**.
- Raised twice in three months — one of the fastest step-ups in the dataset.

### OpenFX — $94M Series A (2026-03-31)
- Stablecoin-powered FX and cross-border settlement for business and institutional flows. Investors: **Accel, Atomico, Lightspeed Faction, M13, Northzone, Pantera** — an unusually broad multi-lead structure.

### KAST — $80M Series A (March 2026)
- Stablecoin-powered neobank. Led by **QED Investors** and **Left Lane Capital**, with **Peak XV Partners**, HSG, **DST Global Partners**. A crossover-heavy cap table with almost no crypto-native names.

### Payward (Kraken) → Reap — up to $600M (May 2026)
- Stablecoin-native card issuance and cross-border payment infrastructure. Notable because Reap had already integrated **USYC** (Circle's tokenized money-market fund) for corporate treasury workflows in June 2026 — i.e. the acquired asset sits at the stablecoin ↔ tokenized-MMF boundary.

### Circle / Arc — $222M strategic presale (May 2026)
- Capital raised for **Arc**, Circle's stablecoin-settlement Layer 1. Together with Stripe/Paradigm's **Tempo** (mainnet March 2026), this is the "payments company builds its own chain" pattern.

### Tether as an investor — a distinct pattern

*This is an investor-lens cross-cut, not new rounds. Every deal below is already listed once in §1, §2 or §3; it is regrouped here because the concentration is the finding.*

Tether Investments made an unusually large number of strategic bets in the window, at unusual size:
| Target | Date | Amount | What it is |
|---|---|---|---|
| Whop | 2026-02 | $200M | marketplace embedding stablecoin payments |
| Gold.com | 2026-02 | $150M equity (Gold.com reciprocally put $20M into XAU₮) | tokenized gold rails |
| Anchorage Digital | 2026-02 | $100M @ $4.2B | regulated custody |
| Mercado Bitcoin | 2026-07 | $20M | LatAm digital-asset platform |
| KAIO | 2026-04 | $8M (lead) | institutional fund tokenization |
| Utexo | 2026-03 | $7.5M (co-lead) | Bitcoin-native USDT settlement |
| Pact Labs | 2026-07 | $7M (lead) | stablecoin payroll/payments |
| Ark Labs | 2026-03 | $5.2M | programmable finance on Bitcoin |
| Sorted Wallet | 2026-05 | $4.4M (co-lead w/ Gnosis) | EM stablecoin wallet |
| LayerZero Labs | 2026-02 | undisclosed | multi-chain stablecoin routing |
| Axiym | 2026-03 | undisclosed | treasury/settlement, 140 countries |
| LemFi | 2026-05 | undisclosed | cross-border remittance |
| Stablecoin Development Corp. | 2026-04 | part of $134M | public stablecoin infra vehicle |
CryptoRank counted **Tether at $597M across 10 deals in Q1 2026 alone**.

---

## 7. Incumbent institutions — RWA moves, launches and investments

### 7.1 Production deployments and launches (Feb–Aug 2026)

| Institution | What they did | Date | Scale / detail | Status |
|---|---|---|---|---|
| **DTCC** | Converted DTC-held securities into tokens and executed **production trades** across US Treasuries, repo, equities, securities lending, collateral pledges and CCP margin, with 30+ firms including BlackRock, Goldman Sachs, JPMorgan, State Street, Vanguard, CME, Nasdaq, NYSE, Tradeweb | 2026-07-15 | DTCC processed $4.7 quadrillion in securities transactions and serviced $114 trillion in assets (2025). Tokenization Service slated for **October 2026** launch | Production test → commercialisation |
| **DTCC** | Announced pilot for tokenized securities trading with 50+ firms | 2026-05 | — | Pilot |
| **BNY Mellon** | Launched blockchain-based **Digital Transfer Agent** for fund ownership recordkeeping; first user **Baillie Gifford** (BAGEY, digitally native fund) | 2026-07/08 | regulated recordkeeping, not a wrapper | Production |
| **BNY Mellon** | Added USDC custody, transfer, mint and burn to Digital Asset Custody platform | 2026-07 | — | Production |
| **Broadridge** | Distributed Ledger Repo (DLR) processing repo with tokenized collateral | 2026-06 | **$7.5 trillion monthly; ~$357B daily average** | Production |
| **SWIFT** | Blockchain ledger coordinating bank-issued tokenized deposits; interbank settlement pilot with **17 banks** (HSBC, UBS, Wells Fargo, Citi, BNP Paribas, BNY Mellon and others) across six continents | 2026-07 | — | Pilot |
| **Citi** | Token Services + 24/7 USD clearing enabling cross-border tokenized payments; first external-bank transaction with **Siam Commercial Bank** (PhillipCapital London → Thailand) | 2026-07 | first FI client live | Production |
| **JPMorgan Kinexys** | Expanded blockchain deposit accounts to five APAC currencies (AUD, HKD, JPY, RMB, SGD) | 2026-07 | — | Production |
| **JPMorgan Kinexys** | **KB Kookmin Bank** (Korea's largest by assets) preparing cross-border corporate payments over Kinexys across ten countries | announced 2026-07, launch 2026-08 | — | Pilot/launch |
| **JPMorgan + Ondo** | First live tokenized-Treasury settlement between the two | 2026-05 | — | Production |
| **HSBC** | First digitally native structured product — tokenized USD notes issued on-chain in Hong Kong | 2026-07 | amount undisclosed | Production |
| **HSBC (Orion)** | Approved to operate a digital securities depository in the Bank of England's Digital Securities Sandbox; expected to support the UK **Digital Gilt Instrument** pilot by Q1 2027; connected with **LSEG** | 2026-07 | — | Approved, pilot pending |
| **Visa** | Launched enterprise platform for stablecoin issuance, minting, distribution, management and redemption. Beta client **OpenTrade** | 2026-07 | no volume disclosed | Beta |
| **Standard Chartered** | Launched bank-led **USDC minting and redemption** for institutional clients via DIFC | 2026-07 | — | Production |
| **Standard Chartered** | Acquired **Zodia Custody** outright | 2026-05 | undisclosed | Completed |
| **Standard Chartered** | First live digital-asset prime-brokerage trades (BTC, ETH spot) with **LMAX** | 2026-07 | — | Pilot |
| **Clearstream** | Expanded regulated crypto custody beyond BTC/ETH to XRP, ADA, SOL, LTC, XLM, AVAX | 2026-07 | — | Production |
| **Clearstream (D7)** | Hosted the **European Investment Bank's** first DLT-native commercial paper | 2026-06-29 | **€77.5M** | Production |
| **CACEIS / Crédit Agricole** | Issued **EURXT**, a MiCA-compliant euro stablecoin; settled an **Amundi** tokenized money-market fund subscription with it | 2026-07 | Ethereum | Production |
| **Euroclear + SG-FORGE** | Exploring USD stablecoin settlement for tokenized short-term funding instruments (commercial-paper-style) | 2026-06 | — | Exploration |
| **Morgan Stanley IM** | Launched Ethereum and Solana ETPs with staking on NYSE Arca (staking partner Figment; ~95% of rewards passed through) | 2026-07/08 | — | Production |
| **Morgan Stanley** | Plans to support tokenized stock and ETF trading on its internal ATS in H2 2026; building a dedicated digital-asset wallet | announced 2026 | — | Planned |
| **Franklin Templeton** | Acquired **250 Digital** (liquid digital-asset business spun out of CoinFund), launching a **Franklin Crypto** division. Deal included BENJI tokens | 2026-04-01 | undisclosed | Completed |
| **Franklin Templeton** | BENJI ~$2.05B AUM; participated in tokenized-Treasury-vs-tokenized-cash settlement on Canton with Tradeweb and Virtu | 2026 | $2.05B | Production |
| **Franklin Templeton (as VC)** | Direct investor in **Midas**, **Cambrian**, **Utexo**, **t54 Labs**, **Glacis Labs/ZeroDelta** | Feb–Jul 2026 | — | — |
| **Invesco** | **Took over Superstate's ~$900M T-bill fund (USTB)** | 2026-03-24 | ~$900M | Completed |
| **Invesco** | Filed for **Invesco Stablecoin Reserves Onchain Fund** — a tokenized cash/Treasury reserve vehicle *for stablecoin issuers* | 2026-06 | — | Filing |
| **BlackRock** | BUIDL became tradable on **Uniswap** via UniswapX | 2026-02 | BUIDL ~$2.4–3.1B | Production |
| **BlackRock / Ethena** | USDe integrated into **Aladdin**; BUIDL used as primary liquidity asset for tokenized products | 2026-07 | — | Production |
| **New York Life Investment Management + Centrifuge** | Launched a tokenized US high-yield corporate bond fund with USDC settlement | 2026-07 | — | Production |
| **Janus Henderson** | Strategic investment in **Ethena** (ENA token) and integration of USDe into treasury management | 2026-06 | undisclosed | Completed |
| **Apollo** | ACRED tokenized private-credit fund ~$125M; Apollo Funds invested in **Digital Asset** and **Morpho** | 2026 | ~$125M | Production |
| **Nasdaq, NYSE, DTCC** | All three moved toward integrating tokenized securities into regulated market architecture during Q1 2026 | Q1 2026 | — | Infrastructure commitments |
| **ICE (NYSE parent)** | Strategic investment in **OKX at a $25B valuation**, with a board seat; collaboration on regulated crypto futures and potential NYSE tokenized-equities access | 2026-03 | undisclosed | Completed |
| **ICE** | Investment in **Polymarket** (cumulative $1.6B) | 2025-2026 | $1.6B | Completed |
| **Deutsche Börse** | $200M strategic investment in **Payward (Kraken)** | 2026-04 | $200M | Completed |
| **SBI Holdings** | Led **Gauntlet** $125M Series C and **EDX Markets** $76M Series C; acquired **Bitbank** (~$288.6M); LOI for majority of **Coinhako**; strategic in **Temple Digital Group** (Canton); RLUSD access in Japan with Ripple; JPYSC yen stablecoin via SBI Shinsei Trust Bank; equity stake taken by **Solana Foundation** in SBI R3 Japan | Feb–Jul 2026 | — | Multiple |
| **BIS Project Agorá** | 28 private-sector institutions and central banks completed cross-border transactions using tokenized central-bank reserves and commercial-bank deposits | 2026-07/08 | ~CHF 800,000, ~80 seconds average settlement, 17 scenarios | Prototype |
| **RL1 (Regulated Layer One)** | Began operations as a Luxembourg European Cooperative Society with 10 founding institutions (ABN AMRO, Cecabank, Chartered Investment, Crédit Mutuel Alliance Fédérale, DekaBank, DZ BANK, LBBW, Natixis CIB, SC Ventures, Seturion), built on SWIAT's production platform | 2026-07/08 | SWIAT history: €700M+ across 50+ transactions | New governance layer |
| **Western Alliance Bank** | Launched **WA VenueX**, a 24/7 USD settlement network for approved institutional digital-asset businesses | 2026-07 | "billions of dollars" already processed across stablecoin minting/redemption and institutional settlement | Production |
| **Zelle / Early Warning Services** (owned by seven major US banks) | Reportedly began minting **ZelleUSD** stablecoin | 2026-07 | issuer, chain, supply undisclosed | **UNCONFIRMED** |
| **Emirates NBD** | Live blockchain-based cross-border USD payments via **Partior**, settling with JPMorgan | 2026-07 | — | Production |
| **Marex** | Accepted **USDC as collateral** inside a regulated derivatives-clearing workflow; first client Prime Trading; Coinbase provides custody/conversion/reporting | 2026-07 | first transaction complete | Production (early) |
| **Circle** | Received OCC national trust-bank authorization (July) and a New York limited-purpose trust charter | 2026-07/08 | — | Approved |
| **Cari Network** | Bank-governed tokenized-deposit network expanded to 30+ banks, 40 more in discussion | 2026-07 | private permissioned chain | Production |
| **Robinhood** | Launched **Robinhood Chain** mainnet (Arbitrum L2); expanded stock tokens to 120+ countries; strategic investment in **Arcus**, a DEX for tokenized equities and perps on Robinhood Chain | 2026-06/07 | — | Production |
| **Ondo + Broadridge** | Launched tokenized US securities (iShares ETF, Micron shares) via third-party custodial model | 2026-07 | Ethereum | Production |
| **Ondo (via Oasis Pro Markets)** | Received FINRA authorizations for a tokenized US securities platform — primary issuance and secondary trading of tokenized equities, ETFs, mutual funds, index funds, private placements and IPO securities, settling in dollars or stablecoins | 2026-07 | approval granted, market not yet live | Approved |
| **Mantle + xStocks** | Listed **USPXx**, a tokenized Franklin Templeton USPX ETF, for 24/7 on-chain trading | 2026-06 | Mantle L2 | Production |
| **Payward Services + xStocks** | Opened pre-IPO tokenized access to **Bending Spoons** across 110+ countries (BSPx) | 2026-06-26 | — | Production |
| **UniCredit** | Strategic investment in **BlockInvest** (€4M) | 2026-04 | €4M | Completed |
| **Hyundai Motor America** | Stablecoin cross-border intercompany remittance to Mexico | 2026-07 | $20,000, USDT on **Avalanche** | Proof of concept |
| **Chainlink + FairSquareLab / UniKA / Qivalis** | Project Pangea — EUR/KRW FX settlement using regulated stablecoins with T+0 atomic PvP | 2026-06 | — | Pilot |
| **Ripple** | Preliminary MiCA CASP approval in Luxembourg; RLUSD in Japan via SBI; strategic investments in **OpenEden**, **Notabene**, **Keyrock**, **Velocity**, **Flutterwave** (Series E, $3.2B valuation), **Crossover Markets**, **t54 Labs** | Feb–Jul 2026 | — | Multiple |
| **Grove + Galaxy Digital** | $500M institutional lending facility against BTC/ETH (incl. staked ETH), financed in USDS, custodied by Anchorage and BitGo | 2026-07 | $500M capacity | Available |
| **Tokenet (Digital Prime Technologies)** | Institutional lending network with 10 members (Galaxy, Marex, Flow Traders, Clear Street, EDX Markets, Ripple Prime, QCP, GSR, StoneX Digital, LTP); Galaxy Digital invested | launched 2026-05 | **>$1B lending inventory reported, unexecuted** | Live network |
| **Open Standard** | Launched **Open USD** with 140+ partners; cost-free minting/redemption and reserve-earnings sharing | 2026-07 | — | Production |
| **Telcoin** | Launched regulated on-chain bank accounts linked to bank-issued **eUSD** in the US | 2026-06 | — | Production |
| **Global X** | Listed a stablecoins & tokenization thematic ETF in Japan (ticker 512A) | 2026-02/03 | — | Listed |

### 7.2 Incumbents appearing as strategic investors in startup rounds

| Incumbent | Company backed | Date | Amount |
|---|---|---|---|
| a16z crypto | Digital Asset / Canton | 2026-06 | $355M (lead) |
| Goldman Sachs | TRM Labs | 2026-02 | part of $70M |
| Citi Ventures | TRM Labs | 2026-02 | part of $70M |
| HSBC, BNP Paribas, ABN Amro, ADIA, Apollo, Broadridge, Citadel Securities, CME Ventures, iCapital, S&P Global, SoFi, Tradeweb | Digital Asset / Canton | 2026-06 | part of $355M |
| Shinhan Financial Group; Standard Chartered Ventures | Digital Asset / Canton | 2026-07-21 | $10M |
| BNP Paribas (Opera Tech Ventures) | Alpaca | 2026-07 | part of $135M |
| Sumitomo Corporation | Pharos Network | 2026-04 | part of $44M |
| Fidelity Investments | Corastone | 2026-03 | undisclosed |
| Hamilton Lane | Corastone; Republic | 2026-03 | undisclosed |
| Franklin Templeton | Midas, Cambrian, Utexo, t54 Labs, Glacis/ZeroDelta | Feb–Jul 2026 | multiple |
| Broadridge | HQLAx (Series C-1) | 2026-04 | undisclosed |
| UniCredit | BlockInvest | 2026-04 | €4M |
| SC Ventures (Standard Chartered) | Keyrock ($1.1B val), TruFin | 2026-02/03 | undisclosed |
| Tradeweb | Crossover Markets | 2026-03 | $31M (lead) |
| Deutsche Börse | Payward (Kraken) | 2026-04 | $200M |
| MUFG Innovation Partners | Vinyl Equity | 2026-06 | part of $20M |
| MUFG (via Mars Growth JV) | NALA | 2026-05 | up to $50M credit |
| Nomura / Laser Digital | KAIO | 2026-04 | part of $8M |
| Brevan Howard Digital | Superstate, KAIO, TRM Labs, Augustus, Plume | 2026 | multiple |
| Hanwha Investment & Securities | Kresus; Securitize PIPE | 2026-02 / 2026-07 | $13M / PIPE |
| Capital One Ventures | Velocity | 2026-07 | part of $38M |
| Wellington | Flex | 2026-07 | part of $70M |
| SBI Holdings / SBI Group | Gauntlet, EDX Markets, Digital Asset, Morpho, Temple Digital | 2026 | multiple |
| Citadel Securities | Crypto.com ($400M @ $20B val, Jul 2026); LayerZero (ZRO); Ionic Digital | 2026 | multiple |
| OTC Markets Group; GTS | Receipts Depositary Corporation | 2026-06 | part of $7M |
| Kyobo Life Insurance | Libeara | 2026-06 | part of $14M |
| Samsung Securities / SDS / Card | Dunamu (Upbit) 4% stake | 2026-05-28 | ~$408M |
| Hana Financial | Dunamu 6.55% stake | 2026-05 | ~$670M |
| KDDI | Coincheck Group 14.9% | 2026-06 | $65.1M |
| Alibaba | MetaComp | 2026-03 | part of $13M |
| Ant Group / Alibaba | Ant International | 2026-07 | $1.2B |
| Sony Innovation Fund | Talos; Startale Labs | 2026-01 | $45M ext / $13M |
| Robinhood Markets | Talos; Bluprynt | 2026-01 / 2026-02 | — |
| Bank of NY (BNY) + Fidelity | Talos (returning investors) | 2026-01 | part of $45M |
| Arab Bank (AB Xelerate) | Ubyx | 2026-02 | undisclosed |
| Rabo Investments (Rabobank) | Cense | 2026-06 | part of $7.5M |
| G+D Ventures (Giesecke+Devrient) | Cense | 2026-06 | co-lead |
| Bitso, Paxos | Cordant | 2026-07 | part of $8M |
| Circle / Circle Ventures | Cyclops, Morpho, Elliptic, Flutterwave, edgeX | 2026 | multiple |
| Chainlink / Chainlink Labs | Pharos Network; Trace Finance | 2026 | multiple |

---

## 8. Notable shutdowns, down-rounds and failures

| Company / event | Date | What happened | Amount | Source |
|---|---|---|---|---|
| **Copper** | 2026-05-20 | Institutional custody and prime-services firm reported to be exploring a **sale at around $500M — against $791M raised across its history**, and well below the ~$2B+ valuation range it had previously been associated with. **The clearest down-round-equivalent in institutional custody in the window.** Sale process, not a completed transaction — outcome unresolved as of 5 Aug 2026. **UNCONFIRMED as to final price.** | seeking ~$500M vs $791M raised | Reported May 2026; single-thread sourcing — treat price as indicative |
| **BitGo (NYSE: BTGO)** | 2026-01-22 onward | IPO priced **above** range at $18/share, **oversubscribed 13×**, raised $212.8M and popped to a **$2.59B** market cap on day one from a $2.08B pricing valuation — then **slid below the IPO price into the mid-teens** in subsequent sessions. Together with Securitize's ~40% post-SPAC drop and Monad's ~15%-below-premarket TGE, this is the third consecutive 2026 case of a digital-asset-infrastructure listing that priced strongly and traded down. | $212.8M raised; fell below $18 issue price | techchannel.news/bitgo-prices-ipo-above-range-raises-212-8m-in-2026s-first-crypto-listing/ |
| **Kulipa** | 2026-07-29 | Paris-based stablecoin **card-issuing infrastructure** startup ceased operations citing solvency issues — roughly **four months after closing a $6.2M seed** (April 2026, co-led by Flourish Ventures and 1kx). Had raised ~$9.2M total and issued **120,000+ cards**. Killed cards overnight for ~20 fintech/wallet clients including **Ready** and **Solflare**. CEO **disputes** the insolvency characterisation, calling it a broader corporate restructuring — so the *cause* is **UNCONFIRMED**, the shutdown is not. | $9.2M raised, written off | startupfortune.com/kulipa-collapse-took-down-120000-crypto-cards-overnight-and-only-one-architecture-choice-saved-users/ · panews.io/articles/019fc020-5fc7-7781-975a-971f9073543c · thecondia.com/kulipa-ceo-denies-insolvency-after-sudden-shutdown |
| **Securitize (SECZ)** | 2026-07-02 | Stock **fell ~40% shortly after** its NYSE SPAC debut, despite raising ~$400M and being the sector's flagship. Classic post-SPAC selling pressure, but it is the clearest public-market mark against RWA valuations in the window. | ~40% drawdown on a $1.25B pre-money | https://cryptobriefing.com/securitize-spac-debut-nyse-stock-decline/ · https://www.kucoin.com/news/flash/securitize-stock-drops-40-after-spac-listing-despite-400m-raise |
| **MANTRA (OM)** | 2026-01-14 (restructuring); collapse Apr 2025 | RWA-focused L1. Token went from an ATH of **$8.99 (23 Feb 2025) to $0.59 by 15 Apr 2025**, erasing **>$5B** in hours; still ~99% below peak. In Jan 2026 CEO John Patrick Mullin announced **company-wide restructuring and layoffs**; TVL reported down 81%. In June 2026 **Inveniam Capital Partners agreed to acquire MANTRA** — effectively a distressed absorption. | >$5B market value destroyed | edgen.tech/news/post/mantra-restructures-after-99-om-token-collapse · cryptocurrencypost.com/2026/01/14/mantra-restructures-after-om-token-collapse-and-tough-year/ · coinalertnews.com/news/2026/01/14/mantra-restructuring-layoffs-om-token-collapse |
| **Cypher** | 2026-07 | Self-custodial wallet and payment technology acquired by **Nium** — and the **platform is being wound down**. An acqui-hire/asset deal, not a going-concern purchase. | undisclosed | Capital on Chain, OnChainFi Deals of the Week 28 |
| **Zerohash / Mastercard** | 2025-10 → 2026-03 | Mastercard was in advanced talks to acquire Zerohash at **up to $2B** (Oct 2025). Zerohash declined. Mastercard then considered a strategic investment (Jan 2026), then **walked away entirely and bought BVNK for $1.8B instead** (Mar 2026). Zerohash has been fundraising independently since — $250M at $1.5B (Jan), then "above $1.5B" (May). Both raises are **UNCONFIRMED / in progress** as of this compilation. A $2B exit that evaporated. | $2B offer lapsed | https://www.coindesk.com/business/2026/01/26/zerohash-is-in-talks-to-raise-usd250-million-at-usd1-5-billion-valuation-after-walking-away-from-mastercard-takeover · https://www.coindesk.com/business/2026/05/19/zerohash-pursues-new-funding-at-more-than-usd1-5-billion-valuation-after-mastercard-drops-investment-plans |
| **Superstate → Invesco (USTB)** | 2026-03-24 | Invesco **took over Superstate's ~$900M T-bill fund**. Framed publicly as Wall Street accelerating its tokenization push; structurally it is a startup handing its largest product to an incumbent. | ~$900M AUM transferred | https://fortune.com/2026/03/24/invesco-superstate-ustb/ |
| **US private credit defaults** (macro backdrop to tokenized credit) | 2026-01 → 2026-05 | Fitch: US private credit default rate **5.8%** for the trailing 12 months to Jan 2026 — highest since inception. By April 2026 the rate hit a **record 6.0%**. Moody's estimated **65% of all 2025 private credit defaults** involved distressed restructurings. Private credit **issuance fell 40% to ~$44.8B in Q2 2026**. This is the traditional market, not the tokenized subset — but tokenized private credit was the fastest-growing RWA category in the same period, so the credit cycle is the sector's main unpriced risk. | default rate 6.0%; issuance −40% | https://www.forbes.com/sites/mayrarodriguezvalladares/2026/05/24/rising-private-credit-defaults-are-testing-banks-and-insurers/ · cryptobriefing.com/private-credit-issuance-drops-q2-2026/ · https://www.cnbc.com/2026/03/25/private-credit-defaults-loan-quality-debt-risk-systemic-ai-disruption.html |
| **Historical tokenized-credit default precedent** | 2022-12 | Orthogonal Trading defaulted on **$36M** through **Maple**; investors in the worst-hit pool lost ~80% of remaining capital. Included because it remains the reference case for what a tokenized-credit default does to LPs. | $36M | blog.glider.fi/what-is-tokenized-private-credit/ |
| **Ondo Finance — SEC investigation** | 2026 | The SEC **closed its investigation into Ondo Finance with no charges**. Recorded here as a resolved-negative rather than a failure: it removed a major overhang and is cited as validating compliant tokenization models. | n/a | https://www.ocorian.com/knowledge-hub/insights/tokenization-and-sec-oversight-six-essential-updates-rias-2026 |
| **The dormancy problem** | 2026-07 | Not a company failure but the sector's most uncomfortable disclosed statistic: of surveyed tokenized assets above $100K in value, **910 of 1,289 showed zero weekly transfer activity**, representing **$32.9B in dormant assets** — i.e. **~56% of tokenized value above $100K does not move**. Top 62 assets hold 88% of market value; top 5 products ~50%. Forbes frames the truly addressable product set as **~250 products, not 7,000**, with ~97% of potential participants lacking access. | $32.9B dormant | https://www.forbes.com/sites/astanley/2026/07/02/the-tokenized-asset-market-is-60-billion-most-of-it-isnt-moving/ · https://beincrypto.com/reality-of-rwa-tokenization-2026/ |

**Regulatory pressure points (not yet failures, but the live risk surface):**
- **MiCA grandfathering ended 1 July 2026.** Any crypto-asset service provider operating in the EU must now hold full MiCA authorization or cease operations. Platforms offering custody or secondary trading of tokenized RWAs need CASP authorization under MiCA Title V even where the service falls outside MiFID II. Non-compliant stablecoin issuers face fines up to **12.5% of annual turnover** for ART whitepaper failures. I found **no confirmed named casualty** of this deadline as of 5 Aug 2026 — that is a gap in this dataset, not evidence of absence.
- **SEC Joint Staff Statement, 28 January 2026** established that tokenized securities are securities subject to federal securities laws. This settled the legal status question and is credited with unlocking the Nasdaq/FINRA approvals that followed.

---

## 9. Total capital by quarter, with counts

### 9.1 Whole-crypto totals (the denominator)

| Quarter | Total disclosed capital | Deals | Source |
|---|---|---|---|
| Q1 2025 | $8.15B | — | CryptoRank |
| Q2 2025 | $14.25B | — | CryptoRank |
| Q4 2025 | $22.69B | — | CryptoRank |
| **Q1 2026** | **$9.26B** | **280** | CryptoRank Q1 2026 report |
| **Q2 2026** | **$12.86B** | **271** (197 with disclosed value, 72.7%) | CryptoRank Q2 2026 report |
| H1 2026 (VC only) | $13.3B | 435 | CoinGecko |
| 2024 full year | ~$13.2B (VC) / $17B (all) | 1,978 deals at 2022 peak for comparison | CoinGecko |
| 2025 full year | ~$34B total funding | — | secondary reporting |

**Q1 2026 composition:** VC $4.56B across 217 deals (−38.0% QoQ). Q1 was −59.2% QoQ against a distorted Q4 2025, but **+13.6% YoY**. March alone was $6.03B, driven by five transactions.

**Q2 2026 composition — the important structural fact:** capital arrived through four channels of comparable size rather than one.
- Venture capital: **$4.99B across 218 rounds**
- Debt financing: **$4.36B across just 9 transactions**
- Acquisitions: **$3.33B across 40 transactions**
- Public equity: $76.4M across 2
Two transactions accounted for 38% of all disclosed capital in the quarter.

**Monthly detail where available:**
| Month | Capital | Deals | Source |
|---|---|---|---|
| Apr 2026 | $2.69B+ | 41 (23 VC ~$296M, 11 strategic ~$319M, 5 M&A ~$693M, 2 public ~$184M) | Capital on Chain |
| May 2026 | $8.72B+ | 64 (32 VC ~$1.70B, 14 strategic ~$941M, 14 M&A ~$5.71B, 4 debt/public ~$411M) | Capital on Chain |
| Jun 2026 | ~$1.237B (VC only) | 58 rounds, −31.0% MoM, −33.3% YoY | RootData |

Weekly totals from Capital on Chain, useful as a texture read on Jun–Aug:
Week 22 (25–31 May) $739M+ · Week 23 (1–7 Jun) $809M+ · Week 24 (8–14 Jun) $1.4B+ · Week 25 (15–21 Jun) $2.94B+ · Week 26 (23–28 Jun) $769.1M+ · Week 27 (29 Jun–5 Jul) $880.2M+ · Week 28 (6–12 Jul) $2.03B+ · Week 29 (13–19 Jul) $1.04B+ · Week 30 (20–26 Jul) $1.40B+.

### 9.2 RWA-specific capital, tallied bottom-up from this document

**Read this caveat before using these numbers.** This is a sum of the rounds I could individually verify and place in a quarter. It **excludes** every round whose amount was undisclosed, and it excludes stablecoin-payments rounds unless the company sits directly on the tokenized-asset path. It is therefore a **floor, not a total**. I am not aware of any published authoritative RWA-only quarterly series, and I did not find one; the closest public anchors are "RWA attracted >$2.5B in VC commitments across 2025" and RootData's "RWA/DePIN ≈ 8.6% of June 2026 deal capital."

| Quarter | Core RWA/tokenization equity rounds tallied here | Count | Plus M&A / public-market / debt in the same value chain |
|---|---|---|---|
| Q1 2026 (Jan–Mar) | ~$396M (Superstate $82.5M, Alpaca Series D $150M, Midas $50M, Valinor $25M, Ironlight $21M, Penguin Securities $18M, Kresus $13M, Tenbin $7.1M, Real Finance $29M) | 9 disclosed + ≥5 undisclosed (Corastone, Republic, TruFin, Libeara, Keyrock) | BitGo IPO $212.8M · Openmarkets de-SPAC ~$300M · Streamex $35M · Propy $100M credit · Better $500M credit |
| Q2 2026 (Apr–Jun) | ~$743M (Digital Asset $355M, Morpho $175M, Pharos $44M, Allium $40M, Vinyl Equity $20M, Fence $20M, XEFFY $20M, SimpleChain $15M, Libeara $14M, KAIO $8M, Receipts Depositary $7M, Cambrian $6M, Brix $5.5M, Nuva $5.2M, OnRe $5M, BlockInvest €4M, 3F Labs $4M, Ground $3.6M, Brickken €3M, Jia $3M, Renaiss $1.5M, Byzanlink $1M) | 22 disclosed + ≥6 undisclosed | **Bullish/Equiniti $4.2B** · Figure/Kiavi $717M · Functional Brands/Alchemy $142.9M · AI Financial/Block Street $43M · Franklin Templeton/250 Digital · Std Chartered/Zodia · Inveniam/MANTRA |
| Q3 2026 to 5 Aug | ~$290M (Alpaca $135M, Gauntlet $125M, EDX $76M — note Gauntlet/EDX are adjacent infra; Glacis $6.8M, M1X $5.5M, KOR $7.5M, Beezie $4M, Digital Asset ext $10M) | 8 disclosed + ≥2 undisclosed | Securitize de-SPAC ~$400M · Figure $600M senior notes · Alpaca $300M debt |

**What this shows even with the undercount:** RWA-adjacent **M&A and public-market capital massively exceeded RWA venture capital** in Q2 2026. $4.2B (Bullish/Equiniti) alone is roughly **six times** all core RWA venture equity I could tally for the same quarter. The money entering RWA is buying regulated incumbents, not funding startups.

### 9.3 Category ranking within crypto overall

| Rank | Q1 2026 | Q2 2026 | H1 2026 (share of capital) |
|---|---|---|---|
| 1 | Payments $2.67B (BVNK $1.8B M&A + OpenFX $94M) | Mining / AI compute $4.71B (5 deals) | Payments/stablecoins 25.3% |
| 2 | Prediction markets $1.63B (17.6%) | Payments $1.48B (40 deals) | CEX 18.2% (78.9% M&A-driven) |
| 3 | Infrastructure | DeFi $246M (28 deals) — **lowest since Q4 2023** | Prediction markets 17.5% |
| 4 | DeFi (57 rounds — most by count, smallest cheques) | — | Infrastructure 14.8% (down from 50.9% in 2024) |
| — | — | — | Custody $317.1M — **15x growth** |
| — | — | — | Gaming $44.8M (−96% deal count) |
| — | — | — | RWA/DePIN ≈ 8.6% of June deal capital (RootData) |

---

## 10. Which sub-categories attracted the most capital — and which are cooling

### Heating

**1. Transfer agency and securities recordkeeping — the single hottest RWA sub-category by capital.**
Three separate bets in one quarter: **Bullish → Equiniti at $4.2B** (May), **Vinyl Equity $20M Series A** (June), **BNY Mellon's Digital Transfer Agent launch** (July/August), plus **Securitize** listing publicly with transfer agency as a core segment and adding a registered investment adviser. Even **Receipts Depositary Corporation** ($7M) is a variant of the same idea. The thesis being bought: whoever holds the authoritative share register controls tokenization, and that register is a regulated licence, not a smart contract.

**2. Stablecoin infrastructure and payment rails — the largest by aggregate dollars.**
Payments was #1 by capital in Q1 2026 ($2.67B) and #2 in Q2 ($1.48B across 40 deals), and 25.3% of all H1 2026 capital — grown roughly **20x from 2024**. The category also produced the window's biggest exits (**Mastercard/BVNK $1.8B**, **Kraken/Reap up to $600M**, **Nuvei/Payoneer $2.75B**) and its biggest venture round (**Ant International $1.2B**). Sub-segments funded: clearing banks (Augustus $180M+$40M), card issuing (Rain $250M, Kulipa, WasabiCard, Karta), FX (OpenFX $94M, Stabyl), neobanks (KAST $80M, ARQ $70M, Fasset $51M, Flex $70M), treasury (Velocity $38M, Squads/Altitude, Range), and clearing/interchangeability (The Better Money Company $10M, Cyclops, Checker).

**3. Institution-grade settlement infrastructure.**
**Digital Asset / Canton $355M + $10M** is the defining round of the window: a16z crypto leading alongside HSBC, BNP Paribas, ABN Amro, Apollo, Broadridge, Citadel Securities, CME, S&P Global, iCapital, SoFi, Tradeweb and ADIA. Nothing else in crypto assembled that investor set in this period.

**4. Custody — 15x growth in H1 2026 to $317.1M.**
BitGo IPO ($212.8M at $2.08B), Anchorage strategic ($100M at $4.2B from Tether), Standard Chartered buying Zodia outright, MoonPay/Sodot (~$100M), Turnkey ($12.5M). Custody stopped being a cost centre and became an acquisition target.

**5. Compliance and blockchain intelligence.**
Elliptic $120M Series D, TRM Labs $70M Series C at unicorn, Cryptio $45M Series B, Eisen $18.5M total, Cense $7.5M, Didit $7.5M, Bluprynt $4.25M, plus Circle Ventures and Ripple taking strategic positions in Elliptic and Notabene respectively. Banks are funding this directly (Goldman and Citi in TRM; Rabobank and G+D in Cense).

**6. Tokenized equities — newest and fastest-growing asset class.**
Alpaca raised twice ($150M Jan, $135M+$300M debt July) and reportedly clears ~94% of tokenized US equities. Ondo Global Markets crossed **$1B TVL** and >70% issuer share. xStocks processed >$10B in four months with 95–99% of Solana tokenized-stock activity. Tokenized stocks went from $2.09M (June 2025) to $490M (Mar 2026) to $0.5–1B (mid-2026).

**7. On-chain private credit.**
$8–18.9B on-chain depending on measure, **$33.7B originated all-time**, Maple $4B+ originated. Funded via Valinor ($25M), Morpho ($175M), Multipli, Fence ($20M), Better ($500M credit). Also the category carrying the most cycle risk (§8).

**8. Debt as a funding channel.** In Q2 2026 debt supplied $4.36B across just **9 transactions** — nearly as much as all venture. Figure $600M senior notes, Alpaca $300M, Karta $125M, Fold $150M, NALA $50M, Propy $100M, Cross River/Figure $250M forward-flow. Companies with real loan books stopped selling equity for growth capital.

### Cooling

**1. DeFi — the clearest decline.** $246M across 28 deals in Q2 2026, the **lowest since Q4 2023**. Capital down 34% in H1 2026, though average deal size rose to $10.4M — fewer, larger, later.

**2. Seed and pre-seed — structurally compressed.** Q1 2026 seed $271.9M across 49 deals (−14.9% YoY); pre-seed $33.1M across 27 deals (−50.7% YoY). H1 2026 seed count of 81 is **down 88% from 694 in 2022**; seed fell to 18.7% of deals from 35.3%. One report titles it bluntly: "the seed is dead."

**3. Generic infrastructure.** Infrastructure fell from **50.9% of capital in 2024 to 14.8% in H1 2026**. Undifferentiated L1/L2 no longer clears. RootData put L1/L2 at just **5.2%** of June 2026 deal capital.

**4. Gaming/NFT.** $44.8M in H1 2026 with a 96% decline in deal count. NFT/Game was 1.7% of June 2026 capital.

**5. Deal count overall.** 435 deals in H1 2026 vs 1,978 in 2022 — a 78% decline — while average deal size **quadrupled from $11.7M (2024) to $47.4M**. Deals above $100M went from 1.1% of the total in 2024 to **7.4% (32 deals)** in H1 2026.

### A pattern worth isolating: 2026 digital-asset listings priced well and traded down
Three separate public-market events in the window followed the same shape — strong pricing, weak aftermarket:
| Event | Date | Priced | Aftermarket |
|---|---|---|---|
| **BitGo** (NYSE: BTGO) | 2026-01-22 | $18/share, **above** range, **13× oversubscribed**, $2.08B → $2.59B day one | **fell below the $18 issue price into the mid-teens** |
| **Monad** (MON TGE) | 2025-11-24 | opened $0.0329 | fell to ~$0.024, **~15% below pre-market** |
| **Securitize** (NYSE: SECZ) | 2026-07-02 | $1.25B pre-money, ~$400M raised, low redemptions | **−~40% shortly after listing** |
Private-market RWA valuations rose through the window; public-market marks on the same assets did not confirm them. Both facts are in this document and they point in opposite directions.

### The structural shift underneath all of it
Traditional financial institutions participated in **54.5% of H1 2026 deals**. Later-stage rounds (Series A and beyond) took 75.2% of capital. Series C+ capital rose **1,020% YoY** in Q1 2026. The top 20 VC rounds captured **76.7% of all VC capital** in Q1. This is a market where capital concentrates into a small number of large, late, institution-backed positions — and where the marginal dollar is as likely to buy a licensed incumbent as to fund a startup.

---

## 11. Most active investors and the thesis each appears to underwrite

Ranked activity data where published:

| Investor | Measured activity | Source period |
|---|---|---|
| **a16z crypto** | 7 lead rounds, 12 total participations, **$2.46B deployed** | Q2 2026 |
| **Coinbase Ventures** | 15 participations (Q2); 14 rounds (Q1, third consecutive quarter leading by count); **140 deals** in H1 2026 | Q1–H1 2026 |
| **Paradigm** | 3 leads, 4 participations, **$1.39B deployed** | Q2 2026 |
| **Sequoia Capital** | 2 leads, 4 participations, **$1.27B deployed** | Q2 2026 |
| **Tether / Tether Investments** | **$597M across 10 deals** | Q1 2026 |
| **OKX Ventures** | 94 deals | H1 2026 |
| **YZi Labs** (ex-Binance Labs) | 92 deals | H1 2026 |
| **HashKey Capital** | top 7 by participation | H1 2026 |

### Thesis read per firm, from what they actually wrote cheques for

**a16z crypto** — the most explicit institutional-rails thesis in the market. Publicly flagged **stablecoins, tokenization and privacy** as the defining 2026 themes, then backed exactly that: **Digital Asset/Canton $355M lead** (privacy + regulated settlement), **Morpho $175M co-lead** (RWA-backed credit), **Catena Labs $30M co-lead** (agent banking), **The Better Money Company $10M lead** (stablecoin interchangeability), **Kairos $2.5M lead** (institutional terminal), plus a returning position in **Talos**. Pattern: buy the layer regulated institutions must transact through.

**Paradigm** — narrower and more mechanism-driven. **Morpho co-lead**, **El Dorado $9M lead** (LatAm stablecoin payments), **M1X Global $5.5M** (on-chain sovereign debt as collateral), **Mesh** participation, **Kalshi $1B lead** (Dec 2025). Also built **Tempo** with Stripe (mainnet March 2026) and closed **Fund IV at $1.2B** in July 2026, while reportedly seeking $1.5B for an AI/robotics fund (UNCONFIRMED). Thesis: own the settlement mechanism and the market-structure primitive, not the application.

**Pantera** — consumer-and-issuance leaning. **Novig $75M lead**, **Based $11.5M lead**, **Doppler $9M co-lead** (programmable issuance), **TurboFlow $6M lead**, participation in **OpenFX $94M**. Thesis: distribution and issuance mechanics rather than institutional plumbing.

**Framework Ventures** — the most concentrated RWA-yield thesis of any firm here. **Checker $8M lead** (institutional stablecoin liquidity API), **TVL Capital $5M lead** (on-chain structured products / chain-traded products), participation in **Midas $50M**, and the **$500M credit deployment into Better** putting tokenized mortgage credit into the Sky ecosystem. Also invested in **Stablecoin Development Corp**. Thesis: turn real-world cashflows into on-chain yield instruments.

**Hack VC** — early and infrastructure-first on RWA. Co-led **Pharos' $8M seed** (which became a $1B-valuation company in 18 months), led **Dinari's $12.7M Series A** (tokenized equities), led **Opinion Labs $20M pre-Series A**. Thesis: get in at seed on the rails, especially tokenized securities.

**Dragonfly** — payments and market structure. **Mesh $75M lead** (~$1B), **Variational $50M lead**, **Venice AI $65M lead**, **Velocity $38M co-lead**, **Rhythmic $4M lead**, participation in **Rain $250M**. Closed **Fund IV at $650M** in Feb 2026 explicitly naming stablecoins and RWA. Thesis: the connective tissue of value movement.

**Galaxy (Galaxy Ventures / Galaxy Digital)** — the most consistently RWA-adjacent balance-sheet player. **Tenbin Labs $7.1M lead** (tokenized commodities/FX middleware), **Karta $15M+$125M lead**, **Levl $7M lead**, participation in **Checker**, **TRM Labs**, **Superstate**. Strategic investment in **Digital Prime Technologies (Tokenet)**, and a **$500M lending facility with Grove**. Also supplied Bullish's global tokenization lead. Thesis: be the credit and liquidity counterparty to tokenized markets, not just an equity investor.

**Coinbase Ventures** — breadth over conviction, and increasingly RWA-tilted. 140 deals in H1 2026. RWA-relevant positions: **Centrifuge** (strategic), **Multipli** (Base Ecosystem Fund), **Re** (on-chain reinsurance), **Jia $3M lead**, **Tenor**, **Glacis/ZeroDelta**, **Cambrian**, **Midas**, **Velocity**, **Cyclops**, **Trace Finance**, **Bluprynt**, **Cycles**, **El Dorado**, **Latitude**, **Ruvo**, **Doppler**, **PRED**, **Based**, **Venice AI**. Thesis: index the entire on-chain-finance surface, with a visible Base-ecosystem bias.

**Circle / Circle Ventures** — buying its own distribution and compliance perimeter. **Morpho**, **Cyclops**, **Elliptic** (strategic), **Flutterwave** (strategic), **edgeX**. Plus **$222M raised for Arc**, its own settlement L1, and USYC at **$2.96B**. Thesis: everywhere USDC needs to be accepted, settled, or proven clean.

**Brevan Howard Digital** — the clearest "institutional RWA" allocator among crypto funds. **Superstate**, **KAIO**, **TRM Labs**, **Augustus**, **Plume Series A**. Every one of those is regulated-market infrastructure. Thesis: fund the products a hedge fund would actually be allowed to hold.

**Blockchain Capital** — compliance and rights infrastructure. **TRM Labs $70M lead** (unicorn round), **KOR Protocol $7.5M** with 1kx. Thesis: the legal/verification layer.

**Polychain** — selective, data and intelligence leaning. **Cambrian $6M co-lead with Franklin Templeton**, **Nava AI $8.3M co-lead with Archetype**. Listed among the concentrated set of firms still leading rounds in H1 2026.

**Variant** — **Fund IV at $222M** (June 2026). **Tenor lead** (fixed-rate institutional lending), **Doppler co-lead**, participation in **Morpho** and **Augustus**. Thesis: ownership and market-design primitives.

**Haun Ventures** — **Plume seed lead ($10M)** and Series A participation, plus **Superstate** and **Trace Finance**. Small but consistently early on RWA-native chains.

**Bain Capital Crypto** — **Superstate $82.5M co-lead**, **Ground $3.6M co-lead with ParaFi**, **Variational** participation. Thesis: regulated issuance and the yield API layer.

**Castle Island Ventures** — the most focused private-credit-on-chain thesis. **Valinor $25M lead**, **Birch Hill Holdings co-lead with ParaFi**, participation in **Cyclops**. Small fund, precise target.

**ParaFi Capital** — **Jupiter $35M lead**, **Birch Hill co-lead**, **Ground co-lead**, **Superstate** (existing), and part of the **Securitize PIPE**. Thesis: liquidity venues plus regulated issuance.

**1kx** — **KOR Protocol co-lead**, **Kulipa co-lead**, **BLUFF**, **Cryptio**, **Superstate** (existing). Thesis: issuance rails and the accounting/compliance layer around them.

**Lightspeed Faction** — **Glacis/ZeroDelta lead**, **Pharos seed co-lead**, **OpenEden**, **OpenFX**, **Latitude**. Thesis: clearing and settlement infrastructure.

**Jump (Jump Crypto / Jump Capital)** — **Vinyl Equity $20M lead** (transfer agent), **Extended $12.5M**, **Trace Finance**, **Opinion Labs**, **Zerohash** (existing). Thesis: market plumbing where they also trade.

**Founders Fund** — thin but pointed: **ARQ $70M co-lead with Sequoia**. Consumer stablecoin distribution in LatAm, not infrastructure.

**Sequoia Capital** — $1.27B deployed in Q2 2026 across only 4 participations. **ARQ $70M co-lead**. Late, large, concentrated.

**Peak XV** — **Alpaca Series E $135M lead**, **KAST** participation, **Variational** participation. Thesis: regulated brokerage and clearing infrastructure at scale.

**Not visibly active in RWA specifically during this window (a finding, not an omission):** I found no RWA-specific lead investments in Feb–Aug 2026 attributable to **Pantera in tokenized securities**, and no RWA-category leads at all for **Polychain outside data/intelligence**. Notably absent from every RWA round I catalogued: **Founders Fund** (outside ARQ) and **Haun Ventures** (outside Plume and Superstate follow-ons).

**Crossover and generalist funds that led RWA-adjacent rounds in this window** — a cohort that barely existed in the category in 2024:
- **Ribbit Capital** — co-led **Morpho $175M**, led **Slash Financial's $100M Series C at $1.4B**, co-led **Persona's $200M Series D at $2B**, co-led **M0's $40M Series B**, led **Blockaid $50M**, led **Crossmint $23.6M**. On volume of leads, Ribbit is arguably the single most active *fintech-native* investor in this dataset.
- **Tiger Global** — led **Augustus $180M at $1B**. First appearance in the category at scale.
- **One Peak** — led **Elliptic's $120M Series D at $670M**, alongside **Nasdaq Ventures** and **Deutsche Bank**.
- **ICONIQ** — led **Rain's $250M Series C at $1.95B**.
- **QED Investors** — co-led **KAST $80M at $600M**, plus Augustus and Catena Labs.
- **Peak XV** — led **Alpaca's $135M Series E**; also KAST and Variational.
- **CapitalG (Alphabet)** — led **Duna's €30M Series A** (KYB). A Google-affiliated fund underwriting on-chain-adjacent identity.
- **Accel, Atomico, Northzone, M13, NEA, General Catalyst, Union Square Ventures, Index Ventures, Amplify Partners, Kleiner Perkins, Motive Partners, Oak HC/FT, Wellington, Halo Fund, Sequoia, Founders Fund** — all led or co-led at least one round here.

**A note on where a16z crypto and Paradigm are *not*.** Neither led a single pure tokenized-securities or transfer-agent round in this window. Their RWA exposure runs through settlement infrastructure (Digital Asset, Tempo, Arc-adjacent), credit (Morpho), and collateral primitives (M1X) — not through issuance platforms. The issuance layer was led instead by Bain Capital Crypto, RRE/Creandum, Cantor, GSR, Hack VC and strategic corporates.

### Traditional-finance strategic investors — the fastest-growing investor cohort
Traditional financial institutions took part in **54.5% of H1 2026 deals**. The names appearing repeatedly: **SBI Group** (Gauntlet, EDX, Digital Asset, Morpho, Bitbank, Coinhako, Temple Digital), **Franklin Templeton** (Midas, Cambrian, Utexo, t54, Glacis), **Standard Chartered / SC Ventures** (Keyrock, TruFin, Digital Asset, Zodia buyout, Libeara incubation, RL1 founding member), **Ripple** (OpenEden, Notabene, Keyrock, Velocity, Flutterwave, Crossover, t54), **Citadel Securities** (Crypto.com $400M at $20B, LayerZero, Digital Asset, Ionic), **Tradeweb** (Crossover lead, Digital Asset, Securitize holder), **Broadridge** (HQLAx, Digital Asset), **Hamilton Lane** (Corastone, Republic, Securitize holder), **Fidelity** (Corastone, Talos), **Deutsche Börse** ($200M into Kraken), **MUFG** (Vinyl Equity, NALA), **BNP Paribas** (Alpaca, Digital Asset), **HSBC** (Digital Asset), **Goldman Sachs** (TRM Labs), **Citi Ventures** (TRM Labs), **Nomura/Laser Digital** (KAIO), **UniCredit** (BlockInvest), **Samsung** and **Hana Financial** (Dunamu), **KDDI** (Coincheck), **Alibaba/Ant** (MetaComp, Ant International), **Sumitomo** (Pharos), **ADIA** and **Mubadala** (Digital Asset; KAIO fund partnership).

---

## 12. Market-size context for the funding (what the capital was chasing)

| Metric | Value | As of | Source |
|---|---|---|---|
| On-chain RWA value, ex-stablecoins | $5.42B | start of 2025 | CoinGecko RWA Report 2026 |
| " | $19.32B (+256.7% over 15 months) | 31 Mar 2026 | CoinGecko |
| " | ~$29–31.8B | Q1–Jun 2026 | investax / multiple |
| " | **$33.5B** | 8 Jul 2026 | rwa.xyz via Stobox |
| " | ~$36B | mid-2026 | Canton Network |
| Total incl. closed-ledger "represented" value | **$60B across 7,000+ products, 12 asset classes** | Jul 2026 | Forbes |
| Represented/pipeline asset value | ~$345–388B | Jul 2026 | rwa.xyz |
| Tokenized Treasuries/MMFs | $12.98B (67.2% of RWA) → $13.4–16.2B | Mar → Jul 2026 | CoinGecko / Stobox |
| Tokenized Treasuries crossed $10B | first time | **11 Feb 2026** | CoinGecko |
| Tokenized private credit | $8–18.9B on-chain; **$33.7B originated all-time** | mid-2026 | Stobox |
| Tokenized commodities | $5.55B (+289.1%); gold = 96%+ (XAUT $2.52B, PAXG $2.32B) | Mar 2026 | CoinGecko |
| Tokenized equities | $0.49B → $0.5–1B | Mar → mid-2026 | CoinGecko / Stobox |
| Tokenized ETFs | $0.30B | Mar 2026 | CoinGecko |
| Corporate bonds | $1.77B | mid-2026 | Stobox |
| On-chain RWA holders | ~995,000 across 167 tokenization platforms | mid-2026 | Stobox |
| Categories above $1B | six: private credit, commodities, US Treasuries, corporate bonds, non-US govt debt, institutional alt funds | 2026 | multiple |
| Tokenized gold spot volume | $90.7B in Q1 2026 alone (vs $84.6B for all of 2025) | Q1 2026 | CoinGecko |
| Tokenized stock spot volume | $15.1B in Q1 2026 (vs $14.8B in H2 2025) | Q1 2026 | CoinGecko |
| **RWA perpetuals volume** | **$524.8B in Q1 2026** (vs $313.0B for all of 2025); daily OI $0.14B → $6.68B | Q1 2026 | CoinGecko |
| RWA as % of stablecoin size | 6.4% (up from 2.7% at start of 2025) | Mar 2026 | CoinGecko |
| Stablecoin market cap | $321B all-time high | Apr 2026 | CCData/CoinDesk |

**Largest individual products:** BlackRock BUIDL $2.42–3.1B (109 wallets) · Circle USYC $2.9–2.96B (44 wallets) · Ondo USDY $2.1B · Franklin BENJI $2.05B · Justoken JMWH $2.2B (from $861M at Jan 2026 launch) · Centrifuge JTRSY $1.2B · Ondo OUSG ~$650M · Superstate USTB ~$520M · OpenEden TBILL $266M + USDO $264M · Apollo ACRED ~$125M.

**Forecasts on record:** Citi "Tokenization 2030" (June 2026) — **$5.5T base case, $8T bull case by 2030**. McKinsey $2T ex-stablecoins by 2030. BCG $600B–$1T in tokenized fund AUM. Standard Chartered $30T by 2034. Bernstein called a tokenization "supercycle" for 2026 (Jan 2026).

**The counterweight, stated plainly:** 56% of tokenized assets above $100K show zero weekly on-chain activity; $32.9B sits dormant; the top 5 products are ~50% of the market; Forbes puts the genuinely addressable product set at ~250, not 7,000. **Only one asset class — tokenized Treasuries/MMFs — is widely described as institution-ready.**

---

## 13. Source index

Funding-round trackers and reports
- CryptoRank Q1 2026 Crypto Fundraising Report — https://cryptorank.io/insights/reports/q1-2026-crypto-fundraising-report
- CryptoRank Q2 2026 Crypto Fundraising — https://cryptorank.io/insights/reports/crypto-fundraising-in-q2-2026
- CoinGecko, The Age of Control: Crypto VC in H1 2026 — https://www.coingecko.com/learn/crypto-vc-funding-h1-2026
- CoinGecko RWA Report 2026 — https://www.coingecko.com/research/publications/rwa-report-2026
- Capital on Chain — OnChainFi Deals Monthly, April 2026 — https://capitalonchain.substack.com/p/onchainfi-deals-monthly-april-2026
- Capital on Chain — OnChainFi Deals Monthly, May 2026 — https://capitalonchain.substack.com/p/onchainfi-deals-monthly-may-2026
- Capital on Chain — Deals of the Week, issues 5, 6, 7, 8, 9, 10, 11, 12, 14, 21, 22, 23, 24, 25, 26, 27, 28, 29 and 30. URLs follow the pattern `https://capitalonchain.substack.com/p/onchainfi-deals-of-the-week-` + the issue number (e.g. `…-of-the-week-24`). Issues 4, 13 and 15–20 returned HTTP 404 and could not be retrieved — see gap note 2 in §0.
- Capital on Chain — Onchain Finance Weekly 26, 27, 28, 29, 30, 31 (institutional moves)
- AlphaGrowth RWA funding rounds — https://alphagrowth.io/recent-crypto-rwa-funding-rounds
- RootData June 2026 VC report via WuBlockchain — https://wublock.substack.com/p/june-vc-report-funding-amount-and
- Stobox, State of RWA Tokenization Mid-Year 2026 — https://www.stobox.io/reports/state-of-rwa-2026
- InvestaX Q1 2026 RWA Market Report — https://investax.io/blog/q1-2026-real-world-asset-tokenization-market-report

Company/round primary sources (selected)
- Pharos — https://www.coindesk.com/business/2026/04/08/pharos-raises-usd44-million-in-series-a-to-power-real-world-asset-tokenization
- KAIO — https://www.coindesk.com/business/2026/04/20/tether-backs-uae-tokenization-firm-kaio-in-usd8m-funding-round-to-bring-emirati-funds-onchain
- Superstate — https://superstate.com/newsroom/superstate-raises-82.5m-series-b-financing · https://www.theblock.co/post/386690/superstate-raises-82-5-million-usd-series-b-funding-round
- Alpaca — https://www.coindesk.com/business/2026/07/16/crypto-brokerage-firm-alpaca-raises-usd135-million-for-tokenized-stock-infrastructure
- Securitize — https://www.prnewswire.com/news-releases/securitize-the-leading-tokenization-platform-to-become-a-public-company-at-1-25b-valuation-via-business-combination-with-cantor-equity-partners-ii-302596208.html · https://blockworks.com/news/securitize-to-go-public
- Bullish/Equiniti — https://www.bullish.com/us/news-insights/bullish-to-acquire-equiniti-from-siris-in-4-2-billion-transaction-creating-the-global-transfer-agent-for-tokenized-securities · https://www.coindesk.com/business/2026/05/05/crypto-platform-bullish-to-buy-equiniti-for-usd4-25-billion-building-tokenized-securities-infrastructure
- Cryptio — https://www.coindesk.com/business/2026/03/12/crypto-accounting-firm-cryptio-raises-usd45-million-in-series-b-funding-round
- Morpho — https://fortune.com/2026/06/09/morpho-fundraise-a16z-crypto-paradigm-ribbit-capital-175-million/
- Rain — https://www.prnewswire.com/news-releases/rain-raises-250m-series-c-to-scale-stablecoin-powered-payments-infrastructure-for-global-enterprises-302657084.html · https://www.theblock.co/post/384910/rain-valuation-nears-2-billion-usd-series-c-250-million-raise
- OpenEden — https://www.theblock.co/post/381564/openeden-closes-strategic-round-from-ripple-anchorage-digital-and-more-to-grow-regulated-rwa-infrastructure-and-offerings
- Valinor — https://www.pymnts.com/news/investment-tracker/2026/valinor-raises-25-million-to-link-blockchain-and-private-credit/
- Dinari — https://www.coindesk.com/tech/2025/05/01/dinari-raises-usd12-7m-to-expand-tokenized-stock-access-for-non-u-s-investors
- Spiko — https://www.theblock.co/post/363096/spiko-raise
- Zerohash — https://www.coindesk.com/business/2026/01/26/zerohash-is-in-talks-to-raise-usd250-million-at-usd1-5-billion-valuation-after-walking-away-from-mastercard-takeover · https://www.coindesk.com/business/2026/05/19/zerohash-pursues-new-funding-at-more-than-usd1-5-billion-valuation-after-mastercard-drops-investment-plans
- Invesco/Superstate USTB — https://fortune.com/2026/03/24/invesco-superstate-ustb/
- Brickken RWA issuer survey — https://www.coindesk.com/business/2026/02/20/rwa-issuers-prioritize-capital-formation-over-liquidity-according-to-brickken-survey
- Forbes on tokenized-market dormancy — https://www.forbes.com/sites/astanley/2026/07/02/the-tokenized-asset-market-is-60-billion-most-of-it-isnt-moving/
- Private credit defaults — https://www.forbes.com/sites/mayrarodriguezvalladares/2026/05/24/rising-private-credit-defaults-are-testing-banks-and-insurers/ · https://www.cnbc.com/2026/03/25/private-credit-defaults-loan-quality-debt-risk-systemic-ai-disruption.html
- Kulipa collapse — panews.io/articles/019fc020-5fc7-7781-975a-971f9073543c · thecondia.com/kulipa-ceo-denies-insolvency-after-sudden-shutdown
- MANTRA restructuring — cryptocurrencypost.com/2026/01/14/mantra-restructures-after-om-token-collapse-and-tough-year/
- SEC oversight / Ondo investigation closed — https://www.ocorian.com/knowledge-hub/insights/tokenization-and-sec-oversight-six-essential-updates-rias-2026

Sources added during the adjacent-category merge and the targeted follow-ups
- Pharos Network (official) — https://pharosnetwork.xyz/ · https://docs.pharosnetwork.xyz/
- Pharos × Circle USDC + CCTP — https://www.prnewswire.com/news-releases/pharos-network-and-circle-to-bring-usdc-and-cctp-to-upcoming-mainnet-powering-a-realfi-settlement-layer-302728008.html · https://chainwire.org/2026/03/27/pharos-network-and-circle-to-bring-usdc-and-cctp-to-upcoming-mainnet-powering-a-realfi-settlement-layer/
- Cleanverse International — https://membership.singaporefintech.org/company/202505775N · https://membership.singaporefintech.org/registry · https://www.cleanverse.com/ · https://www.cleanverse.com/about · https://www.newsflashasia.com/cleanverse-launches-compliance-native-finance-platform/
- MANTRA $11M round — gulfnews.com/business/corporate-news/mantra-completes-11m-fund-raising-round-led-by-shorooq-partners-1.1711016977319
- MANTRA Ecosystem Fund ($108,888,888) — https://mantrachain.io/resources/announcements/mef · coingape.com/block-of-fame/pulse/breaking-mantra-launches-108m-fund-to-support-rwa-projects/
- Monad $225M Series A — https://www.theblock.co/post/287257/monad-labs-raises-225-million-in-funding-round-led-by-paradigm · https://monad.xyz/announcements/monad-labs-raises-225m-in-funding · https://fortune.com/crypto/2024/04/09/monad-paradigm-greenoaks-jump-crypto-funding-225-million/
- Monad authoritative source file (no ecosystem fund named) — https://monad.xyz/llms.txt
- Monad cumulative-total conflicts — https://tracxn.com/d/companies/monadlabs ($248M) · droomdroom.com/fundraising/projects/monad ($431.5M, unverified) · https://icodrops.com/monad/
- BitGo IPO — techchannel.news/bitgo-prices-ipo-above-range-raises-212-8m-in-2026s-first-crypto-listing/
- Kulipa collapse — startupfortune.com/kulipa-collapse-took-down-120000-crypto-cards-overnight-and-only-one-architecture-choice-saved-users/
- Rain $250M Series C — news.crunchbase.com/fintech-ecommerce/rain-series-c-funding-valuation-crypto-stablecoin/ · https://www.rain.xyz/resources/rain-raises-250m-series-c-to-scale-stablecoin-powered-payments-infrastructure-for-global-enterprises
- Elliptic Series D (One Peak, Nasdaq Ventures, Deutsche Bank) · Slash Series C (Ribbit, $1.4B) · Yellow Card $40M (SC Ventures) · Augustus $180M (Tiger Global) · Duna €30M (CapitalG) · Persona $200M (Founders Fund + Ribbit) · Ondo→Oasis Pro · Tokeny→Apex Group · Figure IPO — gathered in the adjacent-category research pass; each is attributed inline in §2 and §3

---

*Compiled 2026-08-05. All figures as reported by the cited sources on or before that date. Items marked UNCONFIRMED were in progress, single-sourced, or contested at time of writing.*
