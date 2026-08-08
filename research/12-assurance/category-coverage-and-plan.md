# The assurance category — what won, what we have, what to build

Our earlier 445,000 words covered RWA **issuers and venues**. That was the wrong comparison
set. Plumb is not an issuer — it is **compliance-evidence infrastructure**, and the products
it should be measured against are the ones that made *verification itself* a product.

This document covers that category: what each winner actually did, which of those features
we have, and the plan that follows. Sources fetched 2026-08-06 and kept in `_raw/`.

---

## 1. L2BEAT — the closest structural analogue in crypto

It became **the vocabulary** for L2 security. Nobody discusses a rollup without its terms.
That is category ownership, achieved with no token, no fees and no exclusive data.

| What it does | Why it worked |
|---|---|
| **Five independent risk axes** — sequencer failure, state validation, data availability, exit window, proposer failure | It **refuses a composite score.** A single number would have been copied and gamed; five axes force the reader to look |
| **A maturity ladder: Stage 0 / 1 / 2** | A badge is binary and static. A ladder gives projects somewhere to *go*, which is why they adopted it voluntarily |
| Each stage is a list of **binary, checkable questions** — *"Are there at least 5 external actors that can submit a fraud proof?"*, *"Do users have at least 7 days to exit?"* | Not adjectives. Every requirement is answerable yes/no from public state, by anyone |
| **Self-identification as a scope rule** — *"Does the project call itself a rollup?"* | Excludes things that never made the claim. Same rule we applied excluding plain ERC-20s from the ERC-3643 denominator |
| **"…with additional trust assumptions"** appended to the headline TVL | The qualifier is *inside* the number, not a footnote. You cannot quote the figure without it |
| Requirements are **publicly versioned and revised** (a Dec-2023 update to the Security Council rules) | The methodology is a living document, which is why it stayed authoritative |
| Per-project page naming **actual actors and what each can do** — *"the Base Coordinator Multisig can… without Security Council approval"* | Specific, checkable, and damning where it should be |
| Inline glossary link on every technical term | A newcomer can read a risk page without prior knowledge |
| Open source; a project can be added by pull request | Coverage grows without them doing the work |

**We already share:** multi-outcome verdicts rather than a score, published methodology,
explicit refusal to collapse categories.

**We lack:** a maturity ladder · a public per-token page · a glossary · actor-and-permission
mapping per asset · any contribution path.

---

## 2. Web Platform Tests — how a conformance suite becomes *the* standard

This is the blueprint for our conformance suite, and it shows the suite alone is not the
product. WPT is **three things**:

| Component | What it is | Do we have it? |
|---|---|---|
| **the suite** | the vectors themselves | ✅ 27 vectors, each citing its clause |
| **wpt.live** | a hosted deployment — *"allowing anyone to run the tests by visiting from a browser of their choice"* | ❌ nothing hosted |
| **wpt.fyi** | *"an archive of test results collected from an array of browsers on a regular basis"* | ❌ no archive, no history |
| CI integration | run it in your own pipeline | ❌ no action, no container |
| *"Writing your own runner"* | others can implement the suite themselves | ❌ undocumented |
| Contribution + review process | outsiders add vectors | ❌ none |
| **Interop score** | an annual focus metric vendors publicly compete on | ❌ none |

> *"If the web platform as a whole were an engineering project, it'd be crazy not to have a
> test suite that's run regularly."*

The load-bearing word is **regularly**. A one-off scan is a blog post. A scan that runs on a
schedule and keeps its history is infrastructure — and the history is the part nobody can
copy later.

---

## 3. Sourcify — degrees of proof, and a naming lesson we should heed

Sourcify grades verification: **Exact Match** vs **Match**, decided by whether the metadata
hash matches byte-for-byte.

The lesson is in what they did next. They **renamed** "partial match" — *"as 'partial' often
causes confusion leading users to think their contract is not verified."*

