#!/usr/bin/env python3
"""
render.py — turn register.json into the site.

Three pages, generated so nothing on them can drift from the data:

    index.html          the table — one row per token
    token/<addr>.html   one page per token, with the ladder walked out
    vectors.html        the ruler graded — every vector's own track record

The UX follows the study in research/13-scoreboard-ux/. The load-bearing pattern
is the two-line cell: the verdict and the qualifier that makes it honest live in
the same cell, so the verdict cannot be quoted without its caveat.

Colour is rationed exactly as the `blank.` system requires — cipher green only
for proof, redline only for risk, grey for everything unknown. Grey must never
read as red: an unobserved control is not a failed one, which is the mistake
Sourcify had to rename their way out of.
"""

from __future__ import annotations
import argparse, io, json, os, sys, html, shutil

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """
/* The palette is the blank. kit, with one deliberate change: every colour that
   carries text clears WCAG AA against the darkest surface it is ever painted on
   (--halo in light, --veil in dark). A page whose whole argument is that
   evidence must be legible cannot render its own evidence at 2.4:1.

   Cipher #059669 is the brand green and stays that, but it only reaches 3.77:1
   on paper — enough for large type, short for small. So the brand value keeps
   the borders and the wordmark, and --cipher-text carries the small green text
   at 5.24:1. Same hue family, same identity, readable. */
:root{
  --ink:#0A0A0A; --stone:#1D1D1F;
  --cipher:#059669; --cipher-text:#047857; --redline:#C2410C;
  --paper:#FFFFFF; --halo:#FAFAF7; --veil:#F8FAFC; --line:#E5E7EB;
  --graphite:#4B5563;   /* secondary text */
  --fog:#6B7280;        /* tertiary text — quietest tier that still passes AA */
  --sans:"Outfit",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
}
@media (prefers-color-scheme:dark){:root{
  --paper:#0A0A0A; --halo:#121212; --veil:#161618; --ink:#F5F5F4; --stone:#E7E5E4;
  --line:#2A2A2E; --graphite:#A1A1AA; --fog:#8A8A96;
  --cipher:#34D399; --cipher-text:#34D399; --redline:#FB923C;
}}
:root[data-theme="dark"]{
  --paper:#0A0A0A; --halo:#121212; --veil:#161618; --ink:#F5F5F4; --stone:#E7E5E4;
  --line:#2A2A2E; --graphite:#A1A1AA; --fog:#8A8A96;
  --cipher:#34D399; --cipher-text:#34D399; --redline:#FB923C;
}
:root[data-theme="light"]{
  --paper:#FFFFFF; --halo:#FAFAF7; --veil:#F8FAFC; --ink:#0A0A0A; --stone:#1D1D1F;
  --line:#E5E7EB; --graphite:#4B5563; --fog:#6B7280;
  --cipher:#059669; --cipher-text:#047857; --redline:#C2410C;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:1320px;margin:0 auto;padding:0 28px}
a{color:inherit}
code,.mono{font-family:var(--mono);font-size:.86em}
/* A long unbroken token — an address, or the audit-record URL on the summary —
   is wider than a phone. Let it break rather than push the page sideways; the
   alternative is truncating evidence, which this project does not do. */
code{overflow-wrap:anywhere}
/* word-break:break-word was splitting `Eligibility.sol` across lines inside a
   narrow table cell. overflow-wrap:anywhere alone breaks only when a token
   genuinely cannot fit, and table cells opt out entirely. */
td code,th code{overflow-wrap:normal;word-break:normal;white-space:nowrap}
pre.mono{overflow-x:auto;white-space:pre;max-width:100%}

header.top{border-bottom:1px solid var(--line);background:var(--halo);padding:34px 0 26px}
.brandrow{display:flex;align-items:baseline;gap:18px;flex-wrap:wrap}
.brand{font-size:26px;font-weight:600;letter-spacing:-.05em}
.brand span{color:var(--cipher)}
nav.top a{font-family:var(--mono);font-size:11px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--graphite);text-decoration:none;margin-right:16px;
  white-space:nowrap;display:inline-block;padding:6px 0}
nav.top a:hover,nav.top a[aria-current]{color:var(--cipher-text)}
/* A divider, not a character. This was a "·" in --line, which is 1.18:1 against
   paper — a glyph nobody can read is not a separator, it is dirt, and the visual QA
   flagged it on all 32 screenshots. A 1px rule carries the same meaning, needs no
   contrast ratio because it is not text, and looks deliberate. */
.navsep{display:inline-block;width:1px;height:12px;background:var(--line);
  margin:0 14px 0 -2px;vertical-align:middle}
h1{font-size:clamp(28px,4vw,44px);font-weight:600;letter-spacing:-.045em;
  margin:20px 0 10px;text-wrap:balance;max-width:22ch}
.sub{color:var(--graphite);max-width:70ch;margin:0;font-size:16px}
.snap{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;
  color:var(--fog);margin-top:16px}

.kpis{display:flex;flex-wrap:wrap;gap:36px;margin-top:24px}
.kpi .n{font-size:30px;font-weight:600;letter-spacing:-.03em}
.kpi .l{font-family:var(--mono);font-size:10px;letter-spacing:.13em;
  text-transform:uppercase;color:var(--graphite);margin-top:2px}
.kpi .h{font-size:12px;color:var(--fog);font-style:italic}

.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:26px 0 14px}
.tab{font-family:var(--mono);font-size:11px;letter-spacing:.06em;padding:7px 13px;
  border:1px solid var(--line);border-radius:999px;background:var(--paper);
  color:var(--graphite);cursor:pointer}
.tab[aria-selected="true"]{border-color:var(--cipher);color:var(--cipher-text)}
.tab .c{color:var(--ink);font-weight:600;margin-left:6px}
.tab[aria-selected="true"] .c{color:var(--cipher-text)}

.bar{display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:12px}
input.search{font-family:var(--mono);font-size:12px;padding:8px 12px;border-radius:8px;
  border:1px solid var(--line);background:var(--paper);color:var(--ink);min-width:230px}
.btn{font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;
  padding:8px 12px;border:1px solid var(--line);border-radius:8px;background:var(--paper);
  color:var(--graphite);text-decoration:none;cursor:pointer}
.btn:hover{border-color:var(--cipher);color:var(--cipher-text)}
/* The select duplicates the sortable headers, so it only appears where those
   headers do not: the card layout. */
.sortsel{display:none;font-family:var(--mono);font-size:11px;padding:8px 10px;
  border:1px solid var(--line);border-radius:8px;background:var(--paper);
  color:var(--graphite);min-height:34px}
@media(max-width:820px){.sortsel{display:inline-block}}

table{width:100%;border-collapse:collapse;font-size:14px;table-layout:auto}
table.reg{table-layout:fixed}
th{text-align:left;font-family:var(--mono);font-size:10px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--graphite);font-weight:400;padding:10px 14px 10px 0;
  border-bottom:1px solid var(--line);white-space:nowrap;vertical-align:bottom}
/* The ⓘ is a button, not a title= attribute. A title tooltip is invisible to
   every touch device, which would put the meaning of each column out of reach
   on exactly the screen where the column heading is most abbreviated. */
.i{color:var(--fog);cursor:help;margin-left:4px;background:none;border:0;
  font:inherit;font-size:inherit;line-height:1;padding:4px;min-width:24px;
  min-height:24px;vertical-align:middle}
.i:hover,.i:focus-visible{color:var(--cipher-text);outline:none}
#tip{position:fixed;z-index:60;max-width:min(340px,84vw);background:var(--ink);
  color:var(--paper);font-family:var(--sans);font-size:12.5px;font-weight:400;
  letter-spacing:0;text-transform:none;line-height:1.5;padding:10px 13px;
  border-radius:9px;box-shadow:0 6px 24px rgba(0,0,0,.18);pointer-events:none;
  opacity:0;transition:opacity .11s;text-align:left}
#tip[data-on]{opacity:1}
th.sortable{cursor:pointer;user-select:none}
th.sortable:hover{color:var(--ink)}
th.sortable::after{content:"↕";margin-left:6px;color:var(--line);font-size:11px}
th.sortable[data-dir="asc"]::after{content:"↑";color:var(--cipher-text)}
th.sortable[data-dir="desc"]::after{content:"↓";color:var(--cipher-text)}
.empty{color:var(--graphite);font-size:13.5px;padding:26px 0;max-width:60ch}
.legend{margin:0 0 14px;border:1px solid var(--line);border-radius:10px;
  background:var(--halo)}
.legend summary{font-family:var(--mono);font-size:11px;letter-spacing:.08em;
  text-transform:uppercase;color:var(--graphite);padding:11px 14px;cursor:pointer;
  list-style:none}
.legend summary::-webkit-details-marker{display:none}
.legend summary::before{content:"+ ";color:var(--fog)}
.legend[open] summary::before{content:"– "}
.legend summary:hover{color:var(--cipher-text)}
.lgw{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));
  gap:16px 26px;padding:4px 14px 16px}
.lgk{font-family:var(--mono);font-size:10px;letter-spacing:.13em;
  text-transform:uppercase;color:var(--ink);margin-bottom:3px}
.lgv{font-size:13px;color:var(--graphite);line-height:1.5}
td{padding:12px 14px 12px 0;border-bottom:1px solid var(--line);vertical-align:top}
tr.row:hover{background:var(--halo)}
.t1{display:block}
.t2{display:block;font-size:12px;color:var(--graphite);margin-top:2px}
.num{font-family:var(--mono);color:var(--fog);font-size:12px}
.sym{font-weight:600}
.addr{font-family:var(--mono);font-size:11px;color:var(--fog)}
.impl{display:block;font-family:var(--mono);font-size:10px;color:var(--fog);
  margin-top:4px;letter-spacing:.02em}
.impl.solo{color:var(--graphite)}
/* Amber, not green and not red: a fabricated balance is a real
   observation obtained by a disclosed method, neither proof nor fault. */
.impl.fab{color:var(--redline)}
.sibs{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 4px}
.sib{font-family:var(--mono);font-size:11px;padding:4px 9px;border:1px solid var(--line);
  border-radius:6px;color:var(--graphite);text-decoration:none}
.sib:hover{border-color:var(--cipher);color:var(--cipher-text)}

.pill{display:inline-block;font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;
  padding:3px 9px;border-radius:999px;border:1px solid var(--line);white-space:nowrap}
.pill.s2{border-color:var(--cipher);color:var(--cipher-text)}
.pill.s1{border-color:var(--cipher);color:var(--cipher-text);opacity:.85}
/* Stage 0 is earned, so it is inked, not greyed. "No stage" is the only rung
   rendered in fog, because it is the one that means we could not look. */
.pill.s0{border-color:var(--stone);color:var(--ink)}
.pill.none{border-color:var(--line);color:var(--fog)}
.pill.oos{border-color:var(--line);color:var(--fog);font-style:italic}
.good{color:var(--cipher-text)}
.bad{color:var(--redline)}
.unk{color:var(--fog)}

.note{font-size:13.5px;color:var(--graphite);border-left:2px solid var(--line);
  padding-left:14px;margin:18px 0;max-width:76ch}
.note.warn{border-left-color:var(--redline)}
.note.ok{border-left-color:var(--cipher)}
h2{font-size:clamp(20px,2.6vw,28px);font-weight:600;letter-spacing:-.035em;
  margin:44px 0 14px;text-wrap:balance}
h3{font-size:16px;font-weight:600;margin:26px 0 8px}
p{max-width:76ch}

.sec{padding:30px 0;border-bottom:1px solid var(--line)}
.fact{display:flex;flex-wrap:wrap;gap:30px;margin:18px 0}
.fact div .l{font-family:var(--mono);font-size:10px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--graphite)}
.fact div{max-width:24ch}
.fact div .v{font-size:17px;font-weight:600;margin-top:3px}
.fact div .q{font-size:12px;color:var(--graphite);margin-top:3px;line-height:1.4}
.req{display:grid;grid-template-columns:26px 1fr;gap:12px;padding:12px 14px;
  border:1px solid var(--line);border-radius:8px;margin-bottom:6px;background:var(--halo)}
.req.yes{border-color:var(--cipher)}
.req.no{border-color:var(--redline)}
.req .m{font-family:var(--mono);font-size:12px}
.req.yes .m{color:var(--cipher-text)}
.req.no .m{color:var(--redline)}
.req.unk .m{color:var(--fog)}
.req .q{font-size:14px}
.req .a{font-size:12.5px;color:var(--graphite);margin-top:3px}

footer{padding:36px 0 60px;color:var(--graphite);font-size:13px}
.scroller{overflow-x:auto}

/* A six-column table on a 390px phone does not become a small table — it
   becomes six columns fighting for 60px each, and the verdict ends up painted
   on top of the stage. So below 820px each row becomes a labelled card. Same
   cells, same data, same two-line pairing; only the axis changes. */
@media(max-width:820px){
  table.reg,table.reg tbody,table.reg tr,table.reg td{display:block;width:auto}
  table.reg colgroup,table.reg thead{display:none}
  table.reg tr.row{position:relative;border-bottom:1px solid var(--line);
    padding:16px 0 18px;display:grid;grid-template-columns:1fr 1fr;gap:12px 16px}
  table.reg tr.row:hover{background:transparent}
  table.reg td{border:0;padding:0;min-width:0}
  table.reg td::before{content:attr(data-label);display:block;font-family:var(--mono);
    font-size:9px;letter-spacing:.14em;text-transform:uppercase;color:var(--fog);
    margin-bottom:3px}
  table.reg td.tok{grid-column:1 / -1;padding-right:44px}
  table.reg td.tok::before{content:none}
  table.reg td.num{position:absolute;right:0;top:16px;padding:0;
    font-size:11px;text-align:right}
  table.reg td.num::before{content:none}
  table.reg .addr{word-break:break-all}
}
@media(max-width:760px){
  .wrap{padding:0 16px}
  .kpis{gap:22px 28px}
  table{font-size:13px}
  h1{max-width:none}
}
"""

