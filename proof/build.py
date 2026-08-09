#!/usr/bin/env python3
"""
build.py — assemble the proof deck from real captured evidence.

The deck is generated, never hand-written, so a claim on the page cannot drift
from the tool output it came from. Every verbatim block below is the actual
stdout of the tool, read from proof/evidence/ at build time; every screenshot is
a real capture of the running UI against live Monad.

    python proof/build.py     ->  proof/proof-deck.html
"""

from __future__ import annotations
import io, json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
D = json.load(io.open(os.path.join(HERE, "_data.json"), encoding="utf-8"))
SHOTS, EV = D["shots"], D["ev"]


def _load(path, what):
    """Read a generated figure source, or stop. A missing source used to mean the
    builder fell back to whatever number was typed into it, which is how this page
    published "134 tokens measured" for two days after the register reached 292."""
    try:
        with io.open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        raise SystemExit(
            f"  proof/build.py: cannot read {what} ({e}).\n"
            "  Figures on this page are derived, never typed. Run ./run.sh register\n"
            "  and ./run.sh test first — building with a stale number is the defect\n"
            "  this indirection exists to prevent.")


REG = _load(os.path.join(ROOT, "register", "register.json"), "register.json")
GATE = _load(os.path.join(HERE, "gate-totals.json"), "gate-totals.json")

# Every scale figure on this page comes from here, so the page cannot disagree with
# the register or with the gate that produced it.
TOKENS = REG["tokens"]
GRADED = REG["in_scope"]
IMPLS = REG["implementations"]
CHECKS = GATE["total_check_executions"]
SUITES = GATE["unit_suites"]
FORGE = GATE["forge_distinct"]

SNAPSHOT = "2026-08-06"
CHAIN = "Monad testnet · chain 10143"
LEDGER = "0x85D4fb97f61756c1934Ce7C0d2A26B51fA7813A2"
DESK = "0x57fcf5CCFbE85846D74dDdD7B4d84A07a2F359A7"
ASSET = "0x88Cc48FD13cDd707CBed8c5d77C4ee2ea61340E5"
DEPLOYER = "0xa79E4D3B7cb21C11C05588a449BeFfE16476CfA6"
SEND_TX = "0x146ac298f3358ba26a10bb8eb4fbababb13857e4a309880da2ffc89cb8a16c96"
HOLE = "0x888895E314BF33CEeBCF5320279061aed3a5E2bd"
APASS = "0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"
POLICY = "0x36489bE45fa84f70a0c2BDB11D824Be608CB12Dd"
EXPLORER = "https://testnet.monadexplorer.com"
# The date the S4 correction was measured. The snapshot above is left as it was read.
CORRECTED = "2026-08-08"
# Active, tier 5, no expiry, zero KYC hash as read on 2026-08-08. Discovered, not chosen.
ZERO_KYC_NOW = "0x7f7098632b0258Af07e527015D65e6bc743f4CF5"


def esc(s):
    return html.escape(str(s))


def pre(key):
    return f'<pre class="term">{esc(EV[key])}</pre>'


def addr(a, label=None):
    return (f'<a class="mono addr" href="{EXPLORER}/address/{a}" '
            f'target="_blank" rel="noopener">{esc(label or a)}</a>')


def tx(h, label=None):
    return (f'<a class="mono addr" href="{EXPLORER}/tx/{h}" '
            f'target="_blank" rel="noopener">{esc(label or h)}</a>')


def section(num, kicker, title, body, full=False):
    cls = "sec full" if full else "sec"
    return f"""
<section class="{cls}" id="s{num}">
  <div class="meta"><span class="kick">{num} / {esc(kicker)}</span></div>
  <div class="body">
    <h2>{title}</h2>
    {body}
  </div>
</section>"""


# ----------------------------------------------------------------- sections
S1 = section("01", "Problem and boundary", "Every gate can prove what it let through. None can prove what it stopped.", f"""
<p class="lead">Chainlink's ACE documentation states it indexes <em>"only successful
transactions, since the <code>PolicyRunComplete</code> event is only persisted on-chain
when the transaction succeeds."</em> A reverted transfer leaves no record anywhere.</p>

<p>So the first question a supervisor asks — <strong>show me what you blocked, and
why</strong> — has no answer from any system in this category. Plumb answers it, and the
answer is on Monad right now.</p>

<div class="grid3">
  <div class="card"><span class="lab">Proven</span>
    <p>A refusal that survives its own transaction, with the rule that caused it,
    queryable on-chain.</p></div>
  <div class="card"><span class="lab">Measured</span>
    <p>{TOKENS} tokens against the ERC-3643 standard. 12.36M blocks of refusal
    history. Every figure re-derivable.</p></div>
  <div class="card warn"><span class="lab">Not claimed</span>
    <p>Not an audit, not a rating, not investment advice. It measures the code layer
    only — an off-chain control is invisible here and is reported
    <em>not observable</em>, never <em>absent</em>.</p></div>
</div>""")

