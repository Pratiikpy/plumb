# Plumb

**A refusal that reverts leaves no evidence it happened.**

Plumb makes compliance decisions survive as records, then measures whether anyone
else's actually do — and publishes the answer.

Built for **Cleanverse Build: Trusted Assets** (Monad Foundation), **Track 1 — RWA**.

| | |
|---|---|
| Live | **https://plumb.vercel.app** |
| The Register | **https://plumb.vercel.app/register** |
| One-page summary | **https://plumb.vercel.app/register/summary** |
| History (the archive) | **https://plumb.vercel.app/register/history** |
| The ruler, graded | **https://plumb.vercel.app/register/vectors** |
| **Every flow, proven** | **https://plumb.vercel.app/proof** — screenshots of the product working end to end, with the transactions that back them. Replaces the video. |
| Proof deck | **https://plumb.vercel.app/proof-deck** |
| Methodology | **https://plumb.vercel.app/register/methodology** |
| Demo film | [`brand/demo/plumb-demo.mp4`](brand/demo/plumb-demo.mp4) — 95s, 12.7 MB, every scene asserts against the live site before it records |
| Slide deck | [`brand/plumb-deck.pdf`](brand/plumb-deck.pdf) — 13 slides, figures checked against `register.json` |
| QA report | [`qa/QA-REPORT.md`](qa/QA-REPORT.md) — findings by severity, and what was not tested |

---

## The problem, in one paragraph

Every compliance system on-chain can prove what it **permitted**. None can prove
what it **stopped**. A blocked transfer reverts, and a revert discards state, so
the refusal — the single event a regulator, an auditor or a counterparty most
needs — is the one event that leaves no trace. This is not inferred: Chainlink's
own ACE documentation concedes its compliance index covers *"only successful
transactions."*

## What this repository contains

```
contracts/          8 Solidity sources, deployed to Monad Testnet
  TransferDesk      records the decision, then acts — and does not revert
  RefusalLedger     the durable record; typed selectors, three kinds
  Eligibility       reads Cleanverse A-Pass identity (CVI) directly
  CvaDesk           gives Cleanverse's own registered A-Tokens (CVA) durable refusals
  PolicyGate        consults the rules engine; keeps NotRegistered first-class
  CompliantAsset    a reference permissioned asset, graded in our own table
  Disclosure        waterfall and price basis, on chain
  ICleanverse       the interfaces, as published

cleanverse/         the authenticated API client and the derived token universe
conformance/        the 27-vector ERC-3643 suite, its self-check and its red run
probe/              does a token's gate actually fire, or is it decorative
register/           The Register: build, render, audit records, snapshots, QA
archive/            the claim archive — what issuers said, when they said it
circularity/ depth/ exit/ heartbeat/ leakage/ sentinel/ archaeology/
                    one tool per question, each with its own tests
research/           the reading behind every design decision
brand/              the icon, the deck, and the checks that keep them honest
ui/                 the refusal-ledger reader and the proof deck
```

## Run it

No pip dependencies for anything that produces evidence.

```bash
./run.sh test                 # the gate: 329 unit tests, 143 acceptance checks,
                              # 102 Foundry tests (77 mock + 25 forked against
                              # live Cleanverse), visual QA over every page, and a
                              # 48-check judge walkthrough that drives the live
                              # product rather than checking that it renders
./run.sh register             # derive the universe, measure, assemble, render
./run.sh register-snapshot    # append one immutable, chain-anchored snapshot
./run.sh register-serve       # read it locally
```

Reproduce any single row on the site with the command printed on its own page —
with the real RPC, not a placeholder.

```bash
python cleanverse/universe.py           # derive the universe from Cleanverse's API
python conformance/sweep.py --chain monad
python register/snapshots.py verify     # re-hash every archived snapshot
python tools/repo_audit.py              # what this repo would publish, and whether
                                        # any of it should not be
```

The Register's visual QA needs `playwright`. Without it that one check reports a
**skipped gap, never a pass** — "we could not look" is the one thing this project
never grades.

## What it measured

**317 tokens across 6 EVM chains. 283 permissioned. 70 distinct
implementations behind them. 22 reached Stage 0. None reached Stage 1.**

Our own newly issued A-Token is one of them, graded by the same vectors — it is in
the table because the universe is derived from Cleanverse's API, not curated by us.

