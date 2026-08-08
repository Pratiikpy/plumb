# System spec — continuous adversarial reconciliation for tokenized real-world assets

Working name: TBD. Drafted 2026-08-05 against the research base in `research/`.
Every signal below is derived from a documented failure in that corpus, not invented.

---

## 0. Thesis

**21 of ~22 documented RWA incidents failed off-chain. The chain was correct every time.**

The industry builds on-chain correctness. The failures are all elsewhere — and every one of
them was detectable from public record *before or during* the failure. Nobody was looking.

This system looks. Continuously, adversarially, for every tokenized real-world asset that
exists, against the public record of the real world.

## 1. Non-negotiable constraints

| Constraint | Rule |
|---|---|
| Money | No paid data contracts. Free/public sources only, with a small metered budget for PACER-style per-page fees. |
| Permission | No licence, no custody, no issuance, no broker or custodian relationship, no gated API. |
| Integration | No dependency on anyone agreeing to cooperate — not issuers, not venues, not vendors. |
| Build/time | Unbounded. Feature count is not a cost. |
| Bar | High PMF, practical, demand proven by real events. |

**Consequences.** Rules out the Cleanverse Cooperate API (no credentials), self-issued A-Pass
on Monad (`BIZ_008` rejects the chain), Chainlink ACE (private beta, contact-form access, not
on Monad), and anything needing a regulated entity.

---

## 1a. The product slate — one dataset, many surfaces

These are not alternatives. They are queries against one asset, which is what justifies team
scale: **a continuously-maintained, independently-verified record of every tokenized real-world
asset that exists** — on-chain state, issuer claims, attestations, holder graphs, transfer
history, and where relevant the public record behind it.

Nobody has this. rwa.xyz carries a **$379B error on its own front page**; DefiLlama read
Goldfinch's reclassification as repayment.

| # | Surface | Demand evidence | Filter |
|---|---|---|---|
| 1 | **Correct market data** | rwa.xyz already sells an Enterprise API; Messari/Nansen/Kaiko prove the category. Ours is the correct one. | ✅ public data |
| 2 | **Exit reality** — *can I actually get out* | $4.6bn gated Q1 2026; real secondaries cleared at **22–25% discounts** with **<1% uptake**; Lofty users report no exit liquidity | ✅ fully on-chain |
| 3 | **Reconciliation / surveillance** (§2–4 below) | **500 French investors in criminal court** over RealT — demand expressed as litigation because no product existed | ✅ public record |
| 4 | **GL1 reference implementation** | MAS published the architecture Jun 2026, BIS/IMF contributed, **no open implementation exists** | ✅ open standard |
| 5 | **Compliance UX kit** | Best patterns exist across 5 products, assembled in none; **1 of 21 products** has any accessibility | ✅ open source |
| 6 | **Refusal ledger** (§5 below) | ACE's own docs: *"only successful transactions are indexed"* — nobody can prove what they blocked | ✅ free on-chain |
| 7 | **Price provenance** | Monday Trade shows **three different AAPL prices on one screen**; no product explains what the price is | ✅ on-chain |
| 8 | **Identity aggregation** | Identity is the scarce primitive — only 2 of 20 chains have a consultable registry | ⚠️ Verite died, Quadrata struggled |

**Note on #2.** Earlier analysis rejected "exit" because *honouring* a redemption needs the
issuer's cooperation — a permission blocker. **Showing exit reality needs nobody's permission.**
Depth, spread, time-to-exit, historical fills, sell-side concentration are all observable and
free. It is the concrete form of the objection that has never been answered in public:
*"do I actually own anything?"* → *"can I get my money out?"*

**Note on #4.** Being the reference implementation of the standard the regulator's own
initiative published is a position that cannot be taken twice.

### Build order — sequenced by dependency, not by date

1. **Dataset first.** Multi-chain ingestion, asset registry, holder graphs, transfer history,
   issuer-claim scraping. Everything is blocked on it, and it is where team scale converts
   directly into coverage.
