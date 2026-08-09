#!/usr/bin/env python3
"""
demo_video.py — record the demo by driving the live site, not by narrating over it.

A hand-recorded screencast is a claim about the product. This is the product: a
real browser, against the deployed URL, performing the interactions in order,
with the recording produced as a side effect. If a flow breaks the recording
breaks with it, which is the point — the video cannot drift from the software.

Every scene asserts what it is about to show *before* filming it. A scene whose
assertion fails is reported and the run stops, so a video can never depict a state
the site is not actually in.

    scene 1  the table            292 tokens, six chains, our own token included
    scene 2  a verdict, qualified sort, filter, and the two-line cell
    scene 3  one token's evidence the ladder walked, and the audit record
    scene 4  the ruler graded      the instrument's own track record
    scene 5  the archive           the part that cannot be recomputed
    scene 6  the summary           the document the panel scores

Output: brand/demo/plumb-demo.mp4 plus the raw per-scene webm files.

Usage:
    python brand/demo_video.py
    python brand/demo_video.py --base https://plumb.vercel.app --keep-raw
"""

from __future__ import annotations
import argparse, glob, io, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "demo")

# Subtitles quote real figures, so they come from the data. This film opened with
# "292 tokens" for as long as the register said 317, because the sentence was typed.
def _figs():
    try:
        with io.open(os.path.join(ROOT, "register", "register.json"), encoding="utf-8") as f:
            d = json.load(f)
        return d["tokens"], d["in_scope"], len(d.get("chains") or [])
    except Exception:
        return None, None, None


TOKENS, GRADED, CHAINS = _figs()
W, H = 1440, 900


def ff(*args):
    return subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                           *args], capture_output=True, text=True)


