# Twitter / X findings — main-thread collection

> **Cross-check completed 2026-08-05.** The treasury figures circulating on X were verified
> directly against [rwa.xyz](https://app.rwa.xyz/treasuries) and hold up. Primary data:
> USYC $3.0B · BUIDL $2.7B · USDY $2.2B · iBENJI $1.7B · JTRSY $882.0M · JLTXX $797.0M ·
> USTB $774.2M · WTGXX $764.9M · BENJI $720.8M · CUMIU $550.8M, then a tail to ~$75M.
> Visible entries sum to ~$15.7B, consistent with the $16.2B claim. **The top four issuers
> alone hold $9.6B.**
>
> Note rwa.xyz treats **stablecoins as a separate class, excluded from the RWA total**:
> USDT $188.4B · USDC $71.6B · USDS $6.5B · DAI $4.6B · USDe $4.1B · USD1 $4.0B · PYUSD $2.7B.
> Any comparison of "RWA" against "stablecoins" must respect that boundary.

Method: Chrome MCP, logged-in session (@prateekhh), DOM extraction. `twitter-cli` is dead
(every `api.x.com` endpoint 404s) — see `_raw/TOOLING-NOTES.md`.
Collection started 2026-08-05. All figures are as-quoted by the source; treat as claims to
verify against rwa.xyz and DefiLlama, not as established fact.

---

## Hard market numbers being circulated (Jul–Aug 2026)

| Metric | Value | Source | Date |
|---|---|---|---|
| Total on-chain RWA value | **$36.8B** | [@MATHEW_KINZY](https://x.com/MATHEW_KINZY) (Brickken paid partnership) | Aug 3 |
| Total on-chain RWA value | **$37.45B** | [@skygecko_](https://x.com/skygecko_/status/2084269061358158222) | Aug 3 |
| "Represented assets" | **$419B** | @skygecko_ | Aug 3 |
| RWA holders | **1.59M, up 53% in 30 days** | @skygecko_ | Aug 3 |
| RWA holders | 1.35M+ | @MATHEW_KINZY | Aug 3 |
| Growth trajectory | $4.66B (2024) → $11–14B (early 2025) → $36.8B (mid 2026) | @MATHEW_KINZY | Aug 3 |
| RWA past | "$36B onchain, powered by heavy financial instruments rather than speculation" | [@vsntoken](https://x.com/vsntoken/status/2084271760405373413) | Aug 3 |

The 53%-in-30-days holder growth is the single most striking number found so far. Two
independent accounts give ~$37B total within a day of each other, so the magnitude is
probably right even if the exact figure is not.

## RWA value by chain — league table

[@RWAFoundation_](https://x.com/RWAFoundation_/status/2083123629479387513), Jul 31 2026,
by distributed asset value:

| Chain | Value |
|---|---|
| Ethereum | $17.1B |
| BNB Chain | $5.2B |
| Solana | $3.6B |
| Stellar | $3.1B |
| Avalanche | $1.9B |
| Liquid BTC | $1.3B |
| zkSync | $957.3M |
| Arbitrum | (truncated in capture — re-pull) |

**Monad does not appear in this league table.** That is a significant absence and worth
confirming — it means Monad has effectively no measured RWA value as of end-July 2026.

## Distribution is beating issuance

[@stacy_muur](https://x.com/stacy_muur/status/2084539086594081195), Aug 4, top-10 platforms
by number of RWAs listed:

1. **Robinhood — 1,912**
2. alpha_ledger — 1,425
3. MercadoBitcoin — 847
4. xStocksFi — 644

Her framing: *"Robinhood now has more RWAs than Ondo, Dinari, and every other tokenization
platform. That's crazy, considering it only launched stock tokens last summer."*

This is an important signal. The winner on asset count is a **retail brokerage**, not a
crypto-native tokenization protocol — and it got there in ~12 months. Consumer distribution
appears to matter more than tokenization infrastructure.

Related: @skygecko_ flags **Binance bStocks** (tokenized equities, "already seeing massive
traction") and **Robinhood Chain** as the things that changed the RWA story "more in the
last few months than in the previous few years."

## Monad state of play

**[@be_kindplss](https://x.com/be_kindplss), "TL;DR: The Monad Economy: 8 Months In"**, as of late July 2026:

- Total Value Locked (including borrows): **over $1.4B**
- DeFi TVL: **over $770M**
- **~3.5M transactions per day** across **150+ apps**
- Stablecoin market cap: **over $550M**
- (a "Real-World" line item was truncated in capture — re-pull this thread in full)

**[@MondayTrade_](https://x.com/MondayTrade_), Aug 3** — the most directly relevant tweet found:

> "No one is talking about RWAs on @monad. So this is your weekly reminder that you can trade
> tokenized stocks on Monad with Monday Trade."

Link: `app.monday.trade/#/rwa`. Only 23 likes / 445 views — genuinely low engagement, which
corroborates their own claim that nobody is paying attention. **Monday Trade is a direct
incumbent for tokenized equities on Monad and must be examined.**

Monad's own account (@monad) published an article "The Monad Economy is Growing" on Jul 27.

## Read-through so far

- RWA is growing fast and the growth is in **financial instruments** (treasuries, MMFs,
  equities), not in the long-tail physical assets most hackathon projects target.
- **Monad is absent from the RWA league table** while carrying $1.4B TVL — a gap between
  general activity and RWA activity specifically.
- There is exactly one visible RWA product on Monad (Monday Trade, tokenized stocks) and it
  is getting almost no attention.
- The category leader by asset count is Robinhood — a distribution-first player.

## Cleanverse has no X presence at all

Searched `cleanverse OR "A-Pass" OR clevrpay` (top) and `cleanverse` (people). Results:

- **No Cleanverse account exists on X.** The people-search for "cleanverse" returns 41
  accounts, all dry cleaners and cleaning companies (Music Cleaners, Astonish Cleaners,
  Dunwell Dry Cleaners…). No crypto/fintech account.
- The only relevant mention in the entire top-results set is
  [@0x_beni_](https://x.com/0x_beni_/status/2084621956905570610) (Aug 4) — a hackathon
  aggregator listing "Cleanverse Build: Trusted Assets" alongside WEEX AI Wars and
  Brainwave 2026. A directory listing, not organic discussion.

For a company positioning itself as the trust layer for on-chain finance, zero social
footprint is a material fact. Everything Cleanverse claims about itself is currently
unverifiable through community signal.

## The compliant-DeFi competitive set on X

Searched `("permissioned DeFi" OR "compliant DeFi" OR "KYC DeFi") min_faves:15`.
The results are dominated not by criticism but by **infrastructure incumbents** — which is
itself the finding. Two matter directly:

**1. Pharos Network — the closest direct competitor found so far.**
[@circle](https://x.com/circle/status/2037514979776311446), Mar 27 2026:

> "USDC and CCTP are coming soon to @pharos_network! This brings the world's largest
> regulated stablecoin and secure crosschain settlement infrastructure to Pharos, a layer-1
> network built for tokenized RWAs, institutionally-compliant DeFi, stablecoin payments."

A purpose-built L1 for exactly the thesis Cleanverse+Monad is pursuing — **with Circle's
official USDC and CCTP support**, which Cleanverse does not have. 382 likes / 24K views.
Needs a full teardown.

**2. XRPL Permissioned DEX — the same primitive, shipped a year earlier.**
[@RippleXDev](https://x.com/RippleXDev/status/1938000031912722874), Jun 2025:

> "Big unlock for institutional DeFi on XRPL: the Permissioned DEX… It will allow regulated
> players to trade on XRPL's DEX using verified credentials, enabling KYC-gated FX swaps,
> stablecoin flows, and more."

Credential-gated trading at the protocol layer, live since mid-2025. Directly comparable to
the CVI-gated model. Note XRPL/Stellar sit at $3.1B RWA in the league table above.

**3. The counter-current is loud.** [@defiapp](https://x.com/defiapp) markets with
"No gas. No signature. No bridge. **No KYC.**" — "no KYC" is used as a *feature* in consumer
crypto marketing. Any compliance-native consumer product is swimming against this.

Also seen: **Arc** (@arc) running a GCC build challenge on cross-border payments, SME finance
and trade workflows — adjacent competitive surface.

## The sceptic search returns almost no scepticism — which is the finding

Searched `(RWA OR tokenization) (overhyped OR scam OR "doesn't work" OR useless OR failed OR
nobody) min_faves:30`. Expected criticism; got almost entirely **bullish** content that had
merely used the word "nobody" ("nobody is talking about these 7 tokens"). RWA discourse on X
is close to uniformly promotional. There is no organised bear case being argued at scale.

Two implications: (a) the sceptic case has to be sourced from Reddit, long-form articles and
post-mortems rather than X; (b) the absence of public criticism is itself a risk signal for a
category this large.

### The one real failure case found: MANTRA ($OM)

[@Jeetburner](https://x.com/Jeetburner/status/1911509749574557978), Apr 2025 — an open letter
to @MANTRA_Chain, @_RichardTeng and @cz_binance:

> "I invested $3,500,000 into your RWA token, $OM. That investment is now worth barely
> $200,000, a drop of over 90%. My intention was to support the future of RWAs. I conducted
> thorough due diligence, and the supposed partnership with…"

MANTRA positioned itself as an RWA/compliance chain and is listed as a live project in the
current hackathon field's competitive set. **This is the largest RWA-branded collapse on
record and needs a full post-mortem** — what was actually claimed, what the partnerships
really were, what the token did, and what the aftermath has been. Assigned to the Web2
psychology and protocol-landscape workstreams.

### Other figures circulating

- Stablecoins in circulation: **$300B+** ([@Rifat_EE](https://x.com/Rifat_EE/status/2068583023956885532), Jun 21)
- RWA volume: **$31–42B** (same source) — consistent with the ~$37B figures above
- [@RWAFoundation_](https://x.com/RWAFoundation_), Jul 7: *"Nobody paid attention to RWA
  tokenization when the term coined itself in '22-'23. Half of TradFi still thought RWA meant
  risk-weighted assets, not real-world assets."*

## Tokenized treasuries are ~44% of the entire RWA market

[@KobeissiLetter](https://x.com/KobeissiLetter/status/2084658081896505659), Aug 4 2026:

> "Onchain investors are piling into tokenized US Treasuries. Total onchain Treasury funds
> now have a record high market cap of **$16.2 billion, up +77% year-to-date**. But, why?
> The growth is being driven by a surge in demand to earn a yield onchain by using US
> Treasury Bills as…"

Against a ~$37B total RWA market, **tokenized treasuries alone are ~44% of everything**.
The category is far more concentrated than the headline number suggests. Any claim that "RWA
is $37B" should be read as "one product — on-chain T-bill funds — is $16B, and everything
else combined is ~$21B."

Ondo is executing hard on distribution rather than issuance:
- **USDY deployed to BNB Chain** ([@BSCNews](https://x.com/BSCNews/status/2084622649364214016), Aug 4)
- **USDY listed on PancakeSwap** ([@Ondo](https://x.com/Ondo), Aug 4) — putting a yield-bearing
  note into a mainstream retail DEX

Pattern consistent with the Robinhood finding above: the winners are competing on
**reach and distribution**, not on tokenization technology.

## Monad Foundation's own posture

[@monad_dev](https://x.com/monad_dev/status/2080638638560530686), Jul 24 2026 — Monad's
official developer account promoting the hackathon directly:

> "Cleanverse Build: Trusted Assets Hackathon is coming Aug 8-9, supported by Monad
> Foundation. Build projects across two tracks: • Real-world asset tokenization • DeFi
> applications using identity tools. **16,000 aUSDC** in prizes. Register by Aug 7, 23:59 UTC"

Two details worth noting:
1. The Monad Foundation relationship is **real and publicly endorsed**, not a logo-drop.
2. **Prizes are denominated in aUSDC** — the Cleanverse A-Token, not plain USDC. Winners are
   paid in the compliance-gated asset, which means the prize itself requires an A-Pass to
   receive and move. Worth confirming operationally.

Related context on Monad's programme cadence: **Moltiverse Hackathon**, Feb 2026, a 2-week
sprint with **$200k in prizes**, run with @naddotfun, @withAUSD and **@paradigm**. The
Cleanverse hackathon is comparatively small ($16k), which positions it as a partner-led
programme rather than a flagship Monad event.

Monad leadership visibility: [@monad](https://x.com/monad/status/2072000512707244132) hosted
@ethereumJoseph (Consensys founder/CEO, Ethereum co-founder) with **@KeoneHD (Co-Founder and
GM, Monad Foundation)** on Jun 30 — "where the future of money is headed, AI, and the new
@metamask Money Account." Worth pulling the full conversation for what Monad says it wants.

## Still to pull

- Full @be_kindplss Monad thread (the "Real-World" line was cut off)
- Arbitrum figure from the RWA Foundation league table
- Cleanverse mentions on X (any at all?)
- Compliant/permissioned DeFi — the criticism side, not the marketing
- Tokenized treasuries: Ondo, BUIDL, BENJI, USDY discussion
- RWA scepticism and failure post-mortems
- Monad Foundation people and what they say they want built
