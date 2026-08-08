# RWA Product UI/UX Teardowns

Research-only. Every observation below comes from public pages and app front-ends, viewed live
on 2026-08-05. No account was created, no wallet connected, no KYC begun, no form submitted.
Where a flow gates behind sign-up or wallet connection, the teardown records exactly how far a
logged-out visitor gets and stops there.

Screenshots: `C:\Users\prate\cleanverse\research\10-uiux\screens\`
Raw page captures: `C:\Users\prate\cleanverse\research\_raw\uiux\`

Method: Chrome (logged-in profile, own tab) for the JS-heavy trading apps; Playwright for
repeatable desktop 1440x900 / mobile 390x844 captures; Jina Reader for docs and marketing text.
Screenshots were opened and judged as rendered pages, not read as HTML.

---

## 1. Monday Trade — `app.monday.trade/#/rwa`

The live RWA venue on Monad. Secondary market for Anchored Finance's tokenized equities.

### Landing / entry

There is no marketing landing page in front of the app. `app.monday.trade` drops you straight
into a trading terminal, and `#/rwa` auto-redirects to `#/rwa/aAAPL` — Apple is the default
asset. That is a real product decision: Monday Trade assumes you already know what you came for.
No headline promise, no "what is this", no proof section, no explanation that these are
tokenized US equities issued by a third party. A first-time visitor lands on a candlestick
chart of a stock they may not have expected to see on a Monad DEX.

Nav: `RWA` (flame icon) · `Spot` · `Perp` · `Portfolio` · `Points` · `Campaign` · `More`.
Right side: `Bridge`, `Connect Wallet`, a settings gear, a history/clock icon.
RWA is first in the nav and carries the "hot" flame — RWA is the headline product, not perps.

### App UI — asset page (`screens/monday-trade-rwa-aAAPL-desktop.jpg`)

Classic three-zone CEX layout: chart left/centre, order ticket right rail, tabbed data table
below the chart. Dark theme only, mint-green accent for buy, red for sell, purple for primary
actions. It reads as a competent Binance/Hyperliquid clone, which is both the strength and the
weakness — it is instantly legible to a crypto trader and completely alien to anyone who thinks
of AAPL as something they buy in a brokerage app.

Header strip above the chart packs seven numbers into one 60px band at ~10px type:
price + day change, **Overnight Price**, **Overnight** (a timestamp), Open, High, Low. Labels
are grey-on-near-black and genuinely hard to read. "Overnight $311.09 +0.55%" and
"Overnight 11:00:27 PM ET" are two different things sharing one word, adjacent, with no
separator — that is a real clarity failure, not nitpicking.

**Two different prices are shown simultaneously with no explanation.** The header says
`$309.38 +1.96%`. The chart's own readout says `$310.99` (later `$311.01`, `$311.06` — it ticks
live). The asset selector dropdown shows a third figure, `$311.07`. Nothing on the page tells
you which is the token's tradable price, which is the underlying NASDAQ last, and which is a
delayed close. For a product whose entire value proposition is "this token tracks that stock",
leaving the price relationship unexplained is the single worst UX decision on the page.

`ADJ` / `RAW` toggle sits next to the timeframe selector with no tooltip and no legend.
(Split/dividend-adjusted vs raw, presumably.) Two undefined three-letter codes in a control
group is jargon a retail user cannot resolve.

Order ticket (right rail): Buy/Sell segmented control, Market/Limit tabs, a Pay field denominated
in **mUSD**, percentage shortcuts (25/50/75/100%), Account Balance, Wallet Balance shown in
**USDC**, then a Receive field in aAAPL with the contract address inline and an explorer link.
So the ticket shows three currencies — mUSD, USDC, and the token — without ever defining mUSD.
Below: `Balance`, then a status callout, then Connect Wallet, then a Pending/History table with
two buttons labelled `Authorize` and `Withdraw` whose function is never stated.

The best single element on the whole page is the market-closed callout:

> Market Opening Countdown: 10:12:24.
> The market is currently closed. Limit orders may still be submitted, execution is not
> guaranteed and is subject to market conditions.

A live countdown plus a plain-language explanation of what you can and cannot do right now.
That is exactly the kind of honest state-communication most RWA products omit. It is the one
place Monday Trade explains a real-world constraint instead of hiding it.

### Asset data shown (Info tab)

Supported Chains (Monad) · Token Name (aAAPL) · Contract Address (truncated + copy) ·
Reference Asset (NASDAQ: AAPL) · **Issuer (Anchored Finance)** · Shares Per Token (1 aAAPL = 1 AAPL).
Then Statistics: underlying 24h OHLC and Total Market Cap ($4.54T — the market cap of Apple,
not of the token, unlabelled as such).

What is **not** on the asset page: yield, maturity, custodian name, reserve ratio, proof of
reserve, attestation, audit reference, legal documents, prospectus, redemption terms, fees,
risk disclosure, eligibility. The Issuer field links out to Anchored, and that link is the only
bridge to any of it. Everything a regulator or a serious allocator would look for lives on
another company's website, one click away, unlabelled.

The About blurb is a generic Apple Inc. company description truncated with "Show More" — the
kind of copy scraped from a market-data vendor. It tells you Apple makes AirPods. It does not
tell you what aAAPL is.

### Tabs under the chart

`Info` · `Holding` · `Open Orders` · `History` · `Corporate Action`.

`Corporate Action` is a genuinely good idea and the tab most RWA apps do not have — dividends,
splits, and the events that make tokenized equity different from a memecoin. Logged out it is an
empty table with column headers (Created Time, Type, Symbol, Total Quantity, Amount, Remarks)
and a "No Records / Connect Wallet >" empty state. There is no example row, no explanation of
what a corporate action is, and no link to policy. A feature that only exists as an empty grid
teaches nothing. (`screens/monday-trade-corporate-action-empty.jpg`)

### Asset selector (`screens/monday-trade-asset-selector-dropdown.jpg`)

Click the ticker to open a search panel: tabs `Favorite / All / Popular / New / Tech / AI / ETFs`,
columns Stock / Price / Day Change, star to favourite, plus a small chart-preview icon per row.
The categorisation is good — Tech / AI / ETFs is how a retail investor actually thinks, and it is
better than any "asset class" filter on the institutional platforms.

Execution is poor. The panel is ~270px wide inside a 1568px viewport, rows are ~29px with ~10px
type, the scrollbar is a 4px sliver, and the day-change column crams two values ("+1.71 / 0.55%")
into one cell. Roughly eight of ~35 assets are visible at a time. The panel also overlays the
chart it is meant to help you compare against.

### Onboarding / KYC — there is none

This is the headline compliance finding of the entire teardown.

`Connect Wallet` opens a right-side drawer (`screens/monday-trade-connect-wallet-drawer.jpg`):
Binance Wallet (with an "Install Now" chip), MetaMask (Installed), WalletConnect, Rabby, OKX,
Phantom (Installed), Backpack, HaHa Wallet, and — notably — **Email or social**. So the fiat-
native onboarding path exists: email login, embedded wallet, no seed phrase.

Above the list, in ~10px grey: *"By connecting a wallet, you agree to Monday Trade's Terms of
Service and Private Policy, and Protocol Disclaimer."* Two observations. First, "**Private
Policy**" is a typo for Privacy Policy, shipped on the primary conversion surface — a small
thing that reads as carelessness on a product asking for money. Second, that sentence is the
entire eligibility gate. No country selector, no attestation checkbox, no "I am not a U.S.
person" affirmation, no KYC, no accredited-investor question, no geo-block interstitial.

Anchored — the issuer of every asset on this venue — prohibits U.S. persons outright, prohibits
21 other jurisdictions, requires KYC or KYB with documentary proof of professional-investor
status, and sets a $100,000 minimum first mint. Monday Trade surfaces none of that. The primary
market is gated hard; the secondary market is gated by a hyperlink in 10px grey. That gap is the
most important structural fact in this research.

No geo-restriction modal appeared from an Indian IP. Anchored's own site *does* show one
(see below), so the block exists at the issuer and not at the venue.

### Portfolio (`screens/monday-trade-portfolio-empty-desktop.jpg`)

Four KPI tiles (Total Value, RWA Value, Spot Value, **Legacy Perp Margin**), an RWA Overview
card with Stock Token Value / mUSD / Volume (All time), a Portfolio PnL Curve with Net /
Unrealized / Realized PnL, then Holding / Open Orders / Corporate Action / History tabs.

Logged out every value is `--` and the PnL chart renders as an empty axis grid from 0 to 100
with no data — a chart that exists to show nothing. The content column is ~780px centred in a
1568px viewport, so roughly half the screen is empty black on both sides, and below the fold
there is ~400px of nothing. It reads as unfinished.

"Legacy Perp Margin" ships the word *legacy* into the user-facing KPI row. That is an internal
migration concept leaking into the product.

The connect-wallet drawer also got stuck half-rendered on the right edge during navigation —
a visible animation/state bug (captured in the same screenshot).

### Mobile (`screens/monday-trade-rwa-MOBILE-full.jpeg`, `...-MOBILE.jpeg`)

Mobile is genuinely better than desktop. The seven header numbers become a clean 2-column
label/value grid at readable sizes (Overnight Price, Overnight, Open, High, Low, 24H Volume).
Line/Candle toggle is a proper segmented control. A sticky full-width green **Buy** / red
**Sell** bar pins to the bottom. The hamburger collapses the nav and an `Assets` pill replaces
the ticker dropdown.

Problems: the chart's x-axis is entirely clipped — no dates are visible at all, so the 1M chart
has no time reference. The chart body is also cut off by the sticky Buy/Sell bar. And the header
still shows `$309.38` while the chart shows `$311.06`, so the two-price confusion is worse on a
small screen where they sit 200px apart.

On first mobile load a full-screen modal appeared:

> **Phantom Wallet is Ending Monad Support** — Effective August 12, Phantom will discontinue
> support for Monad and several other networks as it shifts toward first-party experiences.
> To continue using our platform without interruption, please connect with another supported wallet.

Well-written, honest, correctly placed. It also documents real ecosystem risk for anything built
on Monad. It is the only modal on the site and it is about a wallet deprecation — not about who
is allowed to trade.

### Verdict

**Good:** market-closed countdown with plain-language consequences; Corporate Action as a
first-class tab; Tech/AI/ETF categorisation; issuer named on the asset page; email/social login
alongside wallets; mobile layout materially better than desktop.

**Bad:** three unexplained prices for one asset; mUSD never defined; ADJ/RAW undefined;
`Authorize`/`Withdraw` unlabelled; "Legacy Perp Margin" in the KPI row; 10px grey type across
the whole header strip; asset selector too small to use; no landing page or explainer of any
kind; no eligibility surface whatsoever; "Private Policy" typo on the connect drawer; empty
PnL chart and half-empty portfolio page; mobile chart with no x-axis.

---

## 2. Anchored Finance — `anchored.finance` / `app.anchored.finance` / `docs.anchored.finance`

The issuer behind every asset on Monday Trade. Three surfaces with three different personalities:
a beautiful marketing site, a genuinely excellent proof-of-reserves page, and a thin, unfinished app.

### Landing page (`screens/anchored-landing-hero-desktop.jpeg`)

Headline: **"Building The Digital Operating Layer For Global Capital Markets"**, with
*Digital Operating Layer* in gold on a deep near-black green. Sub: *"Programmable capital markets
infrastructure connecting assets, liquidity, compliance, distribution, and settlement across markets."*
Single gold `Get Started` CTA. Background is a hand-drawn isometric line-art city in dark teal.

This is the best-looking page in the entire research set. Large Didone-style serif display type,
gold on dark green, generous whitespace, restrained motion (the headline letter-spaces in on load).
It looks like a private bank, not a DeFi protocol. Deliberately so.

Who it addresses: not the end user. Copy says *"built for distribution partners such as exchanges,
neobanks, wallets, and DeFi protocols"*. It is a B2B2C infrastructure pitch wearing a consumer skin.
That mismatch is why the app underneath feels thin — the app is a demo, the partners are the product.

Proof shown: five headline numbers on a white editorial band
(`screens/anchored-landing-stats-proof.jpeg`) —
**68 Tokenized Assets · $41,193,678 Total Issuance · $1,133,968 DeFi Active TVL ·
$81,620,403 Trading Volume · 100% Reserve Ratio**.

Every one of those numbers animates up from a lower value on scroll, and **not one of them is a
link**. "100% Reserve Ratio" sits there as static text while a live, per-asset, custodian-attested
proof-of-reserves page exists two clicks away. Failing to link the number to the proof is the
single biggest self-inflicted wound on this page.

The numbers also don't reconcile with the company's own PoR page. **Total In Circulation on the
PoR page is $1,040,326.03.** So "$41M Total Issuance" is cumulative lifetime minting, not assets
under management, and "$81M Trading Volume" is lifetime turnover. The live float is roughly one
million dollars across 68 assets — an average of about $15,000 per asset. Nothing on the landing
page distinguishes cumulative from current. A reader will take $41M as size.

Distribution proof is done well: a "Find Anchored Assets On" row naming **SynFutures** (Base),
**Monday Trade** (Monad) and **EXIO** ("Licensed Virtual Asset Service Provider in Hong Kong"),
each with a logo and a one-line qualifier. Naming a licensed VASP as a venue is a stronger trust
signal than any badge.

A persistent chat bubble labelled **"Toni"** with a human headshot sits bottom-right on every page.
At 1440px it physically overlaps content — it covers the aMETA and aCRCL cards on the PoR page.

### Geo-restriction

A modal exists in the page source:

> **Anchored products aren't available in your region** — The products and services on this website
> are not intended for individuals in jurisdictions from which access is restricted based on your IP
> address. Nothing on this website should be construed as an offer, solicitation, or invitation to
> engage in any investment, transaction, or service in your jurisdiction. **[I Understand]**

It is IP-triggered and did not fire on this session's connection, so the restriction is enforced
conditionally. Single "I Understand" button — no "leave" path, no country list shown, no way to
find out *why* you were blocked or which jurisdictions are affected without digging into the docs.

### Proof of Reserves — `anchored.finance/#/proof-of-reserves`

**This is the best trust surface found anywhere in this research, crypto or Web2.**
(`screens/anchored-proof-of-reserves.jpeg`, `...-FULL.jpeg`, `screens/anchored-por-asset-cards.jpeg`)

Structure, top to bottom:

