# How category scoreboards actually work — a UX and function teardown

Four products studied on screen, not from docs: **L2BEAT** (list + project page),
**rwa.xyz**, **DefiLlama**, plus **wpt.fyi** structurally. All observed 2026-08-06.

The goal is a design brief for **The Register** — the compliance scoreboard nobody has built.
Every pattern below is either *steal it*, *adapt it*, or *deliberately reject it*.

---

## 1. The single most important pattern: the two-line cell

Every serious scoreboard puts **the verdict and the qualifier that makes it honest in the same
cell**, stacked. They are never separated, so the verdict cannot be quoted without its caveat.

L2BEAT, Risk Analysis table:

```
STATE VALIDATION              EXIT WINDOW           PROPOSER FAILURE
Fraud proofs (1R, ZK)         Emergency: None       Self propose
5d challenge period           Regular: 10d          12h delay
```

DefiLlama does the same with identity:

```
Lido            Securitize
5 chains        13 chains
```

**Why it matters for us.** Our whole thesis is that a refusal is meaningless without its
reason. This is the display primitive for that:

```
OUTCOME          REASON
Refused          RFN:NoKycBehindIt
                 credential has no KYC behind it
```

**Steal it. This is the atom of the whole design.**

---

## 2. Colour is severity, and it is rationed

L2BEAT's risk table is almost entirely white-on-black. Colour appears **only** where something
is worse than default:

| Colour | Meaning | Frequency on screen |
|---|---|---|
| white / grey | normal, or a qualifier | ~85% of cells |
| **orange** | degraded — `Emergency: None`, `Regular: 10d` | occasional |
| **red** | bad — `Cannot withdraw`, `No mechanism`, `Security Council minority` | rare |
| red row tint + ⊗ icon | this project has an active warning | 1 row in 17 |

rwa.xyz and DefiLlama use only **green/red for deltas** and nothing else.

**This is exactly the `blank.` rule already in our design system** — cipher green reserved for
proof, redline for risk, everything else neutral. The scoreboards independently arrived at the
same discipline. **Steal it, and note our palette already complies.**

---

## 3. Segment the population with tabs, and show the count

L2BEAT: `Rollups 23` | `Validiums & Optimiums 7` | `Others 78`

Two things happen here:

1. **The count is in the tab.** You learn the shape of the population before reading a row.
2. **A paragraph under the active tab explains what that category means** — *"Rollups are L2s
   that periodically post state commitments to Ethereum…"*

**Adapt it.** Ours: `Permissioned 134` | `Plain ERC-20 (out of scope) 1` | `Unreachable 0`. The
out-of-scope tab is important — it makes our denominator rule visible instead of buried, and
it is the exact thing that stopped us inflating "0 of 134".

---

## 4. The signature visual: L2BEAT's risk rosette

On every project page, a five-segment wheel — DATA AVAILABILITY, EXIT WINDOW, PROPOSER FAILURE,
SEQUENCER FAILURE, STATE VALIDATION — each segment green or red.

It works because:

- **One glance gives the whole profile.** No reading required.
- It is **not a score.** Five segments stay five; they never sum.
- It is the same five axes as the table columns, so list and detail teach the same vocabulary.

**Adapt it.** Ours has natural axes and they are already implemented as separate tools:

```
        GATE FIRES
   EXIT           CONFORMANCE
        ROUTE     DISCLOSURE
```

Five segments: does the gate fire · does the token conform · can a holder exit · is there a
route around it · is disclosure stated. Green / red / **grey for not observable** — and grey
must be visually distinct from red, which is the failure mode Sourcify warned about.

---

## 5. The fact strip, and the badge

L2BEAT project header, before any prose:

```
Total Value Secured   Past day UOPS   Stage        Gas token
$42.74M ▼1.62%        0.12 ▼20.8%     [STAGE 0]    ETH

Type          Purpose      Chain ID
ZK Rollup     Universal    534352
```

`STAGE 0` is a **red pill badge** — the ladder verdict, rendered as the single most prominent
element on the page. That is how a ladder becomes portable: it is one token of text a person
can repeat.

**Steal it.** Our fact strip: `Stage` · `Conformance` · `Refusals recorded` · `Last observed`.
And the Stage badge is what an issuer will screenshot.

---

## 6. Depth is signalled by a numbered table of contents

The Scroll page has an **18-item numbered right rail**: Summary, Value Secured, Activity,
Onchain costs, Data posted, Liveness, Milestones & Incidents, Risk summary, Risk analysis,
Stage, Data availability, State derivation, State validation, Upgrades & Governance, Updates,
Operator, Withdrawals, **Permissions**, **Smart contracts**.

You believe the page before reading it, because the TOC proves the work exists.

Note the last two: **Permissions** and **Smart contracts** — who can do what, and at which
address. That is the actor mapping that makes their claims specific rather than vague.

**Steal both**: numbered rail, and a Permissions section per token naming the issuer and
exactly what it can do. Ours has a strong answer — *no pause, no freeze, no seizure, no
upgrade* — and nowhere currently states it per-token.

