# Master spec — one entrant, four pillars, one engine

Supersedes the scoping in `SPEC.md` and `DESIGN-exit-reality.md`, which remain valid as
detail on individual surfaces. Drafted 2026-08-05 from the `research/` corpus (445k words) and
the `/adhd` divergence run.

**Decision: build all four pillars.** They are not alternatives — they run off one engine and
each one validates the others. Below is the engine, the pillars, the order, and the A-tier bar.

---

## 0. What we are

**A conformance and measurement layer for tokenized assets.**

Not an issuer. Not a venue. Not a rater. We measure whether the controls, claims and rights
that tokenized assets advertise actually function — continuously, from public data, and we
publish the method so anyone can re-run it.

**Constraints this respects:** no expensive running costs, no licence, no permission, no
broker/custodian/bank relationship, no gated API, no capital held. Verified against every
pillar below.

---

## 1. The shared engine

All four pillars are queries against these five components. Build once.

| Component | What it does | Used by |
|---|---|---|
| **Multi-chain indexer** | Holder sets, transfer history, claim graphs, contract classification | all |
| **Fork-local simulator** | `eth_call` + state overrides on a local fork. Impersonate any holder, fabricate any balance, test any path — zero gas, zero permission, **never touches a third party's system** | P1, P3, P4 |
| **Claim archive** | Timestamped, hashed capture of what every issuer claims, at the moment they claim it, cross-referenced to chain state at that instant | all |
| **Refusal lexicon** | Every revert selector and transfer-status code → plain English (*"your lockup ends 2027-03-14"*, not `0xc8fb0862`) | P1, P3, P4 |
| **Coverage accounting** | Every published figure carries what fraction of the relevant set we actually resolved. Never strippable | all |

**The fork-local rule is the entire legal posture.** Everything adversarial runs against a
local copy of publicly replicated state. Never the issuer's RPC. Never a broadcast transaction.
That single choice makes the work unauthorised-access-proof, undetectable and unblockable.

---

## 2. The four pillars

### P1 · Sentinels — *does anything actually work?*

Resident agents exercising every holder right on a schedule, so failure shows up as **our
routine act being refused**, not as our accusation.

- **Tier 1 — free, universal.** Impersonate real holders in the fork; simulate `transfer`,
  `redeem`, `claim`, `Policy.canTransfer`. Daily matrix of *would this succeed, and what
  exactly is the revert*. No holdings, no permission.
- **Tier 2 — real dust.** In assets a retail human can genuinely buy: actually press redeem,
  actually vote, actually email. Log every latency and silence.
- **Tier 3 — dead-man indexer.** Watch distribution cadence, NAV refresh, attestation renewal,
  document postings. **A missed heartbeat is the alarm.** Needs no holdings at all, so it
  reaches the gated private-credit assets Tier 2 can never enter.

*Why it matters:* zero substantive first-person accounts exist for Centrifuge, Goldfinch,
Maple, Plume, Polymesh, tZERO or Securitize. There is no "normal" for the abnormal to stand
against. We manufacture the baseline.

*Also measures, and nobody publishes:* **the position size at which each holder right actually
switches on.**

### P2 · Reuse depth + reserve gap — *how long is the chain?*

