#!/usr/bin/env python3
"""
visual_qa.py — look at every page of The Register, in every state, and fail on
what a designer would fail it on.

A page returning 200 proves the server answered. It does not prove the table has
columns, that a verdict is legible, or that a header has not collapsed into two
cramped lines on a phone. Those are the defects that actually reach a reader, and
none of them show up in a status code. So this drives a real browser over every
page at two widths and in both themes, captures a full-page screenshot of each,
and asserts the things that can be asserted mechanically:

    - nothing overflows the viewport horizontally
    - no element is clipped by its own container
    - text meets a contrast floor against its actual painted background
    - tap targets on mobile are large enough to hit
    - the interactive layer works: sort, filter, search, theme

The screenshots are the part a machine cannot grade. They are written to
register/qa/ so a person can look at them, which is the point.

Usage:
    python register/visual_qa.py --base http://127.0.0.1:8802
    python register/visual_qa.py --base ... --shots-only     # skip assertions
"""

from __future__ import annotations
import argparse, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

VIEWPORTS = [("desktop", 1440, 900), ("mobile", 390, 844)]
THEMES = ["light", "dark"]

# WCAG AA: 4.5:1 for body text, 3:1 for large text (>=18.66px bold or >=24px).
# We hold to those, not to a softer number, because the whole product is a claim
# about legibility of evidence.
CONTRAST_BODY = 4.5
CONTRAST_LARGE = 3.0

# The one honesty check that is also a visual check: "not observable" is grey and
# "failed" is red, and a reader must never confuse them. Sourcify's own naming
# trap — "unverified" reading as "bad" — is exactly this failure.
DISTINCT_PAIRS = [("unk", "bad"), ("unk", "good")]


