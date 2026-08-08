# RWA incumbents already live on Monad

Collected on the main thread, 2026-08-05, by using the products directly and reading the
contracts on Monad **mainnet** (`https://rpc.monad.xyz`).

> **This file corrects `07-monad/monad-capability-reference.md`.** That document concluded
> Monad has "no tokenised equities". That is wrong — there is a live tokenized-equity market
> on Monad mainnet with a real order book, real supply, and an institutional issuer behind it.

---

## Monday Trade — the trading venue

`https://app.monday.trade/#/rwa` · docs at `https://docs.monday.trade/`

A full trading application on Monad, not a demo. Product surface observed directly:

- **RWA** (tokenized equities), **Spot**, **Perp**, **Portfolio**, **Points**, **Campaign**, **Bridge**
- Per-asset view with candle/line charts, 1D–1Y ranges, and an **ADJ / RAW** toggle
  (adjusted vs raw pricing — a detail only someone who understands corporate actions builds)
- **Market and Limit** order types, Buy/Sell, percentage-of-balance sizing
- Tabs: Info · Holding · Open Orders · History · **Corporate Action**
- **Market-hours enforcement** with a live "Market Opening Countdown" — the market is closed
  outside NASDAQ hours, and the UI states limit orders may be submitted but execution is not
  guaranteed
- Settlement asset is **mUSD**; wallet balance is shown in USDC
- `Authorize` / `Withdraw` controls separate from trading

**The `Corporate Action` tab is the notable one.** Dividends, splits and other corporate
actions are exactly the lifecycle problem most RWA projects ignore, and this venue has a
first-class surface for it.

Example asset page (aAAPL) shows: supported chain, token name, contract address linked to
monadvision, reference asset (`NASDAQ: AAPL`), issuer, shares-per-token ratio
(`1 aAAPL = 1 AAPL`) linked directly to the issuer's proof-of-reserves, plus 24h underlying
OHLC and the underlying's total market cap ($4.54T for Apple).

That is a materially better trust presentation than most of the RWA category.

---

## Anchored Finance — the issuer

`https://anchored.finance/` · docs `https://docs.anchored.finance/` · app `https://app.anchored.finance/`

Self-description: **"Digital Operating Layer for Global Capital Markets"** —
*"Programmable capital markets infrastructure connecting assets, liquidity, compliance,
distribution, and settlement across markets."*

**Live metrics from their own site (2026-08-05; second figure appears to be a prior period):**

| Metric | Current | Prior |
|---|---|---|
| Tokenized assets | **68** | 61 |
| Total issuance | **$41,193,678** | $37,074,310 |
| DeFi active TVL | **$1,133,922** | $1,020,529 |
| Trading volume | **$81,620,403** | $73,458,362 |
| Reserve ratio | **100%** | 90% |

Note the reserve ratio moved from 90% to 100% — worth understanding what a 90% reserve ratio
meant for holders during that period.

> ### CORRECTION — $41.2M is cumulative, not outstanding
>
> The UI/UX teardown read Anchored's own Proof-of-Reserves page. **Live circulating value is
> $1,040,326 across 68 assets — roughly $15K per asset.** The $41,193,678 headline is
> cumulative issuance, and the two are 40× apart. An earlier version of this file quoted the
> headline as though it were live AUM; that was wrong.
>
> For scale: **xStocks is at $592M AUM across 640 assets — roughly 570× larger.**
>
> Three further defects found in Anchored's own materials:
> - **The docs are a find-and-replace of Ondo's** — slugs still read
>   `#what-is-ondo-global-markets`.
> - The FAQ page is unedited GitBook boilerplate, typo included:
>   *"Try searching for 'Stepper', for exampe"*.
> - Two live pages state the investment minimum as **$100,000** and **USD 90** respectively.
>
> So the tokenized-equity venue on Monad is ~$1M of real circulating value, run on
> documentation lightly copied from a competitor.

### The compliance gate is one-sided — the sharpest finding in the teardown

- **Anchored (issuance)**: prohibits **22 jurisdictions including the entire US and Canada**,
  requires KYC/KYB with human review, professional-investor proof, and on one page a $100,000
  minimum.
- **Monday Trade (secondary trading of those exact tokens)**: asks for **nothing**. No country
  selection, no attestation, no modal. The entire eligibility surface is one line of 10px grey
  text — containing a typo, *"Private Policy"*.