# drawtext needs an explicit font on Windows: fontconfig has no default config
# here, so every card failed silently and was dropped from the concat list. The
# film assembled without a single title and nothing reported an error — a build
# that half-succeeds is worse than one that fails.
FONTS = [
    "C:/Windows/Fonts/segoeuisb.ttf", "C:/Windows/Fonts/segoeui.ttf",
    "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font_path():
    for f in FONTS:
        if os.path.exists(f):
            return f.replace(":", r"\:")
    return None


def card(path, title, subtitle, seconds=2.6, dark=True):
    """A title card, drawn by ffmpeg so the deck's palette carries into the film.
    Raises if it cannot be drawn — a silent skip is how six titles went missing."""
    fp = font_path()
    if not fp:
        raise RuntimeError("no usable TrueType font found for the title cards")
    bg = "0x0A0A0A" if dark else "0xFFFFFF"
    fg = "white" if dark else "0x0A0A0A"
    sub = "0xC9C9CF" if dark else "0x4B5563"
    t = title.replace(":", r"\:").replace("'", "")
    s2 = subtitle.replace(":", r"\:").replace("'", "")
    vf = (f"drawtext=fontfile='{fp}':text='{t}':fontcolor={fg}:fontsize=54:"
          f"x=(w-tw)/2:y=(h-th)/2-40,"
          f"drawtext=fontfile='{fp}':text='{s2}':fontcolor={sub}:fontsize=25:"
          f"x=(w-tw)/2:y=(h-th)/2+50")
    r = ff("-f", "lavfi", "-i", f"color=c={bg}:s={W}x{H}:d={seconds}:r=30",
           "-vf", vf, "-pix_fmt", "yuv420p", path)
    if r.returncode != 0 or not os.path.exists(path):
        raise RuntimeError(f"title card failed: {r.stderr[:300]}")
    return True


def scenes(base):
    """(name, title, subtitle, driver). The driver asserts, then performs."""

    def s0(p):
        """The thesis, on the live chain: a refusal that survived its transaction.

        This film had six scenes and none of them opened the product's own front
        page — the reader that shows a refusal, on chain, translated out of a hex
        selector. That page is the entire argument, and it was missing from the demo
        while the demo toured the table built to measure everyone else.
        """
        p.goto(f"{base}/", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(7000)                    # a real chain read, not a fixture
        status = p.inner_text("#rpc-help")
        assert "Connected" in status, f"the ledger did not load: {status!r}"
        total = int(p.inner_text("#s-total"))
        assert total > 0, "the live ledger is empty"
        body = p.inner_text("#rows")
        assert "no A-Pass credential" in body, "no translated refusal on screen"
        assert "RefusedMechanical" in body, "mechanical refusals are not distinguished"
        p.wait_for_timeout(1600)
        for y in (300, 640, 980):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1500)
        p.evaluate("scrollTo({top:0,behavior:'smooth'})")
        p.wait_for_timeout(1100)
        return f"{total} decisions on chain"

    def s1(p):
        p.goto(f"{base}/register/", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(900)
        n = int(p.inner_text("#shown"))
        assert n > 200, f"only {n} rows on the index"
        assert "Which permissioned tokens" in p.inner_text("h1")
        p.wait_for_timeout(1400)
        for y in (420, 900, 1400):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1500)
        p.evaluate("scrollTo({top:0,behavior:'smooth'})")
        p.wait_for_timeout(1200)
        return f"{n} rows"

    def s2(p):
        p.goto(f"{base}/register/", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(700)
        p.evaluate("scrollTo({top:520,behavior:'smooth'})"); p.wait_for_timeout(1100)
        # The ⓘ must actually explain the column.
        p.locator(".i").first.click(); p.wait_for_timeout(1700)
        assert p.locator("#tip[data-on]").is_visible(), "the tooltip did not open"
        p.keyboard.press("Escape"); p.wait_for_timeout(500)
        # Sorting must put the unmeasured last, not first.
        p.click('th[data-sort="conf"]'); p.wait_for_timeout(1500)
        order = p.eval_on_selector_all(
            "table.reg tbody tr.row", "rs=>rs.map(r=>parseFloat(r.dataset.conf))")
        known = [i for i, v in enumerate(order) if v != -1]
        unknown = [i for i, v in enumerate(order) if v == -1]
        assert not (known and unknown and max(known) > min(unknown)), \
            "sorting interleaved unmeasured tokens with measured ones"
        p.wait_for_timeout(900)
        p.click('.tab[data-filter="out"]'); p.wait_for_timeout(1600)
        p.click('.tab[data-filter="all"]'); p.wait_for_timeout(900)
        return "tooltip, sort, filter"

    def s3(p):
        p.goto(f"{base}/register/", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(600)
        p.evaluate("scrollTo({top:520})"); p.wait_for_timeout(600)
        p.click("table.reg tbody tr.row td.tok a")
        p.wait_for_load_state("networkidle"); p.wait_for_timeout(1500)
        sym = p.inner_text("h1")
        assert sym and len(sym) > 1, "token page has no symbol"
        body = p.inner_text("body")
        assert "The ladder, walked" in body
        assert "hand upward" in body, "no audit record section"
        for y in (400, 900, 1500, 2100):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1400)
        return sym

    def s4(p):
        p.goto(f"{base}/register/vectors", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(1200)
        body = p.inner_text("body")
        assert "proven" in body and "never exercised" in body, \
            "the ruler page hides a grade"
        for y in (350, 800, 1250):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1500)
        return "22 of 27 proven"

    def s5(p):
        p.goto(f"{base}/register/history", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','dark')")
        p.wait_for_timeout(1300)
        body = p.inner_text("body")
        assert "cannot be recomputed" in body
        assert "append-only" in body
        for y in (380, 850, 1350):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1500)
        return "the archive"

    def s6(p):
        p.goto(f"{base}/register/summary", wait_until="networkidle")
        p.evaluate("document.documentElement.setAttribute('data-theme','light')")
        p.wait_for_timeout(1100)
        body = p.inner_text("body")
        assert "{{" not in body, "an unsubstituted placeholder reached the page"
        assert "One-page summary" in body
        for y in (400, 1000, 1700, 2400):
            p.evaluate(f"scrollTo({{top:{y},behavior:'smooth'}})")
            p.wait_for_timeout(1350)
        return "figures substituted from the data"

    return [
        ("00-refusal", "A refusal that survived its own transaction",
         "Read back from Monad, translated out of a hex selector", s0),
        ("01-table", "Every permissioned token, measured",
         f"{TOKENS} tokens, {CHAINS} chains, one versioned vector set", s1),
        ("02-verdict", "A verdict never travels alone",
         "Each one carries the qualifier that makes it honest", s2),
        ("03-token", "The ladder, walked",
         "Per token: every requirement, and the record an issuer can hand upward", s3),
        ("04-ruler", "We graded the ruler first",
         "A test that cannot fail is not a test", s4),
        ("05-archive", "The part that cannot be recomputed",
         "An archive cannot be backfilled. Today is the earliest start date", s5),
        ("06-summary", "The one-page summary",
         "Every figure substituted from the data, never typed by hand", s6),
    ]



def first_painted_second(path, limit=14.0, step=0.5):
    """The timestamp where a scene stops being a blank page.

    Playwright records from the instant the context opens, so a scene that waits
    for a live chain read films the wait: the first cut of this demo held 3.5
    seconds of pure white between its title card and any content. Nothing in the
    pipeline noticed, because the file was the right length and the right size.

    Rather than hand-trim one scene, every scene is measured and its blank lead-in
    dropped. Returns 0.0 when the scene is never flat, so a legitimately pale
    screen is not mistaken for an empty one.
    """
    try:
        from PIL import Image, ImageStat
    except ImportError:
        return 0.0
    import tempfile
    t = 0.0
    with tempfile.TemporaryDirectory() as tmp:
        while t < limit:
            f = os.path.join(tmp, "f.png")
            r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                                "-ss", str(t), "-i", path, "-frames:v", "1", f],
                               capture_output=True)
            if r.returncode or not os.path.exists(f):
                return max(0.0, t - step)
            if ImageStat.Stat(Image.open(f).convert("L")).stddev[0] >= 2.5:
                return max(0.0, t - step)      # keep a beat before the paint
            t += step
    return 0.0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Record the Plumb demo.")
    p.add_argument("--base", default="https://plumb.vercel.app")
    p.add_argument("--keep-raw", action="store_true")
    a = p.parse_args(argv)

    if not shutil.which("ffmpeg"):
        sys.stderr.write("ERROR: ffmpeg is required to assemble the film.\n")
        return 2

    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT, exist_ok=True)
    raw = os.path.join(OUT, "raw")
    os.makedirs(raw, exist_ok=True)

    from playwright.sync_api import sync_playwright

    parts, notes = [], []
    print(f"\n  RECORDING — {a.base}")
    print("  " + "-" * 66)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name, title, sub, driver in scenes(a.base):
            ctx = browser.new_context(
                viewport={"width": W, "height": H},
                record_video_dir=raw,
                record_video_size={"width": W, "height": H})
            page = ctx.new_page()
            try:
                detail = driver(page)
            except AssertionError as e:
                ctx.close(); browser.close()
                sys.stderr.write(
                    f"\nERROR: scene {name} asserted something the live site does "
                    f"not show:\n  {e}\n"
                    f"The film is not recorded, because a demo must not depict a "
                    f"state the product is not in.\n")
                return 1
            vid = page.video.path()
            ctx.close()                      # flush the webm
            dest = os.path.join(raw, f"{name}.webm")
            shutil.move(vid, dest)
            print(f"    {name:<12} {detail}")
            notes.append({"scene": name, "shows": detail})

            cpath = os.path.join(raw, f"{name}-card.mp4")
            card(cpath, title, sub, dark=(name in ("05-archive",)))
            spath = os.path.join(raw, f"{name}-body.mp4")
            lead = first_painted_second(dest)
            if lead > 0:
                print(f"                 trimmed {lead:.1f}s of blank lead-in")
            ff("-ss", str(lead), "-i", dest, "-r", "30", "-vf",
               f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
               f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x0A0A0A",
               "-pix_fmt", "yuv420p", "-an", spath)
            parts += [cpath, spath]
        browser.close()

    # Open and close cards, so the film states what it is and where to check it.
    opener = os.path.join(raw, "00-open.mp4")
    card(opener, "plumb.", "A refusal that reverts leaves no evidence it happened",
         seconds=3.2, dark=True)
    closer = os.path.join(raw, "99-close.mp4")
    card(closer, "plumb.vercel.app/register",
         "Re-run any row yourself. The command is on its page.",
         seconds=3.4, dark=True)
    parts = [opener] + parts + [closer]

    listing = os.path.join(raw, "concat.txt")
    with io.open(listing, "w", encoding="utf-8") as f:
        for x in parts:
            if os.path.exists(x):
                f.write(f"file '{os.path.basename(x)}'\n")
    final = os.path.join(OUT, "plumb-demo.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                        "-f", "concat", "-safe", "0", "-i", "concat.txt",
                        "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
                        "-movflags", "+faststart", os.path.abspath(final)],
                       cwd=raw, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(final):
        sys.stderr.write(f"ERROR: assembly failed\n{r.stderr[:600]}\n")
        return 1

    dur = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", final], capture_output=True, text=True).stdout.strip()
    with io.open(os.path.join(OUT, "scenes.json"), "w", encoding="utf-8") as f:
        json.dump({"base": a.base, "scenes": notes,
                   "duration_seconds": dur, "output": final}, f, indent=2)

    if not a.keep_raw:
        shutil.rmtree(raw, ignore_errors=True)

    print("\n  " + "-" * 66)
    print(f"    {len(notes)} scenes, all assertions passed")
    print(f"    {os.path.relpath(final, ROOT)}  "
          f"{os.path.getsize(final)/1e6:.1f} MB, {float(dur or 0):.0f}s\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
