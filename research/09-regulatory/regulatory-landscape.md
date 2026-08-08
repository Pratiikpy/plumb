# The Regulatory Landscape for Tokenized Real-World Assets and Compliance-Native Infrastructure

**Research date: 2026-08-05.** Compiled for Cleanverse International Pte Ltd (Singapore).
Research only — this document gathers and cites evidence. It makes no recommendations.

**How to read this document**
- Every factual claim carries a source URL and, where the source states one, a date.
- `UNSETTLED` marks a point where the law itself is genuinely unresolved (not merely complex).
- `UNVERIFIED` marks a claim I could not confirm against a primary or reputable secondary source
  within this session. Treat those as leads, not facts.
- Where a source is a law firm alert or industry body rather than a regulator, that is stated.

---

## Jurisdiction table

**A. Tokenized securities — who regulates, what licence, is on-chain title recognised**

| Jurisdiction | Governing regime for tokenized securities | Licence for an issuance / trading / settlement platform | On-chain record = legal title? | Dedicated DLT sandbox / regime |
|---|---|---|---|---|
| **Singapore** | SFA 2001 + FAA 2001. *Guide on the Tokenisation of Capital Markets Products*, 14 Nov 2025. Technology-neutral, economic substance | CMS licence (primary market, custody); **Approved Exchange or Recognised Market Operator** (organised market); FA licence (advice) | No dedicated statute; SFA/CMP framework applies. Prospectus must disclose *how* ownership is recorded and any override rights | Project Guardian (trials, not a safe harbour); MAS FinTech Regulatory Sandbox. **RMO 3-tier proposal abandoned 26 June 2026** |
| **EU** | **MiCA does NOT apply** (Art 2(4)(a)). MiFID II, MiFIR, Prospectus Reg, CSDR, MAR, SFD apply. ESMA CAFI Guidelines, 17 Dec 2024 | MiFID II investment firm / trading venue + CSDR CSD, unless inside the DLT Pilot | **No EU-level answer.** Depends on national law (German eWpG, Czech Civil Code). ESMA flags cross-border enforceability as unresolved | **DLT Pilot Regime** (Reg 2022/858) — DLT MTF / SS / TSS. Only **3 authorised entities**; ESMA recommends raising thresholds and making it permanent |
| **USA** | Securities Act 1933 + Exchange Act 1934. SEC staff *Statement on Tokenized Securities*, 28 Jan 2026. "Tokenized securities are and will continue to be securities" | Broker-dealer + **Reg ATS**, or national securities exchange; **transfer agent** registration (Form TA-1, §17A(c)) where applicable | State law. **UCC Art 8/12** as enacted; **33 jurisdictions had Art 12 as of Dec 2025**; Delaware DGCL §224 permits DLT stock ledgers. SEC expressly *assumed* UCC Art 8 effectiveness | None federal. *Regulation Crypto Assets* (startup exemption / fundraising exemption / investment contract safe harbour) **announced 17 Mar 2026, not yet proposed** |
| **UK** | FSMA regime | Inside the DSS: **Digital Securities Depository** and/or authorised trading venue operator | Within DSS scope | **Digital Securities Sandbox** (BoE + FCA). 5 gates; live to **Dec 2028**; applications close ~**Mar 2027**; **stablecoin settlement permitted from 30 June 2026** |
| **Switzerland** | **DLT Act** (in force 1 Aug 2021), FinMIA Arts 73a ff. | **DLT trading facility licence** (retail admission, central custody, or clearing/settlement triggers it). Swiss legal entity, HQ in CH, pre-licence audit | **Yes — "ledger-based securities"**, the most complete recognition anywhere | First licence: **BX Digital, 18 Mar 2025** — settles on **Ethereum** vs Swiss Interbank Clearing |
| **Hong Kong** | SFO. SFC *Circular on intermediaries engaging in tokenised securities-related activities*, 2 Nov 2023 | SFC licensed corporation; VATP licensing for virtual assets; Stablecoins Ordinance (Cap. 656) for stablecoins | `UNVERIFIED` | **ASPIRe roadmap**, 19 Feb 2025 — 5 pillars, 12 initiatives |
| **Japan** | FIEA. Security tokens are **excluded from the "cryptoasset" definition** and regulated as securities | Type I Financial Instruments Business (securities); crypto moves to **"cryptoasset trading business"** under the 2026 amendment | `UNVERIFIED` | 2026 FIEA/PSA Amendment Bill submitted **10 Apr 2026**; expected in force **2027** |
| **UAE** | Four regulators: **VARA** (Dubai ex-DIFC), **DFSA** (DIFC Investment Tokens), **FSRA** (ADGM digital securities), federal SCA/CMA | VARA VA licence; DFSA / FSRA authorisation | `UNVERIFIED` | VARA Regulations 2023 under Dubai Law No. (4) of 2022 |
| **Bermuda** | **DABA 2018**; **Digital Asset Issuance Act 2020** for primary issuance; Investment Business Act 2003 if a security | **Class F / Class M / Class T** DAB licence from the BMA | `UNVERIFIED` | Class T is a pilot-testing licence |
| **Cayman** | **VASP Act** (2024 Revision) | **Registration** since 31 Oct 2020; **licensing for custody providers and trading platforms from 1 Apr 2025**. Fees from **KY$30k / KY$50k** | `UNVERIFIED` | Leading jurisdiction for tokenised funds; Foundation Company as DAO wrapper |
| **Liechtenstein** | **TVTG** (in force 1 Jan 2020), token container model | TT service provider **registration** — but FMA states TVTG "is not part of Liechtenstein financial market law" and gives **no EEA passport** and **no ongoing supervision** | Token container model | EEA passporting comes from **MiCAR Art 63 CASP authorisation**, not TVTG |

**B. Travel Rule — thresholds and status**

| Jurisdiction | Regulator | In force since | Threshold |
|---|---|---|---|
| EU / EEA (TFR 2023/1113) | national CAs | 30 Dec 2024 | **EUR 0 — no de minimis** |
| Japan | FSA / JVCEA | 1 Jun 2023 | **JPY 0** |
| ADGM | ADGM | 21 Dec 2023 | **0** |
| India | FIU-India | 10 Mar 2023 | **0** |
| Malaysia | SCM | 1 Apr 2022 | **MYR 0** |
| Turkey | MASAK | 25 Feb 2025 | **TRY 0** |
| Bermuda | BMA | 27 Feb 2022 | **0** |
| Cayman | CIMA | 1 Jul 2022 | **0** |
| Australia | AUSTRAC | 1 Jul 2026 | **0** |
| Liechtenstein | FMA | 1 Apr 2022 | **CHF 1** |
| Canada | FINTRAC | 31 Mar 2022 | CAD 1,000 |
| Switzerland | FINMA | 1 Jan 2020 | CHF 1,000 |
| UK | FCA | 1 Sep 2023 | EUR 1,000 |
| BVI / Gibraltar / Isle of Man / Bahamas / Kazakhstan (AIFC) | various | 2022–2025 | ~1,000 local units |
| **Singapore** | **MAS (PSN02)** | **28 Jan 2020** | **SGD 1,500** (names + account numbers still required below) |
| Hong Kong | HKMA | 1 Jun 2023 | HKD 8,000 |
| South Africa | FIC | 30 Apr 2025 | ZAR 5,000 |
| Philippines | BSP | 10 Aug 2021 | PHP 50,000 |
| South Korea | FSC | 25 Mar 2022 | KRW 1,000,000 |
| **USA** | **FinCEN** | **13 Mar 2013** | **USD 3,000 — the highest of any major market** |

Source for panel B: Notabene's jurisdiction tracker (https://notabene.id/jurisdictions), cross-checked
against primary law for the EU and Singapore. Vendor-maintained; verify before relying.

**C. The three dates that matter most in the next 24 months**

| Date | Event |
|---|---|
| **24 Dec 2026** | EU Member States must each provide an **EU Digital Identity Wallet** (eIDAS 2.0 Art 5a(1)) |
| **10 Jul 2027** | **EU AMLR applies**; AMLA must issue **reliance / remote-CDD guidelines** (Art 50) |
| **24 Dec 2027** | EU **banking and financial-services relying parties must accept the EUDI Wallet** on user request (Art 5f(2)) |

---

## 1. Singapore — MAS

Singapore does not have a "tokenization law". It has a **technology-neutral, activity-based**
overlay on top of three existing statutes, plus one new statute aimed squarely at offshore crypto
operators. If you are building in Singapore, the licence you need is determined by *what the
platform does*, not by the fact that it uses a ledger.

### 1.1 The governing principle: "same activity, same risk, same regulatory outcome"

On **14 November 2025** MAS published the **Guide on the Tokenisation of Capital Markets Products**,
replacing the older *Guide on Digital Token Offerings* (last updated 2020).
- Guide landing page: https://www.mas.gov.sg/regulation/guidelines/guide-on-tokenisation-of-cmps
- Baker McKenzie alert, Nov 2025: https://www.bakermckenzie.com/en/insight/publications/alerts/2025/11/singapore-mas-publishes-guide-on-tokenisation
- Rajah & Tann alert, 8 Dec 2025: https://www.rajahtannasia.com/viewpoints/mas-issues-revised-guide-on-tokenisation-of-capital-markets-products/
- Bird & Bird ATMD alert, 16 Dec 2025: https://www.twobirds.com/en/insights/2025/singapore/monetary-authority-of-singapore-issues-revised-guide-on-tokenisation-of-capital-markets-products

Substantive points from the Guide, as reported by all three firms:

1. **MAS deliberately refuses the vocabulary "utility token" / "security token."** Classification is
   by economic substance: a holistic examination of (a) the token's characteristics, intent and
   structure and (b) the bundle of rights attaching to or derived from the token. (Rajah & Tann,
   8 Dec 2025.)
2. Tokenising a capital markets product (CMP) **does not change its legal or economic substance**.
   Tokenised shares, debentures, business-trust units, CIS units and securities-based derivatives
   remain regulated under the **Securities and Futures Act 2001 (SFA)** and the **Financial Advisers
   Act 2001 (FAA)** exactly as their paper equivalents. (Bird & Bird, 16 Dec 2025.)
3. **Prospectus obligation applies** under SFA Part 13 unless a safe harbour is used. The safe
   harbours reported by Rajah & Tann are:
   - small (personal) offer of not more than **S$5 million** in any 12-month period;
   - private placement to **no more than 50 persons** in any 12-month period;
   - offer to **institutional investors** only;
   - offer to **accredited investors**, subject to conditions.
   Each carries advertising restrictions. CIS offers additionally need authorisation or recognition.
4. **The prospectus must disclose tokenisation-specific matter**, not just the underlying asset.
   MAS lists: type of DLT used; use and governance of smart contracts; the mint/issue/transfer/
   redeem/burn processes and controls; key intermediaries operating the DLT network and their
   roles; **how ownership rights are recorded**; **the rights of the issuer or other entities to
   amend or override records on the DLT network**; custody arrangements; and risks including
   "risks associated with the use of certain types of blockchains like public-permissionless
   blockchains." (Rajah & Tann, quoting the Guide.)
   *This is the closest thing to an explicit regulatory acknowledgment anywhere that an issuer may
   need an override / force-transfer power and must disclose it.*
5. **Complex-product distribution safeguards** attach on the same product-characteristics test used
   for non-tokenised products — being a token does not make something complex or non-complex.
6. **A Token Assessment submitted to MAS requires a legal opinion from a Singapore-qualified
   lawyer.** (Bird & Bird, 16 Dec 2025.) There is no free informal no-action letter.

### 1.2 What licences an issuance / settlement platform actually needs

MAS's own mapping in the Guide, as reproduced by Rajah & Tann (8 Dec 2025):

| Activity | Licence / approval |
|---|---|
| Operating a **primary market platform** on which offerors make primary offers or issuances of tokenised CMPs | **Capital Markets Services (CMS) licence** for the relevant regulated activity under the SFA, unless exempt |
| Operating a **trading platform** — establishing or operating an organised market, or holding out as operating a market | **Approved Exchange (AE)** approval or **Recognised Market Operator (RMO)** recognition under the SFA, unless exempt |
| **Custody** of tokenised CMPs | **CMS licence for providing custodial services**, unless exempt |
| **Financial advice** on tokenised CMPs | **Financial Adviser's licence** under the FAA, or exempt FA |

Two traps sit in this table:

- **The custody trigger is control, not exclusive control.** Per Bird & Bird's reading of the Guide:
  "MAS may regard an entity as providing custodial services where it has the ability to control
  access to a token (including through **holding one of several private keys or key shards**), even
  if it does not have sole or exclusive control."
  A compliance layer that holds an MPC key share, a multisig signer key, a freeze key or an
  administrative override key is at material risk of being characterised as a custodian.
  `UNSETTLED` — the Guide gives a factor ("ability to control access"), not a bright line. There is
  no published MAS decision applying it to a pure policy-enforcement key holder.
- **Extraterritoriality.** The SFA can bite on activity conducted partly in Singapore, or wholly
  outside Singapore where it has "a substantial and reasonably foreseeable effect within
  Singapore" — SFA s339, elaborated in *Guidelines on the Application of Section 339
  (Extra-Territoriality) of the SFA*, SFA15-G01. The FAA bites where an offshore person's conduct
  is intended or likely to induce the public in Singapore to use its advisory services.
  (Rajah & Tann, 8 Dec 2025.)

### 1.3 The RMO regime — and the 2026 decision not to tier it

- RMO and AE are the two "organised market" statuses under the SFA. Live example: **DigiFT** holds
  both an RMO recognition and a CMS licence, and has publicly stated this lets it operate an
  organised market for secondary trading of security tokens **on a public blockchain**.
  https://insights.digift.io/digift-obtains-recognition-as-recognised-market-operator-and-capital-markets-services-licence-from-the-monetary-authority-of-singapore/
  and Straits Times: https://www.straitstimes.com/business/digital-asset-exchange-digift-gets-full-licence-from-mas
  This is concrete proof that public-chain secondary trading of tokenised securities is licensable
  in Singapore — not merely theoretical.
- **On 26 June 2026 MAS decided NOT to proceed** with the long-pending proposal to split RMO into a
  three-tier regime (RMO Tier 1 / Tier 2 / Tier 3) with calibrated requirements. MAS said the design
  parameters were "no longer the most appropriate means of supporting growth and innovation."
  Allen & Gledhill, 30 July 2026:
  https://www.allenandgledhill.com/sg/publication/articles/33290/mas-responds-to-feedback-on-consultation-on-review-of-recognised-market-operator-regime
  MAS response page: https://www.mas.gov.sg/publications/consultations/2018/consultation-paper-on-review-of-the-recognised-market-operator-regime
  **Implication:** there is no light-touch market-operator tier coming. A tokenised-securities
  trading venue in Singapore faces the full RMO / AE bar.
- Current RMO population is small. MAS's Financial Institutions Directory filter lists them:
  https://eservices.mas.gov.sg/fid/institution?category=Recognised%20Market%20Operator

### 1.4 The DTSP regime (FSM Act Part 9) — in force 30 June 2025

This is the single most commercially consequential Singapore development for anyone incorporating a
Singapore entity to serve offshore crypto customers.

- **Financial Services and Markets (Digital Token Service Providers) Regulations 2025**, S342/2025,
  published 30 May 2025, in operation 30 June 2025:
  https://sso.agc.gov.sg/SL-Supp/S342-2025/Published/20250530?DocDate=20250530
- Allen & Gledhill, 10 June 2025:
  https://www.allenandgledhill.com/sg/publication/articles/30739/regulatory-framework-for-digital-token-service-providers-under-financial-services-and-markets-act-2022-in-operation-on-30-june-2025
- MAS clarification media release, 6 June 2025 (PDF via sgpc.gov.sg):
  https://www.sgpc.gov.sg/api/file/getfile/MAS%20Media%20Release%20-%20Clarification%20Statement%20on%20DTSP%20Regulatory%20Regime.pdf
- Reed Smith client alert 2025-155, 17 June 2025:
  https://www.reedsmith.com/articles/mas-finalises-clarifies-regulatory-regime-digital-token-service-providers/

What it does:

- Catches (i) **individuals and partnerships** who, from a place of business in Singapore, carry on
  a business of providing any digital token service **outside** Singapore; and (ii) **Singapore
  corporations** that carry on such a business **whether from Singapore or elsewhere**, providing
  digital token services outside Singapore. (A&G, 10 June 2025.)
- "Digital tokens" = digital payment tokens **or digital representations of capital markets
  products** that can be transferred, stored or traded electronically. Pure utility and governance
  tokens are outside the regime.
- **Carve-out:** it does not apply to a person whose digital token service is already required to be
  licensed (or is exempt) under the **SFA, FAA or Payment Services Act 2019**, nor to services
  specified in the Second Schedule to the FSM Act. So a properly licensed Singapore platform serving
  Singapore customers may also serve offshore customers without a DTSP licence.
- **MAS said it will grant DTSP licences only in "extremely limited circumstances."** There was **no
  transitional period**: unlicensed in-scope DTSPs had to cease by 30 June 2025. The four-week
  notice was explicitly not a grace period. (Reed Smith; A&G.)
- Ongoing obligations for a licensed DTSP, per Reed Smith: minimum base capital **S$250,000**;
  a **compliance officer based in Singapore**; annual audits; AML/CFT, technology-risk and
  cyber-hygiene requirements; flat annual licence fee **S$10,000** regardless of size.

**Practical reading for a Singapore-incorporated compliance-layer company:** the fastest route into
scope is to be a Singapore corporation providing a *digital token service* to offshore customers.
Whether a compliance / screening / Travel-Rule layer is itself a "digital token service" turns on
the First Schedule to the FSM Act (which lists what is and is not a DTS). `UNVERIFIED` — I did not
retrieve and read the First Schedule text itself in this session; do that before relying on any
conclusion that a compliance layer sits outside it.

### 1.5 Payment Services Act — the DPT limb, and the Travel Rule

MAS licensing page: https://www.mas.gov.sg/regulation/payments/licensing-for-payment-service-providers

Three PSA licence classes: **Money-Changing**, **Standard Payment Institution (SPI)**, **Major
Payment Institution (MPI)**. SPI applies below thresholds of S$3m monthly transactions for any one
payment service, S$6m for two or more, or S$5m daily outstanding e-money (PS Act s6(5)); above any
of those you need an MPI. Base capital: **S$100,000 (SPI)**, **S$250,000 (MPI)**. MPIs must also
lodge security with MAS: **S$100,000** where monthly payment transactions average not more than S$6m
in a calendar year, **S$200,000** otherwise, as a cash deposit with MAS or a bank guarantee. Both
classes require Singapore incorporation or a Singapore branch, a permanent place of business, and a
Singapore-resident executive director (or an EP-holder executive director plus a citizen/PR
director).

**Travel Rule (Singapore):** implemented through **MAS Notice PSN02** under the PSA for DPT service
providers.
- Threshold **SGD 1,500**. Below the threshold, originator and beneficiary **names and account
  numbers must still be exchanged**; the fuller data set (originator address / official personal
  document number / customer identification number / date and place of birth) is required at and
  above it.
- Above threshold the required set is: originator name; originator account number (or a unique
  transaction reference where no account exists); originator address or official personal document
  number or customer identification number or date and place of birth; beneficiary name;
  beneficiary account number (or unique transaction reference).
- **Self-hosted wallets:** collect the information, make it available to authorities on request, and
  apply enhanced due diligence — purpose of transaction, CDD on the beneficiary and its beneficial
  owner, verification of wallet ownership, enhanced monitoring, and STR filing where warranted.
- MAS's stated fallback where a provider cannot yet implement: restrict VA transactions to a closed
  loop within its own customer base, allow only verifiable first-party transfers outside the loop,
  and monitor those.
  Source (secondary, vendor-authored but specific and consistent with PSN02):
  21 Analytics, https://www.21analytics.co/travel-rule-regulations/singapore-travel-rule-regulation/
  Statutory hook — PS Act Schedule 1 Part 3:
  https://sso.agc.gov.sg/Acts-Supp/2-2019/Published/20190220?DocDate=20190220&ProvIds=Sc1-

The **Guide on Tokenisation** independently confirms the Travel Rule reaches tokenised securities,
not just payment tokens: intermediaries dealing in tokenised CMPs must comply with "value transfer
requirements when effecting the sending of tokenised CMPs, or when receiving tokenised CMPs on the
account of the value transfer originator or the value transfer beneficiary, by value transfer."
(Rajah & Tann, 8 Dec 2025.) Plus: STR filing under **s45 CDSA 1992**, and the dealing prohibition
under the **Terrorism (Suppression of Financing) Act 2002** and the UNSCR-implementing regulations.

### 1.6 Project Guardian

https://www.mas.gov.sg/schemes-and-initiatives/project-guardian

A cross-border sandbox / industry-trial programme, not a licence and not a legal safe harbour. Three
objectives: standardised protocols across asset classes (asset & wealth management, fixed income,
FX); risk-management and regulatory frameworks covering custody, settlement finality and compliance;
and cross-border implementation.

- **Policymaker Group:** ASIC, Banque de France, Deutsche Bundesbank, FCA (UK), FSA (Japan), IMF,
  MAS, FINMA, World Bank.
- **Workstream leads:** Schroders (asset & wealth management); ICMA (fixed income); Ant Group and
  ISDA (FX).
- **Industry Group** (as listed on the MAS page): ADDX, Alta Exchange, Ant Group, Apollo, ANZ,
  BNY Mellon, Citi, DBS, Deutsche Bank, DigiFT, Euroclear, Fidelity, Franklin Templeton,
  Hamilton Lane, HSBC, J.P. Morgan, Moody's, Northern Trust, OCBC, Philip Securities, S&P Global,
  SBI Digital Asset Holdings, Schroder Investment Management, SGX Group, Standard Chartered,
  T. Rowe Price, UBS Group, UOB.
- Associations: CMTA, GFMA, ICMA, ISDA, SWIFT, The Investment Association, IMAS.
- Related funding: **Global-Asia Digital Bond Grant Scheme (G-ADBGS)** for digital bond issuance in
  Singapore. https://www.mas.gov.sg/schemes-and-initiatives/global-asia-digital-bond-grant-scheme

### 1.7 Project Orchid

https://www.mas.gov.sg/schemes-and-initiatives/project-orchid

Retail-CBDC and programmable-money exploration. **MAS has assessed there is no urgent need for a
retail CBDC in Singapore.** The commercially relevant output is **Purpose Bound Money (PBM)** —
a protocol specifying the conditions on which an underlying digital currency can be used; PBMs are
bearer instruments with self-contained programming logic, transferable peer-to-peer without
intermediaries.
Phase 1 report: https://www.mas.gov.sg/-/media/mas-media-library/development/fintech/project-orchid/mas-project-orchid-report.pdf
Phase 2 "Orchid Blueprint": https://www.mas.gov.sg/-/media/mas-media-library/development/fintech/project-orchid/orchid-blueprint-final.pdf
PBM was subsequently formalised as **ERC-7291 Purpose Bound Money**, and the GL1 architecture
(below) builds its "Policy Wrapper" directly on the PBM lock-and-mint pattern.

### 1.8 Global Layer One (GL1) — and the June 2026 Programmable Compliance white paper

GL1 has moved off the MAS website onto its own domain: **https://global-layer-one.org/**
(the old `mas.gov.sg/schemes-and-initiatives/global-layer-one` path now returns 404).
Origin: MAS media release 27 June 2024, "MAS Expands Industry Collaboration to Scale Asset
Tokenisation for Financial Services", which announced completion of GL1 phase 1 and publication of
the GL1 whitepaper. Allen & Gledhill summary:
https://www.allenandgledhill.com/sg/publication/articles/28522/mas-expands-industry-collaboration-to-scale-asset-tokenisation-for-financial-services-publishes-whitepaper-on-global-layer-one-initiative
Original GL1 whitepaper (mirror): https://web3unplugged.io/wp-content/uploads/2024/10/The-Global-Layer-One.pdf

GL1 outputs now include a **Market Infrastructure Toolkit (v2.0)** and a **Programmable Compliance
Toolkit (v1.0)**, plus the **GL1 Programmable Compliance white paper, 22 June 2026**:
**https://global-layer-one.org/pdf/gl1-pc-whitepaper-22-jun-2026.pdf** (35 pages).

This white paper is the most directly relevant regulator-adjacent document in this entire brief,
because it specifies an architecture for exactly this product surface.

**The STAR framework** — it classifies compliance requirements into four pillars:

| Pillar | Focus | Typical activities |
|---|---|---|
| **S**tatus | Participant eligibility | KYC/KYB, sanctions screening, beneficial ownership, investor eligibility, jurisdictional access controls |
| **T**ransaction | Flow and movement | Risk-based thresholds and velocity limits, **Travel Rule information exchange**, counterparty and corridor restrictions, holds / conditional routing where checks fail |
| **A**sset | Instrument state | Corporate and administrative actions (redemption, issuance, supply controls), embedded transfer restrictions, **freezes and forced transfers where legally supported and governed** |
| **R**eporting | Data and auditability | SAR escalation triggers and evidence packaging, tax/broker reporting, cap-table snapshots, reserve attestations, audit trails |