Compliance is enforced at primary issuance and evaporates at the secondary venue. Of 21
products torn down, **Centrifuge is the only one that draws this two-tier structure
explicitly**, showing a 500K KYC'd fund share beside a 1K permissionless deRWA note on the
same page.

**Three product lines:**
1. **Tokenized Public Stocks** — "institutional-grade infrastructure for compliant issuance
   and secondary liquidity of public market assets"
2. **Tokenized Funds** — fund products normally limited to private banking channels
3. **IPO Access** — *"compliant, tokenized participation in the world's most anticipated
   public offerings, from allocation to listing and beyond"*

IPO Access is the genuinely differentiated one. Nobody else found so far offers tokenized IPO
allocation.

Technical claims: account abstraction for "Web2-like interfaces", **sub-100ms latency**, and a
public **[proof-of-reserves](https://anchored.finance/#/proof-of-reserves)** page.

Deployment is **multi-chain** — their app routes default to `/stocks/ethereum`,
`/funds/ethereum`, `/ipo/ethereum`, while Monday Trade serves the Monad deployment.

---

## aAAPL on Monad mainnet — chain-verified

```
0x17683e492d0c8910f7c0157d04af31cb7a23ad71   (rpc.monad.xyz)

name()        -> "Apple aStock"
symbol()      -> "aAAPL"
decimals()    -> 18
totalSupply() -> 42716349481000000000  = 42.716 aAAPL
```

42.7 tokenized Apple shares outstanding (~$13.2k at $309/share). Small, but real and on
mainnet — and one asset out of Anchored's 68.

**It is also not ERC-3643:**
```
supportsInterface(0xb897f8a2)  IERC3643 -> false
identityRegistry() / compliance()       -> revert
```

This is the second independent RWA issuer found using a **proprietary permissioned-token
design rather than ERC-3643**, despite ERC-3643 being free and carrying $32B. Worth
investigating as a pattern rather than treating Cleanverse's choice as unusual: the free
standard dominates by value, but new issuers keep building bespoke.

---

## Naming collision worth flagging

Anchored Finance uses an **`a` prefix** for its tokens (`aAAPL`, "Apple aStock"). Cleanverse
uses the **same convention** for A-Tokens (`aUSDC`, "Access USDC"). Both are live on Monad.
Two different issuers, same prefix, same chain — a real source of user and integrator
confusion, and worth knowing before adopting the convention ourselves.

---

## Anchored's stated business model — it is the same B2B2C infrastructure play

From `https://docs.anchored.finance/` (last updated ~May 2026):

> **"The Global Digital Operating System for Real-World Assets."**
>
> "Anchored Finance provides institutional-grade infrastructure for the compliant issuance,
> redemption and distribution of tokenized stocks and fund products, **fully backed 1:1 by
> underlying assets held in regulated custody**.
>
> Our platform is built for **distribution partners such as exchanges, neobanks, wallets, and
> DeFi protocols, who want to offer tokenized real-world assets to their users without
> building the underlying infrastructure, legal framework, or broker relationships from
> scratch**. It is equally built for professional investors who want direct, onchain access to
> U.S. equities and institutional fund strategies."

This is the "compliance and issuance infrastructure sold to distributors" model — the same
shape as the Cleanverse pitch — except Anchored already has the broker relationships, the
regulated custody, 68 live assets, $41M issuance, $81M cumulative volume, and a working venue
on the exact chain in question.

Their docs explicitly cover: issuance/redemption/settlement mechanics, **eligibility
requirements and jurisdictional restrictions**, trading hours, and proof of reserves. Those
first two are precisely the CVI/CVA problem surface — solved, shipped, and documented by an
incumbent on Monad.

**Read `docs.anchored.finance` eligibility and jurisdiction pages in full** — that is the
closest thing to a working reference implementation of compliant RWA distribution on Monad,
and it will show whether they use an on-chain gate or an off-chain one.

## Follow-ups

- [ ] Enumerate all 68 Anchored assets and which are on Monad vs Ethereum
- [ ] Read the proof-of-reserves page and establish who attests, how often, and to what standard
- [ ] Find Anchored Finance's funding, team and regulatory registrations
- [ ] Establish how Anchored handles eligibility/KYC — the site says "compliant issuance" but
      the mechanism is not visible from the public pages
- [ ] Read `docs.monday.trade` in full, especially the Corporate Action model
- [ ] Determine what `mUSD` is and who issues it
- [ ] Check real trading volume on the Monad deployment vs the Ethereum one