AUDIT_JS = r"""
() => {
  const out = {overflow: [], clipped: [], contrast: [], tap: [], colors: {}};

  const de = document.documentElement;
  out.pageOverflow = de.scrollWidth - de.clientWidth;

  // ---- horizontal overflow: which element is actually sticking out
  const vw = de.clientWidth;
  for (const el of document.querySelectorAll('body *')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 && r.height === 0) continue;
    if (r.right > vw + 1 || r.left < -1) {
      // A .scroller is allowed to be wider than the viewport: that is its job.
      let p = el.parentElement, inScroller = false;
      while (p) {
        const ov = getComputedStyle(p).overflowX;
        if (ov === 'auto' || ov === 'scroll') { inScroller = true; break; }
        p = p.parentElement;
      }
      if (!inScroller) out.overflow.push({
        tag: el.tagName.toLowerCase(), cls: el.className.toString().slice(0, 60),
        left: Math.round(r.left), right: Math.round(r.right), vw,
        text: (el.textContent || '').trim().slice(0, 50)});
    }
  }

  // ---- clipped text: content taller/wider than the box that paints it
  for (const el of document.querySelectorAll('td,th,.pill,.kpi .n,.tab,.btn,h1,h2,h3')) {
    if (el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflow !== 'visible')
      out.clipped.push({tag: el.tagName.toLowerCase(),
        cls: el.className.toString().slice(0, 40),
        text: (el.textContent || '').trim().slice(0, 40),
        sw: el.scrollWidth, cw: el.clientWidth});
  }

  // ---- collision: two siblings painting text over each other.
  // This is the defect that a status code, a page-overflow check and a
  // scrollWidth check all miss simultaneously — a fixed-layout table squeezed
  // narrow does not overflow the page and does not clip its cells; it just
  // draws the stage pill on top of the gate verdict. Only geometry catches it.
  out.collide = [];
  const inked = el => {
    // Only leaf-ish elements that actually paint glyphs of their own.
    if (!el.firstChild) return false;
    for (const n of el.childNodes)
      if (n.nodeType === 3 && n.textContent.trim()) return true;
    return false;
  };
  const boxes = [];
  for (const el of document.querySelectorAll('td *, th *, .kpi *, .bar *')) {
    if (!inked(el) || el.offsetParent === null) continue;
    const cs = getComputedStyle(el);
    if (cs.position === 'absolute' || cs.position === 'fixed') continue;
    const rs = el.getClientRects();
    for (const r of rs)
      if (r.width > 1 && r.height > 1) boxes.push({el, r});
  }
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i], b = boxes[j];
      if (a.el.contains(b.el) || b.el.contains(a.el)) continue;
      const ox = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left);
      const oy = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      // 2px of overlap is antialiasing; 4px is two words on top of each other.
      if (ox > 4 && oy > 4) {
        out.collide.push({
          a: (a.el.textContent || '').trim().slice(0, 26),
          b: (b.el.textContent || '').trim().slice(0, 26),
          overlap: `${Math.round(ox)}x${Math.round(oy)}px`});
        if (out.collide.length > 20) return out;
      }
    }
  }

  // ---- contrast, against the real painted background
  const parse = c => {
    const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null;
    const p = m[1].split(',').map(s => parseFloat(s));
    return {r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1};
  };
  const bgOf = el => {
    let n = el;
    while (n && n !== document.documentElement) {
      const c = parse(getComputedStyle(n).backgroundColor);
      if (c && c.a > 0.05) return c;
      n = n.parentElement;
    }
    return parse(getComputedStyle(document.body).backgroundColor) || {r:255,g:255,b:255,a:1};
  };
  const lin = v => { v /= 255; return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); };
  const lum = c => 0.2126*lin(c.r) + 0.7152*lin(c.g) + 0.0722*lin(c.b);
  const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((p,q)=>q-p);
                            return (x + 0.05) / (y + 0.05); };

  const seen = new Set();
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length && !el.matches('a,button,th,td,span,p,div.l,div.h')) continue;
    const t = (el.textContent || '').trim();
    if (!t || el.offsetParent === null) continue;
    const cs = getComputedStyle(el);
    const fg = parse(cs.color); if (!fg || fg.a < 0.05) continue;
    const size = parseFloat(cs.fontSize);
    const bold = parseInt(cs.fontWeight, 10) >= 600;
    const large = size >= 24 || (bold && size >= 18.66);
    const key = cs.color + '|' + JSON.stringify(bgOf(el)) + '|' + (large ? 'L' : 'B');
    if (seen.has(key)) continue; seen.add(key);
    const cr = ratio(fg, bgOf(el));
    const need = large ? 3.0 : 4.5;
    if (cr < need) out.contrast.push({
      text: t.slice(0, 44), color: cs.color, size, bold,
      ratio: Math.round(cr * 100) / 100, need,
      cls: el.className.toString().slice(0, 40)});
  }

  // ---- tap targets (mobile only; caller decides whether to enforce)
  for (const el of document.querySelectorAll('a,button,input')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || el.offsetParent === null) continue;
    if (r.height < 24 || r.width < 24)
      out.tap.push({tag: el.tagName.toLowerCase(),
        text: (el.textContent || el.placeholder || '').trim().slice(0, 30),
        w: Math.round(r.width), h: Math.round(r.height)});
  }

  // ---- the semantic-colour check: grey must not resemble red or green
  for (const cls of ['unk', 'bad', 'good']) {
    const el = document.querySelector('.' + cls);
    if (el) out.colors[cls] = getComputedStyle(el).color;
  }
  return out;
}
"""


def hex_of(rgb):
    m = re.match(r"rgba?\(([^)]+)\)", rgb or "")
    if not m:
        return None
    p = [float(x) for x in m.group(1).split(",")]
    return tuple(int(round(v)) for v in p[:3])


def colour_distance(a, b):
    """Rough perceptual distance. Two verdict colours closer than the threshold
    would let a reader mistake 'we could not look' for 'it failed'."""
    if not a or not b:
        return None
    rm = (a[0] + b[0]) / 2
    dr, dg, db = a[0] - b[0], a[1] - b[1], a[2] - b[2]
    return ((2 + rm / 256) * dr * dr + 4 * dg * dg
            + (2 + (255 - rm) / 256) * db * db) ** 0.5