JS = """
const rows=[...document.querySelectorAll('tr.row')];
const tabs=[...document.querySelectorAll('.tab')];
const q=document.querySelector('input.search');
function apply(){
  const t=(document.querySelector('.tab[aria-selected="true"]')||{}).dataset||{};
  const term=(q?q.value:'').trim().toLowerCase();
  let shown=0;
  rows.forEach(r=>{
    const okTab=!t.filter||t.filter==='all'||r.dataset.scope===t.filter;
    const okQ=!term||r.dataset.search.includes(term);
    const v=okTab&&okQ; r.style.display=v?'':'none'; if(v)shown++;
  });
  const c=document.getElementById('shown'); if(c)c.textContent=shown;
  const e=document.getElementById('empty'); if(e)e.hidden=shown>0;
}
tabs.forEach(t=>t.onclick=()=>{tabs.forEach(x=>x.setAttribute('aria-selected','false'));
  t.setAttribute('aria-selected','true');apply();});
if(q)q.oninput=apply;

// Sorting. An unknown value carries -1 and is forced to the bottom in BOTH
// directions: ascending by conformance must not imply the unmeasured tokens
// are the worst ones, which is exactly the inference a naive sort invites.
const tbody=document.querySelector('table.reg tbody');
const sel=document.querySelector('.sortsel');
function sortBy(key,dir){
  const mul=dir==='asc'?1:-1;
  const val=r=>{const n=parseFloat(r.dataset[key]);
                return isNaN(n)?r.dataset[key]:n;};
  const unknown=r=>parseFloat(r.dataset[key])===-1;
  rows.sort((a,b)=>{
    if(unknown(a)!==unknown(b)) return unknown(a)?1:-1;   // always last
    const x=val(a),y=val(b);
    return (x<y?-1:x>y?1:0)*mul;
  });
  rows.forEach(r=>tbody.appendChild(r));
  document.querySelectorAll('th.sortable').forEach(x=>{
    x.dataset.sort===key?x.setAttribute('data-dir',dir):x.removeAttribute('data-dir');});
  if(sel&&sel.value!==key+':'+dir) sel.value=key+':'+dir;
}
document.querySelectorAll('th.sortable').forEach(h=>{
  h.onclick=()=>sortBy(h.dataset.sort,h.dataset.dir==='asc'?'desc':'asc');
});
// The card layout hides the header row, so mobile needs its own way in.
// Sorting is not a desktop luxury: on a phone it is the only way to get past
// row 1 of 157 without scrolling for a minute.
if(sel) sel.onchange=()=>{const [k,d]=sel.value.split(':');sortBy(k,d);};

// Tooltips. One bubble, appended to <body> and positioned fixed, because an
// absolutely-positioned bubble inside .scroller{overflow-x:auto} gets clipped
// by its own scroll container on exactly the narrow screens that need it most.
const tip=document.createElement('div'); tip.id='tip'; document.body.appendChild(tip);
let pinned=null;
function showTip(el){
  tip.textContent=el.dataset.tip; tip.setAttribute('data-on','');
  const r=el.getBoundingClientRect(), t=tip.getBoundingClientRect();
  let x=r.left, y=r.bottom+8;
  if(x+t.width>innerWidth-10) x=Math.max(10,innerWidth-t.width-10);
  if(y+t.height>innerHeight-10) y=Math.max(10,r.top-t.height-8);
  tip.style.left=x+'px'; tip.style.top=y+'px';
}
function hideTip(){tip.removeAttribute('data-on');pinned=null;}
document.querySelectorAll('.i').forEach(el=>{
  el.addEventListener('mouseenter',()=>{if(!pinned)showTip(el);});
  el.addEventListener('mouseleave',()=>{if(!pinned)tip.removeAttribute('data-on');});
  el.addEventListener('focus',()=>{if(!pinned)showTip(el);});
  el.addEventListener('blur',()=>{if(!pinned)tip.removeAttribute('data-on');});
  // Click pins it open. It must not merely toggle: on a mouse, the pointer has
  // already fired mouseenter by the time the click lands, so a toggle would
  // close the tooltip the hover just opened — which reads as a broken button.
  // On touch there is no hover, so the same click is what opens it.
  el.addEventListener('click',e=>{
    e.preventDefault(); e.stopPropagation();
    if(pinned===el){hideTip();} else {pinned=el;showTip(el);}
  });
});
document.addEventListener('click',hideTip);
addEventListener('scroll',hideTip,{passive:true});
addEventListener('keydown',e=>{if(e.key==='Escape')hideTip();});

// "/" focuses search, the convention every table tool shares.
document.addEventListener('keydown',e=>{
  if(e.key==='/'&&q&&document.activeElement!==q){e.preventDefault();q.focus();}
  if(e.key==='Escape'&&q&&document.activeElement===q){q.value='';apply();q.blur();}
});

const th=document.getElementById('theme');
function label(){const c=document.documentElement.getAttribute('data-theme');
  if(th)th.textContent='theme: '+(c||'auto');}
if(th){label();th.onclick=e=>{e.preventDefault();
  const r=document.documentElement, c=r.getAttribute('data-theme');
  const n=c==='dark'?'light':c==='light'?'':'dark';
  n?r.setAttribute('data-theme',n):r.removeAttribute('data-theme');
  label();};}
"""