**This applies directly to us.** `NOT_OBSERVABLE`, `NOT_MEASURED` and
`NO_CYCLE_IN_SCANNED_GRAPH` are honest, and a reader may still hear *"failed"*. Being right
is not the same as being understood. Worth testing on someone who has not read the code.

---

## 4. Ethereum Attestation Service — the primitives we are missing

| EAS feature | What it buys | Do we have it? |
|---|---|---|
| **Schemas** — structured, reusable, anyone can define one | Third parties record their own claim types without forking us | ❌ our record shape is fixed in the contract |
| On-chain **and** off-chain attestations | Cheap high-volume claims, anchored when it matters | ❌ on-chain only |
| **Revocation with history** — immutable, but revocable, and *the revocation is itself recorded* | A correction path that does not destroy the original | ⚠️ append-only with no correction primitive at all |
| **Referencing other attestations by UID** | a composable graph — evidence that builds on evidence | ❌ our records are flat and unlinked |
| Decoded human-legible view | a verifier reads it without a decoder | ✅ the lexicon does this |
| No-code builder + SDKs | adoption without engineering effort | ❌ none |

**The sharpest gap is referencing.** Our four ledger records are four isolated facts. If a
record could cite a prior record, a refusal could carry its own history — *"this is the third
time this address has been refused for the same rule"* — which is exactly what a supervisor
wants and what no single record can say.

---

## 5. Chainlink Proof of Reserve — how assurance becomes un-removable

PoR is not a dashboard. It provides **"secure minting assurances"**: the feed is consulted by
someone else's contract *before it mints*.

That is the distribution mechanism for this whole category. **An assurance product that only
publishes can be ignored. One that another contract depends on cannot be removed.**

Also worth copying: PoR categorises its own feeds by **data-quality risk** — offchain vs
cross-chain reserves — and says which is weaker. It grades its own inputs.

| Feature | Do we have it? |
|---|---|
| An interface another contract can consult before acting | ❌ `CvaDesk` records; nothing consumes it |
| A public address directory of feeds | ❌ |
| Self-graded input quality | ⚠️ per-tool, not aggregated |

---

## 6. Forta, DefiLlama, Dune — the adoption patterns

- **Forta:** a scan-node network plus **detection bots anyone can write**. Third-party
  authorship is the scaling mechanism.
- **DefiLlama:** free, API-first, **community-contributed adapters**, and it became the
  citation source precisely because it was free and unbranded.
- **Dune:** made the *queries* the product, so users built the coverage.

Common thread across all three: **the winner supplies the frame and lets others fill it in.**
Ours is entirely self-supplied — ten tools we wrote, one universe file we maintain.


---

## 7. Credora — the strongest argument *against* our core bet

Credora is the clearest opposing position in the category, and it states its model plainly:

> *"Every Credora rating framework is publicly documented. What is measured, why, and what the
> output means. **The underlying algorithm is proprietary. The methodology is open.**"*

> *"**Unified Rating Scale.** Compare risk across protocols, asset types, and vaults on a single
> **A+ to D** scale. Apples-to-apples, for the first time."*

> *"For institutional allocators, the question is not whether DeFi yields are attractive. The
> question is whether there is a **risk framework you can document and defend.**"*

**This is a real argument and it deserves a real answer, not a dismissal.** An allocator has to
justify a decision to an investment committee. Five independent axes and a `NOT_OBSERVABLE`
do not fit in a committee memo; `A+ to D` does. Refusing to be comparable has a cost, and
Credora is charging for exactly that cost.

**The fork, stated honestly:**

| | Credora | Plumb |
|---|---|---|
| Methodology | open | open |
| Algorithm | **proprietary** | open |
| Output | **one comparable grade** | multi-outcome, no composite |
| Reproducible by a stranger | **no** | yes |
| Fits in a committee memo | **yes** | no |

So it is *comparable but not reproducible* versus *reproducible but not comparable*. Each has
given up the other.

**The resolution is a ladder, and this is what elevates plan item 2.4.** L2BEAT's Stages are
**comparable without being a score** — "Stage 1" travels in a memo exactly as well as "B+",
while every requirement behind it stays a binary question a stranger can check. A ladder is
the only structure found in this research that satisfies both sides.

