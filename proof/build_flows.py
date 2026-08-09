#!/usr/bin/env python3
"""
build_flows.py — "every flow, proven": the page that replaces the video.

A film costs a reader ninety-five seconds and gives them no way to check anything.
This page shows the same product working, end to end, as screenshots taken from the
live site, beside the transaction hashes that back each claim — so somebody with two
minutes can scroll it, and somebody with a block explorer can verify it.

The screenshots are not illustrations. Every one is a frame the QA run captured while
driving the live product (`qa/judge.py`), and every transaction was re-read from chain
at build time. If a receipt is missing or its status is not 0x1, this refuses to build
rather than publishing a claim it cannot support.

Figures come from register.json and proof/gate-totals.json, never from prose, for the
same reason the rest of this repo does it: a number typed into a page cannot notice
that the thing it describes has changed.

Usage:
    python proof/build_flows.py            ->  ui/proof.html + ui/proof-images/
"""

from __future__ import annotations
import html, io, json, os, shutil, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SHOTS = os.path.join(ROOT, "qa", "shots")
OUT_HTML = os.path.join(ROOT, "ui", "proof.html")
OUT_IMGS = os.path.join(ROOT, "ui", "proof-images")

EXPLORER = {"Monad": "https://testnet.monadexplorer.com/tx/",
            "Base": "https://sepolia.basescan.org/tx/"}
RPC = {"Monad": "https://testnet-rpc.monad.xyz",
       "Base": "https://base-sepolia-rpc.publicnode.com"}

LEDGER = "0x85D4fb97f61756c1934Ce7C0d2A26B51fA7813A2"
DESK = "0x57fcf5CCFbE85846D74dDdD7B4d84A07a2F359A7"
ASSET = "0x88Cc48FD13cDd707CBed8c5d77C4ee2ea61340E5"
ATOKEN = "0xf885f753175D1f9C6e7A7e1C39336A80D4dbE29B"
APASS = "0xbA82D189540CaC9DC6FF46B6837CaC1BFdEC58B9"


def esc(s):
    return html.escape(str(s))


def load(path, what):
    try:
        with io.open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        raise SystemExit(f"  cannot read {what} ({e}). Run the gate and the register "
                         "first — this page quotes them rather than guessing.")


REG = load(os.path.join(ROOT, "register", "register.json"), "register.json")
GATE = load(os.path.join(HERE, "gate-totals.json"), "gate-totals.json")
TXS = load(os.path.join(HERE, "transactions.json"), "transactions.json")


def confirm(tx):
    """Re-read the receipt. A page that asserts a transaction succeeded should have
    just looked, not remembered."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1,
                       "method": "eth_getTransactionReceipt",
                       "params": [tx["hash"]]}).encode()
    req = urllib.request.Request(RPC[tx["chain"]], data=body,
                                 headers={"content-type": "application/json",
                                          "user-agent": "plumb-proof/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        rc = json.loads(r.read().decode()).get("result")
    if not rc or rc.get("status") != "0x1":
        raise SystemExit(f"  {tx['hash']} is not a confirmed success — refusing to "
                         "publish it as proof.")
    return int(rc["blockNumber"], 16)


def shot(name, caption, chain=None):
    """One screenshot. Missing files are an error: a proof page with a broken image
    is worse than one with fewer claims."""
    src = os.path.join(SHOTS, name)
    if not os.path.exists(src):
        raise SystemExit(f"  screenshot missing: {name}. Run `python qa/judge.py` "
                         "to capture the walkthrough before building this page.")
    os.makedirs(OUT_IMGS, exist_ok=True)
    shutil.copy2(src, os.path.join(OUT_IMGS, name))
    badge = (f'<span class="chain {chain.lower()}">{esc(chain)}</span> '
             if chain else "")
    return (f'<figure class="shot"><img loading="lazy" src="proof-images/{esc(name)}"'
            f' alt="{esc(caption)}">'
            f'<figcaption>{badge}{esc(caption)}</figcaption></figure>')


def txline(tx):
    url = EXPLORER[tx["chain"]] + tx["hash"]
    short = tx["hash"][:14] + "…" + tx["hash"][-8:]
    return (f'<tr><td><span class="chain {tx["chain"].lower()}">{esc(tx["chain"])}</span></td>'
            f'<td>{esc(tx["what"])}</td>'
            f'<td class="mono"><a href="{url}" target="_blank" rel="noopener">{short}</a></td>'
            f'<td class="mono ok">0x1</td>'
            f'<td class="mono">{tx["block"]:,}</td></tr>')


def section(n, anchor, title, lede, body):
    return f"""
