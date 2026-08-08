# Design — Exit Reality

Surface #2 from `SPEC.md`. The question no product in this category answers:
**"If I buy this, can I get my money out — how much, how fast, at what price, and prove it."**

---

## 1. Why this is the right question

The #1 objection across 120 Reddit threads read in full — *"do I actually own anything?"* — was
**never once closed by a defender**. Its concrete form is *can I get my money out*.

The industry has been conflating two different things for eight years. Propellr's CEO, on the
2018 wave that died:

> **"What they were claiming as liquidity, is really market access."**

That is the entire product thesis in one sentence. Everyone shows market access. Nobody
measures exit.

**The evidence that exit is the real failure point:**
- **$4.6bn trapped in Q1 2026**, ~$13bn requested across a dozen-plus funds
- **BCRED gated for the first time**; Apollo paid **5% against 16.8% requested**; **SREIT
  suspended outright**
- Where a real secondary bid appeared it cleared at **22–25% discounts** and drew **under 1%**
  of holders (Blue Owl)
- **PeerStreet**: "direct interest" notes reclassified **secured → unsecured**; investors bore
  **~9.5% of principal in bankruptcy costs before any credit loss**; one class projected 0–90%
- Lofty first-person reports: 6–11% realised, squatters, missing K-1s, **no exit liquidity** —
  *"everything blockchain about this is decorative"*
- Sternlicht, on the gating: *"the issue we are addressing is not the real estate."*

---

## 2. The core insight — exit is a chain, and it breaks at the weakest link

Not one number. Eight, and the worst one governs:

| # | Link | Question |
|---|---|---|
| 1 | **Bid exists** | Is there anything on the other side right now? |
| 2 | **Price** | At what discount to NAV / reference? |
| 3 | **Size** | At *your* position size, not at $1 |
| 4 | **Speed** | Time-to-fill, from actual history |
| 5 | **Eligibility** | **Are you legally permitted to sell to that buyer?** |
| 6 | **Redemption** | Issuer channel — terms, notice, gates, queue, honour rate |
| 7 | **Failure path** | Where you sit in the waterfall if the issuer fails |
| 8 | **Precedent** | Has *anyone* actually exited this asset, ever? |

Every existing product reports a version of #1 and stops.

---

## 3. The flagship metric — Reachable Depth

**Reachable Depth** = the subset of visible bids a *specific holder* is actually permitted to
transfer to.

A bid you are not allowed to sell to is not a bid. On a gated asset, headline depth and
reachable depth can differ by an order of magnitude — and **nobody computes this today.**

It is computable, free, on-chain, with no credentials:
- `Policy.canTransfer(token, holder, bidder, size)` → eligibility, exact, reverts with a typed
  error naming the failure
- `APass.getAPassData(address)` → tier, subTier, group, subGroup, expiry, status for both sides
- A-Pass tokenId is `uint256(uint160(holder))`, so any counterparty is checkable directly

**This is why the metric is defensible.** Computing it requires on-chain consultable identity,
which exists on only **2 of 20 ecosystems surveyed** (Provenance, XRPL) plus Cleanverse's
undocumented free path. Most competitors structurally cannot produce this number.

---

## 4. The centrepiece — we run the trade

Do not show a depth chart and ask the user to trust it. **Simulate the actual exit and report
what happened.**

Using `eth_call` static simulation against live state, for a given holder and size:
1. Build the real exit path (venue route, or redemption call)
2. Simulate it
3. Report the **actual** outcome — fill price, slippage, or the **revert reason**

> *"We attempted to sell your position. 62% filled at −4.1%. The remaining 38% reverted:
> `NoAPass` — no eligible counterparty."*

Free, undeniable, and it converts an abstraction into an observation. Nobody can argue with a
simulation they can re-run themselves.

---

## 5. The output — an Exit Profile

Per asset, optionally parameterised by holder and size:

- **Reachable depth curve** — sellable size vs discount, eligibility-filtered
- **Simulated exit** — the run above, with revert reasons surfaced verbatim
- **Realised exit history** — actual fills from transfer events: sizes, discounts, time-to-fill.
  *Realised, never quoted.*
