# Plumb — end-to-end QA report

**Date:** 2026-08-09 · **Target:** https://plumb.vercel.app (production) ·
**Chains:** Monad Testnet 10143, Base Sepolia 84532
**Method:** `HUMAN_QA_AUTOMATION_GUIDE` — ACT → OBSERVE → AUDIT, source-of-truth
hierarchy, L0–L3 depth levels, judgment pass on every screen.

---

## 1. Top-line verdict

**Launch-ready for the declared scope: a public, read-only evidence site plus a
refusal ledger on Monad testnet, and a Cleanverse A-Token issued and minted on Base
Sepolia.** Every public page has been visited at two viewports and screenshotted,
every interactive control has been driven and its outcome asserted, and the money
path has been exercised with real transactions from three wallets.

Not signed off: anything implying mainnet, and the four items in §5.

## 2. Evidence table

| Surface | Depth | Status | Proof |
|---|---|---|---|
| Refusal-ledger reader (`/`) | L3 | GREEN | Loads 8 live decisions on arrival; `qa/shots/01-index-live-arrival.png` |
| Refusal recorded on chain | L3 | GREEN | `0x10bd1f68…4c8f80a9` status `0x1`, ledger record 5, selector `0x52464e01` |
| Multi-wallet desk calls | L3 | GREEN | 5 tx, 3 wallets, all `0x1` — `qa/end-to-end-transactions.md` |
| A-Token issued (CVA) | L3 | GREEN | `0xf885f753…4dbE29B` Base Sepolia, apply `ISSUED` |
| A-Token minted | L3 | GREEN | `0x78254411…f93d5138`, totalSupply `1000000`, holder credentialed |
| `MINTER_ROLE` granted | L3 | GREEN | `0x0098b1cb…140cb9d8`, `hasRole` → true |
| The Register (`/register/`) | L2 | GREEN | Filters 317→283→34, search 317→6, sort reorders + reverses, tooltip opens |
| 317 token evidence pages | L0+ | GREEN | All visited ×2 viewports, screenshotted, audited |
| 317 audit records | L1 | GREEN | All fetched, parsed, `findings_sha256` present |
| Summary / history / vectors / methodology | L0+ | GREEN | Visited, audited, screenshotted |
| Proof deck | L0+ | GREEN | Contrast fixed to AA in both themes |
| Keyboard-only operation | L2 | GREEN | Load reachable in 6 tabs, Enter fires it, focus ring visible |
| Offline degradation | L2 | GREEN | Reports a connection problem, never an empty ledger |
| Demo film | — | GREEN | 7 scenes, 95s, every scene asserts before it films; no blank stretch |

**Totals:** 329 unit tests · 143 acceptance checks · 102 Foundry tests (77 mock, 25
forked against live Cleanverse) · 56 judge checks · 648 page-viewport visits · 32
visual-QA screenshots. **Two BLOCKER, five HIGH and two MED found and fixed; four
items remain open and are listed below — none of them silently.**

## 3. Findings

### BLOCKER — fixed

**B1. The flagship feature was broken for every visitor but us.** `ui/index.html`
shipped with `rpc = http://127.0.0.1:8546` and a `RefusalLedger` address that was
never deployed. A visitor's first click reached *their own* localhost, failed, and the
table read "No decisions recorded" — an unanswered question presented as an answer, on
the one project whose thesis is that those differ. Every page returned 200 and visual
QA passed 32 screenshots throughout. *Fix:* public Monad RPC, the deployed ledger, and
auto-load on arrival.

### HIGH — fixed

**H1. Twenty-nine low-contrast text runs on the proof deck**, worst 2.43:1 against a
4.5 requirement — `#9CA3AF` on small labels and `#059669` on small green text. The
deck checker could not see them; it checks the slide deck, a different artifact.
*Fix:* `--fog-text` / `--cipher-text`, the AA-safe pair. Now 0 in both themes at both
widths.

**H2. "618 checks passing"** on the proof deck, when 618 counts check *executions* —
the forked run re-executes ten tests the local run skips and one runs in both.
`gate_totals.py` carried a comment warning that this exact phrasing would overstate,
and the page was doing it. *Fix:* relabelled to "check executions".

**H3. The demo film did not exist**, and the tool that builds it had six scenes, none
of which opened the product's own front page. *Fix:* scene 00 is the live ledger, and
it asserts a translated refusal is on screen before it records.

### HIGH — fixed (second pass)

**H4. The demo film held 3.5 seconds of pure white.** Playwright records from the
instant the context opens, so the scene that waits for a live chain read filmed the
wait. Nothing noticed: the file was the right length and the right size. *Fix:* every
scene's blank lead-in is now measured and trimmed at assembly, not just the one that
showed it. 95s film, no blank stretch anywhere — 5 isolated single frames remain, all
at scene cuts.