That reframes item 2.4 from a nice-to-have into **the answer to the only serious objection to
our position.** It moves to Tier 1.

---

## 8. OpenZeppelin Defender — a demonstrated failure of the obvious revenue model

The natural business here looks like hosted monitoring sold to protocols. It has a large
counter-example:

> *"New sign-ups were disabled on June 30, 2025. Until the final shutdown on July 1, 2026,
> Defender will remain fully operational while we focus on the **open source versions** of
> tools like Relayers and Monitor."*

OpenZeppelin is the most trusted brand in smart-contract security, with the best possible
distribution into exactly this buyer. **They could not make hosted monitoring work as a
product, and are retreating to open source.**

Read against our own open question — *"the buyer is unclear: venues, issuers, funds and
insurers are all candidates, none validated"* — this is evidence that **"sell monitoring to
protocols" is the validated-negative option.** It should be actively ruled out rather than
left on the list.

What it leaves standing:
- **Insurers and underwriters** — the only buyers who price this evidence *directly*, because
  a wrong assessment costs them a payout. Untested, and now the strongest remaining candidate.
- **The standard-setter position** — WPT and L2BEAT are both free and neither needs revenue to
  hold the category. Ownership first, monetisation later or never.

---

## 9. The Interop mechanism — how a suite becomes unavoidable

WPT alone would have been a library. **Interop** is what made vendors compete on it:

```
Interop 2025 dashboard:
  Interop 33 · Investigations 0
  Chrome Canary 91 · Edge Dev 88 · Firefox Nightly 52 · Safari TP 55
```

The mechanism, and every part is copyable:

1. **A live per-implementation scoreboard**, continuously updated, publicly visible
2. **Annually chosen focus areas** — a narrow set, not everything, so movement is legible
3. **A public proposal process** — *"we couldn't include every suggestion made this year"*
4. **A separate "areas for investigation" bucket** — *"areas where we don't have enough
   information or tests to include as a focus area"*
5. **A downstream status others consume** — "Baseline Newly available"

Point 4 is the one to steal immediately. It is structurally identical to our
`NOT_OBSERVABLE`, but framed as **a roadmap item rather than a hole**. Same honesty, and it
reads as work-in-progress instead of failure — which is precisely the Sourcify naming problem,
already solved by someone else.


---

## 10. The ERC-3643 Association — the standard-setter seat is taken, the verifier seat is empty

This had to be checked before recommending anything built on ERC-3643. The association is
real and institutional:

- It owns the standard and promotes **T-REX** as the audited reference implementation
  ("Audited by Hacken")
- **19+ member organisations**, spanning *Financial Services*, *Tokenization Solutions*,
  *Global Law Firms*, *Integrators & Consultancy*, and a licensed digital-asset custodian
- A members portal and a separate **T-REX Network**

And the finding that matters:

> **Zero mentions of "conformance", "certification", "test suite" or "certify"** across the
> association homepage and its full members page.

**So the seats are split.** They hold the specification, the reference implementation and the
industry room. **Nobody holds verification of whether a deployed token actually implements
it** — and our own measurement is the evidence that the gap is not merely open but load-bearing:
**0 of 134 permissioned tokens conform, and 134/134 miss the two functions that define the
standard.**

This is precisely the W3C ↔ WPT split. WPT is not the HTML specification and never tried to
be; it is a separate institution that tests implementations of it, and it became more
authoritative about real-world behaviour than any vendor's own claims. A spec plus a reference
implementation plus a members association is exactly the configuration that produces
unverified adoption — everyone points at the standard, nobody checks.

**Strategic consequences:**

1. **The conformance suite is not a competing claim to theirs.** It is the missing complement,
   and it should be framed that way. An adversarial posture here would be both wrong and
   tactically stupid — they are the natural distribution channel.
2. **They are the ally, not the target.** W3C did not fight WPT; it adopted it. An association
   with 19 members including law firms has every incentive to want conformance measured, and
   no product of its own to defend against it.
