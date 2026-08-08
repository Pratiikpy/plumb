# Cleanverse Build — application form, ready to paste

Registration closes **Aug 7, 23:59 UTC**. Upload `brand/icon-512.png`, deck is
`brand/plumb-deck.pdf` (0.12 MB, limit 10 MB).

> **This is a record of what was submitted on Aug 7, not a current description.**
> Its figures were true when it was written and several have since moved — the token
> universe, the implementation count, the test totals and the mutation count. It is
> left unedited on purpose, because the same rule the archive follows applies to our
> own documents: a correction is a new record, not a quiet rewrite of the old one.
> For current numbers read `SUBMISSION.md`, which is regenerated against the data
> and refuses to build if a figure drifts.

---

## Team / Project Icon
`brand/icon-512.png` — 512×512 PNG.

## Project Name
```
Plumb
```

## Team / Company
```
Plumb
```
*(If it wants a person rather than an entity, use `Prateek`.)*

## Contact Email
```
xprtqk@gmail.com
```

## Track
```
Track 01 — RWA
```

## Team Background

```
Prateek — solo builder, author and developer of the entire project.

I write the specs and the code. Plumb is 8 Solidity contracts deployed to Monad
Testnet, ten measurement tools, and a 161-page public register, all built and
tested by one person: 268 Python tests, 88 Foundry tests, and an automated
visual QA pass over every page in two themes and two widths.

The discipline I care about is falsifiability. Every honesty rule in this
codebase was deliberately broken to confirm its test fails — thirteen mutations,
thirteen caught. A test that cannot fail protects nothing, and neither does a
compliance check that has never been shown able to refuse anyone.

Prior work: five agent services listed and live on the OKX marketplace, each
built end to end and paid for on-chain by real users.
```

## Project Description

```
Every compliance system on-chain can prove what it permitted. None can prove
what it stopped.

A blocked transfer reverts, and the revert discards state — so the refusal, the
one event a regulator or auditor most needs, is the single event that leaves no
trace. This is not a gap we inferred. Chainlink's own ACE documentation concedes
its compliance index covers "only successful transactions."

Plumb fixes that and then measures who else has the same hole.

THE MECHANISM. Our TransferDesk records the decision and then acts, and it does
not revert on refusal — because a reverting refusal erases its own record. The
transfer does not happen; the fact that it was refused does, permanently, with
the rule named as a typed selector rather than a string. Insufficient balance is
recorded as "mechanical" and never inflates a compliance refusal count.

THE MEASUREMENT. Before claiming anything, we pointed the instrument at the
ecosystem. 157 tokens across Monad Testnet and Base Sepolia, measured against one
versioned 27-vector ERC-3643 suite, at one block, reproducibly by anyone. The
result is The Register (plumb.vercel.app/register): a public stage ladder, not a
score — L2BEAT's model, where every requirement stays a binary question a
stranger can re-check.

What it found: 134 permissioned tokens run on only 30 distinct implementations,
so a passing row is one contract observed repeatedly, not thirty findings. 13
tokens reach Stage 0. None reach Stage 1. Our own token is in the table under the
same rules.

WHY CLEANVERSE IS ESSENTIAL, NOT DECORATIVE. A refusal record is only worth
keeping if the decision behind it is authoritative. CVI supplies the credential —
Eligibility.sol reads A-Pass identity directly, so every refusal names the
credential that was missing. CVA supplies the asset — CvaDesk.sol routes
Cleanverse's own registered A-Tokens through the ledger so they gain durable
refusals without the asset changing. CCP supplies the rule — PolicyGate.sol
consults the engine and keeps NotRegistered and Unreachable as first-class
outcomes rather than silently folding them into "refused."

Plumb supplies the one thing the stack cannot produce on its own: proof to
someone who was not there that the rule was applied.

THE PART THAT CANNOT BE RECOMPUTED. Every measurement here is reproducible by
design, which means today's table is worth nothing a competitor could not rebuild
tomorrow. What cannot be rebuilt is yesterday — a gate that was enforcing before
an upgrade, a registry that quietly went to zero, an address whose implementation
was swapped. So each snapshot is stored whole, content-addressed, anchored to the
head block of every chain measured, in an append-only index. An archive cannot be
backfilled. Today is the earliest possible start date.

Live: plumb.vercel.app · Register: plumb.vercel.app/register
Deployed on Monad Testnet (10143): RefusalLedger 0x85d4fb97f61756c1934ce7c0d2a26b51fa7813a2,
TransferDesk 0x57fcf5ccfbe85846d74dddd7b4d84a07a2f359a7,
CompliantAsset 0x88cc48fd13cdd707cbed8c5d77c4ee2ea61340e5
```

## Cleanverse Integration Plan
*(marked optional — fill it, it maps straight to the 30-point criterion)*

```
DURING THE HACKATHON

1. Swap our fork-read CVI calls for the production API. Eligibility.sol already
   reads A-Pass identity on-chain; the API adds credential substance — KYC hash,
   expiry, jurisdiction — which is exactly the requirement our Stage 1 currently
   reports as unmeasurable because no deployed token exposes an identity
   registry. With sandbox access, Stage 1 stops being an empty rung.

2. Wire CVA properly. CvaDesk.sol is built and tested against Cleanverse's
   registered A-Tokens, but third-party wrapping is structurally closed, which we
   verified on-chain rather than assumed. With issuer-side API access we mint a
   real A-Token through the sandbox, route it through the desk, and produce the
   first durable refusal on a genuine CVA asset.

3. Attach Travel Rule data to refusal records, so a refusal and its
   originator/beneficiary information are one auditable object rather than two
   systems an auditor has to join by hand.

4. Publish CCP rule-engine decisions into The Register, so a reader can see not
   only that a transfer was refused but which rule in the Playground produced the
   decision.

AFTER THE HACKATHON

The Register widens to every chain Cleanverse operates on — Arbitrum, Base, BNB,
Ethereum, HashKey, Monad, Polygon. The tooling is already chain-agnostic; each
sweep records the RPC and chain id it read from, so adding a network is
configuration, not code.

Daily capture runs unattended and the history compounds permanently from the
first day, which makes Plumb the reference anyone checks before accepting a
permissioned asset — and makes every rule Cleanverse enforces provable to a
counterparty who was not there when it fired.

We would want to run this alongside the Cleanverse team rather than beside it:
the measurement is more useful to issuers if the stage requirements are ones
Cleanverse endorses.
```

## Business Plan / Deck
`brand/plumb-deck.pdf` — 12 slides, 0.12 MB.
