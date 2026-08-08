#!/usr/bin/env python3
"""
check_deck.py — a slide that overflows its page is a slide nobody can read.

An HTML deck printed to PDF fails silently: content simply runs off the bottom
or under the footer, and the PDF still generates. So every slide is measured
against the space it actually has, and anything that does not fit is named.
"""
from __future__ import annotations
import pathlib, sys
from playwright.sync_api import sync_playwright

H, W = 720, 1280
src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "brand/deck.html").resolve()

JS = r"""
() => Array.from(document.querySelectorAll('.slide')).map((s, i) => {
  const cs = getComputedStyle(s);
  const padTop = parseFloat(cs.paddingTop), padBot = parseFloat(cs.paddingBottom);
  const foot = s.querySelector('.foot');
  const footTop = foot ? foot.getBoundingClientRect().top - s.getBoundingClientRect().top
                       : s.clientHeight;
  // The lowest painted pixel of any real content, ignoring the spacer and footer.
  let low = 0, worst = '';
  for (const el of s.children) {
    if (el.classList.contains('foot') || el.classList.contains('grow')) continue;
    const r = el.getBoundingClientRect(), b = r.bottom - s.getBoundingClientRect().top;
    if (b > low) { low = b; worst = (el.textContent || '').trim().slice(0, 46); }
  }
  return {i: i + 1, low: Math.round(low), footTop: Math.round(footTop),
          height: s.scrollHeight, worst,
          overflowsPage: s.scrollHeight > s.clientHeight + 1,
          hitsFooter: low > footTop - 10};
});
"""

CONTRAST = r"""
() => {
  // A deck is printed and projected, so unreadable text is worse here than on a
  // page a reader can zoom. This caught bold text inheriting ink-black onto a
  // dark slide, where it rendered as an invisible gap mid-sentence.
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(parseFloat);
    return {r:p[0], g:p[1], b:p[2], a:p.length>3?p[3]:1}; };
  const bgOf = el => { let n = el;
    while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.05) return c; n = n.parentElement; }
    return {r:255,g:255,b:255,a:1}; };
  const lin = v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); };
  const lum = c => 0.2126*lin(c.r)+0.7152*lin(c.g)+0.0722*lin(c.b);
  const out = [], seen = new Set();
  document.querySelectorAll('.slide').forEach((s, i) => {
    s.querySelectorAll('*').forEach(el => {
      const own = Array.from(el.childNodes)
        .filter(n => n.nodeType === 3 && n.textContent.trim()).length;
      if (!own) return;
      const cs = getComputedStyle(el), fg = parse(cs.color); if (!fg) return;
      const bg = bgOf(el), size = parseFloat(cs.fontSize);
      const large = size >= 24 || (parseInt(cs.fontWeight,10) >= 600 && size >= 18.66);
      const need = large ? 3.0 : 4.5;
      const [x, y] = [lum(fg), lum(bg)].sort((a,b)=>b-a);
      const cr = (x + 0.05) / (y + 0.05);
      const key = i + '|' + cs.color + '|' + JSON.stringify(bg) + '|' + large;
      if (cr < need && !seen.has(key)) { seen.add(key);
        out.push({slide: i+1, text: el.textContent.trim().slice(0,40),
                  color: cs.color, ratio: Math.round(cr*100)/100, need, size}); }
    });
  });
  return out;
}
"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_context(viewport={"width": W, "height": H}).new_page()
    p.goto(src.as_uri(), wait_until="networkidle"); p.wait_for_timeout(400)
    slides = p.evaluate(JS)
    contrast = p.evaluate(CONTRAST)
    b.close()

bad = [s for s in slides if s["overflowsPage"] or s["hitsFooter"]]
print(f"\n  DECK FIT — {len(slides)} slides at {W}x{H}")
print("  " + "-" * 62)
for s in slides:
    flag = "OVERFLOW" if s["overflowsPage"] else ("UNDER FOOTER" if s["hitsFooter"] else "ok")
    room = s["footTop"] - s["low"]
    print(f"    {s['i']:>2}  {flag:<13} content ends {s['low']:>3}px, "
          f"footer at {s['footTop']:>3}px, {room:>4}px clear")
    if flag != "ok":
        print(f"        last element: {s['worst']!r}")
if contrast:
    print("  CONTRAST")
    for c in contrast:
        print(f"    slide {c['slide']:>2}  {c['ratio']:>5}:1 (need {c['need']})  "
              f"{c['color']:<20} {c['text']!r}")
else:
    print("  contrast: every run of text clears AA against its own background")

# ------------------------------------------------------------------ figures
# The deck fitted its pages perfectly while its headline slide read 218 tokens,
# 185 permissioned, 44 implementations and 16 at Stage 0 — every one of them stale
# against a register that had moved to 292 / 259 / 48 / 24. Fit and contrast were
# measured; the numbers were not, so the most prominent slide in the deck was the
# least true. A figure a judge reads is a claim, and it is checked here against
# register.json like every other claim in this project.
import io, json, os, re                                            # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
drift = []
try:
    reg = json.load(io.open(ROOT / "register" / "register.json", encoding="utf-8"))
except (OSError, ValueError):
    reg = None
    print("  FIGURES: register.json unreadable — figures NOT checked. A gap, not a pass.")

if reg:
    text = " ".join(s["worst"] for s in slides)          # not enough on its own
    with io.open(src, encoding="utf-8") as fh:
        html = fh.read()
    # Each pattern captures the number the deck prints for a figure we can derive.
    PATTERNS = [
        (r'<div class="n">(\d+)</div><div class="l">tokens measured</div>',
         reg["tokens"], "tokens measured"),
        (r'<div class="n">(\d+)</div><div class="l">permissioned</div>',
         reg["in_scope"], "permissioned"),
        (r'<div class="n g">(\d+)</div><div class="l">implementations</div>',
         reg["implementations"], "implementations"),
        (r'<div class="n">(\d+)</div><div class="l">reached stage 0</div>',
         (reg["by_stage"] or {}).get("0", reg.get("stage0")), "reached stage 0"),
        (r'behind those (\d+) tokens', reg["in_scope"], "behind those N tokens"),
    ]
    for pat, want, label in PATTERNS:
        if want is None:
            continue
        found = re.findall(pat, html)
        if not found:
            drift.append(f"the deck no longer states {label} — pattern not found, "
                         "so it is unchecked rather than correct")
        for got in found:
            if int(got) != int(want):
                drift.append(f'the deck says {got} for "{label}" '
                             f"but register.json says {want}")
    print("\n  FIGURES")
    if drift:
        for d in drift:
            print(f"    DRIFT  {d}")
    else:
        print("    every figure cross-checked against register.json agrees")
print()
sys.exit(1 if (bad or contrast or drift) else 0)
