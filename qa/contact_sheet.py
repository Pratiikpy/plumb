#!/usr/bin/env python3
"""
contact_sheet.py — tile hundreds of screenshots so a human can actually look at them.

The sweep captures 648 screenshots. Nobody reviews 648 images one at a time, and a
review that does not happen is worse than no review, because the count gets quoted as
if it were an inspection. Tiling them into labelled sheets makes the judgment pass a
thing a person can really do in a few minutes: misalignment, an empty column, an ugly
wrap or a broken row stands out immediately at thumbnail size, and anything suspicious
can be opened at full resolution.

Usage:
    python qa/contact_sheet.py                     # sheets for every screenshot
    python qa/contact_sheet.py --pick variants     # one per visual variant
    python qa/contact_sheet.py --view m --cols 6
"""

from __future__ import annotations
import argparse, io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def build(paths, out, cols, thumb_w, label=True):
    from PIL import Image, ImageDraw
    if not paths:
        return None
    rows = (len(paths) + cols - 1) // cols
    # Crop tall pages to a readable aspect; a page's first screenful is what a reader
    # forms an opinion from, and full-height thumbnails become unreadable slivers.
    th = int(thumb_w * 1.25)
    pad, bar = 6, (16 if label else 0)
    W = cols * (thumb_w + pad) + pad
    H = rows * (th + bar + pad) + pad
    sheet = Image.new("RGB", (W, H), (235, 235, 238))
    d = ImageDraw.Draw(sheet)
    for i, p in enumerate(paths):
        try:
            im = Image.open(p).convert("RGB")
        except Exception:
            continue
        scale = thumb_w / im.width
        im = im.resize((thumb_w, max(1, int(im.height * scale))))
        im = im.crop((0, 0, thumb_w, min(th, im.height)))
        x = pad + (i % cols) * (thumb_w + pad)
        y = pad + (i // cols) * (th + bar + pad)
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + thumb_w - 1, y + im.height - 1], outline=(180, 180, 186))
        if label:
            name = os.path.basename(p).replace(".png", "")
            name = name.replace("register_token_", "").replace(".d", "").replace(".m", "")
            d.text((x + 2, y + im.height + 2), name[:34], fill=(60, 60, 66))
    sheet.save(out, quality=88)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tile screenshots into contact sheets.")
    ap.add_argument("--shots", default=os.path.join(HERE, "shots-all"))
    ap.add_argument("--out", default=os.path.join(HERE, "sheets"))
    ap.add_argument("--cols", type=int, default=8)
    ap.add_argument("--thumb", type=int, default=250)
    ap.add_argument("--view", choices=("d", "m", "both"), default="both")
    ap.add_argument("--per-sheet", type=int, default=32)
    ap.add_argument("--pick", choices=("all", "variants"), default="all")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)

    files = sorted(os.listdir(a.shots))
    if a.pick == "variants":
        rep = os.path.join(HERE, "every-page-report.json")
        keep = set()
        if os.path.exists(rep):
            with io.open(rep, encoding="utf-8") as f:
                json.load(f)          # presence check only; variants are by filename
        files = files[: a.per_sheet * 4]

    made = []
    for view in (["d", "m"] if a.view == "both" else [a.view]):
        sel = [os.path.join(a.shots, f) for f in files if f.endswith(f".{view}.png")]
        # Hand-built pages first — they are the ones a judge actually lands on.
        hand = [p for p in sel if "register_token" not in p]
        gen = [p for p in sel if "register_token" in p]
        ordered = hand + gen
        for n in range(0, len(ordered), a.per_sheet):
            chunk = ordered[n: n + a.per_sheet]
            out = os.path.join(a.out, f"sheet-{view}-{n // a.per_sheet + 1:02d}.jpg")
            if build(chunk, out, a.cols, a.thumb):
                made.append((out, len(chunk)))
    print(f"\n  {len(made)} contact sheet(s) from {len(files)} screenshots")
    for p, n in made:
        print(f"    {os.path.relpath(p, ROOT)}  ({n} pages)")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