Index the **claim graph**, not the asset. For every contract holding a unit: did a new party
gain a claim (**credit edge**) or is this the same owner in a different shell (**wrapper
edge**)? **Depth increments only on credit edges** — that is what stops curator-vault stacking
(Monad's ~$447M of double-counted TVL) from inflating the number.

- **Reserve Gap Monitor** ships first — claims issued against a unit vs balance backing it.
  Needs one level, not the whole graph. Alarm-shaped, so it travels further than a league table.
- **Circularity score** — a backstop denominated in the thing it backstops. Maple's insurance
  fund as a graph property. A cycle is present or absent, so it survives the coverage risk.
- **Depth index** last, once coverage is defensible.

*Why it matters:* treasuries are 44% of the market and their largest holders are **other
protocols** using them as collateral. The exposure is chain length, not asset quality, and
nobody publishes it.

### P3 · Leakage + control probe — *is the gate real?*

Two halves of one measurement.

- **Leakage map.** A route is machine-detectable: a holder that is both a contract holding
  balance *and* a minter of a transferable claim. Recurse to depth N. Publish **acquirable
  exposure at slippage**, not route count — a route that exists is not a route that is usable.
- **Control probe.** ~30 canonical vectors fired in the fork: unverified→unverified,
  post-expiry via timestamp override, transfer into bridge escrow, `transferFrom` by an approved
  third party, admin `forcedTransfer`. Cleanverse is the calibration rig — its **typed** revert
  errors give labelled ground truth.

**Mandatory positive control.** No token is ever called *decorative* unless some vector the same
contract *does* refuse — proving the gate is observable at all. Otherwise the verdict is
**"gate not observable"**, which is a different claim. This rule is not editorial; it is the
mechanism.

*Why it matters:* the issuer blocks 22 jurisdictions with KYC/KYB. The venue trading those exact
tokens asks for nothing. Of 21 products torn down, only Centrifuge acknowledges the two-tier
structure.

### P4 · The conformance suite — *the standard*

**$32B rides on ERC-3643 and there is no conformance suite under it.**

Publish the vector set itself as a versioned, open test suite — Web Platform Tests for transfer
control. Runnable in any issuer's CI before deployment, emitting a signed pass/fail artifact we
aggregate rather than probe for.

Whoever defines the vectors defines what "working compliance" means. Free vectors, free public
results whether or not the subject pays, paid pre-launch runs and continuous regression
alerting. The audit-firm shape.

**This is the position that cannot be taken twice.**

---

## 3. Order — driven by risk of being wrong, not by effort

Capacity is not the constraint. **Credibility is spent once**, and two pillars carry a
one-bad-print-is-terminal risk. So the sequence is validation-first.

**Wave 1 — claims that cannot be wrong.** Ship loudly.
- Refusal archaeology: scan all history for compliance reverts, freezes and clawbacks ever
  actually called. Public logs only, effectively no legal surface. **Most cells will read zero,
  and a zero sourced from six years of history is unarguable.**
- Claim archive: starts capturing on day one. Every day not running is unrecoverable.
- Dead-man indexer: absence of a signal, not a judgement about a party.
- Circularity score: a cycle is present or absent.
- Refusal lexicon: pure public good, and the byproduct everything else needs anyway.

**Wave 2 — validated method.** Sentinel Tiers 1–2, Reserve Gap Monitor.
Wave 1 supplies the ground truth that calibrates simulation fidelity.

**Wave 3 — the terminal-risk prints.** Leakage rate, depth index headline.
Only once Waves 1–2 have proven the method against historically observed real refusals.

**Wave 4 — the standard.** Conformance suite, published once the vectors have survived contact
with real deployed contracts.

**Everything in Wave 1 starts immediately and in parallel.** The ordering constrains *what we
publish as a negative claim about a named party*, not what we build.

---

## 4. The A-tier bar

The research tore down 21 products. The category fails uniformly on four things. **We fix
exactly those, and they are non-negotiable acceptance criteria.**

1. **Explain what the number is.** Monday Trade shows three different AAPL prices on one screen.
   Every figure we publish states its source, its as-of block, and its coverage.
2. **Explain the failure path.** Nobody explains the insolvency waterfall. We do, in plain
   language, per asset.
3. **State the duration.** Only Spiko says how long KYC takes ("under 5 minutes"). Every process
   we run states its latency.
4. **Accessibility.** **1 of 21 products** ships any accessibility affordance. We ship it.

**Patterns to steal, each already proven in a shipped product:**
- **Spiko** — publish licence numbers with the *regulator's own verification URLs*
- **Midas** — named-jurisdiction eligibility modal framed as help, not gatekeeping
- **Ondo** — restrictions inside the order ticket, not the footer
- **Centrifuge / Superstate** — eligibility, domicile, structure, licence as ordinary fact-table
  rows next to the yield
- **Masterworks** — sell the restriction as status rather than hiding it

**Our own additions:**
- Every claim ships a **one-command reproduction script**
- Every negative finding is **attributed to the responsible layer** — issuer contract, venue
  frontend, third-party wrapper, or bridge. The Anchored/Monday Trade case is a *venue* failure;
  pinning it on the issuer would be both false and actionable
- The subject's **reply is published verbatim beside the number**, with a timestamped correction
  log
- **Point every probe at Cleanverse's own contracts first.** Cheapest credibility proof
  available, and it inoculates against "who watches the watchdog" before anyone raises it

---

## 5. Legal design — structural, not editorial

- **Publish propositions about code and state at a named block. Never legal conclusions about a
  party.** *"Twelve of thirty-four vectors refused"* and *"X% of supply reachable without the
  gate"* — never *"issuer Y is evading sanctions."*
- **Not a credit rating.** NRSRO regulation attaches to creditworthiness opinions. We publish
  measured facts and decomposed profiles, never an opaque grade implying credit quality.
- **Not investment advice.** Observations, not recommendations.
- **Benchmark regulation.** EU/UK BMR attaches the moment an EU-supervised product references an
  index we administer. If P2's index is ever referenced, the methodology committee must be
  organisationally separated from anyone earning fees downstream.
- **Hashes may be personal data** per the EDPB's July 2026 blockchain guidelines — flagged as
  reported, verify against primary text before committing identity-derived hashes on-chain.
- **Never counterparty, market operator, or custodian.** Any derivative referencing our output
  is listed by someone else, under their licence.

---

## 6. Cleanverse and Monad — where they actually sit

Used only where they genuinely work, avoiding everything the permission constraint kills.

- `APass.getAPassData(address)` — full credential record on-chain, free, uncredentialed.
  Verified against three live holders, matches the API byte for byte.
- `Policy.canTransfer(token, from, to, amount)` at
  `0x36489be45fa84f70a0c2bdb11d824be608cb12dd` — public, free, exact, **typed** revert errors.
  The calibration rig for P3 and the eligibility oracle for P1.
- A-Pass tokenId is `uint256(uint160(holder))` — any counterparty checkable with no API.

**Not used:** the Cooperate API (no credentials), A-Pass issuance (Monad rejected outright),
the A-Token rules engine (measurably broken — 29 of 30 rule-bearing tokens reject a valid
tier-50 holder), Chainlink ACE (private beta, not on Monad).

**Monad reality:** publication layer only, testnet now and mainnet later as a swap not a
rewrite. Note the public RPC caps `eth_getLogs` at **100 blocks** and retains ~3.3h of state —
a dedicated indexer or the Execution Events SDK is mandatory, not optional.

---

## 7. The two risks that actually matter

**Simulation fidelity (P1, P3).** A control gated by an off-chain signed order looks wide open
in a fork. Publish *"decorative"* when the control lives somewhere the simulator cannot see and
we are wrong, defamation-exposed and finished. Mitigations are structural: mandatory positive
control, a fidelity class on every result, liberal use of *"gate not observable"*, and periodic
ground-truth checks against Wave-1 historical refusals.

**Coverage boundary (P2).** BUIDL sits with Ondo and Ethena on-chain, then gets pledged at a
CEX where no transfer log reaches. A benchmark's only asset is never having been caught wrong.
Coverage confidence is a first-class field that can never be stripped from a depth print, and
unresolved holders are published *as unresolved* rather than silently treated as terminal nodes.

## 8. Still unsolved

Revenue. The paid tier is pre-launch conformance runs and regression alerting (P4), decomposed
data and alerts (P2), and latency underwriting (P1's child). **None is validated.** Treat
everything else as distribution until someone pays.