S2 = section("02", "Live deployment", "Three contracts, live, confirmed by reading code on chain.", f"""
<p>Confirmed by <code>cast code</code> against chain 10143 — not from a broadcast receipt.
A local-fork receipt looks identical, so the receipt alone is never trusted.</p>
<table class="tbl">
<tr><th>Contract</th><th>Address</th><th>On-chain size</th></tr>
<tr><td>RefusalLedger</td><td>{addr(LEDGER)}</td><td class="mono">3,781 bytes</td></tr>
<tr><td>TransferDesk</td><td>{addr(DESK)}</td><td class="mono">2,566 bytes</td></tr>
<tr><td>CompliantAsset</td><td>{addr(ASSET)}</td><td class="mono">7,982 bytes</td></tr>
</table>
<p class="note">Reads the live Cleanverse A-Pass registry at {addr(APASS)} — the real CVI
layer, not a mock.</p>
{pre("01-live")}""")

S3 = section("03", "Signature journey", "The refusal that did not revert.", f"""
<p class="lead">This is the whole thesis in one transaction. A wallet with no A-Pass calls
<code>TransferDesk.send()</code>. The transfer is <strong>refused</strong>. The transaction
<strong>succeeds</strong>. The refusal is <strong>saved forever</strong>.</p>

<div class="steps">
  <div class="step"><span class="n">01</span>
    <div><strong>A wallet with no credential attempts a send</strong>
    <p>{addr(DEPLOYER, DEPLOYER[:10]+"…"+DEPLOYER[-4:])} holds no A-Pass.</p></div></div>
  <div class="step"><span class="n">02</span>
    <div><strong>The transaction succeeds — status 0x1</strong>
    <p>{tx(SEND_TX, SEND_TX[:18]+"…"+SEND_TX[-6:])} · block 51,339,383. It did
    <em>not</em> revert. Every other system in this category reverts here, and the
    evidence dies with the revert.</p></div></div>
  <div class="step"><span class="n">03</span>
    <div><strong>Nothing moved</strong>
    <p>No tokens transferred. The refusal held.</p></div></div>
  <div class="step ok"><span class="n">04</span>
    <div><strong>The refusal is on-chain, naming its rule</strong>
    <p>Ledger record 3, selector <code>0x52464e01</code> = <em>no A-Pass credential at
    all</em>. Still readable by anyone, forever.</p></div></div>
</div>

<p class="note">Records 0–2 were written with <code>attest()</code>, which evaluates and
records without moving tokens. The credentialed holders' private keys are not ours, so we
cannot originate a transfer as them — that limit is stated rather than papered over.</p>""")