**The architecture** separates five components:
1. **Identity Management Module** — links multiple wallet addresses / accounts / custodians to one
   underlying legal entity, because "compliance obligations often attach to the underlying entity
   rather than to a specific wallet address." It explicitly **does not perform primary identity
   verification**; its job is to maintain trust criteria for accepting third-party credentials,
   resolve entity references, and manage **revocation, expiry and refresh**. GL1 explicitly warns
   that "jurisdictional differences in KYC standards, eligibility criteria, and sanctions regimes
   also mean that Status evidence may need to be scoped to specific jurisdictions or transaction
   contexts, **rather than treated as universally portable**." That is a direct, sourced caution
   against a naive "one reusable KYC credential everywhere" pitch.
2. **Policy Wrapper** — a PBM-style lock-and-mint wrapper. The base asset stays locked; transfers
   happen in the wrapped token; the wrapper triggers compliance evaluation at transfer and enforces
   the outcome. Crucially: the same base asset can carry different wrappers for different
   jurisdictions, and the wrapper lets a regulated institution **enforce its own obligations on
   assets it did not issue** — the stated shortcoming of pure token-embedded compliance.
3. **Policy Manager** — owns which rules apply given value, velocity, corridor, counterparty type,
   asset type and channel; handles precedence, timeouts, escalation and fallback when modules
   disagree. GL1 stresses these are governance decisions, not technical ones.
4. **Compliance Rules Engine** — does the computation (cumulative values, risk scores, list
   matching). May be on-chain, off-chain or hybrid; off-chain results must be cryptographically
   signed and verified by an on-chain validator policy.
5. **Administrative Control** — asset-layer intervention: restrict addresses, freeze, recover,
   force-transfer, pause. Deliberately separated from the ordinary transfer path.

**Two data objects are proposed as the interoperability primitives:**
- **Transaction Envelope** — a structured record that travels with the transaction, carrying asset
  identifier, amount, datetime and a set of **Party Packets**. Party Packets are typed for
  Entity-to-Entity, Entity-to-VASP, VASP-to-Entity and **VASP-to-VASP** patterns and carry role,
  wallet address, jurisdiction and pre-validation proofs. At construction they hold only minimal
  identifiers; the Identity Manager later enriches them. GL1 states the structure is
  "illustrative rather than prescriptive" and "expected to evolve as standards develop."
- **Compliance Attestation** — the consolidated outcome of policy evaluation. GL1 is explicit that
  it is "an immutable execution-time record… against the policy version and trust dependencies
  active at that time, and **does not carry forward as a general authorisation to transact**."
  It is distinct from the pre-validation identity credentials consumed as inputs.

**GL1's own mapping to obligations** (footnote 23, stated as "functional and illustrative"):
FATF R.16 Travel Rule → Transaction Envelope + Identity Manager enrichment, enforced by the Policy
Wrapper. FATF R.20 SAR → Compliance Rules Engine, preserving evaluation context for **both executed
and rejected** transactions. FATF R.6–7 sanctions → Identity Manager + Policy Wrapper, with
asset-level intervention via Administrative Control. GL1 adds the caveat that whether the
architecture actually satisfies obligations "in any specific jurisdiction depends on the relevant
regulatory framework."

**GL1's named prior art / competitors** (each cited by GL1, which is a strong signal of who this
market considers relevant):
- **BIS Project Mandala** — compliance-by-design pre-validation with zero-knowledge proofs and
  secure multi-party computation. Phase 1 with RBA, Bank of Korea, Bank Negara Malaysia and MAS.
  **Phase 2 led by the BIS Innovation Hub Singapore Centre** with Bangko Sentral ng Pilipinas,
  Banque de France, Bank Negara Malaysia, Central Bank of Kuwait, RBA, RBI and MAS.
- **GLEIF vLEI** — verifiable Legal Entity Identifier credentials for organisational identity.
- **IDEMIA** — DIDs and verifiable credentials for KYC / biometric proofing in digital-asset
  contexts.
- **Chainlink Automated Compliance Engine (ACE)** — given a full box. Its Policy Engine is an
  on-chain contract evaluating an ordered set of modular policies on protected operations (transfer,
  mint, burn, lock), each returning **Allow / Reject / Continue**; policies include allow lists,
  sanctions screening, jurisdictional limits, accredited-investor checks, thresholds and
  identity-gated transfers; policies are swappable without redeploying the protected contract;
  **separate Policy Wrappers can be deployed for the same underlying asset for different
  jurisdictional regimes**; every policy evaluation emits an on-chain event as audit trail.
  Chainlink **Cross-Chain Identity (CCID)** links a holder's addresses across networks so KYC /
  sanctions / accredited-investor credentials are issued once and recognised on every
  CCID-supported network.
- **ERC-3643 / T-REX, implemented by Tokeny** — cited as the token-level-restriction approach.
- **"Bermuda Protocol"** — permissionless EVM smart contracts using client-side zero-knowledge
  proofs for private transfers, repo and swaps while enforcing asset- and transaction-level policy.
  (GL1 adds a footnote that this has nothing to do with the jurisdiction of Bermuda.)

**GL1's stated residual and novel risks** — the most useful part for anyone selling into this space,
because it is a regulator-adjacent list of what buyers will interrogate:
- *Temporal displacement / stale compliance state.* Sanctions status, beneficial ownership,
  insolvency, investor eligibility and counterparty standing can all change after an attestation
  issues. Atomic settlement narrows the re-evaluation window. GL1 says architectures must
  distinguish **point-in-time from continuously-valid attestations** and define explicit
  re-evaluation triggers for long-dated or multi-stage transactions (securities financing,
  collateral substitution, deferred settlement).
- *Cross-jurisdiction conflict.* Policy Managers spanning jurisdictions may hit conflicting rules,
  producing "transaction deadlocks, inconsistent compliance outcomes, or unintended permissive
  execution states."
- *Reporting incompatibility.* Compliance attestations do **not** map automatically onto SARs, trade
  reporting, collateral disclosure or prudential returns. Human-readable evidentiary records must be
  preserved.
- *Smart-contract rigidity.* Deterministic execution can block legally appropriate exceptions;
  mis-parameterised logic produces outcomes that are "technically valid but operationally
  inappropriate or legally disputed", and hard to reverse after settlement finality.
- *Oracle dependency and concentration.* Delayed sanctions updates or unavailable identity services
  propagate straight into transaction outcomes; a single shared dependency is a systemic point.
- *Privacy vs immutability.* Where PII or recoverable identity references attach to immutable
  records, "legal obligations relating to confidentiality, data minimisation, rectification, or
  erasure may become operationally difficult to satisfy." ZK proofs and selective disclosure reduce
  direct exposure but add credential-management, metadata-correlation and evidentiary-retrieval
  dependencies.
- *Governance concentration.* Admin keys and override authorities become "high-value attack targets
  or sources of insider abuse"; GL1 requires role separation, approval controls, audit logging,
  escalation pathways and evidentiary retention.

**One statistic worth carrying forward**, cited by GL1 from FATF's 2024 implementation review:
as of 2024, **75% of assessed jurisdictions were only partially or non-compliant with FATF
Recommendation 15** on virtual assets, with only one jurisdiction fully compliant; of **65
jurisdictions that had enacted Travel Rule legislation, only 17 had taken supervisory or enforcement
action** focused on Travel Rule compliance.

### 1.9 Singapore — what is unsettled

- `UNSETTLED` Whether a non-custodial compliance / policy layer that holds any key material
  (multisig signer, MPC share, freeze key) is a "custodian" requiring a CMS licence. The Guide gives
  a control test, not a threshold, and there is no published application of it.
- `UNSETTLED` Whether a compliance / Travel-Rule service is itself a "digital token service" under
  the FSM Act First Schedule. `UNVERIFIED` — the First Schedule text was not read in this session.
- `UNSETTLED` MAS has issued no public guidance on the legal effect of an on-chain KYC hash or
  attestation as evidence of CDD under PSN02 or the SFA notices. The GL1 paper treats attestations
  as an architectural concept, and is careful to say GL1 material is not regulatory advice.
- `UNVERIFIED` Whether MAS has granted **any** DTSP licence since 30 June 2025. MAS said it would be
  "extremely limited"; I found no published count.

---

## 2. European Union

The single most important structural fact about EU crypto regulation is one of exclusion:
**MiCA does not apply to tokenized securities.** People routinely get this wrong.

### 2.1 MiCA — Regulation (EU) 2023/1114

Full text: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1114 (OJ L 150, 9.6.2023, p. 40)

**Application dates (Article 149):**
- The Regulation applies from **30 December 2024**.
- Titles III and IV (asset-referenced tokens and e-money tokens) applied earlier, from **30 June 2024**.
- Certain empowerment provisions applied from 29 June 2023.

**Transitional / grandfathering (Article 143) — now expired:**
- CASPs lawfully providing services before 30 December 2024 could continue **until 1 July 2026** or until
  authorisation was granted or refused, whichever came sooner. Member States could shorten or
  disapply this. **As of today (5 August 2026) that window has closed** — there is no grandfathering
  left anywhere in the EU.
- Trading-platform operators must ensure a white paper exists for pre-30 December 2024 listed
  crypto-assets **by 31 December 2027**.
- Member States could run a **simplified authorisation procedure** for applications filed between
  30 December 2024 and 1 July 2026 by entities already nationally authorised.

**What MiCA explicitly does NOT cover — Article 2:**
- Art 2(3): crypto-assets that are **unique and not fungible** (NFTs).
- Art 2(4): crypto-assets that qualify as **(a) financial instruments**; (b) deposits including
  structured deposits; (c) funds (unless they are e-money tokens); (d) securitisation positions;
  (e) insurance and reinsurance products; (f)–(j) pension products, occupational pension schemes,
  PEPP and social-security schemes.
- Art 2(2): intra-group service provision; insolvency practitioners; the ECB, national central banks
  acting as monetary authorities and other public authorities; the EIB; the EFSF and ESM; public
  international organisations.

So a **tokenized bond, share, fund unit or derivative is a MiFID II financial instrument**, and
therefore falls under MiFID II / MiFIR, the Prospectus Regulation, CSDR, the Market Abuse
Regulation, and the Settlement Finality Directive — **not** MiCA. A MiCA CASP authorisation does
not permit you to issue or trade tokenized securities.

**MiCA CASP services (Art 3(1)(16))** — the ten authorisable activities:
(a) custody and administration of crypto-assets on behalf of clients; (b) operation of a trading
platform; (c) exchange of crypto-assets for funds; (d) exchange of crypto-assets for other
crypto-assets; (e) execution of orders on behalf of clients; (f) placing of crypto-assets;
(g) reception and transmission of orders on behalf of clients; (h) advice on crypto-assets;
(i) portfolio management on crypto-assets; (j) **transfer services for crypto-assets on behalf of
clients**.

Note Art 3(1)(17): custody means "the safekeeping or **controlling**, on behalf of clients, of
crypto-assets or of **the means of access** to such crypto-assets, where applicable in the form of
private cryptographic keys." The EU custody trigger, like Singapore's, is worded around control of
access, not exclusive possession.

**Minimum capital (Annex IV, Art 67(1)(a)):**
| Class | Services | Minimum capital |
|---|---|---|
| Class 1 | execution of orders; placing; transfer services; reception & transmission of orders; advice; portfolio management | **EUR 50,000** |
| Class 2 | any Class 1 service plus custody & administration; exchange for funds; exchange for other crypto-assets | **EUR 125,000** |
| Class 3 | any Class 2 service plus operation of a trading platform | **EUR 150,000** |

### 2.2 ESMA's CAFI Guidelines — where the MiCA/MiFID line actually sits

MiCA Art 2(5) required ESMA to publish guidelines on when a crypto-asset qualifies as a financial
instrument by 30 December 2024. ESMA delivered on **17 December 2024**:
- Landing page: https://www.esma.europa.eu/document/guidelines-conditions-and-criteria-qualification-crypto-assets-financial-instruments
- Final Report **ESMA75-453128700-1323**: https://www.esma.europa.eu/document/final-report-guidelines-conditions-and-criteria-qualification-crypto-assets-financial
- Full text mirror (PDF): https://cccdocumentarchive.blob.core.windows.net/archive/20241217-EU-ESMA-Final-Report-Guidelines-crypto-assets-financial-instruments.pdf

Key operative text from Annex III:

- **Guideline 1 (general):** "The technological format of crypto-assets should not be considered a
  determining factor… the process of tokenisation of financial instruments should not affect the
  classification of such assets. **Tokenised financial instruments should continue to be considered
  as financial instruments for all regulatory purposes.**" ESMA cross-refers to MiFID II
  Art 4(1)(15), which already says financial instruments include "such instruments issued by means
  of distributed ledger technology."
- **Guideline 2 (transferable securities):** a crypto-asset is a transferable security where it
  cumulatively meets three criteria: (i) **not an instrument of payment**; (ii) forms part of a
  **class of securities**; (iii) is **negotiable on the capital market**. "A substance over form
  approach should be adopted."
  - "Class" indicators: same issuer + interchangeability (same rights — dividend, voting, claim on
    assets, liquidation proceeds). Multiple classes within one issuance do not defeat the test as
    long as each class has clearly defined and distinguishable rights.
  - MiFID II Art 4(1)(44) definition governs. Instruments of payment are excluded; MiFID II gives no
    definition, and ESMA reads it as a crypto-asset used as a **medium of exchange**, with hybrid
    cases resolved case-by-case.
- **Status:** these are Art 16 ESMA-Regulation guidelines — NCAs and financial market participants
  "must make every effort to comply"; NCAs must notify comply / intend-to-comply / non-comply within
  two months. They are **not** directly binding law, and ESMA states its examples "should not be
  interpreted as a definitive classification nor substitute… the necessary case-by-case analysis."
- The guidelines applied **60 calendar days from publication in all official EU languages**.

`UNSETTLED` The MiCA/MiFID boundary is a case-by-case NCA determination across 27 member states with
no single authority making the call, and ESMA's own guidelines disclaim finality. Divergent national
classification of the same token is a live risk, not a theoretical one.

### 2.3 The DLT Pilot Regime — Regulation (EU) 2022/858 — and why uptake failed

Primary source: **ESMA Report on the functioning and review of the DLT Pilot Regime (Art 14 DLTR),
ESMA75-117376770-460, published 25 June 2025**, covering 23 March 2023 to 31 May 2025:
https://www.esma.europa.eu/sites/default/files/2025-06/ESMA75-117376770-460_Report_on_the_functioning_and_review_of_the_DLTR_-_Art.14.pdf
ESMA press release: https://www.esma.europa.eu/press-news/esma-news/esma-suggests-amendments-dlt-pilot-regime-make-it-permanent
Goodwin client alert, July 2025: https://www.goodwinlaw.com/en/insights/publications/2025/07/insights-otherindustries-reg-dlt-pilot-regime-esma-report-highlights

**The regime creates three infrastructure types:** DLT MTF (multilateral trading facility),
DLT SS (settlement system), and DLT TSS (combined trading and settlement system) — the last being a
combination that does not otherwise exist in EU law. Each may be granted case-by-case exemptions
from MiFID II, MiFIR and CSDR by its national competent authority, with an ESMA non-binding opinion.

**The whole population, as at 31 May 2025 — three entities:**

| Operator | Type | Country / NCA | Authorised | Status |
|---|---|---|---|---|
| **CSD Prague** (DLT Register) | DLT SS | Czech Republic / Czech National Bank | 11 Oct 2024 | Live |
| **21X AG** (21X DLT-TSS) | DLT TSS | Germany / BaFin | 3 Dec 2024 | Live (in operation since 21 May 2025) |
| **360X AG** (360X DLT-MTF) | DLT MTF | Germany / BaFin | 29 Apr 2025 | Pending |

ESMA's own summary: "uptake of the DLT Pilot Regime remains limited — with only three authorised
infrastructures… and minimal live trading activity."

**Why uptake failed, in ESMA's words:**

1. **The thresholds are commercially prohibitive.** DLTR Art 3 caps equity at **EUR 500 million**
   market capitalisation, debt at **EUR 1 billion** issue size, and sets a global ceiling of
   **EUR 6 billion** aggregate market value of DLT financial instruments admitted to trading on any
   one DLT MI. Art 5(8) lets credit institutions settle in commercial bank money outside CSDR
   Title IV only below the same EUR 6bn aggregate. ESMA: these "exclude many large-cap issuers and
   well-established instruments, limiting the commercial viability and attractiveness of DLT
   infrastructures," and "several potential applicants have cited this as the main deterrent to
   entering the regime." ESMA **recommends the Commission raise the thresholds**.
2. **There is no exit ramp — growth is punished.** DLTR **Art 7(7) requires a DLT MI that grows
   beyond the thresholds to wind down its activities**. ESMA calls this "a counterproductive outcome
   for all stakeholders involved: issuers, operators, and investors."
3. **Six-year sunset.** ESMA's first short-term recommendation is to "codify the DLT Pilot Regime
   permanently into law and remove the maximum six-year license duration."
4. **Eligible-asset scope excludes complex instruments.** DLTR Recital 23 ties eligibility to the
   MiFID II Art 25(3)–(4) "execution-only" category, so structured bonds, AIFs and certain ETPs are
   out — even for institutional investors who could buy them under MiFID II. ESMA thinks
   institutional investors "should not face the same limitations."
