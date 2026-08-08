#!/usr/bin/env python3
"""
diff.py — read the archive.

The archive is worthless until you can answer three questions from it:
    what changed, when did it change, and what did it say before?

This is the read side. It never writes, never mutates, and never deletes.

Usage:
    python diff.py --timeline                      # every target, capture history
    python diff.py --changes                       # only targets that ever changed
    python diff.py --show cleanverse-chain-config  # the actual textual diff
    python diff.py --coverage                      # what the archive does NOT cover
    python diff.py --verify                        # every blob matches its hash
"""

from __future__ import annotations
import argparse
import difflib
import hashlib
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "store")
INDEX = os.path.join(HERE, "index.jsonl")


def read_index() -> list[dict]:
    if not os.path.exists(INDEX):
        return []
    out = []
    with io.open(INDEX, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                out.append({"_line": n, "_unparseable": line[:120]})
    return out


def blob_path(digest: str) -> str:
    return os.path.join(STORE, digest[:2], digest)


def load_blob(digest: str) -> bytes | None:
    p = blob_path(digest)
    if not os.path.exists(p):
        return None
    with io.open(p, "rb") as f:
        return f.read()


def by_target(index: list[dict]) -> dict[str, list[dict]]:
    d: dict[str, list[dict]] = {}
    for r in index:
        t = r.get("target")
        if t:
            d.setdefault(t, []).append(r)
    return d


def cmd_timeline(index: list[dict]) -> int:
    groups = by_target(index)
    if not groups:
        print("archive is empty — no captures have been recorded yet", file=sys.stderr)
        return 1
    print(f"  {'TARGET':<34} {'CAPTURES':>8} {'CHANGES':>7} {'FAILS':>6}  LAST")
    for t in sorted(groups):
        recs = groups[t]
        ch = sum(1 for r in recs if r.get("change") == "CHANGED")
        fa = sum(1 for r in recs if not r.get("ok"))
        print(f"  {t:<34} {len(recs):>8} {ch:>7} {fa:>6}  {recs[-1].get('captured_at', '?')}")
    print(f"\n  {len(groups)} targets, {len(index)} records")
    return 0


def cmd_changes(index: list[dict]) -> int:
    changed = [r for r in index if r.get("change") == "CHANGED"]
    if not changed:
        print("  no changes recorded yet — the archive needs at least two captures")
        print("  of the same target before it can show you anything moving.")
        return 0
    for r in changed:
        print(f"\n  {r['target']}   {r['previous_captured_at']} -> {r['captured_at']}")
        print(f"    {r['previous_sha256'][:16]} -> {r['sha256'][:16]}  "
              f"({r.get('bytes_delta', 0):+d} bytes)")
        if r.get("why"):
            print(f"    watched because: {r['why'][:150]}")
    print(f"\n  {len(changed)} change events")
    return 0


def cmd_show(index: list[dict], target: str, context: int) -> int:
    recs = [r for r in by_target(index).get(target, []) if r.get("ok")]
    if not recs:
        print(f"no successful captures for '{target}'", file=sys.stderr)
        return 1
    if len(recs) < 2:
        print(f"  '{target}' has only one capture ({recs[0]['captured_at']}).")
        print("  Nothing to diff yet — this is the archive's start point for it.")
        return 0

    prev, cur = recs[-2], recs[-1]
    a, b = load_blob(prev["sha256"]), load_blob(cur["sha256"])
    if a is None or b is None:
        print("ERROR: a blob referenced by the index is missing from the store. "
              "The archive is damaged; run --verify.", file=sys.stderr)
        return 3
    if a == b:
        print(f"  identical content across {prev['captured_at']} and "
              f"{cur['captured_at']}")
        return 0

    try:
        at = a.decode("utf-8", "replace").splitlines()
        bt = b.decode("utf-8", "replace").splitlines()
    except Exception:
        print("  binary content — cannot render a textual diff")
        return 0

    print(f"  {target}")
    print(f"  {prev['captured_at']}  ->  {cur['captured_at']}\n")
    shown = 0
    for line in difflib.unified_diff(at, bt, fromfile=prev["captured_at"],
                                     tofile=cur["captured_at"], n=context):
        print("  " + line.rstrip()[:200])
        shown += 1
        if shown > 400:
            print("  … diff truncated at 400 lines")
            break
    return 0


def cmd_coverage(index: list[dict]) -> int:
    """State plainly what the archive cannot tell you. A gap in the archive must
    never be mistakable for a gap in reality."""
    groups = by_target(index)
    try:
        with io.open(os.path.join(HERE, "targets.json"), encoding="utf-8") as f:
            targets = json.load(f)["targets"]
    except Exception as e:
        print(f"cannot read targets.json: {e}", file=sys.stderr)
        return 2

    never = [t["id"] for t in targets if t["id"] not in groups]
    single = [t for t, r in groups.items() if len([x for x in r if x.get("ok")]) == 1]
    failing = [t for t, r in groups.items()
               if r and not r[-1].get("ok")]
    orphan = [t for t in groups if t not in {x["id"] for x in targets}]

    print("  COVERAGE — what this archive can and cannot support\n")
    print(f"  targets defined            : {len(targets)}")
    print(f"  targets ever captured      : {len(groups)}")
    print(f"  never captured             : {len(never)}")
    print(f"  single capture (no diff)   : {len(single)}")
    print(f"  currently failing          : {len(failing)}")
    print(f"  in archive, not in targets : {len(orphan)}  (retired but preserved)")
    if never:
        print("\n  NEVER CAPTURED — no claim can be made about these:")
        for t in never:
            print(f"    {t}")
    if single:
        print("\n  ONE CAPTURE ONLY — a start point, not yet evidence of change:")
        for t in sorted(single)[:40]:
            print(f"    {t}")
    if failing:
        print("\n  LAST CAPTURE FAILED — coverage is currently broken here:")
        for t in sorted(failing):
            print(f"    {t}")
    print("\n  The archive begins at its earliest record. It says nothing about any")
    print("  period before that, and it never will. That is not a defect; it is why")
    print("  starting matters more than optimising.")
    return 0


def cmd_verify(index: list[dict]) -> int:
    """Every stored blob must hash to the name it is stored under."""
    seen, bad, missing = set(), [], []
    for r in index:
        d = r.get("sha256")
        if not d or d in seen:
            continue
        seen.add(d)
        b = load_blob(d)
        if b is None:
            missing.append(d)
        elif hashlib.sha256(b).hexdigest() != d:
            bad.append(d)
    print(f"  blobs referenced : {len(seen)}")
    print(f"  missing          : {len(missing)}")
    print(f"  hash mismatch    : {len(bad)}")
    for d in missing[:10]:
        print(f"    MISSING  {d}")
    for d in bad[:10]:
        print(f"    CORRUPT  {d}")
    if missing or bad:
        print("\nERROR: the archive is damaged. Do not publish from it.",
              file=sys.stderr)
        return 3
    print("\n  every blob matches its hash — archive intact")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeline", action="store_true")
    ap.add_argument("--changes", action="store_true")
    ap.add_argument("--show", default=None, metavar="TARGET")
    ap.add_argument("--coverage", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--context", type=int, default=2)
    a = ap.parse_args()

    index = read_index()
    if not index and not a.coverage:
        print("archive is empty — run capture.py first", file=sys.stderr)
        return 1

    if a.show:
        return cmd_show(index, a.show, a.context)
    if a.changes:
        return cmd_changes(index)
    if a.coverage:
        return cmd_coverage(index)
    if a.verify:
        return cmd_verify(index)
    return cmd_timeline(index)


if __name__ == "__main__":
    sys.exit(main())