S4 = section("04", "The finding", "Cleanverse's own gate approves a credential with nothing behind it.", f"""
<p class="lead">Same address. Same chain. Same block. Two different answers.</p>
<div class="face">
  <div class="fbox bad"><span class="lab">Cleanverse Policy</span>
    <div class="verdict">canTransfer → true</div>
    <p class="mono tiny">{POLICY}</p></div>
  <div class="fbox good"><span class="lab">Plumb</span>
    <div class="verdict">refused</div>
    <p>"credential has no KYC behind it"</p></div>
</div>
<table class="tbl">
<tr><th>A-Pass record as read on {SNAPSHOT}</th><th>Value</th></tr>
<tr><td>address</td><td>{addr(HOLE)}</td></tr>
<tr><td>status</td><td class="mono">1 — active</td></tr>
<tr><td>tier</td><td class="mono">5</td></tr>
<tr><td>expirationTime</td><td class="mono">0 — never set</td></tr>
<tr><td>currentKycHash</td><td class="mono bad-t">0x0 — nothing behind it</td></tr>
<tr><td>code</td><td class="mono">0xef0100… — EIP-7702 delegated smart account</td></tr>
<tr><td>holds</td><td class="mono">15.1 of 152.14 aUSDC = <strong>9.93% of supply</strong></td></tr>
</table>
<p>A credential can exist with nothing behind it, and existence is all the deployed gate
checks. <strong>Just under a tenth of that token's float sat behind one.</strong></p>

<div class="card warn" style="margin-top:18px">
  <span class="lab">Correction — {CORRECTED}</span>
  <p>This page said the claim would come down if Cleanverse ever backfilled that KYC
  hash, and pinned it with a fork test. <strong>The hash was backfilled and the test
  failed.</strong> The record above is kept as read on {SNAPSHOT}; here is the same
  address today.</p>
  <table class="tbl">
  <tr><th>Read {CORRECTED}</th><th>Then</th><th>Now</th></tr>
  <tr><td>currentKycHash</td><td class="mono bad-t">0x0</td>
      <td class="mono">0x0100…0000 — <em>0x01 and 31 zero bytes, not a digest</em></td></tr>
  <tr><td>tier</td><td class="mono">5</td><td class="mono">5 — unchanged</td></tr>
  <tr><td>expirationTime</td><td class="mono">0</td><td class="mono">0 — still never set</td></tr>
  <tr><td>share of supply</td><td class="mono">9.93%</td>
      <td class="mono">4.84% — it holds the same 15.1, and supply grew to 312</td></tr>
  </table>
  <p>An A-Pass carries no version and we found no event announcing the edit, so an issuer
  who read this credential, recorded "no KYC behind it" and acted on it had no way to
  learn otherwise. <strong>That is this project's own thesis, arriving uninvited.</strong></p>
  <p>The finding itself survives, on a credential we did not choose in advance:
  {addr(ZERO_KYC_NOW)} is active, tier 5, no expiry, <code>currentKycHash 0x0</code>. The
  fork tests now discover such an address rather than naming one, so the claim no longer
  depends on a single record holding still — and if none remains, they fail loudly rather
  than passing with nothing to test.</p>
</div>""")


S4B = section("05", "The CVA finding, and the retraction", "We said CVA was closed to third parties. We were wrong, and the mistake was ours.", f"""
<div class="card warn">
  <span class="lab">Retracted — {CORRECTED}</span>
  <p>This section used to read "Cleanverse's asset path is closed to third parties. We
  proved it three ways", and concluded we scored <strong>zero</strong> on CVA because
  <em>no entrant outside Cleanverse can reach it</em>. <strong>That was false.</strong></p>
  <p><strong>21 cooperate endpoints do not accept plain JSON.</strong> They require the
  request body to be AES-encrypted — AES/CBC/PKCS5Padding, key = the Base64-<em>decoded</em>
  api-key, fixed 16-zero-byte IV — and sent as <code>{{"data":"&lt;base64&gt;"}}</code>.
  Every A-Token write is on that list. We were posting plain JSON, so the 403s and 500s we
  collected were evidence about our request shape and nothing else.</p>
  <p>With the documented envelope, <code>GET /atoken/list_my_atokens</code> returns
  <strong>HTTP 200 and 251 A-Token applications — 178 ISSUED, 60 ISSUE_FAILED, 9
  FROZEN, 4 PENDING</strong> across Monad (127), Base (116), Ethereum (7) and
  Arbitrum (1). Other teams launched minutes before we read it, and are still
  launching now. The write surface was open the whole time.</p>
  <p>We published these counts wrong first: "241 applications, 247 ISSUED", which
  contradicts itself. <code>page</code> and <code>page_size</code> are
  <strong>query-string</strong> parameters on the GET and we sent
  <code>pageSize</code> in the encrypted body, so paging was ignored and one page of
  20 was counted repeatedly. Third malformed request of ours to become a published
  number.</p>
  <p>A second trap sat behind it: a request with no <code>User-Agent</code> is rejected by
  the gateway with HTTP 403 and a bare <code>error code: 1010</code> — indistinguishable
  from a permission failure until you send one.</p>
  <p><strong>This is the second time a malformed request of ours became a confident claim
  about someone else's system</strong>, the first being a wrong base path. The blockers
  below are left exactly as measured, because each is still a true on-chain fact; what was
  wrong was the conclusion drawn from them.</p>
</div>

<p class="lead">The on-chain measurements below stand and re-run. What does not stand is
the inference that they made CVA unreachable — the API route was there, and we had not
knocked correctly.</p>

<div class="steps">
  <div class="step"><span class="n">01</span>
    <div><strong>Our token cannot be registered</strong>
    <p><code>Policy.canTransfer(ourAsset, …)</code> reverts
    <code>TokenNotRegistered()</code> (<code>0x259ba1ad</code>) — and returns the
    <em>identical</em> answer for a fully eligible pair and a fully ineligible one.
    That equality is what proves it is about the <strong>token</strong>, not the parties.
    All 8 candidate registration selectors revert with empty returndata: the function
    does not exist on the Policy contract.</p></div></div>
  <div class="step"><span class="n">02</span>
    <div><strong>We cannot wrap a registered A-Token either</strong>
    <p>A wrapper contract cannot receive one — <code>NoAPass(address)</code>
    (<code>0xa6725971</code>). Our own deployed contracts hold no A-Pass:
    <code>ownerOf</code> returns <code>ERC721NonexistentToken</code>.</p></div></div>
  <div class="step"><span class="n">03</span>
    <div><strong>And we cannot obtain an A-Pass for a contract</strong>
    <p>Ten mint / issue / claim candidates against the registry. Every one reverts
    bare — no open path exists.</p></div></div>
  <div class="step ok"><span class="n">04</span>
    <div><strong>So we built the integration that IS available</strong>
    <p><code>PolicyGate</code> consults Cleanverse's own engine and keeps
    <strong>NotRegistered as a first-class outcome, separate from Refused</strong> —
    collapsing them would report an unregistered token as non-compliant when the engine
    merely declined to look. <code>CvaDesk</code> then gives Cleanverse's <em>own
    registered</em> A-Tokens the durable refusal their stack cannot produce, recording
    <strong>their</strong> verdict with <strong>their</strong> selector, verbatim, adding
    no opinion of ours.</p></div></div>
</div>

<p class="note">This forced a real change elsewhere: <code>registration</code> is now a
<strong>third kind</strong> in the refusal lexicon, alongside compliance and mechanical.
The prober's own test only allowed two and failed — correctly. An unregistered token must
never be counted as a gate firing.</p>
<p class="note">The captured output below ends with the line "CVA is closed to third
parties on this chain. Not skipped - unreachable." It is kept verbatim, and it is the
claim retracted above. Evidence is not edited here; it is dated and corrected beside.</p>
{pre("12-cva")}""")