2. **Surfaces #1 and #2.** On-chain data only — no public-record adapters, no entity
   resolution. Also the two with the strongest existing demand, so they generate real users
   while the harder tracks build.
3. **Surfaces #7 and #6.** Thin layers on the same data. #6 is where the Cleanverse CVI/CVA
   integration lands (`Policy.canTransfer`, `getAPassData`).
4. **Surface #3 runs in parallel from day one** — the public-record adapters are the longest
   lead time in the system and need the most people.
5. **#4 and #5 whenever a team frees up.** Standalone; open-source distribution rather than
   revenue.

### Revenue honesty

**Only #1 has a demonstrated paying market.** Everything else is distribution until someone
pays. Do not plan as though the rest is revenue.

---

## 2. Architecture — one pipeline, two depths

```
  MAINNET STATE            PUBLIC RECORD
  (every chain)            (courts, registries, filings)
        │                          │
        ▼                          │
  ┌───────────────┐                │
  │ L1  BREADTH   │  cheap/asset   │
  │ the net       │  total coverage│
  │ on-chain only │                │
  └───────┬───────┘                │
          │ ranked queue           │
          ▼                        ▼
  ┌─────────────────────────────────────┐
  │ L2  DEPTH — reconciliation          │  expensive/asset
  │ claim  ⟷  record                    │  conclusive
  └───────────────┬─────────────────────┘
                  ▼
        ┌───────────────────────┐
        │ L3  PUBLICATION       │  Monad — testnet now, mainnet later
        │ durable verdict       │  passes AND refusals
        └───────────────────────┘
```

Breadth ranks. Depth confirms. A confirmed case is the credibility event.
Breadth without depth is another dashboard nobody believes. Depth without breadth has no idea
where to look.

---

## 3. Layer 1 — breadth signals

On-chain only. Runs against every RWA on every indexed chain. Each signal below exists because
a specific documented failure had that exact signature.

### S1 · Supply vs attested reserves
Compare `totalSupply()` against the reserve attestation where one exists.
**Where no attestation exists at all, that is the finding.** Chainlink Proof of Reserve covers
only **88 on-chain feeds across 13 chains** — the overwhelming majority of RWAs have no reserve
feed of any kind. Publishing that absence, per asset, is novel on its own.
*Case: the SecureMint check, done publicly for everyone instead of per-issuer opt-in.*

### S2 · Holder concentration
Top-N share, Gini, unique holders, wallet-age distribution.
*Cases: MANTRA — 90% of supply in 15–20 accounts. Avalanche's $11.41B — 83% one token held by
**3 wallets**.*

### S3 · Liveness
Transfer count, days since last transfer, holders with non-zero balance, supply > 0.
*Cases: Avalanche's copper-gold token has **never moved**. Four of six Etherfuse tokens on
Monad (USTRY, EUROB, GILTS, TESOURO) have **zero supply** — deployments, not markets.
An r/Ondo user found products with "20 or 30 holders."*

### S4 · Attestation staleness
Actual last-update vs declared heartbeat, per feed.
*Case: Circle's Grant Thornton attestation was **accurate** and listed reserves at Silvergate,
SVB and Signature — all three failed within 8–10 days. Accuracy and safety are different
properties; only recency links them.*

### S5 · The one-sided gate
Does the token enforce eligibility at **secondary** trading, or only at issuance? Probe
`supportsInterface(0xb897f8a2)`, simulate transfers from unverified addresses, check whether
listing venues gate at all.
*Case: **Anchored blocks 22 jurisdictions with KYC/KYB. Monday Trade — trading those exact
tokens on Monad — asks for nothing.** Of 21 products torn down, only Centrifuge acknowledges
the two-tier structure.*

### S6 · Headline vs on-chain divergence
Scrape the issuer's own advertised AUM/issuance/TVL. Compare to on-chain supply × price.
Publish the ratio.
*Cases: Anchored advertises **$41,193,678** against **$1,040,326** live — 40×. Maple claims
**$4.31B AUM** by adding $1.90B of borrower collateral to $1.54B of loans. Injective claims
**"$11 billion issued"** and holds **$598**.*