**H5. The gate prober had never been run on Base.** It supports six chains and had only
ever been pointed at Monad, so 181 Base A-Tokens were reported as gates we could not
observe when the truth was that we had never looked. *Fix:* run it — 3 ENFORCING, 115
no supply, 63 genuinely unobservable. One token earned Stage 0 as a result, 24 → 25.

### BLOCKER — fixed (third pass)

**B2. The totals recorder published fabricated numbers, and its first guard was
fake.** Two gate runs wrote `.gate.log` at once. `gate_totals.py` parsed the
interleaved result and recorded **63 unit tests across 2 suites** — against a real 329
across 12 — then stamped `all_suites_passed: true`, because the success banner was in
the tail. It did this three times as the file was re-parsed (290 → 345 → 406
executions). The live proof deck showed 626 only because it had been built earlier;
the next publish would have put a fabricated figure on a judge-facing page.

The first fix was itself wrong: it compared section headers against result counts, but
a truncated log shrinks both together and stays consistent, so the check passed on the
very log it was written to reject. *Real fix:* the gate prints a run id at the start
and again at the end, and a log without exactly one matching pair is refused. Each run
also writes its own `.gate-$$.log` so concurrent runs cannot corrupt one another.

Root cause was operator error — starting gate runs while others were still alive — but
a recorder that cannot tell a partial log from a complete one is a product defect, and
it is fixed as one.

### MED — fixed

**M1. Both connect fields were truncated** — `https://testnet-rpc.m` and
`0x85D4fb97f61756c1934`. The values a visitor needs in order to trust the page were
the values being clipped. *Fix:* fields flex with the row; the address drops to 11px
below 520px so all 42 characters fit.

**M2. Inline explorer links at 16px** on the proof deck. Not a violation — WCAG 2.5.8
exempts targets constrained by line-height — but padding was added for touch anyway.

### Open — not fixed

**O0. Our own A-Token reads "No stage" and we left it there.** It has real supply and a
credentialed holder, and the conformance sweep finds it with no fabricated balance — but
the gate prober's holder discovery did not pick up the fresh mint, so no gate verdict
exists. "We could not look" is never Stage 0, including for us. Editing our own row
would cost the table the only property that makes it worth reading.

**O1. Stage 1 is empty across the whole register, including our own token.** Credential
*substance* needs an identity registry and no deployed A-Token exposes one. Honest, and
stated on the page.

**O2. `CvaDesk` is not wired to our A-Token.** The A-Token is on Base Sepolia;
`CvaDesk` is deployed on Monad. Cross-chain wiring is not built.

**O3. No A-Token on Monad.** Three attempts, all `ISSUE_FAILED`, cause established as
Cleanverse's: their issuer sends exactly 300,000 gas where `eth_estimateGas` returns
506,422, and the identical calldata succeeds at 600,000. Two other teams' tokens failed
identically. Not ours to fix.

## 4. Harness bugs vs product flaws

Kept separate, because a broken test that gets reported as a product defect is a lie in
the other direction. **Four of the first eight failures were mine, not the product's:**

| Reported as | Actually |
|---|---|
| "Filters do not work" (317/317/317) | The test counted hidden rows. Filtering sets `display:none`. Product correct — 317/283/34. |
| "Tooltip does not open" | The test searched by class; the bubble is `#tip` with a `data-on` attribute. Product correct. |
| "Two undersized tap targets" | Inline links constrained by line-height, explicitly exempt under WCAG 2.5.8. Product correct. |
| "Refusals recorded as mechanical, expected compliance" | `TransferDesk._classify` does that deliberately: a sender with no tokens would fail whatever their credential said, so counting it as a gate refusal would manufacture a false claim. **The contract was more careful than the prediction.** |

## 5. Out of scope / not signed off

1. **Chromium only.** No Firefox, no Safari, no real device. Cross-browser is untested.
2. **No axe-core / Lighthouse run.** Contrast, focus order, tap targets and keyboard
   reachability were checked directly; the full a11y and performance audits were not.
3. **Mainnet.** Nothing here is a claim about a mainnet deployment.
4. **A compliance-refused `send()` from a wallet we control** is unreachable: it needs a
   sender holding the asset *and* lacking a valid credential, and the asset can only be
   issued to credentialed addresses. `attest()` is the honest route and ledger record 5
   is the evidence.

## 6. Reproduce

```bash
python qa/judge.py           # 56 checks, drives the live product
python qa/every_page.py      # 648 page-viewport visits, all 317 audit records
python qa/contact_sheet.py   # tile the screenshots so a human can review them
bash run.sh test             # the whole gate
```