def esc(s):
    return html.escape(str(s if s is not None else ""))


def page(title, body, desc=""):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(desc)}">
<title>{esc(title)}</title>
<!-- Self-hosted brand typefaces. Every page here declared Outfit and JetBrains
     Mono and none of them ever loaded either file, so all 317 rendered in
     system-ui. Declaring a family is not loading it. -->
<link rel="stylesheet" href="/fonts/faces.css">
<link rel="preload" as="font" type="font/woff2" href="/fonts/Outfit-600.woff2" crossorigin>
<style>{CSS}</style></head><body>
{body}
<script>{JS}</script></body></html>"""


def nav(here, depth=0):
    up = "../" * depth
    def a(href, label):
        cur = ' aria-current="page"' if label.lower() == here else ""
        return f'<a href="{up}{href}"{cur}>{label}</a>'
    # The register could not reach the ledger reader or either proof page, and both
    # proof pages could not reach the register. Every surface links to every other
    # now, so no page in this site is a dead end.
    return ("<nav class='top'>" + a("index.html", "Register")
            + a("vectors.html", "The ruler")
            + a("summary.html", "Summary")
            + a("history.html", "History")
            + a("methodology.html", "Methodology")
            + '<span class="navsep" aria-hidden="true"></span>'
            + '<a href="/">Ledger</a>'
            + '<a href="/proof">Proof</a>'
            + '<a href="/proof-deck">Deck</a>'
            + '<a href="#" id="theme" role="button">Theme</a></nav>')


def stage_pill(st):
    s = st.get("stage")
    if st["label"] == "Out of scope":
        return '<span class="pill oos">out of scope</span>'
    if s is None:
        return '<span class="pill none">no stage</span>'
    return f'<span class="pill s{s}">STAGE {s}</span>'


# One definition per column, used three ways: the ⓘ button in the header, the
# legend that replaces it in card mode, and register.csv's column notes. They
# cannot drift apart, because there is only one of them.
COLUMNS = [
    ("sym", "Token",
     "The symbol, contract address and network. The third line names the "
     "implementation: how many other tokens here run byte-for-byte the same "
     "code. Proxies are resolved to what they delegate to, not the shell. "
     "Click through for the full evidence page."),
    ("stage", "Stage",
     "A ladder, not a score. Every requirement is a binary question answerable "
     "from public state. 'No stage' means the gate could not be observed — it "
     "is not Stage 0."),
    ("gate", "Gate",
     "Does the transfer gate actually refuse an address holding no credential? "
     "Never called decorative unless a vector the same contract does allow has "
     "passed first."),
    ("conf", "Conformance",
     "ERC-3643 vectors passed of those that produced a verdict. Vectors that "
     "could not run are counted separately and never as passes."),
    (None, "Refusals",
     "Durable refusal records. Requires the token to route through a "
     "RefusalLedger; none of these do yet."),
]


def info_btn(text):
    return (f'<button type="button" class="i" data-tip="{esc(text)}" '
            f'aria-label="What this column means">ⓘ</button>')


def legend_html():
    """The card layout hides the header, and with it every ⓘ. The meanings do
    not become less necessary on a phone — they become more necessary, because
    the column label shrinks to nine pixels of uppercase mono. So they get a
    permanent home that no breakpoint can remove."""
    items = "".join(
        f'<div class="lgi"><div class="lgk">{esc(label)}</div>'
        f'<div class="lgv">{esc(text)}</div></div>'
        for _, label, text in COLUMNS)
    return (f'<details class="legend"><summary>What each column means</summary>'
            f'<div class="lgw">{items}</div></details>')


def token_slug(r):
    """A token's identity is (chain, address). aUSDC lives at the same address
    on five chains; keying by address alone overwrote seven pages and the count
    still read 218, which is exactly the kind of loss that looks like coverage."""
    return f'{r["chain"]}-{(r["token"] or "").lower()}'


def provenance_tag(r):
    """Say, on the row, when a verdict required fabricating a balance. The
    alternative is a reader assuming every observation came from untouched live
    state, which for 23 Monad rows would be false."""
    p = r.get("provenance") or {}
    if not p.get("fabricated_balance"):
        return ""
    return ('<span class="impl fab">balance fabricated on a fork · credential real</span>')


def impl_tag(r):
    """Say, on the row itself, how many other tokens run the same code. Without
    it a reader counts rows and believes they have counted findings."""
    im = r.get("implementation") or {}
    n = im.get("siblings")
    if not im.get("id"):
        return ('<span class="impl unk" title="The runtime code could not be '
                'read, so this token is grouped with nothing.">impl unknown</span>')
    if not n or n <= 1:
        return f'<span class="impl solo">only deployment of {esc(im["id"][:8])}</span>'
    return (f'<span class="impl">{esc(im["id"][:8])} · shares code with '
            f'{n - 1} other{"s" if n - 1 != 1 else ""}</span>')


def two(main, sub, cls=""):
    return (f'<span class="t1 {cls}">{main}</span>'
            + (f'<span class="t2">{sub}</span>' if sub else ""))


# One table of gate verdicts, so the word and its qualifier can never be paired
# differently on the index than on the token page.
GATE_WORDS = {
    "ENFORCING":           ("Enforcing", "good", "refuses an uncredentialed address"),
    "DECORATIVE":          ("Decorative", "bad", "the gate did not fire"),
    "NO_SUPPLY":           ("Not observable", "unk", "zero supply — nothing to move"),
    "GATE_NOT_OBSERVABLE": ("Not observable", "unk", "no funded credentialed holder"),
}
GATE_DEFAULT = ("Not observed", "unk", "this token was not probed")


def gate_word(r):
    return GATE_WORDS.get(r["gate"]["verdict"], GATE_DEFAULT)[0]


def gate_why(r):
    return GATE_WORDS.get(r["gate"]["verdict"], GATE_DEFAULT)[2]


# Why an unobserved gate was unobserved, in the row itself.
UNOBSERVED_WHY = {
    "no_supply": "no supply — nothing exists to move",
    "no_credentialed_holder_known": "no credentialed holder known to us",
    "contract_did_not_answer": "the contract did not answer basic reads",
    "gate_not_reachable": "actors existed, but no path produced a verdict",
}


def gate_cell(r):
    word, cls, why = GATE_WORDS.get(r["gate"]["verdict"], GATE_DEFAULT)
    if cls == "unk":
        reason = (r.get("assessment") or {}).get("unobservable_because")
        why = UNOBSERVED_WHY.get(reason, why)
    return two(f'<span class="{cls}">{word}</span>', why)


def conf_cell(r):
    c = r["conformance"]
    if not r["in_scope"]:
        return two('<span class="unk">—</span>', "never claimed the standard")
    total = c["passed"] + c["failed"]
    if total == 0:
        return two('<span class="unk">Not observable</span>', "no vector produced a verdict")
    cls = "good" if c["failed"] == 0 else "bad"
    return two(f'<span class="{cls}">{c["passed"]} / {total}</span>',
               f'{c["failed"]} failed · {c["not_observable"]} not observable')


def build_index(d, outdir):
    rows = []
    for i, r in enumerate(d["rows"], 1):
        scope = "in" if r["in_scope"] else "out"
        addr = r["token"] or ""
        search = f'{(r["symbol"] or "").lower()} {addr.lower()} {r["chain"]}'
        # Sort keys are numeric where the column has an order worth having. A
        # column whose values are unknown sorts last in both directions — an
        # unknown is not a small value, and must never masquerade as one.
        c = r["conformance"]
        answered = c["passed"] + c["failed"]
        rows.append(f"""<tr class="row" data-scope="{scope}" data-search="{esc(search)}"
 data-sym="{esc((r["symbol"] or "~").lower())}"
 data-stage="{r["stage"]["stage"] if r["stage"]["stage"] is not None else -1}"
 data-gate="{ {"ENFORCING": 2, "DECORATIVE": 1}.get(r["gate"]["verdict"], -1) }"
 data-conf="{round(c["passed"] / answered, 4) if answered else -1}">