- **Redemption channel** — terms, notice period, gates in force, queue depth, **historical
  honour rate**
- **Failure path** — waterfall position, secured/unsecured status, precedent from comparable
  insolvencies
- **Verdict** — time-to-exit at ≤X% discount, **or the words "no evidenced exit"**

**The most valuable output is the negative one.** For most assets the honest answer is *nobody
has ever exited this*. Say it plainly, in the primary position, not in a footnote.

---

## 6. Data sources — all free, none requiring permission

| Input | Source |
|---|---|
| Order books / pools | on-chain venue state (Kuru, Monday Trade, Uniswap, etc.) |
| Realised fills | transfer + swap events |
| Eligibility | `Policy.canTransfer`, `getAPassData`, ERC-3643 registries |
| Reference price / NAV | Chainlink NAVLink + PoR feeds (Monad has 3 NAV, 2 PoR live) |
| Redemption terms | issuer documentation, scraped |
| Waterfall position | offering documents, SEC EDGAR |
| Simulation | `eth_call` against live state |

Indexing caveat: **Monad's public RPC caps `eth_getLogs` at 100 blocks** and retains ~3.3h of
state. Use a dedicated indexer or the Execution Events SDK — the public endpoint cannot
backfill.

---

## 7. What makes it hard to beat

1. **A new metric becomes vocabulary.** Whoever defines "reachable depth" defines how the
   category talks about liquidity — the way TVL and APY were defined once and never re-won.
2. **It needs infrastructure others lack.** Eligibility-adjusted depth requires on-chain
   consultable identity. Two of twenty chains have it.
3. **Realised beats quoted, permanently.** You cannot fake a fill history. Every competitor
   showing quoted depth is showing something weaker, and the comparison is legible to anyone.
4. **Negative results compound.** *"No one has ever exited this asset"* gets stronger every day
   it stays true, and cannot be disputed without producing a fill — which would be the point.
5. **Simulation is self-verifying.** Publish the call; anyone can re-run it. That is a different
   kind of trust from a score nobody can audit.
6. **It answers the unanswered question.** Eight years, two waves, still open.
7. **Open methodology.** Publish the computation. Trusted-because-checkable beats
   trusted-because-branded, and it is the only credible posture in a category where the data
   source itself carries a $379B error.

---

## 8. Force multipliers

- **Continuous monitoring, not a snapshot.** Exit conditions degrade before they fail —
  redemption requests spiked *before* BCRED gated. Watch the leading indicators and alert.
- **Pre-purchase, not post.** The buying moment is when this matters. Must work for assets the
  user does not yet hold.
- **Whole-position, never unit.** Everyone quotes $1 of slippage. Quote *their* size.
- **Cross-asset comparison.** "This asset's exit is worse than 91% of comparable assets."
- **Issuer-facing mirror.** Let honest issuers prove their exit is real. Currently they have no
  way to distinguish themselves from RealT.

---

## 9. Backtest gate — hold shipping behind this

The model must, from data available **at the time and without hindsight**, have flagged
deteriorating exit for:

- **BCRED** before its first gate
- **SREIT** before suspension
- **Apollo** before it paid 5% against 16.8% requested
- **Blue Owl** before the 22–25% discount print
- **Lofty** and **RealT**, where holders reported no exit long before the collapse

If it cannot reproduce known gates, it will not predict unknown ones — and every claim rests on
that.

---

## 10. Legal design constraints

- **Not a credit rating.** NRSRO regulation attaches to creditworthiness opinions. Publish
  measured liquidity facts and a decomposed profile — never an opaque grade implying credit
  quality.
- **Not investment advice.** Report observations, not recommendations.
- **Facts, not conclusions, on-chain.** *"0 fills in 180 days"* — never *"this is a trap."*

---

## 11. Open questions

- [ ] Revenue. Buyers want this at the moment of purchase and won't subscribe for one lookup.
      Candidates: venues (embed it), issuers (prove exit is real), funds and allocators, insurers.
      None validated.
- [ ] Redemption terms are unstructured prose across every issuer. Extraction quality is the
      main engineering risk in link #6.
- [ ] Waterfall position needs legal-document reading, which is the slowest and least
      automatable input.
