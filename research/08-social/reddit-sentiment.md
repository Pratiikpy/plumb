# Reddit sentiment: RWA, tokenization, and compliant crypto

**Research-only.** Data and verbatim quotes. No recommendations, no conclusions drawn about what to build.

**Method.** Reddit `rdt` CLI (authenticated read-only, account `Leading_Thanks_6208`). Four sweeps —
111 searches in total: 38 global keyword searches, 45 subreddit-scoped searches across the 15 named
subreddits, and 28 follow-up searches on platform names and specific objections. **2,541 unique posts
surfaced; 120 threads opened and read in full with comments sorted by `top`.** Collected 2026-08-05.
All scores and comment counts are as of collection date. Quotes are verbatim including typos,
emphasis and profanity — sanitising them would destroy the signal. Full thread inventory in
Appendix A; full search corpus in Appendix B.

**r/Monad exists** and is covered in §9.1. r/RealEstateInvesting returned zero results for `RWA`,
`tokenization` and `KYC` — its coverage here comes from r/CommercialRealEstate, r/RealEstateAdvice
and r/opendoor instead.

**Notation.** `<N>` before a quote is that comment's score. Indentation = reply depth.

---

## 0. Where the signal is real and where it isn't

Before the themes, a bluntness note on source quality, because it changes how much weight each
subreddit's output deserves.

**Genuine discussion, low shill density:**
- **r/Buttcoin, r/CryptoReality** — hostile-by-charter, but the *factual* reporting is often the
  earliest and most accurate. The RealT collapse was covered here months before crypto subs noticed.
- **r/CommercialRealEstate, r/RealEstateAdvice, r/opendoor** — professionals with no token bags.
  The most technically damaging objections to tokenized real estate come from here.
- **r/wallstreetbets, r/eupersonalfinance** — no RWA agenda; they evaluate tokenized products as
  financial instruments and are savage about counterparty risk.
- **r/defi** — mixed. The self-post questions ("is anyone actually investing in…") draw real answers;
  the link posts draw shills.
- **r/CryptoCurrency** — genuine on *negative* news and on KYC. Heavily astroturfed on "which RWA
  project" questions.

**Shill-dominated, treat as marketing not sentiment:**
- **r/RWATimes** — 158 posts in the corpus, essentially all from `u/rwatimes`, an automated bot
  posting rwatimes.io articles with a machine-generated "Characteristics Score" block. Near-zero
  organic comments. This is a content farm, not a community.
- **r/Hedera, r/algorand / r/AlgorandOfficial, r/XRP, r/Ripple, r/Stellar, r/Vechain, r/cardano** —
  every RWA thread is a chain-tribal "we are #1 in RWA by [metric that flatters us]" post. Consistent
  pattern: developer-activity rankings, ecosystem TVL screenshots, no user experience reports.
- **r/solana** — RWA posts are almost exclusively TVL milestone announcements ("$3.4B+ total value",
  "#1 network by RWA holders", "$1B in tokenized equities volume in a single week"). High score, low
  comment count, no first-person usage.
- **"Which RWA project should I buy" threads anywhere** — reliably brigaded. See §11 for a worked
  example where the same three tickers are repeated by accounts with no other activity.

A structural observation: across the whole corpus, **posts about RWA *price* and *TVL* outnumber
posts about RWA *usage* by roughly an order of magnitude**, and the ratio is worse in chain-specific
subs. Threads that ask "is anyone here actually using this" consistently get a handful of real
answers and a lot of silence.

---

## 1. What people say they WANT from RWA

The demand-side asks cluster into five things. Ranked by how often they recur.

### 1.1 Yield that isn't crypto-native risk

The single most-repeated genuine want. People want T-bill yield without leaving the wallet.

> **r/CryptoMarkets — "What are the most promising RWA projects right now?"** (2025-08-26, 35 pts,
> 129 comments) — https://www.reddit.com/r/CryptoMarkets/comments/1n0hx3d/
>
> `<4>` u/TTCrypto_info: *"RWA that actually work today are the boring ones: tokenized T-bills and
> clean credit. I'm most bullish on Ondo (USDY/OUSG), Mountain Protocol (USDM), Superstate (USTB) and
> Franklin/BlackRock's on-chain funds for treasury yield; plus Maple and Centrifuge for
> under-collateralized/asset-backed credit… Big caveat: the **product** can be great while the
> **token** doesn't capture value—check whether fees/flows accrue to ONDO/MPL/CFG or just to the
> underlying instruments. My DD checklist: redemption rights and custodian, KYC/whitelists,
> auditor/attestations, chain integrations (lending/DEX collateral), issuance/unlock schedule, and
> real revenue—not just 'TVL.'"*

> `<8>` u/FishUnlikely3134: *"Ondo's a solid pick for tokenized T-bills; also keep an eye on the
> regulated stuff like BlackRock BUIDL, Franklin BENJI, and Superstate USTB—**not 'tokens,' but real
> assets with real redemptions**… I skip 'metaverse real estate' plays and filter for clear value
> capture (protocol fees tied to volume), audits, KYC/regs, sane unlocks, and enough liquidity to
> exit."*

Note the distinction both of them draw unprompted: **the real asset with a redemption right** versus
**the governance token named after it**. That distinction recurs everywhere and is the closest thing
to a consensus sophistication marker in the corpus.

### 1.2 Access to things retail is legally locked out of

The accredited-investor rule is a live, repeated grievance — arguably the strongest *pull* motive
in the entire corpus, and notably it is a grievance about **law**, not about technology.

> **r/ethtrader — "95% of Americans are not allowed by law to invest in start-ups…"** (2018-01-31,
> 667 pts, 207 comments) — https://www.reddit.com/r/ethtrader/comments/7u8wyu/
>
> Title quote: *"95% of Americans are not allowed by law to invest in start-ups. Only 'accredited
> investors' are entitled to do so, but you can buy lottery tickets all day long."*

> **r/CryptoCurrency — "Having it where only accredited investors can invest makes as much sense as
> prostitution being illegal"** (2022-09-22, 30 pts, 45 comments) —
> https://www.reddit.com/r/CryptoCurrency/comments/xl3pn7/

> **r/ethtrader** (2024-01-28, 35 pts, 45 comments) —
> https://www.reddit.com/r/ethtrader/comments/1ad6qdm/
>
> Title quote: *"Only accredited investors (ie Rich People) get access to the blue part. So retail
> has limited access to the most dynamic and highest return parts of [the market]"*

And the same energy from the r/wallstreetbets side when Robinhood shipped SpaceX/OpenAI tokens:

> `<269>` u/Due_Fennel_8965: *"The fact that EU citizens can buy American private companies before
> Americans is wild. Pretty sure this will change soon."*
> — r/wallstreetbets, https://www.reddit.com/r/wallstreetbets/comments/1lod7vc/

### 1.3 24/7 markets and instant settlement

Mentioned constantly but almost always by *announcement* posts rather than users. Where users do
raise it, it's second-order to yield. The one place it lands as a genuine want is European retail
locked out of US ETFs by MiFID/PRIIPs:

> `<62>` u/Ill_Bill6122: *"How any sane EU lawmaker and regulator can pretend to believe this is safer
> than outright letting EU residents buy/sell US ETFs, is a mystery to me. Mifid 2 and 3 really need
> to take a step back, put more trust into retail investors, and allow them to participate in
> regulated financial markets, rather than forcing most to use OTC products."*
> — r/eupersonalfinance, https://www.reddit.com/r/eupersonalfinance/comments/1lp2z0m/

### 1.4 Collateral utility — using the RWA inside DeFi

This is the want that separates "I could just buy the ETF" from "I want it on-chain". It appears
mostly among people already deep in DeFi.

> `<6>` u/Crypto-4-Freedom: *"RealT real estate, offers tokenized fractional real estate, which gives
> a weekly rent pay out with a decent APY. **And you can put those tokens up for collateral and borrow
> against it.**"* — r/defi, https://www.reddit.com/r/defi/comments/1lqgx83/

And the counter-data, from a report post in r/defi:

> **r/defi — "Only 10% of tokenized RWAs are actively used as DeFi collateral - new report breaks
> down why the other 90% is idle"** (2026-05-21, 14 pts, 17 comments) —
> https://www.reddit.com/r/defi/comments/1tk1g41/

### 1.5 Fractional access to real estate specifically

Real, but the demand is consistently voiced by people who then discover the product doesn't do what
they thought (see §3 and §7).

> **r/CryptoHelp — "Rwa Tokenization real estate"** (2026-03-13, 4 pts, 7 comments)
> *"Is it possible to tokenize my house and sell it 50%(still own it) onchain on some platform where
> people buy tokenized real estate where I can get cash from it? Is there allreaady something like
> this on the market?"* — a clean statement of the retail supply-side want.

---

## 2. What they distrust, and the specific objections

### 2.1 "Solution in search of a problem" — the most common objection, by far

> **r/CryptoCurrency — "Since RWA seems to be the trigger these days…"** (2024-04-03, 126 pts, 222
> comments) — https://www.reddit.com/r/CryptoCurrency/comments/1bv4ygc/
>
> `<19>` u/goofytigre: *"I'll probably get down voted for this, but I'll repeat what I've heard more
> than a few times: **Most of the time, blockchain technology is a solution in search of a problem.**
> There are some very real use cases for it, but most of the time it is used not because it solves a
> problem, but rather for the novelty of using the technology."*

> `<4>` u/jps_: *"Stripped of romance, 'Tokenization of RWA' is another way of representing assets.
> And it turns out that humans have had thousands of years to invent such systems. Prior to inventing
> blockchain, we can already buy and sell part of the contents of a container ship while it's
> mid-ocean. We exchange title to condos, and buy four seven-millionths of a factory quite routinely.
> From the Internet. Sure, maybe all of this *could* run on a blockchain. But it clearly can also run
> on whatever it's already running on. What isn't clear is that the cost we'd save by putting it all
> on a blockchain isn't outweighed by the rent we'd have to pay to the folks running the blockchain -
> not to mention figuring out who's going to foot the bill to convert every single Bloomberg terminal
> everywhere to reference blockchain instead of whatever infrastructure it currently references."*

The strongest technical form of the objection, and the top-voted critical chain in that thread:

> `<10>` u/TripleReward: *"As you said: many ideas dont make any sense to further explore. Because
> whats the sha512-hash of a building or a banana? The idea died at this point. Its plainly impossible
> (people claiming otherwise are either clueless or lying). Yet people try every few years since like
> 2016 to come up with supply chain tracking or ownership management with blockchains. And … as we see
> - it never materializes. Why? **You cant do that trustlessly.** Blockchain is about trustless and
> final data publishing. If your use case cant do that, it's not a legit use case for blockchain tech
> and using blockchains does not add any benefits, but adds transaction fees, needlessly. Also
> **ownership can be changed by courts almost in every jurisdiction. You can't do that on blockchains,
> without fundamentally breaking blockchain tech.** So why use blockchains, if its the wrong tool for
> that problem?"*
>
> `<10>` u/seridos (reply): *"Yeah exactly this. People talking about ownership claims on blockchain
> even though that's actually not what you want at all for claiming ownership? **What you want is your
> ownership to be recognized by the Central authority that can actually enforce it.** Otherwise what
> happens when you get hacked? Do you still own it or do you not? What if you still officially own it
> but now you no longer have control of the ownership token? It's kind of doing the opposite of what
> you want ownership to do."*

And the pro-experimentation rebuttal that also got upvotes, for balance:

> `<9>` u/psufb: *"It's really weird how crypto people immediately dismiss potential applications with
> 'you can do that without the blockchain' or 'no one would ever use this'. Like how do you think all
> of our technology innovation happens? It starts with an idea, a problem to solve. A ton of ideas
> never wind up seeing the light of day, but some do and push things forward"*

> `<23>` u/CrimsonFox99: *"My take on RWAs in general is that, sure, blockchain may not be required,
> but even if administrations/companies could do something on a global scale to fix these issues
> (which they probably don't have the reach to do), they have shown minimal interest in doing so.
> That being the case, why not let the blockchain folks have a crack at things with new tech to see
> if they can cause a stir. What's the harm, and who knows, something good might come out of it."*

### 2.2 "The real-world problems don't disappear"

> `<3>` u/Shichroron: *"Because they are off chain with all the problems of the real world."*
> — r/defi, "Why has RWA tokenisation not become huge yet?", 2024-04-12,
> https://www.reddit.com/r/defi/comments/1c2cbku/

> `<2>` u/Fit-Register4451: *"this is the part people underestimate — once you wrap real-world assets
> into a token, you're still exposed to all the same operational risks underneath. taxes, management,
> legal issues… none of that disappears just because it's on-chain. if anything **it gets harder to
> track for retail**"* — r/CryptoReality on the RealT collapse,
> https://www.reddit.com/r/CryptoReality/comments/1s0qwnh/

### 2.3 The oracle / physical-digital air gap

> **r/defi — "The 'Oracle Problem' for RWA is currently unsolved. Most protocols are just Multisigs
> with a PDF."** (2026-01-05, 10 pts, 28 comments) — https://www.reddit.com/r/defi/comments/1q4pptw/
>
> OP: *"We treat RWA tokens like immutable assets, but the underlying physical collateral is mutable.
> If a house is tokenized on-chain, but the owner sells the physical deed offline 5 minutes later, the
> on-chain token becomes unbacked (a 'zombie asset'). Currently, most protocols rely on a manual DAO
> vote or a multisig to update this status. This introduces a dangerous latency (T+days) where the
> token trades on false premises."*
>
> `<2>` u/re-xyz: *"This is a real issue and i think you're right that **most RWA designs quietly
> reintroduce trust through governance or ops.** One thing i've found interesting is treating RWAs less
> like -onchain representations of assets- and more like onchain representations of risk exposure!
> that framing changes where the oracle problem actually sits"*
>
> `<2>` u/Shichroron: *"That's a great idea. You can take it one step further and **simply remove the
> on chain part.** If you have an off chain central DB everyone trusts, just updated this one"*
>
> OP conceding the point: *"Valid point. If the goal was just 'record keeping', a SQL database beats a
> blockchain every time. Faster and cheaper. But the goal here is Composability and Global Settlement…
> We can't bypass the government (courts/land registries) for physical stuff. **They are the ultimate
> database.**"*

### 2.4 Liquidity is marketed and doesn't exist

> **r/defi — "RWA 'Liquidity' is mostly a lie. I wrote a script to prove it."** (2025-12-30, 12 pts,
> 27 comments) — https://www.reddit.com/r/defi/comments/1pzi26v/
>
> OP: *"Take Red Swan for example: The Website: Screams '24/7 Liquidity' and 'Buy/Sell Anytime' in
> huge font. The ToS (which nobody reads): Explicitly admits **'There is currently no active secondary
> market' and 'no guarantee of a buyer'.** My script flagged this contradiction immediately. It's
> basically a 'Liquidity Trap'. They are wrapping a traditional, slow Broker-Dealer in a 'DeFi'
> frontend… TL;DR: Don't trust the H1 headers. Ctrl+F the footer for 'Secondary Market' before you
> lock your ETH up."*
>
> Same OP on permissioned standards: *"I'm currently running a deep scan on the ERC-3643 (T-REX)
> standard, and the IdentityRegistry logic is basically a hard-coded gatekeeper. **If the 'predefined
> exit' requires an on-chain ID that the issuer can revoke at any time, is it actually a DeFi exit, or
> just a permissioned withdrawal request?**"*
>
> `<2>` u/0xSmartMoney: *"The most common and well established trick of a fraudster is 'filtering the
> naive upfront'… If you are subscribing the term 'RWA' which literally is less tangible than the
> ex-prince of Nigeria concept and connecting your wallet to the $b platform… then… believe you get
> where I am heading with this… Don't be naive…"*

The professional real-estate version of the same objection:

> `<7>` u/DA2710: *"It's a good idea but the marker for LP positions isn't liquid enough to make a
> difference how it's presented."*
> `<6>` u/aselinger (reply): *"Right? **Should I buy this token for $79,000? It pays 0.624% of profits
> on a class b office building in Omaha, Nebraska.**"*
> — r/CommercialRealEstate, https://www.reddit.com/r/CommercialRealEstate/comments/1s8tntc/

### 2.5 "This is just a REIT / ETF / CFD with extra steps"

This exact framing appears in at least a dozen threads across r/CommercialRealEstate,
r/wallstreetbets, r/eupersonalfinance, r/Buttcoin, and r/Bogleheads.

> `<13>` u/First-Ad-7960: *"Another great example of **reinventing the wheel (a REIT)** with crypto BS
> and then just turning it into a scam."* — r/Buttcoin on the WSJ RealToken investigation,
> https://www.reddit.com/r/Buttcoin/comments/1vak5x5/

> **r/Buttcoin — "What is the value of tokenizing anything? Also, partial ownership of real estate
> has been possible for centuries."** (2025-08-24, 57 pts, 93 comments) —
> https://www.reddit.com/r/Buttcoin/comments/1mz8djq/
>
> `<36>` u/folteroy (OP): *"**The dipshit cryptobro has never heard of a tenancy in common. Tenancy in
> common allows for owning unequal amounts of a piece of real estate with others. When one dies, the
> interest is passed down to one's heirs. Tenancy in common has existed for centuries in English common
> law.**"*
> `<12>` u/BumbleSlob: *"**People thinking tokenization is revolutionary have literally no idea what a
> security and securitization is lol.**"*
> `<5>` u/LovecraftInDC: *"I record my property transactions in a big ledger run by the county with my
> wife."*
> `<6>` u/Nopants21: *"**Reinventing things that already exist but in a less secure, more resource
> intensive, and generally worse way is the core of the cryptobro lifestyle.**"*

> `<11>` u/daveirl: *"What is this nonsense? You can always buy US stocks in Europe, you've always
> been able to do fractional either via CFD or fractional shares more recently. What's new here and
> what is 'tokenised'"* — r/eupersonalfinance

> `<5>` u/Marcogi97: *"Yes obviously we can already do that. Robinhood will sell you a certificate
> that you are buying part of their shares, not the actual shares… **Imagine it like buying an apple
> at the supermarket for 1 euro, or buying a certificate from me standing outside the supermarket
> telling that you own an apple.**"*

### 2.6 Distrust of the specific promoters

> `<14>` u/9_DavyJones_9: *"'Known scammers are saying this is the next big thing, should we all buy
> in???'"* — r/CommercialRealEstate, replying to a post noting Grant Cardone was pushing tokenized RE

> `<12>` u/WesternCzar: *"Just like NFTs, great idea for those pushing it."*

> `<11>` u/gaelorian: *"**I haven't met a lawyer that thought this stuff passed the smell test for
> safe investment**"*

> `<5>` u/Time-Carpenter4122: *"Run"*

---

## 3. "Do I actually own anything?" — the legal-enforceability objection

**Frequency: this is the #1 objection in every non-crypto subreddit and a top-3 objection in crypto
subreddits.** It appears in essentially every thread about tokenized real estate or tokenized
equities that has more than 20 comments. It is the objection that has *never* been answered to the
satisfaction of the thread — in the entire corpus I found no thread where a defender of RWA
tokenization successfully closed this argument against a determined objector.

The argument has three distinct forms.

### 3.1 "The ledger can be perfect and still be a lie" (the record-vs-reality form)

The single most articulate statement of it in the corpus, on the WSJ RealToken investigation:

> **r/Buttcoin — "'RealToken', a Cryptocurrency Real Estate Company That Trapped Thousands of
> Investors | WSJ"** (2026-07-30, 36 pts, 13 comments) —
> https://www.reddit.com/r/Buttcoin/comments/1vak5x5/
>
> `<9>` u/Leprecon: *"> found that not only were hundreds of homes in disrepair, but that RealToken
> paid investors from properties that were vacant or that they did not even own
>
> But how is this possible? If the blockchain contains a perfect unhackable immutable record that says
> the company owns a property, how could it possibly be the case that they don't own the property in
> real life? Did some master hacker hack the blockchain?
>
> Seriously though, it is very funny to have a perfect digital record that you proudly proclaim is
> rock solid, which is based on pure fantasy because whoever is in charge of maintaining the digital
> record is just plain lying. **Almost as if the problem isn't the digital record, but the real life
> asset and the people making claims about it. No amount of technology is going to change that.**"*
>
> `<3>` u/Leprecon (developing it): *"Yeah and **the fundamental judge of ownership is the legal
> system.** Even if a digital entry on a blockchain somewhere says you own a car, that doesn't matter
> if a judge says someone else owns the car. **The problem of who owns a thing is a legal problem, not
> a technological problem.** So in this case I am sure the digital record was spotless. But whoever
> added things to the digital record just lied and added houses that weren't theirs. You aren't
> trusting an infallible digital technology. **You are trusting some nameless guy who adds stuff to the
> digital record willy nilly.** Thats always the problem. An actual person needs to ensure that the
> digital record corresponds with reality… And this is always the step crypto companies care about the
> least, because **it exposes that their product is still entirely based on trusting them, and not some
> abstract algorithm or smart contract.**"*

### 3.2 "Who holds title, and what happens at refinance/sale?" (the operational form)

Comes from real-estate professionals and is the form crypto people most often cannot answer.

> **r/CommercialRealEstate — "thoughts on 'tokenized real estate' equity structure trending right
> now"** (2026-03-31, 11 pts, 60 comments) —
> https://www.reddit.com/r/CommercialRealEstate/comments/1s8tntc/
>
> `<4>` u/gravescd: *"**If the actual ownership - the title - is tokenized, then are all the token
> holders actually taking title? How could a property ever sell or refi if it requires everyone to
> sign? If it's just the equity fund that's tokenized, then this basically an unregistered
> security.**"*
>
> `<3>` u/ImInstance (OP, on capital calls): *"and on top of this, **how are 'token holders' going to
> contribute to capex**"*
>
> `<3>` u/werdna480: *"I don't understand why he can't just create the secondary market without the
> need for tokens. Any potential buyer is still going to need to be in compliance for being
> accredited… but feels like he could just set up a system for his current investors to market their
> stake to new investors without tokens."*
>
> OP's framing of the regulatory-arbitrage suspicion: *"I would presume to initially fund the deal,
> equity does have to be raised from accredited LPs, and then once the ownership is 'converted' into
> tokens, the accredited LPs can then pawn off their tokens on the marketplace to non accredited
> buyers? Without approval of the gp? **I give it one mainstream blow up before regulation wipes the
> possibility completely.**"*

### 3.3 "You own a claim on a company, not the asset" (the counterparty form)

Dominant in the tokenized-equities threads. This is where r/wallstreetbets and r/eupersonalfinance
carry the argument.

> **r/wallstreetbets — "OpenAI says Robinhood's tokens aren't equity in the company"** (2025-07-02,
> 1,186 pts, 153 comments) — https://www.reddit.com/r/wallstreetbets/comments/1lqk5hj/
>
> `<49>` u/haze_from_deadlock: *"It's not a scam, it's a bet. **You are entering into a bet with
> Robinhood about the valuation of OpenAI. Robinhood is your counterparty. If Robinhood enters BK, you
> will be legally counted amongst Robinhood's creditors.** If OpenAI's valuation goes to the moon, you
> get paid and Robinhood eats a loss. This is comparable to how betting on the Baltimore Ravens at
> DraftKings does not actually give you any equity in the Baltimore Ravens company."*
>
> `<70>` u/Pale_Prompt4163 (reply, higher-scoring than the parent's premise): *"Well, since OpenAI
> isn't publicly traded, and you can't trade the tokens themselves, and, additionally, **Robinhood can
> terminate the contract at will, Robinhood determines the price, you can buy or sell the tokens
> exclusively from or to them. That's just a scam with extra steps.**"*
>
> `<66>` u/bamaboy1217: *"To be clear this would be fine but that doesn't appear to be what it is.
> Hood has a stake in a special purpose vehicle that has a stake in open ai. The tokens provide
> indirect exposure (whatever that means) since they track the spv's price of open ai. **The tokens
> are not redeemable nor do they represent shares of openai.** It seems to be more like a made up
> stable coin that tracks the price of openai shares according to hood's spv though even then you
> can't redeem them for a share so it's even more magic crypto shenanigans than normal."*
>
> `<30>` u/Fragrant-Employer-60 (reply): *"Yeah that's a lot of trickery, they know what they're doing.
> **99% of people buying these will not have any idea what the tokens actually represent, and I think
> that's by design lol.**"*
>
> `<10>` u/jnads: *"Yeah the issue is what Robinhood is NOT disclosing. They already revealed there is
> a no transfer clause in the shares. So you don't own them and will never own them. Finally there
> might be a right for OpenAI to buy back those shares at a certain future price (meaning they are
> actually convertible bonds). If they do that **you might own shares in an SPV that owns nothing**
> (other than a fixed value pile of cash). OpenAI could also reclassify the shares into less valuable
> shares."*
>
> `<62>` u/defnotIW42: *"**Derivates have underlyings. The token got nothing.** RH claims to use
> private equity from a SPV but i couldn't find any proof"*
>
> `<15>` u/314314314: *"**Blockchain was supposed to be cutting out the middleman. What robinhood is
> doing is adding itself as middleman and then wrapping it up with Blockchain.**"*

The defence, for balance — it also got real upvotes:

> `<96>` u/foulpudding: *"No they aren't stock. But Robinhood did explain how they were different…
> When you buy shares of AAPL at your broker, you don't hold those physical shares in your pocket,
> your broker holds them for you. You have a contract where the broker pinky swears that the stock
> belongs to you… With this new Robinhood stuff, it's just like that, but with crypto added in… Is it
> a scam? I don't know, nobody outside Robinhood knows. But on the surface, it's no more a scam than a
> traditional broker is."*

> `<44>` u/meepstone: *"They didn't lie, whoever is the person controlling the X account doesn't
> understand anything. Robinhood owns the shares, they sold tokens of thesharea to customers. The
> customers don't own the actual share, Robinhood still does but it sold the shares as a token to the
> customer… Most people don't understand what's happening either apparently and didn't watch the video
> explaining it so everyone is a moron in the comments"*

And the r/eupersonalfinance version, which is the cleanest lay-statement of counterparty risk in the
whole corpus:

> `<105>` u/Unbundle3606: *"Does 'tokens' mean certificates? To be clear, **you're not buying those US
> ETFs or stocks, you're buying a contract with Robinhood where they promise to give you the same
> growth (or loss) as the original securities. But you don't actually own the securities. This
> introduces a counterpart risk in case Robinhood goes down.**"*
>
> `<23>` u/mullacb: *"This is pretty salient point when you remember that **Robinhood had to get an
> overnight cash injection at the height of the gamestop fiasco because it couldn't meet its own margin
> call at DTCC.** TL;DR: Robinhood has had liquidity issues in the past."*
>
> `<19>` u/FarTruck3442: *"It's US company. It's Robinhood. It's t0k3n system. **Anything else to keep
> people from even bothering to check their website? If anything goes wrong, then you are left with
> worthless t0k3ns.**"*

Also flagged in the same thread and largely unremarked elsewhere — the loss of investor-protection
schemes:

> OP (u/pedrofintech): *"**No investor-comp scheme here (unlike real shares under EU rules). If
> something blows up, what happens?**"*

### 3.4 The NFT-precedent form

> `<3>` u/NenAlienGeenKonijn: *"It's the glaring issue with NFT's that they absolutely didn't want to
> talk about back then: Sure, you can mint an NFT, pointing it to an online image… But this doesn't
> stop anyone minting another NFT that points to the exact same asset, since it's literally just a
> text field. **Now you have 2 'owners'.**"*

> `<23>` u/Fresh_Wax: *"NFT's all over again"* — r/wallstreetbets on Robinhood tokenized shares

---

## 4. Attitudes to KYC and permissioned DeFi

**This is the loudest, most emotionally charged theme in the entire corpus.** The KYC threads are
the highest-scoring threads I found on any topic in this research: 4,645 pts / 561 comments; 1,578 /
829; 1,080 / 278; 939 / 383; 827 / 634. Nothing about RWA yields or tokenization TVL comes within an
order of magnitude of that engagement.

The hostility is **not** primarily "I want to launder money". It decomposes into six distinct and
mostly practical arguments, listed here by frequency.

### 4.1 Data-breach risk — the most cited reason, and the least ideological

> **r/CryptoCurrency — "I set out to write a piece on why KYC is good, and after researching, I
> realized it's fucking horrible."** (2022-03-25, 939 pts, 383 comments) —
> https://www.reddit.com/r/CryptoCurrency/comments/to7iy6/
>
> OP: *"First, there's a data breach; once a hack happens on all KYC data, the amount of info they
> will get would be astounding. They could literally take your ID and sell them to identity thieves if
> they don't use them themselves. The second is that all of that information you supply **can be used
> against you without a warrant**… Third, people have to go through a lot of fucking shit to provide
> the necessary assets for KYC, and some people don't have the means to do that."*
>
> `<125>` u/_Commando_: *"When crypro. com asked me to provide a **birth certificate** for address
> verification u know the level of bs KYC does and exactly that reason if they get a data breach
> you're giving away a lot of personal information you shouldn't have."*

> `<50>` u/nelusbelus (answering a sincere "why are people so against KYC?"): *"Honestly, the biggest
> point is **not having to trust someone with your sensitive info. It wouldn't be the first time that a
> database is breached and your data is all out on the streets.** If you're selling relatively unknown
> crypto then you probably will be using a small exchange or a dex. No reason to give some sketchy
> small exchange access to that info. I did do KYC on the exchanges I trust…"*
> — r/ethereum, https://www.reddit.com/r/ethereum/comments/rs0no2/

Corroborating incident in the corpus:
> **r/ethereum — "A fake ICO had 15,000+ people's KYC in a public WordPress directory…"**
> (2019-04-04, 261 pts, 38 comments) — https://www.reddit.com/r/ethereum/comments/b9jdd1/

### 4.2 Exclusion — "KYC is used to gatekeep me out"

This is the argument that matters most for a compliant product, because it comes from people who
would comply if compliance let them in.

> `<29>` u/[deleted]: *"My personal distaste for KYC is that **as a US Citizen its often used to keep
> me out of platforms.** Binance, FTX, Huobi, OKEx to name a few used to be available to everyone in
> the world until they started doing KYC and now US Citizens are no longer able to use the platform.
> Now those platforms have more features than their US counterparts as we get 'protected' from things
> like layer 2 onboarding and lending crypto for interest… **Platforms that do KYC ultimately use it as
> a way to gatekeep certain people out of crypto. That goes against one of the core tenets of crypto:
> accessibililty.**"* — r/ethereum, https://www.reddit.com/r/ethereum/comments/rs0no2/

> `<50>` u/[deleted]: *"KYC also allows discrimination based on your data. **Imagine being a Russian
> right now getting sanctioned to hell for a war you had nothing to do with.**"* — r/CryptoCurrency,
> https://www.reddit.com/r/CryptoCurrency/comments/to7iy6/

The related grievance in tokenized products specifically — being told you're the wrong nationality
after the fact:

> `<6>` u/Technical-Wallaby: *"CoinGecko had a Learn & Earn for MANTRA. I cashed in some candies to do
> it, but after connecting my wallet to the dApp, I kept seeing: **'The products and services on this
> website are not intended for individuals in your location. Nothing on this website is intended to be
> constructed as a solicitation of any individual in your location.'** I opened a support case with
> CoinGecko and never heard back."*

### 4.3 Ideological — "this is the opposite of what crypto is for"

> **r/CryptoMarkets — "Satoshi's vision was create a tool where the government couldn't have monetary
> control. Instead we're over here willingly agreeing to KYC and passport photos."** (2022-11-17, 115
> pts, 42 comments) — https://www.reddit.com/r/CryptoMarkets/comments/yxdoa9/
>
> OP: *"We love to paint these CEXs as 'evil' but they're technically just doing their job. **I'd say
> WE'RE the dumb ones for willingly agreeing with them and giving them our full details down to the
> passport photos.**"*

> `<45>` u/moneronald: *"**Legend has it that every time it rains, it's Satoshi lamenting the perversion
> of his vision.** This is exactly what crypto is not supposed to be. But of course it had to integrate
> into the financial system to survive and go mainstream… I personally hate KYC too"*

> `<25>` u/vattenj: *"**Cash never require KYC, so should cryptocurrency.** Money should not become a
> tool to facilitate transaction tracking, thus become a political weapon against people. Of course
> money could be used to facilitate criminal activities, but so does a knife, and **buying a knife does
> not need KYC**"*

> `<12>` u/Jumpy_Climate: *"Crypto had the chance to liberate people from the criminal fiat system.
> Instead it's turned into KYC on-ramp and off-ramp, taxable, and trying to scam the next person behind
> you with your shitcoin. **It's sad for those of us who understand what it could have been.**"*
> — r/defi, "Why does it feel like crypto is striving away from Non-KYC" (2025-07-07, 19 pts, 51
> comments), https://www.reddit.com/r/defi/comments/1ltyt1x/

### 4.4 Political / regulatory fury

The Warren-bill thread is the purest sample. Note the tone: this is not a product objection, it is
tribal politics.

> **r/CryptoCurrency — "Sen. Elizabeth Warren just introduced an anti-crypto bill that seeks to force
> KYC on nodes, wallets and validators. This is insane"** (2022-12-14, 827 pts, 634 comments) —
> https://www.reddit.com/r/CryptoCurrency/comments/zltz76/
>
> `<134>` u/002timmy: *"LOL!!! **Yeah, I'm not running a Bitcoin node and KYC'ing everyone who
> transacts.** Good luck with that"*
> `<83>` u/johnnyb0083 (reply): *"The point is to make it illegal, **this legislation is not put forth
> in good faith.**"*
> `<50>` u/mave_wreck: *"They just want more power and control. **The money laundering is just an
> excuse.** Almost all monry is laundered in fiat and very tiny sum of that is done in crypto."*
> `<73>` u/Jumpman707 (quoting the bill analysis): *"'bill is focused exclusively on financial
> surveillance and does not address any of the issues of corporate control that led to the collapse of
> FTX.' Devil is in the details, **it's always been about control**"*
> `<84>` u/DizzyMammoth21: *"Fuck her and the dumpster she rode in on."*
> `<22>` u/Mean-Toast: *"We need a KYD for these politicians - Know Your Donors"*

And on the EU Travel Rule:

> **r/CryptoCurrency — EU AML/Travel Rule deal** (2022-06-30, 1,578 pts, 829 comments) —
> https://www.reddit.com/r/CryptoCurrency/comments/vo4x02/
>
> OP explaining the mechanic: *"**You will have to sign a message from the wallet to prove you are the
> owner of the wallet. Otherwise, the exchange may not be able to accept these funds.**"*
>
> `<297>` u/Dynamoproductions: *"I hope we will manage to buy things/services directly in crypto without
> converting into fiat so they can finally fuck off"*
> `<195>` u/AblePaleontologist0: *"The fact that EU is hell bent on trying to break into holder's hard
> wallets is concerning"*
> `<105>` u/Livid_Yam (reply): *"Me: 'this is mine' / The government: 'this is mine'"*
> `<143>` u/Jocogui: *"calling a 1000€ 'large transfer' in a 10% inflation country is a bad joke..a
> nasty one in fact"*
> `<46>` u/BakedPotato840 (reply): *"We're about to see a whole lot more transactions of 999.99"*
> `<168>` u/nusk0: *"Suddently feeling bullish on Monero"*
> `<118>` u/[deleted]: *"And that's why p2p cash adoption matters. The prohibition didn't work because
> everyone was already hooked on booze. **People need to start using their crypto.**"*

### 4.5 The pro-KYC / shrug position — real, upvoted, and consistently the minority

Important for faithfulness: it exists, it gets triple-digit upvotes, and it is usually the
best-informed comment in the thread. It never wins the thread.

> `<119>` u/randomFrenchDeadbeat: *"They actually agreed a while ago. **These measures already apply to
> every other financial transaction. Why did you believe it would be different?**"*
> `<47>` u/Nrgte (reply): *"Exactly, I mean just read this thread and it's **full delusionals who
> thought they can just get away with tax evasion by using crypto.**"*

> `<32>` u/MeowWow_: *"Except most exchanges already do all this. **Same rules as other financial
> ecosystems, why would crypto be different.. lol**"*

> `<26>` u/pongvin: *"My understanding is that the only thing that changes for EU compliant exchanges
> is that you'll need to sign a TRX first to prove that a wallet belongs to you, but only if you want
> to transfer into or out of an exchange. **No impact on dexes or defi.** Tbh I don't really see what
> the big deal is with this, it provides some legitimacy for very little change."*

> `<83>` u/marsupiality: *"'The rules do not apply to person-to-person transfers conducted without a
> provider…' Obviously, they can't control P2P transactions. **TBH I don't see regular users caring too
> much except for the added KYC pain.** Bad actors will just move to P2P trading and DEXes, which will
> become much more important. **It's urgent to make these experiences seamless**, in particular
> alternative on/off ramps, lots of opportunity here."*

> `<7>` u/Necessary_Spring_425: *"I dont think many replies really hit the point, **its not like
> exchanges and crypto card companies want to require KYC, they just have to**, otherwise they wont be
> able to do it, because governments push on regulation. They just want to do their business, collect
> fees and not be harrassed, so they have to comply."*

An important framing correction that got upvoted in the "crypto should be like cash" thread:

> `<44>` u/uetani: *"**Try taking cash to a forex exchange and see if you can trade it without
> KYC/AML.** On the other side, anyone can give you crypto in payment without KYC, just as they can
> give you cash."*

### 4.6 "No KYC" as an advertised feature — the consumer-DeFi context

The prompt's framing is directly confirmed by the data. Multiple 2025–2026 threads treat "no KYC" as
a **product search criterion**, not a fringe preference.

> **r/defi — "Suggest some non-kyc crypto cards"** (2026-02-10, **265 pts, 197 comments**) —
> https://www.reddit.com/r/defi/comments/1r0trf2/
>
> One of the highest-scoring r/defi threads in the corpus, and the entire thread is people shopping
> for no-KYC products. It also contains the counter-warnings:
> `<7>` u/Remarkable_Special57: *"Non KYC cards are a ticking time bomb :/"*
> `<6>` u/Easy_Plantain_481: *"Realistically fully non-KYC crypto cards are rare. Most legit
> Visa/Mastercard partners require at least some identity verification… **it's mostly banking partner
> rules, not the crypto side, that force KYC.** So true 'anonymous' cards that work everywhere are
> pretty hard to find."*
> `<5>` u/yabaBABAyega: *"…reliance on mastercard/visa means if they decide to revoke licenses - card
> it dead in the water. **just a single kill switch.**"*

> **r/defi — "How are you actually buying tokenized stocks onchain (no KYC)?"** (2026-04-19, 22 pts,
> 22 comments) — https://www.reddit.com/r/defi/comments/1sq7aae/
>
> OP: *"Everyone is talking about tokenized assets right now. **But every platform I check still
> requires KYC and account setup. That's not really DeFi its just Tradfi with extra steps and risk.**
> I'm trying to do something simple: swap ETH into GME shares onchain or any stock exposure directly
> from my wallet no cex. **No kyc / approvals / tax surveillance.** Is this actually possible today or
> are we still early? … Edit: I was referring to tokenized assets that are **backed by real shares i
> can claim.** Not synthetic"*

> **r/ethereum** (2023-02-24, 118 pts, 26 comments) —
> https://www.reddit.com/r/ethereum/comments/11b0pn7/ — "no KYC" used as the headline selling point of
> a tokenized equity: *"Time to replace Robinhood! Coinbase's COIN stock is now tokenized on Ethereum
> by Backed. **You'll soon be able to trade it on Uniswap without any KYC.**"*

> **r/CryptoExchange — "Top 3 Most Secure NO KYC Crypto Exchanges in 2025: Are They Truly Safe?"**
> (2025-03-10, 978 pts, 101 comments) — https://www.reddit.com/r/CryptoExchange/comments/1j7nlz9/

Others in the corpus, same pattern: *"Sell crypto for Fiat without KYC?"* (r/solana, 43 pts, 72
comments), *"Buying SOL without KYC"* (r/solana, 59 comments), *"How to swap BTC to ETH no kyc?"*
(r/ethereum, 74 pts, 82 comments), *"Easy way to get SOL USDC WITHOUT KYC"* (r/solana, 130 pts, 44
comments).

### 4.7 Permissioned DeFi — the specific objection

When people engage with *permissioned* DeFi rather than KYC in the abstract, the objection sharpens
into a redemption/transfer-rights argument, which overlaps with §3.

> u/Wild-Group-6763 on ERC-3643: *"the **IdentityRegistry logic is basically a hard-coded gatekeeper.**
> If the 'predefined exit' requires an on-chain ID that the issuer can revoke at any time, **is it
> actually a DeFi exit, or just a permissioned withdrawal request?**"*

> u/Manitcor, describing Lofty accurately and approvingly: *"As a heads up, **your lofty tokens can
> still be frozen and cannot simply be swapped on the open market (as of yet). You can't even transfer
> them without permission.** So any judgements on a property are going to affect token holders."*

> `<2>` u/Bluejumprabbit, on why people aren't buying tokenized stocks: *"Most hesitation is around
> **liquidity, transfer restrictions, and redemptions** rather than demand for the asset itself."*
> — r/defi, https://www.reddit.com/r/defi/comments/1u7cri2/

> `<3>` u/joanmave, on Lofty's proposed AMM: *"What is a real estate 'liquidity Pool'? The way it works
> now tokens for properties are discrete, you cannot have half of a token. **How is a LP going to be
> implemented for discrete tokens that need a KYC to be owned?**"*

The pro-permissioned case does get made, and it is worth capturing verbatim because it is exactly the
pitch a compliance-first product would use:

> **r/BASE — "Identity is the new Liquidity: How Base is quietly solving the KYC-DeFi dilemma."**
> (2026-04-05, 14 pts, 10 comments) — https://www.reddit.com/r/BASE/comments/1scp7hu/
>
> OP: *"institutional capital (the Big Money) is terrified of it. They can't touch a liquidity pool if
> they don't know who's on the other side. For years, the crypto space has been stuck: **You either
> have Privacy (DeFi) or Compliance (TradFi). You couldn't have both.**… Proof of Personhood: You can
> prove you are a unique human (not a bot farm) without revealing your passport or name. Selective
> Disclosure: **You can prove you are a Verified US Investor or Tax-Compliant User to a specific DApp,
> while remaining anonymous to the rest of the world.**… In 2026, the biggest pools on Base aren't just
> the ones with the highest APY. **They are the Verified Pools.**"*
>
> Score: **14 points, 10 comments.** Compare: "suggest some non-KYC crypto cards", **265 points, 197
> comments**. That ratio, in the same year, on the same platform, is the finding.

Other compliance-infrastructure posts and their engagement, for calibration:
- r/ethdev — *"Can KYC Add Security Without Compromising Decentralization? 🤔"* — **2 pts, 7 comments**
- r/ethereum — *"How RWA tokens(ERC3643) pegged with their underlying asset?"* — **9 pts, 5 comments**,
  and both replies are `[removed]`
- r/Hedera — *"The HBAR Foundation Joins the ERC3643 Association"* — 30 pts, **1 comment**
- r/solana — *"I built a zero-knowledge age verification system on Solana (no DOB, no PII)"* — 15 pts,
  14 comments
- r/MinaProtocol — *"…zkKYC-enabled…"* — 25 pts, 3 comments

### 4.8 The MiCA aftermath — 2026 European data point

> **r/CryptoMarkets — "July 1st came and went, here's what's actually left for EU crypto users after
> the MiCA purge."** (2026-07-06, 7 pts, 21 comments) —
> https://www.reddit.com/r/CryptoMarkets/comments/1uoxs0u/
>
> OP: *"out of the ~1,300 firms that operated in Europe before MiCA (up to 3,000 counting lighter
> national registrations), **around 220 got licensed.** Everyone else is winding down EU services…
> Derivatives and leverage: This is where it gets thin… **Retail leverage is capped at 2x. If you're a
> serious leverage trader, the honest answer is the regulated EU market no longer serves you.** And
> sadly that's a policy choice Brussels made intentionally, not something any platform can fix."*
>
> `<3>` u/CODE_HEIST: *"the annoying part of MiCA is that **the headline sounds clean, but the user
> experience becomes very fragmented.** some users lose products, some lose pairs, some just get worse
> onboarding. **regulation only feels real when it changes what an average account can actually do.**"*
>
> `<3>` u/Timely-Fig2030 (the opposite view, also upvoted): *"Trashing crypto companies is actually
> beneficial for legit crypto companies and it fights dilution of scam projects. **All the companies
> that were unable to file for mica were shady anyways. Really start to like mica.**"*

---

## 5. Yield expectations vs TradFi alternatives

### 5.1 The stated numbers

There is no single "expected yield" — there are two clearly separate bands, and people move between
them consciously.

**Band A — "boring" tokenized treasuries, ~4–5.5%.** Treated as a cash-equivalent substitute, not an
investment. Nobody in the corpus expresses excitement about the *rate*; the stated appeal is always
*denomination and location* (it's in my wallet, it's usable as collateral, it's 24/7).

**Band B — tokenized real estate / private credit, 6–12%+ advertised.** This is where actual retail
money went, and where the losses are.

> r/CryptoMarkets OP framing the choice explicitly (2023-06-20, 8 pts, 18 comments) —
> https://www.reddit.com/r/CryptoMarkets/comments/14e71ve/
>
> *"staking… Ethereum (ETH) currently offers a 5.91% APY, Cardano (ADA) has a 3.14% APY, Solana (SOL)
> offers 6.76%, BNB Chain (BNB) has a 2.41% APY, and Avalanche (AVAX) offers a higher rate of 7.55%.
> On the other hand… Platforms like **RealT, Landshare, and Centrifuge offer enticing opportunities for
> investors, with returns ranging from 10% to an impressive 40%.**"*
>
> The thread got one substantive reply, and it was a decline:
> `<3>` u/Think-Emu6289: *"**While RWA investing is still relatively new, I prefer observing from the
> sidelines to gauge its potential outcomes.**"*

Reported Lofty numbers, first-person:

> `<9>` u/[deleted]: *"**11.43%** my friend."* (on ~$33–51k invested, ~$10.32/day)
> `<3>` u/ingalman12: *"I only have like 600 bucks invested but collect 6 months rent in algo the other
> day… you get rent in your account daily"*
> `<3>` u/SCPA2019: *"On average each token (50 dollars each) generates $0.01 per day. With 500 tokens
> ($25,000) invested across 22 properties **I make $5 per day or roughly $150 per month.**"*
> `<22>` u/Dylan7675: *"You get daily rent payouts. **Cash flow (rent payments) varies between
> properties ranging from 6-8% APY.**"*

RealT's advertised number, per the Detroit reporting:
> `<20>` u/First-Ad-7960: *"**They promised 12% returns on derelict rental properties in a declining
> city.**"*

Maple vs Aave, the clearest TradFi-comparison thread in the corpus:

> **r/ethtrader — "What do y'all think of Maple Finance?"** (2025-09-16, 5 pts, 7 comments) —
> https://www.reddit.com/r/ethtrader/comments/1ninke2/
>
> OP: *"Maple Finance, is currently offering a higher APY than Aave (around **7% compared to Aave's
> 4.5%**)… I also understand that higher yield generally implies higher risk, but on the surface, Maple
> doesn't seem drastically riskier than Aave… **Has anyone here actually used Maple? What was your
> experience like with deposits, withdrawals, and general trustworthiness of the platform?**"*
>
> The only reply: `<2>` u/xzfkiller: *"Same question. **Hoping Maple users can share their
> experiences.**"* — nobody answered.

### 5.2 The comparison people actually make

The benchmark named most often is not "a savings account" — it is **"just buy the ETF / the real
stock / a REIT through a normal broker"**. The tokenized version usually loses on tax and ownership
and wins only on access.

> `<2>` u/DeFiOrbit: *"I honestly liked them, however, **since I'm in the States it makes more sense to
> just buy the stocks through a brokerage for tax purposes.**"*

> `<2>` u/tater_commander61: *"if i want to invest so many years, **I'd rather buy the real stock
> through a regular broker. You actually own the shares**, which gives me more confidence for the long
> term. Tokenized stocks make more sense if you already spend most of your time in crypto"*

> `<5>` u/ambermage on Lofty: *"Instead of being regulated to buying shares of O (Realty Income Corp)
> and **only capturing a 4% dividend**, people who are a hairs breathe above paycheck-to-paycheck can
> instead invest directly into the more lucrative income real estate market."* — the pitch stated
> explicitly as *"beat the REIT dividend"*.

> `<4>` u/NonverbalKint: *"**You can just buy a REIT on the stock market and not get ur butt punched in
> when this somehow goes sour.**"*

> `<7>` u/DA2710 / `<6>` u/aselinger (CRE professionals): *"**Should I buy this token for $79,000? It
> pays 0.624% of profits on a class b office building in Omaha, Nebraska.**"*

The counter-argument that yield is beside the point, made repeatedly by people outside the US:

> `<2>` u/chuck_portis: *"What if you are a Chinese citizen? You want to buy Google because you believe
> in the company and think it is a good investment. Your bank doesn't let you buy it due to
> regulations. But you can easily buy USDT. Once you are onchain, you can swap USDT for a tokenized
> Google share and voila… **if you just owned the tokenized versions, while your compatriots are having
> their shares force-sold by their brokerages, you're completely unaffected.**"*
>
> `<2>` u/Nice_Material_2436 (reply): *"What products and services can tokenized stocks bring that
> traditional markets legally can't? US markets are probably not accessible in certain countries
> because of legal reasons. **Anything crypto can offer can also be done without crypto unless you're
> prepared to break the law.**"*

> `<2>` u/Rock_Strongo: *"Not everyone has easy access to buy US stocks. **But anyone can buy the token
> without whatever fees and restrictions their government imposes.** Whether that matters to you depends
> entirely on where you live - but to say that it has no value is to be ignorant."*

### 5.3 Where the yield is explicitly *not* the draw

> `<4>` u/No_Knee3385, asked who is buying tokenized stocks: *"**I'm not touching them for a few years.
> Going to wait for the first hack**"*

> `<10>` u/ZookeepergameEmpty90: *"**The only way putting stocks on a chain makes sense is if it fully
> replaces the stock market. Until then, it's just another IOU.**"* —
> https://www.reddit.com/r/CryptoCurrency/comments/1u8aadm/

> `<2>` u/Mentalextensi0n, on what tokenization actually adds: *"most stocks/etfs only offer 1x - 3x
> leverage but **with crypto we can take it up to 100x**"* — the only enthusiastic yield-adjacent
> answer in that thread, and it is about leverage, not RWA yield.

---

## 6. Which RWA products people report actually USING

Ranked by volume of *first-person* usage reports found. This list is short, and its brevity is itself
a finding: across the corpus, "which RWA project should I buy" posts outnumber "here is what happened
when I used it" posts by roughly 20:1.

### 6.1 Lofty — the most first-person usage reports of any RWA product in the corpus

Positive, 2021–2023, r/algorand and r/AlgorandOfficial:
> `<8>` u/[deleted]: *"Been using it for close to 2 years. **Brining in about 10.32 a day.**"*
> `<9>` u/[deleted]: *"**11.43%** my friend. Thanks for being polite… Some of the people on here have
> like 200 bucks invested and are mad that their return went from .04 to .02 because of repairs. This
> is very normal, and infact traditional real estate is much less forgiving. Not to mention that most
> on here would never be able to invest had it not been for platforms like lofty. **Honestly one of my
> best investments.**"*
> `<8>` u/kaimonster1966: *"I own 20 so far. **Over $100k invested.** Best real estate game in town! No
> fucking around with tenants, maintenance, paperwork, etc. just collect rent, watch property
> appreciate in value, **have complete liquidity** and relax!"* — this liquidity claim is contradicted
> by every other account in the same thread.
> `<3>` u/SCPA2019: *"Very easy to purchase fractionalized real estate through multiple avenues -
> credit card, bank transfer, even crypto and USDCa… The support team are super… **My only concern is
> taxes and as stated above still waiting on documents**"*

Negative first-person reports, same threads:
> `<5>` u/[deleted]: *"One property isn't paying because the other guys who voted prompted to vote for
> a forgiving route letting the guy have another month to respond with payments… **they never paid up
> and were just squatting.**"*
> `<6>` u/Dylan7675: *"**Still waiting for K-1 forms to be sent out for each property.**"*
> `<4>` u/fesxvx: *"I have several. Only thing that is taking its time is that **they take a while to
> update property values.**"*
> `<5>` u/Dylan7675 (2023): *"**The biggest downside right now is the liquidity for selling. It's still
> hard to find a buyer to exit your shares.** But if there were an AMM dex, it would make it much
> easier to exit the investment."*

### 6.2 Tokenized treasuries (USDY, OUSG, BUIDL, BENJI) — heavily discussed, rarely used by the discussants

The one clean first-person self-custody report:
> `<2>` u/charvo: *"**People outside the USA can buy QQQ on the ondo website and self custody it in
> their wallet. That's good.**"*

Against that, the most damning usage observation in the corpus:

> **r/Ondo — "Is Ondo vaporware besides USDY?"** (2025-11-10, 4 pts, 5 comments) —
> https://www.reddit.com/r/Ondo/comments/1othj1a/
>
> OP (crypto since 2014, DeFi since 2020): *"I finally decided to give it a try today, and after
> registering I realized there was a **'waitlist system'**… when I look on-chain some of the products I
> wanted to buy I see things like **20 or 30 holders, with very low volume. In short, there is barely
> anyone using those products right now.** Hence my question, because Ondo is taking so much mindshare,
> and hype. Where does it comes from? Mostly USDY? **Isn't USDY simply tokenized short term bonds like
> every other RWA protocol proposes?**"*
>
> `<5>` u/DA2710: *"It's a real thing but **the ONDO token is a total zero**"*
> `<3>` u/XXsforEyes: *"**I've been in for almost two years and I'm still waiting to see something
> substantial happen.**"*

BUIDL threads (r/CryptoCurrency `1ka3ims`, 495 pts; `1hrynsq`, 195 pts; the long r/ethtrader series)
are uniformly chain-tribal arguments about *which chain hosts the most BUIDL AUM*. Not one
first-person holder appears in any of them. BUIDL's minimum is institutional, which explains it — but
it means retail sentiment about BUIDL is entirely second-hand.

### 6.3 xStocks / Robinhood tokenized equities — usage attempted, mostly frustrated

> **r/defi — "Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low
> Liquidity – Advice Needed (From Italy)"** (2025-10-30, 3 pts, 11 comments) —
> https://www.reddit.com/r/defi/comments/1ok9226/
>
> OP: *"On Kraken Exchange, **I can only buy xStocks with fiat currency**… They don't let me convert my
> crypto directly to xStocks – no crypto-to-xStock pairs available. It's super frustrating… I've checked
> out Kamino Finance, and while some xStocks are listed there… **not all the ones I'm interested in are
> available. Same issue everywhere with Ondo Finance Stocks!** When I look at CEX and DEXes and
> liquidity pools, **the liquidity seems really low** for these assets… the volumes are tiny, which
> makes me worried about slippage and getting fair prices."*

> `<57>` u/TyronetheWise: *"Well **I got gifted 10€ worth of SpaceX and OpenAi stocks** lol. Also some
> free cypto. If anyone needs a referral code hit me up"*
> `<3>` u/Profilifestyle (r/mauerstrassenwetten, German): *"Sind ja geschenkt, deswegen lass ich die
> einfach liegen, **kaufen und verkaufen geht eh nicht**"* — *"They were free, so I'm just leaving them
> alone; you can't buy or sell them anyway."*

> `<2>` u/DeFiOrbit: *"**being able to get free stocks by opening liquidity pools is very attractive**
> IMO (altough the volume is not always ideal)"* — the only positive usage report of tokenized equities
> in the corpus, and it is about an incentive, not the instrument.

### 6.4 RealT — used, then trapped (see §7.1 and §8.2)

> `<6>` u/Crypto-4-Freedom (2025-07-03, before the collapse was widely known): *"RealT real estate,
> offers tokenized fractional real estate, which gives a **weekly rent pay out with a decent APY**. And
> you can put those tokens up for collateral and borrow against it."*

Nine months later the same product was in nuisance-abatement litigation and had stopped paying.

### 6.5 Products with essentially zero first-person usage reports

**Centrifuge, Goldfinch, Maple, Plume, Parcl, Polymesh, tZERO, Securitize.** Across 2,541 posts I
found no substantive first-person account of depositing into, withdrawing from, or being paid by any
of them. The only Goldfinch first-person post in the entire corpus is a loss report:

> **r/Wallstreetsilver** (2022-02-17, 51 pts, 5 comments) —
> https://www.reddit.com/r/Wallstreetsilver/comments/subuv7/
> *"I got into crypto and I'm down a lot on goldfinch protocol what a mistake and even Bitcoin goes up
> then goes down and o knows what's going on but I'm pissed! **I think I'm going to stick to one thing
> cause it's down 93%**"*

---

## 7. Platform-specific complaints

### 7.1 RealT / RealToken — the most severe and the most concrete

Timeline as it appears on Reddit:

| Date | Sub | Event |
|---|---|---|
| 2025-07-03 | r/Buttcoin | *"Detroit sues crypto landlord RealT over blight, tenant harm"* — described by Detroit Corporation Counsel as **"the largest nuisance abatement lawsuit ever filed by the City of Detroit"** |
| 2026-03-22 | r/Buttcoin, r/CryptoReality | RealT *"has stopped paying investors and owes millions of dollars in unpaid property taxes, water bills and blight tickets, possibly pushing more than 300 Detroit properties into tax foreclosure by the end of March"* |
| 2026-05-03 | r/Detroit | *"Detroit crypto landlord RealT cedes portfolio control to third party"* — outside fiduciary put in charge of ~700 properties |
| 2026-07 → 08 | r/Buttcoin, r/Cleveland, r/Detroit, r/XGramatikInsights | WSJ investigation published; RealT announces liquidation of its **$140 million** portfolio |

> **r/Buttcoin — "RealT: Crypto landlord's real estate model in Detroit is collapsing"** (2026-03-22,
> 111 pts, 18 comments) — https://www.reddit.com/r/Buttcoin/comments/1s0q15w/
>
> `<47>` u/Potential-Coat-7233: *"**Imagine creating a rent-seeking layer ON TOP of rent-seeking
> landlords.**"*
> `<31>` u/Intrepid00: *"RealT's co-founders… sold digital tokens representing 'fractional' ownership
> of rental properties. **Overseas investors** bought the tokens… Let me guess, **this is really about
> avoiding some government regulation and scam investors. Otherwise, why not just sell shares in the
> company.**"*
> `<19>` u/crusoe: *"**Slumlord on the block chain. Newest thing.**"*
> `<8>` u/d3arleader: *"Crypto based landlords turning out to be slumlords? No fucking way!"*
> `<5>` u/earthman34: *"LOL, I thought crypto was the future. **American real estate converted to
> shitty rentals sold as tokens to foreign investors, what could go wrong?**"*

WSJ finding, quoted verbatim in r/Buttcoin:
> *"**not only were hundreds of homes in disrepair, but that RealToken paid investors from properties
> that were vacant or that they did not even own**"* — the response to this is quoted in full at §3.1
> and is the best-argued comment in the corpus.

From a contractor who worked with them:
> `<4>` u/Alcapwn517: *"I did some contracted work for them a few years ago, and **there was zero push
> to get more local investments** even when my boss at the time is known for investing heavily in
> Detroit companies."*
> `<5>` u/EscapeVelociRaptor (reply): *"I think the article said that **only foreign investment was
> allowed due to regulations around the crypto tokens** or something"*

Note the structural detail Reddit fixates on: **US persons were excluded, and the token was sold
exclusively to foreign investors.** Every RealT thread identifies that as a compliance workaround
within the first three comments.

### 7.2 Lofty — the "everything blockchain about this is decorative" complaint

The most technically precise critique of a tokenized-real-estate product found anywhere in the
corpus:

> **r/algorand — "Lofty.ai just sold their 25th property in 4 minutes."** (2021-10-05, 119 pts, 70
> comments) — https://www.reddit.com/r/algorand/comments/q1zv7f/
>
> `<5>` u/flarmster: *"> Currently you are only able to sell property tokens back to lofty, but they
> have plans to open a peer to peer exchange on their site.
> **In other words, everything blockchain about this is decorative.**"*
>
> `<4>` u/flarmster, expanded: *"**Except their private database is all that matters. I can sell my
> token to you but the rent money still goes to me.** They only recognize sales back to them, except
> not even that because they take pains to call it 'refunds'. **They do not accept payment via
> Algorand, nor are the rent payments made using Algorand.** The only properties available are those
> the company sells. This is fractional house ownership, tracked in the company's private database and
> accessed via the company Web site. **They also issue a decorative NFT to keep in your Algorand wallet
> for aesthetic purposes.**"*
>
> `<4>` u/flarmster on valuation: *"Without being able to trade the tokens on the open market (not in
> any way they'll recognize) you have to take Lofty's word for the valuation. Don't worry, they use
> some third-party vendor who is beholden to their business. **Basically real-estate CFDs.**"*
>
> `<6>` u/leksathrowaway: *"They're even [required] to keep and update articles of incorporation (for
> the llc they're forced to form) for each property with every 'token' sale. **It's a security and a
> very crappy one at that.**"*
>
> `<4>` u/Chugalug_674: *"If you look at the stated value of the underlying assets on their site, then
> look at Redfin or Zillow **the properties are overvalued** especially considering the current market
> and the neighborhoods these places are in. That coupled with their stated renter minimum requirements
> for tenants and this otherwise interesting investment turns south quick. **Without a liquid (peer to
> peer) marketplace id stay away from Lofty.** Too bad because crowd sourcing legit property
> investments is something I'd definitely be interested in."*
>
> `<4>` u/BreakingBaIIs: *"**What happens if lofty tokens get burned, either due to incorrect address
> transaction or lost key? Is that portion of the home just forever going to be owned by nobody?** If
> the home gets sold, do the proceeds get sent out to the token holders? **Is there a legal contract
> anywhere dictating that this happen, or are we trusting Lofty to keep their word on this?**"*

Regulatory challenge from inside the Algorand community itself:
> `<24>` u/Exact-Dimension7770: *"**Lofty is a blatant security operating way outside the bounds of
> state and federal regulations, and will likely get shut down at some point to the dismay of
> token-holders.** As for your LLC argument, it does not remove liability. All the assets of the LLC
> (ie at least the property) are recoverable in a suit."*

Security incident (2023-03-05): Lofty lost *"roughly $68k USD worth of Algos and USDC"* from two hot
wallets managed through MyAlgo — https://www.reddit.com/r/AlgorandOfficial/comments/11jwouk/

### 7.3 Ondo — "the product is real, the token is a zero"

> **r/Ondo — "🚨ONDO token removed from website"** (2025-02-15, 26 pts, 57 comments) —
> https://www.reddit.com/r/Ondo/comments/1iq9fws/
> OP: *"There used to be a standalone menu bar just for the token and an explanation that it's for
> governance. **Now all mentions of the token are gone from the website**, I am a bit alarmed as to
> why? Coupled with the fact that **they didn't mention the token at all during the summit** they had a
> few weeks ago."*
> `<10>` u/realjoehuu: *"**It's cooked.** Probably can't even sell because they rugged the liquidity."*

> **r/RWA — "To Ondo Finance Leadership"** (2026-03-08, 6 pts, 4 comments) —
> https://www.reddit.com/r/RWA/comments/1ro55v7/
>
> *"There is a growing concern among long-term supporters and retail participants regarding the ONDO
> token's **lack of meaningful utility** and the apparent disconnect between the token and the broader
> Ondo ecosystem. **Engagement from team members is non existent** with anyone whom is not an employee.
> Conversely the Ondo team virtual high fives each other with any major announcements, while
> substantive questions about token utility and value accrual mechanisms remain unanswered…
> **The most recent governance vote occurred in 2024. Since then, governance has been inactive.**
> Without recurring proposals, participation incentives, or meaningful decision flow, the governance
> designation risks being perceived as symbolic rather than functional… **there is no clear economic
> linkage between the success of Ondo's real-world asset products and the ONDO token.** Revenue
> generation, institutional partnerships, and ecosystem expansion do not translate into value accrual
> for token holders. This disconnect creates the impression that **the token primarily served as a
> capital formation instrument, with disproportionate upside captured by early investors and insiders,
> while retail participants shoulder market risk without structural benefit.**"*

Plus the waitlist / low-holder-count complaint at §6.2.

### 7.4 Maple / Centrifuge / Goldfinch — the complaint is silence

Identical pattern for all three: high TVL numbers in link posts, zero user reports. The r/ethtrader
Maple thread (§5.1) asked directly for user experiences and received none. r/MPLfinance and
r/GoldFinchProtocol posts in the corpus run 1–5 points and 0–1 comments. Centrifuge activity outside
price posts is essentially nil; its most-upvoted appearance is a 2021 r/ethtrader post about an Aave
partnership (64 pts, 29 comments).

Two calibration notes on r/ethtrader: it runs a `!tip` token-reward system, and almost every comment
in its RWA threads ends with `!tip 1`. Example — the 116-comment *"Ondo Finance Drives Tokenized
Treasuries to New Heights"* thread's top comments in full:
> `<4>` *"$20 billion next year! Save this comment ^(!tip 1)"*
> `<3>` u/SigiNwanne: *"Tokenization is getting huge by the day, it's now the way to go. !tip 1"*
>
> **Treat r/ethtrader comment counts on RWA topics as tip-farming, not engagement.**

### 7.5 Robinhood tokenized stocks — full detail at §3.3

Complaint set: not equity; SPV opacity; no redemption; no investor-compensation scheme; Robinhood as
counterparty with a documented liquidity failure (GameStop/DTCC, 2021); price set by Robinhood; a
"no transfer clause"; and OpenAI publicly disowning the product.

> `<676>` u/Wowmuchrya (top comment of the whole thread): *"**Up 20% off fake announcement, down 2% off
> announcement that fake announcement was fake. JUST LIE! Nothing ever happens!**"*
> `<295>` u/Pale_Prompt4163: *"**Scamming is legal now, so this is fine.**"*
> `<66>` u/TomatoSpecialist6879: *"Honestly OpenAI should sue HOOD so this shit stops. Majority of
> shitcoins aren't even related to the actual product it pretend to be related to, but **regulators
> aren't doing jackshit about it because it's not explicitly illegal**"*
> `<390>` u/Squirmingbaby: *"**Great way to trade private meme stocks at incredibly inflated market
> caps.**"*
> `<150>` u/likeitis121 (reply): *"**With zero financial information on them, or public earnings
> reports.**"*
> `<61>` u/us1549: *"**RH turning their users into exit liquidity**"*
> `<138>` u/[deleted], answering "what on earth is a 'tokenized share'?": *"**Fake money on top of fake
> property**"*
> `<101>` u/red4scare: *"I'm not touching that with a 10 feet pole. **Anyone thinking about this should
> review the history and actions of Robinhood when shit hit the fan with Gamestop. They are not
> trustworthy.**"*
> `<46>` u/MTwist: *"We're ok with robinhood now after what they did with citadel?"*
> `<16>` u/Public_Category_4759: *"Yeah this is going to bite them back, **how does the EU allow this
> surprises me**"*
> `<8>` u/SuccessfulSir9611: *"When I tried to login with my email, it said account already exists…
> **Turns out my email address is linked to some random person in US.** They have a different name but
> no investments. How are we supposed to trust this app?"*

Follow-up a year later:
> **r/CryptoCurrency — "Robinhood Chain's Early Momentum Is Being Driven By Meme Coins, Not Tokenized
> Stocks"** (2026-07-13, 23 pts, 7 comments) —
> https://www.reddit.com/r/CryptoCurrency/comments/1uvhhpe/

### 7.6 Parcl — discussed as a data provider, not as an RWA product

In the corpus Parcl appears mostly in r/opendoor and r/Ohio as **Parcl Labs housing-market
estimates**, not as a synthetic real-estate trading venue. r/parclco and r/ParclReport contain lounge
posts and near-zero substantive discussion. Its highest-scoring appearance is *"Welcome to the Parcl
Community! Say hello below!"* (142 pts, 24 comments).

---

## 8. Post-mortems on failed RWA / STO products

### 8.1 MANTRA ($OM) — before, during, after

**Positioning.** MANTRA marketed itself as the compliance-first RWA chain: Dubai VARA licence,
regulated RWA issuance, institutional partnerships. On Reddit that positioning was consumed almost
entirely as a *price* narrative.

#### BEFORE

**Feb 2024 — the shill era.** The main pre-crash MANTRA thread is a Nasdaq-article link post:
> **r/CryptoMarkets — "Are Real-World Assets (RWAs) the Next Big Thing in Cryptocurrency, How Mantra
> is changing RWA space?"** (2024-02-21, 105 pts, **193 comments**) —
> https://www.reddit.com/r/CryptoMarkets/comments/1awecly/
>
> **Nearly every comment in this thread is deleted or removed.** What survives:
> `<17>` u/[deleted]: *"**125 comments and can only see 4. This project is garbage just like 99.999% of
> others.**"*
> `<1>` u/[deleted]: *"This just in!! **You can buy real world assets using regular currency without
> resorting to kooky crypto coins and wallets.** 🤷🏻‍♂️"*
>
> A 193-comment thread scrubbed to four visible comments is itself the artefact. That is what a
> coordinated promotion campaign looks like after moderation.

**Feb 2025 — the sincere bull thesis**, worth reading in full because it is the compliance-RWA pitch
exactly as retail internalised it:
> **r/MANTRAChainIO — "Thesis for $OM Mantra"** (2025-02-18, 11 pts, 6 comments) —
> https://www.reddit.com/r/MANTRAChainIO/comments/1isbbo2/
>
> *"While the market is getting exhausted by meme coin rug pulls… I see in the next 5-10 years, it's
> not necessarily going to be cool or attractive to be in crypto to make quick gains from non-utility
> coin - De-Fi will be the focus… In that vein utility is the future. **With Mantra making massive
> strides in RWA and their focus on compliance and governance, it seems they could lead the charge with
> tokenising RWA.** But even in the short to medium term, $OM has been showing undeniable strength
> whilst the rest of the market has been red… They have recently procured a contract with a luxury
> real-estate giant in Dubai, and today announced a contract in the agricultural industry."*
>
> Two months later OM was down >90%.

**Mar 2025 — the warning that was right.** Posted 22 days before the crash:
> **r/CryptoCurrency — "MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will)"**
> (2025-03-19, **464 pts, 78 comments**) — https://www.reddit.com/r/CryptoCurrency/comments/1jif9d5/
> (post body now `[removed]`; the comments survive)
>
> `<295>` u/doc_bison: *"**Damn, you called this one**"*
> `<227>` u/FatMacchio: *"**this post aged like wine**"*
> `<84>` u/CarltonFrater: *"As someone who has been in the space since 2017 **I was surprised and a bit
> confused to see the recent hype and resurgence in Mantra.** Reading through this now, things make more
> sense."*
> `<6>` u/mrjune2040: *"Lol same here. I'm almost spat out my coffee seeing a couple of shill posts with
> the insane price spike a while back. **It made no sense on a project basis** - it seemed like it was
> long DoA and wasn't even a particularly compelling to begin with."*
> `<7>` u/MaximumStudent1839, the sceptic's sceptic: *"'User Complaints: This Ain't It, Chief' Lol.
> **What users? It barely launched.** The only users' complaints I heard are these locust airdrop
> farmers not getting what they want. Is it hyped? Yeah, **all this RWA and whatnot are so
> overrated.**"*

**9 days before the crash**, someone asks the obvious question and the sub answers it correctly:
> **r/CryptoCurrency — "Why is this coin Mantra Om rising so much?"** (2025-04-04, 0 pts, 14 comments)
> — https://www.reddit.com/r/CryptoCurrency/comments/1jqyyaw/
>
> OP: *"this coin went from $0.0172 in Oct 2023 to $6.45 price it is today an incredible 375x
> increase… **There are many coins doing tokenization too and have their own DEX but are not doing
> well. Is there some kind of push factor behind this coin?**"*
>
> `<4>` u/humanfromearth321: *"Search it on this sub there was a thread a few weeks ago explaining what
> it is and why it pumped, I can't tell you much more other than **it's shady as fuck**"*
> `<4>` u/serversnake: *"**Because the team were setting up for a good old rug…**"*
> `<2>` u/Better_Ad_3279: *"**The largest holders increased their stake dramatically over the course of a
> week — the two biggest holders increased their individual holdings by over 50% then just dumped
> everything a few hours ago…**"*
> `<4>` u/CipherScarlatti, on how the pump was run: *"**You're not part of 'the group' - which is a
> telegram chat orchestrating these P&D's. After it gets big it's aim is to get you to FOMO and be their
> exit liquidity.**"*
>
> Note the post score: **0**. The correct call was downvoted to zero at the time.

#### DURING (13–15 April 2025)

> **r/CryptoCurrency — "OM Mantra Crypto Crashes 90% Amid Team Dump Allegations"** (2025-04-13, 63
> pts, 45 comments) — https://www.reddit.com/r/CryptoCurrency/comments/1jygq3s/
>
> `<36>` u/NiGhTShR0uD: *"**FUCKING REKT. Take note of all the cucks that were shilling this
> dogshit.**"*
> `<21>` u/Consistent_Many_1858: *"**Rugpull. Disgusting insider job.**"*
> `<14>` u/partymsl: *"**Very similar to Terra LUNA lol.** A crypto that was massively overperforming
> even BTC and then suddenly collapses to zero."*
> `<8>` coinfeeds-bot summary: *"wiping out **$3.5-4.5 billion** in market capitalization. Allegations
> suggest the project team dumped their token allocation, **representing 90% of the circulating supply,
> and deleted official communication channels.**"*
> `<3>` u/TransportationIll872, the structural theory: *"Before the dump, the price was moving in a
> weirdly flat, low-volume range across multiple exchanges. No reaction to market structure changes, no
> volatility — just dead silence. **That kind of behavior often points to bots being used to simulate
> activity or support price.** If the market cap and volume were being artificially inflated, and those
> bots were turned off… **it wasn't just a sell-off — it was the collapse of a fake support
> structure.**"*
> `<2>` u/Emotional_Ad_3954: *"This is why you only buy bitcoin"*

**The CEO's explanation and its reception:**
> **r/CryptoCurrency — "Mantra (OM) Price Crashes 90% in an Hour: CEO Provides Explanation"**
> (2025-04-14, 88 pts, 38 comments) — https://www.reddit.com/r/CryptoCurrency/comments/1jyrbbu/
>
> The claim (JP Mullin): *"'reckless forced closures' initiated by centralized exchanges on OM account
> holders without sufficient warning"* / *"I literally woke up about 30 minutes ago into this… It's
> honestly unprecedented"*
>
> `<39>` u/trimalcus: *"Steady lads explanation"* → `<22>` u/midnightsock: *"DepLoYinG mOrE CaPiTaL"*
> `<18>` u/Mr_Larsson_Mr: *"I heard the CEO is based in Hong kong and the crash happened 3am so he
> should been sleeping so **NOT GUILTY**."*
> `<11>` u/CrimsonFox99: *"**Blaming the exchanges…like they are all teaming up. Seriously, go fuck
> yourself.**"*
> `<7>` u/chanmalichanheyhey: *"**So why close the telegram group?** lol"*
> `<5>` u/[deleted]: *"Translation: **We pulled out in the middle of the night, and don't want to say
> so.**"*
> `<5>` u/J-96788-EU: *"**Invest USDC, receive explanation.**"*
> `<11>` u/SamuraiCatMeow: *"CEO - this part sounds so wrong 😄"* → `<5>` u/PeterParkerUber: *"**God
> knows why anyone is seriously investing in a project with a 'CEO'.**"*
> `<18>` u/luckyknight216: *"**$LUNA Part II.**"* — though this drew a well-argued correction:
> `<10>` u/Glum-Wealth-6171: *"Luna was a completely different issue. I don't understand the comparison
> here other than hurr durr rugpull!"* and `<4>` u/midnightsock explaining the UST/LUNA reflexive
> mechanism in detail, concluding *"**Completely different to mantra aside from price action**"*.

#### AFTER

**The on-chain evidence, 15 April:**
> **r/CryptoCurrency — "$227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price
> Collapse of Mantra: On-Chain Data"** (2025-04-15, **253 pts, 36 comments**) —
> https://www.reddit.com/r/CryptoCurrency/comments/1jznoox/
>
> `<116>` u/chanmalichanheyhey: *"**This kinda proves the ceo just said a lot of crap isn't it?**"*
> `<44>` u/bimbobandit2016 (reply): *"He has to do that, otherwise there are some unsavoury crypto
> investors all over the world who can make his life a living hell to get their revenge"*
> `<17>` u/Lillica_Golden_SHIB: *"Yep, bro is a top scammer"*
> `<8>` u/Quixote0630: *"**He's been saying a lot of crap for months. Since people raised concerns about
> how fucked the airdrop was.** Complete twat."*
> `<4>` u/Rampaging_Bunny: *"Flood the guys LinkedIn and call him out. Fraudster. John Patrick Mullin."*
> `<24>` u/Lillica_Golden_SHIB: *"**TLDR; $OM team is a bunch of scammers**"*
> → `<2>` u/AlxCds: *"**What do people expect? It's a shitcoin. It's doing what all shitcoins do.**"*
>
> The most interesting comment, because it complicates the rug narrative:
> `<64>` u/Dinkledorker: *"Hypothetical scenario: Be an early buyer of a coin, manage to scoop up 10% of
> the supply… Decide one day when leverage is ultra high to sell ALL of it at once. You dump the coins
> and a domino effect of liquidations follows. **Is the early buyer liable? Is the team of the coin
> liable? Or is this just people being way overleveraged in a coin that went 100x over the past
> year?**"*
> `<29>` u/itsjawdan (reply): *"This is basically how the TRUMP coin creator excused the dump of meme
> coins. That they actively work with whales and MMs early to bootstrap the price floor but then later
> on **when those MMs want to exit they own so much supply that they functionally hold the projects
> ransom.**"*
> `<3>` u/HSuke: *"**$227M is only 4% of the original $6B marketcap. So it didn't even take much to crash
> the entire marketcap.** It just shows that whales are scary when they don't trade OTC."*
> `<2>` u/Particular_Group_295: *"**and this is what a lot of people want us to base our lives on…an
> instrument that can be manipulated by anything and anyone**"*

**The individual loss:**
> **r/CryptoCurrency — "Trader Loses $3.3M on MANTRA (OM) as Its Price Crashes 90%"** (2025-04-15, 152
> pts, 42 comments) — https://www.reddit.com/r/CryptoCurrency/comments/1jztoop/
>
> bot summary: *"JB criticized the MANTRA team and Binance officials, **citing misleading claims about
> partnerships and transparency in the Real World Asset (RWA) sector.**"*
> `<34>` u/Savi321: *"**Why would anyone with 3.3 million put it on Mantra, Manta, Gamma, Alpha, etc.?**
> Go for Bitcoin. That's it."*
> `<27>` u/steepleton (reply): *"tbf no one's getting rich off bitcoin any more… **bitcoin's where you
> park, not where you become.**"*
> `<7>` u/DoingItForEli: *"'JB plans legal action if the issue is not addressed.' **How could the issue
> be addressed? And what legal action can he take, really? You take on the risk when you invest in this
> stuff.**"*
> `<9>` u/DBRiMatt: *"**JB played a game and lost. Now he wants a refund.**"*
> `<6>` u/critiqueextension (bot, citing Forbes): *"primarily driven by a cascade of forced liquidations
> and a **highly centralized token supply, with 90% of tokens held in a single wallet**"*

**The gallows-humour thread**, which captures the mood better than any analysis:
> **r/CryptoCurrency — "What happened to Mantra OM? Only WRONG answers!"** (2025-04-13, 104 pts, 157
> comments) — https://www.reddit.com/r/CryptoCurrency/comments/1jyhrdd/
> `<105>` u/QuietPsychological72: *"Just HODL. **If you can't handle swings like this you shouldn't be in
> crypto.**"* → `<33>` u/m1ke_tyz0n: *"lmfao"*
> `<61>` u/[deleted]: *"It went out to buy milk and cigarettes"*
> `<59>` u/GaryJulesMCOC: *"Healthy pull back before the big rip"*
> `<47>` u/Deacon86: *"It's just whales trying to shake out weak hands!"*
> `<26>` u/Dmoan: *"Eric trump tweeted it this morning **'In my opinion, it's a great time to add $OM'**"*

**The outside view:**
> **r/Buttcoin — "Coffezilla interviewing the 'CEO' of Mantra/OM, the recent $6B crypto fiasco crash
> (rug-pull)"** (2025-04-15, 115 pts, 20 comments) —
> https://www.reddit.com/r/Buttcoin/comments/1k017el/
> `<41>` u/defnotIW42: *"Crypto is such a healthy market. Totally investable. Pulling my entire
> retirement fund into it now"*
> `<24>` u/Wesjohn2: *"**We are still early bro trust me this next coin won't be a scam bro I swear**"*
> `<11>` u/Dmoan: *"Given now scammers can get away with it **who would seriously invest any of these
> projects**"*
> `<7>` u/Old_Document_9150: *"We are still early. **People are still trying to figure how to operate a
> crypto company, but so far, they have only figured out how to take all your money.** Join the
> innovation!"*

**Aftermath — trust does not come back:**
> **r/ethtrader — "Mantra links OM token crash to risky crypto exchange policies"** (2025-04-30) —
> https://www.reddit.com/r/ethtrader/comments/1kbfdz9/
> `<4>` u/BigRon1977: *"**Futile attempt at trying to shift the blame.**"*
> `<2>` u/MasterpieceLoud4931: *"**It does not matter what they do anymore, people will not trust Mantra
> again.**"*
> `<2>` u/kirtash93: *"They lost all the trust"*

**Cross-contamination onto the whole RWA category.** This is the finding that matters most for
sentiment: in the crash threads, people immediately generalise from OM to RWA as a sector.
> `<2>` u/RubberyDolphin: *"Wow. **So is there any legit project looking good for tokenization besides
> ETH?**"*
> `<6>` u/shitcanfly: *"At first I thought it was weak that LTO team asonly tokenizing 25 million
> dollars compared to mantra… **But it just seems mantra was a scam all along**"*
> and, from the pre-crash warning thread, `<8>` u/boohooman21: *"**Pi Network is also a coin that is a
> candidate to become like Mantra.**"*

### 8.2 RealT — the slower, more damaging failure

Covered in detail at §7.1. What distinguishes it from MANTRA is that **RealT was not a token-price
failure — it was an operational failure of the underlying assets**, which is precisely the failure
mode critics predicted (§2.2, §3.1). Investors did not lose money because a chart went down; they
lost it because the houses were derelict, the taxes weren't paid, and some of the properties
generating "rent" were vacant or not owned.

That distinction is exactly what makes it the most-cited RWA cautionary tale in the corpus from 2026
onward, displacing MANTRA in that role.

### 8.3 The 2018 STO wave — the forgotten precedent, and Reddit noticed the rhyme

> **r/PolymathNetwork — "Billions in private assets could be securitized on a blockchain and sold to
> traders. So why haven't security tokens taken off yet?"** (2021-10-26, 19 pts, 11 comments) —
> https://www.reddit.com/r/PolymathNetwork/comments/qgdu75/
>
> OP: *"**A multi-trillion dollar universe of illiquid, privately held assets stands ready to be
> securitized on the blockchain. Millions in venture capital are riding on the premise. So why haven't
> security tokens caught on yet?**… In 2018, when many notable utility tokens nosedived in value, the
> crypto community rallied around security tokens. Venture capital poured into security token
> projects, lured by the prospect of bringing liquidity [to illiquid assets]"*
>
> `<2>` u/Bolo3374: *"Security Tokens were all the rage in 2018. **The problem was regulators, and
> building a framework on ETH.** Security Regulators have been the 'sticking point'… And Building on
> ETH has been a second setback. **IT DIDNT WORK!**… **With some continued patience we will start to see
> some movement. Be patient. The STO revolution is coming.**"* — written in 2021, about a 2018 wave.

The r/PolymathNetwork corpus is a graveyard: its most active period is 2018, posts run 3–22 points
with 2–22 comments, and the last substantive activity is 2021. Compare that with the *identical*
2024–2026 language in current RWA threads.

The r/defi framing of that rhyme, posted 2025:
> *"Some say it's the next big thing for DeFi, others argue **it's just another hype cycle, similar to
> security tokens in 2018.**"* — https://www.reddit.com/r/defi/comments/1la2qvl/
> `<5>` u/samstone_: *"**Bro, it's all a hype cycle. Cmon.** Context is everything."*

### 8.4 FTX tokenized stocks — the precedent nobody in crypto brings up, and r/Superstonk never dropped

A large body of r/Superstonk / r/amcstock posts (2022–2023, thousands of points) concerns **FTX's
tokenized GME stock** — that it was claimed to be 1:1 collateralised, that CoinMarketCap said the
tokens were redeemable for underlying shares, and that it vanished with FTX:
- *"⚠️GME Tokenized Stock⚠️ IT GETS WORSE! - CoinmarketCap Claims GME Tokens can be Redeemed For
  Underlying Shares If Desired"* (r/Superstonk, 7,877 pts, 441 comments)
- *"VIDEO: Watch Brett Harrison (fmr FTX US Pres) claim in his Superstonk AMA that: FTX GME tokenized
  stock was fully collateralized, backed 1:1"* (7,163 pts, 408 comments)
- *"'This is a rug pull machine.. Please be aware!' The anonymous comment written on January 26, 2021
  on the GME FTX token's first transfer"* (8,612 pts, 625 comments)
- *"I have evidence that Robinhood, w/ Jump Trading, tokenized our stonks with FTX for Melvin"*
  (r/amcstock, 5,706 pts, 512 comments)

**Caveat:** r/Superstonk is a conspiracy-heavy community and most of its analysis is not credible. It
is included only as a data point that **the last tokenized-equity product to reach retail ended in a
bankruptcy where holders' claims were unresolvable — and a large, motivated online population
remembers that in detail.** The r/wallstreetbets objections in §3.3 land on ground already prepared
by this.

### 8.5 Other named RWA failures in the corpus

- **BALL (NBA-star RWA project)** — *"Can BALL Crypto Be Trusted? NBA Star's RWA Project Accused Of
  $330K Scam."* (r/ethtrader, 2024-08-03, 17 pts, 63 comments)
- **RIO / Realio** — repeatedly named as a project nobody can explain:
  > `<3>` u/JimboD84: *"**Can you explain to me what exactly RIO does? I have been asking ppl for the
  > last 2 years and no one has ever answered me.** Legit question."*
  > `<8>` u/Which_bear_is_best: *"There are also some really noisy projects that aren't and won't achieve
  > anything more than hype (**RIO, I'm looking at you**)."*
- **Red Swan** — the marketing-vs-ToS liquidity contradiction documented at §2.4
- **WhiteRock** — `<3>` u/ComplexWrangler1346: *"**whiterock is a scam coin**"*
- **Khabib's third crypto promotion** (r/ufc, 3,451 pts, 887 comments) — general-audience evidence
  that RWA-adjacent celebrity token promotion is now read as scam-by-default outside crypto subs.

---

## 9. Monad, and compliance infrastructure

### 9.1 Monad — r/Monad exists, and RWA is essentially absent from it

r/Monad surfaced **6 posts** in RWA-term searches and ~30 in Monad-term searches. The subreddit's
content is dominated by **airdrop allocation grievances**, not technology, use cases, or RWA.

**The only substantive discussion of Monad's purpose:**
> **r/Monad — "give me your most brutally honest feedback about Monad"** (2026-06-15, 10 pts, 44
> comments) — https://www.reddit.com/r/Monad/comments/1u6im1i/
>
> `<10>` u/SecondSnek: *"**Do you use it. Cause everyone's on other chains.** Sol has memes. Base has
> ai. Ton has tg and made moves in bots and AI. BNB has its own scene and so on. **Feels like monad has
> both a lack of culture, real culture, tech, projects etc.** Defi is not something people want to touch
> rn cause of the hacks that have been happening and the rapid growth in AI. **It's hard to see exactly
> who this chain is for**"*
>
> `<5>` u/jollyaids — the *only* RWA-adjacent argument for Monad in the entire corpus: *"You do make a
> point but i would like to point out that **maybe Monad's approach isn't towards us but towards
> institutional investment, it's speed alone is its greatest selling point so banks could very well use
> it for cross border payments or rwa tokenization. Hell, they already have that Mastercard partnership**
> and the coin isnt even a year old"*
>
> `<4>` u/SecondSnek's rebuttal, the sharpest thing said about institutional-chain narratives anywhere
> in this research: *"**Why would they? What's the moat monad has over others? Why wouldn't the banks
> just build their own? Software is not a moat anymore**, and with CBDCs coming out soon why would they
> even need to do this instead of the one provided by the central bank… **That's not an use case,
> especially since people are in crypto to avoid trad rails.** Monad is ok tek but **Tek is now
> worthless, what matters is distribution**… Tell me, let's say I'm about to launch my project soon, why
> would I choose monad over base/sol/BNB etc? There's no reason to, **there's no users, no one cares, it
> would be dead in the water.**"*
>
> `<5>` u/Hungry-Ad1916: *"**Yeah there is no point for Monad to exist.**"*
> `<5>` u/Redonkulus2: *"**Strong narrative, poor execution.** Monad should be moving like hyperliquid
> but monad is more worried about X posts… I think monad will do good if we survive the unlock but I
> gotta feeling those insiders are gonna be selfish"*
> `<3>` u/JWillCHS: *"**Hyperliquid [and Canton] right now seems to be the only blockchain taking full
> advantage of the 'institutional' narrative outside Ethereum**… **The 'speed' narrative is old. We were
> talking about speed and TPS with Nano in 2017. It takes way more than just being fast to be a
> blockchain people want to use.**"*
> `<4>` u/Status-Photograph608, the balanced bull: *"Pro: great project, great ecosystem, great
> narrative and great execution. Love all the defi built on it. Bad: poor crypto market in general…
> **and the november unlock will probably crash this coin's price.**"*
> `<3>` u/Ucanthandlelit: *"Seriously.. **seems kind of boring an not innovative. What makes it special
> than the other sh coins**"*

**The airdrop grievance corpus** — this is what r/Monad is actually about:
> **r/Monad — "thoughts on the monad airdrop"** (2025-10-30, 21 pts, 34 comments) —
> https://www.reddit.com/r/Monad/comments/1ok7fzo/
> `<4>` u/Substantial_Prize_41: *"**Word salad. The people who got the airdrop were insiders and
> KOLs…**"*
> `<3>` u/NotAdoctor_but: *"the 5.5k eligible community had to hop through hundreds of hoops and
> filters, dedicate hundreds or thousands of hours, live and breathe monad for 1-2 years, only to get a
> few hundred bucks 🤣🤣🤣 **you can earn 5-10x times more money with that time and energy by working at
> mcdonalds**"*
> `<3>` u/Own-Network2454: *"Happy for every nad out there that made it but **you could've spared some
> mon for the lower tiers too instead of handing them to a bunch of CT KOLs that will bring no real
> value to the monad community.**"*
> `<2>` u/Glittering-Ad-6621: *"I've been on the Monad discord, including as a booster, for almost 18
> months. During this period I carried out **more than 12,000 onchain interactions in more than 30 dapps
> in the ecosystem. I was saddened by my allocation of only 10,000 tokens**, but I still believe in the
> project"*
> `<6>` u/Careless-Ad1679: *"promised tg og will cook for years and then what???????? … **this is a
> joke, this is a mess. no tokenomics yet too. na this is so dirty**"*

**Marketing-voice posts get high scores and near-zero discussion** — the classic astroturf shape:
> **r/Monad — "Why Monad Exists"** (2026-01-24, **54 pts, 7 comments**) —
> https://www.reddit.com/r/Monad/comments/1qltoxx/ — a long essay; all seven comments are *"Great
> post"* / *"I will follow you on X"* / OP thanking them.
> **r/Monad — "Monad Is Building in the Silence, and Everyone Will Pretend They Saw It Coming."**
> (2026-06-18, 22 pts, 14 comments)
> **r/Monad — "Monad is the best upcoming L1 in the blockchain world"** (2025-10-06, 37 pts, 8
> comments)

**Bottom line for Monad in this dataset:** there is no organic Reddit demand signal connecting Monad
to RWA or compliance. The one person who raised it (`u/jollyaids`) argued hypothetically from a
Mastercard partnership and was answered with "why wouldn't the banks just build their own".

### 9.2 Compliance infrastructure — what people actually say

Consistent and unflattering to the category: **compliance-infrastructure posts get technical respect
and no engagement.** Almost nobody argues *against* ERC-3643 or zkKYC; almost nobody discusses them
at all.

**ERC-3643 / T-REX.** Two substantive mentions in 2,541 posts:
> u/Wild-Group-6763: *"I'm currently running a deep scan on the ERC-3643 (T-REX) standard, and **the
> IdentityRegistry logic is basically a hard-coded gatekeeper**… The tech is maturing, but **the 'Walled
> Garden' problem is real across the board.**"*
>
> **r/ethereum — "How RWA tokens(ERC3643) pegged with their underlying asset?"** (2025-12-01, 9 pts, 5
> comments) — https://www.reddit.com/r/ethereum/comments/1pb77sj/ — the three questions asked are the
> right ones, and **both replies are `[removed]`**:
> *"1. …how is the value of the `NVDAon` token changing on non-trading days (Weekends & holidays)?
> 2. Can the value of the `NVDAon` (the RWA) become zero if all of the holders withdraw their
> holdings, just like any standard ERC-20 token?
> 3. If the value of the ERC3643 token is pegged with the underlying asset, then how are they different
> from each other, but with this much larger margin? (As of 1.12.2025, `NVDAon` is 174.80 & `NVDA` is
> 176.98)"*

**A builder's own account of the cost structure** — the clearest statement in the corpus of where the
real work sits:
> **r/roastmystartup — "I built an MVP for real estate tokenization (RWA). Need a brutal roast before
> I drop $20k on legal fees."** (2026-04-21, 4 pts, 6 comments) —
> https://www.reddit.com/r/roastmystartup/comments/1srumzp/
>
> *"The tech stack is fully built: it runs on Arbitrum, utilizing ERC-3643 standards for on-chain
> compliance and permissioned tokens. **The tech is the easy part. The hard part is the legal side.
> Setting up the actual SPVs (Special Purpose Vehicles) to fractionalize a physical building costs tens
> of thousands of dollars in legal fees.** Before I go down that rabbit hole, I need to validate if
> retail investors actually want this, or if it's just a Web3 echo chamber… Roast the UX/UI: **Does it
> look trustworthy, or does it give off 'crypto scam' vibes?**"*
>
> It received zero substantive replies.

**Proposed fixes people are building, and their reception:**
> **r/defi — the "Legal-State Oracle"** (§2.3): queries land registries / corporate filings, pauses the
> contract on an off-chain ownership change. Reception: thoughtful but small (28 comments), and the
> strongest reply was *"you can take it one step further and simply remove the on chain part."*
> **r/ethdev — "Update: we actually built the 'enforcement layer' thing I was talking about"**
> (2026-03-28, 4 pts, 19 comments)
> **r/CryptoTechnology — "Update on ZKCG: I ran Centrifuge, Maple, Ondo, and Securitize flows through
> a ZK enforcement layer."** (2026-04-21, 6 pts, 4 comments)
> **r/solana — "I built a zero-knowledge age verification system on Solana (no DOB, no PII)"**
> (2025-12-20, 15 pts, 14 comments)
> **r/defi — "I spent years in crypto compliance and built a library of 12 practitioner-made
> documentation tools for VASPs and CASPs — AML/KYC, MiCA, Travel Rule"** (2026-03-15, **2 pts, 5
> comments**)

**The legal-professional view of what blockchain adds to title and compliance** — the most
authoritative comment found on this point anywhere in the corpus:
> **r/CommercialRealEstate**, `<17>` u/bigapplebaum, self-identified CRE attorney with crypto
> experience: *"I consult with municipalities all the time and this is always the first question.
> 1. 'Entire rights history' = a title report.
> 2. Economically, lawyers serve a very specific role - **they outsource risk**, meaning that if you
> screw up, you're on the hook for the screwup but if the lawyer screws up, you go after their
> malpractice. No one doing CRE at any scale will do the work themselves. **If you're buying a building
> for X million dollars, you don't care how the records are stored, you just want your building with
> clean title.**
> 3. Property rights are heavily negotiated documents - every word and every comma matters so whoever
> is examining this record (and putting their malpractice insurance on the line) needs to see exactly
> what's there and what isn't. Putting this document on the blockchain is another place to see it, but
> if I'm representing a buyer and someone says **'there's a sewer easement on the blockchain' my
> response is 'let me see what the easement says.' I don't see what value blockchain brings in this
> situation.**
> 4. There are trillions of dollars of real estate debt issued under the assumption that land records
> are what they ar…"*
>
> The rebuttal from a second self-identified CRE attorney, for balance: *"1. **The idea isn't to pull
> lawyers out, but to do due diligence earlier.** 2. That easement on the blockchain will trigger
> further investigation, the same way exceptions on an old title policy do. **That's the point, it
> creates more checks and is easier to check.** 3. …tech is what you make of it, noone could have
> imagined electronic signatures as universally accepted 20 years ago… **You just need a little vision.
> remind me in 5 years to come back to this.**"*
>
> And the structural objection nobody answered:
> `<36>` u/popomodern: *"Since this is such a messy process, one that requires the work of attorneys…
> then just 'putting it on the blockchain' doesn't really change anything. Whatever data was entered in
> the blockchain would still need to be scrutinized for accuracy and your lenders will force this to
> take place, **they don't care that the title info has been 'tokenized'**… **If this is still a
> responsibility of a town/city, why exactly is a decentralized solution necessary? It isn't. Using a
> plain old database would do the same exact thing**… just use oracle and stop trying to be cool"*
> `<30>` u/Minolfiuf (to the "if the state is dissolved" hypothetical): *"**If this happens, land is
> going to belong to whoever has the most guns, nobody is going to give a shit about what some
> decentralized database on the cloud says**"*
> `<8>` u/NumNumLobster: *"**What do you do if you lose a key or the seller refuses to transfer (ie in a
> foreclosure)? Thats what I never get in this stuff. That either breaks the system or there is a
> mechanism for an authority to add stuff to the chain and override — and if thats the case then why is
> it any different than them just recording a deed in their existing system?**"*

---

## 10. Two cross-cutting patterns worth recording separately

### 10.1 The morality argument about tokenized housing

Distinct from the technical objections, and it appears in *crypto-friendly* subs, not just hostile
ones. It matters because it is a demand-side brake nobody markets against.

> **r/AlgorandOfficial — "Hot Take: Tokenized Real Estate is kind of evil??"** (2021-07-30, 103 pts,
> **134 comments**) — https://www.reddit.com/r/AlgorandOfficial/comments/oun589/
>
> OP: *"the idea that a group of people could piecemeal out a house and sell shares of it **has taken
> capitalism too far**… **Tokenized real estate allows foreigners to own land within other people's
> countries.** It might be a house in ohio today, but it might be some poor african's land tomorrow…
> **If my rent is controlled by consensus on the blockchain by people that own shares of my house- it
> isn't even possible to see the face behind the strong-arming** that occurs in these landlord-peasant
> relationships. We don't meet our tenants- we just make money from them living inside our token."*
>
> The defences, all upvoted:
> `<29>` u/infidhell: *"Billionaires can outright buy whole towns if they want to… **What tokenization
> does is it empowers lower income folks to own more real estate properties.** Perhaps you'd rather keep
> it the way it was where only people with huge capital to deploy can own real state? With Lofty.ai,
> **the tenant can buy tokens for the property they are renting so they can actually be part-owners.**"*
> `<17>` u/rkalla: *"**This has been going on since the banking was invented** - it's just you were
> never aware of it/able to participate because you didn't have enough capital… **What do you think
> REITs are?**"*
> `<11>` u/elazard: *"Wait till you find out about reits."*
> `<10>` u/Zealousideal_Ad_8600: *"The rich have already been doing this. Hedge funds are using the same
> model to scoop up rental properties in my city… **I'll take the internet randos any day.**"*
> `<27>` u/Manitcor: *"As a result of lofty's good documentation **you are learning about how
> international real estate works for the first time in your life and you are disgusted. Every single
> point you make are problems with the existing real estate and finance systems.**"*
>
> The counter that the defenders never resolved:
> `<7>` u/Prophets-and-Losses: *"**what will most likely happen is that the rich will double their sphere
> of influence for only 51% of the cost… as buying controlling interest in a property only requires 51%
> the investment in a tokenized market.**"*
> `<11>` u/[deleted]: *"there is **no constructive method on actually managing the house among all these
> 'partial' owners**. The platform basically leave you to duke it out yourselves, under the name of
> decentralisation… **How can you stop one from investing more than 50% to have the majority stakehold**,
> so the other's inputs really doesn't matter… Rich people/real-estate firms will gladly take this offer
> to make 'owners' slaves to the product and buy the properties cheaper. **This will endorse
> monopolisation instead of doing the opposite as defi intends.**"*
> `<41>` u/Boollish (r/Buttcoin, same argument): *"what a wonderful way for the wealthy, **instead of
> buying 10 homes, buy 51% of 20 homes for the same money, then use their proof of stake voting
> algorithm to vote themselves full ownership of the entire house.**"*
> `<38>` u/turnip_day: *"**The problem of 'wealthy people own all the homes' is not going to be solved by
> bitcoin.**"*

### 10.2 The custody-failure joke that is also a real objection

Recurs whenever tokenized *housing* comes up, always as humour, always unanswered:

> `<25>` u/hibikir_40k: *"First, you tokenize your apartment building into 50 shares, and put them in a
> variety of wallets. Then, **you lose half of the keys to the wallets. Now nobody can even own half the
> units**, and you run into trouble whenever you want to do anything. Then you get hacked, **some guy in
> North Korea takes the rest of the shares, and they evict you.** All of our problems solved!"*
> `<43>` u/Gourd-Trader: *"Maybe, but in your scenario **do you get to lose your house if you click the
> wrong link?**"*
> `<8>` u/Heavy_Foundation_171: *"You get hacked and then eventually thrown out of your fucking house
> lmao"*
> `<11>` u/___latumi (on fractional home ownership): *"I just need my share right in the bathroom."*

---

## 11. Worked example: what a shill-brigaded RWA thread looks like

For calibration, the full answer set to the most common question type in the corpus.

> **r/CryptoMarkets — "What are the most promising RWA projects right now?"** (2025-08-26, 35 pts,
> **129 comments**) — https://www.reddit.com/r/CryptoMarkets/comments/1n0hx3d/

Tickers pushed, with the shape of the pitch:
- **Keeta (KTA)** — `<15>` a bullet-point pitch that literally opens with *"Shilling:"* and lists
  *"11M+ TPS and 400ms finality via a Google Cloud test"*, *"Natively compliant with KYC, AML, Travel
  Rule, ISO 20022, and PCI DSS, ready for institutional integration from day one"*, *"Backed by $20M+
  in equity from Eric Schmidt"*. Then: `<8>` *"KTA of course."*, `<3>` *"Absolutely Keeta 💎"*, `<2>`
  *"Always KTA and only KTA"*, `<3>` *"Keeta 💎"*
- **HBAR / Hedera** — `<8>` *"HBAR of course"*, `<6>` *"Hedera."*, `<4>` *"Hbar"*, `<5>` *"Hbar and
  DOVU"*, plus a long link-dump comment
- **STRX / StrikeX** — `<8>`, `<4>`, `<4>` — three near-identical CMC Markets pitches
- **Algorand** — `<9>` *"Algorand"*, `<3>` *"Algo"*, `<3>` *"Numerous_Wonders81: Algo"*
- **RIO, IXS, CPOOL, ZBCN, White Network, LTO, Realio** — one-word or one-link posts

Against that, the two genuinely analytical comments (`u/TTCrypto_info` and `u/FishUnlikely3134`,
quoted at §1.1) score **4 and 8 points** — *below* the one-word ticker chants.

**That inversion — substance scoring below chants — is the most reliable tell for distinguishing
marketing from sentiment in RWA subreddits, and it holds across r/CryptoMarkets, r/CryptoCurrency,
r/Hedera, r/solana, r/algorand and r/XRP.**

---

## Appendix A — threads opened and read with comments (120)

Every thread below was fetched with `rdt read <id> --sort top -n 45`. Scores and comment counts as of
2026-08-05. Sorted by subreddit, then score.

| Sub | Date | Score | Cmts | Title | URL |
|---|---|---|---|---|---|
| r/algorand | 2021-10-05 | 120 | 70 | Lofty.ai just sold their 25th property in 4 minutes. Do you own a piece of real estate on the Algorand blockchain? | https://www.reddit.com/r/algorand/comments/q1zv7f/loftyai_just_sold_their_25th_property_in_4/ |
| r/algorand | 2022-03-17 | 26 | 28 | Please share your experience using lofty.ai | https://www.reddit.com/r/algorand/comments/tg1njs/please_share_your_experience_using_loftyai/ |
| r/AlgorandOfficial | 2021-07-30 | 102 | 134 | Hot Take: Tokenized Real Estate is kind of evil?? | https://www.reddit.com/r/AlgorandOfficial/comments/oun589/hot_take_tokenized_real_estate_is_kind_of_evil/ |
| r/AlgorandOfficial | 2023-04-11 | 101 | 44 | Lofty AI: Liquid real estate is coming | https://www.reddit.com/r/AlgorandOfficial/comments/12iqghi/lofty_ai_liquid_real_estate_is_coming/ |
| r/AlgorandOfficial | 2023-03-06 | 49 | 16 | Lofty AI more information on the attack, services are back up now | https://www.reddit.com/r/AlgorandOfficial/comments/11jwouk/lofty_ai_more_information_on_the_attack_services/ |
| r/BASE | 2026-04-05 | 16 | 10 | Identity is the new Liquidity: How Base is quietly solving the KYC-DeFi dilemma. | https://www.reddit.com/r/BASE/comments/1scp7hu/identity_is_the_new_liquidity_how_base_is_quietly/ |
| r/BlockchainStartups | 2025-09-01 | 10 | 48 | anyone else building around tokenized real estate? | https://www.reddit.com/r/BlockchainStartups/comments/1n5byxk/anyone_else_building_around_tokenized_real_estate/ |
| r/Buttcoin | 2025-04-15 | 115 | 20 | Coffezilla interviewing the "CEO" of Mantra/OM, the recent $6B crypto fiasco crash (rug-pull) | https://www.reddit.com/r/Buttcoin/comments/1k017el/coffezilla_interviewing_the_ceo_of_mantraom_the/ |
| r/Buttcoin | 2026-03-22 | 112 | 18 | RealT: Crypto landlord’s real estate model in Detroit is collapsing | https://www.reddit.com/r/Buttcoin/comments/1s0q15w/realt_crypto_landlords_real_estate_model_in/ |
| r/Buttcoin | 2025-07-03 | 87 | 6 | Detroit sues crypto landlord RealT over blight, tenant harm | https://www.reddit.com/r/Buttcoin/comments/1lqnwu1/detroit_sues_crypto_landlord_realt_over_blight/ |
| r/Buttcoin | 2025-08-24 | 55 | 93 | What is the value of tokenizing anything? Also, partial ownership of real estate has been possible for centuries. | https://www.reddit.com/r/Buttcoin/comments/1mz8djq/what_is_the_value_of_tokenizing_anything_also/ |
| r/Buttcoin | 2026-07-30 | 36 | 13 | "RealToken", a Cryptocurrency Real Estate Company That Trapped Thousands of Investors / WSJ | https://www.reddit.com/r/Buttcoin/comments/1vak5x5/realtoken_a_cryptocurrency_real_estate_company/ |
| r/CommercialRealEstate | 2026-03-31 | 12 | 60 | thoughts on "tokenized real estate" equity structure trending right now | https://www.reddit.com/r/CommercialRealEstate/comments/1s8tntc/thoughts_on_tokenized_real_estate_equity/ |
| r/CommercialRealEstate | 2021-12-07 | 4 | 99 | What are the thoughts on crypto tokenization of real estate? | https://www.reddit.com/r/CommercialRealEstate/comments/rb31ih/what_are_the_thoughts_on_crypto_tokenization_of/ |
| r/CryptoCurrency | 2022-06-30 | 1582 | 829 | Yesterday European Commission agreed on a deal for stringent and invasive AML for all crypto services, including linking your onchain wallets to user's KYC details. This drastically destroys user's privacy | https://www.reddit.com/r/CryptoCurrency/comments/vo4x02/yesterday_european_commission_agreed_on_a_deal/ |
| r/CryptoCurrency | 2019-02-21 | 1079 | 278 | For Crypto to be Like Cash, You Shouldn't Need KYC. It Defeats the Purpose. | https://www.reddit.com/r/CryptoCurrency/comments/at01hw/for_crypto_to_be_like_cash_you_shouldnt_need_kyc/ |
| r/CryptoCurrency | 2022-03-25 | 940 | 383 | I set out to write a piece on why KYC is good, and after researching, I realized it's fucking horrible. | https://www.reddit.com/r/CryptoCurrency/comments/to7iy6/i_set_out_to_write_a_piece_on_why_kyc_is_good_and/ |
| r/CryptoCurrency | 2022-12-14 | 828 | 634 | Sen. Elizabeth Warren just introduced an anti-crypto bill that seeks to force KYC on nodes, wallets and validators. This is insane | https://www.reddit.com/r/CryptoCurrency/comments/zltz76/sen_elizabeth_warren_just_introduced_an/ |
| r/CryptoCurrency | 2025-04-28 | 489 | 97 | 93% of BlackRock’s BUIDL Is on Ethereum. Trust the Numbers, Not the Noise. | https://www.reddit.com/r/CryptoCurrency/comments/1ka3ims/93_of_blackrocks_buidl_is_on_ethereum_trust_the/ |
| r/CryptoCurrency | 2021-11-27 | 345 | 311 | Very soon, for the first time in the history, people will be day trading real estate, thanks to the blockchain | https://www.reddit.com/r/CryptoCurrency/comments/r3hvci/very_soon_for_the_first_time_in_the_history/ |
| r/CryptoCurrency | 2025-04-15 | 253 | 36 | $227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price Collapse of Mantra: On-Chain Data | https://www.reddit.com/r/CryptoCurrency/comments/1jznoox/227000000_worth_of_om_tokens_moved_to_crypto/ |
| r/CryptoCurrency | 2023-10-24 | 245 | 116 | US citizens: Please Speak up against the IRS proposed rules to track all of your onchain activity, including all KYC on all DEXs/DeFi trades - 6 days until the comment period is over | https://www.reddit.com/r/CryptoCurrency/comments/17fbbwm/us_citizens_please_speak_up_against_the_irs/ |
| r/CryptoCurrency | 2025-01-02 | 195 | 21 | BlackRock’s crypto fund BUIDL has paid over $17 million in dividends since launch | https://www.reddit.com/r/CryptoCurrency/comments/1hrynsq/blackrocks_crypto_fund_buidl_has_paid_over_17/ |
| r/CryptoCurrency | 2025-04-15 | 156 | 42 | Trader Loses $3.3M on MANTRA (OM) as Its Price Crashes 90% | https://www.reddit.com/r/CryptoCurrency/comments/1jztoop/trader_loses_33m_on_mantra_om_as_its_price/ |
| r/CryptoCurrency | 2025-06-30 | 148 | 40 | Robinhood brings tokenized U.S. stocks to Europe, 24/5 trading goes live | https://www.reddit.com/r/CryptoCurrency/comments/1loipie/robinhood_brings_tokenized_us_stocks_to_europe/ |
| r/CryptoCurrency | 2024-04-03 | 120 | 222 | Since RWA seems to be the trigger these days... | https://www.reddit.com/r/CryptoCurrency/comments/1bv4ygc/since_rwa_seems_to_be_the_trigger_these_days/ |
| r/CryptoCurrency | 2025-04-13 | 104 | 157 | What happened to Mantra OM? Only WRONG answers! | https://www.reddit.com/r/CryptoCurrency/comments/1jyhrdd/what_happened_to_mantra_om_only_wrong_answers/ |
| r/CryptoCurrency | 2025-04-14 | 91 | 38 | Mantra (OM) Price Crashes 90% in an Hour: CEO Provides Explanation | https://www.reddit.com/r/CryptoCurrency/comments/1jyrbbu/mantra_om_price_crashes_90_in_an_hour_ceo/ |
| r/CryptoCurrency | 2025-04-14 | 69 | 28 | MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will) - Aged like fine wine | https://www.reddit.com/r/CryptoCurrency/comments/1jytus0/mantra_om_the_crypto_ponzi_nobody_wants_to_talk/ |
| r/CryptoCurrency | 2022-06-26 | 64 | 36 | The LoftyAI team (Algorand) on why they use Block Chain as opposed to traditional methods for their fractionalized real estate offerings. | https://www.reddit.com/r/CryptoCurrency/comments/vl2tt7/the_loftyai_team_algorand_on_why_they_use_block/ |
| r/CryptoCurrency | 2025-04-13 | 63 | 45 | OM Mantra Crypto Crashes 90% Amid Team Dump Allegations | https://www.reddit.com/r/CryptoCurrency/comments/1jygq3s/om_mantra_crypto_crashes_90_amid_team_dump/ |
| r/CryptoCurrency | 2025-03-17 | 33 | 74 | Blackrock’s BUIDL and Ondo Crack $1 Billion as Tokenized Treasuries Hit All-Time High | https://www.reddit.com/r/CryptoCurrency/comments/1jdmc06/blackrocks_buidl_and_ondo_crack_1_billion_as/ |
| r/CryptoCurrency | 2022-09-22 | 30 | 45 | Having it where only accredited investors can invest makes as much sense as prostitution being illegal | https://www.reddit.com/r/CryptoCurrency/comments/xl3pn7/having_it_where_only_accredited_investors_can/ |
| r/CryptoCurrency | 2026-07-04 | 20 | 8 | Ondo Finance just tokenized the S&P 500 etf and Micron on a public blockchain. | https://www.reddit.com/r/CryptoCurrency/comments/1umz89j/ondo_finance_just_tokenized_the_sp_500_etf_and/ |
| r/CryptoCurrency | 2022-01-16 | 16 | 41 | Lofty.AI - Tokenized Real Estate | https://www.reddit.com/r/CryptoCurrency/comments/s5d8x3/loftyai_tokenized_real_estate/ |
| r/CryptoCurrency | 2025-04-14 | 16 | 9 | Mantra and OM — One for the Crypto History Books | https://www.reddit.com/r/CryptoCurrency/comments/1jz3ksh/mantra_and_om_one_for_the_crypto_history_books/ |
| r/CryptoCurrency | 2026-06-17 | 9 | 51 | Please tell me if I have a gross misunderstanding of the financial system at large, but i think Tokenized stocks are more like another patchwork for the system | https://www.reddit.com/r/CryptoCurrency/comments/1u8aadm/please_tell_me_if_i_have_a_gross_misunderstanding/ |
| r/CryptoCurrency | 2021-12-06 | 8 | 34 | Tokenized Real Estate - Ask Questions! | https://www.reddit.com/r/CryptoCurrency/comments/rab98h/tokenized_real_estate_ask_questions/ |
| r/CryptoCurrency | 2025-04-04 | 0 | 14 | Why is this coin Mantra Om rising so much? | https://www.reddit.com/r/CryptoCurrency/comments/1jqyyaw/why_is_this_coin_mantra_om_rising_so_much/ |
| r/CryptoExchange | 2025-03-10 | 979 | 101 | Top 3 Most Secure NO KYC Crypto Exchanges in 2025: Are They Truly Safe? | https://www.reddit.com/r/CryptoExchange/comments/1j7nlz9/top_3_most_secure_no_kyc_crypto_exchanges_in_2025/ |
| r/CryptoHelp | 2026-06-26 | 5 | 20 | are tokenized stocks actually worth holding, or just better for short term trading? | https://www.reddit.com/r/CryptoHelp/comments/1ug9qeb/are_tokenized_stocks_actually_worth_holding_or/ |
| r/CryptoMarkets | 2022-11-17 | 113 | 42 | Satoshi’s vision was create a tool where the government couldn’t have monetary control. Instead we’re over here willingly agreeing to KYC and passport photos. | https://www.reddit.com/r/CryptoMarkets/comments/yxdoa9/satoshis_vision_was_create_a_tool_where_the/ |
| r/CryptoMarkets | 2024-02-21 | 105 | 193 | Are Real-World Assets (RWAs) the Next Big Thing in Cryptocurrency, How Mantra is changing RWA space? | https://www.reddit.com/r/CryptoMarkets/comments/1awecly/are_realworld_assets_rwas_the_next_big_thing_in/ |
| r/CryptoMarkets | 2022-03-31 | 69 | 37 | DeFi needs a way to stay compliant with government regulations so institutions can take part. Cheqd has joined the CeDeFi Alliance to help make this happen. | https://www.reddit.com/r/CryptoMarkets/comments/tsnzth/defi_needs_a_way_to_stay_compliant_with/ |
| r/CryptoMarkets | 2025-08-26 | 29 | 129 | What are the most promising RWA projects right now? | https://www.reddit.com/r/CryptoMarkets/comments/1n0hx3d/what_are_the_most_promising_rwa_projects_right_now/ |
| r/CryptoMarkets | 2025-09-06 | 12 | 28 | Real World Assets (RWA) – The Next Big Crypto Narrative? | https://www.reddit.com/r/CryptoMarkets/comments/1n9xloa/real_world_assets_rwa_the_next_big_crypto/ |
| r/CryptoMarkets | 2025-05-04 | 11 | 31 | Anyone here actively investing in RWA tokens? Curious how people see this evolving beyond the hype | https://www.reddit.com/r/CryptoMarkets/comments/1kebte0/anyone_here_actively_investing_in_rwa_tokens/ |
| r/CryptoMarkets | 2025-04-13 | 10 | 13 | Why did the insiders take off with the cash? Will they be convicted? OM - Mantra | https://www.reddit.com/r/CryptoMarkets/comments/1jyfsah/why_did_the_insiders_take_off_with_the_cash_will/ |
| r/CryptoMarkets | 2023-06-20 | 9 | 18 | Which is better for crypto yields: Staking or RWA investing? | https://www.reddit.com/r/CryptoMarkets/comments/14e71ve/which_is_better_for_crypto_yields_staking_or_rwa/ |
| r/CryptoMarkets | 2026-07-06 | 8 | 21 | July 1st came and went, here's what's actually left for EU crypto users after the MiCA purge. | https://www.reddit.com/r/CryptoMarkets/comments/1uoxs0u/july_1st_came_and_went_heres_whats_actually_left/ |
| r/CryptoMarkets | 2024-04-23 | 5 | 19 | Can we talk BlackRock’s RWA Strategy? | https://www.reddit.com/r/CryptoMarkets/comments/1cbi3y7/can_we_talk_blackrocks_rwa_strategy/ |
| r/CryptoReality | 2026-03-22 | 44 | 16 | Another crypto scheme goes bust: Crypto-based real estate company RealT has stopped paying investors and owes millions of dollars in unpaid property taxes, water bills and blight tickets, possibly purshing more than 300 Detroit properties into tax foreclosure by the end of March. | https://www.reddit.com/r/CryptoReality/comments/1s0qwnh/another_crypto_scheme_goes_bust_cryptobased_real/ |
| r/CryptoTechnology | 2025-04-17 | 165 | 33 | RWA Might Be Crypto’s Sleeper Narrative, Who’s Actually Delivering? | https://www.reddit.com/r/CryptoTechnology/comments/1k17sce/rwa_might_be_cryptos_sleeper_narrative_whos/ |
| r/defi | 2026-02-10 | 264 | 197 | Suggest some non-kyc crypto cards | https://www.reddit.com/r/defi/comments/1r0trf2/suggest_some_nonkyc_crypto_cards/ |
| r/defi | 2022-05-23 | 189 | 125 | Why does no one seem to care about tokenized stocks, despite all of their benefits? | https://www.reddit.com/r/defi/comments/uvwtbr/why_does_no_one_seem_to_care_about_tokenized/ |
| r/defi | 2025-09-07 | 80 | 59 | What are the best DeFi projects/platforms in 2025—and why do you trust them? | https://www.reddit.com/r/defi/comments/1nb0lon/what_are_the_best_defi_projectsplatforms_in/ |
| r/defi | 2022-04-26 | 56 | 68 | Gains Network: KYC Decentralized Leverage Trading | https://www.reddit.com/r/defi/comments/ucecys/gains_network_kyc_decentralized_leverage_trading/ |
| r/defi | 2025-07-03 | 42 | 62 | Is anyone here actually investing in tokenized real estate yet? | https://www.reddit.com/r/defi/comments/1lqgx83/is_anyone_here_actually_investing_in_tokenized/ |
| r/defi | 2025-07-15 | 34 | 20 | Everyone’s busy tokenizing treasuries and real estate. But what if the most valuable RWA is… data? | https://www.reddit.com/r/defi/comments/1m0j9e0/everyones_busy_tokenizing_treasuries_and_real/ |
| r/defi | 2026-04-19 | 22 | 22 | How are you actually buying tokenized stocks onchain (no KYC)? | https://www.reddit.com/r/defi/comments/1sq7aae/how_are_you_actually_buying_tokenized_stocks/ |
| r/defi | 2025-07-07 | 21 | 51 | Why does it feel like crypto is striving away from Non-KYC | https://www.reddit.com/r/defi/comments/1ltyt1x/why_does_it_feel_like_crypto_is_striving_away/ |
| r/defi | 2025-07-25 | 20 | 32 | How do we make money from RWA? | https://www.reddit.com/r/defi/comments/1m8l7ld/how_do_we_make_money_from_rwa/ |
| r/defi | 2021-06-10 | 19 | 57 | No AML and KYC in defi | https://www.reddit.com/r/defi/comments/nwv6e5/no_aml_and_kyc_in_defi/ |
| r/defi | 2025-02-17 | 19 | 42 | High-Yield DeFi Isn’t Dead—It’s Just Moving to RWAs | https://www.reddit.com/r/defi/comments/1irklu8/highyield_defi_isnt_deadits_just_moving_to_rwas/ |
| r/defi | 2026-05-21 | 14 | 17 | Only 10% of tokenized RWAs are actively used as DeFi collateral - new report breaks down why the other 90% is idle | https://www.reddit.com/r/defi/comments/1tk1g41/only_10_of_tokenized_rwas_are_actively_used_as/ |
| r/defi | 2025-12-30 | 13 | 27 | RWA "Liquidity" is mostly a lie. I wrote a script to prove it. | https://www.reddit.com/r/defi/comments/1pzi26v/rwa_liquidity_is_mostly_a_lie_i_wrote_a_script_to/ |
| r/defi | 2025-06-13 | 13 | 31 | Is the RWA narrative legit, or just the next hype cycle? | https://www.reddit.com/r/defi/comments/1la2qvl/is_the_rwa_narrative_legit_or_just_the_next_hype/ |
| r/defi | 2025-10-10 | 12 | 23 | Who Actually Makes Money From RWA Tokenization | https://www.reddit.com/r/defi/comments/1o2xx8z/who_actually_makes_money_from_rwa_tokenization/ |
| r/defi | 2026-01-05 | 10 | 28 | The "Oracle Problem" for RWA is currently unsolved. Most protocols are just Multisigs with a PDF. | https://www.reddit.com/r/defi/comments/1q4pptw/the_oracle_problem_for_rwa_is_currently_unsolved/ |
| r/defi | 2025-12-10 | 10 | 25 | How do people even begin exploring Real World Asset (RWA) projects? | https://www.reddit.com/r/defi/comments/1pj2q3i/how_do_people_even_begin_exploring_real_world/ |
| r/defi | 2024-04-12 | 9 | 48 | Why has RWA tokenisation not become huge yet? | https://www.reddit.com/r/defi/comments/1c2cbku/why_has_rwa_tokenisation_not_become_huge_yet/ |
| r/defi | 2025-10-30 | 3 | 11 | Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low Liquidity – Advice Needed (From Italy) | https://www.reddit.com/r/defi/comments/1ok9226/where_can_i_buy_xstocks_tokenized_stocks_on/ |
| r/defi | 2026-06-16 | 2 | 18 | Genuine question: who's actually buying tokenized stocks vs just talking about them? What do you use, or what's putting you off? | https://www.reddit.com/r/defi/comments/1u7cri2/genuine_question_whos_actually_buying_tokenized/ |
| r/Detroit | 2026-05-03 | 32 | 0 | Detroit crypto landlord RealT cedes portfolio control to third party | https://www.reddit.com/r/Detroit/comments/1t2ktl4/detroit_crypto_landlord_realt_cedes_portfolio/ |
| r/ethdev | 2021-06-28 | 78 | 35 | An intergovernmental organization called FATF is planning to issue guidance that would encourage member countries to force DAPPs and DEXs to collect sensitive KYC info on users. We have until October to stop them. | https://www.reddit.com/r/ethdev/comments/o9rpvx/an_intergovernmental_organization_called_fatf_is/ |
| r/ethdev | 2026-03-28 | 4 | 19 | Update: we actually built the “enforcement layer” thing I was talking about | https://www.reddit.com/r/ethdev/comments/1s5z72g/update_we_actually_built_the_enforcement_layer/ |
| r/ethdev | 2024-09-16 | 2 | 7 | Can KYC Add Security Without Compromising Decentralization? 🤔  | https://www.reddit.com/r/ethdev/comments/1fidb8l/can_kyc_add_security_without_compromising/ |
| r/ethereum | 2021-12-30 | 4643 | 561 | Are there still exchanges that don't require KYC | https://www.reddit.com/r/ethereum/comments/rs0no2/are_there_still_exchanges_that_dont_require_kyc/ |
| r/ethereum | 2023-03-07 | 207 | 53 | Coinbase CEO hints its new layer-2 network could include AML measures | https://www.reddit.com/r/ethereum/comments/11kt3am/coinbase_ceo_hints_its_new_layer2_network_could/ |
| r/ethereum | 2023-02-24 | 118 | 26 | Time to replace Robinhood! Coinbase's COIN stock is now tokenized on Ethereum by Backed. You'll soon be able to trade it on Uniswap without any KYC. | https://www.reddit.com/r/ethereum/comments/11b0pn7/time_to_replace_robinhood_coinbases_coin_stock_is/ |
| r/ethereum | 2023-08-22 | 21 | 50 | DeFi is Unlikely To Stay Entirely Permissionless, US Citizens Will Probably Be Felons For Bypassing Some Onchain KYC | https://www.reddit.com/r/ethereum/comments/15y1u6s/defi_is_unlikely_to_stay_entirely_permissionless/ |
| r/ethereum | 2025-12-01 | 10 | 5 | How RWA tokens(ERC3643) pegged with their underlying asset? | https://www.reddit.com/r/ethereum/comments/1pb77sj/how_rwa_tokenserc3643_pegged_with_their/ |
| r/ethtrader | 2018-01-31 | 667 | 207 | "95% of Americans are not allowed by law to invest in start-ups. Only ‘accredited investors’ are entitled to do so, but you can buy lottery tickets all you want or go to Las Vegas to gamble." This is why big money doesn't like crypto | https://www.reddit.com/r/ethtrader/comments/7u8wyu/95_of_americans_are_not_allowed_by_law_to_invest/ |
| r/ethtrader | 2024-01-28 | 35 | 45 | "Only accredited investors (ie Rich People) get access to the blue part. So retail has limited access to the most dynamic and highest return parts of the market, they have to settle for IPO leftovers. No wonder people are turning to crypto." | https://www.reddit.com/r/ethtrader/comments/1ad6qdm/only_accredited_investors_ie_rich_people_get/ |
| r/ethtrader | 2025-07-03 | 31 | 51 | Tokenized Stocks Are Finally a Reality, Future Is Crypto | https://www.reddit.com/r/ethtrader/comments/1lqi3ng/tokenized_stocks_are_finally_a_reality_future_is/ |
| r/ethtrader | 2023-08-26 | 26 | 46 | The US just introduced a tax proposal that could KILL DeFi as we know it. The U.S. Treasury and IRS just released proposed cryptocurrency regulations, that may deem DeFi applications like Uniswap, 1inch, Curve, MetaMask etc. to be brokers & be forced to implement KYC... | https://www.reddit.com/r/ethtrader/comments/161sf5v/the_us_just_introduced_a_tax_proposal_that_could/ |
| r/ethtrader | 2024-09-20 | 17 | 116 | Ondo Finance Drives Tokenized Treasuries to New Heights, Exceeding $2.2B in Market Value | https://www.reddit.com/r/ethtrader/comments/1fl3xsg/ondo_finance_drives_tokenized_treasuries_to_new/ |
| r/ethtrader | 2024-08-06 | 17 | 45 | Investors Sell BlackRock’s BUIDL Fund After a Volatile Weekend | https://www.reddit.com/r/ethtrader/comments/1elr41q/investors_sell_blackrocks_buidl_fund_after_a/ |
| r/ethtrader | 2024-10-19 | 14 | 66 | BlackRock pitches Binance, OKX and Deribit on using its BUIDL token for derivatives trading: Bloomberg | https://www.reddit.com/r/ethtrader/comments/1g73f2v/blackrock_pitches_binance_okx_and_deribit_on/ |
| r/ethtrader | 2024-12-31 | 13 | 59 | What will become of your USDTs with the imminent arrival of MiCA regulations? | https://www.reddit.com/r/ethtrader/comments/1hqfyae/what_will_become_of_your_usdts_with_the_imminent/ |
| r/ethtrader | 2025-09-16 | 6 | 7 | What do y'all think of Maple Finance? | https://www.reddit.com/r/ethtrader/comments/1ninke2/what_do_yall_think_of_maple_finance/ |
| r/ethtrader | 2025-01-09 | 4 | 46 | OM targets $10: Analysts see major upside for MANTRA Chain | https://www.reddit.com/r/ethtrader/comments/1hxb6kp/om_targets_10_analysts_see_major_upside_for/ |
| r/ethtrader | 2025-04-30 | 3 | 28 | Mantra links OM token crash to risky crypto exchange policies | https://www.reddit.com/r/ethtrader/comments/1kbfdz9/mantra_links_om_token_crash_to_risky_crypto/ |
| r/eupersonalfinance | 2025-07-01 | 52 | 87 | Robinhood launched tokenized US Stocks & ETFs in Europe 🇪🇺 | https://www.reddit.com/r/eupersonalfinance/comments/1lp2z0m/robinhood_launched_tokenized_us_stocks_etfs_in/ |
| r/IndianStockMarket | 2025-10-14 | 74 | 46 | Hey everyone. Ya'll should look into tokenized real estate ASAP. | https://www.reddit.com/r/IndianStockMarket/comments/1o6i1jw/hey_everyone_yall_should_look_into_tokenized_real/ |
| r/Kraken | 2026-03-05 | 16 | 8 | xStocks Remain Largest Provider of Tokenized Equities, Surpass $25 Billion in Total Transaction Volume | https://www.reddit.com/r/Kraken/comments/1rlspuc/xstocks_remain_largest_provider_of_tokenized/ |
| r/MANTRAChainIO | 2025-02-18 | 11 | 6 | Thesis for $OM Mantra | https://www.reddit.com/r/MANTRAChainIO/comments/1isbbo2/thesis_for_om_mantra/ |
| r/mauerstrassenwetten | 2025-07-10 | 44 | 10 | Robinhood - OpenAI Tokens | https://www.reddit.com/r/mauerstrassenwetten/comments/1lw65yj/robinhood_openai_tokens/ |
| r/Monad | 2026-01-24 | 54 | 7 | Why Monad Exists | https://www.reddit.com/r/Monad/comments/1qltoxx/why_monad_exists/ |
| r/Monad | 2025-10-27 | 38 | 41 | Monad Airdrop Allocation Reveal starts tomorrow | https://www.reddit.com/r/Monad/comments/1ohk1ge/monad_airdrop_allocation_reveal_starts_tomorrow/ |
| r/Monad | 2025-10-30 | 21 | 34 | thoughts on the monad airdrop | https://www.reddit.com/r/Monad/comments/1ok7fzo/thoughts_on_the_monad_airdrop/ |
| r/Monad | 2026-04-11 | 21 | 26 | Will monad hit 1$ what you think? | https://www.reddit.com/r/Monad/comments/1si5vm2/will_monad_hit_1_what_you_think/ |
| r/Monad | 2026-07-06 | 14 | 15 | Thoughts on monad here ? | https://www.reddit.com/r/Monad/comments/1upc0zp/thoughts_on_monad_here/ |
| r/Monad | 2026-06-15 | 10 | 44 | give me your most brutally honest feedback about Monad | https://www.reddit.com/r/Monad/comments/1u6im1i/give_me_your_most_brutally_honest_feedback_about/ |
| r/Ondo | 2025-02-15 | 27 | 57 | 🚨ONDO token removed from website | https://www.reddit.com/r/Ondo/comments/1iq9fws/ondo_token_removed_from_website/ |
| r/Ondo | 2026-05-15 | 12 | 42 | I was almost about to get back in the other day …why can’t people hold what they have ? Are people just trying to make a few bucks and dump ? If everyone just holds, ONDO would keep going up …why the constant selling pressure ? | https://www.reddit.com/r/Ondo/comments/1te1h6l/i_was_almost_about_to_get_back_in_the_other_day/ |
| r/Ondo | 2026-05-30 | 10 | 39 | If You Had $1,000, Would You Buy HBAR or ONDO? | https://www.reddit.com/r/Ondo/comments/1ts7ihl/if_you_had_1000_would_you_buy_hbar_or_ondo/ |
| r/Ondo | 2025-10-04 | 5 | 5 | Okay so if today you all have to explain what ondo is to your’s kid how would you explain RWA and yeild and usdy everything.. | https://www.reddit.com/r/Ondo/comments/1nxxmjm/okay_so_if_today_you_all_have_to_explain_what/ |
| r/Ondo | 2025-11-10 | 3 | 5 | Is Ondo vaporware besides USDY ? | https://www.reddit.com/r/Ondo/comments/1othj1a/is_ondo_vaporware_besides_usdy/ |
| r/opendoor | 2025-11-07 | 102 | 75 | Tokenization of Real Estate | https://www.reddit.com/r/opendoor/comments/1or64lw/tokenization_of_real_estate/ |
| r/PolymathNetwork | 2021-10-26 | 18 | 11 | Billions in private assets could be securitized on a blockchain and sold to traders. So why haven't security tokens taken off yet? | https://www.reddit.com/r/PolymathNetwork/comments/qgdu75/billions_in_private_assets_could_be_securitized/ |
| r/roastmystartup | 2026-04-21 | 4 | 6 | I built an MVP for real estate tokenization (RWA). Need a brutal roast before I drop $20k on legal fees. | https://www.reddit.com/r/roastmystartup/comments/1srumzp/i_built_an_mvp_for_real_estate_tokenization_rwa/ |
| r/RWA | 2026-03-08 | 6 | 4 | To Ondo Finance Leadership | https://www.reddit.com/r/RWA/comments/1ro55v7/to_ondo_finance_leadership/ |
| r/solana | 2025-07-10 | 69 | 40 | How do you see tokenized stocks performing on Solana long-term? | https://www.reddit.com/r/solana/comments/1lw3676/how_do_you_see_tokenized_stocks_performing_on/ |
| r/solana | 2025-07-03 | 41 | 31 | Solana’s Xstocks just hit $7.73M volume | https://www.reddit.com/r/solana/comments/1lqlr6i/solanas_xstocks_just_hit_773m_volume/ |
| r/solana | 2025-07-01 | 30 | 22 | Tokenized Stocks Are Now Live On Solana, With Krakenfx And XStocksFi | https://www.reddit.com/r/solana/comments/1looezj/tokenized_stocks_are_now_live_on_solana_with/ |
| r/StableCoins | 2026-06-09 | 8 | 11 | The off-ramp gap: why converting stablecoins to spendable fiat is still harder than it should be | https://www.reddit.com/r/StableCoins/comments/1u0yg5a/the_offramp_gap_why_converting_stablecoins_to/ |
| r/wallstreetbets | 2025-07-03 | 1182 | 153 | OpenAI says Robinhood's tokens aren't equity in the company | https://www.reddit.com/r/wallstreetbets/comments/1lqk5hj/openai_says_robinhoods_tokens_arent_equity_in_the/ |
| r/wallstreetbets | 2025-06-30 | 317 | 151 | Robinhood to offer tokenized shares of OpenAI, SpaceX to EU users in growth push | https://www.reddit.com/r/wallstreetbets/comments/1lod7vc/robinhood_to_offer_tokenized_shares_of_openai/ |
| r/Wallstreetsilver | 2022-02-17 | 46 | 5 | I got into crypto and I’m down a lot on goldfinch protocol what a mistake and even Bitcoin goes up then goes down and o knows what’s going on but I’m pissed! I think I’m going to stick to one thing cause it’s down 93% | https://www.reddit.com/r/Wallstreetsilver/comments/subuv7/i_got_into_crypto_and_im_down_a_lot_on_goldfinch/ |

---

## Appendix B — full search corpus, on-topic posts (1,753)

Every post surfaced by the 111 searches whose title or lede matches the topic keyword set
(`rwa`, `real world asset`, `token(ise|ize)`, `security token`, `STO`, `Ondo`, `USDY`, `OUSG`,
`BUIDL`, `BENJI`, `Centrifuge`, `Maple Finance`, `Goldfinch`, `RealT`, `Lofty`, `Parcl`, `Plume`,
`MANTRA`, `OM`, `private credit`, `KYC`, `AML`, `Travel Rule`, `accredited`, `permissioned`,
`compliant`, `compliance`, `Monad`, `xStocks`, `Robinhood`, `Securitize`, `Polymath`, `Polymesh`,
`tZERO`, `ERC-3643`, `MiCA`, `stablecoin`), with obvious off-topic subreddits filtered out.

This is raw collection output, deduplicated by post id. It includes bot posts, shill posts, and
dead subreddits — that is deliberate; the distribution is part of the evidence.

**Searches run (111 total).** Global keyword sweep: `RWA crypto` (top/relevance), `real world assets
tokenization`, `tokenized treasuries`, `tokenized real estate` (top/relevance), `tokenized stocks`
(top/relevance), `Ondo Finance`, `Ondo ONDO`, `Centrifuge crypto`, `Maple Finance`, `Goldfinch
crypto`, `BUIDL BlackRock`, `Franklin Templeton BENJI`, `USDY Ondo`, `security token offering`,
`security token`, `RealT tokenized`, `RealT real estate`, `Lofty AI real estate`, `Parcl`, `Plume
Network`, `MANTRA OM crypto`, `OM MANTRA crash`, `private credit crypto`, `KYC crypto`, `KYC DeFi`,
`compliant DeFi`, `permissioned DeFi`, `Travel Rule crypto`, `on-chain identity KYC`, `accredited
investor crypto`, `tokenization scam`, `Robinhood tokenized stocks`, `xStocks Backed`, `Monad
blockchain`, `Monad`. Subreddit-scoped sweep (`RWA`, `tokenization`, `KYC` in each): r/CryptoCurrency,
r/ethfinance, r/defi, r/CryptoMarkets, r/ethereum, r/solana, r/RWATimes, r/RealEstateInvesting,
r/investing, r/fatFIRE, r/Bogleheads, r/CryptoTechnology, r/ethdev, r/web3, r/stablecoins. Follow-up
sweep: `RealToken RealT investors`, `RealT Detroit crypto real estate`, `Ondo Finance tokenized
treasuries`, `OUSG Ondo treasury`, `Maple Finance syrupUSDC yield`, `Centrifuge Tinlake MakerDAO real
world`, `Goldfinch defaults loans`, `do you actually own the underlying asset token`, `no KYC DeFi
feature`, `KYC is bad crypto privacy`, `Securitize tokenized fund`, `BlackRock BUIDL fund tokenized`,
`Superstate Ondo Franklin tokenized money market`, `STO security token offering failed dead`, `tZERO
Polymath security tokens`, `Monad testnet mainnet`, `Monad airdrop`, `Plume RWA chain`, `Ondo Chain`,
`Robinhood OpenAI token`, `xStocks Solana Kraken`, `tokenized private credit default`, `institutional
DeFi adoption compliance`, `self custody vs custodian tokenized`, `anyone actually using tokenized
treasuries`, `I bought RealT tokens rent`, `my experience Lofty rent payout`, `USDY vs USDC yield
holding`, `ERC-3643 T-REX permissioned token`, `Polymesh compliance blockchain securities`,
`Chainlink CCIP banks tokenization`, `zero knowledge KYC proof identity`, `Monad RWA institutional`,
`Monad Mastercard partnership`, `regulated DeFi institutional whitelist Aave Arc`, `DeFi frontends
geoblocking US users`, `MiCA regulation crypto Europe`, `tokenized gold PAXG XAUT`, `Buttcoin
tokenization real world assets`, `STO 2018 security token dead`, `MANTRA OM rugpull investors lost`,
`OM token 90% crash Mantra JP Mullin`, `RWA project rug pull failed investors`, `BALL crypto NBA RWA
scam`.

**Searches that returned zero results** (recorded so they are not re-run): `on-chain identity KYC`,
`tokenized treasury yield vs T-bills`, `who owns the asset tokenized legal`, `whitelist wallet KYC
token transfer`, `RWA yield 5% treasuries onchain`, and all three r/RealEstateInvesting scoped
searches (`RWA`, `tokenization`, `KYC` — the subreddit's search returns nothing for these terms).

| Sub | Date | Score | Cmts | Title | URL |
|---|---|---|---|---|---|
| r/0xPolygon | 2024-10-04 | 45 | 14 | Polygon users can now invest in fractionalized real estate through Lofty | https://www.reddit.com/r/0xPolygon/comments/1fvv1yr/polygon_users_can_now_invest_in_fractionalized/ |
| r/0xPolygon | 2025-02-20 | 20 | 6 | Polygon & Ondo Finance Bring Tokenized U.S. Treasuries to Europe’s First Regulated RWA Marketplace | https://www.reddit.com/r/0xPolygon/comments/1iu0kgj/polygon_ondo_finance_bring_tokenized_us/ |
| r/0xPolygon | 2026-03-19 | 11 | 1 | Apex Group Commits $100B in Tokenized Assets to T-REX Ledger, New RWA Compliance Chain Built with Polygon CDK | https://www.reddit.com/r/0xPolygon/comments/1rya7zc/apex_group_commits_100b_in_tokenized_assets_to/ |
| r/2Web3 | 2026-06-18 | 1 | 0 | JPMorgan and Mastercard Just Tested Tokenized Treasuries on XRP Ledger | https://www.reddit.com/r/2Web3/comments/1u9a80y/jpmorgan_and_mastercard_just_tested_tokenized/ |
| r/aboutcryptoindustry | 2026-06-09 | 1 | 0 | SpaceX IPO: Kraken, Bybit, Coinbase, & Binance Lead the Crypto Rush Kraken and Bybit are closest to tokenized IPO access, while Coinbase, Binance, OKX, Bitget, Trade.xyz and Robinhood are offering different forms of SpaceX-linked exposure. | https://www.reddit.com/r/aboutcryptoindustry/comments/1u13ypz/spacex_ipo_kraken_bybit_coinbase_binance_lead_the/ |
| r/aboutcryptoindustry | 2026-07-01 | 1 | 0 | MiCA Day 1: Poland Becomes the Only EU Country Without Crypto Licensing | https://www.reddit.com/r/aboutcryptoindustry/comments/1ukm3i1/mica_day_1_poland_becomes_the_only_eu_country/ |
| r/aboutcryptoindustry | 2026-06-29 | 1 | 0 | MiCA’s July 1 Deadline: What It Means for Your Crypto in Europe | https://www.reddit.com/r/aboutcryptoindustry/comments/1uipq88/micas_july_1_deadline_what_it_means_for_your/ |
| r/ai_HotWheels | 2026-07-17 | 20 | 0 | United Parcle Service Cargo Carriers | https://www.reddit.com/r/ai_HotWheels/comments/1uyu005/united_parcle_service_cargo_carriers/ |
| r/AIGuild | 2025-07-03 | 14 | 0 | OpenAI Calls Out Robinhood’s ‘Tokenized Equity’ Gimmick | https://www.reddit.com/r/AIGuild/comments/1lqeh4m/openai_calls_out_robinhoods_tokenized_equity/ |
| r/Airdrop_TESTNET_WEB3 | 2025-02-24 | 1 | 2 | Next Big RWA Airdrop? Join for Free Too (Monad Testnet)! 🪂 | https://www.reddit.com/r/Airdrop_TESTNET_WEB3/comments/1iwrkp6/next_big_rwa_airdrop_join_for_free_too_monad/ |
| r/AlchemyPay | 2025-07-22 | 29 | 3 | Alchemy Pay Collaborates with Ondo Finance to Support Fiat On-Ramp for USDY, a Tokenized US Treasury-Backed Asset | https://www.reddit.com/r/AlchemyPay/comments/1m6qxl8/alchemy_pay_collaborates_with_ondo_finance_to/ |
| r/AlephZero | 2023-09-11 | 6 | 0 | Podcast Ep.11: KYC and AML rules are the road forward for institutional adoption and private DeFi | https://www.reddit.com/r/AlephZero/comments/16fs198/podcast_ep11_kyc_and_aml_rules_are_the_road/ |
| r/algorand | 2021-10-05 | 120 | 70 | Lofty.ai just sold their 25th property in 4 minutes. Do you own a piece of real estate on the Algorand blockchain? | https://www.reddit.com/r/algorand/comments/q1zv7f/loftyai_just_sold_their_25th_property_in_4/ |
| r/algorand | 2023-05-12 | 56 | 8 | Lofty / World’s First Real Estate LP | https://www.reddit.com/r/algorand/comments/13f9ewv/lofty_worlds_first_real_estate_lp/ |
| r/algorand | 2021-07-28 | 53 | 19 | The last 2 Lofty.ai properties sold out in less than 2 days! Real estate tokenization is here! | https://www.reddit.com/r/algorand/comments/otjdit/the_last_2_loftyai_properties_sold_out_in_less/ |
| r/algorand | 2024-03-25 | 49 | 6 | LoftyAI and Vesta Equity featured on Real Estate Tokenization: CNBC | https://www.reddit.com/r/algorand/comments/1bnqbv0/loftyai_and_vesta_equity_featured_on_real_estate/ |
| r/algorand | 2021-10-17 | 41 | 54 | Lofty.ai | https://www.reddit.com/r/algorand/comments/q9vovz/loftyai/ |
| r/algorand | 2022-06-28 | 27 | 18 | Lofty is creating a secondary marketplace for it's tokenized real estate | https://www.reddit.com/r/algorand/comments/vmxte4/lofty_is_creating_a_secondary_marketplace_for_its/ |
| r/algorand | 2022-03-17 | 26 | 28 | Please share your experience using lofty.ai | https://www.reddit.com/r/algorand/comments/tg1njs/please_share_your_experience_using_loftyai/ |
| r/algorand | 2022-05-27 | 25 | 32 | Lofty.ai | https://www.reddit.com/r/algorand/comments/uyzwm9/loftyai/ |
| r/AlgorandOfficial | 2021-12-15 | 225 | 55 | First Tokenized S&P Index Funds Launched on Securitize Markets. Tokenized on Algorand. | https://www.reddit.com/r/AlgorandOfficial/comments/rh3kp2/first_tokenized_sp_index_funds_launched_on/ |
| r/AlgorandOfficial | 2021-11-18 | 213 | 82 | Y Combinator-backed Lofty AI partners with Algorand Foundation to develop Tokenized Real Estate Marketplace | https://www.reddit.com/r/AlgorandOfficial/comments/qwwwze/y_combinatorbacked_lofty_ai_partners_with/ |
| r/AlgorandOfficial | 2021-11-04 | 109 | 91 | Invest in Real Estate on Algorand with Lofty.ai | https://www.reddit.com/r/AlgorandOfficial/comments/qmc0f2/invest_in_real_estate_on_algorand_with_loftyai/ |
| r/AlgorandOfficial | 2022-03-02 | 106 | 19 | You can now invest in real estate with ALGO and USDCa on the Lofty.ai Marketplace! | https://www.reddit.com/r/AlgorandOfficial/comments/t55iyz/you_can_now_invest_in_real_estate_with_algo_and/ |
| r/AlgorandOfficial | 2025-05-22 | 103 | 1 | Big congratulations to lofty_ai on surpassing $4M in rent distributed to investors 🏘️ | https://www.reddit.com/r/AlgorandOfficial/comments/1kt0d4h/big_congratulations_to_lofty_ai_on_surpassing_4m/ |
| r/AlgorandOfficial | 2021-07-30 | 102 | 134 | Hot Take: Tokenized Real Estate is kind of evil?? | https://www.reddit.com/r/AlgorandOfficial/comments/oun589/hot_take_tokenized_real_estate_is_kind_of_evil/ |
| r/AlgorandOfficial | 2023-04-11 | 101 | 44 | Lofty AI: Liquid real estate is coming | https://www.reddit.com/r/AlgorandOfficial/comments/12iqghi/lofty_ai_liquid_real_estate_is_coming/ |
| r/AlgorandOfficial | 2025-06-11 | 80 | 2 | Congrats to the whole @lofty_ai team for surpassing $80M+ TVL! 👏🔥 | https://www.reddit.com/r/AlgorandOfficial/comments/1l8q53w/congrats_to_the_whole_lofty_ai_team_for/ |
| r/AlgorandOfficial | 2026-05-21 | 56 | 4 | CLARITY Act: Who actually wins? | https://www.reddit.com/r/AlgorandOfficial/comments/1tjb06o/clarity_act_who_actually_wins/ |
| r/AlgorandOfficial | 2023-10-07 | 52 | 3 | Lofty AI has started alpha testing for their real estate liquidity pools internally this week | https://www.reddit.com/r/AlgorandOfficial/comments/1728rkr/lofty_ai_has_started_alpha_testing_for_their_real/ |
| r/AlgorandOfficial | 2023-03-06 | 49 | 16 | Lofty AI more information on the attack, services are back up now | https://www.reddit.com/r/AlgorandOfficial/comments/11jwouk/lofty_ai_more_information_on_the_attack_services/ |
| r/AlgorandOfficial | 2026-05-12 | 48 | 0 | Top 10 Real World Assets Projects by FDV | https://www.reddit.com/r/AlgorandOfficial/comments/1tarcax/top_10_real_world_assets_projects_by_fdv/ |
| r/AlgorandOfficial | 2024-03-25 | 46 | 0 | LoftyAI and Vesta Equity featured on Real Estate Tokenization: CNBC | https://www.reddit.com/r/AlgorandOfficial/comments/1bnhxk7/loftyai_and_vesta_equity_featured_on_real_estate/ |
| r/AlgorandOfficial | 2021-07-30 | 40 | 46 | Get yourself a piece of tokenized real estate! This is the 5th Lofty.ai property to go on sale | https://www.reddit.com/r/AlgorandOfficial/comments/oukhf8/get_yourself_a_piece_of_tokenized_real_estate/ |
| r/AllCryptoBets | 2026-01-06 | 1 | 8 | Want to add tokenized gold like PAXG/XAUT to my Portfolio..Any Thoughts? | https://www.reddit.com/r/AllCryptoBets/comments/1q5b9jj/want_to_add_tokenized_gold_like_paxgxaut_to_my/ |
| r/AllPOSUpdates | 2026-03-13 | 1 | 0 | If last week was about DeFi infrastructure arriving, this week was about institutions showing up. Aave DAO voted overwhelmingly to deploy on Monad with a $15M incentive package. MetaMask launched gas sponsorship, making Monad the first network where this feature is live. | https://www.reddit.com/r/AllPOSUpdates/comments/1rt2lc6/if_last_week_was_about_defi_infrastructure/ |
| r/AllScale | 2026-07-25 | 1 | 1 | Stablecoins 101: what "self-custody" actually means for your business money | https://www.reddit.com/r/AllScale/comments/1v5vmwz/stablecoins_101_what_selfcustody_actually_means/ |
| r/altcoin | 2025-10-14 | 1 | 1 | Been following Monad since its early testnet phase : here’s why I think it’s worth watching | https://www.reddit.com/r/altcoin/comments/1o6gkvr/been_following_monad_since_its_early_testnet/ |
| r/altcoinforum | 2023-02-12 | 1 | 0 | How Dusk’s Zero Knowledge solution is helping KYC/AML compliance for companies | https://www.reddit.com/r/altcoinforum/comments/110cwor/how_dusks_zero_knowledge_solution_is_helping/ |
| r/AltcoinTalk | 2025-08-20 | 1 | 0 | Solana News Today: Kraken and Bybit Launch xStocks for Tokenized U.S. Equity Trading on Solana https://share.google/k2S0W93ihTuUtvErD | https://www.reddit.com/r/AltcoinTalk/comments/1mv4a7j/solana_news_today_kraken_and_bybit_launch_xstocks/ |
| r/AltcoinTrader | 2023-02-12 | 1 | 5 | How Dusk’s Zero Knowledge solution is helping KYC/AML compliance for companies | https://www.reddit.com/r/AltcoinTrader/comments/110cx0q/how_dusks_zero_knowledge_solution_is_helping/ |
| r/altinvesting | 2026-07-10 | 1 | 0 | Anyone else think private credit gets ignored because it sounds boring? | https://www.reddit.com/r/altinvesting/comments/1uss98a/anyone_else_think_private_credit_gets_ignored/ |
| r/AltScope | 2026-02-05 | 2 | 4 | Whales are actively accumulating tokenized gold (XAUT / PAXG) | https://www.reddit.com/r/AltScope/comments/1qwjl4s/whales_are_actively_accumulating_tokenized_gold/ |
| r/AltScope | 2026-02-16 | 1 | 2 | OKX Secures EU Payment License to Launch Regulated Stablecoin Services Across Europe | https://www.reddit.com/r/AltScope/comments/1r6h58d/okx_secures_eu_payment_license_to_launch/ |
| r/AltScope | 2026-02-11 | 1 | 0 | Franklin Templeton and Binance Launch Tokenized Fund Collateral Program | https://www.reddit.com/r/AltScope/comments/1r23vm1/franklin_templeton_and_binance_launch_tokenized/ |
| r/amcstock | 2023-04-16 | 5706 | 512 | I have evidence that Robinhood, w/ Jump Trading, tokenized our stonks with FTX for Melvin | https://www.reddit.com/r/amcstock/comments/12o7eaj/i_have_evidence_that_robinhood_w_jump_trading/ |
| r/amcstock | 2021-11-17 | 1341 | 282 | The only reason why the board would not accept NFT security tokens proposed by Marc Cohodes | https://www.reddit.com/r/amcstock/comments/qw7kri/the_only_reason_why_the_board_would_not_accept/ |
| r/AMLCompliance | 2026-07-03 | 8 | 0 | FATF Travel Rule: Crypto Compliance in 2026 | https://www.reddit.com/r/AMLCompliance/comments/1umbpse/fatf_travel_rule_crypto_compliance_in_2026/ |
| r/AMLCompliance | 2026-05-21 | 4 | 1 | Transitioning from traditional trade compliance to Web3/Blockchain - Any advice? | https://www.reddit.com/r/AMLCompliance/comments/1tj434v/transitioning_from_traditional_trade_compliance/ |
| r/AMPToken | 2021-11-28 | 539 | 109 | Amp token is the next big thing in crypto, here’s why | https://www.reddit.com/r/AMPToken/comments/r3tw8f/amp_token_is_the_next_big_thing_in_crypto_heres/ |
| r/ApeMagazine | 2025-10-14 | 2 | 1 | If your friend is still fudding monad.. show him this picture.. Monad Airdrop Claim Portal opens tomorrow at 13:00 UTC | https://www.reddit.com/r/ApeMagazine/comments/1o68mku/if_your_friend_is_still_fudding_monad_show_him/ |
| r/ApeStockExchange | 2025-07-03 | 7 | 0 | Robinhood is tokenizing private companies and OpenAI is not happy about it. Warns consumers. | https://www.reddit.com/r/ApeStockExchange/comments/1lqdl59/robinhood_is_tokenizing_private_companies_and/ |
| r/Aptos | 2025-11-24 | 1 | 0 | The Rise of Real-World Assets and Aptos Is in the Conversation | https://www.reddit.com/r/Aptos/comments/1p5cbrc/the_rise_of_realworld_assets_and_aptos_is_in_the/ |
| r/AskeToroTeam | 2026-07-01 | 3 | 0 | MiCA is live today, here's what it actually means for crypto investors in Europe | https://www.reddit.com/r/AskeToroTeam/comments/1ukjtjt/mica_is_live_today_heres_what_it_actually_means/ |
| r/AskIreland | 2024-12-31 | 1 | 4 | Northern Ireland parcle delivery | https://www.reddit.com/r/AskIreland/comments/1hq4ps4/northern_ireland_parcle_delivery/ |
| r/AskUK | 2026-06-19 | 0 | 7 | Courier services that will amazon parcles for me? | https://www.reddit.com/r/AskUK/comments/1ua91co/courier_services_that_will_amazon_parcles_for_me/ |
| r/AtivosFinanceiros | 2026-08-03 | 3 | 5 | Vale a pena trocar corretoras internacionais de ações por bStocks (tokens BEP-20) na Binance? | https://www.reddit.com/r/AtivosFinanceiros/comments/1ve9253/vale_a_pena_trocar_corretoras_internacionais_de/ |
| r/AtlasEarthOfficial | 2026-03-12 | 8 | 6 | Random post but I'm the only one in my town and the top 10 that only has plots in town, everyone else has plots out of town. I'm sitting in 3rd place in town with 290 parcles. | https://www.reddit.com/r/AtlasEarthOfficial/comments/1rrvz2g/random_post_but_im_the_only_one_in_my_town_and/ |
| r/AtlasEarthOfficial | 2024-04-04 | 4 | 11 | Understanding stopping at 150 Parcles | https://www.reddit.com/r/AtlasEarthOfficial/comments/1bvudan/understanding_stopping_at_150_parcles/ |
| r/AusPropertyChat | 2025-08-11 | 0 | 9 | Discovering Tokenized Real Estate (And My First $50 Test) | https://www.reddit.com/r/AusPropertyChat/comments/1mmyl9u/discovering_tokenized_real_estate_and_my_first_50/ |
| r/australian | 2026-06-13 | 0 | 23 | New travel rule is insane what are you guys doing about it? | https://www.reddit.com/r/australian/comments/1u4twff/new_travel_rule_is_insane_what_are_you_guys_doing/ |
| r/AutoNewspaper | 2024-06-03 | 1 | 0 | [IN] - BlockDAG’s Keynote 2 goes viral as presale nears $40.8M, outshining VeChain (VET) and ONDO price updates / Times of India | https://www.reddit.com/r/AutoNewspaper/comments/1d75okj/in_blockdags_keynote_2_goes_viral_as_presale/ |
| r/AutoNewspaper | 2025-07-08 | 1 | 0 | [Finance] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1lup47l/finance_robinhood_ceo_downplays_openai_concerns/ |
| r/AutoNewspaper | 2025-07-08 | 1 | 0 | [Tech] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1lup481/tech_robinhood_ceo_downplays_openai_concerns_on/ |
| r/AutoNewspaper | 2025-07-08 | 1 | 0 | [Top Stories] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1lup48c/top_stories_robinhood_ceo_downplays_openai/ |
| r/AutoNewspaper | 2025-07-08 | 1 | 0 | [World] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1lup478/world_robinhood_ceo_downplays_openai_concerns_on/ |
| r/AutoNewspaper | 2025-07-07 | 1 | 0 | [Tech] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1ltxhpo/tech_robinhood_stock_tokens_face_scrutiny_in_the/ |
| r/AutoNewspaper | 2025-07-07 | 1 | 0 | [Finance] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1ltxhpe/finance_robinhood_stock_tokens_face_scrutiny_in/ |
| r/AutoNewspaper | 2025-07-07 | 1 | 0 | [World] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1ltxhqc/world_robinhood_stock_tokens_face_scrutiny_in_the/ |
| r/AutoNewspaper | 2025-07-07 | 1 | 0 | [Top Stories] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1ltxhqe/top_stories_robinhood_stock_tokens_face_scrutiny/ |
| r/AutoNewspaper | 2025-07-07 | 1 | 0 | [Europe] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning / NBC | https://www.reddit.com/r/AutoNewspaper/comments/1ltxhps/europe_robinhood_stock_tokens_face_scrutiny_in/ |
| r/Avax | 2025-08-08 | 56 | 9 | $AVAX is now the 2nd largest blockchain for BlackRock's BUIDL Fund by AUM. | https://www.reddit.com/r/Avax/comments/1mkwqa9/avax_is_now_the_2nd_largest_blockchain_for/ |
| r/Avax | 2023-08-30 | 14 | 2 | On-Chain Cash Management: Thematic Takeaways From Partner Discussions | https://www.reddit.com/r/Avax/comments/165uvef/onchain_cash_management_thematic_takeaways_from/ |
| r/Avax | 2025-09-12 | 2 | 1 | Avalanche just wrapped up one of its biggest summers yet (June → August 2025). From real-world asset tokenization to institutional credit rails and enterprise-grade infrastructure, the announcements show a clear trend: ✅ Adoption is happening on Avalanche ✅ Avalanche is where capital connects | https://www.reddit.com/r/Avax/comments/1nf30j0/avalanche_just_wrapped_up_one_of_its_biggest/ |
| r/azcoinnews | 2023-11-07 | 1 | 0 | Ondo Finance and Mantle Collaborate to Bridge DeFi and Real-World Assets with USDY | https://www.reddit.com/r/azcoinnews/comments/17ptowk/ondo_finance_and_mantle_collaborate_to_bridge/ |
| r/Backpack_official | 2025-02-23 | 10 | 15 | Monad is thriving! 💜  Here’s what you need to know about Testnet Week 1 👇  Drop your address in the replies, and we might just send you some MON 👀🔥 | https://www.reddit.com/r/Backpack_official/comments/1iw7c6w/monad_is_thriving_heres_what_you_need_to_know/ |
| r/Backpack_official | 2025-10-15 | 8 | 1 | The Monad Airdrop Claim Portal is open 💜 | https://www.reddit.com/r/Backpack_official/comments/1o73inb/the_monad_airdrop_claim_portal_is_open/ |
| r/Backpack_official | 2025-11-21 | 7 | 0 | Monad Faucet: How to Claim MON Testnet Tokens | https://www.reddit.com/r/Backpack_official/comments/1p32lif/monad_faucet_how_to_claim_mon_testnet_tokens/ |
| r/Backpack_official | 2026-07-27 | 7 | 3 | Backpack Securities has already crossed $1.8B in tokenized stock volume 👀 | https://www.reddit.com/r/Backpack_official/comments/1v80l7n/backpack_securities_has_already_crossed_18b_in/ |
| r/Backpack_official | 2025-11-12 | 6 | 0 | Monad Mainnet Launch: Official Date, MON Token Listing, and Airdrop Details | https://www.reddit.com/r/Backpack_official/comments/1ovh2sd/monad_mainnet_launch_official_date_mon_token/ |
| r/Backpack_official | 2026-07-15 | 4 | 0 | Is Backpack Exchange Regulated in Europe? | https://www.reddit.com/r/Backpack_official/comments/1uwxyb7/is_backpack_exchange_regulated_in_europe/ |
| r/BASE | 2026-04-23 | 16 | 14 | Base daily Recap | https://www.reddit.com/r/BASE/comments/1stgnkl/base_daily_recap/ |
| r/BASE | 2026-04-05 | 16 | 10 | Identity is the new Liquidity: How Base is quietly solving the KYC-DeFi dilemma. | https://www.reddit.com/r/BASE/comments/1scp7hu/identity_is_the_new_liquidity_how_base_is_quietly/ |
| r/BASE | 2026-03-24 | 14 | 9 | Compliance by Design: Scaling Institutional Bitcoin Yield through Tokenized RWAs on Base | https://www.reddit.com/r/BASE/comments/1s27dmz/compliance_by_design_scaling_institutional/ |
| r/BeermoneyNL | 2025-08-06 | 2 | 22 | Robinhood: gratis €20 euro aan crypto, en €30 aan tokenized stocks | https://www.reddit.com/r/BeermoneyNL/comments/1miy9bf/robinhood_gratis_20_euro_aan_crypto_en_30_aan/ |
| r/BeermoneyNL | 2025-08-21 | 0 | 33 | Robinhood (gewijzigd): gratis €50 euro aan crypto (+ €30 aan tokenized stocks) | https://www.reddit.com/r/BeermoneyNL/comments/1mw6noq/robinhood_gewijzigd_gratis_50_euro_aan_crypto_30/ |
| r/bell | 2025-08-05 | 5 | 5 | Plume network down? | https://www.reddit.com/r/bell/comments/1mhvtwa/plume_network_down/ |
| r/BetterOffline | 2026-04-07 | 7 | 1 | Real Issue with Private Credit | https://www.reddit.com/r/BetterOffline/comments/1sewcyk/real_issue_with_private_credit/ |
| r/binance | 2021-05-15 | 4015 | 903 | Will Binance Confiscate My $1.2M in 24 hours? | https://www.reddit.com/r/binance/comments/nctprg/will_binance_confiscate_my_12m_in_24_hours/ |
| r/BinanceTrading | 2021-12-19 | 1 | 0 | CHECK FACTR TOKEN DEFACTOR PROJECT ON CENTRIFUGE CHICO CRYPTO'S HIDDEN GEM | https://www.reddit.com/r/BinanceTrading/comments/rjuzev/check_factr_token_defactor_project_on_centrifuge/ |
| r/BingX | 2026-06-16 | 9 | 7 | What Is SpaceX Tokenized Stock (SPCXB) and How to Buy It? | https://www.reddit.com/r/BingX/comments/1u7fbhj/what_is_spacex_tokenized_stock_spcxb_and_how_to/ |
| r/BingX | 2026-07-10 | 8 | 6 | What are Robinhood Tokenized Stocks HOODX (xStocks) and HOODON (Ondo) and How to Buy? | https://www.reddit.com/r/BingX/comments/1ussqn4/what_are_robinhood_tokenized_stocks_hoodx_xstocks/ |
| r/BingX | 2026-06-04 | 8 | 9 | How to Buy Tokenized Stocks: The Ultimate Beginner's Guide | https://www.reddit.com/r/BingX/comments/1twwzsd/how_to_buy_tokenized_stocks_the_ultimate/ |
| r/BingX | 2026-05-09 | 2 | 0 | 📊 Daily Crypto Market Mega-Update / BTC $78.4K, Altcoin ETFs Rotate, AI & RWA Sectors Diverge | https://www.reddit.com/r/BingX/comments/1t88ngm/daily_crypto_market_megaupdate_btc_784k_altcoin/ |
| r/Bitcoin | 2017-12-08 | 13958 | 1556 | Us Senate Bill S.1241 to criminalize concealed ownership of Bitcoin | https://www.reddit.com/r/Bitcoin/comments/7iey6q/us_senate_bill_s1241_to_criminalize_concealed/ |
| r/Bitcoin | 2021-06-22 | 1102 | 556 | Governments Planning a Global Coordinated Attack on Bitcoin from Next Month Onwards [Due Diligence] | https://www.reddit.com/r/Bitcoin/comments/o5lhmu/governments_planning_a_global_coordinated_attack/ |
| r/Bitcoin | 2026-05-29 | 111 | 56 | Self-Custody: Convenience vs Security | https://www.reddit.com/r/Bitcoin/comments/1tr01ms/selfcustody_convenience_vs_security/ |
| r/Bitcoin | 2026-07-06 | 33 | 10 | MiCA-Compliant And Truly Yours: The Lightning Debit Card Changing Bitcoin Payments In Europe | https://www.reddit.com/r/Bitcoin/comments/1uovtrz/micacompliant_and_truly_yours_the_lightning_debit/ |
| r/Bitcoin | 2019-11-01 | 30 | 25 | Insider info on MAJOR possible scam, targeting non-accredited crypto investors | https://www.reddit.com/r/Bitcoin/comments/dq39yw/insider_info_on_major_possible_scam_targeting/ |
| r/Bitcoin | 2026-01-12 | 18 | 10 | Get everything currently on an exchange off soon or risk censorship of your crypto beyond KYC. | https://www.reddit.com/r/Bitcoin/comments/1qb42vh/get_everything_currently_on_an_exchange_off_soon/ |
| r/bitcoin_com | 2026-07-27 | 8 | 3 | Bitcoin fell from $120K to $64K. In the same stretch, tokenized stocks on-chain hit a record $2.26 billion market cap and Hyperliquid did more volume in real-world assets than in crypto for the first time ever. | https://www.reddit.com/r/bitcoin_com/comments/1v7ni6t/bitcoin_fell_from_120k_to_64k_in_the_same_stretch/ |
| r/BitcoinAUS | 2026-06-20 | 26 | 32 | Will Australia’s new crypto Travel Rule quietly drain liquidity from local exchanges? | https://www.reddit.com/r/BitcoinAUS/comments/1uap7zo/will_australias_new_crypto_travel_rule_quietly/ |
| r/BitcoinAUS | 2026-07-30 | 16 | 25 | TRAVEL RULE | https://www.reddit.com/r/BitcoinAUS/comments/1vb5po8/travel_rule/ |
| r/BitcoinAUS | 2026-08-03 | 6 | 1 | Travel rule help | https://www.reddit.com/r/BitcoinAUS/comments/1ve702t/travel_rule_help/ |
| r/BitcoinCA | 2018-01-29 | 56 | 21 | Toronto-based 3iQ Corp. has received formal approval from Canadian securities regulators create a crypto fund that will initially hold 50% in bitcoin, 35% in ether, and 15% in litecoin. Fund to be RRSP/TFSA eligible and launch to accredited investors in a few weeks | https://www.reddit.com/r/BitcoinCA/comments/7tp2av/torontobased_3iq_corp_has_received_formal/ |
| r/BitcoinFrance | 2025-12-17 | 1 | 1 | Travel rule, DAC8 : l'Etat espionne vos cryptos | https://www.reddit.com/r/BitcoinFrance/comments/1poy96v/travel_rule_dac8_letat_espionne_vos_cryptos/ |
| r/BitgetReddit | 2026-05-08 | 2 | 0 | 📣 ONDO is gaining renewed attention as the RWA narrative heats up. 🔥 | https://www.reddit.com/r/BitgetReddit/comments/1t6ynfu/ondo_is_gaining_renewed_attention_as_the_rwa/ |
| r/bitJob | 2020-04-10 | 3 | 0 | [HIRING] Compliance Officer at Rio DeFi | https://www.reddit.com/r/bitJob/comments/fydjfy/hiring_compliance_officer_at_rio_defi/ |
| r/BitMartExchange | 2026-05-20 | 12 | 22 | State of RWA 2026: TVL hit $24.6B but Treasury tokenization is still at 0.063% market penetration | https://www.reddit.com/r/BitMartExchange/comments/1tioe14/state_of_rwa_2026_tvl_hit_246b_but_treasury/ |
| r/BitMartExchange | 2026-05-14 | 11 | 41 | 100 Amendments Later: Why the CLARITY Act Might Be a Trojan Horse for DeFi. | https://www.reddit.com/r/BitMartExchange/comments/1tdc02i/100_amendments_later_why_the_clarity_act_might_be/ |
| r/BitMartExchange | 2025-12-01 | 11 | 9 | Real-world assets are expanding on Arbitrum. | https://www.reddit.com/r/BitMartExchange/comments/1pbsr3w/realworld_assets_are_expanding_on_arbitrum/ |
| r/BitunixCrypto | 2026-07-18 | 1 | 0 | ONDO CRO Perpetual Setups: Long/Short Tokenization Rotation | https://www.reddit.com/r/BitunixCrypto/comments/1v03y8g/ondo_cro_perpetual_setups_longshort_tokenization/ |
| r/BitunixCrypto | 2026-01-09 | 1 | 0 | Crypto Market Pulse: January 9, 2026 - Perpetual Futures Trader Edition — Bitunix KYC free ✅ | https://www.reddit.com/r/BitunixCrypto/comments/1q8mlaj/crypto_market_pulse_january_9_2026_perpetual/ |
| r/BitunixCrypto | 2026-07-22 | 1 | 0 | AI TAO Perpetual Setups: Long/Short Compute Rotation Bracket | https://www.reddit.com/r/BitunixCrypto/comments/1v3vv7c/ai_tao_perpetual_setups_longshort_compute/ |
| r/BitunixCrypto | 2026-07-21 | 1 | 0 | ONDO AAVE Perpetual Setups: Long/Short Capital Rotation Memo | https://www.reddit.com/r/BitunixCrypto/comments/1v2qfhu/ondo_aave_perpetual_setups_longshort_capital/ |
| r/Bitvavo | 2024-11-27 | 8 | 65 | Travel rule? What about this? Exit Bitvavo? | https://www.reddit.com/r/Bitvavo/comments/1h14dpx/travel_rule_what_about_this_exit_bitvavo/ |
| r/BlackberryAI | 2026-02-13 | 1 | 1 | Private credit risky | https://www.reddit.com/r/BlackberryAI/comments/1r3nhcp/private_credit_risky/ |
| r/BlockChain_info | 2018-12-13 | 1 | 0 | With Technology Innovation Board and Emerging Policies, How Will STO Evolve? | https://www.reddit.com/r/BlockChain_info/comments/a5pwlm/with_technology_innovation_board_and_emerging/ |
| r/blockchainJobs | 2020-04-10 | 2 | 0 | [HIRING] Compliance Officer at Rio DeFi | https://www.reddit.com/r/blockchainJobs/comments/fydkg0/hiring_compliance_officer_at_rio_defi/ |
| r/BlockchainStartups | 2025-09-01 | 10 | 48 | anyone else building around tokenized real estate? | https://www.reddit.com/r/BlockchainStartups/comments/1n5byxk/anyone_else_building_around_tokenized_real_estate/ |
| r/blockfi | 2022-11-07 | 24 | 42 | Announcing: BlockFi Yield for U.S clients verified as accredited investors | https://www.reddit.com/r/blockfi/comments/yop6qi/announcing_blockfi_yield_for_us_clients_verified/ |
| r/BlockLore | 2025-06-05 | 1 | 0 | Plume Network Launches Genesis Mainnet to Power DeFi Integration with Real-World Assets | https://www.reddit.com/r/BlockLore/comments/1l46ij3/plume_network_launches_genesis_mainnet_to_power/ |
| r/BlockzHub | 2026-06-18 | 1 | 0 | Bitcoin Treasuries, Quantum Security and Tokenized Markets | https://www.reddit.com/r/BlockzHub/comments/1u991lb/bitcoin_treasuries_quantum_security_and_tokenized/ |
| r/BlockzHub | 2025-06-06 | 1 | 0 | Maple Finance Unleashes syrupUSD on Solana with $30M Boost for DeFi Lending | https://www.reddit.com/r/BlockzHub/comments/1l4vwpf/maple_finance_unleashes_syrupusd_on_solana_with/ |
| r/BlockzHub | 2025-06-24 | 1 | 0 | DeFi Development Corp. and Kraken Partner to Tokenize U.S. Stock on Solana | https://www.reddit.com/r/BlockzHub/comments/1ljgn24/defi_development_corp_and_kraken_partner_to/ |
| r/BlockzHub | 2025-04-14 | 1 | 0 | Mantra CEO Blames Centralized Exchanges for OM Token's Dramatic 90% Crash | https://www.reddit.com/r/BlockzHub/comments/1jyya8r/mantra_ceo_blames_centralized_exchanges_for_om/ |
| r/BlockzHub | 2025-05-20 | 1 | 0 | Crypto.com and Canary Capital Unveil Innovative CRO Trust for U.S. Investors | https://www.reddit.com/r/BlockzHub/comments/1kregoi/cryptocom_and_canary_capital_unveil_innovative/ |
| r/BlockzHub | 2025-07-24 | 1 | 0 | Franklin Templeton Taps VeChain for Blockchain-Powered Enterprise Payments | https://www.reddit.com/r/BlockzHub/comments/1m8fvqj/franklin_templeton_taps_vechain_for/ |
| r/BlockzHub | 2025-04-19 | 1 | 0 | Crypto Market Turmoil: Mantra's OM Token Continues To Plummet Amid Coinbase's Bearish Forecast | https://www.reddit.com/r/BlockzHub/comments/1k2zd62/crypto_market_turmoil_mantras_om_token_continues/ |
| r/Blofin | 2025-07-28 | 1 | 2 | Tokenized Stocks in DeFi: 24/7 Trading, Yield, and New Strategies Unlocked? | https://www.reddit.com/r/Blofin/comments/1mblgge/tokenized_stocks_in_defi_247_trading_yield_and/ |
| r/Blofin | 2026-07-19 | 1 | 0 | ONDO CRO Perpetual Setups: Long/Short Tokenization Rotation | https://www.reddit.com/r/Blofin/comments/1v12bz6/ondo_cro_perpetual_setups_longshort_tokenization/ |
| r/Blofin | 2026-06-01 | 1 | 1 | BloFin — Volatility Breakout Risk Map: 80+ Coins Where the Next Big Move Could Be a Squeeze or a Trap | https://www.reddit.com/r/Blofin/comments/1tu9srm/blofin_volatility_breakout_risk_map_80_coins/ |
| r/BMNRInvestors | 2026-05-09 | 35 | 4 | BlackRock to launch tokenized money-market funds on ETH | https://www.reddit.com/r/BMNRInvestors/comments/1t89go0/blackrock_to_launch_tokenized_moneymarket_funds/ |
| r/bnbchainofficial | 2026-06-01 | 1 | 0 | The Next Step for Tokenized Equities: Funding Paths Matter After Assets Move Onchain | https://www.reddit.com/r/bnbchainofficial/comments/1tttfvt/the_next_step_for_tokenized_equities_funding/ |
| r/bnbchainofficial | 2026-07-24 | 1 | 0 | BNB Chain takes 61.7% of Franklin Templeton’s Benji platform | https://www.reddit.com/r/bnbchainofficial/comments/1v55c5c/bnb_chain_takes_617_of_franklin_templetons_benji/ |
| r/Bogleheads | 2025-04-19 | 150 | 51 | After 8 years, I finally made the switch. | https://www.reddit.com/r/Bogleheads/comments/1k32eb0/after_8_years_i_finally_made_the_switch/ |
| r/Bogleheads | 2025-02-12 | 110 | 60 | MIL being ripped off by JPM advisory services. Any recourse? | https://www.reddit.com/r/Bogleheads/comments/1inlmex/mil_being_ripped_off_by_jpm_advisory_services_any/ |
| r/Bogleheads | 2026-03-24 | 3 | 7 | NYST to tokenize securities | https://www.reddit.com/r/Bogleheads/comments/1s2mvfe/nyst_to_tokenize_securities/ |
| r/Bogleheads | 2024-07-11 | 1 | 5 | Are any Accredited Investor opportunities actually worth it? | https://www.reddit.com/r/Bogleheads/comments/1e0szlz/are_any_accredited_investor_opportunities/ |
| r/Bogleheads | 2026-03-10 | 0 | 9 | How do Geopolitics, Macroeconomics, Fed Policy, Tech affect Bogleheads strategy? | https://www.reddit.com/r/Bogleheads/comments/1rpl5hu/how_do_geopolitics_macroeconomics_fed_policy_tech/ |
| r/BraveNewCoin | 2024-03-02 | 1 | 0 | Ondo USDY Treasuries Token Now Available on Sui | https://www.reddit.com/r/BraveNewCoin/comments/1b4sujf/ondo_usdy_treasuries_token_now_available_on_sui/ |
| r/BraveNewCoin | 2024-02-07 | 1 | 0 | Ondo Finance Brings Real-World Assets and Yield-Bearing Stablecoin-Alternative, USDY, to Sui | https://www.reddit.com/r/BraveNewCoin/comments/1al947z/ondo_finance_brings_realworld_assets_and/ |
| r/btc | 2026-07-08 | 1 | 2 | MiCA proved most "crypto companies" were never really companies. | https://www.reddit.com/r/btc/comments/1uqs3fo/mica_proved_most_crypto_companies_were_never/ |
| r/BTCCReferralCodes | 2026-06-05 | 1 | 0 | BTCC No-KYC Crypto Trading — BTC Dominance Escape Routes: 80+ Altcoins That Could Matter if Rotation Opens Up | https://www.reddit.com/r/BTCCReferralCodes/comments/1txtwst/btcc_nokyc_crypto_trading_btc_dominance_escape/ |
| r/BTCCReferralCodes | 2026-06-13 | 1 | 0 | The Policy-Catalyst Board: XRP, ETH, SOL, LINK, ONDO, SUI and the Regulation Trade / June 13, 2026 | https://www.reddit.com/r/BTCCReferralCodes/comments/1u4l51g/the_policycatalyst_board_xrp_eth_sol_link_ondo/ |
| r/BTCCReferralCodes | 2026-05-30 | 1 | 0 | Cross-Sector Crypto Trader Plan: AI, DeFi, Memes, L1s, RWA, Gaming, Privacy, and Stablecoin Signals | https://www.reddit.com/r/BTCCReferralCodes/comments/1trwczs/crosssector_crypto_trader_plan_ai_defi_memes_l1s/ |
| r/Buffalo | 2026-07-24 | 226 | 93 | Buffalo housing prices have gone up 100% since start of pandemic, most in country | https://www.reddit.com/r/Buffalo/comments/1v5lsrf/buffalo_housing_prices_have_gone_up_100_since/ |
| r/Buttcoin | 2025-04-15 | 115 | 20 | Coffezilla interviewing the "CEO" of Mantra/OM, the recent $6B crypto fiasco crash (rug-pull) | https://www.reddit.com/r/Buttcoin/comments/1k017el/coffezilla_interviewing_the_ceo_of_mantraom_the/ |
| r/Buttcoin | 2026-03-22 | 112 | 18 | RealT: Crypto landlord’s real estate model in Detroit is collapsing | https://www.reddit.com/r/Buttcoin/comments/1s0q15w/realt_crypto_landlords_real_estate_model_in/ |
| r/Buttcoin | 2025-07-03 | 87 | 6 | Detroit sues crypto landlord RealT over blight, tenant harm | https://www.reddit.com/r/Buttcoin/comments/1lqnwu1/detroit_sues_crypto_landlord_realt_over_blight/ |
| r/Buttcoin | 2022-08-18 | 78 | 29 | The Great stablecoin scam | https://www.reddit.com/r/Buttcoin/comments/wrsuep/the_great_stablecoin_scam/ |
| r/Buttcoin | 2025-08-24 | 55 | 93 | What is the value of tokenizing anything? Also, partial ownership of real estate has been possible for centuries. | https://www.reddit.com/r/Buttcoin/comments/1mz8djq/what_is_the_value_of_tokenizing_anything_also/ |
| r/Buttcoin | 2026-07-30 | 36 | 13 | "RealToken", a Cryptocurrency Real Estate Company That Trapped Thousands of Investors / WSJ | https://www.reddit.com/r/Buttcoin/comments/1vak5x5/realtoken_a_cryptocurrency_real_estate_company/ |
| r/ButtcoinTNB | 2025-04-02 | 6 | 0 | Buttrillions | https://www.reddit.com/r/ButtcoinTNB/comments/1jpsycs/buttrillions/ |
| r/BYDFiCryptoExchange | 2026-06-16 | 1 | 1 | Narrative Rotation Alert: AI, GameFi, L2s & Memes — 100+ Coins Analyzed / June 16, 2026 | https://www.reddit.com/r/BYDFiCryptoExchange/comments/1u788pn/narrative_rotation_alert_ai_gamefi_l2s_memes_100/ |
| r/BYDFiCryptoExchange | 2026-05-25 | 1 | 1 | Perps, Liquidations, and Whale Flow: The Leverage Map Before the Next Move / May 25, 2026 | https://www.reddit.com/r/BYDFiCryptoExchange/comments/1tnohkq/perps_liquidations_and_whale_flow_the_leverage/ |
| r/BYDFiCryptoExchange | 2026-07-22 | 1 | 0 | SOL JTO Perpetual Setups: Long/Short Liquidity Inventory Memo | https://www.reddit.com/r/BYDFiCryptoExchange/comments/1v3wkwf/sol_jto_perpetual_setups_longshort_liquidity/ |
| r/cardano | 2019-05-17 | 42 | 35 | Polymath Has Partnered With Cardano (ADA) Founder Charles Hoskinson | https://www.reddit.com/r/cardano/comments/bpmrdb/polymath_has_partnered_with_cardano_ada_founder/ |
| r/cardano | 2021-05-10 | 42 | 5 | Week 04 - Plutus Pioneer Program | https://www.reddit.com/r/cardano/comments/n9c9wz/week_04_plutus_pioneer_program/ |
| r/CeekClub | 2025-11-24 | 4 | 1 | $ONDO just dropped $25M into Figure’s YLDS stablecoin to back its $777M tokenized Treasurys fund. | https://www.reddit.com/r/CeekClub/comments/1p5qwjq/ondo_just_dropped_25m_into_figures_ylds/ |
| r/CelciusNetwork | 2022-04-12 | 40 | 49 | Celsius is through for me. they will no long allow united states citizens to earn on any new crypto. just got the email 5 minutes ago. only accredited investors will be able to continue using as normal. united states love fucking the middle class | https://www.reddit.com/r/CelciusNetwork/comments/u20j6a/celsius_is_through_for_me_they_will_no_long_allow/ |
| r/CelsiusNetwork | 2022-08-09 | 284 | 190 | For those US UNACCREDITED investors who got put into earn accounts that were only for ACCREDITED investors by SEC ruling we need to keep pushing to be grouped with CUSTODY accts | https://www.reddit.com/r/CelsiusNetwork/comments/wk4671/for_those_us_unaccredited_investors_who_got_put/ |
| r/CelsiusNetwork | 2022-04-24 | 94 | 77 | SEC plans to 10x the definition of “accredited investor” from $1 million to $10 million | https://www.reddit.com/r/CelsiusNetwork/comments/uajuxm/sec_plans_to_10x_the_definition_of_accredited/ |
| r/CelsiusNetwork | 2022-04-19 | 6 | 18 | Accredited Investors | https://www.reddit.com/r/CelsiusNetwork/comments/u7a32u/accredited_investors/ |
| r/CelsiusNetwork | 2022-05-01 | 5 | 16 | Accredited Investor USA - Not allowed to OTC? | https://www.reddit.com/r/CelsiusNetwork/comments/ug3sc9/accredited_investor_usa_not_allowed_to_otc/ |
| r/CelsiusNetwork | 2022-01-16 | 5 | 16 | New Accredited Investor option | https://www.reddit.com/r/CelsiusNetwork/comments/s5a0ys/new_accredited_investor_option/ |
| r/cex_io | 2025-07-18 | 1 | 1 | 🍯 Sweeten your crypto journey! Maple Finance (SYRUP) is now available on CEX•IO! | https://www.reddit.com/r/cex_io/comments/1m39qop/sweeten_your_crypto_journey_maple_finance_syrup/ |
| r/cexio | 2025-07-18 | 1 | 1 | 🍯 Sweeten your crypto journey! Maple Finance (SYRUP) is now available on CEX•IO! | https://www.reddit.com/r/cexio/comments/1m39tf2/sweeten_your_crypto_journey_maple_finance_syrup/ |
| r/Chainlink | 2024-10-22 | 93 | 4 | Chainlink Announces CCIP Private Transactions, Enabling Financial Institutions To Compliantly Connect Private Chains to the Multi-Chain Economy | https://www.reddit.com/r/Chainlink/comments/1g99jrk/chainlink_announces_ccip_private_transactions/ |
| r/Chainlink | 2025-02-08 | 69 | 24 | Sergey With DJT Jr. at the Ondo Summit | https://www.reddit.com/r/Chainlink/comments/1ikcmxy/sergey_with_djt_jr_at_the_ondo_summit/ |
| r/Chainlink | 2024-09-30 | 66 | 4 | Chainlink Labs is officially partnering with ANZ—a leading Australian bank with over A$1 trillion in AUM—in the Monetary Authority of Singapore's Project Guardian.  Chainlink CCIP will help enable the secure cross-chain exchange of tokenized RWAs. | https://www.reddit.com/r/Chainlink/comments/1fsuym1/chainlink_labs_is_officially_partnering_with_anza/ |
| r/Chainlink | 2026-02-11 | 58 | 9 | Ondo Finance adopts Chainlink as its official data oracle to accelerate adoption of tokenized stocks & ETFs. | https://www.reddit.com/r/Chainlink/comments/1r22iy6/ondo_finance_adopts_chainlink_as_its_official/ |
| r/Chainlink | 2024-03-04 | 23 | 0 | Weekly Wrap: Chainlink Co-Founder Sergey Nazarov Says Bitcoin ETFs Open Door To Tokenization - February 26 - March 03, 2024 | https://www.reddit.com/r/Chainlink/comments/1b6a39j/weekly_wrap_chainlink_cofounder_sergey_nazarov/ |
| r/Chainlink | 2024-03-04 | 21 | 0 | 3 key problems #CCIP’s universal integration gateway solves for banks: | https://www.reddit.com/r/Chainlink/comments/1b6np2l/3_key_problems_ccips_universal_integration/ |
| r/Chainlink | 2024-02-12 | 16 | 1 | Weekly Wrap: Paxos Adopts Chainlink's PayPal USD Price Feed to Accelerate Tokenized RWA Economy - February 05 - February 11, 2024 | https://www.reddit.com/r/Chainlink/comments/1aou47p/weekly_wrap_paxos_adopts_chainlinks_paypal_usd/ |
| r/Chainlink | 2024-02-14 | 15 | 0 | Chainlink is enabling tokenization in capital markets to transition from proof-of-concept to production. | https://www.reddit.com/r/Chainlink/comments/1aqemk7/chainlink_is_enabling_tokenization_in_capital/ |
| r/Chainlink | 2026-06-29 | 15 | 12 | CHAINLINK  •  OFFICIAL ANNOUNCEMENT WRAP-UP  •  WEEK OF JUNE 16–22, 2026 | https://www.reddit.com/r/Chainlink/comments/1uiu4q9/chainlink_official_announcement_wrapup_week_of/ |
| r/Chainlink | 2023-09-28 | 13 | 2 | NEW INDUSTRY REPORT: Cross-Chain Settlement of Tokenized Assets Using CCIP | https://www.reddit.com/r/Chainlink/comments/16ult4v/new_industry_report_crosschain_settlement_of/ |
| r/Chainlink | 2023-09-18 | 11 | 0 | Weekly Wrap: Leading Australian Bank ANZ Australia Successfully Demonstrates How Chainlink CCIP Enables Cross-Chain Tokenized Asset Settlement - September 11 - September 17 | https://www.reddit.com/r/Chainlink/comments/16lpbi3/weekly_wrap_leading_australian_bank_anz_australia/ |
| r/Chainlink | 2024-07-14 | 6 | 0 | Weekly Wrap: Sergey Nazarov's EthCC Keynote Highlights Rise Of Chainlink-Powered Tokenized Assets - July 08 - July 14, 2024  | https://www.reddit.com/r/Chainlink/comments/1e3fabs/weekly_wrap_sergey_nazarovs_ethcc_keynote/ |
| r/Chainlink | 2024-07-01 | 2 | 0 | Weekly Wrap: WisdomTree and Chainlink: Capitalizing On The Fund Tokenization Opportunity - June 24 - June 30, 2024  | https://www.reddit.com/r/Chainlink/comments/1dsunb6/weekly_wrap_wisdomtree_and_chainlink_capitalizing/ |
| r/ChatGPTPro | 2025-07-07 | 3 | 2 | Anyone in the EU try this Robinhood promo with the OpenAI/SpaceX tokens? | https://www.reddit.com/r/ChatGPTPro/comments/1ltkvtu/anyone_in_the_eu_try_this_robinhood_promo_with/ |
| r/CitizenWatchNews | 2026-02-19 | 1 | 1 | Warning bell for small businesses: Blue Owl freezes $1.7 billion retail credit fund, private lending stress hits $3 trillion market | https://www.reddit.com/r/CitizenWatchNews/comments/1r9b9sx/warning_bell_for_small_businesses_blue_owl/ |
| r/Cleveland | 2026-07-31 | 27 | 5 | The $140M Real Estate Company That Trapped Thousands of Investors / WSJ | https://www.reddit.com/r/Cleveland/comments/1vbsk5w/the_140m_real_estate_company_that_trapped/ |
| r/Coin_Beacon | 2026-07-29 | 2 | 0 | RWA Was the Only Crypto Sector That Grew YoY | https://www.reddit.com/r/Coin_Beacon/comments/1va2eoh/rwa_was_the_only_crypto_sector_that_grew_yoy/ |
| r/Coinbase | 2026-07-03 | 2 | 9 | Coinbase keeps sending me in circles on a frozen SOL withdrawal — OFAC, Luxembourg, Travel Rule, no clear answer | https://www.reddit.com/r/Coinbase/comments/1umsn3z/coinbase_keeps_sending_me_in_circles_on_a_frozen/ |
| r/coincryptonewz | 2025-07-16 | 1 | 0 | ONDO Surges After BNB Chain Deal, Eyes $1.60 Price Target | https://www.reddit.com/r/coincryptonewz/comments/1m12nkf/ondo_surges_after_bnb_chain_deal_eyes_160_price/ |
| r/CoinInsiderMagazine | 2025-09-10 | 1 | 0 | Kraken Brings Tokenised US Securities to Europe via xStocks | https://www.reddit.com/r/CoinInsiderMagazine/comments/1nddlnv/kraken_brings_tokenised_us_securities_to_europe/ |
| r/coinmarketbag | 2022-01-21 | 2 | 0 | Goldfinch GFi Coin Crypto New On Coinbase- Price Prediction and Technical Analysis January 2022 | https://www.reddit.com/r/coinmarketbag/comments/s8y637/goldfinch_gfi_coin_crypto_new_on_coinbase_price/ |
| r/coinmarketbag | 2022-04-03 | 1 | 0 | Goldfinch Price Prediction Coinbase Pro Listing Goldfinch Token Crypto Loans News Today GFI Token | https://www.reddit.com/r/coinmarketbag/comments/tv0wq0/goldfinch_price_prediction_coinbase_pro_listing/ |
| r/coinmarketbag | 2022-03-04 | 1 | 0 | Goldfinch - GFI Crypto Prediction and Technical Analysis February 2022 | https://www.reddit.com/r/coinmarketbag/comments/t6aimv/goldfinch_gfi_crypto_prediction_and_technical/ |
| r/coinmarketbag | 2022-03-04 | 1 | 0 | Crypto Gambling for huge returns (Goldfinch Protocol) 🤑🤟💪 | https://www.reddit.com/r/coinmarketbag/comments/t69aor/crypto_gambling_for_huge_returns_goldfinch/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | $GOLDFINCH - GOLDFINCH FINANCE TOKEN CRYPTO COIN ALTCOIN HOW TO BUY NFT NFTS BSC ETH BTC NEW HOTBIT | https://www.reddit.com/r/coinmarketbag/comments/t658m4/goldfinch_goldfinch_finance_token_crypto_coin/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | Goldfinch Protocol CRYPTO TOKEN | https://www.reddit.com/r/coinmarketbag/comments/t653f0/goldfinch_protocol_crypto_token/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | Crypto Projects That Promise? Are They the Future? / Shade, Exotic, Goldfinch, and More! Hidden Gems | https://www.reddit.com/r/coinmarketbag/comments/t5ymhq/crypto_projects_that_promise_are_they_the_future/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | Goldfinch Token GFI Crypto *Next 100x GEM??* ✅ Will I Buy Some? *WATCH NOW* | https://www.reddit.com/r/coinmarketbag/comments/t5q5ui/goldfinch_token_gfi_crypto_next_100x_gem_will_i/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | GOLDFINCH PROTOCOL Crypto 🔥 Low Cap Altcoin With 5X Potential 2022 🚀 GFI Price Prediction | https://www.reddit.com/r/coinmarketbag/comments/t5q1pt/goldfinch_protocol_crypto_low_cap_altcoin_with_5x/ |
| r/coinmarketbag | 2022-03-03 | 1 | 0 | *NEW* GOLDFINCH CRYPTO PROTOCOL (GFI) HAS MOONSHOT POTENTIAL! (MASSIVE INVESTING OPPORTUNITY!) | https://www.reddit.com/r/coinmarketbag/comments/t5ot79/new_goldfinch_crypto_protocol_gfi_has_moonshot/ |
| r/coinmarketbag | 2022-02-16 | 1 | 0 | Goldfinch Price Prediction Coinbase Pro Listing Goldfinch Token Crypto Loans News Today GFI Token | https://www.reddit.com/r/coinmarketbag/comments/stn3c3/goldfinch_price_prediction_coinbase_pro_listing/ |
| r/coinmarketbag | 2022-02-14 | 1 | 0 | GOLDFINCH CRYPTO - GOLDFINCH TOKEN PRICE PREDICTION - GFCC FUTURE PRICE ANALYSIS WHERE TO BUY ? | https://www.reddit.com/r/coinmarketbag/comments/ss35ut/goldfinch_crypto_goldfinch_token_price_prediction/ |
| r/coinmarketbag | 2022-02-12 | 1 | 0 | Goldfinch GFi Coin Crypto New On Coinbase- Price Prediction and Technical Analysis January 2022 | https://www.reddit.com/r/coinmarketbag/comments/sqw3av/goldfinch_gfi_coin_crypto_new_on_coinbase_price/ |
| r/CoinMarketCap | 2024-09-17 | 1 | 0 | Crypto Project Backed by Trump Debuts WLFI Token for Accredited Investors | https://www.reddit.com/r/CoinMarketCap/comments/1fixysy/crypto_project_backed_by_trump_debuts_wlfi_token/ |
| r/CoinMarketDo | 2022-01-27 | 1 | 1 | GOLDFINCH PROTOCOL Crypto 🔥 Low Cap Altcoin With 5X Potential 2022 🚀 GFI Price Prediction | https://www.reddit.com/r/CoinMarketDo/comments/sdyhus/goldfinch_protocol_crypto_low_cap_altcoin_with_5x/ |
| r/CoinMarketDo | 2022-03-04 | 1 | 0 | GOLDFINCH CRYPTO MAJOR UPDATE! GOLDFINCH CRYPTO PRICE PREDICTION AND ANALYSIS! GFI GOLDFINCH COIN | https://www.reddit.com/r/CoinMarketDo/comments/t6n5ag/goldfinch_crypto_major_update_goldfinch_crypto/ |
| r/CoinPedia_Crypto_News | 2026-07-01 | 4 | 1 | Coinpedia highlighted an interesting trend today: 70+ crypto projects shut down in the first half of 2026. | https://www.reddit.com/r/CoinPedia_Crypto_News/comments/1ukogsp/coinpedia_highlighted_an_interesting_trend_today/ |
| r/CoinPedia_Crypto_News | 2026-04-11 | 1 | 1 | Private credit stress is adding more pressure on Bitcoin | https://www.reddit.com/r/CoinPedia_Crypto_News/comments/1sifyo3/private_credit_stress_is_adding_more_pressure_on/ |
| r/CoinPedia_Crypto_News | 2026-06-23 | 0 | 0 | Solana Takes The Lead In RWA | https://www.reddit.com/r/CoinPedia_Crypto_News/comments/1udff3i/solana_takes_the_lead_in_rwa/ |
| r/CoinpediaMarkets | 2026-05-13 | 1 | 0 | BREAKING: 🚨 BlackRock has filed with the SEC to launch its second tokenized fund powered by Securitize infrastructure.🔥 | https://www.reddit.com/r/CoinpediaMarkets/comments/1tbqfsq/breaking_blackrock_has_filed_with_the_sec_to/ |
| r/CoinpediaMarkets | 2026-06-23 | 1 | 0 | JUST IN: Ripple receives preliminary MiCA approval to offer regulated crypto services across Europe. 🚀 | https://www.reddit.com/r/CoinpediaMarkets/comments/1uddxt2/just_in_ripple_receives_preliminary_mica_approval/ |
| r/CoinsPaid_Media_Host | 2026-05-07 | 1 | 0 | JPMorgan and Mastercard Complete Interbank Settlement for Tokenized Fund Transaction | https://www.reddit.com/r/CoinsPaid_Media_Host/comments/1t67reb/jpmorgan_and_mastercard_complete_interbank/ |
| r/CoinsPaid_Media_Host | 2026-02-18 | 1 | 0 | Wintermute Launches Institutional OTC Trading in Tokenized Gold | https://www.reddit.com/r/CoinsPaid_Media_Host/comments/1r83c13/wintermute_launches_institutional_otc_trading_in/ |
| r/CoinsPaid_Media_Host | 2026-03-17 | 1 | 0 | OKX’s Erald Ghoos in the Money Rewired Podcast on Trust, MiCA, and the Stablecoin Europe Evolution | https://www.reddit.com/r/CoinsPaid_Media_Host/comments/1rwadpc/okxs_erald_ghoos_in_the_money_rewired_podcast_on/ |
| r/CoinTelegraph | 2023-04-19 | 2 | 0 | Maple Finance launches pool for US Treasury yields | https://www.reddit.com/r/CoinTelegraph/comments/12s5w46/maple_finance_launches_pool_for_us_treasury_yields/ |
| r/CoinTelegraph | 2025-10-31 | 1 | 0 | EURAU goes multichain via Chainlink CCIP, MiCA euro stablecoin backed by Deutsche Bank & DWS | https://www.reddit.com/r/CoinTelegraph/comments/1okt5yb/eurau_goes_multichain_via_chainlink_ccip_mica/ |
| r/CoinTickerNews | 2026-07-01 | 1 | 0 | [Regulation] Europe’s MiCA Deadline Leaves Offshore Crypto Derivatives Wide Open | https://www.reddit.com/r/CoinTickerNews/comments/1uksdnk/regulation_europes_mica_deadline_leaves_offshore/ |
| r/CoinTickerNews | 2026-06-23 | 1 | 0 | [Regulation] OKX Europe CEO: 80% of Crypto Exchanges Face Extinction Under MiCA as July Deadline Looms | https://www.reddit.com/r/CoinTickerNews/comments/1udl552/regulation_okx_europe_ceo_80_of_crypto_exchanges/ |
| r/CoinTickerNews | 2026-07-01 | 1 | 0 | [DeFi] Panther Hollow Ventures Enters Crypto Markets With Compliant RWA and Yield Focus | https://www.reddit.com/r/CoinTickerNews/comments/1ukp7e2/defi_panther_hollow_ventures_enters_crypto/ |
| r/CoinTickerNews | 2026-07-27 | 1 | 0 | [Markets] Robinhood Chain’s Tokenized Stocks Surge to $70M Amid Broader Network Expansion | https://www.reddit.com/r/CoinTickerNews/comments/1v803rb/markets_robinhood_chains_tokenized_stocks_surge/ |
| r/CoinTickerNews | 2026-07-25 | 1 | 0 | [DeFi] Hyperliquid RWA Volume Surpasses Crypto as ARK Signals Market Shift | https://www.reddit.com/r/CoinTickerNews/comments/1v5z0u4/defi_hyperliquid_rwa_volume_surpasses_crypto_as/ |
| r/CommercialRealEstate | 2026-03-31 | 12 | 60 | thoughts on "tokenized real estate" equity structure trending right now | https://www.reddit.com/r/CommercialRealEstate/comments/1s8tntc/thoughts_on_tokenized_real_estate_equity/ |
| r/CommercialRealEstate | 2021-12-07 | 4 | 99 | What are the thoughts on crypto tokenization of real estate? | https://www.reddit.com/r/CommercialRealEstate/comments/rb31ih/what_are_the_thoughts_on_crypto_tokenization_of/ |
| r/ConcordiumCommunity | 2026-04-06 | 1 | 0 | Concordium: The Blockchain That Balances Privacy, Compliance-ready, and Real-World Adoption. | https://www.reddit.com/r/ConcordiumCommunity/comments/1sec3nx/concordium_the_blockchain_that_balances_privacy/ |
| r/ConcordiumCommunity | 2026-03-03 | 1 | 0 | Is Regulatory-Ready Blockchain the Missing Link for Institutional Adoption? | https://www.reddit.com/r/ConcordiumCommunity/comments/1rjrw9y/is_regulatoryready_blockchain_the_missing_link/ |
| r/ConcordiumCommunity | 2026-03-24 | 1 | 0 | Concordium solves the problem most blockchains pretend doesn't exist identity and compliance at the protocol level | https://www.reddit.com/r/ConcordiumCommunity/comments/1s2ch9u/concordium_solves_the_problem_most_blockchains/ |
| r/ConcordiumCommunity | 2026-03-22 | 1 | 0 | Concordium Is Poised to Redefine Blockchain Trust and Compliance-ready infrastructure. | https://www.reddit.com/r/ConcordiumCommunity/comments/1s0x6vw/concordium_is_poised_to_redefine_blockchain_trust/ |
| r/cosmosnetwork | 2025-02-21 | 13 | 2 | Mantra($OM) secures Dubai crypto license to expand DeFi, RWA services | https://www.reddit.com/r/cosmosnetwork/comments/1iugxsx/mantraom_secures_dubai_crypto_license_to_expand/ |
| r/cosmosnetwork | 2024-10-18 | 2 | 1 | $USDY powered by OndoFinance is now live on Nitron via Noble! | https://www.reddit.com/r/cosmosnetwork/comments/1g69srx/usdy_powered_by_ondofinance_is_now_live_on_nitron/ |
| r/CreditScore | 2024-11-07 | 7150 | 366 | UPDATE: My mom got a $30,000 personal loan in my name without my knowledge. The account is from February, which was when they bought a boat. Now, they've missed 4 payments and told me they're going to let it default since the boat can't be repossessed AND they're going to call DCFS on me | https://www.reddit.com/r/CreditScore/comments/1glvsmj/update_my_mom_got_a_30000_personal_loan_in_my/ |
| r/CriptoTasca | 2025-08-29 | 2 | 1 | Oportunidades de Yield em DeFi (Stablecoins) | https://www.reddit.com/r/CriptoTasca/comments/1n35sxd/oportunidades_de_yield_em_defi_stablecoins/ |
| r/cro | 2025-06-18 | 55 | 15 | Blackrock's BUIDL now on Crypto.com Exchange | https://www.reddit.com/r/cro/comments/1leoase/blackrocks_buidl_now_on_cryptocom_exchange/ |
| r/Crypto_com | 2025-02-25 | 10 | 2 | 🇸🇬 Hello Singapore! Staking is now available for Accredited Investors | https://www.reddit.com/r/Crypto_com/comments/1ixs0pd/hello_singapore_staking_is_now_available_for/ |
| r/Crypto_com | 2026-02-20 | 7 | 0 | 🚨 Crypto.com is supporting the $OM rebranding to $MANTRA 🚨 | https://www.reddit.com/r/Crypto_com/comments/1r9hzka/cryptocom_is_supporting_the_om_rebranding_to/ |
| r/Crypto_com | 2025-06-27 | 3 | 1 | Maple Finance ($SYRUP) is now listed on the Crypto.com Exchange! | https://www.reddit.com/r/Crypto_com/comments/1llryzj/maple_finance_syrup_is_now_listed_on_the/ |
| r/Crypto_com | 2026-05-01 | 2 | 4 | Invalid travel rule lorsque j'essaie de retire des cryptos Suite | https://www.reddit.com/r/Crypto_com/comments/1t0w68p/invalid_travel_rule_lorsque_jessaie_de_retire_des/ |
| r/Crypto_com | 2025-05-21 | 0 | 0 | MANTRA ($OM) is listed on the Crypto.com App 🔔 | https://www.reddit.com/r/Crypto_com/comments/1krsytb/mantra_om_is_listed_on_the_cryptocom_app/ |
| r/Crypto_com | 2026-04-22 | 0 | 6 | Invalid travel rule lorsque j'essaie de retire des cryptos | https://www.reddit.com/r/Crypto_com/comments/1ssq69h/invalid_travel_rule_lorsque_jessaie_de_retire_des/ |
| r/Crypto_Currency_News | 2026-03-13 | 1 | 0 | Solid report of apps, activity, liquidity and integrated partnerships…currently moving throughout Monads infrastructure…It’s impressive! | https://www.reddit.com/r/Crypto_Currency_News/comments/1rsk46d/solid_report_of_apps_activity_liquidity_and/ |
| r/Crypto_donut | 2025-06-05 | 6 | 0 | Maple Finance Expands to Solana, Launches Yield-Bearing Stablecoin SyrupUSD | https://www.reddit.com/r/Crypto_donut/comments/1l4e3n7/maple_finance_expands_to_solana_launches/ |
| r/Crypto_donut | 2025-06-10 | 6 | 0 | Franklin Templeton Unveils 'Intraday Yield' for Tokenized Assets on Benji | https://www.reddit.com/r/Crypto_donut/comments/1l8d3l8/franklin_templeton_unveils_intraday_yield_for/ |
| r/Crypto_General | 2024-08-29 | 59 | 23 | Memecoins are set to soar in the next bull market, but don’t forget about utility tokens! | https://www.reddit.com/r/Crypto_General/comments/1f3zloa/memecoins_are_set_to_soar_in_the_next_bull_market/ |
| r/Crypto_General | 2026-02-12 | 3 | 11 | Thinking about tokenized gold like PAXG or XAUT for a portfolio hedge in 2026? | https://www.reddit.com/r/Crypto_General/comments/1r2mjjz/thinking_about_tokenized_gold_like_paxg_or_xaut/ |
| r/cryptoaquarium | 2020-04-10 | 2 | 0 | [Hiring] Compliance Officer at Rio DeFi | https://www.reddit.com/r/cryptoaquarium/comments/fydbe6/hiring_compliance_officer_at_rio_defi/ |
| r/CryptoBanter | 2026-06-30 | 3 | 0 | The Real Impact of MICA’s Bitcoin & Crypto Crackdown | https://www.reddit.com/r/CryptoBanter/comments/1ujrjwk/the_real_impact_of_micas_bitcoin_crypto_crackdown/ |
| r/CryptoBrief | 2026-06-17 | 4 | 0 | RWA reshaping crypto, we need the Clarity Act | https://www.reddit.com/r/CryptoBrief/comments/1u7xcwt/rwa_reshaping_crypto_we_need_the_clarity_act/ |
| r/CryptoBrief | 2025-12-30 | 3 | 6 | Where to actually buy PAXG or XAUT in late 2025 with decent liquidity and low fees? | https://www.reddit.com/r/CryptoBrief/comments/1pzcfbm/where_to_actually_buy_paxg_or_xaut_in_late_2025/ |
| r/CryptoBrief | 2025-11-25 | 1 | 0 | ondo finance invests $25 m in figure’s yield-bearing stablecoin to strengthen its tokenized treasuries fund | https://www.reddit.com/r/CryptoBrief/comments/1p6k5y5/ondo_finance_invests_25_m_in_figures_yieldbearing/ |
| r/CryptoChatter | 2025-11-25 | 1 | 0 | Monad Airdrop Disaster: User Loses $112,700 After Automating Hundreds of Failed Transactions | https://www.reddit.com/r/CryptoChatter/comments/1p6ehbf/monad_airdrop_disaster_user_loses_112700_after/ |
| r/CryptoChatter | 2025-10-30 | 1 | 0 | Ondo Brings Wall Street to BNB Chain With 100+ Tokenized Stocks and ETFs | https://www.reddit.com/r/CryptoChatter/comments/1ojqijz/ondo_brings_wall_street_to_bnb_chain_with_100/ |
| r/CryptoChatter | 2025-09-18 | 1 | 0 | Ripple Partners with DBS and Franklin Templeton to Advance Tokenized Finance in Singapore: Reuters | https://www.reddit.com/r/CryptoChatter/comments/1njyt0h/ripple_partners_with_dbs_and_franklin_templeton/ |
| r/CryptoChatter | 2025-05-17 | 1 | 0 | Mantra Crypto Faces Prolonged Bearish Pressure as RSI Hits Oversold Extremes | https://www.reddit.com/r/CryptoChatter/comments/1kooxut/mantra_crypto_faces_prolonged_bearish_pressure_as/ |
| r/CryptoChatter | 2025-10-29 | 1 | 0 | Maple Finance Ends Staking Era With MIP-019, Pioneering a New Model for On-Chain Credit | https://www.reddit.com/r/CryptoChatter/comments/1oivl5h/maple_finance_ends_staking_era_with_mip019/ |
| r/CryptoChatter | 2025-10-21 | 1 | 0 | Aave Taps Maple Finance to Power the Next Wave of Institutional DeFi Growth | https://www.reddit.com/r/CryptoChatter/comments/1och2pg/aave_taps_maple_finance_to_power_the_next_wave_of/ |
| r/CryptoCurrency | 2021-05-06 | 15393 | 3124 | Will DOGE be worth $100 a coin? Can it become as big as ETH? Could Stellar Lumens be worth $1000 a coin? Will Safemoon make me rich?? We all need to look at total supply vs market cap to manage our expectations and be more logical about what is possible. | https://www.reddit.com/r/CryptoCurrency/comments/n5wkwq/will_doge_be_worth_100_a_coin_can_it_become_as/ |
| r/CryptoCurrency | 2021-05-30 | 14238 | 296 | Hope this doesn't count as insider trading but I overheard a couple guys in County jail talking about an Etherium fork.. | https://www.reddit.com/r/CryptoCurrency/comments/no48rc/hope_this_doesnt_count_as_insider_trading_but_i/ |
| r/CryptoCurrency | 2022-12-30 | 13498 | 1084 | Sam Bankman just cashed out $600k, in violation of his bail release terms and conditions. A wallet directly linked to him has been using shady no-KYC exchanges to swap out | https://www.reddit.com/r/CryptoCurrency/comments/zyruws/sam_bankman_just_cashed_out_600k_in_violation_of/ |
| r/CryptoCurrency | 2021-12-17 | 11208 | 1971 | Coinbase has become the new Robinhood. They're artificially withholding Algorand withdrawals because of liquidity issues and do not want to lose out on their governance rewards. It has been over 24 hours now and they're pretending it's a technical issue. | https://www.reddit.com/r/CryptoCurrency/comments/ritaqq/coinbase_has_become_the_new_robinhood_theyre/ |
| r/CryptoCurrency | 2022-11-17 | 9944 | 1936 | New CEO of FTX has just released a declaration and it is WILD. SBF received loans from Alameda. Real estate and items for employees was purchased with FTX money. Fair value of remaining non-stablecoin crypto is $659. "Never in my career have I seen such a complete failure of corporate controls..." | https://www.reddit.com/r/CryptoCurrency/comments/yxq8s2/new_ceo_of_ftx_has_just_released_a_declaration/ |
| r/CryptoCurrency | 2020-08-16 | 2742 | 399 | Be careful not to deposit your crypto into any exchange before seeing their KYC terms or else they may Freeze your withdrawal with excuses | https://www.reddit.com/r/CryptoCurrency/comments/iavk1y/be_careful_not_to_deposit_your_crypto_into_any/ |
| r/CryptoCurrency | 2021-09-27 | 1629 | 300 | Why Stablecoin Regulation or Banning Doesn’t Matter... | https://www.reddit.com/r/CryptoCurrency/comments/pwmhox/why_stablecoin_regulation_or_banning_doesnt_matter/ |
| r/CryptoCurrency | 2021-06-28 | 1622 | 701 | Governments Planning Global Coordinated Regulation of Crypto Currencies From October 2021 Onwards [Due Diligence] | https://www.reddit.com/r/CryptoCurrency/comments/o9fd7l/governments_planning_global_coordinated/ |
| r/CryptoCurrency | 2022-06-30 | 1582 | 829 | Yesterday European Commission agreed on a deal for stringent and invasive AML for all crypto services, including linking your onchain wallets to user's KYC details. This drastically destroys user's privacy | https://www.reddit.com/r/CryptoCurrency/comments/vo4x02/yesterday_european_commission_agreed_on_a_deal/ |
| r/CryptoCurrency | 2022-01-14 | 1319 | 929 | I hate the fact that Facebook (a company known for privacy manipulation) is entering the crypto market (a market which thrives off of privacy). | https://www.reddit.com/r/CryptoCurrency/comments/s3exuk/i_hate_the_fact_that_facebook_a_company_known_for/ |
| r/CryptoCurrency | 2021-01-01 | 1147 | 204 | Eight members of Congress asking for a 60-day comment period on crypto wallet KYC rule. | https://www.reddit.com/r/CryptoCurrency/comments/koa2d5/eight_members_of_congress_asking_for_a_60day/ |
| r/CryptoCurrency | 2019-02-21 | 1079 | 278 | For Crypto to be Like Cash, You Shouldn't Need KYC. It Defeats the Purpose. | https://www.reddit.com/r/CryptoCurrency/comments/at01hw/for_crypto_to_be_like_cash_you_shouldnt_need_kyc/ |
| r/CryptoCurrency | 2021-12-22 | 986 | 404 | Loopring - Cash to crypto + general stealth | https://www.reddit.com/r/CryptoCurrency/comments/rmfajw/loopring_cash_to_crypto_general_stealth/ |
| r/CryptoCurrency | 2022-03-25 | 940 | 383 | I set out to write a piece on why KYC is good, and after researching, I realized it's fucking horrible. | https://www.reddit.com/r/CryptoCurrency/comments/to7iy6/i_set_out_to_write_a_piece_on_why_kyc_is_good_and/ |
| r/CryptoCurrency | 2022-12-14 | 828 | 634 | Sen. Elizabeth Warren just introduced an anti-crypto bill that seeks to force KYC on nodes, wallets and validators. This is insane | https://www.reddit.com/r/CryptoCurrency/comments/zltz76/sen_elizabeth_warren_just_introduced_an/ |
| r/CryptoCurrency | 2023-01-31 | 768 | 410 | I simply love the fact that two posts on the front page that were about Kraken being bad ended up with people liking Kraken even more | https://www.reddit.com/r/CryptoCurrency/comments/10pt88x/i_simply_love_the_fact_that_two_posts_on_the/ |
| r/CryptoCurrency | 2022-12-18 | 750 | 590 | Elizabeth Warren Demands KYC/AML Reporting From all Physical Wallets | https://www.reddit.com/r/CryptoCurrency/comments/zoyk1d/elizabeth_warren_demands_kycaml_reporting_from/ |
| r/CryptoCurrency | 2021-11-17 | 596 | 1368 | We are Oasis - the leading privacy-enabled, layer-1 blockchain for DeFi and Data Tokenization. Our backers include Polychain, Pantera, Dragonfly & we have established partnerships with companies like Genetica, Nebula, BMW, Binance and more! Ask us anything! We’re giving away $5,000 USD in $ROSE | https://www.reddit.com/r/CryptoCurrency/comments/qvyw0n/we_are_oasis_the_leading_privacyenabled_layer1/ |
| r/CryptoCurrency | 2026-03-12 | 567 | 184 | Mastercard Just Picked Its Crypto Partners | https://www.reddit.com/r/CryptoCurrency/comments/1rrqwrj/mastercard_just_picked_its_crypto_partners/ |
| r/CryptoCurrency | 2025-04-28 | 489 | 97 | 93% of BlackRock’s BUIDL Is on Ethereum. Trust the Numbers, Not the Noise. | https://www.reddit.com/r/CryptoCurrency/comments/1ka3ims/93_of_blackrocks_buidl_is_on_ethereum_trust_the/ |
| r/CryptoCurrency | 2023-05-19 | 445 | 300 | Europe's New Crypto Regulations Passed | https://www.reddit.com/r/CryptoCurrency/comments/13lutuc/europes_new_crypto_regulations_passed/ |
| r/CryptoCurrency | 2021-09-16 | 359 | 113 | Real world adoption: $80M Public Offering of Real Estate Backed Token on Tezos Begins on Sep. 21st in Thailand | https://www.reddit.com/r/CryptoCurrency/comments/ppb0uh/real_world_adoption_80m_public_offering_of_real/ |
| r/CryptoCurrency | 2021-11-27 | 345 | 311 | Very soon, for the first time in the history, people will be day trading real estate, thanks to the blockchain | https://www.reddit.com/r/CryptoCurrency/comments/r3hvci/very_soon_for_the_first_time_in_the_history/ |
| r/CryptoCurrency | 2025-04-13 | 333 | 165 | Every crypto investor should read the entirety of BlackRocks letter on tokenization | https://www.reddit.com/r/CryptoCurrency/comments/1jxz46q/every_crypto_investor_should_read_the_entirety_of/ |
| r/CryptoCurrency | 2023-06-21 | 304 | 124 | Citadel, backed by Fidelity and Charles Schwab, launch an unregistered exchange with only 4 tokens,of which traders can't take custody/withdraw. Why would anyone use it, especially after the amount of traders who lost tons from the Gamestop/Robinhood fiasco in which Citadel seemed to play a big part | https://www.reddit.com/r/CryptoCurrency/comments/14fhwv8/citadel_backed_by_fidelity_and_charles_schwab/ |
| r/CryptoCurrency | 2025-04-30 | 295 | 63 | The World's Largest Asset Manager (BlackRock) Files To Tokenize $150B Money Market Fund Shares | https://www.reddit.com/r/CryptoCurrency/comments/1kb9ekn/the_worlds_largest_asset_manager_blackrock_files/ |
| r/CryptoCurrency | 2024-12-01 | 281 | 331 | Rotation | https://www.reddit.com/r/CryptoCurrency/comments/1h46eua/rotation/ |
| r/CryptoCurrency | 2025-04-15 | 253 | 36 | $227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price Collapse of Mantra: On-Chain Data | https://www.reddit.com/r/CryptoCurrency/comments/1jznoox/227000000_worth_of_om_tokens_moved_to_crypto/ |
| r/CryptoCurrency | 2023-10-24 | 245 | 116 | US citizens: Please Speak up against the IRS proposed rules to track all of your onchain activity, including all KYC on all DEXs/DeFi trades - 6 days until the comment period is over | https://www.reddit.com/r/CryptoCurrency/comments/17fbbwm/us_citizens_please_speak_up_against_the_irs/ |
| r/CryptoCurrency | 2021-03-20 | 244 | 43 | Bullish Survey: 74% of U.S. Accredited Investors ‘Likely to Invest’ in Bitcoin This Year | https://www.reddit.com/r/CryptoCurrency/comments/m987sx/bullish_survey_74_of_us_accredited_investors/ |
| r/CryptoCurrency | 2022-01-27 | 235 | 563 | I’ve Decided to Make a Goal. Leave My Moon Tokens In My Vault for 10 years, Then Find a Home I Can Buy With the Very Valuable Moon Tokens I’ve HODL’d. Then Post About It, In this CC Sub that Indirectly Bought it For Me. | https://www.reddit.com/r/CryptoCurrency/comments/se47k4/ive_decided_to_make_a_goal_leave_my_moon_tokens/ |
| r/CryptoCurrency | 2018-03-24 | 202 | 81 | Telegrams ico is not good for cryptocurrency because they are only allowing accredited investors to buy cheap which means public will get them at higher rate once listed on exchange | https://www.reddit.com/r/CryptoCurrency/comments/86w5nn/telegrams_ico_is_not_good_for_cryptocurrency/ |
| r/CryptoCurrency | 2025-01-02 | 195 | 21 | BlackRock’s crypto fund BUIDL has paid over $17 million in dividends since launch | https://www.reddit.com/r/CryptoCurrency/comments/1hrynsq/blackrocks_crypto_fund_buidl_has_paid_over_17/ |
| r/CryptoCurrency | 2023-10-11 | 182 | 179 | Polygon Based, Real Estate-Backed Stablecoin Real USD (USDR) Has Just Depeged to .60, Dropping 40% in Minutes | https://www.reddit.com/r/CryptoCurrency/comments/175gwfl/polygon_based_real_estatebacked_stablecoin_real/ |
| r/CryptoCurrency | 2025-04-15 | 156 | 42 | Trader Loses $3.3M on MANTRA (OM) as Its Price Crashes 90% | https://www.reddit.com/r/CryptoCurrency/comments/1jztoop/trader_loses_33m_on_mantra_om_as_its_price/ |
| r/CryptoCurrency | 2026-05-13 | 151 | 22 | JPMorgan Files to Launch Tokenized Money Market Fund on Ethereum | https://www.reddit.com/r/CryptoCurrency/comments/1tbpspv/jpmorgan_files_to_launch_tokenized_money_market/ |
| r/CryptoCurrency | 2025-06-30 | 148 | 40 | Robinhood brings tokenized U.S. stocks to Europe, 24/5 trading goes live | https://www.reddit.com/r/CryptoCurrency/comments/1loipie/robinhood_brings_tokenized_us_stocks_to_europe/ |
| r/CryptoCurrency | 2024-04-12 | 143 | 79 | VeChain “King of RWA” To Integrate Blockchain In UFC Fighter Gloves, Showcasing Real World Asset… | https://www.reddit.com/r/CryptoCurrency/comments/1c2i9r0/vechain_king_of_rwa_to_integrate_blockchain_in/ |
| r/CryptoCurrency | 2024-04-03 | 120 | 222 | Since RWA seems to be the trigger these days... | https://www.reddit.com/r/CryptoCurrency/comments/1bv4ygc/since_rwa_seems_to_be_the_trigger_these_days/ |
| r/CryptoCurrency | 2025-01-26 | 116 | 38 | Ethereum (ETH) Reigns Supreme in Tokenized Real-World Assets (RWA) and Stablecoins - The Numbers Don't Lie! | https://www.reddit.com/r/CryptoCurrency/comments/1ia8o5p/ethereum_eth_reigns_supreme_in_tokenized/ |
| r/CryptoCurrency | 2025-12-04 | 114 | 61 | Ethereum's dominance in RWAs is ridiculous, the competition isn't even visible | https://www.reddit.com/r/CryptoCurrency/comments/1pdurw1/ethereums_dominance_in_rwas_is_ridiculous_the/ |
| r/CryptoCurrency | 2025-04-13 | 104 | 157 | What happened to Mantra OM? Only WRONG answers! | https://www.reddit.com/r/CryptoCurrency/comments/1jyhrdd/what_happened_to_mantra_om_only_wrong_answers/ |
| r/CryptoCurrency | 2025-04-14 | 91 | 38 | Mantra (OM) Price Crashes 90% in an Hour: CEO Provides Explanation | https://www.reddit.com/r/CryptoCurrency/comments/1jyrbbu/mantra_om_price_crashes_90_in_an_hour_ceo/ |
| r/CryptoCurrency | 2024-04-03 | 87 | 49 | Added value of Real World Assets on the blockchain | https://www.reddit.com/r/CryptoCurrency/comments/1buotsk/added_value_of_real_world_assets_on_the_blockchain/ |
| r/CryptoCurrency | 2025-07-31 | 74 | 43 | Litecoin plans to add RWA's, Smart Contracts, Stablecoins and DEX's pretty soon | https://www.reddit.com/r/CryptoCurrency/comments/1me9hq5/litecoin_plans_to_add_rwas_smart_contracts/ |
| r/CryptoCurrency | 2025-04-14 | 69 | 28 | MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will) - Aged like fine wine | https://www.reddit.com/r/CryptoCurrency/comments/1jytus0/mantra_om_the_crypto_ponzi_nobody_wants_to_talk/ |
| r/CryptoCurrency | 2025-04-14 | 68 | 21 | Big moves on Ethereum: BlackRock’s BUIDL bags $500M in fresh inflows - Institutional hunger for ETH-based RWAs is getting real | https://www.reddit.com/r/CryptoCurrency/comments/1jyt3qu/big_moves_on_ethereum_blackrocks_buidl_bags_500m/ |
| r/CryptoCurrency | 2026-08-03 | 67 | 38 | So, blackrock chose ethereum to launch their tokenized money market | https://www.reddit.com/r/CryptoCurrency/comments/1veky3i/so_blackrock_chose_ethereum_to_launch_their/ |
| r/CryptoCurrency | 2022-06-26 | 64 | 36 | The LoftyAI team (Algorand) on why they use Block Chain as opposed to traditional methods for their fractionalized real estate offerings. | https://www.reddit.com/r/CryptoCurrency/comments/vl2tt7/the_loftyai_team_algorand_on_why_they_use_block/ |
| r/CryptoCurrency | 2025-04-13 | 63 | 45 | OM Mantra Crypto Crashes 90% Amid Team Dump Allegations | https://www.reddit.com/r/CryptoCurrency/comments/1jygq3s/om_mantra_crypto_crashes_90_amid_team_dump/ |
| r/CryptoCurrency | 2025-09-25 | 54 | 8 | Cardano’s roadmap reveals $50 million liquidity push for stablecoins, DeFi and RWA | https://www.reddit.com/r/CryptoCurrency/comments/1npuuhd/cardanos_roadmap_reveals_50_million_liquidity/ |
| r/CryptoCurrency | 2021-04-15 | 50 | 37 | Franklin Templeton, one of the World’s Largest Asset Management with $1.4 trillion just issued Mutual Funds on Stellar | https://www.reddit.com/r/CryptoCurrency/comments/mr5t1i/franklin_templeton_one_of_the_worlds_largest/ |
| r/CryptoCurrency | 2024-03-15 | 50 | 24 | Exploring how LTO Network is reshaping the DeFi landscape with RWAs! | https://www.reddit.com/r/CryptoCurrency/comments/1bflrqo/exploring_how_lto_network_is_reshaping_the_defi/ |
| r/CryptoCurrency | 2024-01-28 | 48 | 25 | "Only accredited investors (ie Rich People) get access to the blue part. So retail has limited access to the most dynamic and highest return parts of the market, they have to settle for IPO leftovers. No wonder people are turning to crypto." | https://www.reddit.com/r/CryptoCurrency/comments/1ad6riq/only_accredited_investors_ie_rich_people_get/ |
| r/CryptoCurrency | 2025-08-11 | 46 | 16 | Real World Assets (RWA) - $23 Trillion in Tokenization by 2033 | https://www.reddit.com/r/CryptoCurrency/comments/1mnkdx6/real_world_assets_rwa_23_trillion_in_tokenization/ |
| r/CryptoCurrency | 2025-02-13 | 44 | 10 | How the Latest Executive Order Could Impact RWA Tokenization | https://www.reddit.com/r/CryptoCurrency/comments/1ioikl6/how_the_latest_executive_order_could_impact_rwa/ |
| r/CryptoCurrency | 2024-03-22 | 44 | 39 | Europe's Blockchain Evolution: LTO - Bridging Real World Assets and DeFi | https://www.reddit.com/r/CryptoCurrency/comments/1bku9a7/europes_blockchain_evolution_lto_bridging_real/ |
| r/CryptoCurrency | 2024-07-09 | 42 | 35 | BlackRock tokenized treasury fund BUIDL reaches $500M | https://www.reddit.com/r/CryptoCurrency/comments/1dyqrc7/blackrock_tokenized_treasury_fund_buidl_reaches/ |
| r/CryptoCurrency | 2026-02-08 | 42 | 22 | Top RWA projects building on Cosmos? | https://www.reddit.com/r/CryptoCurrency/comments/1qzh8pq/top_rwa_projects_building_on_cosmos/ |
| r/CryptoCurrency | 2022-05-01 | 36 | 24 | If you want to make crypto less risky with the SEC. Abolish accredited investor laws | https://www.reddit.com/r/CryptoCurrency/comments/ufo0hk/if_you_want_to_make_crypto_less_risky_with_the/ |
| r/CryptoCurrency | 2025-03-17 | 33 | 74 | Blackrock’s BUIDL and Ondo Crack $1 Billion as Tokenized Treasuries Hit All-Time High | https://www.reddit.com/r/CryptoCurrency/comments/1jdmc06/blackrocks_buidl_and_ondo_crack_1_billion_as/ |
| r/CryptoCurrency | 2025-01-29 | 33 | 46 | BlackRock Goes Live on Wormhole: Huge Win for Tokenized Assets & Ethereum (ETH) Ecosystem | https://www.reddit.com/r/CryptoCurrency/comments/1icqgk5/blackrock_goes_live_on_wormhole_huge_win_for/ |
| r/CryptoCurrency | 2022-09-22 | 30 | 45 | Having it where only accredited investors can invest makes as much sense as prostitution being illegal | https://www.reddit.com/r/CryptoCurrency/comments/xl3pn7/having_it_where_only_accredited_investors_can/ |
| r/CryptoCurrency | 2025-07-10 | 30 | 41 | Algorand Leads Tokenized Stock Surge with 66% Market Share | https://www.reddit.com/r/CryptoCurrency/comments/1lwbrdf/algorand_leads_tokenized_stock_surge_with_66/ |
| r/CryptoCurrency | 2022-04-02 | 26 | 27 | How to create a Rainbow Weighted Average trading bot | https://www.reddit.com/r/CryptoCurrency/comments/tukyrv/how_to_create_a_rainbow_weighted_average_trading/ |
| r/CryptoCurrency | 2025-04-24 | 24 | 10 | RWA News: Tokenized Real Estate Market to Reach $4T by 2035, Deloitte Forecasts | https://www.reddit.com/r/CryptoCurrency/comments/1k72ley/rwa_news_tokenized_real_estate_market_to_reach_4t/ |
| r/CryptoCurrency | 2026-07-13 | 23 | 7 | Robinhood Chain's Early Momentum Is Being Driven By Meme Coins, Not Tokenized Stocks | https://www.reddit.com/r/CryptoCurrency/comments/1uvhhpe/robinhood_chains_early_momentum_is_being_driven/ |
| r/CryptoCurrency | 2025-06-04 | 23 | 15 | RWA Growth is Exploding: $23.23B Tokenized, +13.6% MoM Holders - Real-World Adoption is No Longer a Theory, It's Happening Now | https://www.reddit.com/r/CryptoCurrency/comments/1l3fzqh/rwa_growth_is_exploding_2323b_tokenized_136_mom/ |
| r/CryptoCurrency | 2024-07-28 | 23 | 62 | Let's talk about no-KYC, fraud resistant eCommerce marketplaces. Join the Three Protocol team for an AMA the 31st of August at 3PM UTC. | https://www.reddit.com/r/CryptoCurrency/comments/1eecdfo/lets_talk_about_nokyc_fraud_resistant_ecommerce/ |
| r/CryptoCurrency | 2025-09-11 | 23 | 14 | Chainlink Partners with UBS, DigiFT to Target China RWA Market | https://www.reddit.com/r/CryptoCurrency/comments/1necpj8/chainlink_partners_with_ubs_digift_to_target/ |
| r/CryptoCurrency | 2026-07-10 | 22 | 12 | Why operational control may be the most overlooked part of RWA tokenization | https://www.reddit.com/r/CryptoCurrency/comments/1usjvi3/why_operational_control_may_be_the_most/ |
| r/CryptoCurrency | 2023-12-20 | 22 | 7 | RWAs on LTO Network | https://www.reddit.com/r/CryptoCurrency/comments/18mv1q0/rwas_on_lto_network/ |
| r/CryptoCurrency | 2023-12-08 | 21 | 60 | Is tokenisation of real word assets a Trojan horse? | https://www.reddit.com/r/CryptoCurrency/comments/18djjr9/is_tokenisation_of_real_word_assets_a_trojan_horse/ |
| r/CryptoCurrency | 2024-10-30 | 21 | 14 | RWA sector could reach $600B in next five years: BCG | https://www.reddit.com/r/CryptoCurrency/comments/1gfm9yr/rwa_sector_could_reach_600b_in_next_five_years_bcg/ |
| r/CryptoCurrency | 2026-07-04 | 20 | 8 | Ondo Finance just tokenized the S&P 500 etf and Micron on a public blockchain. | https://www.reddit.com/r/CryptoCurrency/comments/1umz89j/ondo_finance_just_tokenized_the_sp_500_etf_and/ |
| r/CryptoCurrency | 2026-01-05 | 17 | 6 | China classifies RWA as illegal finance, sends a warning to domestic and overseas operators | https://www.reddit.com/r/CryptoCurrency/comments/1q4znku/china_classifies_rwa_as_illegal_finance_sends_a/ |
| r/CryptoCurrency | 2023-10-12 | 17 | 48 | Real World Assets (RWA): The Catalyst for Crypto Adoption and the Next Bull Run? | https://www.reddit.com/r/CryptoCurrency/comments/1767ohu/real_world_assets_rwa_the_catalyst_for_crypto/ |
| r/CryptoCurrency | 2022-01-16 | 16 | 41 | Lofty.AI - Tokenized Real Estate | https://www.reddit.com/r/CryptoCurrency/comments/s5d8x3/loftyai_tokenized_real_estate/ |
| r/CryptoCurrency | 2025-04-14 | 16 | 9 | Mantra and OM — One for the Crypto History Books | https://www.reddit.com/r/CryptoCurrency/comments/1jz3ksh/mantra_and_om_one_for_the_crypto_history_books/ |
| r/CryptoCurrency | 2024-12-12 | 16 | 6 | Is CHEX undervalued compared to it's competitors? | https://www.reddit.com/r/CryptoCurrency/comments/1hchxu2/is_chex_undervalued_compared_to_its_competitors/ |
| r/CryptoCurrency | 2026-05-30 | 14 | 36 | DTCC’s $4.7 quadrillion tokenization plan shows where RWAs may actually be heading | https://www.reddit.com/r/CryptoCurrency/comments/1trtms2/dtccs_47_quadrillion_tokenization_plan_shows/ |
| r/CryptoCurrency | 2026-03-24 | 11 | 0 | Tokenization steals spotlight as NYSE taps Securitize, Invsesco acquires $900M Superstate fund | https://www.reddit.com/r/CryptoCurrency/comments/1s2qd8j/tokenization_steals_spotlight_as_nyse_taps/ |
| r/CryptoCurrency | 2026-03-26 | 10 | 8 | Want to know where gold opens Monday? Check tokenized gold (PAXG) on Sunday night. It's been directionally right 66% of the time. | https://www.reddit.com/r/CryptoCurrency/comments/1s3w9gq/want_to_know_where_gold_opens_monday_check/ |
| r/CryptoCurrency | 2025-12-29 | 10 | 4 | BlackRock BUIDL Pays $100M in Dividends, Showing Tokenized Finance at Scale | https://www.reddit.com/r/CryptoCurrency/comments/1pyzeaf/blackrock_buidl_pays_100m_in_dividends_showing/ |
| r/CryptoCurrency | 2025-05-22 | 9 | 4 | Kraken Pioneers Tokenized Equities on Solana blockchain with xStocks | https://www.reddit.com/r/CryptoCurrency/comments/1kt3o6w/kraken_pioneers_tokenized_equities_on_solana/ |
| r/CryptoCurrency | 2026-06-17 | 9 | 51 | Please tell me if I have a gross misunderstanding of the financial system at large, but i think Tokenized stocks are more like another patchwork for the system | https://www.reddit.com/r/CryptoCurrency/comments/1u8aadm/please_tell_me_if_i_have_a_gross_misunderstanding/ |
| r/CryptoCurrency | 2025-07-02 | 8 | 7 | Live From ETHCC Robinhood Launches Tokenized OpenAI Access | https://www.reddit.com/r/CryptoCurrency/comments/1lpwg6v/live_from_ethcc_robinhood_launches_tokenized/ |
| r/CryptoCurrency | 2026-02-08 | 8 | 8 | Algorand holds 15% through Exodus alone, reflecting its focus on compliant securities infrastructure rather than general-purpose DeFi. | https://www.reddit.com/r/CryptoCurrency/comments/1qzc3t9/algorand_holds_15_through_exodus_alone_reflecting/ |
| r/CryptoCurrency | 2021-12-06 | 8 | 34 | Tokenized Real Estate - Ask Questions! | https://www.reddit.com/r/CryptoCurrency/comments/rab98h/tokenized_real_estate_ask_questions/ |
| r/CryptoCurrency | 2018-11-24 | 5 | 19 | What will push blockchain adoption in 2019? | https://www.reddit.com/r/CryptoCurrency/comments/9zxmgt/what_will_push_blockchain_adoption_in_2019/ |
| r/CryptoCurrency | 2025-09-24 | 4 | 0 | Franklin Templeton Expands Benji Tokenization Platform to BNB Chain | https://www.reddit.com/r/CryptoCurrency/comments/1npoh2m/franklin_templeton_expands_benji_tokenization/ |
| r/CryptoCurrency | 2025-06-12 | 2 | 1 | Maple Finance, Lido partner to unlock stablecoin credit lines | https://www.reddit.com/r/CryptoCurrency/comments/1l9ov3g/maple_finance_lido_partner_to_unlock_stablecoin/ |
| r/CryptoCurrency | 2018-01-11 | 2 | 3 | Polymath As Advisor To Overstock.com (OSTK) tZERO Security Token Sale | https://www.reddit.com/r/CryptoCurrency/comments/7prib8/polymath_as_advisor_to_overstockcom_ostk_tzero/ |
| r/CryptoCurrency | 2018-01-11 | 2 | 0 | Security Token Specialists Polymath Announced As Advisor To tZERO Security Token Sale ($OSTK) | https://www.reddit.com/r/CryptoCurrency/comments/7pq6as/security_token_specialists_polymath_announced_as/ |
| r/CryptoCurrency | 2025-07-07 | 2 | 145 | AMA with PINEAPPLE: the all-in-one DeFi platform built to onboard the next billion on-chain users. Join us to win 25,000 $PAPPLE! | https://www.reddit.com/r/CryptoCurrency/comments/1ltuooe/ama_with_pineapple_the_allinone_defi_platform/ |
| r/CryptoCurrency | 2026-02-11 | 2 | 0 | Uniswap Labs and Securitize Partner to Unlock DeFi Liquidity for BlackRock’s BUIDL | https://www.reddit.com/r/CryptoCurrency/comments/1r1yqtc/uniswap_labs_and_securitize_partner_to_unlock/ |
| r/CryptoCurrency | 2022-01-23 | 1 | 2 | DeFi Monitor Despite carnage in the DeFi market, institutional adoption moves forward | https://www.reddit.com/r/CryptoCurrency/comments/saz274/defi_monitor_despite_carnage_in_the_defi_market/ |
| r/CryptoCurrency | 2025-05-15 | 1 | 2 | RealT | https://www.reddit.com/r/CryptoCurrency/comments/1knikr8/realt/ |
| r/CryptoCurrency | 2026-06-03 | 1 | 3 | Have any of you actually invested in tokenized RWAs? | https://www.reddit.com/r/CryptoCurrency/comments/1tvqloe/have_any_of_you_actually_invested_in_tokenized/ |
| r/CryptoCurrency | 2021-12-05 | 1 | 47 | What are your thoughts in the event the SEC regulates crypto in a way is only for accredited investors, due to the high risk, and/or limits the amount of $$$one is allowed to invest. | https://www.reddit.com/r/CryptoCurrency/comments/r9i1fr/what_are_your_thoughts_in_the_event_the_sec/ |
| r/CryptoCurrency | 2026-07-03 | 1 | 7 | Travel Rule is a problem? | https://www.reddit.com/r/CryptoCurrency/comments/1um7ag1/travel_rule_is_a_problem/ |
| r/CryptoCurrency | 2025-02-06 | 0 | 8 | World Liberty Fi buys Ondo (ONDO) as the project launches its new chain for RWA tokenization | https://www.reddit.com/r/CryptoCurrency/comments/1ijdts8/world_liberty_fi_buys_ondo_ondo_as_the_project/ |
| r/CryptoCurrency | 2023-04-20 | 0 | 11 | Fed's Chris Waller on advantage of Tokenization: "Atomic settlement is useful because it can mitigate settlement and counterparty credit risks: it ensures that the buyer will not pay if the seller does not deliver; and conversely, that the seller will not deliver if the buyer does not pay." | https://www.reddit.com/r/CryptoCurrency/comments/12t7j51/feds_chris_waller_on_advantage_of_tokenization/ |
| r/CryptoCurrency | 2018-10-18 | 0 | 0 | tZero, Polymath, Ravencoin, FLO - any other coins involved in STOs? | https://www.reddit.com/r/CryptoCurrency/comments/9p9va7/tzero_polymath_ravencoin_flo_any_other_coins/ |
| r/CryptoCurrency | 2026-05-20 | 0 | 0 | More Institutional Partnerships taking root upon Monad…Good stuff, I didn’t see this before, and didn’t see any posts about it, surprising it wasn’t broadcasted better…so here it is…. | https://www.reddit.com/r/CryptoCurrency/comments/1tid4mc/more_institutional_partnerships_taking_root_upon/ |
| r/CryptoCurrency | 2026-07-14 | 0 | 0 | ONTO Wallet vs. Civic: The Evolution of Web3 Identity | https://www.reddit.com/r/CryptoCurrency/comments/1uw8int/onto_wallet_vs_civic_the_evolution_of_web3/ |
| r/CryptoCurrency | 2022-11-07 | 0 | 13 | BlockFi brings back crypto yield accounts to U.S. accredited investors | https://www.reddit.com/r/CryptoCurrency/comments/yomai5/blockfi_brings_back_crypto_yield_accounts_to_us/ |
| r/CryptoCurrency | 2026-07-24 | 0 | 6 | BNB Chain takes 61.7% of Franklin Templeton’s Benji platform | https://www.reddit.com/r/CryptoCurrency/comments/1v55but/bnb_chain_takes_617_of_franklin_templetons_benji/ |
| r/CryptoCurrency | 2021-11-25 | 0 | 6 | Next wave of crypto: Connecting crypto with real world assets => AAVE + Centrifuge | https://www.reddit.com/r/CryptoCurrency/comments/r1yedk/next_wave_of_crypto_connecting_crypto_with_real/ |
| r/CryptoCurrency | 2023-03-22 | 0 | 34 | The case for shariah-compliant DeFi | https://www.reddit.com/r/CryptoCurrency/comments/11ycnqk/the_case_for_shariahcompliant_defi/ |
| r/CryptoCurrency | 2024-08-03 | 0 | 7 | Tokenization of Real World Assets allows for the creation of entirely new markets and democratizes these asset classes which have traditionally excluded the average person. Real estate, gold, money market funds, airline tickets, agricultural commodities, here are a few of the best examples. | https://www.reddit.com/r/CryptoCurrency/comments/1ej9nze/tokenization_of_real_world_assets_allows_for_the/ |
| r/CryptoCurrency | 2025-04-04 | 0 | 14 | Why is this coin Mantra Om rising so much? | https://www.reddit.com/r/CryptoCurrency/comments/1jqyyaw/why_is_this_coin_mantra_om_rising_so_much/ |
| r/CryptoCurrency | 2026-07-22 | 0 | 2 | Tokenization platform Tradable is planning to tokenize up to $1 billion in private credit assets on Stellar | https://www.reddit.com/r/CryptoCurrency/comments/1v3noio/tokenization_platform_tradable_is_planning_to/ |
| r/CryptoCurrency | 2026-03-13 | 0 | 2 | Private Credit Gates Squeeze Crypto Liquidity Before FOMC | https://www.reddit.com/r/CryptoCurrency/comments/1rsggik/private_credit_gates_squeeze_crypto_liquidity/ |
| r/CryptoCurrency | 2026-06-17 | 0 | 16 | Tokenized Stocks Explained Simply | https://www.reddit.com/r/CryptoCurrency/comments/1u8mxv2/tokenized_stocks_explained_simply/ |
| r/CryptoCurrency | 2024-08-29 | 0 | 2 | Ondo Finance Launches Tokenized Note USDY on Arbitrum Network  | https://www.reddit.com/r/CryptoCurrency/comments/1f3sm41/ondo_finance_launches_tokenized_note_usdy_on/ |
| r/CryptoCurrencyClassic | 2024-01-29 | 3 | 0 | "Only accredited investors (ie Rich People) get access to the blue part. So retail has limited access to the most dynamic and highest return parts of the market, they have to settle for IPO leftovers. No wonder people are turning to crypto." (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1adj5gs/only_accredited_investors_ie_rich_people_get/ |
| r/CryptoCurrencyClassic | 2025-02-06 | 1 | 0 | World Liberty Fi buys Ondo (ONDO) as the project launches its new chain for RWA tokenization (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1ijduen/world_liberty_fi_buys_ondo_ondo_as_the_project/ |
| r/CryptoCurrencyClassic | 2023-09-16 | 1 | 0 | Ondo Finance: Bringing US Treasury Yields On-Chain (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/16jzjh9/ondo_finance_bringing_us_treasury_yields_onchain/ |
| r/CryptoCurrencyClassic | 2026-03-24 | 1 | 0 | Tokenization steals spotlight as NYSE taps Securitize, Invsesco acquires $900M Superstate fund (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1s2qr1d/tokenization_steals_spotlight_as_nyse_taps/ |
| r/CryptoCurrencyClassic | 2025-05-22 | 1 | 0 | Kraken Pioneers Tokenized Equities on Solana blockchain with xStocks (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1kt42v2/kraken_pioneers_tokenized_equities_on_solana/ |
| r/CryptoCurrencyClassic | 2026-07-24 | 1 | 1 | BNB Chain takes 61.7% of Franklin Templeton’s Benji platform (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1v55nh8/bnb_chain_takes_617_of_franklin_templetons_benji/ |
| r/CryptoCurrencyClassic | 2025-09-24 | 1 | 0 | Franklin Templeton Expands Benji Tokenization Platform to BNB Chain (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1npos1s/franklin_templeton_expands_benji_tokenization/ |
| r/CryptoCurrencyClassic | 2026-04-29 | 1 | 0 | BlackRock BUIDL Boosts Capital Efficiency on OKX (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1syt22x/blackrock_buidl_boosts_capital_efficiency_on_okx/ |
| r/CryptoCurrencyClassic | 2026-02-11 | 1 | 0 | Uniswap Labs and Securitize Partner to Unlock DeFi Liquidity for BlackRock’s BUIDL (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1r1z0o7/uniswap_labs_and_securitize_partner_to_unlock/ |
| r/CryptoCurrencyClassic | 2021-11-25 | 1 | 0 | Next wave of crypto: Connecting crypto with real world assets => AAVE + Centrifuge (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/r1ylft/next_wave_of_crypto_connecting_crypto_with_real/ |
| r/CryptoCurrencyClassic | 2021-05-20 | 1 | 0 | Tokenizing real-world assets: Centrifuge on Kusama and Polkadot will allow you to buy crypto with anything you own as collateral (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/nh3f2g/tokenizing_realworld_assets_centrifuge_on_kusama/ |
| r/CryptoCurrencyClassic | 2026-02-08 | 1 | 0 | Algorand holds 15% through Exodus alone, reflecting its focus on compliant securities infrastructure rather than general-purpose DeFi. (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1qzcbkd/algorand_holds_15_through_exodus_alone_reflecting/ |
| r/CryptoCurrencyClassic | 2025-04-15 | 1 | 0 | Cardano Creator Condemns Investing In Newer Crypto Projects Over ADA As Mantra’s OM Falls 90% In Sudden Crash (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1k02a0m/cardano_creator_condemns_investing_in_newer/ |
| r/CryptoCurrencyClassic | 2025-04-15 | 1 | 0 | $227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price Collapse of Mantra: On-Chain Data (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1jznvzx/227000000_worth_of_om_tokens_moved_to_crypto/ |
| r/CryptoCurrencyClassic | 2025-04-14 | 1 | 0 | Mantra and OM — One for the Crypto History Books (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1jz3mmm/mantra_and_om_one_for_the_crypto_history_books/ |
| r/CryptoCurrencyClassic | 2025-04-14 | 1 | 0 | MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will) - Aged like fine wine (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1jytw10/mantra_om_the_crypto_ponzi_nobody_wants_to_talk/ |
| r/CryptoCurrencyClassic | 2026-03-13 | 1 | 0 | Private Credit Gates Squeeze Crypto Liquidity Before FOMC (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1rsgseo/private_credit_gates_squeeze_crypto_liquidity/ |
| r/CryptoCurrencyClassic | 2026-06-30 | 1 | 0 | Australia's Crypto Travel Rule Takes Effect July 1 With New Identity Checks (x-post from /r/Cryptocurrency) | https://www.reddit.com/r/CryptoCurrencyClassic/comments/1ujpqkl/australias_crypto_travel_rule_takes_effect_july_1/ |
| r/CryptoCurrencyFIRE | 2026-07-24 | 3 | 3 | How are you all handling stablecoin yield rn? the 18-25% crowdlending stuff is tempting me. | https://www.reddit.com/r/CryptoCurrencyFIRE/comments/1v573td/how_are_you_all_handling_stablecoin_yield_rn_the/ |
| r/CryptocurrencyLovers | 2026-07-06 | 1 | 0 | ONDO HBAR Perpetual Setups: Long/Short RWA Tape Against BTC Chop | https://www.reddit.com/r/CryptocurrencyLovers/comments/1up8bjv/ondo_hbar_perpetual_setups_longshort_rwa_tape/ |
| r/CryptocurrencyLovers | 2026-06-05 | 1 | 1 | Sector Rotation Heat Check: 80+ AI, DeFi, RWA, L1, Meme, Gaming, and Infrastructure Crypto Coins | https://www.reddit.com/r/CryptocurrencyLovers/comments/1txf5at/sector_rotation_heat_check_80_ai_defi_rwa_l1_meme/ |
| r/CryptoCurrencyMAX | 2026-06-03 | 10 | 11 | Are tokenized stocks actually safer than people think? | https://www.reddit.com/r/CryptoCurrencyMAX/comments/1tvmkvl/are_tokenized_stocks_actually_safer_than_people/ |
| r/CryptoCurrencyTrading | 2026-01-09 | 5 | 12 | Tokenized gold and silver worth it for 2026? PAXG, XAUT, PAXS... | https://www.reddit.com/r/CryptoCurrencyTrading/comments/1q7zla8/tokenized_gold_and_silver_worth_it_for_2026_paxg/ |
| r/CryptoCurrentt | 2026-07-24 | 1 | 0 | Binance Leads Crypto Conversation in 2026 Santiment reports that Binance is leading social media discussions in 2026 around transaction trends related to RWA, stablecoins, and tokenized shares. The exchange is generating more attention in these sectors than OKX, Bybit, HTX, and MEXC | https://www.reddit.com/r/CryptoCurrentt/comments/1v557yx/binance_leads_crypto_conversation_in_2026/ |
| r/CryptodailyBuzz | 2025-10-28 | 1 | 0 | Monad has announced that the Monad airdrop | https://www.reddit.com/r/CryptodailyBuzz/comments/1oie3e8/monad_has_announced_that_the_monad_airdrop/ |
| r/cryptoddler | 2025-06-03 | 7 | 0 | Moody’s: Tokenized Funds Surge to $5.7B as Institutional Demand Grows | https://www.reddit.com/r/cryptoddler/comments/1l2pnyi/moodys_tokenized_funds_surge_to_57b_as/ |
| r/cryptoddler | 2025-07-03 | 5 | 1 | Due to TradFi, on-chain RWA is expected to grow explosively. | https://www.reddit.com/r/cryptoddler/comments/1lqf2io/due_to_tradfi_onchain_rwa_is_expected_to_grow/ |
| r/cryptoeconomynet | 2023-02-12 | 1 | 1 | How Dusk’s Zero Knowledge solution is helping KYC/AML compliance for companies | https://www.reddit.com/r/cryptoeconomynet/comments/110czch/how_dusks_zero_knowledge_solution_is_helping/ |
| r/CryptoExchange | 2025-03-10 | 979 | 101 | Top 3 Most Secure NO KYC Crypto Exchanges in 2025: Are They Truly Safe? | https://www.reddit.com/r/CryptoExchange/comments/1j7nlz9/top_3_most_secure_no_kyc_crypto_exchanges_in_2025/ |
| r/CryptoExchange | 2026-06-22 | 258 | 358 | Best Crypto Cards Recommended by Everyone? | https://www.reddit.com/r/CryptoExchange/comments/1ucdkoo/best_crypto_cards_recommended_by_everyone/ |
| r/CryptoExchange | 2026-05-29 | 8 | 15 | What are tokenized stocks and how are they different from real stocks? | https://www.reddit.com/r/CryptoExchange/comments/1tr55va/what_are_tokenized_stocks_and_how_are_they/ |
| r/CryptoExchange | 2026-03-09 | 1 | 1 | BlackRock launched its BUIDL fund on both Ethereum and Solana  interesting signal for tokenization? | https://www.reddit.com/r/CryptoExchange/comments/1romyby/blackrock_launched_its_buidl_fund_on_both/ |
| r/CryptoExchange | 2026-06-12 | 1 | 44 | CEX vs DEX for US Stock Trading: A Brutally Honest Breakdown (Kraken, Binance, Bybit, Bitget, Hyperliquid) | https://www.reddit.com/r/CryptoExchange/comments/1u3n1od/cex_vs_dex_for_us_stock_trading_a_brutally_honest/ |
| r/cryptofrenzyy | 2025-04-09 | 9 | 0 | DeFi Must Strengthen Security and Compliance to Win Over Institutions | https://www.reddit.com/r/cryptofrenzyy/comments/1jvjj62/defi_must_strengthen_security_and_compliance_to/ |
| r/cryptofrenzyy | 2025-04-16 | 7 | 0 | Circle to Launch USDC on Monad Blockchain at Mainnet Launch 🔄 | https://www.reddit.com/r/cryptofrenzyy/comments/1k06zfk/circle_to_launch_usdc_on_monad_blockchain_at/ |
| r/CryptoHelp | 2026-06-26 | 5 | 20 | are tokenized stocks actually worth holding, or just better for short term trading? | https://www.reddit.com/r/CryptoHelp/comments/1ug9qeb/are_tokenized_stocks_actually_worth_holding_or/ |
| r/CryptoHelp | 2026-07-15 | 4 | 7 | Rwa Tokenization real estate | https://www.reddit.com/r/CryptoHelp/comments/1uwzggv/rwa_tokenization_real_estate/ |
| r/CryptoHelp | 2026-04-01 | 1 | 3 | Crypto Rules in Europe Are Changing Fast — Here’s What You Should Know 🇪🇺 | https://www.reddit.com/r/CryptoHelp/comments/1s9h7fp/crypto_rules_in_europe_are_changing_fast_heres/ |
| r/CryptoIndia | 2025-11-23 | 6 | 5 | What do you think about Monad Airdrop? | https://www.reddit.com/r/CryptoIndia/comments/1p4qb4r/what_do_you_think_about_monad_airdrop/ |
| r/CryptoIndia | 2025-03-29 | 5 | 1 | Institutional Adoption & Blockchain Security: Are We Ready for the Next Wave? | https://www.reddit.com/r/CryptoIndia/comments/1jmj4s2/institutional_adoption_blockchain_security_are_we/ |
| r/CryptoIndia | 2025-10-13 | 1 | 5 | What do you think about Monad Airdrop? | https://www.reddit.com/r/CryptoIndia/comments/1o5lfd6/what_do_you_think_about_monad_airdrop/ |
| r/CryptoInvesting | 2025-12-31 | 7 | 10 | What's your thoughts on Tokenized Gold now that the year is ending? | https://www.reddit.com/r/CryptoInvesting/comments/1q03r5k/whats_your_thoughts_on_tokenized_gold_now_that/ |
| r/CryptoInvesting | 2026-08-03 | 1 | 1 | Uniswap's new Permissioned Pools promise compliant DEX trading for tokenized funds. Does that fix RWA liquidity, or just dress up the same gate? | https://www.reddit.com/r/CryptoInvesting/comments/1vehjx3/uniswaps_new_permissioned_pools_promise_compliant/ |
| r/CryptoMarkets | 2021-09-08 | 252 | 64 | Ukraine has passed their Digital Currency and Virtual Asset Laws! Huge news for CBDCs and Asset Tokenization. Both Stellar and Smartlands have front row seats! | https://www.reddit.com/r/CryptoMarkets/comments/pk8bxh/ukraine_has_passed_their_digital_currency_and/ |
| r/CryptoMarkets | 2018-11-07 | 249 | 27 | This is hilarious! Smile ”Say KYC” | https://www.reddit.com/r/CryptoMarkets/comments/9v1g7l/this_is_hilarious_smile_say_kyc/ |
| r/CryptoMarkets | 2025-03-07 | 225 | 7 | The Tokenization Revolution: Reshaping How We Own and Trade Assets | https://www.reddit.com/r/CryptoMarkets/comments/1j5l3ui/the_tokenization_revolution_reshaping_how_we_own/ |
| r/CryptoMarkets | 2025-11-30 | 148 | 147 | It's crazy to think it's over with what's coming! | https://www.reddit.com/r/CryptoMarkets/comments/1pal4sw/its_crazy_to_think_its_over_with_whats_coming/ |
| r/CryptoMarkets | 2022-02-27 | 134 | 26 | Lithium has created a platform for investors to discover early-stage crypto projects before they go mainstream while maintaining KYC checks, audits, and transparency, making sure the projects listed are not scams or rug pulls | https://www.reddit.com/r/CryptoMarkets/comments/t2j69g/lithium_has_created_a_platform_for_investors_to/ |
| r/CryptoMarkets | 2022-06-10 | 119 | 2 | What Is KYC in Crypto and What Are Its Limitations? | https://www.reddit.com/r/CryptoMarkets/comments/v99f8k/what_is_kyc_in_crypto_and_what_are_its_limitations/ |
| r/CryptoMarkets | 2022-04-01 | 117 | 264 | We are Oasis - the leading privacy-enabled, layer-1 blockchain for DeFi and Data Tokenization. Our backers include Polychain, Pantera, Dragonfly & we have established partnerships with companies like Genetica, Nebula, BMW, Binance and more! Ask us anything! We’re giving away $2,000 USD in $ROSE | https://www.reddit.com/r/CryptoMarkets/comments/ttsxja/we_are_oasis_the_leading_privacyenabled_layer1/ |
| r/CryptoMarkets | 2022-11-17 | 113 | 42 | Satoshi’s vision was create a tool where the government couldn’t have monetary control. Instead we’re over here willingly agreeing to KYC and passport photos. | https://www.reddit.com/r/CryptoMarkets/comments/yxdoa9/satoshis_vision_was_create_a_tool_where_the/ |
| r/CryptoMarkets | 2024-02-21 | 105 | 193 | Are Real-World Assets (RWAs) the Next Big Thing in Cryptocurrency, How Mantra is changing RWA space? | https://www.reddit.com/r/CryptoMarkets/comments/1awecly/are_realworld_assets_rwas_the_next_big_thing_in/ |
| r/CryptoMarkets | 2022-03-25 | 97 | 13 | Unizen Partners With CAAG To Bring High-Level Compliance To CeDeFI. Unizen aims to solve some of the many challenges around crypto and decentralized finance, such as high network fees, liquidity issues, slippage and KYC with its CeDeFi platform. | https://www.reddit.com/r/CryptoMarkets/comments/tnbqqd/unizen_partners_with_caag_to_bring_highlevel/ |
| r/CryptoMarkets | 2019-06-14 | 90 | 40 | Binance to Suspend US Accounts in 90 Days, Additional KYC Requirements Forthcoming? | https://www.reddit.com/r/CryptoMarkets/comments/c0jys0/binance_to_suspend_us_accounts_in_90_days/ |
| r/CryptoMarkets | 2026-06-13 | 84 | 53 | The Clarity Act is the dollar's last move.. and crypto is cheering on its own absorption | https://www.reddit.com/r/CryptoMarkets/comments/1u552px/the_clarity_act_is_the_dollars_last_move_and/ |
| r/CryptoMarkets | 2022-03-31 | 69 | 37 | DeFi needs a way to stay compliant with government regulations so institutions can take part. Cheqd has joined the CeDeFi Alliance to help make this happen. | https://www.reddit.com/r/CryptoMarkets/comments/tsnzth/defi_needs_a_way_to_stay_compliant_with/ |
| r/CryptoMarkets | 2022-11-02 | 68 | 11 | The In’s And Out’s Of Crypto Exchange KYC And What You Need To Know | https://www.reddit.com/r/CryptoMarkets/comments/ykaqel/the_ins_and_outs_of_crypto_exchange_kyc_and_what/ |
| r/CryptoMarkets | 2025-05-14 | 58 | 19 | JPMorgan moves tokenized treasuries beyond its private network for the first time, using Chainlink | https://www.reddit.com/r/CryptoMarkets/comments/1kmhx2q/jpmorgan_moves_tokenized_treasuries_beyond_its/ |
| r/CryptoMarkets | 2024-10-23 | 56 | 29 | Need suggestions for getting into crypto on an exchange!  | https://www.reddit.com/r/CryptoMarkets/comments/1gakf2c/need_suggestions_for_getting_into_crypto_on_an/ |
| r/CryptoMarkets | 2025-08-22 | 51 | 17 | Even the Fed now admits it: banks risk extinction if they ignore crypto | https://www.reddit.com/r/CryptoMarkets/comments/1mwvq4i/even_the_fed_now_admits_it_banks_risk_extinction/ |
| r/CryptoMarkets | 2023-08-23 | 50 | 13 | Is the US’ ultimate plan to ban crypto? | https://www.reddit.com/r/CryptoMarkets/comments/15yyh29/is_the_us_ultimate_plan_to_ban_crypto/ |
| r/CryptoMarkets | 2025-02-28 | 49 | 4 | Mavryk Network Closes $5M Funding Round for RWA Ecosystem Growth | https://www.reddit.com/r/CryptoMarkets/comments/1j09i1p/mavryk_network_closes_5m_funding_round_for_rwa/ |
| r/CryptoMarkets | 2023-03-23 | 45 | 53 | Can I exchange crypto without leaving traces? | https://www.reddit.com/r/CryptoMarkets/comments/11zdy32/can_i_exchange_crypto_without_leaving_traces/ |
| r/CryptoMarkets | 2026-02-09 | 42 | 13 | Best crypto bridge for low fees ? | https://www.reddit.com/r/CryptoMarkets/comments/1r0hrrr/best_crypto_bridge_for_low_fees/ |
| r/CryptoMarkets | 2021-04-03 | 36 | 23 | anti-Competitive Crypto Regulations By The United States against The Global Industry | https://www.reddit.com/r/CryptoMarkets/comments/mjezjr/anticompetitive_crypto_regulations_by_the_united/ |
| r/CryptoMarkets | 2023-05-11 | 35 | 18 | Could the future be looking bleak for cryptocurrencies? | https://www.reddit.com/r/CryptoMarkets/comments/13e8mzq/could_the_future_be_looking_bleak_for/ |
| r/CryptoMarkets | 2019-02-28 | 34 | 14 | just a reminder: Flyp is an instant non-custodial exchange without KYC; hopefully they stay that way | https://www.reddit.com/r/CryptoMarkets/comments/avsf05/just_a_reminder_flyp_is_an_instant_noncustodial/ |
| r/CryptoMarkets | 2024-04-29 | 31 | 194 | If you only had a $100 to invest, what would you put it in? | https://www.reddit.com/r/CryptoMarkets/comments/1cgea4j/if_you_only_had_a_100_to_invest_what_would_you/ |
| r/CryptoMarkets | 2019-02-20 | 30 | 4 | MyEtherWallet Launches Fiat Withdrawals, No KYC Needed | https://www.reddit.com/r/CryptoMarkets/comments/asrgrn/myetherwallet_launches_fiat_withdrawals_no_kyc/ |
| r/CryptoMarkets | 2025-08-26 | 29 | 129 | What are the most promising RWA projects right now? | https://www.reddit.com/r/CryptoMarkets/comments/1n0hx3d/what_are_the_most_promising_rwa_projects_right_now/ |
| r/CryptoMarkets | 2026-02-07 | 27 | 11 | Where do you execute quick, small trades outside of major CEXs? | https://www.reddit.com/r/CryptoMarkets/comments/1qxzmcw/where_do_you_execute_quick_small_trades_outside/ |
| r/CryptoMarkets | 2018-09-23 | 26 | 5 | Brave Browser Taps Blockchain Identity Startup Civic for Secure KYC | https://www.reddit.com/r/CryptoMarkets/comments/9i6p5a/brave_browser_taps_blockchain_identity_startup/ |
| r/CryptoMarkets | 2024-08-04 | 25 | 64 | Which crypto exchange are you using and why? | https://www.reddit.com/r/CryptoMarkets/comments/1ek33p5/which_crypto_exchange_are_you_using_and_why/ |
| r/CryptoMarkets | 2021-10-05 | 24 | 23 | Anyone participating in verified (KYC) pools? | https://www.reddit.com/r/CryptoMarkets/comments/q266jw/anyone_participating_in_verified_kyc_pools/ |
| r/CryptoMarkets | 2022-10-26 | 24 | 4 | Equifax and Oasis partner to build ‘privacy first’ on-chain KYC solution | https://www.reddit.com/r/CryptoMarkets/comments/ydzjjw/equifax_and_oasis_partner_to_build_privacy_first/ |
| r/CryptoMarkets | 2023-04-26 | 23 | 18 | KYC in DeFi, is it inevitable? | https://www.reddit.com/r/CryptoMarkets/comments/12zb0fv/kyc_in_defi_is_it_inevitable/ |
| r/CryptoMarkets | 2018-03-13 | 22 | 5 | Lexit integrates decentralized ID&KYC into its marketplace | https://www.reddit.com/r/CryptoMarkets/comments/8435mi/lexit_integrates_decentralized_idkyc_into_its/ |
| r/CryptoMarkets | 2026-01-20 | 22 | 157 | Has anyone heard of USOR? | https://www.reddit.com/r/CryptoMarkets/comments/1qhwmjy/has_anyone_heard_of_usor/ |
| r/CryptoMarkets | 2025-12-24 | 22 | 36 | What do we think will be the next crypto narrative/sector focus in 2026? | https://www.reddit.com/r/CryptoMarkets/comments/1pujjoe/what_do_we_think_will_be_the_next_crypto/ |
| r/CryptoMarkets | 2019-02-17 | 20 | 0 | XCH4NGE SECURITY CHECK | https://www.reddit.com/r/CryptoMarkets/comments/argbsm/xch4nge_security_check/ |
| r/CryptoMarkets | 2026-05-15 | 20 | 6 | Bitrue Research Institute sees strong retail growth in RWA trading | https://www.reddit.com/r/CryptoMarkets/comments/1tdvx2a/bitrue_research_institute_sees_strong_retail/ |
| r/CryptoMarkets | 2018-06-08 | 18 | 6 | 68% of Cryptocurrency Exchanges Are Not Fully KYC Compliant | https://www.reddit.com/r/CryptoMarkets/comments/8pircj/68_of_cryptocurrency_exchanges_are_not_fully_kyc/ |
| r/CryptoMarkets | 2019-08-14 | 18 | 3 | The Top Cryptocurrency Exchanges That Don't Require KYC Verification | https://www.reddit.com/r/CryptoMarkets/comments/cqb4d5/the_top_cryptocurrency_exchanges_that_dont/ |
| r/CryptoMarkets | 2018-06-06 | 18 | 3 | Crypto-Wary Australian Bank to Pay Record Fine For AML/KYC Violations | https://www.reddit.com/r/CryptoMarkets/comments/8oyx7c/cryptowary_australian_bank_to_pay_record_fine_for/ |
| r/CryptoMarkets | 2021-03-29 | 17 | 4 | Hacker selling KYC data of 3.5 million Indians for 1.5 BTC | https://www.reddit.com/r/CryptoMarkets/comments/mfu464/hacker_selling_kyc_data_of_35_million_indians_for/ |
| r/CryptoMarkets | 2022-05-31 | 17 | 13 | KYC is Worming its Way into Crypto and We Must Stop it | https://www.reddit.com/r/CryptoMarkets/comments/v1wa0x/kyc_is_worming_its_way_into_crypto_and_we_must/ |
| r/CryptoMarkets | 2026-01-01 | 15 | 36 | Is the "easy money" phase of the bull market over? | https://www.reddit.com/r/CryptoMarkets/comments/1q0t5eo/is_the_easy_money_phase_of_the_bull_market_over/ |
| r/CryptoMarkets | 2026-03-15 | 15 | 34 | What actually drives Crypto narratives - is it mostly just market manipulation? | https://www.reddit.com/r/CryptoMarkets/comments/1rujmog/what_actually_drives_crypto_narratives_is_it/ |
| r/CryptoMarkets | 2026-04-16 | 13 | 10 | White House basically admitted a stablecoin yield ban wouldn't even help banks | https://www.reddit.com/r/CryptoMarkets/comments/1sn58yx/white_house_basically_admitted_a_stablecoin_yield/ |
| r/CryptoMarkets | 2025-09-06 | 12 | 28 | Real World Assets (RWA) – The Next Big Crypto Narrative? | https://www.reddit.com/r/CryptoMarkets/comments/1n9xloa/real_world_assets_rwa_the_next_big_crypto/ |
| r/CryptoMarkets | 2025-05-04 | 11 | 31 | Anyone here actively investing in RWA tokens? Curious how people see this evolving beyond the hype | https://www.reddit.com/r/CryptoMarkets/comments/1kebte0/anyone_here_actively_investing_in_rwa_tokens/ |
| r/CryptoMarkets | 2025-04-13 | 10 | 13 | Why did the insiders take off with the cash? Will they be convicted? OM - Mantra | https://www.reddit.com/r/CryptoMarkets/comments/1jyfsah/why_did_the_insiders_take_off_with_the_cash_will/ |
| r/CryptoMarkets | 2024-10-24 | 10 | 9 | Does RWA Inc have innovative potential in Real-World Asset Tokenization? | https://www.reddit.com/r/CryptoMarkets/comments/1gb3uy3/does_rwa_inc_have_innovative_potential_in/ |
| r/CryptoMarkets | 2024-03-29 | 10 | 8 | The 8 Crypto Trends that will dominate 2024 (RWA, DePIN, AI...) | https://www.reddit.com/r/CryptoMarkets/comments/1bqrb39/the_8_crypto_trends_that_will_dominate_2024_rwa/ |
| r/CryptoMarkets | 2023-06-20 | 9 | 18 | Which is better for crypto yields: Staking or RWA investing? | https://www.reddit.com/r/CryptoMarkets/comments/14e71ve/which_is_better_for_crypto_yields_staking_or_rwa/ |
| r/CryptoMarkets | 2026-07-06 | 8 | 21 | July 1st came and went, here's what's actually left for EU crypto users after the MiCA purge. | https://www.reddit.com/r/CryptoMarkets/comments/1uoxs0u/july_1st_came_and_went_heres_whats_actually_left/ |
| r/CryptoMarkets | 2025-12-23 | 6 | 2 | Tokenized US Treasuries just exploded since early 2024...now roughly a ~$9 billion market as institutions pile into onchain yield | https://www.reddit.com/r/CryptoMarkets/comments/1ptil8f/tokenized_us_treasuries_just_exploded_since_early/ |
| r/CryptoMarkets | 2024-07-30 | 6 | 4 | Top RWA tokens and their performance | https://www.reddit.com/r/CryptoMarkets/comments/1efvdw8/top_rwa_tokens_and_their_performance/ |
| r/CryptoMarkets | 2024-04-23 | 5 | 19 | Can we talk BlackRock’s RWA Strategy? | https://www.reddit.com/r/CryptoMarkets/comments/1cbi3y7/can_we_talk_blackrocks_rwa_strategy/ |
| r/CryptoMarkets | 2025-03-31 | 5 | 1 | Dusk x Chainlink: A New Era for On-Chain RWAs | https://www.reddit.com/r/CryptoMarkets/comments/1jo8nhj/dusk_x_chainlink_a_new_era_for_onchain_rwas/ |
| r/CryptoMarkets | 2025-10-08 | 4 | 28 | Which crypto projects will still create real value by 2030–2035? | https://www.reddit.com/r/CryptoMarkets/comments/1o175vj/which_crypto_projects_will_still_create_real/ |
| r/CryptoMarkets | 2024-02-22 | 4 | 2 | Cryptocurrency's Real-World Pivot: A Deep Dive into RWAs and Promising Tokens | https://www.reddit.com/r/CryptoMarkets/comments/1ax650o/cryptocurrencys_realworld_pivot_a_deep_dive_into/ |
| r/CryptoMarkets | 2024-10-16 | 3 | 4 | Is RWA a buzzword or has real value in Blockchain's future? | https://www.reddit.com/r/CryptoMarkets/comments/1g5bfwe/is_rwa_a_buzzword_or_has_real_value_in/ |
| r/CryptoMarkets | 2023-10-06 | 3 | 0 | Trading Private Equity on the Blockchain: A Closer Look at RWA Tokenization | https://www.reddit.com/r/CryptoMarkets/comments/170yv3p/trading_private_equity_on_the_blockchain_a_closer/ |
| r/CryptoMarkets | 2018-01-13 | 1 | 0 | Polymath as advisor to Overstock's tZERO security token sale - etherworld.co | https://www.reddit.com/r/CryptoMarkets/comments/7q2dg3/polymath_as_advisor_to_overstocks_tzero_security/ |
| r/CryptoMarkets | 2026-05-12 | 0 | 2 | Full research breakdown on Ondo Finance (ONDO) — fundamentals, holder distribution, social sentiment, vesting schedule, and technicals in one pass. Here's the methodology. | https://www.reddit.com/r/CryptoMarkets/comments/1tapaya/full_research_breakdown_on_ondo_finance_ondo/ |
| r/CryptoMars | 2021-08-27 | 92 | 11 | Centrifuge brings Real World Assets to DeFi! Be part of the future of DeFi! 🚀 Extremely undervalued! $CFG $AIR - CMC tracked | https://www.reddit.com/r/CryptoMars/comments/pcd1b0/centrifuge_brings_real_world_assets_to_defi_be/ |
| r/CryptoMars | 2021-05-26 | 1 | 0 | ☪️ Official New Fair Launch - 🚀Finance Centrifuge 🚀 Final destination Moon A new concept in Crypto☪️ | https://www.reddit.com/r/CryptoMars/comments/nlj6a4/official_new_fair_launch_finance_centrifuge_final/ |
| r/cryptomind1 | 2026-03-09 | 1 | 0 | BlackRock Tests Solana for Tokenized Assets | https://www.reddit.com/r/cryptomind1/comments/1rolzec/blackrock_tests_solana_for_tokenized_assets/ |
| r/CryptoMoonShots | 2022-03-01 | 3286 | 92 | $Recruito Token/ BUSD Rewards Token/ Crypto Employment Platform/ Private sale & Whitelisted Presale in March / Platform Live BSC Token / KYC'ed and Audited | https://www.reddit.com/r/CryptoMoonShots/comments/t3xkj0/recruito_token_busd_rewards_token_crypto/ |
| r/CryptoMoonShots | 2022-03-18 | 3028 | 60 | Xeggex Exchange The world's most advanced crypto to crypto trading platform. No KYC No Fiat Just Crypto To Crypto. | https://www.reddit.com/r/CryptoMoonShots/comments/tgwkrx/xeggex_exchange_the_worlds_most_advanced_crypto/ |
| r/CryptoMoonShots | 2022-04-19 | 2998 | 55 | Helena Financial / KYC by AssureDefi / Audit by CERTIK / 1,000,365% APY in Genesis / Launched 09.04.2022 / CMC Listed | https://www.reddit.com/r/CryptoMoonShots/comments/u7cjhi/helena_financial_kyc_by_assuredefi_audit_by/ |
| r/CryptoMoonShots | 2022-02-05 | 2982 | 228 | KryptoBox [$KB] 📦 / Augmented Reality Gifting / Influencer Partnerships / Aggressive Marketing Strategy / Exclusive Early Bird Benefits / Real World Utilities / Full DApp Ecosystem / Unique Innovative BSC Project / KYC & Audit / Don’t Miss This One - Join Now 💎 | https://www.reddit.com/r/CryptoMoonShots/comments/slk0jg/kryptobox_kb_augmented_reality_gifting_influencer/ |
| r/CryptoMoonShots | 2022-04-10 | 2963 | 88 | Octro Finance $Octro - Your gateway to Financial Freedom / Auto-Staking & Auto-Compounding Protocol /Kyc'd by The obsidian council and Interfi network , Audit - Certik and Interfi network / Influencers are on the board / Trusted team / More marketing coming up / Active community | https://www.reddit.com/r/CryptoMoonShots/comments/u075p6/octro_finance_octro_your_gateway_to_financial/ |
| r/CryptoMoonShots | 2022-03-13 | 2925 | 114 | / @BTCBullDOG / dAPP Live Now ! / Buy Crypto with Fiat directly in your metamask / Audit / Kyc / 10% BTC rewards / Staking / NFT game P2E and more others / Pre-Sale 22.03.22 | https://www.reddit.com/r/CryptoMoonShots/comments/tdggnr/btcbulldog_dapp_live_now_buy_crypto_with_fiat/ |
| r/CryptoMoonShots | 2022-04-09 | 2915 | 71 | Inverse Protocol is the future of decentralized utility / Fair Launch Live / Utility / KYC + Audit / Massive Marketing / Auto Staking / Next Moonshot | https://www.reddit.com/r/CryptoMoonShots/comments/u003fy/inverse_protocol_is_the_future_of_decentralized/ |
| r/CryptoMoonShots | 2021-07-02 | 2671 | 65 | 🏀 CryingJORDAN 🏀 - 💎 Ultra Low MC [$100K] 💎 - ✅ KYC Verified Devs ✅ - [3-Days Old] BSC Token | https://www.reddit.com/r/CryptoMoonShots/comments/occ1mq/cryingjordan_ultra_low_mc_100k_kyc_verified_devs/ |
| r/CryptoMoonShots | 2022-01-14 | 2549 | 124 | 8x 10Hours After Launch! Breaking DeFi: Infinite Ecosystem / First Perpetual Leveled Farming System 🚜/ Biggest Marketing Partnerships in the space ✅ Multichain 🌎 / Launchpad on BSC🚀 / 1st Metagaming IDO revealed 🎮 / 15000 Max supply 📈 / Platform ready and Audited 🛡 / KYC by Pinksale | https://www.reddit.com/r/CryptoMoonShots/comments/s3mln8/8x_10hours_after_launch_breaking_defi_infinite/ |
| r/CryptoMoonShots | 2022-02-19 | 2538 | 40 | Wealth Protocol / Fully Audited by Techrate / Team Fully Doxxed & KYC Verified / Huge Marketing / Staking / Presale on DxSale starting soon | https://www.reddit.com/r/CryptoMoonShots/comments/sw6mbo/wealth_protocol_fully_audited_by_techrate_team/ |
| r/CryptoMoonShots | 2022-05-26 | 2465 | 37 | FitDoge / KYC + Audit / SFitDoge is a Web3 Fitness App, Train-To-Earn protocol that combines DeFi, NFTs and metaverse integration / We don't talk, We Do! / AMA planned in Dubai / Beta App Available / Certik Audit after launch / Future ecosystem: FITD Staking, FITD Land (metaverse) and other | https://www.reddit.com/r/CryptoMoonShots/comments/uyc9mr/fitdoge_kyc_audit_sfitdoge_is_a_web3_fitness_app/ |
| r/CryptoMoonShots | 2022-01-15 | 2394 | 141 | 🥷 Sensei Shib - $SENSEI / Presale sold in 90 seconds 🔥 / Launch on Pancake swap Saturday 8PM UTC / Director Doxxed / Live Video AMA’s / Utility Ready / SenseiSwap Live at Launch! / Low Starting MC 📈 / KYC & Audit done 🔒/ Next 1000x Community Gem 💎 / Bow Down To DeFi’s New Ecosystem 🥋/ | https://www.reddit.com/r/CryptoMoonShots/comments/s4i10y/sensei_shib_sensei_presale_sold_in_90_seconds/ |
| r/CryptoMoonShots | 2022-02-09 | 2388 | 68 | PanStake / Presale today on PinkSale / Community built treasury staked on PancakeSwap for continuous growth, burns, and profits distributions / Hyper-deflationary by design / Techrate contract audit done / Infinite marketing plans / Team KYC on GloryDox / Could be your next 100x DeFi gem | https://www.reddit.com/r/CryptoMoonShots/comments/so154x/panstake_presale_today_on_pinksale_community/ |
| r/CryptoMoonShots | 2022-03-27 | 2364 | 62 | Azike Inu Presale goes live on March 31st at 6PM UTC!! Team is KYC & contract audited!! | https://www.reddit.com/r/CryptoMoonShots/comments/tpduw5/azike_inu_presale_goes_live_on_march_31st_at_6pm/ |
| r/CryptoMoonShots | 2022-01-27 | 2355 | 201 | GloryDoge - GloryDox Automated KYC platform releasing on 1st February / Help us onboard projects on GloryDox and earn 0.5 BNB / Audited by Certik and Techrate / 50% DAPPs revenue distribution / 0% taxes on wallet to wallet transfers / Team doxxed by Dessert Finance and PinkSale | https://www.reddit.com/r/CryptoMoonShots/comments/se2aqb/glorydoge_glorydox_automated_kyc_platform/ |
| r/CryptoMoonShots | 2021-12-21 | 2343 | 148 | 🎆 ExoNova - $NOVA / Launched Today on Pancake Swap /⚡️Team KYC Verified by InterFI / Tech/TechRate/InterFI audits Complete / Busd Passive Income / Tweeted by Cameron Fous /💥Join the most active community now | https://www.reddit.com/r/CryptoMoonShots/comments/rlgb1x/exonova_nova_launched_today_on_pancake_swap_team/ |
| r/CryptoMoonShots | 2022-08-02 | 2281 | 32 | Chat&Earn / Earn by doing their everyday routine / “Hyperboards” Nft Collection / Community Driven Marketting / Kyc Verified / Tokens Locked / Fair Launch 8August 3pm utc | https://www.reddit.com/r/CryptoMoonShots/comments/we8svb/chatearn_earn_by_doing_their_everyday_routine/ |
| r/CryptoMoonShots | 2022-03-30 | 2271 | 539 | $Aeterna - Financial Freedom I Enriching Lives Is Our Mission / Upcoming Pinksale presale | https://www.reddit.com/r/CryptoMoonShots/comments/trxs84/aeterna_financial_freedom_i_enriching_lives_is/ |
| r/CryptoMoonShots | 2022-03-04 | 2250 | 66 | Reefer Token Accepted for Payment & Discount to Holders by Vape Shops // More Locations Coming. | https://www.reddit.com/r/CryptoMoonShots/comments/t6u8wm/reefer_token_accepted_for_payment_discount_to/ |
| r/CryptoMoonShots | 2022-03-07 | 2243 | 83 | MetAces is the N.1 Crypto Casino! / Full KYC & Audited / Anti-bot mechanism / Anti-Whale / BuyBack Intergration / Exclusive NFT / 100x Gem / Presale on Pinksale 10th March at 3PM UTC | https://www.reddit.com/r/CryptoMoonShots/comments/t8thsp/metaces_is_the_n1_crypto_casino_full_kyc_audited/ |
| r/CryptoMoonShots | 2022-01-18 | 2241 | 112 | Laikadog.space – Launch Today/ 🔥 Audited Certik / ✅listed Pancake - Listing Mexc Exchange 🔱 Bsc - Dev Kyc Doxxed / Auto-staking / P2e / Farming / Giveaway $20.000 | https://www.reddit.com/r/CryptoMoonShots/comments/s70ugn/laikadogspace_launch_today_audited_certik_listed/ |
| r/CryptoMoonShots | 2021-12-24 | 2212 | 3307 | 🌟 FCF (French Connection Finance) 🌟/ NASDAQ partnership contract received ! ✅ / Listed on 4 exchanges! Gate.io next🚀/ Crypto Payment Gateway for Shopify & WooCommerce 🛍/ Biggest crypto use case on BSC⚡️ / Passive Income paid in BNB daily! ✨ / Innovative KYC/Doxxed Team | https://www.reddit.com/r/CryptoMoonShots/comments/rnpest/fcf_french_connection_finance_nasdaq_partnership/ |
| r/CryptoMoonShots | 2022-02-03 | 2014 | 74 | PanStake 💜 Presale coming in 5 days / Crowd staking on PancakeSwap to build a sustainable passive income for investors and project 🔥 Hyper-deflationary by design / Techrate contract audit almost done / Infinite marketing plans / Team KYC on GloryDox soon / Could be your next 100x DeFi gem | https://www.reddit.com/r/CryptoMoonShots/comments/sjqxmv/panstake_presale_coming_in_5_days_crowd_staking/ |
| r/CryptoMoonShots | 2022-01-24 | 1701 | 71 | Breaking DeFi: Infinite Ecosystem / $2M gem / First Perpetual Leveled Farming System: Crazy APRs! 🚜 / Biggest Marketing Partnerships in the space ✅ Multichain 🌎 / Launchpad on BSC🚀/ 1st Metagaming IDO revealed ✅🎮/ 15000 Max supply 📈/ Platform ready and Audited / KYC Infinite Ecosystem | https://www.reddit.com/r/CryptoMoonShots/comments/sbht3u/breaking_defi_infinite_ecosystem_2m_gem_first/ |
| r/CryptoMoonShots | 2022-02-03 | 1643 | 100 | GloryDoge 🔥- GloryDox Automated KYC platform releasing on 7 February / 24/7 marketing / Help us onboard projects on GloryDox and earn 1 BNB / Audited by Certik and Techrate / 96% CertiK score / 50% DAPPs revenue distribution / Team doxxed by Dessert Finance and PinkSale | https://www.reddit.com/r/CryptoMoonShots/comments/sjgwub/glorydoge_glorydox_automated_kyc_platform/ |
| r/CryptoMoonShots | 2022-01-16 | 1609 | 66 | 8x 10Hours After Launch! Breaking DeFi: Infinite Ecosystem / Platform Launching TODAY / First Perpetual Leveled Farming System 🚜 / Biggest Marketing Partnerships in the space ✅ Multichain 🌎 / 1st Metagaming IDO revealed 🎮 / 15000 Max supply 📈/Platform ready and Audited 🛡 / KYC by Pinksale | https://www.reddit.com/r/CryptoMoonShots/comments/s5nnkr/8x_10hours_after_launch_breaking_defi_infinite/ |
| r/CryptoMoonShots | 2021-07-07 | 1584 | 121 | 🐶 Robin Doge 🏹 / The RobinHood of Crypto / Anti-Movement Token, Symbol of Crypto vs. Stocks / Launching soon! | https://www.reddit.com/r/CryptoMoonShots/comments/ofipli/robin_doge_the_robinhood_of_crypto_antimovement/ |
| r/CryptoMoonShots | 2022-02-23 | 1463 | 59 | What is DumbleDAO? / Come join the telegram and get in before this Marketing Push / Buying contest underway | https://www.reddit.com/r/CryptoMoonShots/comments/sz39ro/what_is_dumbledao_come_join_the_telegram_and_get/ |
| r/CryptoMoonShots | 2024-04-17 | 1406 | 5 | $THREE / Three Protocol / Decentralising Marketplaces / Tectum Incubated / Fully Doxed Team / RWA / AI / ZKP | https://www.reddit.com/r/CryptoMoonShots/comments/1c67rzk/three_three_protocol_decentralising_marketplaces/ |
| r/CryptoMoonShots | 2022-03-22 | 1377 | 56 | Liber Coin / Audit + KYC Completed / Automatic Staking / Highest Paying Auto Compounding Protocol 493,056.52% / Interest Paid Every 15 Minutes / | https://www.reddit.com/r/CryptoMoonShots/comments/tk2p9v/liber_coin_audit_kyc_completed_automatic_staking/ |
| r/CryptoMoonShots | 2022-04-12 | 1357 | 90 | AlgoBlocks just got bigger & better! / Public Round on KrystalGo, Poolz and Decubate / Created by Ex-Citigroup, Ex-Société Générale, Ex-Crypto.com & Ex-Facebook Senior Executives / Lending, Staking, DEX Trading, Derivatives, and Assets / All-in-One Dashboard | https://www.reddit.com/r/CryptoMoonShots/comments/u1ys5u/algoblocks_just_got_bigger_better_public_round_on/ |
| r/CryptoMoonShots | 2021-08-18 | 1352 | 9 | 💳 DKYC 💳 (Don’t KYC) / Transforming DeFi / Incorporating your reward reflections into the real world / Anonymous credit card accepted at 7. 9 million online retailers / The next level of DeFi / 100% Use Case / Presale commences August 22 | https://www.reddit.com/r/CryptoMoonShots/comments/p6xubd/dkyc_dont_kyc_transforming_defi_incorporating/ |
| r/CryptoMoonShots | 2021-06-10 | 1334 | 1328 | $Ruugle Find out what they are doing and how they can stop Rug Pulls / Presale June 11th | https://www.reddit.com/r/CryptoMoonShots/comments/nx0r1h/ruugle_find_out_what_they_are_doing_and_how_they/ |
| r/CryptoMoonShots | 2021-09-03 | 1333 | 138 | 💳 DKYC 💳 (Don’t KYC) / First Ever Reflections Visa® and Mastercard® / Spend anonymously online using reflections / From BSC to the real world / As seen on Yahoo Finance, BusinessInsider, and MarketWatch / CoinGecko & CoinMarketCap Listed / Trust wallet submitted / Audited / Dashboard launching soo | https://www.reddit.com/r/CryptoMoonShots/comments/pgy60b/dkyc_dont_kyc_first_ever_reflections_visa_and/ |
| r/CryptoMoonShots | 2022-01-17 | 1202 | 86 | 🚀Sensei Shib - $SENSHIB Ownership Renounced💎 / Utility Ready / Director Doxxed / Low Starting MC 📈 / KYC & Audit Done 🔒/ Next 1000x Community Gem 💎 / Bow down to DeFi’s New Ecosystem 🥋/ | https://www.reddit.com/r/CryptoMoonShots/comments/s5wuss/sensei_shib_senshib_ownership_renounced_utility/ |
| r/CryptoMoonShots | 2022-03-05 | 1192 | 106 | Invest in DeFi with CloudPad/ Launchpad / Pre Sale 1.0 is Live/ 3- Step Kyc / Top Notch - / Security contract Audit /Tokenomics/ bsc / cld / | https://www.reddit.com/r/CryptoMoonShots/comments/t7bez0/invest_in_defi_with_cloudpad_launchpad_pre_sale/ |
| r/CryptoMoonShots | 2021-09-27 | 1110 | 734 | 💳 $DKYC (Don’t KYC) / First Ever Anonymous Visa® / Phase 1 Roadmap Already Complete! / Phase 2 Beginning NOW / 5k+ Holders / Incredible Opportunity / LIVE Event In One Hour | https://www.reddit.com/r/CryptoMoonShots/comments/pwpmpf/dkyc_dont_kyc_first_ever_anonymous_visa_phase_1/ |
| r/CryptoMoonShots | 2021-06-15 | 1102 | 4 | PowerCoin seeks to democratize DeFi and give power to holders! Devs KYC’d, audited, liquidity locked. Presale soon. | https://www.reddit.com/r/CryptoMoonShots/comments/o0mo8j/powercoin_seeks_to_democratize_defi_and_give/ |
| r/CryptoMoonShots | 2024-06-17 | 973 | 1 | Introducing $BEATS - The Premier RWA Coin Launching on the Solana Chain! | https://www.reddit.com/r/CryptoMoonShots/comments/1dhzm2e/introducing_beats_the_premier_rwa_coin_launching/ |
| r/CryptoMoonShots | 2022-02-14 | 964 | 58 | Saiyan / Kyc Completed / Staking / Nft Launchpad / De-Fi Wallet + Integrations with DApps / Featured on Yahoo Finance & MarketWatch | https://www.reddit.com/r/CryptoMoonShots/comments/ssayul/saiyan_kyc_completed_staking_nft_launchpad_defi/ |
| r/CryptoMoonShots | 2025-02-15 | 860 | 4 | UAE, DAMAC, Sovereign Funds... Why is $OM MANTRA pumping, and is it just getting started? | https://www.reddit.com/r/CryptoMoonShots/comments/1iq84j1/uae_damac_sovereign_funds_why_is_om_mantra/ |
| r/CryptoMoonShots | 2025-01-26 | 850 | 9 | ALERT: $20M in $OM Accumulated by Whales as Trump-DAMAC-MANTRA Alliance Takes Shape | https://www.reddit.com/r/CryptoMoonShots/comments/1iac605/alert_20m_in_om_accumulated_by_whales_as/ |
| r/CryptoMoonShots | 2025-10-23 | 811 | 2 | Toyow is the first true multi category RWA marketplace. | https://www.reddit.com/r/CryptoMoonShots/comments/1oec00s/toyow_is_the_first_true_multi_category_rwa/ |
| r/CryptoMoonShots | 2025-01-10 | 764 | 10 | DAMAC Chooses MANTRA to Tokenize $1B in Assets Amid Sajwani’s Trump-Backed $20B U.S. Data Center Drive | https://www.reddit.com/r/CryptoMoonShots/comments/1hxz7wa/damac_chooses_mantra_to_tokenize_1b_in_assets/ |
| r/CryptoMoonShots | 2024-04-13 | 728 | 30 | KARASOU is the meme killer! | https://www.reddit.com/r/CryptoMoonShots/comments/1c2ydx8/karasou_is_the_meme_killer/ |
| r/CryptoMoonShots | 2024-03-31 | 694 | 4 | Baby RWA Takes Off This Monday at 14:00 UTC! Are You Ready? | https://www.reddit.com/r/CryptoMoonShots/comments/1bs9nkp/baby_rwa_takes_off_this_monday_at_1400_utc_are/ |
| r/CryptoMoonShots | 2022-02-14 | 661 | 58 | Meta Sport / Presale Live! / KYC + Audit / Unique DeFi Token Connecting the Metaverse With Sport / Join us NOW! | https://www.reddit.com/r/CryptoMoonShots/comments/ssluvf/meta_sport_presale_live_kyc_audit_unique_defi/ |
| r/CryptoMoonShots | 2022-01-07 | 538 | 44 | 📱Pyrrho Defi – Unicrypt presale starts today 🔥/✅ Doxxed & KYC’d Team / 🌐Incredible utility usage / 📱World class team behind the project / 🚨Good launch schedule /💲 Amazing marketing plans | https://www.reddit.com/r/CryptoMoonShots/comments/ry8br7/pyrrho_defi_unicrypt_presale_starts_today_doxxed/ |
| r/CryptoMoonShots | 2022-01-08 | 525 | 38 | 📱Pyrrho Defi – Just launched! 🔥/✅ Doxxed & KYC’d Team / 🌐Incredible utility usage / 📱World class team behind the project / 🚨Good launch schedule /💲 Amazing marketing plans / 💰 500 BNB presale filled | https://www.reddit.com/r/CryptoMoonShots/comments/rz3n7m/pyrrho_defi_just_launched_doxxed_kycd_team/ |
| r/CryptoMoonShots | 2021-07-15 | 479 | 1592 | PolygonFarm Finance💎Auto-Compound Staking💎 Reviewed already for Transparency 💎Very Low Marketcap | https://www.reddit.com/r/CryptoMoonShots/comments/oklvfi/polygonfarm_financeautocompound_staking_reviewed/ |
| r/CryptoMoonShots | 2022-01-29 | 477 | 80 | 🥷 Sensei Shib - $SENSEI / Trading NOW on SenseiSwap & PancakeSwap / Director Doxxed / Live Video AMA’s / Staking Ready - High Return APY/ Sensei LaunchPad Release in Q1/ Kyc & Audit done 🔒/ Bow down to defi’s New ecosystem 🥋/ | https://www.reddit.com/r/CryptoMoonShots/comments/sfivu1/sensei_shib_sensei_trading_now_on_senseiswap/ |
| r/CryptoMoonShots | 2022-01-24 | 456 | 44 | BeFiT DeFi- Presale on Unicrypt -Gorvernance Token - BFT - Low Marketcap - Audited- Team KYC verifified | https://www.reddit.com/r/CryptoMoonShots/comments/sbj60j/befit_defi_presale_on_unicrypt_gorvernance_token/ |
| r/CryptoMoonShots | 2022-01-24 | 432 | 39 | BeFiT DeFi- Presale on Unicrypt -Governance Token - BFT - Low Marketcap - Audited- Team KYC verified- Presale Tomorrow | https://www.reddit.com/r/CryptoMoonShots/comments/sbpl0m/befit_defi_presale_on_unicrypt_governance_token/ |
| r/CryptoMoonShots | 2025-03-29 | 421 | 8 | ​​$KULA Token - The Next Evolution of Investment Launches in Just 17 Days! 🚀 | https://www.reddit.com/r/CryptoMoonShots/comments/1jmrox5/kula_token_the_next_evolution_of_investment/ |
| r/CryptoMoonShots | 2025-03-31 | 419 | 13 | $KULA is Launching Soon. Only 15 Days Left Until the RWA Investment Game Evolves Forever 🎮 | https://www.reddit.com/r/CryptoMoonShots/comments/1jo802y/kula_is_launching_soon_only_15_days_left_until/ |
| r/CryptoMoonShots | 2025-01-30 | 413 | 13 | MANTRA – A Gem with Strong Fundamentals and Real Use Case | https://www.reddit.com/r/CryptoMoonShots/comments/1idmc9i/mantra_a_gem_with_strong_fundamentals_and_real/ |
| r/CryptoMoonShots | 2022-01-27 | 403 | 56 | BeFiT DeFi is here - Presale on Unicrypt -Governance Token - BFT - Low Marketcap - Audited- Team KYC verified- Presale Live 🔥 | https://www.reddit.com/r/CryptoMoonShots/comments/sdz7q2/befit_defi_is_here_presale_on_unicrypt_governance/ |
| r/CryptoMoonShots | 2025-04-13 | 368 | 22 | $KULA – Only 2 Days Left! The Future of RWA Investment Starts April 15 🚀 | https://www.reddit.com/r/CryptoMoonShots/comments/1jy87hy/kula_only_2_days_left_the_future_of_rwa/ |
| r/CryptoMoonShots | 2021-10-22 | 335 | 970 | 💳 $DKYC (Don’t KYC) / First Ever Anonymous Visa® for BSC / 5.5k+ Holders / CG + CMC / Audited / Fintech NFTs Coming / Solana Bridge Coming / Contactless DPay Coming / The Next Universal Payment Gateway | https://www.reddit.com/r/CryptoMoonShots/comments/qdstbp/dkyc_dont_kyc_first_ever_anonymous_visa_for_bsc/ |
| r/CryptoMoonShots | 2023-05-30 | 162 | 2 | Perks Protocol / DeFi re-DeFi-ned / Only Rewards: No tax, no fees, no bots / Audit, KYC / Presale Live | https://www.reddit.com/r/CryptoMoonShots/comments/13vrczx/perks_protocol_defi_redefined_only_rewards_no_tax/ |
| r/CryptoMoonShots | 2025-03-30 | 153 | 2 | WhiteRock: The Future of Finance is Here. | https://www.reddit.com/r/CryptoMoonShots/comments/1jnkwz7/whiterock_the_future_of_finance_is_here/ |
| r/CryptoMoonShots | 2024-03-01 | 72 | 18 | Folks, I wanna chat about somethin' that's been buzzin in my head lately - RWA (Real World Assets) and how the crypto sentiment has totally flipped after the BTC ETF approval. It's like overnight, crypto went from being a SCAM to full-blown mainstream madness. | https://www.reddit.com/r/CryptoMoonShots/comments/1b3wyut/folks_i_wanna_chat_about_somethin_thats_been/ |
| r/CryptoMoonShots | 2025-03-20 | 5 | 9 | MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will) | https://www.reddit.com/r/CryptoMoonShots/comments/1jfo14j/mantra_om_the_crypto_ponzi_nobody_wants_to_talk/ |
| r/CryptoMoonShots | 2025-03-14 | 3 | 3 | 🏠 Parcl (PRCL) – Transforming Real Estate with Blockchain | https://www.reddit.com/r/CryptoMoonShots/comments/1jazmzq/parcl_prcl_transforming_real_estate_with/ |
| r/CryptoMoonShots | 2024-06-10 | 2 | 2 | 4 RWA Gems: Bringing Real-World Assets to DeFi | https://www.reddit.com/r/CryptoMoonShots/comments/1dce0qq/4_rwa_gems_bringing_realworld_assets_to_defi/ |
| r/CryptoMoonShots | 2025-03-21 | 1 | 3 | Who is Really Winning in MANTRA ($OM)’s Game of Mirrors? | https://www.reddit.com/r/CryptoMoonShots/comments/1jgs3kc/who_is_really_winning_in_mantra_oms_game_of/ |
| r/CryptoNewsandTalk | 2026-07-09 | 1 | 1 | Why Banks Need to Tokenize Deposits? Who Benefits? | https://www.reddit.com/r/CryptoNewsandTalk/comments/1urpv0b/why_banks_need_to_tokenize_deposits_who_benefits/ |
| r/cryptonewsland | 2025-12-18 | 1 | 0 | Ondo and LayerZero Launch Bridge for Tokenized Stocks Across Ethereum and BNB Chain | https://www.reddit.com/r/cryptonewsland/comments/1ppnpj3/ondo_and_layerzero_launch_bridge_for_tokenized/ |
| r/cryptonewsland | 2024-09-04 | 1 | 0 | 3 Altcoins Drawing Investors in Droves: VeChain, Ondo, Polkadot | https://www.reddit.com/r/cryptonewsland/comments/1f90jdn/3_altcoins_drawing_investors_in_droves_vechain/ |
| r/cryptonewsland | 2026-02-17 | 1 | 0 | Wintermute Enters Tokenized Gold Market With Institutional OTC Trading for PAXG and XAUT | https://www.reddit.com/r/cryptonewsland/comments/1r73rai/wintermute_enters_tokenized_gold_market_with/ |
| r/cryptonewsland | 2026-01-06 | 1 | 0 | Parcl and Polymarket Launch Housing Price Prediction Markets Across Major U.S. Cities | https://www.reddit.com/r/cryptonewsland/comments/1q5iysp/parcl_and_polymarket_launch_housing_price/ |
| r/CryptoNightOwls | 2026-08-04 | 1 | 3 | Almost a million people started trading tokenized stock last month and I barely noticed | https://www.reddit.com/r/CryptoNightOwls/comments/1vf3qkq/almost_a_million_people_started_trading_tokenized/ |
| r/Cryptoons | 2025-06-09 | 1 | 0 | 📰 Latest News: To Reap Tokenization's Benefits, Accredited Investor Rules Should Be Revamped: Robinhood Crypto GM More on: https://decrypt.co/324074/tokenization-benefits-accredited-investor-rules-revamped-robinhood-crypto-gm | https://www.reddit.com/r/Cryptoons/comments/1l78x84/latest_news_to_reap_tokenizations_benefits/ |
| r/CryptoOpinion | 2025-12-16 | 1 | 0 | The Rise of Tokenized Treasuries: Why Everyone From BlackRock to Crypto Twitter Suddenly Cares | https://www.reddit.com/r/CryptoOpinion/comments/1poca1l/the_rise_of_tokenized_treasuries_why_everyone/ |
| r/CryptoOpinion | 2026-02-10 | 1 | 0 | The Tokenization Tipping Point: Why Real-World Assets Could Be the Heart of 2026’s Crypto Narrative | https://www.reddit.com/r/CryptoOpinion/comments/1r1bg76/the_tokenization_tipping_point_why_realworld/ |
| r/CryptoOpinion | 2025-11-04 | 1 | 0 | Real-World Assets Are Boring. And That’s Why They’ll Win | https://www.reddit.com/r/CryptoOpinion/comments/1oof84g/realworld_assets_are_boring_and_thats_why_theyll/ |
| r/cryptopaa | 2025-01-27 | 1 | 0 | Maple Finance launches Bitcoin-linked yield product | https://www.reddit.com/r/cryptopaa/comments/1ibkkwq/maple_finance_launches_bitcoinlinked_yield_product/ |
| r/cryptopaa | 2025-02-26 | 1 | 0 | Ondo Finance launches RWA campaign on NAVI Protocol to drive adoption of USDY | https://www.reddit.com/r/cryptopaa/comments/1iykw3g/ondo_finance_launches_rwa_campaign_on_navi/ |
| r/CryptoPeople | 2025-03-19 | 5 | 7 | When The Mass Sell-off of MANTRA Will Be Too Late: Crypto Market Risks in 2025 | https://www.reddit.com/r/CryptoPeople/comments/1jfahla/when_the_mass_selloff_of_mantra_will_be_too_late/ |
| r/CryptoPeople | 2025-04-15 | 1 | 0 | Comprehensive Analysis of Realio Network (RIO) | https://www.reddit.com/r/CryptoPeople/comments/1jzyke6/comprehensive_analysis_of_realio_network_rio/ |
| r/cryptoQandA | 2025-08-05 | 1 | 0 | Franklin Templeton’s Tokenized Money Market Fund Extends Reach to BounceBit | https://www.reddit.com/r/cryptoQandA/comments/1mifa7o/franklin_templetons_tokenized_money_market_fund/ |
| r/CryptoReality | 2026-03-22 | 44 | 16 | Another crypto scheme goes bust: Crypto-based real estate company RealT has stopped paying investors and owes millions of dollars in unpaid property taxes, water bills and blight tickets, possibly purshing more than 300 Detroit properties into tax foreclosure by the end of March. | https://www.reddit.com/r/CryptoReality/comments/1s0qwnh/another_crypto_scheme_goes_bust_cryptobased_real/ |
| r/CryptoReality | 2025-04-15 | 9 | 2 | Coffezilla interviewing the "CEO" of Mantra/OM, the recent $6B crypto fiasco crash (rug-pull) | https://www.reddit.com/r/CryptoReality/comments/1k017ue/coffezilla_interviewing_the_ceo_of_mantraom_the/ |
| r/CryptoSN | 2025-07-26 | 1 | 0 | Crypto: Realt accused of massive fraud on real estate in Detroit | https://www.reddit.com/r/CryptoSN/comments/1m9x5l6/crypto_realt_accused_of_massive_fraud_on_real/ |
| r/CryptoSN | 2025-07-09 | 1 | 0 | Openai's tokenized actions on Robinhood ignite the cryptocurrency debate | https://www.reddit.com/r/CryptoSN/comments/1lvhihn/openais_tokenized_actions_on_robinhood_ignite_the/ |
| r/CryptoTechnology | 2025-04-17 | 165 | 33 | RWA Might Be Crypto’s Sleeper Narrative, Who’s Actually Delivering? | https://www.reddit.com/r/CryptoTechnology/comments/1k17sce/rwa_might_be_cryptos_sleeper_narrative_whos/ |
| r/CryptoTechnology | 2021-06-07 | 136 | 60 | How to Classify Stablecoins in 2021 :) | https://www.reddit.com/r/CryptoTechnology/comments/nualre/how_to_classify_stablecoins_in_2021/ |
| r/CryptoTechnology | 2021-06-26 | 96 | 61 | Has the "ownership" conferred via NFTs ever been tested in court? If not, how useful are these ERC-721 and ERC-1155 tokens really, given the blockchain has no way of enforcing the ownership supposedly ascribed to a given wallet? | https://www.reddit.com/r/CryptoTechnology/comments/o820nr/has_the_ownership_conferred_via_nfts_ever_been/ |
| r/CryptoTechnology | 2021-06-24 | 91 | 16 | Coinbase Unveils Proprietary Smart Contracts Vulnerability Checker | https://www.reddit.com/r/CryptoTechnology/comments/o79jsn/coinbase_unveils_proprietary_smart_contracts/ |
| r/CryptoTechnology | 2022-04-20 | 74 | 36 | I see AML and KYC get thrown around here a lot, but they are not ambiguous. Here's a great article explaining the similarities/differences | https://www.reddit.com/r/CryptoTechnology/comments/u86obb/i_see_aml_and_kyc_get_thrown_around_here_a_lot/ |
| r/CryptoTechnology | 2021-06-22 | 73 | 19 | What Is A Wrapped Token? | https://www.reddit.com/r/CryptoTechnology/comments/o5oq6h/what_is_a_wrapped_token/ |
| r/CryptoTechnology | 2023-04-28 | 71 | 17 | SDK Tools for Devs: A Game-Changer for Privacy & Security in Web3 | https://www.reddit.com/r/CryptoTechnology/comments/131ytiq/sdk_tools_for_devs_a_gamechanger_for_privacy/ |
| r/CryptoTechnology | 2022-09-08 | 38 | 29 | Crypto Mixers: What Are They & How Do They Work? | https://www.reddit.com/r/CryptoTechnology/comments/x8zkuk/crypto_mixers_what_are_they_how_do_they_work/ |
| r/CryptoTechnology | 2020-03-11 | 25 | 6 | How blockchain could help combat deepfakes | https://www.reddit.com/r/CryptoTechnology/comments/fgzwo8/how_blockchain_could_help_combat_deepfakes/ |
| r/CryptoTechnology | 2020-01-17 | 23 | 30 | [Help] How to promote crypto games not based on those famous chains | https://www.reddit.com/r/CryptoTechnology/comments/epxa19/help_how_to_promote_crypto_games_not_based_on/ |
| r/CryptoTechnology | 2018-04-30 | 19 | 19 | How would one create a fiat gateway theoretically? | https://www.reddit.com/r/CryptoTechnology/comments/8g2jh0/how_would_one_create_a_fiat_gateway_theoretically/ |
| r/CryptoTechnology | 2026-07-06 | 18 | 15 | Are no KYC crypto cards resold cards? | https://www.reddit.com/r/CryptoTechnology/comments/1upbw7a/are_no_kyc_crypto_cards_resold_cards/ |
| r/CryptoTechnology | 2019-08-08 | 18 | 12 | Binance KYC issues, KYC Silo Idea | https://www.reddit.com/r/CryptoTechnology/comments/cnrpmb/binance_kyc_issues_kyc_silo_idea/ |
| r/CryptoTechnology | 2024-08-26 | 14 | 29 | Crypto narritive and technology | https://www.reddit.com/r/CryptoTechnology/comments/1f1jh4u/crypto_narritive_and_technology/ |
| r/CryptoTechnology | 2026-05-08 | 8 | 1 | The five-layer stack behind "invisible" stablecoin funding in consumer apps | https://www.reddit.com/r/CryptoTechnology/comments/1t73rhp/the_fivelayer_stack_behind_invisible_stablecoin/ |
| r/CryptoTechnology | 2026-04-04 | 8 | 11 | Why is it still so hard to implement a simple crypto payment flow? | https://www.reddit.com/r/CryptoTechnology/comments/1sc0vg6/why_is_it_still_so_hard_to_implement_a_simple/ |
| r/CryptoTechnology | 2025-10-22 | 8 | 7 | Building a privacy-friendly subscription system for Web3 users (no KYC, no emails) — looking for alternatives to Stripe | https://www.reddit.com/r/CryptoTechnology/comments/1odcnpb/building_a_privacyfriendly_subscription_system/ |
| r/CryptoTechnology | 2025-10-13 | 7 | 22 | Is full decentralization a myth — or just a phase before structured regulation returns? | https://www.reddit.com/r/CryptoTechnology/comments/1o5gnhj/is_full_decentralization_a_myth_or_just_a_phase/ |
| r/CryptoTechnology | 2024-01-06 | 6 | 12 | CEX vs DEX | https://www.reddit.com/r/CryptoTechnology/comments/18zs029/cex_vs_dex/ |
| r/CryptoTechnology | 2026-04-21 | 6 | 4 | Update on ZKCG: I ran Centrifuge, Maple, Ondo, and Securitize flows through a ZK enforcement layer. Here's what the proof output looks like on each one. | https://www.reddit.com/r/CryptoTechnology/comments/1ss04rv/update_on_zkcg_i_ran_centrifuge_maple_ondo_and/ |
| r/CryptoTechnology | 2026-03-06 | 6 | 7 | Can I use crypto to receive payments without the sender needing to use crypto? | https://www.reddit.com/r/CryptoTechnology/comments/1rmj28p/can_i_use_crypto_to_receive_payments_without_the/ |
| r/CryptoTechnology | 2025-12-27 | 5 | 3 | Using GPT-4 for RWA Whitepaper Forensics: A Case Study on 100 Projects. | https://www.reddit.com/r/CryptoTechnology/comments/1pwp8en/using_gpt4_for_rwa_whitepaper_forensics_a_case/ |
| r/CryptoTechnology | 2026-03-14 | 4 | 2 | Replacing Trusted Compliance APIs with Zero-Knowledge Verified APIs | https://www.reddit.com/r/CryptoTechnology/comments/1rt4ipa/replacing_trusted_compliance_apis_with/ |
| r/CryptoTechnology | 2026-05-15 | 4 | 4 | The correspondent banking model has 6 toll booths between sender and receiver. How stablecoin rails change the architecture. | https://www.reddit.com/r/CryptoTechnology/comments/1tdpwuw/the_correspondent_banking_model_has_6_toll_booths/ |
| r/CryptoTechnology | 2026-07-13 | 4 | 3 | Mexc scam | https://www.reddit.com/r/CryptoTechnology/comments/1uv5jkl/mexc_scam/ |
| r/CryptoTechnology | 2021-10-01 | 4 | 39 | Which Service is Better for Launching Cryptocurrency Exchange with Regulatory Compliance: Prime Trust or Zero Hash? | https://www.reddit.com/r/CryptoTechnology/comments/pzfz0j/which_service_is_better_for_launching/ |
| r/CryptoTechnology | 2026-07-21 | 4 | 9 | What makes an RWA platform technically trustworthy? | https://www.reddit.com/r/CryptoTechnology/comments/1v2lykm/what_makes_an_rwa_platform_technically_trustworthy/ |
| r/CryptoTechnology | 2025-10-02 | 3 | 3 | The Great Web3 Infrastructure Shift: Why Specialized AI & DID Compliance are the New L1 Moats. | https://www.reddit.com/r/CryptoTechnology/comments/1nwadr7/the_great_web3_infrastructure_shift_why/ |
| r/CryptoTechnology | 2026-06-12 | 3 | 7 | Built a threat model for a new PoW blockchain- be brutal | https://www.reddit.com/r/CryptoTechnology/comments/1u3owvp/built_a_threat_model_for_a_new_pow_blockchain_be/ |
| r/CryptoTechnology | 2026-02-18 | 3 | 9 | Regulated RWAs??? | https://www.reddit.com/r/CryptoTechnology/comments/1r7wfg5/regulated_rwas/ |
| r/CryptoTechnology | 2025-10-16 | 3 | 2 | What’s the biggest technical challenge in RWA tokenization right now? | https://www.reddit.com/r/CryptoTechnology/comments/1o86a0n/whats_the_biggest_technical_challenge_in_rwa/ |
| r/CryptoTechnology | 2026-04-30 | 2 | 0 | Four engineering choices that determine whether a stablecoin integration feels like one app or two | https://www.reddit.com/r/CryptoTechnology/comments/1szwork/four_engineering_choices_that_determine_whether_a/ |
| r/cryptottphub | 2026-05-08 | 2 | 0 | 🚨 ONDO Teams Up With Major Finance Giants | https://www.reddit.com/r/cryptottphub/comments/1t73da5/ondo_teams_up_with_major_finance_giants/ |
| r/cryptovideos | 2018-05-05 | 1 | 0 | Cryptocurrency Market - Crypto Investing #99 - What Is A Security Token, Polymath, BFT, TZero, & Ravencoin? - By Tai Zen | https://www.reddit.com/r/cryptovideos/comments/8h5ulb/cryptocurrency_market_crypto_investing_99_what_is/ |
| r/DACXI | 2023-12-14 | 1 | 0 | The Trillion Dollar Crypto Opportunity: Real World Asset Tokenization | https://www.reddit.com/r/DACXI/comments/18i99nv/the_trillion_dollar_crypto_opportunity_real_world/ |
| r/DailyLedger | 2025-04-21 | 1 | 0 | What is the 24-hour downfall of the OM token by Mantra? | https://www.reddit.com/r/DailyLedger/comments/1k4k269/what_is_the_24hour_downfall_of_the_om_token_by/ |
| r/DecentralizedFinance | 2024-09-24 | 54 | 1 | What is the Monad Blockchain? The Next Step in L1 Optimization | https://www.reddit.com/r/DecentralizedFinance/comments/1foq908/what_is_the_monad_blockchain_the_next_step_in_l1/ |
| r/DeepRockGalactic | 2022-11-30 | 77 | 7 | Local Engineer defies physics to create "Least OSHA compliant pipeline ever". | https://www.reddit.com/r/DeepRockGalactic/comments/z97f4h/local_engineer_defies_physics_to_create_least/ |
| r/defi | 2026-02-10 | 264 | 197 | Suggest some non-kyc crypto cards | https://www.reddit.com/r/defi/comments/1r0trf2/suggest_some_nonkyc_crypto_cards/ |
| r/defi | 2021-03-09 | 253 | 66 | Brief introduction to some of the top DeFi protocols | https://www.reddit.com/r/defi/comments/m0v30z/brief_introduction_to_some_of_the_top_defi/ |
| r/defi | 2022-05-23 | 189 | 125 | Why does no one seem to care about tokenized stocks, despite all of their benefits? | https://www.reddit.com/r/defi/comments/uvwtbr/why_does_no_one_seem_to_care_about_tokenized/ |
| r/defi | 2021-05-23 | 158 | 69 | Bridge stablecoins to Polygon/Matic while avoiding ETH-fees by going via BSC-network | https://www.reddit.com/r/defi/comments/nj49pi/bridge_stablecoins_to_polygonmatic_while_avoiding/ |
| r/defi | 2022-02-17 | 128 | 196 | Borrowing from crypto to buy a house | https://www.reddit.com/r/defi/comments/suqmos/borrowing_from_crypto_to_buy_a_house/ |
| r/defi | 2021-06-12 | 116 | 23 | Ethereum's EIP-1559 Goes Live Next Month, Here's a Quick Run Down | https://www.reddit.com/r/defi/comments/nxwd6z/ethereums_eip1559_goes_live_next_month_heres_a/ |
| r/defi | 2021-12-08 | 100 | 21 | Mirror Protocol - Updated Complete Guide (Trading And Farming Stocks On The Blockchain) | https://www.reddit.com/r/defi/comments/rbqzqp/mirror_protocol_updated_complete_guide_trading/ |
| r/defi | 2021-11-12 | 90 | 32 | A quick primer on how ERC20 token works, and how approving contracts to spend from your wallet works. | https://www.reddit.com/r/defi/comments/qsleoi/a_quick_primer_on_how_erc20_token_works_and_how/ |
| r/defi | 2025-09-07 | 80 | 59 | What are the best DeFi projects/platforms in 2025—and why do you trust them? | https://www.reddit.com/r/defi/comments/1nb0lon/what_are_the_best_defi_projectsplatforms_in/ |
| r/defi | 2025-01-05 | 77 | 127 | How the f*** is DeFi yield supposed to become mainstream?  All of this stuff looks impossible to the average person. | https://www.reddit.com/r/defi/comments/1huj9ny/how_the_f_is_defi_yield_supposed_to_become/ |
| r/defi | 2024-03-07 | 72 | 10 | New to Memecoins Trading  | https://www.reddit.com/r/defi/comments/1b8nzty/new_to_memecoins_trading/ |
| r/defi | 2021-12-29 | 63 | 17 | Aave's Newest Market: Real World Assets | https://www.reddit.com/r/defi/comments/rqvywo/aaves_newest_market_real_world_assets/ |
| r/defi | 2022-04-26 | 56 | 68 | Gains Network: KYC Decentralized Leverage Trading | https://www.reddit.com/r/defi/comments/ucecys/gains_network_kyc_decentralized_leverage_trading/ |
| r/defi | 2025-07-15 | 54 | 12 | What countries are setting legal regulatory guidelines for tokenized assets? | https://www.reddit.com/r/defi/comments/1m0sshh/what_countries_are_setting_legal_regulatory/ |
| r/defi | 2025-12-11 | 52 | 25 | Where to actually buy Monero (without KYC)? | https://www.reddit.com/r/defi/comments/1pk3pvx/where_to_actually_buy_monero_without_kyc/ |
| r/defi | 2022-03-31 | 51 | 21 | Institutional access to DeFi is on the roadmap. Cheqd has joined the CeDeFi Alliance, an organization that’s aiming to bring greater regulation and transparency to DeFi. DeFi urgently needs a way to ensure it can stay compliant with government regulations to attract institutional organizations. | https://www.reddit.com/r/defi/comments/tso4k6/institutional_access_to_defi_is_on_the_roadmap/ |
| r/defi | 2025-06-03 | 46 | 60 | Everyone’s dropping new “crypto cards” lately, but they’re just regular cards with extra steps | https://www.reddit.com/r/defi/comments/1l2d175/everyones_dropping_new_crypto_cards_lately_but/ |
| r/defi | 2023-04-29 | 45 | 31 | What would happen to Defi if the US government requires KYC? | https://www.reddit.com/r/defi/comments/1335r43/what_would_happen_to_defi_if_the_us_government/ |
| r/defi | 2026-02-22 | 43 | 2 | Sphinx is building commodity derivatives right (finally) | https://www.reddit.com/r/defi/comments/1rbupt4/sphinx_is_building_commodity_derivatives_right/ |
| r/defi | 2025-07-03 | 42 | 62 | Is anyone here actually investing in tokenized real estate yet? | https://www.reddit.com/r/defi/comments/1lqgx83/is_anyone_here_actually_investing_in_tokenized/ |
| r/defi | 2025-11-05 | 41 | 38 | DeFi has changed a lot over the last week; Here are 10 massive developments you might've missed: | https://www.reddit.com/r/defi/comments/1op7ky6/defi_has_changed_a_lot_over_the_last_week_here/ |
| r/defi | 2026-01-25 | 38 | 13 | What if you could trade Bitcoin-backed commodity contracts without KYC or custodians? | https://www.reddit.com/r/defi/comments/1qmdcfq/what_if_you_could_trade_bitcoinbacked_commodity/ |
| r/defi | 2026-02-19 | 35 | 87 | Best/safest decentralized exchange to swap crypto | https://www.reddit.com/r/defi/comments/1r90nnr/bestsafest_decentralized_exchange_to_swap_crypto/ |
| r/defi | 2025-05-29 | 34 | 23 | What Does “Permissionless Access” Even Mean in DeFi's KYC World? | https://www.reddit.com/r/defi/comments/1kyc8h8/what_does_permissionless_access_even_mean_in/ |
| r/defi | 2025-07-15 | 34 | 20 | Everyone’s busy tokenizing treasuries and real estate. But what if the most valuable RWA is… data? | https://www.reddit.com/r/defi/comments/1m0j9e0/everyones_busy_tokenizing_treasuries_and_real/ |
| r/defi | 2026-02-17 | 32 | 4 | Dreamcash SEASON1 (free, passive airdrop farm) | https://www.reddit.com/r/defi/comments/1r7d6h4/dreamcash_season1_free_passive_airdrop_farm/ |
| r/defi | 2023-01-02 | 31 | 6 | Gains.Trade: A KYC Free Leverage Dex now on Arbitrum | https://www.reddit.com/r/defi/comments/101nqmr/gainstrade_a_kyc_free_leverage_dex_now_on_arbitrum/ |
| r/defi | 2025-07-22 | 30 | 10 | Blocksquare surpasses $200m in tokenized real estate amid RWA surge | https://www.reddit.com/r/defi/comments/1m6ag5z/blocksquare_surpasses_200m_in_tokenized_real/ |
| r/defi | 2025-05-30 | 30 | 10 | MultiBank, MAG and Mavryk ink world’s largest $3B RWA tokenization deal | https://www.reddit.com/r/defi/comments/1kz2nwx/multibank_mag_and_mavryk_ink_worlds_largest_3b/ |
| r/defi | 2025-05-06 | 29 | 8 | $3 billion of MAG’s luxury real estate will be tokenized on MultiBank’s RWA Marketplace | https://www.reddit.com/r/defi/comments/1kg7gku/3_billion_of_mags_luxury_real_estate_will_be/ |
| r/defi | 2024-12-16 | 26 | 8 | INX Expands Accessibility to the RWA Trading Market | https://www.reddit.com/r/defi/comments/1hflt0i/inx_expands_accessibility_to_the_rwa_trading/ |
| r/defi | 2026-04-06 | 25 | 43 | How do you swap between major coins privately these days? | https://www.reddit.com/r/defi/comments/1sdxrr1/how_do_you_swap_between_major_coins_privately/ |
| r/defi | 2024-06-14 | 25 | 9 | Blocksquare Reaches $100M In Tokenized RWA And Launches New DeFi Platform | https://www.reddit.com/r/defi/comments/1dfv5ba/blocksquare_reaches_100m_in_tokenized_rwa_and/ |
| r/defi | 2024-10-28 | 24 | 5 | Blocksquare Partners with Polytrade to Enhance RWA Adoption | https://www.reddit.com/r/defi/comments/1ge4p5o/blocksquare_partners_with_polytrade_to_enhance/ |
| r/defi | 2022-11-20 | 23 | 5 | DeFi Hub; all inclusive, multimedia resource to help you navigate the DeFi ecosystem. Every resource and tool provided is free to use, requires 0 KYC and is publicly available. | https://www.reddit.com/r/defi/comments/z086st/defi_hub_all_inclusive_multimedia_resource_to/ |
| r/defi | 2025-08-07 | 23 | 17 | The entire RWA market is about to 10x with Avalanche's pipeline | https://www.reddit.com/r/defi/comments/1mk7ila/the_entire_rwa_market_is_about_to_10x_with/ |
| r/defi | 2026-02-12 | 22 | 11 | Where to swap into XMR/Monero privately? | https://www.reddit.com/r/defi/comments/1r2ul57/where_to_swap_into_xmrmonero_privately/ |
| r/defi | 2026-04-19 | 22 | 22 | How are you actually buying tokenized stocks onchain (no KYC)? | https://www.reddit.com/r/defi/comments/1sq7aae/how_are_you_actually_buying_tokenized_stocks/ |
| r/defi | 2026-07-02 | 21 | 33 | No KYC crypto cards sound good until something goes wrong | https://www.reddit.com/r/defi/comments/1ulrljk/no_kyc_crypto_cards_sound_good_until_something/ |
| r/defi | 2025-07-07 | 21 | 51 | Why does it feel like crypto is striving away from Non-KYC | https://www.reddit.com/r/defi/comments/1ltyt1x/why_does_it_feel_like_crypto_is_striving_away/ |
| r/defi | 2025-02-10 | 21 | 15 | Tokenization Bringing Wallstreet to DeFi | https://www.reddit.com/r/defi/comments/1imiovm/tokenization_bringing_wallstreet_to_defi/ |
| r/defi | 2022-08-29 | 20 | 38 | Whats the best dex for leverage trading? | https://www.reddit.com/r/defi/comments/x10648/whats_the_best_dex_for_leverage_trading/ |
| r/defi | 2025-05-19 | 20 | 27 | Does anyone else feel like repeating KYC is just broken? | https://www.reddit.com/r/defi/comments/1kqgutx/does_anyone_else_feel_like_repeating_kyc_is_just/ |
| r/defi | 2025-07-25 | 20 | 32 | How do we make money from RWA? | https://www.reddit.com/r/defi/comments/1m8l7ld/how_do_we_make_money_from_rwa/ |
| r/defi | 2025-06-16 | 20 | 9 | A look at how tokenized data from wearables could function as a RWA in the Web3 economy | https://www.reddit.com/r/defi/comments/1lctwmb/a_look_at_how_tokenized_data_from_wearables_could/ |
| r/defi | 2026-05-15 | 19 | 35 | Cashout Monero without KYC | https://www.reddit.com/r/defi/comments/1tds6oh/cashout_monero_without_kyc/ |
| r/defi | 2021-06-10 | 19 | 57 | No AML and KYC in defi | https://www.reddit.com/r/defi/comments/nwv6e5/no_aml_and_kyc_in_defi/ |
| r/defi | 2025-02-17 | 19 | 42 | High-Yield DeFi Isn’t Dead—It’s Just Moving to RWAs | https://www.reddit.com/r/defi/comments/1irklu8/highyield_defi_isnt_deadits_just_moving_to_rwas/ |
| r/defi | 2026-02-08 | 18 | 28 | How do you guys bridge? | https://www.reddit.com/r/defi/comments/1qzbjq8/how_do_you_guys_bridge/ |
| r/defi | 2020-10-13 | 18 | 4 | Change My Mind about KYC/AML | https://www.reddit.com/r/defi/comments/ja3gnd/change_my_mind_about_kycaml/ |
| r/defi | 2025-07-13 | 18 | 17 | The Future Of RWA Market | https://www.reddit.com/r/defi/comments/1lyyn3i/the_future_of_rwa_market/ |
| r/defi | 2026-04-02 | 17 | 30 | Best yield trading platform 2026 and why? | https://www.reddit.com/r/defi/comments/1sa8qvl/best_yield_trading_platform_2026_and_why/ |
| r/defi | 2024-11-01 | 17 | 14 | Tokenizing the Physical World | https://www.reddit.com/r/defi/comments/1gh3b13/tokenizing_the_physical_world/ |
| r/defi | 2026-04-20 | 17 | 24 | Best Principal Token (PT) Stablecoin Yields (2026-04-20) | https://www.reddit.com/r/defi/comments/1sqwjdk/best_principal_token_pt_stablecoin_yields_20260420/ |
| r/defi | 2022-11-01 | 15 | 13 | Are there risks for DeFi and its integration into our traditional financial structure? | https://www.reddit.com/r/defi/comments/yjdpth/are_there_risks_for_defi_and_its_integration_into/ |
| r/defi | 2026-03-03 | 14 | 110 | Anyone knows any good non-custodial crypto cards ? | https://www.reddit.com/r/defi/comments/1rjxado/anyone_knows_any_good_noncustodial_crypto_cards/ |
| r/defi | 2023-01-05 | 14 | 8 | Why 2023 Might Be a Big Year for Real World Asset (RWA) Tokenization | https://www.reddit.com/r/defi/comments/103xxo2/why_2023_might_be_a_big_year_for_real_world_asset/ |
| r/defi | 2026-05-21 | 14 | 17 | Only 10% of tokenized RWAs are actively used as DeFi collateral - new report breaks down why the other 90% is idle | https://www.reddit.com/r/defi/comments/1tk1g41/only_10_of_tokenized_rwas_are_actively_used_as/ |
| r/defi | 2025-10-14 | 13 | 35 | Is it over for cex? | https://www.reddit.com/r/defi/comments/1o63w0f/is_it_over_for_cex/ |
| r/defi | 2025-12-30 | 13 | 27 | RWA "Liquidity" is mostly a lie. I wrote a script to prove it. | https://www.reddit.com/r/defi/comments/1pzi26v/rwa_liquidity_is_mostly_a_lie_i_wrote_a_script_to/ |
| r/defi | 2025-06-13 | 13 | 31 | Is the RWA narrative legit, or just the next hype cycle? | https://www.reddit.com/r/defi/comments/1la2qvl/is_the_rwa_narrative_legit_or_just_the_next_hype/ |
| r/defi | 2022-03-26 | 12 | 140 | Where can I get real world returns on my crypto? | https://www.reddit.com/r/defi/comments/tougzb/where_can_i_get_real_world_returns_on_my_crypto/ |
| r/defi | 2023-07-19 | 12 | 30 | A real-world asset strategy is necessary for DeFi to grow | https://www.reddit.com/r/defi/comments/153twc9/a_realworld_asset_strategy_is_necessary_for_defi/ |
| r/defi | 2026-05-25 | 12 | 12 | Mortgages in DeFi — HELOC-backed Real World Asset (RWA) pools the next trend? | https://www.reddit.com/r/defi/comments/1tmx6ry/mortgages_in_defi_helocbacked_real_world_asset/ |
| r/defi | 2025-10-10 | 12 | 23 | Who Actually Makes Money From RWA Tokenization | https://www.reddit.com/r/defi/comments/1o2xx8z/who_actually_makes_money_from_rwa_tokenization/ |
| r/defi | 2026-05-02 | 11 | 13 | I moved a chunk of my defi yield stack into tokenized treasuries last month | https://www.reddit.com/r/defi/comments/1t1y2ai/i_moved_a_chunk_of_my_defi_yield_stack_into/ |
| r/defi | 2025-12-10 | 10 | 12 | It's been a big week for DeFi ; Here are 10 massive changes you might've missed: | https://www.reddit.com/r/defi/comments/1pj9lp2/its_been_a_big_week_for_defi_here_are_10_massive/ |
| r/defi | 2025-12-17 | 10 | 5 | It's been a big week for DeFi ; Here are 10 massive releases you might've missed: | https://www.reddit.com/r/defi/comments/1pp1gw0/its_been_a_big_week_for_defi_here_are_10_massive/ |
| r/defi | 2026-05-23 | 10 | 25 | Today in DeFi, stablecoins, perps, tokenized stocks, and yield are starting to merge | https://www.reddit.com/r/defi/comments/1tl537t/today_in_defi_stablecoins_perps_tokenized_stocks/ |
| r/defi | 2026-01-05 | 10 | 28 | The "Oracle Problem" for RWA is currently unsolved. Most protocols are just Multisigs with a PDF. | https://www.reddit.com/r/defi/comments/1q4pptw/the_oracle_problem_for_rwa_is_currently_unsolved/ |
| r/defi | 2025-12-10 | 10 | 25 | How do people even begin exploring Real World Asset (RWA) projects? | https://www.reddit.com/r/defi/comments/1pj2q3i/how_do_people_even_begin_exploring_real_world/ |
| r/defi | 2024-04-12 | 9 | 48 | Why has RWA tokenisation not become huge yet? | https://www.reddit.com/r/defi/comments/1c2cbku/why_has_rwa_tokenisation_not_become_huge_yet/ |
| r/defi | 2026-01-12 | 8 | 4 | State of the art of Crypto Stocks (RWA) in 2026 | https://www.reddit.com/r/defi/comments/1qauzd0/state_of_the_art_of_crypto_stocks_rwa_in_2026/ |
| r/defi | 2026-03-03 | 7 | 10 | RWA seems all the range currently. Where are the best RWA yields and rates in DeFi? | https://www.reddit.com/r/defi/comments/1rjl4a6/rwa_seems_all_the_range_currently_where_are_the/ |
| r/defi | 2025-09-06 | 6 | 2 | Feedback needed: Building a MiCAR-compliant euro stablecoin for institutional DeFi | https://www.reddit.com/r/defi/comments/1nabztw/feedback_needed_building_a_micarcompliant_euro/ |
| r/defi | 2026-07-27 | 5 | 12 | Ondo just posted $57.7M/year in real fees. ONDO holders get $0 of it. | https://www.reddit.com/r/defi/comments/1v81kfl/ondo_just_posted_577myear_in_real_fees_ondo/ |
| r/defi | 2026-06-09 | 5 | 57 | How to invest in tokenized US Treasuries in DeFi | https://www.reddit.com/r/defi/comments/1u0sv5f/how_to_invest_in_tokenized_us_treasuries_in_defi/ |
| r/defi | 2025-10-30 | 3 | 11 | Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low Liquidity – Advice Needed (From Italy) | https://www.reddit.com/r/defi/comments/1ok9226/where_can_i_buy_xstocks_tokenized_stocks_on/ |
| r/defi | 2026-06-22 | 3 | 24 | Building a real estate tokenization platform - what would actually make you use it ? | https://www.reddit.com/r/defi/comments/1ucsu6r/building_a_real_estate_tokenization_platform_what/ |
| r/defi | 2023-06-19 | 2 | 4 | Real-World Assets and DeFi: Revolutionizing the Financial Landscape | https://www.reddit.com/r/defi/comments/14du33z/realworld_assets_and_defi_revolutionizing_the/ |
| r/defi | 2026-03-15 | 2 | 5 | I spent years in crypto compliance and built a library of 12 practitioner-made documentation tools for VASPs and CASPs — AML/KYC, MiCA, Travel Rule, DORA, SOC 2, sanctions, board reporting and more. Full list + links in comments. | https://www.reddit.com/r/defi/comments/1ruhcj5/i_spent_years_in_crypto_compliance_and_built_a/ |
| r/defi | 2026-06-16 | 2 | 18 | Genuine question: who's actually buying tokenized stocks vs just talking about them? What do you use, or what's putting you off? | https://www.reddit.com/r/defi/comments/1u7cri2/genuine_question_whos_actually_buying_tokenized/ |
| r/defi | 2022-10-25 | 1 | 15 | Decentralised bond trading and DeFi market-making platform, D/Bond, and Brazilian fintech company, a55, have issued the first regulatory-compliant on-chain asset package worth $50 million. | https://www.reddit.com/r/defi/comments/yddjja/decentralised_bond_trading_and_defi_marketmaking/ |
| r/defi | 2025-11-17 | 0 | 4 | RWA discussion: would any DeFi user care about tokenized profit-share on Milan offices (5–12% target)? | https://www.reddit.com/r/defi/comments/1ozsbaw/rwa_discussion_would_any_defi_user_care_about/ |
| r/Defimarket | 2022-12-16 | 1 | 0 | DeFi protocol Goldfinch aims to sever crypto&#x27;s reliance on crypto | https://www.reddit.com/r/Defimarket/comments/znbior/defi_protocol_goldfinch_aims_to_sever_cryptox27s/ |
| r/defiresearch | 2026-07-31 | 1 | 0 | Uniswap v4 is now roughly half of Uniswap's DEX volume, which is what makes Permissioned Pools worth reading closely | https://www.reddit.com/r/defiresearch/comments/1vbsi9e/uniswap_v4_is_now_roughly_half_of_uniswaps_dex/ |
| r/DeFiTeller | 2022-01-06 | 2 | 0 | Aave Launched Its Regulation-Friendly Product for Institutions | https://www.reddit.com/r/DeFiTeller/comments/rxbdcm/aave_launched_its_regulationfriendly_product_for/ |
| r/degencryptojobs | 2025-02-12 | 1 | 0 | Senior Product Manager, Ondo Chain at Ondofinance | https://www.reddit.com/r/degencryptojobs/comments/1iny1s9/senior_product_manager_ondo_chain_at_ondofinance/ |
| r/degencryptojobs | 2025-02-12 | 1 | 0 | Senior Infrastructure Engineer, Ondo Chain at Ondofinance | https://www.reddit.com/r/degencryptojobs/comments/1iny1rl/senior_infrastructure_engineer_ondo_chain_at/ |
| r/degencryptojobs | 2025-02-12 | 1 | 0 | Senior Developer Relations Lead, Ondo Chain at Ondofinance | https://www.reddit.com/r/degencryptojobs/comments/1iny1r0/senior_developer_relations_lead_ondo_chain_at/ |
| r/degencryptojobs | 2025-02-12 | 1 | 0 | Lead Protocol Engineer, Ondo Chain at Ondofinance | https://www.reddit.com/r/degencryptojobs/comments/1iny1qc/lead_protocol_engineer_ondo_chain_at_ondofinance/ |
| r/DesiFounder | 2026-04-02 | 1 | 0 | Razorpay has launched a biometric "Passkey" authentication system in India, in partnership with Mastercard and Visa to replace OTP | https://www.reddit.com/r/DesiFounder/comments/1sa7u7f/razorpay_has_launched_a_biometric_passkey/ |
| r/desiMalluThundLokam | 2026-08-03 | 87 | 35 | 🍋🍋Fans ondo | https://www.reddit.com/r/desiMalluThundLokam/comments/1ve2qsm/fans_ondo/ |
| r/desiMalluThundLokam | 2026-07-22 | 8 | 29 | Ever got caught or intentionally flash chyth ondo arelum?? Or arelum ningandde hard cock kand nokit ondo angot ennal dm chyy or comment | https://www.reddit.com/r/desiMalluThundLokam/comments/1v3ecyk/ever_got_caught_or_intentionally_flash_chyth_ondo/ |
| r/DeSynLab | 2025-09-10 | 1 | 0 | Thanks for having us on board plume network  🙌 Let’s keep building the RWA future together! | https://www.reddit.com/r/DeSynLab/comments/1nd8anm/thanks_for_having_us_on_board_plume_network_lets/ |
| r/DeSynLab | 2025-08-29 | 1 | 0 | 🚀 Always building! Thanks plume network team for spotlighting our BTCFi journey together. | https://www.reddit.com/r/DeSynLab/comments/1n33jr2/always_building_thanks_plume_network_team_for/ |
| r/Detroit | 2026-03-17 | 164 | 34 | Two Literal Crypto Bros Built a Real Estate Empire. Then the Homes Started to Fall Apart | https://www.reddit.com/r/Detroit/comments/1rw92en/two_literal_crypto_bros_built_a_real_estate/ |
| r/Detroit | 2026-05-03 | 32 | 0 | Detroit crypto landlord RealT cedes portfolio control to third party | https://www.reddit.com/r/Detroit/comments/1t2ktl4/detroit_crypto_landlord_realt_cedes_portfolio/ |
| r/Detroit | 2026-07-31 | 19 | 2 | The $140M Real Estate Company That Trapped Thousands of Investors / WSJ | https://www.reddit.com/r/Detroit/comments/1vbunwh/the_140m_real_estate_company_that_trapped/ |
| r/DFDVinvestors | 2025-06-23 | 6 | 0 | Tokenized Shares of Solana Treasury Company Defi Dev Coming to Kraken | https://www.reddit.com/r/DFDVinvestors/comments/1lio5ac/tokenized_shares_of_solana_treasury_company_defi/ |
| r/DigitalAssets | 2026-08-03 | 1 | 0 | Uniswap now lets tokenized funds trade on a DEX with compliance built in. Does that solve the liquidity problem, or just hide it? | https://www.reddit.com/r/DigitalAssets/comments/1vehivg/uniswap_now_lets_tokenized_funds_trade_on_a_dex/ |
| r/digitalsecurities1 | 2021-07-03 | 23 | 8 | Polymath Network Review: Why this project is a winner in the Digital Securities Space | https://www.reddit.com/r/digitalsecurities1/comments/ocwwwp/polymath_network_review_why_this_project_is_a/ |
| r/digitalsecurities1 | 2021-07-10 | 21 | 8 | Why Digital Securities will be the next bullrun in the crypto space? | https://www.reddit.com/r/digitalsecurities1/comments/ohfspo/why_digital_securities_will_be_the_next_bullrun/ |
| r/digitalsecurities1 | 2021-08-03 | 3 | 6 | Buying the STO market | https://www.reddit.com/r/digitalsecurities1/comments/ox6s04/buying_the_sto_market/ |
| r/DLNewsOfficial | 2023-08-12 | 1 | 0 | Crypto lender Goldfinch faces bumpy road after motorbike company defaults on $5m loan | https://www.reddit.com/r/DLNewsOfficial/comments/15p5u33/crypto_lender_goldfinch_faces_bumpy_road_after/ |
| r/DLNewsOfficial | 2023-08-21 | 1 | 0 | Maple Finance returns to Solana after weathering $36m loan default linked to FTX blowup | https://www.reddit.com/r/DLNewsOfficial/comments/15x6ivy/maple_finance_returns_to_solana_after_weathering/ |
| r/dubairealestate | 2026-07-09 | 1 | 5 | Property Crowdfunding / Fractional Real Estate / Tokenization users? | https://www.reddit.com/r/dubairealestate/comments/1uro2tr/property_crowdfunding_fractional_real_estate/ |
| r/EarnExtraIncome | 2025-06-22 | 2 | 1 | Lofty AI give $50 get $50 | https://www.reddit.com/r/EarnExtraIncome/comments/1lhequ7/lofty_ai_give_50_get_50/ |
| r/EarningOnline | 2024-04-16 | 1 | 3 | Real estate Investing ON-CHAIN!!! | https://www.reddit.com/r/EarningOnline/comments/1c5ayel/real_estate_investing_onchain/ |
| r/EarnLab | 2026-04-22 | 1 | 0 | Plume Mesh Network failures | https://www.reddit.com/r/EarnLab/comments/1ssa4wj/plume_mesh_network_failures/ |
| r/EarnParkers | 2026-01-22 | 2 | 1 | The Complete Guide to Stablecoin Yields in 2026 [Ultimate Guide] | https://www.reddit.com/r/EarnParkers/comments/1qjsm3i/the_complete_guide_to_stablecoin_yields_in_2026/ |
| r/economicCollapse | 2026-03-30 | 1026 | 130 | A Lollapalooza - The Iran War Will Cause an Economic Collapse in the US | https://www.reddit.com/r/economicCollapse/comments/1s7qfvx/a_lollapalooza_the_iran_war_will_cause_an/ |
| r/economy | 2026-03-13 | 0 | 0 | Private Credit Gates Squeeze Crypto Liquidity Before FOMC | https://www.reddit.com/r/economy/comments/1rsguue/private_credit_gates_squeeze_crypto_liquidity/ |
| r/Enegra | 2022-05-10 | 2 | 49 | EGX Token Swap | https://www.reddit.com/r/Enegra/comments/umfpmp/egx_token_swap/ |
| r/ethdev | 2021-06-28 | 78 | 35 | An intergovernmental organization called FATF is planning to issue guidance that would encourage member countries to force DAPPs and DEXs to collect sensitive KYC info on users. We have until October to stop them. | https://www.reddit.com/r/ethdev/comments/o9rpvx/an_intergovernmental_organization_called_fatf_is/ |
| r/ethdev | 2021-11-10 | 67 | 27 | I'm the founder of a London-based, VC-backed startup building a no-code platform to make it easier to create and launch decentralised applications, starting with tokens. We've gotten a ton of great feedback and looking for more - here's a UI update! (Tokify.xyz) | https://www.reddit.com/r/ethdev/comments/qqxuag/im_the_founder_of_a_londonbased_vcbacked_startup/ |
| r/ethdev | 2025-07-25 | 52 | 33 | $550K in crypto gone silent with ChangeNow and they are ignoring me. | https://www.reddit.com/r/ethdev/comments/1m9a6tr/550k_in_crypto_gone_silent_with_changenow_and/ |
| r/ethdev | 2022-08-13 | 40 | 32 | I used Tornado Cash to Binance. Should I be worried of Binance freezing my account? | https://www.reddit.com/r/ethdev/comments/wn8ryu/i_used_tornado_cash_to_binance_should_i_be/ |
| r/ethdev | 2018-09-10 | 34 | 25 | ERC1400 - Security Token Standard | https://www.reddit.com/r/ethdev/comments/9eoogl/erc1400_security_token_standard/ |
| r/ethdev | 2018-07-03 | 12 | 3 | uPort integration with KYC | https://www.reddit.com/r/ethdev/comments/8vszft/uport_integration_with_kyc/ |
| r/ethdev | 2025-07-09 | 11 | 18 | Looking for an experienced Crypto Dev for a custom payment system | https://www.reddit.com/r/ethdev/comments/1lvi34l/looking_for_an_experienced_crypto_dev_for_a/ |
| r/ethdev | 2026-02-12 | 11 | 5 | I don’t want to ask permission to prove I created something. So I built a simple on-chain timestamp for files. | https://www.reddit.com/r/ethdev/comments/1r2xn07/i_dont_want_to_ask_permission_to_prove_i_created/ |
| r/ethdev | 2019-02-19 | 9 | 28 | Are 0 ETH balances for new users holding back dApp adoption? | https://www.reddit.com/r/ethdev/comments/ase0ka/are_0_eth_balances_for_new_users_holding_back/ |
| r/ethdev | 2019-12-15 | 7 | 7 | Any alternatives to Wyre ? | https://www.reddit.com/r/ethdev/comments/eaz0s5/any_alternatives_to_wyre/ |
| r/ethdev | 2018-04-22 | 7 | 0 | What's your favorite AML KYC service? | https://www.reddit.com/r/ethdev/comments/8e4oxx/whats_your_favorite_aml_kyc_service/ |
| r/ethdev | 2025-01-12 | 6 | 16 | 1inch API Requires KYC: Is Blockchain Privacy at Risk? | https://www.reddit.com/r/ethdev/comments/1hzo6fy/1inch_api_requires_kyc_is_blockchain_privacy_at/ |
| r/ethdev | 2022-05-06 | 5 | 22 | Poker Dapp | https://www.reddit.com/r/ethdev/comments/ujyhay/poker_dapp/ |
| r/ethdev | 2022-03-31 | 5 | 8 | recommendations for a good book on introductory ZKP? | https://www.reddit.com/r/ethdev/comments/tt83hb/recommendations_for_a_good_book_on_introductory/ |
| r/ethdev | 2025-07-24 | 4 | 0 | Launching a DAO microtask platform with zk attestation, would love dev eyes | https://www.reddit.com/r/ethdev/comments/1m8c9bh/launching_a_dao_microtask_platform_with_zk/ |
| r/ethdev | 2026-03-28 | 4 | 19 | Update: we actually built the “enforcement layer” thing I was talking about | https://www.reddit.com/r/ethdev/comments/1s5z72g/update_we_actually_built_the_enforcement_layer/ |
| r/ethdev | 2023-12-30 | 4 | 4 | Seeking help on ERC-20 Deployment with RWA - Your Insights Matter! | https://www.reddit.com/r/ethdev/comments/18uon1e/seeking_help_on_erc20_deployment_with_rwa_your/ |
| r/ethdev | 2025-06-01 | 4 | 2 | Idea for a Web3 application | https://www.reddit.com/r/ethdev/comments/1l11j6j/idea_for_a_web3_application/ |
| r/ethdev | 2020-07-28 | 3 | 1 | Fiat to ETH services for dApps? | https://www.reddit.com/r/ethdev/comments/hzggtt/fiat_to_eth_services_for_dapps/ |
| r/ethdev | 2024-03-12 | 3 | 10 | Where can I find freelance projects? | https://www.reddit.com/r/ethdev/comments/1bcklja/where_can_i_find_freelance_projects/ |
| r/ethdev | 2018-08-25 | 3 | 1 | CHECKU SMART SYSTEM WILL VERIFY DESTREAM USERS | https://www.reddit.com/r/ethdev/comments/9a3sun/checku_smart_system_will_verify_destream_users/ |
| r/ethdev | 2024-12-21 | 3 | 3 | How to achieve decentralization of tokenized real-world assets (RWA)? | https://www.reddit.com/r/ethdev/comments/1hj19bq/how_to_achieve_decentralization_of_tokenized/ |
| r/ethdev | 2025-09-15 | 3 | 9 | Build on VSC! | https://www.reddit.com/r/ethdev/comments/1nhrc6x/build_on_vsc/ |
| r/ethdev | 2026-02-13 | 2 | 0 | Ethereal news weekly #11 / BlackRock BUIDL tradeable via UniswapX, ENS staying on mainnet, Solidity developer survey | https://www.reddit.com/r/ethdev/comments/1r3og2g/ethereal_news_weekly_11_blackrock_buidl_tradeable/ |
| r/ethdev | 2026-04-19 | 2 | 4 | I built an ephemeral EVM wallet from scratch — looking for feedback | https://www.reddit.com/r/ethdev/comments/1spndyw/i_built_an_ephemeral_evm_wallet_from_scratch/ |
| r/ethdev | 2023-05-04 | 2 | 0 | The Change of Crypto Gambling | https://www.reddit.com/r/ethdev/comments/137fqys/the_change_of_crypto_gambling/ |
| r/ethdev | 2019-11-12 | 2 | 1 | Building permissionless DeFi products: which countries allow that? | https://www.reddit.com/r/ethdev/comments/dvevps/building_permissionless_defi_products_which/ |
| r/ethdev | 2022-10-05 | 2 | 12 | Best KYC/AML solution for users? | https://www.reddit.com/r/ethdev/comments/xwec4t/best_kycaml_solution_for_users/ |
| r/ethdev | 2024-09-16 | 2 | 7 | Can KYC Add Security Without Compromising Decentralization? 🤔  | https://www.reddit.com/r/ethdev/comments/1fidb8l/can_kyc_add_security_without_compromising/ |
| r/ethdev | 2025-10-22 | 2 | 2 | Building a privacy-friendly subscription system for Web3 users (no KYC, no emails) — looking for alternatives to Stripe | https://www.reddit.com/r/ethdev/comments/1odcqjb/building_a_privacyfriendly_subscription_system/ |
| r/ethdev | 2026-03-15 | 2 | 9 | What are your solutions to on-ramping KYC friction? | https://www.reddit.com/r/ethdev/comments/1ru55gh/what_are_your_solutions_to_onramping_kyc_friction/ |
| r/ethdev | 2026-05-25 | 2 | 6 | Implementing stock splits for ERC-20 RWA tokens without looping over holders | https://www.reddit.com/r/ethdev/comments/1tn4hru/implementing_stock_splits_for_erc20_rwa_tokens/ |
| r/ethdev | 2019-01-03 | 1 | 5 | Need help | https://www.reddit.com/r/ethdev/comments/ac3v9y/need_help/ |
| r/ethdev | 2023-03-18 | 1 | 6 | KYCed dApps? | https://www.reddit.com/r/ethdev/comments/11umhk9/kyced_dapps/ |
| r/ethdev | 2026-02-18 | 1 | 3 | Scaling On-Chain Ownership Updates for Tokenized Real-World Assets (ERC-1155) – Architecture Advice? | https://www.reddit.com/r/ethdev/comments/1r8387w/scaling_onchain_ownership_updates_for_tokenized/ |
| r/ethdev | 2024-05-01 | 1 | 0 | How does the Kalp DLT address the challenges of RWA tokenization? | https://www.reddit.com/r/ethdev/comments/1chfvzz/how_does_the_kalp_dlt_address_the_challenges_of/ |
| r/ethdev | 2025-12-18 | 1 | 1 | Question for devs: Would a deterministic “Flowback Risk Score” help RWA builders on L2s? | https://www.reddit.com/r/ethdev/comments/1ppzbhg/question_for_devs_would_a_deterministic_flowback/ |
| r/ethdev | 2025-03-06 | 0 | 0 | Just Signed Up for TradeSta.io MVP—Here’s Why I’m Curious | https://www.reddit.com/r/ethdev/comments/1j4tvca/just_signed_up_for_tradestaio_mvpheres_why_im/ |
| r/ethereum | 2021-12-30 | 4643 | 561 | Are there still exchanges that don't require KYC | https://www.reddit.com/r/ethereum/comments/rs0no2/are_there_still_exchanges_that_dont_require_kyc/ |
| r/ethereum | 2021-09-22 | 1977 | 448 | Absolute nightmare cryptocurrency bill in committee in US congress: US citizens, please follow the instructions below and talk to the representatives in these committees!!! | https://www.reddit.com/r/ethereum/comments/pswszr/absolute_nightmare_cryptocurrency_bill_in/ |
| r/ethereum | 2022-01-24 | 1763 | 800 | I wish people could understand that NFT art is not the only use case for unique tokenized assets. | https://www.reddit.com/r/ethereum/comments/sbq87m/i_wish_people_could_understand_that_nft_art_is/ |
| r/ethereum | 2018-02-09 | 1603 | 691 | Official MyEtherWallet Statement | https://www.reddit.com/r/ethereum/comments/7wgnds/official_myetherwallet_statement/ |
| r/ethereum | 2021-03-30 | 1068 | 404 | Noob gets rekt by ETH gas fees | https://www.reddit.com/r/ethereum/comments/mga2x0/noob_gets_rekt_by_eth_gas_fees/ |
| r/ethereum | 2021-02-08 | 1014 | 726 | ETH Gas Fees Are TOO D*** HIGH | https://www.reddit.com/r/ethereum/comments/lffh25/eth_gas_fees_are_too_d_high/ |
| r/ethereum | 2022-02-20 | 819 | 129 | My dad has 8 ethereum in a MEW account he forgot about.. | https://www.reddit.com/r/ethereum/comments/swr12b/my_dad_has_8_ethereum_in_a_mew_account_he_forgot/ |
| r/ethereum | 2017-11-29 | 703 | 71 | Getting Started with MyEtherWallet.com | https://www.reddit.com/r/ethereum/comments/7ggc0c/getting_started_with_myetherwalletcom/ |
| r/ethereum | 2017-06-07 | 699 | 80 | Singaporean Dollar Tokenized Through Ethereum’s Blockchain by the Monetary Authority of Singapore | https://www.reddit.com/r/ethereum/comments/6fu2wn/singaporean_dollar_tokenized_through_ethereums/ |
| r/ethereum | 2022-09-23 | 408 | 259 | The US should not have this power over other country. It should not be able to terroristically intimidate `197 other countries into mandating global KYC on their smart contracts to prevent US citizens from having margin and leverage and options trading. That is an insane position. | https://www.reddit.com/r/ethereum/comments/xm9mnd/the_us_should_not_have_this_power_over_other/ |
| r/ethereum | 2023-01-07 | 275 | 101 | …The Truth About CBDCs… Design Choices by ECB & FED Analysed… Both Are Aiming At Tight Control Over Accounts, Interest and Spending... A Digital Prison Is Being Built in the Shadows… [Due Diligence] | https://www.reddit.com/r/ethereum/comments/105sexf/the_truth_about_cbdcs_design_choices_by_ecb_fed/ |
| r/ethereum | 2022-11-08 | 272 | 134 | CZ Buyout of FTX Is Not Good From a Decentralization Standpoint, Binance Will Be a De Facto Monopoly & Surveillance System For US Capital Controls & Economic Meddling | https://www.reddit.com/r/ethereum/comments/yps9ta/cz_buyout_of_ftx_is_not_good_from_a/ |
| r/ethereum | 2023-04-02 | 262 | 44 | Question for US citizens: Are you guys still using tornado cash after sanctions? | https://www.reddit.com/r/ethereum/comments/129jpua/question_for_us_citizens_are_you_guys_still_using/ |
| r/ethereum | 2019-04-04 | 261 | 38 | A fake ICO had 15,000+ people's KYC in a public WordPress directory... | https://www.reddit.com/r/ethereum/comments/b9jdd1/a_fake_ico_had_15000_peoples_kyc_in_a_public/ |
| r/ethereum | 2023-03-07 | 207 | 53 | Coinbase CEO hints its new layer-2 network could include AML measures | https://www.reddit.com/r/ethereum/comments/11kt3am/coinbase_ceo_hints_its_new_layer2_network_could/ |
| r/ethereum | 2019-07-25 | 188 | 62 | Re-Launching The Borderless, Unkillable Crypto-Fiat Gateway, DAIHard. Enter or Exit Crypto via Any Fiat and Any Payment Method, Anywhere in the World, Without KYC. All you need is a little Dai. | https://www.reddit.com/r/ethereum/comments/chl924/relaunching_the_borderless_unkillable_cryptofiat/ |
| r/ethereum | 2018-03-26 | 187 | 33 | Digix official launch date for DGX gold token purchases announced: April 8th! KYC officially open today. | https://www.reddit.com/r/ethereum/comments/878q1n/digix_official_launch_date_for_dgx_gold_token/ |
| r/ethereum | 2022-03-31 | 171 | 336 | EU Parliament Votes to Impose KYC on Private Cryptocurrency Wallets: Reports / Decrypt | https://www.reddit.com/r/ethereum/comments/tt56qm/eu_parliament_votes_to_impose_kyc_on_private/ |
| r/ethereum | 2022-09-22 | 171 | 103 | The CFTC has gone after bZx saying the Bzx protocol itself was a futures violation and that the DAO governance didn't matter, it was still an unincorporated entity. This kind of ruling will impact SO many projects, collateral, margin, futures, settlement, DAO pass through. | https://www.reddit.com/r/ethereum/comments/xlfms7/the_cftc_has_gone_after_bzx_saying_the_bzx/ |
| r/ethereum | 2022-10-15 | 119 | 38 | The Last Frontier of Crypto Is Getting Out From Under CeFi Offramp Completely | https://www.reddit.com/r/ethereum/comments/y4qryt/the_last_frontier_of_crypto_is_getting_out_from/ |
| r/ethereum | 2023-02-24 | 118 | 26 | Time to replace Robinhood! Coinbase's COIN stock is now tokenized on Ethereum by Backed. You'll soon be able to trade it on Uniswap without any KYC. | https://www.reddit.com/r/ethereum/comments/11b0pn7/time_to_replace_robinhood_coinbases_coin_stock_is/ |
| r/ethereum | 2024-11-21 | 113 | 35 | Crypto cross border payments are criminally underrated. | https://www.reddit.com/r/ethereum/comments/1gwknzn/crypto_cross_border_payments_are_criminally/ |
| r/ethereum | 2023-02-10 | 106 | 8 | LSDs: How Liquid Staking Providers Work - A Simple Explanation | https://www.reddit.com/r/ethereum/comments/10yvurn/lsds_how_liquid_staking_providers_work_a_simple/ |
| r/ethereum | 2025-07-17 | 74 | 82 | How to swap BTC to ETH no kyc? | https://www.reddit.com/r/ethereum/comments/1m2l54b/how_to_swap_btc_to_eth_no_kyc/ |
| r/ethereum | 2021-06-28 | 64 | 21 | An intergovernmental organization called FATF is planning to issue guidance that would encourage member countries to force DAPPs and DEXs to collect sensitive KYC info on users. We have until October to stop them. | https://www.reddit.com/r/ethereum/comments/o9rp3t/an_intergovernmental_organization_called_fatf_is/ |
| r/ethereum | 2023-01-27 | 63 | 63 | [YOUR OPINION] What's the next big thing in Blockchain (again) and why? | https://www.reddit.com/r/ethereum/comments/10mpd4m/your_opinion_whats_the_next_big_thing_in/ |
| r/ethereum | 2025-03-23 | 60 | 7 | Yesterday in Ethereum, Sunday, March 23, 2025 | https://www.reddit.com/r/ethereum/comments/1ji80kr/yesterday_in_ethereum_sunday_march_23_2025/ |
| r/ethereum | 2021-04-10 | 57 | 38 | Has anyone managed to sell those 888,888 KickTokens that were airdropped on ETH holders over a year ago? Apparently now worth 650 bucks. | https://www.reddit.com/r/ethereum/comments/mo50ei/has_anyone_managed_to_sell_those_888888/ |
| r/ethereum | 2026-07-18 | 55 | 6 | Tokenized stocks are finally real on Ethereum | https://www.reddit.com/r/ethereum/comments/1v03qts/tokenized_stocks_are_finally_real_on_ethereum/ |
| r/ethereum | 2016-04-28 | 55 | 17 | Proof-of-Identity (Ethereum smart contract + Oraclize) - or the elegant way to address the "KYC problem". Onchain linking of real identities to ETH addresses! | https://www.reddit.com/r/ethereum/comments/4gtf0l/proofofidentity_ethereum_smart_contract_oraclize/ |
| r/ethereum | 2025-09-19 | 39 | 8 | The Bar For Privacy Is Going Up | https://www.reddit.com/r/ethereum/comments/1nl8y44/the_bar_for_privacy_is_going_up/ |
| r/ethereum | 2025-03-31 | 36 | 9 | What WILL be in your wallet in 2035? That's the key question we're asking at the EY Blockchain Summit that starts tomorrow.  Speakers & stream info here | https://www.reddit.com/r/ethereum/comments/1jnwh3e/what_will_be_in_your_wallet_in_2035_thats_the_key/ |
| r/ethereum | 2026-01-15 | 28 | 12 | Real world Ethereum blockchain use case. Tamper-proof testing and compliance | https://www.reddit.com/r/ethereum/comments/1qdubkr/real_world_ethereum_blockchain_use_case/ |
| r/ethereum | 2023-08-22 | 21 | 50 | DeFi is Unlikely To Stay Entirely Permissionless, US Citizens Will Probably Be Felons For Bypassing Some Onchain KYC | https://www.reddit.com/r/ethereum/comments/15y1u6s/defi_is_unlikely_to_stay_entirely_permissionless/ |
| r/ethereum | 2025-01-29 | 20 | 34 | How to Tokenize Construction in Argentina? | https://www.reddit.com/r/ethereum/comments/1id7tu1/how_to_tokenize_construction_in_argentina/ |
| r/ethereum | 2026-03-25 | 19 | 8 | Aave V4 just got greenlit in their latest proposal. Here's what is changing | https://www.reddit.com/r/ethereum/comments/1s2ydj1/aave_v4_just_got_greenlit_in_their_latest/ |
| r/ethereum | 2025-11-11 | 17 | 9 | Is there any platform where I can buy properties like houses or apartments on-chain? | https://www.reddit.com/r/ethereum/comments/1otx4m9/is_there_any_platform_where_i_can_buy_properties/ |
| r/ethereum | 2026-03-27 | 16 | 4 | Onchain RWA protocols went from $4.1B to $14.1B in 2025. Here are 8 real-world tokenized assets you can buy right now: | https://www.reddit.com/r/ethereum/comments/1s4s1xy/onchain_rwa_protocols_went_from_41b_to_141b_in/ |
| r/ethereum | 2025-07-15 | 13 | 2 | Ethereum Weekly – July 15, 2025 | https://www.reddit.com/r/ethereum/comments/1m0mjin/ethereum_weekly_july_15_2025/ |
| r/ethereum | 2026-02-13 | 12 | 0 | Ethereal news weekly #11 / BlackRock BUIDL tradeable via UniswapX, ENS staying on mainnet, Solidity developer survey | https://www.reddit.com/r/ethereum/comments/1r3ofyj/ethereal_news_weekly_11_blackrock_buidl_tradeable/ |
| r/ethereum | 2025-07-05 | 12 | 1 | Crypto companies made $1.2B in onchain revenue last month. Top companies with highest revenue are Tether ($619M), Circle ($198M), PancakeSwap ($69M), Hyperliquid ($60M) and Aave ($40M) | https://www.reddit.com/r/ethereum/comments/1lsgjth/crypto_companies_made_12b_in_onchain_revenue_last/ |
| r/ethereum | 2026-03-22 | 11 | 9 | Appreciate feedback on provenance tracking for shares as RWAs on Ethereum | https://www.reddit.com/r/ethereum/comments/1s09919/appreciate_feedback_on_provenance_tracking_for/ |
| r/ethereum | 2025-02-01 | 10 | 5 | Building a Simple On-Chain Orderbook DEX for RWA Tokens | https://www.reddit.com/r/ethereum/comments/1ievs5l/building_a_simple_onchain_orderbook_dex_for_rwa/ |
| r/ethereum | 2025-12-01 | 10 | 5 | How RWA tokens(ERC3643) pegged with their underlying asset? | https://www.reddit.com/r/ethereum/comments/1pb77sj/how_rwa_tokenserc3643_pegged_with_their/ |
| r/ethereum | 2018-02-06 | 9 | 2 | Polymath Advising tZero on its Security Token Sale | https://www.reddit.com/r/ethereum/comments/7vkquz/polymath_advising_tzero_on_its_security_token_sale/ |
| r/ethereum | 2022-08-14 | 9 | 18 | My Ofac compliant chain in my Ofac compliant country using my Ofac compliant "DeFi" | https://www.reddit.com/r/ethereum/comments/wnzv40/my_ofac_compliant_chain_in_my_ofac_compliant/ |
| r/ethereum | 2024-08-20 | 5 | 2 | The Rise of RWAs: A Revolution in the Investment World is Underway! | https://www.reddit.com/r/ethereum/comments/1ewvpbe/the_rise_of_rwas_a_revolution_in_the_investment/ |
| r/ethereum | 2024-04-30 | 4 | 2 | Ondo Finance's TVL crossed the $350 million mark, becomes 4th largest RWA protocol. | https://www.reddit.com/r/ethereum/comments/1cguvlo/ondo_finances_tvl_crossed_the_350_million_mark/ |
| r/ethereum | 2025-05-02 | 4 | 0 | Ant Digital launches Jovay layer-2 to join Ethereum’s real-world assets party | https://www.reddit.com/r/ethereum/comments/1kd8b6j/ant_digital_launches_jovay_layer2_to_join/ |
| r/ethereum | 2026-04-23 | 2 | 8 | WPVS — A Better Valuation Framework for RWA Lending Protocols | https://www.reddit.com/r/ethereum/comments/1stv121/wpvs_a_better_valuation_framework_for_rwa_lending/ |
| r/ethereum | 2026-03-27 | 0 | 9 | When gas hits 0.032 Gwei, physics speaks. | https://www.reddit.com/r/ethereum/comments/1s4vslg/when_gas_hits_0032_gwei_physics_speaks/ |
| r/ethfinance | 2019-09-20 | 49 | 28 | Including Non-Trustless Assets in MCD: A Hidden Fatal Flaw in Maker's Roadmap? | https://www.reddit.com/r/ethfinance/comments/d6y6mx/including_nontrustless_assets_in_mcd_a_hidden/ |
| r/ethfinance | 2020-06-09 | 44 | 31 | How to tokenize stocks | https://www.reddit.com/r/ethfinance/comments/gzl5r3/how_to_tokenize_stocks/ |
| r/ethfinance | 2021-04-12 | 41 | 0 | Real World Assets (RWA) are here! This is a critical new frontier for MakerDAO & Centrifuge bridging DeFi to TradFi. | https://www.reddit.com/r/ethfinance/comments/mpnr6a/real_world_assets_rwa_are_here_this_is_a_critical/ |
| r/ethfinance | 2022-06-05 | 20 | 37 | Best place to buy ETH call options on chain | https://www.reddit.com/r/ethfinance/comments/v54qjy/best_place_to_buy_eth_call_options_on_chain/ |
| r/ethfinance | 2019-10-29 | 19 | 0 | Do you us TransferWise, Revolut, or other mobile banking apps? Here's how you can use DAIHard to exit and enter Dai without KYC or signup. | https://www.reddit.com/r/ethfinance/comments/don65n/do_you_us_transferwise_revolut_or_other_mobile/ |
| r/ethfinance | 2020-12-01 | 14 | 5 | Binance launches ETH staking with a 2 year lock-up period | https://www.reddit.com/r/ethfinance/comments/k4tvhj/binance_launches_eth_staking_with_a_2_year_lockup/ |
| r/ethfinance | 2020-03-17 | 13 | 39 | MakerDAO: RIP? | https://www.reddit.com/r/ethfinance/comments/fjxcyi/makerdao_rip/ |
| r/ethfinance | 2021-04-09 | 13 | 6 | Earn not showing up on binance (need to dump BNB for ETH) | https://www.reddit.com/r/ethfinance/comments/mnlut4/earn_not_showing_up_on_binance_need_to_dump_bnb/ |
| r/ethfinance | 2021-09-30 | 8 | 11 | Theoretically What Happens When KYC is Forced Onto Dexes | https://www.reddit.com/r/ethfinance/comments/pyrvev/theoretically_what_happens_when_kyc_is_forced/ |
| r/ethfinance | 2024-07-11 | 7 | 1 | BitMEX Admits to Operating Without Proper Anti-Money Laundering Controls | https://www.reddit.com/r/ethfinance/comments/1e0jlgy/bitmex_admits_to_operating_without_proper/ |
| r/ethfinance | 2022-07-12 | 7 | 24 | Need advise for a "safe" non kyc exchange | https://www.reddit.com/r/ethfinance/comments/vxndh7/need_advise_for_a_safe_non_kyc_exchange/ |
| r/ethfinance | 2022-10-20 | 7 | 28 | What are your thoughts on using Binance to trade ETH? | https://www.reddit.com/r/ethfinance/comments/y8vuo0/what_are_your_thoughts_on_using_binance_to_trade/ |
| r/ethfinance | 2023-01-28 | 7 | 18 | [YOUR OPINION] What's the next big thing in Blockchain (again) and why? | https://www.reddit.com/r/ethfinance/comments/10n8bre/your_opinion_whats_the_next_big_thing_in/ |
| r/ethfinance | 2022-05-31 | 7 | 10 | List of Financial NFTs that already live today | https://www.reddit.com/r/ethfinance/comments/v1fshy/list_of_financial_nfts_that_already_live_today/ |
| r/ethfinance | 2020-11-18 | 5 | 2 | OpenLedger - Did anybody who filled the KYC form got their crypto back? | https://www.reddit.com/r/ethfinance/comments/jweoj2/openledger_did_anybody_who_filled_the_kyc_form/ |
| r/ethfinance | 2021-10-04 | 4 | 7 | Cheapest way to wrap bitcoin right now? | https://www.reddit.com/r/ethfinance/comments/q1ijju/cheapest_way_to_wrap_bitcoin_right_now/ |
| r/ethfinance | 2021-03-04 | 3 | 12 | where can i send my ETH to make a percentage on them? | https://www.reddit.com/r/ethfinance/comments/lxvfz9/where_can_i_send_my_eth_to_make_a_percentage_on/ |
| r/ethfinance | 2023-10-30 | 2 | 16 | Safe and simple way to convert BTC to WBTC? | https://www.reddit.com/r/ethfinance/comments/17juswq/safe_and_simple_way_to_convert_btc_to_wbtc/ |
| r/ethfinance | 2024-11-18 | 0 | 0 | Upbit Faces Heat: 600K KYC Breaches Under Investigation | https://www.reddit.com/r/ethfinance/comments/1gu5evt/upbit_faces_heat_600k_kyc_breaches_under/ |
| r/ethfinance | 2022-08-14 | 0 | 12 | Would you accept going to the moon (mass adoption) IF the only way was the outlawing of non KYC wallets? | https://www.reddit.com/r/ethfinance/comments/wo5ns8/would_you_accept_going_to_the_moon_mass_adoption/ |
| r/ethfinance | 2021-01-07 | 0 | 4 | 😲 BTC & ETH ROCKET: 1 Trillion Dollar Marketcap!! / Is Crypto In A Bubble? / ShapeShift Ends KYC! | https://www.reddit.com/r/ethfinance/comments/ks2mza/btc_eth_rocket_1_trillion_dollar_marketcap_is/ |
| r/ethinvestor | 2018-01-11 | 2 | 1 | Polymath As Advisor To Overstock.com (OSTK) tZERO Security Token Sale | https://www.reddit.com/r/ethinvestor/comments/7pric0/polymath_as_advisor_to_overstockcom_ostk_tzero/ |
| r/ethstaker | 2026-02-13 | 4 | 1 | Ethereal news weekly #11 / BlackRock BUIDL tradeable via UniswapX, ENS staying on mainnet, Solidity developer survey | https://www.reddit.com/r/ethstaker/comments/1r3oflw/ethereal_news_weekly_11_blackrock_buidl_tradeable/ |
| r/ethtrader | 2018-01-31 | 667 | 207 | "95% of Americans are not allowed by law to invest in start-ups. Only ‘accredited investors’ are entitled to do so, but you can buy lottery tickets all you want or go to Las Vegas to gamble." This is why big money doesn't like crypto | https://www.reddit.com/r/ethtrader/comments/7u8wyu/95_of_americans_are_not_allowed_by_law_to_invest/ |
| r/ethtrader | 2018-09-07 | 600 | 426 | Ethereum is down 90% from highs. There's has never been a better time to buy over the last year. I am still expecting $5,000-$10,000 ETH in 2020 w/ Futures, ETFs, Scaling, POS, Dapps, Securities, DEXs, Tokenization. After this bear market cycle. History will repeat! | https://www.reddit.com/r/ethtrader/comments/9dtp52/ethereum_is_down_90_from_highs_theres_has_never/ |
| r/ethtrader | 2025-07-22 | 189 | 44 | Ethereum sees a rapid 20x boom in Tokenized RWAs as major institutions move onchain. | https://www.reddit.com/r/ethtrader/comments/1m62ycr/ethereum_sees_a_rapid_20x_boom_in_tokenized_rwas/ |
| r/ethtrader | 2025-09-08 | 131 | 65 | Almost $2.4 billion worth of gold has been tokenized on Ethereum, with supply up by approximately 2x since the start of the year. | https://www.reddit.com/r/ethtrader/comments/1nbd6w1/almost_24_billion_worth_of_gold_has_been/ |
| r/ethtrader | 2025-05-14 | 124 | 33 | JPMorgan just used Chainlink CCIP to settle real tokenized assets on Ethereum - not a test, but an actual DvP transaction. TradFi is choosing sides, and the future is being built on Ethereum | https://www.reddit.com/r/ethtrader/comments/1kmgpqt/jpmorgan_just_used_chainlink_ccip_to_settle_real/ |
| r/ethtrader | 2025-01-29 | 84 | 56 | BlackRock Goes Live on Wormhole: Huge Win for Tokenized Assets & Ethereum (ETH) Ecosystem | https://www.reddit.com/r/ethtrader/comments/1ico3gr/blackrock_goes_live_on_wormhole_huge_win_for/ |
| r/ethtrader | 2025-10-18 | 82 | 25 | Robinhood EU Users Gain Access to 500 Tokenized Stocks and ETFs on Arbitrum | https://www.reddit.com/r/ethtrader/comments/1oa6asp/robinhood_eu_users_gain_access_to_500_tokenized/ |
| r/ethtrader | 2026-05-08 | 81 | 26 | BlackRock’s tokenized treasuries just hit $1.52B ATH - TradFi is going fully onchain | https://www.reddit.com/r/ethtrader/comments/1t7f6ib/blackrocks_tokenized_treasuries_just_hit_152b_ath/ |
| r/ethtrader | 2021-12-29 | 64 | 29 | Aave users can now earn yield by helping small businesses tap liquidity from the frothy crypto markets thanks to a new partnership with Centrifuge. | https://www.reddit.com/r/ethtrader/comments/rr26oo/aave_users_can_now_earn_yield_by_helping_small/ |
| r/ethtrader | 2025-10-21 | 62 | 35 | $8.1M in Tokenized US Stocks on Arbitrum: Robinhood Pushes Real World Assets Further Into Ethereum’s Ecosystem | https://www.reddit.com/r/ethtrader/comments/1oc4e17/81m_in_tokenized_us_stocks_on_arbitrum_robinhood/ |
| r/ethtrader | 2026-05-23 | 59 | 14 | $13.3B Tokenized Treasuries vs $6.6T TradFi - The Great Migration Has Started | https://www.reddit.com/r/ethtrader/comments/1tl9ro9/133b_tokenized_treasuries_vs_66t_tradfi_the_great/ |
| r/ethtrader | 2023-10-25 | 42 | 106 | US citizens: Please Speak up against the IRS proposed rules to track all of your onchain activity, including all KYC on all DEXs/DeFi trades - 6 days until the comment period is over | https://www.reddit.com/r/ethtrader/comments/17g6old/us_citizens_please_speak_up_against_the_irs/ |
| r/ethtrader | 2025-12-04 | 40 | 29 | Ethereum's dominance in RWAs is ridiculous, the competition isn't even visible | https://www.reddit.com/r/ethtrader/comments/1pdudhj/ethereums_dominance_in_rwas_is_ridiculous_the/ |
| r/ethtrader | 2024-01-28 | 35 | 45 | "Only accredited investors (ie Rich People) get access to the blue part. So retail has limited access to the most dynamic and highest return parts of the market, they have to settle for IPO leftovers. No wonder people are turning to crypto." | https://www.reddit.com/r/ethtrader/comments/1ad6qdm/only_accredited_investors_ie_rich_people_get/ |
| r/ethtrader | 2025-07-03 | 31 | 51 | Tokenized Stocks Are Finally a Reality, Future Is Crypto | https://www.reddit.com/r/ethtrader/comments/1lqi3ng/tokenized_stocks_are_finally_a_reality_future_is/ |
| r/ethtrader | 2023-08-26 | 26 | 46 | The US just introduced a tax proposal that could KILL DeFi as we know it. The U.S. Treasury and IRS just released proposed cryptocurrency regulations, that may deem DeFi applications like Uniswap, 1inch, Curve, MetaMask etc. to be brokers & be forced to implement KYC... | https://www.reddit.com/r/ethtrader/comments/161sf5v/the_us_just_introduced_a_tax_proposal_that_could/ |
| r/ethtrader | 2024-07-19 | 23 | 48 | BlackRock's BUIDL Tokenization Fund Hits $500M In Assets Under Management - BlackRock (NYSE:BLK) - Benzinga | https://www.reddit.com/r/ethtrader/comments/1e77ppd/blackrocks_buidl_tokenization_fund_hits_500m_in/ |
| r/ethtrader | 2024-09-20 | 17 | 116 | Ondo Finance Drives Tokenized Treasuries to New Heights, Exceeding $2.2B in Market Value | https://www.reddit.com/r/ethtrader/comments/1fl3xsg/ondo_finance_drives_tokenized_treasuries_to_new/ |
| r/ethtrader | 2024-08-06 | 17 | 45 | Investors Sell BlackRock’s BUIDL Fund After a Volatile Weekend | https://www.reddit.com/r/ethtrader/comments/1elr41q/investors_sell_blackrocks_buidl_fund_after_a/ |
| r/ethtrader | 2024-08-27 | 17 | 62 | Ondo Finance launches its permissionless yieldcoin USDY on Arbitrum | https://www.reddit.com/r/ethtrader/comments/1f2jw0g/ondo_finance_launches_its_permissionless/ |
| r/ethtrader | 2024-07-24 | 16 | 52 | Coinbase Asset Management Plans Tokenized Money-Market Fund, a Hot Area After BlackRock's BUIDL Success: Sources | https://www.reddit.com/r/ethtrader/comments/1eb6n2u/coinbase_asset_management_plans_tokenized/ |
| r/ethtrader | 2024-08-03 | 16 | 63 | Can BALL Crypto Be Trusted? NBA Star’s RWA Project Accused Of $330K Scam. | https://www.reddit.com/r/ethtrader/comments/1eiy815/can_ball_crypto_be_trusted_nba_stars_rwa_project/ |
| r/ethtrader | 2024-08-06 | 16 | 93 | ONDO and PENDLE Lead the Charge in the RWA Segment Amid Crypto Market Recovery | https://www.reddit.com/r/ethtrader/comments/1elfrp4/ondo_and_pendle_lead_the_charge_in_the_rwa/ |
| r/ethtrader | 2024-07-09 | 15 | 49 | Standard Chartered-Backed Zodia Custody Partners with Crypto Lending Firm Maple Finance | https://www.reddit.com/r/ethtrader/comments/1dyyey0/standard_charteredbacked_zodia_custody_partners/ |
| r/ethtrader | 2024-10-19 | 14 | 66 | BlackRock pitches Binance, OKX and Deribit on using its BUIDL token for derivatives trading: Bloomberg | https://www.reddit.com/r/ethtrader/comments/1g73f2v/blackrock_pitches_binance_okx_and_deribit_on/ |
| r/ethtrader | 2024-12-31 | 13 | 59 | What will become of your USDTs with the imminent arrival of MiCA regulations? | https://www.reddit.com/r/ethtrader/comments/1hqfyae/what_will_become_of_your_usdts_with_the_imminent/ |
| r/ethtrader | 2024-03-28 | 13 | 53 | BlackRock's BUIDL Ethereum Fund Draws $245 Million In a Week | https://www.reddit.com/r/ethtrader/comments/1bpvc3s/blackrocks_buidl_ethereum_fund_draws_245_million/ |
| r/ethtrader | 2024-04-01 | 13 | 51 | BlackRock’s BUIDL swells to $275m — and it’s only the beginning for tokenisation | https://www.reddit.com/r/ethtrader/comments/1btb75d/blackrocks_buidl_swells_to_275m_and_its_only_the/ |
| r/ethtrader | 2025-04-24 | 12 | 16 | Mantle launches $400m MI4 fund with Securitize for tokenized crypto exposure | https://www.reddit.com/r/ethtrader/comments/1k6tk6y/mantle_launches_400m_mi4_fund_with_securitize_for/ |
| r/ethtrader | 2026-07-13 | 12 | 3 | Robinhood Chain's Early Momentum Is Being Driven By Meme Coins, Not Tokenized Stocks | https://www.reddit.com/r/ethtrader/comments/1uvhiet/robinhood_chains_early_momentum_is_being_driven/ |
| r/ethtrader | 2024-03-21 | 11 | 53 | BlackRock debuts BUIDL, its first tokenized fund on Ethereum | https://www.reddit.com/r/ethtrader/comments/1bkaw0y/blackrock_debuts_buidl_its_first_tokenized_fund/ |
| r/ethtrader | 2024-09-26 | 11 | 36 | Ethena plans to launch new stablecoin backed by BlackRock's tokenized BUIDL fund | https://www.reddit.com/r/ethtrader/comments/1fptytg/ethena_plans_to_launch_new_stablecoin_backed_by/ |
| r/ethtrader | 2024-07-05 | 11 | 36 | Crypto exchanges subject to EU Travel Rule in 6 months | https://www.reddit.com/r/ethtrader/comments/1dvt31h/crypto_exchanges_subject_to_eu_travel_rule_in_6/ |
| r/ethtrader | 2024-03-21 | 10 | 64 | Prepare for the Moon - BlackRock to launch tokenized fund on Ethereum ! | https://www.reddit.com/r/ethtrader/comments/1bk4gox/prepare_for_the_moon_blackrock_to_launch/ |
| r/ethtrader | 2026-03-27 | 10 | 4 | Onchain RWA protocols went from $4.1B to $14.1B in 2025. Here are 8 real-world tokenized assets you can buy right now | https://www.reddit.com/r/ethtrader/comments/1s4rv12/onchain_rwa_protocols_went_from_41b_to_141b_in/ |
| r/ethtrader | 2024-11-27 | 8 | 35 | Ondo integrates LayerZero for multi-chain USDY support | https://www.reddit.com/r/ethtrader/comments/1h0ycss/ondo_integrates_layerzero_for_multichain_usdy/ |
| r/ethtrader | 2024-12-24 | 7 | 39 | Securitize proposes adding BlackRock's BUIDL token as Frax USD stablecoin backing | https://www.reddit.com/r/ethtrader/comments/1hl6kw8/securitize_proposes_adding_blackrocks_buidl_token/ |
| r/ethtrader | 2025-03-19 | 7 | 21 | Coinbase Introduces KYC-Verified Liquidity Pools for DeFi Swaps and Trades - Decrypt | https://www.reddit.com/r/ethtrader/comments/1jep8ka/coinbase_introduces_kycverified_liquidity_pools/ |
| r/ethtrader | 2025-09-16 | 6 | 7 | What do y'all think of Maple Finance? | https://www.reddit.com/r/ethtrader/comments/1ninke2/what_do_yall_think_of_maple_finance/ |
| r/ethtrader | 2025-03-21 | 5 | 44 | BlackRock and Polygon - BUIDL AUM Surpasses $30M as Institutions Move In | https://www.reddit.com/r/ethtrader/comments/1jgaspm/blackrock_and_polygon_buidl_aum_surpasses_30m_as/ |
| r/ethtrader | 2025-01-09 | 4 | 46 | OM targets $10: Analysts see major upside for MANTRA Chain | https://www.reddit.com/r/ethtrader/comments/1hxb6kp/om_targets_10_analysts_see_major_upside_for/ |
| r/ethtrader | 2025-04-30 | 3 | 28 | Mantra links OM token crash to risky crypto exchange policies | https://www.reddit.com/r/ethtrader/comments/1kbfdz9/mantra_links_om_token_crash_to_risky_crypto/ |
| r/ethtrader | 2024-03-22 | 1 | 23 | Real-world asset tokenization in crypto is growing exponentially. Tokenized Treasury products grew 640% in 2023. Coingecko released a 23-page research report on the rise of the RWA sector. | https://www.reddit.com/r/ethtrader/comments/1bkwb28/realworld_asset_tokenization_in_crypto_is_growing/ |
| r/ethtrader | 2025-05-17 | 1 | 13 | What Role will Real World Asset(RWAs) play in DEFI's future? | https://www.reddit.com/r/ethtrader/comments/1kolopm/what_role_will_real_world_assetrwas_play_in_defis/ |
| r/ethtrader | 2019-01-16 | 1 | 1 | (STO) First crypto "IPO" in Europe | https://www.reddit.com/r/ethtrader/comments/agisy4/sto_first_crypto_ipo_in_europe/ |
| r/ethtrader | 2024-09-21 | 1 | 39 | Plume Network says it's tokenizing over $1 billion in real-world assets like solar farms, Medicaid claims and mineral rights | https://www.reddit.com/r/ethtrader/comments/1fm3dln/plume_network_says_its_tokenizing_over_1_billion/ |
| r/eupersonalfinance | 2025-07-01 | 52 | 87 | Robinhood launched tokenized US Stocks & ETFs in Europe 🇪🇺 | https://www.reddit.com/r/eupersonalfinance/comments/1lp2z0m/robinhood_launched_tokenized_us_stocks_etfs_in/ |
| r/eupersonalfinance | 2026-01-24 | 5 | 51 | DeFi yields vs savings accounts: why isn't anyone talking about this? | https://www.reddit.com/r/eupersonalfinance/comments/1qlq9fr/defi_yields_vs_savings_accounts_why_isnt_anyone/ |
| r/eutech | 2026-08-04 | 1 | 0 | The Travel Rule is one of the most important and complex requirements shaping crypto compliance today. | https://www.reddit.com/r/eutech/comments/1vf6d41/the_travel_rule_is_one_of_the_most_important_and/ |
| r/EvilFountainOpeners | 2026-08-01 | 33 | 6 | What would happen if I made a dark world on an active nasa centrifuge? | https://www.reddit.com/r/EvilFountainOpeners/comments/1vcegl2/what_would_happen_if_i_made_a_dark_world_on_an/ |
| r/FanTheories | 2017-12-14 | 569 | 39 | A detailed and feasible timeline/fan theory of how the blade runner 1 and 2 happened in our world without the need for ridiculous scenarios like the invention of the hyperdrive; interspersed with real life events | https://www.reddit.com/r/FanTheories/comments/7jrpj2/a_detailed_and_feasible_timelinefan_theory_of_how/ |
| r/fatFIRE | 2023-08-01 | 21 | 39 | KYC hassle in the US? | https://www.reddit.com/r/fatFIRE/comments/15f0f00/kyc_hassle_in_the_us/ |
| r/fatFIRE | 2024-01-01 | 8 | 23 | HSBC or Citi or some overseas bank? Expat banking issues | https://www.reddit.com/r/fatFIRE/comments/18w1cne/hsbc_or_citi_or_some_overseas_bank_expat_banking/ |
| r/fintech | 2026-02-16 | 1 | 5 | MiCA Enforcement on July 1st 2026: What Payment Providers Need to Know About EU Stablecoin Regulation | https://www.reddit.com/r/fintech/comments/1r6acer/mica_enforcement_on_july_1st_2026_what_payment/ |
| r/fintechdev | 2026-06-29 | 1 | 2 | How banks can tokenize deposits without replacing core banking systems? | https://www.reddit.com/r/fintechdev/comments/1uivfd2/how_banks_can_tokenize_deposits_without_replacing/ |
| r/Floki | 2024-07-11 | 10 | 1 | 🚨UPDATE FROM CORE TEAM MEMBER B🚨 TokenFi is officially a member of the ERC-3643 Association! | https://www.reddit.com/r/Floki/comments/1e0jv8x/update_from_core_team_member_b_tokenfi_is/ |
| r/FPBlock | 2026-06-29 | 1 | 0 | How banks can tokenize deposits without replacing core banking systems? | https://www.reddit.com/r/FPBlock/comments/1uivczt/how_banks_can_tokenize_deposits_without_replacing/ |
| r/Freewallet_org | 2026-01-27 | 1 | 1 | Stake $ETH and chase DeFi yield directly in FRWT - no KYC, no CEX detours, full self-custody. | https://www.reddit.com/r/Freewallet_org/comments/1qo961v/stake_eth_and_chase_defi_yield_directly_in_frwt/ |
| r/GateioExchange | 2026-07-24 | 1 | 0 | Answer Day 5 quest | https://www.reddit.com/r/GateioExchange/comments/1v59e24/answer_day_5_quest/ |
| r/GetCryptoJobs | 2020-04-10 | 1 | 0 | [Hiring] Compliance Officer at Rio DeFi | https://www.reddit.com/r/GetCryptoJobs/comments/fydcow/hiring_compliance_officer_at_rio_defi/ |
| r/GlueNet | 2025-07-21 | 3 | 6 | It’s Been a Big Week on Glue!  Here’s Everything That Just Went Live on Glue Hub. Track and Trade Now — Link Below!  🟢 $STG by Stargate 🟢 $ZRO by LayerZero 🟢 $MOON by r/CryptoCurrency 🟢 $EIGEN by Eigenlayer 🟢 $ONDO by OndoFinance 🟢 $USDY by OndoFinance 🟢 $MNT by Mantle | https://www.reddit.com/r/GlueNet/comments/1m5kmal/its_been_a_big_week_on_glue_heres_everything_that/ |
| r/GlueNet | 2025-07-17 | 3 | 4 | $ONDO & $USDY Are Now Live on Glue Hub!  You Can: 🟢 Buy $ONDO & $USDY on Glue Hub With Crypto or Credit Card 🟢 Bridge $ONDO & $USDY Seamlessly To and From Glue | https://www.reddit.com/r/GlueNet/comments/1m2mbsa/ondo_usdy_are_now_live_on_glue_hub_you_can_buy/ |
| r/GME | 2026-05-02 | 523 | 54 | The eBay bid leaked 24 hours after tZERO disclosed its tokenization patents. That timing is the DD. | https://www.reddit.com/r/GME/comments/1t1h3ji/the_ebay_bid_leaked_24_hours_after_tzero/ |
| r/GME | 2025-10-24 | 315 | 58 | Tokenizing the PSA Vault. | https://www.reddit.com/r/GME/comments/1of6thy/tokenizing_the_psa_vault/ |
| r/GME | 2025-07-14 | 273 | 42 | Proof: Robinhood's Stock Tokens "They are Derivatives... When buying Stock Tokens, you are not buying the actual stocks" ~ Robinhood Then, obviously, they should be named "Tokenized Stock Derivatives" not "Stock Tokens" | https://www.reddit.com/r/GME/comments/1lzts51/proof_robinhoods_stock_tokens_they_are/ |
| r/GME | 2025-11-14 | 69 | 33 | SHF’s best Protect ‘ ya Neck 741 is coming at ya. (seriously has 741 always been this straight forward) -how plus are now in the Wu-Tang Clan tested out the blueprint that will clean up markets permanently | https://www.reddit.com/r/GME/comments/1owlzti/shfs_best_protect_ya_neck_741_is_coming_at_ya/ |
| r/Gold | 2025-12-29 | 0 | 15 | With gold hitting new ATHs again is anyone using tokenized gold (PAXG/XAUT) as a hedge in their crypto portfolio? | https://www.reddit.com/r/Gold/comments/1pyfnsm/with_gold_hitting_new_aths_again_is_anyone_using/ |
| r/GoldenFortunes | 2026-06-12 | 1 | 1 | Big News For The Gold Market... DBS Bank + Gold Tokenization. | https://www.reddit.com/r/GoldenFortunes/comments/1u3zp2y/big_news_for_the_gold_market_dbs_bank_gold/ |
| r/GoldFinchProtocol | 2022-04-29 | 8 | 1 | DeFi Lender Goldfinch Hits $100M in Loans as Crypto-to-Real World Model Picks Up Steam - The Defiant | https://www.reddit.com/r/GoldFinchProtocol/comments/uer7fv/defi_lender_goldfinch_hits_100m_in_loans_as/ |
| r/GoldFinchProtocol | 2022-01-21 | 5 | 0 | The New Crypto Loan: Providing Capital Without Collateral ft. Mike Sall & Blake West, Co-Founders @ Goldfinch | https://www.reddit.com/r/GoldFinchProtocol/comments/s93t44/the_new_crypto_loan_providing_capital_without/ |
| r/GoldFinchProtocol | 2022-01-12 | 3 | 0 | Goldfinch Protocol bringing Defi loans to the Crypto! | https://www.reddit.com/r/GoldFinchProtocol/comments/s1txu5/goldfinch_protocol_bringing_defi_loans_to_the/ |
| r/GoldFinchUpdates | 2022-05-06 | 1 | 0 | GOLDFINCH CRYPTOCURRENCY - Into the world of crypto | https://www.reddit.com/r/GoldFinchUpdates/comments/ujq6xj/goldfinch_cryptocurrency_into_the_world_of_crypto/ |
| r/grafa | 2024-08-07 | 1 | 0 | $10 million institutional purchase boosts hopes for Ondo recovery #Gold #News #Investment #BlockChain #Blockchain | https://www.reddit.com/r/grafa/comments/1elz4lv/10_million_institutional_purchase_boosts_hopes/ |
| r/grafa | 2023-01-11 | 1 | 0 | Centrifuge (CFG) best big crypto, up 25.92% #News #crypto #cryptocurrency #Grafa | https://www.reddit.com/r/grafa/comments/109j057/centrifuge_cfg_best_big_crypto_up_2592_news/ |
| r/GreenWicks | 2025-08-14 | 9 | 0 | The RWA Tokenization Launchpad: Why UTRX Could Become the Default Rails | https://www.reddit.com/r/GreenWicks/comments/1mq53yr/the_rwa_tokenization_launchpad_why_utrx_could/ |
| r/HalalInvestor | 2024-04-27 | 0 | 10 | Lofty.ai Halal? | https://www.reddit.com/r/HalalInvestor/comments/1cehlzc/loftyai_halal/ |
| r/Hedera | 2026-02-27 | 211 | 68 | State Street and BlackRock have chosen Hedera for tokenized money market funds. | https://www.reddit.com/r/Hedera/comments/1rg11y8/state_street_and_blackrock_have_chosen_hedera_for/ |
| r/Hedera | 2025-01-10 | 197 | 17 | 🏁BlackRock & $HBAR ties have begun to show | https://www.reddit.com/r/Hedera/comments/1hyceuc/blackrock_hbar_ties_have_begun_to_show/ |
| r/Hedera | 2026-01-12 | 161 | 37 | JP Morgan mentioning Hedera in their December 2025 Whitepaper "Tokenization of Money Market Funds" (PDF link in description) | https://www.reddit.com/r/Hedera/comments/1qatsth/jp_morgan_mentioning_hedera_in_their_december/ |
| r/Hedera | 2026-02-02 | 155 | 16 | Hedera #1 among crypto's top Real World Assets (RWA’s) by development. | https://www.reddit.com/r/Hedera/comments/1qu5st0/hedera_1_among_cryptos_top_real_world_assets_rwas/ |
| r/Hedera | 2026-02-07 | 131 | 14 | A new regulated Euro stablecoin just landed on Hedera - EURW by Newrails has been minted on mainnet, a MiCA compliant, 1:1 euro-backed Electronic Money Token issued by an EU licensed EMI | https://www.reddit.com/r/Hedera/comments/1qxyxcs/a_new_regulated_euro_stablecoin_just_landed_on/ |
| r/Hedera | 2026-07-09 | 129 | 31 | Ħ New King Solomon video - THE STORM HAS ARRIVED: "U.S. Tokenized MMF trials. Hedera is the main settlement ledger across all of these trials." Ħ | https://www.reddit.com/r/Hedera/comments/1us5lwh/ħ_new_king_solomon_video_the_storm_has_arrived_us/ |
| r/Hedera | 2025-11-21 | 112 | 10 | Ħ Fully compliant TOKENIZED STOCKS are coming to Hedera Defi! Watch this space!! "Institutional-grade Defi protocols launching in Q1" Ħ | https://www.reddit.com/r/Hedera/comments/1p35eop/ħ_fully_compliant_tokenized_stocks_are_coming_to/ |
| r/Hedera | 2026-07-23 | 91 | 10 | Hedera, Chainlink, and Avalanche ranked as the top three real-world asset (RWA) crypto projects by development activity over the past 30 days, according to Santiment. Month after month, Hedera continues to rank #1 or #2 on this list. | https://www.reddit.com/r/Hedera/comments/1v4aj4w/hedera_chainlink_and_avalanche_ranked_as_the_top/ |
| r/Hedera | 2025-11-15 | 90 | 13 | Here are crypto's top Real World Assets (RWA's) by development. | https://www.reddit.com/r/Hedera/comments/1oxmrnm/here_are_cryptos_top_real_world_assets_rwas_by/ |
| r/Hedera | 2026-03-02 | 84 | 11 | As of 2/26/26, Hedera continues to lead crypto's top Real World Assets (RWA's) by development over past 30 days | https://www.reddit.com/r/Hedera/comments/1ritx2p/as_of_22626_hedera_continues_to_lead_cryptos_top/ |
| r/Hedera | 2026-02-26 | 83 | 26 | Here are crypto's top Real World Assets (RWA's) by development. Directional indicators represent each project's ranking rise or fall since last month: | https://www.reddit.com/r/Hedera/comments/1rfm4qf/here_are_cryptos_top_real_world_assets_rwas_by/ |
| r/Hedera | 2026-07-07 | 75 | 15 | Global Digital Finance (GDF) and the International Swaps and Derivatives Association (ISDA) paper: "Unlocking Capital with US Tokenized Money Market Funds for Collateral Mobility". Hedera mentioned 12 times. | https://www.reddit.com/r/Hedera/comments/1uptbiz/global_digital_finance_gdf_and_the_international/ |
| r/Hedera | 2026-06-04 | 62 | 13 | Goldman Sachs teams with Apex, Archax for tokenized real estate fund | https://www.reddit.com/r/Hedera/comments/1twhfpf/goldman_sachs_teams_with_apex_archax_for/ |
| r/Hedera | 2025-05-16 | 54 | 7 | LunarCrush Social Data: social mentions of RWAs climbing higher, led by Hedera (#2) and Chainlink (#1) | https://www.reddit.com/r/Hedera/comments/1ko0gw2/lunarcrush_social_data_social_mentions_of_rwas/ |
| r/Hedera | 2026-01-31 | 43 | 85 | Crypto Crashing | https://www.reddit.com/r/Hedera/comments/1qs8jml/crypto_crashing/ |
| r/Hedera | 2026-07-03 | 39 | 8 | Tokenized Treasuries Edge Into US Institutions: HBAR Sits In The Flow | https://www.reddit.com/r/Hedera/comments/1um9oa0/tokenized_treasuries_edge_into_us_institutions/ |
| r/Hedera | 2026-06-23 | 32 | 2 | tZERO to Bring Archax $GOVY to US Institutional Investors – Unlocking Tokenized Treasuries Access Through Regulated US Infrastructure | https://www.reddit.com/r/Hedera/comments/1udina4/tzero_to_bring_archax_govy_to_us_institutional/ |
| r/Hedera | 2025-03-28 | 30 | 1 | Scaling Institutional RWAs: The HBAR Foundation Joins the ERC3643 Association | https://www.reddit.com/r/Hedera/comments/1jlvaln/scaling_institutional_rwas_the_hbar_foundation/ |
| r/Hedera | 2025-12-21 | 21 | 2 | DeFi is dead’: Maple Finance’s CEO says onchain markets will swallow Wall Street | https://www.reddit.com/r/Hedera/comments/1ps8qgw/defi_is_dead_maple_finances_ceo_says_onchain/ |
| r/HodlyCrypto | 2026-05-23 | 4 | 2 | Stablecoins vs traditional banking rails: what actually improves, and what risk moves? | https://www.reddit.com/r/HodlyCrypto/comments/1tl88i6/stablecoins_vs_traditional_banking_rails_what/ |
| r/hyperliquid1 | 2026-05-20 | 16 | 1 | Hyperliquid RWA OI just hit $2.6B and crypto whales are now shorting Intel and longing SP500 with 8-figure size | https://www.reddit.com/r/hyperliquid1/comments/1tifmpo/hyperliquid_rwa_oi_just_hit_26b_and_crypto_whales/ |
| r/ico | 2021-05-26 | 1 | 1 | ☪️ Official New Fair Launch - 🚀Finance Centrifuge 🚀 Final destination Moon A new concept in Crypto☪️ | https://www.reddit.com/r/ico/comments/nlj9g9/official_new_fair_launch_finance_centrifuge_final/ |
| r/IndiaAlgoTrading | 2026-06-23 | 41 | 37 | Sold the first company to OYO. Now building tokenized US stocks. | https://www.reddit.com/r/IndiaAlgoTrading/comments/1udhs94/sold_the_first_company_to_oyo_now_building/ |
| r/IndianStockMarket | 2025-10-14 | 74 | 46 | Hey everyone. Ya'll should look into tokenized real estate ASAP. | https://www.reddit.com/r/IndianStockMarket/comments/1o6i1jw/hey_everyone_yall_should_look_into_tokenized_real/ |
| r/IndiaTax | 2026-03-31 | 0 | 2 | Bybit Travel Rule linked my Ledger to my PAN. Funds are recovered from the 2021-2022 FTX scam (already taxed). Will IT dept track this & how do I avoid double taxation? | https://www.reddit.com/r/IndiaTax/comments/1s8h6hv/bybit_travel_rule_linked_my_ledger_to_my_pan/ |
| r/indiegameswap | 2024-10-13 | 3 | 67 | [H] Metaphor: ReFantazio, DRAGON BALL: Sparking! ZERO, Silent Hill 2, Space Marine 2, Dragon Age: The Veilguard, Frostpunk 2, Black Myth: Wukong, Liar's Bar, FC 25, Helldivers 2, Black Ops 6, NBA 2K25, Elden Ring, PowerWash Simulator, Until Dawn Remake, Any Game on Demand [W] Leftover Humble Games | https://www.reddit.com/r/indiegameswap/comments/1g2fgdw/h_metaphor_refantazio_dragon_ball_sparking_zero/ |
| r/informaq | 2026-06-23 | 1 | 0 | Quantum Convolutional Neural Networks for Groundwater Heat Plume Prediction | https://www.reddit.com/r/informaq/comments/1udaocr/quantum_convolutional_neural_networks_for/ |
| r/injective | 2023-11-22 | 4 | 2 | Ondo Finance introduces $USDY to the Injective ecosystem. | https://www.reddit.com/r/injective/comments/181awn7/ondo_finance_introduces_usdy_to_the_injective/ |
| r/internationalshopper | 2026-06-07 | 1 | 3 | anyone know a good russia to usa parcle forwarder? | https://www.reddit.com/r/internationalshopper/comments/1tyywss/anyone_know_a_good_russia_to_usa_parcle_forwarder/ |
| r/internationalshopper | 2024-12-29 | 1 | 4 | Trustworthy parcle forwarding service from USA to Austria | https://www.reddit.com/r/internationalshopper/comments/1hp1t4y/trustworthy_parcle_forwarding_service_from_usa_to/ |
| r/investing | 2021-05-19 | 345 | 217 | The truth about tether and crypto prices | https://www.reddit.com/r/investing/comments/ng3im3/the_truth_about_tether_and_crypto_prices/ |
| r/investing | 2025-06-19 | 179 | 117 | From Decentralized Hype to Centralized Risk: The Stablecoin Trap | https://www.reddit.com/r/investing/comments/1lfbs8t/from_decentralized_hype_to_centralized_risk_the/ |
| r/investing | 2025-07-16 | 98 | 67 | J.P. Morgan and Bank of America are in talks with Other Major Banks about a jointly operated Stablecoin Project run on Ethereum | https://www.reddit.com/r/investing/comments/1m19rzv/jp_morgan_and_bank_of_america_are_in_talks_with/ |
| r/investing | 2021-02-13 | 94 | 17 | Deutsche Bank Quietly Plans to Offer Crypto Custody, Prime Brokerage | https://www.reddit.com/r/investing/comments/lj5gl2/deutsche_bank_quietly_plans_to_offer_crypto/ |
| r/investing | 2021-11-23 | 39 | 206 | Why stablecoins are the gateways drugs of crypto investing | https://www.reddit.com/r/investing/comments/r0419z/why_stablecoins_are_the_gateways_drugs_of_crypto/ |
| r/investing | 2026-04-15 | 10 | 10 | $CEPT / Securitize: Why is the market sleeping on the plumbing of the "Finternet"? (DD) | https://www.reddit.com/r/investing/comments/1smmdut/cept_securitize_why_is_the_market_sleeping_on_the/ |
| r/investing | 2014-02-02 | 0 | 3 | Questrade is asking for very specific financial information and I feel uncomfortable providing it. | https://www.reddit.com/r/investing/comments/1wtyhm/questrade_is_asking_for_very_specific_financial/ |
| r/investing | 2020-08-22 | 0 | 8 | Amz bear | https://www.reddit.com/r/investing/comments/ieh54l/amz_bear/ |
| r/investing | 2020-06-25 | 0 | 1 | Restricted Security Paperwork | https://www.reddit.com/r/investing/comments/hftvzl/restricted_security_paperwork/ |
| r/investing | 2025-02-16 | 0 | 0 | Kyc update query - Father's name minor spelling name correction | https://www.reddit.com/r/investing/comments/1iqt3g8/kyc_update_query_fathers_name_minor_spelling_name/ |
| r/investing | 2025-04-25 | 0 | 7 | Diving into stock trading after crypto. Some help? | https://www.reddit.com/r/investing/comments/1k7p5o2/diving_into_stock_trading_after_crypto_some_help/ |
| r/investing | 2024-12-30 | 0 | 41 | Robinhood rugpulled me, what do I do? | https://www.reddit.com/r/investing/comments/1hppyje/robinhood_rugpulled_me_what_do_i_do/ |
| r/investing | 2025-07-04 | 0 | 3 | Metaverse - RWA and tokenization use case | https://www.reddit.com/r/investing/comments/1lr6fjm/metaverse_rwa_and_tokenization_use_case/ |
| r/investing | 2024-07-09 | 0 | 0 | $RECORD from Music Protocol launching LBP on Fjord | https://www.reddit.com/r/investing/comments/1dyyxai/record_from_music_protocol_launching_lbp_on_fjord/ |
| r/investing | 2025-05-22 | 0 | 1 | GENIUS stablecoin and potential push for tokenization | https://www.reddit.com/r/investing/comments/1ksytv8/genius_stablecoin_and_potential_push_for/ |
| r/investing | 2025-11-25 | 0 | 12 | RWA Tokenization Hit $35B in Oct 2025....  Why Is Nobody Talking About This? | https://www.reddit.com/r/investing/comments/1p65neg/rwa_tokenization_hit_35b_in_oct_2025_why_is/ |
| r/irishpersonalfinance | 2025-07-01 | 2 | 2 | Robinhood app stock tokens tax treatment | https://www.reddit.com/r/irishpersonalfinance/comments/1low9l8/robinhood_app_stock_tokens_tax_treatment/ |
| r/Islamic_Coin_Official | 2024-02-07 | 1 | 0 | Experience the Future of DeFi with HaqqWallet: A Secure and Shariah-Compliant Platform for Managing Your Digital Assets | https://www.reddit.com/r/Islamic_Coin_Official/comments/1alangd/experience_the_future_of_defi_with_haqqwallet_a/ |
| r/ItaliaPersonalFinance | 2026-04-23 | 0 | 13 | Private credit, crypto, reits tutta merda che viene dagli usa | https://www.reddit.com/r/ItaliaPersonalFinance/comments/1stk8ff/private_credit_crypto_reits_tutta_merda_che_viene/ |
| r/japanfintech | 2026-08-03 | 1 | 0 | Daiwa House and Financial Partners Complete Public Offering for JPY 7.73bn Real Estate Security Token Series | https://www.reddit.com/r/japanfintech/comments/1ve7v5y/daiwa_house_and_financial_partners_complete/ |
| r/jatslo | 2024-12-27 | 1 | 0 | Deciphering Maple (MPL): A Deep Dive into Recent Trends and Institutional DeFi Integration | https://www.reddit.com/r/jatslo/comments/1hnkoc9/deciphering_maple_mpl_a_deep_dive_into_recent/ |
| r/jobbit | 2020-04-10 | 2 | 0 | [HIRING] Compliance Officer at Rio DeFi | https://www.reddit.com/r/jobbit/comments/fydjkv/hiring_compliance_officer_at_rio_defi/ |
| r/jobboardsearch | 2025-07-04 | 1 | 0 | 📢 Plume Network is hiring a Mystic Finance: BD + Capital Manager! | https://www.reddit.com/r/jobboardsearch/comments/1lre2gb/plume_network_is_hiring_a_mystic_finance_bd/ |
| r/jobboardsearch | 2025-05-24 | 1 | 0 | 📢 Plume Network is hiring a Smart Contract Engineer! | https://www.reddit.com/r/jobboardsearch/comments/1ku4fzj/plume_network_is_hiring_a_smart_contract_engineer/ |
| r/jpool | 2026-06-22 | 1 | 0 | 📢 Solana Digest (June 18 – June 21) | https://www.reddit.com/r/jpool/comments/1uchz6p/solana_digest_june_18_june_21/ |
| r/kaspa | 2026-02-14 | 36 | 19 | Memecoins are DEAD in 2026 – Zero Utility, Zero Future 100x, Crypto Has Evolved (Kaspa & RWA Prove It) | https://www.reddit.com/r/kaspa/comments/1r4e725/memecoins_are_dead_in_2026_zero_utility_zero/ |
| r/kava_platform | 2026-08-01 | 2 | 0 | 🏗️ Robinhood Chain's Tokenized Stocks Jump Fivefold in Under Two Weeks | https://www.reddit.com/r/kava_platform/comments/1vcs0yx/robinhood_chains_tokenized_stocks_jump_fivefold/ |
| r/kava_platform | 2026-06-11 | 1 | 0 | 📈 Franklin Templeton Connects Stablecoins to Tokenized Money Market Funds 24/7 | https://www.reddit.com/r/kava_platform/comments/1u36mtx/franklin_templeton_connects_stablecoins_to/ |
| r/KCEX | 2026-06-05 | 2 | 0 | Narrative Breadth Scorecard: 80+ Crypto Coins Across AI, DeFi, Meme, RWA, Gaming, L1, and Infra | https://www.reddit.com/r/KCEX/comments/1txu2dh/narrative_breadth_scorecard_80_crypto_coins/ |
| r/KCEX | 2026-05-30 | 2 | 0 | Cross-Sector Crypto Trader Plan: AI, DeFi, Memes, L1s, RWA, Gaming, Privacy, and Stablecoin Signals | https://www.reddit.com/r/KCEX/comments/1tschx9/crosssector_crypto_trader_plan_ai_defi_memes_l1s/ |
| r/KCEX | 2026-05-25 | 1 | 1 | Sector Rotation Map: L1s, RWA, AI, DeFi, Memes, and Store-of-Value Plays / May 25, 2026 | https://www.reddit.com/r/KCEX/comments/1tnomla/sector_rotation_map_l1s_rwa_ai_defi_memes_and/ |
| r/KCEX | 2026-05-21 | 1 | 2 | KCEX Crypto Market Update 🧩 Sector Deep Dive: Finding the Alpha in AI, RWA, Privacy, and DeFi / 2026-05-21 🔬 | https://www.reddit.com/r/KCEX/comments/1tjdhns/kcex_crypto_market_update_sector_deep_dive/ |
| r/Keep_Track | 2025-02-11 | 5965 | 239 | The coup is underway: Elon Musk's playbook to destroy the federal government | https://www.reddit.com/r/Keep_Track/comments/1imx4pv/the_coup_is_underway_elon_musks_playbook_to/ |
| r/keeta | 2026-04-01 | 54 | 14 | Keeta releases 26 stablecoins, FX liquidity, tokenized treasuries, and a Visa Direct Anchor | https://www.reddit.com/r/keeta/comments/1s95jrg/keeta_releases_26_stablecoins_fx_liquidity/ |
| r/KnowFreak | 2021-11-09 | 1 | 0 | Centrifuge (CFG) Crypto Profile And Details | https://www.reddit.com/r/KnowFreak/comments/qq9z4i/centrifuge_cfg_crypto_profile_and_details/ |
| r/kotekli | 2025-02-19 | 1 | 0 | Core Foundation & Maple Finance Dive into Bitcoin Staking with Yield-Bearing Token | https://www.reddit.com/r/kotekli/comments/1itgtim/core_foundation_maple_finance_dive_into_bitcoin/ |
| r/kotekli | 2025-02-18 | 1 | 0 | Core Foundation & Maple Finance Dive into Bitcoin Staking with Yield-Bearing Token | https://www.reddit.com/r/kotekli/comments/1ismrc4/core_foundation_maple_finance_dive_into_bitcoin/ |
| r/Kraken | 2026-03-05 | 16 | 8 | xStocks Remain Largest Provider of Tokenized Equities, Surpass $25 Billion in Total Transaction Volume | https://www.reddit.com/r/Kraken/comments/1rlspuc/xstocks_remain_largest_provider_of_tokenized/ |
| r/KrakenSupport | 2025-01-16 | 10 | 25 | Understanding the EU Travel Rule: Why Your Funds May Be on Hold and How to Resolve It Quickly | https://www.reddit.com/r/KrakenSupport/comments/1i2pk6u/understanding_the_eu_travel_rule_why_your_funds/ |
| r/kucoin | 2024-06-24 | 3 | 1 | Arbitrum to diversify $4.5M worth of ARB to Ondo Finance’s USDY | https://www.reddit.com/r/kucoin/comments/1dnbzar/arbitrum_to_diversify_45m_worth_of_arb_to_ondo/ |
| r/Landlord | 2026-07-20 | 0 | 6 | [Landlord-US-NJ] The Digital Twin and Tokenization Wave: Are We Moving Toward a "Conditional Digital Asset" Model for Real Estate? | https://www.reddit.com/r/Landlord/comments/1v1io6v/landlordusnj_the_digital_twin_and_tokenization/ |
| r/Layer1RWA | 2025-05-29 | 1 | 1 | Which Layer-1 Will Dominate RWA Tokenization? | https://www.reddit.com/r/Layer1RWA/comments/1kyna2n/which_layer1_will_dominate_rwa_tokenization/ |
| r/literaciafinanceira | 2025-07-01 | 17 | 19 | Robinhood lançou ações e ETFs (US) em formato token na Europa 🇪🇺 | https://www.reddit.com/r/literaciafinanceira/comments/1lp4em5/robinhood_lançou_ações_e_etfs_us_em_formato_token/ |
| r/london | 2025-08-30 | 3952 | 497 | Racist attack on my women's football team in Islington | https://www.reddit.com/r/london/comments/1n498pz/racist_attack_on_my_womens_football_team_in/ |
| r/MakerDAO | 2020-04-27 | 28 | 5 | Centrifuge Tinlake: We've just submitted two completely new collateral types for inclusion in MCD | https://www.reddit.com/r/MakerDAO/comments/g98f5t/centrifuge_tinlake_weve_just_submitted_two/ |
| r/MakerDAO | 2021-09-03 | 10 | 0 | [AMA] A Technical Dive Into Centrifuge and Tinlake With Lea, Lucas, and Martin | https://www.reddit.com/r/MakerDAO/comments/phagun/ama_a_technical_dive_into_centrifuge_and_tinlake/ |
| r/MakerDAO | 2021-06-17 | 5 | 4 | June 30 - AMA with Lea, Lucas, and Martin of Centrifuge and the Tinlake Team | https://www.reddit.com/r/MakerDAO/comments/o207cv/june_30_ama_with_lea_lucas_and_martin_of/ |
| r/MakerDAO | 2021-06-30 | 4 | 0 | AMA with Centrifuge at 19:00 UTC today! (6/30) | https://www.reddit.com/r/MakerDAO/comments/oaycr5/ama_with_centrifuge_at_1900_utc_today_630/ |
| r/malluactressqueen | 2026-07-13 | 28 | 25 | Annamma fans ondo ivide | https://www.reddit.com/r/malluactressqueen/comments/1uv5j2s/annamma_fans_ondo_ivide/ |
| r/MalluCelebKambi | 2026-06-07 | 31 | 32 | Actress, influnecers കുണ്ടി/കുണ്ടിത്തുള optionally തീട്ടം addicts ondo | https://www.reddit.com/r/MalluCelebKambi/comments/1tzg8hx/actress_influnecers_കണടകണടതതള_optionally_തടട/ |
| r/MANTRAChainIO | 2025-02-18 | 11 | 6 | Thesis for $OM Mantra | https://www.reddit.com/r/MANTRAChainIO/comments/1isbbo2/thesis_for_om_mantra/ |
| r/marcusgoldfinch | 2025-10-10 | 1 | 0 | $Based Scam Crypto by Marcus Goldfinch/ George News. Not a surprise. | https://www.reddit.com/r/marcusgoldfinch/comments/1o3ezem/based_scam_crypto_by_marcus_goldfinch_george_news/ |
| r/marketing | 2024-07-23 | 2 | 2 | Seeking advice - how to reach accredited investors? | https://www.reddit.com/r/marketing/comments/1eaia9k/seeking_advice_how_to_reach_accredited_investors/ |
| r/Markets_xyz | 2026-02-18 | 5 | 0 | Whale's Epic PAXG Short Nets $429K Profit – Tops Markets.xyz Leaderboard Amid Gold Volatility! | https://www.reddit.com/r/Markets_xyz/comments/1r7qt3a/whales_epic_paxg_short_nets_429k_profit_tops/ |
| r/MarketVibe | 2026-07-13 | 2 | 0 | BlackRock’s tokenized BUIDL fund on Avalanche C-Chain surged 105% in a week, adding $436M to surpass $900M in network AUM. Launched in March 2024, the vehicle's total assets across all chains now stand at roughly $2.87B, reinforcing its position as a top institutional RWA product. | https://www.reddit.com/r/MarketVibe/comments/1uve46t/blackrocks_tokenized_buidl_fund_on_avalanche/ |
| r/MarketVibe | 2026-07-30 | 2 | 0 | The number of unique tokenized stock holders jumped 76% in July to 973K, driven by the launch of Robinhood Chain. Reaching 338K holders in under a month, the ecosystem rapidly became the top network for tokenized equities, signaling deeper crypto integration. | https://www.reddit.com/r/MarketVibe/comments/1vaut54/the_number_of_unique_tokenized_stock_holders/ |
| r/MarketVibe | 2026-02-26 | 1 | 0 | Wall Street is gobbling up DeFi. BlackRock is stacking UNI for its BUIDL fund on Uniswap, while Apollo is backing Morpho with a 90M token buy-in for on-chain lending. Even Jupiter secured $35M directly in JUP. The suits aren't just watching anymore - they're front-running the entire ecosystem. | https://www.reddit.com/r/MarketVibe/comments/1rfnpyl/wall_street_is_gobbling_up_defi_blackrock_is/ |
| r/MarketVibe | 2026-07-23 | 1 | 0 | Real World Assets now make up nearly 35% of on-chain perp volume in Q3 2026, up from just 0.16% late last year. Trading volume exploded over 10,000%, hitting $118B in June across 652 markets, solidifying RWA as a primary growth driver for crypto derivatives. | https://www.reddit.com/r/MarketVibe/comments/1v4bvu1/real_world_assets_now_make_up_nearly_35_of/ |
| r/MarketVibe | 2026-06-28 | 1 | 0 | CryptoQuant's CEO says exchanges are turning into RWA hubs. Binance's average RWA perp volume already beats most mid-to-low cap altcoins. As demand for smaller alts fades, the market is splitting between major legacy coins and surging institutional interest in tokenized real-world assets. | https://www.reddit.com/r/MarketVibe/comments/1uhuyxr/cryptoquants_ceo_says_exchanges_are_turning_into/ |
| r/mauerstrassenwetten | 2025-07-10 | 44 | 10 | Robinhood - OpenAI Tokens | https://www.reddit.com/r/mauerstrassenwetten/comments/1lw65yj/robinhood_openai_tokens/ |
| r/mcp | 2026-06-17 | 1 | 1 | zkproofport-ai – Zero-knowledge proof generation MCP server. AI agents can prove identity claims (Coinbase KYC, Country, Google OIDC, Google Workspace, Microsoft 365) without revealing personal data. | https://www.reddit.com/r/mcp/comments/1u85w8r/zkproofportai_zeroknowledge_proof_generation_mcp/ |
| r/megaETH | 2025-10-30 | 7 | 1 | MegaETH ICO or Monad airdrop | https://www.reddit.com/r/megaETH/comments/1ojt8hr/megaeth_ico_or_monad_airdrop/ |
| r/Memecoinhub | 2025-10-15 | 2 | 3 | Eligible for the Monad airdrop? | https://www.reddit.com/r/Memecoinhub/comments/1o7e21u/eligible_for_the_monad_airdrop/ |
| r/memedreamers | 2025-06-24 | 7 | 0 | DeFi Development Corp to Tokenize Shares via Kraken and xStocks on Solana | https://www.reddit.com/r/memedreamers/comments/1lix6ks/defi_development_corp_to_tokenize_shares_via/ |
| r/MEXCReferralCodes | 2026-07-06 | 1 | 0 | MEXC Promo - AVAX SOL Perpetual Setups: Long/Short RWA Rotation Watchlist Map | https://www.reddit.com/r/MEXCReferralCodes/comments/1uou8r0/mexc_promo_avax_sol_perpetual_setups_longshort/ |
| r/MEXCReferralCodes | 2026-07-13 | 1 | 0 | MEXC Global: BNB XRP Perpetual Setups: Long/Short Stablecoin and Macro Flows | https://www.reddit.com/r/MEXCReferralCodes/comments/1uvj3u5/mexc_global_bnb_xrp_perpetual_setups_longshort/ |
| r/MEXCReferralCodes | 2026-05-21 | 1 | 1 | KCEX Crypto Market Update 🧩 Sector Deep Dive: Finding the Alpha in AI, RWA, Privacy, and DeFi / 2026-05-21 🔬 | https://www.reddit.com/r/MEXCReferralCodes/comments/1tjdj7m/kcex_crypto_market_update_sector_deep_dive/ |
| r/Midnight | 2026-05-18 | 11 | 1 | Midnight LIVE: Privacy, Compliance and the Future of Institutional Blockchain Adoption w/ TRM Labs - Midnight | https://www.reddit.com/r/Midnight/comments/1tgyuze/midnight_live_privacy_compliance_and_the_future/ |
| r/MinaProtocol | 2023-05-16 | 25 | 3 | Introducing Lumina — the first decentralized exchange built on Mina Protocol. Lumina leverages Mina’s unique tech stack to offer a zkKYC-enabled, enterprise-ready DEX. The future of private, compliant, and scalable DeFi is coming soon! | https://www.reddit.com/r/MinaProtocol/comments/13jkzke/introducing_lumina_the_first_decentralized/ |
| r/Monad | 2026-01-24 | 54 | 7 | Why Monad Exists | https://www.reddit.com/r/Monad/comments/1qltoxx/why_monad_exists/ |
| r/Monad | 2025-10-27 | 38 | 41 | Monad Airdrop Allocation Reveal starts tomorrow | https://www.reddit.com/r/Monad/comments/1ohk1ge/monad_airdrop_allocation_reveal_starts_tomorrow/ |
| r/Monad | 2025-10-09 | 37 | 23 | There's no airdrop checker for Monad. | https://www.reddit.com/r/Monad/comments/1o1rht0/theres_no_airdrop_checker_for_monad/ |
| r/Monad | 2025-10-06 | 37 | 8 | Monad is the best upcoming L1 in the blockchain world | https://www.reddit.com/r/Monad/comments/1nzzfy2/monad_is_the_best_upcoming_l1_in_the_blockchain/ |
| r/Monad | 2026-03-18 | 33 | 8 | Monad is joining Mastercard’s Crypto Partner Program, which will bring its onchain infrastructure into a trusted, global payments network | https://www.reddit.com/r/Monad/comments/1rxcwfr/monad_is_joining_mastercards_crypto_partner/ |
| r/Monad | 2025-07-15 | 28 | 10 | Gmonad! Monad changed their twitter handle from monad_xyz to monad. I think mainnet is coming very soon! | https://www.reddit.com/r/Monad/comments/1m0h7gr/gmonad_monad_changed_their_twitter_handle_from/ |
| r/Monad | 2025-10-03 | 23 | 27 | Monad airdrop Claim Confirmed to be 51% lodging | https://www.reddit.com/r/Monad/comments/1nwut5r/monad_airdrop_claim_confirmed_to_be_51_lodging/ |
| r/Monad | 2026-06-18 | 22 | 14 | Monad Is Building in the Silence, and Everyone Will Pretend They Saw It Coming. | https://www.reddit.com/r/Monad/comments/1u9i7si/monad_is_building_in_the_silence_and_everyone/ |
| r/Monad | 2025-10-09 | 21 | 12 | Hearing monad airdrop fcfs rumors? Here’s what’s real and how to stay safe before mainnet. don’t get scammed! | https://www.reddit.com/r/Monad/comments/1o23lct/hearing_monad_airdrop_fcfs_rumors_heres_whats/ |
| r/Monad | 2025-10-30 | 21 | 34 | thoughts on the monad airdrop | https://www.reddit.com/r/Monad/comments/1ok7fzo/thoughts_on_the_monad_airdrop/ |
| r/Monad | 2026-04-11 | 21 | 26 | Will monad hit 1$ what you think? | https://www.reddit.com/r/Monad/comments/1si5vm2/will_monad_hit_1_what_you_think/ |
| r/Monad | 2025-12-22 | 19 | 3 | Couple of thoughts on Monad not even a month in, the noise, the shakeout, and what Monad Mainnet actually means | https://www.reddit.com/r/Monad/comments/1pt2eft/couple_of_thoughts_on_monad_not_even_a_month_in/ |
| r/Monad | 2026-03-25 | 18 | 10 | Why Monad Exists (And Why You Should Care) | https://www.reddit.com/r/Monad/comments/1s3ng73/why_monad_exists_and_why_you_should_care/ |
| r/Monad | 2026-02-16 | 16 | 10 | The Monad Airdrop Narrative vs Reality | https://www.reddit.com/r/Monad/comments/1r6chwa/the_monad_airdrop_narrative_vs_reality/ |
| r/Monad | 2025-10-30 | 16 | 19 | Monad Airdrop Allocation for so-called TG OG community | https://www.reddit.com/r/Monad/comments/1ojqtmn/monad_airdrop_allocation_for_socalled_tg_og/ |
| r/Monad | 2025-10-22 | 16 | 12 | The journey doesn't end with the airdrop Monad's mainnet launch is just the beginning. Expect a surprise trading stack and top tier providers on day one. | https://www.reddit.com/r/Monad/comments/1od4d7z/the_journey_doesnt_end_with_the_airdrop_monads/ |
| r/Monad | 2026-07-06 | 14 | 15 | Thoughts on monad here ? | https://www.reddit.com/r/Monad/comments/1upc0zp/thoughts_on_monad_here/ |
| r/Monad | 2026-04-29 | 13 | 13 | The worst case for Monad isn't failing. It's becoming "the chain everyone agrees is impressive but nobody defaults to" | https://www.reddit.com/r/Monad/comments/1sz90pw/the_worst_case_for_monad_isnt_failing_its/ |
| r/Monad | 2025-11-10 | 12 | 7 | Planning on buying MON on Coinbase? Here’s Your Game Plan Before Monad Mainnet Goes Live | https://www.reddit.com/r/Monad/comments/1otj5bu/planning_on_buying_mon_on_coinbase_heres_your/ |
| r/Monad | 2025-10-05 | 12 | 7 | Monad testnet current status | https://www.reddit.com/r/Monad/comments/1nyfnnm/monad_testnet_current_status/ |
| r/Monad | 2025-10-28 | 12 | 23 | The Monad airdrop reveal is now live for those who choose to participate | https://www.reddit.com/r/Monad/comments/1oibk3s/the_monad_airdrop_reveal_is_now_live_for_those/ |
| r/Monad | 2025-10-10 | 12 | 10 | Lmao, I am 4th person to find this Monad Airdrop claim web! | https://www.reddit.com/r/Monad/comments/1o3bfji/lmao_i_am_4th_person_to_find_this_monad_airdrop/ |
| r/Monad | 2026-06-05 | 12 | 8 | Solid Mastercard and MON collaboration status, qualifications, and incubating opportunities…Enjoy! | https://www.reddit.com/r/Monad/comments/1txfac9/solid_mastercard_and_mon_collaboration_status/ |
| r/Monad | 2026-03-13 | 11 | 6 | Solid report of apps, activity, liquidity and integrated partnerships…currently moving throughout Monads infrastructure…It’s impressive! | https://www.reddit.com/r/Monad/comments/1rsk3h9/solid_report_of_apps_activity_liquidity_and/ |
| r/Monad | 2025-10-29 | 10 | 10 | If You Missed the Monad Airdrop, Read This Before You Rage | https://www.reddit.com/r/Monad/comments/1oj7ecm/if_you_missed_the_monad_airdrop_read_this_before/ |
| r/Monad | 2025-09-09 | 10 | 8 | Skrumpet testnet holders received around $900 in free rewards today from Switchboard, the first ever Monad testnet NFT eligible for an airdrop. Still fading Monad?? | https://www.reddit.com/r/Monad/comments/1nci2dy/skrumpet_testnet_holders_received_around_900_in/ |
| r/Monad | 2025-10-23 | 10 | 1 | Participating in the Early Reveal on October 28th does not affect your Monad allocation. And don’t forget to claim your Airdrop before November 3rd if you don’t it will close forever. | https://www.reddit.com/r/Monad/comments/1oea6dm/participating_in_the_early_reveal_on_october_28th/ |
| r/Monad | 2026-06-15 | 10 | 44 | give me your most brutally honest feedback about Monad | https://www.reddit.com/r/Monad/comments/1u6im1i/give_me_your_most_brutally_honest_feedback_about/ |
| r/Monad | 2025-06-29 | 9 | 3 | The future has never been clearer. Enjoy last days of Monad testnet. Mainnet is next chapter ⨀ | https://www.reddit.com/r/Monad/comments/1lnb8pv/the_future_has_never_been_clearer_enjoy_last_days/ |
| r/Monad | 2025-10-17 | 9 | 14 | To the winners and losers of the Monad Airdrop Claim | https://www.reddit.com/r/Monad/comments/1o9g6w8/to_the_winners_and_losers_of_the_monad_airdrop/ |
| r/Monad | 2025-10-15 | 9 | 11 | Monad airdrop checker is live — ineligible 😞 | https://www.reddit.com/r/Monad/comments/1o74oln/monad_airdrop_checker_is_live_ineligible/ |
| r/Monad | 2026-05-20 | 9 | 3 | More Institutional Partnerships taking root upon Monad…Good stuff, I didn’t see this before, and didn’t see any posts about it, surprising it wasn’t broadcasted better…so here it is…. | https://www.reddit.com/r/Monad/comments/1tid419/more_institutional_partnerships_taking_root_upon/ |
| r/Monad | 2025-10-04 | 8 | 1 | Monad Testnet Nears 3 Billion Transactions Ahead of Mainnet 🚀 | https://www.reddit.com/r/Monad/comments/1ny27am/monad_testnet_nears_3_billion_transactions_ahead/ |
| r/Monad | 2025-10-07 | 7 | 1 | Will the NFT meta comeback with Monad mainnet? | https://www.reddit.com/r/Monad/comments/1o0evee/will_the_nft_meta_comeback_with_monad_mainnet/ |
| r/Monad | 2025-02-24 | 7 | 4 | Monad Testnet  Surprisingly Fast  Decentralized ?  My Take | https://www.reddit.com/r/Monad/comments/1ix3rz9/monad_testnet_surprisingly_fast_decentralized_my/ |
| r/Monad | 2025-03-10 | 7 | 2 | current minting of nft for today -1) https://app.bigint.co/bigint-nads/  2) https://magiceden.io/mint-terminal/monad-testnet/0xf92197613fbafd582132c8fe13d9b427b1b02b1b 3) https://magiceden.io/mint-terminal/monad-testnet/0xb03b60818fd7f391e2e02c2c41a61cff86e4f3f5  4) https://faucet.nerzo.xyz/monad | https://www.reddit.com/r/Monad/comments/1j7xd1m/current_minting_of_nft_for_today_1/ |
| r/Monad | 2025-11-06 | 6 | 4 | Need honest feedback — Should I continue building this non-custodial yield optimizer for Monad mainnet? | https://www.reddit.com/r/Monad/comments/1oq8a6l/need_honest_feedback_should_i_continue_building/ |
| r/Monad | 2025-02-23 | 6 | 5 | My Experience with the Monad Testnet | https://www.reddit.com/r/Monad/comments/1iwo43t/my_experience_with_the_monad_testnet/ |
| r/Monad | 2025-05-19 | 5 | 2 | In your opinion what are or should be the main remaining goals, objectives and roadblocks remaining that the Monad team should be looking to achieve before moving on to Mainnet? | https://www.reddit.com/r/Monad/comments/1kqejr4/in_your_opinion_what_are_or_should_be_the_main/ |
| r/Monad | 2025-10-03 | 5 | 3 | Monad airdrop claim 51% | https://www.reddit.com/r/Monad/comments/1nwszkd/monad_airdrop_claim_51/ |
| r/Monad | 2025-07-29 | 4 | 9 | Monad’s Ongoing Audit: Why It Matters, What’s Next, and When We Can Expect Mainnet | https://www.reddit.com/r/Monad/comments/1mcjuvx/monads_ongoing_audit_why_it_matters_whats_next/ |
| r/Monad | 2025-03-01 | 4 | 2 | What is Monad & Where to Claim Testnet Tokens?                                         MONdegens lets talk about it! | https://www.reddit.com/r/Monad/comments/1j194jl/what_is_monad_where_to_claim_testnet_tokens/ |
| r/Monad | 2025-10-10 | 4 | 7 | 🧩 Possible Monad Airdrop Mechanics, Let’s Break It Down | https://www.reddit.com/r/Monad/comments/1o37ivf/possible_monad_airdrop_mechanics_lets_break_it/ |
| r/Monad | 2025-11-12 | 4 | 0 | Monad Mainnet Launch: Official Date, MON Token Listing, and Airdrop Details | https://www.reddit.com/r/Monad/comments/1ovh4t7/monad_mainnet_launch_official_date_mon_token/ |
| r/Monad | 2025-10-10 | 4 | 2 | Speculasion ¡¡¡¡¡¡¡¡ Gmonad and good claim the best testnet its Monad superfast parallel EVM. October 14th, the claim portal is only intended for registering wallets eligible for the Monad airdrop, as there will be tasks there. Dios Mioooooooooooooo elegible Gmonad | https://www.reddit.com/r/Monad/comments/1o3fycn/speculasion_gmonad_and_good_claim_the_best/ |
| r/Monad | 2025-10-06 | 3 | 4 | Here are few things you should already be doing on Monad Testnet | https://www.reddit.com/r/Monad/comments/1nzkafg/here_are_few_things_you_should_already_be_doing/ |
| r/Monad | 2025-09-16 | 3 | 0 | Monad Announces Major Feature Release on Testnet-2 | https://www.reddit.com/r/Monad/comments/1nirmc5/monad_announces_major_feature_release_on_testnet2/ |
| r/Monad | 2025-08-30 | 3 | 0 | ALL IN ONE! Monad mainnet launch will be the biggest you’ve ever seen in history. | https://www.reddit.com/r/Monad/comments/1n3z502/all_in_one_monad_mainnet_launch_will_be_the/ |
| r/Monad | 2025-10-23 | 3 | 12 | How much do you think Monad Airdrop will pay and Avg User? | https://www.reddit.com/r/Monad/comments/1oe53jw/how_much_do_you_think_monad_airdrop_will_pay_and/ |
| r/Monad | 2025-10-06 | 3 | 4 | Did you make it in Monad airdrop list?? | https://www.reddit.com/r/Monad/comments/1nzpm0m/did_you_make_it_in_monad_airdrop_list/ |
| r/Monad | 2025-10-02 | 3 | 4 | MONAD AIRDROP | https://www.reddit.com/r/Monad/comments/1nwbso9/monad_airdrop/ |
| r/Monad | 2025-10-07 | 2 | 7 | Monad is just a teaser in Testnet | https://www.reddit.com/r/Monad/comments/1o06dvv/monad_is_just_a_teaser_in_testnet/ |
| r/Monad | 2025-10-03 | 2 | 2 | Tried Zona on Monad Testnet Here’s My Honest Feedback | https://www.reddit.com/r/Monad/comments/1nwwh0e/tried_zona_on_monad_testnet_heres_my_honest/ |
| r/Monad | 2025-10-08 | 2 | 1 | Sometimes I forget how quickly time flies. Before, I could only wait for the @monad testnet to launch on February 19th, and now we're on the verge of mainnet. It's been a long journey, but it's been so rewarding to see the progress so far 😭💫 | https://www.reddit.com/r/Monad/comments/1o0yiqq/sometimes_i_forget_how_quickly_time_flies_before/ |
| r/Monad | 2025-08-01 | 2 | 2 | The Big Question Everyone's Asking: Will Monad Airdrop on Mainnet? 🧐 | https://www.reddit.com/r/Monad/comments/1mf7iy4/the_big_question_everyones_asking_will_monad/ |
| r/Monad | 2025-02-26 | 2 | 0 | Monad Testnet Info | https://www.reddit.com/r/Monad/comments/1iyf375/monad_testnet_info/ |
| r/Monad | 2025-02-22 | 2 | 0 | MONAD TESTNET LIVE | https://www.reddit.com/r/Monad/comments/1ivasy9/monad_testnet_live/ |
| r/Monad | 2025-10-09 | 2 | 8 | Monad airdrop will be FCFS: | https://www.reddit.com/r/Monad/comments/1o22aiq/monad_airdrop_will_be_fcfs/ |
| r/Monad | 2025-10-06 | 2 | 5 | First Monad Cards and Now Airdrop Lists | https://www.reddit.com/r/Monad/comments/1nzunnc/first_monad_cards_and_now_airdrop_lists/ |
| r/Monad | 2025-10-14 | 2 | 3 | The Monad Airdrop Claim Isn’t Just a Drop, It’s a Moment | https://www.reddit.com/r/Monad/comments/1o6qjbx/the_monad_airdrop_claim_isnt_just_a_drop_its_a/ |
| r/Monad | 2025-08-23 | 2 | 6 | Monad TGE airdrop | https://www.reddit.com/r/Monad/comments/1mxwpv4/monad_tge_airdrop/ |
| r/Monad | 2025-10-10 | 2 | 1 | Monad Airdrop Claim Opens Oct 14 | https://www.reddit.com/r/Monad/comments/1o2w5ai/monad_airdrop_claim_opens_oct_14/ |
| r/Monad | 2025-10-08 | 1 | 1 | Monad mainnet 98% done. Without Full every discord roles and not a card holder, just a testnet user and sbt holder. Will I gonna make it? | https://www.reddit.com/r/Monad/comments/1o1dvsp/monad_mainnet_98_done_without_full_every_discord/ |
| r/Monad | 2025-10-09 | 1 | 5 | MONAD AIRDROP | https://www.reddit.com/r/Monad/comments/1o223p5/monad_airdrop/ |
| r/Monad | 2025-10-12 | 1 | 1 | KeoneHD built Monad not for today, but for the future. His vision is far-reaching, and Monad has grown rapidly because of it. But without a loyal community, a big vision means nothing. If you only come for the airdrop, you'll quickly be forgotten 🥲 Now's the time to build, not just watch 😉 | https://www.reddit.com/r/Monad/comments/1o4td4t/keonehd_built_monad_not_for_today_but_for_the/ |
| r/Monad | 2025-10-17 | 0 | 2 | Monad’s Airdrop Claim Was Actually the Smartest Move Yet | https://www.reddit.com/r/Monad/comments/1o9347w/monads_airdrop_claim_was_actually_the_smartest/ |
| r/MoneyDiariesACTIVE | 2025-12-08 | 278 | 218 | I’m a 38-year-old mom of 2 who makes $500K/yr in tech (~$1M HHI). Last week I had a light work week, a low key Thanksgiving, and started sleep training our 10-month old baby. | https://www.reddit.com/r/MoneyDiariesACTIVE/comments/1phdif6/im_a_38yearold_mom_of_2_who_makes_500kyr_in_tech/ |
| r/MPLfinance | 2025-06-12 | 4 | 1 | I’m loving this chart for Maple Finance | https://www.reddit.com/r/MPLfinance/comments/1l9iay8/im_loving_this_chart_for_maple_finance/ |
| r/MPLfinance | 2025-06-06 | 3 | 0 | Maple Finance expands to Solana, deploys yield-bearing stablecoin | https://www.reddit.com/r/MPLfinance/comments/1l4gopq/maple_finance_expands_to_solana_deploys/ |
| r/MPLfinance | 2025-11-20 | 2 | 1 | Bitpulse — Real-Time Risk Underwriting Engine Now Integrated with Maple Finance ($5B AUM) | https://www.reddit.com/r/MPLfinance/comments/1p1vnfk/bitpulse_realtime_risk_underwriting_engine_now/ |
| r/mumbai | 2025-10-28 | 159 | 22 | Real estate scam run by UK realty in Mumbai | https://www.reddit.com/r/mumbai/comments/1oi3m1a/real_estate_scam_run_by_uk_realty_in_mumbai/ |
| r/NBCauto | 2025-07-08 | 1 | 0 | [World] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure | https://www.reddit.com/r/NBCauto/comments/1luoz22/world_robinhood_ceo_downplays_openai_concerns_on/ |
| r/NBCauto | 2025-07-08 | 1 | 0 | [Finance] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure | https://www.reddit.com/r/NBCauto/comments/1luoui5/finance_robinhood_ceo_downplays_openai_concerns/ |
| r/NBCauto | 2025-07-08 | 1 | 0 | [Tech] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure | https://www.reddit.com/r/NBCauto/comments/1luoqpu/tech_robinhood_ceo_downplays_openai_concerns_on/ |
| r/NBCauto | 2025-07-08 | 1 | 0 | [Top Stories] - Robinhood CEO downplays OpenAI concerns on tokenized stock structure | https://www.reddit.com/r/NBCauto/comments/1luop2i/top_stories_robinhood_ceo_downplays_openai/ |
| r/NBCauto | 2025-07-07 | 1 | 0 | [Tech] - Robinhood stock tokens face scrutiny in the European Union after OpenAI warning | https://www.reddit.com/r/NBCauto/comments/1ltxc7m/tech_robinhood_stock_tokens_face_scrutiny_in_the/ |
| r/newCRYPTOlistings | 2022-02-11 | 2 | 0 | newCRYPTOlisting: Polymath (POLY) now listed on Binance | https://www.reddit.com/r/newCRYPTOlistings/comments/sptf4c/newcryptolisting_polymath_poly_now_listed_on/ |
| r/newCRYPTOlistings | 2022-02-10 | 0 | 0 | newCRYPTOlisting: Polymath (POLY) now listed on Binance | https://www.reddit.com/r/newCRYPTOlistings/comments/sp0l4d/newcryptolisting_polymath_poly_now_listed_on/ |
| r/Nexo | 2026-06-03 | 10 | 1 | What are real-world assets (RWA) in crypto? Tokenization explained. | https://www.reddit.com/r/Nexo/comments/1tvntj6/what_are_realworld_assets_rwa_in_crypto/ |
| r/Noctura_NUC | 2026-03-30 | 2 | 0 | Privacy no longer forces exile from DeFi, from institutions, from the light. It walks beside them compliant, auditable when needed, invisible when desired. NOCtura does not break the rules. It rewrites the game in a language only zero-knowledge can speak. noc-tura.io | https://www.reddit.com/r/Noctura_NUC/comments/1s7hopo/privacy_no_longer_forces_exile_from_defi_from/ |
| r/NoFilterNews | 2026-02-11 | 1 | 0 | /r/news - https://dailycryptobriefs.com/news/blackrock-buidl-uniswapx-tokenized-treasuries/ | https://www.reddit.com/r/NoFilterNews/comments/1r2divz/rnews/ |
| r/Nordic_Crypto | 2026-06-26 | 2 | 1 | Binance July 1 EU Shutdown (MiCA): What Happens and How to Move Your Crypto | https://www.reddit.com/r/Nordic_Crypto/comments/1ug85xg/binance_july_1_eu_shutdown_mica_what_happens_and/ |
| r/NovaCityCrypto | 2026-07-16 | 2 | 0 | Wer besitzt die nächste Wall Street? | https://www.reddit.com/r/NovaCityCrypto/comments/1uy2qmy/wer_besitzt_die_nächste_wall_street/ |
| r/Ohio | 2023-11-20 | 106 | 13 | According to data provided by Parcl Labs, Columbus, Cleveland, and Cincinnati ranked within the top 10 metro areas for single-family homes acquired by institutional investors over the last three months. | https://www.reddit.com/r/Ohio/comments/17zb6d8/according_to_data_provided_by_parcl_labs_columbus/ |
| r/Ondo | 2025-08-22 | 62 | 8 | Ondo launching global markets! Huge!! | https://www.reddit.com/r/Ondo/comments/1mxdka7/ondo_launching_global_markets_huge/ |
| r/Ondo | 2024-12-15 | 61 | 15 | Trump just bought Ondo 🤯 | https://www.reddit.com/r/Ondo/comments/1hf5ng4/trump_just_bought_ondo/ |
| r/Ondo | 2025-02-26 | 47 | 26 | And people are bearish?! | https://www.reddit.com/r/Ondo/comments/1iyy7br/and_people_are_bearish/ |
| r/Ondo | 2025-02-06 | 33 | 48 | OndoChain | https://www.reddit.com/r/Ondo/comments/1ij53up/ondochain/ |
| r/Ondo | 2025-08-25 | 30 | 30 | What’s the point of holding $ONDO? | https://www.reddit.com/r/Ondo/comments/1n01qr3/whats_the_point_of_holding_ondo/ |
| r/Ondo | 2025-02-15 | 27 | 57 | 🚨ONDO token removed from website | https://www.reddit.com/r/Ondo/comments/1iq9fws/ondo_token_removed_from_website/ |
| r/Ondo | 2025-06-14 | 24 | 21 | NEVER stop buying ONDO especially with its current price !! One day , everyone will wish they got in when we all did !! Within 10 years it will bring us all LIFE CHANGING MONEY I believe !! | https://www.reddit.com/r/Ondo/comments/1lawt3x/never_stop_buying_ondo_especially_with_its/ |
| r/Ondo | 2026-07-23 | 19 | 25 | I'm accumulating ONDO this summer. Great technicals and fundamentals (DTCC, SBI) | https://www.reddit.com/r/Ondo/comments/1v4bjni/im_accumulating_ondo_this_summer_great_technicals/ |
| r/Ondo | 2026-05-08 | 19 | 43 | ONDO Pump... | https://www.reddit.com/r/Ondo/comments/1t7atro/ondo_pump/ |
| r/Ondo | 2025-02-06 | 17 | 8 | ONDO CHAIN | https://www.reddit.com/r/Ondo/comments/1ij528v/ondo_chain/ |
| r/Ondo | 2026-05-01 | 17 | 16 | Future Of Ondo… | https://www.reddit.com/r/Ondo/comments/1t134jn/future_of_ondo/ |
| r/Ondo | 2026-05-15 | 12 | 42 | I was almost about to get back in the other day …why can’t people hold what they have ? Are people just trying to make a few bucks and dump ? If everyone just holds, ONDO would keep going up …why the constant selling pressure ? | https://www.reddit.com/r/Ondo/comments/1te1h6l/i_was_almost_about_to_get_back_in_the_other_day/ |
| r/Ondo | 2025-05-23 | 11 | 19 | Whats this i hear about ondo chain launching on solana | https://www.reddit.com/r/Ondo/comments/1ktda1l/whats_this_i_hear_about_ondo_chain_launching_on/ |
| r/Ondo | 2026-05-24 | 11 | 53 | Expectations | https://www.reddit.com/r/Ondo/comments/1tm0upo/expectations/ |
| r/Ondo | 2026-07-28 | 11 | 9 | Ondo reach 1 dollar | https://www.reddit.com/r/Ondo/comments/1v8mw23/ondo_reach_1_dollar/ |
| r/Ondo | 2026-05-30 | 10 | 39 | If You Had $1,000, Would You Buy HBAR or ONDO? | https://www.reddit.com/r/Ondo/comments/1ts7ihl/if_you_had_1000_would_you_buy_hbar_or_ondo/ |
| r/Ondo | 2025-10-13 | 9 | 6 | Ondo Finance Set to Hit $10? How Tokenizing U.S. Treasuries is Changing On-Chain Yield | https://www.reddit.com/r/Ondo/comments/1o5bas4/ondo_finance_set_to_hit_10_how_tokenizing_us/ |
| r/Ondo | 2025-04-06 | 9 | 3 | Thoughts on the Ondo Chain and its Future Development | https://www.reddit.com/r/Ondo/comments/1jssbtp/thoughts_on_the_ondo_chain_and_its_future/ |
| r/Ondo | 2026-06-08 | 7 | 3 | Ondo brings leveraged stock trading on-chain with Ondo Perps, live on June 9th | https://www.reddit.com/r/Ondo/comments/1u0n1xq/ondo_brings_leveraged_stock_trading_onchain_with/ |
| r/Ondo | 2025-10-04 | 5 | 5 | Okay so if today you all have to explain what ondo is to your’s kid how would you explain RWA and yeild and usdy everything.. | https://www.reddit.com/r/Ondo/comments/1nxxmjm/okay_so_if_today_you_all_have_to_explain_what/ |
| r/Ondo | 2025-06-07 | 4 | 29 | I just learned a little bit about this ‘finance coin’  Maple . Up 86 percent in the past month …I hold ONDO as well ….is Maple going to pass ONDO in price soon ? And does anyone know specifics about maple ? | https://www.reddit.com/r/Ondo/comments/1l5yloh/i_just_learned_a_little_bit_about_this_finance/ |
| r/Ondo | 2025-11-10 | 3 | 5 | Is Ondo vaporware besides USDY ? | https://www.reddit.com/r/Ondo/comments/1othj1a/is_ondo_vaporware_besides_usdy/ |
| r/Ondo | 2026-01-31 | 2 | 3 | ONDO slides despite USDY launch on Sei as token unlock weighs on price | https://www.reddit.com/r/Ondo/comments/1qrzo0x/ondo_slides_despite_usdy_launch_on_sei_as_token/ |
| r/Ondo | 2025-02-06 | 0 | 8 | Ondo chain | https://www.reddit.com/r/Ondo/comments/1ij7223/ondo_chain/ |
| r/OneTX | 2026-07-24 | 4 | 2 | The Amazon of Tokenization: What TX Is Actually Building | https://www.reddit.com/r/OneTX/comments/1v5oxi9/the_amazon_of_tokenization_what_tx_is_actually/ |
| r/opendoor | 2026-02-14 | 151 | 40 | Parcl Projects Crushing Guidance | https://www.reddit.com/r/opendoor/comments/1r4wkwt/parcl_projects_crushing_guidance/ |
| r/opendoor | 2025-10-27 | 117 | 25 | Larry Fink says "we’re just at the beginning of the tokenization of all assets, from real estate to equities and bonds." | https://www.reddit.com/r/opendoor/comments/1oh60tn/larry_fink_says_were_just_at_the_beginning_of_the/ |
| r/opendoor | 2025-11-07 | 102 | 75 | Tokenization of Real Estate | https://www.reddit.com/r/opendoor/comments/1or64lw/tokenization_of_real_estate/ |
| r/opendoor | 2026-01-27 | 93 | 11 | PROFIT on PROFIT - Parcl Labs Estimates | https://www.reddit.com/r/opendoor/comments/1qopay1/profit_on_profit_parcl_labs_estimates/ |
| r/opendoor | 2025-11-07 | 75 | 38 | Kaz on real estate tokenization - starts at 1:04 in the video | https://www.reddit.com/r/opendoor/comments/1oqpb8s/kaz_on_real_estate_tokenization_starts_at_104_in/ |
| r/opensea | 2022-02-14 | 170 | 42 | Saiyan / Kyc Completed / Staking / Nft Launchpad / De-Fi Wallet + Integrations with DApps / Featured on Yahoo Finance & MarketWatch / saiyantoken.com | https://www.reddit.com/r/opensea/comments/ssftjv/saiyan_kyc_completed_staking_nft_launchpad_defi/ |
| r/PakStartups | 2026-05-10 | 0 | 14 | Real Estate Tokenization Post (Part 2) | https://www.reddit.com/r/PakStartups/comments/1t9msdx/real_estate_tokenization_post_part_2/ |
| r/parclco | 2022-01-13 | 142 | 24 | Welcome to the Parcl Community! Say hello below! | https://www.reddit.com/r/parclco/comments/s344ik/welcome_to_the_parcl_community_say_hello_below/ |
| r/parclco | 2024-12-15 | 5 | 4 | Parcl Price Prediction 2024 - 2025: Will PRCL Price Hit $5 In Q1 of Next Year? | https://www.reddit.com/r/parclco/comments/1herrd9/parcl_price_prediction_2024_2025_will_prcl_price/ |
| r/ParclReport | 2021-11-11 | 118 | 23 | r/ParclReport Lounge | https://www.reddit.com/r/ParclReport/comments/qrvtkf/rparclreport_lounge/ |
| r/PAWTechnology | 2025-08-15 | 15 | 1 | Why PAW Chain is Built for Institutional and Retail DeFi Adoption | https://www.reddit.com/r/PAWTechnology/comments/1mqw9fr/why_paw_chain_is_built_for_institutional_and/ |
| r/PaxHistoria | 2026-05-04 | 7 | 6 | the game crashed every time i tried to go forward to the next event and then it took my tokens and then crashed and forced me to do it again now i lost 90 present of my coin because it's broken | https://www.reddit.com/r/PaxHistoria/comments/1t3tgj6/the_game_crashed_every_time_i_tried_to_go_forward/ |
| r/pennystocks_No_Rules | 2025-05-20 | 1 | 0 | TrustNFT.io Launches Beta to Protect Accredited Investors After Coinbase Breach Exposes Massive KYC Risk | https://www.reddit.com/r/pennystocks_No_Rules/comments/1kr7bk1/trustnftio_launches_beta_to_protect_accredited/ |
| r/PersonalFinanceCanada | 2022-09-25 | 12708 | 1017 | Real Estate Buyers, Your Realtor Doesn't Care About What's Best For You. READ THIS. | https://www.reddit.com/r/PersonalFinanceCanada/comments/xnlz5x/real_estate_buyers_your_realtor_doesnt_care_about/ |
| r/pettyrevenge | 2024-11-21 | 14484 | 424 | My Landlord Learns The Importance of Keeping Your Word - and I Learn Not To Renovate a Rental Condo. | https://www.reddit.com/r/pettyrevenge/comments/1gwtztv/my_landlord_learns_the_importance_of_keeping_your/ |
| r/Phemex_Exchange | 2026-02-21 | 2 | 0 | Phemex Integrates Ondo Finance Tokenized Equities Suite 🚀 / 14 Blue-Chip Stocks & ETFs Now On-Chain | https://www.reddit.com/r/Phemex_Exchange/comments/1raejsm/phemex_integrates_ondo_finance_tokenized_equities/ |
| r/Phemex_Exchange | 2026-02-03 | 2 | 1 | Phemex TradFi Trading Competition: Trade PAXG, XAUT, and SLVON for a 70,000 USDT Prize Pool | https://www.reddit.com/r/Phemex_Exchange/comments/1qunjyu/phemex_tradfi_trading_competition_trade_paxg_xaut/ |
| r/Plume | 2019-05-09 | 12 | 39 | Plume network is super fragile | https://www.reddit.com/r/Plume/comments/bmjohz/plume_network_is_super_fragile/ |
| r/Plume | 2026-08-04 | 3 | 3 | Need help extending Plume Network | https://www.reddit.com/r/Plume/comments/1veua3v/need_help_extending_plume_network/ |
| r/Plume | 2025-07-30 | 3 | 6 | next network design after plume? | https://www.reddit.com/r/Plume/comments/1mde9oa/next_network_design_after_plume/ |
| r/Polkadot | 2025-11-12 | 23 | 0 | Blockdaemon is partnering with Polkadot Capital Group to bridge TradFi ↔ DeFi and empower institutions with compliant access to blockchain & Web3. Together, we’ll launch educational programs and frameworks for brokers, asset managers & allocators. | https://www.reddit.com/r/Polkadot/comments/1ov78tf/blockdaemon_is_partnering_with_polkadot_capital/ |
| r/Polymarket_news | 2026-05-05 | 14 | 3 | NPR went to Polymarket's "Panama HQ" - turns out it's just a law firm shared with 15+ other crypto companies (and FTX used it too) | https://www.reddit.com/r/Polymarket_news/comments/1t4r4vt/npr_went_to_polymarkets_panama_hq_turns_out_its/ |
| r/PolymathNetwork | 2019-05-17 | 22 | 4 | Polymath Has Partnered With Cardano (ADA) Founder Charles Hoskinson | https://www.reddit.com/r/PolymathNetwork/comments/bpmwoc/polymath_has_partnered_with_cardano_ada_founder/ |
| r/PolymathNetwork | 2022-02-06 | 20 | 14 | Shout-out to Europe | https://www.reddit.com/r/PolymathNetwork/comments/slzsb1/shoutout_to_europe/ |
| r/PolymathNetwork | 2018-05-14 | 19 | 11 | Trevor Koverko (CEO of PolyMath) is presenting at Consensus this week | https://www.reddit.com/r/PolymathNetwork/comments/8j9zup/trevor_koverko_ceo_of_polymath_is_presenting_at/ |
| r/PolymathNetwork | 2018-02-21 | 18 | 22 | Interview with Polymath Advisor Steven Nerayoff on the Impact of Securities Tokens | https://www.reddit.com/r/PolymathNetwork/comments/7z68tf/interview_with_polymath_advisor_steven_nerayoff/ |
| r/PolymathNetwork | 2021-10-26 | 18 | 11 | Billions in private assets could be securitized on a blockchain and sold to traders. So why haven't security tokens taken off yet? | https://www.reddit.com/r/PolymathNetwork/comments/qgdu75/billions_in_private_assets_could_be_securitized/ |
| r/PolymathNetwork | 2021-10-06 | 18 | 7 | POLYMATH F.A.Q/Resources | https://www.reddit.com/r/PolymathNetwork/comments/q2ozjh/polymath_faqresources/ |
| r/PolymathNetwork | 2018-03-23 | 15 | 16 | Questions. Could be a good project. | https://www.reddit.com/r/PolymathNetwork/comments/86oj4g/questions_could_be_a_good_project/ |
| r/PolymathNetwork | 2021-09-07 | 13 | 3 | The Polymesh Blockchain Explained | https://www.reddit.com/r/PolymathNetwork/comments/pjsjx1/the_polymesh_blockchain_explained/ |
| r/PolymathNetwork | 2021-09-09 | 13 | 7 | Summary of PolyMath Reddit Q/A from August 20th | https://www.reddit.com/r/PolymathNetwork/comments/pl39s0/summary_of_polymath_reddit_qa_from_august_20th/ |
| r/PolymathNetwork | 2021-02-23 | 12 | 9 | New to polymath and I understand how they make the tokenisation of assets easy. But where can these tokens then be traded. Does Polymesh offer a marketplace similar to Tzero? | https://www.reddit.com/r/PolymathNetwork/comments/lqd31a/new_to_polymath_and_i_understand_how_they_make/ |
| r/PolymathNetwork | 2021-10-27 | 11 | 4 | How Polymesh is solving the challenges facing security token adoption | https://www.reddit.com/r/PolymathNetwork/comments/qh1lqb/how_polymesh_is_solving_the_challenges_facing/ |
| r/PolymathNetwork | 2018-02-26 | 9 | 21 | Polinex to become another security token exchange | https://www.reddit.com/r/PolymathNetwork/comments/80gmok/polinex_to_become_another_security_token_exchange/ |
| r/PolymathNetwork | 2018-05-10 | 9 | 2 | Polymath & tZERO: The Starsky & Hutch of Security Tokens | https://www.reddit.com/r/PolymathNetwork/comments/8ij0i5/polymath_tzero_the_starsky_hutch_of_security/ |
| r/PolymathNetwork | 2018-05-02 | 6 | 7 | A good solution to security tokens, ST20 alternative - now launched a partnership with tZero | https://www.reddit.com/r/PolymathNetwork/comments/8gh28d/a_good_solution_to_security_tokens_st20/ |
| r/PolymathNetwork | 2018-05-14 | 5 | 10 | Will the poly token be used to purchase st-20 tokens for sto’s exclusively? | https://www.reddit.com/r/PolymathNetwork/comments/8j8w6a/will_the_poly_token_be_used_to_purchase_st20/ |
| r/PolymathNetwork | 2018-04-09 | 5 | 6 | What is the link between overstocks ‘Tzero’ and PolyMath? | https://www.reddit.com/r/PolymathNetwork/comments/8b089j/what_is_the_link_between_overstocks_tzero_and/ |
| r/PolymathNetwork | 2018-02-13 | 3 | 6 | Do You Think ST-20 Tokens Will Be Listed On CoinMarketCap If They Are Traded On Tzero? | https://www.reddit.com/r/PolymathNetwork/comments/7x9s4i/do_you_think_st20_tokens_will_be_listed_on/ |
| r/PolymathNetwork | 2019-04-29 | 2 | 0 | Security Token Standards Webinar - LINK TO JOIN | https://www.reddit.com/r/PolymathNetwork/comments/bitaj9/security_token_standards_webinar_link_to_join/ |
| r/PolymathNetwork | 2018-03-17 | 2 | 11 | Does blockchain-based exhanges have the capacity to manage 10.000 transactions per second, like NASDAQ? | https://www.reddit.com/r/PolymathNetwork/comments/850f7x/does_blockchainbased_exhanges_have_the_capacity/ |
| r/prisons | 2021-04-17 | 1 | 0 | Nigeria - Hunger, chains, neglect… inside Ondo correctional centre for child offenders | https://www.reddit.com/r/prisons/comments/mszq48/nigeria_hunger_chains_neglect_inside_ondo/ |
| r/PumpAndLaugh | 2025-04-16 | 2 | 0 | MANTRA CEO Proposes Burning His OM Tokens to Rebuild Trust as Price Recovers 30% 🔥 | https://www.reddit.com/r/PumpAndLaugh/comments/1k0e5ht/mantra_ceo_proposes_burning_his_om_tokens_to/ |
| r/pumps | 2026-01-03 | 3 | 6 | How to Choose the Right Pump Type for Real World Use | https://www.reddit.com/r/pumps/comments/1q2owok/how_to_choose_the_right_pump_type_for_real_world/ |
| r/pushprotocol | 2025-01-16 | 2 | 14 | Push Chain joins forces with Plume Network! | https://www.reddit.com/r/pushprotocol/comments/1i2q8or/push_chain_joins_forces_with_plume_network/ |
| r/pushprotocol | 2025-01-16 | 2 | 9 | Push Chain joins forces with Plume Network! | https://www.reddit.com/r/pushprotocol/comments/1i2q8oa/push_chain_joins_forces_with_plume_network/ |
| r/pushprotocol | 2025-01-16 | 1 | 11 | Push Chain joins forces with Plume Network! | https://www.reddit.com/r/pushprotocol/comments/1i2q5en/push_chain_joins_forces_with_plume_network/ |
| r/Quantisnow | 2025-08-27 | 2 | 0 | Valour Launches Eight New ETPs on Spotlight Stock Market, Including Shiba Inu (SHIB), Pi (PI), Ondo (ONDO), Cronos (CRO), Mantle (MNT), VeChain (VET), Ethena (ENA), and Celestia (TIA) | https://www.reddit.com/r/Quantisnow/comments/1n1eism/valour_launches_eight_new_etps_on_spotlight_stock/ |
| r/Quantisnow | 2025-06-10 | 2 | 0 | Franklin Templeton Launches Patent-Pending Intraday Yield Feature on Benji Technology Platform | https://www.reddit.com/r/Quantisnow/comments/1l7y6ro/franklin_templeton_launches_patentpending/ |
| r/Quantisnow | 2025-08-28 | 1 | 0 | UPDATE -- Valour Launches Eight New ETPs on Spotlight Stock Market, Including Shiba Inu (SHIB), Pi (PI), Ondo (ONDO), Cronos (CRO), Mantle (MNT), VeChain (VET), Ethena (ENA), and Celestia (TIA) | https://www.reddit.com/r/Quantisnow/comments/1n21k33/update_valour_launches_eight_new_etps_on/ |
| r/Quantisnow | 2025-11-24 | 1 | 0 | Ondo Invests $25 Million in Figure's $YLDS Stablecoin to Power OUSG and Expand Tokenized Treasury Yield | https://www.reddit.com/r/Quantisnow/comments/1p5hur4/ondo_invests_25_million_in_figures_ylds/ |
| r/Quantisnow | 2026-06-12 | 1 | 0 | Securitize Expands STAC, Tokenized AAA CLO Fund, to Solana | https://www.reddit.com/r/Quantisnow/comments/1u3uouo/securitize_expands_stac_tokenized_aaa_clo_fund_to/ |
| r/Quantisnow | 2025-11-12 | 1 | 0 | Franklin Templeton's Benji Technology Platform Expands to Canton Network | https://www.reddit.com/r/Quantisnow/comments/1ov5yu9/franklin_templetons_benji_technology_platform/ |
| r/Quantisnow | 2025-06-17 | 1 | 0 | Mercurity Fintech Partners with Franklin Templeton to Advance Real-World Asset Tokenization with BENJI Tokens and FOBXX Fund | https://www.reddit.com/r/Quantisnow/comments/1ldmkjd/mercurity_fintech_partners_with_franklin/ |
| r/Quantisnow | 2026-03-24 | 1 | 0 | CIMG Announces Memorandum of Understanding with Bedrock to Explore Compliant Institutional DeFi, Focused on BTC Liquid Staking | https://www.reddit.com/r/Quantisnow/comments/1s2dwso/cimg_announces_memorandum_of_understanding_with/ |
| r/Quantisnow | 2026-02-04 | 1 | 0 | DeFi Technologies Announces Venture Portfolio Company Stablecorp's Selection of VersaBank as Custodian for QCAD Digital Trust, Advancing Canada's First Compliant CAD Stablecoin | https://www.reddit.com/r/Quantisnow/comments/1qvncnn/defi_technologies_announces_venture_portfolio/ |
| r/Quantisnow | 2025-11-26 | 1 | 0 | DeFi Technologies Announces Landmark Milestone for Venture Portfolio Company Stablecorp as QCAD Becomes Canada's First Compliant CAD Stablecoin | https://www.reddit.com/r/Quantisnow/comments/1p76kjy/defi_technologies_announces_landmark_milestone/ |
| r/Quantisnow | 2025-06-09 | 1 | 0 | BioSig & Streamex Appoint Parcl Co-Founders Trevor Bacon and Kellan Grenier as Strategic Advisors | https://www.reddit.com/r/Quantisnow/comments/1l76d5a/biosig_streamex_appoint_parcl_cofounders_trevor/ |
| r/Quantisnow | 2026-05-11 | 1 | 0 | AIxCrypto Holdings Reports First Quarter 2026 Results; Highlights Q1 Execution Across Embodied AI, RWA Tokenization, and AI Agent Platforms | https://www.reddit.com/r/Quantisnow/comments/1taf53d/aixcrypto_holdings_reports_first_quarter_2026/ |
| r/Radix | 2023-03-17 | 30 | 21 | 1k likes and Parcl (Solana-based real estate project) will look into Radix to potentially build on | https://www.reddit.com/r/Radix/comments/11u1mm4/1k_likes_and_parcl_solanabased_real_estate/ |
| r/Ravencoin | 2018-05-12 | 8 | 1 | What Is A Security Token??? (Reading Rainbow edition! K-5th grade explanation) Polymath, BFT, TZero, &amp; Ravencoin? - By Tai Zen who need to buy a new mic! | https://www.reddit.com/r/Ravencoin/comments/8iu03c/what_is_a_security_token_reading_rainbow_edition/ |
| r/ReachClub | 2025-10-27 | 1 | 0 | Why An Accredited Investor Test Matters | https://www.reddit.com/r/ReachClub/comments/1ohaf58/why_an_accredited_investor_test_matters/ |
| r/ReachClub | 2025-10-13 | 1 | 0 | Accredited Investor Test Is A False Fix | https://www.reddit.com/r/ReachClub/comments/1o5fncq/accredited_investor_test_is_a_false_fix/ |
| r/REBubble | 2026-03-22 | 67 | 9 | Crypto Real estate firm falls apart | https://www.reddit.com/r/REBubble/comments/1s0qycl/crypto_real_estate_firm_falls_apart/ |
| r/RedditHistoryArchive | 2025-04-15 | 1 | 0 | MANTRA ($OM): The Crypto Ponzi Nobody Wants To Talk About (But I Will) | https://www.reddit.com/r/RedditHistoryArchive/comments/1jzkn59/mantra_om_the_crypto_ponzi_nobody_wants_to_talk/ |
| r/ReefDeFi | 2026-03-05 | 3 | 0 | Building Compliant DeFi: A Developer’s Guide to Permissioned Liquidity | https://www.reddit.com/r/ReefDeFi/comments/1rlgcp0/building_compliant_defi_a_developers_guide_to/ |
| r/referralcodes | 2026-07-01 | 1 | 1 | [OKX] 🔥 Huge Promo! Fully MiCA Regulated + 8% Deposit Bonus (Up to €20,000) + Free World Cup Game (Win 1 BTC) + Up to 5% Cashback Card! | https://www.reddit.com/r/referralcodes/comments/1ukjtcx/okx_huge_promo_fully_mica_regulated_8_deposit/ |
| r/Renters | 2026-05-31 | 5169 | 506 | Landlord died and he has no Will or Relatives. - UPDATE 2 (MD) | https://www.reddit.com/r/Renters/comments/1tsft1r/landlord_died_and_he_has_no_will_or_relatives/ |
| r/Ripple | 2025-01-28 | 40 | 2 | Ripple and u/OndoFinance are bringing OUSG, tokenized U.S. Treasuries to the XRP Ledger. | https://www.reddit.com/r/Ripple/comments/1ic39hf/ripple_and_uondofinance_are_bringing_ousg/ |
| r/RippleTalk | 2025-09-18 | 28 | 1 | The Trifecta: How Ripple Just Brought $1.6T Franklin Templeton Onto XRPL | https://www.reddit.com/r/RippleTalk/comments/1nk23el/the_trifecta_how_ripple_just_brought_16t_franklin/ |
| r/roastmystartup | 2026-04-21 | 4 | 6 | I built an MVP for real estate tokenization (RWA). Need a brutal roast before I drop $20k on legal fees. | https://www.reddit.com/r/roastmystartup/comments/1srumzp/i_built_an_mvp_for_real_estate_tokenization_rwa/ |
| r/RobinDoge | 2021-07-07 | 1533 | 107 | 🐶 Robin Doge 🏹 / The RobinHood of Crypto / Anti-Movement Token, Symbol of Crypto vs. Stocks / Launching soon! | https://www.reddit.com/r/RobinDoge/comments/ofim79/robin_doge_the_robinhood_of_crypto_antimovement/ |
| r/RobinhoodChainHQ | 2026-07-31 | 1 | 1 | Robinhood Chain leaderboard: the tokens actually pulling volume right now (late July 2026) | https://www.reddit.com/r/RobinhoodChainHQ/comments/1vbm4ag/robinhood_chain_leaderboard_the_tokens_actually/ |
| r/RobinhoodTrade | 2026-07-21 | 2 | 0 | PSA for anyone playing with Robinhood Chain and its tokenized stocks: the two things nobody tells you before you bridge in | https://www.reddit.com/r/RobinhoodTrade/comments/1v2qf3k/psa_for_anyone_playing_with_robinhood_chain_and/ |
| r/royalmail | 2026-06-20 | 1 | 1 | Waiting on my parcle. | https://www.reddit.com/r/royalmail/comments/1uatg5d/waiting_on_my_parcle/ |
| r/Rubic | 2025-12-11 | 2 | 0 | Still holding those ancient airdrops or dusty tokens? Swap them to Monad on Rubic, nearly anything swaps. | https://www.reddit.com/r/Rubic/comments/1pjw5a2/still_holding_those_ancient_airdrops_or_dusty/ |
| r/RWA | 2026-03-08 | 6 | 4 | To Ondo Finance Leadership | https://www.reddit.com/r/RWA/comments/1ro55v7/to_ondo_finance_leadership/ |
| r/RWA | 2026-07-15 | 3 | 0 | RWA Protocols will be the catalyst for the next Cycle, Here are some! | https://www.reddit.com/r/RWA/comments/1uwxoj4/rwa_protocols_will_be_the_catalyst_for_the_next/ |
| r/RWA | 2026-05-30 | 3 | 14 | Negative Cash Flow on RWA Real Estate? | https://www.reddit.com/r/RWA/comments/1ts30et/negative_cash_flow_on_rwa_real_estate/ |
| r/RWA | 2026-02-03 | 2 | 0 | RWA yields- Safe heaven from volatility spikes in crypto market | https://www.reddit.com/r/RWA/comments/1queusu/rwa_yields_safe_heaven_from_volatility_spikes_in/ |
| r/RWA | 2026-08-04 | 2 | 0 | RWA real estate many problems for individual investors. | https://www.reddit.com/r/RWA/comments/1vf09pb/rwa_real_estate_many_problems_for_individual/ |
| r/RWA_RealWorldAssets | 2025-11-27 | 1 | 0 | 👋 Welcome to r/RWA_RealWorldAssets - Introduce Yourself and Read First! | https://www.reddit.com/r/RWA_RealWorldAssets/comments/1p86wwc/welcome_to_rrwa_realworldassets_introduce/ |
| r/RWATimes | 2026-07-16 | 10 | 0 | Canton native stable just dropped and the campaign is worth looking at | https://www.reddit.com/r/RWATimes/comments/1uygmb5/canton_native_stable_just_dropped_and_the/ |
| r/RWATimes | 2026-07-22 | 7 | 0 | Comparing Hyperliquid, Aster, and Canborsa for tokenized stocks and commodities | https://www.reddit.com/r/RWATimes/comments/1v30wsy/comparing_hyperliquid_aster_and_canborsa_for/ |
| r/RWATimes | 2026-03-16 | 7 | 10 | Which of these ""synthetic"" plays are you watching right now? | https://www.reddit.com/r/RWATimes/comments/1rv9zxs/which_of_these_synthetic_plays_are_you_watching/ |
| r/RWATimes | 2026-04-30 | 7 | 6 | Pharos: the chain that wants to turn real finance into code | https://www.reddit.com/r/RWATimes/comments/1t05eb7/pharos_the_chain_that_wants_to_turn_real_finance/ |
| r/RWATimes | 2026-07-31 | 6 | 0 | Is combining RWAs and crypto in one interface where the market is heading? | https://www.reddit.com/r/RWATimes/comments/1vbdo3i/is_combining_rwas_and_crypto_in_one_interface/ |
| r/RWATimes | 2026-08-04 | 6 | 0 | Are tokenized equities finally becoming practical? | https://www.reddit.com/r/RWATimes/comments/1veuyag/are_tokenized_equities_finally_becoming_practical/ |
| r/RWATimes | 2026-01-12 | 3 | 3 | IMF Warns Stablecoins Could Reshape Global Payments / KuCoin | https://www.reddit.com/r/RWATimes/comments/1qafdz1/imf_warns_stablecoins_could_reshape_global/ |
| r/RWATimes | 2026-05-30 | 3 | 2 | Datavault AI (DVLT)Stock: Rises as Perpetuals Deal Advances $328M RWA Token Plans | https://www.reddit.com/r/RWATimes/comments/1trkbuz/datavault_ai_dvltstock_rises_as_perpetuals_deal/ |
| r/RWATimes | 2025-12-17 | 3 | 0 | Egan-Jones Whistleblower Builds Private-Credit Rater of His Own | https://www.reddit.com/r/RWATimes/comments/1pp1rec/eganjones_whistleblower_builds_privatecredit/ |
| r/RWATimes | 2026-05-21 | 3 | 2 | For people who hold both tokenized RWAs and traditional equities how do you actually evaluate the underlying businesses? | https://www.reddit.com/r/RWATimes/comments/1tjgpl4/for_people_who_hold_both_tokenized_rwas_and/ |
| r/RWATimes | 2026-02-12 | 2 | 7 | Anyone else curious about tokenized gold like PAXG or XAUT right now? | https://www.reddit.com/r/RWATimes/comments/1r2mf88/anyone_else_curious_about_tokenized_gold_like/ |
| r/RWATimes | 2026-03-04 | 2 | 0 | Block Street Unveils $BSB Token to Power a New Era of On-Chain Capital Markets / MEXC News | https://www.reddit.com/r/RWATimes/comments/1rklgsu/block_street_unveils_bsb_token_to_power_a_new_era/ |
| r/RWATimes | 2026-04-14 | 2 | 0 | Private credit exposure turns investors away from US life insurers | https://www.reddit.com/r/RWATimes/comments/1sl80gh/private_credit_exposure_turns_investors_away_from/ |
| r/RWATimes | 2026-03-12 | 2 | 0 | EXCLUSIVE: Beeline Launches Tokenized Home Equity Initiative With TYTL Partnership - Beeline Hold... | https://www.reddit.com/r/RWATimes/comments/1rrprur/exclusive_beeline_launches_tokenized_home_equity/ |
| r/RWATimes | 2026-03-14 | 2 | 0 | Varntix Says Crypto Investors Can Earn Up to 24% APY on Stablecoin Holdings - The Tribune | https://www.reddit.com/r/RWATimes/comments/1rtjtgg/varntix_says_crypto_investors_can_earn_up_to_24/ |
| r/RWATimes | 2026-06-06 | 2 | 0 | tZERO Expands Custody Support for Marshall Islands Sovereign Digital Bond USDM1 | https://www.reddit.com/r/RWATimes/comments/1tym7rt/tzero_expands_custody_support_for_marshall/ |
| r/RWATimes | 2026-01-24 | 2 | 0 | Gold Becomes The Whale Safe Haven As Bitcoin Takes A Back Seat | https://www.reddit.com/r/RWATimes/comments/1qltw7j/gold_becomes_the_whale_safe_haven_as_bitcoin/ |
| r/RWATimes | 2026-01-24 | 2 | 0 | How Physical Gold Becomes Tokenized PAXG | https://www.reddit.com/r/RWATimes/comments/1qlfvgx/how_physical_gold_becomes_tokenized_paxg/ |
| r/RWATimes | 2026-07-01 | 2 | 0 | Liquid Mercury Completes MiCA Disclosure for MERC, Enabling Trading Admission Across the EU - Bra... | https://www.reddit.com/r/RWATimes/comments/1ul0yci/liquid_mercury_completes_mica_disclosure_for_merc/ |
| r/RWATimes | 2026-02-27 | 2 | 0 | Tokenized Gold Protocols Thrive Amid Crypto Market Decline | https://www.reddit.com/r/RWATimes/comments/1rg0g1r/tokenized_gold_protocols_thrive_amid_crypto/ |
| r/RWATimes | 2026-01-24 | 2 | 0 | Gold Becomes The Whale Safe Haven As Bitcoin Takes A Back Seat | https://www.reddit.com/r/RWATimes/comments/1qlzxag/gold_becomes_the_whale_safe_haven_as_bitcoin/ |
| r/RWATimes | 2026-05-20 | 2 | 1 | Top AI Native RWA Tokenization Development Companies 2026 | https://www.reddit.com/r/RWATimes/comments/1tibk0c/top_ai_native_rwa_tokenization_development/ |
| r/RWATimes | 2026-03-11 | 2 | 0 | Datavault AI (NASDAQ: DVLT) CEO Nate Bradley To Present Tokenized Legacy Platform At Luminary 2026 | https://www.reddit.com/r/RWATimes/comments/1rr1l81/datavault_ai_nasdaq_dvlt_ceo_nate_bradley_to/ |
| r/RWATimes | 2026-01-20 | 2 | 0 | tZERO, North Capital creating routing network for private tokenized markets | https://www.reddit.com/r/RWATimes/comments/1qi2ko5/tzero_north_capital_creating_routing_network_for/ |
| r/RWATimes | 2026-01-30 | 2 | 6 | Tokenizing gold is about transparency and trust | https://www.reddit.com/r/RWATimes/comments/1qqz2sd/tokenizing_gold_is_about_transparency_and_trust/ |
| r/RWATimes | 2025-12-26 | 2 | 2 | Changpeng Zhao bets on stablecoin 2.0 as BNB Chain sheds ‘undervalued’ label | https://www.reddit.com/r/RWATimes/comments/1pw1yuv/changpeng_zhao_bets_on_stablecoin_20_as_bnb_chain/ |
| r/RWATimes | 2026-07-29 | 2 | 0 | Nexo Reaffirms EU Compliance | https://www.reddit.com/r/RWATimes/comments/1v9jroe/nexo_reaffirms_eu_compliance/ |
| r/RWATimes | 2025-12-24 | 2 | 1 | Mudrex CEO: Stablecoins, RWA, and AI Will Drive Cryptocurrency Growth in 2026 | https://www.reddit.com/r/RWATimes/comments/1puft0m/mudrex_ceo_stablecoins_rwa_and_ai_will_drive/ |
| r/RWATimes | 2026-05-17 | 2 | 0 | Saudi Arabia Moves Trillion-Dollar Economy Onchain via $12.5B Tokenization Push | https://www.reddit.com/r/RWATimes/comments/1tg22w2/saudi_arabia_moves_trilliondollar_economy_onchain/ |
| r/RWATimes | 2026-01-30 | 2 | 1 | Why Build on RWA Tokenization Platforms Instead of Custom Protocols in 2026? | https://www.reddit.com/r/RWATimes/comments/1qrekbd/why_build_on_rwa_tokenization_platforms_instead/ |
| r/RWATimes | 2026-02-22 | 2 | 0 | Tether Gold (XAUT) Introduces Tokenized Gold Dividends for Elemental Royalty Shareholders | https://www.reddit.com/r/RWATimes/comments/1rbu9b3/tether_gold_xaut_introduces_tokenized_gold/ |
| r/RWATimes | 2026-05-26 | 2 | 0 | Prometheum says $24B tokenized securities lack distribution / MEXC News | https://www.reddit.com/r/RWATimes/comments/1tob9v7/prometheum_says_24b_tokenized_securities_lack/ |
| r/RWATimes | 2026-08-03 | 1 | 0 | BlackRock Intros Pair of Tokenized Money Market Offerings | https://www.reddit.com/r/RWATimes/comments/1vensik/blackrock_intros_pair_of_tokenized_money_market/ |
| r/RWATimes | 2026-08-03 | 1 | 0 | BlackRock (BLK) Stock Gains Momentum with Dual Tokenized Fund Debut Under GENIUS Act | https://www.reddit.com/r/RWATimes/comments/1vej7q8/blackrock_blk_stock_gains_momentum_with_dual/ |
| r/RWATimes | 2026-08-03 | 1 | 0 | BlackRock Rolls Out New Tokenized Money Market Funds Designed to Qualify as Reserve Assets Under the GENIUS Act - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1vehj1y/blackrock_rolls_out_new_tokenized_money_market/ |
| r/RWATimes | 2026-07-13 | 1 | 1 | BlackRock's BUIDL Surpasses $900M on Avalanche After 105% Weekly Surge | https://www.reddit.com/r/RWATimes/comments/1uv6558/blackrocks_buidl_surpasses_900m_on_avalanche/ |
| r/RWATimes | 2026-07-13 | 1 | 0 | BlackRock manages $2.93 billion in tokenized assets, with Ethereum leading at $1.1 billion. | https://www.reddit.com/r/RWATimes/comments/1uv9vj0/blackrock_manages_293_billion_in_tokenized_assets/ |
| r/RWATimes | 2026-07-04 | 1 | 0 | BlackRock's Strategy Shift Towards Private Markets and Tokenization | https://www.reddit.com/r/RWATimes/comments/1un7vjb/blackrocks_strategy_shift_towards_private_markets/ |
| r/RWATimes | 2026-05-14 | 1 | 0 | Grove Rolls Out $1B Credit Line to Turn BUIDL, Janus Funds Into Stablecoins Instantly | https://www.reddit.com/r/RWATimes/comments/1tdel5j/grove_rolls_out_1b_credit_line_to_turn_buidl/ |
| r/RWATimes | 2026-05-14 | 1 | 0 | 7 Best Tokenized Money Market Funds Right Now (Ranked by Yield, Liquidity and AUM) | https://www.reddit.com/r/RWATimes/comments/1tcre4v/7_best_tokenized_money_market_funds_right_now/ |
| r/RWATimes | 2026-05-04 | 1 | 0 | BlackRock Urges OCC To Remove 20% Tokenized Reserve Cap | https://www.reddit.com/r/RWATimes/comments/1t3cy4v/blackrock_urges_occ_to_remove_20_tokenized/ |
| r/RWATimes | 2026-05-03 | 1 | 0 | BlackRock Presses OCC to Remove 20% Cap on Tokenized Reserve Assets Rule | https://www.reddit.com/r/RWATimes/comments/1t2wmjt/blackrock_presses_occ_to_remove_20_cap_on/ |
| r/RWATimes | 2026-04-28 | 1 | 0 | BlackRock, StanChart, and OKX Launch Joint Framework for Tokenized Real-World Assets | https://www.reddit.com/r/RWATimes/comments/1sye4hz/blackrock_stanchart_and_okx_launch_joint/ |
| r/RWATimes | 2026-03-26 | 1 | 0 | BlackRock Adds Chronicle to Verify Tokenized BUIDL | https://www.reddit.com/r/RWATimes/comments/1s4i4pn/blackrock_adds_chronicle_to_verify_tokenized_buidl/ |
| r/RWATimes | 2026-03-14 | 1 | 0 | Circle USYC Overtakes BlackRock BUIDL as Largest Tokenized Treasury Fund / MEXC News | https://www.reddit.com/r/RWATimes/comments/1rtgs4n/circle_usyc_overtakes_blackrock_buidl_as_largest/ |
| r/RWATimes | 2026-02-12 | 1 | 0 | BlackRock Uniswap Move Highlights Tokenized Treasuries and DeFi Integration | https://www.reddit.com/r/RWATimes/comments/1r2lncj/blackrock_uniswap_move_highlights_tokenized/ |
| r/RWATimes | 2026-02-12 | 1 | 0 | BlackRock Lists $2.18B Tokenized Treasury Fund on Uniswap - FinanceFeeds | https://www.reddit.com/r/RWATimes/comments/1r2h3ee/blackrock_lists_218b_tokenized_treasury_fund_on/ |
| r/RWATimes | 2026-02-11 | 1 | 0 | UNI faces resistance at 20-day EMA following BlackRock's purchase and launch of BUIDL fund on Uni... | https://www.reddit.com/r/RWATimes/comments/1r271mt/uni_faces_resistance_at_20day_ema_following/ |
| r/RWATimes | 2026-02-11 | 1 | 0 | Uniswap Token Surges 13% After BlackRock BUIDL Fund Integration | https://www.reddit.com/r/RWATimes/comments/1r26n25/uniswap_token_surges_13_after_blackrock_buidl/ |
| r/RWATimes | 2026-02-11 | 1 | 0 | How Did BlackRock's DeFi Dive Send Uniswap's UNI Token Surging 13%? / Yellow.com | https://www.reddit.com/r/RWATimes/comments/1r25syp/how_did_blackrocks_defi_dive_send_uniswaps_uni/ |
| r/RWATimes | 2026-04-10 | 1 | 1 | Crypto News (Dec 2025): Stablecoin Growth, Tokenized Funds, L2 Adoption, and the New Compliance R... | https://www.reddit.com/r/RWATimes/comments/1she35u/crypto_news_dec_2025_stablecoin_growth_tokenized/ |
| r/RWATimes | 2026-08-04 | 1 | 0 | USDY Goes Live on BNB Chain, Extending Ondo’s Treasury Token Reach - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1vfm2jx/usdy_goes_live_on_bnb_chain_extending_ondos/ |
| r/RWATimes | 2026-05-12 | 1 | 1 | Ondo launches tokenized stocks cross-chain to HyperEVM, supporting 35 assets | https://www.reddit.com/r/RWATimes/comments/1tanbu8/ondo_launches_tokenized_stocks_crosschain_to/ |
| r/RWATimes | 2026-01-05 | 1 | 1 | Ondo Finance in 2025: New Chain, Regulatory Wins, Major Bank Ties & More | https://www.reddit.com/r/RWATimes/comments/1q4emak/ondo_finance_in_2025_new_chain_regulatory_wins/ |
| r/RWATimes | 2026-08-01 | 1 | 0 | Ondo Finance weighs $500M deal as RWA market hits $36B | https://www.reddit.com/r/RWATimes/comments/1vcb6kq/ondo_finance_weighs_500m_deal_as_rwa_market_hits/ |
| r/RWATimes | 2026-07-04 | 1 | 0 | Ondo Finance and Broadridge Launch Live Tokenized U.S. Securities Platform / MEXC News | https://www.reddit.com/r/RWATimes/comments/1un2fmj/ondo_finance_and_broadridge_launch_live_tokenized/ |
| r/RWATimes | 2026-06-13 | 1 | 1 | Ondo Finance hires ex-Invesco exec John Hoffman to lead expansion into tokenized investment portf... | https://www.reddit.com/r/RWATimes/comments/1u4p47c/ondo_finance_hires_exinvesco_exec_john_hoffman_to/ |
| r/RWATimes | 2026-06-13 | 1 | 1 | ONDO Finance hires former Invesco ETF chief to expand onchain products | https://www.reddit.com/r/RWATimes/comments/1u4brzx/ondo_finance_hires_former_invesco_etf_chief_to/ |
| r/RWATimes | 2026-06-12 | 1 | 1 | ONDO Finance hires former Invesco ETF chief to expand onchain products | https://www.reddit.com/r/RWATimes/comments/1u4arsj/ondo_finance_hires_former_invesco_etf_chief_to/ |
| r/RWATimes | 2026-06-11 | 1 | 0 | Top 10 Companies Leading The Tokenized Treasury Revolution In 2026 / MEXC News | https://www.reddit.com/r/RWATimes/comments/1u34rqz/top_10_companies_leading_the_tokenized_treasury/ |
| r/RWATimes | 2026-06-04 | 1 | 0 | Ondo Finance (ONDO) Price Prediction 2026, 2027–2030 / MEXC News | https://www.reddit.com/r/RWATimes/comments/1twx3l5/ondo_finance_ondo_price_prediction_2026_20272030/ |
| r/RWATimes | 2026-06-02 | 1 | 0 | Ondo Finance To Launch Perpetual Futures Platform Backed By Real-World Assets | https://www.reddit.com/r/RWATimes/comments/1tugkyo/ondo_finance_to_launch_perpetual_futures_platform/ |
| r/RWATimes | 2026-05-26 | 1 | 0 | Nathan Allman: The Story Behind Ondo Finance’s Founder | https://www.reddit.com/r/RWATimes/comments/1tod1c3/nathan_allman_the_story_behind_ondo_finances/ |
| r/RWATimes | 2026-05-22 | 1 | 0 | Ondo price jumps as token buying pressure builds | https://www.reddit.com/r/RWATimes/comments/1tkoya9/ondo_price_jumps_as_token_buying_pressure_builds/ |
| r/RWATimes | 2026-05-20 | 1 | 0 | ONDO Is Quietly Expanding Its Footprint Across Tokenized Finance | https://www.reddit.com/r/RWATimes/comments/1ti79xa/ondo_is_quietly_expanding_its_footprint_across/ |
| r/RWATimes | 2026-05-20 | 1 | 0 | Ondo Says Tokenization Is Rebuilding How Investors Access Public Markets | https://www.reddit.com/r/RWATimes/comments/1ti5jp8/ondo_says_tokenization_is_rebuilding_how/ |
| r/RWATimes | 2026-05-10 | 1 | 1 | Ondo Finance Completes First Cross-Border Tokenized U.S. Treasury Exchange with JPMorgan, Masterc... | https://www.reddit.com/r/RWATimes/comments/1t9709f/ondo_finance_completes_first_crossborder/ |
| r/RWATimes | 2026-05-19 | 1 | 0 | ONDO Token Transfers Spark Liquidity Questions Amid $1B TVL Surge | https://www.reddit.com/r/RWATimes/comments/1thf9s0/ondo_token_transfers_spark_liquidity_questions/ |
| r/RWATimes | 2026-05-09 | 1 | 1 | JPMorgan, Mastercard, Ripple and Ondo Finance pilot tokenized Treasury settlement on XRP Ledger | https://www.reddit.com/r/RWATimes/comments/1t8669p/jpmorgan_mastercard_ripple_and_ondo_finance_pilot/ |
| r/RWATimes | 2026-05-09 | 1 | 1 | XRP Ledger Settles Tokenized Treasuries Across Borders | https://www.reddit.com/r/RWATimes/comments/1t7yv4m/xrp_ledger_settles_tokenized_treasuries_across/ |
| r/RWATimes | 2026-05-17 | 1 | 0 | iShares Core MSCI EAFE ETF (Ondo Tokenized ETF) (IEFAON) Price USD Today, News, Chart & Market Cap | https://www.reddit.com/r/RWATimes/comments/1tfy18n/ishares_core_msci_eafe_etf_ondo_tokenized_etf/ |
| r/RWATimes | 2026-05-07 | 1 | 1 | Ripple, JPMorgan settle first cross-border tokenized Treasury redemption on XRP Ledger | https://www.reddit.com/r/RWATimes/comments/1t623xt/ripple_jpmorgan_settle_first_crossborder/ |
| r/RWATimes | 2026-05-07 | 1 | 1 | XRP Ledger Pilot Links Banks in Tokenized Treasury Breakthrough | https://www.reddit.com/r/RWATimes/comments/1t61a1z/xrp_ledger_pilot_links_banks_in_tokenized/ |
| r/RWATimes | 2026-05-07 | 1 | 1 | Ondo, Kinexys, Mastercard, and Ripple Complete First Cross-Border Settlement of Tokenized U.S. Tr... | https://www.reddit.com/r/RWATimes/comments/1t5xza9/ondo_kinexys_mastercard_and_ripple_complete_first/ |
| r/RWATimes | 2026-05-06 | 1 | 1 | Tokenized Treasuries on Ethereum Double to $8B in Six Months | https://www.reddit.com/r/RWATimes/comments/1t5ohpt/tokenized_treasuries_on_ethereum_double_to_8b_in/ |
| r/RWATimes | 2026-05-14 | 1 | 0 | ONDO Surpasses $2.5B TVL As Tokenized Treasuries And Stocks Drive Institutional Adoption | https://www.reddit.com/r/RWATimes/comments/1tcphy9/ondo_surpasses_25b_tvl_as_tokenized_treasuries/ |
| r/RWATimes | 2026-05-12 | 1 | 0 | Mastercard + Ripple Just Did It: Tokenized Treasuries Settled on XRP in Seconds | https://www.reddit.com/r/RWATimes/comments/1tati0x/mastercard_ripple_just_did_it_tokenized/ |
| r/RWATimes | 2026-05-05 | 1 | 0 | ONDO Token Value Hinges on Fee Switch Vote as Protocol Revenue Grows / MEXC News | https://www.reddit.com/r/RWATimes/comments/1t4rw13/ondo_token_value_hinges_on_fee_switch_vote_as/ |
| r/RWATimes | 2026-04-30 | 1 | 0 | XRPL Tokenized U.S. Treasuries Surge Eightfold to $418 Million | https://www.reddit.com/r/RWATimes/comments/1szhmy5/xrpl_tokenized_us_treasuries_surge_eightfold_to/ |
| r/RWATimes | 2026-04-23 | 1 | 0 | Tokenized US Treasury Market Cap Soars to $14B Milestone as Institutional Adoption Accelerates | https://www.reddit.com/r/RWATimes/comments/1stjlg3/tokenized_us_treasury_market_cap_soars_to_14b/ |
| r/RWATimes | 2026-05-17 | 1 | 0 | 🚀 The Titan of RWA: Why $ONDO Leads the Institutional Takeover in 2026? | https://www.reddit.com/r/RWATimes/comments/1tfikvp/the_titan_of_rwa_why_ondo_leads_the_institutional/ |
| r/RWATimes | 2026-05-16 | 1 | 0 | XRP's Institutional Scaffolding Tightens as Tokenization Trials and Senate Action Converge | https://www.reddit.com/r/RWATimes/comments/1tf20mj/xrps_institutional_scaffolding_tightens_as/ |
| r/RWATimes | 2025-12-29 | 1 | 1 | Real-World Asset Tokenization in Stablecoins: Ondo Finance and BlackRock's BUIDL Strategies | https://www.reddit.com/r/RWATimes/comments/1pyoeq8/realworld_asset_tokenization_in_stablecoins_ondo/ |
| r/RWATimes | 2026-06-07 | 1 | 1 | Examining the Divergence of Traditional and On-Chain Private Credit Markets | https://www.reddit.com/r/RWATimes/comments/1tzrso4/examining_the_divergence_of_traditional_and/ |
| r/RWATimes | 2026-06-07 | 1 | 1 | Examining the Divergence of Traditional and On-Chain Private Credit Markets | https://www.reddit.com/r/RWATimes/comments/1tzqsaj/examining_the_divergence_of_traditional_and/ |
| r/RWATimes | 2026-06-07 | 1 | 1 | The Private Credit Market Faces Challenges Amid Rising Defaults and New Alternatives | https://www.reddit.com/r/RWATimes/comments/1tz6ijr/the_private_credit_market_faces_challenges_amid/ |
| r/RWATimes | 2026-03-07 | 1 | 1 | BlackRock's $26 billion private credit fund restricts redemptions, potentially triggering a chain... | https://www.reddit.com/r/RWATimes/comments/1rn026p/blackrocks_26_billion_private_credit_fund/ |
| r/RWATimes | 2026-01-15 | 1 | 0 | Tokenized Credit and Blockchain Lending Innovation: Strategic Investment in On-Chain Private Cred... | https://www.reddit.com/r/RWATimes/comments/1qdqazw/tokenized_credit_and_blockchain_lending/ |
| r/RWATimes | 2026-06-15 | 1 | 0 | Bybit Unveils RWA Earn in Partnership With Plume and DigiFT - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1u6puwv/bybit_unveils_rwa_earn_in_partnership_with_plume/ |
| r/RWATimes | 2026-06-15 | 1 | 0 | Bybit Launches RWA Earn, Bringing Institutional Investment Opportunities On-Chain to Eligible Users | https://www.reddit.com/r/RWATimes/comments/1u6mf4s/bybit_launches_rwa_earn_bringing_institutional/ |
| r/RWATimes | 2026-04-23 | 1 | 0 | Robinhood Venture Fund's $75M Openai Stake Widens Retail Investing | https://www.reddit.com/r/RWATimes/comments/1st6yr4/robinhood_venture_funds_75m_openai_stake_widens/ |
| r/RWATimes | 2026-03-09 | 1 | 0 | Robinhood CEO Vlad Tenev on Tokenization and Prediction Markets for Everything | https://www.reddit.com/r/RWATimes/comments/1rowbpv/robinhood_ceo_vlad_tenev_on_tokenization_and/ |
| r/RWATimes | 2026-08-03 | 1 | 0 | BlackRock Files With SEC to Issue Tokenized Fund Shares on Solana | https://www.reddit.com/r/RWATimes/comments/1ves59l/blackrock_files_with_sec_to_issue_tokenized_fund/ |
| r/RWATimes | 2026-07-18 | 1 | 0 | Securitize Expands Tokenized AAA CLO Fund to Solana with $250M Ethena Allocation | https://www.reddit.com/r/RWATimes/comments/1uzruhn/securitize_expands_tokenized_aaa_clo_fund_to/ |
| r/RWATimes | 2026-06-24 | 1 | 0 | BNY Tokenized Fund FOMO: Are Asset Managers Racing to Avoid Missing the On-Chain ETF Layer? | https://www.reddit.com/r/RWATimes/comments/1ueam8w/bny_tokenized_fund_fomo_are_asset_managers_racing/ |
| r/RWATimes | 2026-06-13 | 1 | 0 | Securitize STAC Fund Expands to Solana with $250M Ethena Plan | https://www.reddit.com/r/RWATimes/comments/1u4ssrr/securitize_stac_fund_expands_to_solana_with_250m/ |
| r/RWATimes | 2026-06-03 | 1 | 0 | Securitize debuts first onchain private credit fund on TRON | https://www.reddit.com/r/RWATimes/comments/1tvkft3/securitize_debuts_first_onchain_private_credit/ |
| r/RWATimes | 2026-05-29 | 1 | 0 | VanEck's tokenized fund lands on Euler as DeFi courts Wall Street institutions | https://www.reddit.com/r/RWATimes/comments/1tr6cwr/vanecks_tokenized_fund_lands_on_euler_as_defi/ |
| r/RWATimes | 2026-05-12 | 1 | 1 | BlackRock Expands Tokenized Funds as RWA Market Surges | https://www.reddit.com/r/RWATimes/comments/1tb06hp/blackrock_expands_tokenized_funds_as_rwa_market/ |
| r/RWATimes | 2026-05-21 | 1 | 0 | Securitize Posts Record Q1 Revenue With $3.4 Billion In Tokenized Assets Under Management - Crypt... | https://www.reddit.com/r/RWATimes/comments/1tj9ovl/securitize_posts_record_q1_revenue_with_34/ |
| r/RWATimes | 2026-05-16 | 1 | 0 | BlackRock Files Two Tokenized Funds, Pushing RWA Momentum / MEXC News | https://www.reddit.com/r/RWATimes/comments/1teyext/blackrock_files_two_tokenized_funds_pushing_rwa/ |
| r/RWATimes | 2026-03-16 | 1 | 0 | Circle’s USYC Becomes Largest Tokenized Fund as Market Cap Reaches $2.3 Billion / MEXC News | https://www.reddit.com/r/RWATimes/comments/1ruyd7y/circles_usyc_becomes_largest_tokenized_fund_as/ |
| r/RWATimes | 2026-02-28 | 1 | 0 | Apollo launches tokenized private credit fund | https://www.reddit.com/r/RWATimes/comments/1rguiy3/apollo_launches_tokenized_private_credit_fund/ |
| r/RWATimes | 2026-02-05 | 1 | 1 | Chronicle Provides Proof of Asset Verification for Securitize’s Tokenized AAA CLO Fund, Bringing ... | https://www.reddit.com/r/RWATimes/comments/1qwsgk2/chronicle_provides_proof_of_asset_verification/ |
| r/RWATimes | 2026-02-05 | 1 | 1 | Chronicle Provides Proof of Asset Verification for Securitize’s Tokenized AAA CLO Fund, Bringing ... | https://www.reddit.com/r/RWATimes/comments/1qwrm29/chronicle_provides_proof_of_asset_verification/ |
| r/RWATimes | 2026-02-19 | 1 | 0 | Tokenized xStocks surpass $25 billion in total transaction volume: Kraken | https://www.reddit.com/r/RWATimes/comments/1r98tyj/tokenized_xstocks_surpass_25_billion_in_total/ |
| r/RWATimes | 2026-07-08 | 1 | 1 | Tokenized stock transfers jump 105% in a month, reaching $8.4B | https://www.reddit.com/r/RWATimes/comments/1ur8mcj/tokenized_stock_transfers_jump_105_in_a_month/ |
| r/RWATimes | 2026-06-27 | 1 | 0 | xStocks Officially Endorses NestUSD, the First DeFi Borrowing Protocol for Tokenized Equities on ... | https://www.reddit.com/r/RWATimes/comments/1uhej1t/xstocks_officially_endorses_nestusd_the_first/ |
| r/RWATimes | 2026-06-17 | 1 | 0 | SpaceX’s IPO becomes a stress test for crypto price discovery as tokenized access falls apart | https://www.reddit.com/r/RWATimes/comments/1u81tpo/spacexs_ipo_becomes_a_stress_test_for_crypto/ |
| r/RWATimes | 2026-03-29 | 1 | 0 | Chainlink (LINK) Price Prediction: RWA Tokenization Infrastructure Play as Banks Move $150T Towar... | https://www.reddit.com/r/RWATimes/comments/1s74w7b/chainlink_link_price_prediction_rwa_tokenization/ |
| r/RWATimes | 2026-07-26 | 1 | 0 | Uniswap v4 Launches Permissioned Pools for Regulated Tokenized Assets | https://www.reddit.com/r/RWATimes/comments/1v71bku/uniswap_v4_launches_permissioned_pools_for/ |
| r/RWATimes | 2026-08-01 | 1 | 0 | Polygon Powers T-REX Ledger With $100B Asset Commitment | https://www.reddit.com/r/RWATimes/comments/1vcjt7a/polygon_powers_trex_ledger_with_100b_asset/ |
| r/RWATimes | 2026-03-28 | 1 | 0 | T-REX Network and Zama Launch Institutional-Grade Confidentiality Infrastructure for RWA Tokeniza... | https://www.reddit.com/r/RWATimes/comments/1s6144s/trex_network_and_zama_launch_institutionalgrade/ |
| r/RWATimes | 2026-03-21 | 1 | 0 | We've been saying it for years: compliance can't be an afterthought in a multi-chain world. | https://www.reddit.com/r/RWATimes/comments/1s06g6u/weve_been_saying_it_for_years_compliance_cant_be/ |
| r/RWATimes | 2026-03-20 | 1 | 0 | Apex Group and Polygon Labs Back New Compliance-First Blockchain | https://www.reddit.com/r/RWATimes/comments/1ryro90/apex_group_and_polygon_labs_back_new/ |
| r/RWATimes | 2026-06-28 | 1 | 0 | Tokenized Gold Market Expands With IPO-Style Frameworks And Institutional Adoption | https://www.reddit.com/r/RWATimes/comments/1uhsk97/tokenized_gold_market_expands_with_ipostyle/ |
| r/RWATimes | 2026-05-11 | 1 | 1 | Tokenized gold volume hits $90.7B in Q1, beats all 2025 | https://www.reddit.com/r/RWATimes/comments/1t9y6i6/tokenized_gold_volume_hits_907b_in_q1_beats_all/ |
| r/RWATimes | 2026-05-18 | 1 | 0 | What Is Tokenized Gold and Why Are Billions Being Invested in It? / ForkLog | https://www.reddit.com/r/RWATimes/comments/1th2tqy/what_is_tokenized_gold_and_why_are_billions_being/ |
| r/RWATimes | 2026-04-11 | 1 | 1 | How to Buy Tokenized Gold for Your Kids Safely | https://www.reddit.com/r/RWATimes/comments/1si3gnt/how_to_buy_tokenized_gold_for_your_kids_safely/ |
| r/RWATimes | 2026-04-07 | 1 | 1 | Tokenized Gold's 2025 Breakout: A Flow Analysis | https://www.reddit.com/r/RWATimes/comments/1sf2qn3/tokenized_golds_2025_breakout_a_flow_analysis/ |
| r/RWATimes | 2026-04-03 | 1 | 0 | How to Buy Tokenized Gold | https://www.reddit.com/r/RWATimes/comments/1sb3qa5/how_to_buy_tokenized_gold/ |
| r/RWATimes | 2026-03-08 | 1 | 1 | The $4.4 Billion Battle for Digital Tokenized Gold | https://www.reddit.com/r/RWATimes/comments/1rnzbw8/the_44_billion_battle_for_digital_tokenized_gold/ |
| r/RWATimes | 2026-03-18 | 1 | 0 | Crypto News: Erik Voorhees Resumes $23.76M Tokenized Gold Buys via DeFi - The Market Periodical | https://www.reddit.com/r/RWATimes/comments/1rwqjm5/crypto_news_erik_voorhees_resumes_2376m_tokenized/ |
| r/RWATimes | 2026-02-28 | 1 | 0 | Tokenized Gold Capitalization Tops $4 Billion as Spot Approaches $5,000 | https://www.reddit.com/r/RWATimes/comments/1rgsipg/tokenized_gold_capitalization_tops_4_billion_as/ |
| r/RWATimes | 2026-02-21 | 1 | 0 | The “Digital Gold” Rush: Bitcoin Hyper Hits $31.5M Presale as Wintermute Bets $15B on Tokenized Gold | https://www.reddit.com/r/RWATimes/comments/1raupek/the_digital_gold_rush_bitcoin_hyper_hits_315m/ |
| r/RWATimes | 2026-02-21 | 1 | 0 | Tokenized Gold Booms to $5.4 Billion While Pepeto Presale Quietly Raises $7.2M With 200X Potentia... | https://www.reddit.com/r/RWATimes/comments/1ratkrp/tokenized_gold_booms_to_54_billion_while_pepeto/ |
| r/RWATimes | 2026-02-18 | 1 | 0 | Wintermute Launches Institutional OTC Trading in Tokenized Gold | https://www.reddit.com/r/RWATimes/comments/1r89e9m/wintermute_launches_institutional_otc_trading_in/ |
| r/RWATimes | 2026-02-06 | 1 | 1 | PAXG Surpasses $2 Billion Market Cap as Tokenized Gold Gains Momentum in 2026 | https://www.reddit.com/r/RWATimes/comments/1qxrrye/paxg_surpasses_2_billion_market_cap_as_tokenized/ |
| r/RWATimes | 2026-02-12 | 1 | 0 | Whale Accumulation in Tokenized Gold: A Flow-Based Analysis | https://www.reddit.com/r/RWATimes/comments/1r2pi4e/whale_accumulation_in_tokenized_gold_a_flowbased/ |
| r/RWATimes | 2026-02-10 | 1 | 0 | Tokenized Gold Yield: How to Earn Passive Income With Crypto Gold | https://www.reddit.com/r/RWATimes/comments/1r1aj9w/tokenized_gold_yield_how_to_earn_passive_income/ |
| r/RWATimes | 2026-07-06 | 1 | 0 | Ripple becomes fully MiCA-compliant after Luxembourg regulator approval | https://www.reddit.com/r/RWATimes/comments/1upaghi/ripple_becomes_fully_micacompliant_after/ |
| r/RWATimes | 2026-07-02 | 1 | 0 | Utorg Obtains MiCA License as July 1 Deadline Forces Much of the Industry Out of Europe | https://www.reddit.com/r/RWATimes/comments/1ul31nt/utorg_obtains_mica_license_as_july_1_deadline/ |
| r/RWATimes | 2026-07-01 | 1 | 0 | Utorg Secures MiCA License as July 1 Deadline Pushes Much of the Industry Out of Europe | https://www.reddit.com/r/RWATimes/comments/1ukl13p/utorg_secures_mica_license_as_july_1_deadline/ |
| r/RWATimes | 2026-06-24 | 1 | 0 | Ripple Secures MiCA License Approval to Expand Across Europe | https://www.reddit.com/r/RWATimes/comments/1ueci22/ripple_secures_mica_license_approval_to_expand/ |
| r/RWATimes | 2026-06-23 | 1 | 0 | Ripple Gets Europe’s MiCA Nod as Payments Push Moves Across EEA Markets | https://www.reddit.com/r/RWATimes/comments/1uddyqy/ripple_gets_europes_mica_nod_as_payments_push/ |
| r/RWATimes | 2026-05-28 | 1 | 0 | DefiHash Secures MiCA Authorization to Expand Regulated Stablecoin Infrastructure Across Europe -... | https://www.reddit.com/r/RWATimes/comments/1tq2j44/defihash_secures_mica_authorization_to_expand/ |
| r/RWATimes | 2026-05-31 | 1 | 1 | Crypto Token Compliance and Regulation: KYC/AML, Securities Laws, and Global Considerations for I... | https://www.reddit.com/r/RWATimes/comments/1tsl6ka/crypto_token_compliance_and_regulation_kycaml/ |
| r/RWATimes | 2026-03-21 | 1 | 0 | PA Daily News / US CFTC Releases Compliance Guidelines for Crypto and Blockchain Businesses; Gold... | https://www.reddit.com/r/RWATimes/comments/1rzxrmy/pa_daily_news_us_cftc_releases_compliance/ |
| r/RWATimes | 2026-01-14 | 1 | 0 | Stellar / 5 Real-World Zero-Knowledge Use Cases | https://www.reddit.com/r/RWATimes/comments/1qd0ubu/stellar_5_realworld_zeroknowledge_use_cases/ |
| r/RWATimes | 2026-07-18 | 1 | 0 | SCRYPT Integrates Franklin Templeton’s BENJI for On-Chain Treasury | https://www.reddit.com/r/RWATimes/comments/1uzxs86/scrypt_integrates_franklin_templetons_benji_for/ |
| r/RWATimes | 2026-06-27 | 1 | 0 | SCRYPT Integrates Franklin Templeton's BENJI to Tokenise its Treasury Operations on Swiss-License... | https://www.reddit.com/r/RWATimes/comments/1ugs1il/scrypt_integrates_franklin_templetons_benji_to/ |
| r/RWATimes | 2026-06-23 | 1 | 0 | Franklin Templeton Completes 250 Digital Acquisition to Launch Crypto Unit - FinanceFeeds | https://www.reddit.com/r/RWATimes/comments/1ud3p56/franklin_templeton_completes_250_digital/ |
| r/RWATimes | 2026-06-02 | 1 | 0 | Franklin Templeton brings BENJI tokenized fund to MoonPay | https://www.reddit.com/r/RWATimes/comments/1tv374r/franklin_templeton_brings_benji_tokenized_fund_to/ |
| r/RWATimes | 2026-05-28 | 1 | 0 | RWA Stablecoins Explode in May: BlackRock, Franklin Templeton, and the On-Chain Future | https://www.reddit.com/r/RWATimes/comments/1tpqt85/rwa_stablecoins_explode_in_may_blackrock_franklin/ |
| r/RWATimes | 2026-05-12 | 1 | 1 | Kraken Parent Payward and Franklin Templeton Partner on Tokenized Assets | https://www.reddit.com/r/RWATimes/comments/1tbieyf/kraken_parent_payward_and_franklin_templeton/ |
| r/RWATimes | 2026-05-20 | 1 | 0 | Franklin Templeton and DigiFT Advance Institutional Tokenization Through Strategic BENJI Partners... | https://www.reddit.com/r/RWATimes/comments/1tie450/franklin_templeton_and_digift_advance/ |
| r/RWATimes | 2026-05-20 | 1 | 0 | Franklin Templeton and DigiFT forge tokenization alliance | https://www.reddit.com/r/RWATimes/comments/1tiaykr/franklin_templeton_and_digift_forge_tokenization/ |
| r/RWATimes | 2026-05-15 | 1 | 0 | Payward And Franklin Templeton Announce Collaboration To Advance Tokenized Assets And Institution... | https://www.reddit.com/r/RWATimes/comments/1tdgdeb/payward_and_franklin_templeton_announce/ |
| r/RWATimes | 2026-04-01 | 1 | 0 | Franklin Templeton to Launch “Franklin Crypto” After New Acquisition | https://www.reddit.com/r/RWATimes/comments/1sa11be/franklin_templeton_to_launch_franklin_crypto/ |
| r/RWATimes | 2026-04-01 | 1 | 0 | Franklin Templeton to Launch “Franklin Crypto” After New Acquisition | https://www.reddit.com/r/RWATimes/comments/1sa0on0/franklin_templeton_to_launch_franklin_crypto/ |
| r/RWATimes | 2026-02-17 | 1 | 0 | Binance, Franklin Templeton Launch Off-Exchange Collateral Program / MEXC News | https://www.reddit.com/r/RWATimes/comments/1r6ttn1/binance_franklin_templeton_launch_offexchange/ |
| r/RWATimes | 2026-02-12 | 1 | 0 | BlackRock Launches $180B BUIDL Token, Buys UNI in DeFi Push | https://www.reddit.com/r/RWATimes/comments/1r2ne9t/blackrock_launches_180b_buidl_token_buys_uni_in/ |
| r/RWATimes | 2026-02-12 | 1 | 0 | UNI price pops as BlackRock taps Uniswap to tap liquidity for BUIDL | https://www.reddit.com/r/RWATimes/comments/1r2i3b2/uni_price_pops_as_blackrock_taps_uniswap_to_tap/ |
| r/RWATimes | 2026-02-27 | 1 | 0 | Goldfinch Crypto Surges as DeFi Lending Platform Expands / MEXC News | https://www.reddit.com/r/RWATimes/comments/1rglgie/goldfinch_crypto_surges_as_defi_lending_platform/ |
| r/RWATimes | 2026-06-27 | 1 | 0 | CASE STUDY / The GoldFinch Wind-Down and The Hard Reality of DeFi Credit in Emerging Markets / ME... | https://www.reddit.com/r/RWATimes/comments/1ugx8oi/case_study_the_goldfinch_winddown_and_the_hard/ |
| r/RWATimes | 2026-06-27 | 1 | 0 | CASE STUDY / The GoldFinch Wind-Down and The Hard Reality of DeFi Credit in Emerging Markets / ME... | https://www.reddit.com/r/RWATimes/comments/1ugw81l/case_study_the_goldfinch_winddown_and_the_hard/ |
| r/RWATimes | 2026-06-23 | 1 | 0 | Goldfinch set to shutter Prime after community vote backs wind-down proposal | https://www.reddit.com/r/RWATimes/comments/1udohvk/goldfinch_set_to_shutter_prime_after_community/ |
| r/RWATimes | 2026-02-27 | 1 | 0 | Pi Network’s Next-Gen DeFi and DEX: Verified KYC Solutions, Liquidity Pools, and Community-Led Fi... | https://www.reddit.com/r/RWATimes/comments/1rfzy8x/pi_networks_nextgen_defi_and_dex_verified_kyc/ |
| r/RWATimes | 2025-12-19 | 1 | 0 | Maple Finance CEO says tokenization will follow S-curve | https://www.reddit.com/r/RWATimes/comments/1pqs62u/maple_finance_ceo_says_tokenization_will_follow/ |
| r/RWATimes | 2026-04-14 | 1 | 0 | Plume Network Expands Real World Asset Integration Amid 2026 DeFi Shift | https://www.reddit.com/r/RWATimes/comments/1skz9ys/plume_network_expands_real_world_asset/ |
| r/RWATimes | 2026-05-20 | 1 | 0 | The Rise of Private Credit and the Need for Flexible Loan Servicing / MEXC News | https://www.reddit.com/r/RWATimes/comments/1timl67/the_rise_of_private_credit_and_the_need_for/ |
| r/RWATimes | 2026-07-31 | 1 | 0 | Robinhood stock rebounds as Bernstein sees 80% upside | https://www.reddit.com/r/RWATimes/comments/1vc1zcj/robinhood_stock_rebounds_as_bernstein_sees_80/ |
| r/RWATimes | 2026-07-29 | 1 | 0 | Robinhood Chain tops Solana in daily tokenized stock trading volume, hitting $29.7M. | https://www.reddit.com/r/RWATimes/comments/1v9n4hb/robinhood_chain_tops_solana_in_daily_tokenized/ |
| r/RWATimes | 2026-07-28 | 1 | 0 | Tokenized Stocks See 56% Growth in Three Months: How Can Crypto Solve Liquidity Fragmentation? | https://www.reddit.com/r/RWATimes/comments/1v9c8z9/tokenized_stocks_see_56_growth_in_three_months/ |
| r/RWATimes | 2026-07-28 | 1 | 0 | Tokenized stocks reach 752K holders as Robinhood leads | https://www.reddit.com/r/RWATimes/comments/1v8jhba/tokenized_stocks_reach_752k_holders_as_robinhood/ |
| r/RWATimes | 2026-07-31 | 1 | 0 | RWA Perpetuals Reach 99.2% of Bitcoin Volume Across Hyperliquid and Binance - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1vbxjgo/rwa_perpetuals_reach_992_of_bitcoin_volume_across/ |
| r/RWATimes | 2026-07-22 | 1 | 0 | Solana Tokenized Asset Volume Hits $5.8 Billion in Record Quarter Amid RWA Surge - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1v3abwn/solana_tokenized_asset_volume_hits_58_billion_in/ |
| r/RWATimes | 2026-07-13 | 1 | 0 | What Is USOH Crypto? The New Solana Energy Token Sparking RWA Investment Buzz | https://www.reddit.com/r/RWATimes/comments/1uve02f/what_is_usoh_crypto_the_new_solana_energy_token/ |
| r/RWATimes | 2026-07-05 | 1 | 0 | China's Seven-Association Crypto Ban Expands to Stablecoins and RWA - But the Real Story Is the C... | https://www.reddit.com/r/RWATimes/comments/1uo04d1/chinas_sevenassociation_crypto_ban_expands_to/ |
| r/RWATimes | 2026-06-26 | 1 | 0 | Crypto Exchanges Are Becoming RWA Exchanges, CryptoQuant’s Ki Young Ju Says - FinanceFeeds | https://www.reddit.com/r/RWATimes/comments/1ufwvpi/crypto_exchanges_are_becoming_rwa_exchanges/ |
| r/RWATimes | 2026-05-29 | 1 | 0 | Orca Launches Permissioned RWA Trading Infrastructure With Streamex - Crypto Economy | https://www.reddit.com/r/RWATimes/comments/1tqtsiu/orca_launches_permissioned_rwa_trading/ |
| r/RWATimes | 2026-05-27 | 1 | 0 | Cryptocurrencies Price Prediction: Bitcoin, RWA & Crypto – European Wrap 27 May | https://www.reddit.com/r/RWATimes/comments/1tpmox8/cryptocurrencies_price_prediction_bitcoin_rwa/ |
| r/RWATimes | 2026-06-13 | 1 | 0 | Zimbabwe Brings Crypto Firms Under RBZ Oversight in New AML Rules | https://www.reddit.com/r/RWATimes/comments/1u551ty/zimbabwe_brings_crypto_firms_under_rbz_oversight/ |
| r/RWATimes | 2026-05-08 | 1 | 1 | South Korea tightens rules on overseas crypto transfers | https://www.reddit.com/r/RWATimes/comments/1t78ezo/south_korea_tightens_rules_on_overseas_crypto/ |
| r/RWATimes | 2026-02-05 | 1 | 1 | Ondo Expands Tokenized Treasuries to Sei With USDY Launch | https://www.reddit.com/r/RWATimes/comments/1qwdvqu/ondo_expands_tokenized_treasuries_to_sei_with/ |
| r/RWATimes | 2026-08-04 | 1 | 0 | USDY Is Now Live on BNB Chain | https://www.reddit.com/r/RWATimes/comments/1vfb6ju/usdy_is_now_live_on_bnb_chain/ |
| r/RWATimes | 2025-12-16 | 1 | 0 | JPMorgan Launches JPMD Deposit Token on Coinbase’s Base for Instant Payments | https://www.reddit.com/r/RWATimes/comments/1pnva2r/jpmorgan_launches_jpmd_deposit_token_on_coinbases/ |
| r/RWATimes | 2026-03-12 | 1 | 0 | US Treasury’s crypto playbook puts digital identity at the center | https://www.reddit.com/r/RWATimes/comments/1rrp506/us_treasurys_crypto_playbook_puts_digital/ |
| r/RWATimes | 2025-12-11 | 1 | 0 | Revolutionary Move: dYdX Launches Solana Spot Trading for U.S. Users | https://www.reddit.com/r/RWATimes/comments/1pjzme1/revolutionary_move_dydx_launches_solana_spot/ |
| r/RWATimes | 2026-03-08 | 1 | 1 | Los activos tokenizados cuadruplican su valor durante el último año | https://www.reddit.com/r/RWATimes/comments/1rofkan/los_activos_tokenizados_cuadruplican_su_valor/ |
| r/RWATimes | 2026-08-03 | 1 | 0 | Pi Network's Biggest Challenge Is Not Technology, But Regulation Why Compliance | https://www.reddit.com/r/RWATimes/comments/1ve4eg4/pi_networks_biggest_challenge_is_not_technology/ |
| r/RWATimes | 2025-12-08 | 1 | 0 | Unpacking the Lag: Why Banks Haven't Fully Embraced XRP Yet as 2025 Closes | https://www.reddit.com/r/RWATimes/comments/1ph8v96/unpacking_the_lag_why_banks_havent_fully_embraced/ |
| r/RWATimes | 2026-05-24 | 1 | 0 | GENIUS Act Drives Robust Stablecoin Compliance Framework 2026 | https://www.reddit.com/r/RWATimes/comments/1tlytp5/genius_act_drives_robust_stablecoin_compliance/ |
| r/RWATimes | 2025-12-29 | 1 | 0 | Avoiding the Misclassification Trap in Crypto Startups | https://www.reddit.com/r/RWATimes/comments/1pydta6/avoiding_the_misclassification_trap_in_crypto/ |
| r/RWATimes | 2026-03-19 | 1 | 0 | Flow Traders Launches 24/7 OTC Desk for Tokenized Assets / MEXC News | https://www.reddit.com/r/RWATimes/comments/1ry7nkn/flow_traders_launches_247_otc_desk_for_tokenized/ |
| r/RWATimes | 2025-12-15 | 1 | 0 | How One Regulation Could Reshape Every Crypto Exchange and End Years of Legal Guesswork - CryptoNexa | https://www.reddit.com/r/RWATimes/comments/1pn3hhf/how_one_regulation_could_reshape_every_crypto/ |
| r/RWATimes | 2026-08-01 | 1 | 0 | Resumen NFT: de entradas para el Mundial a vacas tokenizadas en la blockchain | https://www.reddit.com/r/RWATimes/comments/1vces7m/resumen_nft_de_entradas_para_el_mundial_a_vacas/ |
| r/RWATimes | 2026-03-17 | 1 | 0 | SEC Chair Signals Tokenized Markets Could Arrive Within a Few Years | https://www.reddit.com/r/RWATimes/comments/1rvrxlh/sec_chair_signals_tokenized_markets_could_arrive/ |
| r/RWATimes | 2026-02-20 | 1 | 1 | ZKsync Prividium: Banks' Secret Blockchain Weapon Revealed | https://www.reddit.com/r/RWATimes/comments/1r9xzy9/zksync_prividium_banks_secret_blockchain_weapon/ |
| r/RWATimes | 2026-05-28 | 1 | 0 | Polymarket Eyes KYC as Global Regulation Tightens on Prediction Platforms | https://www.reddit.com/r/RWATimes/comments/1tq43p5/polymarket_eyes_kyc_as_global_regulation_tightens/ |
| r/RWATimes | 2025-12-16 | 1 | 1 | “Privacy Is Not a Crime”: Crypto Leaders Challenge SEC at Surveillance Roundtable | https://www.reddit.com/r/RWATimes/comments/1pnxbjv/privacy_is_not_a_crime_crypto_leaders_challenge/ |
| r/RWATimes | 2026-03-03 | 1 | 0 | Comunidades de Bitcoin ya pueden tener su propio exchange sin KYC | https://www.reddit.com/r/RWATimes/comments/1rjvz7f/comunidades_de_bitcoin_ya_pueden_tener_su_propio/ |
| r/RWATimes | 2026-01-01 | 1 | 0 | Stablecoins Poised for Remarkable Global Finance Integration in 2025, a16z Crypto Reports | https://www.reddit.com/r/RWATimes/comments/1q1iy46/stablecoins_poised_for_remarkable_global_finance/ |
| r/RWATimes | 2026-07-10 | 1 | 1 | Real Estate - Hashcashconsultants | https://www.reddit.com/r/RWATimes/comments/1usoiy9/real_estate_hashcashconsultants/ |
| r/RWATimes | 2026-05-24 | 1 | 0 | GENIUS Act Drives Robust Stablecoin Compliance Framework 2026 | https://www.reddit.com/r/RWATimes/comments/1tm03le/genius_act_drives_robust_stablecoin_compliance/ |
| r/RWATimes | 2026-04-22 | 1 | 0 | 12 European Banks Partner With Fireblocks For Qivalis Euro Stablecoin | https://www.reddit.com/r/RWATimes/comments/1ssjq8j/12_european_banks_partner_with_fireblocks_for/ |
| r/SaaS | 2025-08-30 | 2 | 8 | Will AI Replace the "Inside Sales Agent" (ISA) in Real Estate? | https://www.reddit.com/r/SaaS/comments/1n3udxx/will_ai_replace_the_inside_sales_agent_isa_in/ |
| r/Sandmark | 2026-07-10 | 5 | 0 | Why Is Japan's Largest Trust Bank Building a Tokenized Money Market Fund on Ethereum? | https://www.reddit.com/r/Sandmark/comments/1usgky8/why_is_japans_largest_trust_bank_building_a/ |
| r/SAtechnews | 2026-02-12 | 1 | 0 | Uniswap Labs and Securitize Collaborate to Unlock Liquidity Options for BlackRock’s BUIDL | https://www.reddit.com/r/SAtechnews/comments/1r2r92j/uniswap_labs_and_securitize_collaborate_to_unlock/ |
| r/Satoshi_club | 2025-02-06 | 2 | 0 | Ondo Finance announced Ondo Chain, a permissioned Layer 1 aimed at bringing institutional-grade financial markets onchain.  Features include staking tokenized RWAs and native omnichain bridging for seamless transfers.  Finance is moving onchain. | https://www.reddit.com/r/Satoshi_club/comments/1ij5j0k/ondo_finance_announced_ondo_chain_a_permissioned/ |
| r/SatoshiStreetBets | 2021-10-21 | 1 | 4 | Polymesh - A blockchain for securities. | https://www.reddit.com/r/SatoshiStreetBets/comments/qcwngn/polymesh_a_blockchain_for_securities/ |
| r/SBETInvestors | 2026-05-27 | 3 | 0 | Compliance & Risk Frameworks: The DeFi Accounting Playbook - DAYS Miami 2026 | https://www.reddit.com/r/SBETInvestors/comments/1tpan24/compliance_risk_frameworks_the_defi_accounting/ |
| r/scimmieinborsa | 2025-04-13 | 7 | 6 | Mantra (OM) rugpull | https://www.reddit.com/r/scimmieinborsa/comments/1jygoui/mantra_om_rugpull/ |
| r/SECZ | 2026-05-22 | 8 | 1 | Moody’s AAA Rating for BlackRock Tokenized Fund Signal a Bigger Shift,  Securitize Is Positioned at the Center of It | https://www.reddit.com/r/SECZ/comments/1tkpcpf/moodys_aaa_rating_for_blackrock_tokenized_fund/ |
| r/SECZ | 2026-05-20 | 8 | 0 | BlackRock’s Latest SEC Filing Signals Growing Institutional Confidence in Securitize and Tokenized Finance | https://www.reddit.com/r/SECZ/comments/1tiuuqh/blackrocks_latest_sec_filing_signals_growing/ |
| r/SECZ | 2026-06-03 | 8 | 13 | Securitize CEO: Tokenization Is About Rebuilding Financial Infrastructure. | https://www.reddit.com/r/SECZ/comments/1tvuthv/securitize_ceo_tokenization_is_about_rebuilding/ |
| r/SECZ | 2026-05-29 | 8 | 1 | Securitize Reports Record Revenue as Institutional Tokenization Activity Accelerates | https://www.reddit.com/r/SECZ/comments/1tr500k/securitize_reports_record_revenue_as/ |
| r/SECZ | 2026-04-23 | 7 | 0 | Sharing the first half of the Securitize COO interview (tokenization, NYSE partnership, SECZ SPAC) | https://www.reddit.com/r/SECZ/comments/1stt7b0/sharing_the_first_half_of_the_securitize_coo/ |
| r/SECZ | 2026-06-03 | 6 | 0 | Securitize's latest move highlights where tokenization may be heading next. | https://www.reddit.com/r/SECZ/comments/1tvuhrt/securitizes_latest_move_highlights_where/ |
| r/SECZ | 2026-06-02 | 5 | 5 | Securitize Launches Private Credit Fund on TRON Blockchain | https://www.reddit.com/r/SECZ/comments/1tux436/securitize_launches_private_credit_fund_on_tron/ |
| r/SECZ | 2026-04-17 | 5 | 0 | Securitize Co-founder and CEO explains tokenization in plain terms (Wolf Financial X Spaces clip) | https://www.reddit.com/r/SECZ/comments/1snl9v3/securitize_cofounder_and_ceo_explains/ |
| r/SECZstock | 2026-02-16 | 2 | 0 | Uniswap Labs and Securitize Collaborate to Unlock Liquidity Options for BlackRock’s BUIDL | https://www.reddit.com/r/SECZstock/comments/1r6h3re/uniswap_labs_and_securitize_collaborate_to_unlock/ |
| r/SECZstock | 2026-05-12 | 1 | 0 | BlackRock Files for New Tokenized Fund With SEC, Taps Securitize Again | https://www.reddit.com/r/SECZstock/comments/1tbf3nb/blackrock_files_for_new_tokenized_fund_with_sec/ |
| r/sgcrypto | 2024-09-06 | 9 | 15 | Coinbase Staking - Accredited Investor | https://www.reddit.com/r/sgcrypto/comments/1fa8gkz/coinbase_staking_accredited_investor/ |
| r/Sheepy_crypto | 2026-06-19 | 1 | 0 | Crypto payments have a regulation problem. That might be ending. | https://www.reddit.com/r/Sheepy_crypto/comments/1u9zjoa/crypto_payments_have_a_regulation_problem_that/ |
| r/shitcoinmoonshots | 2025-03-19 | 8 | 6 | When the Mass Sell-Off of MANTRA Will Be Too Late: Crypto Market Risks in 2025 | https://www.reddit.com/r/shitcoinmoonshots/comments/1jfaavf/when_the_mass_selloff_of_mantra_will_be_too_late/ |
| r/singapore | 2024-09-17 | 13 | 4 | DBS to roll out more crypto offerings for institutional and accredited investors | https://www.reddit.com/r/singapore/comments/1fiwrv2/dbs_to_roll_out_more_crypto_offerings_for/ |
| r/singaporejobs | 2020-04-10 | 2 | 0 | [HIRING] Compliance Officer at Rio DeFi | https://www.reddit.com/r/singaporejobs/comments/fydi9b/hiring_compliance_officer_at_rio_defi/ |
| r/SmartCredit_io | 2024-11-20 | 2 | 0 | The first-ever Shariah-compliant Web3 DeFi platform  | https://www.reddit.com/r/SmartCredit_io/comments/1gvt7te/the_firstever_shariahcompliant_web3_defi_platform/ |
| r/SmartEconomyPodcast | 2025-04-15 | 2 | 0 | Daily Digest (4/14): Visa joins USDG, Strategy acquires 3,459 $BTC, SEC roundtable discusses "temp fix" for registration, Nova Labs settles w/ SEC, $ETH devs eye Fusaka fork, Chronicle Labs to distribute $1b @SkyEcosystem assets, Crypto Punks whale tax woes, and $OM crash. | https://www.reddit.com/r/SmartEconomyPodcast/comments/1jzw2pl/daily_digest_414_visa_joins_usdg_strategy/ |
| r/Sneakers | 2025-08-14 | 1 | 0 | Anyone ever dealt with Parcl? | https://www.reddit.com/r/Sneakers/comments/1mq27zj/anyone_ever_dealt_with_parcl/ |
| r/solana | 2025-09-01 | 787 | 71 | USD1 Is Now Live On Solana | https://www.reddit.com/r/solana/comments/1n5o2ho/usd1_is_now_live_on_solana/ |
| r/solana | 2025-07-02 | 291 | 102 | You can now trade SPY (S&P500) on Solana. 🤯 | https://www.reddit.com/r/solana/comments/1lpnexy/you_can_now_trade_spy_sp500_on_solana/ |
| r/solana | 2024-03-22 | 191 | 260 | Shitcoins are fully taking over the SOLANA ecosystem | https://www.reddit.com/r/solana/comments/1bky94b/shitcoins_are_fully_taking_over_the_solana/ |
| r/solana | 2021-10-29 | 130 | 44 | Easy way to get SOL USDC WITHOUT KYC... Check this | https://www.reddit.com/r/solana/comments/qi2h5y/easy_way_to_get_sol_usdc_without_kyc_check_this/ |
| r/solana | 2024-10-23 | 103 | 71 | Best Way to Swap ETH for SOL? | https://www.reddit.com/r/solana/comments/1ga5tlj/best_way_to_swap_eth_for_sol/ |
| r/solana | 2026-07-17 | 90 | 25 | Solana is the fastest-growing chain for RWA, with average MoM growth reaching 233.58% | https://www.reddit.com/r/solana/comments/1uz1zsi/solana_is_the_fastestgrowing_chain_for_rwa_with/ |
| r/solana | 2026-07-03 | 86 | 15 | Solana's RWA ecosystem hit a new ATH: $3.4B+ in total value | https://www.reddit.com/r/solana/comments/1um95uj/solanas_rwa_ecosystem_hit_a_new_ath_34b_in_total/ |
| r/solana | 2026-06-14 | 81 | 21 | Total RWA Value On Solana Hits $2.95B | https://www.reddit.com/r/solana/comments/1u5n1le/total_rwa_value_on_solana_hits_295b/ |
| r/solana | 2025-02-15 | 70 | 72 | HODL your Solana don’t sell for memes | https://www.reddit.com/r/solana/comments/1iq3tcl/hodl_your_solana_dont_sell_for_memes/ |
| r/solana | 2025-07-10 | 69 | 40 | How do you see tokenized stocks performing on Solana long-term? | https://www.reddit.com/r/solana/comments/1lw3676/how_do_you_see_tokenized_stocks_performing_on/ |
| r/solana | 2026-06-21 | 61 | 27 | Solana just did $1B+ in tokenized equities volume in a single week. That's not just a flex, it's a signal. | https://www.reddit.com/r/solana/comments/1ubw7yd/solana_just_did_1b_in_tokenized_equities_volume/ |
| r/solana | 2024-05-06 | 53 | 32 | How to go from SOL-> BTC | https://www.reddit.com/r/solana/comments/1clj1jy/how_to_go_from_sol_btc/ |
| r/solana | 2021-08-09 | 51 | 5 | FYI...Solana Listed On Mandala Exchange w/ full Binance liquidity and no KYC up to 2 BTC | https://www.reddit.com/r/solana/comments/p1cfgi/fyisolana_listed_on_mandala_exchange_w_full/ |
| r/solana | 2026-06-19 | 49 | 16 | Solana Is Now The #1 Network When It Comes To RWA Holders, Recording 284,542 People Holding RWA Products | https://www.reddit.com/r/solana/comments/1uafo1y/solana_is_now_the_1_network_when_it_comes_to_rwa/ |
| r/solana | 2026-07-08 | 48 | 11 | Solana pulled in ~$1B in net RWA flows over the last 30 days | https://www.reddit.com/r/solana/comments/1uqslmp/solana_pulled_in_1b_in_net_rwa_flows_over_the/ |
| r/solana | 2025-05-11 | 43 | 72 | Sell crypto for Fiat without KYC? | https://www.reddit.com/r/solana/comments/1kk02aq/sell_crypto_for_fiat_without_kyc/ |
| r/solana | 2026-03-22 | 41 | 6 | Solana is the second largest chain for Blackrock's BUIDL tokenised money market fund | https://www.reddit.com/r/solana/comments/1s0j4sp/solana_is_the_second_largest_chain_for_blackrocks/ |
| r/solana | 2025-07-03 | 41 | 31 | Solana’s Xstocks just hit $7.73M volume | https://www.reddit.com/r/solana/comments/1lqlr6i/solanas_xstocks_just_hit_773m_volume/ |
| r/solana | 2025-10-12 | 39 | 8 | YYAI - Airwa coin exchange. | https://www.reddit.com/r/solana/comments/1o4ebma/yyai_airwa_coin_exchange/ |
| r/solana | 2026-05-20 | 36 | 7 | Messari’s State of Solana Q1 2026 report | https://www.reddit.com/r/solana/comments/1tig0e4/messaris_state_of_solana_q1_2026_report/ |
| r/solana | 2023-04-18 | 35 | 5 | Solana will be a top performer in the next months. Change my mind | https://www.reddit.com/r/solana/comments/12r6caw/solana_will_be_a_top_performer_in_the_next_months/ |
| r/solana | 2025-07-11 | 35 | 9 | Good news: decentralized exchanges won’t be required to KYC users anymore | https://www.reddit.com/r/solana/comments/1lxge46/good_news_decentralized_exchanges_wont_be/ |
| r/solana | 2025-10-16 | 33 | 10 | World's First Spot Solana ETF Launches in Hong Kong Today | https://www.reddit.com/r/solana/comments/1o805xq/worlds_first_spot_solana_etf_launches_in_hong/ |
| r/solana | 2026-06-27 | 33 | 2 | 🚨SOLANA RWAS NEW ALL TIME HIGH AT $3.18B! | https://www.reddit.com/r/solana/comments/1uh86x3/solana_rwas_new_all_time_high_at_318b/ |
| r/solana | 2023-09-19 | 31 | 11 | Solana validator invites for additional benefits. Could it be scam or not? | https://www.reddit.com/r/solana/comments/16mce0j/solana_validator_invites_for_additional_benefits/ |
| r/solana | 2026-06-30 | 31 | 9 | Solana dexs did $2.84b in a single day. that's up 97% in 30 days. | https://www.reddit.com/r/solana/comments/1ujs01v/solana_dexs_did_284b_in_a_single_day_thats_up_97/ |
| r/solana | 2025-07-01 | 30 | 22 | Tokenized Stocks Are Now Live On Solana, With Krakenfx And XStocksFi | https://www.reddit.com/r/solana/comments/1looezj/tokenized_stocks_are_now_live_on_solana_with/ |
| r/solana | 2023-07-18 | 30 | 2 | Parcl x Superteam product Demo | https://www.reddit.com/r/solana/comments/152z7v9/parcl_x_superteam_product_demo/ |
| r/solana | 2026-07-16 | 28 | 6 | Solana Is Now The Leading Network By Real-world Asset Holders, With Over 300K Holders | https://www.reddit.com/r/solana/comments/1uxysem/solana_is_now_the_leading_network_by_realworld/ |
| r/solana | 2023-05-09 | 27 | 5 | Tokenization of Real World Assets Will Onboard the Next Billion Users of Solana | https://www.reddit.com/r/solana/comments/13d6yuv/tokenization_of_real_world_assets_will_onboard/ |
| r/solana | 2025-08-18 | 26 | 57 | Is there a job that can earn you solana | https://www.reddit.com/r/solana/comments/1mtqvg8/is_there_a_job_that_can_earn_you_solana/ |
| r/solana | 2022-02-25 | 25 | 59 | Buying SOL without KYC | https://www.reddit.com/r/solana/comments/t112cr/buying_sol_without_kyc/ |
| r/solana | 2023-09-18 | 24 | 5 | How to Get Started with Solana Pay for Shopify? | https://www.reddit.com/r/solana/comments/16llr5a/how_to_get_started_with_solana_pay_for_shopify/ |
| r/solana | 2023-07-30 | 24 | 3 | Any non-kyc betting markets on Solana? | https://www.reddit.com/r/solana/comments/15dw445/any_nonkyc_betting_markets_on_solana/ |
| r/solana | 2026-07-02 | 24 | 7 | Solana RWAs was at it's best last quarter with it's market cap up 43% QoQ to $2.01B | https://www.reddit.com/r/solana/comments/1ula03p/solana_rwas_was_at_its_best_last_quarter_with_its/ |
| r/solana | 2023-03-29 | 24 | 3 | HomebaseDAO Sells Out The 1st Tokenized Home On Solana | https://www.reddit.com/r/solana/comments/125x0oq/homebasedao_sells_out_the_1st_tokenized_home_on/ |
| r/solana | 2023-04-11 | 24 | 1 | Want to Invest in Real Estate with Crypto? | https://www.reddit.com/r/solana/comments/12izd79/want_to_invest_in_real_estate_with_crypto/ |
| r/solana | 2026-07-14 | 23 | 2 | In less than a month, cumulative trading volume of tokenized assets on Solana via Sunrise has surpassed $1.2B | https://www.reddit.com/r/solana/comments/1uw4ido/in_less_than_a_month_cumulative_trading_volume_of/ |
| r/solana | 2026-01-16 | 22 | 6 | Tokenized Precious Metals ETFs (Gold/Silver/Platinum/Palladium/Copper) by Remora Markets | https://www.reddit.com/r/solana/comments/1qeqo7h/tokenized_precious_metals_etfs/ |
| r/solana | 2023-10-10 | 21 | 2 | State of Real-World Assets (RWA) on Solana | https://www.reddit.com/r/solana/comments/174oui5/state_of_realworld_assets_rwa_on_solana/ |
| r/solana | 2026-03-18 | 20 | 32 | I sold my Solana but phantom converted it to "CASH" instead of USDC. I don't have the option to change it back or buy more Solana now without KYC. | https://www.reddit.com/r/solana/comments/1rwsw5u/i_sold_my_solana_but_phantom_converted_it_to_cash/ |
| r/solana | 2024-01-22 | 19 | 23 | Where can i swap USDC (ALGO) for SOL without KYC? | https://www.reddit.com/r/solana/comments/19ci7fl/where_can_i_swap_usdc_algo_for_sol_without_kyc/ |
| r/solana | 2026-01-03 | 19 | 5 | Solana RWA Ecosystem Reaches $873M ATH in January 2026 | https://www.reddit.com/r/solana/comments/1q2oy27/solana_rwa_ecosystem_reaches_873m_ath_in_january/ |
| r/solana | 2026-07-16 | 18 | 3 | Solana Brings Tokenized Robinhood Shares to On-Chain Trading | https://www.reddit.com/r/solana/comments/1uy4hz2/solana_brings_tokenized_robinhood_shares_to/ |
| r/solana | 2022-09-05 | 18 | 69 | Where can I buy SOL? | https://www.reddit.com/r/solana/comments/x6czlp/where_can_i_buy_sol/ |
| r/solana | 2026-04-14 | 18 | 3 | Blockworks Releases Q1 2026 Solana Quarterly Report | https://www.reddit.com/r/solana/comments/1sle1rr/blockworks_releases_q1_2026_solana_quarterly/ |
| r/solana | 2025-07-17 | 17 | 29 | Ethereum community tells BlackRock how to advertise their tokenized fund 🤣 | https://www.reddit.com/r/solana/comments/1m2fzr8/ethereum_community_tells_blackrock_how_to/ |
| r/solana | 2026-03-08 | 17 | 6 | Recent data shows growth in Solana RWA holders | https://www.reddit.com/r/solana/comments/1roh9am/recent_data_shows_growth_in_solana_rwa_holders/ |
| r/solana | 2024-12-02 | 16 | 13 | Buy Solana for zero fees. | https://www.reddit.com/r/solana/comments/1h4hxue/buy_solana_for_zero_fees/ |
| r/solana | 2024-07-23 | 16 | 1 | With $920 Billion In Assets Under Management, Hamilton Lane Becomes First Asset Manager To Launch A Fund On Solana Blockchain | https://www.reddit.com/r/solana/comments/1ea7sl2/with_920_billion_in_assets_under_management/ |
| r/solana | 2023-12-11 | 16 | 3 | Solana DeFi Community Favorite Lending Pools, Perpetual Futures, CLOBS, RWA Investing, DEXes, etc. | https://www.reddit.com/r/solana/comments/18fxyvp/solana_defi_community_favorite_lending_pools/ |
| r/solana | 2025-12-20 | 15 | 14 | I built a zero-knowledge age verification system on Solana (no DOB, no PII) | https://www.reddit.com/r/solana/comments/1pri5j3/i_built_a_zeroknowledge_age_verification_system/ |
| r/solana | 2025-12-19 | 15 | 6 | Solana RWA holder count rose 10x+ from 9.5K end of June to 105.8K end of November | https://www.reddit.com/r/solana/comments/1pqf7z4/solana_rwa_holder_count_rose_10x_from_95k_end_of/ |
| r/solana | 2026-06-29 | 15 | 4 | Solana's RWA ecosystem keeps hitting new milestones. | https://www.reddit.com/r/solana/comments/1uiwc8a/solanas_rwa_ecosystem_keeps_hitting_new_milestones/ |
| r/solana | 2021-12-06 | 14 | 8 | Do you know that on-chain perpetual markets on Solana are already active & you can trade without being centralized, KYC'ed, and anything related to CEXs? Audaces Protocol leads the perpetual trading on Solana Blockchain. Check it now, maybe you can be a part of the leaderboard... | https://www.reddit.com/r/solana/comments/ra67u1/do_you_know_that_onchain_perpetual_markets_on/ |
| r/solana | 2024-07-08 | 14 | 20 | Developers Can Earn $1M in Solana's Firedancer Client Bug Hunt | https://www.reddit.com/r/solana/comments/1dy7rha/developers_can_earn_1m_in_solanas_firedancer/ |
| r/solana | 2026-04-25 | 14 | 34 | New to Memecoins Trading Questions | https://www.reddit.com/r/solana/comments/1sv5mhg/new_to_memecoins_trading_questions/ |
| r/solana | 2023-09-05 | 13 | 17 | Getting the scraps I left on kucoin off the Exchange | https://www.reddit.com/r/solana/comments/16aitpv/getting_the_scraps_i_left_on_kucoin_off_the/ |
| r/solana | 2026-03-24 | 13 | 2 | Solana Launches Developer Platform to Accelerate Enterprise Crypto Adoption | https://www.reddit.com/r/solana/comments/1s2gjzi/solana_launches_developer_platform_to_accelerate/ |
| r/solana | 2022-12-01 | 13 | 8 | On validators and KYC | https://www.reddit.com/r/solana/comments/z9khnc/on_validators_and_kyc/ |
| r/solana | 2024-09-03 | 13 | 39 | where can i buy solana without an id verification? | https://www.reddit.com/r/solana/comments/1f8axnc/where_can_i_buy_solana_without_an_id_verification/ |
| r/solana | 2025-07-25 | 13 | 3 | US$500M+ in Real World Assets (RWA) already tokenized on Solana! | https://www.reddit.com/r/solana/comments/1m8wvoq/us500m_in_real_world_assets_rwa_already_tokenized/ |
| r/solana | 2023-08-07 | 13 | 1 | Solana Changelog - August 1 - Gamejam, RWA, Quick Program Deploys | https://www.reddit.com/r/solana/comments/15kusd4/solana_changelog_august_1_gamejam_rwa_quick/ |
| r/solana | 2026-01-19 | 13 | 1 | Solana RWA TVL Hits $873M, IOTA Bridges Compliance Gapsdi | https://www.reddit.com/r/solana/comments/1qh448k/solana_rwa_tvl_hits_873m_iota_bridges_compliance/ |
| r/solana | 2025-05-14 | 13 | 2 | VanEck Launches First Tokenized Fund, VBILL, on Securitize | https://www.reddit.com/r/solana/comments/1kmbu5x/vaneck_launches_first_tokenized_fund_vbill_on/ |
| r/solana | 2026-07-09 | 13 | 2 | Nearly $1B in net RWA inflows flowed into Solana over the last 30 days — more than 4x the next closest chain. | https://www.reddit.com/r/solana/comments/1us0sb2/nearly_1b_in_net_rwa_inflows_flowed_into_solana/ |
| r/solana | 2026-07-10 | 13 | 5 | Solana leads average QoQ growth in tokenized gold, 8.3 times all-chain average 🔥️️️️️️ | https://www.reddit.com/r/solana/comments/1usm0vj/solana_leads_average_qoq_growth_in_tokenized_gold/ |
| r/solana | 2022-11-23 | 12 | 3 | Off ramp with real time payouts directly in your solana dApp :) easy KYC and bank connection via Plaid | https://www.reddit.com/r/solana/comments/z2l3ie/off_ramp_with_real_time_payouts_directly_in_your/ |
| r/solana | 2025-12-10 | 12 | 4 | Building on Solana, A Walletless Marketplace for Creators and Merchants | https://www.reddit.com/r/solana/comments/1pivi7j/building_on_solana_a_walletless_marketplace_for/ |
| r/solana | 2025-11-05 | 12 | 7 | Privacy Swaps on Solana: Trade Anonymously and Securely | https://www.reddit.com/r/solana/comments/1op6hlz/privacy_swaps_on_solana_trade_anonymously_and/ |
| r/solana | 2026-05-18 | 11 | 3 | Solana's RWA Ecosystem Just Hit A New ATH: $2.8B+ In Total Value | https://www.reddit.com/r/solana/comments/1tgog9n/solanas_rwa_ecosystem_just_hit_a_new_ath_28b_in/ |
| r/solana | 2026-03-29 | 10 | 8 | Solana Ecosystem News - March 29-2026 | https://www.reddit.com/r/solana/comments/1s6yy0u/solana_ecosystem_news_march_292026/ |
| r/solana | 2023-12-19 | 9 | 2 | Ondo Finance Expands Its U.S. Treasury-backed Tokens (USDY and OUSG) To The Solana Blockchain | https://www.reddit.com/r/solana/comments/18m916l/ondo_finance_expands_its_us_treasurybacked_tokens/ |
| r/solana | 2025-08-20 | 9 | 1 | Solana News Today: Kraken and Bybit Launch xStocks for Tokenized U.S. Equity Trading on Solana https://share.google/k2S0W93ihTuUtvErD | https://www.reddit.com/r/solana/comments/1mv48tc/solana_news_today_kraken_and_bybit_launch_xstocks/ |
| r/solana | 2025-06-23 | 9 | 1 | Kraken to List Tokenized Shares of DFDV on Solana via xStocks | https://www.reddit.com/r/solana/comments/1lijh6f/kraken_to_list_tokenized_shares_of_dfdv_on_solana/ |
| r/solana | 2024-08-27 | 9 | 20 | Parcl blocked in the US?! Why?! | https://www.reddit.com/r/solana/comments/1f27zjp/parcl_blocked_in_the_us_why/ |
| r/solana | 2026-05-11 | 8 | 1 | Ondo Global Markets Surpasses $1 Billion in Total Value Locked, a First for Tokenized Stocks | https://www.reddit.com/r/solana/comments/1tagt2h/ondo_global_markets_surpasses_1_billion_in_total/ |
| r/solana | 2026-06-12 | 8 | 1 | Securitize Is Expanding STAC, Its Tokenized AAA CLO Fund, To Solana In Collaboration With BNYglobal | https://www.reddit.com/r/solana/comments/1u3z1wc/securitize_is_expanding_stac_its_tokenized_aaa/ |
| r/solana | 2024-02-27 | 8 | 23 | Solana's Parcl dropping on April 2024 | https://www.reddit.com/r/solana/comments/1b1lig2/solanas_parcl_dropping_on_april_2024/ |
| r/solana | 2025-05-23 | 6 | 4 | Kraken offers 24/7 tokenized equity trading built on Solana | https://www.reddit.com/r/solana/comments/1kt7fdr/kraken_offers_247_tokenized_equity_trading_built/ |
| r/solana | 2026-06-20 | 6 | 1 | THIS WEEK IN MEDIA - 6/12-6/19 | https://www.reddit.com/r/solana/comments/1uay9vk/this_week_in_media_612619/ |
| r/solana | 2025-12-05 | 6 | 1 | Plume Network just dropped 5 tokenized real-world yield vaults on Solana (nTBILL, nBASIS, nALPHA, nWISDOM, nOPAL) | https://www.reddit.com/r/solana/comments/1pf3fp9/plume_network_just_dropped_5_tokenized_realworld/ |
| r/solana | 2026-03-09 | 5 | 5 | XStocksFi Is Bringing Nasdaq's Tokenized Equity Markets To Solana DeFi | https://www.reddit.com/r/solana/comments/1rp06wr/xstocksfi_is_bringing_nasdaqs_tokenized_equity/ |
| r/solana | 2026-07-09 | 5 | 1 | Solana Ecosystem Roundup: June 2026 | https://www.reddit.com/r/solana/comments/1us2fw3/solana_ecosystem_roundup_june_2026/ |
| r/solana | 2025-02-12 | 5 | 2 | Franklin Templeton, With Over $1.3 Trillion In Assets Under Management, Launches Its Tokenized Money Market Fund (FOBXX) On Solana | https://www.reddit.com/r/solana/comments/1intcpu/franklin_templeton_with_over_13_trillion_in/ |
| r/solana | 2023-12-22 | 5 | 18 | Parcl points farming on Solana | https://www.reddit.com/r/solana/comments/18ogqsg/parcl_points_farming_on_solana/ |
| r/solana | 2026-07-14 | 4 | 2 | SuperteamAE - Solana Institutional Weekly: July 14, 2026 | https://www.reddit.com/r/solana/comments/1uwiver/superteamae_solana_institutional_weekly_july_14/ |
| r/solana | 2024-02-04 | 4 | 15 | PARCL will have one of the biggest token distributions to users on Solana and not all know of it. Let's dive in!! | https://www.reddit.com/r/solana/comments/1ailkhq/parcl_will_have_one_of_the_biggest_token/ |
| r/solana | 2025-10-30 | 3 | 1 | Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low Liquidity – Advice Needed (From Italy) | https://www.reddit.com/r/solana/comments/1ok6g6c/where_can_i_buy_xstocks_tokenized_stocks_on/ |
| r/solana | 2026-02-09 | 3 | 1 | Quicknode Podcast - Tom Bonanni from Parcl, How to build in a bear market | https://www.reddit.com/r/solana/comments/1r07x7z/quicknode_podcast_tom_bonanni_from_parcl_how_to/ |
| r/solana | 2026-07-01 | 2 | 1 | Bending Spoons ($BSPx) Is Now Live On Solana Via XStocksFi | https://www.reddit.com/r/solana/comments/1ukx42r/bending_spoons_bspx_is_now_live_on_solana_via/ |
| r/solana | 2025-01-25 | 1 | 1 | Plume Network Unlocks Cross-Chain RWA Yields Through SkyLink Across 17 Networks, Including Solana, Movement, and Injective | https://www.reddit.com/r/solana/comments/1i9i6xp/plume_network_unlocks_crosschain_rwa_yields/ |
| r/solana | 2025-06-12 | 1 | 1 | Colosseum Codex: Accelerator IRL, Metaplex CLI, Dev.fun Devbase, Maple Finance syrupUSDC | https://www.reddit.com/r/solana/comments/1l9y2xm/colosseum_codex_accelerator_irl_metaplex_cli/ |
| r/SolanaMemeCoins | 2025-10-30 | 1 | 2 | Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low Liquidity – Advice Needed (From Italy) | https://www.reddit.com/r/SolanaMemeCoins/comments/1ok90kt/where_can_i_buy_xstocks_tokenized_stocks_on/ |
| r/solflare | 2026-06-09 | 2 | 0 | xStocks just expanded in Solflare | https://www.reddit.com/r/solflare/comments/1u190op/xstocks_just_expanded_in_solflare/ |
| r/SPACs | 2025-12-01 | 12 | 11 | Securitize’s $1.25 Billion SPAC Marks Tokenization’s Next Leap ($CEPT) | https://www.reddit.com/r/SPACs/comments/1pb395t/securitizes_125_billion_spac_marks_tokenizations/ |
| r/Spacstocks | 2026-06-12 | 3 | 0 | Securitize Expands STAC, Tokenized AAA CLO Fund, to Solana - CEPT | https://www.reddit.com/r/Spacstocks/comments/1u3vu0d/securitize_expands_stac_tokenized_aaa_clo_fund_to/ |
| r/StableCoins | 2022-04-22 | 14 | 27 | Mainstream adoption is happening through the power of stablecoins | https://www.reddit.com/r/StableCoins/comments/u9pl0e/mainstream_adoption_is_happening_through_the/ |
| r/StableCoins | 2022-04-08 | 12 | 13 | Stablecoins are playing a key role in accelerating adoption by bridging between fiat and crypto | https://www.reddit.com/r/StableCoins/comments/tz8loy/stablecoins_are_playing_a_key_role_in/ |
| r/StableCoins | 2026-06-09 | 8 | 11 | The off-ramp gap: why converting stablecoins to spendable fiat is still harder than it should be | https://www.reddit.com/r/StableCoins/comments/1u0yg5a/the_offramp_gap_why_converting_stablecoins_to/ |
| r/StableCoins | 2026-06-13 | 8 | 3 | are RWAs all hype?... or is there something more to them | https://www.reddit.com/r/StableCoins/comments/1u4dsr0/are_rwas_all_hype_or_is_there_something_more_to/ |
| r/StableCoins | 2026-06-13 | 8 | 3 | Stablecoin cards should be judged by the boring parts | https://www.reddit.com/r/StableCoins/comments/1u4ket5/stablecoin_cards_should_be_judged_by_the_boring/ |
| r/StableCoins | 2026-05-31 | 8 | 2 | Stablecoin apps are turning into local-rail routers | https://www.reddit.com/r/StableCoins/comments/1tsr369/stablecoin_apps_are_turning_into_localrail_routers/ |
| r/StableCoins | 2025-10-07 | 8 | 3 | AI + Smart Contracts + Tokenization breaks my brain.... | https://www.reddit.com/r/StableCoins/comments/1o0ebro/ai_smart_contracts_tokenization_breaks_my_brain/ |
| r/StableCoins | 2025-08-26 | 8 | 0 | Built a free tool to find the best stablecoin yields after moving 60% of my portfolio to USDC | https://www.reddit.com/r/StableCoins/comments/1n0imll/built_a_free_tool_to_find_the_best_stablecoin/ |
| r/StableCoins | 2026-04-30 | 6 | 3 | Two ways stablecoins actually show up in fintech apps, and why the distinction matters for integration | https://www.reddit.com/r/StableCoins/comments/1szwnm5/two_ways_stablecoins_actually_show_up_in_fintech/ |
| r/StableCoins | 2026-05-18 | 6 | 2 | The weird part of stablecoin yield right now: the borrower may not be paying the whole bill | https://www.reddit.com/r/StableCoins/comments/1tggp51/the_weird_part_of_stablecoin_yield_right_now_the/ |
| r/StableCoins | 2026-06-15 | 6 | 1 | Plotting digital money on programmability vs. reach changes how you think about stablecoins in payments | https://www.reddit.com/r/StableCoins/comments/1u6al1w/plotting_digital_money_on_programmability_vs/ |
| r/StableCoins | 2026-06-04 | 5 | 4 | Stablecoins saved my portfolio during the last crash - but most people don't understand how they actually work | https://www.reddit.com/r/StableCoins/comments/1twnh74/stablecoins_saved_my_portfolio_during_the_last/ |
| r/StableCoins | 2026-06-26 | 5 | 3 | Stablecoin spending lives or dies in the boring edge cases | https://www.reddit.com/r/StableCoins/comments/1ufzvd1/stablecoin_spending_lives_or_dies_in_the_boring/ |
| r/StableCoins | 2026-07-06 | 5 | 2 | US regulators propose bank-style KYC for stablecoin issuers | https://www.reddit.com/r/StableCoins/comments/1uouayx/us_regulators_propose_bankstyle_kyc_for/ |
| r/StableCoins | 2026-05-08 | 5 | 8 | Stablecoin yield red flags I’d check before touching a new product | https://www.reddit.com/r/StableCoins/comments/1t72et2/stablecoin_yield_red_flags_id_check_before/ |
| r/StableCoins | 2025-08-20 | 5 | 0 | Two Big Stablecoin Moves This Week, One in the West and One in the East | https://www.reddit.com/r/StableCoins/comments/1mv85hg/two_big_stablecoin_moves_this_week_one_in_the/ |
| r/StableCoins | 2021-11-22 | 5 | 2 | Always research how valuable your crypto holdings are | https://www.reddit.com/r/StableCoins/comments/qzu9il/always_research_how_valuable_your_crypto_holdings/ |
| r/StableCoins | 2025-11-10 | 4 | 4 | Gold backed stablecoin and physical option of claim | https://www.reddit.com/r/StableCoins/comments/1otfhtv/gold_backed_stablecoin_and_physical_option_of/ |
| r/StableCoins | 2026-07-07 | 4 | 1 | Using stablecoins (USDT/USDC) to back a traditional captive insurance reserve – viable or terrible idea? | https://www.reddit.com/r/StableCoins/comments/1uq295t/using_stablecoins_usdtusdc_to_back_a_traditional/ |
| r/StableCoins | 2021-12-02 | 4 | 6 | People are now considering Stablecoins to be some sort of safety net in the crypto market | https://www.reddit.com/r/StableCoins/comments/r7ecuf/people_are_now_considering_stablecoins_to_be_some/ |
| r/StableCoins | 2025-12-25 | 4 | 3 | My current stablecoin yield tools after trying way too many options | https://www.reddit.com/r/StableCoins/comments/1pvc4cz/my_current_stablecoin_yield_tools_after_trying/ |
| r/StableCoins | 2026-05-20 | 4 | 1 | The first question I ask before touching a stablecoin loop | https://www.reddit.com/r/StableCoins/comments/1tiglx2/the_first_question_i_ask_before_touching_a/ |
| r/StableCoins | 2022-01-19 | 4 | 4 | We will rely mostly on stablecoins to build the future of our digital economy | https://www.reddit.com/r/StableCoins/comments/s7zexi/we_will_rely_mostly_on_stablecoins_to_build_the/ |
| r/StableCoins | 2021-11-17 | 4 | 3 | The reassurance that stablecoins give in the cryptocurrency market is unmatchable | https://www.reddit.com/r/StableCoins/comments/qw8n3k/the_reassurance_that_stablecoins_give_in_the/ |
| r/StableCoins | 2026-05-14 | 4 | 4 | My stablecoin yield filter: who is paying me, and why? | https://www.reddit.com/r/StableCoins/comments/1tct7yt/my_stablecoin_yield_filter_who_is_paying_me_and/ |
| r/StableCoins | 2026-05-07 | 4 | 2 | A simple stablecoin yield sanity check: who is paying you? | https://www.reddit.com/r/StableCoins/comments/1t63hb4/a_simple_stablecoin_yield_sanity_check_who_is/ |
| r/StableCoins | 2026-06-12 | 4 | 5 | Most stablecoin risk monitoring is binary. It shouldn’t be. | https://www.reddit.com/r/StableCoins/comments/1u428wb/most_stablecoin_risk_monitoring_is_binary_it/ |
| r/StableCoins | 2026-03-04 | 3 | 4 | Holding USDC? No KYC needed to spend it with gift cards | https://www.reddit.com/r/StableCoins/comments/1rkbic4/holding_usdc_no_kyc_needed_to_spend_it_with_gift/ |
| r/StableCoins | 2026-05-08 | 3 | 4 | Stablecoin rails are showing up inside neobank products now. What's the right design pattern? | https://www.reddit.com/r/StableCoins/comments/1t73qit/stablecoin_rails_are_showing_up_inside_neobank/ |
| r/StableCoins | 2021-09-30 | 3 | 3 | Stablecoins are a key element in the mass adoption of DeFi | https://www.reddit.com/r/StableCoins/comments/pyqigm/stablecoins_are_a_key_element_in_the_mass/ |
| r/StableCoins | 2021-10-14 | 3 | 0 | Just a question about stablecoins | https://www.reddit.com/r/StableCoins/comments/q803pt/just_a_question_about_stablecoins/ |
| r/StableCoins | 2026-02-06 | 3 | 1 | Send USDC to a bank account in local currency, even if you have no native tokens for gas | https://www.reddit.com/r/StableCoins/comments/1qxbtad/send_usdc_to_a_bank_account_in_local_currency/ |
| r/StableCoins | 2019-11-08 | 3 | 0 | Perth Mint Gold Digital Token Could Be an Alternative to Stablecoins | https://www.reddit.com/r/StableCoins/comments/dtka3j/perth_mint_gold_digital_token_could_be_an/ |
| r/StableCoins | 2025-06-19 | 3 | 1 | Check out my Circle dashboard! | https://www.reddit.com/r/StableCoins/comments/1lfco38/check_out_my_circle_dashboard/ |
| r/StableCoins | 2021-11-29 | 3 | 1 | Stablecoins are a critical component in the widespread adoption of DeFi. | https://www.reddit.com/r/StableCoins/comments/r52xif/stablecoins_are_a_critical_component_in_the/ |
| r/StableCoins | 2021-11-03 | 3 | 1 | I started holding more stablecoins and that was one of my best decisions | https://www.reddit.com/r/StableCoins/comments/qm297z/i_started_holding_more_stablecoins_and_that_was/ |
| r/StableCoins | 2026-05-17 | 2 | 0 | Stablecoins backed cards experience | https://www.reddit.com/r/StableCoins/comments/1tfnxf8/stablecoins_backed_cards_experience/ |
| r/StableCoins | 2026-05-21 | 2 | 0 | Yield-bearing stablecoins are starting to become collateral | https://www.reddit.com/r/StableCoins/comments/1tjcnop/yieldbearing_stablecoins_are_starting_to_become/ |
| r/StableCoins | 2025-05-28 | 2 | 1 | USDS and Dai | https://www.reddit.com/r/StableCoins/comments/1kx9g7v/usds_and_dai/ |
| r/StableCoins | 2021-11-10 | 2 | 2 | Would you rather hold tokens, coins, or meme coins more? | https://www.reddit.com/r/StableCoins/comments/qr3j8q/would_you_rather_hold_tokens_coins_or_meme_coins/ |
| r/StableCoins | 2018-05-25 | 2 | 0 | Comprehensive overview of STABLECOINS - PART 2 | https://www.reddit.com/r/StableCoins/comments/8lzyox/comprehensive_overview_of_stablecoins_part_2/ |
| r/StableCoins | 2019-08-10 | 2 | 0 | Stable Coins | https://www.reddit.com/r/StableCoins/comments/codn0u/stable_coins/ |
| r/StableCoins | 2022-02-05 | 1 | 1 | Fiat to stable | https://www.reddit.com/r/StableCoins/comments/sl2mz2/fiat_to_stable/ |
| r/StableCoins | 2025-09-16 | 1 | 1 | Looking for SWE | https://www.reddit.com/r/StableCoins/comments/1nir2zx/looking_for_swe/ |
| r/StableCoins | 2019-03-01 | 1 | 0 | EOS stable usd coin | https://www.reddit.com/r/StableCoins/comments/aw94f0/eos_stable_usd_coin/ |
| r/StableCoins | 2021-12-16 | 1 | 1 | Stablecoins adoption has reached a new all-time high recently | https://www.reddit.com/r/StableCoins/comments/rhz7ec/stablecoins_adoption_has_reached_a_new_alltime/ |
| r/StableCoins | 2018-07-31 | 0 | 0 | AAA Reserve Currency – Stability and Solutions in a Volatile Cryptoverse | https://www.reddit.com/r/StableCoins/comments/93fuca/aaa_reserve_currency_stability_and_solutions_in_a/ |
| r/Stellar | 2025-02-06 | 59 | 8 | Ondo Finance to Bring USDY to the Stellar Network, Unlocking Yield for Global Economies | https://www.reddit.com/r/Stellar/comments/1ij9uir/ondo_finance_to_bring_usdy_to_the_stellar_network/ |
| r/Stellar | 2023-07-13 | 55 | 4 | Stellar is leading Tokenization in Treasuries and Digital Funds. $300M+ Tokenized Digital Funds issued on Stellar by Franklin Templeton and WisdomTree. | https://www.reddit.com/r/Stellar/comments/14yt9td/stellar_is_leading_tokenization_in_treasuries_and/ |
| r/Stellar | 2022-05-15 | 51 | 22 | Benji by Franklin Templeton Investment Now Available for Download - Tokenized Fund Shares Recorded on the Stellar Blockchain | https://www.reddit.com/r/Stellar/comments/uqb8cs/benji_by_franklin_templeton_investment_now/ |
| r/Stellar | 2024-06-07 | 32 | 4 | Franklin Templeton Enables USDC Conversions on Benji Investments Platform | https://www.reddit.com/r/Stellar/comments/1dago76/franklin_templeton_enables_usdc_conversions_on/ |
| r/Stellar | 2025-11-04 | 20 | 65 | AMA: Tokenization Unlocks $3T in Real Estate. Ask RedSwan Anything! (Nov 11th, 1 PM ET) | https://www.reddit.com/r/Stellar/comments/1oocj2x/ama_tokenization_unlocks_3t_in_real_estate_ask/ |
| r/Stellar | 2026-07-31 | 13 | 0 | Stellar Weekly Roundup: Week of Jul 24, 2026 | https://www.reddit.com/r/Stellar/comments/1vc1rr3/stellar_weekly_roundup_week_of_jul_24_2026/ |
| r/STOCKMARKETNEWS | 2026-05-09 | 2 | 0 | The Walls are Coming Down: How JPMorgan, Mastercard, and Ripple Just Redefined Global Settlement | https://www.reddit.com/r/STOCKMARKETNEWS/comments/1t82mf8/the_walls_are_coming_down_how_jpmorgan_mastercard/ |
| r/STOCKMARKETNEWS | 2025-06-17 | 2 | 0 | Mercurity Fintech Partners with Franklin Templeton to Advance Real-World Asset Tokenization with BENJI Tokens and FOBXX Fund | https://www.reddit.com/r/STOCKMARKETNEWS/comments/1ldq8e6/mercurity_fintech_partners_with_franklin/ |
| r/StocksTool | 2026-03-17 | 1 | 0 | Tech & Bitcoin surge to snap market losing streak, but private credit is freezing withdrawals 🚨 | https://www.reddit.com/r/StocksTool/comments/1rvyov2/tech_bitcoin_surge_to_snap_market_losing_streak/ |
| r/StockTitan | 2026-03-24 | 1 | 0 | IMG / CIMG / CIMG Announces Memorandum of Understanding with Bedrock to Explore Compliant Institutional DeFi, Focused on BTC Liquid Staking | https://www.reddit.com/r/StockTitan/comments/1s2dtri/img_cimg_cimg_announces_memorandum_of/ |
| r/StockTitan | 2026-02-04 | 1 | 0 | DEFT / DEFTF / DeFi Technologies Announces Venture Portfolio Company Stablecorp's Selection of VersaBank as Custodian for QCAD Digital Trust, Advancing Canada's First Compliant CAD Stablecoin | https://www.reddit.com/r/StockTitan/comments/1qvna7a/deft_deftf_defi_technologies_announces_venture/ |
| r/substrate | 2019-11-20 | 3 | 0 | Big Substrate Shoutout on Coindesk! | https://www.reddit.com/r/substrate/comments/dz8hwy/big_substrate_shoutout_on_coindesk/ |
| r/Sugargoo | 2024-08-07 | 2 | 6 | How long does a parcle photo take? | https://www.reddit.com/r/Sugargoo/comments/1elyd9h/how_long_does_a_parcle_photo_take/ |
| r/Sumsub_Insights | 2026-07-31 | 1 | 0 | The Travel Rule is one of the most important and complex requirements shaping crypto compliance today. | https://www.reddit.com/r/Sumsub_Insights/comments/1vbts2l/the_travel_rule_is_one_of_the_most_important_and/ |
| r/Swapuz | 2026-05-08 | 35 | 25 | KYC? We never heard before.    No signup. No email. No tracking your wallet like a psycho ex.    Just connect → swap → bounce.    Welcome to DeFi without the surveillance state. | https://www.reddit.com/r/Swapuz/comments/1t774wy/kyc_we_never_heard_before_no_signup_no_email_no/ |
| r/swissborg | 2026-03-12 | 17 | 0 | SwissBorg is now among a select few platforms to have officially secured comprehensive MiCA authorisation for crypto-assets in Europe. | https://www.reddit.com/r/swissborg/comments/1rs039n/swissborg_is_now_among_a_select_few_platforms_to/ |
| r/swissborg | 2026-06-25 | 10 | 0 | SwissBorg Is Fully MiCA Compliant: Welcome Home Europe | https://www.reddit.com/r/swissborg/comments/1uf3s2n/swissborg_is_fully_mica_compliant_welcome_home/ |
| r/Tallahassee | 2018-04-08 | 32 | 4 | TALLAHASSEE EVENTS 4/8 – 4/17 | https://www.reddit.com/r/Tallahassee/comments/8aopuh/tallahassee_events_48_417/ |
| r/Tallahassee | 2018-04-18 | 15 | 8 | TALLAHASSEE EVENTS 4/18 – 4/25 | https://www.reddit.com/r/Tallahassee/comments/8d9oj8/tallahassee_events_418_425/ |
| r/Tangem | 2025-05-03 | 11 | 31 | Travel Rule - has anyone been impacted? | https://www.reddit.com/r/Tangem/comments/1kdicw2/travel_rule_has_anyone_been_impacted/ |
| r/Tangem | 2026-07-16 | 4 | 1 | Tokenized Gold in 2026: Is XAUT, PAXG, or Any of It Worth Buying? | https://www.reddit.com/r/Tangem/comments/1uxyxft/tokenized_gold_in_2026_is_xaut_paxg_or_any_of_it/ |
| r/Tangem | 2025-09-09 | 2 | 4 | Why does Ondo US Dollar Yield (USDY) show different prices across platforms? | https://www.reddit.com/r/Tangem/comments/1nce2lo/why_does_ondo_us_dollar_yield_usdy_show_different/ |
| r/thegraph | 2025-11-11 | 17 | 1 | 🧠 The pieces are finally coming together: DTCC × Chainlink × The Graph × AMP | https://www.reddit.com/r/thegraph/comments/1ouoi24/the_pieces_are_finally_coming_together_dtcc/ |
| r/thegreylensnews | 2026-05-01 | 1 | 0 | Europe's Crypto Market Poised for Growth Under MiCA Regulation in 2026 | https://www.reddit.com/r/thegreylensnews/comments/1t0kq4p/europes_crypto_market_poised_for_growth_under/ |
| r/TheLightningNetwork | 2026-07-06 | 7 | 1 | MiCA-Compliant And Truly Yours: The Lightning Debit Card Changing Bitcoin Payments In Europe | https://www.reddit.com/r/TheLightningNetwork/comments/1uovvpo/micacompliant_and_truly_yours_the_lightning_debit/ |
| r/ThinkingCrypto | 2026-03-25 | 1 | 0 | NYSE SECURITIZE TOKENIZED STOCKS! TETHER USDT AUDIT & PENSION FUND TO BUY CRYPTO! | https://www.reddit.com/r/ThinkingCrypto/comments/1s2yv3x/nyse_securitize_tokenized_stocks_tether_usdt/ |
| r/TIMESINDIAauto | 2024-06-03 | 1 | 0 | [IN] - BlockDAG’s Keynote 2 goes viral as presale nears $40.8M, outshining VeChain (VET) and ONDO price updates | https://www.reddit.com/r/TIMESINDIAauto/comments/1d7558d/in_blockdags_keynote_2_goes_viral_as_presale/ |
| r/tokenfi | 2025-05-24 | 4 | 0 | JP Morgan made history.  The banking giant settled tokenized U.S. Treasuries on a public blockchain using Chainlink's CCIP. | https://www.reddit.com/r/tokenfi/comments/1ku7ca2/jp_morgan_made_history_the_banking_giant_settled/ |
| r/tokenfi | 2024-07-11 | 3 | 0 | 🚨UPDATE FROM CORE TEAM MEMBER B🚨 TokenFi is officially a member of the ERC-3643 Association! | https://www.reddit.com/r/tokenfi/comments/1e0jwsa/update_from_core_team_member_b_tokenfi_is/ |
| r/Tokenization | 2023-08-22 | 1 | 0 | Default Instances shouldn't necessarily impede growth of the private credit & RWA. | https://www.reddit.com/r/Tokenization/comments/15yexd9/default_instances_shouldnt_necessarily_impede/ |
| r/Tokenized | 2026-01-31 | 3 | 0 | ONDO slides despite USDY launch on Sei as token unlock weighs on price | https://www.reddit.com/r/Tokenized/comments/1qrznua/ondo_slides_despite_usdy_launch_on_sei_as_token/ |
| r/Tokenized | 2026-07-25 | 1 | 0 | Tokenized Stocks Sector on Robinhood Chain Grew Nearly Sevenfold Since Network Launch | https://www.reddit.com/r/Tokenized/comments/1v6fdq1/tokenized_stocks_sector_on_robinhood_chain_grew/ |
| r/tokens | 2026-06-08 | 1 | 0 | Ondo brings leveraged stock trading on-chain with Ondo Perps, live on June 9th | https://www.reddit.com/r/tokens/comments/1u0n1c1/ondo_brings_leveraged_stock_trading_onchain_with/ |
| r/TokenTimes | 2025-12-12 | 38 | 42 | SEC approves DTCC plan to tokenize stocks, bonds and treasuries. | https://www.reddit.com/r/TokenTimes/comments/1pkfa22/sec_approves_dtcc_plan_to_tokenize_stocks_bonds/ |
| r/TokenTimes | 2025-09-18 | 1 | 0 | DBS, Franklin Templeton, Ripple team up to launch tokenized lending | https://www.reddit.com/r/TokenTimes/comments/1nkb3wo/dbs_franklin_templeton_ripple_team_up_to_launch/ |
| r/TopCharacterTropes | 2026-06-26 | 7738 | 805 | “The fuck you mean they’re WASHED?!” | https://www.reddit.com/r/TopCharacterTropes/comments/1ugcre0/the_fuck_you_mean_theyre_washed/ |
| r/TradeLink | 2026-06-16 | 1 | 0 | MiCA, the GENIUS Act, and the global race for rules: who will set the standard for the crypto market | https://www.reddit.com/r/TradeLink/comments/1u7llo6/mica_the_genius_act_and_the_global_race_for_rules/ |
| r/TradingEdge | 2025-10-06 | 23 | 5 | GLXY has launched GalaxyOne, a new platform for U.S. investors that combines cash yields, crypto trading, and stock brokerage in one place, essentially launching a product to rival RobinHood. | https://www.reddit.com/r/TradingEdge/comments/1nzgtgk/glxy_has_launched_galaxyone_a_new_platform_for_us/ |
| r/TREZOR | 2022-01-27 | 46 | 82 | Trezor Adopts Swiss Travel Rule Protocol for Private Crypto Wallets | https://www.reddit.com/r/TREZOR/comments/sdy59p/trezor_adopts_swiss_travel_rule_protocol_for/ |
| r/trivandrum_GoneWild | 2026-06-25 | 42 | 27 | Aarude kayil evelde video ondo (kuli scn) | https://www.reddit.com/r/trivandrum_GoneWild/comments/1ufbour/aarude_kayil_evelde_video_ondo_kuli_scn/ |
| r/TronRelic | 2026-07-29 | 2 | 0 | TRON Marks 15B Transactions Milestone and $90M Q2 Fees While Expanding U.S. Compliance and DeFi Growth | https://www.reddit.com/r/TronRelic/comments/1v9gm90/tron_marks_15b_transactions_milestone_and_90m_q2/ |
| r/tZEROFreeMarketForces | 2026-02-16 | 2 | 0 | Real Estate Tokenization: The 2026 Market Inflection Point And tZERO’s Strategic Position | https://www.reddit.com/r/tZEROFreeMarketForces/comments/1r5x2xh/real_estate_tokenization_the_2026_market/ |
| r/tZEROFreeMarketForces | 2025-11-12 | 1 | 1 | tZERO (@tZERO) on X (See link below 👀👇) - Excerpt: “Our portfolio company  @VerifyInvestor  just launched On-ChainPass – a tokenized investor passport that puts verified identity on-chain. Built within the  @tZERO  ecosystem, On-ChainPass bridges compliant identity verification + DeFi.” | https://www.reddit.com/r/tZEROFreeMarketForces/comments/1ov9acl/tzero_tzero_on_x_see_link_below_excerpt_our/ |
| r/u_0xbitpulse | 2025-11-19 | 1 | 0 | Bitpulse : Real-Time Risk Underwriting Engine Now Integrated with Maple Finance ($5B AUM) | https://www.reddit.com/r/u_0xbitpulse/comments/1p0znvw/bitpulse_realtime_risk_underwriting_engine_now/ |
| r/u_AikenNormag | 2026-05-05 | 1 | 0 | NPR went to Polymarket's "Panama HQ" — turns out it's just a law firm shared with 15+ other crypto companies (and FTX used it too) | https://www.reddit.com/r/u_AikenNormag/comments/1t4r7xr/npr_went_to_polymarkets_panama_hq_turns_out_its/ |
| r/u_Altcoin_Analyst_ | 2025-02-09 | 1 | 0 | 🔍 Deep Dive: Parcl (PRCL) – The Future of Real Estate on the Blockchain? 🏠📊 | https://www.reddit.com/r/u_Altcoin_Analyst_/comments/1il9x7p/deep_dive_parcl_prcl_the_future_of_real_estate_on/ |
| r/u_ANDREU_1982 | 2025-12-21 | 1 | 0 | Ondo Money lanza Ondo Bridge para potenciar las acciones onchain cross-chain | https://www.reddit.com/r/u_ANDREU_1982/comments/1ps1x9h/ondo_money_lanza_ondo_bridge_para_potenciar_las/ |
| r/u_AndreyDidovskiy | 2023-03-26 | 1 | 0 | Collateral Tokenization - The Evolution of On-Chain Credit | https://www.reddit.com/r/u_AndreyDidovskiy/comments/12321nu/collateral_tokenization_the_evolution_of_onchain/ |
| r/u_ApprehensiveFeed5472 | 2021-12-20 | 0 | 0 | Centrifuge Crowdloan | https://www.reddit.com/r/u_ApprehensiveFeed5472/comments/rk9z0p/centrifuge_crowdloan/ |
| r/u_bitpanda_official | 2026-06-26 | 0 | 1 | MiCA changes in Europe: What matters most right now? | https://www.reddit.com/r/u_bitpanda_official/comments/1ugb9tp/mica_changes_in_europe_what_matters_most_right_now/ |
| r/u_Capital_Advice9250 | 2026-03-09 | 1 | 0 | BlackRock just deployed on Solana and the SOL allocation is already competing with Ethereum in the same fund. The chain debate just got answered by capital flows. | https://www.reddit.com/r/u_Capital_Advice9250/comments/1royo0s/blackrock_just_deployed_on_solana_and_the_sol/ |
| r/u_coinfeeds-bot | 2025-07-23 | 2 | 0 | Today's Top #3: Chainlink is like Ripple but with actual banks and institutions using it | https://www.reddit.com/r/u_coinfeeds-bot/comments/1m7jinh/todays_top_3_chainlink_is_like_ripple_but_with/ |
| r/u_coinfeeds-bot | 2023-07-20 | 1 | 0 | Today's Top #3: Chainlink CEO wants to bring trillions of dollars into crypto from banks | https://www.reddit.com/r/u_coinfeeds-bot/comments/1551hh3/todays_top_3_chainlink_ceo_wants_to_bring/ |
| r/u_coinfeeds-bot | 2025-04-16 | 1 | 0 | Today's Top #3: Cardano Creator Condemns Investing In Newer Crypto Projects Over ADA As Mantra’s OM Falls 90% In Sudden Crash | https://www.reddit.com/r/u_coinfeeds-bot/comments/1k0tvg2/todays_top_3_cardano_creator_condemns_investing/ |
| r/u_coinfeeds-bot | 2025-04-16 | 1 | 0 | Today's Top #3: $227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price Collapse of Mantra: On-Chain Data | https://www.reddit.com/r/u_coinfeeds-bot/comments/1k0e897/todays_top_3_227000000_worth_of_om_tokens_moved/ |
| r/u_coinfeeds-bot | 2025-04-15 | 1 | 0 | Today's Top #2: $227,000,000 Worth of OM Tokens Moved to Crypto Exchanges Prior to 90% Price Collapse of Mantra: On-Chain Data | https://www.reddit.com/r/u_coinfeeds-bot/comments/1k01i9i/todays_top_2_227000000_worth_of_om_tokens_moved/ |
| r/u_coinfeeds-bot | 2025-04-15 | 1 | 0 | Today's Top #3: Trader Loses $3.3M on MANTRA (OM) as Its Price Crashes 90% | https://www.reddit.com/r/u_coinfeeds-bot/comments/1k01i9t/todays_top_3_trader_loses_33m_on_mantra_om_as_its/ |
| r/u_coinfeeds-bot | 2025-04-14 | 1 | 0 | Today's Top #3: OM Mantra Crypto Crashes 90% Amid Team Dump Allegations | https://www.reddit.com/r/u_coinfeeds-bot/comments/1jz8ev6/todays_top_3_om_mantra_crypto_crashes_90_amid/ |
| r/u_coinfeeds-bot | 2025-04-14 | 1 | 0 | Today's Top #1: Mantra (OM) Price Crashes 90% in an Hour: CEO Provides Explanation | https://www.reddit.com/r/u_coinfeeds-bot/comments/1jz8euu/todays_top_1_mantra_om_price_crashes_90_in_an/ |
| r/u_coinfeeds-bot | 2025-04-14 | 1 | 0 | Today's Top #2: OM Mantra Crypto Crashes 90% Amid Team Dump Allegations | https://www.reddit.com/r/u_coinfeeds-bot/comments/1jysq18/todays_top_2_om_mantra_crypto_crashes_90_amid/ |
| r/u_cryptocoinmichael | 2022-09-21 | 1 | 0 | [#1 GoldFinch token] up 21.87% in 7 days... Top 10 crypto coins (bangers) on Coinbase 9-20-2022... If you'd wanna see this video in its entirety and more of my sip n smoke videos go to: (YouTube) https://youtu.be/eDOLkq--Ssg | https://www.reddit.com/r/u_cryptocoinmichael/comments/xkb7k9/1_goldfinch_token_up_2187_in_7_days_top_10_crypto/ |
| r/u_CYBETechnology | 2026-03-07 | 1 | 0 | Summary of "ADI Foundation and Chainlink Announce Official Partnership to Accelerate Stablecoin and Tokenization Strategy Across the Middle East, Africa, and Asia" | https://www.reddit.com/r/u_CYBETechnology/comments/1rng6ip/summary_of_adi_foundation_and_chainlink_announce/ |
| r/u_Dear_Sugar6355 | 2024-04-21 | 1 | 0 | Centrifuge, Crypto Valley Exchange, Nebra | https://www.reddit.com/r/u_Dear_Sugar6355/comments/1c99xeo/centrifuge_crypto_valley_exchange_nebra/ |
| r/u_DifficultLocation305 | 2026-06-03 | 1 | 0 | Most RWA tokenization projects use real estate - someone finally did solar infrastructure | https://www.reddit.com/r/u_DifficultLocation305/comments/1tvlf3m/most_rwa_tokenization_projects_use_real_estate/ |
| r/u_DigitalSecurities1 | 2021-07-03 | 3 | 0 | Polymath Network: Why this project is a winner in the Digital Security space | https://www.reddit.com/r/u_DigitalSecurities1/comments/ocwulq/polymath_network_why_this_project_is_a_winner_in/ |
| r/u_EdgeWallet | 2026-03-20 | 3 | 2 | Tokenized Gold & Silver Now Available in Edge: Here’s How It Actually Works | https://www.reddit.com/r/u_EdgeWallet/comments/1rz4hv6/tokenized_gold_silver_now_available_in_edge_heres/ |
| r/u_Entire_Anywhere7237 | 2025-01-19 | 1 | 3 | Push Chain Joins Forces With Plume | https://www.reddit.com/r/u_Entire_Anywhere7237/comments/1i54p5d/push_chain_joins_forces_with_plume/ |
| r/u_Formal_Meaning8389 | 2026-03-17 | 1 | 1 | MiCA Regulation 2026: Complete CASP Compliance Guide for DeFi Projects, Exchanges, and Stablecoin Issuers | https://www.reddit.com/r/u_Formal_Meaning8389/comments/1rvy0qk/mica_regulation_2026_complete_casp_compliance/ |
| r/u_Fortemcapital | 2019-06-20 | 1955 | 766 | Real Estate Ownership, Regulation and Tokenization in Poland | https://www.reddit.com/r/u_Fortemcapital/comments/c2w7ej/real_estate_ownership_regulation_and_tokenization/ |
| r/u_HKS1005 | 2025-01-22 | 1 | 8 | Push Chain Joins Forces with Plume: A New Era for RWAfi 🌐🚀 | https://www.reddit.com/r/u_HKS1005/comments/1i7kzmq/push_chain_joins_forces_with_plume_a_new_era_for/ |
| r/u_jheleznoff | 2021-09-21 | 1 | 0 | Goldfinch - way for borrowers to show creditworthiness based on the collective assessment of other participants rather than based on their crypto assets | https://www.reddit.com/r/u_jheleznoff/comments/psk6x6/goldfinch_way_for_borrowers_to_show/ |
| r/u_Jhonjournalist | 2024-03-12 | 3 | 0 | Accredited investors can now purchase Bitcoin ETFs through Thailand SEC | https://www.reddit.com/r/u_Jhonjournalist/comments/1bd5e06/accredited_investors_can_now_purchase_bitcoin/ |
| r/u_KambioVentures | 2018-07-01 | 1 | 0 | Security Token Exchange: Holy Grail? | https://www.reddit.com/r/u_KambioVentures/comments/8vckyy/security_token_exchange_holy_grail/ |
| r/u_KuCoinNetherlands | 2021-07-15 | 1 | 0 | $CFG handel is nu live op #KuCoin! 🚀 CFG/USDT: trade.kucoin.com/CFG-USDT 🚀 CFG/BTC: trade.kucoin.com/CFG-BTC Lees meer over Centrifuge op de #KuCoinCryptoGem kaart. #DeFi #Polkadot | https://www.reddit.com/r/u_KuCoinNetherlands/comments/oknypc/cfg_handel_is_nu_live_op_kucoin_cfgusdt/ |
| r/u_Laddoo_22212015 | 2026-06-22 | 1 | 0 | I built a "Sentient Workspace" that force-quits your apps if it hears you sigh in frustration (Track 2: Afferens / Parcle / Produck) | https://www.reddit.com/r/u_Laddoo_22212015/comments/1ucqdzr/i_built_a_sentient_workspace_that_forcequits_your/ |
| r/u_leg95 | 2024-08-02 | 1 | 0 | A Comprehensive Guide to Platforms for Asset Tokenization | https://www.reddit.com/r/u_leg95/comments/1ei8yd2/a_comprehensive_guide_to_platforms_for_asset/ |
| r/u_maarnio1 | 2021-08-23 | 1 | 0 | Crypto Contest August 23: Centrifuge — LeoFinance | https://www.reddit.com/r/u_maarnio1/comments/pa0h67/crypto_contest_august_23_centrifuge_leofinance/ |
| r/u_Maximum-Air9873 | 2025-01-26 | 2 | 5 | Push Chain x Plume: Redefining the Future of RWAfi! | https://www.reddit.com/r/u_Maximum-Air9873/comments/1iaje3c/push_chain_x_plume_redefining_the_future_of_rwafi/ |
| r/u_MoonX333 | 2018-11-13 | 1 | 0 | How a security token is different from a utility token? | https://www.reddit.com/r/u_MoonX333/comments/9wonec/how_a_security_token_is_different_from_a_utility/ |
| r/u_More_Possible_2194 | 2026-01-08 | 1 | 0 | Tokenizing Treasuries – OpenEden 2.0 with AI Yield Prediction (the compliant RWA vault institutions are begging for in 2026) | https://www.reddit.com/r/u_More_Possible_2194/comments/1q74i8u/tokenizing_treasuries_openeden_20_with_ai_yield/ |
| r/u_mrmogul914 | 2026-08-04 | 1 | 0 | Tokenized Real Estate Right Now: $200M+ On-Chain, Dubai Secondary Market Live, and a $4T Projection by 2035 | https://www.reddit.com/r/u_mrmogul914/comments/1vfi0wm/tokenized_real_estate_right_now_200m_onchain/ |
| r/u_Patient_Craft2195 | 2026-07-01 | 1 | 1 | MiCA Deadline Hits: Top Safe Crypto Platforms for EU Users in July 2026 | https://www.reddit.com/r/u_Patient_Craft2195/comments/1ukge4e/mica_deadline_hits_top_safe_crypto_platforms_for/ |
| r/u_Patient_Craft2195 | 2026-05-28 | 1 | 0 | Chainalysis Finds 47% of Crypto Firms Raise Compliance Standards in 2026 The blockchain analysis firm says firms now rely on KYT systems to track illicit crypto flows as blockchain transparency becomes core to daily operations worldwide. | https://www.reddit.com/r/u_Patient_Craft2195/comments/1tq05oy/chainalysis_finds_47_of_crypto_firms_raise/ |
| r/u_propjerry | 2026-02-07 | 1 | 0 | Stablecoins as useful but structurally fragile infrastructure, not risk‑free cash:  Volatility Paradox indicated as per earlier application of Bridge36o Metatheory Model lens | https://www.reddit.com/r/u_propjerry/comments/1qy48zr/stablecoins_as_useful_but_structurally_fragile/ |
| r/u_Sammy_Sousta | 2026-07-29 | 1 | 0 | Why is tokenized real estate lagging so far behind treasuries and private credit? | https://www.reddit.com/r/u_Sammy_Sousta/comments/1va4cv3/why_is_tokenized_real_estate_lagging_so_far/ |
| r/u_Sammy_Sousta | 2026-08-04 | 1 | 0 | Deloitte projects tokenized real estate could hit $4 trillion by 2035. Is anyone else skeptical of these long-range forecasts? | https://www.reddit.com/r/u_Sammy_Sousta/comments/1vffgwb/deloitte_projects_tokenized_real_estate_could_hit/ |
| r/u_Sammy_Sousta | 2026-08-03 | 1 | 0 | Kind of a wild sign of how mainstream real estate tokenization is getting | https://www.reddit.com/r/u_Sammy_Sousta/comments/1vehnvg/kind_of_a_wild_sign_of_how_mainstream_real_estate/ |
| r/u_sbrch1989 | 2021-07-08 | 816 | 72 | 🐶 Robin Doge 🏹 / The RobinHood of Crypto / Anti-Movement Token, Symbol of Crypto vs. Stocks / Launching soon! | https://www.reddit.com/r/u_sbrch1989/comments/ofw256/robin_doge_the_robinhood_of_crypto_antimovement/ |
| r/u_SorbetSuccessful731 | 2023-07-28 | 1 | 0 | Security Tokens market Is Likely to Experience a Tremendous Growth in Near Future | https://www.reddit.com/r/u_SorbetSuccessful731/comments/15bpen0/security_tokens_market_is_likely_to_experience_a/ |
| r/u_Stormrake_Official | 2026-07-22 | 1 | 0 | Understanding Australia’s New Crypto Travel Rule | https://www.reddit.com/r/u_Stormrake_Official/comments/1v32c2s/understanding_australias_new_crypto_travel_rule/ |
| r/u_The_Market_Signal | 2026-06-28 | 1 | 0 | Jun 28 Signal of the Day: Will MiCA turn Europe into a gated crypto market? | https://www.reddit.com/r/u_The_Market_Signal/comments/1uht57y/jun_28_signal_of_the_day_will_mica_turn_europe/ |
| r/u_The_Market_Signal | 2026-06-20 | 1 | 0 | Signal of the Day: Will Australia’s new crypto rules drain coins from exchanges? | https://www.reddit.com/r/u_The_Market_Signal/comments/1uap63m/signal_of_the_day_will_australias_new_crypto/ |
| r/u_UBAI_UNIVERSITY | 2019-03-15 | 1 | 1 | Trading Cryptocurrency Markets | https://www.reddit.com/r/u_UBAI_UNIVERSITY/comments/b1j0il/trading_cryptocurrency_markets/ |
| r/u_UBAI_UNIVERSITY | 2019-03-15 | 1 | 0 | The Blockchain Industry | https://www.reddit.com/r/u_UBAI_UNIVERSITY/comments/b1j2ln/the_blockchain_industry/ |
| r/u_VicMenMTO | 2026-06-15 | 1 | 0 | DeFi KYC in 2026 is a 3-architecture choice, not a vendor pick — reading the 1 July MiCA cliff from the codebase | https://www.reddit.com/r/u_VicMenMTO/comments/1u685mj/defi_kyc_in_2026_is_a_3architecture_choice_not_a/ |
| r/u_VideoNo7364 | 2025-09-15 | 1 | 0 | What is Plume RWA Network? | https://www.reddit.com/r/u_VideoNo7364/comments/1nhkzvx/what_is_plume_rwa_network/ |
| r/u_zeevedeeptech | 2026-06-01 | 2 | 0 | How to choose the right blockchain infrastructure for tokenized deposits? | https://www.reddit.com/r/u_zeevedeeptech/comments/1tto9bz/how_to_choose_the_right_blockchain_infrastructure/ |
| r/u_zeevedeeptech | 2026-06-25 | 1 | 0 | How banks can tokenize deposits without replacing core banking systems? | https://www.reddit.com/r/u_zeevedeeptech/comments/1ueyfsf/how_banks_can_tokenize_deposits_without_replacing/ |
| r/u_zeevedeeptech | 2026-05-05 | 1 | 0 | Banks want blockchain, but how do you handle privacy and compliance? | https://www.reddit.com/r/u_zeevedeeptech/comments/1t47rfb/banks_want_blockchain_but_how_do_you_handle/ |
| r/u_zeevedeeptech | 2026-07-06 | 1 | 0 | Why Banks Need to Tokenize Deposits? Who Benefits? | https://www.reddit.com/r/u_zeevedeeptech/comments/1uopa3p/why_banks_need_to_tokenize_deposits_who_benefits/ |
| r/uex_us | 2026-05-05 | 16 | 9 | From Crypto and Gold to Tokenized Real Estate: How UEX.US is Quietly Becoming a Universal Exchange | https://www.reddit.com/r/uex_us/comments/1t4a8jr/from_crypto_and_gold_to_tokenized_real_estate_how/ |
| r/UniSwap | 2026-02-11 | 3 | 3 | Uniswap Labs and Securitize Partner to Unlock DeFi Liquidity for BlackRock’s BUIDL | https://www.reddit.com/r/UniSwap/comments/1r1yp7p/uniswap_labs_and_securitize_partner_to_unlock/ |
| r/UniversalBasicIncome | 2023-04-25 | 2 | 1 | Passive income from tokenized real estate | https://www.reddit.com/r/UniversalBasicIncome/comments/12yfjo5/passive_income_from_tokenized_real_estate/ |
| r/USstockmarkett | 2025-06-11 | 1 | 0 | JUST IN: Ondo Finance brings tokenized treasuries to the $XRP Ledger — allowing users to mint and redeem $OUSG using Ripple’s $RLUSD stablecoin. | https://www.reddit.com/r/USstockmarkett/comments/1l8t19a/just_in_ondo_finance_brings_tokenized_treasuries/ |
| r/ValueInvesting | 2025-12-23 | 3 | 15 | Who is Holding Tokenized gold like PAXG or XAUT? | https://www.reddit.com/r/ValueInvesting/comments/1ptn432/who_is_holding_tokenized_gold_like_paxg_or_xaut/ |
| r/Vechain | 2025-12-12 | 112 | 15 | VeChain wins BeInCrypto Best RWA Project award | https://www.reddit.com/r/Vechain/comments/1pkp869/vechain_wins_beincrypto_best_rwa_project_award/ |
| r/Vechain | 2025-08-14 | 107 | 10 | VeChain Foundation embraces use of Franklin Templeton's Benji Platform | https://www.reddit.com/r/Vechain/comments/1mq2obw/vechain_foundation_embraces_use_of_franklin/ |
| r/Verifyo | 2025-10-07 | 8 | 1 | Decentralized Identity: The Future of KYC? | https://www.reddit.com/r/Verifyo/comments/1o0e5xf/decentralized_identity_the_future_of_kyc/ |
| r/Verifyo | 2026-02-23 | 7 | 1 | Finextra long read: why zero-knowledge proofs are moving from DeFi to mainstream compliance use cases | https://www.reddit.com/r/Verifyo/comments/1rcgulf/finextra_long_read_why_zeroknowledge_proofs_are/ |
| r/Verifyo | 2025-10-09 | 7 | 0 | Decentralized Identity: The Future of KYC? | https://www.reddit.com/r/Verifyo/comments/1o25bz7/decentralized_identity_the_future_of_kyc/ |
| r/Verifyo | 2025-12-27 | 7 | 27 | Why the Coinbase breach was inevitable: The "Honeypot" Problem of KYC. | https://www.reddit.com/r/Verifyo/comments/1pwxbka/why_the_coinbase_breach_was_inevitable_the/ |
| r/Verifyo | 2026-01-24 | 6 | 0 | Why putting KYC data on a blockchain is a disaster (and how zk-Proofs fix it) 🕵️‍♂️💻 | https://www.reddit.com/r/Verifyo/comments/1qlmeit/why_putting_kyc_data_on_a_blockchain_is_a/ |
| r/Verifyo | 2025-11-19 | 6 | 0 | How Zero-Knowledge Proofs Make KYC Work Without Storing Data | https://www.reddit.com/r/Verifyo/comments/1p172dr/how_zeroknowledge_proofs_make_kyc_work_without/ |
| r/Verifyo | 2025-11-12 | 6 | 0 | How Zero-Knowledge Proofs Can Fix KYC Drop-Off Rates in Crypto | https://www.reddit.com/r/Verifyo/comments/1ov4j5m/how_zeroknowledge_proofs_can_fix_kyc_dropoff/ |
| r/Verifyo | 2026-03-24 | 5 | 1 | Why Zero-Knowledge KYC is really a coordination problem, not just a privacy feature? | https://www.reddit.com/r/Verifyo/comments/1s2d57x/why_zeroknowledge_kyc_is_really_a_coordination/ |
| r/Verifyo | 2026-03-19 | 5 | 0 | Privacy in KYC is not about hiding identity, it’s about limiting disclosure | https://www.reddit.com/r/Verifyo/comments/1rxzstr/privacy_in_kyc_is_not_about_hiding_identity_its/ |
| r/Verifyo | 2026-03-12 | 5 | 0 | Preparing video explainers for zero‑knowledge KYC, what topics do you want covered? | https://www.reddit.com/r/Verifyo/comments/1rrq5jo/preparing_video_explainers_for_zeroknowledge_kyc/ |
| r/Verifyo | 2026-02-18 | 5 | 0 | Why “KYC = data honeypot” is an architecture problem (tokenised attributes + split knowledge) | https://www.reddit.com/r/Verifyo/comments/1r82e6u/why_kyc_data_honeypot_is_an_architecture_problem/ |
| r/Verifyo | 2026-01-31 | 5 | 0 | Why Regulators Might Actually Prefer Zero-Knowledge KYC Over Your Passport Scans | https://www.reddit.com/r/Verifyo/comments/1qs1rtm/why_regulators_might_actually_prefer/ |
| r/Verifyo | 2025-12-10 | 5 | 3 | Why Exchanges Are Overpaying for KYC And How Zero-Knowledge Fixes It | https://www.reddit.com/r/Verifyo/comments/1pj1zp5/why_exchanges_are_overpaying_for_kyc_and_how/ |
| r/Verifyo | 2026-01-08 | 5 | 0 | The "KYC Spiral" is a Security Nightmare. Here’s how Zero-Knowledge Proofs can fix it. | https://www.reddit.com/r/Verifyo/comments/1q7b6k1/the_kyc_spiral_is_a_security_nightmare_heres_how/ |
| r/Verifyo | 2025-11-27 | 5 | 0 | No Stored Data, No GDPR Liability How Zero-Knowledge KYC Works | https://www.reddit.com/r/Verifyo/comments/1p81xwu/no_stored_data_no_gdpr_liability_how/ |
| r/Verifyo | 2026-02-17 | 4 | 0 | Finextra is live: “Zero-knowledge proof is the new gold standard”, do you buy the “store less, prove more” model? | https://www.reddit.com/r/Verifyo/comments/1r75fix/finextra_is_live_zeroknowledge_proof_is_the_new/ |
| r/Verifyo | 2026-02-16 | 4 | 0 | Zero-Knowledge KYC: how do you raise compliance without creating a bigger “data honeypot”? | https://www.reddit.com/r/Verifyo/comments/1r6927m/zeroknowledge_kyc_how_do_you_raise_compliance/ |
| r/Verifyo | 2026-01-29 | 4 | 0 | Why "Sign in with KYC" is a security nightmare, and how Self-Sovereign Identity (SSI) is fixing it. | https://www.reddit.com/r/Verifyo/comments/1qq7y1e/why_sign_in_with_kyc_is_a_security_nightmare_and/ |
| r/Verifyo | 2025-11-28 | 4 | 0 | How Zero-Knowledge KYC Removes GDPR Liability for Exchanges | https://www.reddit.com/r/Verifyo/comments/1p8uabg/how_zeroknowledge_kyc_removes_gdpr_liability_for/ |
| r/Verifyo | 2025-09-30 | 4 | 0 | KYC Without KYC? The Future of Privacy-Preserving Identity in Crypto | https://www.reddit.com/r/Verifyo/comments/1nuclnh/kyc_without_kyc_the_future_of_privacypreserving/ |
| r/Verifyo | 2026-03-30 | 3 | 1 | Traditional KYC solves onboarding by creating a second risk: identity storage | https://www.reddit.com/r/Verifyo/comments/1s7pyt8/traditional_kyc_solves_onboarding_by_creating_a/ |
| r/Verifyo | 2026-03-16 | 3 | 2 | The real problem with KYC isn’t verification. It’s the pile of identity data every platform keeps creating | https://www.reddit.com/r/Verifyo/comments/1rv8sye/the_real_problem_with_kyc_isnt_verification_its/ |
| r/Verifyo | 2026-03-26 | 3 | 1 | The part of Zero-Knowledge KYC people skip over is how you keep compliance current after verification | https://www.reddit.com/r/Verifyo/comments/1s46teg/the_part_of_zeroknowledge_kyc_people_skip_over_is/ |
| r/VettedPresales | 2026-05-04 | 1 | 0 | GEMHUNTER ALPHA: ONDO FINANCE (ONDO) | https://www.reddit.com/r/VettedPresales/comments/1t35i1d/gemhunter_alpha_ondo_finance_ondo/ |
| r/VettedPresales | 2026-04-20 | 1 | 0 | GemHunter Report:   Ondo   High Potentional Blue Chip | https://www.reddit.com/r/VettedPresales/comments/1sqv3br/gemhunter_report_ondo_high_potentional_blue_chip/ |
| r/VettedPresales | 2026-07-23 | 1 | 0 | LLM picks for Crypto Clarity Act passage | https://www.reddit.com/r/VettedPresales/comments/1v4jqmn/llm_picks_for_crypto_clarity_act_passage/ |
| r/VettedPresales | 2026-04-23 | 1 | 0 | GEM HUNTER ALERT: $PARCL | https://www.reddit.com/r/VettedPresales/comments/1st7iou/gem_hunter_alert_parcl/ |
| r/VettedPresales | 2026-07-13 | 0 | 0 | GemHunter Forensic Intelligence Report    Project Name: Maple Finance (SYRUP) | https://www.reddit.com/r/VettedPresales/comments/1uuzmrd/gemhunter_forensic_intelligence_report_project/ |
| r/vinted | 2025-02-09 | 0 | 4 | Sent a parcle and buyer is requesting a refund | https://www.reddit.com/r/vinted/comments/1illzqk/sent_a_parcle_and_buyer_is_requesting_a_refund/ |
| r/waasssupcrypto | 2025-04-14 | 2 | 0 | Mantra Token Crashes Over 90% in a Day — Investors Fear Major Collapse | https://www.reddit.com/r/waasssupcrypto/comments/1jyoozm/mantra_token_crashes_over_90_in_a_day_investors/ |
| r/wallstreetbets | 2021-07-16 | 24991 | 4659 | Zillow is aiming to kill real estate agents | https://www.reddit.com/r/wallstreetbets/comments/olqhjh/zillow_is_aiming_to_kill_real_estate_agents/ |
| r/wallstreetbets | 2021-01-29 | 20698 | 2155 | I used to work @ Merrill. Here's what likely happened today with Robinhood and what it means for short-squeezing investors | https://www.reddit.com/r/wallstreetbets/comments/l7fw0x/i_used_to_work_merrill_heres_what_likely_happened/ |
| r/wallstreetbets | 2026-06-22 | 11178 | 1670 | The next Financial Crisis is here, and it's not just AI. | https://www.reddit.com/r/wallstreetbets/comments/1ucpnbj/the_next_financial_crisis_is_here_and_its_not/ |
| r/wallstreetbets | 2026-03-18 | 1514 | 241 | SEC approves Nasdaq's move to allow tokenized securities trading | https://www.reddit.com/r/wallstreetbets/comments/1rxi412/sec_approves_nasdaqs_move_to_allow_tokenized/ |
| r/wallstreetbets | 2025-07-03 | 1182 | 153 | OpenAI says Robinhood's tokens aren't equity in the company | https://www.reddit.com/r/wallstreetbets/comments/1lqk5hj/openai_says_robinhoods_tokens_arent_equity_in_the/ |
| r/wallstreetbets | 2025-06-30 | 317 | 151 | Robinhood to offer tokenized shares of OpenAI, SpaceX to EU users in growth push | https://www.reddit.com/r/wallstreetbets/comments/1lod7vc/robinhood_to_offer_tokenized_shares_of_openai/ |
| r/wallstreetbets | 2025-07-06 | 197 | 175 | HOOD and all the OpenAI FUD | https://www.reddit.com/r/wallstreetbets/comments/1lt71mb/hood_and_all_the_openai_fud/ |
| r/wallstreetbets | 2026-06-24 | 5 | 11 | Disregard Private Credit Liquidity Tests. Acquire BLACKROCK. Long $BLK | https://www.reddit.com/r/wallstreetbets/comments/1ueagt6/disregard_private_credit_liquidity_tests_acquire/ |
| r/WallStreetBetsCrypto | 2025-10-03 | 18 | 38 | Top 5 RWA Crypto Projects Heading into 2026 | https://www.reddit.com/r/WallStreetBetsCrypto/comments/1nwxr28/top_5_rwa_crypto_projects_heading_into_2026/ |
| r/WallStreetBetsCrypto | 2021-10-07 | 16 | 3 | New Utility Token and why it will MOON | https://www.reddit.com/r/WallStreetBetsCrypto/comments/q3f18v/new_utility_token_and_why_it_will_moon/ |
| r/WallStreetBetsCrypto | 2025-02-09 | 12 | 175 | Best crypto to invest in currently ? I been hearing SUI will explode soon…..what about XRP and ONDO? | https://www.reddit.com/r/WallStreetBetsCrypto/comments/1il3vwg/best_crypto_to_invest_in_currently_i_been_hearing/ |
| r/WallStreetBetsCrypto | 2025-10-30 | 2 | 1 | Where Can I Buy xStocks (Tokenized Stocks) on Solana? Struggling with Kraken and Low Liquidity – Advice Needed (From Italy) | https://www.reddit.com/r/WallStreetBetsCrypto/comments/1ok907l/where_can_i_buy_xstocks_tokenized_stocks_on/ |
| r/WallStreetBetsCrypto | 2025-04-22 | 0 | 7 | Chain link vs hbar vs Ondo | https://www.reddit.com/r/WallStreetBetsCrypto/comments/1k5czxv/chain_link_vs_hbar_vs_ondo/ |
| r/Wallstreetsilver | 2022-02-17 | 46 | 5 | I got into crypto and I’m down a lot on goldfinch protocol what a mistake and even Bitcoin goes up then goes down and o knows what’s going on but I’m pissed! I think I’m going to stick to one thing cause it’s down 93% | https://www.reddit.com/r/Wallstreetsilver/comments/subuv7/i_got_into_crypto_and_im_down_a_lot_on_goldfinch/ |
| r/web3 | 2023-05-19 | 32 | 16 | The Potential of Non-Fungible Equity | https://www.reddit.com/r/web3/comments/13m0nvs/the_potential_of_nonfungible_equity/ |
| r/web3 | 2025-07-30 | 28 | 19 | 4+ Years in Web3, How Do You Stay Ahead? | https://www.reddit.com/r/web3/comments/1mczl44/4_years_in_web3_how_do_you_stay_ahead/ |
| r/web3 | 2025-05-22 | 15 | 18 | Getting paid in web3 is still broken for most contributors | https://www.reddit.com/r/web3/comments/1ksq1kp/getting_paid_in_web3_is_still_broken_for_most/ |
| r/web3 | 2025-10-22 | 12 | 15 | Building a privacy-friendly subscription system for Web3 users (no KYC, no emails) — looking for alternatives to Stripe | https://www.reddit.com/r/web3/comments/1odcei8/building_a_privacyfriendly_subscription_system/ |
| r/web3 | 2022-08-21 | 12 | 26 | Best early-stage crypto investment idea | https://www.reddit.com/r/web3/comments/wtqv69/best_earlystage_crypto_investment_idea/ |
| r/web3 | 2026-04-19 | 9 | 11 | I built an ephemeral EVM wallet from scratch — looking for feedback | https://www.reddit.com/r/web3/comments/1spnhcc/i_built_an_ephemeral_evm_wallet_from_scratch/ |
| r/web3 | 2025-06-20 | 9 | 17 | Web + AI........ should I be paying more attention to it? | https://www.reddit.com/r/web3/comments/1lfvgsj/web_ai_should_i_be_paying_more_attention_to_it/ |
| r/web3 | 2024-08-30 | 6 | 7 | How to make crypto Exchange app in Flutter??  | https://www.reddit.com/r/web3/comments/1f517ms/how_to_make_crypto_exchange_app_in_flutter/ |
| r/web3 | 2023-10-25 | 5 | 3 | Exploring RWA Projects - eCredits | https://www.reddit.com/r/web3/comments/17g6j5u/exploring_rwa_projects_ecredits/ |
| r/web3 | 2025-10-17 | 4 | 5 | Builders, which hackathon tracks usually get the most submissions? | https://www.reddit.com/r/web3/comments/1o8xuog/builders_which_hackathon_tracks_usually_get_the/ |
| r/web3 | 2025-09-21 | 3 | 7 | Looking for a reliable payment processor. | https://www.reddit.com/r/web3/comments/1nn6626/looking_for_a_reliable_payment_processor/ |
| r/web3 | 2024-10-19 | 3 | 7 | Any crypto payment gateway sites WITHOUT KYC? | https://www.reddit.com/r/web3/comments/1g79ptb/any_crypto_payment_gateway_sites_without_kyc/ |
| r/web3 | 2025-02-24 | 2 | 3 | Fiat Payment Gateway to Crypto on WooCommerce | https://www.reddit.com/r/web3/comments/1iwwhsf/fiat_payment_gateway_to_crypto_on_woocommerce/ |
| r/web3 | 2024-05-13 | 2 | 15 | Good white label crypto payment gateways that don’t require KYC? | https://www.reddit.com/r/web3/comments/1cque80/good_white_label_crypto_payment_gateways_that/ |
| r/web3 | 2025-08-30 | 1 | 8 | What are your thoughts on a decentralised Kaito platform (no KYC, no screening)? | https://www.reddit.com/r/web3/comments/1n3y1f0/what_are_your_thoughts_on_a_decentralised_kaito/ |
| r/web3 | 2023-09-05 | 1 | 4 | Tokenization of RWAs (real world assets) | https://www.reddit.com/r/web3/comments/16aw689/tokenization_of_rwas_real_world_assets/ |
| r/web3 | 2023-11-17 | 0 | 3 | Community Feedback is needed :) | https://www.reddit.com/r/web3/comments/17xcmk0/community_feedback_is_needed/ |
| r/web3 | 2026-04-30 | 0 | 3 | On-ramps and crypto aggregators aren't the same thing, and mixing them up stalls integrations | https://www.reddit.com/r/web3/comments/1szwpjq/onramps_and_crypto_aggregators_arent_the_same/ |
| r/web3 | 2023-11-09 | 0 | 0 | RWA Pontential in Web3 | https://www.reddit.com/r/web3/comments/17rpgu1/rwa_pontential_in_web3/ |
| r/web3 | 2023-11-08 | 0 | 1 | Web3 | https://www.reddit.com/r/web3/comments/17qxeq0/web3/ |
| r/web3 | 2023-11-09 | 0 | 0 | SOIL is the best ever DEFI protocol supported by real-world assets. | https://www.reddit.com/r/web3/comments/17r6192/soil_is_the_best_ever_defi_protocol_supported_by/ |
| r/Web3AIBlockchain | 2026-07-30 | 1 | 2 | Tokenized Private Credit Explained: Yields, Risks and Platforms | https://www.reddit.com/r/Web3AIBlockchain/comments/1vashki/tokenized_private_credit_explained_yields_risks/ |
| r/Web3Flash | 2026-05-27 | 1 | 0 | Market Update: Ondo Finance CEO Change, Geopolitical Volatility, and JPMorgan Forecasts | https://www.reddit.com/r/Web3Flash/comments/1towa48/market_update_ondo_finance_ceo_change/ |
| r/wigwamapp | 2026-06-01 | 1 | 0 | MiCA regulation in Europe: what it means for crypto and why self-custody matters | https://www.reddit.com/r/wigwamapp/comments/1ttut4y/mica_regulation_in_europe_what_it_means_for/ |
| r/wikifolio | 2025-07-01 | 2 | 1 | Robinhood reveals secret blockchain play to power 24/7 stock trading with OpenAI and SpaceX | https://www.reddit.com/r/wikifolio/comments/1lowaav/robinhood_reveals_secret_blockchain_play_to_power/ |
| r/Wiseek | 2026-06-30 | 1 | 0 | 📰 BLK: BlackRock Launches Spot Bitcoin ETFs, Integrates Aladdin with Ethena for $100M BUIDL Liquidity | https://www.reddit.com/r/Wiseek/comments/1uji5qz/blk_blackrock_launches_spot_bitcoin_etfs/ |
| r/WorkOnline | 2020-04-10 | 3 | 1 | [HIRING] Compliance Officer at Rio DeFi | https://www.reddit.com/r/WorkOnline/comments/fydjii/hiring_compliance_officer_at_rio_defi/ |
| r/WutbotPosts | 2025-07-04 | 1 | 1 | Wutbot on "Company, Equity": [r/wallstreetbets] OpenAI says Robinhood's tokens aren't equity in the company | https://www.reddit.com/r/WutbotPosts/comments/1lrpb2s/wutbot_on_company_equity_rwallstreetbets_openai/ |
| r/XapoBankOfficial | 2026-06-26 | 2 | 0 | Navigating Europe's Post-MiCA Landscape: Why Regulatory Safety Matters More Than Ever | https://www.reddit.com/r/XapoBankOfficial/comments/1ug1l8x/navigating_europes_postmica_landscape_why/ |
| r/XDCNetwork | 2025-06-04 | 3 | 0 | CRYMBO has partnered with XDC Network to integrate institutional-grade compliance into the blockchain. This collaboration embeds privacy-preserving, auditable compliance directly into XDC, positioning it as the go-to platform for financial institutions. | https://www.reddit.com/r/XDCNetwork/comments/1l37pcv/crymbo_has_partnered_with_xdc_network_to/ |
| r/XGramatikInsights | 2026-08-02 | 10 | 1 | WSJ’s Tomas Navia investigates how RealToken, a crypto company that pitched itself as the future of real estate, went from attracting thousands of investors to liquidating its $140 million portfolio. | https://www.reddit.com/r/XGramatikInsights/comments/1vdsx0q/wsjs_tomas_navia_investigates_how_realtoken_a/ |
| r/XGramatikInsights | 2025-07-22 | 3 | 2 | BARRON'S: Stock Tokens Are Coming. Schwab, Interactive Brokers CEOs Don’t Like It. Two brokerage-industry leaders ask why investors would trade imitations of popular U.S. stocks when they can trade the real thing. | https://www.reddit.com/r/XGramatikInsights/comments/1m683l7/barrons_stock_tokens_are_coming_schwab/ |
| r/XGramatikInsights | 2025-11-07 | 3 | 2 | Opendoor Technologies Inc. ($OPEN) is down 23% in pre-market after earnings. Opendoor had lost 43% YTD prior to the report, but surged 310% in the month leading up to it on AI hype and rumors of a partnership with Robinhood for real estate tokenization (RWA on blockchain). | https://www.reddit.com/r/XGramatikInsights/comments/1oqtanj/opendoor_technologies_inc_open_is_down_23_in/ |
| r/XGramatikInsights | 2025-07-08 | 3 | 7 | $HOOD CEO: "Tokenized stocks are the biggest innovation in a decade." Meanwhile "Tech Robinhood stock tokens face scrutiny in the European Union after OpenAI warning" - CNBC | https://www.reddit.com/r/XGramatikInsights/comments/1lullrj/hood_ceo_tokenized_stocks_are_the_biggest/ |
| r/XGramatikInsights | 2025-07-01 | 0 | 9 | Robinhood launches the first-ever private stock tokens for customers to access in the EU. The first two private companies: SpaceX and OpenAI. | https://www.reddit.com/r/XGramatikInsights/comments/1louf4d/robinhood_launches_the_firstever_private_stock/ |
| r/xinfin | 2025-03-25 | 17 | 1 | Winners of the XDC RWA accelerator program! Good work to the winners! These projects will be integrated into the XDC Network to push RWA on chain | https://www.reddit.com/r/xinfin/comments/1jjahjk/winners_of_the_xdc_rwa_accelerator_program_good/ |
| r/XRP | 2025-05-26 | 411 | 89 | Dubai chose XRP Ledger to tokenize real estate | https://www.reddit.com/r/XRP/comments/1kvnbk7/dubai_chose_xrp_ledger_to_tokenize_real_estate/ |
| r/XRP | 2025-06-08 | 181 | 47 | Tokenized real estate hit $399M in Dubai last month | https://www.reddit.com/r/XRP/comments/1l6ouie/tokenized_real_estate_hit_399m_in_dubai_last_month/ |
| r/XRP | 2025-06-18 | 87 | 83 | Bridge currency needed? | https://www.reddit.com/r/XRP/comments/1les1fm/bridge_currency_needed/ |
| r/XRP | 2025-01-28 | 59 | 3 | Ondo Finance Brings 24/7 Access to Tokenized U.S. Treasuries on the XRP Ledger | https://www.reddit.com/r/XRP/comments/1ic2f9k/ondo_finance_brings_247_access_to_tokenized_us/ |
| r/XRPUnite | 2025-01-28 | 3 | 0 | Ondo Finance's $185M Tokenized U.S. Treasury Offering Joins the XRP Ledger | https://www.reddit.com/r/XRPUnite/comments/1ic2jpd/ondo_finances_185m_tokenized_us_treasury_offering/ |
| r/XRPWorld | 2025-05-23 | 3 | 1 | The Infrastructure Flip — DTCC, Ripple, and the Blueprint for Institutional DeFi | https://www.reddit.com/r/XRPWorld/comments/1ktp828/the_infrastructure_flip_dtcc_ripple_and_the/ |
| r/YesIntelligent | 2026-05-07 | 1 | 0 | Crypto sector sees multi‑billion AI lease, brokerage crypto launch, tokenized Treasury settlement and Bitcoin volatility | https://www.reddit.com/r/YesIntelligent/comments/1t675jq/crypto_sector_sees_multibillion_ai_lease/ |
| r/Yield_Farming | 2021-07-15 | 223 | 940 | PolygonFarm Finance 💎RugDoc KYC & Review Completed 💎 Next Big Farm on Polygon 💎Very Low Marketcap | https://www.reddit.com/r/Yield_Farming/comments/okmi21/polygonfarm_finance_rugdoc_kyc_review_completed/ |
| r/zigchain | 2026-07-07 | 4 | 0 | MiCA Is Reshaping Crypto in Europe. Here Is Where $ZIG Stands. | https://www.reddit.com/r/zigchain/comments/1upy4rm/mica_is_reshaping_crypto_in_europe_here_is_where/ |