Chains: Monad Testnet (10143) · Base Sepolia (84532) · Ethereum Sepolia
(11155111) · Polygon Amoy (80002) · BNB Smart Chain Testnet (97) · HashKey Chain
Testnet (133). Solana is listed, counted and excluded with a stated reason — the
vector set is EVM calls, so running it there would measure our instrument rather
than those tokens.

## The rules this codebase enforces on itself

Every one of these is a failing test, not a paragraph of intent. Each was
deliberately broken to confirm its test fires: **28 mutations, 28 caught.**

- **A positive control gates every negative claim.** Nothing is called decorative
  until a transfer the same contract *does* allow has passed first.
- **Mechanical is not compliance.** Insufficient balance is its own kind and never
  inflates a refusal count.
- **Unknown blocks a stage exactly as a failure does**, and is reported
  separately, because they are different facts.
- **No stage is never Stage 0.** Stage 0 is an achievement; "we could not look" is
  no grade at all.
- **Grey never reads as red.** An unobserved control is not a failed one, and the
  palette enforces the distinction — checked mechanically, in both themes.
- **Networks are named from their chain id.** These are testnets and every page
  says so.
- **The ruler is graded before anything else.** 22 of 27 vectors proven able to
  both pass and fail under fault injection; the other 5 are labelled, never hidden.
- **Rows are not coverage.** One factory carries 81 tokens byte-for-byte, so every
  row names its implementation and proxies resolve to the logic they delegate to.
- **An unobservable row names its cause.** Three of the four causes are limits on
  our reach and one is about the token; a reader who cannot tell them apart will
  assume the worst of all of them.
- **The universe is derived, not curated.** A hand-written list cannot report what
  it omits — ours was missing 65 tokens and four whole chains until the API was
  asked.
- **An archive cannot be backfilled**, so it is append-only and content-addressed,
  and a correction is a new record rather than an edit.
- **Our own token is in the table**, under the same rules, graded by the same
  vectors.
- **A test that cannot fail is a defect, and two files of ours could not.** One fork
  suite returned early off-fork and forge recorded 11 **passes** for tests that
  executed nothing; the other skipped in `setUp`, so a whole file of live-state
  assertions never ran. Both now skip visibly and both run forked in the gate, where a
  skip fails the build. Running them found five real breakages, including a live
  credential edited on chain since it was written.
- **Rendering is not working, and we proved that the hard way.** Visual QA passed
  every page while the flagship feature was broken for everyone but us: the index
  shipped an RPC default of `127.0.0.1:8546` and a ledger address that was never
  deployed, so a visitor's first click reached *their own* localhost, failed, and the
  table read "No decisions recorded." An unanswered question dressed as an answer —
  on the one project that exists to say those are different things. `qa/judge.py` now
  drives the live product as a judge does: it clicks, types, filters, sorts, toggles
  and reads back live chain state, and it refuses to count HTTP 200 or an unchanged
  result as a pass.
- **No published sentence may contain a control character.** `"\1"` in a non-raw Python
  string, meant as a backreference, inserted byte `0x01` and deleted two words from the
  README, the one-page summary and the live site. Every check passed, because every
  check read numbers and the numbers were still there. Checked now in two places, on
  tracked text and on the built page.

## What the Cleanverse API gives us

The full v5.6 reference is local (`Downloads/cleanverse.md`); read it rather than
guessing endpoint names. Against `/api/cooperate/` with the documented `api-id`
header, **43 of 43 documented endpoints answer** — 9 with data, 16 with a
validation error naming the missing field, 18 with 403 because they are writes
needing an Issue Member role. A hackathon key can read the compliance stack and
verify against it, but not mutate it.

Two calls matter here, and both are wired into `cleanverse/client.py`:

```bash
python cleanverse/client.py eligibility <atoken> <address>   # the CCP pre-check
```

`verify_apass` returns a discriminating verdict — 2 no A-Pass, 3 A-Pass expired
or frozen, 4 allowed — and code 3 is the Stage 1 substance case answered by the
issuer's own gate. `validator/is_register` confirms our `TransferDesk` is not a
registered validator pool.