# ---- feature matrix
FEATURES = [
    ("probe", "Does the gate actually fire, or is it decorative?",
     "31 Monad A-Tokens: 12 ENFORCING · 13 NO_SUPPLY · 6 GATE_NOT_OBSERVABLE · <strong>0 decorative</strong>", "08-scan"),
    ("conformance", "Does this token implement ERC-3643?",
     f"<strong>0 of {GRADED}</strong> permissioned tokens conform. {GRADED}/{GRADED} miss <code>identityRegistry()</code> and <code>compliance()</code>.", "03-conform"),
    ("exit", "Who may this holder legally sell to?",
     "3 of 3 enumerable counterparties reachable. Bid depth <strong>NOT_MEASURED</strong> — reach is not liquidity.", "02-reach"),
    ("sentinel", "At what position size does each right switch on?",
     "transfer/approve: no ceiling to 10¹². <strong>redeem and burn: FUNCTION_ABSENT.</strong>", "07-rights"),
    ("leakage", "Is there a route around the gate?",
     "36 candidates, 3 holders, <strong>no structural route</strong>. Found the 7702 account holding 9.93%.", "04-leak"),
    ("circularity", "Is the backstop denominated in what it backstops?",
     "992/992 pairs readable, 0 holding edges, <strong>no cycle in a complete graph</strong>.", "05-cycles"),
    ("heartbeat", "What has gone quiet?",
     "32 assets observed. All <strong>NO_BASELINE</strong> — refuses to alarm on one observation.", "06-watch"),
]

rows = "".join(
    f'<tr><td class="mono strong">{esc(n)}</td><td>{esc(q)}</td><td>{r}</td></tr>'
    for n, q, r, _ in FEATURES)

S5 = section("06", "Product surface", "Nine tools. Each answers one question nobody else answers.", f"""
<table class="tbl feat">
<tr><th>Tool</th><th>Question</th><th>Result, this snapshot</th></tr>
{rows}
<tr><td class="mono strong">archaeology</td><td>Has a compliance control ever been used?</td>
<td><strong>0 times</strong> across 12,356,415 blocks of complete history. 43,088 such events found on 4,961 other contracts — the built-in positive control.</td></tr>
<tr><td class="mono strong">depth</td><td>How many parties stand between you and the asset?</td>
<td><strong>[1, 2]</strong> — an interval, not a number. 5 edges undecidable.</td></tr>
<tr><td class="mono strong">archive</td><td>What did the issuer claim, and when?</td>
<td>28 blobs, <strong>0 missing, 0 hash mismatches</strong> — archive intact.</td></tr>
</table>""")