### S7 · Upgrade and admin risk
Detect ERC-1967/UUPS proxies, resolve the upgrade authority, flag where it **cannot** be
resolved.
*Case: all three Cleanverse core contracts are UUPS proxies whose upgrade authority is not
discoverable from the chain — empty admin slot, and `owner()`/`admin()`/`getAdmin()` all revert.*

### S8 · Cross-source disagreement
Variance of the same metric across DefiLlama, rwa.xyz, the issuer's own site, and on-chain.
*Case: Centrifuge simultaneously reads **$1.63B / $1.8B / $746M**. rwa.xyz's global
"Represented" headline is **90.4% one repo-turnover figure in an asset-value field**.*

### S9 · Reclassification without flow
A liability or balance changing on a data source with **no matching on-chain movement**.
*Case: DefiLlama's Goldfinch "borrowed" line dropped **$56.1M → $0 on 25 Jun 2026, one day
after the wind-down vote**. An accounting change read by the whole market as repayment.*
This is the highest-signal detector in the set and nobody computes it.

### S10 · Governance thinness
Votes cast vs circulating supply, unique voters, proposal-to-execution latency.
*Case: MANTRA's DAO vote that voided the L1's lockups carried **91 votes**.*

**Output of L1:** a per-asset vector plus a ranked queue. Rank = weighted anomaly score ×
value at risk × holder count. Holder count matters — an asset with 2,700 exposed wallets
outranks a larger one with 3.

---

## 4. Layer 2 — depth reconciliation

**US real estate first.** Richest public record on earth, and it is where RealT died.

For each flagged asset claiming property ownership:

| Step | Source | Cost |
|---|---|---|
| Resolve claimed parcel list | issuer's own published disclosures | free |
| Current owner of record | county assessor / recorder | free–low |
| Tax delinquency | county treasurer rolls | free |
| Liens, foreclosure, nuisance suits | county + state court dockets | free–low |
| Occupancy / condition | code-violation and vacancy registries | free |
| SPV standing | state business registry (SOS) | free–low |
| Offering exemption | SEC EDGAR Form D | free |
| Bankruptcy | PACER | **$0.10/page, metered** |

**The question L2 answers:** does the entity that legally owns the thing match the entity the
token says owns it, and is the thing in the condition claimed?

*Case: RealT paid 10–15% "rental" returns on **verified-vacant houses and on 20 properties it
did not own**, while 2,700 wallets kept receiving payments. Detroit's largest-ever
nuisance-abatement suit (Jul 2025) → payments stopped, 300 properties near tax foreclosure
(Mar 2026) → fiduciary takeover of ~700 properties (May 2026) → $140M liquidation (Jul 2026).
**Every stage was public record.** 500 French investors are now filing criminal action —
demand expressing itself as litigation because no product existed.*

**Expansion order after US real estate:** UAE (second-largest tokenized-property cluster,
weaker record), Spain, Canada, UK. Coverage will be lumpy for years. Say so publicly.

---

## 5. Layer 3 — publication on Monad

Durable, timestamped, on-chain record of every evaluation — **passes and refusals both**.

**Why refusals matter:** Chainlink ACE, the market-leading compliance engine, states in its own
docs that *"only successful transactions are indexed, since the `PolicyRunComplete` event is
only persisted on-chain when the transaction succeeds."* Reverted transfers leave no record
anywhere in this category. A regulator's first question — *show me what you blocked and why* —
currently has no answer from anyone.

**Design:**
- On-chain: asset ref, evaluation timestamp, signal vector hash, verdict class, evidence CID.
- Off-chain: the evidence bundle itself, content-addressed.
- **Publish computations and facts, never conclusions.** *"Supply exceeds attested reserves by
  X%"*, not *"this is a fraud."* See §7.
- Testnet now, Monad mainnet later. **Swap, not rewrite.**

