#!/usr/bin/env python3
"""
build_deck.py — render deck.html to plumb-deck.pdf, and refuse to ship a stale one.

The PDF was produced by hand once and then drifted: deck.html said 102 forge tests
while the PDF a reader would actually open still said 88. Nothing detected it,
because the check script measures the HTML and the PDF is what gets sent.

So the PDF is generated, never hand-made, and `--check` compares its mtime against
deck.html so a drifted artifact is a build failure rather than a surprise for
whoever opens it.

Usage:
    python brand/build_deck.py            # render
    python brand/build_deck.py --check    # is the PDF current with deck.html
"""

from __future__ import annotations
import argparse, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "deck.html")
OUT = os.path.join(HERE, "plumb-deck.pdf")

# deck.html sets `@page { size: 1280px 720px }`, so the page box comes from the
# stylesheet. Passing width/height here as well would fight it and paginate wrong.
SLIDES = 13


def check() -> int:
    if not os.path.exists(OUT):
        sys.stderr.write("  MISSING plumb-deck.pdf — run python brand/build_deck.py\n")
        return 1
    if os.path.getmtime(OUT) < os.path.getmtime(SRC):
        sys.stderr.write(
            "  STALE plumb-deck.pdf: deck.html is newer.\n"
            "  The PDF is the artifact a reader opens, so a stale one is a wrong\n"
            "  deck, not an out-of-date file. Run: python brand/build_deck.py\n")
        return 1
    print(f"  plumb-deck.pdf is current with deck.html "
          f"({os.path.getsize(OUT) / 1e6:.2f} MB)")
    return 0


def render() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.stderr.write(
            "  playwright is not installed, so the deck CANNOT be rendered here.\n"
            "  This is a gap, not a pass: the existing PDF may not match deck.html.\n"
            "  Install with: pip install playwright && playwright install chromium\n")
        return 2

    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        page.goto("file:///" + SRC.replace("\\", "/"))
        page.wait_for_load_state("networkidle")
        # Screen CSS adds a grey gutter and borders for previewing; print CSS is the
        # real design. emulate_media("print") makes what is measured what is shipped.
        page.emulate_media(media="print")
        page.pdf(path=OUT, print_background=True, prefer_css_page_size=True)
        n = page.evaluate("document.querySelectorAll('.slide').length")
        b.close()

    if n != SLIDES:
        sys.stderr.write(f"  deck.html has {n} slides, expected {SLIDES}. If that is\n"
                         "  intentional, update SLIDES in this file deliberately.\n")
        return 1
    print(f"\n  wrote {os.path.relpath(OUT, os.path.dirname(HERE))} — "
          f"{n} slides, {os.path.getsize(OUT) / 1e6:.2f} MB\n")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Render the deck to PDF.")
    ap.add_argument("--check", action="store_true",
                    help="verify the PDF is not older than deck.html")
    a = ap.parse_args(argv)
    return check() if a.check else render()


if __name__ == "__main__":
    sys.exit(main())