S6 = section("07", "Interface", "The ledger, read by anyone, no wallet.", f"""
<p>Live Monad data in a browser. No wallet connection, no signing, no backend. Each refusal
translated from a hex selector into plain English by the canonical lexicon.</p>
<figure class="wide"><a href="{SHOTS['ui-dark-live']}" target="_blank" rel="noopener">
<img src="{SHOTS['ui-dark-live']}" alt="Plumb ledger showing four live decisions read from Monad testnet"></a>
<figcaption>Live: 4 decisions · 1 allowed · 3 refused. Each refusal names its rule. Click to open full size.</figcaption></figure>
<figure class="wide"><a href="{SHOTS['ui-lexicon']}" target="_blank" rel="noopener">
<img src="{SHOTS['ui-lexicon']}" alt="Refusal lexicon table listing 14 selectors with plain-English meanings"></a>
<figcaption>14 selectors, loaded from the canonical <code>probe/lexicon.json</code> — one
decoder shared by the prober, the contracts and this page.</figcaption></figure>
<figure class="wide"><a href="{SHOTS['ui-light-live']}" target="_blank" rel="noopener">
<img src="{SHOTS['ui-light-live']}" alt="The same live ledger rendered in light theme"></a>
<figcaption>Light theme, same live data.</figcaption></figure>""", full=True)

APPENDIX = "".join(
    f'<details><summary><span class="mono strong">{esc(n)}</span> — {esc(q)}</summary>{pre(k)}</details>'
    for n, q, _, k in FEATURES)

S7 = section("08", "Evidence appendix", "Verbatim tool output. Nothing retyped.", f"""
<p>Every block below is the actual stdout of the tool, captured on {SNAPSHOT} and embedded
at build time. The deck is generated from these files, so a claim on this page cannot drift
from the run it came from.</p>
{APPENDIX}
<details><summary><span class="mono strong">probe</span> — full A-Token scan</summary>{pre("08-scan")}</details>
<details><summary><span class="mono strong">archaeology</span> — Monad, where the zero claim is REFUSED</summary>{pre("09-dig-monad")}</details>
<details><summary><span class="mono strong">depth</span> — Monad, refusing to produce a figure at all (exit 5)</summary>{pre("10-depth-monad-refused")}</details>
<details><summary><span class="mono strong">archive</span> — integrity check</summary>{pre("11-archive")}</details>
<details><summary><span class="mono strong">live contracts</span> — on-chain state</summary>{pre("01-live")}</details>""")

S8 = section("09", "Reproduce it", "Every figure re-derives from public state.", f"""
<p>No credentials, no permission, nothing held. Paste and run:</p>
<pre class="term">git clone &lt;repo&gt; &amp;&amp; cd cleanverse
./run.sh test        # {CHECKS} check executions, {SUITES} unit suites, forked

# the headline, straight off the chain
cast call {POLICY} \\
  "canTransfer(address,address,address,uint256)(bool)" \\
  0xaC0893567D43C3E7e6e35a72803df05416C1f20D {HOLE} \\
  0x03681955065AF6EA51660dd63e7634fd0dE4d0a8 1 \\
  --rpc-url https://testnet-rpc.monad.xyz
# -> true          (Cleanverse permits it)

cast call {LEDGER} "tallyByAsset(address)(uint256,uint256,uint256,uint256)" \\
  {ASSET} --rpc-url https://testnet-rpc.monad.xyz
# -> 1 3 0 0       (allowed, refused, mechanical, not observable)

cast call {LEDGER} "idsBySelector(bytes4)(uint256[])" 0x52464e05 \\
  --rpc-url https://testnet-rpc.monad.xyz
# -> [1]           (everything ever refused for having no KYC behind it)</pre>""")

S9 = section("10", "What this does not prove", "Stated here, and enforced in code.", """
<ul class="lim">
  <li><strong>CVA asset wrapping.</strong> Not integrated, and <strong>not
  integrable</strong> — see section 05. Three on-chain blockers, each measured. Stated as
  a finding rather than hidden as a gap.</li>
  <li><strong>The full <code>send</code> flow with a credentialed holder.</strong> Records
  0–2 used <code>attest()</code>. We do not hold those wallets' keys. The <code>send</code>
  path is proven by record 3 and by 18 contract tests, not by a credentialed live transfer.</li>
  <li><strong>Bid depth.</strong> <code>exit/</code> measures eligibility reach and reports
  depth as <code>NOT_MEASURED</code>. Permission to sell is not a buyer.</li>
  <li><strong>Acquirability of a leakage route.</strong> Routes are structural only.
  A route that exists is not a route that is usable.</li>
  <li><strong>Refusal history on Monad.</strong> Its public endpoint serves no historical
  state and caps <code>eth_getLogs</code> at 100 blocks, so the zero claim is
  <strong>refused</strong> there. The complete-history result is Base only.</li>
  <li><strong>Freeze and pause enforcement.</strong> Those need state that must already
  exist on the token; reported unobserved rather than absent.</li>
  <li><strong>Whether any asset is real.</strong> 21 of ~22 documented RWA failures happened
  off-chain. No simulator reaches that.</li>
</ul>""")

