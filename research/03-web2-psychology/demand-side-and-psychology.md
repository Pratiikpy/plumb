# The Demand Side of RWA — What Real Users, Institutions and Allocators Actually Want

**Research date: 5 August 2026.** This is a data-gathering document. It contains no recommendations and
reaches no product conclusions. It records what the institutional literature forecasts, what buyers say
in surveys and interviews, how retail investors behave, where fraud and misrepresentation have actually
occurred, and how users behave on the non-crypto platforms that solve the same problems.

---

## How to read this document

**Verification convention, used throughout:**

| Tag | Meaning |
|---|---|
| **[PRIMARY]** | The actual report, filing, dashboard or press release was read. |
| **[SECONDARY]** | Figure comes from reputable press coverage because the primary is paywalled or unreachable. |
| **[UNVERIFIED]** | Could not be confirmed. **Never treat as fact.** Listed in Appendix B. |

**Source-quality warning.** RWA is unusually heavily polluted by AI-generated SEO content farms that
fabricate plausible-looking statistics. Domains encountered and **deliberately excluded** from this
document: `americatokenization.com`, `rwaradar.org`, `tokenisedetfs.com`, `angelinvestorsnetwork.com`,
`capitaltokenization.com`, `chainscorelabs.com`, `beigemedia.org`, `thedailyperspective.org`,
`tokenizedliving.com`, `elevenflo.com`, `crowdfundedwealth.com`, `altstreet.investments`, `bnvda.com`,
`asset.haus`, `sectokenization.com`, `arvatokens.com`. Several of these rank highly for exactly the
queries this brief requires. Any number sourced only to them has been dropped.

**Tooling limitation, disclosed.** The research session's web-search quota was exhausted by concurrent
work partway through, and the Firecrawl credential returned 401. Retrieval was completed via direct page
fetch and a Jina-Reader-over-DuckDuckGo fallback. A minority of targets (FT, The Block, some Reddit
threads, several paywalled PDFs) refused automated retrieval; each is flagged where it matters.

---

# EXECUTIVE SUMMARY OF FINDINGS

Fifteen findings that the rest of the document evidences. These are observations from the data, not
advice.

1. **The most-cited forecast in the sector is off by roughly 139x, four years before its target date.**
   BCG/ADDX (Sept 2022) published a year-by-year path with a **2026 waypoint of $5.2 trillion**. The
   actual figure on 5 Aug 2026 is **$37.38 billion** (rwa.xyz, ex-stablecoins).

2. **Roughly half the existing market has never moved.** Of 1,289 tokenized assets above $100k surveyed,
   **910 — worth $32.9 billion — showed zero weekly transfer activity.** BlackRock's BUIDL held
   **$2.42B across 109 wallets**; Circle's USYC **$2.96B across 44 wallets**.

3. **Regulators refuse to size the market at all.** FSB, IOSCO, BIS, IMF and OECD have each published on
   tokenization without publishing a forecast. The OECD's 2025 policy paper analyses *"the absence of a
   market for tokenised assets."*

4. **The blocker that matters has migrated from "regulation" to "demand."** Citi (June 2026): *"the
   primary constraint is not technology, but investor adoption."* JPMorgan (Aug 2025): the disappointing
   progress reflects *"a broader lack of perceived value among traditional investors."*

5. **Institutional interest is consolidating into cash-like assets and actively retreating from
   everything else.** In the Coinbase × EY-Parthenon survey (Jan 2026, N=351), year-on-year interest rose
   for tokenized money-market funds (+26pp to 50%), corporate bonds (+22pp to 49%) and government bonds
   (+19pp to 44%) — and **fell** for public equities (−22pp to 20%), commodities (−26pp to 18%) and
   **real estate (−22pp to 14%)**.

6. **Fractionalisation is the least compelling benefit institutions cite, and falling fast.**
   "Fractionalization / lower investment minimums" fell **22 points to 26%** in one year, ranking second
   from last. The top-ranked benefit is settlement speed (66%, +23pp).

7. **Tokenized treasuries did not succeed as an investment product. They succeeded as collateral.**
   BUIDL's largest holders are **Ondo Finance and Ethena Labs** — crypto-native protocols, not
   investors. Deribit's CEO: *"we are getting more of these traditional firms that don't necessarily
   hold a lot of crypto but hold a lot of dollars and don't want to miss out on yield."*

8. **The entire tokenized real-estate category is ~$143M against $16.17B of tokenized treasuries** —
   about a 113x gap. The largest single tokenized real-estate asset on rwa.xyz is **$68.6M**.

9. **The 2018–20 STO wave failed on the demand side, not the supply side.** Harbor's CEO, 2019:
   *"The overlap between investors demanding tokens and investors interested in security tokens was
   zero. People were buying tokens but they weren't buying it to invest, they were buying it to
   speculate."*

10. **The flagship tokenized real-estate deal of that wave was tokenizing a Ponzi scheme.** Harbor
    tokenized $100M of iCap Equity funds in Sept 2019. A bankruptcy court found in Oct 2024 that iCap
    had operated as a Ponzi scheme **from at least 2018** — raising ~$250M while generating **$1.4M** of
    legitimate real-estate revenue. The chain recorded fraudulent claims with perfect fidelity.

11. **Tokenization does not survive contact with local law.** Detroit sued RealT under ordinary housing
    and nuisance law; a judge ordered all tenant rent into escrow and barred RealT from collecting it.
    The token holders' entire income stream was switched off by a housing court that treated the token
    structure as **immaterial to liability**.

12. **Of ~22 RWA-specific incidents catalogued, 21 failed off-chain.** The sole chain-side failure is the
    Moonwell wrsETH oracle (4 Nov 2025, ~$3.7m bad debt). By value: hundreds of millions to low billions
    off-chain versus single-digit millions on-chain. *The ledger was correct in every case — it recorded
    a claim that was false before it was written down.*

12a. **The flagship tokenized fund states in its audited accounts that the token is not the record.**
    Franklin Templeton's N-CSR (FY ended 31 Mar 2026), Note 4: *"all Fund and shareholder records in the
    blockchain-integrated system are **under the full and complete control of the Fund's transfer
    agent**."* UNIDROIT Principle 4 commentary 4.8 puts it in law: *"A change in the recorded holding of
    a digital asset is **legally neutral** in relation to the other asset unless other law confers a
    legal effect on the link."*

12b. **A point-in-time attestation is not a safety signal.** Circle's Grant Thornton report signed
    2 March 2023 was accurate — and listed reserves at **Silvergate, SVB and Signature**, all three of
    which failed within eight to ten days.

13. **Consortium blockchains for real-world assets have a near-perfect failure record, and all cite the
    same cause.** we.trade (2022), TradeLens (2022), Marco Polo (2023), Contour (2023). Contour was
    processing **60–70 transactions per month** when it closed, backed by nine systemically important
    banks. Maersk: *"the need for full global industry collaboration has not been achieved."*

14. **Europe's dedicated regulatory on-ramp was used three times.** The EU DLT Pilot Regime authorised
    **CSD Prague, 21X AG and 360X AG** — total observed activity: six share issues worth **€11.9m**, one
    debt issue of **€401**, and one €500m debt issue.

15. **The Web2 comparators show the same pathology without any blockchain.** Linqto's investors discovered
    in bankruptcy that they had owned interests in Linqto-controlled SPVs, not shares. PeerStreet's
    "direct interest" notes were **reclassified from secured to unsecured**, and investors bore **~9.5%
    of unpaid principal in bankruptcy costs before any credit loss**, with one class projected to recover
    **0–90%**. The FCA capped retail at **10% of investable assets** in illiquid P2P credit in 2019.

16. **In 2026 the entire semi-liquid category hit its redemption limits at once.** >**$4.6bn trapped** in
    Q1; ~**$13bn** requested across a dozen-plus funds; **BCRED gated for the first time**; **Apollo ADS**
    saw 16.8% requested and paid 5%; **Starwood SREIT suspended redemptions outright on 29 Apr 2026**
    after a period of filling **3% of each request**. Sternlicht: *"**The issue we are addressing is not
    the real estate.**"*

17. **Where a real secondary bid appeared for gated assets, it cleared at a 22–25% discount — and in one
    case fewer than 1% of holders took it.** Saba and MacKenzie tendered for SREIT at 22–25% below NAV;
    Saba's parallel Blue Owl tender drew **<1%** of what was offered. Liquidity at a price nobody accepts
    is not liquidity.

18. **Satisfaction sorts by cohort age, not quality.** Trustpilot: 4.2–4.5 for platforms whose users have
    not yet tried to exit (Arrived, Masterworks, EquityZen); **1.4–1.9** for those whose users have
    (Groundfloor, Yieldstreet/Willow, Landa).

---

# PART 0 — GROUND TRUTH: THE MARKET AS OF 5 AUGUST 2026

Everything in Parts 1–5 is measured against this. **[PRIMARY]** — live dashboard fetched 5 Aug 2026.

## 0.1 Headline totals

| Metric | Value | Source |
|---|---|---|
| **Distributed Asset Value (RWAs ex-stablecoins)** | **$37.38B** (+1.47% / 30d) | rwa.xyz, 5 Aug 2026 |
| Represented Asset Value (broader, non-comparable) | $419.71B (+88.17% / 30d) | rwa.xyz |
| **Total stablecoin value** | **$295.85B** (+0.10% / 30d) | rwa.xyz |
| Total RWA asset holders | 1,588,665 (+52.53% / 30d) | rwa.xyz |
| Total stablecoin holders | 280.57M (+3.31% / 30d) | rwa.xyz |

**Stablecoins are ~7.9x larger than every other tokenized real-world asset combined.** The 30-day jump
in RWA holders is an artefact of the "bStocks" tokenized-equity launch on 30 July 2026, which registered
several dozen new assets in a single day.

**The trackers disagree by ~3.5x**, and the disagreement is definitional, not empirical:

| Source | Date | Figure | Scope |
|---|---|---|---|
| DefiLlama, cited by Citi Institute | Apr 2026 | **~$17B** | Narrower RWA category |
| **rwa.xyz** | **5 Aug 2026** | **$37.38B** | On-chain RWAs excluding stablecoins |
| Bernstein (Chhugani et al.), via The Block | 22 Jun 2026 | **>$51B**, +40% YTD | Broader; includes tokenized equities/commodities |
| BeInCrypto 1st-edition RWA report, via Forbes | 2 Jul 2026 | **$60B** across ~7,000 products | Broadest |

Anyone quoting "the RWA market is $X" without stating the tracker and its inclusion rules is quoting
noise. `$37B` is the best like-for-like number.

## 0.2 Composition — the shape of the market

**Tokenized US Treasury funds — $16.17B** (43% of all non-stablecoin RWA), 85 assets, **62,959 holders**,
7-day APY **3.28%** (falling: −3.38% w/w).

| Fund | Platform | AUM |
|---|---|---|
| Circle USYC | Circle | $3.007B |
| BlackRock BUIDL | Securitize | $2.675B |
| Ondo USDY | Ondo | $2.151B |
| iBENJI | Franklin Templeton | $1.741B |
| Janus Henderson JTRSY | Centrifuge | $882.0M |
| JPMorgan JLTXX | Kinexys | $797.0M |
| Invesco USTB | Superstate | $774.2M |
| WisdomTree WTGXX | WisdomTree | $764.9M |
| BENJI | Franklin Templeton | $720.8M |
| ChinaAMC CUMIU | Libeara | $550.8M |
| Ondo OUSG | Ondo | $451.0M |
| OpenEden TBILL | OpenEden | $255.6M |
| VanEck VBILL | Securitize | $191.8M |

Top four funds = **$9.57B of $16.17B (59%)**. Top three platforms (Circle $3.0B, Securitize $2.9B, Ondo
$2.6B) = **53%**.

**Average position size across the entire tokenized-treasury market: ~$257,000** ($16.17B / 62,959
holders). This is not a retail product.

**Other categories (largest asset in each):**

| Category | Largest assets | Notes |
|---|---|---|
| Commodities | XAUT $2.5B, PAXG $1.8B | Gold is ~97% of the category |
| Stablecoins | USDT $188.4B, USDC $71.6B, USDS $6.5B, DAI $4.6B, USDe $4.1B | |
| PE / VC | BCAP $960.7M, TTN-III $362.2M, HERA-I-E $342.2M | |
| Credit | JAAA $690.1M, TPT30 $500.0M, STAC $354.3M | |
| Non-US govt debt | EUTBL $898.5M | |
| Stocks | SECZ $170.5M, STRCx $133.5M, SPCXB $102.6M | bStocks launched 30 Jul 2026 |
| **Real estate** | **GRO $68.6M**, PAZ-1 $22.4M, PRPTY $20.0M, PFII $16.3M, PRO-100 $5.2M | **Top-10 ≈ $143M total** |

### The single most important ratio in this document

**Tokenized treasuries $16.17B vs. tokenized real estate ~$143M — a ratio of about 113 to 1.**

Both were tokenized with the same technology, in the same period, sold on the same promises. Part 3
examines why one worked and the other did not.

## 0.3 The liquidity finding

**[SECONDARY — Forbes, 2 July 2026]** "The Tokenized Asset Market Is $60 Billion. Most Of It Isn't
Moving." — https://www.forbes.com/sites/astanley/2026/07/02/the-tokenized-asset-market-is-60-billion-most-of-it-isnt-moving/

- Of **1,289** tokenized assets above $100,000 in value, **910 — worth $32.9 billion — showed zero
  weekly transfer activity.**
- **Top 62 assets hold 88% of total value.** Top five ≈ half the market.
- **Circle USYC: $2.96B across 44 wallets. BlackRock BUIDL: $2.42B across 109 wallets.**
- David Taylor, co-founder of EtherFuse, quoted: *"A $60 billion market that 97% of people can't touch,
  where half the assets never move, isn't a market yet. It's a waiting room."*

Applying the dormancy finding to the rwa.xyz base, the genuinely **transacting** tokenized RWA market is
plausibly **under $20 billion**, concentrated in a few dozen instruments held by low hundreds of wallets.

## 0.4 Asset-class performance, trailing 1 year (rwa.xyz, 5 Aug 2026)

| Asset class | 1M | 3M | 1Y |
|---|---|---|---|
| Private Equity | +13.41% | +19.25% | +72.19% |
| Venture Capital | −0.37% | +0.53% | +158.41% |
| Asset-Backed Credit | +0.55% | +0.58% | +1.35% |
| **Real Estate** | **+0.15%** | **+0.09%** | **+3.10%** |
| US Treasury Debt | −0.08% | +0.22% | +1.52% |
| Stocks | −7.94% | −14.19% | +18.86% |
| Commodities | −9.62% | −18.33% | +4.97% |
| Specialty Finance | +0.96% | −1.59% | **−24.78%** |
| Active Strategies | +0.43% | −1.64% | −10.14% |
| non-US Government Debt | +0.33% | +0.23% | −17.49% |

Note that **Specialty Finance −24.78%** and **non-US Government Debt −17.49%** over one year are the
categories where on-chain credit and non-USD duration sit. These are marked-down books, not growth.

---

# PART 1 — INSTITUTIONAL RESEARCH AND FORECASTS

Twenty-four institutions. For each: the forecast, the **methodology**, the **stated blockers**, and the
date. Revisions downward are treated as equal in importance to the bull case, per the brief.

## 1.1 The comparison table

| Source | Published | Forecast | Target year | Scope | Methodology |
|---|---|---|---|---|---|
| **BCG × ADDX** | 12 Sep 2022 | **$16.1trn** (best case $68trn) | 2030 | Excl. crypto assets | Top-down: WEF "10% of GDP" assumption |
| BCG × Aptos × Invesco | Oct 2024 | >$600bn (tokenized funds only) | 2030 | Fund AUM | Explicit ETF analogy |
| Ripple × BCG | 7 Apr 2025 | $9.4trn (2030) / $18.9trn (2033) | 2030/33 | **Incl. stablecoins & deposits** | "Tokenization cube" + demographics |
| **McKinsey** | 20 Jun 2024 | **~$2trn** (bear $1trn / bull $4trn) | 2030 | Excl. stablecoins, deposits, CBDCs | Adoption-curve analogy + flat 75% CAGR |
| Citi GPS | Mar 2023 | $4–5trn | 2030 | Tokenized financial assets | [UNVERIFIED] |
| **Citi GPS "Tokenization 2030"** | Jun 2026 | **$5.5trn** base (bear $2.7trn / bull $8.2trn) | 2030 | + stablecoins $1.9trn separately | **Full bottom-up TAM × penetration table** |
| Standard Chartered × Synpulse | 2024 | $30.1trn | 2034 | All tokenized assets | [UNVERIFIED] |
| **Deloitte** | 24 Apr 2025 | **$4trn** (real estate only) | 2035 | Real estate | TAM × in-house penetration assumptions |
| Deutsche Bank Research Institute | Nov 2025 | $1.5–2.0trn | 2030 | — | via Citi Fig. 4 |
| Roland Berger | Oct 2023 | $10trn | 2030 | — | via Citi Fig. 4 |
| ARK Invest (*Big Ideas 2026*) | Jan 2026 | $11trn | 2030 | — | via Citi Fig. 4 |
| Bernstein | Jan 2026 | $80bn | **end-2026** | Tokenized RWA mkt cap | The only falsifiable near-term number |
| PwC (AWM Report 2024) | 2024 | ~$40bn → ~$317bn | 2028 | Tokenized investment funds | [SECONDARY] |
| Bain × JPMorgan | n.d. | $400bn | — | **Revenue/AUM-flow opportunity, not market cap** | Routinely miscited |
| KPMG | Feb 2024 | **None** | — | Decision framework only | — |
| **FSB / IOSCO / BIS / IMF / OECD / S&P / Moody's** | 2024–26 | **None — all decline to forecast** | — | — | — |

## 1.2 BCG — three mutually inconsistent forecasts and an undeclared walk-back

### BCG × ADDX, *Relevance of on-chain asset tokenization in "crypto winter"* — 12 Sep 2022 [PRIMARY]

Authors: Sumit Kumar, Rajaram Suresh, Bernhard Kronfellner, Aaditya Kaul (BCG); Darius Liu (ADDX).
https://www.bcg.com/publications/2022/relevance-of-on-chain-asset-tokenization ·
PDF: https://addx.co/files/bcg_ADDX_report_Asset_tokenization_trillion_opportunity_by_2030_de2aaa41a4.pdf

**$16.1 trillion by 2030**, a 50x rise from $310bn in 2022, equal to **10% of global GDP**. Best case
$68trn. Crucially, the report publishes a **year-by-year path**, which lets it be marked to market:

| Year | Forecast (US$trn) | % of global GDP |
|---|---|---|
| 2022 | 0.31 | 0.4% |
| 2023 | 0.6 | 0.6% |
| 2024 | 1.5 | 1.3% |
| 2025 | 3.1 | 2.5% |
| **2026** | **5.2** | **4.0%** |
| 2027 | 7.6 | 5.5% |
| 2028 | 10.2 | 7.0% |
| 2029 | 13.0 | 8.5% |
| 2030 | 16.1 | 10.0% |

**METHODOLOGY — the weakest link in the entire literature.** The source line under Figure 1 reads
verbatim:

> **"Source: World Economic Forum – Global Agenda Council, BCG Analysis"**
> **"Note: The analysis does not include crypto assets"**

The headline is **not a bottom-up buildup**. It is anchored on a World Economic Forum Global Agenda
Council prediction that ~10% of global GDP would be stored on blockchain, applied to projected 2030
global GDP and decomposed across asset classes. The report's supporting evidence is five qualitative
"indications" (rising trading volume, stakeholder sentiment, regulator recognition, more asset classes,
more developers). **There is no adoption S-curve, no survey, and no penetration-rate model disclosed.**

**Stated blockers: remarkably few.** The report is promotional in tone; ADDX is a tokenization venue and
a commercially interested co-author. Sumit Kumar's framing is the key tell:

> "This report projects that **even using a conservative methodology**, asset tokenization would be a
> US$16.1 trillion business opportunity by 2030. In a best-case scenario, that estimate goes up to
> US$68 trillion."

**$16.1T was presented as the CONSERVATIVE case.**

**FORECAST vs ACTUAL: the 2026 waypoint was $5.2 trillion. The actual figure is $37.38 billion. The
forecast overshoots present reality by ~139x, four years before its target date.** Against the most
generous tracker ($60B), it still overshoots by ~87x.

### BCG × Aptos × Invesco, *Tokenized Funds: The Third Revolution in Asset Management Decoded* — Oct 2024 [PRIMARY]

https://web-assets.bcg.com/81/71/6ff0849641a58706581b5a77113f/tokenized-funds-the-third-revolution-in-asset-management-decoded.pdf

**>$600bn tokenized fund AUM by 2030**, from a base of "more than US$2 billion" in Oct 2024.

**METHODOLOGY — the cleanest disclosure in the corpus, and it is an analogy.** Verbatim, footnote 2:

> "**Exchange-traded funds (ETFs) reached about 1% of total fund AUM within 7 years of the launch of the
> first one in 1993. With features rivaling ETFs, tokenized funds could potentially reach 1% of total
> AUM by 2030, implying more than US$600 billion in AUM.**"

The entire forecast rests on the assumption that tokenized funds are as attractive relative to mutual
funds as ETFs were — asserted via a feature-comparison table, not demonstrated with demand evidence.

### Ripple × BCG, *Approaching the Tokenization Tipping Point* — 7 Apr 2025 [PRIMARY]

https://media-publications.bcg.com/Tokenized-Assets.pdf

**$0.6trn (2025) → $18.9trn by 2033**, 53% CAGR; conservative case $12.5trn; **2030 waypoint $9.4trn**.
Methodology: the "tokenization cube" — technology/infrastructure expansion plus *"demographic shifts and
wealth effects, specifically because younger generations are accumulating greater wealth and exhibit a
higher propensity to invest in tokenized assets."*

**Scope change, unflagged:** this number **includes stablecoins and tokenized deposits**; the 2022 BCG
number explicitly excluded crypto assets. China and Russia are excluded.

**Unusually candid blockers for a vendor-sponsored report:**

> "Yet many institutions remain hesitant to move beyond contained pilots — **not because of technical
> constraints, but because new models challenge existing revenue streams. Instead of collaborating to
> reshape the market, too many are focused on defending legacy business lines that may not survive the
> transition.**"

> "**While the tokenized asset technology has been proven to address problems inherent in current
> financial systems, it does not apply to all use cases.** … **However, tokenization may not be suitable
> for markets where traditional structures already provide sufficient efficiency.**"

### The walk-back that was never announced

BCG has published, for effectively the same phenomenon: **$16.1trn by 2030** (2022, excl. crypto,
"conservative"); **$0.6trn by 2030** for tokenized funds (2024); **$9.4trn by 2030** (2025, now
*including* stablecoins and deposits). Strip stablecoins out of the 2025 figure and the like-for-like
2030 number is roughly **$7.5trn — under half the 2022 headline.**

**No correction, erratum or acknowledgement was ever published.** Meanwhile the 2022 number continues to
circulate — including inside a 2025 **PwC × Nethermind** report which states "the market is projected to
reach $16.1 trillion by 2030." This is citation-laundering, and it is how the number stays alive.

## 1.3 McKinsey — the first to break ranks

*From ripples to waves: The transformational power of tokenizing assets* (retitled *Tokenized financial
assets: Moving from pilot to scale*), **20 June 2024**. Authors: Anutosh Banerjee, Julian Sevillano, Matt
Higginson, Donat Rigo, Garry Spanz. [PRIMARY]
https://www.mckinsey.com/industries/financial-services/our-insights/from-ripples-to-waves-the-transformational-power-of-tokenizing-assets