3. **The opener writes itself, and it is not a pitch.** *"We built a test suite for your
   standard, published the vectors with the clause each derives from, ran it against 134
   deployed tokens, and none conform. Here is the suite; here are the results; here is the
   methodology. Do with it what you like."* That is a contribution, and it is checkable.
4. **It also de-risks the whole plan.** Items 2.1–2.3 (hosted runner, per-token pages, CI
   action) do not require the association's cooperation to be useful — but if it ever arrives,
   they carry the suite into 19 institutions at once.

**One caution.** Tokeny authors both T-REX and much of the association's material, and Tokeny
sells tokenization services. A conformance result that reflects badly on deployed T-REX
tokens touches a commercial interest. The mitigation is the one already in the code: publish
the vectors and the methodology, exclude anything that never claimed the standard, and let the
numbers be re-derived by anyone. **Being re-runnable is what makes an uncomfortable finding
survivable.**


---

## 11. Certora — why it survived where Defender died, and a gap it exposes in our own suite

Certora sells formal verification and is still selling it. Defender sold monitoring and is
shutting down. The difference is not quality; it is **when the buyer needs the answer.**

| | Defender (dying) | Certora (alive) |
|---|---|---|
| What it sells | continuous monitoring | a proof about a specific release |
| When the buyer needs it | always, i.e. never urgently | **at deployment, audit, or a listing** |
| Cost shape | ongoing subscription | per engagement, at the moment of need |
| Who authors the artifact | the vendor | **the buyer, in CVL** — so the buyer is invested |

**The lesson: assurance sells at a forcing moment, not as a subscription.** Deployment, audit,
listing, a filing deadline. A product with no forcing moment is a line item to cut. This is
the sharpest guidance in the whole research on the revenue question, and it reframes ours: the
forcing moment for compliance evidence is **the moment a supervisor asks**, or the moment an
issuer wants to list.

### The gap Certora exposed in our own work

Certora built **Gambit**, a mutation generator, for one reason:

> *"**Live mutants — those that pass all tests — are indications of potential shortcomings in
> the test suite**… The more mutants a test suite detects, or kills, the better the test suite."*

A specification that cannot fail is worthless, however clean its output. Applying that to our
own conformance suite found something:

```
vectors: 27   in-scope tokens observed: 134

OBSERVED FAILING on live data - demonstrably able to fail:
   134/134  IFACE-IDENTITY-REGISTRY      134/134  IFACE-ONCHAINID
   134/134  IFACE-COMPLIANCE             134/134  IFACE-VERSION
   134/134  IFACE-FROZEN-TOKENS          134/134  IFACE-IS-AGENT
    89/134  IFACE-PAUSED                  89/134  IFACE-IS-FROZEN
    73/134  IFACE-OWNER

NEVER OBSERVED FAILING: 18 of 27
```

**Only 9 of 27 vectors have ever fired on real data.** The other 18 split into three genuinely
different cases, and today the suite does not distinguish them:

1. **Universally satisfied** — the four ERC-20 getters. They returned a verdict 134 times, so
   they demonstrably work. Legitimate.
2. **Never executed at all** — every registry- and compliance-dependent vector
   (`IFACE-PRECHECK-*`, `IFACE-REGISTRY-*`, `WIRE-*`) was `NOT_OBSERVABLE` on **all 134**
   tokens, because `identityRegistry()` and `compliance()` are absent everywhere. These have
   never run on live data, so they have never been **proven able to fail** there.
3. **Behaviour vectors** — mostly unobservable for want of a funded holder, or not applicable.
   Same status.

They *are* exercised by the 27 unit tests against a scripted node — `unbound compliance fails
the wiring vector` is a real test. So the honest statement is: **9 of 27 vectors have fired on
live data; the remaining 18 are proven able to fail only against a mock.** That is a meaningful
difference, and the suite should say which is which rather than presenting 27 vectors as
equally load-bearing.