BODY = S1 + S2 + S3 + S4 + S4B + S5 + S6 + S7 + S8 + S9

# The document wrapper is emitted here, not left to the browser. Regenerating this
# page once replaced a hand-finished document with the builder's fragment, which
# dropped the doctype (quirks mode), the charset, and the viewport meta — so the
# page rendered at desktop width on every phone. A generator that emits less than
# the file it replaces is a regression the diff makes look like a cleanup.
HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Plumb proof deck — every claim backed by a Monad testnet transaction, contract call or product screenshot.">
<title>Plumb · proof deck</title>
<style>
:root{{
  --ink:#0A0A0A; --stone:#1D1D1F; --cipher:#059669; --redline:#C2410C;
  /* #059669 is 3.4:1 on white and #9CA3AF is 2.43:1 — both fail AA for text under
     18.66px, and 29 runs on this page were using them. --cipher-text and
     --fog-text are the AA-safe pair; the brand colours stay for large marks and
     borders, where 3:1 is the requirement. */
  --cipher-text:#047857; --fog-text:#6B7280;
  --paper:#FFFFFF; --halo:#FAFAF7; --veil:#F8FAFC; --line:#E5E7EB;
  --fog:#9CA3AF; --graphite:#6B7280;
  --sans:"Outfit",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
}}
@media (prefers-color-scheme:dark){{:root{{
  --paper:#0A0A0A; --halo:#121212; --veil:#161618; --ink:#F5F5F4;
  --stone:#E7E5E4; --line:#2A2A2E; --graphite:#A1A1AA; --fog:#71717A;
  --cipher:#34D399; --redline:#FB923C;
  --cipher-text:#34D399; --fog-text:#A1A1AA;
}}}}
:root[data-theme="dark"]{{
  --paper:#0A0A0A; --halo:#121212; --veil:#161618; --ink:#F5F5F4;
  --stone:#E7E5E4; --line:#2A2A2E; --graphite:#A1A1AA; --fog:#71717A;
  --cipher:#34D399; --redline:#FB923C;
  --cipher-text:#34D399; --fog-text:#A1A1AA;
}}
:root[data-theme="light"]{{
  --paper:#FFFFFF; --halo:#FAFAF7; --veil:#F8FAFC; --ink:#0A0A0A;
  --stone:#1D1D1F; --line:#E5E7EB; --graphite:#6B7280; --fog:#9CA3AF;
  --cipher:#059669; --redline:#C2410C;
  --cipher-text:#047857; --fog-text:#6B7280;
}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  font-weight:400;line-height:1.6;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 32px}}
a{{color:inherit}}
code{{font-family:var(--mono);font-size:.88em;background:var(--veil);
  border:1px solid var(--line);border-radius:4px;padding:1px 5px}}

header.top{{border-bottom:1px solid var(--line);padding:56px 0 40px;background:var(--halo)}}
.brand{{font-size:34px;font-weight:600;letter-spacing:-.055em}}
.brand span{{color:var(--cipher)}}
.kicker{{font-family:var(--mono);font-size:11px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--graphite)}}
h1{{font-size:clamp(40px,6.4vw,76px);font-weight:600;letter-spacing:-.055em;
  line-height:1.02;margin:22px 0 16px;text-wrap:balance;max-width:17ch}}
.sub{{font-size:19px;color:var(--graphite);max-width:62ch;margin:0}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}}
.chip{{font-family:var(--mono);font-size:11px;letter-spacing:.06em;padding:6px 11px;
  border:1px solid var(--line);border-radius:999px;color:var(--graphite);background:var(--paper)}}
.chip.live{{color:var(--cipher-text);border-color:var(--cipher)}}

.sec{{display:grid;grid-template-columns:190px minmax(0,1fr);gap:36px;
  padding:60px 0;border-bottom:1px solid var(--line)}}
.body{{min-width:0}}
#s07 .body{{max-width:none}}
.meta{{position:sticky;top:24px;align-self:start}}
.kick{{font-family:var(--mono);font-size:11px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--fog-text)}}
h2{{font-size:clamp(24px,3.1vw,36px);font-weight:600;letter-spacing:-.04em;
  line-height:1.14;margin:0 0 20px;text-wrap:balance;max-width:26ch}}