**~$2 trillion by 2030**; pessimistic ~$1trn, optimistic ~$4trn. Explicitly excludes stablecoins,
tokenized deposits and CBDCs *"to avoid double counting, as these are often used as the corresponding
cash legs."*

**THE EXPLICIT BREAK WITH THE BULLS — verbatim:**

> "…**but we are less optimistic than previously published estimates as we approach the middle of the
> decade.**"

> "**Despite this visible momentum, broad adoption of tokenization is still far away.**"

**METHODOLOGY — disclosed, and it is an analogy plus a flat CAGR:**

> "Consumer technologies… and financial innovations (such as credit cards and ETFs) typically exhibit
> their fastest growth (over 100 percent annually) in the first five years after inception… **Our market
> capitalization estimates for 2030 assume, on average, a compound annual growth of 75 percent across
> asset classes.**"

**THE "COLD START PROBLEM" — verbatim, and it is the sharpest demand-side framing in the corpus:**

> "**A cold start problem is a common challenge to adopting innovation, in which products and their
> users need to grow at a healthy pace but neither succeeds alone.** In the world of tokenized financial
> assets, **issuance is relatively easy and reproducible**, yet true scale can be achieved only when
> network effects are achieved: when users (typically, investors on the demand side) capture real value…
> **limited liquidity deters issuance due to inadequate transaction volume to establish a robust market;
> a fear of losing market share may cause first movers to incur additional expense by supporting
> parallel issuance on legacy technology; and despite considerable benefits, incumbents may experience
> inertia due to the disruption of established processes (and associated fees).**"

**The bond-market indictment — verbatim:**

> "**Barely a week goes by without the announcement of a new tokenized bond issuance. While there are
> billions of dollars of tokenized bonds outstanding today, benefits over traditional issuance are
> marginal, and secondary trading remains scarce.**"

**Which asset classes McKinsey expects to lead and lag** — this directly predicts the pattern observed in
Part 0 and confirmed by the 2026 EY survey in Part 2:

- **Fastest:** cash and deposits, bonds and ETNs, mutual funds and ETFs, loans and securitization, repo.
- **Second wave:** alternative funds.
- **Slowest: publicly traded and unlisted equities, real estate, precious metals** — citing *"marginal
  benefits, concerns over feasibility, complex compliance requirements or lack of incentive."*

**McKinsey's five signposts** (infrastructure, integration, enablers/on-chain cash, **demand**,
regulation), with the verbatim status check: *"While we have yet to see all these markers emerge…"* And:
*"**The history of blockchain applications is littered with casualties of such challenges.**"*

**FORECAST vs ACTUAL:** $2trn by 2030 against $37.38bn today requires ~54x growth in ~4.4 years, i.e.
~184% CAGR — versus the 75% CAGR McKinsey's own model assumed. **The most conservative major forecast in
the literature is still roughly an order of magnitude away from being on track.**

## 1.4 Citi — the only house to indict the sector's forecasting, and to reverse its thesis

### *Citi GPS: Money, Tokens and Games* — March 2023

Citi's own 2026 restatement: *"we estimated **$4-5 trillion of tokenized financial assets by 2030**."*
Methodology of the 2023 number: **[UNVERIFIED]**.

### *Citi GPS: Tokenization 2030 — Wall Street On-Chain* — June 2026 [PRIMARY, 55pp]

Authors: Prag Sharma, Ronak Shah, Savina Chahal, Ronit Ghose, Sophia Bantanidis, Kaiwan Master.
https://www.citigroup.com/rcs/citigpa/storage/public/Citi_Institute_GPS_Report_Tokenization_2030.pdf

**$5.5trn base case by 2030** (bear $2.7trn, bull $8.2trn); stablecoins $1.9trn separately.
**Citi's own adoption-stage score: 1.5 out of 10.**
Stated current market size: **"approximately $17 billion"** (DefiLlama, April 2026).

**THE INDICTMENT — verbatim:**

> "**Many early industry forecasts on the growth of tokenization markets, including some of the more
> bullish ones with target market size in the tens of trillions of dollars, have proven too aggressive.**
> Previous tokenization waves struggled to scale meaningfully due to a variety of factors. Regulatory
> uncertainty constrained implementation and enforceability, secondary market liquidity was limited,
> infrastructure was fragmented, and critically, **there was no regulated on-chain cash.**"

**THE THESIS REVERSAL — Citi changed the mix, not the total:**

> "**We still believe our overall forecast for 2030 is in the right ballpark, but we now expect a
> different mix of tokenized assets.** We expect greater contribution from public market securities and
> highly liquid collateral instruments… **In contrast, private market tokenization remains early stage
> and is likely to scale more gradually.**"

In 2023 the story was private markets (~$4trn of the total). In 2026, private credit + private equity +
real-estate funds together are only **$0.4trn of the $5.5trn base case — an ~90% cut to the
private-markets thesis**, replaced by tokenized US equities and Treasuries.

**METHODOLOGY — full bottom-up TAM × penetration table (Figure 5), reproduced exactly:**

| Asset class | 2030 TAM | Bear % / $ | Base % / $ | Bull % / $ |
|---|---|---|---|---|
| **Public fixed income** | $168trn | 0.4% / $0.7trn | 0.9% / $1.4trn | 1.3% / $2.2trn |
| — U.S. T-bills | $8trn | 5.0% / $0.4trn | **10.0% / $0.8trn** | 15.0% / $1.3trn |
| — MMFs | $12trn | 2.5% / $0.3trn | **5.0% / $0.6trn** | 7.5% / $0.9trn |
| **Public equities** | $191trn | 1.0% / $1.8trn | 1.9% / $3.6trn | 2.9% / $5.4trn |
| — U.S. | $86trn | 1.5% / $1.3trn | **3.0% / $2.6trn** | 4.5% / $3.9trn |
| — Rest of World | $105trn | 0.5% / $0.5trn | **1.0% / $1.0trn** | 1.5% / $1.6trn |
| **Private credit** | $5trn | 1.1% / $0.1trn | 2.2% / $0.1trn | 3.3% / $0.2trn |
| **Private equity** | $12trn | 0.4% / $0.1trn | 0.8% / $0.1trn | 1.3% / $0.2trn |
| **Real estate funds** | $17trn | 0.5% / $0.1trn | 1.1% / $0.2trn | 1.7% / $0.3trn |
| **TOTAL** | **$392trn** | **$2.7trn** | **$5.5trn** | **$8.2trn** |

The whole edifice rests on penetration rates of **1–10%**. Citi is explicitly *not* forecasting mass
migration.

The demand-side derivation for equities (endnote 2, verbatim): *"30% of the total US Public Equities
Market is retail and we assume 10% of this retail market to be tokenized by 2030, leading to a figure of
$2.6 trillion."*

**Citi on real estate:** *"approximately $200 billion of tokenized real estate exposure globally by 2030,
equivalent to roughly 1% of the projected $17 trillion real estate fund market. **Current tokenized real
estate markets remain relatively small, at approximately $165 million globally.**"* (Source: RWA.xyz.)
**This directly contradicts Deloitte — see §1.5.**

**Citi's blocker list — the best-organised in the literature:**

1. **Lack of native issuance and end-to-end lifecycle support** — the chicken-and-egg problem of issuing
   native digital assets; incomplete infrastructure for corporate actions, redemption, maturity.
2. **Absence of an on-chain settlement asset** — *"final settlement often had to revert to traditional,
   off-chain payment rails, creating friction and negating the benefits."*
3. **Regulatory uncertainty** — ambiguity over legal status, disclosure, participant responsibilities.
4. **Insufficient secondary-market liquidity** — *"fragmented and operated primarily Over-the-Counter…
   This environment provides insufficient incentives for market makers to provide continuous liquidity,
   as there is no central limit order book."*
5. **High entry barriers** — *"administrative and compliance costs can still make servicing a large
   number of very small investors uneconomical."* (A direct strike against the fractionalisation thesis.)
6. **Cross-chain fragmentation** — *"**As of May 2025, financial services entities had adopted at least
   72 different distributed or programmable ledgers.** These 'digital islands' are not inherently
   interoperable."* (Source: WEF, May 2025.)

**Citi's risk section names *"unclear ownership rights"* explicitly:** *"Tokenization can separate
economic exposure from legal ownership, where **holding a token does not necessarily confer enforceable
rights to the underlying asset**."*

**THE TWO MOST IMPORTANT SENTENCES IN THE ENTIRE CORPUS — verbatim:**

> "**While tokenization and fractionalization may improve market accessibility and support secondary
> market development over time, they do not fundamentally guarantee liquidity or create market makers,
> active trading demand, or deep secondary markets.**"

> "**Early efforts have often focused on what is easy to issue rather than what naturally trades,
> reflecting technological feasibility more than market demand. If the underlying asset lacks liquidity,
> depth of buyers, or active turnover, tokenization alone does not change those fundamentals.**"

And: *"tokenization is not a magic wand — the underlying asset class must be in demand."*

**Practitioner quotes captured inside the Citi report:**

- **Blue Macellari, Head of Digital Asset Strategy, T. Rowe Price:** the three historical obstacles are
  retrofitting legacy infrastructure, lack of interoperability standards, and *"a distribution gap, with
  tokenized products yet to reach mainstream, non-crypto native clients."* And: *"**Near-term adoption is
  unlikely to be driven by client demand.** Instead, it will be driven by cost pressure across
  intermediaries and distribution platforms."*
- **Securitize (Suzy Singh, Deputy COO; Giang Bui, Head of Issuer Growth):** *"**Tokenization itself is
  the easy part; the technology is already proven.** The real question is what happens once the asset is
  on-chain… A token needs to be usable, not just held."* And: *"**Liquidity is the primary challenge…
  tokenization does not change the underlying liquidity profile of an asset… Tokenization can broaden
  access and potentially expand the investor base, but it cannot manufacture liquidity.**"*
- **Peter Bain, CMO, Blockstream:** *"Tokenization is very early on the adoption curve… one or two on a
  scale of ten."*
- **Chris Rayner-Cook, CIO, Brevan Howard Digital**, on the #1 bottleneck: *"a **universal digital
  identity standard**… There is a bit of chicken and egg dynamic. Institutions won't move on-chain
  without robust identity infrastructure, but that infrastructure is unlikely to be built to
  institutional standards without demand."*
- **Citi on wealth clients:** *"**Clients are not actively demanding tokenized equities or 24x7 markets**
  and continue to operate within familiar advisory-led models."*
- **Citi's summary judgement:** *"**We believe the primary constraint is not technology, but investor
  adoption.**"*

## 1.5 Deloitte — the real-estate forecast, and two checkable errors

*Tokenized real estate*, **Deloitte Center for Financial Services**, **24 April 2025**. [PRIMARY]
https://www.deloitte.com/us/en/insights/industry/financial-services/financial-services-industry-predictions/2025/tokenized-real-estate.html

> *"…**US$4 trillion of real estate will be tokenized by 2035, increasing from less than US$0.3 trillion
> in 2024, with a CAGR of 27%**."*

Sub-segments: tokenized private real-estate funds **$1trn** (8.5% penetration); loans and securitizations
**$2.39trn** (0.55%); undeveloped land and under-construction projects **$50bn** (0.80%).

**⚠ ERROR 1 — ARITHMETIC.** The three named components sum to **$3.44 trillion**, not $4 trillion. The
article calls these "three underlying components" yet leaves **~$560 billion (14% of the headline)
unaccounted for.**

**⚠ ERROR 2 — THE BASE YEAR.** Deloitte's 2024 starting point is *"less than US$0.3 trillion"* of
tokenized real estate. **Citi, using RWA.xyz, puts current tokenized real estate at "approximately $165
million globally."** That is a discrepancy of roughly **1,800x on the base year, not the forecast.**
Deloitte's ~$300bn is presumably counting something else entirely (plausibly all fund-wrapped real
estate rather than on-chain tokens), but the article does not define it. **Any use of the Deloitte $4T
number must carry this caveat.**

**Methodology, verbatim:** *"a **meta-analysis of several total global real estate market size
forecasts**… We then **applied potential for tokenization penetration rates to each subsegment based on
Deloitte's Center for Financial Services assumptions**."* Bottom-up TAM × penetration — the same shape as
Citi's, but with no stated empirical anchor for the penetration assumptions.