<td class="num">{i}</td>
<td class="tok"><a href="token/{esc(token_slug(r))}.html" style="text-decoration:none">
  {two(f'<span class="sym">{esc(r["symbol"] or "—")}</span>',
       f'<span class="addr">{esc(addr[:10])}…{esc(addr[-4:])} · '
       f'{esc(r.get("network") or r["chain"])}</span>')}</a>{impl_tag(r)}{provenance_tag(r)}</td>
<td data-label="Stage">{stage_pill(r["stage"])}</td>
<td data-label="Gate">{gate_cell(r)}</td>
<td data-label="Conformance">{conf_cell(r)}</td>
<td data-label="Refusals">{two('<span class="unk">—</span>', 'no ledger wired') if r["in_scope"]
        else two('<span class="unk">—</span>', '')}</td>
</tr>""")

    by = d["by_stage"]
    kpis = [
        (d["in_scope"], "graded", "tokens that claimed the standard"),
        (d.get("implementations", "—"), "implementations",
         "distinct contracts behind them"),
        (by.get("Stage 0", 0), "stage 0", "gate observable"),
        (by.get("Stage 1", 0), "stage 1", "substance + disclosure"),
        (by.get("Stage 2", 0), "stage 2", "durable refusals + exit"),
        (by.get("No stage", 0), "no stage", "could not be observed"),
    ]
    kpi_html = "".join(
        f'<div class="kpi"><div class="n">{n}</div><div class="l">{esc(l)}</div>'
        f'<div class="h">{esc(h)}</div></div>' for n, l, h in kpis)

    largest = max((r["implementation"].get("siblings") or 0)
                  for r in d["rows"] if r["in_scope"]) if d["rows"] else 0
    unobs = {}
    for r in d["rows"]:
        if not r["in_scope"]:
            continue
        k = (r.get("assessment") or {}).get("unobservable_because")
        if k:
            unobs[k] = unobs.get(k, 0) + 1

    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{nav("register")}</div>
<h1>Which permissioned tokens actually enforce anything?</h1>
<p class="sub">Every token measured with the same versioned vector set, at one block, by
anyone who wants to re-run it. A stage is earned from binary questions a stranger can
check — never a score. <strong>Our own token is in this table, under the same rules.</strong></p>
<div class="kpis">{kpi_html}</div>
<p class="snap">snapshot {esc(d["generated"])} · {esc(", ".join(d["chains"]))} ·
{d["tokens"]} tokens</p>
</div></header>

<main class="wrap">
<div class="tabs">
  <button class="tab" data-filter="all" aria-selected="true">All<span class="c">{d["tokens"]}</span></button>
  <button class="tab" data-filter="in" aria-selected="false">Permissioned<span class="c">{d["in_scope"]}</span></button>
  <button class="tab" data-filter="out" aria-selected="false">Out of scope<span class="c">{d["out_of_scope"]}</span></button>
</div>
<div class="bar">
  <input class="search" placeholder="search symbol or address" aria-label="Search tokens">
  <select class="sortsel" aria-label="Sort the register">
    <option value="sym:asc">sort: symbol A–Z</option>
    <option value="sym:desc">sort: symbol Z–A</option>
    <option value="stage:desc">sort: stage, highest first</option>
    <option value="stage:asc">sort: stage, lowest first</option>
    <option value="gate:desc">sort: gate, enforcing first</option>
    <option value="conf:desc">sort: conformance, best first</option>
    <option value="conf:asc">sort: conformance, worst first</option>
  </select>
  <a class="btn" href="register.json">json</a>
  <a class="btn" href="register.csv">csv</a>
  <a class="btn" href="vectors.html">the ruler</a>
  <span class="num"><span id="shown">{d["tokens"]}</span> shown</span>
</div>
{legend_html()}

<div class="scroller"><table class="reg">
<colgroup><col style="width:44px"><col style="width:24%"><col style="width:12%">
<col style="width:23%"><col style="width:22%"><col></colgroup>
<thead><tr>
<th>#</th>
{"".join(
    f'<th class="sortable" data-sort="{k}">{esc(lab)}{info_btn(txt)}</th>' if k
    else f'<th>{esc(lab)}{info_btn(txt)}</th>'
    for k, lab, txt in COLUMNS)}
</tr></thead>
<tbody>{"".join(rows)}</tbody>
</table></div>
<p class="empty" id="empty" hidden>No token matches that search. The Register only holds
tokens found on the chains listed above — an absence here is not a verdict.</p>

<div class="note warn"><strong>Out of scope is not a failure.</strong> A plain ERC-20 never
claimed ERC-3643, so grading it would inflate every ratio on this page. Those
{d["out_of_scope"]} rows are listed and ungraded, deliberately.</div>

<div class="note"><strong>No stage is not Stage 0, and it is not one thing.</strong>
Stage 0 is an achievement — the gate was observed reaching a decision. Of the
{d["in_scope"] - by.get("Stage 0", 0)} tokens without a stage:
<strong>{unobs.get("no_credentialed_holder_known", 0)}</strong> because no credentialed holder
is known to us (the public RPC caps log queries at 100 blocks, so our holder set is a lower
bound — that is our reach, not the token);
<strong>{unobs.get("no_supply", 0)}</strong> because the token has no supply, so nothing exists
to move; and only <strong>{unobs.get("gate_not_reachable", 0)}</strong> where actors existed and
the gate still produced no verdict. Only that last group is a statement about the token.</div>

<div class="note"><strong>{d["in_scope"]} rows, {d.get("implementations", "?")}
implementations.</strong> Most of these tokens come off a factory: the largest single
implementation carries {largest} of them, byte for byte. So the row count is not the coverage
count — a passing row is evidence about one contract, repeated. Every row names its
implementation, and proxies are resolved to the logic they delegate to, so identical shells
pointing at different code are never merged.</div>

<div class="note"><strong>Both networks are testnets.</strong>
{esc(" · ".join(f'{n["name"]} (chain {n["chain_id"]})' for n in d.get("networks", {}).values()))}.
Nothing here is a claim about mainnet, and the table names the chain id so it cannot be read
as one.</div>

<div class="note ok"><strong>The ruler is graded too.</strong> Every vector used here carries
its own record: whether it has ever passed <em>and</em> failed on live data, and whether it
survives fault injection. <a href="vectors.html">See the ruler →</a></div>
</main>

<footer class="wrap"><p>Read-only measurements of public state at a named block, reproducible
by anyone. Not a rating, not an audit, not advice.</p>
<p class="mono">snapshot {esc(d["generated"])}</p></footer>"""

    io.open(os.path.join(outdir, "index.html"), "w", encoding="utf-8").write(
        page("The Register — permissioned token compliance", body,
             "Which permissioned tokens actually enforce anything. Measured, dated, "
             "re-runnable by anyone."))