**A correction we had to make about that.** This README previously concluded the CVA
write path was "closed by a role we were not granted". That was wrong, and the error
was ours: 21 cooperate endpoints require the request body to be AES-encrypted and sent
as `{"data": "<base64>"}`, and we were posting plain JSON to them. The 403s and 500s
that produced were never evidence about our permissions. With the documented envelope,
`GET /atoken/list_my_atokens` returns **251 A-Token applications — 178 ISSUED, 60
ISSUE_FAILED, 9 FROZEN, 4 PENDING** across Monad (127), Base (116), Ethereum (7) and
Arbitrum (1). `LAUNCH`, `LAUNCH_WRAPPED` and `REGISTER_ATOKEN` all work under these
credentials. The write surface was open the whole time. See `cleanverse/crypto.py`.

We first published "241 applications, 247 ISSUED", which cannot be true — 247 is
larger than 241. The list endpoint takes `page` and `page_size` as **query-string**
parameters on a GET, and we were sending `pageSize` inside the encrypted body, so
paging was ignored and one page of 20 was counted repeatedly. Third time a malformed
request of ours became a published number; the enumeration now walks every page and
the counts above are the whole set.

An earlier version of our research claimed only 2 endpoints were reachable. That
was wrong — guessed names, wrong base path — and the retraction is recorded in
`research/14-sandbox-access/`.

## Where it falls short

Stated here as plainly as on the site.

- **No token reaches Stage 1.** Credential *substance* — KYC hash, expiry,
  jurisdiction — needs an identity registry, and no deployed token exposes one.
  That rung is honestly empty rather than quietly skipped.
- **No refusal ledger is wired in the wild.** The Refusals column is empty for
  every token but ours, and says so.
- **235 of 259 tokens could not be observed — and the table says which kind.**
  159 because the token has no supply, so nothing exists to move; 63 where actors
  existed and the gate still produced no verdict; 13 because no credentialed
  holder is known to us. Only the middle group is a statement about the token.
- **240 rows were measured with a fabricated balance, and every one says so.**
  On a local fork a *balance* is fabricated for an address that already holds a
  real A-Pass, so an otherwise undrivable gate can be driven. The credential is
  never fabricated, the fork is reverted afterwards, and the row is flagged — a
  reader who distrusts the method can discard exactly those rows.
- **CVA is done, not described.** We issued a real Cleanverse A-Token —
  `0xf885f753175D1f9C6e7A7e1C39336A80D4dbE29B` on Base Sepolia, `PVRWB`, rule
  `min_tier: 10`, admin held by a freshly generated wallet — and verified every step:
  the contract answers on chain, the rule reads back from Cleanverse's own API, and
  their CCP engine returns 4 for a credentialed address and 2 for an uncredentialed
  one. Monad failed three times for a reason that is theirs, not ours: the issuer
  sends exactly 300,000 gas where `eth_estimateGas` says 506,422, and the identical
  calldata succeeds at 600,000. Two other teams' tokens failed the same way.
- **Two on-chain CVA facts hold; the conclusion we drew from them did not.**
  `Policy.canTransfer` really does return `TokenNotRegistered()` for a third-party
  token, and a contract holding no A-Pass really is refused with `NoAPass(address)`.
  Both are re-runnable. But we went on to claim CVA was therefore unreachable, and
  that was false — it is reachable through the encrypted cooperate API, which we had
  never called correctly. `CvaDesk` targeting Cleanverse's own registered A-Tokens is
  still a working design; it was just never the only one available.
- **Everything is testnet.** Nothing here is a claim about a mainnet deployment.

## Credits

- **ERC-3643 (T-REX)** — the transfer-control standard the vector set derives
  from. Every vector cites its clause.
- **L2BEAT Stages** — the model for a ladder that is comparable without asking a
  reader to trust a number. Their framing is the reason this is a ladder.
- **Cleanverse** — CVI (A-Pass), CVA (A-Token) and the compliance validator, which
  this project reads directly rather than mocking.
- **Chainlink ACE documentation** — for stating plainly that it indexes only
  successful transactions, which is the sentence this whole project answers.

## Secrets

`.secrets/` holds the deployer key and the Cleanverse sandbox credentials and is
gitignored from the first commit. Nothing in this repository contains a
credential; `python tools/repo_audit.py` proves it, and exits non-zero if that
ever stops being true.

---

Prateek — author and developer.