5. **No central bank money.** ESMA notes "the absence of central bank money settlement and limited
   fallback mechanisms increase exposure to edge-case failures," and that the ECB has not announced a
   timeline for DLT settlement linking to TARGET2
   (https://www.ecb.europa.eu/press/pr/date/2025/html/ecb.pr250220_1~ce3286f97b.en.html, 20 Feb 2025).
6. **National legal uncertainty persists**, specifically on: "the recognition of DLT-based transfers
   under existing settlement finality laws; the legal status of smart contracts used for automated
   corporate actions; the cross-border enforceability of ownership records maintained on public or
   semi-public blockchains."

ESMA explicitly holds up the **UK Digital Securities Sandbox** as the better model, because UK
regulators "have the power to disapply secondary legislation on a case-by-case basis with
consideration for proportionality," while warning "such a principles-based approach may be
challenging to implement in the EU, where divergences among the 30 EEA financial regulators may lead
to discrepancy in treatment of similar firms or business models."

**What the exemptions actually look like in practice** — this is the most useful part of the report
for anyone designing compliance infrastructure, because it shows what regulators demanded in return:

*CSD Prague* was exempted from **CSDR Arts 6, 7 (settlement fails), 35 (communication procedures),
38 (segregation of assets), 39 (settlement finality — it is not an SFD-designated system) and 40
(central bank money)**. It runs R3 Corda Enterprise, private and permissioned, initially a single
validating node controlled by CSD Prague, now two. It uses a **single-tier account model with
individual on-chain ownership** rather than omnibus accounts, which ESMA notes helps ensure clients
retain legal entitlement on insolvency of either the participant or the operator. Compensatory
measures it offered: enhanced finality controls, smart-contract auditing for segregation
transparency, periodic fails-management reporting to the Czech National Bank, and "strong KYC,
identity verification and secure node onboarding."

*21X AG* got a much broader package: **MiFID II Art 53(3)** — direct access by non-professional
clients including natural persons, i.e. **retail can access the venue with no MiFID intermediary** —
plus CSDR exemptions from the definitions in Art 2(1) ("dematerialised form", "transfer order",
"securities account", "participant"), Art 3 (book-entry), Arts 6–7 (fails), Art 19 (outsourcing of
core services), Art 37 (integrity of the issue), Art 38 (segregation), Arts 33–35 (participation,
transparency, communication), Art 39 (finality), Art 40 (central bank money) and Arts 50, 51, 53
(access links and interoperability). It runs on **Polygon PoS — a public blockchain — with a
permissioned access overlay enforced in smart contracts**. Its compensatory measures were:
**non-upgradable smart contracts** with deterministic behaviour; appropriateness assessments of
investor knowledge and experience; monthly discussions with BaFin and reporting of trading activity
including by natural persons; **wallet whitelisting and role-based permissions** controlling access
to the trading and settlement contracts; external audit and code review of all contracts before
deployment; and market surveillance tooling (ESMA names *eflow*).

*360X AG* requested **no MiFID II exemptions**. It does not operate on DLT itself: instruments are
issued under the German **Electronic Securities Act (eWpG)** and recorded on **Clearstream's D7**,
with settlement off-chain through Clearstream's CASCADE in compliance with **CSDR Art 3(2)**.

Legal grounding across all three is national, not EU: CSD Prague relies on Czech Civil Code
book-entry law; 21X and 360X both rely on the German **eWpG**. `UNSETTLED` — there is still no EU
instrument that determines when an on-chain record constitutes legal title; that remains national
property law.

**Where this goes next:** the Commission was expected to report to Parliament and Council within
three months of receiving ESMA's report. ESMA's long-term recommendation is either to make the Pilot
permanent, or to graduate successful DLT MIs into full licences by "embedding DLT-specific
provisions into existing sectoral frameworks." `UNVERIFIED` — I did not locate a published
Commission report responding to ESMA as at 5 August 2026.

### 2.4 The Transfer of Funds Regulation (TFR) — Regulation (EU) 2023/1113

Full text: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1113
(OJ L 150, 9.6.2023). Applies from **30 December 2024** (aligned with MiCA).

This is the EU's Travel Rule. Its most important feature for anyone building Travel Rule
infrastructure:

> **There is no de minimis threshold for crypto-asset transfers.**

Compare directly within the same regulation. For **transfers of funds** (fiat), Arts 5 and 6 give a
**EUR 1,000** simplification: below that, and where the transfer is not linked to others crossing
the threshold, only names and account numbers are required, and the payer's PSP need not verify the
payer information unless the funds came in as cash / anonymous e-money or there are suspicions.
For **transfers of crypto-assets**, Art 14 contains **no equivalent threshold at all**. Every
transfer, of any size, must carry the full data set.

**Article 14 — originator CASP obligations. Required originator data:**
(a) name; (b) **the originator's distributed ledger address** where the transfer is registered on a
DLT network, plus crypto-asset account number where one exists and is used; (c) crypto-asset account
number where the transfer is not on a DLT network; (d) **address including country name, official
personal document number and customer identification number, or alternatively date and place of
birth**; (e) the **LEI** or equivalent official identifier, "subject to the existence of the
necessary field in the relevant message format" and where provided by the originator.

**Required beneficiary data:** (a) name; (b) beneficiary's DLT address plus account number where
applicable; (c) account number where not on DLT; (d) LEI or equivalent, on the same conditional
basis.

**Article 14(4) — the provision that makes off-chain Travel Rule protocols legal:**
> "The information… shall be submitted **in advance of, or simultaneously or concurrently with**, the
> transfer of crypto-assets and in a secure manner and in accordance with Regulation (EU) 2016/679.
> The information… **shall not be required to be attached directly to, or be included in, the
> transfer of crypto-assets.**"

That is the explicit EU legal basis for a messaging layer decoupled from the settlement event — and
it also imports **GDPR compliance directly into the transmission channel** as a condition of
validity.

**Article 14(6)–(8):** the originator CASP must verify the originator information against
"documents, data or information obtained from a reliable and independent source" before transferring,
and **"shall not allow for the initiation, or execute any transfer, of crypto-assets before ensuring
full compliance with this Article."** Verification is deemed done where identity was verified under
AMLD Art 13 and the information retained under AMLD Art 40, or where AMLD Art 14(5) applies.

**Self-hosted wallets — Art 14(5) (sending) and Art 16(2) (receiving):** the CASP must obtain and
hold the full Art 14(1)–(2) information and ensure the transfer can be individually identified.
**Above EUR 1,000**, the CASP must "take adequate measures to assess whether that address is owned
or controlled by" its own customer. This EUR 1,000 figure is the only crypto threshold in the TFR
and it governs *wallet-ownership proof*, not data transmission.

**Article 16(3):** before releasing crypto-assets to the beneficiary, the beneficiary CASP must
verify the accuracy of the beneficiary information from a reliable and independent source.

**Article 17 — what to do with incomplete data:** the beneficiary CASP needs risk-based procedures
to decide whether to execute, reject, return or suspend. On becoming aware information is missing or
incomplete, it must, on a risk-sensitive basis and without undue delay, either (a) reject the
transfer or return the assets to the originator's account, or (b) request the missing information
before releasing. Where a counterparty CASP **repeatedly** fails, escalating steps are required —
starting with warnings and deadlines.

**Article 15:** batch file transfers from a single originator are relieved from per-transfer Art
14(1) data provided the batch carries the full information, verification was done, and each
individual transfer carries the originator's DLT address / account number / unique transaction
identifier.

**EBA Travel Rule Guidelines**, issued **4 July 2024**, applying from **30 December 2024**:
https://www.eba.europa.eu/publications-and-media/press-releases/eba-issues-travel-rule-guidance-tackle-money-laundering-and-terrorist-financing-transfers-funds-and
They specify what information must accompany a transfer and the steps PSPs, intermediary PSPs, CASPs
and **intermediary CASPs (ICASPs)** must take to detect missing or incomplete information and what
to do about it. Guidelines page:
https://www.eba.europa.eu/activities/single-rulebook/regulatory-activities/anti-money-laundering-and-countering-financing-terrorism/guidelines-information-requirements-relation-transfers-funds-and-certain-crypto-assets-transfers

The TFR also amended AMLD5 (Directive (EU) 2015/849) to subject MiCA-authorised CASPs to the same
AML/CFT requirements and supervision as credit and financial institutions.

### 2.5 The AML package — AMLR (EU) 2024/1624 and AMLA

Full text: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1624 (OJ L, 2024/1624, 19.6.2024).
Applies directly in Member States from **10 July 2027** (DLA Piper:
https://www.dlapiper.com/insights/publications/global-anti-corruption-perspective/new-eu-anti-money-laundering-rules-what-to-know).

**Article 79(1)** is the operative crypto prohibition:
> "Credit institutions, financial institutions and crypto-asset service providers **shall be
> prohibited from keeping** anonymous bank and payment accounts, anonymous passbooks, anonymous
> safe-deposit boxes or **anonymous crypto-asset accounts as well as any account otherwise allowing
> for the anonymisation of the customer account holder or the anonymisation or increased obfuscation
> of transactions, including through anonymity-enhancing coins.**"

Recital 160 confirms the carve-out: "That prohibition **does not apply to providers of hardware and
software or providers of self-hosted wallets** insofar as they do not possess access to or control
over those crypto-asset wallets."

Recitals 29–30 require CASPs' risk-based internal controls and business-wide risk assessments to
specifically address **transactions with self-hosted wallets / addresses**.
Recital 161 introduces the Union-wide **EUR 10,000 cash payment limit**.

`UNSETTLED` The interaction between Art 79's prohibition on "increased obfuscation of transactions"
and privacy-preserving compliance designs (ZK proofs, shielded pools with viewing keys) is untested.
The recital's carve-out is drafted for non-custodial software providers, not for a custodial or
regulated service that uses privacy technology internally.

### 2.6 eIDAS 2.0 and the EU Digital Identity Wallet

**Regulation (EU) 2024/1183 of 11 April 2024**, amending Regulation (EU) No 910/2014 to establish the
European Digital Identity Framework. In force since **20 May 2024**.
Full text: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1183

**The clock that matters.** Both key deadlines run from the entry into force of the implementing acts
under Arts 5a(23) and 5c(6). The first five implementing acts — including **Commission Implementing
Regulation (EU) 2024/2977 of 28 November 2024** on person identification data and electronic
attestations of attributes issued to EUDI Wallets — were published in the OJ on 4 December 2024 and
**entered into force on 24 December 2024**
(https://eur-lex.europa.eu/eli/reg_impl/2024/2977/oj/eng ;
Commission library page: https://digital-strategy.ec.europa.eu/en/library/implementing-regulation-european-digital-identity-wallets ;
Société Générale Securities Services note: https://www.securities-services.societegenerale.com/en/insights/views/news/eidas-regulations-entered-into-force-on-24-december-2024/).

Therefore:
- **Art 5a(1):** each Member State must provide at least one EUDI Wallet **within 24 months** of that
  date → **by 24 December 2026** (about five months from now).
- **Art 5f(2):** private relying parties — expressly including **banking and financial services**,
  excluding micro and small enterprises — that are required by Union or national law, **or by
  contractual obligation**, to use strong user authentication for online identification, must accept
  the EUDI Wallet **no later than 36 months** from that date → **by 24 December 2027** — and only
  **on the voluntary request of the user**.
- **Art 5f(1):** Member States must accept the wallet for public-sector online services.
- **Art 5f(3):** very large online platforms under DSA Art 33 must accept and facilitate wallet use
  for authentication.

**Design features relevant to reusable KYC:**
- Art 5a(3): the **source code of the wallet application software components must be open-source
  licensed** (Member States may withhold specific non-device components for justified reasons).
- Art 5a(4): the user must be able to "securely request, obtain, select, combine, store, delete,
  share and present, under the sole control of the user, person identification data and… electronic
  attestations of attributes… **while ensuring that selective disclosure of data is possible**";
  generate and locally store encrypted **pseudonyms**; wallet-to-wallet authentication and exchange;
  and a **common dashboard logging all transactions**, listing every relying party connected to and
  the data exchanged, with one-click **GDPR Art 17 erasure requests** and one-click reporting of a
  relying party to the national DPA.
- Art 5a(5)(b): the wallet must **not provide any information to trust service providers of
  electronic attestations of attributes about the use of those attestations** — i.e. the credential
  issuer must not be able to observe where the credential is presented. This is a hard architectural
  constraint that rules out phone-home verification models.
- Art 5a(11): provided under an electronic identification scheme with **assurance level high**.
- Art 5a(13): issuance, use and revocation **free of charge to all natural persons**.
- Art 5a(14): the wallet provider must not collect usage information beyond what is necessary, and
  must not combine PID or other wallet data with data from its other services; wallet data must be
  kept **logically separate**.
- Art 5a(15): **use of the wallet is voluntary**, and no one may be disadvantaged for not using it.
- Art 5a(9): validity must be revocable on user request, on compromise, or **on the death of the
  user or cessation of the legal person**.
- Art 5e: on an unremedied security breach, the Member State must **withdraw** wallets within three
  months and revoke their validity.
- Art 45e: within 24 months of the same date, Member States must enable qualified trust service
  providers to **verify attributes electronically against public-sector authentic sources**.

**Why this matters to tokenized RWA:** eIDAS 2.0 is the only jurisdiction-scale, legally mandated,
selective-disclosure identity credential system in the world with a fixed date. From 24 December 2027
a MiCA CASP or a MiFID firm doing online onboarding in the EU must accept it on request. It is a
government-issued rail for exactly the "Status" pillar GL1 describes — and it is free at the point
of use to natural persons, which caps what any private reusable-KYC vendor can charge in the EU
consumer segment. `UNVERIFIED` — I did not verify how many Member States have actually shipped a
production wallet as at August 2026; slippage against the December 2026 date is widely expected but I
have no primary source confirming the current state.

### 2.7 EU — what is unsettled

- `UNSETTLED` Whether an on-chain record constitutes legal title. No EU instrument resolves it; the
  three DLT Pilot entities each lean on national law (Czech Civil Code; German eWpG). ESMA lists
  "cross-border enforceability of ownership records maintained on public or semi-public blockchains"
  as an open risk.
- `UNSETTLED` Settlement finality for DLT transfers under the SFD. CSD Prague operates with an
  exemption from CSDR Art 39 and is expressly **not** an SFD-designated system.
- `UNSETTLED` The legal status of smart contracts executing automated corporate actions (ESMA's own
  wording).
- `UNSETTLED` The MiCA / MiFID II classification boundary in edge cases; determined by 27 NCAs
  case-by-case against non-binding ESMA guidelines.
- `UNSETTLED` Whether AMLR Art 79's "increased obfuscation" prohibition catches privacy-preserving
  compliance architectures.
- `UNVERIFIED` The Commission's response to ESMA's DLT Pilot report; the current EUDI Wallet rollout
  status; whether any Member State shortened the MiCA transitional regime and by how much.

---

## 3. United States

The US posture reversed between 2024 and 2026. The reversal is real and documented, but it has a
sharp edge for tokenized RWA: **the more the SEC frees ordinary crypto tokens from securities law,
the more clearly it isolates tokenized traditional securities as the one category that is
unambiguously, permanently in scope.**

### 3.1 The single most important US fact for tokenized RWA

SEC Chairman Paul Atkins, "The SEC's Approach to Digital Assets: Inside 'Project Crypto'",
**12 November 2025**:
https://www.sec.gov/newsroom/speeches-statements/atkins-111225-secs-approach-digital-assets-inside-project-crypto

> "**a stock is still a stock** whether it is a paper certificate, an entry in a DTCC account, or
> represented by a token on a public blockchain. A bond does not stop being a bond because its
> payment streams are tracked using smart contracts. Securities, however represented, remain
> securities. That is the easy part."

And in his four-category taxonomy:
> "Fourth, and finally, '**tokenized securities' are and will continue to be securities.** These
> crypto assets represent the ownership of a financial instrument enumerated in the definition of
> 'security' that is maintained on a crypto network."

The other three categories he lists as **not** securities are **digital commodities / network
tokens** (value derived from programmatic operation of a functional and decentralized crypto
system), **digital collectibles** (art, music, video, trading cards, in-game items, memes), and
**digital tools** ("a membership, ticket, credential, **title instrument, or identity badge**").

### 3.2 The March 2026 announcement: a token taxonomy is being implemented

Atkins, "Regulation Crypto Assets: A Token Safe Harbor", **17 March 2026**:
https://www.sec.gov/newsroom/speeches-statements/atkins-remarks-regulation-crypto-assets-031726

> "As we speak, the Commission is implementing a token taxonomy and investment contract
> interpretation. Our interpretation… establishes **four asset categories that are not deemed
> securities: digital commodities, digital collectibles, digital tools, and payment stablecoins under
> the GENIUS Act.** With these categories in place, the interpretation then clarifies that **only one
> crypto asset class remains subject to the securities laws: digital securities, namely traditional
> securities that are tokenized.**"
>
> "We are not the Securities and Everything Commission, anymore."

He then previewed three components of a proposed rule he called **Regulation Crypto Assets**,
explicitly descended from Commissioner Peirce's February 2020 Token Safe Harbor:

| Component | What Atkins described (all figures his own illustrative "say" numbers) |
|---|---|
| **Startup exemption** | Time-limited registration exemption for offerings of investment contracts involving certain crypto assets; up to ~**4 years**; raise up to ~**$5 million** in that period; non-exclusive (other exemptions stay available); notices to the Commission on entry and exit; principles-based white-paper-style disclosure on a public website |
| **Fundraising exemption** | New offering exemption; up to ~**$75 million** in any 12-month period; file a disclosure document with the Commission containing the same principles-based disclosure plus the issuer's financial condition and financial statements |
| **Investment contract safe harbor** | Exclusion from "security" once the issuer has completed or permanently ceased all essential managerial efforts it represented or promised; rule-based rather than facts-and-circumstances; optional |

`UNSETTLED` / `UNVERIFIED` — as of Atkins's speech these were **not yet proposed rules**. He said
"In the coming weeks, I expect the Commission to consider releasing such a proposed rule for public
comment." I could not verify whether a proposing release actually issued between 17 March 2026 and
today. **Treat Regulation Crypto Assets as announced-but-not-law.**

Atkins's *Howey* reasoning, which is the doctrinal heart of the change: an investment contract is a
**relationship, not a permanent label on an object**; it "can be performed and… can expire";
representations or promises generating *Howey* reliance "must be **explicit and unambiguous** as to
the essential managerial efforts to be undertaken by the issuer"; and a token separates from the
investment contract when the issuer "either fulfils the representations or promises, fails to
satisfy them, or they otherwise terminate." He illustrates this with the actual Howey citrus grove,
now a golf course: "a token is no more a security because it was once part of an investment contract
transaction than a golf course is a security because it used to be part of a citrus grove investment
scheme."

He also said he has asked staff to prepare recommendations that would **allow tokens tied to an
investment contract to trade on non-SEC-regulated platforms**, including CFTC registrants or state
regimes, while capital formation stays with the SEC — the "super-app" concept. Anti-fraud provisions
still apply to misstatements in connection with the sale of an investment contract even where the
underlying asset is not itself a security.

### 3.3 SEC staff Statement on Tokenized Securities — 28 January 2026

Issued jointly by the **Division of Corporation Finance, Division of Investment Management and
Division of Trading and Markets**:
https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities

This is the most operationally detailed US document on tokenized RWA in existence. Its definition:

> "A tokenized security is a financial instrument enumerated in the definition of 'security' under
> the federal securities laws that is formatted as or represented by a crypto asset, where **the
> record of ownership is maintained in whole or in part on or through one or more crypto networks**."

Two top-level categories: securities tokenized **by or on behalf of the issuer**, and securities
tokenized **by third parties unaffiliated with the issuer**.

**A. Issuer-sponsored tokenized securities**

Model A1 — *DLT is the master securityholder file*: "the issuer (or its agent) integrates DLT into
the systems that it uses to record owners of the security (the '**master securityholder file**'),
such that a transfer of the crypto asset on the crypto network results in a transfer of the security
on the master securityholder file… the only difference between a security issued in this manner and
securities issued in traditional format is that instead of maintaining the master securityholder
file through conventional, offchain database records, the issuer (or its agent) maintains the master
securityholder file on one or more crypto networks, which functionally are onchain database
records." The staff expressly contemplate a hybrid: onchain data (wallet address, quantity owned,
issue date) associated with offchain data (holder name and address).

Model A2 — *DLT is a signalling layer only*: the security is issued offchain and a crypto asset is
issued to holders. The crypto asset "does not convey any rights, obligations, or benefits of the
security" and is not integrated into the master securityholder file. But note the staff's
characterisation: "**the transfer of the crypto asset, which is a securities transaction**, operates
to notify the issuer (or its agent) to record the transfer of ownership on the master securityholder
file." Even a pure pointer token transfer is a securities transaction.

Class analysis: a single class may be issued in multiple formats and holders may convert between
them; format "does not affect application of the federal securities laws." But a tokenized security
*could* be a separate class — and if it is "of substantially similar character" with "substantially
similar rights and privileges", it may be treated as the **same class** for certain purposes
(Exchange Act §§12(g)(5), 15(d)(1) are cited). Investment Company Act issuers issuing in multiple
formats may raise **multi-class issues under ICA §18**.

**B. Third-party-sponsored tokenized securities**

Blunt warning: "holders of the crypto asset may be exposed to risks with respect to the third party,
such as **bankruptcy**, to which a holder of the underlying security would not necessarily be
exposed." Two observed models:

1. **Custodial** — a **tokenized security entitlement**. The third party creates a UCC security
   entitlement formatted as a crypto asset; the underlying security is held in custody; the crypto
   asset evidences the holder's direct or indirect interest. The staff say the "**digital custodial
   receipt**" model they are aware of is not separate or distinct from this and is not addressed
   separately.
2. **Synthetic** — a **linked security** (the third party's own security giving synthetic exposure;
   may be a structured note or exchangeable stock) or a **tokenized security-based swap**.
   If it is a security-based swap, the third party **may not offer or sell it to persons who are not
   eligible contract participants** unless a Securities Act registration statement is in effect
   (Securities Act §5(e)) **and** transactions are effected on a national securities exchange
   (Exchange Act §6(l)). That combination is, in practice, close to prohibitive for retail synthetic
   tokenized equities in the US.

**The critical assumption in footnote 5** — the whole statement is built on it:
> "we assume that tokenized securities are **not subject to any restriction on transfer imposed by
> the issuer** and are properly issued and transferred under applicable **state law**, and that, in
> each instance, a transfer of the crypto asset results in a transfer of control of the security or
> security entitlement and/or ownership… via an effective **indorsement, instruction, or entitlement
> order**, as the case may be. *See* **Article 8 of the Uniform Commercial Code**."

Read that carefully. The SEC staff explicitly **assumed away** the two hardest questions:
(i) whether an on-chain transfer effects legal transfer of title under state law, and
(ii) issuer-imposed transfer restrictions — which is precisely what ERC-3643, whitelists and
compliance layers are. `UNSETTLED` — the federal securities analysis is now reasonably clear; the
state-law property analysis is not, and the SEC did not touch it.

Footnote 13 also points to a **DTC no-action letter dated 11 December 2025**:
https://www.sec.gov/files/tm/no-action/dtc-nal-121125.pdf

### 3.4 Broker-dealer, custody and transfer agent — the 15 May 2025 reset

On **15 May 2025** the SEC's Division of Trading and Markets issued FAQs on crypto asset activities
and DLT, and simultaneously — with FINRA's Office of General Counsel — **withdrew the July 2019
Joint Staff Statement on Broker-Dealer Custody of Digital Asset Securities**.
- FAQs: https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions/frequently-asked-questions-relating-crypto-asset-activities-distributed-ledger-technology
- Withdrawal: https://www.sec.gov/newsroom/speeches-statements/withdrawal-joint-staff-statement-broker-dealer-custody-digital-asset-securities
- Sidley analysis, 2025: https://www.sidley.com/en/insights/newsupdates/2025/05/sec-paves-the-way-for-crypto-asset-activities-by-broker-dealers-and-transfer-agents

What changed (per Sidley):
- **Rule 15c3-3(b)(1)/(c) possession-or-control applies only to crypto assets that ARE securities**,
  not to non-security crypto assets.
- **One broker-dealer may now carry all three** for a customer: crypto-asset securities, non-security
  crypto assets, and traditional securities. The **Special Purpose Broker-Dealer** framework
  (Exchange Act Release No. 90788, 23 Dec 2020) is confirmed as a **safe harbour, not mandatory**.
  A non-SPBD broker-dealer can do the same activities inside an existing BD, though FINRA may require
  a materiality consultation or a continuing membership application under **FINRA Rule 1017(a)(5)**.
- **Control can be established via a bank custodian** under Rule 15c3-3(c)(5), subject to the
  written no-lien acknowledgement. The 2019 Joint Statement had cast doubt on this.
- Consequences of electing to carry crypto-asset securities: they hit the stock record under Rule
  17a-3(a)(5), triggering **quarterly count/verification under Rule 17a-13**, with net-capital and
  reserve-formula consequences for short security differences, and the external auditor must be able
  to audit internal controls over the possession-or-control and quarterly count obligations to
  PCAOB standards under Rule 17a-5(d)(3).

**Transfer agents — the part that matters most for a compliance/registry product:**
- Registered transfer agents **may rely on DLT to maintain the master securityholder file**
  (defined in Rule 17Ad-9(b) as "the official list of individual securityholder accounts").
- Transfer agents are **not required to keep an off-chain duplicate or "digital twin"** of the master
  securityholder file, provided the securities-law requirements are met.
- Rule 17Ad-9 normally permits multiple linked automated files only for uncertificated securities of
  registered investment companies. The FAQs **extend that concept to DLT**: the master securityholder
  file may comprise multiple files or systems, with some required information **on-chain and some
  off-chain**, provided records are "at all times secure, accurate, up-to-date, and produceable to
  the Commission and Staff in an easily-readable format."
- Registration is not always required: whether a person acting as transfer agent for crypto-asset
  securities must register with the SEC "depends on the services performed and whether the securities
  are 'Section 12' securities" — the same analysis as for traditional securities. Registration is via
  **Form TA-1** (https://www.sec.gov/files/formta-1.pdf) under Exchange Act §17A(c).
- Commissioner Peirce described the FAQs as "**incremental, not comprehensive**." They are staff
  views: "no legal force or effect" and they "do not alter or amend applicable law."

There is at least one live example of a blockchain filing to become a registered transfer agent:
**Injective filed Form TA-1** to maintain tokenized securities ownership records on-chain
(https://cryptobriefing.com/injective-sec-transfer-agent-registration/). `UNVERIFIED` — I did not
confirm the filing on EDGAR or its current status.

### 3.5 Exempt offerings — the actual toolkit for a tokenized issuance

SEC overview: https://www.sec.gov/resources-small-businesses/exempt-offerings (last reviewed
26 Jan 2026). Summary chart: https://www.sec.gov/files/2024-ospb-overview-capital-raising-exemptions-table-2.pdf

| Exemption | Cap | General solicitation | Investors | Notes |
|---|---|---|---|---|
| **Rule 506(b)** | No cap | **Prohibited** | Unlimited accredited + up to **35 non-accredited in any 90-day period** | Form D within 15 days of first sale |
| **Rule 506(c)** | No cap | **Permitted** | **All purchasers must be accredited**, and the issuer must take **reasonable steps to verify** | Form D; see verification relief below |
| **Rule 504** | **$10m** / 12 months | Limited | — | Often used for regional multi-state offerings |
| **Regulation A** (Tier 2) | **$75m** / 12 months | Permitted | Retail permitted, with investment limits for non-accredited | "Mini-IPO"; ongoing reporting |
| **Regulation Crowdfunding** | **$5m** / 12 months | Via an intermediary only | Retail, with limits | Must go through a registered broker-dealer or funding portal |
| **Rule 147 / 147A** | — | — | Intrastate only | §3(a)(11) safe harbour |
| **Rule 701** | — | — | Employees, consultants, advisors | Compensatory, non-capital-raising; not for Exchange Act reporting companies |

**Regulation S** is the offshore safe harbour from Securities Act §5 — offers and sales made outside
the US in offshore transactions with no directed selling efforts into the US. It is routinely paired
with Reg D (Reg D for US accredited investors, Reg S for non-US investors in the same raise). `UNVERIFIED`
— I did not retrieve the Reg S rule text (Rules 901–905) in this session; the category-by-category
distribution compliance periods (40 days / 6 months / 1 year depending on issuer category and
security type) should be confirmed against 17 CFR 230.901–905 before relying on them.

**Accredited investor** — 17 CFR 230.501(a): https://www.law.cornell.edu/cfr/text/17/230.501
Institutional categories include banks, registered broker-dealers, registered or exempt-reporting
investment advisers, insurance companies, registered investment companies, BDCs, SBICs, Rural
Business Investment Companies, state/political-subdivision employee plans with assets over **$5
million**, ERISA plans meeting fiduciary or **$5 million** asset tests, 501(c)(3) organisations,
corporations, business trusts, partnerships and LLCs not formed to acquire the securities with
assets over **$5 million**, and directors/executive officers/general partners of the issuer.
Natural persons qualify on individual or joint net worth exceeding **$1,000,000**, **excluding the
primary residence** as an asset and excluding indebtedness secured by it up to the residence's
estimated fair market value (with an excess-indebtedness carve-back).

**The March 2025 verification relief — this is the one that unlocks 506(c) at scale.**
On **12 March 2025** Corp Fin issued a no-action letter to Latham & Watkins:
https://www.sec.gov/rules-regulations/no-action-interpretive-exemptive-letters/division-corporation-finance-no-action/latham-watkins-503c-031225
(incoming letter: https://www.sec.gov/files/corpfin/no-action/latham-watkins506c-031225-incoming.pdf)
Morgan Lewis analysis, 20 March 2025:
https://www.morganlewis.com/pubs/2025/03/new-sec-guidance-eases-burden-in-rule-506c-accredited-investor-verification-requirements

The staff agreed that an issuer may rely on **minimum investment amounts** as a reasonable step to
verify accredited status, where:
- the minimum is at least **$200,000 for natural persons** and at least **$1,000,000 for legal
  entities**;
- the issuer obtains **written representations** that the purchaser is accredited **and has not
  financed the investment through a third party**; and
- the issuer has **no actual knowledge** of facts indicating the purchaser is not accredited or did
  finance the investment.

Morgan Lewis notes this was the **first no-action letter interpreting Rule 506(c) since the rule was
adopted in 2013**, and that the relief also helps issuers migrating a live offering from 506(b) to
506(c). State blue-sky notice filings and fees still apply — and may increase where the solicitation
reaches the general public.

**Why this matters to a compliance layer:** the *cheapest legally sufficient* accreditation check
for a large-ticket tokenized offering is now a minimum-investment gate plus a representation, not a
document-collection exercise. That compresses the value of pure accreditation-verification products
at the high end while leaving the sub-$200k retail-adjacent tier still needing real verification.

### 3.6 ATS and market structure

- Secondary trading of tokenized securities in the US runs through a **registered broker-dealer
  operating an ATS under Regulation ATS**, with FINRA membership, or a national securities exchange.
  FINRA's guidance for ATS applicants: https://www.finra.org/compliance-tools/map-tools/alternative-trading-systems-guidance
  Current ATS list: https://www.sec.gov/foia/frequently-requested-documents/alternative-trading-system-ats-list
- Commissioner Peirce, "And Then Some: Request for Information Regarding National Securities
  Exchanges and Alternative Trading Systems", **17 December 2025**:
  https://www.sec.gov/newsroom/speeches-statements/peirce-12172025-then-some-request-information-regarding-national-securities-exchanges-alternative-trading-systems
  — the Commission issued an RFI on the exchange/ATS framework. `UNVERIFIED` — I did not read the
  RFI itself or any resulting proposal.
- There is a **no-action letter from Trading and Markets to FINRA** reported as easing settlement of
  digital asset securities. `UNVERIFIED` — I have this only from JD Supra topic listings
  (https://www.jdsupra.com/topics/alternative-trading-system-ats/digital-assets/) and did not
  retrieve the letter. Do not cite it without pulling the primary document.

### 3.7 The SEC Crypto Task Force

- Established January 2025, led by **Commissioner Hester Peirce**. Landing page:
  https://www.sec.gov/securities-topics/crypto-task-force
  Sub-pages: meetings log, FAQs, roundtables, written input, and an "On the Road" regional series
  (https://www.sec.gov/featured-topics/crypto-task-force/crypto-task-force-road ; announcement press
  release 2025-102: https://www.sec.gov/newsroom/press-releases/2025-102-road-sec-crypto-task-force-host-series-roundtables-across-us).
- Peirce's opening statement was "The Journey Begins", **4 February 2025**.
- **What it actually produced**, on the SEC's own account and Atkins's: the token taxonomy framework
  described above "follows months of roundtables, **more than a hundred meetings** with market
  participants, and **hundreds of written submissions** from the public" (Atkins, 12 Nov 2025). The
  Task Force is a consultation and agenda-setting body — it publishes meeting logs and written input,
  not rules. Every binding output has come from the Commission or its Divisions, not the Task Force.
- Practical value of its public record: the **meeting log and written-input archive** are a directory
  of who is lobbying the SEC on tokenization and what they asked for.
  https://www.sec.gov/featured-topics/crypto-task-force/crypto-task-force-written-input

### 3.8 Legislation

**GENIUS Act — enacted.** Signed **18 July 2025**, Public Law 119-27
(https://www.congress.gov/119/plaws/publ27/PLAW-119publ27.pdf).
Sidley summary: https://www.sidley.com/en/insights/newsupdates/2025/07/the-genius-act-a-framework-for-us-stablecoin-issuance
- Defines a **payment stablecoin** as a digital asset designed for payment/settlement that the issuer
  is obligated to convert, redeem or repurchase for a fixed monetary value and represents (or creates
  the reasonable expectation) will hold a stable value. **Expressly excludes** national currencies,
  deposits, **and securities under the federal securities laws**. Payment stablecoins are **not
  federally insured**.
- Only a **permitted payment stablecoin issuer** may issue in the US: (i) a subsidiary of an insured
  depository institution approved by its federal banking agency; (ii) a **federal qualified** issuer
  approved by the **OCC** (may be a nonbank, an uninsured national bank, or a federal branch of a
  foreign bank); or (iii) a **state-qualified** issuer approved by a state regulator.
- A **state-qualified issuer under $10 billion** outstanding may stay state-only if the state regime
  is certified **"substantially similar"** to the federal regime by the **Stablecoin Certification
  Review Committee** (Treasury Secretary, Fed Chair, FDIC Chair). At or above $10bn, federal
  oversight attaches absent a waiver.
- **Non-financial public companies** (and their majority-owned subsidiaries/affiliates) may not issue
  a payment stablecoin without a **unanimous** SCRC finding on safety and soundness, financial
  stability, the Deposit Insurance Fund, and compliance with data-use limits on nonpublic personal
  information from stablecoin transaction data.
- **Interest or yield to holders is prohibited**, for both permitted and foreign issuers.
- A stablecoin **not** issued by a permitted issuer is not cash or a cash equivalent for accounting,
  is not eligible as cash/cash-equivalent margin or collateral for FCMs, DCOs, broker-dealers,
  registered clearing agencies or swap dealers, and is not an acceptable wholesale settlement asset
  between banking organisations.
- Reserves must back outstanding stablecoins at least **1:1**.
- The Act **does not address** whether permitted issuers get **Federal Reserve accounts**.

**CLARITY Act — still not law as at 5 August 2026.**
- The House passed a version of the Digital Asset Market Clarity Act in 2025.
- The **Senate Banking Committee advanced its own version on 14 May 2026 by 15–9**
  (https://www.tapbit.com/en/learn/article/clarity-act-senate-crypto-bill-status-20260804 —
  secondary source, treat the vote count as needing confirmation).
- **On 22 July 2026 Senate Republicans released an updated combined text** merging the Senate Banking
  substitute with the Senate Agriculture Committee's Digital Commodity Intermediaries Act.
  Davis Wright Tremaine analysis, July 2026:
  https://www.dwt.com/blogs/financial-services-law-advisor/2026/07/senate-updates-crypto-market-bill
  (bill text mirror: https://www.dwt.com/-/media/files/2026/07/clarityact.pdf)
  Notable contents: the **network token / ancillary asset structure** is preserved; the SEC is
  directed to focus on **actual control of a distributed ledger system** when deciding whether persons
  are "acting in concert"; the SEC must adopt insider-trading rules for ancillary assets covering
  control persons and those with MNPI; new CFTC registration categories for **digital commodity pool
  operators and digital commodity trading advisors** and their associated persons; **provisional
  registration replaced by a notice-of-intent process** for digital commodity exchanges, brokers and
  dealers; explicit **federal preemption**; **AI innovation labs** at the Fed, FDIC, OCC, CFPB, NCUA
  and FHFA; new law-enforcement provisions including **compliance with lawful orders requiring
  stablecoin reissuance**; and preservation of existing private rights of action and federal/state
  anti-fraud enforcement.
- Reporting as at late July 2026 says the bill "sits on the calendar with no floor vote scheduled"
  ahead of the Senate's 10 August recess
  (https://tech-insider.org/clarity-act-2026-status/ ; https://www.disruptionbanking.com/2026/07/31/clarity-act-update-where-the-crypto-market-structure-bill-stands-right-now/ — both secondary).
- Atkins's own framing, 17 March 2026: "**Only Congress can ensure that regulation in this area is
  future-proofed** through comprehensive market structure legislation… *Regulation Crypto Assets* is
  a framework that would draw heavily from Congressional work over recent years, particularly the
  CLARITY Act."

`UNSETTLED` The entire US token-classification settlement currently rests on **staff statements,
speeches and a not-yet-proposed rule**, under one Chairman. None of it binds a future Commission or
a court. Atkins says so himself in every disclaimer: "the views I express here are my own as Chairman
and not necessarily those of the SEC as an institution or of the other Commissioners."

### 3.9 US — what is unsettled

- `UNSETTLED` **State law title transfer.** The SEC's January 2026 statement assumes UCC Article 8
  effectiveness rather than establishing it. Whether an on-chain transfer is an effective
  indorsement / instruction / entitlement order is a state-by-state question. UCC Article 12 (the
  2022 amendments creating "controllable electronic records") has been enacted unevenly across the
  states. `UNVERIFIED` — I did not check the current state-by-state enactment count for the 2022 UCC
  amendments.
- `UNSETTLED` **Issuer-imposed transfer restrictions** were expressly assumed away in the SEC
  statement's footnote 5, so there is no federal guidance on the securities-law treatment of on-chain
  whitelists, freezes or forced transfers.
- `UNSETTLED` Whether *Regulation Crypto Assets* will be proposed, in what form, and whether it
  survives judicial review.
- `UNSETTLED` Whether CLARITY becomes law and whether its network-token / ancillary-asset structure
  matches the SEC's four-category taxonomy.
- `UNVERIFIED` Status of the Trading & Markets no-action letter to FINRA on digital asset settlement;
  the DTC no-action letter of 11 December 2025 (URL captured but not read); Injective's Form TA-1
  status; whether any proposing release for Regulation Crypto Assets has issued.

---

## 4. Other jurisdictions

### 4.1 United Kingdom — Digital Securities Sandbox (DSS)

Joint Bank of England / FCA regime. This is the regime ESMA itself named as the model the EU should
copy.
- FCA page: https://www.fca.org.uk/firms/innovation/digital-securities-sandbox
- BoE dashboard (sandbox approval notices, limits, updates): https://www.bankofengland.co.uk/financial-stability/digital-securities-sandbox/digital-securities-sandbox-dashboard
- BoE guidance on operation of the DSS: https://www.bankofengland.co.uk/financial-stability/digital-securities-sandbox/guidance-on-operation-digital-securities-sandbox
- Final policy: **FCA PS24/12**, Digital Securities Sandbox joint Policy Statement and Final Guidance:
  https://www.fca.org.uk/publications/policy-statements/ps24-12-digital-securities-sandbox-joint-policy-statement-final-guidance
- Waivers and modifications guidance: https://www.bankofengland.co.uk/-/media/boe/files/financial-stability/digital-securities-sandbox/guidance-on-waivers-and-modifications-in-the-dss.pdf

**Timeline:** the DSS is **operational until December 2028**, extendable by Government. The
**application window is expected to close around March 2027**, so the regulators and participants can
prepare for transition to a possible permanent regime.

**Five gated stages:**

| Stage | Purpose | Legal designation |
|---|---|---|
| Initial application | Regulators identify eligible firms | none |
| **Gate 1 → Testing** | Test and engage with regulators to operate a trading venue or be a **Digital Securities Depository (DSD)** | Sandbox entrant |
| **Gate 2 → Go live** | Live business under initial limits | DSD / authorised operator of a trading venue |
| **Gate 3 → Scaling** | Grow with a path to full authorisation for DSDs | DSD / authorised operator of a trading venue |
| **Gate 4 → Permanent regime** | Full authorisation outside the DSS | to be decided — likely a **new category of Financial Market Infrastructure** |

A Gate 1 approval and Sandbox Approval Notice (SAN) does **not** permit live activity; Gate 2 does.
SANs for each entrant are published individually on the BoE dashboard, and the Bank sets aggregate
asset-class capacity limits for financial-stability reasons.

**In-scope instruments:** equities; corporate and government bonds; money market instruments such as
commercial paper and certificates of deposit; units in collective investment undertakings;
**emissions allowances**. The stated aim is that DSS securities be usable "in broadly the same way as
traditional securities" — including in repo and as derivative underlyings.

**Eligibility:** open to firms of any size and stage, existing authorised institutions or new
entrants, **provided they are legally established in the UK**.

**30 June 2026 — two material changes** (both on the BoE dashboard and FCA page):
1. **Stablecoins are now permitted as a DSS settlement asset**, case-by-case, against minimum
   requirements "closely aligned to those of the FCA's regime for UK issued qualifying stablecoins":
   universal right of redemption for all holders; backing assets as required for UK issuers under the
   FCA's final rules with **independent attestation of the 1:1 backing ratio by a qualified
   professional**; risk management of backing-asset composition and redemption; conflict management
   including **a separate legal entity for issuer and for custodian of backing assets**; oversight of
   contractual third parties; safeguarding of backing assets; financial-crime controls compliant with
   international standards; strong operational resilience; and **holders' right to claim against the
   backing assets in an insolvency**. A Gate 1 firm wanting to use one must seek a modification of the
   **Article 40** Gate 2 settlement-asset rules via the DSS Waiver Application Form.
2. **Retail access clarified.** Firms wanting to perform RAO-regulated activities to serve retail in
   the DSS need the relevant RAO permissions; these would "likely constitute **Category 2 ancillary
   activities**". Critically: "a DSD that wishes to facilitate non-professional (retail) clients
   **holding direct legal title to securities** (with neither themselves nor a third party acting as
   the regulated custodian) **must have passed Gate 3**" and may face additional disclosure
   requirements. That is the clearest statement by any regulator anywhere of what it takes to let
   retail hold tokenized securities directly in self-custody.

`UNVERIFIED` The current entrant list and how many have passed Gate 2. Secondary reporting says
**eight firms** were approved (https://www.mlex.com/mlex/articles/2331602/eight-firms-approved-for-uk-digital-securities-sandbox) and that **HSBC** was the first to receive a live
Digital Securities Depository green light, integrating with LSEG for a digital gilt
(https://www.ledgerinsights.com/hsbc-first-for-digital-securities-sandbox-green-light-integration-with-lseg-for-digital-gilt/).
Confirm against the BoE dashboard's SAN list before relying on either.

### 4.2 UAE — VARA (Dubai) and ADGM

**VARA** is the world's first purpose-built virtual asset regulator. Rulebooks:
https://rulebooks.vara.ae/ — "the sole authority regulating virtual assets across Dubai's free zones
and mainland, **except within the jurisdiction of the Dubai International Financial Centre (DIFC)**."
Its **Virtual Assets and Related Activities Regulations 2023** were published **7 February 2023**
under **Law No. (4) of 2022** Regulating Virtual Assets in the Emirate of Dubai. VARA states it
reserves the right to modify the regulations at its discretion on a regular basis.

The UAE therefore has **four separate regulators** with overlapping tokenization relevance —
**VARA** (Dubai ex-DIFC), **DFSA** (DIFC, "Investment Tokens" regime), **FSRA** (ADGM, digital
securities), and the **federal SCA/CMA**. `UNVERIFIED` — I did not read the DFSA Investment Token
rules, the ADGM FSRA digital securities guidance, or confirm the January 2026 federal CMA development
referenced by a secondary source (https://www.stobox.io/guides/uae). Treat the four-regulator map as
directionally right and the detail as unconfirmed.

### 4.3 Hong Kong — SFC

**"A-S-P-I-Re" regulatory roadmap, 19 February 2025** — five pillars (Access, Safeguards, Products,
Infrastructure, Relationships) and **12 initiatives**:
https://www.sfc.hk/en/News-and-announcements/Policy-statements-and-announcements/A-S-P-I-Re-for-a-brighter-future-SFCs-regulatory-roadmap-for-Hong-Kongs-virtual-asset-market
PDF: https://www.sfc.hk/-/media/EN/files/ER/ASPIRe/ASPIRe-roadmap-for-Hong-Kongs-virtual-asset-market-Eng.pdf

The roadmap frames the problem as "fragmented regulatory approaches, uneven liquidity distribution,
and risks stemming from concentrated holdings and speculation", citing a market "valued at over
US$3 trillion in 2024" with "annual trading volumes exceeding US$70 trillion", and notes the top 2%
of Bitcoin wallets are estimated to hold ~95% of supply while institutions control over 8%.

For tokenized securities specifically the operative instrument is the SFC's **Circular on
intermediaries engaging in tokenised securities-related activities, 2 November 2023** (as amended) —
referenced in the SFC's later circulars.

**Circular on expansion of products and services of virtual asset trading platforms (ref 25EC57)**:
https://apps.sfc.hk/edistributionWeb/gateway/EN/circular/doc?refNo=25EC57 — it cross-references both
the 2023 tokenised-securities circular and defines "stablecoin" by reference to **section 3 of the
Stablecoins Ordinance (Cap. 656)**.
Deacons alert on the June 2026 updates to SFC requirements on stablecoins and tokenised deposits,
24 June 2026: https://www.deacons.com/2026/06/24/updates-to-sfc-requirements-regarding-stablecoins-and-tokenised-deposits/

Separately, the **HKMA's AML/CFT framework for licensed stablecoin issuers under the Stablecoins
Ordinance** is cited by GL1 (see §1.8) as identifying **token-level compliance controls — whitelisting
of wallet addresses, closed-loop transfer restrictions — as one permissible option for satisfying
compliance obligations.** That is one of only two regulator-level acknowledgments of on-chain
whitelisting I found anywhere in this research.

`UNVERIFIED` I did not retrieve the 2023 tokenised-securities circular text or the HKMA stablecoin
AML guideline directly; the HKMA point is sourced from the GL1 white paper's footnote 1.

### 4.4 Switzerland — DLT Act and FINMA

The **DLT Act** (Federal Act on the Adaptation of Federal Law to Developments in Distributed Ledger
Technology) entered into force **1 August 2021**, inserting **Arts 73a ff. FinMIA** and creating a new
financial market infrastructure category. Swiss law recognises **ledger-based securities** —
"book-entry securities [that] are transferred and held on a blockchain" (FINMA's own wording). Swiss
federal overview: https://www.sif.admin.ch/en/dlt-blockchain-en

**DLT trading facility licence** — FINMA: https://www.finma.ch/en/authorisation/fintech/dlt-handelssystem
A licence is required where a facility for multilateral trading of DLT securities does **any one** of:
- admits participants under Art 73c(1)(e) FinMIA — i.e. **retail customers**;
- **holds DLT securities in central custody** under uniform rules and procedures; or
- **clears and settles** transactions in DLT securities under uniform rules and procedures.
The entity must be a **Swiss legal entity with registered office and head office in Switzerland**.
FINMA requires an **audit-firm audit before licensing**, publishes guidelines, and accepts pre-filing
project discussions.

**First licence — BX Digital AG, 18 March 2025**:
https://www.finma.ch/en/news/2025/03/20250318-mm-dlt-handelssystem/
- Sister company of BX Swiss AG, part of Boerse Stuttgart Group.
- Licensed as a **small DLT trading facility** (thresholds in FinMIO not to be exceeded), which brings
  "a certain degree of regulatory relief."
- **Offering is only to supervised participants, usually banks. BX Digital does not offer custody of
  DLT securities.**
- **Settlement runs on a public blockchain — specifically Ethereum** — with a connection to the
  **Swiss Interbank Clearing (SIC)** system operated on behalf of the Swiss National Bank. DvP is
  enforced by **a smart contract entered into by BX Digital**, enabling simultaneous payment from the
  buyer's SIC account when DLT securities transfer on the public chain.
- FINMA required "a strategy to ensure **business continuity (BCM)**, including with regard to the
  settlement infrastructure based on a public blockchain", and, to limit operational risk, "the
  operator to carry out **technical checks of the technology used, such as checking the source code
  used by smart contracts**."

This is the single most concrete example anywhere of a regulator licensing public-chain settlement of
regulated securities against central bank payment rails, and of a regulator explicitly requiring
smart-contract source-code review as a licence condition.

### 4.5 Japan — FSA

Japan is mid-transition. Two things to keep separate:

1. **Security tokens are already securities.** Under the FIEA, rights represented by securities
   (security tokens) are **excluded from the "cryptoasset" definition** and are regulated as
   securities. That position is unchanged by the 2026 reform.
2. **Ordinary crypto is being moved from the Payment Services Act to the FIEA.**
   - The FSA's Financial Council "Working Group on the Cryptoasset System" reported **10 December 2025**.
   - The **"Bill for Partial Amendment of the Financial Instruments and Exchange Act and the Payment
     Services Act" was submitted to the Diet on 10 April 2026.**
   - Reported final Diet approval **15 July 2026** (CoinDesk:
     https://www.coindesk.com/policy/2026/07/15/japan-reclassifies-crypto-as-a-financial-asset-paves-way-for-tax-cuts).
   - Effective **within one year of promulgation**, so the new regime is expected **during 2027**;
     certain enforcement provisions (e.g. increased criminal penalties for unregistered operators)
     take effect **20 days after promulgation**.
   Source for the bill analysis: Innovation Law (Japanese firm), 28 April 2026 / updated 18 May 2026:
   https://innovationlaw.jp/en/japans-2026-fiea-amendment-bill/
   PDF overview: https://innovationlaw.jp/wp-content/uploads/2026/05/Cryptoasset-Regulation_en.pdf

What the amendment does, per that analysis:
- New FIEA definitions: **"cryptoasset" (Art 2(49))** — importing the PSA definition, still excluding
  currencies, currency-denominated assets, **stablecoins (electronic payment instruments)** and
  **rights represented by securities (security tokens)**; NFTs in principle remain outside. And
  **"specified cryptoasset" (Art 2(50))** — a cryptoasset for which only specific persons have issuance
  authority.
- **New disclosure regime**: issuers and trading operators must publish information at offering and
  on an ongoing basis.
- Registration category changes from "cryptoasset exchange business" to **"cryptoasset trading
  business"**; **lending** becomes in-scope; new side-business restrictions, business management
  systems, **contingency reserves** and a **net capital ratio**; new regulation of **system providers**;
  cryptoasset investment management and advisory folded into the investment management/advisory
  regime.
- **Insider trading regulation is extended to cryptoassets**; new **stealth marketing** rules; and a
  civil provision **voiding contracts made by unregistered operators for undisclosed cryptoassets**.
- Administrative monetary penalties, enhanced criminal penalties, expanded SESC investigative
  authority, and emergency injunctive relief.

`UNVERIFIED` The 15 July 2026 enactment and the widely reported 20% flat tax and spot-ETF
consequences come from secondary sources only. The reported figure of "~105 tokens" moving regimes is
from low-quality blogs and should not be relied on.

### 4.6 Bermuda

**Digital Asset Business Act 2018 (DABA)**, administered by the **Bermuda Monetary Authority (BMA)**.
- Consolidated law: https://www.bermudalaws.bm/Laws/Consolidated%20Law/2018/Digital%20Asset%20Business%20Act%202018
- BMA FAQs: https://cdn.bma.bm/documents/2021-05-27-05-15-19-Digital-Asset-Business-FAQs-May-25.pdf
- BMA information bulletin on the licence application process (Feb 2024): https://cdn.bma.bm/documents/2024-02-21-11-17-19-Information-Bulletin-DAB-Application-ProcessFebruary-2024.pdf
- Harneys overview, 29 January 2026: https://www.harneys.com/our-blogs/regulatory/bermuda-digital-asset-business-act-2018/

Scope of "digital asset business": issuing, selling or redeeming digital assets; operating exchanges;
custodial wallet services; digital asset lending or derivative transactions.

**Three licence classes: Class F (full), Class M (medium-term), Class T (temporary, pilot testing).**
Requirements include detailed business plans, AML/ATF compliance evidence, fitness and propriety of
controllers and officers, **segregated client asset accounts protected from creditors**, indemnity
insurance or equivalent, audited annual financial statements with auditors obliged to report material
concerns to the BMA, controller-change approval, and a tribunal appeal route with further appeal on
points of law to the courts.

Separately, the **Digital Asset Issuance Act 2020** regulates primary token issuance in Bermuda; where
a token is a security, the issuer must comply with **both** DAIA and the **Investment Business Act
2003**. `UNVERIFIED` — that DAIA point is from a commercial guide
(https://tokenizestartup.com/countries/bermuda-daba-tokenization/), not a primary source.

### 4.7 Cayman Islands

**Virtual Asset (Service Providers) Act (VASP Act)**, 2024 Revision:
https://www.cima.ky/upimages/lawsregulations/VirtualAssetServiceProvidersAct2024Revision_1716397271.pdf
Walkers, 14 March 2025: https://www.walkersglobal.com/en/Insights/2025/03/Cayman-Islands-licensing-regime-for-virtual-asset-custody-providers-and-trading-platform-operators
CIMA notice: https://www.cima.ky/amendments-to-the-virtual-asset-service-providers-act-effective-1-april-2025
Carey Olsen update, 11 December 2025: https://www.careyolsen.com/insights/briefings/cayman-islands-digital-assets-december-2025-update

Two phases:
- **Phase 1 — registration**, in force **31 October 2020** (enforcement provisions from 31 January
  2021), covering any person carrying on a "virtual asset service" in the course of business using a
  Cayman entity or from within Cayman. "Virtual asset service" = issuance of virtual assets, or the
  business of providing, for or on behalf of another: (a) exchange between virtual assets and fiat;
  (b) exchange between convertible virtual assets; (c) transfer of virtual assets; (d) virtual asset
  custody service; or (e) participation in and provision of financial services related to a virtual
  asset issuance or sale.
- **Phase 2 — licensing, in force 1 April 2025**, for **virtual asset custody providers** and
  **trading platform operators**. Existing VASPs performing licensable activities had **90 days from
  1 April 2025** to apply.

Phase 2 adds prudential requirements, client disclosure (internal safeguards, insurance arrangements,
grievance procedures), **segregation of client assets from proprietary assets**, and expanded CIMA
supervision and enforcement powers. All applicants must file cybersecurity plans, risk management
strategies and asset-loss/theft prevention detail; **custody providers must disclose types and values
of digital assets held** and the custodial purpose; **trading platform operators must report projected
revenue and disclose the physical location of supporting hardware**.

**Fees:** custody provider licence applications start from **KY$30,000 (~US$36,000)**; trading
platform licence applications from **KY$50,000 (~US$60,000)**.

Cayman is also positioned as the leading offshore jurisdiction for **tokenised investment funds**,
tokenised debt issuances and tokenised real assets, and for the **Cayman Foundation Company** as a DAO
legal wrapper (Walkers; Carey Olsen). Carey Olsen's December 2025 update flags **CARF (the OECD
Crypto-Asset Reporting Framework)** obligations as the next compliance wave.

### 4.8 Liechtenstein

**Token and TT Service Provider Act (TVTG)**, in force **1 January 2020**.
FMA page: https://www.fma-li.li/en/supervision-regulation/fintech/tvtg
Act text: https://www.regierung.li/files/medienarchiv/950-6-01-09-2021-en.pdf

The TVTG defines legal requirements for services on "TT systems" (transaction systems based on
trustworthy technologies) and uses the **token container model** — a token is a neutral container into
which any right can be placed, with the legal treatment following the right rather than the token.

**Three corrections to the marketing version of this regime, straight from the FMA's own page:**
1. "**The TVTG is not part of Liechtenstein financial market law.** TT service providers are therefore
   **not classified as financial intermediaries** unless they engage in other activities requiring
   licensing."
2. "As a result, they are **not subject to European rules on licensing, registration, or
   supervision** – except for due diligence requirements." So **TVTG registration is not an EEA
   passport**, contrary to how it is often sold
   (e.g. https://finconduit.com/resources/liechtenstein-tvtg-crypto-licence).
3. "**TT service providers are not subject to ongoing supervision by the FMA.** The FMA only takes
   supervisory action based on the ad hoc reporting system provided for in the TVTG or upon receiving
   a third-party notification. Consequently, **the level of client protection ensured by supervision
   differs from that of a licensed financial intermediary.**"

The FMA also confirms the TVTG "has been amended several times, most recently to ensure that **MiCAR
and TVTG can continue to exist alongside each other while their respective areas of application remain
mutually exclusive**." The EEA passport in Liechtenstein comes from **MiCAR authorisation under
Article 63**, not from the TVTG — and the FMA's own news feed shows it granting exactly that (e.g.
Damoon Technology (Europe) AG, Vaduz, authorised as a CASP from **10 July 2026**).

---

# CROSS-CUTTING

## 5. The Travel Rule

### 5.1 The source obligation

The Travel Rule for virtual assets comes from **FATF Recommendation 16** (originally the wire
transfer recommendation) extended to virtual assets by the October 2018 amendments to the FATF
Recommendations and elaborated in **Recommendation 15 and its Interpretive Note (INR.15)**.

The obligation, in outline: an **originating VASP** must obtain, hold and **transmit required
originator and beneficiary information** to the beneficiary VASP or financial institution,
**immediately and securely**; the beneficiary VASP must obtain and hold the required information; and
both must make it available to competent authorities on request. FATF's baseline de minimis is
**USD/EUR 1,000**, below which a reduced data set may apply — but **jurisdictions have set thresholds
all the way down to zero**, and many have.

### 5.2 Where implementation actually stands — FATF's seventh Targeted Update, 16 July 2026

FATF news release: https://www.fatf-gafi.org/en/news/targeted-updated-va-vasps-2026.html
Report: https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-updated-virtualassets-vasps-2026.html
Detailed industry analysis (Notabene): https://notabene.id/post/fatfs-seventh-targeted-update-on-virtual-assets

**The headline numbers, from FATF and Notabene's reading of the report:**

| Metric | 2025 | 2026 |
|---|---|---|
| Jurisdictions with Travel Rule legislation **in force** | 73% | **83% (91 of 109)** |
| In force **or in progress** | 85% | **93% (102 of 109)** |
| R.15 technical compliance: **fully compliant** | 1 jurisdiction | **1 jurisdiction** |
| R.15: largely compliant | 29% | **34%** |
| R.15: partially compliant | 50% | **43%** |
| R.15: non-compliant | 21% | **22%** |
| Jurisdictions **prohibiting** VASPs | — (11% in 2023) | **23%** |
| Jurisdictions with a VA/VASP ML/TF/PF risk assessment | 76% | **86% (124 of 145)** |
| Assessed jurisdictions implementing mitigation in line with identified risks | — | **32% (48 of 149)** |
| Jurisdictions extending licensing to **offshore VASPs** by activity anchors | — | **34% (39 of 114)** |
| Jurisdictions that have assessed **DeFi** risks | — | **18%** (a further 9% in progress) |
| Jurisdictions that have **licensed or registered a DeFi arrangement** | — | **2** |

Methodology: 147 jurisdictions surveyed, 149 mutual evaluations and follow-up reports, plus the
December 2025 Virtual Assets Contact Group symposium. **Annex A** covers 69 jurisdictions — all FATF
members plus those with "materially important VASP activity", defined as **trading volume above
0.25% of the global total or a top-30 ranking by VA ownership and adoption** — together roughly
**97% of the global VA market**. Among the 63 in that group that do not fully prohibit VASP activity,
**55 (87%) have enacted the Travel Rule** and four more are in progress → **94% coverage**. Only
**Argentina, Cambodia, Colombia and Vietnam** report neither enacted nor in-progress frameworks.

**The single most important statistic in the report for anyone selling Travel Rule compliance:**

> Of the 91 jurisdictions with Travel Rule legislation in force, **55 (60%) have not issued a single
> finding, directive, or enforcement action on Travel Rule compliance.**

FATF partially attributes this to timing and points supervisors to its **2025 Best Practices in
Travel Rule Supervision** paper. Related FATF outputs cited in the release: a **report on offshore
VASPs** (https://www.fatf-gafi.org/content/fatf-gafi/en/publications/Virtualassets/Understanding-Mitigating-Risks-Offshore-VASPs.html)
and a **report on stablecoins and unhosted wallets**
(https://www.fatf-gafi.org/en/publications/Virtualassets/targeted-report-stablecoins-unhosted-wallets.html).

Note the earlier data point GL1 cites from FATF's 2024 review for comparison: of **65 jurisdictions
with Travel Rule legislation, only 17 had taken supervisory or enforcement action.** The absolute
number of enforcing jurisdictions has therefore roughly doubled (17 → 36) while the number with laws
has grown faster.

**Threat findings worth carrying:** a Cambodia-based financial services conglomerate laundered at
least **USD 4 billion between August 2021 and January 2025**, including at least **USD 37 million**
tied to DPRK cyber heists; Spain's Guardia Civil dismantled a fraud network that laundered
approximately **EUR 460 million from more than 5,000 victims** (June 2025); most identified on-chain
illicit activity **now involves stablecoins**; and AI misuse (deepfakes, synthetic identities,
AI-enabled recruitment scams) is growing at scale.

**The most strategically important case study in the report:** a third-party stablecoin issuer froze
over **USD 29 million** in a wallet linked to the Cambodian group. The group's response was to
**issue its own USD-pegged stablecoin marketed as immune to freezing**, deployed across multiple
public chains plus a proprietary chain. FATF's implied conclusion, per Notabene: obligated entities
"should not lean on issuer-level freeze and burn capability as a universal safeguard, because the
highest-risk assets are increasingly issued by parties outside any oversight. **Where the issuer is
the adversary, controls have to live at the transaction and counterparty level.**"

That is the strongest available argument that *transaction-layer* compliance infrastructure has a
durable role that issuer-embedded compliance (ERC-3643 style) cannot cover.

### 5.3 IVMS101 — the data standard

https://www.intervasp.org/

- **Origin:** a Joint Working Group (JWG) on interVASP Messaging Standards formed **December 2019**
  by three industry associations — the **Chamber of Digital Commerce**, **Global Digital Finance**,
  and the **International Digital Asset Exchange Association (IDAXA)** — comprising **over 130
  technical experts**. IVMS 101 was released **May 2020**. Convened by **Siân Jones** (XReg
  Consulting) with **Neil Samtani** as technical editor. FATF, FinCEN, MAS, FCA and the Japan FSA
  were kept informed during development.
- **Current stewardship:** in **April 2023**, **GBBC Digital Finance (GDF)**, **OpenVASP** and
  **VASPnet** joined to maintain and develop the standard. A new **interVASP Standards Working Group
  (ISWG)** was formed as an open Independent Working Group Node under **GDF's Open Standards
  Council**, co-chaired by **Andrew Davidson** (OpenVASP) and **Neil Samtani** (VASPnet).
- **Current version: IVMS 101.2023**, with an update released **4 June 2024**. Contents: background
  and rationale, scope, data principles, datatypes, **handling multiple character sets**, business
  examples.
  PDF: https://cdn.prod.website-files.com/648841abc97f28489cc3f2ce/6656e9c60c3029989dcd7431_IVMS101.2023%20interVASP%20data%20model%20standard.pdf
  Machine-readable spec mirror: https://github.com/TransactionAuthorizationProtocol/ivms101/blob/main/specs/ivms101-2023.md
  GDF working group: https://www.gdf.io/working-group/joint-working-group-on-intervasp-messaging-standards-jwg-ivms/

IVMS101 is described by intervasp.org as "the universal common language… **used by all leading
Travel Rule solution providers**". It is a **data model**, not a transport protocol — it says what
fields mean and how they are typed, not how the message gets from A to B. That distinction is the
root of most of the interoperability problems below: everyone agrees on IVMS101 and disagrees on
everything else.

### 5.4 Thresholds by jurisdiction

The most complete public comparison is Notabene's jurisdiction tracker:
https://notabene.id/jurisdictions — it gives regulator, enforcement date, threshold and self-hosted
wallet obligations per jurisdiction. Extract (Notabene data, cross-checked against primary sources
where noted; **treat as a starting point, not gospel — vendor-maintained**):

| Jurisdiction | Regulator | Enforcement date | Threshold |
|---|---|---|---|
| **EU / EEA (TFR)** | European Parliament / national | 30 Dec 2024 | **EUR 0** — no de minimis (confirmed against Reg (EU) 2023/1113 Art 14) |
| **Singapore** | MAS | 28 Jan 2020 | **SGD 1,500** (reduced data set still required below) |
| **United States** | FinCEN | 13 Mar 2013 | **USD 3,000** |
| **United Kingdom** | FCA | 1 Sep 2023 | **EUR 1,000** |
| **Switzerland** | FINMA | 1 Jan 2020 | **CHF 1,000** |
| **Liechtenstein** | FMA | 1 Apr 2022 | **CHF 1** (effectively zero) |
| **Hong Kong** | HKMA | 1 Jun 2023 | **HKD 8,000** |
| **Japan** | FSA / JVCEA | 1 Jun 2023 | **JPY 0** |
| **South Korea** | FSC | 25 Mar 2022 | **KRW 1,000,000** |
| **Canada** | FINTRAC | 31 Mar 2022 | **CAD 1,000** |
| **Dubai** | VARA | 7 Feb 2023 | listed as **AED 3,500** on one card and **AED 0** on another — **inconsistent in the source; verify** |
| **Abu Dhabi (ADGM)** | ADGM | 21 Dec 2023 | **0** |
| **Australia** | AUSTRAC | 1 Jul 2026 | **0** |
| **South Africa** | FIC | 30 Apr 2025 | **ZAR 5,000** (grace period ongoing) |
| **India** | FIU-India | 10 Mar 2023 | **0** |
| **Philippines** | BSP | 10 Aug 2021 | **PHP 50,000** |
| **Malaysia** | SCM | 1 Apr 2022 | **MYR 0** |
| **Turkey** | MASAK | 25 Feb 2025 | **TRY 0** |
| **Bermuda** | BMA | 27 Feb 2022 | **0** |
| **Cayman Islands** | CIMA | 1 Jul 2022 | **0** |
| **BVI** | BVI FSC | 1 Dec 2022 | **USD 1,000** |
| **Gibraltar** | GFSC | 22 Sep 2022 | **EUR 1,000** |
| **Isle of Man** | IOMFSA | 28 Oct 2024 | **EUR 1,000** |
| **Bahamas** | SCB | 16 Mar 2022 | **BSD 1,000** |
| **Kazakhstan (AIFC)** | AIFC | 1 Jan 2025 | **USD 1,000** |
| **Brazil** | Central Bank of Brazil | — | **TBA**, grace period ongoing |

Two structural observations from this table:
1. **Zero-threshold is now the majority position among sophisticated regulators.** The EU, Japan,
   ADGM, India, Malaysia, Turkey, Bermuda, Cayman and (effectively) Liechtenstein all require full
   data on every transfer. The FATF USD/EUR 1,000 baseline is a floor almost nobody uses as a ceiling.
2. **The US is the outlier at USD 3,000** — the highest threshold of any major market, and it dates
   from **2013**, predating the FATF virtual asset amendments entirely. `UNVERIFIED` — FinCEN has
   long had a proposal to lower the funds-transfer/recordkeeping threshold to **USD 250** for
   cross-border transfers; I did not verify its current status in this session.

### 5.5 The sunrise problem — and its second phase

The classic sunrise problem: a VASP in a jurisdiction where the Travel Rule is in force must transmit
data to a counterparty in a jurisdiction where no equivalent obligation exists. The counterparty has
no legal duty and often no technical ability to receive it. The compliant firm absorbs the cost, the
friction, and the decision about whether to send the transfer at all.

**FATF's 2026 data says phase one is closing** — 93% of surveyed jurisdictions have the rule in force
or in progress; 94% among the markets covering 97% of volume.

**Notabene's framing of phase two is the more useful analysis, and it is worth quoting because it is
the incumbent's own diagnosis of the remaining problem:**

> "The sunrise issue is entering a second phase. The original problem was counterparties with no
> legal obligation to comply. The new one is counterparties with a legal obligation, **and nobody is
> checking whether they meet it**. From the perspective of a compliance officer of a compliant firm,
> the two look identical: incomplete data, unanswered transfers, and costs concentrated on the firms
> taking the rule seriously."

And on prohibition jurisdictions (now 23% of the world):

> "A prohibition nobody enforces is an unregulated market. Transactions keep flowing, no entity holds
> a license, and no Travel Rule data moves. For VASPs in permitting jurisdictions, this creates a
> quiet exposure: **inbound flows from prohibited markets arrive with no compliant counterparty on
> the other side.** Risk teams should treat prohibition jurisdictions as a distinct counterparty
> class, not an empty set."

And the closing structural point:

> "Travel Rule compliance is **inherently bilateral**: a transfer can only be completed compliantly
> when the institution on the other side can be **identified, reached, and trusted** to exchange the
> required information… firms should… **treat counterparty reachability as a core control rather than
> a network metric.**"

### 5.6 How VASPs actually exchange the data

There is no single rail. There are three families.

**Industry alliance / open networks**
- **TRISA** (Travel Rule Information Sharing Architecture) — a decentralised peer-to-peer messaging
  protocol governed by a **centralised certificate authority**. Any VASP can connect; the CA issues
  and directories public-key certificates that identify and verify counterparties. Open source.
- **TRP (Travel Rule Protocol)** — an open standard developed by the **OpenVASP Association**
  (https://www.openvasp.org/trp), API-first, with an emphasis on exchanging data **before** the
  on-chain transaction so that non-compliant transfers are never sent and funds do not need to be
  returned.
- **OpenVASP** — the association that stewards TRP and co-chairs the IVMS101 ISWG.
- **TRISA ↔ TRP interoperability** was announced between the two open-source protocols:
  https://www.openvasp.org/blog/trisa-and-trp-announce-travel-rule-interoperability

**Closed / consortium networks**
- **TRUST** (Travel Rule Universal Solution Technology) — launched **2022**, US-origin, industry-led.
  Decentralised peer-to-peer, encrypted, **no central data store**. Uses a secure lookup to identify
  counterparties and **cryptographic verification that the receiving VASP controls the destination
  wallet before any PII is transmitted**. Blockchain-agnostic; strict onboarding standards. Reported
  at **over 200 VASPs** (21 Analytics: https://www.21analytics.co/blog/top-vasps-connected-via-trust/).
- **VerifyVASP** — South Korea, closed and centralised, developed by **Upbit in partnership with
  Chainalysis**. Instant exchange between verified members only.
- **Sygna** — Asia-origin commercial network (listed by Notabene among the protocols it interoperates
  with).
- **Global Travel Rule (GTR)** — established by **Binance**. All Binance entities worldwide are
  integrated into GTR, which means any VASP that has done counterparty due diligence can transact with
  any Binance entity via GTR. This is a distribution moat, not a technical one: GTR's value is that
  the largest counterparty in the market is only reachable through it.

**Commercial / vendor protocols and platforms**
- **Notabene** — see §5.8.
- **Sumsub** — its own API-based protocol. Counterparty gets full Travel Rule data **only after
  verifying ownership of the wallet address**. Supports **both pre-on-chain and post-on-chain**
  exchange.
- **21 Analytics** — Swiss, protocol-agnostic software with VASP auto-discovery
  (https://www.21analytics.co/blog/travel-rule-protocols/).
- **Shyft Network / Veriscope** — an on-chain Travel Rule framework. `UNVERIFIED` — I did not
  retrieve primary material on Veriscope's current adoption or architecture in this session; treat
  any claim about it as unconfirmed.
- **TRNow** — described by Notabene not as a protocol but as **a switch** that exchanges Travel Rule
  data with any VASP partner.

**Notabene's own framing of the market** (https://notabene.id/travel-rule-messaging-protocols) is the
most useful vendor-neutral-ish taxonomy available, and it makes an argument worth taking seriously:

> "A Travel Rule messaging protocol addresses **only one of the seven** FATF-outlined components for
> full compliance."

Their seven components: (1) determine the counterparty type of a transaction; (2) apply the
applicable jurisdictional requirements; (3) sanctions screen each counterparty; (4) identify
counterparty VASPs and assess the risk score of an address using blockchain analytics; (5) perform
**VASP due diligence** before allowing transactions; (6) store customer and beneficiary PII **in a
GDPR-compliant manner** for record-keeping and reporting; (7) send and receive PII across the various
messaging protocols.

They also make the email analogy explicitly — many protocols existed before SMTP/IMAP won; gateways
were needed to bridge systems; simplicity eventually consolidated the market — and conclude "some
protocols may merge or become obsolete… **we have decided to take a protocol-agnostic approach and
support all main protocols**". That is the incumbent's strategy stated plainly: *don't win the
protocol war, sit above it.*

Their stated selection criteria for a protocol: integration effort; interoperability across
protocols; governance model (closed = fewer counterparties but more oversight; open = broader reach,
less oversight); **non-custodial wallet support**; launch date and number of live VASPs (explicitly
framed as a sunrise-mitigation factor); industry support; and membership/usage fees.

### 5.7 What actually breaks

Synthesising FATF's findings, Notabene's and 21 Analytics' vendor analyses, and the GL1 architecture
paper:

1. **Counterparty discovery.** There is no universal VASP directory. TRISA has a CA-backed
   certificate directory; TRUST has a secure lookup; VerifyVASP and GTR have closed membership lists.
   None is authoritative across the others. A VASP has to determine, from a bare blockchain address,
   whether the destination is a VASP at all, which VASP, and how to reach it. 21 Analytics names
   "the protocol's discovery mechanism… central registry or peer-to-peer" as a primary selection
   criterion precisely because "a weak or unreliable discovery method could increase the risk of
   failed or delayed transactions."
2. **The self-hosted wallet gap.** Under the EU TFR the CASP must obtain and hold full data for
   self-hosted transfers and, **above EUR 1,000, verify the address is owned or controlled by its own
   customer** (Arts 14(5), 16(2)). MAS requires collection plus EDD plus wallet-ownership
   verification. There is no standard mechanism for proving wallet control — signature challenges,
   micro-deposits and Satoshi tests all have failure modes and none is mandated. FATF's stablecoins
   and unhosted wallets report is the relevant standard-setter output.
3. **Nested VASPs.** FATF's 2026 report documents offshore VASPs opening accounts on licensed
   platforms **posing as retail users** and pushing illicit volumes through them. The compliant
   platform sees a retail customer; the reality is an unlicensed VASP. Detecting this requires
   behavioural analysis, not messaging.
4. **Data quality and format drift.** IVMS101 fixes the schema but not the content. Name
   transliteration across character sets (IVMS 101.2023 has a whole section on "handling multiple
   character sets"), address formats, and national ID types all vary. A structurally valid message
   can still be operationally useless.
5. **PII in transit and at rest.** TFR Art 14(4) requires transmission "in a secure manner and **in
   accordance with Regulation (EU) 2016/679**". Every design decision — central store vs peer-to-peer,
   who holds keys, retention periods — is simultaneously a GDPR decision. TRUST's whole architectural
   pitch is that there is no central database to breach.
6. **Ordering.** Pre-transaction exchange (TRP's model, Sumsub's "pre-on-chain", Notabene's TAP)
   avoids the return-of-funds problem but requires the counterparty to be reachable and responsive
   *before* settlement. Post-transaction exchange works with unreachable counterparties but leaves
   the receiving VASP holding assets it may have to return or freeze.
7. **Enforcement asymmetry.** 60% of jurisdictions with the rule in force have never taken an action.
   The compliant firm bears cost with no reciprocal pressure on the counterparty. This is a pricing
   problem for the whole category: the buyer's willingness to pay tracks enforcement risk, and
   enforcement risk is currently very unevenly distributed.
8. **Atomic and near-real-time settlement.** GL1's point: where settlement is atomic, the window to
   re-evaluate a stale attestation collapses. Travel Rule messaging designed around a
   request-response handshake does not obviously fit a single-block DvP.

### 5.8 Notabene as the incumbent — assessment

**Positioning.** Notabene's own page title is literally "**Notabene — The open trust layer for global
payments**" (https://notabene.id/, retrieved 4–5 August 2026). The headline copy has moved off
compliance language entirely: "Notabene connects financial institutions worldwide with instant,
compliant, and secure **stablecoin payments** and crypto transactions."

**Self-reported scale** (from the homepage; vendor-stated, unaudited):
- **$1T+** annual TPV processed on the network
- **$600B** in stablecoin transactions ("avg. number")
- **2,000+** verified entities in the Notabene Network
- **85%** of transactions with straight-through processing
- Elsewhere on the same page: "2,000+ financial institutions… across **100+ jurisdictions**. More
  than **$2 trillion** in compliant volume has moved through the platform." (Note the internal
  inconsistency between "$1T+ annual TPV" and "more than $2 trillion… has moved through" — one is
  annual, one is cumulative, but the page does not say so.)
- Customer logos shown include **OKX, Crypto.com, Bitstamp, KuCoin, Luno, Uphold, OSL, Zodia Custody,
  Ripple, Gnosis, Bitbuy, Yellow Card, Flutterwave, MatrixPort, Monerium, Portal, Dfns, Orbital,
  Walapay, Borderless, Bake.**

**Architecture — three layers, stated explicitly:**
| Layer | Product | What it is |
|---|---|---|
| Interface | **Notabene Flow** | "The first open stablecoin payments platform for businesses" — pull payments (merchants invoice without wallet addresses), push payments, recurring/subscription billing |
| Network | **Notabene Transact** | Pre-transaction decision automation: embedded compliance workflows, real-time transaction authorization, audit-ready reporting |
| Protocol | **Transaction Authorization Protocol (TAP)** | "The open protocol for exchanging pre-transaction messages. Standardizes how counterparties discover, validate, and authorize crypto transactions—before funds move." Signed Transfer Requests, encrypted messaging, works across wallets, exchanges and smart contracts |

Target segments named: payment orchestrators and networks, on/off ramps, PSPs and fintechs,
custodians, AR/AP, exchanges, banks, wallet providers, stablecoin issuers.

**Assessment as an incumbent — the honest read:**

*What is genuinely strong.* (a) **Network effects are the moat, not the tech.** 2,000+ verified
entities and 100+ jurisdictions is a counterparty-reachability asset that cannot be replicated by
building better software. Since Travel Rule compliance is bilateral, the value of a network is
superlinear in its membership, and Notabene has said so themselves ("treat counterparty reachability
as a core control"). (b) **Protocol-agnosticism was the right strategic call** and they made it early
— they interoperate with TRP, OpenVASP, TRUST, Sygna and others rather than fighting for protocol
dominance. (c) They **own a standards asset**: TAP, and the `TransactionAuthorizationProtocol` GitHub
org also hosts the machine-readable IVMS101 spec, which puts them adjacent to the data standard as
well as the transport. (d) Their **public research output is the de facto industry reference** on
FATF implementation and per-jurisdiction requirements — that is top-of-funnel that competitors do not
have.

*Where the position is exposed.* (a) **They are visibly repositioning away from "Travel Rule" toward
"stablecoin payments."** The homepage leads with payments, not compliance. Read charitably that is
TAM expansion; read critically it is an admission that Travel Rule compliance alone is a slow,
enforcement-gated market — consistent with FATF's own finding that 60% of jurisdictions with the rule
have never enforced it. (b) **The pivot puts them into a different competitive set** — payment
orchestration — where they face Circle, Bridge/Stripe, Fireblocks and the banks, none of whom care
about Travel Rule messaging as a business. (c) **Closed networks route around them.** GTR exists
because Binance would rather own its own rail; VerifyVASP exists because Upbit and Korean regulators
wanted a closed one. Every large counterparty that builds its own network removes reachable volume
from the open ones. (d) **They are a data controller for PII at scale in a GDPR world.** That is a
structural liability the peer-to-peer designs (TRUST, TRISA) explicitly market against. (e) **All
scale figures are self-reported and internally inconsistent on the page itself.** No third-party
audit of the $1T/$2T numbers exists that I could find.

`UNVERIFIED` — Notabene's funding, headcount, revenue and any independent verification of the network
metrics above. Everything in this subsection is from Notabene's own website and blog as retrieved on
4–5 August 2026.

### 5.9 Travel Rule — what is unsettled

- `UNSETTLED` **Proof of wallet control.** No jurisdiction mandates a specific method, and no standard
  exists. This is the single largest open technical/legal question in the rule.
- `UNSETTLED` Whether zero-knowledge or encrypted-reference transmission of originator/beneficiary
  data satisfies R.16 — GL1's footnote 25 says explicitly this "is an active area of technical and
  regulatory development… **whether any specific approach satisfies applicable requirements depends
  on the jurisdiction**", and that FATF is actively updating its guidance for virtual asset
  environments. Institutions are told to confirm with their regulator.
- `UNSETTLED` How Travel Rule obligations attach to **tokenized securities transfers** outside the
  VASP perimeter — Singapore's Guide says value-transfer requirements apply to tokenised CMP
  transfers, but the intermediary chain for a security is different from a DPT.
- `UNSETTLED` Treatment of DeFi arrangements: 93% of jurisdictions have identified **no** DeFi
  arrangement in their territory qualifying as a VASP; only 2 have registered one.
- `UNVERIFIED` FinCEN's proposed reduction of the US threshold from USD 3,000 to USD 250; VARA's
  actual threshold (the source shows both AED 3,500 and AED 0); Veriscope/Shyft's current state.

---

## 6. Sanctions and screening

### 6.1 The legal architecture — and why it is unlike AML

Nearly all current US sanctions programmes rest on the **International Emergency Economic Powers Act
(IEEPA)**, enacted 1977. IEEPA lets the President declare a national emergency and prohibit dealings
in the **property and interests in property** of designated persons; a presidential Executive Order
delegates to Treasury, and **OFAC** designates targets and publishes the **Specially Designated
Nationals and Blocked Persons (SDN) List**.
SDN List: https://home.treasury.gov/policy-issues/financial-sanctions/specially-designated-nationals-and-blocked-persons-list-sdn-human-readable-lists
OFAC civil penalties and enforcement information: https://ofac.treasury.gov/civil-penalties-and-enforcement-information

Two features make sanctions categorically different from AML obligations, and they are the reason
screening is a hard compliance surface rather than a soft one:

1. **Liability is strict.** A US person who deals in blocked property violates the prohibition
   regardless of knowledge or intent. Civil penalties do not require scienter. (Criminal liability
   requires wilfulness; civil liability does not.) By contrast, most AML failures are supervisory
   failures of programme adequacy.
2. **The prohibition attaches to the property, not the transaction.** Blocked property must be
   **blocked and reported**, not simply refused. A firm that receives blocked property acquires a
   positive obligation to freeze and report it, not merely a right to reject it.

`UNVERIFIED` — I did not retrieve OFAC's *Sanctions Compliance Guidance for the Virtual Currency
Industry* (October 2021) or the *Framework for OFAC Compliance Commitments* (May 2019) in this
session. Both are the primary documents for what OFAC expects of a crypto business's screening
programme and should be read directly before any product claim is built on this section.

### 6.2 Tornado Cash — the designation, *Van Loon*, and the delisting

**Timeline:**

| Date | Event |
|---|---|
| **8 Aug 2022** | OFAC designates Tornado Cash under **EO 13694** (cyber-related) for materially assisting cyber-enabled activity; press release cites use by the DPRK-backed **Lazarus Group**. First time OFAC targeted an on-chain decentralized protocol. https://home.treasury.gov/news/press-releases/jy0916 |
| **8 Nov 2022** | Re-designated under **EO 13722** (DPRK) "for engaging in transportation and procurement activities on behalf of the DPRK" and enabling malicious cyber activity supporting the WMD programme. https://home.treasury.gov/news/press-releases/jy1087 |
| **2023** | Developer **Roman Semenov** designated under both cyber-related and DPRK authorities. https://home.treasury.gov/news/press-releases/jy1702 |
| **26 Nov 2024** | **Fifth Circuit decides *Joseph Van Loon et al. v. Dep't of the Treasury***: Tornado Cash's **immutable smart contracts are not "property" or "interests in property"** under IEEPA and therefore cannot be blocked; OFAC exceeded its statutory authority. Remanded with instructions to grant partial summary judgment on APA grounds. https://law.justia.com/cases/federal/appellate-courts/ca5/23-50669/23-50669-2024-11-26.html |
| **18 Mar 2025** | Treasury responds to the plaintiffs' motion for entry of judgment, accepting the ruling **only as to "immutable smart contracts"** and not opposing a **narrow** judgment. |
| **21 Mar 2025** | **OFAC delists Tornado Cash** from the SDN List under both the cyber-related and DPRK programmes. https://home.treasury.gov/news/press-releases/sb0057 |
| after | Treasury asks the district court to brief **mootness** rather than enter final judgment; asks the Eleventh Circuit to hold the parallel ***Coin Center v. Secretary, Treasury*** appeal in abeyance. |

**Sources:** Steptoe, *Treasury Department Delists Tornado Cash Following the Fifth Circuit's
Decision*: https://www.steptoe.com/en/news-publications/international-compliance-blog/treasury-department-delists-tornado-cash-following-the-fifth-circuits-decision.html ;
K2 Integrity policy alert: https://www.k2integrity.com/en/knowledge/policy-alerts/the-tornado-cash-delisting-and-sanctions-compliance-implications-for-crypto/ ;
DeFi Education Fund deep dive, 15 April 2025: https://www.defieducationfund.org/deep-dive-on-delisting-of-tornado-cash-potential-implications/ ;
Venable, April 2025: https://www.venable.com/insights/publications/2025/04/a-legal-whirlwind-settles-treasury-lifts-sanctions

### 6.3 What the Tornado Cash episode actually means — read it carefully

The industry read it as a clean win. The legal reality is narrower and more precarious.

1. **The holding is about immutability, not about decentralization or code-as-speech.** The Fifth
   Circuit held that *immutable* smart contracts cannot be property because no one can own, control,
   alter or exclude others from them. An upgradeable contract, an admin key, a proxy, a fee switch,
   or a governance token that can change contract behaviour would very plausibly all still be
   "property". **Any compliance-layer contract with an admin key is, on this reasoning, sanctionable
   property.**
2. **Treasury delisted on its own terms, not the court's.** Treasury said it "exercised our
   discretion to remove the economic sanctions", and its stated basis was "the Administration's
   review of the novel legal and policy issues raised by use of financial sanctions against financial
   and commercial activity occurring within evolving technology and legal environments" — not
   compliance with the Fifth Circuit mandate. Treasury then sought to avoid a final judgment on
   mootness grounds, which the plaintiffs characterised as an attempt to preserve the ability to
   re-designate. Steptoe: "the Trump administration's decision to delist Tornado Cash, rather than
   pursue further appeals, **may leave the door open to similar sanctions designations in the
   future**."
3. **The precedent is one circuit, and it is contingent on *Loper Bright*.** K2 Integrity notes
   *Van Loon* is "one of the first cases to apply the 2024 *Loper Bright v. Raimondo* decision that
   overturned… *Chevron*" — i.e. the win depended on courts no longer deferring to OFAC's reading of
   IEEPA. The Eleventh Circuit's *Coin Center* appeal was held in abeyance rather than decided, so
   there is no circuit split and no Supreme Court resolution. `UNSETTLED`.
4. **A legislative fix is explicitly invited.** The Fifth Circuit itself wrote: "perhaps Congress
   will update IEEPA, enacted during the Carter administration, to target modern technologies like
   crypto-mixing software."
5. **The criminal cases were untouched.** OFAC kept **Roman Semenov** designated under the DPRK
   programme (removing him only from the cyber-related programme), and DOJ continued its criminal
   prosecution of the founders for money laundering and sanctions violations. Delisting the code did
   not delist the people.
6. **Operationally, almost nothing changed for screening.** K2 Integrity: "As a practical matter,
   industry standard analytics providers have **recategorized Tornado Cash as a mixer**, which will
   still likely generate a **high-risk alert** (depending on a firm's settings), but will not be
   treated as 'sanctioned' going forward. Parties will need to **evaluate their own risk appetites**
   to determine the appropriate handling for transactions or accounts that otherwise had a touchpoint
   to Tornado Cash."

That last point is the commercially important one. **Delisting moved the decision from a legal
question with a binary answer to a risk-appetite question with no answer at all.** Before delisting,
a Tornado Cash touchpoint was a sanctions violation. After delisting it is a policy choice by each
firm — which means each firm now needs a defensible, documented, configurable policy and an audit
trail of how it was applied. That is a larger addressable problem than a list check, not a smaller
one.

### 6.4 The FATF counterpoint: issuer-level freezes are no longer a backstop

From §5.2: FATF's 2026 report documents a third-party stablecoin issuer freezing **USD 29 million+**
linked to a Cambodian laundering conglomerate, and that group's response — **issuing its own
USD-pegged stablecoin explicitly marketed as immune to freezing**, deployed across multiple public
chains plus a proprietary chain.

Two conclusions follow, and they point in opposite directions from each other:
- **Issuer-level control works.** The freeze was effective enough that the adversary abandoned the
  regulated asset.
- **Issuer-level control cannot be the whole answer.** The highest-risk assets will increasingly be
  issued by the adversary. Controls have to exist at the **transaction and counterparty** layer, not
  only at the asset layer.

This is the sharpest available argument, from a standard-setter rather than a vendor, for why
compliance infrastructure that sits at the transfer layer is structurally necessary alongside
compliant-token standards like ERC-3643.

### 6.5 Screening providers

The four named in the brief, with what can be said with confidence:

- **Chainalysis** — the market's default reference dataset; publishes the annual *Crypto Crime
  Report*, widely cited by regulators and by FATF-adjacent bodies. Partnered with **Upbit** to build
  **VerifyVASP**, the Korean closed Travel Rule network (per 21 Analytics), so it sits in both the
  screening and Travel Rule stacks.
- **TRM Labs** — heavy government and law-enforcement orientation; publishes jurisdictional analysis
  of FATF R.15 implementation
  (https://www.trmlabs.com/resources/blog/fatf-updates-on-recommendation-15-implementation-in-jurisdictions-with-materially-important-virtual-asset-sectors).
- **Elliptic** — UK-origin; long-standing bank and VASP customer base.
- **Merkle Science** — Singapore-origin; positioned on predictive/behavioural risk rather than pure
  attribution.

`UNVERIFIED` — **I could not find a credible, non-promotional comparison of these four.** Every
comparison surfaced in search was low-quality SEO content with no methodology
(finconduit, spark.money, worldmetrics, chain-analyzer and similar). **Do not cite market-share,
coverage or accuracy claims about these vendors from secondary sources.** If this matters
commercially, the only defensible routes are: (a) vendor documentation and published methodology,
(b) procurement references, (c) regulator statements naming a provider, and (d) court filings and
enforcement actions where attribution evidence was tested.

**What is structurally true about all of them, and matters more than the ranking:**
- They produce **risk scores and category labels, not legal determinations.** "Sanctioned" is a legal
  status derived from the SDN List. "High risk", "mixer exposure", "indirect exposure at 3 hops" are
  vendor constructs with vendor-chosen thresholds.
- **Thresholds are the customer's choice.** K2's point about Tornado Cash generating a high-risk
  alert "depending on a firm's settings" is the whole game. The same address, the same provider, and
  two different firms will reach different answers.
- **They disagree with each other.** Different attribution datasets, different clustering heuristics,
  different hop depth. A firm running two providers will see conflicting scores on the same address,
  and has to have a documented tie-break policy.
- **Attribution decays.** An address labelled today may be relabelled tomorrow. That interacts badly
  with immutable settlement — GL1's "temporal displacement and stale compliance states" risk applies
  directly.

### 6.6 What "tainted funds" means legally — and does not

There is **no legal concept of "tainted crypto"** in US, EU, Singapore or UK law. The term has no
statutory definition anywhere I could find. What actually exists is four distinct legal regimes that
people collapse into one word:

1. **Blocked property (sanctions).** If the property is that of an SDN, or in which an SDN has an
   interest, dealing is prohibited and the property must be blocked and reported. Strict liability.
   This is the only regime where "the funds themselves" are legally special.
2. **Proceeds of crime (money laundering).** Under statutes like the US money laundering offences,
   Singapore's **CDSA 1992**, and the EU AML framework, the offence attaches to **conduct with
   knowledge or suspicion** — acquiring, using, concealing, transferring criminal property. It is not
   the coin that is illegal; it is what you did knowing what you knew. Suspicion triggers a **reporting**
   obligation (STR/SAR), and in some jurisdictions a consent/no-consent regime.
3. **Civil forfeiture / asset recovery.** Separate proceedings against the property itself, with
   their own standards.
4. **Private law title.** Whether a good-faith recipient takes clean title to stolen or fraudulently
   obtained crypto is a **property law** question that varies by jurisdiction and is largely
   unresolved for digital assets. `UNSETTLED`.

**Real exposure from receiving screened-bad funds — the honest answer:**
- If the counterparty is an **SDN**: real, strict, immediate. Block, report, do not return.
- If the counterparty is **not** an SDN but the funds have "exposure" to a mixer, a hacked bridge, a
  darknet market or a high-risk jurisdiction: **there is no automatic legal consequence from receipt
  alone.** The exposure is (a) a suspicion-reporting obligation if the threshold is met, (b) a
  supervisory-failure risk if your programme did not detect it, (c) de-risking by your banking
  partners, and (d) reputational and counterparty-relationship consequences. It is not, without more,
  an offence.
- **The asymmetry that drives buying behaviour:** the cost of a false negative on a sanctions hit is
  unbounded and strict; the cost of a false positive is a lost customer. Every screening threshold in
  the industry is set on that asymmetry, which is why alert volumes are high and adjudication cost —
  not detection — is the actual expense line.

### 6.7 Sanctions — what is unsettled

- `UNSETTLED` Whether an **upgradeable** or admin-keyed smart contract is "property" blockable under
  IEEPA. *Van Loon* reasons from immutability; it does not decide the converse.
- `UNSETTLED` Whether *Van Loon* survives outside the Fifth Circuit. *Coin Center v. Secretary,
  Treasury* was held in abeyance in the Eleventh Circuit; no final judgment was entered in *Van Loon*
  after Treasury raised mootness.
- `UNSETTLED` Whether Congress amends IEEPA to reach protocol-level technology, as the Fifth Circuit
  invited.
- `UNSETTLED` Whether a compliance service provider that screens and permits a transfer later found
  to involve blocked property has independent liability. There is no published enforcement action
  against a screening vendor that I could find.
- `UNVERIFIED` OFAC's virtual-currency sanctions compliance guidance (Oct 2021) and the 2019
  Framework — not retrieved this session. Any comparative claims about Chainalysis / TRM / Elliptic /
  Merkle Science beyond the bare facts above.

---

## 7. Identity and KYC

### 7.1 What "verified identity" legally requires

There is no single global definition. The obligation is always: **identify** the customer, then
**verify** that identity **using reliable, independent source documents, data or information**, and
identify and take reasonable measures to verify the **beneficial owner**. FATF Recommendation 10 is
the source; each jurisdiction implements it.

**The EU is now the most prescriptive, and it is the model worth reading.** AMLR (EU) 2024/1624
Article 22(6) states that obliged entities shall obtain the information, documents and data necessary
to verify identity through **either**:
> "(a) the submission of an identity document, passport or equivalent and, where relevant, the
> acquisition of information from reliable and independent sources, whether accessed directly or
> provided by the customer; **(b) the use of electronic identification means which meet the
> requirements of Regulation (EU) No 910/2014 with regard to the assurance levels 'substantial' or
> 'high' and relevant qualified trust services as set out in that Regulation.**"

Article 22(7) applies the same two routes to **beneficial owners**, plus reasonable measures using
other reliable sources including public registers.

Recital 66 is the policy statement behind it: eIDAS identification solutions "enable secure and
trusted means of customer identification and verification… **should be taken into account and
accepted by obliged entities** for the customer identification process. The use of such means of
identification **can reduce, where appropriate risk mitigation measures are in place, the risk level
to standard or even low**."

That is as close as any regulator anywhere has come to saying *a government-grade digital identity
credential is a sufficient KYC input and may lower your risk rating.* It applies from **10 July
2027**.

**Singapore** requires CDD under the MAS Notices (PSN01 for payment services, and the SFA/FAA
equivalents), with STR obligations under **CDSA 1992 s45** and sanctions prohibitions under the
**Terrorism (Suppression of Financing) Act 2002**. `UNVERIFIED` — I did not retrieve MAS Notice PSN01
or the equivalent SFA notices in this session; the specific CDD data elements MAS requires should be
read from the Notices directly.

### 7.2 Do regulators accept reusable / portable KYC?

**Yes, but not in the form most vendors sell it.** The legal mechanism is *reliance*, and it comes
with a hard limit.

**EU — AMLR Articles 48–50 (Section 6, "Reliance on customer due diligence performed by other
obliged entities"):**

- **Art 48(1):** an obliged entity **may rely on another obliged entity**, in a Member State or a
  third country, to meet the CDD requirements in Art 20(1)(a)–(c), provided the other entity applies
  equivalent CDD and record-keeping requirements **and** is supervised consistently with Chapter IV
  of Directive (EU) 2024/1640.
- **The limit, stated in the same paragraph:**
  > "**The ultimate responsibility for meeting the customer due diligence requirements shall remain
  > with the obliged entity which relies on another obliged entity.**"
  Reliance transfers work, never liability. Any product pitched as "we did the KYC so you don't have
  to worry" is legally misdescribed in the EU.
- **Art 48(4):** you may **not** rely on obliged entities established in high-risk third countries
  identified under Section 2 — except that EU entities may rely on their own branches and
  subsidiaries there if the group conditions in Art 48(3) are met.
- **Art 48(3):** group-wide reliance is available where information comes solely from within the
  group, the group applies fully compliant policies, and effective implementation is supervised at
  group level.
- **Art 49(1)–(2):** the relying entity must obtain all necessary CDD information, and must ensure
  the relied-upon entity provides **on request**: copies of the identification information; **all
  supporting documents or trustworthy sources used to verify identity — expressly including "data
  obtained through electronic identification means and relevant trust services as set out in
  Regulation (EU) No 910/2014"**; and information on the purpose and intended nature of the business
  relationship.
- **Art 49(3):** that information must be provided **without delay and in any case within 5 working
  days.**
- **Art 49(4)–(5):** the transmission conditions must be in a **written agreement** between the
  obliged entities (replaceable by a group-level internal procedure inside a group).
- **Art 50:** **by 10 July 2027 AMLA must issue guidelines** on acceptable conditions for reliance
  "including in the case of remote customer due diligence", on the roles and responsibilities of the
  entities involved, and on supervisory approaches.

**What this means concretely for a reusable-KYC product in the EU:**
- The counterparty relationship is **obliged entity → obliged entity**. A pure technology vendor that
  is not itself an obliged entity cannot be relied on under Art 48; it can only be an outsourcing
  provider, where liability stays entirely with the customer and the outsourcing rules apply.
- The product must be able to **deliver the underlying evidence within 5 working days**, not just an
  assertion or a hash. A credential that proves "KYC was done" but cannot surface the source
  documents on demand does not satisfy Art 49(2).
- **A written agreement is mandatory.** There is no anonymous, permissionless reliance.
- **AMLA's July 2027 guidelines are the gating event** for remote/reusable CDD in the EU. Anything
  built before then is building against an unwritten rule.

**GL1's independent warning on portability**, from a public-private initiative rather than a vendor,
is worth restating here because it cuts against the whole reusable-KYC thesis:
> "Jurisdictional differences in KYC standards, eligibility criteria, and sanctions regimes also mean
> that Status evidence may need to be **scoped to specific jurisdictions or transaction contexts,
> rather than treated as universally portable.**"
(GL1 Programmable Compliance, June 2026, §Identity Management.)

**eIDAS 2.0 is the state-backed version of the same idea**, and it is free at the point of use. See
§2.6: Member States must offer a wallet by **24 December 2026**; banking and financial-services
relying parties must accept it by **24 December 2027** on the user's voluntary request; the wallet
must support **selective disclosure** and **pseudonyms**; issuance, use and revocation must be
**free of charge to all natural persons**; and — architecturally decisive — Art 5a(5)(b) requires the
wallet to **"not provide any information to trust service providers of electronic attestations of
attributes about the use of those electronic attestations."** A credential-issuer business model that
depends on observing or metering where the credential is presented is incompatible with the EU
wallet.

**GLEIF vLEI** is the organisational-identity analogue, cited by GL1: verifiable credentials binding
to the LEI system so that wallet holders, token issuers, reserve-attestation issuers and authorised
representatives can be verified, with compliance attestations (KYC, AML, sanctions, investor
eligibility) attached.

### 7.3 GDPR / PDPA constraints on identity data near a public chain

**The controlling document is now EDPB Guidelines 02/2025 on the processing of personal data through
blockchain technologies.** Draft adopted **8 April 2025**; **final version released 7 July 2026**.
- Final PDF: https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202502_blockchain_v2_en.pdf
- Original April 2025 version: https://www.edpb.europa.eu/system/files/2025-04/edpb_guidelines_202502_blockchain_en.pdf
- Summary of the final release (OneTrust DataGuidance, 9 July 2026): https://www.dataguidance.com/news/eu-edpb-publishes-final-guidelines-processing-personal
- Analyses: https://natlawreview.com/article/blocks-rights-privacy-and-blockchain-eyes-eu-data-protection-authorities ; https://www.mondaq.com/fin-tech/1617044/blockchain-and-gdpr-edpb-guidelines-022025-adopted

`UNVERIFIED` — **the PDF itself would not render through the tooling available in this session**
(Jina Reader returned an empty body for both the April 2025 and July 2026 files, and the mirror at
datenschutzarchiv.org failed too). Everything below is from the DataGuidance summary of the final
guidelines and from the law-firm coverage of the April 2025 draft. **Read the PDF directly before
relying on any of it.**

**Reported operative positions:**
- **Scope:** the Guidelines apply to **public, private, permissioned and permissionless** networks.
- **Recommendation 1: prefer private or permissioned blockchains.**
- **Recommendation 2: avoid storing personal data on-chain at all.**
- **Recommendation 3 — the one that matters most here: treat hashes as personal data.**
- **On erasure:** where physical deletion from the ledger is technically impossible, "alternative
  methods such as **destroying the encryption key** or **making the data inaccessible** may be
  considered."
- Controllers must implement measures to facilitate data-subject rights and maintain transparency.

### 7.4 The legal status of a KYC hash on-chain

This is the crux, and the answer is worse than the industry assumes.

**In the EU: a hash of personal data is, per the EDPB, personal data.** That is the reported
headline recommendation of Guidelines 02/2025. The reasoning follows the long-standing EDPB/CJEU
line on pseudonymisation: data is pseudonymised — not anonymised — where re-identification remains
possible by any means reasonably likely to be used, whether by the controller or another party.
A hash of a document, an identity, or a KYC result is a one-way function only in the cryptographic
sense; where the input space is small or guessable (a passport number, a name plus date of birth, a
wallet address), the hash is trivially re-identifiable by brute force by whoever holds the plaintext,
and that party exists by construction.

**Consequences if the hash is on a public chain:**
1. **It cannot be erased.** GDPR Art 17 erasure and Art 16 rectification cannot be satisfied against
   an immutable ledger. The EDPB's suggested workaround — destroy the key, make the data
   inaccessible — works for *encrypted* data but does **not** work for a plain hash, because there is
   no key to destroy. `UNSETTLED` — whether "make the data inaccessible" can be satisfied for an
   on-chain hash by off-chain measures alone is not resolved.
2. **Every node operator becomes a potential controller or processor**, with the joint-controllership
   and international-transfer questions that follow. On a permissionless chain, there is no way to
   enumerate them, contract with them, or bind them by SCCs.
3. **International transfer rules (Chapter V) apply** to publication on a global network with no
   ability to restrict the geography of replication.
4. **Data minimisation and storage limitation (Art 5(1)(c), (e))** are structurally violated by
   permanent, global replication of any personal data.

**Singapore PDPA** takes a different but not more permissive route. `UNVERIFIED` — I did not retrieve
PDPC guidance on blockchain in this session. Note however that PDPA has a **retention limitation
obligation** (cease retention when the purpose is no longer served and retention is no longer
necessary for legal/business purposes) and a **correction obligation**, both of which have the same
structural collision with immutability. The PDPC issued **Advisory Guidelines on the collection and
use of personal data in generative AI development** (referenced by Rajah & Tann, 30 July 2026:
https://www.rajahtannasia.com/viewpoints/navigating-the-collection-and-use-of-personal-data-in-generative-ai-development-pdpc-issues-advisory-guidelines/), which shows the PDPC is actively
issuing technology-specific guidance — check for a blockchain equivalent.

**What this leaves as viable architecture — and note that this is what GL1 and the EDPB independently
converge on:**
- **Keep identity data off-chain, under the control of a regulated entity**, and put only a
  compliance *outcome* on-chain. GL1: "compliance outcomes… can be enforced within the transaction
  layer, while the inputs to those decisions remain governed within regulated domains. This supports
  privacy, aligns with data protection requirements, and preserves institutional accountability over
  sensitive information."
- **If anything identity-linked must be on-chain, encrypt it so there is a key to destroy** — the
  EDPB's own suggested erasure route — rather than hashing it, which leaves nothing to destroy.
- Note GL1's counter-warning that privacy-enhancing approaches "introduce additional dependencies
  relating to credential management, **metadata correlation**, and evidentiary retrieval by competent
  authorities." A ZK proof that leaks a stable identifier through its verification pattern
  re-creates the problem.
- And its blunt statement of the underlying tension: "Where personally identifiable information or
  recoverable identity references become associated with immutable transaction records, legal
  obligations relating to **confidentiality, data minimisation, rectification, or erasure may become
  operationally difficult to satisfy.**"

### 7.5 Identity — what is unsettled

- `UNSETTLED` Whether an on-chain hash of KYC data can ever satisfy GDPR erasure. The EDPB's proposed
  workaround assumes encryption, not hashing.
- `UNSETTLED` Controllership on permissionless networks — who is the controller for data written by a
  user to a public chain, and what happens to joint-controllership and Chapter V transfers.
- `UNSETTLED` Whether a compliance attestation that contains no PII but is *linkable* to a person via
  a wallet address is itself personal data. On the EDPB's reasoning it very likely is, because the
  wallet address is a persistent identifier.
- `UNSETTLED` Whether a non-obliged-entity technology vendor can ever be the subject of AMLR Art 48
  reliance. On the text, no — but AMLA's Art 50 guidelines (due **10 July 2027**) may address remote
  CDD arrangements that look functionally similar.
- `UNVERIFIED` The full text of EDPB Guidelines 02/2025 (could not be rendered this session); MAS
  Notice PSN01 and the SFA/FAA CDD notices; any PDPC guidance on blockchain and personal data;
  whether MAS has published a position on Singpass/MyInfo as a CDD source for DPT service providers.

---

## 8. What a token legally is

### 8.1 When a tokenized asset is a security — the convergent answer

Every serious regulator has now reached the same conclusion by different routes:

| Jurisdiction | Test | Result for a tokenized RWA |
|---|---|---|
| **Singapore** | Economic substance: characteristics, intent, structure + bundle of rights (MAS Guide, 14 Nov 2025) | Tokenised CMP → SFA/FAA apply identically |
| **EU** | MiCA Art 2(4)(a) excludes financial instruments; ESMA CAFI Guideline 1: "tokenised financial instruments should continue to be considered as financial instruments **for all regulatory purposes**" | MiFID II, Prospectus Regulation, CSDR, MAR apply; MiCA does not |
| **US** | *Howey* for investment contracts; enumerated instruments regardless of format. Atkins: "a stock is still a stock"; SEC staff, 28 Jan 2026: a tokenized security is an enumerated security "formatted as or represented by a crypto asset" | Securities Act registration or exemption; Exchange Act intermediary rules |
| **Switzerland** | DLT Act: **ledger-based securities** are book-entry securities held and transferred on a ledger (CO Art 973d ff.) | Full FinMIA/FinSA treatment; DLT trading facility licence for venues |
| **Japan** | FIEA: rights represented by securities are **excluded from the "cryptoasset" definition** and regulated as securities | Security tokens sit in the securities regime, not the crypto regime |
| **Hong Kong** | SFC Circular on intermediaries engaging in tokenised securities-related activities, 2 Nov 2023 | SFO regime applies |

The doctrinal formula everywhere is **substance over form**. The SEC staff's January 2026 statement
cites *Tcherepnin v. Knight*, 389 U.S. 332, 336 (1967) — "in searching for the meaning and scope of
the word 'security,' form should be disregarded for substance, and the emphasis should be on economic
reality."

**Howey applied to tokenized assets, as the SEC now frames it** (Atkins, 12 Nov 2025): investment of
money in a common enterprise with a reasonable expectation of profits from the essential managerial
efforts of others; the expectation "depends on the issuer's **representations or promises**"; those
"must be **explicit and unambiguous**"; and the investment contract ends when the issuer fulfils,
fails, or the promises terminate. **None of this rescues a tokenized bond or share** — those are
enumerated securities, not investment contracts, and the *Howey* endpoint analysis is irrelevant to
them.

### 8.2 Is on-chain ownership recognised in law anywhere? — Yes, in specific places, narrowly

**Yes:**
- **Switzerland.** The **DLT Act** (in force **1 August 2021**) created **ledger-based securities** —
  FINMA's own description: "book-entry securities [that] are transferred and held on a blockchain."
  This is the most complete recognition anywhere: the register *is* the security, and the DLT trading
  facility licence exists to trade them. Evidence it works in practice: **BX Digital** settles on
  **Ethereum** with DvP against the Swiss Interbank Clearing system (§4.4).
- **Germany.** The **Electronic Securities Act (eWpG)** permits crypto securities recorded in a
  crypto securities register. Both **21X AG** and **360X AG** rely on it for the legal validity of
  instruments traded under the EU DLT Pilot Regime (ESMA Art 14 report, §§79–80).
- **Czech Republic.** CSD Prague issues in book-entry form governed by the **Czech Civil Code**, with
  DLT Register rules mirroring the enforceability standards applicable to traditional CSD records, and
  a **single-tier account model with individual on-chain ownership** rather than omnibus accounts
  (ESMA, §78).
- **United States, at state level.** **Delaware DGCL §224** was amended in 2017 (SB 69) to authorize
  distributed ledgers for corporate records including the stock ledger
  (https://www.lexology.com/library/detail.aspx?g=5dd79524-e886-4ed0-9345-75d448545e55 ;
  https://www.sheppard.com/insights/blogs/the-blockchain-amendments-to-the-delaware-general-corporation-law).
  And the **2022 UCC amendments** added **Article 12 — controllable electronic records (CERs)** —
  with control-based perfection and take-free rules, plus revised Article 8 comments confirming
  digital assets including CERs can be held in securities accounts and treated as financial assets
  (https://www.andreatosato.com/research/ucc-article-12/ ;
  https://www.wolterskluwer.com/en/expert-insights/how-ucc-article-12-is-reshaping-commercial-transactions).
- **Liechtenstein.** The **TVTG** token container model, though note the FMA's own caveat that the
  TVTG "is not part of Liechtenstein financial market law" (§4.8).

**Adoption of UCC Article 12** — as of **December 2025, 33 jurisdictions had enacted it**, with five
more with bills introduced; Washington was first (effective January 2023); Delaware, Colorado,
Wyoming, Indiana and Montana followed in 2023; the bulk adopted in 2024 sessions. **New York signed
on 5 December 2025 with an effective date of 3 June 2026 and a one-year transition to June 2027.**
Source (secondary, citing Alston & Bird 9 Dec 2025):
https://www.aaim.com/insights/blog/ucc-article-12-state-adoption-tracker — `UNVERIFIED`, confirm
against the Uniform Law Commission tracker at uniformlaws.org.

**No, or not yet:**
- **The EU has no instrument determining when an on-chain record constitutes legal title.** ESMA's own
  list of unresolved issues (§2.3): recognition of DLT-based transfers under settlement finality laws;
  the legal status of smart contracts used for automated corporate actions; and **"the cross-border
  enforceability of ownership records maintained on public or semi-public blockchains."**
- **The SEC assumed the question away.** Footnote 5 of the 28 January 2026 statement: "we assume…
  [tokenized securities] are properly issued and transferred **under applicable state law**, and that…
  a transfer of the crypto asset results in a transfer of control… via an effective **indorsement,
  instruction, or entitlement order**. *See* Article 8 of the Uniform Commercial Code."
- **Settlement finality is a live gap.** CSD Prague operates under an exemption from CSDR Art 39 and
  is **not** an SFD-designated system.

`UNSETTLED` — this is the single largest legal gap in the entire tokenized-RWA stack. Securities-law
treatment is now clear almost everywhere. **Property-law title transfer is clear almost nowhere,
except where a specific statute (eWpG, Swiss DLT Act, UCC Art 8/12 as enacted) has been passed.**

### 8.3 Legal enforceability of on-chain transfer restrictions

This is the question ERC-3643, whitelists and compliance layers all turn on, and the answer is
counterintuitive: **the smart contract is not what makes the restriction enforceable.**

**UCC §8-204** (https://www.law.cornell.edu/ucc/8/8-204):
> "A restriction on transfer of a security imposed by the issuer, **even if otherwise lawful, is
> ineffective against a person without knowledge of the restriction** unless:
> (1) the security is certificated and the restriction is **noted conspicuously on the security
> certificate**; or
> (2) the security is uncertificated and the **registered owner has been notified** of the
> restriction."

Delaware's enactment: 6 Del. C. §8-204 (https://law.justia.com/codes/delaware/title-6/article-8/part-2/section-8-204/).
Delaware corporate law adds **DGCL §202**, which governs when restrictions on transfer and ownership
of securities are permissible and requires conspicuous notation
(https://law.justia.com/codes/delaware/title-8/chapter-1/subchapter-vi/section-202/).

**Three consequences that matter:**

1. **A smart-contract transfer restriction on an uncertificated security is legally effective only if
   the registered owner was notified of it.** The code enforces it technically; §8-204 determines
   whether it binds legally, and against whom. In practice this means the restriction must live in
   the offering documents, the token terms and the holder's account documentation — not only in the
   contract.
2. **Conversely, a restriction that IS properly noticed binds even where the code does not enforce
   it.** A purely off-chain covenant is legally as good as an on-chain gate against a person with
   knowledge. The on-chain enforcement adds *operational certainty and speed*, not legal validity.
   That is the honest value proposition and it is a good one — it is just not the one usually sold.
3. **A restriction is ineffective against a person WITHOUT knowledge.** On a public chain,
   constructive notice is at least arguable (the code is visible, the revert message is legible), but
   there is **no authority** applying §8-204's notice requirement to an on-chain restriction.
   `UNSETTLED`.

**The regulator-level acknowledgments that on-chain restriction is an acceptable technique** — there
are only two I found, and both are worth knowing:
- **HKMA**, in its AML/CFT framework for licensed stablecoin issuers under the Stablecoins Ordinance,
  identifies **whitelisting of wallet addresses and closed-loop transfer restrictions** as one option
  for satisfying compliance obligations, alongside other permissible approaches (cited in GL1
  Programmable Compliance, footnote 1).
- **MAS**, indirectly: the Guide on Tokenisation requires a prospectus to disclose "**the rights of
  the issuer or other entities to amend or override records on the DLT network**" — which presupposes
  such rights exist and are lawful, while requiring they be disclosed.

**The design critique from GL1** is the strongest available argument against pure token-embedded
restriction, and it comes from a public-private initiative rather than a competitor:
- Rules fixed at deployment "can only be updated by modifying the contract itself, which becomes
  increasingly burdensome as regulatory requirements evolve";
- token-level compliance "**does not readily address how the obligations of regulated institutions
  that handle assets issued by others** — including settlement agents, custodians, and operators —
  can be fulfilled through their own controls";
- and it provides no mechanism "for applying **different compliance conditions depending on the
  counterparties, corridors, or jurisdictions** involved in a given transaction."

### 8.4 The transfer agent's role

In the US, the transfer agent is the entity that maintains the **master securityholder file** — Rule
17Ad-9(b): "the official list of individual securityholder accounts." Registration is under Exchange
Act **§17A(c)** via **Form TA-1** (https://www.sec.gov/files/formta-1.pdf).

Per the SEC's 15 May 2025 FAQs (as summarised by Sidley, §3.4):
- Registered transfer agents **may use DLT to maintain the master securityholder file**;
- **no off-chain "digital twin" duplicate is required**;
- the file **may be bifurcated** — some required information on-chain, some off-chain — extending the
  multiple-linked-files concept in Rule 17Ad-9 beyond its original ICA-uncertificated-securities
  context, provided records are "at all times secure, accurate, up-to-date, and produceable to the
  Commission and Staff in an easily-readable format";
- **registration is not always required** — it depends on the services performed and whether the
  securities are "Section 12" securities, the same analysis as for traditional securities.

And per the SEC staff statement of 28 January 2026: where the issuer integrates DLT into the systems
recording owners, "a transfer of the crypto asset on the crypto network **results in** a transfer of
the security on the master securityholder file." Where it does not, "the transfer of the crypto
asset, **which is a securities transaction**, operates to **notify** the issuer (or its agent) to
record the transfer" — and the agent then updates the off-chain file from the on-chain record.

**The commercial reading:** the transfer agent is the legal seam between the chain and the cap table.
In the first model the chain *is* the register; in the second it is an instruction layer. The SEC has
blessed both. A compliance layer that wants to be load-bearing for tokenized securities in the US
either has to be, or has to sit directly beside, a registered transfer agent.

### 8.5 Death, bankruptcy and dispute

**Death.** There is no special law. The asset passes under the applicable succession regime; the
practical problem is **key access**. Where the security is registered in a master securityholder file
maintained by a transfer agent, the estate can be recognised through the agent by ordinary probate
process, and the token position re-registered. Where the holder self-custodied and no intermediary
holds a record, **the estate may have a legal entitlement it cannot exercise**. This is one of the
strongest practical arguments for the intermediated / registered model and, correspondingly, for
issuer or agent **forced-transfer capability** — which is exactly the "Administrative Control"
component GL1 describes (restrict addresses, freeze, recover, force-transfer) and exactly what MAS
requires be disclosed.
`UNVERIFIED` — I found no case law on probate access to tokenized securities.

**Bankruptcy — of the holder.** Ordinary estate property. In the US the interaction with UCC Article
12 matters: in the 33+ enacted states, a secured creditor perfects a security interest in a CER by
**control**, and **control beats filing** on priority; in non-enacted states, digital assets are
general intangibles under Article 9 and perfection is by UCC-1 filing. Perfection follows **debtor
jurisdiction** — principal residence for individuals, state of formation for organisations — not the
parties' choice of law. (Adoption tracker source as above.)

**Bankruptcy — of the intermediary.** This is where the law is actually settled, and the answer is
harsh. On **4 January 2023** the Celsius bankruptcy court held that crypto deposited into
interest-bearing **"Earn" accounts** was **property of the estate**, not customer property, because
the terms of use transferred title and control to Celsius.
- Sidley: https://www.sidley.com/en/insights/newsupdates/2023/01/celsius-bankruptcy-court-confirms-that-customer-digital-assets-are-property-of-the-estate
- MoFo: https://www.mofo.com/resources/insights/230109-celsius-bankruptcy-court-customer-deposits-earn-accounts
- CoinDesk: https://www.coindesk.com/policy/2023/01/05/celsius-earn-assets-belong-to-bankrupt-crypto-lender-judge-rules

**The generalisable rule: the terms of use decide who owns the asset in insolvency, not the
technology.** This is why the structural choices regulators have been pushing on all matter directly:
- **CSD Prague's single-tier, owner-account model** — ESMA notes that on insolvency of either the
  participant or the operator, "this model helps ensure that clients retain legal entitlement to
  their assets, as holdings are attributed to individual investors and **not pooled**", functionally
  equivalent to CSDR Arts 38–40 segregation.
- **Cayman VASP Act Phase 2** requires **segregation of client assets from proprietary assets**.
- **Bermuda DABA** requires **separate client asset accounts protected from creditors** plus
  indemnity insurance.
- **UK DSS Gate 3** is the gate a DSD must pass before retail can hold **direct legal title** with no
  regulated custodian.
- **SEC Rule 15c3-3** possession-or-control, and the Sidley note that the objective is that customer
  assets do not become part of the broker-dealer's estate under SIPA or the Bankruptcy Code.
- The SEC staff's own warning on third-party tokenization: holders "may be exposed to risks with
  respect to the third party, **such as bankruptcy**, to which a holder of the underlying security
  would not necessarily be exposed."

**Dispute.** Three distinct failure modes, with different answers:
1. *Wrong transfer / theft.* Requires an intervention capability at the asset layer. GL1's
   Administrative Control; ERC-3643's forced transfer; a transfer agent's ability to correct the
   master securityholder file. Without one, a court order is unenforceable against the ledger.
2. *Disputed policy outcome.* GL1's "smart contract rigidity" risk: deterministic execution produces
   results that are "technically valid but operationally inappropriate or **legally disputed**", and
   "these effects may become difficult to reverse once settlement finality has been reached."
3. *Divergence between the chain and the register.* In the SEC's model A2 (chain as signalling layer),
   the master securityholder file governs and the chain does not. A holder who reads the chain and
   believes they own something may be wrong. This is a disclosure problem MAS addresses head-on by
   requiring the prospectus to state **"how ownership rights in the tokenised CMP are recorded."**

### 8.6 What a token legally is — what is unsettled

- `UNSETTLED` Whether an on-chain transfer effects legal title transfer, outside Switzerland, Germany,
  the Czech book-entry model, and US states with UCC Art 8/12 as enacted.
- `UNSETTLED` Settlement finality of on-chain transfers under the EU Settlement Finality Directive.
- `UNSETTLED` Whether a smart-contract transfer restriction satisfies UCC §8-204's notice requirement
  against a person without actual knowledge.
- `UNSETTLED` The legal status of smart contracts executing automated corporate actions (ESMA's
  wording).
- `UNSETTLED` Cross-border enforceability of ownership records maintained on public or semi-public
  blockchains (ESMA's wording).
- `UNSETTLED` Probate and estate access to self-custodied tokenized securities.
- `UNVERIFIED` Current UCC Article 12 state count; whether any court anywhere has enforced or refused
  to enforce an on-chain transfer restriction.

---

## 9. Enforcement reality, 2023–2026

### 9.1 The headline finding — and it is uncomfortable

**I could not find a single enforcement action anywhere, 2023–2026, brought against a tokenization
platform for a tokenization-specific failure.** Not for a defective on-chain transfer restriction,
not for a compliance smart contract that let a prohibited transfer through, not for a whitelist that
was wrong, not for a KYC credential that was stale.

Everything that has actually been enforced falls into three older categories:
1. **Sanctions and AML programme failures** by exchanges and payment firms — the largest penalties by
   an order of magnitude.
2. **Unregistered securities offerings and unregistered intermediary status** — and this category was
   substantially *withdrawn* by the SEC during 2025.
3. **Fraud** — which is not tokenization-specific at all.

That matters for anyone building compliance infrastructure. **The demonstrated regulatory risk is
programme failure, not protocol failure.** Buyers are fined for not screening, not monitoring, and
not reporting — not for having the wrong smart contract.

### 9.2 The big numbers — sanctions and AML

| Date | Target | Authority | Amount | What for |
|---|---|---|---|---|
| **11 Oct 2022** | **Bittrex, Inc.** | OFAC | **$24,280,829.20** | 116,421 apparent violations across Crimea, Cuba, Iran, Sudan and Syria programmes; ~**$263,451,600.13** in transactions Mar 2014–Dec 2017. Bittrex had IP and physical address data at onboarding but **was not screening it against sanctioned-jurisdiction terms**. Not voluntarily self-disclosed. OFAC's largest virtual currency action at the time |
| **11 Oct 2022** | **Bittrex, Inc.** | FinCEN | **$29,280,829.20** (with $24.28m credited against the OFAC payment) | Willful BSA AML programme and SAR reporting violations; exposure to sanctioned jurisdictions, darknet markets and ransomware attackers. **First-ever parallel OFAC/FinCEN action in this space** |
| **21 Nov 2023** | **Binance Holdings Ltd** | FinCEN | **$3.4 billion** civil money penalty + **five-year monitorship** + required complete exit from the United States, with a **$150 million suspended penalty** collectible on non-compliance | BSA violations |
| **21 Nov 2023** | **Binance Holdings Ltd** | OFAC | **$968 million** | Apparent violations across multiple programmes — matching trades between US users and users in Iran, North Korea, Syria and Crimea; failure to prevent/report suspicious transactions with **Hamas' Al-Qassam Brigades, Palestinian Islamic Jihad, Al Qaeda and ISIS**, ransomware attackers and money launderers. Simultaneous with DOJ and CFTC resolutions |

Sources: https://ofac.treasury.gov/recent-actions/20221011 ; https://home.treasury.gov/news/press-releases/jy1006 ; https://home.treasury.gov/news/press-releases/jy1925

Treasury's own framing of Binance, from Secretary Yellen: "Any institution, wherever located, that
wants to reap the benefits of the U.S. financial system must also play by the rules… or face the
consequences." Treasury retains access to Binance's books, records and systems for five years.

**The Bittrex fact pattern is the most instructive one in the whole dataset for a compliance vendor:**
the firm *had the data* — IP addresses and physical addresses collected at onboarding — and simply
was not running it against sanctioned-jurisdiction terms. The failure was not detection capability.
It was not connecting data it already held to a screening rule.

### 9.3 United Kingdom — the first crypto-adjacent FCA action

**CB Payments Limited (CBPL), part of the Coinbase Group — fined £3,503,546**, announced July 2024.
- FCA press release: https://www.fca.org.uk/news/press-releases/fca-first-enforcement-action-against-firm-enabling-cryptoasset-trading
- Final Notice: https://www.fca.org.uk/publication/final-notices/cb-payments-limited-2024.pdf
- Dentons analysis: https://www.dentons.com/en/insights/articles/2024/august/5/first-fca-crypto-related-enforcement-action-four-key-reminders-arising-from-the-fca-decision
- Freshfields: https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/fca-issues-inaugural-fine-under-electronic-money-regulations-2011-102jf5i

Key features:
- **The FCA's first enforcement action against a firm enabling cryptoasset trading**, and its **first
  ever fine under the Electronic Money Regulations 2011**.
- The breach was of a **voluntary requirement (VREQ)** the firm had agreed to, which restricted it
  from onboarding high-risk customers while it remediated its financial-crime controls. An automated
  control failed and **1,034 high-risk customers** were onboarded in breach over roughly two years
  (per secondary reporting: https://www.investigations.org/news/cb-payments-limited-fined-by-fca).
- The firm settled and received the standard **30% early-settlement discount**.

**The lesson: the fine was not for bad AML controls. It was for breaching the remediation
undertaking given because of bad AML controls.** Once a regulator has your commitment in writing, the
commitment itself becomes the enforceable object — and an automated control that silently fails is a
breach.

### 9.4 Singapore — MAS

**Verified, from MAS's own record:**
- **27 June 2025 — composition penalties totalling S$960,000 on five Major Payment Institutions**
  licensed for cross-border money transfer, for AML/CFT breaches of **MAS Notice PSN01**. Individual
  penalties **S$110,000–S$260,000**. Breaches occurred **March 2020 to August 2023** and consisted of:
  failure to screen customers, connected parties and beneficial owners against ML/TF information
  sources at onboarding or during transactions; inadequate inquiry into beneficial ownership
  structures; and weaknesses in internal AML/CFT policies, procedures and controls. MAS said it would
  publish an information paper on common issues and supervisory expectations.
  Bird & Bird ATMD analysis: https://www.twobirds.com/en/insights/2025/singapore/payment-service-providers-under-the-radar-mas-imposes-composition-penalties-on-five-major-payment-in
  Straits Times: https://www.straitstimes.com/business/banking/mas-fines-5-payment-firms-960000-for-anti-money-laundering-lapses
  Clifford Chance: https://www.cliffordchance.com/insights/resources/blogs/regulatory-investigations-financial-crime-insights/2025/08/significant-aml-developments-in-singapore.html
  Bird & Bird note this was **"the first publicly reported instance of MAS imposing composition
  penalties specifically on payment service providers under the Payment Services Act 2019 for AML/CFT
  breaches"**, and put it in context: **S$4.4 million** in financial penalties and compositions
  against **two capital markets services licensees** between July 2023 and December 2024 — i.e. MAS
  fines CMS licensees far harder than payment institutions.

**MAS enforcement actions register** (the authoritative source; entries stay up for five years):
https://www.mas.gov.sg/regulation/enforcement/enforcement-actions
Recent entries relevant to the sector, from that register:
- **20 May 2026** — MAS **revokes the Major Payment Institution licence of Bsquared Technology Pte
  Ltd**.
- **9 July 2026** — **Samlit Moneychanger Pte. Ltd., its director and compliance manager to be charged
  for offences under the Financial Services and Markets Act 2022** — note the FSM Act, the same
  statute that houses the DTSP regime.
- **9 March 2026** — **Capital Asia Investments Pte Ltd** and its officers under investigation for
  suspected money laundering and suspected failure to comply with CMS licence obligations.
- **25 May 2026** — **S$300,000 composition penalty on Padang Trust Singapore Pte. Ltd.** for AML/CFT
  breaches.
- **5 Jan 2026** — composition, prohibition orders and reprimand against **Eurofin Investments Pte Ltd
  and its senior management**.
- **18 May 2026** — composition and reprimand against **Havenport Investments Pte Ltd and its senior
  management**.

**A correction worth recording.** A secondary source (bankersmagazine.com, dated 9 March 2026:
https://bankersmagazine.com/intelligence/articles/mas-crypto-fines/) reports that **MAS imposed
S$4.8 million in penalties on three unnamed DPT service providers** in March 2026, described as "the
largest ever imposed by the MAS on entities in the digital assets sector." **I checked the MAS
enforcement actions register for the relevant period and found no such entry.** The register for
January–August 2026 contains the items listed above and no S$4.8m DPT action.
`UNVERIFIED` — **treat that report as unconfirmed and do not repeat it.** It may be a real
non-published supervisory outcome, a mis-dated report, or fabricated. MAS's own register is the
control.

### 9.5 United States — the enforcement retreat of 2025

The most consequential enforcement development of the period was **cases being dropped, not brought.**

In **March 2025** the SEC filed to dismiss its crypto enforcement actions against **Kraken**,
**Consensys** and **Cumberland DRW**, alongside resolutions involving **Coinbase** and
**Crypto.com**.
Law360: https://www.law360.com/articles/2317295/sec-dismisses-kraken-consensys-cumberland-crypto-suits
Blockhead: https://www.blockhead.co/2025/03/28/sec-drops-cases-against-crypto-com-kraken-consensys/
`UNVERIFIED` — the aggregate figures circulating in secondary coverage ("$2.5B in crypto cases
dismissed") are not sourced to any SEC document and should not be used.

**Precedent that remains good law and is directly relevant to tokenization venues:**
- **In re tZERO ATS, LLC**, SEC Order No. 93938, **10 January 2022** — settled charges against a
  blockchain-based trading platform. Summary:
  https://natlawreview.com/article/sec-brings-charges-against-blockchain-based-trading-platform-over-alleged-violations
  `UNVERIFIED` — the National Law Review page did not render in this session; I have the citation and
  date but not the substance of the violations. Retrieve the SEC order directly before relying on it.
  This is, as far as I could establish, **the closest thing to a tokenization-platform-specific
  enforcement action in the period**, and it predates the research window.

**On the other side of the ledger**, the SEC also publicly ended at least one tokenization
investigation without action: reporting indicates the SEC closed its investigation into **Ondo
Finance** (https://www.gate.com/news/detail/16703974). `UNVERIFIED` — secondary source only.

**And the SEC held a public roundtable on tokenization**: Acting Chairman Uyeda's remarks,
"Tokenization of Real-World Assets", **12 May 2025**:
https://www.sec.gov/newsroom/speeches-statements/uyeda-remarks-crypto-roundtable-tokenization-051225
— noting that RWA tokenization "implicate[s] major financial market functions and processes like
issuance, trading, transfer, settlement, and record of ownership."

### 9.6 What the enforcement record actually teaches

1. **The money is in sanctions and AML, not securities.** Binance's OFAC + FinCEN total ($4.368bn)
   dwarfs every securities-law crypto penalty combined. Bittrex's combined $29.3m was for
   *not running a screen on data it already had*.
2. **Programme failure, not technology failure.** In every action above, the finding is: the controls
   did not exist, did not run, or did not cover the population they were supposed to. Nobody has been
   fined for a smart contract bug.
3. **Undertakings are enforceable objects.** CBPL was fined for breaching a VREQ, not for the
   underlying weakness. Binance's settlement carries a $150m suspended penalty and a five-year
   monitor. Once you are in remediation, the remediation is the exposure.
4. **Supervisory attention follows the licensing wave with a lag.** MAS's first PS Act AML penalties
   (June 2025) covered breaches from **March 2020 to August 2023** — a three-to-five year lag between
   conduct and consequence. The DTSP regime commenced 30 June 2025; on this pattern the first DTSP
   enforcement outputs would land around 2028–2030.
5. **60% of jurisdictions with a Travel Rule have never enforced it** (§5.2). The enforcement gap is
   not an artefact of one regime; it is the global condition.
6. **Named individuals are increasingly in scope.** MAS's register shows prohibition orders and
   composition penalties against **senior management personally** (Eurofin, Havenport), and the
   Samlit case charges a **compliance manager**. Bird & Bird flag that MAS "will increase its scrutiny
   on the senior management of payment service providers."

### 9.7 Enforcement — what I could not verify

- `UNVERIFIED` The substance of *In re tZERO ATS, LLC* (SEC Order 93938, 10 Jan 2022).
- `UNVERIFIED` The reported MAS S$4.8m DPT penalty of March 2026 — **not found on the MAS register**.
- `UNVERIFIED` Aggregate figures for SEC crypto cases dismissed in 2025.
- `UNVERIFIED` Whether any regulator anywhere has taken action specifically over a defective on-chain
  compliance control. My searches surfaced only SEO-generated "enforcement trackers"
  (americatokenization.com, sectokenization.com, tokenizationcompliance.com, tokenizationpolicy.com,
  astraea.law) with no primary citations. **None of those trackers should be cited.**
- `UNVERIFIED` EU/ESMA/national competent authority enforcement under MiCA since 30 December 2024 —
  I did not search for it, and given the transitional regime only closed on 1 July 2026, there may
  not be much yet.

---

## 10. ERC-3643 / T-REX

### 10.1 What it is, precisely

**ERC-3643, "T-REX — Token for Regulated EXchanges"**, Ethereum Improvement Proposal no. 3643, created
**9 July 2021**, status **Final**, Standards Track: ERC.
Spec: https://eips.ethereum.org/EIPS/eip-3643
Authors: **Joachim Lebrun, Tony Malghem, Kevin Thizy, Luc Falempin, Adam Boudjemaa** — all associated
with **Tokeny**. Requires EIP-20 and EIP-173. Copyright waived via **CC0**.

Its own abstract: "an institutional grade security token standard… a library of interfaces for the
management and compliant transfer of security tokens, using **an automated onchain validator system
leveraging onchain identities for eligibility checks**."

**Six interfaces:** Token; Identity Registry; Identity Registry Storage; Compliance; Trusted Issuers
Registry; Claim Topics Registry.

**The normative requirements** (from the spec — this list is the standard's real content):
- MUST be ERC-20 compatible
- MUST be used in combination with an **onchain identity system**
- MUST be able to apply **any rule of compliance required by the regulator or the token issuer**
- MUST have a standard interface to **pre-check whether a transfer will pass or fail** before sending
  it on-chain
- MUST have a **recovery system in case an investor loses access to their private key**
- MUST be able to **freeze tokens** on an investor's wallet, partially or totally
- MUST have the possibility to **pause** the token
- MUST be able to **mint and burn**
- MUST define an **Agent role and an Owner (token issuer) role**
- MUST be able to **force transfers from an Agent wallet**
- MUST support **batch transactions**

The two functions that matter operationally are `canTransfer` (compliance-rule pre-check) and
`isVerified` (identity-eligibility check). Transfers also fail if sender or receiver is frozen, if
free balance (total minus frozen) is insufficient, or if the token is paused.

**Identity model:** an **Identity contract** per investor; **Claims** = "signed attestations issued by
a trusted claim issuer that confirm certain attributes or qualifications of the token holders, such
as their identity, location, investor status, or KYC/AML clearance"; and an **Identity Registry /
Storage** mapping identities to wallets. The implementation is **ONCHAINID** (https://onchainid.com/)
— "the link between off-chain identities and on-chain ownership of tokens." Backwards compatibility
is via IERC735 (claim holder) and IIdentity.

**Agent functions are deliberately standardised for automation.** From the Rationale: "We envision
scenarios where the agent role is fulfilled by **automated systems or smart contracts**, capable of
programmatically executing operational functions like minting, burning, and freezing in response to
specified criteria or **regulatory triggers**. For example, a smart contract might automatically burn
tokens to align with redemption requests in an open-ended fund, or **freeze tokens associated with
wallets engaged in fraudulent activities.**"

**Security:** "This specification has been audited by **Kapersky [sic] and Hacken**, and no notable
security considerations were found. While the audits were primarily focused on the specific
implementation by **Tokeny**, they also challenged and validated the core principles of the T-REX
standard."

### 10.2 Regulatory standing — the honest answer

**None. ERC-3643 has no regulatory standing anywhere.**

It is an Ethereum Improvement Proposal. No regulator has endorsed it, approved it, mandated it, or
issued guidance about it. It is not referenced in MiCA, the TFR, the DLT Pilot Regime, the SFA, the
FSM Act, the Securities Act, the Exchange Act, the eWpG, the Swiss DLT Act, or any MAS, ESMA, SEC,
FCA, FINMA or SFC instrument that I found.

**The nearest thing to official recognition** is that **GL1 — the MAS-originated public-private
initiative — names it once, in its survey of existing programmable-compliance efforts:**
> "Token standards such as **ERC-3643 (or T-REX protocol), implemented by platforms like Tokeny**,
> embed compliance rules directly into token contracts while allowing external identity and
> verification providers to supply required inputs."
(GL1 Programmable Compliance white paper, 22 June 2026, Approach 4.)

Note where GL1 puts it: under "Modular and Composable Compliance Models", **alongside Chainlink ACE**,
as one example of an approach — not as a standard GL1 adopts. And GL1's whole architectural argument
is that **token-embedded compliance is insufficient**:
- rules fixed at deployment "can only be updated by modifying the contract itself, which becomes
  increasingly burdensome as regulatory requirements evolve";
- it "does not readily address how the obligations of **regulated institutions that handle assets
  issued by others** — including settlement agents, custodians, and operators — can be fulfilled
  through their own controls";
- it provides no mechanism "for applying **different compliance conditions depending on the
  counterparties, corridors, or jurisdictions** involved."

**And recall §8.3: the smart contract is not what makes a transfer restriction legally
enforceable.** UCC §8-204 makes an issuer restriction ineffective against a person without knowledge
unless the registered owner was notified. ERC-3643 enforces technically; the notice does the legal
work. That is not a criticism of the standard — it is a statement about what it can and cannot do.

**Two genuine regulator-side acknowledgments of the technique** (not the standard):
- **HKMA**, AML/CFT framework for licensed stablecoin issuers under the Stablecoins Ordinance:
  identifies **whitelisting of wallet addresses and closed-loop transfer restrictions** as one
  permissible option (cited in GL1 fn.1).
- **MAS**, Guide on Tokenisation: requires prospectus disclosure of "the rights of the issuer or other
  entities to **amend or override records** on the DLT network" — presupposing such rights are lawful
  while requiring disclosure.

### 10.3 The $32 billion claim

The erc3643.org homepage carries, as a pull-quote next to the standard's name:
> "**$32 billion assets tokenized**"
alongside "Open-source and free", "EVM-compatible", "Upgradable smart contracts", "Audited by Hacken".
https://www.erc3643.org/ (retrieved 4–5 August 2026; page footer reads "© 2025 ERC3643 ASBL")

`UNVERIFIED` — **the figure is self-published by the association, undated, with no methodology, no
breakdown, and no independent audit.** There is no stated basis for what counts (issued value?
current AUM? cumulative? notional?), what chains or contracts are included, or how double-counting
across wrappers is avoided. Treat it as a marketing number.

**How to test it if it matters:** the standard is on-chain and public. Every ERC-3643 deployment
exposes an Identity Registry and a Compliance contract, is ERC-20 compatible, and is enumerable by
interface detection across EVM chains. A credible independent figure is derivable from chain data;
nobody appears to have published one.

### 10.4 The ERC3643 Association — who is actually in it

**ERC3643 ASBL**, a Luxembourg non-profit association, registered at **9 Rue du Laboratoire,
L-1911 Luxembourg — the Tokeny office**. Formed **7 July 2023**. President: **Dennis O'Connell**.
https://www.erc3643.org/ ; https://www.erc3643.org/news/industry-leaders-form-erc3643-association-to-propel-standardization-of-tokenization

**Founding members (July 2023):** APEX Group, Aztec Group, Archax, Avantgarde Finance, Bitstamp,
Capgemini, CMS, DLA Piper, DFNS, Invesco, Inveniam, Norton Rose Fulbright, Oasis Pro Inc.,
Polygon Labs, Reply, Rooba.Finance, Rethink Ledgers, **Tokeny**, Token Forge.

**Current directory** (https://www.erc3643.org/members, retrieved 5 August 2026) — **75 listed
organisations across five categories**:

- **Financial Services (13):** Yooro, Multifonds, AltDigitize, FundsDLT SA, Bolder Group Holding B.V.,
  3iQ Corp., Kynthos Fund Services, **DTCC Digital Assets**, **ABN AMRO Bank**, **Association of
  National Numbering Agencies (ANNA)**, **21X**, ZILO, Mass Finance
- **Blockchain & Web 3 (43):** Dowsers, Nethermind, QuillAudits, Sherlock, **Kraken Institutional**,
  Redbelly Network, **Enterprise Ethereum Alliance**, Zaïffer, **Cleanverse**, BootNode, Integra,
  BDACS, Valuya, Casper Association, Zenith, **Solana Foundation**, **Stellar Development
  Foundation**, Dusk, NOMIS, Digital Ledger Solutions, RedStone Oracles, Alastria, Galactica,
  Hashlock, **OpenZeppelin**, Bloctopus.io, NewEra Finance, Trustline, Cyndicate Club, Labrys,
  **tZERO**, Wormhole Foundation, ONYZE Digital Assets, GODS Network, **Hedera Foundation**,
  **Ava Labs**, SODA Labs, Tokenovate, **Plume Network**, Inco, Hash Directors, SupraDapp,
  Movement Labs
- **Tokenization Solutions (13):** Polibit, T-REX Network, Alma Technology, NPEX, Spout Finance,
  BlockRidge, Vayana, Pontoro, Halborn, Monetaforge, Tokenyze, DitoBanx, Smart Bonds
- **Integrators & Consultancy (5):** InTech S.A., **Deloitte & Associés**, **Global LEI Foundation
  (GLEIF)**, DTI Foundation, EisnerAmper
- **Global Law Firms (1 currently listed):** DFDL Legal & Tax
  (note: CMS, DLA Piper and Norton Rose Fulbright were founding members but do not appear in the
  current law-firm category listing — either they lapsed or the directory is incomplete.
  `UNVERIFIED`.)

**Facts worth noticing in that list:**
1. **Cleanverse is already a listed member** of the ERC3643 Association, under Blockchain & Web 3.
2. **21X** — the German DLT TSS licensed by BaFin under the EU DLT Pilot Regime (§2.3) — is a member.
   That is one of only three EU DLT market infrastructures in existence.
3. **DTCC Digital Assets** and **ABN AMRO** are members: real post-trade and bank participation.
4. **ANNA** (the Association of National Numbering Agencies — the ISIN body) and **GLEIF** (the LEI
   body) are both members. That is the identifier layer of traditional finance sitting inside the
   association.
5. **Four L1/L2 foundations** — Solana, Stellar, Hedera, Ava Labs — plus Plume, Movement, Casper,
   Redbelly, Dusk, Wormhole. The standard has escaped Ethereum.
6. **Tokeny was acquired**: Apex Group took a majority stake in Tokeny (announced via the
   association's LinkedIn: https://www.linkedin.com/posts/erc3643_erc3643-activity-7331302947475132417-tit8).
   `UNVERIFIED` — I did not confirm the transaction terms or date from a primary source. **The
   standard's originator is now inside a large fund administrator.**
7. **Governance is thin.** The association's stated goals are adoption, membership organisation,
   education, best practices and open access — **not** technical governance of the standard. The
   spec itself lives in the EIP process under CC0. The association is a marketing and
   ecosystem-coordination body registered at the originator's office address.

### 10.5 Why it became the de facto compliant-token standard

Five reasons, in rough order of importance:

1. **It was free, open-source, CC0, and audited, at a moment when every competitor was proprietary.**
   Tokeny's own framing (Joachim Lebrun, 2023): "That's why we made the ERC3643 protocol open-source
   and conducted thorough audits to ensure that any developers have access to high-quality code for
   tokenization." Competing security-token standards (ERC-1400 family and vendor-specific forks) were
   either abandoned, unaudited, or tied to a single platform.
2. **It shipped the complete list of things a securities lawyer actually asks for.** Read the MUST
   list again: freeze, partial freeze, pause, force transfer, key-loss recovery, mint, burn, agent
   role, pre-transfer check. Those map one-to-one onto what a transfer agent, a court order, an
   estate, a sanctions hit and a corporate action each require. Nothing else offered that set.
3. **It got to `Final` status in the EIP process**, which no competing security-token ERC did. That
   is the closest thing to legitimacy available in a domain where no regulator will endorse anything.
4. **The identity layer was separable.** ONCHAINID is a distinct system with trusted claim issuers,
   so an issuer can plug in whatever KYC provider its regulator will accept, and the token contract
   never holds PII. That is exactly the separation the EDPB demands (§7.3) and that GL1 recommends —
   arrived at years earlier for engineering reasons.
5. **The association converted a vendor standard into an industry one.** Bringing in Invesco, Apex,
   Archax, Bitstamp, DLA Piper, Norton Rose Fulbright and Capgemini at founding, and later DTCC, ABN
   AMRO, GLEIF, ANNA and four chain foundations, removed the "this is one company's format"
   objection. Dennis O'Connell's framing: "Each player must ensure that their technology can
   communicate effortlessly with one another, avoiding the creation of silos that mirror the
   fragmented systems of the traditional world."

**And one reason it may not stay the standard:** GL1's June 2026 architecture explicitly moves the
compliance decision *out* of the token and into a **Policy Wrapper + Policy Manager + Compliance
Rules Engine**, so that policy can change without redeploying, so that institutions can enforce their
own obligations on assets they did not issue, and so that different jurisdictions can wrap the same
base asset differently. **Chainlink ACE is the named implementation of that pattern, and GL1 gives it
a full box while giving ERC-3643 a single sentence.** A competing standard, **ERC-7943**, has also
appeared (https://venturebloxx.substack.com/p/two-standards-one-market-erc-7943 — `UNVERIFIED`,
secondary source, not investigated in this session).

### 10.6 ERC-3643 — what is unsettled

- `UNSETTLED` Whether an on-chain transfer restriction satisfies the legal notice requirement that
  makes it binding (UCC §8-204 and equivalents). No case law anywhere.
- `UNSETTLED` Whether the Agent's **force-transfer** and **freeze** powers are lawful without an
  express contractual or statutory basis in the governing law of the security. MAS requires them to
  be **disclosed**; no regulator has said they are **valid**.
- `UNSETTLED` Whether an upgradeable ERC-3643 deployment with an owner key is "property" for sanctions
  purposes on the *Van Loon* reasoning (§6.3). Note the erc3643.org homepage advertises "**upgradable
  smart contracts**" as a feature.
- `UNVERIFIED` The $32bn figure; Apex/Tokeny transaction detail; whether the founding law firms remain
  members; the status and traction of ERC-7943.

---

## 11. Consolidated list of what is genuinely unsettled

Ranked by how much it would cost to be wrong about, for a compliance-layer business.

1. **Does an on-chain transfer effect legal title transfer?** Answered only where a specific statute
   says so: Swiss DLT Act (ledger-based securities), German eWpG, Czech book-entry, US states with
   UCC Art 8/12 as enacted. **The SEC assumed it away in a footnote; ESMA lists it as an open risk;
   the EU has no instrument on it.**
2. **Is a smart-contract transfer restriction legally binding?** UCC §8-204 makes an issuer
   restriction ineffective against a person without knowledge unless the registered owner was
   notified. No court anywhere has applied that to on-chain code.
3. **Is a hash of KYC data on a public chain personal data, and can it ever be erased?** The EDPB's
   final Guidelines 02/2025 (7 July 2026) reportedly say **treat hashes as personal data**, and offer
   an erasure workaround (destroy the key) that only works for encrypted data, not hashes.
4. **Is a key-holding compliance layer a custodian?** MAS's control test — "the ability to control
   access to a token (including through holding one of several private keys or key shards), even if
   it does not have sole or exclusive control" — has no published application. MiCA's Art 3(1)(17)
   custody definition is worded similarly.
5. **Is an upgradeable, admin-keyed smart contract "property" that OFAC can block?** *Van Loon*
   reasons from **immutability**. It does not decide the converse, and Treasury delisted "in its
   discretion" rather than in compliance with the mandate, expressly preserving room to re-designate.
6. **Does ZK / encrypted-reference transmission satisfy FATF R.16?** GL1: "an active area of technical
   and regulatory development… whether any specific approach satisfies applicable requirements depends
   on the jurisdiction." Institutions are told to ask their regulator.
7. **How do you prove wallet ownership?** Required above EUR 1,000 in the EU and generally in
   Singapore. No jurisdiction mandates a method and no standard exists.
8. **Is a compliance / Travel-Rule service a "digital token service" under the Singapore FSM Act
   First Schedule?** Determines whether a Singapore-incorporated compliance company serving offshore
   clients needs a DTSP licence that MAS says it will grant only in "extremely limited circumstances".
9. **Will *Regulation Crypto Assets* be proposed and survive?** Announced 17 March 2026; not proposed
   as at this research date; disclaimed by its own author as personal views.
10. **Will the CLARITY Act pass?** Senate text released 22 July 2026; no floor vote scheduled ahead
    of the 10 August recess.
11. **Settlement finality for DLT transfers** under the EU SFD. CSD Prague operates on an exemption
    from CSDR Art 39 and is expressly not an SFD-designated system.
12. **Can a non-obliged-entity vendor be relied on under AMLR Art 48?** On the text, no. AMLA's Art 50
    guidelines are due **10 July 2027**.

---

## 12. Consolidated list of what I could NOT verify in this session

Everything here is a gap, not a finding. Each should be closed before any of it is used commercially.

**Primary documents I could not retrieve or render**
- **EDPB Guidelines 02/2025** on blockchain and GDPR — the PDF would not render through Jina Reader
  in either the April 2025 or July 2026 version, and the datenschutzarchiv mirror failed. This is the
  most important unread document in the whole brief.
- **OFAC's Sanctions Compliance Guidance for the Virtual Currency Industry (Oct 2021)** and the
  **Framework for OFAC Compliance Commitments (May 2019)**.
- **MAS Notice PSN01 / PSN02** and the SFA/FAA AML notices — the actual CDD and value-transfer text.
- **The FSM Act First Schedule** (what is and is not a digital token service).
- **The MAS Guide on the Tokenisation of Capital Markets Products** itself — I worked from four law
  firm summaries, not the Guide.
- **Reg S (17 CFR 230.901–905)** — distribution compliance periods not confirmed.
- **The DTC no-action letter of 11 December 2025** (URL captured: https://www.sec.gov/files/tm/no-action/dtc-nal-121125.pdf).
- **SEC Order 93938, *In re tZERO ATS, LLC*** (10 Jan 2022) — citation only, no substance.
- **The SEC's ATS/exchange Request for Information** (Peirce statement, 17 Dec 2025).
- **The Trading & Markets no-action letter to FINRA** on digital-asset settlement — existence
  reported only via a JD Supra topic listing.
- **HKMA's stablecoin AML/CFT guideline** and the **SFC's 2 Nov 2023 tokenised-securities circular**.
- **DFSA Investment Token rules** and **ADGM FSRA digital securities guidance**.

**Claims I could not corroborate, or actively failed to corroborate**
- **A reported MAS penalty of S$4.8m against three DPT service providers in March 2026** — **not
  present on the MAS enforcement actions register** for that period. Do not repeat it.
- **Notabene's network metrics** ($1T+ annual TPV / $600B stablecoin / 2,000+ entities / $2T
  cumulative / 85% STP) — self-published, internally inconsistent between "$1T+ annual" and "$2T
  moved through", no third-party audit.
- **The ERC3643 Association's "$32 billion assets tokenized"** — self-published, undated, no
  methodology.
- **Aggregate figures for SEC crypto cases dismissed in 2025** ("$2.5B") — not sourced to any SEC
  document.
- **Any comparative claim about Chainalysis vs TRM vs Elliptic vs Merkle Science.** Every comparison
  I found was SEO-generated content with no methodology. **Do not cite those sites.**
- **Japan's 15 July 2026 enactment**, the 20% flat tax and the "~105 tokens" figure — secondary
  sources only.
- **Whether MAS has granted any DTSP licence** since 30 June 2025.
- **The current UK DSS entrant list and Gate 2 status** (eight firms and HSBC first — secondary
  reporting; check the BoE dashboard's Sandbox Approval Notices).
- **The current UCC Article 12 state count.**
- **The Apex Group / Tokeny transaction** detail.
- **The status and traction of ERC-7943.**
- **VARA's actual Travel Rule threshold** — the tracker shows both AED 3,500 and AED 0.
- **FinCEN's proposed reduction of the US Travel Rule threshold** from USD 3,000 to USD 250.
- **Any EU/national enforcement under MiCA** since 30 December 2024.
- **Whether any regulator anywhere has enforced against a defective on-chain compliance control.**
  My searches surfaced only auto-generated "enforcement trackers" with no primary citations.

**Sources I deliberately excluded as unreliable**
`americatokenization.com`, `sectokenization.com`, `tokenizationcompliance.com`, `tokenizationpolicy.com`,
`finconduit.com`, `spark.money`, `worldmetrics.org`, `chain-analyzer.com`, `kycnothanks.com`,
`travelrulehub.com`, `apacfinstab.com`, `tech-insider.org`, `phemex.com`/`tapbit.com` blogs, and
similar. These pages read as machine-generated SEO content, contain no primary citations, and in at
least one case (the MAS S$4.8m claim on `bankersmagazine.com`) assert facts that the regulator's own
register contradicts. Several of them rank highly for exactly the queries a researcher on this topic
would run. **Treat any unfamiliar "regulatory tracker" domain in this space as hostile until it cites
a primary source.**

---

## 13. Source inventory — the documents actually worth reading in full

Ordered by usefulness to a Singapore compliance-layer business.

1. **GL1 Programmable Compliance white paper**, 22 June 2026 —
   https://global-layer-one.org/pdf/gl1-pc-whitepaper-22-jun-2026.pdf
   *The single most relevant document. STAR framework, five-component architecture, Transaction
   Envelope, Compliance Attestation, and a regulator-adjacent list of every risk a buyer will raise.*
2. **MAS Guide on the Tokenisation of Capital Markets Products**, 14 Nov 2025 —
   https://www.mas.gov.sg/regulation/guidelines/guide-on-tokenisation-of-cmps
3. **SEC staff Statement on Tokenized Securities**, 28 Jan 2026 —
   https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities
4. **Regulation (EU) 2023/1113 (TFR)**, Arts 14–17 —
   https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023R1113
5. **FATF, seventh Targeted Update on VAs and VASPs**, 16 July 2026 —
   https://www.fatf-gafi.org/en/publications/Fatfrecommendations/targeted-updated-virtualassets-vasps-2026.html
6. **EDPB Guidelines 02/2025 on blockchain and GDPR** (final, 7 July 2026) —
   https://www.edpb.europa.eu/system/files/2026-07/edpb_guidelines_202502_blockchain_v2_en.pdf
7. **ESMA Report on the functioning and review of the DLT Pilot Regime**, 25 June 2025 —
   https://www.esma.europa.eu/sites/default/files/2025-06/ESMA75-117376770-460_Report_on_the_functioning_and_review_of_the_DLTR_-_Art.14.pdf
8. **Regulation (EU) 2024/1624 (AMLR)**, Arts 22 and 48–50 —
   https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1624
9. **ESMA CAFI Guidelines**, ESMA75-453128700-1323, 17 Dec 2024 —
   https://www.esma.europa.eu/document/final-report-guidelines-conditions-and-criteria-qualification-crypto-assets-financial
10. **EIP-3643 specification** —
    https://eips.ethereum.org/EIPS/eip-3643
11. **Regulation (EU) 2024/1183 (eIDAS 2.0)**, Arts 5a and 5f —
    https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1183
12. **BoE / FCA Digital Securities Sandbox guidance** —
    https://www.bankofengland.co.uk/financial-stability/digital-securities-sandbox/guidance-on-operation-digital-securities-sandbox
13. **Atkins, "Regulation Crypto Assets: A Token Safe Harbor"**, 17 Mar 2026 —
    https://www.sec.gov/newsroom/speeches-statements/atkins-remarks-regulation-crypto-assets-031726
14. **SEC Trading & Markets FAQs on crypto asset activities and DLT**, 15 May 2025 —
    https://www.sec.gov/rules-regulations/staff-guidance/trading-markets-frequently-asked-questions/frequently-asked-questions-relating-crypto-asset-activities-distributed-ledger-technology
15. **IVMS 101.2023 data model standard** —
    https://cdn.prod.website-files.com/648841abc97f28489cc3f2ce/6656e9c60c3029989dcd7431_IVMS101.2023%20interVASP%20data%20model%20standard.pdf

*End of document. Research date 2026-08-05.*