def build_vectors(d, outdir):
    g = d["vector_grades"]
    # Each grade carries the qualifier that is true of *that* grade. A single
    # shared sub-line said "fixture, fault injected" under NOT_INDUCIBLE, which
    # asserts the opposite of what the grade means: no fault could be injected,
    # which is why the vector was never driven to a failure.
    observed_n = d.get("in_scope", 0)
    LAB = {
        "PROVEN": ("good", "proven"),
        "ONE-SIDED": ("unk", "one-sided"),
        "UNEXERCISED": ("bad", "never exercised"),
        "NOT_INDUCIBLE": ("unk", "not inducible"),
    }
    OBSERVED_WHY = {
        "PROVEN": f"both outcomes seen across {observed_n} live tokens",
        "ONE-SIDED": f"only ever one outcome across {observed_n} live tokens",
        "UNEXERCISED": f"no verdict at all across {observed_n} live tokens",
    }
    INJECTED_WHY = {
        "PROVEN": "fixture broken on purpose; it failed, then passed",
        "NOT_INDUCIBLE": "no fault could make this vector fail — treat with care",
        "ONE-SIDED": "the fixture produced only one outcome",
        "UNEXERCISED": "the fixture never reached this vector",
    }
    rows = []
    for vid in sorted(g):
        o = g[vid].get("observed"); i = g[vid].get("injected")
        oc, ol = LAB.get(o, ("unk", "—")); ic, il = LAB.get(i, ("unk", "—"))
        ow = OBSERVED_WHY.get(o, "this vector was not run on live data")
        iw = INJECTED_WHY.get(i, "this vector was not run against the fixture")
        rows.append(f"""<tr class="row" data-scope="in" data-search="{esc(vid.lower())}">
<td class="mono">{esc(vid)}</td>
<td>{two(f'<span class="{oc}">{esc(ol)}</span>', esc(ow))}</td>
<td>{two(f'<span class="{ic}">{esc(il)}</span>', esc(iw))}</td>
</tr>""")

    inj = [v.get("injected") for v in g.values()]
    proven = inj.count("PROVEN")

    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{nav("the ruler")}</div>
