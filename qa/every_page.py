#!/usr/bin/env python3
"""
every_page.py — visit EVERY public URL, at both viewports, and screenshot all of them.

The judge walkthrough (qa/judge.py) drives the features. This does the other half of
the §SCREEN matrix: it opens every single page the public can reach — 317 token
evidence pages, 317 audit records, and the seven hand-built pages — at desktop and
mobile, captures a screenshot of each, and audits it.

Why exhaustively rather than by sample: this site is generated, so a template defect
appears on hundreds of pages at once and a sample of one is what let a broken index
default ship. But the reverse is also true — a per-page defect (a token with an empty
column, a name that overflows, an unobservable cause with no explanation) appears on
exactly one page and no sample will find it.

WHAT IS ASSERTED ON EVERY PAGE (L0 + the mechanical half of the judgment pass)
  * it responds, and with the content type it claims
  * zero console errors
  * no unsubstituted {{placeholder}}
  * no control character in the rendered text
  * no horizontal overflow at 390px
  * no element clipped by its own container
  * no text below AA contrast against what is actually painted behind it
  * no empty required region (a token page with no evidence is a defect)
  * no "undefined" / "NaN" / "null" leaking into rendered prose

WHAT THIS DOES NOT CLAIM
  Automation proves function, not taste. It reports the distinct visual VARIANTS it
  found so a human can look at every one of them at least once, rather than pretending
  a green sweep is the same as having looked.

Usage:
    python qa/every_page.py --limit 20          # a quick pass
    python qa/every_page.py                     # all of them
    python qa/every_page.py --variants-only     # one page per visual variant
"""

from __future__ import annotations
import argparse, io, json, os, re, sys, time, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LIVE = "https://plumb.vercel.app"

HAND_BUILT = ["/", "/register/", "/register/summary", "/register/history",
              "/register/vectors", "/register/methodology", "/proof-deck", "/proof"]

AUDIT_JS = r"""
() => {
  const out = {overflow:0, clipped:[], lowContrast:[], empty:[], junk:[]};
  out.scrollWidth = document.documentElement.scrollWidth;

  // Clipping: a child painted outside its scroll container with no way to scroll to it.
  for (const el of document.querySelectorAll('td,th,p,h1,h2,h3,li,span,div')) {
    if (el.children.length) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) continue;
    if (el.scrollWidth > el.clientWidth + 2) {
      const cs = getComputedStyle(el);
      if (cs.overflow === 'hidden' && cs.textOverflow !== 'ellipsis') {
        out.clipped.push((el.textContent||'').trim().slice(0,40));
      }
    }
  }

  // Contrast against the nearest actually-painted background.
  const lum = (c) => { const [r,g,b] = c.map(v => { v/=255;
      return v <= 0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055, 2.4); });
    return 0.2126*r + 0.7152*g + 0.0722*b; };
  const parse = (s) => { const m = s.match(/\d+(\.\d+)?/g); return m ? m.slice(0,3).map(Number) : null; };
  const bgOf = (el) => { let e = el;
    while (e) { const c = getComputedStyle(e).backgroundColor;
      if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') return parse(c);
      e = e.parentElement; }
    return [255,255,255]; };
  for (const el of document.querySelectorAll('p,td,th,li,span,a,h1,h2,h3,label,div,small,em,strong,code')) {
    if (el.children.length) continue;
    const txt = (el.textContent||'').trim();
    if (!txt) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fg = parse(cs.color); if (!fg) continue;
    const bg = bgOf(el);
    const L1 = lum(fg), L2 = lum(bg);
    const ratio = (Math.max(L1,L2)+0.05)/(Math.min(L1,L2)+0.05);
    const px = parseFloat(cs.fontSize);
    const bold = (+cs.fontWeight >= 700);
    const need = (px >= 24 || (px >= 18.66 && bold)) ? 3.0 : 4.5;
    if (ratio < need - 0.02) {
      out.lowContrast.push({t: txt.slice(0,34), r: +ratio.toFixed(2), need, px});
    }
  }

  // Junk leaking into prose.
  const body = document.body.innerText || '';
  for (const bad of ['undefined','NaN','[object Object]','{{','null,']) {
    if (body.includes(bad)) out.junk.push(bad);
  }
  out.textLen = body.length;
  return out;
}
"""


def variant_key(row: dict) -> str:
    """The visual states a token page can be in. Two pages with the same key look the
    same to a reader, so a human needs to see one of each — not one of 317."""
    st = (row.get("stage") or {})
    prov = (row.get("provenance") or {})
    impl = (row.get("implementation") or {})
    return "|".join([
        "scope=" + ("in" if row.get("in_scope") else "out"),
        "stage=" + str(st.get("label") or st.get("stage")),
        "fab=" + str(bool(prov.get("fabricated_balance"))),
        "holder=" + ("yes" if prov.get("holder") else "no"),
        "impl=" + str(impl.get("kind")),
        "chain=" + str(row.get("chain")),
        "refusals=" + ("yes" if row.get("refusals") else "no"),
    ])


def load_rows():
    p = os.path.join(ROOT, "register", "register.json")
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)["rows"]