1. Hero: illustrated vault, "Proof of Reserves", one-sentence plain-English claim
   (*"Every Anchored stock token is fully backed 1:1 by its corresponding equity, held by licensed
   custodians in bankruptcy-remote accounts"*), a green **"All reserves verified"** status pill, and
   **Last updated: Aug 5, 2026, 08:49:38** — a real timestamp, minutes old.
2. Three KPI cards: **Total In Circulation $1,040,326.03** / **Total In Custody $1,040,326.03** /
   **Reserve Ratio 100.00%**, each with a sub-label ("68 tokenized assets on-chain", "Held by
   licensed custodian", "Total reserves / total supply"). Showing both sides of the equation rather
   than just the ratio is the right call — the user can do the division themselves.
3. A single line naming names: **Custodian: Alpaca Securities LLC (SEC & FINRA regulated) ·
   Verified by: Accountable**. Two named third parties with their regulators, in plain text.
4. **Reserve Details** — a filterable grid of per-asset cards. Filters mirror the trading UI
   (Popular / New / Tech / AI / ETFs / All), plus a Sector dropdown and a search box. Each card
   shows: ticker + **full legal entity name** ("Alphabet Inc. Class A Common Stock",
   "Circle Internet Group, Inc."), a large `Ratio 100.00%`, three on-chain addresses (one per
   deployed chain, each with copy + explorer link), **In Circulation** vs **In Custody** as two
   separate rows in matching units, and Total Value in USD.
5. **How It Works** — four illustrated steps: Custody → Attestation → On-chain → Verify, each with
   two sentences of plain English.
6. **Verify Independently** — *"Don't trust, verify"* — two outbound cards: Accountable Proof of
   Reserve, and Custodian Information.
7. A real FAQ (five questions, all substantive): what 1:1 backed means, who holds the securities,
   how often reserves are verified, whether you can verify your own holdings, what Accountable is.
8. Contact Us / Read Documentation.

Why it works: it answers the four questions in order — *is it backed? by whom? how do you know?
how do I check myself?* — and every claim resolves to a name, a number, or a link. Compare with the
landing page's unlinked "100%".

Weaknesses, and they are real:

- **The dollar amounts destroy the illusion of scale.** Per-asset Total Value is $15,005 (aGOOGL),
  $14,000 (aAMZN), $13,498 (aAAPL), $13,363 (aMSFT), $12,720 (aAVGO), $12,482 (aNVDA),
  $10,429 (aMETA), $10,030 (aWMT). These are five-figure positions. The page is more transparent
  than the company would probably like.
- The three "Onchain Address" rows per card show the **same address three times** with three
  different chain icons and identical truncation (`0xbde6...1ad5`). It reads like a rendering bug
  even though it is correct (same address on multiple chains). No chain names, only 14px icons.
- The sticky nav bar overlays the KPI cards on scroll, clipping the dollar figures.
- The attestation is described as 15-minute-refresh but no attestation document, signature, or
  Merkle proof is downloadable from this page — only a link out to Accountable.
- No historical view. One current snapshot, no chart of the ratio over time, no incident log.

### The app (`app.anchored.finance`)

Light theme — the opposite of the dark marketing site and of Monday Trade. Nav:
`IPO Access` · `Tokenized Stocks` · `Tokenized Funds` · `Portfolio`, with `Sign In` / `Sign Up`
and a theme toggle. Account-based, not wallet-first. That is the right choice for the audience.

**Tokenized Stocks** (`screens/anchored-app-stocks-list.jpeg`) is a single Mint/Burn swap widget.
Pay (USDC) → Receive (aAAPL), 50%/Max shortcuts, contract addresses under each side, then a
**Mint Overview**: Reference Price $310.98, Estimated USD Equivalent Credit, Estimated Receive,
Mint Fee, Third Party Fee — all `--` until signed in. Below that, two disclosures that are
genuinely good:

> Outside of US trading hours. Market opens in 10:03:24
> Please be aware of the Extended Hours & Overnight Trading Risk Disclosure.

The risk disclosure links to `files.alpaca.markets/disclosures/library/ExtHrsOvernightRisk.pdf` —
Alpaca's own PDF, which both confirms the broker relationship and shows how thin the wrapper is.

One line is badly written: *"Authorize can be instant if authorize amount is under 2,022.44 USDC,
otherwise it will take about 15 minutes."* An arbitrary decimal threshold and an unexplained
15-minute delay, in a sentence with a grammar error, on the mint screen.

There is no asset **list** in the stocks product — you get one swap widget for whatever asset is
selected. There is no asset detail page: no NAV, no holdings breakdown, no fund documents, no
prospectus link, no per-asset reserve view (that exists only on the marketing site's PoR page).
The two halves of the company do not link to each other where it matters.

**IPO Access** (`screens/anchored-app-ipo-access.jpeg`) — *"IPO Access · Shares On-Chain"*,
sub-headline *"Just connect your wallet, subscribe with stablecoins, and…"*. Three cards:
**SpaceX Bid Pool** ($135, Trade Date 2026-06-12, status "Open"), **AI Access** (upcoming),
**Late-Stage Tech** (future). The SpaceX trade date is nearly two months in the past while the
badge still reads Open — stale data on the flagship offering.

**Tokenized Funds** (`screens/anchored-app-tokenized-funds.jpeg`) — *"Institutional Funds,
Now On-chain."* Three cards: **aDHF** Anchored Diversified Hedge Fund (Annualized Return **+9.72%**,
Min. Investment **$100,000**, Opens on **TBD**, badge **Closed**), a multi-strategy fund
(+11.87%, $50,000, TBD), and **aAIF** Anchored AI Strategies Fund (+24.36%, $50,000, TBD, Closed).

Every fund is Closed with an opening date of TBD. So the entire Funds product is a placeholder.
And a bare "+24.36% Annualized Return" is displayed on a hedge-fund card with no as-of date, no
period, no benchmark, no fee basis, no drawdown, no source, and no "past performance" disclaimer
anywhere near it. On the PoR page this company names its custodian and its auditor; on the funds
page it shows an unattributed hedge-fund return in green. That inconsistency is striking.

### Onboarding / KYC — the eligibility interstitial

Every app route is blocked by a modal before anything can be done. **IMPORTANT NOTICE — PLEASE READ
CAREFULLY BEFORE PROCEEDING**, four numbered sections in a scrollable inner box, and one button:
**I Understand**. There is no decline path and the button is active before you scroll.

Verbatim, section 2:

> **Eligible Investors & Product Restrictions** — Tokenized financial assets issued via the Anchored
> protocol are NOT offered to the general public. Access is strictly limited to "Qualified Investors"
> (as defined by applicable laws in the British Virgin Islands and other relevant jurisdictions).
> Every user must undergo mandatory Know Your Customer (KYC) and Anti-Money Laundering (AML)
> verification before interacting with the protocol.

Section 3 splits by jurisdiction: **United States** — not registered under the Securities Act of
1933, may not be offered or sold to U.S. Persons as defined in Regulation S, available only to
non-U.S. Persons in "Offshore Transactions". **Hong Kong** — restricted to "Professional Investors"
under the Securities and Futures Ordinance (Cap. 571). Section 4 lists risks (smart contract
vulnerabilities, market volatility, regulatory change) and points to Token Terms and a Risk
Disclosure Statement "available in the Anchored investor portal" — i.e. behind the login you cannot
reach without KYC. The risk document is gated behind the process it is supposed to inform.

I did not click *I Understand* — accepting a terms/consent gate is out of scope for this research.

The interstitial directly contradicts the page it covers. Behind it, the IPO hero reads *"Just
connect your wallet, subscribe with stablecoins"*. In front of it, the notice says access is
restricted to Qualified Investors with mandatory KYC/AML. Both sentences are on screen at once,
200px apart.

### Documented onboarding (docs, not observed)

`docs.anchored.finance/getting-started/how-to-onboard` documents six steps with screenshots:
1. Sign up with email + password. 2. Verify email. 3. Choose Individual (*"for professional
investors acting in their personal capacity"*) or Entity. 4. Entity accounts add legal name +
registered country. 5. Complete KYC (individual) or KYB (entity). 6. Compliance team reviews and
emails approval, then you can mint.

So the real gate is a **manual compliance review by a human team, with an email notification** —
not an automated check. There is no stated SLA anywhere.

### Eligibility documentation — the most detailed in the set

`docs.anchored.finance/getting-started/eligibility` is the clearest eligibility page found in this
entire research. It names **22 prohibited jurisdictions in a plain bulleted list**: Afghanistan,
Algeria, Belarus, **Canada**, China (excl. Hong Kong SAR), Cuba, DPRK, Eritrea, Iran, Libya,
Myanmar, **Morocco**, **Nepal**, Russia, Somalia, South Sudan, Sudan, Syria, sanctioned Ukrainian
regions (Crimea, DNR, LNR, Kherson, Zaporizhzhia, Sevastopol), **United States (all states,
territories, possessions and federal districts)**, Venezuela.

It then goes further than anyone else by explaining the *non-geographic* screens in the same plain
list: sanctions (OFAC, FATF, UN, EU, UK), politically exposed persons where risk cannot be
mitigated, high-risk/unlicensed industries, failed or insufficient KYC/KYB, and entities controlled
by prohibited persons — plus a 50%-beneficial-ownership look-through rule for entities. And it
gives a compliance email address.

Canada, Morocco and Nepal on a prohibited list alongside the obvious sanctions cases is unusual and
worth noting: this is a genuinely conservative posture, not a copy-paste OFAC list.

**Critically: none of this appears in the product.** The eligibility page is a docs page. The app
shows a one-paragraph "Qualified Investors" notice. Monday Trade, where the tokens actually trade,
shows nothing at all.

### Documentation quality — where it falls apart

The docs contain three defects that a serious counterparty would notice immediately.

1. **The FAQ page was never written.** `docs.anchored.finance/general/faqs` is unedited GitBook
   template boilerplate: *"GitBook has a powerful block-based editor…"*, *"Press `/` on your keyboard
   to open the insert block menu"*, *"Try searching for 'Stepper', for exampe"* — including the
   typo. It is linked from the sidebar and from `llms.txt`. Last updated 7 months ago.

2. **The docs are a find-and-replace of Ondo's docs.** The heading anchors give it away — the
   Overview page's "What is Anchored Finance?" links to `#what-is-ondo-global-markets`,
   "What are Anchored tokenized stocks?" links to `#what-are-ondo-tokenized-stocks`, and on the
   token page "Are Anchored tokenized stocks transferable?" links to
   `#are-ondo-stock-tokens-transferable`. The visible text was replaced; the slugs were not.

3. **Two pages give contradictory minimums.**
   - *Investment & Redemption*: "The minimum amount to mint tokenized stocks is **$100,000 USDC**.
     After the first mint, there is no consequent minimum" and "The minimum redemption amount is
     **$10.00**."
   - *Fees & Taxes*: "Minimum order / subscription: Directly with Anchored **USD 90**; through our
     integration partners **USD 1**" and "Minimum redemption: Directly with Anchored **USD 90**;
     through our integration partners **USD 1**."

   $100,000 versus $90 is a three-orders-of-magnitude discrepancy in the single number that decides
   whether a reader is a customer. Both pages are live, linked from the same sidebar, and neither
   references the other.

Also: the Overview page says *"Anchored tokenized stocks are to be deployed on Monad"* (future
tense) under a bullet headed **"Live on Monad."**, while the token page says they are already
available on Monad and Ethereum, and Monday Trade has been trading them for months.

### Trust signals, catalogued

Named and verifiable: **Alpaca Securities LLC** (custodian/broker, "SEC & FINRA regulated",
described elsewhere as a FINRA-registered self-clearing broker-dealer and direct DTCC/NSCC member);
**Accountable** (`accountable.capital`, independent PoR oracle with API access to custody accounts,
15-minute refresh); **Sherlock** and **Three Sigma** (two smart-contract audits, both full PDFs
downloadable — the Stock contract dated 2026-04-02, the Fund contract 2026-05-25); an independent
third-party fund administrator computing daily NAV (unnamed); a bankruptcy-remote segregated
portfolio structure; daily NAV disclosure, monthly reconciliation, annual audit (all asserted,
none published on the site).

Missing: no named legal counsel or legal opinion, no named regulator or licence for Anchored itself
(only for its custodian and its venues), no named fund administrator, no named auditor for the
annual audit, no downloadable attestation report, no insurance disclosure.

### Fees

Deposit 0 bps · Withdrawal **21 bps** · Buy/mint **10 bps** · redemptions 24/5. Clear, listed in
one place — better than most. But they live only on a docs page; the mint widget shows "Mint Fee"
and "Third Party Fee" as `--` until you are signed in, so a prospective user cannot price the
trade before committing to KYC. "Third Party Fee" is never defined anywhere.

### Verdict

**Good:** the best proof-of-reserves page in this research, by a wide margin — named custodian,
named verifier, both sides of the reserve equation, per-asset drill-down with explorer links, a
"how it works" explainer, a "verify independently" section, and a real FAQ; the most detailed
eligibility documentation in the set, including non-geographic screens and a beneficial-ownership
rule; genuinely beautiful editorial design; market-hours and extended-hours risk disclosure in the
mint flow; account-based sign-up rather than wallet-first.

**Bad:** headline metrics that are cumulative but read as current, and unreconciled with the
company's own PoR page ($41M vs $1.04M); "100% Reserve Ratio" on the landing page not linked to the
proof that backs it; an unwritten FAQ page shipped as GitBook boilerplate; Ondo's slugs still in the
URLs; $100,000 vs $90 minimum contradiction between two live docs pages; funds all "Closed / TBD"
with unattributed annualised returns; a stale "Open" IPO whose trade date has passed; risk documents
gated behind the KYC they are meant to inform; a chat widget that covers content; and the deepest
problem — **the compliance story lives in the docs and the marketing site, while the app and the
trading venue show almost none of it.**

---

## 3. Pharos Network — `pharos.xyz` / `port.pharos.xyz`

An L1 positioning itself as the RWA/"RealFi" chain. $44M Series A at a reported $1B valuation.
Founded by former Ant Group leadership; partnered with Ant Digital Technologies.

### Landing page (`screens/pharos-landing-hero.jpeg`)

Eyebrow pill: **"RealFi & AI, Accessible to All."** Headline: *"Inclusive Financial and AI Layer for
real value, intelligent agents, and institutional-grade assets"*. Below the fold a pull-quote:
*"Powered by modular architecture, deep-parallel execution, and built-in compliance, Pharos enables
real-time, open, and compliant finance onchain, Founded by former Ant Group leadership."*

Visual direction is the opposite of Anchored: bright, near-white, Swiss grid overlay, Klein blue,
tight neo-grotesque type. Genuinely handsome as a system. Two problems in execution:

- The hero art is a flat blue parallelogram floating on a grid. On a 1440px screen it reads as an
  unloaded 3D asset, not a designed object.
- Three CTAs of identical visual weight — `Join Community`, `Create Like a PRO`, `Explore Ecosystem`
  — so there is no primary action. "Create Like a PRO" is meaningless to anyone outside the team.

Copy quality is poor for a $1B company. *"...compliant finance onchain, Founded by former Ant Group
leadership"* is a comma splice with a stray capital. On the Harbor page: *"Access curated,
compliance-ready yield from real-world assets. discover, compare, get the real access to the
inclusive financial Layer-1."* — lowercase sentence start, and "get the real access" is not English.
On the vault page: *"has been equipped with years of expertises"*.

### Proof section (`screens/pharos-proof-momentum-stats.jpeg`)

A full-bleed Klein-blue band headed **"Proof & Momentum"** with five figures:

| Shown | What it actually is |
|---|---|
| **8M - $52M** | An unexplained range/hyphen construction. Strategic investors listed: Sumitomo Corporation, Flow Traders, SNZ, Hack VC, Faction VC. |
| **174M** Wallet Addresses | Testnet addresses. |
| **3B** Testnet Users | Not possible. World population is ~8 billion. This is testnet transactions or interactions mislabelled as users. |
| **1.5M** Community Followers | Social following. |
| **Partnered** with Ant Digital Technologies — "Incubating a $1.5 B RWA exchange pipeline" | Pipeline, not assets. |

Calling this section "Proof" and then leading with "3B Testnet Users" is the credibility problem of
the whole page. A serious institutional reader stops there. The one genuinely strong signal —
Sumitomo Corporation and Flow Traders on the cap table — is rendered in 12px body text underneath a
number that reads as a typo. Named investors should have been the headline; instead they are a
footnote to a testnet vanity metric.

There is a real regulatory artifact — an EU **MiCA whitepaper** at `pharos.micarwhitepapers.eu` —
and it is buried as the ninth link in the footer. Most RWA projects have nothing like it. Pharos
has one and hides it.

### Pharos Port — the app (`screens/pharos-port-app.jpeg`)

`port.pharos.xyz`. Left sidebar: `Home` · `Rewards` · `Interact` · `Harbor` · `Ecosystem` ·
`Resources`, with `Connect Wallet` pinned at the bottom. Clean, light, well-spaced — the best
sidebar IA in this research set, ironically.

Tagline: *"Your All-in-One Entry to the Pharos Pacific Ocean."* The nautical metaphor is stacked
four deep — Pharos (lighthouse) → Port → Harbor → Pacific Ocean — and it costs the user real
information. **"Harbor" is the RWA marketplace and nothing about the label says so.** A user
looking for tokenized assets has to guess.

Home is a rewards farm, not a finance product. Above the fold: `Join a Campaign`, `Get PROS`, a
"Rewards" carousel promoting *"AI Agent Carnival Now Live — Create, connect, and win 125,000 $PROS"*,
and a "Hot Eco Events" tile for a **TRADATHON S3** with a 10,000,000 reward pool. Below that, three
big tiles: `BRIDGE`, `SWAP`, `GET PROS`. A chain whose pitch is institutional-grade RWA opens its
app with points farming and a carnival.

### Pharos Harbor — the RWA marketplace (`screens/pharos-port-harbor-rwa.jpeg`)

Header stat: **Assets on Harbor $147.93M** (this reconciles exactly against the sum of the nine
listed vault TVLs — a rare case of a headline number that checks out).

**Featured Opportunities**: one card, `VRPC-Weekly`, 8% APY, "Top Pick" orange ribbon, TVL $1.06M,
Minimum Investment 1 USD, Asset Class Fixed Income & Credit, `Invest Now`. It is a single card in a
full-width row, leaving ~600px of empty space to its right. And the featured "Top Pick" has the
*smallest* TVL of all nine assets ($1.06M against $45M for the largest) — so "Top Pick" is a paid or
arbitrary placement, unexplained.

**Layout bug**: on the featured card the labels "Minimum Investment" and "Asset Class" collide —
rendered as `Minimum InvestmenAsset Class`. Visible at 1440px, on the flagship card.

**All Assets** — nine vaults:

| Asset | APY as labelled | TVL | Min. | Asset Class |
|---|---|---|---|---|
| RockawayX-USDC | Target APY 8.5% | $8.95M | 1 USD | Onchain lending |
| BTCvp | target APY 15% | $26.38M | 10000 USD | Secondary Market Strategy |
| bfBTC | 6.74% | $21.22M | 10 USD | Secondary Market Strategy |
| GPCI | 12% | $16.00M | 0 USD | Fixed Income & Credit |
| pALPHA | 14% | $16.96M | 0.1 USD | Fixed Income & Credit |
| APC3M | 14% | $45.48M | 2 USD | Fixed Income & Credit |
| VRPC-Weekly | 8% | $1.06M | 1 USD | Fixed Income & Credit |
| VRPC-SemiYearly | 15% | $10.31M | 100 USD | Fixed Income & Credit |
| tulPRWA | target APY 14% | $1.57M | 1 USD | Real Estate |

Four separate inconsistencies in one table: some rows say "Target APY", some "target APY", some just
a number — and nothing explains which are targets and which are realised. "Secondary Market Strategy"
and "Onchain lending" are not asset classes. Minimums span "0 USD" to "10000 USD" with no ordering
logic. And the tickers — VRPC, BTCvp, bfBTC, GPCI, pALPHA, APC3M, tulPRWA — are pure ticker soup:
**no card shows the issuer's name**, so nine unfamiliar acronyms are presented with double-digit
yields and no counterparty attached.

### Vault detail page (`screens/pharos-harbor-asset-page-404.jpeg`)

This is the best crypto-native asset page found in this research, and it is markedly better than
anything else Pharos ships.

`AxilPrimeCredit-3M Vault`, with **"With · Axil · R25 · Pharos"** in the top-right — three named
parties (risk curator, vault infrastructure, chain) declared before anything else. Tabs:
`Overview` · `Transparency` · `Vault Info`. Deposit panel docked right.

Overview:
- **Total Deposits $45.48M / Out of $100.00M** with a donut progress ring. Showing capacity and
  utilisation, not just size, is a good decision almost nobody else makes.
- Current APY 14.3%.
- A chip: *"This vault uses USDC as the deposit asset."*
- A real description with real underwriting detail: 3-month USDC vault targeting ~14.3% gross APY,
  *"institutional-grade exposure to emerging-market consumer loans across multiple emerging markets
  — with ticket sizes of US$60-250 and maturity of 2-4 months"*, *"multi-layer protection:
  over-collateralization, pledged bank accounts, and junior capital buffers"*, yield sourced from
  *"a regulated private credit fund plus ecosystem incentives"*, and the curator's provenance
  (*"Axil, team alumni from BlackRock, HSBC, HashKey"*). This is the only place in the entire
  research where an RWA product tells you the **ticket size of the underlying loans**.
- **APY decomposition**: Deposit APY 13% · Rewards +1.3% · Performance Fee −1.3% (10% × Deposit APY)
  = 14.3%. Showing users where the yield comes from and what the fee costs, line by line, is
  best-in-class and should be table stakes everywhere.

Deposit panel: amount field in USDC, a disabled `Deposit Period Ended` button, then the lifecycle —
**Deposit End Jul 19, 2026 · Action Period Jul 20 – Oct 16, 2026 · Withdrawable Date Oct 20, 2026**,
each with a `?` tooltip. Then a disclaimer naming responsibility: *"This vault is provided by R25
with Axil as risk curator. The vault is deployed on the Pharos blockchain."* Then *"By continuing I
confirm I've read the Portal Terms of Use and Privacy Notice."*

Being explicit that your money is locked until a named date, on the deposit button itself, is a
genuinely honest piece of design. Most yield products bury lockups in docs.

**Transparency tab** (`screens/pharos-vault-transparency-tab.jpeg`): a single row —
`Security Audit: SlowMist [View Report ↗]`. That is the entire transparency section. No
proof-of-reserve, no attestation, no loan-tape, no fund administrator, no auditor for the underlying
credit fund, no legal opinion, no jurisdiction of the fund, no default or delinquency data — for a
vault lending into emerging-market consumer credit at 14%.

**Vault Info tab**: Collateral Token USDC · Receipt Token APC3M · Curator **Axil** · Vault
Infrastructure **R25** · Vault Type Private Credit · Deployment Date 07/07/2026 · Performance Fee
10% · Withdrawable Date 20/10/2026 · Withdrawal Duration **Up to 14 Business Days** · Platform Fee
0% · Yield Type **Fixed** · Price Updates Daily · Chain (three icons, no names) · **Custody &
Security: SlowMist**.

Three problems here:

1. **"Custody & Security: SlowMist"** — SlowMist is a security audit firm. It is not a custodian.
   Putting an auditor in the custody field means there is **no named custodian at all** for a
   private-credit vault, while the field label implies there is one. This is the single most
   misleading data point found in the whole research.
2. **"Yield Type: Fixed"** on an emerging-market consumer-loan book described elsewhere as
   *targeting* ~14.3% *gross* APY. Fixed and targeted-gross are not the same thing.
3. Three date formats on one page: `Jul 19, 2026` (overview), `07/07/2026` and `20/10/2026`
   (vault info, DD/MM/YYYY). A US reader will misread 07/07 as fine and 20/10 as broken.

### Onboarding / KYC / eligibility

**None.** Connect Wallet, deposit USDC. No country selector, no attestation, no accredited-investor
question, no geo-block, no interstitial, no jurisdiction statement anywhere in the Harbor flow. The
only consent is the sentence *"By continuing I confirm I've read the Portal Terms of Use and Privacy
Notice"* under the deposit button.

This is despite the chain's own marketing making compliance its central claim — *"Integrated ZK-KYC
/ AML modules and modular SPN architecture make Pharos compliance-ready"*, *"Digital ID, zk-KYC, and
programmable AML at the protocol layer"*. The compliance narrative is entirely at the protocol/chain
layer in marketing copy, and entirely absent from the product a user actually touches. Nothing in
Harbor uses zk-KYC.

### Routing bugs

`/apc` and `/tulprwa` both return **HTTP 404** while the SPA renders content client-side. `/tulprwa`
404s to the Port home page rather than the vault. So asset pages are not addressable, not indexable,
and not shareable — for a marketplace whose whole job is to let people discover and compare assets.

### Verdict

**Good:** the vault detail page — named curator, named infrastructure, capacity vs deposits, APY
decomposed into deposit/rewards/fee, real underwriting detail down to loan ticket size, an explicit
lockup lifecycle with dated milestones, and a disclaimer that names who is responsible. Clean,
legible design system. A real MiCA whitepaper exists. Sumitomo and Flow Traders are real investors.

**Bad:** "3B Testnet Users" under a heading that says "Proof"; "8M - $52M" as a funding figure; an
app whose front door is a points carnival; a nautical metaphor that hides the RWA marketplace behind
the word "Harbor"; ticker-soup asset cards with no issuer names; inconsistent APY labelling and a
nonsense asset-class taxonomy; a "Top Pick" that is the smallest asset on the platform; colliding
labels on the flagship card; three date formats; an auditor listed as the custodian; a
"Transparency" tab containing exactly one link; 404s on every asset URL; and zero eligibility gating
on a chain that sells compliance as its core feature.

---

## 4. Ondo Finance — `ondo.finance` / `app.ondo.finance`

The category reference implementation. Everything else in this research is measured against Ondo's
asset page whether the teams know it or not — and in Anchored's case, literally (their docs are a
find-and-replace of Ondo's).

### Landing page (`screens/ondo-landing-hero.jpeg`)

Full-bleed photograph of the Lower Manhattan skyline at sunset, One World Trade centred, with
**"Welcome to the Open Economy"** in thin white type across it and "Scroll to explore ↓" beneath.
Top banner: *"Ondo Launches 24/7 Minting & Redemption for Tokenized Stocks — Learn More"*.

The hero says nothing about what Ondo does. It is a mood board. Everything informative is below the
fold. That is a deliberate brand-first choice and it is the opposite of Anchored's approach — where
Anchored says "digital operating layer for global capital markets" (also vague, but at least
categorical), Ondo says nothing at all.

Proof is a logo marquee immediately under the fold: **BlackRock · Sei · Ethereum · Goldman Sachs ·
Solana · AON · Jupiter**. This is the borrowed-credibility pattern in its purest form. Chains,
asset managers, an investment bank, an insurance broker and a DEX aggregator are placed in one
undifferentiated row with **no label saying what any relationship is**. A reader is invited to infer
"Goldman Sachs works with Ondo". Nothing on the page says so.

### App — Explore (`screens/ondo-app-tokenized-stocks.jpeg`)

`app.ondo.finance`. This is the best RWA app front page found anywhere in this research.

Nav: `Explore` · `Portfolio` · `Tools` · `Resources`, a global **Search assets** field dead centre,
then a language selector, `Connect Wallet`, and `Sign Up / Log In`. Both a wallet path and an
account path, offered as equals.

Hero card: *"Buy and Sell Tokenized Stocks 24/7 — Always-on minting and burning means you can trade
with deep liquidity anytime"*, `Trade Now`, with a clock graphic reading `Onchain 24:7:365`.

Three discovery rails, each with logo + ticker + full company name + price + delta:
**Top Gainers (24H)** · **Trending (24H)** · **Newly Added**. Newly Added is showing iShares ETFs
(SECUon, SYSBon, HYGWon) tagged "Fixed Income ETF". This is exactly how a retail brokerage app
merchandises, and no other RWA product in this set does it.

**Explore Assets** with a status pill reading **"Market Open (Overnight)"** — the market state is a
first-class, always-visible UI element, not a warning that appears when you try to trade. Filters:
`All assets` · `24/7 Available` · `ETF` · `Technology` · `Consumer` · `Financials` · `Large Cap` ·
`Growth` · `Value`, plus grid/list toggle and a "Most Popular" sort. `24/7 Available` as a filter is
smart — it turns a market-hours constraint into a shopping facet.

Ticker convention is `TICKER + on` (NVDAon, PLTRon, SPCXon, AAOIon). **SPCXon — SpaceX — is listed
at $116.52**, i.e. a private company alongside public equities, with nothing on the card
distinguishing the two.

Superscript footnote markers appear throughout ("Explore Assets*,1", "About1", "Token Price2 24H 4").
Ondo footnotes its data sources. Nobody else in this set does.

### Asset page (`screens/ondo-asset-page-NVDAon.jpeg`, `screens/ondo-tokenholder-protections-legal-docs.jpeg`)

`app.ondo.finance/assets/NVDAon`. Real URL, real page title
(*"NVDAon: NVIDIA (Ondo Tokenized) Tokenized Stock Price & Chart | Ondo"*), indexable — compare
Pharos, whose asset pages 404.

Header: `NVIDIA NVDAon` with a green **"Asset Open for Trade"** pill. Price, 24h delta, chart with
1D/1W/1M/3M/1Y/ALL.

Right rail has **two tabs: `Buy NVDAon` and `Trade NVDAon`** — the second showing a row of external
venue logos and "+10". Ondo tells you on its own asset page that you can trade the token on eleven
other venues. That is confident and useful, and it is the opposite of every other product here,
which pretends its own surface is the only one.

Buy panel: chain selector (Ethereum), Spend USDC → Receive NVDAon, Connect Wallet.

**Directly under the buy button, in the order ticket itself:**

> Ondo Stocks have not been registered under the US Securities Act of 1933, as amended, or the
> securities or other laws of any other jurisdiction, and may not be offered or sold in the US or to
> US persons unless registered under the Act or exempt therefrom. The tokens are offered and sold in
> the EEA and UK solely to qualified investors, and in Switzerland solely to professional clients.
> Other prohibitions and restrictions apply. See additional information below.*

**This is the only product in the entire research set that puts the eligibility restriction inside
the order ticket**, at the moment of the decision, rather than in a footer, a docs page, or a modal
you dismiss on arrival. It is small grey text, but it is in the right place.

Data on the page, in order:

- **About¹** — company description with Show More.
- Supported Chains (three icons) · **Onchain Address** (copy + expandable list) · **Category**
  (`Equities` `Stock` pills) · **Underlying Asset Name** "NVIDIA Corporation Common Stock" ·
  **Underlying Asset Ticker** NVDA · **Shares Per Token** `1 NVDAon = 1.0009 NVDA` with a `?`
  tooltip. The non-1.0000 ratio is shown honestly and explained — where Monday Trade asserts a flat
  1:1.
- **Statistics** split into **Token Price² 24H** (Open/High/Low) *and* **Underlying Asset Price² 24H**
  (Open/High/Low), side by side, each labelled. This is the exact problem Monday Trade fails at,
  solved in the simplest possible way: show both, name both.
- **Underlying Asset Statistics³** — Total Market Cap $5.14T, 24h Volume, Average Volume.
- **Underlying Asset Dividend³** — **Dividend Yield 0.13% · Payout Frequency Quarterly · Last
  Dividend Amount $0.25**. Nobody else in this set shows dividend mechanics on the asset page.
- **Session Limits** — a real table of maximum single-trade size by session, with a plain-English
  explanation: Pre-Market $1,200,000 · Regular $3,000,000 · Post-Market $1,200,000 · Overnight
  $1,200,000 · Off-Hours (Fri 8pm – Sun 8pm ET, holidays) $1,000,000, and a note that the off-hours
  limit is a *net* position. Disclosing your own liquidity constraints, per session, in a table, is
  an unusual amount of honesty.
- **Tokenholder Protections** — `Security Interest in Collateral: Yes` (with tooltip) ·
  `Bankruptcy Remote: Yes` (with tooltip) · **`Daily Attestation Reports → View Reports`** ·
  **`Monthly Attestation Reports → View Reports`**. Two attestation cadences, both linked, from the
  asset page.
- **Mint and Redemption Capabilities** — **Minimum Amount $1** · Supported Purchase Methods (stablecoin
  icons). One dollar. Anchored's docs say $100,000 on one page and $90 on another.
- **Legal Documents** — seven downloadable items: Final Terms · **Key Information Document** ·
  **Admission to Trading Notice on Binance MTF in Abu Dhabi Global Market** · **Base Prospectus –
  current and valid version** · Supplement to the Base Prospectus dated 04.05.2026 · Sales Terms ·
  Base Prospectus – previous version, no longer valid. Labelling the superseded prospectus
  *"previous version, no longer valid"* rather than deleting it is a serious-issuer move.
- **Investors Also Own** — a recommendation rail (HIIon, NEEon, TTon, UCTTon) with the disclaimer
  *"This data is generated based on Ondo Stocks data. It's not investment advice."*

### Regulatory posture, from the footnotes

The footnote block is the most substantive compliance text in this research:

- The base prospectus is **approved by the Financial Market Authority Liechtenstein (FMA)** and
  passported to named EEA member states, published per token on the token's own page.
- Certain Ondo Stocks — called **"Digital Securities"** in the UAE — are **admitted to trading on
  Nest Exchange Limited, a Multilateral Trading Facility for Digital Assets operated by Binance in
  the Abu Dhabi Global Market, authorised by the FSRA**, with the FSRA's standard non-endorsement
  language reproduced.
- Explicit statement that the issuer is **not** registered under the US Investment Company Act 1940,
  and is **not** an AIF or UCITS in the EEA.
- Explicit statement of what the token is not: *"Ondo Stocks are not themselves stocks, ETFs or ADRs
  and do not provide their holders with rights to hold or receive their respective underlying
  assets."*
- OUSG is restricted further — *"solely to persons who are accredited investors under the Act and
  qualified purchasers under the US Investment Company Act of 1940"*.
- In the EEA certain tokens are offered to **both Professional and Retail Investors** — a materially
  different posture from Anchored's professional-only stance.

A named EU regulator approving a passported prospectus, published per asset, is the single strongest
compliance artifact anywhere in this research.

### Where Ondo is weak

- **The hero is a stock photo with a slogan.** A first-time visitor learns nothing above the fold.
- **The logo wall is unlabelled.** BlackRock and Goldman Sachs next to Ethereum and Jupiter, with no
  statement of relationship, is exactly the pattern that erodes trust with the sophisticated readers
  Ondo is courting.
- **Eligibility is disclosed but never enforced in the UI.** There is no country selector, no
  attestation checkbox, no geo interstitial. The 1933 Act text sits under a Connect Wallet button
  that anyone can press. Ondo tells you the rules better than anyone and gates them no harder.
- A cookie/disclaimer panel with an `OK` button sits bottom-left and **covers an asset card** at
  1440px.
- The `Investors Also Own` rail rendered NEEon at `$26.44` on one view and `$88.15` on another with
  an identical `$0.74 (0.85%) 24H` delta attached to both — a stale/incorrect price in a
  recommendation module.
- The density is very high. The asset page is a wall of label/value pairs with almost no visual
  hierarchy between "Dividend Yield" and "Bankruptcy Remote". A retail user cannot tell which of the
  forty facts matter.

### Verdict

**Good:** the best asset page in the category — both token and underlying prices labelled side by
side, dividend mechanics, per-session trade limits, tokenholder protections with linked daily *and*
monthly attestations, seven legal documents including an FMA-approved prospectus, a $1 minimum, and
eligibility text inside the order ticket; the best discovery IA — search, brokerage-style filters,
Top Gainers / Trending / Newly Added rails, a persistent market-state pill; footnoted data sources;
and a "Trade elsewhere" tab listing eleven competing venues.

**Bad:** a content-free hero; an unlabelled BlackRock/Goldman logo wall; no actual eligibility
enforcement anywhere in the flow; a cookie panel covering content; a stale price in the
recommendation rail; and an asset page so dense that everything looks equally important.

---

## 5. Securitize — `securitize.io` / `id.securitize.io` / `stocks.securitize.io`

The most regulated entity in this research: an SEC-registered transfer agent, and
**Securitize Markets, LLC — an SEC-registered broker-dealer, member FINRA/SIPC**, operating an ATS.
Issuer of record for BlackRock's BUIDL.

### Landing page (`screens/securitize-landing-hero.jpeg`)

Another full-bleed NYC skyline photograph — the Empire State Building at dusk this time — with
**"Tokenizing the World."** set in a large serif. Nav: `Investments` · `Solutions` · `Ecosystem` ·
`Resources` · `About`, with `Sign Up` / `Log In` and social icons. Top strip promotes
*"A Letter from Carlos Domingo, Co-Founder & CEO"*.

The site is slow: 5+ seconds of a blank white page with a spinner before anything renders
(`screens/securitize-landing.jpeg` captures that state). For a company whose product is trust, a
white screen is a bad first impression.

**Cookie banner dark pattern.** A Cookiebot panel occupies ~250px at the bottom of every page and
offers exactly one button: a large navy **"Allow all"**. The only alternative is a grey, low-contrast
**"Show details ›"** link that reads as disabled. There is no visible "Reject" or "Necessary only".
For an SEC-registered broker-dealer serving EU investors, presenting consent with a single
accept-all button is both a UX and a compliance smell — and it is the first thing a visitor sees.
It also covers page content on every screen captured here.

Investments IA is clean and correctly segmented by regulatory wrapper, which nobody else does:
`Private Funds` · `Public Stocks` · `Alternative Assets` · `Registered Funds` — plus `Onchain
Features`. Splitting "Registered Funds" from "Private Funds" tells a US investor immediately which
offerings they can access, without a word of explanation. That is compliance expressed as
information architecture.

### Asset page — BUIDL (`screens/securitize-buidl-asset-page.jpeg`)

`securitize.io/primary-market/blackrock-fund`. Title: **BlackRock USD Institutional Digital
Liquidity Fund**, sub: *"The first tokenized fund issued on a public blockchain by the world's
largest asset manager."* A `Learn More →` button, and the BUIDL brand card.

Then, immediately:

> **Restricted Access**
> Access to this offering is limited. Please submit an inquiry below to request fund information
> and offering materials.

**That is the entire asset page.** No NAV, no AUM, no yield, no maturity, no holdings, no custodian,
no fund documents, no reserve data, no chart, no fee. For the largest and most famous tokenized fund
in the world, a prospective investor sees a title, one sentence of marketing, and a contact form.

This is not incompetence — it is Reg D. Under a private-placement exemption you cannot generally
solicit, so fund facts must sit behind a pre-qualification wall. But the *user experience* of that
legal reality is a page that answers nothing. It is the exact inverse of Ondo, which publishes an
FMA-approved prospectus on the asset page precisely because it went the public-offering route.

**These two pages are the clearest illustration in this research of how regulatory structure
determines UI.** Securitize's is legally airtight and informationally empty. Ondo's is
informationally rich because its wrapper permits it.

What Securitize does put on the page is the process, and it does it well:

> **Subscription Process** — *"The Securitize subscription process is similar to other investment
> platforms. Once you verify your identity, you can quickly invest in offerings without having to go
> through the same onboarding process again."*
>
> **01 Create Account / Log In** — "Verify your identity, complete your investment profile
> questionnaire, and submit an accreditation application"
> **02 Choose Your Investment** — "Select the fund you wish to invest in and enter the investment
> amount."
> **03 Sign Documents** — "View and sign subscription documents & follow funding instructions to
> fund your investment via wire transfer or ACH. Here, you'll be able to decide if you'd like to
> self custody or hold your investment in your Securitize account."

Three things this gets right that nearly everyone else gets wrong:

1. It states the **KYC is reusable** ("without having to go through the same onboarding process
   again") up front — turning a cost into a benefit.
2. It names **accreditation** as an explicit step, not a hidden filter.
3. It tells you the **custody choice** (self-custody vs Securitize account) exists, and where in the
   flow you will make it — before you start.

### Onboarding — Securitize ID (`screens/securitize-id-registration-step1.jpeg`)

`id.securitize.io/registration/…` redirects to `/registration/name`. A single centred card:
*"Welcome! Let's Create Your Securitize ID — Please enter your first and last name"*, two fields,
`Next`, and "Already have an account? Log in". Language selector top-right.

One question per screen, no clutter — the right pattern for a long KYC. **But there is no progress
indicator.** No "step 1 of 7", no bar, no estimate. A user beginning an accreditation flow that
involves an investment-profile questionnaire and documentary proof has no idea how long it is. That
is the single easiest fix on the page and it is missing.

Also: `/registration/step1` returns **HTTP 404** while client-side routing quietly rewrites to
`/registration/name`. The onboarding entry point is a broken URL.

I stopped at this screen. No data was entered.

### Stocks on Securitize (`screens/securitize-stocks-platform.jpeg`)

`stocks.securitize.io` — a separate product with its own nav (`How it works` · `Stocks` · `About`,
plus **"Tokenize Your Own Shares"** and a `Trade` button). Headline **"Stocks on Securitize"**, sub:
*"Making real-world assets available to institutions and investors through tokenization, enabling
complex trading automation and decision-making processes."* — which is jargon that says nothing.

The hero contains a live swap widget: `You sell 0.00 USDC` ⇄ `You receive (est.) 0.00 SECZ`,
`Exchange rate 1 SECZ = 7.44 USDC`, and a black `Start Trading →` button. Above it, in orange:
**"Market unavailable"**.

Showing the market-closed state is right. But the primary CTA remains full-contrast black and
enabled directly underneath the unavailable notice — the two signals contradict each other. Compare
Pharos, which greys the button and relabels it "Deposit Period Ended", and Monday Trade, which
explains what you *can* still do (submit limit orders).

Only one asset (SECZ — Securitize's own equity) appears in the widget, with no asset list visible
from the hero.

### Trust signals

The strongest US-regulatory footer in this research, and it is on every page:

- *"Securitize Markets, LLC is an SEC-registered broker-dealer and member of FINRA/SIPC.
  **Check the background of Securitize Markets on FINRA BrokerCheck.**"* — a link to an independent
  regulator's database. Nobody else in this set links to a regulator's own verification tool.
- Named ATS: *"Securities offered on the Securitize Markets Alternative Trading System (ATS) are not
  registered under the Securities Act of 1933 and may not be offered or sold in the United States
  without registration or an applicable exemption."*
- *"Eligibility to trade on the Securitize Markets ATS is determined solely by Securitize Markets."*
  — an unusually blunt statement that eligibility is discretionary and not rules-based from the
  user's point of view.
- Explicit risk language: *"Digital assets or tokens utilizing blockchain technology are
  speculative, involve significant risk, may be illiquid or without value, have limited regulatory
  certainty, and may be subject to market manipulation."* and *"Investors must be able to bear the
  loss of their entire investment."*
- *"Neither the SEC nor any federal or state regulator has recommended or approved any investment."*
- A **Fee Schedule** link in the footer, and a **Bug Bounty** and **Vault Registrar Sandbox** under
  Developers.

### Verdict

**Good:** Investments IA segmented by regulatory wrapper (Private Funds / Public Stocks /
Alternative Assets / Registered Funds); the subscription process explained as three numbered steps
*on the asset page*, including the reusable-KYC benefit, the accreditation step, and the custody
choice; a FINRA BrokerCheck link; a published fee schedule; one-question-per-screen onboarding.

**Bad:** a cookie banner whose only button is "Allow all", covering content on every page; a 5-second
white-screen load; an asset page for the world's flagship tokenized fund that contains no fund data
at all; no progress indicator anywhere in the KYC flow; a 404 on the registration entry URL; an
enabled primary CTA sitting under a "Market unavailable" warning; and a stocks product whose
sub-headline is pure jargon.

---

## 6. Centrifuge — `app.centrifuge.io`

The most complete RWA asset page found anywhere in this research, crypto or Web2. Also the clearest
UI expression of the two-tier compliance structure that defines the whole category.

### App home (`screens/centrifuge-app-pools.jpeg`)

No marketing hero. The app opens on **"Access Tokenized Assets on Centrifuge"** with three numbers
on one line: **AUM $1,628,342,433 · Assets 10 · Ecosystems 12**. Then straight into product.
Light, Swiss, black/white with a single amber accent for actions. Restrained and confident.

The page is split into two labelled sections, and this is the important part:

**"Direct fund access — Subscribe and hold tokenized fund shares"**

| Fund | Ticker | AUM | APY | Asset type | Min. investment |
|---|---|---|---|---|---|
| Janus Henderson Treasury Fund | JTRSY | $881,340,902 | 3.33% | US Treasury Bills | 500K USD |
| Janus Henderson AAA CLO Fund | JAAA | $684,794,161 | 3.78% | AAA-rated CLOs | 500K USD |
| Anemoy Tokenized Apollo Diversified Credit Fund | ACRDX | $43,454,710 | — | Private Credit | 500K USD |
| Janus Henderson S&P500® Fund | SPXA | **"Investors only"** | — | Equities | 500K USD |
| NYLIM US High Yield Bond Fund | HYB | **"Seeding soon"** | — | US High Yield Corporate Bonds | 100K USD |

**"DeFi-native tokens — Transfer, trade, and deploy onchain"**

| Token | Ticker | AUM | APY | Asset type | Min. investment |
|---|---|---|---|---|---|
| JTRSY deRWA | deJTRSY | $5,169,747 | 3.32% | Tokenized Notes | **1K USD** |
| JAAA deRWA | deJAAA | $6,733,655 | 4.26% | Tokenized Notes | **1K USD** |
| ACRDX deRWA | deCRDX | $99,924 | 0.1% | Tokenized Notes | **1K USD** |
| SPXA deRWA | deSPXA | $3,245,766 | — | Tokenized Notes | **1K USD** |
| HYB deRWA | deHYB | Seeding soon | — | Tokenized Notes | **1K USD** |

**This is the compliance architecture of the entire RWA category, drawn as a UI.** The regulated fund
share, gated at 500K and professional-investor status, sits above the permissionless note wrapper at
1K, on the same page, labelled by what each one is for ("subscribe and hold" vs "transfer, trade and
deploy onchain"). No other product in this research makes the two tiers visible to the user at all —
Anchored keeps its KYC'd primary market and its open secondary market on entirely separate websites
owned by different companies.

Issuer roster is the strongest in crypto: **Janus Henderson**, **Apollo**, **NYLIM (New York Life)**.
Real asset managers, named on the card with their own logos.

Weaknesses here: the deRWA wrapper yields **more** than the fund it wraps (deJAAA 4.26% vs JAAA
3.78%) with no explanation anywhere — a reader is left to guess whether that is incentives, a
different share class, or an error. deCRDX shows 0.1% APY on $99,924 of AUM, which reads as broken.
The Apollo card is missing both APY and the Integrations row, so it renders shorter than its
neighbours and the fund name truncates to *"Anemoy Tokenized Apollo Diversified…"*. And
"Investors only" as an AUM value is a nice idea executed as a table cell that looks like an error.

### Pool detail page (`screens/centrifuge-pool-detail-JAAA.jpeg`, `screens/centrifuge-service-providers-eligibility.jpeg`)

`app.centrifuge.io/pool/281474976710663` — Janus Henderson AAA CLO Fund. Real URL, real title.

Breadcrumb `Products / Direct fund access / JAAA`. Then four figures on one line:
**AUM $684,794,161 · Token price $1.043455 · APY 3.78% ⓘ · Rating AAA** (with a rating-agency mark).
A token price to six decimals and a **credit rating** in the header — nobody else in this set shows
either.

Right rail: `Invest` / `Redeem` / **`Bridge`** tabs, an amount field in USDC on Ethereum,
`MAX`, "No wallet connected", `Connect`. Bridge as a first-class tab next to Invest and Redeem is
correct for a multi-chain asset and unique here.

Six content tabs, all substantive: **`Overview` · `Documents` · `DeFi Integrations` ·
`Performance & Risk` · `Holdings` · `Smart Contracts`**.

**Overview.** A plain-language legal description, which is worth quoting because it is the model:

> Janus Henderson Anemoy AAA CLO Fund (the Fund) is a tokenized **British Virgin Islands (BVI)
> professional fund, licensed by the British Virgin Islands Financial Services Commission (FSC)**,
> and open to **non-US Professional Investors**. […] CLOs are held directly by the Fund and Asset
> Under Management (AUM) can be checked onchain. The fund issues its shares as the JAAA token to
> investors. Investments and redemptions are processed in stablecoins. Janus Henderson Investors
> acts as the sub-Investment Manager of the Fund.

Structure, licence, regulator and eligibility in the first sentence, in ordinary English. Then a
bulleted mechanics list including *"Daily subscriptions and redemptions; settlement is T+0 with a
10:00 ET cutoff, or T+1 with a 15:00 ET cutoff."* — actual cutoff times.

Right-hand fact panel, complete:

`Issuer` Anemoy Capital SPC Limited · `Asset type` AAA-rated CLOs · `Ticker` JAAA · `APY` 3.78% ·
**`Benchmark` AAA-Rated Collateralized Loan Obligation Index** · `Inception` 25 July 2025 ·
**`Expense ratio` 0.50%** · `Min. investment` 500,000.00 USD · `Liquidity` Daily (T+0/T+1) ·
**`Structure` BVI professional fund** · **`Domicile` British Virgin Islands (BVI)** ·
**`Eligibility` Non-US Professional Investors** · **`License / regulator` BVI Financial Services
Commission (FSC)** · `Accepted stablecoins` · `Available networks` · `Ratings` AAA.

**Eligibility, domicile, structure and regulator are four labelled fields in the fund fact table, at
the same level as APY.** That is the single best compliance-UI decision in this entire research.
It is not a modal, not a footnote, not a docs page — it is a row in the table you are already
reading to decide whether to invest.

**Service providers** — a named list, which nobody else comes close to:

`Portfolio Manager` **Janus Henderson Investors** · `Custodian` **J.P. Morgan** ·
`Fund Administrator` **Trident Trust** · `Auditor` **MHA Cayman** · `Oracle` **Chronicle** (linked) ·
`Wallet Infrastructure` **Fordefi**.

Six counterparties named, covering management, custody, administration, audit, price feed and key
management. Anchored names two. Pharos names an audit firm and calls it custody.

**Documents.** Fact Sheet (PDF) and Performance History (XLS), as file cards with format icons.

**DeFi Integrations.** A table of Protocol / Network / Type — Aave Horizon Market (Ethereum,
Collateral), Morpho Market (Ethereum, Collateral), 3F (Ethereum, Leverage). Telling an investor
where else the token is usable, and in what role, is genuinely useful and rare.

**Performance & Risk.**
- Real risk prose, not boilerplate: *"CLOs are debt securities issued in different tranches, with
  varying degrees of risk, and backed by an underlying portfolio consisting primarily of
  below-investment-grade corporate loans. The return of principal is not guaranteed…"*, plus a list
  of liquidity, interest-rate, credit, call and default risk.
- **Named portfolio managers with tenure**: John Kerschner CFA (manager since 2020), Jessica Shill
  (since 2023), Nick Childs CFA (since 2020).
- Performance with an as-of date and a disclaimer: *"Fund net returns as of 30 June 2026; the
  since-inception figure is annualized. Past performance does not predict future returns."* —
  Since inception (annualized) 4.41% · 6 month 3.82% · 3 month 4.73%.
- `Risk profile` Low to moderate · `Liquidity` Daily · `Settlement` T+0 / T+1.

Note that the header APY (3.78%) and the since-inception return (4.41%) differ and the page does not
reconcile them.

**Holdings.** A **loan-level portfolio table with CUSIPs**:
`Description · CUSIP · Quantity · Market Value (USD) · % of Portfolio` —
`AGL 2021-11A A1R / 00851TAQ9 / 10,000,000.00 / 10,012,962.00 / 1.49`, and so on, paginated across
four pages. Footnoted: *"Holdings shown are the approximate market value of invested assets only and
do not reflect the total NAV of the pool. · As of July 21, 2026."*

**Publishing the actual security-level holdings with CUSIPs is something no other product in this
research does.** It is what an institutional allocator actually checks, and it is on the public page.

**Smart Contracts.** Token supply broken out per chain — Avalanche $260,863,834 · Solana
$201,250,896 · Ethereum $171,353,366 · Base $50,302,287 · Binance $515,645 · **Monad $504,425** ·
Arbitrum $3,707 · **Pharos —**. Then per-chain contract addresses with **role labels in plain
English**: *"Token representing your investment"*, *"The contract you invest and redeem through, and
the token's price oracle"* for each of the USDC / AUSD / USDT vaults. Then
**"Centrifuge Audits — Independent audits +24 — Full audits list"**.

Labelling what each contract address *does* instead of dumping hex is a small, obvious, and
universally-neglected improvement.

### Onboarding / eligibility

`Connect wallet` only — no account, no email, no KYC visible from the public app. Eligibility is
**disclosed** exhaustively (Non-US Professional Investors, BVI FSC licensed, 500K minimum) and, as
far as a logged-out visitor can see, **enforced only at the smart-contract/transfer-agent layer**,
not in the interface. There is no country selector, no attestation, no interstitial.

**Contradiction:** the fund card and the fact table both say `Min. investment 500,000.00 USD`, while
the Invest widget on the same page says **`Min: 1 USDC`**. Two minimums, three orders of magnitude
apart, 400px from each other.

### Verdict

**Good:** the most complete asset page in the category — eligibility, domicile, structure and
regulator as first-class fact-table rows; six named service providers including J.P. Morgan as
custodian and MHA Cayman as auditor; expense ratio and benchmark; named portfolio managers with
tenure; performance with as-of dates and a past-performance disclaimer; **security-level holdings
with CUSIPs**; per-chain supply; contract addresses with plain-English role labels; a linked list of
24+ independent audits; Bridge as a first-class action; and the two-tier structure (500K regulated
fund share vs 1K deRWA note) drawn explicitly on the home page.

**Bad:** `Min: 1 USDC` in the invest widget contradicting `500,000.00 USD` in the fact table; the
deRWA wrapper yielding more than the fund it wraps with no explanation; deCRDX at 0.1% APY reading
as broken; APY (3.78%) and since-inception return (4.41%) unreconciled; truncated fund names and
uneven card heights; "Investors only" rendered as an AUM value; and — despite all that disclosure —
no eligibility gate of any kind in the front-end.

---

## 7. Maple Finance — `maple.finance` / `app.maple.finance`

The only product in this research that publishes its **own** financials rather than only its assets'.

### Landing (`screens/maple-landing.jpeg`)

**"Asset Management Onchain"** in a large serif, sub *"Secure, expert-led financial products for
individuals and institutions"*, one CTA: `Earn Now`. Cream background, orange arcs, black type.
Restrained and adult — no 3D renders, no glow, no dashboard mockup.

Nav: `Earn` · `Borrow` · `SYRUP Token` · `About` · `Insights` · **`Transparency`** ·
`Contact Us` · `Enter App`. **Transparency as a top-level nav item** rather than a footer link.

Immediately below the fold, one number filling the viewport width:
**Assets Under Management — $4.31 Billion.**

Announcement bar: *"Maple Brings Onchain Credit Engine to Robinhood Chain with syrupUSDG — Live now
on Ethereum and Robinhood Chain."*

### The signup wall (`screens/maple-app-home.jpeg`)

`app.maple.finance` **immediately redirects to `#/signup`**. A split screen: left, a card reading
*"Create your Maple account — Create your account to have access to curated Opportunities in DeFi"*
with `Continue with Google` and an email field; right, a black panel headed **"Access Institutional
Yield"** with three cards (High Yield / Risk Management / Customer Service).

**You cannot see a single asset, yield, pool, term, or counterparty before creating an account.**
Zero product information. Compare Centrifuge, which publishes CUSIP-level holdings to logged-out
visitors, or Ondo, which publishes a prospectus.

At the bottom, in small grey type: *"Looking for Maple Open Access? → **Go to Maple Earn**"*.

That one line is the two-tier structure again: a gated institutional product (account required, and
by implication KYC) and an open permissionless product (Maple Earn / syrup). But unlike Centrifuge,
which puts both tiers side by side and labels them, Maple makes the **gated** tier the default
destination and demotes the open tier to a footnote link a user has to notice.

The signup card's benefit copy is weak. *"Customer Service — Sophisticated application with best in
class experience and onboarding"* is a benefit about the software, offered as a reason to trust a
lender with money. *"Risk Management — Lending to premium institutions with transparent terms and
security"* names no institution, no term, and no security.

### Transparency page (`screens/maple-transparency-page.jpeg`)

`maple.finance/transparency` — *"Protocol analytics, treasury data, and yield performance."*

This is the most unusual trust surface in the research because it is about **the operator's
business**, not the assets:

- **AUM time series** — $4.31B, with 1W/1M/3M/6M/1Y/All, stacked by product (syrupUSDC, syrupUSDT,
  syrupUSDG, Maple Institutional), running Aug 2025 → Aug 2026. Everyone else publishes a
  point-in-time snapshot; Maple publishes the curve, including the visible drawdowns.
- **Per-product AUM and APY**: syrupUSDC $2.43B @ 5.0% · syrupUSDT $873.46M @ 4.1% · syrupUSDG
  $229.14M @ 5.0% · Maple Institutional $782.19M @ 5.2%.
- **Deposits** time series — $1.98B.
- SYRUP token price ($0.16) and **Monthly Protocol Revenue** ($1.29M), both charted.
- **Key financials**: `Revenue (Last 12 Months) $20.72M` · `Net interest margin 0.85%` ·
  `Yield outperformance +1.34%` **with a "Compare" link**.
- **Balance Sheet (Treasury) $27.8M — "See details"**, broken into the Syrup Strategic Fund, SYRUP
  Holdings (78.3M tokens) and Liquid Assets ($4.01M), charted over time.
- **Token Buybacks** — a dated table of every buyback: `Jun 2026 $375,000.00 / 2,500,000 SYRUP /
  $0.1500`, `Nov 2025 $529,119.21 / 1,997,430 / $0.2649`, … 11 rows, paginated.

Publishing your own revenue, net interest margin, treasury composition and buyback history is
corporate-disclosure-grade behaviour. Nobody else in this set does anything comparable. Note also
that the buyback table shows SYRUP acquired at $0.44 in 2025 and $0.15 in 2026 — Maple leaves the
losing trades on the page.

### Where Maple is weak

- **AUM $4.31B vs Deposits $1.98B** are both presented as headline size figures with no explanation
  of the difference. A reader cannot tell which represents client money.
- **There is no credit performance data on a page called Transparency.** No delinquency rate, no
  default history, no loan book, no borrower list, no concentration, no collateral coverage. For a
  lending protocol — one with a public default history from 2022 — omitting credit quality from the
  transparency page is the most conspicuous gap in this research. The page is transparent about
  Maple's P&L and opaque about Maple's risk.
- The syrup products are described as *"fully backed by liquid digital assets"* on the signup panel
  — i.e. crypto-collateralised lending, not real-world assets. Maple's RWA claim is thinner than the
  category framing suggests, and the site does not clarify it.
- "Yield outperformance +1.34%" against an unnamed baseline until you click "Compare".

### Onboarding / eligibility

Account-based (Google or email) for the institutional product; wallet-only for Maple Earn. No
eligibility statement, no jurisdiction list, no accreditation question, and no geo-block visible
before the signup wall. The Terms of Service and Privacy Policy links under the signup button are
the only gate.

### Verdict

**Good:** Transparency as a top-level nav item; a historical AUM curve instead of a snapshot;
published protocol revenue, net interest margin, treasury balance sheet and a dated buyback table
including the bad prints; per-product AUM and APY; clean adult design with no crypto ornament.

**Bad:** an app that shows nothing at all before you create an account; the open-access tier demoted
to a grey footnote link; AUM and Deposits both presented as size with no reconciliation; and a
transparency page with no credit-risk, delinquency or default data for a credit business.

---

## 8. Backed / xStocks — `xstocks.com` / `defi.xstocks.fi` / `assets.backed.fi`

The largest tokenized-equity network by a wide margin, and — importantly for the compliance question
— the only crypto product in this research that makes the user **assert** their eligibility rather
than merely acknowledge it. Now branded "xStocks **by Payward**" (Kraken's parent).

### Scale, for calibration

`defi.xstocks.fi` reports **Total AUM $591,887,965** across **107 pages** of assets, and the
marketing site claims **640 stocks and ETFs**, **$35B+ transaction volume**, **110+ countries**, and
fractional purchase **from $1**.

For context: Anchored's live circulating float is $1.04M across 68 assets. xStocks is roughly
**570× larger**. Any competitive read on the Monad/Anchored venue has to start from that gap.

Largest individual positions: Strategy PP Variable xStock (STRCx) $139.9M · Tesla (TSLAx) $63.9M ·
Circle (CRCLx) $50.5M · SP500 (SPYx) $47.7M · MicroStrategy (MSTRx) $43.8M · NVIDIA (NVDAx) $38.3M.

### The jurisdiction interstitial — marketing site (`screens/xstocks-landing.jpeg`)

A modal on every page of `xstocks.com`, with one button, **Accept and Continue**:

> The information contained on this website is for informational purposes only and is not intended
> to market, offer, or solicit you to buy or sell any financial product directly from us or any of
> our partners. **xStocks are not intended for distribution in the United States, to any US person,
> or in any other prohibited jurisdiction.** Investing in xStocks involves risk. Backed does not
> provide investment advice; investors should seek independent professional advice before investing.
> **For a full list of prohibited and restricted countries and review of legal documentation, please
> visit https://assets.backed.fi/legal-documentation**

Pointing to a full published list of prohibited countries is better than any competitor's modal.
**But that link is itself hard geo-blocked.** Fetching `assets.backed.fi/legal-documentation` from a
restricted IP returns:

> **Access Restricted** — We are sorry, but it seems that you are trying to access our website from
> a restricted country. Backed's products are prohibited for individuals who are US citizens, US
> residents, or anyone who is otherwise taxable in the United States.

So a user in a restricted country is told to consult a list of restricted countries on a page that
refuses to load for them. That circularity is a genuine design failure, and it is the exact
situation the modal was written for.

The interstitial also **re-appears on every page navigation** rather than persisting a dismissal.

### The self-certification gate — DeFi app (`screens/xstocks-defi-dashboard.jpeg`)

`defi.xstocks.fi` uses a materially stronger modal, and this is the most important compliance UI in
the crypto half of this research:

> This webpage is a user interface (UI) providing access to on-chain data and functionality. The UI
> is provided solely as a technical tool, the use of it is entirely at your own risk, and **Backed
> Finance AG** assumes no liability for any related damages or losses.
>
> **By accessing this site, you confirm that:**
> 1. **You are not a U.S. Person as defined by applicable regulations, and you acknowledge that this
>    interface is prohibited for U.S. persons.**
> 2. You understand and accept the inherent risks of engaging with Blockchain protocols, including
>    but not limited to potential loss of some or all of your assets.
>
> For more information see our Terms of Service. **[I understand]**

The difference from every other modal in this research is the verb. Anchored's, Pharos's and
Monday Trade's language *informs*. This one makes the user **confirm a fact about themselves** —
a numbered self-certification of non-US-person status. It is still one button and still trivially
false-clickable, but it converts a disclosure into an assertion, which is a different legal and
psychological act. It also names the legal entity (Backed Finance AG) rather than a brand.

### Proof of Reserves — `defi.xstocks.fi/proof-of-reserves`

**Proof of Reserves is a top-level nav item**, alongside `Products` · `Bridge` · `Wrap` ·
**`Oracles`** · `xPoints`. Putting both PoR and Oracles in the primary nav is a strong signal.

> *"Proof of reserves enables users to verify the collateral reserves of xStocks onchain,
> reinforcing asset integrity. This gives users read-only access to our collateral accounts."*

Per asset: `In Circulation` (in token units) · `In Custody` (in **share** units) · `Value` · `Ratio`.

| Asset | In Circulation | In Custody | Value | Ratio |
|---|---|---|---|---|
| STRCx | 1,500,739.81 STRCx | 1,500,983.00 STRC | $139,951,654.92 | **100.02%** |
| TSLAx | 196,171.53 TSLAx | 196,337.00 TSLA | $63,988,191.67 | **100.08%** |
| CRCLx | 794,935.01 CRCLx | 795,399.00 CRCL | $50,490,735.42 | **100.06%** |
| SPYx | 61,375.80 SPYx | 61,695.04 SPY | $47,710,068.92 | **100.52%** |
| MSTRx | 448,832.38 MSTRx | 448,894.00 MSTR | $43,789,609.70 | **100.01%** |
| NVDAx | 176,380.57 NVDAx | 176,682.35 NVDA | $38,260,739.55 | **100.17%** |

**The ratios are not 100.00%.** They are 100.01% to 100.52% — slight over-collateralisation, exactly
what you would expect when custody holds whole shares against fractional token supply. That is more
credible than Anchored's uniform, suspiciously round 100.00% across all 68 assets. Showing the
messy real number is a trust decision.

Weaknesses versus Anchored's PoR: **no last-updated timestamp**, **no named custodian**, **no named
verifier or attestation provider**, no "how it works" explainer, no per-asset contract addresses,
and no FAQ. It is a data table with 107 pages of pagination and no narrative. Anchored's PoR page is
worse-capitalised and far better designed.

### Product surfaces

- **`xstocks.com`** — marketing + product catalogue. Dark teal/mint, tight grid, competent.
  Hero: *"The Stock Market, Onchain."* Sub: *"xStocks are 1:1 backed tokenized US equities and ETFs,
  tradeable 24/7, across chains, **by anyone in the world**."* — note that this sentence and the
  interstitial in front of it directly contradict each other.
  Stat band: **640 · Stocks and ETFs / $35B+ · Transaction Volume / 24/7 · Trading Hours /
  1:1 · Asset Backed**.
- **`/products`** (`screens/xstocks-products-list.jpeg`) — a searchable list ("Search by ticker or
  name"), rows of `TICKERx / Company xStock` with a strip of chain and venue icons per row, then
  `Information ⓘ` and `Explore →`. Alphabetical (MMMx, ABTx, ABBVx) rather than by size or
  popularity — a 640-row alphabetical list is a poor default for discovery. No price, no volume, no
  AUM on the row.
- **`/ecosystem`** — "Where to access xStocks", split into **Exchanges / Wallets / DeFi** with the
  line *"Trade them wherever you already are."* Backed does not run a venue; it runs a network, and
  the IA says so honestly.
- Naming convention: `TICKERx` (NVDAx, AAPLx, TSLAx). Compare Ondo's `TICKERon` and Anchored's
  `aTICKER`. Three issuers, three conventions, all for the same underlying — a category-level
  usability problem for anyone holding more than one issuer's tokens.
- Chains: Ethereum, Solana, BNB Smart Chain, Mantle, TON, Ink. Multi-language UI: EN / 中文 / 日本語 /
  한국어 — the only product in this research with CJK localisation.

### Trust signals

Named legal entity (**Backed Finance AG**, Switzerland). Named partner/distribution quotes with real
people and titles — Mark Greenberg (VP & Global Head of Consumer, Kraken), Emily Bao (Head of Spot,
ByBit), Amelia Daly (Head of Partnerships, Solana Foundation), Kash Dhanda (COO, Jupiter), Yoshi
Yokokawa (Co-Founder & CEO, **Alpaca** — the same broker behind Anchored). Attributed quotes from
named executives are a stronger signal than an unlabelled logo wall, and xStocks uses both.

Published documents: Terms of Service PDF, Privacy Policy PDF, `kraken.com/legal/xstocks`, and the
(geo-blocked) `assets.backed.fi/legal-documentation`.

Eligibility is stated most plainly not in the consumer flow but in the **partner** section:
*"xStocks are not available to residents of the United States, United Kingdom, Canada, Australia, or
sanctioned jurisdictions. All partner integrations are subject to eligibility review."*
The clearest statement of who cannot use the product is addressed to B2B integrators, not to users.

### Verdict

**Good:** by far the largest real book ($592M AUM, 640 assets, $35B+ volume); Proof of Reserves and
Oracles as top-level nav items; PoR showing In Circulation vs In Custody in *different units*
(tokens vs shares) with honest non-round ratios; a **self-certification** eligibility gate that
makes the user assert non-US-person status rather than just read a notice; a named legal entity;
attributed executive quotes; CJK localisation; an ecosystem page that points users to competing
venues.

**Bad:** the prohibited-country list is behind a geo-block that fires precisely for the people who
need it; the interstitial re-appears on every navigation; a hero claiming "by anyone in the world"
sits behind a modal saying the opposite; a 640-row alphabetical product list with no price, volume
or AUM per row; `/dashboard` in the nav resolves to a 404 on the main domain; and the PoR page has
no timestamp, no named custodian and no named attestation provider — the three things Anchored's
does best.

---

## 9. Superstate — `superstate.com`

Quietly the most complete fund-disclosure page in this entire research. If Centrifuge wins on
holdings depth, Superstate wins on counterparty and mechanics disclosure.

### Landing (`screens/superstate-landing.jpeg`)

Full-bleed black abstract render (folded dark material, a lens ring), headline
**"Move funds and stocks onchain"**, sub *"Superstate tokenization connects securities with crypto
capital markets, for global 24/7 access and DeFi use-cases"*. Nav: **`Issuers` · `Investors` ·
`Assets` · `About`**, with `Sign In` / `Register`.

Splitting the nav by audience — Issuers vs Investors — as the first two items is the correct IA for
a two-sided business and almost nobody else does it (Securitize does it under "Solutions", Anchored
buries it in copy). A visitor self-identifies in one click.

The hero is otherwise content-free — another abstract-render-plus-slogan. `FundOS` appears below
with no explanation.

### Asset page — USTB (`screens/superstate-USTB-asset-page.jpeg`, `screens/superstate-USTB-service-providers-eligibility.jpeg`)

`superstate.com/assets/ustb` — **Invesco Short Duration US Government Securities Fund**, with a
category chip reading **`TOKENIZED PRIVATE FUND`**. Naming the regulatory wrapper as a badge next to
the title is a small, excellent move: the user knows what kind of thing this is before reading a
number.

Four KPIs across the full width:
**Assets Under Management $954,473,177 · NAV Per Share $11.16846826 ⚡ · 30-Day Yield¹ 3.50% ·
Management Fee² ≤ 0.15%**

- NAV to **eight decimals** with a live-tick indicator.
- **Management fee as a headline KPI, next to yield.** No other product in this research puts its
  fee at the same visual weight as its yield. It reframes the page from "here is what you earn" to
  "here is what you earn and what we take".
- Both yield and fee carry footnote markers.

**Historical data** — NAV/S · AUM · Yield tabs, a period selector (90 days), and a **`Download`**
button. Downloadable time-series is unique in this set.

**Networks** — *"This fund can be held on select networks or as book-entry shares"*:

| Network | Shares | Value | Distribution | Details |
|---|---|---|---|---|
| Ethereum | 69,860,503.89 USTB | $780,234,802.19 | 81.75% | contract |
| Solana | 210,704.98 USTB | $2,353,251.87 | 0.25% | contract |
| **Plume** | 176,753.64 USTB | $1,974,067.41 | 0.21% | contract |
| **Book-entry** | 15,213,461.30 USTB | $169,911,055.65 | **17.80%** | Superstate |

Disclosing that **17.8% of the fund is held off-chain in book-entry form**, in the same table as the
on-chain balances, is a striking piece of honesty. Most tokenization products would simply not
mention the part that isn't tokenized.

**DeFi Integrations** — Aave · Ethereum · "Borrowing and lending" · 6,543,803.58 USTB ·
$73,084,260.90 · contract. Not just *where* the token is integrated but *how much of it* is sitting
there.

**USTB features** — two named mechanics with plain explanations and Read more links:
*Continuous NAV/S* ("Interest is calculated and accrues in real-time upon subscription. Redemptions
can be priced in real time.") and *Protocol mint and redeem* ("Investors can mint or redeem shares
in a single onchain Ethereum transaction.").

**About USTB** — the fact table, and it is the best in the research:

| Field | Value |
|---|---|
| **CUSIP** | **86851T204** |
| Documentation | Read more → |
| **Custodian** | **The Bank of New York Mellon** |
| **Auditor** | **PricewaterhouseCoopers LLP** |
| **NAV calculation agent** | **NAV Fund Services** |
| **Investment manager** | **Invesco Advisers, Inc.** |
| **Transfer agent** | **Superstate Services LLC** |
| **Domicile** | United States |
| **Structure** | The Fund is a series of a **Delaware Statutory Trust** |
| **Eligible investors** | **Accredited Investors and Qualified Purchasers** |
| Subscription timing | Same-day. Shares delivered immediately for orders paid in USDC (including non-business days), or same-day for USD wires received before **5pm ET**. |
| Redemption timing | Same-day. Proceeds delivered immediately (including non-business days, subject to available liquidity) for USDC payout requests, or same-day for USD if received before **1pm ET**. |

A **CUSIP for the tokenized fund itself**, **BNY Mellon** as custodian, **PwC** as auditor, and
**exact cut-off times in ET for both subscription and redemption**. Eligibility ("Accredited
Investors and Qualified Purchasers") is a labelled row in the same table, at the same weight as the
custodian — the same correct decision Centrifuge makes.

**Holdings⁴ — AS OF 07/24/2026** — the complete T-bill ladder:
`Security Name · Base Value/Cost · Maturity · Current Yield · % of Fund`, e.g.
`U.S. Treasury Bill 08/20/2026 · $64,581,414 · 20-Aug-2026 · 3.53% · 7.88%`, running 27+ rows from
July 2026 into November 2026. A reader can reconstruct the fund's duration and yield curve from the
page.

### Weaknesses

- Date formats are inconsistent within the *same column*: `30-Jul-2026`, `4-Aug-2026`,
  `06-Aug-2026` — two different day-padding conventions and mixed leading zeros in one table.
- The "Redemption timing" row overflows its cell and the closing text (`before 1pm ET`) is clipped
  at the container edge at 1440px.
- The hero is another abstract render with a slogan; `FundOS` appears as a bare label with no
  explanation of what it is.
- **No eligibility gate in the UI at all.** "Accredited Investors and Qualified Purchasers" is a
  table row; the actual check happens after `Register`. There is no interstitial, no country
  selector, no self-certification.
- Everything above is on one very long, undifferentiated scroll. There are no tabs, no anchor nav,
  and no way to jump to Holdings from the top.

### Verdict

**Good:** management fee as a headline KPI beside yield; a regulatory-wrapper badge next to the fund
name; NAV to 8 decimals with a live indicator; downloadable historical NAV/AUM/Yield; per-network
distribution **including the 17.8% held off-chain in book-entry**; DeFi integrations with balances;
a fact table naming BNY Mellon, PwC, NAV Fund Services, Invesco and the transfer agent, plus CUSIP,
domicile, Delaware Statutory Trust structure, eligible-investor class and exact ET cut-off times;
the full T-bill ladder with maturities and yields.

**Bad:** inconsistent date formats inside one table; a clipped disclosure row; a content-free hero;
an unexplained "FundOS"; no in-product eligibility gate; and no navigation within a very long page.

---

## 10. Midas — `midas.app`

The best **eligibility modal** in the entire research, and the most sophisticated attestation
tooling. A German issuer (Midas Software GmbH, Berlin) operating under an EU prospectus.

### Landing (`screens/midas-landing.jpeg`)

Navy, serif display type: **"The Standard for Onchain Investment Products"**, sub
*"Full Transparency. Instant Redemptions. Native Composability."* — three claims, each of which the
product then actually substantiates, which is rare.

**`TVL $581.55M` is rendered inline in the header, next to the logo, on every page.** A live number
in the nav bar rather than a marketing stat in a band. Nav: `Products` · **`Transparency`** ·
`Liquidity` · `Resources` · `Portfolio` · `Connect Wallet`.

Stats: **$2.3B Total Assets Minted · $46M Yield Paid Out · 41,949+ Total Investors.** Note that
$2.3B (cumulative minting) sits near a header showing $581.55M (current TVL), so a reader can see
both and tell them apart — the distinction Anchored fails to make.

**Cookie banner offers a real `Reject` next to `Accept`.** The only site in this research that does.
Securitize offers "Allow all" and nothing else.

### The eligibility modal (`screens/midas-mTBILL-asset-page.jpeg`)

**This is the single best piece of compliance UX found anywhere in this research.**

> ### Confirm your eligibility
> *This helps us show products available in your region.*
>
> **Eligibility & Jurisdiction** — The information on this website is directed only at persons who
> are resident or located in the following jurisdictions: **Austria, Belgium, France, Germany,
> Ireland, Italy, Luxembourg, Malta, the Netherlands, Poland, Portugal, Romania, Spain, and Sweden**
> (the "Permitted Jurisdictions").
>
> **No Offer or Solicitation** — […] Persons accessing this website from outside the Permitted
> Jurisdictions must inform themselves about, and comply with, any applicable restrictions […]
>
> **Exclusion of US & sanctioned persons and countries** — By proceeding, **I confirm** that I have
> read and accept the above notice and that **I am not a U.S. person**, not resident or domiciled in
> the United States or any sanctioned countries (including but not limited to Russia, Iran,
> Afghanistan, Belarus, Mali, North Korea, Syria, Venezuela, Zimbabwe, Nicaragua and Burundi) and
> not subject to sanctions imposed by inter alia the United Nations, the European Union, the United
> States of America or the United Kingdom.
>
> **[Confirm & Continue]** — *By continuing, you acknowledge and accept the above disclosure*

Four things it does that no competitor does:

1. **It is an allowlist, not a blocklist.** Fourteen named permitted jurisdictions. Everyone else
   publishes who is banned, which leaves the reader to work out by elimination whether they qualify.
   Midas states positively who the product is for. That is faster to read and legally cleaner.
2. **The subtitle reframes the gate as a benefit**: *"This helps us show products available in your
   region."* It is the same legal wall as everyone else's, sold as personalisation instead of
   exclusion. This is the best line of compliance copywriting in the research and it costs nothing
   to copy.
3. **It is a self-certification** — "I confirm that I am not a U.S. person" — not a passive notice.
4. **It names the sanctioned countries inline**, so the reader never has to leave the modal.

The weakness is the same as everywhere else: one button, no decline path, and the button is active
without scrolling.

### Asset page — mTBILL

Title `mTBILL` with a category chip **`Treasuries`**. Tabs: `OVERVIEW` · `PERFORMANCE` ·
`TRANSPARENCY` · `MORE INFO`.

KPI row: **TVL $55.49M · APY¹ 3.34% (with a 7D / 30D toggle) · PRICE $1.0680 (Today 0.01%) ·
INTEGRATIONS · NETWORKS (+2)**. A 7D/30D toggle on the APY, in the KPI itself, is a small
honesty feature — it stops the page from advertising a single cherry-picked window.

**About** — *"mTBILL is a tokenised investment strategy structured to track the performance of
short-term US Treasury Bills with maturities below 3 months. The strategy is managed and monitored
by **BlackRock and Superstate**, acting as the appointed strategy managers […] DeFi integrations
include protocols such as Morpho and Curve."*

Then, as labelled fields:
`Strategy manager` **Superstate & BlackRock** · `Issuer` **Midas Software GmbH** ·
**"Public offer under the EU Prospectus Regulation"**.

Stating the regulatory basis of the offer as a line on the asset page — next to the issuer's legal
name — is what Ondo does in a footnote and everyone else omits entirely.

Note the daisy chain this exposes: Midas's mTBILL is managed by **Superstate**, whose own USTB is
managed by **Invesco** and custodied at **BNY Mellon**. Three RWA products deep before you reach a
bank. Nothing on any of the three pages draws that chain for the user.

**Performance** — PRICE / TVL / APY chart with 7D · 30D · 90D · 1Y · ALL.

**Transparency — the Midas Attestation Engine.**

> *"The Midas Attestation Engine is the trust layer powering Midas onchain investment products. It
> transforms structured information into verifiable onchain checkpoints. These checkpoints can
> relate to financial exposure, technical state, operational processes, or any other information
> that requires public verification."*

`POWERED BY` (two partner logos) · two attestation types: **Proof of Reserve** and **Smart Contract
Integrity** · **50 Reports Published** · *Active since Jun 2026* · *Latest 05/08/2026* ·
*"Midas continuously compares expected configuration vs actual onchain state"* ·
`INDEPENDENTLY VERIFIED BY …` and then, immediately, *"Also verified by **Midas Verifier**"*.

Attesting to smart-contract configuration drift — not just reserves — is a genuinely novel trust
primitive and nobody else in this set does it. But listing "Midas Verifier" under a heading that
says **independently** verified is self-refuting, and it undercuts the section.

**Exposure** — `Updated Aug 5, 2026 · 03:06 UTC`, an **`Export CSV`** button, and a candid
disclaimer: *"Values shown are based on onchain estimates and may differ from the verified NAV
reported in the Midas Attestation Engine."* Sub-tabs: `Snapshot` · `Protocol Exposure` ·
`Asset by Chain and Protocol` · `Wallets` · `Main Positions`. Distribution across networks:
Ethereum $57.45M (99.7%) · Ethlink $119K (0.2%) · Base $35K (0.1%) · Plume $25K (0.0%).

Publishing the **wallets** holding the assets, with a CSV export, is the closest anything in this
research comes to "don't trust, verify" actually being actionable.

**Fee structure** — `MANAGEMENT 0% annual on AUM` · `PERFORMANCE 5% on yield/raw performance`, with
a Read more for the full breakdown. Two numbers, plainly stated, on the asset page.

**Smart Contracts** — `mTBILL` · `mTBILL/USD Oracle` · `Issuance vault` · `Redemption vault`, each
labelled by function. Same good practice as Centrifuge.

**Invest / Redeem widget** — `Instant` mode, You pay USDC → You receive mTBILL, and then two numbers
almost nobody publishes: **`Instant liquidity capacity $5.28M`** and **`Currently available
$4.53M`**. Telling a user exactly how much can be redeemed right now, before they deposit, is the
most honest liquidity disclosure in this research.

**Footnotes.** Three, and footnote 3 is worth quoting because it is the most candid redemption
language found anywhere:

> The redemption window displayed in the interface is **indicative and not binding**. […] A
> redemption can only be completed once the Strategy Manager has set aside the corresponding funds.
> Any latency in that step may extend the overall processing time and **is not controlled by Midas**.
> When processing occurs, the token price used may differ from the price in effect when the
> redemption is executed or the request-time price, and it **can be higher or lower than either**.

Footnote 1 similarly refuses to oversell the APY: *"APY estimate is based on a short-term period and
is provided solely for illustrative purposes. It does not reflect actual 12-month performance and is
not a reliable indicator of future returns."*

Footer carries a German **Impressum** with a physical address — Midas Software GmbH, Pappelallee
78/79, 10437 Berlin.

### Transparency page (`screens/midas-transparency.jpeg`)

**"Transparency By Default"** — *"Understand how each Midas product is built - from TVL composition
to reserves, exposure, and real-time attestations."*

**Midas TVL Composition**: a donut plus a ranked list — White Label Vaults $185.29M (31.9%) · mF-ONE
$71.57M (12.3%) · mGLOBAL $60.51M (10.4%) · mTBILL $55.49M (9.5%) · mGLO $40.28M (6.9%) · mHYPER
$38.10M (6.6%) · mSL $31.00M (5.3%) · mM1 USD ~$27M (4.7%) … with the note *"Total TVL includes both
mTokens and White Label Vaults."* Then a second section, **"Token-level transparency — Full
visibility into allocations, wallets, and positions. Check the data and verify it yourself."**

**The donut is a dataviz failure.** Twelve-plus categories are encoded in a single sequential blue
ramp plus one hatched segment. Adjacent slices are visually indistinguishable and there is no
labelling on the chart, so the only way to read it is the list beside it — which itself is confined
to a fixed-height scroll box showing 7 of ~12 rows. A categorical breakdown needs categorical
colours; this is a sequential palette doing the wrong job.

### Weaknesses

- "Independently verified by … Also verified by **Midas Verifier**" — self-verification presented
  under an independence heading.
- TVL ($55.49M) and Exposure asset value ($57.63M) disagree by ~$2.1M on the same page; the
  disclaimer acknowledges the gap but does not explain it.
- The donut chart's colour encoding, above.
- Ticker soup again — mTBILL, mF-ONE, mGLOBAL, mGLO, mHYPER, mSL, mM1 USD. `mGLOBAL` and `mGLO` are
  two different products distinguished by three characters.
- "White Label Vaults" is the single largest TVL line (31.9%) and is never explained on the
  transparency page. The biggest thing in the pie is unlabelled.
- No custodian named for mTBILL. Strategy managers (BlackRock, Superstate) are named; the custodian
  is not.

### Verdict

**Good:** the best eligibility modal in the research — an allowlist of 14 named permitted
jurisdictions, framed as *"this helps us show products available in your region"*, with an explicit
self-certification and sanctioned countries listed inline; live TVL in the header; a real cookie
Reject button; APY with a 7D/30D toggle and an honest footnote; the regulatory basis ("Public offer
under the EU Prospectus Regulation") stated on the asset page; an attestation engine covering both
proof-of-reserve **and** smart-contract configuration integrity, with 50 published reports; wallet-
level exposure with CSV export; a plain two-line fee structure; contract addresses labelled by role;
**instant liquidity capacity and currently-available redemption headroom published before you
invest**; and the most candid redemption-risk footnote in the category.

**Bad:** "independently verified" by its own verifier; two different totals for the same fund on one
page; a donut chart nobody can read; the largest TVL category left unexplained; near-identical
ticker names; and no named custodian.

---

## 11. OpenEden — `openeden.com`

`TBILL $255.15M · USDO $26.95M · HYBOND $5.75M`. Nav: `ATLAS` · **`Transparency`** · `Ecosystem` ·
`About` · `Docs` · `Sign In`.

### Double legal wall (`screens/openeden-landing.jpeg`)

OpenEden is the clearest example of **compliance-by-volume** in this research. On arrival a visitor
faces two separate legal overlays simultaneously:

1. A centred modal, **"Disclaimers & Website Terms of Service"**, containing a long scrollable block
   of terms and a single button labelled **"I, Agree"** (with the stray comma).
2. A bottom bar, independently dismissible with an ✕: *"OpenEden does not provide services or
   products in jurisdictions where the provision of such requires a license and accordingly makes no
   offer of any kind (including with respect to digital assets and/or securities) to persons from
   such jurisdictions. By continuing to view this website, you acknowledge that you are doing so on
   your own accord, without any solicitation from OpenEden."*

Two walls of legal text before the product is visible, and neither tells the user anything
actionable. That bottom-bar sentence is the least useful jurisdiction statement in this research:
"jurisdictions where the provision of such requires a license" is circular — the reader would have
to know international securities licensing law to determine whether it applies to them. Contrast
Midas, which lists fourteen permitted countries by name in the same amount of space.

Behind the walls, the disclosures are actually strong. The footer names the structure:
*"'OpenEden' is the umbrella name for a number of entities, including a **BVI regulated professional
fund** and a **Bermuda licensed digital asset business approved and registered as a segregated
accounts company**."* And it is candid about discretion: *"the products and/or services described on
this Website may not be made available to you depending on […] your jurisdiction of residence and
you meeting certain eligibility requirements **as determined in the respective sole discretion of
the relevant OpenEden entity**."* It also states plainly that *"The information on this Website […]
has not been reviewed or endorsed by any regulatory authority."*

Transparency is a top-level nav item with a per-product breakdown (USDO, TBILL, PRISM, HYBOND).

**Verdict.** Good: named regulated entities in two jurisdictions; explicit "no regulator has reviewed
this" statement; Transparency in the primary nav; per-product transparency pages.
Bad: two stacked legal overlays on arrival; a jurisdiction statement that names no jurisdiction; a
primary button reading "I, Agree"; and a hero (*"Tokenize Global Finance… unlock trillions"*) whose
copy is repeated almost verbatim two sections later.

---

## 12. Spiko — `spiko.io`

**The most important product in this research for anyone building a consumer-facing RWA product,
because it is the only one that has removed crypto from the experience entirely.**

### Landing (`screens/spiko-landing.jpeg`)

Headline: **"Money that works for you"**. Sub: *"Open your account in under 5 minutes. Earn daily
interest on your treasury. Access your funds anytime."* CTAs: `Book a meeting` and `Sign up →`.
Announcement bar: *"New: €500,000 in instant withdrawals per day, weekends included."*

Above the fold there is no wallet, no chain, no token, no "onchain", no "RWA", no "tokenized". The
product is UCITS money-market funds settled on-chain, and the on-chain part is simply not mentioned
to the user. It reads like Mercury or Qonto.

**"Open your account in under 5 minutes"** — the only product in this research that states how long
onboarding takes.

The hero product shot is the real app: `Spiko Euro · Balance 5,703,200.68 EUR · Interest earned
+€136,972.86 · **Next accrual 02:26:57** · Current Yield`. A live countdown to the next interest
accrual is a small, concrete, emotionally legible piece of UI that no crypto RWA product has.

### Trust, done as a Web2 fintech would

- **"Transparent by design: our yields are always net of fees"** — then four numbers:
  `2.57% net yield in EUR · 4.12% net yield in USD · 4.17% net yield in GBP · 0.24% net yield in CHF`,
  footnoted *"Net-of-fees rates, accrued and paid daily by the banking counterparty (BNP Paribas)."*
  **Headlining the net-of-fees yield, per currency, with the paying bank named, is the single most
  honest yield presentation in this research.** Everyone else advertises gross and buries the fee.
- *"We work with **Crédit Agricole** to keep your funds secure."* — placed immediately under the hero.
- Scale, dated and specific: `€26,654,914.30 Interest paid · €2.0B Cash on the platform ·
  €7.2B Total deposits & withdrawals`.
- Regulatory posture, in plain sentences rather than a footnote: *"Our flagship products are
  **UCITS** approved by the French regulatory authorities. Spiko is a **MiFID-authorized investment
  firm** in France, licensed to provide brokerage services."*
- *"Your funds are never on Spiko's balance sheet."*
- **Tier 1 partners named by role**: Amundi (asset manager), **PwC** (auditor), **CACEIS**
  (depositary bank, a Crédit Agricole subsidiary).
- **Verifiable licence numbers.** The footer gives the legal entity (Spiko Finance SAS, share capital
  €2,500,000), the Paris company register number (980 659 585), the registered address
  (229 rue Saint-Honoré, 75001 Paris), the **ACPR licence number 19183**, the **ORIAS registration
  23008251**, and then the line that matters: *"These regulatory authorizations can be **verified at
  www.regafi.fr and www.orias.fr**."*

Publishing your licence numbers *and* the regulator's public register so a user can check you is
matched only by Securitize's FINRA BrokerCheck link. It costs nothing and it is the highest-signal
trust element found anywhere in this research.

### Conversion and product design

- **An idle-cash calculator** in the page: pick currency (EUR/USD/GBP/CHF), enter an amount, pick a
  timeline (1 day → 12 months), and it returns *"Interest you should be earning: €64"*. An
  interactive, personalised value calculation before signup. No crypto RWA product has anything
  like it.
- The framing line above it: *"Every day your money sits idle, it's working for someone else."*
  The best single sentence of copy in this research.
- **Enterprise controls as a selling point**: multiple access levels across an organisation, 2FA on
  all critical functions, and a **"four-eyes" mode** requiring a second approver for withdrawals.
  Not one crypto RWA product mentions multi-user permissions, and every one of them is nominally
  selling to institutions.
- Products named by **currency**, not ticker: Spiko Euro, Spiko Dollar, Spiko Pound, Spiko Swiss
  Franc, Spiko T-Bills, Spiko Cash & Carry. No ticker soup.
- Segments as an explicit nav: Start-ups, SMEs, Holdings, Fintechs, **Crypto**, Real Estate,
  Freelancers, Individuals. Crypto is one segment among eight, not the identity.
- Cookie consent via Axeptio with `Let me choose` / `OK!` and a `Continue without consent` option.
- Localised: 🇫🇷 🇪🇸 🇮🇹 🇩🇪 🇳🇱.

### Weaknesses

- "Since 2024 / Since 2025 / Since 2026" repeats ~39 times in the customer-logo marquee, rendering
  as a wall of identical strings in the text layer — the logos carry the meaning and the labels are
  noise.
- CHF at 0.24% net yield sits beside EUR at 2.57% with no explanation of why; a Swiss user sees a
  near-zero number with no context.
- Almost nothing is said about what happens if Spiko fails, beyond "never on Spiko's balance sheet".

**Verdict.** Good: net-of-fees yield as the headline; named bank, auditor, depositary and asset
manager; ACPR and ORIAS licence numbers with public-register verification links; "open your account
in under 5 minutes"; a live interest-accrual countdown; an idle-cash calculator; four-eyes approval
and role-based access; currency-named products; real cookie consent; five languages.
Bad: a logo marquee that reads as repeated noise; an unexplained CHF yield; no failure-mode
disclosure.

---

## 13. Dinari — `app.dinari.com`

### The only first-run product tour in the research

(`screens/dinari-app.jpeg`, `screens/dinari-onboarding-tour-step2.jpeg`)

On first load Dinari shows a **four-step onboarding carousel** with `Skip` / `Back` / `Next` and dot
pagination:

> **Welcome to Dinari** — Trade real-world stocks as blockchain tokens on Base. Own fractionalized,
> 1:1 asset-backed dShares, 24/7, globally.
>
> **View dShares Market Data** — Browse live prices, price charts, and market activity for every
> dShare available on Dinari. *(illustrated with a product screenshot)*

Every other product in this research assumes you already know what tokenized equity is. Dinari is
the only one that explains itself before you use it, and it provides a Skip for people who don't
need it. This is a completely standard consumer-software pattern that the entire RWA category has
skipped.

Two flaws: the tour **restarts on every navigation** (it reappeared on the Transparency page), and
the illustrative screenshot inside it shows AAPL at `$274.30` while the live table behind it shows
`$311.28` — a stale marketing asset embedded in a live product.

### Market UI

Nav: `Market` · `Portfolio` · `Orders` · **`Transparency`** · `Connect Wallet`.
Market tabs: **`dShares`** / **`Alloys`**. Filters: a `1D` period selector plus `Max. Volume` ·
`Popular` · `Trending Up` · `Trending Down`.

Table columns: Name (logo + ticker + **full legal entity name**) · Market Price · Volume · % change ·
**sparkline**. Right rail: Buy/Sell, Market/Limit, `You trade` USDC → `You receive` AAPL, with
*"Amounts are estimated based on current market conditions"*, `Connect Wallet`.

Dinari uses the **raw ticker** (NVDA, AAPL, SPY, PFE, MSFT, AMD) with no suffix or prefix. So across
four issuers there are now four conventions for the same underlying — `AAPL` (Dinari),
`AAPLx` (xStocks), `AAPLon` (Ondo), `aAAPL` (Anchored). A user holding two of them in one wallet has
no way to tell whose token they hold from the symbol alone.

### "Transparency" that isn't (`screens/dinari-transparency.jpeg`)

`app.dinari.com/transparency`, headed **"Transparency — Dinari Financial Network"**, is a
**market-data quote board**: Ticker · Last Price · Bid · Ask · High/Low (24 hr), alphabetical from
`A`. Many rows show `— / —` for bid/ask, i.e. no quotes at all.

There is no reserve data, no custodian, no attestation, no audit, no legal document, and no issuer
information on the page. **Labelling a price table "Transparency" is the most misleading use of that
word found in this research** — and it is meaningful because "Transparency" is a top-level nav item,
so it is where a cautious user will click first.

**Verdict.** Good: the only first-run explainer in the category, with a Skip; brokerage-style
discovery filters including Trending Up/Down; sparklines and full legal entity names in the market
table; a clear "amounts are estimated" note on the ticket.
Bad: a tour that restarts on every page and contains a stale price; a "Transparency" page that is a
quote board with empty bid/ask columns; and a fourth incompatible ticker convention.

---

## 14. Plume — `portal.plume.org`

### Landing (`screens/plume-portal.jpeg`)

**"RWAs That Feel Just Like Crypto"** — *"Join Plume in bringing the real world to crypto"*.
`Connect Wallet` is the only CTA. Nav: `Home` · `Bridge` · `Swap` · `Stake` · `Discover` · `More`.
Below: *"Start your RWAfi journey with Plume — Swap, lend, borrow, **loop**, and earn with real
yields from institutional-grade assets"*, with category pills `Trending RWAs` · `Yield Vaults` ·
`Earn Incentives` · `Plume Assets`.

The positioning is at least honest and differentiated — Plume is not pretending to be a private
bank, it is telling crypto natives that RWAs will feel familiar. The playful cartoon-isometric art
direction backs that up and is a genuine break from the category's uniform navy-and-serif.

**But the hero illustration is the worst trust decision in this research.** The cartoon city is
populated with buildings signposted **Blackstone**, **Hamilton Lane**, **Apollo** and
**BlackRock**. Four of the largest asset managers in the world, rendered as offices in Plume's
town, with no statement anywhere of what relationship (if any) exists. A logo wall at least reads as
a logo wall; drawing another firm's name onto a building implies presence.

### Asset cards

Each card carries attribute chips — **`Audited` · `Liquid` · `Composable` · `Incentivized`** — which
is a good idea (a consistent property taxonomy across heterogeneous products) executed without
definitions: `Audited` names no auditor, and `Incentivized` — which materially means *part of this
yield is token emissions and will stop* — is never explained.

| Product | Yield | Note |
|---|---|---|
| XAUm (Matrixdock Gold) | — | TVL $60M+; *"99.99% purity LBMA gold, each token represents 1 troy oz. Stored in reputable vaults in Asia with physical redemption options"* |
| Morpho Re7 pUSD Vault | 5%+ | Re7-managed strategy on Morpho |
| Nest Alpha Vault | 10.5% | *"**Safe**, liquid yields with diversified, institutional-grade assets from **AAA firms**"* |
| Nest Basis Vault | 8% | Basis trade + tokenized treasuries |
| Mystic Finance lending | 15% | *"lend out stables to seed liquidity … to earn boosted yields"* |
| Plume Staking | 5% | native token staking |
| Plume ETH | 4.3% | native ETH LST |
| Plume USD (pUSD) | — | *"Backed by institutional grade stablecoin collateral"* |

Two serious copy problems:

- **The word "safe" is used repeatedly next to double-digit yields.** *"Safe, liquid yields"* on a
  10.5% vault, and a section headed *"**Safe**, unrestricted yields from TradFi — Start growing your
  wealth today"* above a 15% lending product. That is the most aggressive risk language found in
  this research, and it appears on the same page as an unexplained "Incentivized" badge.
- *"institutional-grade assets from **AAA firms**"* conflates a credit rating with a description of
  a company. "AAA firms" is not a category that exists.

The gold product (XAUm) is the best-described card — purity standard, unit, storage region and
physical redemption in two sentences — and notably it is the only one where the disclosure is about
the underlying rather than the yield.

**Verdict.** Good: honest, differentiated positioning ("RWAs that feel just like crypto"); a
consistent attribute-chip taxonomy across cards; a genuinely well-written gold-token description;
Bridge/Swap/Stake as first-class nav.
Bad: BlackRock, Blackstone, Apollo and Hamilton Lane drawn as buildings in a cartoon with no stated
relationship; "safe" attached to 10.5% and 15% yields; "AAA firms"; `Audited` chips that name no
auditor; `Incentivized` never explained; DeFi jargon ("loop") in the primary value proposition.

---

## 15. RealT — `realt.co`

### Landing (`screens/realt-landing.jpeg`)

**"Fractional and frictionless real estate investing"**, eyebrow *"OWNERSHIP REINVENTED"*, body
*"For the first time, investors around the globe can buy into the US real estate market through
**fully-compliant**, fractional, tokenized ownership. Powered by blockchain."*

Visually this is the oldest-looking product in the research: 2019-era corporate blue-and-orange, a
generic undraw-style vector illustration, all-caps buttons with pill outlines, and a **shopping-cart
icon in the primary nav**. It is a WooCommerce storefront — the URLs (`/my-account/`,
`/product-category/`) confirm it. Properties are e-commerce products.

*"fully-compliant"* is an unqualified absolute claim with nothing behind it on the page.

### The catalogue is login-gated

`/our-projects/` and `/marketplace/` both **redirect to `/my-account/`**. A logged-out visitor cannot
see a single property — no address, no yield, no price, no photo. This is the same failure as Maple:
the product is invisible until you have an account.

### Registration form (`screens/realt-account-login-gate.jpeg`)

Login and Register are placed side by side in two columns on one page — a dated pattern that makes
the signup form visually secondary to the login form for a page that new visitors are being funnelled
into.

Fields visible without submitting: `First Name*` · `Last Name*` · `Profession` · `Username*`
("For security purposes, your username must be unique") · `Email Address*` · `Password*`.

Two details worth recording:

- Asking for **Profession** at account creation, before any explanation of why, on a page a user was
  redirected to when they clicked "Our Projects".
- Under the email field: **"Sorry, no laposte.net, free.fr, or numericable.fr addresses."** Three
  French consumer ISP domains blocked outright, presumably for deliverability, surfaced to the user
  as a flat refusal with no alternative offered. A French retail investor with a `free.fr` address —
  a very large population — simply cannot sign up.

**Verdict.** Good: the e-commerce metaphor (cart, product pages) is arguably the most intuitive
framing for buying a fraction of a specific house, and no crypto-native product has tried it.
Bad: an entirely login-gated catalogue; a dated WooCommerce shell; "fully-compliant" as a bare claim;
Profession requested at signup with no justification; and a hard block on three French email
providers presented as "Sorry".

---

## 16. Robinhood — `robinhood.com/eu/en` (Classic Stock Tokens)

(`screens/robinhood-eu-stock-tokens.jpeg`)

The largest distributor of tokenized equities to retail, and its treatment of them is the single
most instructive thing in this research.

Headline: **"One place for all your investments"**. Sub: *"Everything you need to start investing is
here. From **Classic Stock Tokens** to crypto — buy, sell, and manage it all in one place."*
One CTA: `Get started`. Nav is two items: `What We Offer` · `Support`.

**Robinhood does not sell tokenization.** It sells "one place for all your investments" and mentions
"Classic Stock Tokens" as a product line in a list that also contains crypto. There is no
"tokenized", no chain name, no wallet, no contract address, no proof of reserve, no issuer, no
mention of blockchain above the fold. The token is the plumbing; the account is the product.

Every crypto-native RWA product in this research leads with the mechanism. The company with the most
retail distribution leads with the outcome and hides the mechanism.

Other observations:

- The site is **jurisdiction-scoped by URL** (`/eu/en/`) with a language selector, so the compliance
  boundary is expressed as routing rather than as a modal. A user never sees a legal interstitial;
  they see a version of the site built for where they are. That is the most invisible — and from a
  UX standpoint the most successful — handling of eligibility in this entire research.
- Cookie consent offers **Reject all / Accept all / Manage preferences** (Usercentrics).
- **Legibility failure in the hero:** white serif display type is set over a light-grey photograph of
  a silhouette against a bright sky. The words "investments" and "here" sit directly over the
  brightest part of the image and are close to unreadable at normal viewing distance. It is the
  worst text-over-image contrast seen in this research, on the highest-traffic page in it.

---

## 17. Web2 comparators — Fundrise, Willow Wealth (Yieldstreet), Masterworks, Moonfare, Forge

These were reviewed specifically to isolate what the non-crypto platforms do better.

### Fundrise — `fundrise.com` (`screens/fundrise-landing.jpeg`, `screens/fundrise-client-returns.jpeg`)

**"Invest in a better alternative"** — *"Build a portfolio of private assets like real estate,
private credit, and venture capital."* Email field in the hero with the exchange stated:
*"Sign up to get your custom portfolio recommendation."*

- **The hero shows the actual product.** Two phone mockups with real screens: an investment update
  ("Rental home community near Charleston, SC — This investment fits into our broader strategy to
  invest in affordably-priced rental housing across the Sunbelt"), and a portfolio view showing
  `ACCOUNT VALUE $32,163.14 · NET CONTRIBUTION $29,750.00 · NET RETURN $2,413.14`, a 2023–2026
  performance curve, and allocation rows (`Real estate 65.7% of Portfolio ▲7.4%`, `Private credit
  23.5% ▲6.6%`). A prospective user sees exactly what they will get. No crypto RWA product shows its
  own UI on its marketing page; they all show abstract renders.
- **Third-party consumer ratings as the trust signal**: *"TRUSTED BY MORE THAN 2 MILLION PEOPLE"*
  with star ratings from **NerdWallet, Apple App Store, Google Play and Investopedia**, plus a
  *"Learn more about rating details"* link. Crypto RWA products prove trust with audits and TVL;
  Fundrise proves it with independent consumer reviews and a user count.
- **"Client returns" is a top-level nav item.** The page publishes *"Advisory client returns by years
  on platform — average returns for each investor based on how many years they've been invested in
  Fundrise between 2015–2026"*, charted as **"Average +/- 1 standard deviation"**. Publishing the
  *dispersion* of investor outcomes, not just the mean, is something no product in the crypto half of
  this research does — and it is exactly the number a sceptical investor wants.
- The performance disclaimer is precisely scoped rather than generic: it states that the figures
  represent the advisory-client performance of **Fundrise Advisors, LLC under the Investment Advisers
  Act of 1940**, that they do **not** represent the Regulation A Funds' performance, and links to the
  Forms 1-A for those.
- **Letters to Investors** — dated quarterly and annual letters with substantive market commentary,
  listed on the returns page. Regular written communication from management is a trust mechanic the
  crypto set has entirely abandoned in favour of Discord.
- An **AI chatbot that labels itself as one**: *"This is Fundrise's AI-powered chatbot…"*
- An **accessibility widget** ("Enable accessibility for low vision", "Open the accessibility menu")
  — the only accessibility affordance encountered anywhere in this research.

### Willow Wealth (formerly Yieldstreet) — `willowwealth.com` (`screens/yieldstreet-willowwealth-landing.jpeg`)

`yieldstreet.com` now 301s to `willowwealth.com`, with a dismissible modal explaining the rebrand
(*"We're becoming Willow Wealth … Same team, same platform, expanded capabilities"*). Handling a
brand change with a redirect plus a one-screen explanation and an ✕ is the correct pattern.

- **Best cookie consent in the research**: `Manage Settings` / `Accept` / **`Reject All`** — three
  genuine options at equal weight. (Securitize offers only "Allow all".)
- **Education is the information architecture**: the nav is `Products` · **`Why private markets`** ·
  **`How it works`** · **`Learn`** · **`Help center`**. Three of five items are educational. Not one
  crypto RWA product in this research has "How it works" or a Help Center in its primary nav.
- The value proposition is structured as a decision, not a feature list: *"Choose your level of
  involvement — Select individual investments, access diversified evergreen funds, or let Willow 360
  Managed Portfolios build and manage a portfolio for you."* Three levels of engagement, offered
  explicitly. Every crypto RWA product offers exactly one: do it yourself.
- Scope-dated statistics: *"As of May 31, 2026. Statistics are inclusive of Willow Wealth and Cadre,
  which was acquired by Willow Wealth in 2024."*

**Two live bugs**, both on trust-critical elements:

- The headline renders as **"Diversify beyond the stock market10"** — footnote marker `10` output
  without superscript styling, so it appears as part of the word.
- The entire proof block renders as zeros: **`Total members 0K+`**, **`Invested on the Willow Wealth
  platform $0.0B+`**, **`Total paid to investors $0.0B+`**. A count-up animation that never fires,
  leaving a wealth platform advertising that zero people have invested zero dollars. This is the
  single worst live defect found in this research.

### Masterworks — `masterworks.com` (`screens/masterworks-landing.jpeg`)

**"A private community investing in art."** — *"Membership unlocks the top end of the art market.
Access exclusive events and invest in individual blue-chip works of art. **By referral only.**"*
CTA: `INQUIRE ABOUT MEMBERSHIP`.

**Masterworks converts an eligibility restriction into a status symbol.** Where every crypto product
apologises for its gate with a wall of legal text, and Midas at best reframes it as helpfulness,
Masterworks sells it: the restriction *is* the product promise. "By referral only" and "Inquire"
replace "Connect Wallet" and "I Understand". For a category whose central UX problem is that access
is restricted, this is the most valuable psychological finding in the research — the gate does not
have to read as an obstacle.

Nav is three items: `About` · **`Price Database`** · `Trading`. The **Price Database** is a public
art-market data resource — content that establishes expertise and is useful whether or not you
invest. It is the same move Forge makes with Forge Price™.

The hero is a photograph of an actual gallery interior with recognisable works on the walls. Like
Fundrise, it shows the asset rather than an abstraction.

### Moonfare — `moonfare.com` (`screens/moonfare-landing.jpeg`)

**"Private markets. Only the exceptional."** — *"Access a curated selection of private market
investments, including highly sought-after funds and hidden gems, hard to find elsewhere."*
Royal blue, large serif, one CTA (`Start investing`).

Above the headline sits a compound pill: **`Research` | Compare private vs public markets** — a
research link placed *above* the value proposition. Education outranks conversion in the visual
hierarchy.

The logo wall is **Oakley Capital, Clearlake, New Mountain Capital, Lightspeed, General Catalyst** —
these are the actual funds available on the platform, i.e. the logo wall *is* the product catalogue.
That is the legitimate version of the pattern Ondo abuses with Goldman Sachs and Plume abuses by
drawing BlackRock onto a cartoon building.

### Forge Global — `forgeglobal.com` (`screens/forge-global-landing.jpeg`)

**"Unicorn liquidity has arrived"** — *"Join the new generation of people and institutions buying and
selling private company shares."* Two CTAs: `Buy And Sell Shares` and **`Browse Companies`** — an
explicit browse-without-committing path next to the transactional one.

- A **company search box in the primary header** (`Companies…`), so discovery starts at the top of
  every page.
- A **live ticker tape of private-company prices** pinned to the bottom of the hero:
  `Nuro $8.50 ▲$0.05 (1%)` · `Stoke Space $40.00 ▼$9.92 (20%)` · `Addepar $2.55 ▼$0.73 (22%)` ·
  `6sense $3.25 ▼$0.13`. Prices for illiquid private companies, shown publicly, including large
  negative moves.
- Directly beneath it: **"What is the Forge Price™ shown above? ⓘ"** — a persistent, always-visible
  link explaining the provenance and methodology of the number being displayed.

That last element is the direct answer to Monday Trade's worst failure. Forge shows a price for an
asset whose price is genuinely contestable, and permanently attaches an explanation of where the
number comes from. Monday Trade shows three different prices for AAPL and explains none of them.

Nav: `Who We Serve` · `What We Do` · `Insights` · `About`. Consent is a single dismissible line —
*"Use of this website is subject to Forge's Terms of Use"* — with no blocking modal.

---

## 18. Coverage note

Reviewed in depth, with screenshots: Monday Trade, Anchored Finance, Pharos, Ondo, Securitize,
Centrifuge, Maple, Backed/xStocks, Superstate, Midas, OpenEden, Spiko, Dinari, Plume, RealT,
Robinhood EU, Fundrise, Willow Wealth (Yieldstreet), Masterworks, Moonfare, Forge Global.

**Not reached in this pass** — Goldfinch, Swarm, Lofty, Parcl, Republic, INX, Tokeny, Brickken,
Ostium, Polytrade, Mantra, iCapital, EquityZen. They are named here so the gap is explicit rather
than silent; nothing below is asserted about them.

---

# Cross-cutting analysis

## 1. Patterns every RWA product shares

**The three-zone asset page.** Chart or hero on the left, order/subscribe ticket docked right, tabbed
fact tables below. Monday Trade, Ondo, Centrifuge, Pharos, Midas and Dinari are the same page with
different paint. It works, it is learned behaviour from exchanges, and nobody has questioned it —
including for products (a 3-month private-credit vault, a Detroit rental house) where a candlestick
chart is meaningless.

**"Transparency" as a top-level nav item.** Anchored, Maple, Midas, OpenEden, xStocks and Dinari all
have one. The word has become a category convention, and — critically — its meaning is now
completely unstable. It variously denotes a proof-of-reserve page (Anchored, xStocks), a corporate
P&L (Maple), an attestation engine (Midas), and a market-data quote board with empty bid/ask columns
(Dinari). A user cannot predict what they will get.

**The interstitial modal on arrival.** Anchored, xStocks (twice), Midas, OpenEden (twice), Securitize
(cookies) and Plume all put a wall between the visitor and the product. Almost all of them have
**exactly one button** — "I Understand", "Accept and Continue", "Confirm & Continue", "I, Agree",
"Allow all". There is no decline path anywhere in the set, and in every case the button is active
before the text has been scrolled.

**Cumulative metrics presented as size.** Anchored's "$41,193,678 Total Issuance" against a $1.04M
live float; Midas's "$2.3B Total Assets Minted" against $581.55M TVL; xStocks' "$35B+ Transaction
Volume"; Pharos's "3B Testnet Users". Lifetime throughput and current assets are rendered in the same
typeface at the same size. Only Midas puts both on screen in a way that lets a reader tell them
apart.

**Ticker mangling as the naming convention.** `aAAPL` (Anchored), `AAPLx` (xStocks), `AAPLon` (Ondo),
`AAPL` (Dinari), `NVDAx`/`NVDAon`/`aNVDA`. Four issuers, four schemes, one underlying. In vaults it
degenerates further — VRPC-Weekly, VRPC-SemiYearly, BTCvp, bfBTC, GPCI, pALPHA, APC3M, tulPRWA,
mGLOBAL vs mGLO. The category has no shared symbology and the cost lands entirely on users holding
more than one issuer's paper.

**Yield as the headline, fee in the footnote.** Every crypto product except Superstate and Midas
leads with a yield number and puts the fee somewhere else — a docs page, an expandable, or nowhere.
Spiko is the only product in the entire research that headlines the **net** yield.

**Connect Wallet as the universal front door**, with email/social login appearing as a secondary
option (Monday Trade) or a separate product (Anchored, Ondo, Maple, Securitize). The account-based
products are consistently the ones with real compliance obligations.

**Audit badge as trust proxy.** "Audited by X" appears everywhere; a linked report appears on
Anchored (2 PDFs), Pharos (SlowMist), Centrifuge (24+) and Midas. Plume shows an `Audited` chip that
names no auditor at all.

## 2. Where they are uniformly weak

**Nobody explains what the price *is*.** Monday Trade shows three different AAPL prices on one
screen with no labels. Ondo is the only crypto product that splits "Token Price" from "Underlying
Asset Price" and labels both. Forge — a Web2 platform pricing genuinely illiquid private shares —
attaches a permanent "What is the Forge Price™?" explainer to its ticker. This is the category's
single largest unaddressed comprehension gap, and it sits on the one number every user looks at.

**No product tells you what happens when it fails.** Not one page in this research explains the
insolvency waterfall in plain language. "Bankruptcy remote: Yes" (Ondo) and "bankruptcy-remote
accounts" (Anchored, Spiko) are asserted as boolean facts. Nobody says: *if the issuer fails, here is
who holds your asset, here is who you claim against, here is how long it takes, here is what you can
expect to recover.* Maple's Transparency page publishes its own revenue and buyback history and
contains no delinquency or default data at all.

**Empty states teach nothing.** Monday Trade's Corporate Action tab is column headers and "No
Records / Connect Wallet". Its Portfolio PnL chart renders an empty 0–100 axis. Maple and RealT show
nothing whatsoever before signup. The moment a user is most curious and least committed is the moment
these products are most silent.

**Fees are the least visible number in the category.** Anchored's fee schedule lives on a docs page
while the mint widget shows `--`; "Third Party Fee" is never defined anywhere. Centrifuge's expense
ratio is a row in a table below the fold. Only Superstate (headline KPI) and Midas (two-line block on
the asset page) treat fees as first-class.

**Stale and contradictory data ships to production.** Anchored: $100,000 vs $90 minimum on two live
docs pages; an "Open" SpaceX IPO whose trade date passed two months ago; a GitBook boilerplate FAQ;
Ondo's slugs still in Anchored's URLs. Centrifuge: `Min: 1 USDC` beside `500,000.00 USD`. Ondo: a
recommendation rail showing $26.44 and $88.15 for the same asset. Willow Wealth: `0K+ Total members`.
Dinari: a tour screenshot with a stale price.

**Density without hierarchy.** Ondo's asset page renders "Dividend Yield" and "Bankruptcy Remote" at
identical weight; Superstate's is one continuous scroll with no anchor navigation. These pages
contain excellent information and give the reader no help deciding which of forty facts matters.

**Mobile is an afterthought, except where it isn't.** Monday Trade's mobile layout is materially
better than its desktop — but its chart has no visible x-axis at all and is clipped by the sticky
Buy/Sell bar. The institutional products (Centrifuge, Superstate, Securitize) are built for desktop
and it shows.

**Chat widgets and consent bars cover content.** Anchored's "Toni" bubble sits on top of asset cards;
Ondo's cookie panel covers an asset card; Securitize's cookie banner occupies 250px of every page.

**Accessibility is absent.** Across ~21 products, exactly one — Fundrise — offers any accessibility
affordance. Monday Trade's entire header runs at ~10px grey-on-black. Robinhood's EU hero sets white
serif over a bright sky.

## 3. How the compliance / eligibility step is handled across the set

This is the most important section, so it is treated in full.

### The six mechanisms actually observed

| # | Mechanism | Who uses it | What the user does |
|---|---|---|---|
| 1 | **Nothing** | Monday Trade, Pharos Harbor, Centrifuge (front-end), Superstate (front-end), Ondo (front-end) | Connects a wallet and transacts |
| 2 | **Passive notice modal** | Anchored, OpenEden, xStocks (marketing site) | Clicks one button acknowledging information |
| 3 | **Self-certification modal** | **xStocks DeFi app**, **Midas** | Asserts a fact about themselves ("I am not a U.S. Person") |
| 4 | **Server-side geo-block** | Anchored (IP-triggered), `assets.backed.fi` (hard block) | Is refused, and cannot proceed |
| 5 | **Account + KYC/KYB with human review** | Anchored (issuer side), Securitize, Maple, Superstate, Spiko, RealT | Registers, submits documents, waits for a compliance decision |
| 6 | **Jurisdiction-scoped product** | **Robinhood** (`/eu/en/`), Spiko (EU) | Sees a version of the product built for where they are, and never encounters a gate |

### The structural finding: the gate is on the wrong side of the market

Anchored's own documentation prohibits 22 jurisdictions including the entire United States and
Canada, restricts the product to professional/qualified investors, requires KYC or KYB with
documentary proof, applies PEP and sanctions screening with a 50% beneficial-ownership look-through,
runs a **manual human compliance review**, and — on one page — sets a **$100,000 minimum first mint**.

Monday Trade, where those same tokens actually trade, asks for **nothing**. No country, no
attestation, no checkbox, no interstitial. The entire eligibility surface is one clause of 10px grey
text under a wallet list, and it contains a typo ("Private Policy").

**This is the category's defining structure, not an Anchored-specific bug.** Centrifuge draws it
explicitly on one page — a 500,000 USD KYC'd fund share above, a 1,000 USD permissionless "deRWA"
note below. Maple splits it into a gated institutional app and a "Maple Open Access" link in grey.
Ondo, Superstate and Centrifuge all disclose eligibility beautifully and enforce none of it in the
interface. The primary market is hard-gated because the law requires it; the secondary market is
open because a token is a token.

The consequence for anyone building here: **the compliance disclosure and the compliance enforcement
live in different companies' products, and no UI in the category connects them.** A user on Monday
Trade has no path from the asset page to Anchored's eligibility list, its proof of reserves, its
audits, or its fee schedule. The Issuer field is a link, and it is the only bridge.

### What good looks like, ranked by what was actually observed

1. **Midas — reframe the gate as a service.** *"Confirm your eligibility — this helps us show
   products available in your region."* An **allowlist** of 14 named permitted jurisdictions rather
   than a blocklist, sanctioned countries named inline, and an explicit "I confirm that I am not a
   U.S. person". Same legal effect as everyone else's modal, completely different emotional
   register, and materially more informative.
2. **Ondo — put the restriction inside the order ticket.** The Regulation S / 1933 Act text sits
   directly under the Connect Wallet button on the asset page, at the moment of decision, not on a
   docs page. It is the only product in the research that does this.
3. **Centrifuge and Superstate — make eligibility a field in the fact table.**
   `Eligibility: Non-US Professional Investors`, `Domicile: British Virgin Islands (BVI)`,
   `License / regulator: BVI Financial Services Commission (FSC)`, `Structure: BVI professional
   fund` — rendered at the same visual weight as APY, in the table the user is already reading.
   Superstate does the same with `Eligible investors: Accredited Investors and Qualified Purchasers`
   next to `Custodian: The Bank of New York Mellon`.
4. **xStocks — make the user assert, not acknowledge.** A numbered self-certification of non-US-person
   status, naming the legal entity (Backed Finance AG).
5. **Securitize — express the wrapper as information architecture.** Splitting the catalogue into
   Private Funds / Public Stocks / Alternative Assets / **Registered Funds** tells a US investor
   which shelf they can reach without a single word of legal text.
6. **Robinhood — make the gate invisible by scoping the product.** `/eu/en/` is a different site with
   different products. No modal, no checkbox, no disclosure fatigue. The compliance boundary is the
   URL.
7. **Masterworks — sell the restriction.** "By referral only" as the value proposition. The only
   product in the research where the gate reads as desirable.

### What bad looks like

- **The circular block.** xStocks' modal directs users to `assets.backed.fi/legal-documentation` for
  the full list of prohibited countries — and that page is itself hard geo-blocked. Anyone in a
  restricted country is sent to a page that refuses to load for them.
- **The unactionable statement.** OpenEden: *"OpenEden does not provide services or products in
  jurisdictions where the provision of such requires a license."* Names no jurisdiction. The reader
  cannot self-assess.
- **Compliance-by-volume.** OpenEden stacks a full ToS modal and a jurisdiction bar simultaneously.
  Anchored puts a four-section notice in front of every route. Users are trained to click through.
- **Gating the risk document behind the risk process.** Anchored's interstitial points to the "Token
  Terms and Conditions and Risk Disclosure Statement available in the Anchored investor portal" —
  which requires completed KYC to reach. You must qualify before you may read what you are
  qualifying for.
- **Contradicting yourself across 200 pixels.** Anchored's IPO hero (*"Just connect your wallet,
  subscribe with stablecoins"*) rendered directly behind a modal saying access is limited to
  Qualified Investors with mandatory KYC/AML. xStocks' *"tradeable 24/7, across chains, by anyone in
  the world"* behind a modal listing who may not use it.
- **Selling compliance and shipping none.** Pharos markets "Integrated ZK-KYC / AML modules",
  "programmable AML at the protocol layer", "built-in compliance" — and Pharos Harbor has no
  eligibility gate of any kind. Nothing in the product uses zk-KYC.
- **Consent that offers no choice.** Securitize's cookie banner has one button: "Allow all".

### The two things nobody does

- **Nobody tells you the outcome of the check.** Not one product says "based on what you told us,
  here is what you can and cannot access". Midas comes closest by promising to *show products
  available in your region* — but the modal is a single Confirm button, so no input is actually
  taken.
- **Nobody tells you how long KYC takes.** Anchored: "our compliance team has reviewed" with no SLA.
  Securitize: a three-step diagram with no duration and **no progress indicator anywhere in the flow**.
  Spiko is the sole exception in the entire research, and it is a Web2-styled product: **"Open your
  account in under 5 minutes."**

## 4. What the Web2 platforms do better than the crypto ones

1. **They show the product, not a metaphor.** Fundrise's hero is two phone screens with a real
   portfolio ($32,163.14, net contribution, net return, allocation rows). Masterworks' is a
   photograph of a gallery wall. Crypto's heroes are a stock skyline (Ondo, Securitize), an abstract
   render (Superstate), a flat blue parallelogram (Pharos), or a cartoon city (Plume). A prospective
   user of a crypto RWA product cannot see what they would be looking at.

2. **Education is the information architecture.** Willow Wealth's nav: `Why private markets` ·
   `How it works` · `Learn` · `Help center`. Moonfare puts a `Research | Compare private vs public
   markets` link *above* the headline. Masterworks' nav is one third `Price Database`. Not one crypto
   RWA product in this research has "How it works" or a help centre in its primary nav; the closest
   equivalent is "Docs", which is written for integrators.

3. **They publish outcome dispersion, not just averages.** Fundrise charts advertised returns as
   *"Average +/- 1 standard deviation"* by cohort year. The crypto set publishes a single APY,
   sometimes without saying whether it is target or realised (Pharos's table mixes both, with
   inconsistent capitalisation).

4. **Third-party consumer proof.** NerdWallet, App Store, Google Play and Investopedia star ratings
   with a "rating details" link. Crypto proves trust to auditors and other crypto people; Web2 proves
   it to consumers, using sources consumers already use.

5. **Regular written communication from management.** Fundrise's dated "Letters to Investors" with
   real market commentary, sitting on the returns page. The crypto set replaced this with Discord and
   X, which are not archives and not attributable.

6. **They offer levels of engagement.** Willow Wealth: pick individual investments, buy a diversified
   evergreen fund, or hand it to a managed portfolio. Every crypto RWA product offers precisely one
   mode: do it yourself.

7. **Consent and privacy are handled properly.** Willow Wealth (`Manage Settings / Accept / Reject
   All`), Robinhood (`Reject all / Accept all / Manage preferences`), Spiko (Axeptio with "continue
   without consent"), Midas (`Reject` / `Accept`). Securitize — an SEC-registered broker-dealer —
   offers "Allow all" and a greyed "Show details".

8. **Accessibility exists at all.** Fundrise ships a low-vision mode. Nothing else in this research —
   crypto or Web2 — offers anything.

9. **They price the number they show.** Forge's `What is the Forge Price™ shown above? ⓘ` is
   permanently attached to its live private-market ticker. Monday Trade shows three unexplained AAPL
   prices.

10. **Interactive value before signup.** Spiko's idle-cash calculator returns a personalised
    "interest you should be earning" figure from three inputs, before an account exists. Fundrise
    offers a custom portfolio recommendation for an email. The crypto products offer a Connect Wallet
    button.

11. **They make the restriction feel like status.** "By referral only" (Masterworks), "Only the
    exceptional" (Moonfare), "curated and vetted" (Willow Wealth). Crypto makes the identical
    restriction feel like a legal threat.

12. **They state onboarding duration.** "Open your account in under 5 minutes" (Spiko). Nobody in
    crypto tells you how long KYC takes.

**Where crypto is genuinely ahead, and it is worth being precise about it:** live per-asset proof of
reserve with on-chain verification (Anchored, xStocks, Midas); security-level holdings published
publicly (Centrifuge's CUSIPs, Superstate's T-bill ladder); per-chain supply distribution; contract
addresses labelled by role; instant redemption with published liquidity capacity (Midas); a
protocol's own P&L, treasury and buyback history (Maple); and $1 minimums (Ondo) against Moonfare's
and Masterworks' membership thresholds. No Web2 platform in this set publishes anything as granular
or as frequently updated as a good crypto proof-of-reserves page.

## 5. Best screenshots

Ranked by what they demonstrate, with full paths under
`C:\Users\prate\cleanverse\research\10-uiux\screens\`.

**Compliance / eligibility — the core question**
1. `midas-mTBILL-asset-page.jpeg` — the best eligibility modal in the category: a named allowlist of
   14 jurisdictions, self-certification, sanctioned countries inline, framed as *"this helps us show
   products available in your region"*.
2. `anchored-app-ipo-access.jpeg` — the "Qualified Investors / mandatory KYC" notice rendered
   directly over a hero reading *"Just connect your wallet, subscribe with stablecoins"*. One image,
   the whole contradiction.
3. `xstocks-defi-dashboard.jpeg` — numbered self-certification of non-US-person status, naming
   Backed Finance AG.
4. `monday-trade-connect-wallet-drawer.jpeg` — the entire eligibility surface of a live tokenized-
   equity venue: one line of 10px grey text containing a typo.
5. `ondo-asset-page-NVDAon.jpeg` — Regulation S / 1933 Act restriction printed inside the order
   ticket, under the Connect Wallet button.
6. `centrifuge-service-providers-eligibility.jpeg` — `Eligibility`, `Domicile`, `Structure` and
   `License / regulator` as ordinary rows in the fund fact table.
7. `superstate-USTB-service-providers-eligibility.jpeg` — `Eligible investors: Accredited Investors
   and Qualified Purchasers` sitting beside `Custodian: The Bank of New York Mellon` and
   `Auditor: PricewaterhouseCoopers LLP`.

**Trust surfaces**
8. `anchored-por-asset-cards.jpeg` — per-asset proof-of-reserve cards: legal entity name, 100.00%
   ratio, three chain addresses, In Circulation vs In Custody, USD value. Best-designed PoR in the
   research — and the five-figure values quietly reveal the real size of the book.
9. `anchored-proof-of-reserves-FULL.jpeg` — the complete PoR page: status pill, live timestamp,
   custodian and verifier named, How It Works, Verify Independently, real FAQ.
10. `maple-transparency-page.jpeg` — a historical AUM curve stacked by product, on a page that also
    publishes the operator's revenue, net interest margin, treasury and buyback history.
11. `midas-transparency.jpeg` — TVL composition; also the clearest example of a categorical
    breakdown ruined by a sequential colour ramp.
12. `pharos-vault-transparency-tab.jpeg` — a "Transparency" tab containing one audit link, and
    `Custody & Security: SlowMist` listing an audit firm in the custodian field.

**Asset pages worth copying**
13. `ondo-tokenholder-protections-legal-docs.jpeg` — Tokenholder Protections with daily *and* monthly
    attestation links, a $1 minimum, and seven downloadable legal documents including an FMA-approved
    base prospectus.
14. `centrifuge-pool-detail-JAAA.jpeg` — AUM, token price to six decimals, APY and a **AAA credit
    rating** in one header row; six substantive tabs.
15. `superstate-USTB-asset-page.jpeg` — management fee as a headline KPI beside yield; NAV to eight
    decimals; downloadable historical data.
16. `pharos-harbor-asset-page-404.jpeg` — APY decomposed into deposit / rewards / performance fee,
    capacity vs deposits, named risk curator, dated lockup lifecycle. (Also: the URL returns 404.)

**Failure modes**
17. `pharos-proof-momentum-stats.jpeg` — "3B Testnet Users" and "8M - $52M" under a heading that says
    **Proof**.
18. `yieldstreet-willowwealth-landing.jpeg` — a wealth platform whose trust block renders
    `0K+ Total members`, `$0.0B+ invested`, `$0.0B+ paid to investors`.
19. `securitize-buidl-asset-page.jpeg` — the world's flagship tokenized fund reduced to a title and
    "Restricted Access · submit an inquiry".
20. `dinari-transparency.jpeg` — a page titled "Transparency" that is a quote board with empty
    bid/ask columns.
21. `monday-trade-portfolio-empty-desktop.jpeg` — an empty PnL chart, "Legacy Perp Margin" in the KPI
    row, and a half-rendered wallet drawer stuck on the right edge.
22. `plume-portal.jpeg` — BlackRock, Blackstone, Apollo and Hamilton Lane drawn as buildings in a
    cartoon town.

**Web2 comparators**
23. `fundrise-landing.jpeg` — real product screens in the hero plus NerdWallet / App Store / Google /
    Investopedia star ratings.
24. `fundrise-client-returns.jpeg` — client returns by cohort year with ±1 standard deviation.
25. `spiko-landing.jpeg` — net-of-fees yield in four currencies as the headline, Crédit Agricole
    named under the hero, and an idle-cash calculator further down.
26. `masterworks-landing.jpeg` — "By referral only" as the value proposition.
27. `forge-global-landing.jpeg` — a live private-company ticker with a permanent
    *"What is the Forge Price™ shown above?"* explainer.
28. `robinhood-eu-stock-tokens.jpeg` — the largest retail distributor selling "one place for all your
    investments" and never mentioning tokenization; also the worst text-over-image contrast in the
    research.

**Mobile**
29. `monday-trade-rwa-MOBILE-full.jpeg` — mobile materially better than desktop, with a sticky
    Buy/Sell bar — and a chart with no x-axis, clipped by that bar.
30. `monday-trade-rwa-MOBILE.jpeg` — the "Phantom Wallet is Ending Monad Support" full-screen
    interstitial (effective 12 August), which is both good state-communication and a live ecosystem
    risk for anything built on Monad.