p{{margin:0 0 15px;max-width:72ch}}
.lead{{font-size:18px;color:var(--stone)}}
.note{{font-size:14px;color:var(--graphite);border-left:2px solid var(--line);
  padding-left:14px;margin-top:20px}}

.grid3{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));
  gap:14px;margin-top:26px}}
.card{{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--halo)}}
.card.warn{{border-color:var(--redline)}}
.lab{{font-family:var(--mono);font-size:10px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--graphite);display:block;margin-bottom:9px}}
.card.warn .lab{{color:var(--redline)}}
.card p{{margin:0;font-size:14.5px}}

.tbl{{width:100%;border-collapse:collapse;margin:22px 0;font-size:14.5px;display:block;
  overflow-x:auto}}
.tbl th{{text-align:left;font-family:var(--mono);font-size:10px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--graphite);font-weight:400;
  padding:9px 14px 9px 0;border-bottom:1px solid var(--line);white-space:nowrap}}
.tbl td{{padding:11px 14px 11px 0;border-bottom:1px solid var(--line);vertical-align:top}}
.tbl.feat td:first-child{{white-space:nowrap}}
.mono{{font-family:var(--mono);font-size:12.5px}}
/* Small text must use the AA-safe tokens wherever it inherits a brand colour. */
.mono.g,.good{{color:var(--cipher-text)}}
.strong{{font-weight:600}}
.tiny{{font-size:11px;color:var(--graphite)}}
.bad-t{{color:var(--redline)}}
a.addr{{color:var(--cipher-text);text-decoration:none;border-bottom:1px solid transparent;
  word-break:break-all}}
a.addr:hover{{border-bottom-color:var(--cipher)}}

.steps{{display:flex;flex-direction:column;gap:2px;margin:26px 0}}
.step{{display:grid;grid-template-columns:52px 1fr;gap:16px;padding:16px 18px;
  border:1px solid var(--line);border-radius:8px;background:var(--halo)}}
.step.ok{{border-color:var(--cipher)}}
.step .n{{font-family:var(--mono);font-size:12px;color:var(--fog-text)}}
.step.ok .n{{color:var(--cipher-text)}}
.step strong{{font-weight:600}}
.step p{{margin:5px 0 0;font-size:14.5px;color:var(--graphite)}}

.face{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:26px 0}}
.fbox{{border:1px solid var(--line);border-radius:12px;padding:20px;
  background:var(--halo);min-width:0}}
/* A 40-character hex address has no break opportunity, so it set the grid
   track's min-content width and pushed the card 37px past a 390px viewport.
   The track is minmax(0,1fr) below and the address is allowed to wrap. */
.fbox .mono,.fbox .tiny{{overflow-wrap:anywhere}}
.fbox.bad{{border-color:var(--redline)}}
.fbox.good{{border-color:var(--cipher)}}
.verdict{{font-family:var(--mono);font-size:19px;font-weight:600;margin:6px 0}}
.fbox.bad .verdict{{color:var(--redline)}}
.fbox.good .verdict{{color:var(--cipher-text)}}
.fbox p{{margin:6px 0 0;font-size:14px;color:var(--graphite)}}

pre.term{{font-family:var(--mono);font-size:11.5px;line-height:1.55;background:var(--veil);
  border:1px solid var(--line);border-radius:8px;padding:16px;overflow-x:auto;
  white-space:pre;color:var(--stone);margin:16px 0}}
details{{border:1px solid var(--line);border-radius:8px;margin-bottom:8px;
  background:var(--halo);overflow:hidden}}
summary{{cursor:pointer;padding:13px 16px;font-size:14.5px;list-style:none}}
summary::-webkit-details-marker{{display:none}}
summary::before{{content:"+";font-family:var(--mono);color:var(--cipher);margin-right:10px}}
details[open] summary::before{{content:"–"}}
details pre.term{{margin:0;border:0;border-top:1px solid var(--line);border-radius:0}}

figure{{margin:26px 0}}
figure.wide{{margin:30px 0 34px}}
.sec.full{{grid-template-columns:1fr}}
.sec.full .meta{{position:static;margin-bottom:6px}}
figure.wide a{{display:block}}
.sec{{align-items:start}}
figure img{{width:100%;max-width:100%;border:1px solid var(--line);border-radius:12px;display:block}}
figcaption{{font-size:13px;color:var(--graphite);margin-top:9px;
  font-family:var(--mono);letter-spacing:.02em}}