**CVI/CVA integration — the parts that actually work:**
- `APass.getAPassData(address)` — full credential record on-chain: status, tier, subTier, group,
  subGroup, expiry, KYC hash. Verified against three live holders, matches the API byte for byte.
  Used for verifier/attestor identity.
- `Policy.canTransfer(token, from, to, amount)` at
  `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` — public, free, uncredentialed, exact. Returns
  true for an eligible pair, reverts with a **typed** error naming the failure otherwise. This
  is the eligibility oracle behind S5.
- A-Pass tokenId is `uint256(uint160(holder))`, so eligibility is checkable on-chain with no API.

Neither call appears in any Cleanverse documentation. Both avoid the Cooperate API, the broken
rules engine and A-Pass issuance entirely — the three things the permission constraint kills.

---

## 6. Infrastructure notes that will bite

- **Monad's public RPC caps `eth_getLogs` at a 100-block range** and retains ~40,000 blocks
  (~3.3h) of state. Historical scanning is impossible on it. Use a dedicated indexer (Envio,
  Goldsky) or the Execution Events SDK (`monad/monode`).
- **Gas is charged on `gas_limit`, not `gas_used`** — standard estimation padding burns funds.
- **10 MON reserve balance** per account; below it, accounts transact once per ~3 blocks.
- Monad has Chainlink CCIP, 96 Data Feeds, Data Streams, 2 PoR feeds and 3 NAVLink feeds live —
  one of only 13 chains worldwide with on-chain PoR. It does **not** have ACE.

---

## 7. Legal design constraints — read before writing a line

Three real exposures, all manageable by design:

1. **Do not issue credit ratings.** NRSRO regulation attaches to credit ratings specifically.
   Publish measurements and reconciliations, not creditworthiness opinions.
2. **Do not publish conclusions about named entities as immutable on-chain claims.** Defamation
   risk is real and on-chain records cannot be retracted. Publish the computation and the
   evidence pointer; let the reader conclude.
3. **Hashes may be personal data.** The EDPB's final blockchain guidelines (7 Jul 2026)
   reportedly treat hashes as personal data — which would affect any EU-facing deployment that
   commits identity-derived hashes on-chain. **Flagged as reported, not verified. Verify against
   the EDPB text before designing the evidence commitment.**

---

## 8. Team split

Parallelises cleanly — different skills, one queue between them.

| Track | Work |
|---|---|
| Indexing | Multi-chain ingestion, asset registry, on-chain state, holder graphs |
| Signals | The ten L1 detectors, scoring, ranking, backtesting against known failures |
| Records | Per-jurisdiction public-record adapters — the largest and least glamorous track |
| Reconciliation | Entity resolution, claim↔record matching, evidence assembly |
| Publication | Monad contracts, CVI/CVA integration, evidence commitments |
| Surfaces | Buyer view, issuer view, auditor view |

**Backtest gate before shipping anything:** the signal set must independently flag **RealT,
MANTRA, Goldfinch and Anchored** from data available *at the time*, without hindsight. If it
cannot reproduce known failures, it will not catch unknown ones.

---

## 9. Explicitly out of scope

Issuance · custody · redemption or exit rails · anything needing a licence, broker, custodian
or transfer-agent registration · Cleanverse Cooperate API · Chainlink ACE · paid data contracts.

## 10. Open questions

- [ ] Revenue. Buyers won't pay pre-purchase; issuers face adverse selection; regulators don't
      buy from startups. Insurers, litigation finance and venues are the least-bad candidates
      and none is validated.
- [ ] Verify the EDPB hash position against primary text.
- [ ] Cold-start: first conclusive catch may take months. The dataset is better than everyone's
      long before it *looks* different. Plan the gap.
- [ ] Overlap with **Veridex** (registered hackathon project, "trust and verification
      infrastructure… unified Asset Passport"). Distinction is real — surveillance vs snapshot,
      independently sourced vs issuer-supplied — but it must be argued, not assumed.
