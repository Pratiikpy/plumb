#!/usr/bin/env python3
"""
summary.py — render SUBMISSION.md into the site, in the site's own design.

The organisers said plainly that judges evaluate primarily on the one-page
summary. That makes it the highest-leverage artifact in the project, and it must
not be a raw markdown file a judge has to read on GitHub in a monospace column.

It also must not drift. Every figure in SUBMISSION.md is checked against
register.json before publishing, so a stale number cannot survive a rebuild —
the same rule the rest of the site follows.

Markdown is converted by hand rather than with a dependency. The subset used is
small and known (headings, paragraphs, bold, italic, code, links, lists, tables,
fenced blocks, rules) and a converter for exactly that subset is shorter and more
predictable than pulling in a library whose output would then need restyling.

Usage:
    python register/summary.py --check        # verify the figures only
    python register/summary.py                # verify, then render
"""

from __future__ import annotations
import argparse, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

SRC = os.path.join(ROOT, "SUBMISSION.md")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(s):
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


def to_html(md: str) -> str:
    out, i, lines = [], 0, md.split("\n")
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            blk, i = [], i + 1
            while i < len(lines) and not lines[i].startswith("```"):
                blk.append(esc(lines[i])); i += 1
            out.append('<pre class="mono">' + "\n".join(blk) + "</pre>"); i += 1
            continue
        if ln.startswith("|"):
            tbl = []
            while i < len(lines) and lines[i].startswith("|"):
                tbl.append(lines[i]); i += 1
            cells = [[c.strip() for c in r.strip("|").split("|")] for r in tbl]
            def is_sep(row):
                return all(x and set(x) <= set("-: ") and "-" in x for x in row)
            cells = [c for c in cells if not is_sep(c)]
            if not cells:
                continue
            head, body = cells[0], cells[1:]
            hdr = "".join(f"<th>{inline(c)}</th>" for c in head) if any(head) else ""
            rows = "".join(
                "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
                for r in body)
            out.append('<div class="scroller"><table>'
                       + (f"<thead><tr>{hdr}</tr></thead>" if hdr else "")
                       + f"<tbody>{rows}</tbody></table></div>")
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and (lines[i].startswith("- ")
                                      or lines[i].startswith("  ")):
                if lines[i].startswith("- "):
                    items.append(lines[i][2:])
                elif items:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items)
                       + "</ul>")
            continue
        if ln.startswith("#"):
            n = len(ln) - len(ln.lstrip("#"))
            lvl = min(n, 3)
            out.append(f"<h{lvl}>{inline(ln[n:].strip())}</h{lvl}>"); i += 1
            continue
        if ln.strip() == "---":
            out.append('<hr style="border:0;border-top:1px solid var(--line);'
                       'margin:30px 0">'); i += 1
            continue
        if ln.strip():
            para, i = [ln], i + 1
            while (i < len(lines) and lines[i].strip()
                   and lines[i][0] not in "#-|`" and lines[i].strip() != "---"):
                para.append(lines[i]); i += 1
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            continue
        i += 1
    return "".join(out)


def figures(reg: dict, impl: dict, uni: dict, hist: list) -> dict:
    """Every number the summary is allowed to state, computed from the data."""
    biggest = max((len(g["members"]) for g in impl.get("groups", [])), default=0)
    return {
        "tokens": reg["tokens"],
        "in_scope": reg["in_scope"],
        "out_of_scope": reg["out_of_scope"],
        "implementations": reg["implementations"],
        "stage0": reg["by_stage"].get("Stage 0", 0),
        "no_stage": reg["by_stage"].get("No stage", 0),
        "chains": len(reg["networks"]),
        "largest_factory": biggest,
        "vectors": len(reg["vector_grades"]),
        "proven": sum(1 for v in reg["vector_grades"].values()
                      if v.get("injected") == "PROVEN"),
        "universe_tokens": uni["totals"]["tokens"],
        "universe_excluded": uni["totals"]["excluded"],
        "first_snapshot_tokens": hist[0]["tokens"] if hist else 0,
        "latest_snapshot_tokens": hist[-1]["tokens"] if hist else 0,
        "snapshots": len(hist),
    }