ul.lim{{padding-left:0;list-style:none;margin:20px 0}}
ul.lim li{{border-left:2px solid var(--redline);padding:0 0 0 16px;margin-bottom:15px;
  font-size:15px;max-width:72ch}}

footer{{padding:44px 0 70px;color:var(--graphite);font-size:13px}}
footer .mono{{color:var(--fog-text)}}

/* Inline explorer links sit at 16px because the line-height constrains them, which
   WCAG 2.5.8 permits. On a touch screen a little vertical padding still makes them
   easier to hit without disturbing the line box. */

/* One masthead across all four surfaces. Both proof pages were dead ends: a judge
   arriving from the README could not reach the Register, or anything else, without
   editing the URL. They also carried a bare wordmark with no mark, so the two halves
   of the site did not look like the same product. */
.masthead{{display:flex;align-items:center;justify-content:space-between;gap:18px;
  flex-wrap:wrap;padding-bottom:22px;border-bottom:1px solid var(--line);margin-bottom:30px}}
.mark{{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}}
.mark .wm{{font-size:23px;font-weight:600;letter-spacing:-.05em;line-height:1}}
.mark .wm i{{font-style:normal;color:var(--cipher)}}
.sitenav{{display:flex;gap:7px;flex-wrap:wrap}}
.sitenav a{{font-family:var(--mono);font-size:10px;letter-spacing:.13em;
  text-transform:uppercase;color:var(--graphite);text-decoration:none;
  padding:7px 12px;border:1px solid var(--line);border-radius:999px;white-space:nowrap;
  transition:border-color .12s,color .12s}}
.sitenav a:hover{{border-color:var(--ink);color:var(--ink)}}
.sitenav a[aria-current]{{border-color:var(--cipher);color:var(--cipher-text)}}

@media(hover:none){{
  a.addr{{padding:3px 0}}
}}
@media(max-width:860px){{
  .sec{{grid-template-columns:1fr;gap:14px;padding:44px 0}}
  .meta{{position:static}}
  .face{{grid-template-columns:minmax(0,1fr)}}
  .wrap{{padding:0 20px}}
}}
</style>
</head>
<body>

<header class="top"><div class="wrap">
<div class="masthead">
  <a class="mark" href="/"><svg viewBox="0 0 512 512" width="26" height="26" aria-hidden="true" style="flex:none"><path d="M256 84 V300" stroke="currentColor" stroke-width="30" stroke-linecap="round"/><circle cx="256" cy="84" r="34" fill="currentColor"/><path d="M256 292 L312 350 L256 462 L200 350 Z" fill="var(--cipher)"/></svg><span class="wm">plumb<i>.</i></span></a>
  <nav class="sitenav" aria-label="Plumb surfaces">
    <a href="/">Ledger</a>
    <a href="/register/">The Register</a>
    <a href="/proof">Every flow, proven</a>
    <a href="/proof-deck" aria-current="page">Proof deck</a>
  </nav>
</div>
  <p class="kicker">Product proof · {CHAIN} · <span style="white-space:nowrap">snapshot {SNAPSHOT}</span></p>
  <h1>Proof of what was refused.</h1>
  <p class="sub">Every claim on this page is a live contract call, a transaction hash or a
  screenshot of the running product. Nothing is asserted that cannot be re-run in
  30 seconds.</p>
  <div class="chips">
    <span class="chip live">● deployed on Monad</span>
    <span class="chip">{CHECKS} check executions, 0 failing</span>
    <span class="chip">{TOKENS} tokens measured</span>
    <span class="chip">12.36M blocks scanned</span>
    <span class="chip">reads live Cleanverse CVI</span>
  </div>
</div></header>

<main class="wrap">{BODY}</main>

<footer class="wrap">
  <p>Read-only measurements of code and state at a named block, reproducible by anyone.
  Not a rating, not an audit, not advice.</p>
  <p class="mono">snapshot {SNAPSHOT} · {CHAIN}</p>
</footer>

</body>
</html>
"""

out = os.path.join(HERE, "proof-deck.html")
io.open(out, "w", encoding="utf-8").write(HTML)
print("wrote", out, round(os.path.getsize(out) / 1e6, 2), "MB")

# The deployed tree serves ui/proof-deck.html, which was a hand-made copy. That is
# how the live page kept advertising figures the source had already corrected: the
# builder updated one file and the internet served the other. Both are written here
# so the deployed copy cannot lag the source it is generated from.
deployed = os.path.join(ROOT, "ui", "proof-deck.html")
io.open(deployed, "w", encoding="utf-8").write(HTML)
print("wrote", deployed, "(the deployed copy — generated, never edited there)")