<h1>The ruler, graded.</h1>
<p class="sub">A test that cannot fail is not a test. Before grading anyone else, every vector
is graded on whether it has been <em>observed</em> producing both a pass and a fail — on live
tokens, and under deliberate fault injection against a fixture built to be broken.</p>
<div class="kpis">
  <div class="kpi"><div class="n">{proven}</div><div class="l">proven</div>
    <div class="h">passed and failed under fault injection</div></div>
  <div class="kpi"><div class="n">{len(g) - proven}</div><div class="l">not proven</div>
    <div class="h">labelled, never hidden</div></div>
  <div class="kpi"><div class="n">{len(g)}</div><div class="l">vectors</div>
    <div class="h">each citing its ERC-3643 clause</div></div>
</div>
</div></header>

<main class="wrap">
<div class="note"><strong>Two columns, because they answer different questions.</strong>
<em>Live data</em> is what the population happened to show us — a vector can be one-sided there
simply because every real token behaves the same way. <em>Fault injection</em> deploys a
fixture and deliberately breaks it, which is the only way to prove a vector can fail at all.</div>

<div class="scroller"><table>
<thead><tr><th>Vector</th>
<th>On live data{info_btn(
  f"Observed across the {observed_n} permissioned tokens in this snapshot. "
  f"One-sided means the vector only ever returned one answer — either every "
  f"token satisfied it, or it is unable to fail. Those two are not "
  f"distinguishable from live data alone, which is what the next column is for.")}</th>
<th>Under fault injection<button type="button" class="i" data-tip="A fixture is deployed and driven into the state that should make this vector fail. Proven means both a pass and a fail were observed on chain." aria-label="What this column means">ⓘ</button></th>
</tr></thead><tbody>{"".join(rows)}</tbody></table></div>

<div class="note warn"><strong>Not inducible</strong> means we have no way to make that vector
fail on a fixture — you cannot un-implement <code>name()</code> at runtime. Those remain
covered by unit tests only, and are counted as unproven rather than quietly as proven.</div>
</main>
<footer class="wrap"><p class="mono">snapshot {esc(d["generated"])}</p></footer>"""

    io.open(os.path.join(outdir, "vectors.html"), "w", encoding="utf-8").write(
        page("The ruler, graded — The Register", body,
             "Every conformance vector graded on whether it can actually fail."))


def build_token(d, r, outdir):
    st = r["stage"]
    addr = (r["token"] or "").lower()
    slug = token_slug(r)
    reqs = []
    for lvl in (0, 1, 2):
        spec = d["ladder"][str(lvl)]
        items = []
        for key, q in spec["requirements"]:
            val = r["assessment"].get(key)
            cls = "yes" if val is True else ("no" if val is False else "unk")
            mark = "✓" if val is True else ("✗" if val is False else "?")
            ans = ("yes" if val is True else
                   ("no" if val is False else "unknown — not observed"))
            items.append(f'<div class="req {cls}"><div class="m">{mark}</div>'
                         f'<div><div class="q">{esc(q)}</div>'
                         f'<div class="a">{esc(ans)}</div></div></div>')
        reached = st["stage"] is not None and st["stage"] >= lvl
        badge = ('<span class="pill s%d">reached</span>' % lvl if reached
                 else '<span class="pill none">not reached</span>')
        reqs.append(f'<h3>{esc(spec["name"])} — {esc(spec["summary"])} {badge}</h3>'
                    + "".join(items))

    c = r["conformance"]
    failed = "".join(f'<li class="mono">{esc(x)}</li>' for x in c["failed_ids"][:40])

    net = (d.get("networks") or {}).get(r["chain"], {})
    rpc = net.get("rpc") or ""
    net_label = r.get("network") or r["chain"]
    im = r.get("implementation") or {}
    sibs = [s for s in d["rows"]
            if s["chain"] == r["chain"]
            and (s.get("implementation") or {}).get("id")
            and s["implementation"]["id"] == im.get("id")
            and s["token"] != r["token"]]

    if not im.get("id"):
        impl_block = ('<div class="note warn">The runtime code at this address could not '
                      'be read, so this token is grouped with nothing. That is a gap in '
                      'our access, not a statement that the code is unique.</div>')
    elif sibs:
        links = "".join(
            f'<a class="sib" href="{esc(token_slug(s))}.html">{esc(s["symbol"] or "?")}</a>'
            for s in sibs[:60])
        impl_block = (
            f'<p>This contract runs implementation <code>{esc(im["id"])}</code> '
            f'({esc(im.get("kind") or "direct")}, {im.get("size") or 0:,} bytes). '
            f'<strong>{len(sibs)} other token{"s" if len(sibs) != 1 else ""} on '
            f'{esc(net_label)} run byte-for-byte the same code.</strong> Whatever this '
            f'page says about the code, it says about all of them — so treat these as '
            f'one piece of evidence, not {len(sibs) + 1}.</p>'
            f'<div class="sibs">{links}</div>')
    else:
        impl_block = (
            f'<p>This contract runs implementation <code>{esc(im["id"])}</code> '
            f'({esc(im.get("kind") or "direct")}, {im.get("size") or 0:,} bytes), and it '
            f'is the only token here that does. Its result stands on its own.</p>')

    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{nav("register", 1)}</div>
<h1>{esc(r["symbol"] or "Token")}</h1>
<p class="mono" style="color:var(--fog)">{esc(r["token"])} · {esc(net_label)}
{f'· chain {net["chain_id"]}' if net.get("chain_id") else ''}</p>
<!-- Every figure here carries the qualifier that makes it honest, in the same
     block, for the same reason the table does: a verdict that can be quoted
     without its caveat will be. -->
<div class="fact">
  <div><div class="l">Stage</div><div class="v">{stage_pill(st)}</div>
       <div class="q">{esc(d["ladder"][str(st["stage"])]["summary"] if st["stage"] is not None
                           else "not a failure — the gate could not be observed")}</div></div>
  <div><div class="l">Conformance</div>
       <div class="v">{c["passed"]} / {c["passed"] + c["failed"]}</div>
       <div class="q">{c["failed"]} failed · {c["not_observable"]} never produced a verdict</div></div>
  <div><div class="l">Gate</div><div class="v">{esc(gate_word(r))}</div>
       <div class="q">{esc(gate_why(r))}</div></div>
  <div><div class="l">Implementation</div>
       <div class="v mono">{esc((im.get("id") or "unknown")[:10])}</div>
       <div class="q">{esc(f"shared with {len(sibs)} other token" + ("s" if len(sibs) != 1 else "")
                          if sibs else ("could not be read" if not im.get("id")
                                        else "unique to this token"))}</div></div>
  <div><div class="l">Identity registry</div>
       <div class="v mono">{esc(r["identity_registry"] or "none")}</div>
       <div class="q">{esc("credential substance is unverifiable without one"
                           if not r["identity_registry"] else "credential source")}</div></div>
</div>
</div></header>
<main class="wrap">
<section class="sec"><h2>The ladder, walked</h2>
<p>Each requirement is a binary question answerable from public state. An unknown blocks the
stage exactly as a failure does — but it is shown differently, because they are different
facts.</p>
{"".join(reqs)}
{f'<div class="note warn">{esc(st["why_no_stage"])}</div>' if st.get("why_no_stage") else ""}
</section>

<section class="sec"><h2>Conformance detail</h2>
<p>{c["passed"]} passed · {c["failed"]} failed · {c["not_observable"]} not observable ·
{c["not_applicable"]} not applicable. Verdict <strong>{esc(c["verdict"])}</strong>.</p>
{f"<p>Failing vectors:</p><ul>{failed}</ul>" if failed else ""}
<div class="note">Every vector cites the ERC-3643 clause it derives from, and carries its own
grade for whether it can fail at all. <a href="../vectors.html">See the ruler →</a></div>
</section>

<section class="sec"><h2>What else runs this code</h2>
{impl_block}
</section>

<section class="sec"><h2>The record an issuer can hand upward</h2>
<p>The table answers a reader's question. This answers a supervisor's: a dated,
content-addressed record of exactly what was checked, what the answer was, and
<strong>what could not be checked and why</strong> — stated in the same voice as the
findings, because a gap an auditor has to discover is a gap that was hidden.</p>
<p>It carries the sha256 of its own findings, so an edited copy stops matching. It
names the block and the RPC, so it can be re-run rather than believed. And every
vector in it carries the grade of the check that produced it — nobody is asked to
weigh a verdict without knowing whether that check has ever been able to fail.</p>
<p><a class="btn" href="../audit/{esc(slug)}.json">Download the audit record (JSON)</a></p>
<div class="note">This is a record of transfer-control conformance. It is not an audit
of the issuer, the asset, custody or reserves, and it is not a rating — the report
says so itself, in its own limits section.</div>
</section>

<section class="sec"><h2>Re-run this yourself</h2>
<p>The exact endpoint this measurement was taken from, so the command runs as written
rather than needing a value filled in.</p>
<pre class="mono" style="background:var(--veil);border:1px solid var(--line);
border-radius:8px;padding:14px;overflow-x:auto">python conformance/conform.py \\
  --token {esc(r["token"])} \\
  --rpc {esc(rpc)}</pre>
</section>
</main>
<footer class="wrap"><p class="mono">snapshot {esc(d["generated"])}</p></footer>"""

    io.open(os.path.join(outdir, "token", f"{slug}.html"), "w",
            encoding="utf-8").write(
        page(f'{r["symbol"] or addr[:10]} — The Register', body,
             f'Compliance record for {r["symbol"] or addr}'))


