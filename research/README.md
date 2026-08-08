# Research base — Cleanverse / Monad / RWA

Executing `goal.txt`. Research only — no conclusions, no idea selection, no building.
Started 2026-08-05.

**Notion base:** [Cleanverse × Monad — RWA Research Base](https://app.notion.com/p/3b39c0ce787681f3ac10e4a1b5bdad57)
→ [Research Findings database](https://app.notion.com/p/0693aba5f463415286406bf3003df6d0) — every
atomic, decision-relevant fact with source, date, and a verification status
(Chain-verified / Primary source / Reported claim / Unverified / Verified negative).
These local files remain the full source of record; Notion is the queryable index.

## Status — ALL WORKSTREAMS COMPLETE (2026-08-05)

| # | Workstream | Output | Size |
|---|---|---|---|
| 01 | Web3 RWA protocol landscape | `01-web3-rwa/protocol-landscape.md` | 7,658 lines · 954KB · 984 URLs |
| 01 | RWA code on GitHub | `01-web3-rwa/github-code-mining.md` | 3,152 lines · 280KB |
| 02 | Cross-ecosystem RWA map | `02-ecosystems/ecosystem-rwa-map.md` | 3,056 lines · 414KB · 388 URLs |
| 03 | Web2 demand + user psychology | `03-web2-psychology/demand-side-and-psychology.md` | 2,957 lines · 195KB |
| 04 | Funding data | `04-funding/rwa-funding-data.md` | 1,043 lines · 137KB · 21 tables |
| 05 | YouTube mining | `05-video/youtube-mining.md` | 1,606 lines · 60 transcripts |
| 06 | Cleanverse capability limits | `06-cleanverse/cleanverse-capability-reference.md` | 1,710 lines · 121KB |
| 06 | Cleanverse on-chain facts | `06-cleanverse/onchain-contract-facts.md` | main-thread, chain-verified |
| 07 | Monad capability limits | `07-monad/monad-capability-reference.md` | 1,058 lines · 557 table rows |
| 08 | Twitter / X | `08-social/twitter-findings-main.md` | main thread |
| 08 | Reddit sentiment | `08-social/reddit-sentiment.md` | 3,626 lines · 539KB · 120 threads |
| 09 | Regulatory landscape | `09-regulatory/regulatory-landscape.md` | ~3,000 lines · 223KB · 187 URLs |
| 09 | GL1 programmable compliance | `09-regulatory/gl1-programmable-compliance.md` | + full white paper in `_raw/pdf/` |
| 10 | Product / UI-UX teardowns | `10-uiux/product-teardowns.md` | 2,516 lines · 59 screenshots |
| 11 | Competitors | `11-competitors/` | 2 files, main thread |

`_raw/` holds 60 YouTube transcripts, cloned RWA repos, 59 UI screenshots, Jina page captures,
the GL1 white paper PDF + extracted text, and `TOOLING-NOTES.md` (verified working commands —
read it before touching any channel).

### Incident recorded

The session scratchpad is **shared between all sibling agents**. The Reddit agent, not knowing
this, deleted two generically-named files (`part2.md`, `part3.md`) belonging to a sibling. The
ecosystems agent confirmed the loss was not its own — its scratch files were namespaced and its
output was rebuilt incrementally. **Net data loss: none confirmed.** All agents were
subsequently instructed to namespace scratch files and save output incrementally.

## Early findings worth carrying forward

1. **The market is $37.45B and it is barely growing in value.** Verified at source
   ([rwa.xyz](https://app.rwa.xyz/networks), 2026-08-05): Distributed Asset Value **$37.45B,
   up only +1.45% in 30 days**, while **holders grew +52.51% to 1,589,077**. Roughly 550,000
   new holders brought almost no new capital. The widely-quoted "53% growth" means the
   opposite of how it reads.
   Represented Asset Value is **$419.71B — 11× the distributed figure**, so most assets
   described as tokenized are not actually distributed on-chain.
   **Tokenized US Treasury funds are ~$16.2B of the total (~44%)** — verified: USYC $3.0B,
   BUIDL $2.7B, USDY $2.2B, iBENJI $1.7B, JTRSY $882M, then a tail. **Top four issuers hold
   $9.6B.** Stablecoins are counted separately at $295.85B and excluded from the RWA total.
   **The largest tokenized real-estate asset on earth is $27.34M**; the whole real-estate
   category is ~$143M, mostly on Stellar and Hedera.
2. **ERC-3643 / T-REX carries $32B of the ~$37B market and is open-source and free.**
   The permissioned-token primitive is commoditised. Anything selling "we can gate a transfer"
   as proprietary infrastructure competes against free. (`11-competitors/`)
3. **Monad's real RWA gap is compliance, not assets.** Monad carries ~$162M RWA (~19% of chain
   TVL) — but has **no ERC-3643/T-REX, no Chainlink ACE, no Securitize or Tokeny, no on-chain
   KYC, no tokenized equities, no Ondo/BUIDL/BENJI**. Custody, screening analytics, FX/gold
   oracles, NAV/PoR feeds and native CCTP USDC *are* live. (`07-monad/`)
4. **Robinhood leads on tokenized-asset count (1,912)** — ahead of Ondo, Dinari and every
   crypto-native platform, from a standing start ~12 months ago. Distribution is beating
   issuance infrastructure.
5. **Cleanverse has zero X presence.** No account exists. Every claim it makes is currently
   unverifiable through community signal.
6. **Pharos Network is the closest direct competitor** — an L1 for RWA/RealFi with ZK-KYC/AML
   built in, 30k TPS, ex-Ant Group founders, and official Circle USDC + CCTP.
7. **XRPL shipped a credential-gated Permissioned DEX in mid-2025** — the CVI-gated trading
   primitive already exists in production elsewhere.
8. **Notabene already owns the positioning** — "the open trust layer for global payments" — and
   is the Travel Rule incumbent Cleanverse's CCP would have to displace.
9. **"No KYC" is used as a marketing feature** by consumer DeFi apps. A compliance-native
   consumer product runs against the prevailing consumer preference.

10. **Cleanverse has no findable funding — a verified negative, not an unsearched gap.** SFA
    registry, own site, launch press release, Crunchbase and news all checked. UEN 202505775N,
    founder Charles Huang, Singapore HQ + HK + South Korea, under a year old. Its Singapore
    Fintech Association membership shows **Expired 08/26**. Its own press release carries no
    "backed by" language. (`04-funding/`)
11. **Pharos is funded at a different order of magnitude** — $44M Series A at a **$1B
    valuation** (8 Apr 2026), $52M total; seed co-led by Hack VC and Lightspeed Faction, with
    Sumitomo, Chainlink, Flow Traders and SNZ. Circle USDC + CCTP on mainnet confirmed 29 Mar
    2026, ten days before the round. Its ZK-KYC claim is company-stated and not independently
    verified.
12. **Monad raised $225M Series A at ~$3B** (Paradigm; Electric, Greenoaks, Coinbase Ventures,
    Castle Island, Jump). **No sized ecosystem fund is verifiable** — the `/ecosystem-fund`
    page 404s and Monad's own `llms.txt` names none. Cumulative totals conflict across three
    sources ($248M / $244M / $431.5M); all recorded, one marked unconfirmed.
13. **MANTRA launched a $108,888,888 ecosystem fund on 7 Apr 2025 — eight days before $OM
    collapsed ~90%.** It had raised $11M (Mar 2024, Shorooq lead). Laser Digital and Shorooq
    both faced scrutiny over pre-crash token movements; both denied it, no enforcement found —
    recorded as contested. Layoffs Jan 2026, absorbed by Inveniam Jun 2026.
14. **Public markets are not confirming private RWA marks.** A repeating 2026 pattern: BitGo
    listed 13× oversubscribed then fell below issue price; the Monad TGE traded −15% vs
    premarket; Securitize is −40%. Copper is exploring a sale at **~$500M against $791M
    raised**. Private RWA valuations rose all window; public marks did not follow.

### The demand-side picture (03-web2-psychology) — the most decision-relevant workstream

Recorded as findings, not conclusions.

- **BCG's $16.1T-by-2030 forecast published a 2026 waypoint of $5.2 trillion. Actual: $37.38B
  — a ~139× miss, four years early.** BCG walked it to ~$7.5T with no erratum. Deloitte's
  real-estate forecast has two arithmetic errors. **FSB, IOSCO, BIS, IMF and OECD all decline
  to forecast**; the OECD analyses *"the absence of a market."*
- **The binding constraint is demand, not regulation — and that has been tested.** Citi: *"the
  primary constraint is not technology, but investor adoption."* JPMorgan: *"a broader lack of
  perceived value among traditional investors."* Where regulation *was* removed — the EU DLT
  Pilot Regime — **three firms used it**, totalling €11.9M of shares and one €401 debt issue.
- **EY-Parthenon, Jan 2026 (N=351): institutional interest in tokenized real estate FELL 22pp
  to 14%.** Equities −22pp, commodities −26pp. **Fractionalisation fell 22pp to 26%, second
  from last.** Interest rose only for MMFs (+26pp), corporate bonds (+22pp), govt bonds (+19pp).
- **Tokenized treasuries are collateral, not an investment.** BUIDL's top holders are Ondo and
  Ethena — other protocols. Tokenized real estate is ~$143M against $16.17B of treasuries, a
  **113:1 ratio**.
- **The 2018 wave died of demand, not technology.** Harbor's CEO: *"The overlap between
  investors demanding tokens and investors interested in security tokens was zero."* Harbor's
  flagship $100M deal, iCap Equity, was later found to be a Ponzi since 2018.
- **The legal question is settled against the marketing.** Franklin Templeton's *audited*
  N-CSR: records are *"under the full and complete control of the Fund's transfer agent."*
  UNIDROIT: a token transfer is *"legally neutral"* toward the underlying.
- **Attestations are not safety signals.** Circle's Grant Thornton attestation (2 Mar 2023)
  was accurate and listed reserves at Silvergate, SVB and Signature — all three failed within
  8–10 days. **21 of ~22 RWA incidents failed off-chain.** After Qingdao's fake warehouse
  receipts the industry built LMEshield; nine years later the LME found bags of stones.
- **2026 gating wave:** >$4.6bn trapped in Q1, ~$13bn requested. BCRED gated for the first
  time, SREIT suspended outright. Where real secondary liquidity appeared it cleared at
  **22–25% discounts** and drew **<1%** of holders.
- **The winner sells operations, not investor-facing product.** iCapital ($1.2T serviced) is
  *"the Zapier of the alternative investment universe"*; its DLT rollout is back-office
  subscription processing.

### The two post-mortems that define the category's credibility problem

- **RealT / RealToken — liquidating a $140M portfolio** (WSJ, 28 Jul 2026). Paid 10–15%
  "rental" returns on verified-vacant houses **and on 20 properties it did not own**; 2,700
  wallets still being paid; 500 French investors ($34M) filing criminal action.
  **The token ledger was accurate throughout. The link to the asset was fiction.**
- **MANTRA — "there were no actual assets tokenized on Mantra… total value locked is like $4
  million, and that's just a DEX"** against a $6–8B market cap and an announced $1.5B of
  DAMAC/Dubai real estate. An ERC-20 mintable 1:1 onto the new L1 voided the L1's lockups;
  90% of supply sat in 15–20 accounts; the DAO vote approving it had **91 votes**. Coffeezilla
  got the founder to concede on camera that routing OTC proceeds to market makers *"is pumping
  the price. Yes or no?" — "Sure. Yes."*

Both are the same failure: perfect on-chain bookkeeping over an absent or misrepresented
off-chain asset. Consistent with the finding that **21 of ~22 RWA incidents failed off-chain**.

### The ecosystem survey (02-ecosystems) — the headline numbers are mostly artifacts

- **The $419.71B "Represented Asset Value" is 90.4% one asset** — Broadridge DLR on Canton,
  where **$379.44B is Broadridge's *daily repo turnover* sitting in an asset-value field**,
  with zero holders and zero transfer volume. Avalanche's $11.41B is **83% one Arizona
  copper-gold token held by 3 wallets that has never moved**. Provenance's $20.8B is Figure's
  own loan book, **0.105% of it transferable**. **Distributed value ($37.45B) is the only
  comparable figure**, and Ethereum is 45.7% of it.
- **Both self-declared RWA chains fail inspection.** **Injective holds $598** of tokenized RWA
  (rwa.xyz $0, DefiLlama $598, 523.9 USDY in the bank module) against an "$11 billion issued"
  claim; its real business is synthetic USDC-settled perps. **Plume** has $118M and a genuinely
  verified **SEC transfer-agent registration** (Kimber Transfer Agency LLC, 2025-09-26) — but
  **$54/day in chain fees**, stablecoins **−92.4%** YoY, and an Apollo vault holding $100,100.
- **Compliance primitives are not scarce — adoption is.** Nine of twenty chains ship native
  transfer control; **only three have a named production issuer using it** (Stellar/Franklin
  Templeton, XRPL/Ondo, Hedera/Archax). Algorand has had Freeze + Clawback since 2019 and fell
  **#8 → #19**. XRPL's permissioned DEX is *"live but empty."* **Tezos wrote TZIP-15 and then
  withdrew it.**
- **Identity is the real gap.** Every chain can freeze or seize. Almost none can tell the chain
  *who the counterparty is*. Across twenty ecosystems, **only Provenance's Attribute+Name
  modules and XRPL's Credentials** are native production identity registries a transfer check
  can consult. This is why Cleanverse's `getAPassData` + `Policy.canTransfer` sit in the scarce
  half rather than the commoditised half.
- **Three widely-cited partnerships are actively refuted**, not merely unverified:
  **SWIFT↔Hedera, DTCC↔Hedera, Nomura/Laser Digital on Avalanche Evergreen.**

### Reddit (08-social) — 111 searches, 2,541 posts, 120 threads read in full

- **KYC hostility is the largest signal in the corpus by an order of magnitude.** The five
  biggest threads are all KYC threads (4,645 / 1,578 / 1,080 / 939 / 827 pts). Nothing about
  RWA yield or TVL comes close. Hostility is **practical, not ideological** — data-breach risk
  first, then "KYC is used to gatekeep me out". Pro-KYC comments score in the triple digits and
  never win a thread.
- **The "No KYC as a feature" premise, quantified.** Same year, same platform: r/defi *"Suggest
  some non-kyc crypto cards"* = **265 pts / 197 comments**; the best pro-permissioned post found
  (r/BASE, *"Identity is the new Liquidity"*) = **14 pts / 10 comments**. ERC-3643 and zkKYC
  posts run **2–15 points** with near-zero replies.
- **Almost nobody reports using these products.** "Which should I buy" outnumbers "here's what
  happened when I used it" ~20:1. **Zero substantive first-person accounts for Centrifuge,
  Goldfinch, Maple, Plume, Polymesh, tZERO or Securitize.** Lofty has the most (6–11% realised,
  squatters, missing K-1s, no exit liquidity — *"everything blockchain about this is
  decorative"*). An r/Ondo user found products with *"20 or 30 holders."*
- **"Do I actually own anything?" is unrebutted.** #1 objection in every non-crypto sub, top-3
  in crypto subs, and **no thread where a defender closed the argument** — which matches the
  legal record exactly.
- **RealT has overtaken MANTRA as the reference failure**, because it failed *operationally*:
  Detroit's largest-ever nuisance-abatement suit (Jul 2025) → payments stopped, 300 properties
  near tax foreclosure (Mar 2026) → fiduciary takeover of ~700 properties (May 2026) → $140M
  liquidation and the WSJ investigation (Jul–Aug 2026).
- **r/Monad has no RWA signal** — it is airdrop-grievance content. The one hypothetical RWA
  question drew: *"Why wouldn't the banks just build their own? Software is not a moat
  anymore… there's no users, no one cares, it would be dead in the water."*
- **Shill map:** r/RWATimes is a single-bot content farm (158 posts); r/Hedera, r/algorand,
  r/XRP and r/solana RWA posts are TVL-milestone tribalism; r/ethtrader is tip-farming.

### Product reality (10-uiux) — 21 teardowns, 59 screenshots, all judged visually

- **The compliance gate is one-sided.** Anchored (issuer) prohibits **22 jurisdictions
  including the entire US and Canada**, requires KYC/KYB with human review and
  professional-investor proof. **Monday Trade — where those exact tokens trade — asks for
  nothing.** No country, no attestation, no modal; the whole eligibility surface is one line of
  10px grey text with a typo. Compliance is enforced at issuance and evaporates at secondary.
  **Centrifuge is the only one of 21 products that draws this two-tier structure explicitly.**
- **Copyable best practice already exists**, spread across five products: Midas's named-
  jurisdiction eligibility modal; Ondo putting the Reg S restriction *inside the order ticket*;
  Centrifuge and Superstate making Eligibility/Domicile/Structure/Licence ordinary fact-table
  rows next to APY; **Spiko** publishing ACPR/ORIAS licence numbers with the regulator's own
  verification URLs and stating KYC duration ("under 5 minutes" — the only product of 21 that
  does); Masterworks selling the restriction as status. Nobody has assembled them.
- **Category-wide blind spots:** nobody explains what the displayed price *is* (Monday Trade
  shows three different AAPL prices on one screen), nobody explains the insolvency waterfall,
  and **1 of 21 products ships any accessibility affordance**.
- **Pharos's own proof band fails inspection** — leads with "3B Testnet Users", and lists
  auditor SlowMist under "Custody & Security", meaning no custodian exists.

### The regulatory picture (09-regulatory)

- **MAS's Global Layer One published a "Programmable Compliance" white paper on 22 Jun 2026**
  ([global-layer-one.org](https://www.global-layer-one.org/)) — the single most relevant
  document found in this entire run. It specifies the **STAR framework**, plus **Policy
  Wrapper, Policy Manager, Compliance Rules Engine, Identity Manager, Administrative Control**,
  with a **Transaction Envelope** and **Compliance Attestation** as interoperability
  primitives. Names Chainlink ACE, GLEIF vLEI, BIS Project Mandala and ERC-3643 as prior art.
- **Cleanverse is a listed member of the ERC3643 Association** (Blockchain & Web 3 category,
  alongside DTCC Digital Assets, ABN AMRO, GLEIF, ANNA, 21X, Deloitte) — while its A-Token
  does not implement the standard. Roadmap signal or positioning claim; ask them.
- **Singapore closed the light-touch route.** MAS killed the 3-tier RMO proposal on 26 Jun
  2026. The DTSP regime (30 Jun 2025, no transition) means a Singapore firm serving only
  offshore digital-token customers needs a licence MAS grants only in *"extremely limited
  circumstances."* Directly relevant to Cleanverse's own structure.
- **Travel Rule: obligation without supervision.** FATF's 7th update (16 Jul 2026) — 83% of
  jurisdictions have the law, but **60% of those where it is in force have never taken a single
  enforcement action.** The EU TFR has **no de minimis for crypto** (vs €1,000 for fiat), and
  Art 14(4) expressly permits off-chain transmission — the legal basis for every Travel Rule
  protocol.
- **The SEC is isolating tokenized securities.** Atkins, Mar 2026: *"only one crypto asset
  class remains subject to the securities laws: digital securities, namely traditional
  securities that are tokenized."* Relief is flowing everywhere except this category.
- **The EDPB's final blockchain guidelines (7 Jul 2026) reportedly treat hashes as personal
  data** — which would break the on-chain KYC-hash pattern that A-Pass uses. Flagged as
  reported; needs primary verification.
- **ERC-3643 has zero regulatory standing anywhere**, and a smart contract is not what makes a
  restriction binding (UCC §8-204: ineffective against a person without knowledge unless the
  registered owner was notified).

**Two corrections carried in that document:** the widely-circulated MAS S$4.8m fine against
three DPT providers (Mar 2026) is **not on the MAS enforcement register — do not repeat it**;
and Liechtenstein's TVTG gives **no EEA passport and no ongoing supervision**, contrary to how
it is marketed. A cluster of SEO-generated "regulatory tracker" domains that rank on these
queries and cite nothing are named and excluded.

### On-chain private credit is in wind-down, and the public data hides it

- **Goldfinch is formally winding down.** GIP-87 passed 23 Jun 2026, 100% YES. Eight pools,
  **$53.82M outstanding, zero performing.** Addem ($8M) and Lend East ($7.45M) in outright
  default; $38.37M in restructuring. Plus a $330K hack on 2 Dec 2025.
  **DefiLlama's $56.1M "borrowed" line dropped to $0 the day after the vote** — an accounting
  change, not repayment. Anyone reading the public data sees a clean book.
- **TrueFi no longer exists** — rebranded Brila Finance 5 Mar 2026, BVI foundation wound up,
  Panama entities formed, and the TRU→BRLA migration portal **closed in Q2 2026 leaving
  unmigrated TRU stranded.**
- **Maple's insurance was denominated in its own token.** Orthogonal alone was $36M across 8
  loans (~30% of the protocol), 80% loss to M11 USDC LPs, and **Pool Cover fell below $2M
  because it was held in MPL.** Total defaults $54M = 66% of outstanding. Live litigation:
  Core Foundation won a Cayman injunction (26 Sep 2025) alleging Maple impaired **$150M+** of
  lender BTC — unresolved. Note syrupUSDC is ~$191.8M on Monad.
- **Headline AUM is systematically inflated.** Maple claims $4.31B by adding $1.90B of
  *borrower collateral* to $1.54B of loans. Centrifuge simultaneously reads $1.63B / $1.8B /
  $746M across three sources. Clearpool's clean $20.95M is **98.8% a Flare T-bill pool** — its
  actual uncollateralised loan book is **$256,219, down 98.99% from ATH**.

### The bear case, in the words of the category's own bulls

- Ondo's CSO: *"Tokenization doesn't magically create liquidity… 80% of what you see out there
  can be discounted."*
- RWA.xyz: *"there's a supply glut… it's a PvP game — we're attacking the same capital that's
  already on the blockchain,"* with a stated **2–4 year window** before "it's time to look in
  the mirror."
- Chainlink's Nazarov (Aug 2024): RWAs would flip crypto for total value in 1–3 years —
  falsified by ~2 orders of magnitude.
- Plume repeats MANTRA's pattern in miniature: **"$5B pipeline" vs "$170M live."**

**Unresolved tension across the whole video corpus:** the stated success condition is
*invisible rails* — De Bode, Pharos, DTCC and Centrifuge all say users must not know it is a
blockchain — which directly contradicts the stated user benefit of self-custody, composability
and permissionless transfer. Nobody resolves it on camera.

### The Cleanverse stack, as measured rather than as advertised

Recorded as findings, not conclusions. All chain-verified.

- **Production does not exist.** `api.cleanverse.com/api/{skills,cooperate}` returns HTTP 500
  `SYSTEM_ERROR / No static resource`. All 8 configured chains are testnets.
- **An A-Pass cannot be self-issued on Monad.** Registration rejects Monad outright
  (`BIZ_008 Unsupported chain types: monad`); on any other chain a fresh wallet dies at
  `POINTS_001 Financial authentication information not found`. Without an A-Pass no A-Token
  can be held, sent or received — proven on-chain by a `NoAPass` revert. This, not missing
  API credentials, is the real blocker.
- **The A-Token rules engine does not work as documented.** Against a live tier-50 holder,
  29 of 30 rule-bearing Base A-Tokens reject with `ComplianceFailed` while 13 of 16 rule-free
  ones allow. Even the maximally permissive rule `{"","",0,0}` rejects tier 50. Consistent
  with 0 of 30 Monad A-Tokens carrying any rule.
- **No licence anywhere.** MAS returns zero for `cleanverse` and for its former name
  `firstkyc`. Regulated status is disclaimed in Cleanverse's own ToS. No audit, ~5 people.
  **Gateway Network, Clean Payment Rails and Agent Skill Framework have no product surface.**
  CVI and CVA reduce to A-Pass and A-Token.
- **Three API surfaces, not two** — the third is an undocumented ClevrGo magic-link BFF,
  which is where A-Passes are actually issued.
- **The one primitive that genuinely works is undocumented:**
  `Policy.canTransfer(token, from, to, amount)` at `0x36489be45fa84f70a0c2bdb11d824be608cb12dd`
  — public, free, uncredentialed, exact — plus `APass.getAPassData(address)`, which lets a
  contract enforce tier and group directly and sidestep the broken rules engine entirely.

### Corrections already applied

- **"Monad has no RWA" was wrong.** It has ~$162M. The RWA Foundation league table is
  denominated in billions, so Monad simply falls below its display threshold — that is not the
  same as zero. Largest Monad RWA protocol is **Valos ($110M, Monad-exclusive)**; backers
  unidentified and flagged as a top open item.
- **Monad's throughput is not the constraint.** Measured ~44 TPS sustained at 6.5% gas
  utilisation against a 12,500 TPS ceiling. Nothing on Monad has ever been throughput-bound.
- **Ambient and Fantasy are not on Monad**; Timeswap, Purps and Bean are deployed but dead
  (Bean does $34/24h). Kuru, the flagship native orderbook, shows $1.3M TVL and zero DEX volume.
  ~$825M of Monad's ~$855M TVL sits in Ethereum incumbents (Aave, Euler, Pendle, Morpho).
- **"Tier/status/expiry are API-only" was wrong.** `APass.getAPassData(address)` returns the
  complete record on-chain — status, tier, subTier, group, subGroup, expiry, KYC hash —
  matching the API byte for byte across three verified holders. Only the `countries` array is
  API-only. A contract can therefore enforce eligibility with no API dependency at all.
- **"Monad has no tokenized equities" was wrong.** `aAAPL` ("Apple aStock",
  `0x17683e492d0c8910f7c0157d04af31cb7a23ad71`) trades live on Monad **mainnet** via Monday
  Trade, issued by Anchored Finance (68 assets, $41.2M issuance, $81.6M volume, 100% reserve
  ratio). It is also not ERC-3643 — the second independent issuer found choosing bespoke over
  the free standard.
- **"Monad has no RWA oracle layer" was wrong.** Chronicle Verified Asset Oracles are live on
  Monad (`deJTRSY`, `deJAAA`, `deCRDX`) — the same VAO stack serving BUIDL and USTB on
  Ethereum. The NAV layer arrived on Monad ahead of any token layer.
- **Chainlink ACE is more restricted than "source-available".** Its BUSL licence-grants file
  is empty, so production use falls back to BUSL default — non-production only until
  2029-10-06.
- **`smartcontractkit/rwa-tokenization` has no Proof-of-Reserve** despite the name; it is a
  Functions real-estate NFT demo.
- **`CMTA/CMTAT-ACE` carries a High-severity finding accepted as design** — under ACE's
  `defaultAllow=true`, any privileged selector left unwired is callable by anyone, which in
  the Standard variant means unlimited mint. The mitigation is a deployment script, not a
  contract invariant.

### Constraints hit during this run

- **WebSearch budget exhausted at 200/200**, session-wide, partway through collection. All
  later work uses WebFetch + Jina Reader. Affected agents disclose their gaps inline; the
  funding and Monad documents both flag which sections are thinner as a result.
- **Subagent concurrency capped at 7.** Workstreams queue and launch as slots free.
- **Two agents were killed by server-side API errors mid-run** and were resumed from their
  transcripts. All agents are now instructed to save incrementally.

## Rules for this research base

- Every number carries a date and a source URL.
- Claims sourced from social media are labelled as claims, not facts, until cross-checked
  against rwa.xyz / DefiLlama / primary docs.
- Where something could not be verified, that is stated explicitly rather than omitted.
- No recommendations anywhere in this tree. Thinking happens after the mining is complete.
