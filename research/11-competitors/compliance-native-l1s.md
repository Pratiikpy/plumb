# Direct competitors — compliance-native chains and RWA rails

Started 2026-08-05, main thread. This workstream exists because the Twitter pass surfaced
competitors that no other workstream was scoped to catch.

---

## Pharos Network — the closest analogue to the Cleanverse + Monad thesis

Site: https://www.pharos.xyz/ (redirects from pharosnetwork.xyz).
Note: the site 403s to plain fetchers; retrieved via Jina Reader.

**Self-description:** *"RealFi & AI, Accessible to All. Inclusive Financial and AI Layer for
real value, intelligent agents, and institutional-grade assets."*

**Why this matters to us — it is the same thesis, executed as an L1:**

| Claim | Pharos |
|---|---|
| Positioning | "Fastest EVM Layer-1" for RealFi + AI |
| Compliance | **"Integrated ZK-KYC / AML modules"**, "Compliant by Design" |
| Architecture | Modular, deep-parallel execution, **dual VM (EVM + WASM)**, modular SPN architecture |
| Performance | **30,000 TPS**, sub-second finality |
| Team | **Founded by former Ant Group leadership** |
| Stablecoin | **Official Circle USDC + CCTP** ([@circle](https://x.com/circle/status/2037514979776311446), Mar 27 2026) |

**The competitive problem this poses.** Pharos bundles what Cleanverse + Monad splits across
two parties: it is both the fast execution layer AND the compliance layer, with ZK-KYC built
into the chain rather than sold as an API. It also has the thing Cleanverse does not — Circle's
official USDC and CCTP, which is the single most important distribution primitive for
regulated on-chain finance.

Two structural differences worth noting rather than resolving here:
- Pharos's compliance is **chain-level and ZK-based** (privacy-preserving proofs). Cleanverse's
  is **API-level and hash-based** (A-Pass credential + off-chain PII).
- Pharos is a new L1 and must bootstrap its own liquidity and validator set. Cleanverse is
  chain-agnostic and rides existing chains — a genuinely different distribution bet.

**Still to research:** funding and backers, mainnet vs testnet status, actual TVL, what the
SPN (Special Processing Network?) architecture is, whether the ZK-KYC is shipped or roadmap,
which named institutions are on it, and how the ex-Ant Group provenance affects its
jurisdictional positioning.

---

## XRPL Permissioned DEX — the same primitive, shipped a year earlier

[@RippleXDev](https://x.com/RippleXDev/status/1938000031912722874), Jun 26 2025:

> "Big unlock for institutional DeFi on XRPL: the Permissioned DEX… It will allow regulated
> players to trade on XRPL's DEX using verified credentials, enabling KYC-gated FX swaps,
> stablecoin flows, and more. A major step toward real-world, compliant [DeFi]."

Credential-gated trading at the **protocol layer**, live since mid-2025. This is materially
the same primitive as a CVI-gated DEX, and it has been in production for over a year. XRPL
sits within the Stellar/XRPL tier of the RWA league table (~$3.1B for Stellar).

Ripple also brings a licensing and institutional footprint no hackathon-stage project has.

**Still to research:** actual usage of the Permissioned DEX (is anyone trading on it?),
how credentials are issued and by whom, and whether it succeeded or quietly stalled — the
latter would be a very informative negative result.

---

## Arc — adjacent competitive surface

[@arc](https://x.com/arc/status/2044400864085815394), Apr 15 2026: running a 3-month build
challenge with @Ignyte_AE across the GCC on cross-border payments and remittances, SME
finance and trade workflows.

Note: this is Circle's USDC-gas L1. It overlaps directly with the "compliant payment rails"
half of the Cleanverse pitch. There is an existing local research base for Arc — see the
`arcbuild` project notes and `docs.arc.io/llms.txt`.

---

## The counter-current: "No KYC" as a selling point

[@defiapp](https://x.com/defiapp) markets Defi App with: *"No gas. No signature. No bridge.
**No KYC.** Defi App is taking over the world."*

Worth recording plainly: in consumer crypto, the absence of KYC is advertised as a product
feature. Any compliance-native consumer product is positioned against the prevailing
consumer preference, not with it. This does not invalidate the thesis — institutional and
issuer-side demand is a different market — but it defines who the customer cannot be.

---

---

## ERC-3643 / T-REX — the incumbent, and it is free

Source: https://www.erc3643.org/ (retrieved 2026-08-05), https://tokeny.com/erc3643/

The ERC3643 Association's own headline claim:

> **"$32 billion assets tokenized"** — "The standard for permissioned tokens. **Open-source
> and free.** EVM-compatible. Upgradable smart contracts. Audited by Hacken."

Code name **T-REX Protocol**. Repos at https://github.com/ERC-3643, docs at
https://docs.erc3643.org/erc-3643.

**This is the most important competitive fact found so far.** Against a total on-chain RWA
market of roughly $37B, a **free and open-source** permissioned-token standard already carries
**$32B** of it. The compliance-token layer is not an unmet need — it is a solved, commoditised,
zero-cost primitive with the overwhelming majority of the market already on it.

Anything that sells permissioned transfer restrictions as proprietary infrastructure is
competing against free. That does not make a compliance product impossible, but it does mean
the defensible part cannot be "we can gate a token transfer" — ERC-3643 does that, for nothing,
with an audit and an association behind it.

Commercial layer on top of the free standard:
- **Tokeny** — T-REX Platform and T-REX Engine (the commercial products), plus a **DINO
  Distribution Network**. Verticals: tokenized real estate, private equity, funds, debt.
- Tokeny publishes a **[RWA Tokenization Ecosystem Map](https://tokeny.com/real-world-asset-rwa-tokenization-ecosystem-map/)**
  — pull this; it is a ready-made competitive map of the whole category.

**Open question for the Cleanverse workstream:** does Cleanverse's A-Token implement or extend
ERC-3643, or is it a proprietary parallel? If proprietary, it is competing with a free standard
holding 86% of the market. If compatible, that compatibility is a major asset and should be
verifiable on-chain from the A-Token contracts on Monad testnet.

---

## Notabene — already owns the phrase Cleanverse is using

https://notabene.id/ — **"The open trust layer for global payments."**

> "Notabene connects financial institutions worldwide with instant, compliant, and secure
> stablecoin payments and crypto transactions."

Cleanverse positions itself as "the trust fabric of the decentralised economy" bringing
"SWIFT-level accountability to Web3." Notabene is selling the same sentence, to the same
buyer, with an existing institutional customer base and a live Travel Rule network.

Notabene is the incumbent for the CCP/Travel Rule half of the Cleanverse stack.

---

---

## Tokeny's RWA Ecosystem Map — a ready-made competitive census

Saved locally: `research/_raw/jina/tokeny-ecosystem-map.md` (35KB, retrieved 2026-08-05).
Source: https://tokeny.com/real-world-asset-rwa-tokenization-ecosystem-map/
Underlying graphic: `https://tokeny.com/wp-content/uploads/2025/09/RWA-Ecosystem-Map-September25.png`

The map segments the whole category into six layers. This is the taxonomy the incumbent uses,
which is itself useful — it shows where they believe value sits:

1. **Distributors** — issuance, distribution and trading venues
2. **DeFi**
3. **Custodians & Wallets**
4. **Tokenization Platforms**
5. **Data & Ecosystem**
6. **Blockchain Networks & Protocols**

**Distributors captured (30+):** ADDX, Ownera, Assetera, Oasis Pro Markets, SIX Digital
Exchange (SDX), SDAX, Archax, IX Swap, INX, tZERO, Atap, Bluejay, Quickswap, BigONE, XT.com,
Tokn1, Rulematch, AsiaNext, HKbitEX, P2B, D2X, **SBI Digital Markets** (MAS-regulated), LCX,
Coinhako, **Mauve** ("decentralized exchange for compliant and trustless trading"), Talos,
Abra, Genesis, OSL, Stokr.

Two worth singling out as direct precedents for a compliant-venue thesis:
- **Mauve** — a DEX explicitly built for "compliant and trustless trading". Someone has already
  built the compliant-DEX product; find out how it went.
- **SBI Digital Markets** and **AsiaNext** — MAS-regulated institutional venues in the exact
  jurisdiction Cleanverse operates from.

The full lists for the other five layers are in the saved file and should be extracted into a
structured competitor table by the competitor workstream.

---

## Still to cover in this workstream

- **Tokeny / ERC-3643** — the incumbent compliance token standard, and the T-REX suite
- **Securitize** — the largest regulated tokenization platform (BUIDL's transfer agent)
- **Chainalysis, TRM Labs, Elliptic, Merkle Science** — screening incumbents
- **Notabene, Sumsub, TRISA, Global Travel Rule** — Travel Rule incumbents, direct
  competitors to Cleanverse's CCP claim
- **Fireblocks** — custody + tokenization, enormous institutional distribution
- **Provenance / Figure** — the largest real on-chain private-credit operation
- **Canton Network** — the institutional privacy-preserving chain, backed by major banks
- **Avalanche Evergreen subnets** — permissioned institutional deployments
- **MANTRA** — positioned as an RWA/compliance chain, then collapsed >90%. Post-mortem needed.
- **Plume** — RWA-specific L2 with a real ecosystem
- **Monday Trade** — the one live RWA product on Monad itself