def build_history(d, outdir):
    """The archive, rendered. Its whole value is that it cannot be backfilled,
    which means on day one it has nothing to show — and saying so plainly is
    the only honest version of this page. A single point is not a trend, and a
    history page that implied one would be the exact failure this project
    exists to name."""
    import snapshots as sn

    index = sn.read_index()
    n = len(index)

    if n == 0:
        state = ('<div class="note warn"><strong>No snapshot has been taken yet.</strong> '
                 'Run <code>./run.sh register-snapshot</code>. Until then this page has '
                 'nothing to report, and reports nothing.</div>')
        rows_html = ""
        diff_html = ""
    else:
        rows = []
        for r in reversed(index):
            st = r.get("by_stage") or {}
            anchors = " · ".join(
                f'{c} {a["block"]:,}' if a.get("block") else f'{c} unreachable'
                for c, a in sorted((r.get("anchor") or {}).items()))
            cls = {"first": "unk", "changed": "bad", "unchanged": "good"}.get(
                r["change"], "unk")
            why = {"first": "the archive begins here",
                   "changed": "a measurement moved — see the diff",
                   "unchanged": "every measurement identical to the previous"}.get(
                       r["change"], "")
            rows.append(f"""<tr class="row" data-scope="in"
 data-search="{esc(r['date'])}">
<td>{two(f'<span class="mono">{esc(r["captured_at"])}</span>',
         esc(anchors) or "no chain anchor")}</td>
<td>{two(f'<span class="{cls}">{esc(r["change"])}</span>', esc(why))}</td>
<td>{two(f'{r["tokens"]} tokens',
         f'{r["in_scope"]} permissioned · {r.get("implementations", "?")} implementations')}</td>
<td>{two(f'{st.get("Stage 0", 0)} at stage 0',
         " · ".join(f"{k}: {v}" for k, v in sorted(st.items())) or "—")}</td>
<td class="mono" style="font-size:11px;color:var(--fog)">{esc(r["measurement_digest"][:16])}</td>
</tr>""")
        rows_html = f"""<div class="scroller"><table class="reg">
<colgroup><col style="width:26%"><col style="width:18%"><col style="width:20%">
<col style="width:24%"><col></colgroup>
<thead><tr>
<th>Taken{info_btn("When the snapshot was captured, and the head block of every "
                   "chain it measured. The block anchor is what lets a row be "
                   "placed against the state that was true when it was read.")}</th>
<th>Change{info_btn("Compared against the previous snapshot, hashing the "
                    "measurements with the timestamp removed — otherwise every "
                    "run would read as a change and the word would mean nothing.")}</th>
<th>Scope</th><th>Ladder</th>
<th>Digest{info_btn("sha256 of the measurements. Two snapshots with the same "
                    "digest are the same reading of the world.")}</th>
</tr></thead><tbody>{"".join(rows)}</tbody></table></div>"""

        if n == 1:
            state = ('<div class="note"><strong>One snapshot. No comparison is '
                     'possible yet.</strong> That is not a gap being hidden — an '
                     'archive cannot be backfilled, so the first diff can only exist '
                     'after a second capture. Nothing on this page is extrapolated '
                     'from a single point.</div>')
            diff_html = ""
        else:
            dv = sn.diff_snapshots(
                json.loads(sn.load_blob(index[-2]["blob"]).decode("utf-8")),
                json.loads(sn.load_blob(index[-1]["blob"]).decode("utf-8")))
            t = dv["totals"]
            state = (f'<div class="note ok"><strong>{n} snapshots, '
                     f'{index[0]["date"]} to {index[-1]["date"]}.</strong> '
                     f'Every one is stored whole and content-addressed, and the '
                     f'index is append-only: a correction is a new record, never '
                     f'an edit.</div>')
            items = []
            for c in dv["changed"][:80]:
                dl = "".join(
                    f'<div class="a">{esc(x["field"])}: '
                    f'<span class="unk">{esc(str(x["from"]))}</span> → '
                    f'<strong>{esc(str(x["to"]))}</strong></div>'
                    for x in c["deltas"])
                items.append(
                    f'<div class="req unk"><div class="m">Δ</div><div>'
                    f'<div class="q">{esc(c["symbol"] or c["token"][:12])} '
                    f'<span class="addr">{esc(c["network"] or c["chain"])}</span></div>'
                    f'{dl}</div></div>')
            for c in dv["appeared"][:40]:
                items.append(
                    f'<div class="req yes"><div class="m">+</div><div>'
                    f'<div class="q">{esc(c["symbol"] or c["token"][:12])} appeared</div>'
                    f'<div class="a">{esc(c["network"] or "")}</div></div></div>')
            for c in dv["disappeared"][:40]:
                items.append(
                    f'<div class="req no"><div class="m">−</div><div>'
                    f'<div class="q">{esc(c["symbol"] or c["token"][:12])} '
                    f'no longer present</div>'
                    f'<div class="a">it was measured before and is not now — this '
                    f'is a change in what exists, not a verdict</div></div></div>')
            diff_html = f"""<section class="sec">
<h2>What moved, {esc(index[-2]["date"])} → {esc(index[-1]["date"])}</h2>
<p>{t["changed"]} token{"s" if t["changed"] != 1 else ""} changed ·
{t["appeared"]} appeared · {t["disappeared"]} disappeared.</p>
{"".join(items) if items else
 '<div class="note">Nothing moved between these two snapshots.</div>'}
</section>"""

    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{nav("history")}</div>
