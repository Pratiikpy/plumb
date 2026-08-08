# GL1 — the official reference architecture for programmable compliance

Verified directly at `https://global-layer-one.org/` on 2026-08-05.

> Note: the domain is **`global-layer-one.org`** (no `www` — `www.global-layer-one.org` does
> not resolve). `globallayerone.org` redirects correctly. GL1 has moved off the MAS site.

This is the most consequential document set found in the whole research run, because it is a
public-private initiative — convened out of MAS — publishing the *standard* for exactly the
thing Cleanverse sells as a proprietary product.

---

## What GL1 is

> "A collaborative initiative between the public and private sectors to foster the development
> of open, interoperable, shared ledger infrastructures to facilitate seamless cross-border
> financial transactions while meeting regulatory expectations."

Its stated motivation is blunt about why tokenization has not scaled:

> "Despite significant progress in asset tokenisation experimentations and pilots, **the lack
> of suitable financial networks and technical infrastructures** which financial institutions
> may use to execute digital asset transactions **is limiting financial institutions' ability
> to deploy tokenised assets at commercial scale.**"

Focus areas: Principles · Specifications · **Templates (including programmable on-chain
compliance checks)** · a quarterly GL1 Forum · public-private dialogues.

## The three publications (all 22 June 2026 or current)

| Publication | What it is |
|---|---|
| **GL1 Programmable Compliance white paper** (22 Jun 2026) | *"explores how programmable compliance can be operationalised through a composable reference architecture"* |
| **GL1 Programmable Compliance (PC) Toolkit** v1.0 | framework for automated compliance checks and real-time enforcement of policy/regulatory requirements |
| **GL1 Market Infrastructure (MI) Toolkit** v2.0 | framework for institutions to validate services against recognised risk-management standards across jurisdictions |

Announcement headline, 22 Jun 2026: *"Network operators attest to Market Infrastructure
Toolkit; Programmable compliance blueprint sets direction for implementation."*

## The architecture it specifies

Per the regulatory workstream's reading of the white paper, it defines:

- the **STAR framework**
- **Policy Wrapper**, **Policy Manager**, **Compliance Rules Engine**, **Identity Manager**,
  **Administrative Control**
- **Transaction Envelope** and **Compliance Attestation** as the interoperability primitives

It names **Chainlink ACE, GLEIF vLEI, BIS Project Mandala and ERC-3643** as prior art.

## The architectural point that matters most

Straight from the PC Toolkit page:

> "The toolkit builds upon MAS' concept of **Purpose Bound Money (PBM)** as a common protocol
> for interacting with different assets, **enabling rulesets to be encoded and transferred
> during execution without modifying the native properties of the underlying assets.** The
> toolkit supports multi-currency operations across different types of cash, cash equivalents
> and securities tokens."

This is a **structurally different design from Cleanverse's**:

| | Cleanverse A-Token | GL1 / PBM |
|---|---|---|
| Where rules live | in a **new wrapper token** (aUSDC) that replaces the asset | in a **transferable ruleset** applied at execution |
| Effect on the underlying | the asset is wrapped; you now hold a different token | **native properties unmodified** |
| Portability | rules are bound to the Cleanverse token | ruleset travels with the transaction |
| Composability | anything holding the asset must accept the wrapper | the underlying stays itself |

The wrapper model forces every counterparty, venue and protocol to adopt the wrapper. The PBM
model does not. That is the difference between requiring ecosystem-wide adoption and being
adoptable incrementally — and the standards body has chosen the latter.

## Attestation model

The MI Toolkit lets institutions *"demonstrate observance of the GL1 standards via
**self-attestation or independent auditor verification**."*

Worth noting against the finding that attestation has a poor record as a safety signal
(Circle/Grant Thornton listing Silvergate, SVB and Signature days before they failed). GL1's
compliance-assurance model rests on the same mechanism.

## Follow-ups

- [ ] Obtain the actual white paper and PC Toolkit PDFs. The site is a Next.js app with no
      direct asset links in the HTML; the "Find out more" controls are JS handlers that did not
      navigate on click. Try the Newsroom section, or request via the GL1 contact route.
- [ ] Establish GL1's membership list — which institutions and which network operators
      "attested to" the MI Toolkit on 22 Jun 2026.
- [ ] Read the **Purpose Bound Money** specification directly (MAS Project Orchid lineage) —
      it is the underlying primitive and predates GL1.
- [ ] Compare the STAR framework component-by-component against Cleanverse's A-Pass /
      A-Token / Policy / AccessCore split.
- [ ] Determine whether ERC-3643 being named as prior art implies a migration path, given that
      **Cleanverse is a listed member of the ERC3643 Association** while its token does not
      implement the standard.