def live_figures(reg, impl, uni, hist) -> dict:
    """Every value a placeholder can resolve to, computed from the artifacts."""
    import collections
    cause = collections.Counter(r["assessment"].get("unobservable_because")
                                for r in reg["rows"] if r["in_scope"])
    return {
        "tokens": reg["tokens"],
        "graded": reg["in_scope"],
        "implementations": reg["implementations"],
        "stage0": reg["by_stage"].get("Stage 0", 0),
        "no_stage": reg["by_stage"].get("No stage", 0),
        "out_of_scope": reg["out_of_scope"],
        "chains": len(reg["networks"]),
        "largest_factory": max((len(g["members"]) for g in impl.get("groups", [])),
                               default=0),
        "no_supply": cause.get("no_supply", 0),
        "gate_not_reachable": cause.get("gate_not_reachable", 0),
        "no_holder": cause.get("no_credentialed_holder_known", 0),
        "fabricated": sum(1 for r in reg["rows"]
                          if (r.get("provenance") or {}).get("fabricated_balance")),
        "vectors": len(reg["vector_grades"]),
        "proven": sum(1 for v in reg["vector_grades"].values()
                      if v.get("injected") == "PROVEN"),
        "universe_tokens": uni["totals"]["tokens"],
        "snapshots": len(hist),
        "first_snapshot_tokens": hist[0]["tokens"] if hist else 0,
    }


def substitute(md: str, vals: dict) -> tuple:
    """Replace every {{name}} with its live value. Returns (text, unknown_names).
    An unknown placeholder is never left in the output — it is an error, because
    a judge reading "{{stage0}}" learns nothing and trusts nothing after it."""
    unknown = []

    def one(m):
        k = m.group(1)
        if k not in vals:
            unknown.append(k)
            return m.group(0)
        return f"{vals[k]:,}" if isinstance(vals[k], int) and vals[k] >= 10000             else str(vals[k])

    return re.sub(r"\{\{(\w+)\}\}", one, md), unknown


# A number is only checkable if we know what it claims to count. Each entry maps a
# live figure to the phrases that follow it in prose, so "49 distinct implementations"
# is compared against the data instead of merely being present somewhere.
#
# This exists because the table row said 48 and a sentence four lines below it said 49,
# and every check passed: the row matched, and "48" appeared *somewhere*, which is all
# the loose test ever asked. A figure repeated in prose is the same claim as the figure
# in the table and has to be held to the same standard.
PHRASE_FIGURES = (
    ("implementations", r"distinct implementations"),
    ("in_scope", r"permissioned tokens"),
    ("tokens", r"tokens across"),
    ("chains", r"EVM chains"),
    ("stage0", r"reached Stage 0"),
)


def phrase_problems(text: str, f: dict, where: str) -> list:
    """Every "<number> <phrase>" in prose must agree with the data."""
    out = []
    for key, phrase in PHRASE_FIGURES:
        if key not in f:
            continue
        want = f[key]
        # Prose is hard-wrapped, so the phrase itself can straddle a newline —
        # README.md really does read "49 distinct\nimplementations". A pattern that
        # assumes single spaces silently matches nothing and reports success, which
        # is how this check passed on its first run while the drift was still there.
        flexible = phrase.replace(" ", r"\s+")
        for m in re.finditer(r"\*{0,2}(\d[\d,]*)\*{0,2}\s+" + flexible, text):
            got = int(m.group(1).replace(",", ""))
            if got != want:
                out.append(f'{where} says "{m.group(1)} {phrase}" '
                           f"but the data says {want}")
    return out