<h1>The part that cannot be recomputed.</h1>
<p class="sub">Every measurement here is reproducible — that is the point, and it means
today's table is not, on its own, worth anything a stranger could not rebuild. What
cannot be rebuilt is <strong>yesterday</strong>. A gate that was enforcing before an
upgrade, a registry that quietly went to zero: the only way to know is to have been
watching. This archive begins on the day it began, and no later start can reach back.</p>
<div class="kpis">
  <div class="kpi"><div class="n">{n}</div><div class="l">snapshots</div>
    <div class="h">each stored whole, content-addressed</div></div>
  <div class="kpi"><div class="n">{esc(index[0]["date"]) if n else "—"}</div>
    <div class="l">earliest</div>
    <div class="h">no earlier record can ever exist</div></div>
  <div class="kpi"><div class="n">{sum(1 for r in index if r["change"] == "changed")}</div>
    <div class="l">days something moved</div>
    <div class="h">measurement digest differed</div></div>
</div>
</div></header>

<main class="wrap">
{state}
{rows_html}
{diff_html}

<section class="sec"><h2>Why append-only matters here</h2>
<p>An archive that can be edited is a claim about the past, not a record of it. So
nothing in <code>register/history/index.jsonl</code> is ever rewritten or removed. A
correction is a new record placed after the thing it corrects, and both remain
readable. Every snapshot body is stored under the sha256 of its own content, so a day
where nothing moved costs nothing to keep, and any tampering changes the address.</p>
<p>Verify the whole chain yourself:</p>
<pre class="mono" style="background:var(--veil);border:1px solid var(--line);
border-radius:8px;padding:14px;overflow-x:auto">python register/snapshots.py verify
python register/snapshots.py diff 2026-08-07 latest</pre>
</section>
</main>
<footer class="wrap"><p class="mono">snapshot {esc(d["generated"])}</p></footer>"""

    with io.open(os.path.join(outdir, "history.html"), "w", encoding="utf-8") as f:
        f.write(page("History — The Register", body,
                     "Dated snapshots of the register. An archive cannot be "
                     "backfilled."))


def build_csv(d, outdir):
    lines = ["symbol,address,chain,in_scope,stage,gate,vectors_passed,vectors_failed,"
             "not_observable"]
    for r in d["rows"]:
        c = r["conformance"]
        lines.append(",".join(str(x) for x in [
            (r["symbol"] or "").replace(",", " "), r["token"], r["chain"],
            r["in_scope"], r["stage"]["label"].replace(",", " "),
            r["gate"]["verdict"] or "", c["passed"], c["failed"], c["not_observable"]]))
    io.open(os.path.join(outdir, "register.csv"), "w",
            encoding="utf-8").write("\n".join(lines) + "\n")


def build_methodology(d, outdir):
    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{nav("methodology")}</div>
<h1>How this is measured, and what it refuses to say.</h1>
</div></header>
<main class="wrap">
<section class="sec"><h2>The ladder is not a score</h2>
<p>A single grade is comparable but opaque; separate axes are honest but do not travel. A
ladder is both — <em>Stage 1</em> fits in a memo, and every requirement behind it stays a
binary question a stranger can re-check.</p>
{"".join(f'<h3>{esc(d["ladder"][k]["name"])} — {esc(d["ladder"][k]["summary"])}</h3><ul>'
         + "".join(f"<li>{esc(q)}</li>" for _, q in d["ladder"][k]["requirements"])
         + "</ul>" for k in ("0", "1", "2"))}
</section>
<section class="sec"><h2>The rules this obeys</h2>
{"".join(f'<div class="note"><strong>{esc(k.replace("_", " "))}.</strong> {esc(v)}</div>'
         for k, v in d["honesty"].items())}
</section>
<section class="sec"><h2>What this cannot tell you</h2>
<ul>
<li>Whether the asset behind a token is real. 21 of ~22 documented RWA failures happened
off-chain.</li>
<li>Whether an off-chain control exists. Only the code layer is visible here.</li>
<li>Whether anyone will buy. Eligibility is not liquidity.</li>
</ul>
</section>
</main>
<footer class="wrap"><p class="mono">snapshot {esc(d["generated"])}</p></footer>"""
    io.open(os.path.join(outdir, "methodology.html"), "w", encoding="utf-8").write(
        page("Methodology — The Register", body, "How The Register measures, and what it refuses to claim."))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Render The Register site.")
    p.add_argument("--data", default=os.path.join(HERE, "register.json"))
    p.add_argument("--out", default=os.path.join(HERE, "site"))
    a = p.parse_args(argv)

    with io.open(a.data, encoding="utf-8") as f:
        d = json.load(f)

    # Clear stale token pages before writing. Renaming the page key from
    # <address> to <chain>-<address> left 211 orphans on disk carrying the
    # previous snapshot's numbers, and a stale page that is still reachable by
    # its old URL is worse than a missing one — it answers with old evidence.
    tokdir = os.path.join(a.out, "token")
    os.makedirs(tokdir, exist_ok=True)
    expected = {f"{token_slug(r)}.html" for r in d["rows"] if r["token"]}
    stale = [f for f in os.listdir(tokdir)
             if f.endswith(".html") and f not in expected]
    for f in stale:
        os.remove(os.path.join(tokdir, f))
    if stale:
        print(f"  removed {len(stale)} stale token page(s)")

    build_index(d, a.out)
    build_vectors(d, a.out)
    build_methodology(d, a.out)
    build_history(d, a.out)
    build_csv(d, a.out)
    for r in d["rows"]:
        if r["token"]:
            build_token(d, r, a.out)
    shutil.copy(a.data, os.path.join(a.out, "register.json"))

    # The typefaces travel with the site. Every page links /fonts/faces.css, which
    # resolves to ui/fonts/ on the deployed tree — but `run.sh register-serve` serves
    # register/site as its own root, where that path 404s and the whole register
    # silently falls back to system-ui. The acceptance suite caught it: "no page links
    # to a file that was not generated". Copying them here makes the same absolute
    # path correct in both contexts.
    fonts_src = os.path.join(os.path.dirname(HERE), "ui", "fonts")
    if os.path.isdir(fonts_src):
        fonts_dst = os.path.join(a.out, "fonts")
        os.makedirs(fonts_dst, exist_ok=True)
        for f in os.listdir(fonts_src):
            shutil.copy2(os.path.join(fonts_src, f), os.path.join(fonts_dst, f))
        print(f"    fonts       {len(os.listdir(fonts_dst))} files copied so the "
              "register renders in its own typeface when served standalone")
    else:
        sys.stderr.write("  WARNING: ui/fonts is missing; the register will fall back "
                         "to system-ui, which is a visual regression, not a crash.\n")

    written = sum(len([f for f in files if f.endswith(".html")])
                  for _, _, files in os.walk(a.out))
    print(f"  rendered {written} pages into {a.out} "
          f"({len(d['rows'])} tokens + index, ruler, history, methodology)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