---

## 7. Table controls that appear in all three

| Control | L2BEAT | rwa.xyz | DefiLlama | Take |
|---|---|---|---|---|
| Rank `#` column | ✅ | ✅ | ✅ | yes |
| Sortable headers | ✅ | ✅ | ✅ | yes |
| Column chooser | ✅ `Columns` | — | ✅ `10 Columns` | yes |
| Filters with a count badge | ✅ `Filters ⓵` | — | ✅ | yes |
| Search | ✅ | ✅ CMD+K | ✅ | yes |
| CSV export | — | ✅ | ✅ `.csv` | **yes — citation depends on it** |
| Time-range toggle | — | ✅ | ✅ `1d 7d 1m` | yes, once we have history |
| Grouped column headers | — | — | ✅ TVL spans 4 | yes |
| ⓘ tooltip on every header | ✅ | ✅ | — | **yes — non-negotiable for us** |

The ⓘ on **every single column header** is L2BEAT's tell. Each of our verdict names needs one,
linked to the glossary, because our vocabulary is the thing most likely to be misread.

---

## 8. rwa.xyz — the KPI header, and the paywall in plain sight

```
Distributed Value   Represented Value   7D APY   Assets   Holders
$16.17B             $83.69M             3.43%    87       62,976
▲4.07% 30d          ▼8.32% 30d          ▲1.80%            ▲0.09%
```

Five numbers, each with ⓘ and a dated delta. This is the "at a glance" row, and it is the first
thing on the page.

Then the honest part about their business: several chart metrics and two table columns
(`30D%`, `Market Share`) carry a **padlock icon** — visible, unpressurised, and it tells you
exactly what the product is. Also in nav: **Media & Citations** — they track who cites them,
which is how you measure category ownership. And bottom-left: **"For Issuers and Tokenization
Platforms — Register Your Assets"**, the contribution path.

**Steal:** the KPI header, the dated deltas, the "who cites us" page, and a "submit your token"
path. **Reject:** the padlock. Our whole credibility is that anyone can re-derive any figure;
gating a column contradicts it.

---

## 9. DefiLlama — grouped headers and export

```
                    |          TVL                          |  Fees & Revenue
Name      Category  | TVL   1d Δ    7d Δ    1m Δ | Mkt Cap  | Fees 24h  Rev 24h
Lido      Liquid…   | $17.98b -0.26% +1.26% +9.16%| $243.9m  | $1.18m    $73,450
5 chains
```

Grouped headers let one table carry two dimensions without becoming unreadable. And `.csv` sits
in the toolbar — **DefiLlama became the citation source partly because the data leaves easily.**

Its left nav separates free from `PREMIUM` bluntly. Also worth noting: **RWA is already a
category there**, with Securitize at #7 and Ondo at #11 — so the RWA audience is already
reading a scoreboard daily. They just cannot see compliance on it.

---

## 10. What none of them do — and where we differ

| | Them | The Register |
|---|---|---|
| Unknown state | mostly absent; a blank cell | **first-class `NOT OBSERVABLE`, visually distinct from a failure** |
| Retracting a claim | none retracts automatically | **coverage below 100% withdraws the claim itself** |
| Refusing to answer | none | **`depth` exits 5 and prints nothing on Monad** |
| Self-listing | L2BEAT does not rank itself | **we appear in our own table, same rules** |
| What was *prevented* | nobody records it | **the whole point** |

Those five are the design's actual differentiators. They must be *visible in the UI*, not
buried in a methodology page — otherwise we look like a worse DefiLlama instead of a different
thing.

---

## The Register — design brief

**List page**

```
THE REGISTER · 134 permissioned tokens · Monad + Base · snapshot 2026-08-06

[ Permissioned 134 ] [ Out of scope 1 ] [ Unreachable 0 ]        [search] [columns] [.csv]

 #  TOKEN        STAGE   GATE          CONFORMANCE   EXIT         REFUSALS  LAST SEEN
 1  aUSDC        ⬤ 0     Enforcing     0 / 27        no redeem    —         2026-08-06
    Cleanverse           refuses no-A-Pass            FUNCTION_ABSENT
 2  CWUSD        ⬤ 0     Not observable  0 / 27      not observed —         2026-08-06
                         no funded holder
```

- two-line cells throughout
- grey `not observable` never coloured like a failure
- Stage badge is the leftmost verdict, because it is the portable one

**Token page** — fact strip · rosette · numbered rail: Stage · Gate · Conformance (27 vectors,
each with its clause) · Exit · Disclosure · Permissions · Refusal history · Methodology ·
Reproduce it.

**Every page** — ⓘ on every header into a glossary; a `.csv`; a "re-run this yourself" command;
a dated snapshot line; and **our own token in the table**.

**Build order:** two-line cell + verdict vocabulary → list page → Stage badge → token page →
rosette → history. The rosette is the memorable one but it is worthless before the ladder
exists, and the ladder is worthless before the ruler is fixed.