def check(md: str, f: dict) -> list:
    """Assert the summary's headline figures appear and no superseded one does.
    A one-pager with a stale number is worse than one with fewer numbers."""
    problems = []
    must = [
        (f["tokens"], "tokens measured"),
        (f["in_scope"], "permissioned/graded"),
        (f["implementations"], "implementations"),
        (f["stage0"], "Stage 0"),
        (f["no_stage"], "could not be observed"),
        (f["out_of_scope"], "out of scope"),
        (f["chains"], "chains"),
        (f["largest_factory"], "largest factory"),
        (f["proven"], "vectors proven"),
        (f["vectors"], "vectors total"),
        (f["universe_tokens"], "universe size"),
    ]
    for n, what in must:
        if str(n) not in md:
            problems.append(f"the figure for {what} ({n}) does not appear")

    # Appearing *somewhere* is too weak. A stale value in the summary table
    # survived that check because the correct value appeared elsewhere in the
    # prose — so the canonical table is verified row by row, by label.
    TABLE = {
        "Tokens measured": f["tokens"],
        "Permissioned (graded)": f["in_scope"],
        "Distinct implementations behind them": f["implementations"],
        "Reached Stage 0": f["stage0"],
        "Out of scope, listed and ungraded": f["out_of_scope"],
    }
    for line in md.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2:
            continue
        label = cells[0]
        if label not in TABLE:
            continue
        want = str(TABLE[label])
        got = re.findall(r"\d[\d,]*", cells[1].replace("**", ""))
        if not got:
            problems.append(f'the table row "{label}" states no number')
        elif got[0].replace(",", "") != want:
            problems.append(f'the table row "{label}" says {got[0]}, '
                            f'but the data says {want}')
    # Numbers that were true of an earlier build and must not linger.
    stale = {"157": "an earlier token count", "218": "an earlier token count",
             "134": "an earlier graded count", "185": "an earlier graded count",
             "44": "an earlier implementation count",
             "30": "an earlier implementation count"}
    for n, what in stale.items():
        if int(n) in (f["tokens"], f["in_scope"], f["implementations"],
                      f["stage0"], f["no_stage"], f["out_of_scope"],
                      f["largest_factory"], f["proven"], f["vectors"],
                      f["universe_tokens"], f["first_snapshot_tokens"]):
            continue                       # currently true, not stale
        if re.search(rf"\b{n}\b", md):
            problems.append(f"{n} appears but is {what} that no longer holds")

    # Every check above reads numbers, so all of them passed while this page was
    # shipping a broken sentence. `"\1"` written in a non-raw Python string,
    # meant as a regex backreference, inserted byte 0x01 instead of the captured
    # text and deleted the words "distinct implementations" from this summary,
    # the README and the live site. A control character renders as nothing, so
    # it removes words without looking like damage — which is precisely why it
    # needs a check of its own rather than a careful reader.
    for m in re.finditer(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", md):
        problems.append(
            f"a control character (0x{ord(m.group()):02x}) on line "
            f"{md[: m.start()].count(chr(10)) + 1} — it renders as nothing, so it "
            "deletes text silently")

    # Spelled-out figures dodge every numeric check above. "Sixteen passing rows are
    # not sixteen findings" survived on the live page long after Stage 0 moved from 16
    # to 24, because no regex looking for digits can see the word. The durable fix is
    # a placeholder, so a spelled-out count is treated as a defect and told to use one.
    #
    # LIMIT, stated rather than implied: this catches the words listed, not every
    # English numeral. Prose that spells out a figure not named here is still
    # unchecked, which is why figures belong in {{placeholders}} and not in words.
    WORD_NUMBERS = ("sixteen", "thirteen", "forty-four", "forty-eight",
                    "twenty-four", "eleven", "twenty-two")
    for w in WORD_NUMBERS:
        for m in re.finditer(rf"(?i)\b{w}\b(?=[^.\n]*\b(rows|findings|tokens|"
                             rf"implementations|vectors)\b)", md):
            problems.append(
                f'"{md[m.start():m.start() + 40].strip()}…" spells out a figure. '
                "Use a {{placeholder}} so it cannot go stale silently")

    problems += phrase_problems(md, f, "SUBMISSION.md")

    # The README is the first page a judge reads and is not generated from the data,
    # so nothing was holding its figures to the data at all. It is checked here rather
    # than trusted, and a drift blocks the publish exactly as a bad summary does.
    readme = os.path.join(ROOT, "README.md")
    if os.path.exists(readme):
        with io.open(readme, encoding="utf-8") as fh:
            problems += phrase_problems(fh.read(), f, "README.md")
    return problems


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Render the one-page summary.")
    p.add_argument("--out", default=os.path.join(HERE, "site"))
    p.add_argument("--check", action="store_true")
    a = p.parse_args(argv)

    import render as rd

    def load(rel):
        with io.open(os.path.join(HERE, rel), encoding="utf-8") as f:
            return json.load(f)

    reg = load("register.json")
    impl = load("implementations.json")
    with io.open(os.path.join(ROOT, "cleanverse", "universe.json"),
                 encoding="utf-8") as f:
        uni = json.load(f)
    hist = []
    hp = os.path.join(HERE, "history", "index.jsonl")
    if os.path.exists(hp):
        with io.open(hp, encoding="utf-8") as f:
            hist = [json.loads(l) for l in f if l.strip()]

    with io.open(SRC, encoding="utf-8") as f:
        md = f.read()
    f_ = figures(reg, impl, uni, hist)
    vals = live_figures(reg, impl, uni, hist)

    # Substitute FIRST, then derive everything from the substituted text.
    # Deriving the page copy before substitution shipped seven literal
    # {{placeholders}} into the rendered summary while the check passed on a
    # different, substituted string — the check and the artifact have to be built
    # from the same text or the check is checking nothing.
    md, unknown = substitute(md, vals)
    problems = [f"unknown placeholder {{{{{k}}}}}" for k in unknown]
    problems += check(md, f_)

    # The rendered page supplies its own <h1>; keeping the file's leading title
    # would print the same sentence twice.
    md_page = re.sub(r"\A#[^\n]*\n+", "", md, count=1)

    print(f"\n  ONE-PAGE SUMMARY — {len(md.split()):,} words")
    print("  " + "-" * 62)
    for k, v in f_.items():
        print(f"    {k:<24} {v}")
    if problems:
        print()
        for pr in problems:
            # Not every problem is a stale number — a control character is a
            # different fault, and labelling it "STALE" sends the reader hunting
            # for a figure that is perfectly correct.
            print(f"    PROBLEM  {pr}")
        print(f"\n  {len(problems)} problem(s) in the summary. Fix SUBMISSION.md.\n")
        return 1
    print("\n    every headline figure matches the data\n")

    if a.check:
        return 0

    body = f"""<header class="top"><div class="wrap">
<div class="brandrow"><div class="brand">the register<span>.</span></div>{rd.nav("summary")}</div>
<h1>One-page summary</h1>
<p class="sub">The document the judging panel scores. Every figure here is checked
against <code>register.json</code> before publishing, so a stale number cannot survive
a rebuild.</p>
</div></header>
<main class="wrap"><section class="sec">
{to_html(md_page)}
</section></main>
<footer class="wrap"><p class="mono">snapshot {rd.esc(reg["generated"])} ·
plumb.vercel.app</p></footer>"""

    os.makedirs(a.out, exist_ok=True)
    with io.open(os.path.join(a.out, "summary.html"), "w", encoding="utf-8") as fh:
        fh.write(rd.page("One-page summary — Plumb", body,
                         "Problem, solution, CVI and CVA integration points, and "
                         "deployed chains."))
    print(f"  wrote {os.path.relpath(os.path.join(a.out, 'summary.html'), ROOT)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