**The fix, and it is cheap.** A `--self-check` mode publishing each vector's own track record:
has it ever passed on live data, has it ever failed on live data. A vector with neither is a
candidate tautology and should be labelled one. This is THE RECORD's "V3 FALSIFIED" tier and
Gambit's principle turned on ourselves — and it is exactly the defect class we already caught
in our own `TransferDesk`. **A suite that has never been shown able to fail is
indistinguishable from one that cannot.**

---

## 12. Chainalysis and TRM — the only buyers with a *mandate*

These are the compliance-data incumbents with real, large revenue. What they sell is not a
measurement:

- **"Maintain regulatory compliance standards"** — the purchase is driven by an obligation, not
  a preference
- **Case management**: *"manage alerts in bulk and collaborate via case management… track
  statuses, conduct customer due diligence, and share insights"*
- Real-time alerting, and an API to drop into an existing pipeline
- TRM sells to *"investigators, compliance teams, regulators, and national security agencies"*
- TRM's moat is proprietary attribution — *"addresses with risk detected only through
  Signatures"*

**The structural insight: they sell a workflow with an audit trail, to a buyer who must file
something.** The measurement is an input; the product is the defensibility of the filing.

Set against our own open question, this is the clearest read available:

| Buyer | Has a mandate? | Verdict |
|---|---|---|
| Protocols buying monitoring | no | **ruled out** — Defender's shutdown |
| Institutions with filing obligations | **yes** | the only proven-revenue buyer in the category |
| Insurers / underwriters | partly — a wrong call costs a payout | plausible, untested |
| Issuers wanting to list | at a forcing moment | plausible, matches Certora's shape |

**What we lack for the mandate buyer:** alerts, case management, a status workflow, an API.
Those are the difference between evidence and something a compliance officer can file.

**What we should not copy:** proprietary attribution as a moat. TRM's `Signatures` is precisely
the "trust us" position our whole design rejects, and it is why their numbers cannot be
re-derived by a stranger.

---

## 13. Nexus Mutual and Hacken — two dead ends, recorded as such

**Nexus Mutual.** Both documentation URLs for the claims process returned 52 words — the public
pages are marketing, and the assessor's actual decision procedure is not published where I
could reach it. **So "would an underwriter pay for this evidence" remains unanswered, and I am
not going to infer it.** The honest next step is asking one, not reading more pages.

**Hacken's T-REX audit.** Worth stating plainly, because it may explain the entire ERC-3643
finding: the association advertises **"Audited by Hacken"** on the reference implementation. An
audit of a *reference implementation* says nothing about *deployed instances* of it. Those are
different objects, and conflating them is the most plausible reason nobody checked whether
deployed tokens conform — the audit badge answered a question nobody had asked precisely.

**This is a reusable distinction and it belongs in our vocabulary:** *audited* is a property of
source code at a version; *conformant* is a property of a deployed address right now. Our suite
measures the second, and should say so in exactly those words.

---

## What we already do that this category does *not*

Worth stating, because it is the actual moat and none of the above has it:

1. **Durable refusals.** Every product here records what happened. None records what was
   *prevented*. ACE's own docs concede it indexes only successful transactions.
2. **A coverage rule that withdraws a published claim.** `claim_supported` flipped to false
   on its own at 99.304%. L2BEAT qualifies numbers; it does not retract them automatically.
3. **Refusing to answer.** `depth` exits 5 and produces nothing on Monad. No product above
   declines to produce its headline metric on principle.
4. **A named non-claims section** in every surface. Sourcify and L2BEAT footnote limits; we
   lead with them.

---

## The plan, ordered by what compounds

### Tier 1 — start now, because delay is permanent loss

**1.0 The maturity ladder.** Promoted from Tier 2 after the Credora finding: it is the only
structure that is comparable *and* reproducible, and comparability is the single strongest
argument against our position. Stages with binary, publicly-checkable requirements — never a
score. Draft: **Stage 0** gate observable · **Stage 1** credential substance checked,
disclosure stated, no admin seizure · **Stage 2** refusals durable, exit proven, history
complete.