def interactive_checks(page, url):
    """The table is a tool, not a picture. Drive it."""
    fails = []
    if not url.endswith("index.html") and not url.endswith("/"):
        return fails

    def shown():
        return int(page.inner_text("#shown"))

    total = shown()

    # search narrows, and clears
    page.fill("input.search", "zzzznomatch")
    page.wait_for_timeout(60)
    if shown() != 0:
        fails.append(f"search for a nonsense term still shows {shown()} rows")
    if page.locator("#empty").is_hidden():
        fails.append("zero results but no empty-state message")
    page.fill("input.search", "")
    page.wait_for_timeout(60)
    if shown() != total:
        fails.append(f"clearing search restored {shown()} of {total} rows")

    # tabs filter
    page.click('.tab[data-filter="out"]')
    page.wait_for_timeout(60)
    oos = shown()
    if oos == 0 or oos == total:
        fails.append(f"'out of scope' tab shows {oos} of {total} — not filtering")
    page.click('.tab[data-filter="all"]')
    page.wait_for_timeout(60)

    # Sorting must be reachable at every width, but the control differs: the
    # header row on desktop, the select in card mode. Test whichever one the
    # layout actually presents — and fail if neither is reachable, because a
    # table of 157 rows that cannot be reordered is not usable on a phone.
    header_sortable = page.locator('th[data-sort="conf"]').is_visible()
    select_sortable = page.locator(".sortsel").is_visible()
    if not header_sortable and not select_sortable:
        fails.append("no way to sort at this width — neither headers nor the select")

    def sorted_order():
        return page.eval_on_selector_all(
            "table.reg tbody tr.row",
            "rs => rs.map(r => parseFloat(r.dataset.conf))")

    def check(order, direction):
        known = [v for v in order if v != -1]
        first_unknown = next((i for i, v in enumerate(order) if v == -1), len(order))
        last_known = max((i for i, v in enumerate(order) if v != -1), default=-1)
        if last_known > first_unknown:
            fails.append(f"{direction} sort interleaves unmeasured tokens with measured")
        expect = sorted(known, reverse=(direction == "descending"))
        if known != expect:
            fails.append(f"{direction} sort is not monotonic")

    if header_sortable:
        page.click('th[data-sort="conf"]'); page.wait_for_timeout(90)
        check(sorted_order(), "ascending")
        page.click('th[data-sort="conf"]'); page.wait_for_timeout(90)
        check(sorted_order(), "descending")
    if select_sortable:
        page.select_option(".sortsel", "conf:asc"); page.wait_for_timeout(90)
        check(sorted_order(), "ascending")
        page.select_option(".sortsel", "conf:desc"); page.wait_for_timeout(90)
        check(sorted_order(), "descending")

    # Every column's meaning must be reachable by tapping, at every width. On
    # desktop that is the ⓘ; in card mode the header is gone, so it is the
    # legend. Whichever route exists here, it has to actually open and say
    # something — a title= attribute would satisfy neither.
    reachable = False
    info = page.locator(".i").first
    if info.count() and info.is_visible():
        info.click()
        page.wait_for_timeout(140)
        if not page.locator("#tip[data-on]").is_visible():
            fails.append("tapping the ⓘ reveals nothing")
        elif not (page.inner_text("#tip") or "").strip():
            fails.append("the ⓘ opens an empty tooltip")
        else:
            reachable = True
        page.keyboard.press("Escape")

    lg = page.locator("details.legend")
    if lg.count() and lg.is_visible():
        page.click("details.legend summary")
        page.wait_for_timeout(120)
        entries = page.locator("details.legend .lgi").count()
        if entries < 4:
            fails.append(f"the legend explains only {entries} columns")
        else:
            reachable = True
        page.click("details.legend summary")

    if not reachable:
        fails.append("no column explanation is reachable at this width")

    # a token page must actually be reachable from the table
    href = page.get_attribute("table.reg tbody tr.row td:nth-child(2) a", "href")
    if not href or "token/" not in href:
        fails.append("first row does not link to a token page")
    return fails


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Visual QA for The Register.")
    ap.add_argument("--base", default="http://127.0.0.1:8802")
    ap.add_argument("--out", default=os.path.join(HERE, "qa"))
    ap.add_argument("--shots-only", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    from playwright.sync_api import sync_playwright

    data_path = os.path.join(HERE, "register.json")
    with io.open(data_path, encoding="utf-8") as f:
        data = json.load(f)
    # One token page of each shape, not all 157 — the template is the same, so
    # more of them would multiply screenshots without covering new layout.
    # Derive page paths with the renderer's own slug function rather than
    # rebuilding the convention here. When the key changed from <address> to
    # <chain>-<address>, a second copy of the rule meant the QA harness asked
    # for pages that no longer existed and reported 404s against a healthy site.
    sys.path.insert(0, HERE)
    import render as rd
    sample = {}
    for r in data["rows"]:
        sample.setdefault(r["stage"]["label"], r)
    token_pages = [f"token/{rd.token_slug(r)}.html" for r in sample.values()]

    pages = (["index.html", "summary.html", "vectors.html", "history.html",
              "methodology.html"]
             + token_pages)
    os.makedirs(a.out, exist_ok=True)

    problems, shots = [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for vp_name, w, h in VIEWPORTS:
            for theme in THEMES:
                ctx = browser.new_context(
                    viewport={"width": w, "height": h},
                    device_scale_factor=2 if vp_name == "mobile" else 1,
                    color_scheme=theme)
                page = ctx.new_page()
                for rel in pages:
                    url = f"{a.base}/{rel}"
                    resp = page.goto(url, wait_until="networkidle")
                    if not resp or resp.status != 200:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "http",
                                         "detail": f"status {resp.status if resp else 'none'}"})
                        continue
                    # Honour the theme explicitly too, so the toggle path is
                    # exercised and not just the media query.
                    page.evaluate(
                        "t => document.documentElement.setAttribute('data-theme', t)", theme)
                    page.wait_for_timeout(120)

                    name = f"{rel.replace('/', '_').replace('.html','')}--{vp_name}-{theme}.png"
                    shot = os.path.join(a.out, name)
                    page.screenshot(path=shot, full_page=True)
                    shots.append(name)

                    if a.shots_only:
                        continue

                    audit = page.evaluate(AUDIT_JS)

                    if audit["pageOverflow"] > 1:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "page-overflow",
                                         "detail": f"{audit['pageOverflow']}px wider than viewport"})
                    for o in audit["overflow"][:6]:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "element-overflow", "detail": o})
                    for c in audit["clipped"][:6]:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "clipped", "detail": c})
                    for c in audit.get("collide", [])[:6]:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "collision", "detail": c})
                    for c in audit["contrast"][:10]:
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "contrast", "detail": c})
                    if vp_name == "mobile":
                        for t in audit["tap"][:6]:
                            problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                             "kind": "tap-target", "detail": t})

                    cols = {k: hex_of(v) for k, v in audit["colors"].items()}
                    for x, y in DISTINCT_PAIRS:
                        d = colour_distance(cols.get(x), cols.get(y))
                        if d is not None and d < 120:
                            problems.append({
                                "page": rel, "vp": vp_name, "theme": theme,
                                "kind": "verdict-colours-too-close",
                                "detail": f".{x} {cols[x]} vs .{y} {cols[y]} — distance {d:.0f}"})

                    for f in interactive_checks(page, url):
                        problems.append({"page": rel, "vp": vp_name, "theme": theme,
                                         "kind": "interaction", "detail": f})
                ctx.close()
        browser.close()

    report = {"base": a.base, "pages": pages, "shots": len(shots),
              "problems": problems, "out": a.out}
    with io.open(os.path.join(a.out, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    if a.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"\n  VISUAL QA — {len(pages)} pages x {len(VIEWPORTS)} widths "
              f"x {len(THEMES)} themes")
        print("  " + "-" * 62)
        print(f"    {len(shots)} screenshots -> {a.out}")
        if not problems:
            print("\n    no defects found\n")
        else:
            groups = {}
            for p in problems:
                groups.setdefault(p["kind"], []).append(p)
            print()
            for kind, ps in sorted(groups.items(), key=lambda kv: -len(kv[1])):
                print(f"    {len(ps):>4}  {kind}")
            print()
            for kind, ps in sorted(groups.items(), key=lambda kv: -len(kv[1])):
                print(f"  {kind.upper()}")
                for p in ps[:8]:
                    d = p["detail"]
                    d = d if isinstance(d, str) else json.dumps(d)
                    print(f"    {p['page']:<34} {p['vp']:<8} {p['theme']:<6} {d[:110]}")
                if len(ps) > 8:
                    print(f"    ... and {len(ps) - 8} more")
                print()
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