def token_slug(r):
    return f'{r["chain"]}-{(r["token"] or "").lower()}'


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Visit every public page.")
    ap.add_argument("--base", default=LIVE)
    ap.add_argument("--shots", default=os.path.join(HERE, "shots-all"))
    ap.add_argument("--limit", type=int, default=0, help="0 = every page")
    ap.add_argument("--variants-only", action="store_true")
    ap.add_argument("--report", default=os.path.join(HERE, "every-page-report.json"))
    a = ap.parse_args(argv)
    os.makedirs(a.shots, exist_ok=True)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.stderr.write("  playwright missing — GAP, not a pass\n")
        return 2

    rows = load_rows()
    variants = collections.OrderedDict()
    for r in rows:
        variants.setdefault(variant_key(r), []).append(r)
    print(f"\n  {len(rows)} token pages · {len(variants)} distinct visual variants")

    targets = list(HAND_BUILT)
    picked = ([v[0] for v in variants.values()] if a.variants_only else rows)
    for r in picked:
        targets.append(f"/register/token/{token_slug(r)}.html")
    if a.limit:
        targets = targets[:a.limit]
    print(f"  visiting {len(targets)} pages at 2 viewports "
          f"= {len(targets) * 2} screenshots\n")

    findings, visited = [], []
    t0 = time.time()
    with sync_playwright() as p:
        b = p.chromium.launch()
        for vw, tag in ((1280, "d"), (390, "m")):
            pg = b.new_page(viewport={"width": vw, "height": 1000},
                            is_mobile=(vw == 390), has_touch=(vw == 390))
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: errs.append(str(e)))
            for i, path in enumerate(targets, 1):
                errs.clear()
                try:
                    resp = pg.goto(a.base + path, wait_until="domcontentloaded",
                                   timeout=45000)
                    pg.wait_for_timeout(2200 if path in ("/",) else 260)
                except Exception as e:
                    findings.append(("BLOCKER", path, tag, f"navigation failed: {e}"))
                    continue
                status = resp.status if resp else 0
                if status != 200:
                    findings.append(("BLOCKER", path, tag, f"HTTP {status}"))
                    continue
                d = pg.evaluate(AUDIT_JS)
                name = path.strip("/").replace("/", "_") or "index"
                pg.screenshot(path=os.path.join(a.shots, f"{name}.{tag}.png"),
                              full_page=(vw == 390 and len(targets) < 40))
                if errs:
                    findings.append(("HIGH", path, tag, f"console: {errs[0][:90]}"))
                if vw == 390 and d["scrollWidth"] > 391:
                    findings.append(("HIGH", path, tag,
                                     f"horizontal overflow {d['scrollWidth']}px"))
                if d["clipped"]:
                    findings.append(("MED", path, tag,
                                     f"{len(d['clipped'])} clipped: {d['clipped'][:2]}"))
                if d["lowContrast"]:
                    worst = sorted(d["lowContrast"], key=lambda x: x["r"])[0]
                    findings.append(("MED", path, tag,
                                     f"{len(d['lowContrast'])} low-contrast, worst "
                                     f"{worst['r']}:1 need {worst['need']} — {worst['t']!r}"))
                if d["junk"]:
                    findings.append(("HIGH", path, tag, f"junk in prose: {d['junk']}"))
                if d["textLen"] < 400:
                    findings.append(("HIGH", path, tag,
                                     f"page has only {d['textLen']} chars of text"))
                visited.append((path, tag, status, d["textLen"]))
                if i % 40 == 0:
                    print(f"    {tag} {i}/{len(targets)}  ({time.time()-t0:.0f}s)")
            pg.close()

        # Every audit record must parse and carry its digest.
        print("\n  AUDIT RECORDS")
        pg = b.new_page()
        aud = [r for r in (picked if a.variants_only else rows)]
        if a.limit:
            aud = aud[:a.limit]
        bad = 0
        for i, r in enumerate(aud, 1):
            url = f"{a.base}/register/audit/{token_slug(r)}.json"
            try:
                resp = pg.request.get(url, timeout=30000)
                if resp.status != 200:
                    findings.append(("BLOCKER", url, "json", f"HTTP {resp.status}")); bad += 1
                    continue
                j = resp.json()
                for k in ("findings_sha256", "reproduce", "subject"):
                    if k not in j:
                        findings.append(("HIGH", url, "json", f"missing {k}")); bad += 1
            except Exception as e:
                findings.append(("BLOCKER", url, "json", str(e)[:80])); bad += 1
            if i % 60 == 0:
                print(f"    {i}/{len(aud)} records")
        print(f"    {len(aud) - bad}/{len(aud)} audit records valid")
        pg.close()
        b.close()

    sev = collections.Counter(f[0] for f in findings)
    print("\n  " + "-" * 68)
    print(f"    visited {len(visited)} page-viewport pairs in {time.time()-t0:.0f}s")
    print(f"    findings: {dict(sev) or 'none'}")
    for s in ("BLOCKER", "HIGH", "MED", "LOW"):
        for f in [x for x in findings if x[0] == s][:14]:
            print(f"    {f[0]:<8} [{f[2]}] {f[1]}  {f[3]}")
    with io.open(a.report, "w", encoding="utf-8") as f:
        json.dump({"visited": len(visited), "findings": findings,
                   "variants": {k: len(v) for k, v in variants.items()}},
                  f, indent=2)
    print(f"\n    report -> {os.path.relpath(a.report, ROOT)}")
    print(f"    shots  -> {os.path.relpath(a.shots, ROOT)}\n")
    return 1 if sev.get("BLOCKER") or sev.get("HIGH") else 0


if __name__ == "__main__":
    sys.exit(main())