**1.1 The results archive (`wpt.fyi` for compliance).**
A scheduled run — conformance, probe, archaeology, heartbeat — writing a dated snapshot to an
append-only history, published. Today we have single snapshots. In ninety days we would have
the only time-series of compliance behaviour in this ecosystem, and nobody could reconstruct
it retroactively. **This is the single highest-value item in this document.**

**1.1b Vector self-check — publish each vector's own track record.** Found by turning
Certora's Gambit principle on ourselves (section 11): only **9 of 27** vectors have ever fired
on live data. Label every vector with whether it has ever passed and ever failed on real data,
and mark those with neither as candidate tautologies. A suite never shown able to fail is
indistinguishable from one that cannot — the same defect class we already caught in
`TransferDesk`. Cheap, and it protects the flagship asset.

**1.2 Wire the dead-man indexer to a scheduler.** It is worth exactly as many days as it has
run, and it is currently running zero.

### Tier 2 — the standard play (pure build, no dependency on anyone)

**2.1 A hosted runner.** `plumb.vercel.app/conform?token=0x…` — anyone checks any token from
a browser, no clone, no install. This is `wpt.live`.

**2.2 A per-token public page.** One URL per token showing its vectors, its verdicts, its
history, and an embeddable SVG badge. This is what makes an issuer link *to us*.

**2.3 A GitHub Action.** Three lines in an issuer's CI. This is how the suite gets adopted
rather than admired.

**2.5 A glossary,** linked inline from every verdict name. And **test the vocabulary** on
someone cold — Sourcify's renaming is the warning.

### Tier 3 — becoming un-removable

**3.1 A consultable interface.** `IRefusalOracle` that another contract can call *before*
acting, so someone's mint or transfer depends on our record. This is Chainlink's mechanism,
and it is the difference between publishing and being infrastructure.

**3.2 Record referencing.** Let a record cite a prior record UID, so a refusal carries its own
history. Cheap to add, and it turns four isolated facts into a graph.

**3.3 Schemas.** Let a third party define a record type and write to the ledger without
forking the contract. This is what turns one writer into many.

**3.4 A contribution path** for vectors and for the token universe, so coverage grows without
us.

### Deliberately not doing

- **A composite score.** L2BEAT's discipline is the lesson; a single number invites gaming
  and destroys the honesty rules that are our whole differentiator.
- **A rating.** NRSRO regulation attaches to creditworthiness opinions. Measurements, never
  grades.
- **More tools.** Ten already exceeds what the story needs. Items 1.1 and 3.1 are each worth
  more than an eleventh.
- **Hosted monitoring sold to protocols.** Ruled out on evidence, not taste: OpenZeppelin
  Defender is shutting that exact product down from the strongest possible position. If we
  ever charge, insurers are the candidate — they price this evidence directly.

---

## Coverage status

**Covered (13 sections):** L2BEAT · Web Platform Tests · Sourcify · EAS · Chainlink PoR ·
Forta / DefiLlama / Dune · Credora · OpenZeppelin Defender · Interop · ERC-3643 Association ·
Certora · Chainalysis / TRM · Nexus Mutual and Hacken.

That spans every distinct *shape* of product in this category: the scoreboard, the conformance
suite, the graded verifier, the attestation primitive, the consulted oracle, the
community-adapter aggregator, the rating agency, the failed subscription, the forcing-moment
prover, and the mandate-driven incumbent. Two opposing bets (Credora) and one demonstrated
commercial failure (Defender) are included deliberately, because a category map with only
winners in it teaches nothing about what to avoid.

**Answered, and unwelcome:** the obvious revenue model is a validated negative, and only 9 of
our 27 conformance vectors have ever fired on live data.

**Not answered, and not inferred:**

- **Would an underwriter pay for this?** Nexus Mutual's public docs do not contain the claims
  procedure. This needs a conversation, not another fetch.
- **Tokeny's commercial exposure** to a conformance result, given they author both T-REX and
  much of the association's material.

Both recorded as open rather than guessed at.