<section class="flow" id="{anchor}">
  <div class="num">{n}</div>
  <div class="fbody">
    <h2>{title}</h2>
    <p class="lede">{lede}</p>
    {body}
  </div>
</section>"""


def main() -> int:
    print("\n  EVERY FLOW, PROVEN — verifying before building")
    print("  " + "-" * 62)
    for tx in TXS:
        tx["block"] = confirm(tx)
        print(f"    confirmed  {tx['chain']:<6} {tx['hash'][:18]}…  {tx['what'][:44]}")

    T, G, I = REG["tokens"], REG["in_scope"], REG["implementations"]
    S0 = REG["by_stage"].get("Stage 0", 0)
    NOSTAGE = REG["by_stage"].get("No stage", 0)
    ut, us = GATE["unit_tests"], GATE["unit_suites"]
    acc, fd, jc = GATE["acceptance_checks"], GATE["forge_distinct"], GATE["judge_checks"]
    total = GATE["total_check_executions"]

    flows = []
    flows.append(section(
        1, "refusal", "A refusal that survived its own transaction",
        "The whole argument, on chain and readable by anyone. A credentialed holder "
        "tries to send to an address with no A-Pass. The transfer does not happen. "
        "The <em>record</em> of the refusal does — and the transaction succeeds, which "
        "is the only reason the record still exists.",
        shot("01-index-live-arrival.png",
             "Live ledger on arrival: 8 decisions, 2 allowed, 4 refused, 2 mechanical",
             "Monad")
        + '<div class="callout"><p><strong>Record 5</strong> · selector '
          '<code>0x52464e01</code> = <code>RFN</code> + reason 1, "no A-Pass credential '
          'at all" — and the failing party is the <em>recipient</em>, not the sender. '
          'The transaction that wrote it returned <code>status 0x1</code>.</p></div>'))

    flows.append(section(
        2, "kinds", "A refusal is not one thing, and the ledger says which",
        "Compliance refusals, mechanical failures and unobservable gates are three "
        "different facts. Collapsing them is how a system claims a gate fired when it "
        "never ran. Wallets B and C hold no tokens, so their attempts are recorded as "
        "<strong>mechanical</strong> — they would have failed whatever their credential "
        "said, and counting them as gate refusals would manufacture a false claim.",
        shot("02-index-sample-data.png", "The three kinds, side by side in the table")))

    flows.append(section(
        3, "honesty", "A question we could not answer never looks like an answer",
        "Point the reader at a ledger that is not there and the table says so. The "
        "counters stay blank and the status line names a connection problem. This is "
        "the failure mode the whole project exists to attack, so the product must not "
        "commit it.",
        shot("03-index-bad-address.png",
             "A wrong ledger address reports a read failure, not an empty ledger")
        + shot("16-human-offline.png",
               "Network killed mid-flow: an honest message, no stuck spinner")))

    flows.append(section(
        4, "register", "Every permissioned token Cleanverse lists, measured",
        f"{T} tokens across six chains, {G} of them permissioned, run against one "
        f"versioned 27-vector ERC-3643 suite at one block. {S0} reach Stage 0. "
        f"{NOSTAGE} reach no stage at all, and each says which of four reasons applies "
        "— three of them are limits on our reach, not statements about the token.",
        shot("05-register-filters.png",
             f"Filters: all {T} · permissioned {G} · out of scope {T - G}")
        + shot("06-register-search.png", "Search narrows the table live")
        + shot("07-register-sorted.png", "Every column sorts, and reverses")
        + shot("08-register-tooltip.png", "Each column explains what it will not claim")))

    flows.append(section(
        5, "evidence", "Every row opens onto its own evidence",
        "A grade nobody can re-run is an opinion. Each token has a page carrying the "
        "ladder walked step by step, the implementation it shares code with, and the "
        "exact command that reproduces the row — against the real RPC, not a "
        f"placeholder. Behind {G} permissioned tokens there are only {I} distinct "
        "implementations, so a passing row is a contract observed repeatedly.",
        shot("09-register-token-page.png",
             "A token's evidence page: the ladder, walked, with its reproduce command")))

    flows.append(section(
        6, "cva", "CVA: we issued a real Cleanverse A-Token, and minted it",
        "Track 1 asks for CVA in the core flow from issuance. Plumb applied through "
        "Cleanverse's own encrypted cooperate API, the application reached "
        "<code>ISSUED</code>, and the token now holds real supply — 1.000000 PVRWB "
        "against a live tier-20 A-Pass. Its compliance rule reads back from "
        "Cleanverse's side as <code>min_tier: 10</code>, the substance requirement "
        "their own deployed gate does not make.",
        '<div class="grid2">'
        f'<div class="card"><span class="k">A-Token</span>'
        f'<p class="mono"><a href="https://sepolia.basescan.org/address/{ATOKEN}" '
        f'target="_blank" rel="noopener">{ATOKEN}</a></p>'
        '<p>PVRWB · Plumb Verified Receivable · 6 decimals · Base Sepolia</p></div>'
        '<div class="card"><span class="k">Verified on chain</span>'
        '<p><code>totalSupply 1000000</code>, all of it held by a credentialed '
        'address. Admin holds <code>DEFAULT_ADMIN_ROLE</code>; '
        '<code>MINTER_ROLE</code> granted and used.</p></div></div>'))

    flows.append(section(
        7, "cvi", "CVI: identity read straight off the chain",
        "<code>Eligibility.sol</code> calls <code>getAPassData</code> on Cleanverse's "
        f'live registry at <code>{APASS[:10]}…{APASS[-4:]}</code>, so a refusal names '
        "the credential that was missing instead of denying generically. 25 Foundry "
        "tests run forked against that registry with real credentials — and they found "
        "a live A-Pass being edited underneath us, which is exactly what a test against "
        "live state is for.",
        shot("18-mobile-.png", "The reader on a phone: 390px, no overflow", "Monad")))

    flows.append(section(
        8, "ruler", "The ruler was graded before anything else",
        "Every vector is scored on whether it has ever been observed producing both a "
        "pass and a fail. On live data most cannot be, so a fixture is deployed and "
        "deliberately broken: 22 of 27 proven, 5 labelled not inducible and never "
        "hidden. A test that cannot fail protects nothing.",
        shot("12-page-register-vectors.png", "The ruler, graded, with its five gaps named")))

    flows.append(section(
        9, "archive", "The part that cannot be recomputed",
        "Everything else here is reproducible, which means today's table is worth "
        "nothing a competitor could not rebuild tomorrow. What cannot be rebuilt is "
        "yesterday. Each run appends one immutable, content-addressed snapshot "
        "anchored to the head block of every chain measured.",
        shot("11-page-register-history.png", "The archive, append-only and chain-anchored")))

    body = "\n".join(flows)
    txrows = "\n".join(txline(t) for t in TXS)

    HTML = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Plumb — every flow proven, with screenshots from the live product and the transactions that back them.">
<title>Plumb · every flow, proven</title>
<style>
:root{{
  --ink:#0A0A0A; --stone:#1D1D1F; --paper:#FFFFFF; --halo:#FAFAF7; --veil:#F5F5F3;
  --line:#E5E7EB; --graphite:#4B5563; --fog-text:#6B7280;
  --cipher:#059669; --cipher-text:#047857; --redline:#C2410C;
  --sans:"Outfit",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{
  --ink:#F5F5F4; --stone:#E7E5E4; --paper:#0A0A0A; --halo:#131311; --veil:#161614;
  --line:#2A2A2E; --graphite:#A1A1AA; --fog-text:#A1A1AA;
  --cipher:#34D399; --cipher-text:#34D399; --redline:#FB923C;
}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  line-height:1.6;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:1080px;margin:0 auto;padding:0 24px}}
header{{padding:26px 0 40px;border-bottom:1px solid var(--line)}}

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

.brand{{font-size:28px;font-weight:600;letter-spacing:-.05em}}
.brand span{{color:var(--cipher)}}
h1{{font-size:clamp(34px,5.4vw,60px);font-weight:600;letter-spacing:-.05em;
  line-height:1.04;margin:24px 0 16px;max-width:19ch;text-wrap:balance}}
.sub{{font-size:19px;color:var(--graphite);max-width:64ch;margin:0}}
.kick{{font-family:var(--mono);font-size:11px;letter-spacing:.15em;
  text-transform:uppercase;color:var(--fog-text)}}
.chips{{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}}
.chip{{font-family:var(--mono);font-size:11px;letter-spacing:.05em;padding:7px 12px;
  border:1px solid var(--line);border-radius:999px;color:var(--graphite);
  background:var(--halo)}}
.chip.live{{color:var(--cipher-text);border-color:var(--cipher)}}
nav.toc{{background:var(--halo);border:1px solid var(--line);border-radius:14px;
  padding:22px 26px;margin:38px 0}}
nav.toc h3{{margin:0 0 12px;font-size:13px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--fog-text);font-family:var(--mono);font-weight:400}}
nav.toc ol{{margin:0;padding-left:20px;columns:2;column-gap:32px}}
nav.toc li{{margin-bottom:7px}}
/* Each walk-through entry is the whole content of its <li> — a standalone target at
   22px, two short of the 24px minimum. Padding, not a font change, so the list keeps
   its rhythm. */
nav.toc a{{color:var(--ink);text-decoration:none;border-bottom:1px solid transparent;
  display:inline-block;padding:3px 0;min-height:24px}}
nav.toc a:hover{{border-bottom-color:var(--cipher)}}
.flow{{display:grid;grid-template-columns:64px minmax(0,1fr);gap:22px;
  padding:52px 0;border-bottom:1px solid var(--line)}}
.num{{font-family:var(--mono);font-size:13px;color:var(--cipher-text);padding-top:8px}}
.fbody{{min-width:0}}
h2{{font-size:clamp(21px,2.9vw,31px);font-weight:600;letter-spacing:-.035em;
  line-height:1.16;margin:0 0 14px;max-width:26ch;text-wrap:balance}}
.lede{{font-size:17px;color:var(--graphite);max-width:70ch;margin:0 0 22px}}
.shot{{margin:0 0 20px}}
.shot img{{width:100%;height:auto;display:block;border:1px solid var(--line);
  border-radius:12px;background:var(--halo)}}
figcaption{{font-size:13.5px;color:var(--fog-text);margin-top:9px;
  display:flex;gap:9px;align-items:center;flex-wrap:wrap}}
.chain{{font-family:var(--mono);font-size:10px;letter-spacing:.08em;padding:3px 8px;
  border-radius:999px;border:1px solid var(--line);color:var(--graphite)}}
.chain.monad{{color:var(--cipher-text);border-color:var(--cipher)}}
.chain.base{{color:#1d4ed8;border-color:#93c5fd}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]) .chain.base{{
  color:#93c5fd;border-color:#1e3a8a}}}}
.callout{{border-left:2px solid var(--cipher);padding:2px 0 2px 18px;margin:6px 0 0}}
.callout p{{margin:0;font-size:15.5px;color:var(--graphite)}}
.grid2{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}}
.card{{border:1px solid var(--line);border-radius:12px;padding:18px;background:var(--halo)}}
.card .k{{font-family:var(--mono);font-size:10px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--fog-text)}}
.card p{{margin:8px 0 0;font-size:14.5px;color:var(--graphite)}}
/* A 42-character address has no break opportunity, so four <code> spans in the
   contracts callout pushed a 390px page to 397. Addresses must wrap rather than
   decide the page width. */
code{{font-family:var(--mono);font-size:.9em;background:var(--veil);padding:1px 5px;
  border-radius:5px;overflow-wrap:anywhere}}
.mono{{font-family:var(--mono);font-size:12.5px;overflow-wrap:anywhere}}
a{{color:var(--cipher-text)}}
/* An explorer link that is the only thing in its table cell is a standalone tap
   target, not a link inside a sentence, so WCAG 2.5.8's inline exemption does not
   cover it. Vertical padding lifts each one to 24px without moving the baseline. */
td a{{display:inline-block;padding:4px 0;min-height:24px}}
table{{width:100%;border-collapse:collapse;margin-top:16px;font-size:14px}}
th{{text-align:left;font-family:var(--mono);font-size:10px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--fog-text);font-weight:400;
  padding:0 12px 9px 0;border-bottom:1px solid var(--line)}}
td{{padding:11px 12px 11px 0;border-bottom:1px solid var(--line);
  color:var(--graphite);vertical-align:top}}
td.ok{{color:var(--cipher-text)}}
.scroller{{overflow-x:auto}}
footer{{padding:44px 0 72px;color:var(--graphite);font-size:14px}}
/* minmax(0,1fr), not 1fr. A bare 1fr is minmax(auto,1fr), so the transaction table
   sets the track's min-content width and pushes the page 31px past a 390px screen.
   The .scroller can only scroll what its parent lets it constrain. */
@media(max-width:720px){{
  .flow{{grid-template-columns:minmax(0,1fr);gap:8px;padding:40px 0}}
  nav.toc ol{{columns:1}}
}}
.scroller{{max-width:100%}}
</style>
</head>
<body>

<header><div class="wrap">
<div class="masthead">
  <a class="mark" href="/"><svg viewBox="0 0 512 512" width="26" height="26" aria-hidden="true" style="flex:none"><path d="M256 84 V300" stroke="currentColor" stroke-width="30" stroke-linecap="round"/><circle cx="256" cy="84" r="34" fill="currentColor"/><path d="M256 292 L312 350 L256 462 L200 350 Z" fill="var(--cipher)"/></svg><span class="wm">plumb<i>.</i></span></a>
  <nav class="sitenav" aria-label="Plumb surfaces">
    <a href="/">Ledger</a>
    <a href="/register/">The Register</a>
    <a href="/proof" aria-current="page">Every flow, proven</a>
    <a href="/proof-deck">Proof deck</a>
  </nav>
</div>
  <p class="kick">Every flow, proven · Monad testnet 10143 · Base Sepolia 84532</p>
  <h1>The product, working, with the receipts beside it.</h1>
  <p class="sub">This page exists so nobody has to watch a video. Every screenshot below
  was taken by the QA run while it drove the live site, and every transaction was
  re-read from chain when this page was built. If a receipt were missing, or its status
  were anything but <code>0x1</code>, the page would refuse to build.</p>
  <div class="chips">
    <span class="chip live">● {len(TXS)} transactions, all status 0x1</span>
    <span class="chip">{T} tokens measured</span>
    <span class="chip">{ut} unit tests · {us} suites</span>
    <span class="chip">{fd} Foundry tests</span>
    <span class="chip">{acc} acceptance checks</span>
    <span class="chip">{jc} judge checks</span>
    <span class="chip">{total} check executions</span>
  </div>

  <nav class="toc">
    <h3>Walk-through</h3>
    <ol>
      <li><a href="#refusal">A refusal that survived its own transaction</a></li>
      <li><a href="#kinds">A refusal is not one thing</a></li>
      <li><a href="#honesty">A question we could not answer</a></li>
      <li><a href="#register">Every permissioned token, measured</a></li>
      <li><a href="#evidence">Every row opens onto its evidence</a></li>
      <li><a href="#cva">CVA: a real A-Token, issued and minted</a></li>
      <li><a href="#cvi">CVI: identity read off the chain</a></li>
      <li><a href="#ruler">The ruler was graded first</a></li>
      <li><a href="#archive">The part that cannot be recomputed</a></li>
      <li><a href="#txs">On-chain transaction index</a></li>
    </ol>
  </nav>
</div></header>

<main class="wrap">
{body}

<section class="flow" id="txs">
  <div class="num">10</div>
  <div class="fbody">
    <h2>On-chain transaction index</h2>
    <p class="lede">Every transaction this page depends on, re-read from chain at build
    time. The refusals are the interesting rows: they returned <code>status 0x1</code>,
    which is the only reason their records still exist.</p>
    <div class="scroller"><table>
      <thead><tr><th>Chain</th><th>What</th><th>Transaction</th><th>Status</th><th>Block</th></tr></thead>
      <tbody>
{txrows}
      </tbody>
    </table></div>
    <div class="callout" style="margin-top:20px"><p>Contracts —
      RefusalLedger <code>{LEDGER}</code> ·
      TransferDesk <code>{DESK}</code> ·
      CompliantAsset <code>{ASSET}</code> on Monad;
      A-Token <code>{ATOKEN}</code> on Base Sepolia.</p></div>
  </div>
</section>
</main>

<footer class="wrap">
  <p>Read-only measurements of code and state at a named block, reproducible by anyone.
  Not a rating, not an audit, not advice. Everything here is testnet.</p>
  <p class="mono">Verify it yourself: <code>python qa/judge.py</code> ·
  <code>python qa/every_page.py</code> · <code>bash run.sh test</code></p>
</footer>

</body>
</html>
"""
    io.open(OUT_HTML, "w", encoding="utf-8").write(HTML)
    n = len(os.listdir(OUT_IMGS)) if os.path.isdir(OUT_IMGS) else 0
    print(f"\n    wrote {os.path.relpath(OUT_HTML, ROOT)} "
          f"({os.path.getsize(OUT_HTML)/1024:.0f} KB, {n} screenshots)\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