**Stated blockers:** blockchain-selection trade-offs; custody (*"requires a significant amount of
technical blockchain engineering experience to do well"*); **taxation and accounting** (*"can have
unexpected differences to how their nontokenized equivalents are handled"*); ownership structure;
cybersecurity.

## 1.6 JPMorgan — the most useful scepticism in the sell-side literature

**Nikolaos Panigirtzoglou** and team, note dated **6 August 2025**. [PRIMARY for the coverage; the note
itself is client-only]
https://www.coindesk.com/markets/2025/08/07/decentralized-finance-and-tokenization-growth-still-disappoints-jpmorgan

> "The growth of decentralized finance (DeFi) and asset tokenization **continues to underwhelm**."

> "While the sector has seen some traction, with **$25 billion in tokenized assets, $8 billion in
> tokenized bonds**, and growing adoption in money market funds, **most initiatives remain small,
> illiquid, or experimental**… Prominent efforts like BlackRock's BUIDL and Broadridge's Distributed
> Ledger Repo (DLR) platform offer efficiency gains, **but lack scale.**"

> "In private markets, tokenization is **heavily concentrated among a few players and lacks meaningful
> secondary market activity.**"

**The Block's summary of the same note contains the crux:** the disappointing progress reflects *"**not
only regulatory barriers, but also a broader lack of perceived value among traditional investors.**"*

**This is rare in the literature: JPM is saying the problem is not just rules — it is that traditional
investors do not perceive the value.**

**One genuine at-scale exception, and it is not an investable RWA.** McKinsey notes that Broadridge,
Goldman Sachs and J.P. Morgan *"currently transact trillions of dollars of repo volume per month"* on
blockchain rails. **The only tokenization use case operating at real scale is intraday repo collateral —
an operational treasury function, not an investment product.**

## 1.7 The ratings agencies — no forecasts, and one actual downgrade

**Moody's [SECONDARY]** — 15 Jan 2024: adoption of tokenized funds rising, **but technology providers
have a "limited track record," contributing to increased risk.** 9 Apr 2025: tokenized money-market funds
grew ~350% in a year to **$5.2bn**; stated risks are the credit risk of the underlying assets (*the token
wrapper adds risk but not credit quality — the rating is on the underlying*), permissionless-chain risk,
**lack of track record of the tokenization startups and/or asset managers**, and regulatory issues.

**The concrete finding: of three tokenized money market funds Moody's analysed, one had already been
downgraded** — a fund that "lacks a strong link to a traditional financial institution," with the
downgrade apparently related to "one of its co-founders departing under a cloud." The fund is not named
in accessible coverage — **[UNVERIFIED]**.

**This is the only instance in the corpus of a ratings agency taking a negative rating action on a
tokenized product, and it was triggered by an operator-governance event, not a technology failure.**

**S&P Global [PRIMARY for practice pages]** — publishes **no** tokenized-market-size forecast. Its work is
risk-framework and ratings-methodology oriented. **Both of the two largest ratings agencies decline to
forecast the market that the consultancies size in the trillions.**

## 1.8 The official sector — nobody will put a number on it

| Body | Document | Date | Forecast | Key finding |
|---|---|---|---|---|
| **BIS** | Annual Economic Report 2025, Ch. III | 24 Jun 2025 | None | Stablecoins *"fall short on the three key tests for money"* |
| **BIS/IIF** | Project Agorá prototype report | 27 May 2026 | None | Real-value testing settled **~CHF 800,000** |
| **BIS** | *Finternet* (WP 1178, Carstens & Nilekani) | Apr 2024 | None | Vision paper |
| **BIS/CPMI** | Tokenisation report to the G20 | Oct 2024 | None | Body [UNVERIFIED] |
| **IMF** | *Tokenized Finance* (IMF Notes 26/01) | Apr 2026 | None | Surveillance-gap warning |
| **IOSCO** | *Tokenization of Financial Assets* (FR/17/2025) | 11 Nov 2025 | None | *"activity remains concentrated in a small number of uses"* |
| **FSB** | *Financial Stability Implications of Tokenisation* | 22 Oct 2024 | None | *"does not currently pose a material risk… mostly due to its small scale"* |
| **OECD** | Business & Finance Policy Paper No. 75 | 2025 | None | *"the absence of a market for tokenised assets"* |

**BIS — the three tests for sound money**, the framework everything else gets judged against:
**singleness** (accepted at par, *"with no questions asked"*, without due diligence), **elasticity**
(provided flexibly to prevent gridlock), **integrity** (safeguards against financial crime).

BIS's verdict: stablecoins **"fall short on the three key tests for money"** and therefore **"cannot be
the mainstay of the future monetary system."** On singleness, they are *"akin to digital bearer
instruments"* that can *"trade at a discount or premium."* On elasticity, they require *"a strict
cash-in-advance setup."*

**The structural point BIS makes, which most consultancy reports blur: tokenization works when anchored
in central bank money and the existing legal/institutional trust framework. The ledger is not the source
of trust; the issuer and the law are.**

**Project Agorá — the scale check.** After two years, the largest BIS Innovation Hub experiment ever —
JPMorgan, Citi, UBS and 25 other institutions with five central banks — completed real-value testing
settling **~CHF 800,000**. [SECONDARY, 30 Jul 2026] The ECB's framing is carefully defensive: the project
*"confirmed that the safety and integrity of wholesale cross-border payments **can be preserved** within
a tokenised ecosystem"* — the win claimed is preservation of safety, not a step-change in economics.

**FSB — the headline judgement, verbatim:**

> "**Notwithstanding these vulnerabilities, the use of tokenisation in the financial sector does not
> currently pose a material risk to financial stability, mostly due to its small scale.**"
> "**As a result, tokenisation projects have not scaled significantly.**"

Its five vulnerability categories: *"liquidity and maturity mismatch; leverage; asset price and quality;
interconnectedness; and operational fragilities."*

**OECD — the bluntest official-sector statement in the corpus, verbatim from the abstract:**

> "…despite growing enthusiasm by market participants… **adoption of tokenisation remains scarce. This
> report analyses possible reasons for the absence of a market for tokenised [assets]…**"

**An OECD policy paper, in 2025, describing tokenization as a market that does not exist.** That framing
is the sharpest available counterpoint to the trillion-dollar forecasts.

**IMF** — *"tokenization constitutes a structural shift in financial architecture rather than a marginal
efficiency improvement"*, but with a surveillance warning: *"**Existing indicators may not capture the
dynamics of automated margining, continuous settlement, lack of interoperability, fragmentation of the
liquidity pools, or algorithmic feedback loops.**"*

**IOSCO** — governing principle *"same risks, same outcomes."* Findings: *"activity remains concentrated
in a small number of uses and jurisdictions, with efficiency and transparency benefits not yet realised
at scale… fragmentation across platforms, lack of interoperability, and the absence of widely used
on-chain settlement assets… risks are largely consistent with traditional markets, but arise in new
forms, particularly around legal certainty, operational resilience, and investor protection."*

## 1.9 Europe's regulatory on-ramp was used three times

[PRIMARY] ESMA report on the functioning and review of the DLT Pilot Regime, **25 June 2025**
(ESMA75-117376770-460).
https://www.esma.europa.eu/press-news/esma-news/esma-suggests-amendments-dlt-pilot-regime-make-it-permanent

Three infrastructures were authorised in the regime's life:

| Entity | Authorised | Observed activity |
|---|---|---|
| CSD Prague | 11 Oct 2024 | Six DLT share issues worth **€11.9 million**; one debt issue of **€401** |
| 21X AG | 3 Dec 2024 | One debt securities issue of **€500 million** |
| 360X AG | 29 Apr 2025 | — |

ESMA describes *"minimal live trading activity"* overall. Its explanations: *"Neither CSD Prague nor 21X
AG currently offer live connectivity with traditional central securities depositories, central
counterparties, or real-time gross settlement systems,"* and the lack of access to central bank money
forces reliance on credit or e-money institutions, **increasing counterparty and liquidity risk for
participants.**

Citi's characterisation, via ADAN (21 Apr 2026): *"while the EU DLT pilot regime represents an important
step towards regulatory clarity, **its limited scope and design are limiting its effectiveness for
scaling tokenized capital markets**."*

**This is the cleanest available natural experiment. Europe removed the regulatory blocker, purpose-built
an exemptive regime for exactly this activity, and three firms used it. If regulation alone were the
binding constraint, the pilot regime would have been oversubscribed.**

## 1.10 Forecast vs actual — the gap quantified

Baseline: **$37.38B** (rwa.xyz ex-stablecoins, 5 Aug 2026). Stablecoins ~$296B where included.

| Forecast | Made | Target | Year | 2026 waypoint | Gap to actual |
|---|---|---|---|---|---|
| **BCG × ADDX** | Sep 2022 | $16.1trn | 2030 | **$5.2trn** | **~139x below the 2026 waypoint** |
| BCG × ADDX best case | Sep 2022 | $68trn | 2030 | — | — |
| Ripple × BCG (incl. stablecoins) | Apr 2025 | $9.4trn / $18.9trn | 2030/33 | — | ~28x below 2030 target |
| **McKinsey** base | Jun 2024 | ~$2trn | 2030 | — | **~54x; needs ~184% CAGR vs its own 75% assumption** |
| McKinsey pessimistic | Jun 2024 | ~$1trn | 2030 | — | ~27x |
| Citi GPS | Mar 2023 | $4–5trn | 2030 | — | ~110x |
| Citi GPS revised | Jun 2026 | $5.5trn base / $2.7trn bear | 2030 | states market = $17bn | ~147x / ~72x |
| Standard Chartered × Synpulse | 2024 | $30.1trn | 2034 | — | ~805x |
| **Deloitte** (real estate) | Apr 2025 | $4trn | 2035 | — | **~24,000x vs Citi's ~$165M tokenized-RE figure** |
| Bernstein | Jan 2026 | $80bn | end-2026 | — | ~1.6x on Bernstein's own basis — the only near-plausible forecast |

### The headline gap statement

**The most-cited number in the sector — BCG's $16.1 trillion by 2030 — implied $5.2 trillion of tokenized
assets by 2026. The actual figure is $37 billion. The forecast is off by roughly 139x, four years before
its target date.** And roughly half of that actual value has never moved. On the economically meaningful
measure (transacting value, plausibly under $20bn), the gap is **~800x**.

## 1.11 The recurring blockers, ranked by frequency across the 24 sources

| # | Blocker | Count | Named by |
|---|---|---|---|
| 1 | **Regulatory / legal uncertainty; legal certainty of title & enforceability** | **~16** | BCG(×3), McKinsey, Citi(×2), Deloitte, EY, PwC, KPMG, JPM, IOSCO, FSB, IMF, OECD, ECB, BoE/FCA, MAS |
| 2 | **No secondary-market liquidity; tokenization cannot manufacture liquidity** | **~12** | McKinsey, Citi, JPM, Moody's, IOSCO, FSB, OECD, Securitize, Ripple/BCG, ESMA |
| 3 | **Fragmentation / lack of interoperability / competing standards** | **~12** | Citi (72 ledgers), McKinsey, Ripple/BCG, WEF, IOSCO, IMF, FSB, OECD, BoE, Euroclear, PwC, Deloitte |
| 4 | **Absence of a regulated on-chain settlement asset (cash leg)** | **~9** | Citi(×2), McKinsey, BIS, ECB, IOSCO, Ripple/BCG, MAS |
| 5 | **Operational / smart-contract / oracle / bridge risk** | **~8** | Moody's, S&P, FSB, IOSCO, IMF, Citi, Deloitte, BIS |
| 6 | **Legacy integration cost; hybrid parallel-run complexity** | **~7** | McKinsey, Citi, T. Rowe Price, Deloitte, Bain, IOSCO, BoE |
| 7 | **Distribution gap / absence of genuine end-investor demand** | **~7** | Citi, T. Rowe Price, JPM, McKinsey, Securitize, EY, OECD |
| 8 | **Cold start / chicken-and-egg / no network effects** | **~6** | McKinsey, Citi(×2), Brevan Howard, Ripple/BCG, OECD |
| 9 | **Digital identity, KYC/AML, privacy on public chains** | **~5** | Citi/Brevan Howard, IOSCO, McKinsey, BIS, MAS |
| 10 | **Incumbent disincentives — tokenization cannibalises existing fee pools** | **~4** | Ripple/BCG (explicit), McKinsey, Citi, JPM |
| 11 | **New concentration / systemic risk from control points** | **~4** | Citi, FSB, IMF, BIS |
| 12 | **Custody immaturity, tax & accounting treatment** | **~3** | Deloitte, Moody's, EY |

**Top three unambiguously: regulation, liquidity, fragmentation. But the most significant finding is #7 —
the demand blocker. It is the one that migrated from absent in the 2022 reports to central in the
2025–26 reports, and it is the one that no amount of regulatory clarity fixes.**

## 1.12 Revisions down and walk-backs

1. **McKinsey explicitly broke ranks (June 2024)** — *"we are less optimistic than previously published
   estimates"*. $2trn vs BCG's $16.1trn for the same year: an **87.5% reduction** against the sector's
   anchor number.
2. **Citi called the entire cohort wrong (June 2026)** — *"…have proven too aggressive."* Citi did not
   cut its headline; it cut its **thesis**, reducing the private-markets component by ~90%.
3. **BCG's undeclared walk-back** — $16.1trn (2022, excl. crypto) → ~$7.5trn like-for-like (2025). **No
   correction, erratum or acknowledgement was ever published.**
4. **Deloitte's base-year problem** — a ~1,800x discrepancy in the base year, plus a $560bn arithmetic
   gap in the headline.
5. **Official-sector bodies never forecast at all — and that is the story.** The gap between what
   consultancies forecast and what regulators are willing to put their name to is the cleanest signal in
   the corpus.

---

# PART 2 — WHAT BUYERS ACTUALLY SAY THEY WANT

The single best dataset here is the **Coinbase × EY-Parthenon Institutional Investor Digital Assets
Survey**, because it is annual, has a stable methodology, and reports year-on-year deltas — which is what
reveals the direction of travel rather than the level of enthusiasm.

## 2.1 The primary survey — Coinbase × EY-Parthenon, January 2026 [PRIMARY, full PDF extracted]

**Methodology (stated in the deck):**

- **Fieldwork: 13–30 January 2026.** Prior wave: 13–24 January 2025.
- **N = 351** institutional investors globally with influence over allocation decisions (2025: N = 352).
- **96% of respondents at firms with >$1B AUM.** AUM split: 4% <$1B, 54% $1–50B, 31% $51–500B, 4%
  $501B–$1T, 7% >$1T.
- **Geography:** 60% US, 20% UK/EU, 20% APAC/LatAm/Africa.
- **Firm types:** 30% asset manager, 23% hedge fund, 20% private bank or VC fund, 17% asset owner, 10%
  family office.
- Respondents are currently invested, previously invested, or planning to invest within 12 months.

PDF: https://ctf-images-01.coinbasecdn.net/k3n74unfin40/1VXexCsHWsStj4GyXXHy1V/8104e825cab674204f34e6a2d4177657/2026_Institutional_Investor_Survey_Coinbase_E_Y.pdf ·
https://www.ey.com/en_us/financial-services/institutional-digital-assets-survey

### Headline tokenization findings

- **63% are "very interested" in investing in tokenized assets** (57% in 2025). 70% of US respondents vs
  53% rest-of-world. **97% are at least "slightly" interested or want to learn more.**
- **11% are already invested** in tokenized assets; a further **62% plan to invest by 2027**.
- **61% expect tokenization to have a significant impact** on trading, clearing and settlement over the
  next 3–5 years.
- **Asset-manager interest in tokenizing their own assets rose from 40% to 64%** year on year.
- 78% see market structure as the area most in need of regulatory clarity.

### WHY they say they want tokenized assets — ranked, with YoY deltas [n=340, select top 3]

| Rank | Reason | 2026 | YoY change |
|---|---|---|---|
| 1 | **Faster trading / near-instant settlement** | **66%** | **+23pp** |
| 2 | Portfolio diversification | 49% | — |
| 3 | Enhanced portfolio construction | 49% | −16pp |
| 4 | Greater liquidity | 44% | — |
| 5 | Access to new asset types | 41% | — |
| 6 | **Fractionalization / lower investment minimums** | **26%** | **−22pp** |
| 7 | Reduction in fees / lower transaction costs | 26% | — |

**Two findings here matter more than the headline.**

**(a) The value proposition has collapsed to one thing: settlement speed.** It is the only reason that
grew, and it grew 23 points. This is an *operational treasury* benefit, not an investment benefit.

**(b) Fractionalisation — the entire retail-democratisation thesis — fell 22 points in one year to 26%,
ranking second from last.** Institutions are explicitly de-prioritising the benefit that most consumer
RWA pitches lead with. This is corroborated on the sell side by Citi's own observation that
*"administrative and compliance costs can still make servicing a large number of very small investors
uneconomical."*

### WHICH asset classes they want tokenized — ranked, with YoY deltas [n=340, select top 3]

| Rank | Asset class | 2026 | YoY change |
|---|---|---|---|
| 1 | **Tokenized money market funds** | **50%** | **+26pp** |
| 2 | **Tokenized corporate bonds** | **49%** | **+22pp** |
| 3 | **Tokenized government bonds** | **44%** | **+19pp** |
| 4 | Tokenized alternative funds | 40% | — |
| 5 | Tokenized public funds | 36% | — |
| 6 | **Tokenized public equities** | **20%** | **−22pp** |
| 7 | **Tokenized commodities** | **18%** | **−26pp** |
| 8 | Tokenized private shares | 15% | — |
| 9 | **Tokenized real estate** | **14%** | **−22pp** |
| 10 | Tokenized cash | 12% | — |

**This is the most important single table in the demand-side literature.** In one year, institutional
interest rotated hard *into* cash-equivalents and fixed income and *out of* every "hard" or idiosyncratic
asset. Real estate — the asset class that dominates consumer-facing tokenization pitches and carries
Deloitte's $4trn forecast — sits **ninth of ten at 14%, down 22 points.**

Supplementary: asset owners are markedly more interested in tokenized MMFs and corporate bonds than
other segments (63% and 66% vs 48% and 46%). Respondents interested in tokenized alternative funds are
"mostly seeking out infrastructure (e.g., energy, facilities), private equity, and private debt."
**69% report strong or moderate interest in using tokenization to access pre-IPO companies**, though only
**37% of asset managers** report *strong* interest vs an 8% average among other firm types.

### The blockers they name [n=349, select up to 3] — ranked as published

1. **Uncertain regulatory environment** (the largest hurdle in 2025 at **73%**; EY's own write-up puts the
   2026 figure at **67%** as "the most significant barrier to investing in tokenized assets")
2. **Integration challenges**
3. **Lack of established liquidity / secondary market liquidity**
4. **Lack of trusted service providers in the market**
5. **Lack of established marketplaces** — **20%, down from 45%**
6. **Lack of interoperability with existing custodians and transfer-agent systems**
7. Lack of interoperability of blockchains
8. Lack of privacy associated with blockchain
9. Up-front investment required to hold tokenized assets
10. Unproven technology
11. **Lack of internal education about blockchain and tokenization — 9%, down from 41%**
12. None — we don't foresee any hurdles

> **Note on precision:** the bar values for ranks 2–4 and 6–10 are rendered as chart graphics in the PDF
> and were not machine-extractable. The *ordering* above is exactly as published; only the five
> percentages shown in bold/quoted are verified numerically. Marked **[PARTIAL]**.

**The movement in this list is the story.** Two blockers essentially solved themselves between 2025 and
2026 — "lack of established marketplaces" (45%→20%) and "lack of internal education" (41%→9%).
Institutions now understand tokenization and can find venues. **Regulatory uncertainty, integration and
liquidity did not move.** The blockers that fell were the ones about *awareness*; the ones that remain
are about *plumbing, law and whether anyone is on the other side of the trade*.

Related: the greatest self-reported gaps in readiness are **#1 understanding of regulatory frameworks
(68%)**, **#2 practical training on custody and settlement (58%)**, **#3 integrating blockchain concepts
into traditional portfolio and risk frameworks (49%)**.

### What they actually use today — stablecoins, and the use cases are operational

**86% already use or are interested in stablecoins.** Ranked interest by use case [n≈282]:

| Use case | Interest |
|---|---|
| **T+0 securities settlement** | **88%** |
| Internal cash management and money movement | 85% |
| 24/7 trading | 85% |
| Transactional convenience when trading other digital assets | 79% |
| **Collateral management** | **77%** |
| Trading out of risk-on assets in the crypto ecosystem | 62% |
| Brokerage account funding | 59% |
| Foreign exchange | 54% |

Effect on risk/treasury frameworks: increased focus on counterparty and custody risk (60%); new liquidity
management or intraday funding considerations (56%); integration of 24/7 or cross-asset settlement (49%);
**enabled reduction in settlement-related capital or margin requirements (25%)**; too early to assess
(18%); no significant impact (8%).

**Every top-ranked use is a treasury or settlement function.** None is "I want exposure to this asset."

### Context findings

73% plan to increase digital-asset allocations in 2026 (smaller firms most bullish: 77% for $1–50B AUM vs
64% for $501B–$1T). 74% expect crypto prices to rise. **66% get exposure via spot ETFs/ETPs and 81%
prefer spot exposure through a registered vehicle.** Custodian selection: regulatory compliance cited by
**66% vs 25% in 2025**; security/key-signing protocols **66% vs 8% in 2025**. 49% say recent volatility
strengthened their emphasis on risk management, liquidity and position sizing.

Drivers of increased allocation [n=257]: greater regulatory clarity 65%; expanded availability in
regulated vehicles 51%; improved institutional-grade infrastructure 46%; improved risk-adjusted returns
26%; increased client/beneficiary demand **24%**; stronger diversification 20%; strategic alignment 18%;
**increased adoption of blockchain-based utility (stablecoins, tokenized assets) 16%**.

**Client demand ranks fifth at 24%; blockchain utility ranks last at 16%.** Institutions are being pulled
in by regulation and wrappers, not by end-client demand for the technology.

### The intent-versus-capital gap

Stated interest in allocating to tokenized assets: **57% (2025) → 63% (2026)**. Asset-manager interest in
tokenizing: **40% → 64%**. Over broadly the same window, actual on-chain RWA value grew from roughly
$19B to $37B — and roughly half of that has never moved.

**Stated intent runs far ahead of committed capital, and the survey's own top-cited barrier has been the
same one every year.** This is the central pattern of Part 2: sentiment is not the constraint.

## 2.2 Citi Securities Services Evolution 2025 — the post-trade view [PRIMARY]

**Published 2 September 2025.** **537 industry leaders** — the largest participation to date — spanning
financial market infrastructures, custodians, banks, broker-dealers, asset managers and institutional
investors, plus qualitative input from **13 FMIs**.
https://www.citigroup.com/global/insights/securities-services-evolution-2025 ·
https://www.citibank.com/icg/docs/securities-services/Citi-Securities-Services-Evolution-2025.pdf

- **"10% of market turnover is expected to be conducted using digital assets and tokenized securities by
  2030."**
- **63% of institutions expect to be operating using multiple blockchains by 2030**, with custodians seen
  as essential for cross-chain connectivity.
- **Bank-issued stablecoins identified as the primary enabler.** Named applications: **collateral
  efficiency, fund tokenization, private market securities.**
- Required enablers named: improved internal operational processes; harmonisation of industry and
  regulatory standards; upgrading or re-platforming legacy technology; extending operating deadlines and
  hours for settlement infrastructure.
- Grounding datapoint: **48% of respondents are still optimising internal processes for North American
  T+1 settlement** — i.e. a large share of the industry has not finished absorbing a *conventional*
  settlement-cycle change, let alone a ledger migration.

In the prior year's edition, when asked which digital asset class would see fastest growth by 2030,
*"tokenized private / alternative assets and cryptocurrencies made up almost 60% of the responses."*
**By the 2026 Citi GPS report, the private-markets thesis had been cut ~90%** (see §1.4). The
buy-side/post-trade consensus moved in the same direction as the sell-side forecast, in the same window.

## 2.3 Other buyer-side evidence

- **State Street [SECONDARY, 9 Oct 2025]** — 60% of institutional investors plan to increase digital-asset
  allocations within a year; tokenized private markets seen as the first major wave.
  https://www.coindesk.com/business/2025/10/09/institutional-investors-expect-tokenization-to-double-digital-asset-exposure-by-2028-state-street-says
- **EY-Parthenon, September 2023 [SECONDARY]** — *"57% of the institutional investors indicated an
  interest in investing in tokenized assets, particularly tokenized private funds, equities, fixed-income,
  and public funds."* Interest has therefore moved 57% → 57% → 63% across three years while deployed
  capital stayed ~0.01% of the forecast.

## 2.4 The consolidated blocker ranking

Combining the institutional-literature count (§1.11) with the buyer-survey evidence above. Ranked by how
often each blocker appears across all sources in this document.

| Rank | Blocker | Institutional reports | Buyer surveys | Notes |
|---|---|---|---|---|
| **1** | **Regulatory clarity / legal certainty** | ~16 | #1 every year (73% in 2025, 67% in 2026) | Universal, and stable — it has not fallen |
| **2** | **Liquidity / no secondary market** | ~12 | #3 in EY 2026; named by Securitize, Citi, JPM, Moody's | The one nobody claims to have solved |
| **3** | **Operational integration with existing systems** | ~7 | **#2 in EY 2026**; Citi 48% still on T+1 | Rising in importance |
| **4** | **Fragmentation / interoperability / standards** | ~12 | #6 and #7 in EY 2026; 63% expect multi-chain | 72 different ledgers in production |
| **5** | **Absence of on-chain cash leg** | ~9 | Implicit; stablecoin interest 86% is the response | Citi calls this "critically" the missing piece |
| **6** | **Legal enforceability of the token = ownership of the asset** | Citi, IOSCO, FSB, IMF | Implicit in "lack of trusted service providers" | See Part 4; the least-discussed, highest-stakes item |
| **7** | **Counterparty / issuer / operator risk** | Moody's (a downgrade), FSB, IOSCO | #4 "lack of trusted service providers" | The only realised rating action to date |
| **8** | **Absence of genuine end-investor demand** | ~7 | Client demand ranks 5th (24%) as an allocation driver | Migrated from absent to central 2022→2026 |
| **9** | **Custody** | ~3 | Custodian criteria shifted hard to compliance (25%→66%) | Largely solved for institutions; unsolved for retail |
| **10** | **Cost / benefit unproven** | ~4 | "Up-front investment required" ranks 9th | Incumbent fee cannibalisation is the unstated version |
| **11** | **Accounting / tax treatment** | ~3 (Deloitte, Moody's, EY) | Not separately surveyed | Under-researched relative to its practical weight |
| **12** | **KYC / onboarding burden, digital identity** | ~5 | Named by Brevan Howard as the #1 bottleneck | Blocks the retail case more than the institutional one |
| **13** | **Redemption risk / gating** | FSB (liquidity & maturity mismatch) | Not surveyed | Dominant in the *Web2* evidence — see Part 5 |
| **14** | **Lack of internal expertise** | — | **Collapsed 41% → 9%** | Effectively solved |
| **15** | **Lack of marketplaces** | — | **Collapsed 45% → 20%** | Effectively solved |

**What the ranking shows:** the blockers that have *fallen away* are the ones about knowledge and venue
availability. The blockers that persist are (a) law, (b) whether anyone will trade the thing, (c) whether
it plugs into the systems firms already run, and (d) whether the token actually gets you the asset.

## 2.5 What buyers say they want — ranked, consolidated

| Rank | Wanted benefit | Evidence |
|---|---|---|
| **1** | **Faster / atomic settlement (T+0)** | EY 66% (+23pp) — the only rising reason; stablecoin T+0 use case 88% |
| **2** | **Collateral mobility and margin efficiency** | Stablecoin collateral use 77%; Citi names collateral efficiency first; BUIDL/USYC exchange collateral listings; JPM repo at trillions/month |
| **3** | **Internal cash management / treasury workflow** | 85% stablecoin interest for internal money movement |
| **4** | **24/7 operation** | 85% — but Citi: *"Clients are not actively demanding… 24x7 markets"* |
| **5** | Portfolio diversification / new asset access | 49% / 41% |
| **6** | Greater liquidity | 44% — *aspirational*; every supply-side source says tokenization cannot create it |
| **7** | Operational cost saving | Reduction in fees 26%; GFMA estimates ~$2–3m saving per $1bn of annual bond issuance |
| **8** | **Fractionalisation / lower minimums** | **26%, −22pp — second from last** |

**The gap between rank 1–3 and rank 8 is the finding.** What institutions want is a faster, cheaper,
always-on settlement and collateral layer. What the consumer-facing RWA narrative sells is
fractionalisation and access. These are not the same product, and the buyers with money have ranked them
in opposite order.

## 2.6 Named scepticism from inside the buy side

- **Blue Macellari, Head of Digital Asset Strategy, T. Rowe Price:** *"**Near-term adoption is unlikely to
  be driven by client demand.** Instead, it will be driven by cost pressure across intermediaries and
  distribution platforms."* Names *"a distribution gap, with tokenized products yet to reach mainstream,
  non-crypto native clients."*
- **Citi Institute, on wealth management:** *"**Clients are not actively demanding tokenized equities or
  24x7 markets** and continue to operate within familiar advisory-led models."*
- **Citi Institute's summary judgement:** *"**We believe the primary constraint is not technology, but
  investor adoption.**"*
- **J.P. Morgan (Panigirtzoglou, Aug 2025), via The Block:** disappointing progress reflects *"**not only
  regulatory barriers, but also a broader lack of perceived value among traditional investors.**"*
- **Securitize:** *"**Liquidity is the primary challenge… Tokenization can broaden access and potentially
  expand the investor base, but it cannot manufacture liquidity.**"*
- **OECD (2025):** *"the absence of a market for tokenised assets."*

---

# PART 3 — RETAIL PSYCHOLOGY

## 3.1 Why retail buys tokenized assets

### (a) Yield-chasing, and the evidence that it is the whole story

The tokenized-treasury market is a **rate product wearing a technology costume**. Three observations
support this:

**The market's own yield is now falling with the policy rate.** rwa.xyz records the tokenized US Treasury
7-day APY at **3.28% on 5 Aug 2026, down from 3.38% a week earlier**. The product has no distinguishing
feature other than the rate it pays; when the rate compresses, so does the pitch.

**The advertised yield is the marketing.** Tangible's USDR — a real-estate-backed stablecoin — was
advertising **16%** on its website at the moment it broke (see §3.5). RealT advertised **"6–16%" annual
return** in the marketing that Detroit's complaint quotes. In both cases the number, not the asset, was
the product.

**The demand is nonetheless not retail.** The entire tokenized-treasury market — **$16.17B** — is held by
**62,959 holders**, an average position of **~$257,000**. Circle's USYC holds **$2.96B across 44
wallets**; BlackRock's BUIDL **$2.42B across 109 wallets**. These are treasury desks and protocols, not
savers. See §3.4.

### (b) The appeal of fractional ownership — and the evidence against it

Fractionalisation is the most-repeated consumer justification for tokenization and the least supported by
demand evidence.

**Institutions have de-prioritised it.** In the Coinbase × EY-Parthenon survey (Jan 2026), "Fractionalization
/ lower investment minimums" **fell 22 points to 26%**, ranking **second from last** among reasons to
invest in tokenized assets.

**The supply side says it does not do what is claimed.** Citi, June 2026: *"**While tokenization and
fractionalization may improve market accessibility and support secondary market development over time,
they do not fundamentally guarantee liquidity or create market makers, active trading demand, or deep
secondary markets.**"*

**The unit economics work against it.** Citi again: *"administrative and compliance costs can still make
**servicing a large number of very small investors uneconomical**."* The cost of KYC, tax reporting,
corporate actions and support per investor does not fall when the ticket size does. This is the same
economics that killed the small-ticket end of Web2 alternatives (Part 5).

**The Web2 comparator shows fractionalisation attracts volume without conferring ownership.** In the US
equity market — where fractional shares are ubiquitous and free — **FINRA reporting indicates 9.41% of
all TRF-reported trades included a fractional component** after 23 Feb 2026, with NVIDIA alone recording
over seven million fractional transactions in two weeks. **[SECONDARY]** — Nadeem Al-Qahwi,
RealClearMarkets, 2 June 2026,
https://www.realclearmarkets.com/articles/2026/06/02/theres_no_real_ownership_of_fractional_equity_shares_1186121.html

So fractionalisation clearly drives *transactions*. What it does not do is confer ownership — see §3.2.

### (c) Narrative and access motives

The 2019 evidence is unusually direct. **Josh Stein, CEO of Harbor**, describing why Harbor abandoned its
original consumer thesis (CoinDesk, 16 Sept 2019):

> "Initially, the company tried to build tokens backed by real-world assets. It reckoned that if
> investors were interested in initial coin offerings (ICOs) issued by projects with only a promise, they
> would 'be excited' for backed tokens… **'The overlap between investors demanding tokens and investors
> interested in security tokens was zero. People were buying tokens but they weren't buying it to invest,
> they were buying it to speculate.'**"

**This is the single most important sentence in the entire retail-psychology literature.** The population
that wants tokens and the population that wants the asset are disjoint. Token demand was a demand for
volatility and optionality; security tokens offered neither.

## 3.2 Why retail stops — the trust gap, the wrapper problem, redemption anxiety

### (a) "Do I actually own anything?" — and the answer is usually "not directly"

**Citi Institute, June 2026, verbatim:** *"Tokenization can **separate economic exposure from legal
ownership, where holding a token does not necessarily confer enforceable rights to the underlying
asset**."*

This is not a crypto-specific problem, which is what makes the Web2 evidence so useful.

**The FCA on fractional shares [PRIMARY, 1 December 2023]** —
https://www.fca.org.uk/firms/fractional-shares — sets out what firms must make consumers understand,
and the list is itself a catalogue of what consumers do *not* understand:

- their *"ownership rights to their fractional share holdings, **including how investments may be
  recovered in the event of a firm failure**"*;
- *"where the consumer **cannot transfer their investment to another firm**"*;
- whether they have *"**voting rights or other shareholder rights**"* and how to exercise them;
- whether they receive *"dividend income"*;
- *"comparative differences or expectations between holding a whole share as opposed to a fractional
  share."*

A regulator writing this list in 2023 is telling you that, in the most liquid and best-regulated asset
class on earth, retail investors already did not know whether they owned anything.

**The mechanics, stated plainly [SECONDARY — RealClearMarkets, 2 June 2026]:** the broker retains legal
title and the investor holds beneficial ownership — a structure that *"works smoothly on paper and
collapses operationally the moment the broker does."* Fractional orders *"never interact with a public
exchange"*; brokers accumulate micro-orders into their own inventory and allocate claims. Fractional
shares carry no voting rights and **cannot be transferred between brokerages via ACATS**. The author's
formulation: *"**You do not hold a share. You hold a claim.**"* And on stress: *"In a market panic, the
investor cannot relocate to safety. **The only exit is liquidation, back to the same broker.**"*

**Tokenization inherits this problem and adds a layer.** The token is a claim on an SPV or a fund
interest, which is itself a claim on the asset, recorded on a register that is legally off-chain. Part 4
documents the verification apparatus and its limits.

### (b) The wrapper problem, demonstrated: RealT

The clearest live demonstration that the wrapper — not the chain — determines outcomes is the City of
Detroit's action against RealT. Detail in §3.6. The essential mechanic:

**A Michigan housing court, applying ordinary nuisance and housing law, ordered all tenant rent into an
escrow account and barred RealT from collecting rent until certificates of compliance were obtained. The
token holders' entire income stream was switched off by a court that never considered the tokens at
all.** The Roosevelt Institute's case memo records that Detroit's filings *"emphasized that the novel
ownership structure of the venture — the sale of the fractional ownership interests in the enterprise to
international investors in the form of digital 'tokens' — **was immaterial to liability**."*

The token was a perfectly faithful record of an economic interest that local law extinguished.

### (c) Redemption anxiety

Redemption is where illiquid-asset products lose users, and the evidence is strongest in the *Web2*
comparators (Part 5) because they are larger and older:

- **Blackstone BREIT gated redemptions for 15 months** (Nov 2022 – Feb 2024), capping withdrawals at 2%
  of NAV monthly / 5% quarterly, returning $15bn while the fund fell from a $70bn peak to ~$60bn.
- **Starwood REIT (SREIT)** cut its repurchase capacity to roughly 0.33% of NAV per month in May 2024.
- **The FCA capped retail exposure to illiquid P2P credit at 10% of investable assets** (PS19/14, 4 June
  2019, in force 9 Dec 2019) following the Lendy collapse.

In tokenized products the equivalent constraint appears as a **lockup plus a whitelist**. Harbor/iCap
(2019) is the canonical illustration: investors faced a **contractual 3–5 year lockup** *plus* the **Rule
144 one-year holding period**, and could only sell to buyers whom **iCap itself approved**. Chris
Christensen, then iCap's CEO, described the pre-tokenization process as one where *"investors would have
to find another investor who would be willing to purchase the securities and commit to the remainder of
the lockup period."* Tokenization automated the paperwork of that search. It did not enlarge the set of
eligible buyers.

**Josh Stein's own summary of the result, two months later (CoinDesk, 26 Nov 2019):** *"There is stuff in
production. We have clients with tokenized securities and there have been some trades in real estate.
**Is it flying off the shelves? The answer is no.**"*

## 3.3 The central comparison — why tokenized treasuries worked and tokenized real estate did not

**The scoreboard, 5 Aug 2026 (rwa.xyz):**

| | Tokenized US Treasuries | Tokenized real estate |
|---|---|---|
| Total value | **$16.17B** | **~$143M** (top-10 assets) |
| Number of assets | 85 | — |
| Largest single asset | Circle USYC, $3.007B | GRO, $68.6M |
| Holders | 62,959 | not separately published |
| 1-year performance | +1.52% | +3.10% |
| Ratio | — | **~113 : 1** |

Both were tokenized with the same technology, in the same period, by overlapping sets of people, sold on
the same promises. The divergence is a property of the assets.

### Why treasuries worked

1. **The asset was already dematerialised, homogeneous and daily-priced.** Tokenizing a T-bill MMF share
   adds a transfer mechanism to an instrument that already had a NAV, a custodian and a transfer agent.
   No new information had to be produced.
2. **There is no idiosyncratic diligence.** Every unit is identical. A buyer does not need to inspect a
   roof, verify a tenant, or price a neighbourhood.
3. **Redemption is at par, against a deep off-chain market.** The issuer can always sell the underlying
   at a known price. This is what makes the token credible.
4. **The yield needs no thesis.** It is the risk-free rate. There is nothing to underwrite.
5. **Critically, the token had a job that the underlying could not do: it became collateral.** See §3.4.

### Why real estate did not

1. **Every asset is idiosyncratic and requires local diligence** that a token cannot carry. RealT's own
   handyman estimated **~80% of the properties he visited had serious health and safety issues** — a fact
   invisible on-chain and dispositive off-chain.
2. **The cash flows break, and someone physically has to fix them.** Rent collection requires property
   management. RealT's in-house manager, New Detroit PM, was down to **five employees** for ~700
   properties.
3. **Price discovery is manual and infrequent.** There is no NAV to redeem against. This is why the
   Tangible/USDR structure failed the moment it was tested (§3.5).
4. **There is no natural buyer for one-thousandth of one house.** The buyer pool for a fractional interest
   in a specific Detroit single-family home is smaller than the buyer pool for the house — not larger.
   Tokenization subdivided an illiquid asset into more illiquid pieces.
5. **Local law governs, and it does not care about the token.** Housing codes, mortgage transfer clauses,
   nuisance abatement and tax foreclosure all operate on the legal owner. See §3.6 and the Harbor deal in
   §3.7.
6. **The legal and operational overhead per dollar is highest exactly where the ticket size is smallest.**

**Compressed:** tokenizing a Treasury bill moves an asset that was *already liquid, already priced and
already trusted* onto a faster rail. Tokenizing a house asks the rail to supply liquidity, pricing and
trust that never existed. **Citi's formulation is the precise one: *"If the underlying asset lacks
liquidity, depth of buyers, or active turnover, tokenization alone does not change those fundamentals."***

## 3.4 The finding that reframes the treasury "success": it is collateral, not investing

The buyers of tokenized treasuries are, in the main, **crypto-native firms parking idle dollars while
retaining trading capacity** — not investors seeking exposure.

**Direct evidence:**

- **BUIDL's largest holders are Ondo Finance and Ethena Labs** — a tokenization protocol and a synthetic-
  dollar issuer. Both are infrastructure, not end investors. **[SECONDARY — Forbes, 18 June 2025]**
  https://www.forbes.com/sites/digital-assets/2025/06/18/major-crypto-exchanges-to-accept-blackrocks-29-billion-tokenized-money-market-fund-as-collateral/
- **Deribit's CEO, on why the demand exists:** *"**80-85% of our business is institutional, and we are
  getting more of these traditional firms that don't necessarily hold a lot of crypto but hold a lot of
  dollars and don't want to miss out on yield.**"* Because BUIDL yields ~4.5% while being far less
  volatile than crypto, exchanges can require lower collateral minimums — freeing capital for traders.
- **Binance's head of institutional services, Nov 2025:** *"Our institutional clients have asked for more
  **interest-bearing stable assets they can hold as collateral while actively trading**."*
  **[SECONDARY — CoinDesk, 14 Nov 2025]**
- **The exchange-collateral timeline:** Crypto.com and Deribit (announced June 2025); OKX; Binance
  off-exchange collateral with a BNB Chain share class (14 Nov 2025). Circle's USYC is likewise supported
  as *"yield-bearing off-exchange collateral for Binance's institutional clients."*

**The demand driver is margin efficiency.** A trading firm that must post collateral would otherwise post
a non-yielding stablecoin. A tokenized MMF pays ~3–4.5% on the same posted capital. **The product
competes with USDC-sitting-idle, not with a savings account or a bond fund.**

**Two implications for demand-side analysis:**

1. **The addressable market is the size of crypto trading collateral, not the size of the MMF industry.**
   This is a materially smaller and more rate-sensitive pool than the forecasts assume.
2. **It is rate-sensitive in a specific way.** The value of the product is the *spread over idle
   stablecoins*. As the tokenized-treasury APY falls (3.28% and declining as of 5 Aug 2026), the
   incentive to move collateral into a fund wrapper — accepting issuer risk, redemption windows and
   eligibility restrictions — compresses.

**This also explains the holder counts.** 44 wallets for $2.96B is not a failure of distribution. It is
what a collateral instrument looks like.

## 3.5 Post-mortem: Tangible / Real USD (USDR) — what happens when the backing is illiquid by construction

**[PRIMARY — CoinDesk, 11 October 2023]**
https://www.coindesk.com/markets/2023/10/11/real-estate-backed-stablecoin-usdr-de-pegs-after-treasury-was-drained-of-liquid-assets

Real USD (USDR) was a Polygon-based stablecoin backed by **tokenized UK residential real estate**. On
11 Oct 2023 it fell to **~$0.51** within hours.

The mechanics, exactly as reported:

- The treasury **held zero DAI** after redemptions drained it.
- The **only liquid asset remaining was a ~$6.2 million insurance fund** against a **circulating supply of
  45 million USDR** ($45 million at peg) — a liquid-asset coverage ratio of about **14%**.
- The remaining backing was real estate plus the project's own governance token, **TNGBL**, whose total
  24-hour volume was **under $300,000** with **bid depth under $5,000** on Uniswap — *"making it
  impossible to liquidate large amounts."*
- Traders were selling USDR *"for pennies on the dollar."*
- **The website was advertising a 16% yield.**

**What this case establishes.** The real estate was real. The tokens were real. The smart contracts
worked. The product still failed instantly, because **a redemption promise denominated in a liquid unit
cannot be backed by an illiquid asset**, and because the second line of defence was a governance token
whose price was a function of confidence in the same product. Backing the reserve with your own equity is
a circularity, not a reserve.

This is a *duration and liquidity mismatch* — the first vulnerability the FSB names in its October 2024
report — expressed in a tokenized wrapper.

## 3.6 Post-mortem: RealT — the largest tokenized real-estate collapse to date

RealT (Real Token LLC / Real Token Inc.) is the most complete natural experiment available: a large,
long-running, genuinely-backed tokenized real-estate portfolio, taken all the way to liquidation.

### The structure

- **~700 homes and apartment buildings**, overwhelmingly in **Detroit**.
- **~$140 million raised** by selling fractional ownership via tokens. **[SECONDARY]**
- **Between 14,000 and 22,000 token holders** globally. **[SECONDARY]**
- **Minimum investment $50.**
- **Sold solely to non-US investors** — a detail that matters enormously, because it put the entire
  investor base outside the jurisdiction of both the properties and the courts.
- **Advertised returns of "6–16%" per year** from rental income (per Detroit's complaint).
- Founders: brothers **Remy Jacobson and Jean-Marc Jacobson**.

### The collapse — timeline

| Date | Event |
|---|---|
| **22 Jul 2025** | Judge **Annette J. Berry**, Wayne County Circuit Court, grants Detroit a **temporary restraining order** against Real Token and numerous corporate and individual defendants |
| **23 Sep 2025** | Court issues a **preliminary injunction** incorporating the TRO terms |
| **late 2025** | Investor payouts *"largely ground to a halt"* |
| **Jan 2026** | Judge Berry **dismisses** Detroit's motion to appoint a receiver, leaving it open to refile |
| **Feb 2026** | RealT tells investors by email it can no longer afford insurance premiums, maintenance or legal expenses. **"The model no longer works."** Weekly distributions stop |
| **by end Mar 2026** | **More than 300 Detroit properties** face potential **tax foreclosure** |
| **22 Apr 2026** | Court appoints **Charles Bullock** as fiduciary over the ~700-property portfolio, initially through end-October 2026 |
| **2 Jul 2026** | Co-founder **Jean-Marc Jacobson announces liquidation** |

### What the court ordered

The TRO and preliminary injunction: declared many properties **public nuisances** requiring abatement at
the defendants' expense; required vacant properties secured within **30 days** and code violations in
occupied properties repaired within **90 days**; and — decisively — **barred the defendants from
collecting rent on or evicting tenants from any property until a Certificate of Compliance was obtained,
with tenant rent instead deposited into a city-supervised escrow account.**

Detroit also sought to hold the Jacobsons **personally liable**, on the Michigan principle that corporate
officers can be personally responsible where they intentionally maintain a public nuisance — *"the
corporate form is not a shield when defendants commit an intentional tort."*

The fiduciary's powers include ordering renovations from escrowed rent, **selling properties**, and
**demolishing dangerous structures**; eviction authority transfers entirely to him. The repair plan runs
at roughly **12 properties per month**, targeting **210 properties compliant by October 2027**.

### The condition of the assets

- RealT's in-house manager, **New Detroit PM, was down to five employees**.
- A handyman hired in December, **Cortez Murphy**, documented leaks, mould, holes in walls and ceilings,
  flooded basements and crumbling stairs, and estimated **~80% of the properties he visited had serious
  health and safety issues**.
- Tenant **Shantel Wade** and her four children lived **two winters without heat**, paying for repairs
  themselves after maintenance requests went unanswered: *"I'm in here with no heat."*
- RealT owed **millions in unpaid property taxes, water bills and blight tickets**, and repeatedly
  defaulted on administrative hearings.

### What token holders got

The court-supervised escrow held **just under $640,000** — described in reporting as *"a modest sum given
the number of properties in need of repair."* Against 14,000+ investors and ~$140m raised, the escrow
alone is on the order of **$45 per investor**.

> **Precision note:** that $45 figure is a comparison of the *escrow balance* to the investor count, not
> a determination of final recovery. The properties retain value, and liquidation was ongoing at the time
> of writing. **The final recovery to token holders is [UNVERIFIED].** What is verified is that
> distributions stopped, the rent stream was legally diverted, 300+ properties faced tax foreclosure, and
> the portfolio passed to a court-appointed fiduciary.

### Sources

- Outlier Media (Detroit nonprofit newsroom): https://outliermedia.org/realt-crypto-real-estate-detroit-landlord-property-management/ and https://outliermedia.org/realt-detroit-crypto-landlord-nuisance-abatement-agreement/
- Michigan Public, 20 Mar 2026: https://www.michiganpublic.org/social-justice/2026-03-20/the-model-no-longer-works-crypto-landlords-detroit-enterprise-is-crumbling
- Roosevelt Institute, *Detroit's Case Against Real Token*, Brad Lipton, Dec 2025: https://rooseveltinstitute.org/wp-content/uploads/2025/11/RI_Detroit-Real-Token-Model-Landlords_Memo_202512.pdf
- Crypto Briefing, 28 Jul 2026: https://cryptobriefing.com/realt-crypto-real-estate-collapse/

### The five lessons the case establishes

1. **Tokenization does not change who has to fix the boiler.** The economics of single-family rental are
   an operating business, and the token structure raised capital without funding the operating capacity.
2. **Local law dominates the token.** Detroit did not need any crypto-specific authority; it used
   nuisance and housing statutes, and the Roosevelt memo's headline conclusion is that *"financial or
   technological complexity need not impede basic housing enforcement."*
3. **Geographic concentration destroys the diversification the fractional pitch implies.** Buying 1/1000th
   of 700 Detroit houses is one bet, not 700.
4. **Cross-border investor bases have no practical recourse.** Selling only to non-US investors avoided US
   securities registration and simultaneously left every investor a jurisdiction away from the asset, the
   court and the remedy.
5. **The chain recorded everything correctly throughout.** At no point did the ledger fail. Every failure
   was in the physical asset, the operator and the law.

## 3.7 THE 2018–2020 STO WAVE — WHY IT FAILED

This is the most important historical section in the brief, because the present wave inherits the same
demand-side structure.

### 3.7.1 The canonical deal that died: Harbor × Convexity/DRW — "The Hub at Columbia"

**The deal.** Announced **November 2018**. Harbor — the R-Token issuer backed by **Andreessen Horowitz**
and **Pantera** — would tokenize a **$20 million** stake in "The Hub at Columbia," a 14-storey student
"mega-dorm" at the University of South Carolina, for **Convexity Properties**, the real-estate arm of
Chicago trading firm **DRW Holdings** (Don Wilson). The offering was **955 tokens at $21,000 apiece**.

**It was scrapped in April 2019.** **[PRIMARY — The Block, 10 Apr 2019]**
https://www.theblock.co/article/19170/2018s-banner-security-token-offering-by-harbor-is-scrapped

Harbor's stated reason: *"the issuer [being] unable to come to favorable terms with the existing mortgage
lender."* A real-estate source told The Block: *"Normally these things are finalised before beginning the
offering... **it doesn't make sense.**"*

**CoinDesk later established what actually happened [26 Nov 2019]:**
https://www.coindesk.com/business/2019/11/26/tokenized-real-estate-falters-as-another-hyped-deal-falls-apart

> "According to one person familiar with the situation… **a basic goof derailed the deal. The parties
> overlooked a no-transfer clause that was written into the mortgage on the property, and the holder of
> the senior debt, Minneapolis-based U.S. Bank, did not grant permission to transfer ownership.**"

A Harbor spokesman confirmed *"the lender would not assent to transfer of the loan,"* adding that *"the
issue was not related to tokenization."*

**That last clause is the whole lesson, and it is exactly backwards from how it was intended.** The issue
was not *caused* by tokenization — it was simply **untouched** by it. A single covenant in a mortgage
agreement, sitting entirely off-chain, silently voided the flagship transaction of the security-token
era. The token could represent the equity; it could not override the senior lender's consent right.

### 3.7.2 The "adverse selection" diagnosis — from the people who ran the deals

The same CoinDesk piece documents the parallel collapse of the **Fluidity × Propellr** joint venture
(Fluidity backed by Joe Lubin and Michael Novogratz; Propellr a registered broker-dealer), quietly
shelved in summer 2019. The two CEOs gave the most candid post-mortem in the record.

**Sam Tabar, co-founder, Fluidity:**
> *"The market was just too young at the time. **It didn't have sufficient institutional appetite.**"*

**Todd Lippiatt, CEO, Propellr — on the liquidity claim:**
> *"**Tokenized real estate came with an embellished promise.** It came from a place where people were
> actually mixing verbiage. From my personal perspective, **what they were claiming as liquidity, is
> really market access.**"*

**Lippiatt on adverse selection — the mechanism:**
> *"Instead of institutional participation, the hype led to a kind of '**adverse selection**' phenomena…
> attracting **people who didn't have a better option to raise funds**, or who had spent a lot of money
> building blockchain token infrastructure and wanted to follow through with one of their own projects.
> **'I think at one point we had $3 billion worth of interest in tokenization. But once you started to
> sift through it all, there was a bunch of people who wanted to raise money for really bad deals.'**"*

**And the chicken-and-egg, stated exactly:** *"Institutions want to see liquidity before they will go
ahead and re-engineer their entire back office. Meanwhile, issuers have to get tokens into the market to
prove their thesis."*

**Conflating "liquidity" with "market access" is the founding category error of the sector, and a
practitioner named it in 2019.** Access is a supply-side property: you can always let more people in.
Liquidity is a demand-side property: it requires someone on the other side. Every subsequent failure in
this document is a variation on this confusion.

### 3.7.3 The secondary market that never came: OpenFinance Network

The Alternative Trading System OpenFinance Network (OFN) — one of the two main US venues for security
tokens — **notified issuers in April 2020 that it would delist all security tokens on 21 May 2020**
unless they agreed new fee contracts, because **token transactions had "decreased to the point where it
could no longer cover the cost of operation."** Non-tokenized securities would continue trading.
**[SECONDARY — Cryptopolitan, 23 Apr 2020]**
https://www.cryptopolitan.com/openfinance-to-delist-security-tokens/

**An exchange built specifically for security tokens could not cover its operating costs from security-
token trading, roughly eighteen months after launch.** This is the cleanest single datapoint on the
demand side of the 2018 wave.

### 3.7.4 The other venue: tZERO

tZERO — the Overstock/Medici subsidiary, the most heavily capitalised venue of the era at **over $250
million raised** — provides the volume record.

- **Trading volumes were "often under $1 million monthly"** in the early years.
- By 2024 the picture had improved but not transformed: **~$200 million of volume in Q3 2024** (+40% YoY),
  and **over 44 million shares traded cumulatively** by June 2024.
- **2024 financials: ~$5 million revenue against ~$15 million of losses.**
- **tZERO Crypto** (the retail crypto exchange, distinct from the ATS) was **announced for closure on
  3 February 2023 and shut on 6 March 2023**, citing regulatory uncertainty.

> **Source caution:** the volume and financial figures above come from an independent analyst newsletter
> (*Jamie's Substack*, "tZERO, Sleeping or Awake?") rather than audited filings, and are marked
> **[SECONDARY / analyst estimate]**. The tZERO Crypto closure dates are corroborated by contemporaneous
> wire coverage. https://torovictorioso.substack.com/p/tzero-sleeping-or-awake

### 3.7.5 The flagship listed asset, eight years on: Aspen Coin

The St. Regis Aspen Resort tokenization is the most-cited "success" of the STO wave: **$18 million
raised**, representing roughly **18.9% of the resort**, sold to **~1,000 US accredited investors** under
**Reg D 506(c)**, later migrated to Tezos with **Computershare** as depositary and traded on the **tZERO
ATS**.

**Its liquidity as of 4 August 2026 [PRIMARY — stomarket.com/sto/aspencoin-st-regis-aspd]:**

| Metric | Value |
|---|---|
| Price | $2.30 |
| Market cap | $39,947,295 |
| **24-hour trading volume** | **23.00** |
| Last trade | 4 Aug 2026 |

**A $40 million security, purpose-built for secondary trading, listed on a regulated ATS, traded 23 units
in a day.** After eight years, the flagship tokenized real-estate asset is illiquid by any definition.

> Note: sources disagree on whether the raise closed in October 2018 or October 2019 (contemporaneous
> Aspen Times/CrowdfundInsider coverage indicates October 2018; the STO Market listing page states
> 3 October 2019, which may reflect the later Securitize/Tezos migration). Flagged as a minor
> **[UNVERIFIED]** discrepancy.

### 3.7.6 The deal that turned out to be a Ponzi scheme: Harbor × iCap Equity

This is the most consequential and least-discussed episode of the entire STO era.

**September 2019.** Having abandoned direct token sales, Harbor pivoted to being an infrastructure
provider — *"evolved from crowdfunding and tokens to being the Salesforce.com"* of security tokens, in
Josh Stein's phrase — and announced its flagship deal: **tokenizing shares in four real-estate funds worth
$100 million**, managed by **iCap Equity** of Bellevue, Washington, held by **1,100 investors** and
distributed through **17 broker-dealers and placement agents**. **[PRIMARY — CoinDesk, 16 Sept 2019]**
https://www.coindesk.com/markets/2019/09/16/harbor-tokenizes-real-estate-funds-worth-100-million-on-ethereum

**iCap's CEO, Chris Christensen, was quoted in that article:**
> *"For years, we've been looking for ways to create the best investment experience we can and for us
> that means **providing liquidity for them**."*

**What iCap actually was.** In bankruptcy proceedings that began **29 September 2023**, an independent
investigation established — and the **US Bankruptcy Court for the Eastern District of Washington** found
on **17–18 October 2024** — that:

- **iCap operated as a Ponzi scheme from at least 2018 to 2023.**
- It raised **approximately $250 million** from **more than 1,800 investors**, primarily **Chinese
  investors**.
- Over that period it generated **just $1.4 million in legitimate real-estate revenue.**
- Investor funds were *"systematically misappropriated to sustain operations and fulfil promised
  returns."*
- **Chief Judge Whitman L. Holt** made a Ponzi finding from the bench citing *"substantial, if not
  overwhelming, evidence"* of fraud, and stated that investors *"**would have been better off putting
  their money in treasury bonds**."*
- The plan of liquidation was supported by **95% of former investors**.

**[PRIMARY — PR Newswire, iCap Chapter 11 completion]**
https://www.prnewswire.com/news-releases/icap-successfully-completes-chapter-11-with-landmark-ponzi-ruling-and-95-creditor-support-302324377.html

**The Washington State Department of Financial Institutions filed a Statement of Charges in February
2026** against iCap and founders **Chris and Jim Christensen**, following a nearly two-year investigation,
alleging Securities Act violations between 2013 and 2023 and defrauding **58 Washington residents**. DFI
noted that iCap *"largely relied on safe-harbor exemptions available under federal law"* to evade state
registration — and that on the one occasion iCap did apply to register in Washington, **DFI rejected the
application after determining the company could not make the required payments to investors**, whereupon
iCap withdrew and sold under the federal exemption instead.
**[PRIMARY]** https://dfi.wa.gov/news/press/washington-department-financial-institutions-takes-action-against-icap-and-founders-over

### **Why this matters more than any other single fact in this document**

**In September 2019, the flagship "real-world asset tokenization" transaction — $100 million, celebrated
in the trade press, executed by the best-funded infrastructure provider in the sector — was tokenizing
the fund interests of an enterprise that a federal court would later find had already been running as a
Ponzi scheme for over a year.**

The tokenization worked flawlessly. The ERC-20 tokens correctly represented the fund shares. The
whitelist correctly enforced transfer restrictions. The blockchain recorded every transfer immutably.

**And every one of those faithfully-recorded claims was a claim on a fiction.**

Note also the specific mechanic Stein described as the innovation: after the Rule 144 one-year holding
period, *"non-accredited investors can trade the securities"* — subject only to iCap's own approval of
platform users. **The tokenization's principal accessibility feature was to widen the pool of people who
could buy into what turned out to be a Ponzi scheme, with the fraudulent operator acting as gatekeeper of
that pool.** Stein's own closing line in the article is: *"It democratizes it but nobody's out there
marketing it."*

**This is the definitive demonstration of the boundary of what a chain can verify.** A blockchain
guarantees the integrity of the *transfer* and the *register*. It says nothing whatsoever about whether
the thing being transferred exists, is worth anything, or was honestly described. Part 4 documents how
the industry has tried to close that gap and how far it has got.

### 3.7.7 The enterprise-scale failures of the same era

The STO wave's institutional cousins failed on the same demand/coordination logic, at far larger cost.

**ASX CHESS replacement — the largest single write-off in enterprise blockchain.** **[PRIMARY]**
The Australian Securities Exchange began the project in 2015 (formal announcement 2017) to replace its
CHESS clearing and settlement system with a DLT platform built by **Digital Asset**.

- **Abandoned November 2022** after roughly **six years and A$245–255 million**, written off.
- Failure causes recorded in the independent review: *"scalability tests that revealed major
  bottlenecks"*; the platform *"struggled to meet performance benchmarks"*; difficulty reconciling a
  decentralised architecture with financial-market speed requirements.
- **ASIC sued ASX** and, on **15 June 2026**, ASX faced a **A$20.5 million penalty plus A$3 million in
  costs** for misleading the market: on **10 February 2022** ASX publicly said the project was
  *"progressing well"* while **internally rating it "red."**
- **ASX ultimately replaced CHESS with a conventional Tata Consultancy Services system, deployed April
  2026.**
- ASIC Chair Sarah Court: *"Accurate and timely disclosures are fundamental to maintaining trust in
  Australia's financial markets, particularly from entities that operate core market infrastructure."*

**Symbiont** — the enterprise blockchain backed by **Nasdaq**, with **Vanguard**, **State Street** and
**SWIFT** as partners (Vanguard and State Street completed an FX forward on its platform in December
2021) — **filed for Chapter 11 on 1 December 2022** in the Southern District of New York (case
1:22-bk-11620), listing assets and liabilities each between $1 million and $10 million.
**[SECONDARY — CoinDesk, 9 Dec 2022]**

### 3.7.8 The consolidated failure analysis, ranked by evidentiary support

| Rank | Cause | Evidence in this document |
|---|---|---|
| **1** | **No demand side. The industry built issuance infrastructure and nobody found buyers.** | Stein: overlap between token buyers and security-token investors *"was zero"*; Tabar: *"didn't have sufficient institutional appetite"*; OFN could not cover costs; McKinsey's cold-start framing; Citi 2026: *"the primary constraint is not technology, but investor adoption"* |
| **2** | **"Liquidity" was actually "market access" — a category error.** | Lippiatt, 2019, verbatim; Citi 2026 and Securitize 2026 restate it independently |
| **3** | **No secondary market materialised; the compliance layer made tokens *less* tradable than paper.** | OFN delisting; tZERO <$1m/month; Aspen Coin 23 units/day; Reg D + Rule 144 + whitelist + 3–5yr lockups |
| **4** | **Adverse selection — the deals that came to tokenization were the ones that could not raise conventionally.** | Lippiatt: *"$3 billion worth of interest… a bunch of people who wanted to raise money for really bad deals"*; iCap was a Ponzi scheme |
| **5** | **The off-chain legal layer governs and was not addressed.** | Harbor/Hub at Columbia killed by a mortgage no-transfer clause; RealT's rents diverted by a housing court |
| **6** | **The token added nothing the register did not already do.** | Legal record remained off-chain with a transfer agent; Moody's: the rating is on the underlying |
| **7** | **Chicken-and-egg / cold start.** | Lippiatt: institutions want liquidity before re-engineering; issuers need tokens in market to prove the thesis |
| **8** | **Cost — tokenizing was more expensive than a conventional private placement.** | Citi: servicing many small investors is *"uneconomical"* |
| **9** | **Infrastructure immaturity (custody, institutional wallets, fiat rails).** | Real, but note it has since been largely solved — and the market is still $37B |
| **10** | **Crypto winter / funding.** | Real as a timing factor, but Symbiont, ASX and TradeLens failed on coordination, not on token prices |

**The ranking matters.** Causes 9 and 10 — infrastructure immaturity and the bear market — are the ones
the industry generally cites, and they are the ones that have since been substantially fixed. Causes
1–5 are the ones that were dispositive, and **the 2026 evidence in Parts 0, 1 and 2 indicates they are
still present.**

## 3.8 The 2018 wave's Web2 twin: real-estate crowdfunding

The 2018–19 collapse of US real-estate crowdfunding is the closest non-crypto analogue and failed in the
same window for overlapping reasons — no blockchain involved. Documented in **Part 5**: RealtyShares
(shut to new investment Nov 2018), Prodigy Network (SEC fraud action, founder Rodrigo Niño), iFunding,
and later PeerStreet (Chapter 11, June 2023) and CrowdStreet/Nightingale (~$63m of investor funds
misappropriated, 2023).

**That these platforms failed in the same way, at the same time, without tokens, is strong evidence that
the binding constraints were properties of the asset class and the retail channel — not of the ledger.**

---

# PART 4 — THE TRUST AND VERIFICATION PROBLEM

## 4.1 Where the chain's guarantee stops — now settled in writing by three authorities

A blockchain guarantees one thing with total reliability: **that a transfer of a token happened, and that
the register of token balances is internally consistent.** It guarantees nothing about the thing the
token points at.

That boundary is no longer a matter of opinion. It has been stated by a securities regulator, by the
world's private-law harmonisation body, and — most damningly — by the flagship tokenized fund's own
audited financial statements.

### 4.1.1 The flagship tokenized fund says the token is not the record

**[PRIMARY]** **Franklin OnChain U.S. Government Money Fund**, Form **N-CSR** for the fiscal year ended
**31 March 2026**, filed **28 May 2026** (Franklin Templeton Trust, CIK 0001786958, file 811-23471),
Notes to Financial Statements, **Note 4, "Use of Blockchain"** — verbatim:

> *"The Fund's **transfer agent maintains the official record of share ownership** via a proprietary
> blockchain-integrated system that utilizes features of traditional book-entry form and one or more
> public blockchain networks… Similar to traditional fund recordkeeping systems, **all Fund and
> shareholder records in the blockchain-integrated system are under the full and complete control of the
> Fund's transfer agent**."*

Transfer agent: Franklin Templeton Investor Services, LLC. Auditor: PwC LLP.
https://www.sec.gov/Archives/edgar/data/1786958/000113322826008451/fousgmf-efp24660_ncsr.htm

**This is the most flagship-branded tokenized fund in the United States, and its audited financial
statements state that the transfer agent has full and complete control of the records.** "The token is
the record" is not true here, and the fund says so, in an audited filing, in writing.

### 4.1.2 The SEC staff's four-way taxonomy — only one shape makes the token the record

**[PRIMARY]** SEC Divisions of Corporation Finance, Investment Management, and Trading and Markets,
**"Statement on Tokenized Securities", 28 January 2026** (staff statement; *"not a rule, regulation,
guidance, or statement of the Commission"*, with *"no legal force or effect"*).
https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities

The staff describe **four distinct legal shapes** marketed under the same words:

| # | Shape | Is the token the record? | Who bears the counterparty risk |
|---|---|---|---|
| 1 | **Issuer-sponsored, chain-integrated** — *"a transfer of the crypto asset on the crypto network results in a transfer of the security on the master securityholder file"* | **Yes (in part)** | Issuer only |
| 2 | **Issuer-sponsored, chain-adjacent** — *"the crypto asset **does not convey any rights, obligations, or benefits of the security**"*; the transfer merely *"notify[ies] the issuer… to record the transfer"* | No — the chain is a message bus | Issuer only |
| 3 | **Third-party custodial — "tokenized security entitlement"** | No | **The third party.** *"holders… may be exposed to risks with respect to the third party, such as **bankruptcy**, to which a holder of the underlying security would not necessarily be exposed"* |
| 4 | **Third-party synthetic — "linked security" or security-based swap** — *"not an obligation of the issuer of the referenced security and **confers no rights or benefits** from the issuer of the referenced security"* | No | The third party; **a security-based swap may not be offered off-exchange to retail** |

Even in shape 1, the staff note the issuer *"uses onchain database records alongside offchain database
records"* to link wallet address to holder name and address.

**Footnote 5 states the staff's assumptions — and they are precisely the things that must be true
off-chain for any of it to work:** *"we assume that tokenized securities are not subject to any
restriction on transfer imposed by the issuer and are properly issued and transferred under applicable
**state law**, and that… a transfer of the crypto asset results in a transfer of control of the security
or security entitlement… See **Article 8 of the Uniform Commercial Code**."*

**Every assumption in that footnote is one of the things that actually failed in Part 3** — a transfer
restriction (Harbor's mortgage covenant; OpenAI's approval right), and state law (Detroit's housing code).

**Commissioner Hester M. Peirce, "Enchanting, but Not Magical", 9 July 2025 [PRIMARY]:**

> "As powerful as blockchain technology is, **it does not have magical abilities to transform the nature
> of the underlying asset. Tokenized securities are still securities.**"

> "a token could be a '**receipt for a security**,' which is itself a security but is **distinct from the
> underlying security** held by the distributor of the token. Alternatively, **a token that does not
> provide the holder with legal and beneficial ownership of the underlying security could be a
> 'security-based swap' that cannot be traded off exchange by retail persons.**"

### 4.1.3 UNIDROIT — the definitive international statement

**[PRIMARY]** **UNIDROIT Principles on Digital Assets and Private Law**, adopted by the Governing Council
at its **102nd session, 10–12 May 2023**. **Principle 4, "Linked assets"**, verbatim:

> *"The digital assets to which these Principles apply include a digital asset linked to another asset.
> The other asset may be tangible or intangible… **Other law applies to determine the existence of,
> requirements for, and legal effect of any link between the digital asset and the other asset, including
> the effect of a transfer of the digital asset on the other asset.**"*

https://www.unidroit.org/wp-content/uploads/2024/01/Principles-on-Digital-Assets-and-Private-Law-linked-1.pdf

The commentary settles the question:

- **4.7** — *"the parties who issue or transact with the digital asset **cannot confer any greater legal
  effect on the link than the other law of the State would allow. It may not be sufficient, for example,
  simply for them to provide by a contract between them that a transfer of the digital asset will
  necessarily transfer proprietary rights in the other asset.**"*
- **4.8** — *"**A change in the recorded holding of a digital asset is legally neutral in relation to the
  other asset unless other law confers a legal effect on the link.**"*
- **4.5** — *"Whether the link is proved to exist is primarily a **question of fact**… **A link which
  failed to satisfy those standards would be ineffective whatever the intentions of the parties who
  created the digital asset might have been.**"*
- **4.10** — other law may recognise the link *"**without also recognising that a disposition of the
  digital asset has any legal effect at all**… **A separate legal act may be required**."*
- **4.14, Illustration 1 — tokenised gold, and desynchronisation:** *"Whether a sale and transfer of the
  token passes the seller's proprietary right in the gold depends on the rules that apply to the gold in
  the relevant State's other law… **even if the other law of the State permitted this effect, it would
  not necessarily preclude the parties from transacting directly with the gold separately from the
  digital token. If so, the effect would be that the proprietary interests in the gold and the token
  would become desynchronised.**"*

**This is the internationally-agreed statement that a token and its underlying asset are two different
things whose relationship is a matter of national law, not of code.** The UK's **Property (Digital Assets
etc) Act 2025** (Royal Assent **2 December 2025**, 2025 c. 29) makes a *token* capable of being property.
It does not, and cannot, make the token the asset.

**Practitioner restatement** — Osler, Hoskin & Harcourt: *"It is crucial to acknowledge that **the act of
tokenizing RWAs does not alter the intrinsic nature of the assets themselves**… the process of
transferring ownership of a tokenized asset must align with the legal framework governing the physical
asset."* And on real property: *"since no Canadian provincial land title registry is yet connected to a
blockchain, real estate must be tokenized via the creation of a special purpose entity."*

### 4.1.4 Citi's and BIS's versions

Citi GPS, June 2026: *"Tokenization can **separate economic exposure from legal ownership, where holding a
token does not necessarily confer enforceable rights to the underlying asset**."*

BIS: tokenization works when anchored in central bank money and the existing legal and institutional
trust framework. **The ledger is not the source of trust; the issuer and the law are.**

## 4.2 The verification apparatus, and what each piece does not cover

| Mechanism | What it establishes | What it does NOT establish |
|---|---|---|
| **On-chain state** | Token balances and transfer history are consistent | Anything about the underlying asset |
| **Proof of reserve** | Assets of a type existed in identified accounts at an instant | Liabilities; encumbrances; **borrowed** assets; solvency; going concern; controls |
| **Attestation (AT-C / ISAE 3000)** | Specified procedures were performed; specified figures agreed to records | An opinion on financial statements; internal-control effectiveness; fraud detection |
| **Financial-statement audit** | An opinion that statements are fairly presented | Guarantee against fraud; anything about the token layer |
| **Transfer agent / registrar** | The authoritative, legally operative register | That the register is the chain — **it is not** (§4.1.1) |
| **Custodian attestation** | Assets are held and segregated | Bankruptcy-remoteness in practice (PeerStreet, §5.2) |
| **Legal opinion** | Conclusions under stated law, subject to stated assumptions | Everything expressly assumed away — typically the issuer's factual representations |
| **NAV / oracle feed** | A number was published on-chain | That the number is correct |
| **Credit rating** | An opinion on the **underlying** credit | The token wrapper — Moody's rates the underlying |

### 4.2.1 Proof of reserve is not an audit — the US audit regulator says so

**[PRIMARY]** **PCAOB Office of the Investor Advocate, "Investor Advisory: Exercise Caution With
Third-Party Verification/Proof of Reserve Reports", 8 March 2023.**
https://pcaobus.org/resources/information-for-investors/investor-advisories/investor-advisory-exercise-caution-with-third-party-verification-proof-of-reserve-reports

The complete catalogue, verbatim:

- *"**Proof of reserve reports are inherently limited**, and customers should exercise extreme caution
  when relying on them."*
- *"**PoR engagements are not audits and, consequently, the related reports do not provide any meaningful
  assurance to investors or the public.**"*
- **No liabilities:** procedures *"likely do not address the crypto entity's liabilities, the rights and
  obligations of the digital asset holders, or **whether the assets have been borrowed by the crypto
  entity to make it appear they have sufficient collateral**."*
- **Nothing after the date:** *"they do not provide any assurance about whether the assets were used,
  lent, or otherwise became unavailable to customers following issuance."*
- **No controls opinion:** *"PoR Reports also provide no assurance regarding the effectiveness of
  internal controls or of governance."*
- **Not supervised:** *"not subject to PCAOB auditing standards and… not subject to PCAOB inspection."*
  Some are performed by *"non-accountant assurance providers."*
- **Management writes the test:** *"**the management of the crypto entity, not the provider of the PoR
  Report, determines the procedures to be performed**… there is no representation as to the sufficiency
  of such procedures."*
- **Management decides whether you see it:** *"Management… have discretion on whether the results of PoR
  reports are made public."*

**This maps 1:1 onto RWA: an attestation over an asset side, at an instant, scoped by the issuer, with no
view of liabilities, encumbrances, going concern or controls.**

### 4.2.2 The devastating worked example: Circle's January 2023 attestation

**[PRIMARY]** Grant Thornton LLP, Independent Accountants' Report to Circle Internet Financial LLC, dated
**2 March 2023**, covering **17 and 31 January 2023**.

The opinion: management's assertion that reserve fair value ≥ USDC in circulation *"is fairly stated, in
all material respects."* Figures: 43,480,317,534 USDC in circulation against $43,527,811,961 of reserves
(17 Jan).

**Note 2 of the same report lists where the cash was held:** *"Bank of New York Mellon, Citizens Trust
Bank, Customers Bank, New York Community Bank… **Signature Bank, Silicon Valley Bank and Silvergate
Bank**."*

- **Silvergate** announced wind-down **8 March 2023**.
- **Silicon Valley Bank** failed **10 March 2023**.
- **Signature Bank** failed **12 March 2023**.

**Eight to ten days after the report was signed.** USDC depegged that weekend because **$3.3bn of the
reserve was stuck at SVB**.

**The attestation was accurate and useless.** This is the single best demonstration in existence that a
point-in-time asset attestation is not a statement about whether your money is safe. (Circle announced on
17 January 2023 that Deloitte would replace Grant Thornton.)

### 4.2.3 What the issuers' own disclaimers say

**Tether / USDT.** Attestor **BDO Italia S.p.A.**, standard **ISAE 3000 (Revised)**, quarterly. Tether's
own transparency-page footnotes, verbatim:

- *"Reserve reports are **not financial statements** but selected financial information extracted from
  accounting records… **may include assets and liabilities of entities that do not issue or redeem Tether
  Tokens**."*
- *"**The reports are limited solely to the Reserves report and the corresponding total assets and total
  liabilities as of a specific date.**"*
- The information *"**should not be relied upon in a decision to utilise its services or to hold or
  transact in Tether Tokens**."*
- *"There is limited guidance from accounting standards setting bodies on applying complex financial
  accounting rules to digital assets."*

**The issuer itself says the report is not financial statements, may consolidate non-issuing entities,
and should not be relied on to decide whether to hold the token.**

**Tether Gold (XAU₮)** — the best available specimen of a commodity-token attestation (BDO, first ever,
**31 March 2025**): quality testing *"on sample basis"*; **the custodian is never named**; *"We did not
perform procedures or provide any assurance at any other date"*; and **26.7% of "circulating" XAU₮ was
held by an issuer affiliate.**

## 4.3 The consumer case: "these tokens are not equity"

**30 June 2025 — Cannes.** Robinhood CEO Vlad Tenev demonstrated tokenized private-company exposure,
including an "OpenAI" position, on Robinhood's Arbitrum-based layer 2.

**2 July 2025 — OpenAI's public disavowal:**

> "**These 'OpenAI tokens' are not OpenAI equity. We did not partner with Robinhood, were not involved in
> this, and do not endorse it.**"
> "**Any transfer of OpenAI equity requires our approval — we did not approve any transfer.**"

https://www.cnbc.com/2025/07/02/openai-robinhood-tokens.html

**This is SEC shape #4** (§4.1.2) — a third-party synthetic conveying no rights from the referenced
issuer — sold under the referenced issuer's name. And the covenant that voided it, **a private company's
share-transfer approval right, is the same class of off-chain consent right that killed Harbor's Hub at
Columbia deal in 2019** (§3.7.1).

### The professional view of tokenized equities

**[PRIMARY]** Baxter Hines, CFA — *"Tokenized Equities: Evolution or Illusion"*, **CFA Institute, 11 May
2026.** Tokenized equities are **infrastructure innovation, not a new asset class**; the question is
*"structural viability."* Governance rights *"cannot be optional"*; institutions must establish whether
*"the token [is] legally recognized as a share"* and whether there is *"a clear and enforceable chain of
title."* **"Tokenization modifies settlement mechanics, not risk-return characteristics."** Wrapped tokens
are *"a claim via an intermediary. Counterparty risk is central."* Conclusion: they *"may remain niche
instruments constrained by regulatory and liquidity barriers."*

### The market data, and the dispute about it

On rwa.xyz (5 Aug 2026) the largest tokenized-stock assets are SECZ $170.5M, STRCx $133.5M, SPCXB
$102.6M; **Stocks are down 7.94% over one month and 14.19% over three.** Kraken/xStocks publicly defends
its adoption against the criticism that **TVL measures "parked capital"**, citing *"$20B in cumulative
trading volume since launch in June 2025"* and holder rankings. Cumulative volume since launch is not a
liquidity measure, and no methodology is disclosed for separating incentivised from organic flow. **That a
leading issuer had to publish a defence against the charge that its headline metric reflects parked
capital is itself a demand-side datapoint.** Marked **[CONTESTED]**.

## 4.4 Where fraud and misrepresentation have actually happened

### 4.4.1 Tether — the largest verified backing misrepresentation in the asset class

**CFTC order, 15 October 2021 — $41m (Tether) + $1.5m (Bitfinex) [PRIMARY]**
https://www.cftc.gov/PressRoom/PressReleases/8450-21

> "**Tether held sufficient fiat reserves in its accounts to back USDT tether tokens in circulation for
> only 27.6% of the days in a 26-month sample time period from 2016 through 2018.**"

> "In fact **Tether reserves were not 'fully-backed' the majority of the time**." (Period: 1 June 2016 –
> 25 February 2019.)

**The staging detail is the important part.** Bitfinex wired **$382 million** into Tether ahead of a
review Tether had scheduled in advance. The NYAG found cash arrived *"the very morning"* of the 2017
verification, and that funds left the day after the 1 November 2018 Deltec letter attesting to full cash
backing.

**NYAG settlement, 23 February 2021 — $18.5m [PRIMARY]**
Attorney General Letitia James: *"**Tether's claims that its virtual currency was fully backed by U.S.
dollars at all times was a lie.**"* From mid-2017 Tether *"had no access to banking, anywhere in the
world."* Bitfinex separately concealed ~**$850 million** of losses at Crypto Capital Corp.

**Why this is the anchor case.** For years, the single largest tokenized real-world-asset claim in
existence — "one token, one dollar, held in a bank" — was **false the majority of the time**, and the
verifications that did occur were **timed around transfers staged for the purpose**. No on-chain
mechanism revealed any of it. The discrepancy was found by subpoena.

### 4.4.2 The tokenized real-estate cases

Covered in full in Part 3: **RealT** (§3.6) and **Tangible / Real USD** (§3.5).

### 4.4.3 iCap Equity — tokenizing a Ponzi scheme

Covered in full at §3.7.6. Harbor tokenized $100m of iCap fund interests in September 2019; the US
Bankruptcy Court for the Eastern District of Washington found on 17–18 October 2024 that iCap had run as
a **Ponzi scheme from at least 2018**, raising ~$250m from 1,800+ investors against **$1.4m of legitimate
real-estate revenue**.

### 4.4.4 On-chain private credit — every loss came from the borrower

| Case | Date | Amount | Cause |
|---|---|---|---|
| **Maple / Orthogonal Trading** | Dec 2022 | **$36m** (8 loans, ~30% of protocol) | Borrower **misrepresented its FTX exposure to its own credit delegate**; had been *"operating while effectively insolvent"* |
| **TrueFi / Blockwater** | Oct 2022 | $3.4m | Borrower default |
| **Goldfinch / Tugende** | Jul 2023 | $5m loan; 3.95% senior-pool NAV hit | Borrower **diverted $1.9m to a subsidiary in breach of covenant, undetected** |
| **Goldfinch / Stratos** | 9 Oct 2023 | **$7m of $20m** | Borrower **deployed funds into undisclosed investments** |
| **Centrifuge / Harbor Trade** | Apr–Jul 2023 | $2.1m default; $1.5m DAI | Obligor non-payment on trade receivables |
| **Centrifuge / ConsolFreight** | Aug 2023 | $2.7m pool; $1.84m DAI | Court-ordered liquidation of the ultimate payer |
| **Stream Finance / xUSD** | 4 Nov 2025 | **$93m**; ~**$285m** mapped contagion | **Undisclosed external fund-manager loss; no verifiable proof of reserves** |
| **Elixir / deUSD** | 6 Nov 2025 | **$68m (~65% of backing)** | Concentrated unsecured credit exposure to a single counterparty |

**Walter Teng, VP digital assets, Fundstrat**, on Maple/Orthogonal: *"**Orthogonal's default showcases how
uncollateralized loans in [DeFi] are still reliant on centralized parties for underwriting, antithetical
to the ethos of transparency and decentralization.**"*

**The Goldfinch NAV signal:** the FIDU token traded at ~$0.80 on Curve against a protocol NAV of ~$1.15
(17 Sept 2023) — an approximately **26% discount. The market did not believe the mark.** This is the same
complaint retail investors make about Web2 alternatives platforms (§5.7, theme 6), reproduced on-chain
where the disbelief is at least observable.

**Note the recurring structure: in the two largest cases the party that misrepresented was the one
performing the credit assessment.** Orthogonal was underwriting on the platform where it was also the
defaulting borrower. Stream's failure was an **undisclosed external manager** with **no verifiable proof
of reserves** — the exact gap §4.2.1 describes.

### 4.4.5 Carbon credits — the registry ratified the fiction

**Verra's prohibition, 25 May 2022 [PRIMARY]** — https://verra.org/verra-addresses-crypto-instruments-and-tokens/

Verra announced it would *"effective immediately, **prohibit the practice of creating instruments or
tokens based on retired credits**,"* because *"the act of retirement is widely understood to refer to the
**consumption of the credit's environmental benefit**."* It had warned on **25 November 2021** that those
tokenizing retired credits did so *"entirely at their own risk."*

**What had been bridged:** CarbonPlan's *"Zombies on the blockchain"* (7 April 2022) found **6.0 million
tonnes of the 21.6 million tonnes bridged** were credits that were worthless before tokenization.

**The underlying asset was already broken.** The Guardian / Die Zeit / SourceMaterial investigation
(**18 January 2023**) into Verra's rainforest offsets; **C-Quest Capital** criminal enforcement over
falsified cookstove field measurement (**2 October 2024**), tens of millions of dollars of VCUs against a
$250m investment.

**And the Kariba case is the one that matters most.** Verra found roughly **two-thirds of ~22 million
tonnes** of claimed reductions were fictitious — **and then declared the already-retired credits
"valid."** **[SECONDARY — LA Times, 17 Oct 2025]**

**The registry ratified the fiction rather than correcting it.** This is the limit case of RWA
verification: the token's value derives entirely from a registry the token does not control, and when
that registry is caught out, its incentive is to bless the existing records rather than void them.

### 4.4.6 Physical collateral and receivables — the closest analogue, with judgments

The failure modes tokenization inherits unchanged, because none is a ledger problem.

| Case | Outcome | Amount | Mechanism |
|---|---|---|---|
| **Trafigura / Prateek Gupta nickel** | **Judgment 30 Jan 2026, Saini J** | **~$500m awarded** | Containers of worthless material financed against forged documents — **and inspected for the first time only after four years** |
| **Hin Leong / Lim Oon Kuin** | Convicted; 17.5y reduced to 13.5y on appeal | **US$111,683,939** cheated from HSBC | Fabricated sale contracts, forged documents |
| **Qingdao port / Dezheng** | Chen Jihong, **23 years** (10 Dec 2018) | **Rmb 12.3bn (~$1.78bn)** raised across **13 banks** | **Fake and duplicated warehouse receipts** |
| **Access World forged receipts** | Found, 2016–17 | **>$300m** of bank losses | **83 of 84 receipts forged** — and they passed the operator's own authentication |
| **LME "bags of stones"** | Exchange finding + fine, Mar 2023 | 9 contracts; 24t erroneous load-out | Physical contents diverged from the exchange's own register for months; LME fined Access World **£60,000** (Apr 2025) and learned of a **five-month-old** discrepancy only via a voluntary audit |
| **Agritrade International** | CFO 20 years | banks alleged "massive" fraud | Duplicated/forged trade documents |
| **Greensill Capital** | Insolvent Mar 2021 | **>$10bn** Credit Suisse funds; **$7.4bn** GFG exposure | **"Prospective receivables"** — including **$850m to Bluestone Resources against invoices from customers it had not yet acquired**. BaFin found some GFG-linked assets on the balance sheet **did not exist** |
| **Stenn** | Administration Dec 2024 (HSBC application) | prior ~$900m valuation | Alleged fabricated invoices |

**Trafigura's detail is the one to remember: a professional commodity trader, with inspectors, bills of
lading and warehouse receipts, financed containers for four years before anyone opened one.**

### The corollary the industry keeps missing

**After Qingdao (2014), the metals industry's answer was digitisation:** LMEshield (Oct 2015),
C Steinweg's Asian receipt platform (Nov 2017), IHS Markit's inventory tracker (Jul 2017).

**Nine years later the LME found bags of stones in a Rotterdam warehouse, and learned of a separate
24-tonne discrepancy five months late, from an audit the warehouse commissioned itself.**

**Digitising the receipt did not solve the problem, because the problem was never the receipt's format —
it was whether anyone had opened the container. RWA tokenization is the same fix, proposed again, at a
different layer of abstraction.**

## 4.5 The consortium-blockchain record: when the ledger was the *only* thing built

| Platform | Backers | Died | Stated cause |
|---|---|---|---|
| **we.trade** | 12 European banks + IBM; licensed by 16 banks in 15 countries | **May/Jun 2022** | €5.5m raised in 2021 lasted ~18 months; *"unable to reach an agreement with its joint venture shareholders on the financing"* |
| **TradeLens** | Maersk + IBM | Announced **29 Nov 2022**, wound down Q1 2023 | Rotem Hershko, Maersk: *"TradeLens has not reached the level of commercial viability necessary… **while we successfully developed a viable platform, the need for full global industry collaboration has not been achieved**"* |
| **Marco Polo Network** | 30+ banks incl. Commerzbank, BNY Mellon, SMBC; ING Ventures, BNP Paribas | **24 Feb 2023** | A ~$12m Bank of America deal fell through; *"the company failed to find replacement investors."* Debts €5.2m |
| **Contour** | **Nine systemically important banks** | **Nov 2023** | *"unable to secure additional funding."* **Processing 60–70 transactions per month** |

**Komgo is the sole significant survivor.**

**Contour's 60–70 transactions per month is the number to remember.** Nine of the largest banks in the
world backed a technically functional, regulator-friendly trade-finance ledger, and it processed roughly
two transactions a day before closing.

**Maersk's phrasing is the general case: the technology worked; the network never formed.** In every
instance the binding constraint was getting enough counterparties onto the same system at once — plus
legal recognition of the underlying documents, which required legislation (MLETR, the UK Electronic Trade
Documents Act 2023), not software.

**And the enterprise equivalents:** ASX CHESS (A$245–255m written off Nov 2022; ASIC penalty A$20.5m June
2026; replaced with a conventional TCS system April 2026 — §3.7.7); **Symbiont** Chapter 11 (1 Dec 2022);
**BIS Project Agorá** (~CHF 800,000 settled after two years); **EU DLT Pilot Regime** (three
authorisations — §1.9).

## 4.6 The incident ledger — chain failure vs off-chain failure

**Off-chain failures (originator, servicer, asset, custodian or measurement):** Tether ×2; iCap Equity;
Harbor/Hub at Columbia; Fluidity/Propellr; OpenFinance; Maple/Orthogonal; TrueFi/Blockwater;
Goldfinch/Tugende; Goldfinch/Stratos; Centrifuge/Harbor Trade; Centrifuge/ConsolFreight; Stream
Finance/xUSD; Elixir/deUSD; Robinhood "OpenAI tokens"; Toucan/KlimaDAO zombie credits; C-Quest; Kariba;
Perth Mint/PMGT; Tangible/USDR; RealT; Trafigura; Hin Leong; Agritrade; ZenRock; Qingdao; Access World;
LME; Greensill; Stenn; YieldStreet; PeerStreet; CrowdStreet/Nightingale; Linqto; BREIT; SREIT; Moody's
tokenized-MMF downgrade; we.trade; TradeLens; Marco Polo; Contour; Symbiont.

**Chain-side failures:** **Moonwell wrsETH oracle, 4 November 2025** — a Chainlink feed reported ~1.65
million ETH per token and was exploited within 30 seconds; **~$1m taken, ~$3.7m of bad debt.**
*(The Balancer exploit of early Nov 2025, ~$128m, was a smart-contract failure but not an RWA product.)*

### The split

**Of the ~22 RWA-specific incidents in the dedicated catalogue, 21 are off-chain failures and one is
chain-side** — and even that one is an oracle feeding a lending market, not an RWA mispricing.

**By value the asymmetry is far larger:** hundreds of millions to low billions off-chain (Qingdao alone
$1.78bn raised on fake receipts; Trafigura ~$500m; Stream ~$285m mapped; Greensill >$10bn of funds
suspended) against **single-digit millions** on-chain.

> **The corollary must be stated explicitly: this is NOT evidence that blockchains are safe.**
> Chainalysis recorded **over $3.4 billion stolen in crypto in 2025** — Bybit alone $1.5bn, DPRK-attributed
> $2.02bn. But almost none of it came from RWA products, and the composition is instructive: personal
> wallet compromises rose *"from just 7.3% of total stolen value in 2022 to 44% in 2024"*, and
> centralized-service compromises *"accounted for 88% of losses in Q1 2025."* **Crypto's own losses are
> also mostly a keys-and-people problem, not a code problem.**
> https://www.chainalysis.com/blog/crypto-hacking-stolen-funds-2026/

**The synthesis:** *Every catalogued RWA failure since 2019 happened on the side of the system the chain
cannot see. The ledger was correct in every single case. It recorded, immutably and in public, a claim
that was false before it was ever written down.*

## 4.7 What buyers say they would need in order to trust a tokenized asset

**From regulators and standard-setters:**

1. **A controls opinion covering a period, not an asset check at an instant.** PCAOB: PoR reports
   *"provide no assurance regarding the effectiveness of internal controls or of governance."* The AICPA
   only shipped controls criteria on **12 January 2026**.
2. **Liabilities and encumbrances in scope**, including *"whether the assets have been **borrowed**…
   to make it appear they have sufficient collateral."*
3. **Procedures set by the assurer, not by management.**
4. **Mandatory publication** — management currently has *"discretion on whether the results… are made
   public."*
5. **Disclosure of the link.** UNIDROIT Commentary 0.9 contemplates rules requiring an offeror to disclose
   that a digital asset is linked to another asset, enforced by *"the relevant supervisory authority…
   by imposing a fine or revoking the offeror's licence"* — **enforcement by a regulator, not by the
   ledger.**
6. **Clarity on which of the four token shapes you are buying** (§4.1.2). Only the first makes the token
   the record; the third and fourth expose you to the *third party's* bankruptcy.
7. **Segregation and bankruptcy remoteness at the custodian**, with a written prohibition on lending,
   pledging or rehypothecating without consent, plus an independent internal-control report and
   GAAP-audited financials.

**From the failure analysis in this Part, the gap nothing currently covers:**

8. **Independent verification of the originator and servicer, not just the asset.** Every incident in
   §4.6 exposes it, and no mechanism in §4.2 addresses it. iCap, Orthogonal, Stream, Nightingale, Gupta,
   Greensill and RealT were all *counterparty* failures wearing an asset's clothes.
9. **Somebody on the other side of the trade.** Every supply-side source in this document states that
   tokenization does not supply this.

---

# PART 5 — ADJACENT WEB2 BEHAVIOUR

The non-crypto platforms that solve tokenization's stated problems — access to private markets,
fractional ownership, secondary liquidity, working-capital finance — are older, larger and better
documented than anything on-chain. **Their failure modes are the ones tokenization inherits, and none of
them is a ledger problem.**

## 5.1 The 2026 gating wave — the whole semi-liquid category, in six months

This is the most current and most directly relevant evidence in the brief. It is not one fund
mismanaging itself. **It is an entire product category — credit and equity, US and Europe, listed and
unlisted sponsors — hitting its redemption limits simultaneously.**

### 5.1.1 The sector picture, Q1 2026

**[SECONDARY — Bloomberg via WealthManagement.com, 26 Mar 2026]**
https://www.wealthmanagement.com/alternative-investments/private-credit-funds-trap-5-billion-as-investors-rush-for-exit

- **More than $4.6 billion of investor capital trapped** behind withdrawal limits.
- Investors sought to pull roughly **$13 billion from more than a dozen funds** in the quarter; because
  caps sit at ~5% of NAV per quarter, **they got about two-thirds of what they asked for.**
- Funds tracked held ~**$133 billion** of net assets; withdrawal requests totalled **almost 10%** —
  roughly **doubling from three months earlier**.
- Spread by fund: **Golub Capital Private Credit Fund ~1.4%** at the low end; **Ares Strategic Income
  Fund 11.6%**; **Cliffwater Corporate Lending Fund ~14%** (cap 7%).
- Already limiting redemptions by then: **Apollo, Ares, BlackRock, Morgan Stanley, Cliffwater.**
- **Blue Owl** met its requests in full — OCIC ~5.2%, Blue Owl Technology Income Corp **>15%**.

**The proration mechanic, as it lands on a user:** requests above the cap are pro-rated, *"with only a
portion paid out and the remainder pushed to future periods. In some cases, investors have received less
than half of what they asked for. They must then resubmit requests in subsequent quarters, **with no
guarantee of being fully repaid**."*

**The reflexivity, named by practitioners:**

- **John Cocke, Corbin Capital:** *"In benign environments, there's lots of liquidity and new
  subscriptions to satisfy redemptions. In times of perceived stress, inflows slow to a trickle and thus
  significantly more clients are asking for liquidity than providing it."* He warns gating *"risks
  creating a feedback loop in which limiting withdrawals makes it harder to lure new investors, in turn
  complicating efforts to manage outflows."*
- **Michael Anderson, Citi:** *"If you start meeting redemptions that are too large, what does the
  surviving portfolio start to look like?"*
- **Boaz Weinstein, Saba Capital**, on the death spiral: *"If it's 10%, and that's a lot, you can get out
  of half, 5 out of 10. But what happens if it's 40? … **The reflexivity of falling NAVs, leading to
  larger outflows, leading to forced selling, leading to falling NAVs.** And then you're out in three or
  four years."*

### 5.1.2 Starwood SREIT — from a 0.33% gate to outright suspension

The fullest single timeline available of a semi-liquid wrapper failing over four years.

| Date | Event |
|---|---|
| Dec 2017 | Launched. Peak aggregate NAV **>$14bn** |
| Q4 2022 | Redemption requests hit **6.7% of NAV**, exceeding the 5% quarterly cap → first proration |
| 2023 | Divested **$2.2bn** of property; drew **>$1.3bn** of its $1.55bn unsecured credit facility to fund redemptions |
| Mar 2024 | Satisfied only **24%** of requests. April: **37%** |
| End Apr 2024 | Unmet requests **$326m**; liquidity sleeve **$752m** — just **8% of stockholder NAV** |
| **23 May 2024** | Monthly cap cut **2% → 0.33% of NAV**; quarterly **5% → 1%**. SREIT waived **20% of its monthly base management fee** |
| Jun 2025 | Cap raised to 1.5% quarterly; investors queued for ~**$850m** |
| **Mar 2026** | Fulfilling roughly **3% of each request** pro rata — ~1.9m shares for **$38.6m**. *An investor asking for $100,000 received about $3,000* |
| 10 Apr 2026 | Sternlicht letter: *"the status quo is no longer tenable for SREIT"* |
| **29 Apr 2026** | **Repurchase plan SUSPENDED** for the bulk of investors. Only **death/qualifying disability** (capped $5m/month) and **accounts under $5,000** (separate $5m/month cap) still accepted |
| Same day | Class I distribution cut **6.3% → 4.7%** (−160bps, ~25%) |

Sources: https://altswire.com/starwood-reit-suspends-most-redemptions-cuts-distribution/ ·
https://altswire.com/sreit-lowers-capacity-on-share-repurchase-plan-says-stanger/ ·
https://www.bisnow.com/news/national/capital-markets/starwood-halts-redemptions-at-sreit-says-now-is-not-the-time-to-force-sales-134362

**Sternlicht's own diagnosis is the key quote for this entire document:**

> *"**The issue we are addressing is not the real estate**… It is the pressure created by elevated
> redemption requests, which rose quite suddenly when interest rates spiked and have remained high."*

Redemptions drove a **~6% decline in NAV per share over the trailing twelve months**. Cumulatively SREIT
redeemed **>$5bn of shares at NAV**, funded partly by **$5.1bn of property dispositions**. At 31 Mar 2026
the portfolio was **598 properties, $22.4bn, 94% occupancy, >63,000 apartment units**. Starwood,
employees and affiliates hold ~7% of SREIT equity (>$500m).

**And here is what an actual, functioning secondary bid paid for that "liquidity":**

- **MacKenzie Realty Capital** offered for up to 150,000 SREIT shares at **$16.25 — a 22% discount**.
- **Saba Capital** tendered in March 2026 for ~20 million shares at roughly a **25% discount**. It
  acquired shares with a face value of only ~**$10m across 190 trades**. Weinstein told CNBC demand came
  in *"below initial expectations."*
- Saba's **parallel Blue Owl tender drew less than 1% of what was offered.**

**This is the single most important datapoint for anyone claiming a token secondary market solves
redemption risk.** A deep-pocketed, sophisticated, willing buyer stood up a real secondary bid for a
gated fund. It cleared at a **22–25% discount** — and in the Blue Owl case, **fewer than 1% of holders
took it.** The bid existed. The sellers would not cross the spread. Liquidity at a price nobody accepts
is not liquidity.

### 5.1.3 BCRED — Blackstone's flagship gated for the first time, June 2026

- **Q1 2026:** requests reached **7.9% of NAV.** Blackstone did **not** limit withdrawals, citing *"the
  staying power of its institutional capital."*
- **Q2 2026:** requests hit **10%**; Blackstone **capped repurchases at 5%** — roughly **50%
  proration.** First gate in BCRED's history.
- Detail: ~$15bn of cash and borrowing capacity available; inflows ~2% of NAV in Q2 against ~5% out, for
  **net outflows of ~3%**; new commitments fell to ~**$350m/month** in April–May; distressed loans marked
  down **over 30 cents on the dollar** (Medallia, Affordable Care named).
- https://www.cnbc.com/2026/06/23/apollo-private-credit-fund-withdrawals-redemptions.html

> **[UNRESOLVED]** BCRED's size is reported as **$79bn** by CNBC and **$45bn** by Yahoo Finance for the
> same June 2026 event — likely total vs net assets. Do not cite either without checking.

### 5.1.4 Apollo Debt Solutions — 16.8% requested, 5% paid

- **$26bn** non-traded BDC. **Q2 2026 requests 16.8% (~$2.4bn)**, capped at **5%**. Q1 requests were
  already **>11%**.
- **The geography split is the finding: US onshore clients sought ~4.3%; offshore investors 12.5%.**
- **Apollo president Jim Zelter conceded the industry may have failed to explain the product:** *"Certain
  distribution channels in certain parts of the globe"* may not have fully communicated the risks, and
  *"you have a mismatch right now in shorter term redemptions."*
- **Oaktree's Danielle Poli** on the channel contrast: institutional investors were *increasing*
  allocations; retail wealth is *"less than a quarter of the private credit market."*

### 5.1.5 Partners Group — evergreen private equity gated, 3 June 2026

Partners Group capped withdrawals from its **$8.6bn** flagship evergreen PE fund; **shares fell ~17%**.
On 15 July 2026 it said it **expects evergreen fund withdrawals to continue.**
https://www.reuters.com/world/partners-group-caps-withdrawals-86-billion-fund-shares-plunge-2026-06-03/
> Exact cap terms and request percentage are **[UNVERIFIED]** — Reuters and Bloomberg bodies are
> paywalled. The $8.6bn size, the date and the ~17% share move are corroborated across three outlets.

### 5.1.6 And the precedent: Blackstone BREIT, 2022–24

| | |
|---|---|
| Redemption caps | **2% of NAV per month / 5% per quarter** |
| Gating period | **November 2022 – February 2024 (~15 months)** |
| Feb 2024 requests | **$961m** — down 82% from the January 2023 peak (implying a peak of ~$5.3bn/month) |
| Returned during the restriction | **more than $15 billion** |
| Fund size | **$70bn peak → ~$60bn** |
| Performance | A major share class posted a **0.5% loss in 2023** |

https://www.investmentnews.com/alternatives/blackstone-reit-hits-key-milestone-lifts-redemption-limit/250253

### The finding across 5.1

**Semi-liquid wrappers around illiquid assets produce redemption runs whenever sentiment turns,
regardless of asset quality, sponsor quality or the accounting technology underneath.** Sternlicht:
*"the issue we are addressing is not the real estate."* Zelter: the channel did not explain the
liquidity mismatch. Weinstein: the reflexivity does the rest.

**Tokenized RWA products propose the same wrapper with a faster transfer mechanism.** The 2026 evidence
indicates a faster transfer mechanism does not create a buyer — and where a real buyer appeared, the
clearing price was a 22–25% discount that almost nobody accepted.

## 5.2 PeerStreet — the definitive proof that the wrapper, not the asset, decides what you own

*In re Peer Street, Inc., et al.*, **Chapter 11, Case No. 23-10815 (LSS), D. Del.**, filed **June 2023**.
Primary source: Amended Combined Disclosure Statement and Joint Chapter 11 Plan, Docket 1049-1, **24 Apr
2024** — https://cases.stretto.com/public/x247/12208/PLEADINGS/1220804242480000000018.pdf

### What investors thought they held

Investors bought **Mortgage-Dependent Promissory Notes (MPDNs)**. PeerStreet's own FAQ:

> *"a note in which an investor receives stated interest and principal, provided the borrower makes
> payment on the underlying loans. PeerStreet issues an MDPN to investors, meaning they have a **direct
> interest in the underlying loan** and indirect interest in the underlying property."*

### What the bankruptcy court said they held

Claims filed as **secured** were **reclassified as unsecured**. From an actual claim objection served on
an investor:

> *"The Claimant asserted a secured claim for $1,000.00… **The Debtors' books and records and the MPDN
> support Investment Claims and reflect that the Claimant is entitled to MPDN Claims, not secured
> claims.** The Claimant asserts that the secured claim is secured by real estate, but provides no
> support for the assertion."*

And from the Plan: *"For avoidance of doubt, although MPDN, RWN 1-Mo., RWN 3-Mo. and PDN Claims are all
**unsecured**, holders of those claims are entitled to their pro rata share of the relevant Underlying
Loans."*

**The structure preserved the economic linkage to specific loans and delivered no security interest, and
no insulation from the platform's insolvency costs.**

### Projected recoveries — verbatim from the Plan

| Class | Projected recovery |
|---|---|
| Class 8: Pocket 1 Month | **83–87%** |
| Class 9: Pocket 3 Month | **90–93%** |
| Class 10: Liquidated MPDN | **85–90%** (initial holdback ~23%) |
| Class 10-1: Convenience Liquidated MPDN | **75–90%** (permanent 10% holdback on convenience election) |
| **Class 11: Unliquidated MPDN** | **0–90%** |
| Class 11-1: Convenience Unliquidated MPDN | **0–90%** |
| Class 12: FBO Account Claims | **95–100%** |
| Class 13: PDN Claims | **85–95%** |
| Class 14: OppFund LP Interest | **75–90%** |

**A projected recovery band of "0–90%" is not a forecast. It is an admission that nobody knows.**

### Who paid for the bankruptcy: the investors

From the Plan: *"the Debtors are highly insolvent, and do not have an independent means to pay the costs
associated with the chapter 11 process… these costs must be borne by the Debtors' creditors."*

- **Operating expenses allocated to investors: $6,239,748 ≈ 2.9% of unpaid principal balance.**
- **Restructuring costs allocated to investors: $17,552,326 ≈ 6.6% of UPB.**
- **Combined: ~9.5% of unpaid principal consumed by bankruptcy costs, before a single credit loss.**
- Investors in loans not liquidated during the case also bear ongoing funding costs — the **Funding Pool
  charges ~14.2% per annum**; a third-party exit lender ~12.3% (effective ~14.2% in year one).
- **Equity investors (the VCs) and the Debtors' executives received nothing.** Backers who lost
  everything include **Andreessen Horowitz** and others (**>$121.9m**), and **Michael Burry**
  (**$600,000** of his own money).
- The Official Committee was *"comprised entirely of Fractional Loan, Pocket, and OppFund investors."*

### How long investors waited

Filed June 2023; plan solicited March–April 2024. As of the platform's own updates page, investors were
**still in the initial interim distribution phase** with claim reconciliation ongoing — the estate filed
objections against hundreds of disputed claims on 15 March, *"the Bankruptcy Court did not sustain the
objections against the vast majority of claims,"* and hearings were pushed to August and September. Cash
owed to undisputed claimants is **reserved against other people's disputed and duplicative claims** — so
good claimants are delayed by other claimants' filing errors.

### The investor's own post-mortem

From an investor who finished **net-positive** and still swore off the category
(https://www.mymoneyblog.com/peerstreet-bankruptcy-update-march-2025-why-i-avoid-fractional-real-estate-now.html):

> *"We all were comforted by the creation of 'bankruptcy remote entities'… Even if it was really an
> unsecured note that was contractually linked to another loan to a specific property, we'd still only
> get that money if it was collected by what was basically a small, risky start-up fintech business that
> may have nobody around to, well, collect anything."*

> *"**Your investments are NOT secured by real estate.** In every case that I've seen, you invest in
> 'notes' that are 'linked' to a real mortgage on a real piece of property. The problem is that **your
> name is not on the property, not on the mortgage, and you don't have any control over the servicing of
> that mortgage.** The legal gymnastics that they did to be able to use the words 'direct interest' do
> not change the fact that you are really just lending money to a tiny, risky start-up to handle
> everything."*

> *"PeerStreet was no good at servicing the loans and getting the deadbeats to pay up. **They also didn't
> have enough skin in the game to care.**… They were also incentivized to loosen their underwriting
> standards to feed the voracious demand for new loans given their early success."*

> *"Even today, I still get e-mail pitches for new fractional real estate start-ups. **I pass on them
> all.**"*

**Why this is the key case.** The servicing problem, the skin-in-the-game problem and the
cost-allocation-in-insolvency problem are all **off-chain** problems. **A token representing an MPDN
would have been reclassified as an unsecured claim in exactly the same way, and would have borne exactly
the same ~9.5% cost haircut. Tokenizing the note does not change who forecloses on the house.**

## 5.3 Linqto — "you never owned the shares"

Chapter 11 filed **7 July 2025**, S.D. Tex., case **25-90187**; **$500m–$1bn** assets and liabilities;
**10,001–25,000 creditors**; CRO Jeffrey Stein. The filing alleged *"years of mismanagement"* and that
prior executives *"knowingly failed to cure extensive and serious securities law violations that began as
early as 2020."*

**What customers actually owned:** interests in **Linqto-controlled special-purpose vehicles**, not the
pre-IPO shares they believed they had bought. FINRA opened an investigation into Linqto's broker-dealer
arm.
https://cryptonews.com/news/you-never-owned-the-shares-linqto-bankruptcy-exposes-pre-ipo-illusion/ ·
https://www.investmentnews.com/regulation-legal-compliance/finra-investigating-b-d-arm-of-linqto-bankrupt-pre-ipo-trading-platform/

**This is exactly Commissioner Peirce's third-party-token warning (§4.1), executed with no blockchain
whatsoever:** an unaffiliated intermediary holds the real security and issues investors a claim against
itself. When the intermediary fails, the claim — not the share — is what the investor owns.

## 5.4 Yieldstreet → Willow Wealth — the disclosure case, and the rebrand

**The SEC action [PRIMARY — 12 September 2023]** — https://www.sec.gov/newsroom/press-releases/2023-175

- A **$14.5 million** asset-backed offering (Sept 2019) financing a loan to transport and deconstruct a
  retired ship. **The ship was the collateral.**
- Before the offering, YieldStreet personnel **had information that ships securing other loans to the
  same borrowing group had been reported as deconstructed without notice or repayment, or could not be
  located because their tracking systems were off.** This was not disclosed.
- The borrowing group deconstructed the ship and **stole the proceeds**, leaving investors with millions
  in losses. **$1.9 million** in penalties, disgorgement and interest.
- SEC Enforcement's Osman Nawaz: *"YieldStreet aims to unlock the complex alternative investments market
  for retail investors but **failed to disclose glaring red flags it had about the security of the
  collateral backing this offering**."*

**Collateral that can sail away and switch off its transponder is not made verifiable by putting a token
on it** — and this is precisely the "real-world assets you can point at" category tokenization markets
most aggressively.

**The aftermath.** Yieldstreet **rebranded to Willow Wealth in December 2025**. Reported investor losses
of **at least $208 million** and a **~30% deal failure rate**; the firm **deleted a decade of performance
data** from public view. Its Trustpilot score is **1.5/5** across 97 reviews, and its four most recent BBB
complaints (15 Jun 2026, 17 Apr 2026, 2 Dec 2025, 21 Nov 2025) are all **"Unanswered."**

## 5.5 CrowdStreet / Nightingale — originator fraud

CrowdStreet raised investor capital in 2022 for two deals sponsored by **Nightingale Properties**. In 2023
an independent manager found roughly **$63 million of investor funds had been misappropriated** by
Nightingale's principal (**Elie Schwartz**), and CrowdStreet's CEO resigned.

**The platform did the diligence, took the fees, and the money left through the sponsor.**
> The $63m figure, the CEO resignation and subsequent enforcement/criminal outcomes were **not
> primary-sourced** in this pass — marked **[UNVERIFIED]** pending the independent manager's report.

## 5.6 The regulator's conclusion: the FCA capped retail at 10%

**[PRIMARY]** FCA Policy Statement **PS19/14**, announced **4 June 2019**, in force **9 December 2019**.
https://www.fca.org.uk/news/press-releases/fca-confirms-new-rules-p2p-platforms

1. **A 10% cap on P2P investments relative to investable assets** for retail customers new to the sector
   — **not applied where regulated financial advice is received.**
2. Clearer governance and controls for **credit-risk assessment, risk management and fair valuation**.
3. Strengthened **wind-down plans**.
4. **Appropriateness assessments** where no advice is given.
5. Minimum information disclosure standards. 6. MCOB applied to home-finance products.

Christopher Woolard: *"For P2P to continue to evolve sustainably, it is vital that investors receive the
right level of protection."*

**A major financial regulator examined retail participation in fractionalised, illiquid private credit —
the exact product tokenized RWA proposes to scale — and capped ordinary retail at 10% of investable
assets.** This is a hard, dated ceiling on the retail RWA opportunity in the UK, and it exists because
the Web2 version harmed people. The precipitating collapses: **Lendy** (May 2019, ~£152m), **FundingSecure**
(Oct 2019), **Collateral UK** (2018), **Wellesley**.

> **Correction to a common account:** **Funding Circle's retail platform closed permanently in March
> 2022**, not 2020 — April 2020 was a pause. It delivered ~5% net returns to some 90,000 investors and
> still concluded retail lending was unsustainable. **That a platform which actually paid its retail
> investors decided the channel did not work is a stronger datapoint than any of the collapses.**

## 5.7 What users actually say — and the pattern in the ratings

**Trustpilot, pulled 5 August 2026:**

| Platform | TrustScore | Reviews | Cohort stage |
|---|---|---|---|
| Hiive *(comparator)* | 4.5 / 5 | 79 | pre-exit |
| **Arrived** | **4.4 / 5** "Excellent" | 218 | pre-exit |
| **Masterworks** | **4.3 / 5** "Excellent" | 492 | pre-exit |
| **EquityZen** | **4.2 / 5** "Great" | 403 | pre-exit |
| **Fundrise** | **3.9 / 5** "Great" | 597 | **mixed** |
| Percent | 3.9 / 5 "Great" | not captured | mixed |
| Moonfare | 3.7 / 5 "Average" | **6** (0 in last 12m; 34% 1-star) | mixed |
| Republic | 3.5 / 5 "Average" | not captured | mixed |
| Forge Global | 2.9 / 5 "Average" | **2** (100% 1-star) | negligible |
| **Groundfloor** | **1.9 / 5** "Poor" | not captured | **post-exit** |
| **Yieldstreet / Willow Wealth** | **1.5 / 5** "Bad" | 97 | **post-exit** |
| **Landa** | **1.4 / 5** "Bad" | 46 | **post-exit** (trading suspended) |

Fundrise star distribution: **70% five-star, 9% four, 2% three, 3% two, 16% one-star.**
Masterworks: **74% five-star, 9% four, 2% three, 2% two, 13% one-star.**

### The single most informative pattern in this dataset

**Ratings sort almost perfectly by whether the user cohort has tried to exit yet.** Platforms whose users
are still buying and holding score **4.2–4.5**. Platforms whose users have hit the exit score **1.4–1.9**.
Fundrise sits at 3.9 precisely because it contains both populations — and its most recent reviews are
dominated by the exit cohort.

**A Trustpilot score on an illiquid product is a leading indicator of nothing except cohort age.** Any
demand-side read that treats high satisfaction on a young alternatives platform as product-market fit is
measuring the funnel, not the outcome.

**BBB, and the communication gap:**

| Platform | Accredited | Rating | Complaints (3yr) | Closed (12mo) |
|---|---|---|---|---|
| **Fundrise** | Yes | **A+** | 36 | 24 |
| **Willow Wealth (Yieldstreet)** | No | — | 22 | 4 |

Fundrise answered **31 of 36** complaints (5 resolved), with a named SVP responding. **Willow Wealth's
four most recent complaints are all unanswered.** *This response-rate gap is the cleanest quantitative
proxy in the dataset for "communication after things go wrong."*

### Complaint themes, ranked by observed frequency

**Tier 1 — dominant, present on every platform**

1. **Cannot exit / illiquidity.** Overwhelmingly #1. Sub-forms: pro-rata partial fills (*"they only
   liquidated 1/2 my money"*; SREIT's 3%; BCRED's 50%); multi-quarter and multi-year queues (*"9 months
   and it's not even guaranteed"*; *"10 requests and 3 years"*); redemption windows open only quarterly
   or semi-annually; **secondary markets that exist on paper and are suspended in practice** (Landa;
   Cadre *"There are NO more secondary offerings anymore"*; Masterworks *"more sellers than buyers"*);
   and structural inability to transfer out — Groundfloor Reg A notes, where *"investors cannot sell
   their positions or transfer them to a traditional brokerage to escape."*
2. **Returns far below what was marketed**, usually stated with a number: Groundfloor *"about 4 percent,
   not the 8 to 10 that they tell you"*; Fundrise *"$1,400 valuation after more than 10 years"*;
   Yieldstreet *"about a 2% return. Worse than inflation"*; Moonfare *"19.7% IRR… the feeder fund is
   posting an IRR of 2%."*
3. **Silence at the bad moment.** Distinct from ordinary support quality. Willow Wealth's four
   consecutive unanswered BBB complaints; Landa *"just auto replies"* for two years; Yieldstreet *"I got
   a generic email back pointing me to the online update."*

**Tier 2 — frequent**

4. **Fees, especially layered and invisible.** Moonfare's feeder drag; Masterworks' 1.5% taken as equity
   dilution plus 20% carry; Willow Wealth's 3.3–6.7% all-in.
5. **Defaults and poor recoveries.** Yieldstreet's ~30% deal failure rate; Groundfloor LROs paying
   *"dimes on the dollar"*; PeerStreet's 0–90% class.
6. **NAV marks that look unreal** — usually expressed as suspicion rather than analysis, and sharply
   aggravated by Willow Wealth deleting a decade of performance history.

**Tier 3 — real but lower frequency**

7. **Onboarding and accreditation friction.** Notably, **users often forgive this.** A Yieldstreet
   reviewer (4 Nov 2025): *"Certification a little intrusive on financials, but can understand why that's
   the case."* What does bite is the **funding lag** — *"the lag between the ACH transfer being completed
   and actual funding of my account… going on business day 3+."* Masterworks requires a **phone call with
   a salesperson** to join.
8. **Late K-1s and tax paperwork.** **An honest correction to the common assumption:** this is a verified
   *structural* cost of the wrapper, evidenced from the platform side — iCapital describes K-1 delivery
   as a **year-long data-aggregation pipeline** across multiple administrators with exception management
   for missing documents (*"if there are 2,500 accepted investments… and we only received 2,498 K-1s…
   our portal will flag that"*), and an entire vendor category exists around it (Carta, K1x) because LPs
   routinely must file extensions. **But it did not surface as a high-frequency complaint in the
   Trustpilot/BBB corpus.** The retail-facing tax complaint that *did* recur is the **IRA layer** —
   annual IRA maintenance fees (Masterworks/Inspira **$125/yr**), year-long IRA rollovers, and IRA-held
   shares barred from secondary markets entirely.

### What makes users stay

1. **Distributions arriving on time, predictably.** *"The monthly return on investment is consistently
   impressive"* (Arrived). Conversely, the moment distributions stop is the moment sentiment collapses —
   Landa *"no dividends have been paid in several months"*. **Cadence of cash retains better than level
   of return.**
2. **Being answered when something goes wrong.** Fundrise holds 3.9 with worse liquidity outcomes than
   Willow Wealth's early cohort had. **The difference is that Fundrise replies.**
3. **Transparent, continuous reporting.** The inverse proves it. Willow Wealth removing a decade of
   performance data drew the harshest commentary in the dataset. Yieldstreet marking investor updates
   **"confidential"** so investors could not compare notes drove one investor to Facebook and Reddit,
   where he discovered the problem was systemic — and then filed an SEC complaint. **Opacity does not
   suppress churn; it delays and then concentrates it.**
4. **The feeling of access and status** — genuinely powerful, and orthogonal to returns. Fundrise,
   25 Jul 2026: *"the ability to invest in private companies like an insider has allowed me access
   similar to Wall Street's elite."* Yieldstreet's entire growth was built on *"Invest like the 1%."*
   **This is the acquisition driver, and it works right up until the first exit attempt.**
5. **Brand trust and an incumbent's balance sheet.** The 2025–26 M&A wave prices this directly: **Morgan
   Stanley acquired EquityZen** (closed 27 Jan 2026); **Schwab acquired Forge Global** ($660m, closed
   2 Mar 2026, after a **1-for-15 reverse split** to hold its listing); SAP bought Taulia; FIS bought
   Demica; Allica bought Kriya. **In every one of these categories the endgame was absorption by a
   trusted incumbent.**
6. **The advisor relationship.** CAIS reports an advisor **NPS of 74** — dramatically higher than any
   retail platform's consumer sentiment. Advisors stay because the platform removes work from them.

## 5.8 The winner sells operations, not access — and its DLT is in the back office

**iCapital** is the definitive counter-example to the democratisation thesis: it solved distribution of
alternatives to individuals at enormous scale **without a token**, by attacking paperwork.

**Scale, self-reported, 22 June 2026 [PRIMARY]:** **~$1.2 trillion** total assets serviced globally;
**$311bn+** alternative platform assets; **$288bn** structured investments and annuities; **$554bn**
client assets reported on. (It passed **$200bn** in platform assets in October 2024.)

> A separate reading of iCapital's disclosures gives **$945bn serviced / $257bn alternatives**. The
> figures differ by date and by definition (*serviced* vs *platform* vs *reported on*); both are recorded
> here rather than reconciled.

**What the product actually is.** Its VP of Product calls iCapital *"the Zapier of the alternative
investment universe."* **Warehouse clients are 80–85% of the business**, and the heavy lift is
**post-trade: K-1s and NAV reporting.** Its *Multi-Investment Workflow* (10 Oct 2024) exists because
*"advisors had to follow a multi-step process with individual subscription documents for each investment
product"*; it collapses them into **one trade order, one e-signature, one client communication.**

**Every acquisition is operations, not distribution:** Passthrough, Mirador, AltExchange, Parallel
Markets.

**And the moat is the reconciliation report.** Clients stay because *"clients don't have to change
anything or communicate anything"* — once K-1 pipelines, custodian feeds, NAV reporting and subscription
workflows run through one vendor, switching cost approaches infinity. **iCapital's moat is not its fund
shelf; it is the 2,498-of-2,500 K-1 exception report.**

### The DLT deployment

**[PRIMARY]** iCapital × **UMB Fund Services**, **22 June 2026** —
https://icapital.com/newsroom/press-releases/icapital-and-umb-expand-blockchain-enabled-network-for-alternative-investments-through-distributed-ledger-technology-integration/

- Targets **subscription processing, onboarding and reconciliation**, standardising data flows between
  **wealth managers, general partners and fund administrators** via a shared data model.
- **It is back-office infrastructure, not investor-facing.**
- **Brittany Haiser, Director, UMB Fund Services:** *"**subscription processing is at the top of the
  list**."*

**The largest distributor of alternatives to individuals on earth is adopting distributed ledger
technology to standardise subscription documents between fund administrators.** Not to fractionalise. Not
to build a secondary market. Not to reach new investors.

**This matches precisely what institutions said they wanted in the January 2026 EY survey** (settlement
speed 66% and rising, operational integration the #2 blocker, fractionalisation 26% and falling), and
what T. Rowe Price predicted: *"near-term adoption is unlikely to be driven by client demand… it will be
driven by cost pressure across intermediaries and distribution platforms."*

## 5.9 Moonfare — where the fee drag actually lands

Moonfare is the clearest illustration of feeder-structure economics and of a secondary market that exists
mainly as a marketing feature:

- **A fund posting a 19.7% IRR delivered a 2% IRR to the feeder-fund investor**, per an investor
  complaint — the gap being feeder fees, drawdown timing and cash drag.
- The secondary market **runs twice a year**, with a **€100,000 minimum**, a **5% seller fee**, and **no
  guaranteed fill.**
- Trustpilot: **3.7/5 from 6 reviews, none in the last 12 months, 34% one-star.**

**A secondary market that opens twice a year, charges the seller 5%, requires a €100k lot and may not
fill is not liquidity.** It is the same thing Todd Lippiatt called *"market access"* in 2019 (§3.7.2).

## 5.10 Republic's Mirror Tokens — the Web2/Web3 boundary case

Republic's **"Mirror Tokens"** offer retail exposure to private companies. Mechanically they are
**unsecured notes issued by RepublicX** whose payoff references the company's value — not equity, and no
claim on the issuer's shares. The product **retreated from Reg CF to Reg D before launch** and was
**opposed by the Crowdfunding Professional Association (CfPA)**.

**This is the same instrument class Commissioner Peirce flagged in July 2025** — a third-party-issued
claim referencing a security the issuer does not deliver, with the counterparty risk sitting on the
platform rather than the company. Exactly the OpenAI/Robinhood structure (§4.3), from a US Reg-CF-native
platform.

## 5.11 Invoice finance and trade finance

Documented in **§4.4.4** (Greensill, Trafigura) and **§4.5** (we.trade, TradeLens, Marco Polo, Contour).
The additional Web2 findings:

- **The working models do not underwrite the small party.** Taulia (SAP), C2FO, PrimeRevenue and Demica
  work because the financing rests on the **large buyer's** credit, approved through the buyer's ERP
  system. There is no need to verify the supplier, and therefore no need for a shared ledger. **The
  problem tokenization proposes to solve with cryptographic proof, these platforms solved with an
  accounts-payable integration.**
- **Where the model was stretched to finance the unverified party, it broke** — Greensill's "prospective
  receivables," Stenn's alleged fabricated invoices (Dec 2024 administration on HSBC's application).
- **MarketFinance/Kriya pivoted away** from marketplace invoice finance; Kriya was acquired by Allica.
- **Every consortium ledger died of insufficient counterparties, not insufficient technology.**

## 5.12 The 2018–19 real-estate crowdfunding wave — the historical rhyme

- **RealtyShares** — ceased new investment **7 November 2018** after failing to raise further capital.
- **Prodigy Network** — **CORRECTION:** there is **no verifiable SEC fraud action** against Prodigy
  Network or founder Rodrigo Niño. The enforcement here was **private litigation plus a March 2021
  Chapter 11**. Earlier drafts of this brief stated an SEC action; that was wrong.
- **iFunding** — collapsed amid investor litigation. **[UNVERIFIED as to figures.]**

**Fractional real estate sold to individuals over the internet, promising access and diversification,
failed at scale in 2018–19 before tokenization was a factor, and again in 2023 (PeerStreet, CrowdStreet)
without tokenization being a factor. RealT (§3.6) is the third iteration of the same pattern with a chain
attached.**

## 5.13 What the Web2 evidence establishes for the demand side

1. **Redemption is the moment of truth, and in 2026 an entire category failed it at once** — >$4.6bn
   trapped, ~$13bn requested across a dozen-plus funds, BCRED gated for the first time, SREIT suspended
   outright. Sternlicht: *"the issue we are addressing is not the real estate."*
2. **Where a real secondary bid appeared for gated assets it cleared at 22–25% discounts — and fewer than
   1% of holders took it.** Liquidity at an unacceptable price is not liquidity.
3. **Investors routinely do not own what they think they own, with or without tokens.** PeerStreet's
   "direct interest" notes were reclassified as unsecured. Linqto's customers held SPV interests.
   Republic's Mirror Tokens are unsecured notes. Fractional-share holders hold a claim on a broker.
4. **Platform failure is a distinct risk from asset failure, and it is expensive.** PeerStreet investors
   bore ~**9.5% of unpaid principal** in bankruptcy costs *before any credit loss*, and were still
   awaiting distributions two years on.
5. **The originator is where the money leaves** — Nightingale, Yieldstreet's ships, Greensill's
   receivables, iCap's funds.
6. **A regulator has already priced retail's capacity for this asset class at 10% of investable assets** —
   and the platform that actually paid its retail investors ~5% still exited the channel.
7. **Satisfaction sorts by cohort age, not by quality.** 4.2–4.5 pre-exit, 1.4–1.9 post-exit.
8. **Retention is operational** — distributions on time, replies when things go wrong, reporting that
   reconciles. Opacity delays churn and then concentrates it.
9. **The winner built a $1.2 trillion business by fixing subscription documents**, and is deploying DLT
   to fix them further — in the back office, where investors never see it.
10. **The endgame in every one of these categories was absorption by a trusted incumbent** — Morgan
    Stanley/EquityZen, Schwab/Forge, SAP/Taulia, FIS/Demica, Allica/Kriya.

---

# PART 6 — CROSS-CUTTING PATTERNS IN THE EVIDENCE

Observations that recur across all five parts. These are descriptions of the data, not recommendations.

## 6.1 Eight things every failure in this document has in common

**1. The chain never failed. The world did.**
Across the incidents documented here — Tether's reserves, iCap's Ponzi scheme, RealT's properties,
USDR's backing, Stream's undisclosed manager, Yieldstreet's ships, Greensill's receivables, Trafigura's
nickel, Qingdao's warehouse receipts, CrowdStreet's sponsor, Linqto's SPVs — **21 of ~22 RWA-specific
failures originated off-chain**, the sole exception being an oracle feed (Moonwell, ~$3.7m). Every other
loss originated in the originator, the servicer, the custodian, the asset or the law. The tokenized cases
and the non-tokenized cases are indistinguishable in this respect. **And the industry has run this
experiment before:** after the 2014 Qingdao warehouse-receipt fraud, the metals industry's answer was
digitisation (LMEshield, 2015). Nine years later the LME found bags of stones in a Rotterdam warehouse.
**Digitising the receipt never addressed whether anyone had opened the container.**

**2. "Liquidity" and "market access" were conflated, and a practitioner named it in 2019.**
Todd Lippiatt's *"what they were claiming as liquidity, is really market access"* is the founding
category error. Access is supply-side and can always be increased. Liquidity is demand-side and requires
a counterparty. Citi restated it in 2026 (*"tokenization… [does] not fundamentally guarantee liquidity or
create market makers"*), as did Securitize (*"it cannot manufacture liquidity"*).

**3. Off-chain covenants govern, and they are invisible on-chain.**
A mortgage no-transfer clause killed the flagship 2018 deal (Harbor/Hub at Columbia). A private company's
share-transfer approval right voided the flagship 2025 consumer product (OpenAI/Robinhood). A city
housing court diverted the rent stream of the largest tokenized real-estate portfolio (RealT). **Same
mechanism, seven years apart, on three continents of the problem space.**

**4. The demand blocker migrated from absent to central.**
It appears in none of the 2022 forecasts. By 2024–26 it is McKinsey's cold-start problem, JPMorgan's
*"lack of perceived value among traditional investors,"* Citi's *"the primary constraint is not
technology, but investor adoption,"* T. Rowe Price's *"near-term adoption is unlikely to be driven by
client demand,"* and the OECD's *"absence of a market."*

**5. Where regulation was removed as a constraint, volume did not appear.**
The EU DLT Pilot Regime: three authorisations, €11.9m of share issues, one €401 debt issue. The BIS's
largest-ever experiment: ~CHF 800,000 settled. Nine systemically important banks behind Contour:
60–70 transactions a month. **This is the strongest available evidence that regulation, though the
most-cited blocker, is not the only binding one.**

**6. The successful use cases are all operational, and none of them is an investment product.**
Repo collateral at trillions per month (JPM/Goldman/Broadridge). Tokenized MMFs as exchange margin
(BUIDL/USYC). Subscription-document standardisation in fund administration (iCapital/UMB). Stablecoins
for T+0 settlement and internal cash movement (88%/85% institutional interest). **The pattern is
consistent: tokenization has found product-market fit as plumbing between institutions, and has not
found it as a way to sell assets to people.**

## 6.2 The two-population finding

The evidence repeatedly separates into two distinct populations that are frequently discussed as one.

**7. Redemption is where the wrapper meets reality, and in 2026 the whole category met it at once.**
BREIT gated 15 months (2022–24); SREIT went from a 0.33% cap to **outright suspension** (29 Apr 2026);
BCRED gated for the first time; Apollo ADS paid 5% against 16.8% requested; Partners Group gated its
$8.6bn evergreen PE fund and its shares fell ~17%. **>$4.6bn trapped in Q1 2026 alone.** Sternlicht's
diagnosis — *"the issue we are addressing is not the real estate"* — is the general case: this is a
structural property of selling illiquid assets to people who can ask for their money back.

**8. The legal position is now settled, and it is not the one the marketing assumes.** Franklin
Templeton's audited accounts say the transfer agent has *"full and complete control"* of the records.
UNIDROIT says a change in token holdings is *"legally neutral"* toward the underlying unless other law
says otherwise. The SEC staff's January 2026 taxonomy identifies **four** shapes of "tokenized security,"
**only one of which makes the token the record**, and two of which expose the holder to a *third party's*
bankruptcy.

| | **Population A — the operational buyer** | **Population B — the retail/access buyer** |
|---|---|---|
| Who | Trading firms, protocol treasuries, fund administrators, custodians, corporate treasuries | Individuals, and the mass-affluent channel |
| What they want | T+0 settlement (66%, +23pp), collateral mobility (77%), internal cash management (85%) | Yield, access, fractional ownership |
| What they hold | $16.17B of tokenized treasuries across 62,959 holders (avg ~$257k); BUIDL $2.42B across 109 wallets | ~$143M of tokenized real estate; RealT's 14–22k holders at a $50 minimum |
| Rates it as important | Fractionalisation: **26%, second from last** | Fractionalisation: the headline pitch |
| Evidence of success | Repo at trillions/month; exchange collateral listings; iCapital at $1.2trn serviced | RealT in liquidation; Aspen Coin trading 23 units/day; OFN delisted for lack of volume |
| Failure mode | Operational/counterparty | Redemption, wrapper opacity, originator fraud |

**Josh Stein observed the disjunction in 2019:** *"The overlap between investors demanding tokens and
investors interested in security tokens was zero."* The 2026 data indicates the two populations are still
distinct, and that essentially all of the realised value sits with Population A.

## 6.3 What the asset classes that worked have in common

Ranking the on-chain categories by realised size against the properties of the underlying asset:

| Asset | Size (5 Aug 2026) | Already dematerialised? | Daily NAV? | Homogeneous? | Redeemable at par? | Deep off-chain market? |
|---|---|---|---|---|---|---|
| Stablecoins | $295.85B | Yes (bank deposits/T-bills) | n/a | Yes | Yes | Yes |
| Treasuries / MMFs | $16.17B | Yes | Yes | Yes | Yes | Yes |
| Gold | ~$4.4B | Partly | Yes | Yes | Yes | Yes |
| Private credit | ~$2B | No | No | No | No | No |
| Equities | ~$0.6B | Yes | Yes | Yes | No (wrapped) | Yes |
| **Real estate** | **~$143M** | **No** | **No** | **No** | **No** | **No** |

**Every column that reads "Yes" for treasuries reads "No" for real estate.** The size ordering follows
the property ordering almost exactly. The one partial exception — equities — is the category where the
wrapper problem is most acute (§4.3) and where interest fell 22 points in the 2026 survey.

## 6.4 The forecast-methodology finding

Of the major published forecasts, only **two** (Citi 2026 and Deloitte 2025) disclose a bottom-up
TAM × penetration model. The rest rest on:

- **A top-down GDP-share assumption** inherited from a WEF Global Agenda Council prediction — BCG's
  $16.1trn, the most-cited number in the sector.
- **An analogy to ETF adoption** — BCG × Aptos's $600bn.
- **A flat assumed CAGR** — McKinsey's 75%.
- **Undisclosed derivation** — Standard Chartered's $30.1trn.

And the two that *do* publish a model contain checkable problems: Deloitte's components sum to $3.44trn
against a $4trn headline, and its base year differs from Citi's by ~1,800x for the same asset class in
the same year.

**Meanwhile every official-sector body that examined the same question declined to publish a number at
all.**

## 6.5 The persistence finding

The 2018–20 wave and the 2024–26 wave share the same top-ranked causes. What has changed and what has
not:

| | 2018–20 | 2026 |
|---|---|---|
| Custody and institutional infrastructure | Immature | **Largely solved** |
| Regulatory clarity | Absent | **Substantially improved** (GENIUS Act, SEC Crypto Task Force, MiCA, DSS, Project Guardian) |
| On-chain cash leg | Absent | **Solved** — $295.85B of stablecoins |
| Awareness / education | A blocker (41%) | **Solved (9%)** |
| Venues / marketplaces | A blocker (45%) | **Largely solved (20%)** |
| **Secondary-market liquidity** | **Absent** | **Still absent** — 910 of 1,289 assets show zero weekly transfers |
| **End-investor demand** | **Absent** | **Still the top-named constraint by Citi, JPM and T. Rowe Price** |
| **Legal equivalence of token and asset** | **Unresolved** | **Still unresolved** — Peirce, July 2025 |
| **Off-chain covenant risk** | **Unaddressed** | **Unaddressed** — OpenAI/Robinhood, RealT |
| **Originator/servicer risk** | **Unaddressed** | **Unaddressed** — every incident in Part 4 |

**The blockers that have been fixed are the ones that were about the technology and the rules. The
blockers that remain are the ones that were about the asset, the counterparty and the buyer.**

---

# APPENDIX A — PRINCIPAL SOURCES BY PART

**Part 0 — market ground truth**
- rwa.xyz live dashboards (overview, treasuries, stocks, stablecoins), fetched 5 Aug 2026 — https://app.rwa.xyz/
- Forbes, "The Tokenized Asset Market Is $60 Billion. Most Of It Isn't Moving," 2 Jul 2026 — https://www.forbes.com/sites/astanley/2026/07/02/the-tokenized-asset-market-is-60-billion-most-of-it-isnt-moving/
- Citi Institute citing DefiLlama, Apr 2026; Bernstein via The Block, 22 Jun 2026

**Part 1 — institutional forecasts**
- BCG × ADDX, *Relevance of on-chain asset tokenization in "crypto winter"*, 12 Sep 2022
- BCG × Aptos × Invesco, *Tokenized Funds: The Third Revolution in Asset Management Decoded*, Oct 2024
- Ripple × BCG, *Approaching the Tokenization Tipping Point*, 7 Apr 2025
- McKinsey, *From ripples to waves / Tokenized financial assets: Moving from pilot to scale*, 20 Jun 2024
- Citi GPS, *Tokenization 2030: Wall Street On-Chain*, Jun 2026
- Deloitte Center for Financial Services, *Tokenized real estate*, 24 Apr 2025
- J.P. Morgan (Panigirtzoglou), 6 Aug 2025, via CoinDesk and The Block
- Moody's Ratings, 15 Jan 2024 and 9 Apr 2025, via CoinDesk and Ledger Insights
- BIS *Annual Economic Report 2025* Ch. III; Project Agorá; *Finternet* (WP 1178)
- IMF *Tokenized Finance* (IMF Notes 26/01, Apr 2026)
- IOSCO *Tokenization of Financial Assets* (FR/17/2025, 11 Nov 2025)
- FSB *The Financial Stability Implications of Tokenisation*, 22 Oct 2024
- OECD Business and Finance Policy Paper No. 75, 2025
- ESMA, DLT Pilot Regime review, 25 Jun 2025

**Part 2 — buyer surveys**
- Coinbase × EY-Parthenon, *2026 Institutional Investor Digital Assets Survey*, fieldwork 13–30 Jan 2026, N=351 — full PDF extracted
- Citi, *Securities Services Evolution 2025*, 2 Sep 2025, 537 respondents
- State Street, Oct 2025, via CoinDesk
- Practitioner quotes captured within Citi GPS 2026 (T. Rowe Price, Securitize, Blockstream, Brevan Howard)

**Part 3 — retail psychology and the STO post-mortem**
- The Block, "Harbor's mega dorm security token deal has been scrapped," 10 Apr 2019
- CoinDesk, "Tokenized Real Estate Falters as Another Hyped Deal Falls Apart," 26 Nov 2019
- CoinDesk, "Harbor Tokenizes Real Estate Funds Worth $100 Million on Ethereum," 16 Sep 2019
- Cryptopolitan, OpenFinance delisting notice, 23 Apr 2020
- iCap Chapter 11 completion / Ponzi ruling, PR Newswire; Washington DFI Statement of Charges, Feb 2026
- STO Market listing data for Aspen Coin (ASPD), retrieved 5 Aug 2026
- Outlier Media, Michigan Public and the Roosevelt Institute on RealT, 2025–26
- CoinDesk, USDR depeg, 11 Oct 2023
- FCA, *Expectations of firms offering fractional shares*, 1 Dec 2023
- ASIC/ASX CHESS coverage (itnews, henricodolfing case study, AFR)

**Part 4 — trust and verification**
- **Franklin OnChain U.S. Government Money Fund, Form N-CSR (FY ended 31 Mar 2026), filed 28 May 2026, Note 4 "Use of Blockchain"** — https://www.sec.gov/Archives/edgar/data/1786958/000113322826008451/fousgmf-efp24660_ncsr.htm
- **SEC staff, "Statement on Tokenized Securities", 28 Jan 2026** (the four-way taxonomy)
- SEC Commissioner Hester M. Peirce, *Enchanting, but Not Magical*, 9 Jul 2025
- **UNIDROIT Principles on Digital Assets and Private Law (adopted 10–12 May 2023), Principle 4 and commentaries 4.5–4.14** — https://www.unidroit.org/wp-content/uploads/2024/01/Principles-on-Digital-Assets-and-Private-Law-linked-1.pdf
- UK Property (Digital Assets etc) Act 2025 (Royal Assent 2 Dec 2025, 2025 c. 29)
- **PCAOB Office of the Investor Advocate, Investor Advisory on Proof of Reserve reports, 8 Mar 2023**
- **Grant Thornton, Independent Accountants' Report to Circle, 2 Mar 2023** (reserve banks: Silvergate, SVB, Signature)
- Tether transparency page (BDO Italia, ISAE 3000R) and the BDO Tether Gold report, 31 Mar 2025
- CFTC order against Tether, 15 Oct 2021; NYAG settlement, 23 Feb 2021
- SEC v. YieldStreet, 12 Sep 2023
- CFA Institute, *Tokenized Equities: Evolution or Illusion*, 11 May 2026
- OpenAI statement re Robinhood tokens, 2 Jul 2025, via CNBC and CryptoSlate
- Verra, "Verra Addresses Crypto Instruments and Tokens", 25 May 2022; CarbonPlan, "Zombies on the blockchain", 7 Apr 2022; Guardian/Die Zeit/SourceMaterial, 18 Jan 2023; LA Times on Kariba, 17 Oct 2025
- Court records: Trafigura v Gupta (judgment 30 Jan 2026, Saini J); Hin Leong; Qingdao/Dezheng; Access World; LME
- Chainalysis, crypto crime report, 2026
- GTR, Trade Finance Global, Ledger Insights, Supply Chain Dive on we.trade / Marco Polo / Contour / TradeLens

**Part 5 — Web2 platforms**
- **Bloomberg via WealthManagement.com, "Private Credit Funds Trap $5 Billion as Investors Rush for Exit", 26 Mar 2026**
- CNBC, 23 Jun 2026, on Apollo ADS and BCRED gating; Reuters/Bloomberg on Partners Group, 3 Jun 2026
- AltsWire and Bisnow on Starwood SREIT's suspension, 29 Apr 2026; InvestmentNews on BREIT
- **In re Peer Street, Inc., Case No. 23-10815 (LSS), D. Del. — Amended Combined Disclosure Statement and Joint Chapter 11 Plan, Docket 1049-1, 24 Apr 2024** — https://cases.stretto.com/public/x247/12208/PLEADINGS/1220804242480000000018.pdf
- My Money Blog investor post-mortems on PeerStreet, 19 Mar 2025
- Linqto Chapter 11 filing coverage; InvestmentNews on the FINRA investigation
- SEC v. YieldStreet, 12 Sep 2023; Willow Wealth rebrand coverage
- FCA PS19/14, 4 Jun 2019
- iCapital press releases (Oct 2024 workflow; 22 Jun 2026 UMB DLT integration); WealthManagement.com
- Trustpilot and BBB records, retrieved 5 Aug 2026

---

# APPENDIX B — EXPLICITLY UNVERIFIED (do not rely on without further checking)

**Forecast literature**
- The **WEF Global Agenda Council** source underlying BCG's $16.1trn (commonly dated 2015, "10% of global
  GDP by 2027"). BCG's chart source line is verified; the WEF original is not.
- BCG 2022 Figure 1 **category-to-value mapping** (values and total are verified; the mapping is inferred
  from chart stacking order).
- **Citi GPS 2023 methodology** — only Citi's own 2026 restatement of the $4–5trn figure is verified.
- **Standard Chartered $30.1trn methodology** — the press release discloses no derivation.
- **McKinsey's implied 2024 base figure** — the ~$70bn back-calculation from its 75% CAGR is arithmetic
  inference, not a McKinsey statement.
- **PwC AWM 2024** $40bn → $317bn by 2028 — verified only through secondary reporting.
- **Bain × JPMorgan $400bn** publication date.
- **Moody's verbatim quotes** — accessible coverage paraphrases only. The **name of the downgraded
  tokenized money market fund** is not in accessible sources.
- **S&P** stablecoin stability assessment framework details.
- **BIS/CPMI** October 2024 G20 report body; **BIS Finternet** (WP 1178) body.
- **ECB** Projects Pontes and Appia; the speaker of the 23 Mar 2026 ECB tokenisation speech.
- **MAS Global Layer One** whitepaper contents.
- **SWIFT's** own tokenization-interoperability findings — not verified at all.

**Part 3**
- **Aspen Coin raise close date** — sources conflict between October 2018 (contemporaneous press) and
  3 October 2019 (STO Market listing page, possibly reflecting the later Securitize/Tezos migration).
- **tZERO volume and financial figures** (sub-$1m monthly early volumes; $200m Q3 2024; $5m revenue /
  $15m loss 2024) come from an independent analyst newsletter, not audited filings.
- **RealT final recovery to token holders.** Verified: distributions stopped, rent legally diverted to
  escrow (~$640k), 300+ properties facing tax foreclosure, fiduciary appointed 22 Apr 2026, liquidation
  announced 2 Jul 2026. **Not verified: what token holders ultimately receive.** The "$45 per investor"
  figure is a comparison of the escrow balance to the investor count, not a determination of recovery.
- **RealT investor count** — reported as a 14,000–22,000 range; not independently confirmed.

**Part 4**
- **Qingdao (2014), Hin Leong, ZenRock and Agritrade (2020)** — named as a category; specific figures not
  verified in this pass.
- **Greensill figures** ($850m Bluestone, $7.4bn GFG exposure, $5bn insured, >$10bn Credit Suisse funds,
  ~$900m UBS provision) come from an analyst newsletter corroborated by FT and BankingDive headlines;
  **FT article bodies were not retrievable.**
- **Trafigura** — Reuters body not retrievable; the $577m charge is corroborated across Mining.com, GTR
  and FT headlines.
- **Mazars/Binance proof-of-reserve withdrawal (Dec 2022)** — described from general knowledge of the
  episode; **primary contemporaneous sourcing was not retrieved in this pass.**

**Part 5**
- **CrowdStreet/Nightingale** — the ~$63m figure, the CEO resignation and subsequent enforcement or
  criminal outcomes were not primary-sourced in this pass.
- **iFunding** — named as a documented category; figures not verified. **RealtyShares** cessation date
  (7 Nov 2018) is verified; recovery figures are not.
- **BCRED's fund size** is reported as **$79bn (CNBC)** and **$45bn (Yahoo Finance)** for the same June
  2026 event. **UNRESOLVED** — likely total vs net assets.
- **Partners Group** — exact cap terms and request percentage (Reuters/Bloomberg paywalled). The $8.6bn
  size, the 3 Jun 2026 date and the ~17% share move are corroborated across three outlets.
- **Trustpilot star distributions** are point-in-time (5 Aug 2026) and, as noted in §5.7, structurally
  biased by cohort age. Distressed platforms also attract **recovery-scam spam reviews** that narrate a
  loss and then advertise a "forensic recovery group"; these were disregarded.
- **Not obtained:** iFunding; SeedInvest closure; Roofstock; Rally; Otis; Vinovest; Collateral UK;
  ThinCats; Percent scale and defaults; Groundfloor and Masterworks BBB figures; Forge/EquityZen bid-ask
  spreads, minimums and settlement times; Lendy and FundingSecure recovery amounts; Republic/INX deal
  date and price; Linqto's numeric recovery percentages and markup figures.

### Corrections made during research — earlier drafts of this brief were wrong on two points

1. **Prodigy Network.** There is **no verifiable SEC fraud action** against Prodigy Network or founder
   Rodrigo Niño. The enforcement was **private litigation plus a March 2021 Chapter 11**. An earlier
   draft stated an SEC action; that was incorrect and has been corrected in §5.12.
2. **Funding Circle's retail exit.** The retail platform closed permanently in **March 2022**, not 2020
   (April 2020 was a pause). It had delivered ~5% net returns to some 90,000 investors and still
   concluded retail lending was unsustainable.

### Searched for and NOT found — worth recording as negative results

Despite dedicated searching, **no** verifiable instance was found in 2025–26 of: a **tokenized-fund NAV
failure**; an **RWA issuer insolvency**; a **falsified RWA proof-of-reserve**; or a **published
third-party tally** (Galaxy, Messari, Chainalysis) of RWA-specific losses split by chain versus off-chain
cause. The 21-of-22 split in §4.6 is this document's own classification, not a cited industry statistic,
and should be described as such.

**General**
- Where this document reports a *ranking* from the Coinbase × EY-Parthenon hurdles chart, the **ordering
  is verified** but eight of the twelve **percentages were rendered as graphics and could not be
  machine-extracted**. Marked [PARTIAL] in §2.1.

---

# APPENDIX C — METHOD

Retrieval was performed on 5 August 2026 by direct page fetch, a Jina-Reader-over-DuckDuckGo fallback
after the session's web-search quota was exhausted, and PDF text extraction for primary reports. Live
market data was taken from rwa.xyz dashboards on the same date. Where a primary document was paywalled
(FT, The Block, Reuters, some consultancy PDFs), the figure is attributed to the reputable secondary
source that carried it and tagged **[SECONDARY]**.

Domains identified as AI-generated SEO content farms were excluded on sight; the list is in the front
matter. This exclusion materially reduced the apparent volume of available sources on tokenized real
estate and tokenized treasuries in particular, where such sites dominate search results and publish
confident, uncited statistics.
