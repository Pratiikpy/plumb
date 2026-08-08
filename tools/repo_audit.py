#!/usr/bin/env python3
"""
repo_audit.py — what a public repo would actually publish, and whether any of it
should not be.

The submission repo is public. Before it exists, this answers two questions that
are expensive to answer afterwards: which files would be committed, and does any
of them contain something secret-shaped. It reads .gitignore itself rather than
asking git, so it works before `git init` — which is exactly when the answer
matters.

It errs toward noise. A false positive costs a glance; a real key in a public
repo cannot be recalled once pushed.

Usage:
    python tools/repo_audit.py
    python tools/repo_audit.py --list-largest 20
"""

from __future__ import annotations
import argparse, fnmatch, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Anything shaped like a credential. The literal fragments are the ones this
# project has actually handled, so a copy leaking into a tracked file is caught
# by name and not only by shape.
SECRET = re.compile(
    r"(?i)("
    r"0x[a-f0-9]{64}\b"                       # a raw 32-byte key or a tx hash
    r"|PRIVATE[_-]?KEY\s*[=:]\s*[\"']?(0x)?[A-Fa-f0-9]{32,}"
    r"|BEGIN [A-Z ]*PRIVATE KEY"
    r"|api[_-]?key\s*[=:]\s*[\"']?[A-Za-z0-9+/=_-]{16,}"
    r"|APP20\d{13,}"                          # Cleanverse sandbox app id shape
    r"|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}"
    r")")

BINARY = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".pdf", ".mp4", ".woff",
          ".woff2", ".ico", ".zip", ".gz", ".so", ".dll", ".exe", ".stackdump"}

# A control character in published prose is never intentional, and it does not
# look like damage — it renders as nothing. This project shipped `"\1"` written in
# a non-raw Python string where a regex backreference was meant; instead of
# inserting the captured text it inserted byte 0x01, silently deleting the words
# "distinct implementations" from the README, the one-page summary and the live
# site. Every check passed, because a check that reads exit codes cannot see a
# word that is missing.
#
# Tab, newline and carriage return are legitimate. So is ESC when it opens an
# ANSI colour sequence, which is why run.sh contains two of them on purpose;
# those are stripped before the scan rather than whitelisted by file type, so a
# stray ESC that is not colour is still caught inside a shell script.
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def live_secrets():
    """The actual credential values, read from .secrets at runtime.

    An earlier version of this file pasted them in as regex literals, which meant
    the secret scanner was itself the largest secret in the repo. Reading them
    means the detector knows the values without ever containing them.
    """
    vals = []
    p = os.path.join(ROOT, ".secrets")
    if not os.path.isdir(p):
        return vals
    for fn in os.listdir(p):
        try:
            with io.open(os.path.join(p, fn), encoding="utf-8",
                         errors="ignore") as f:
                text = f.read()
        except OSError:
            continue
        for line in text.splitlines():
            line = line.strip()
            # Comments explain; they are not secrets. A first pass took every
            # 8-character word in the file and reported 292 "credentials",
            # including the word "credentials" — a detector that cries wolf
            # about prose is a detector nobody reads.
            if not line or line.startswith("#"):
                continue
            val = line.split("=", 1)[1].strip() if "=" in line else line
            val = val.strip("'\"")
            if len(val) < 12:
                continue
            # A real credential is dense and mixed. Prose is not.
            classes = sum(bool(re.search(c, val))
                          for c in (r"[a-z]", r"[A-Z]", r"[0-9]"))
            if classes >= 2 and not re.fullmatch(r"[\w .,:/-]*[ ]+[\w .,:/-]*", val):
                vals.append(val)
    # Longest first, so a report names the most specific match.
    return sorted(set(vals), key=len, reverse=True)


def load_ignores(path):
    globs = []
    if not os.path.exists(path):
        return globs
    with io.open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and not line.startswith("!"):
                globs.append(line.rstrip("/"))
    return globs


def is_ignored(rel, globs):
    path = rel.replace(os.sep, "/")
    parts = path.split("/")
    for g in globs:
        if "/" in g:
            # A rooted, multi-segment pattern: match it against the path prefix.
            if (path == g
                    or path.startswith(g + "/")
                    or fnmatch.fnmatch(path, g)
                    or fnmatch.fnmatch(path, g + "/*")):
                return True
            continue
        # A bare name matches any path segment, which is git's own behaviour.
        for part in parts:
            if fnmatch.fnmatch(part, g):
                return True
    return False


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Audit a would-be public repo.")
    p.add_argument("--list-largest", type=int, default=0)
    a = p.parse_args(argv)

    globs = load_ignores(os.path.join(ROOT, ".gitignore"))
    known = set(live_secrets())
    tracked, skipped, hits, sizes, mangled = [], 0, [], [], []

    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != ".git"
                   and not is_ignored(os.path.relpath(os.path.join(root, d), ROOT),
                                      globs)]
        for fn in files:
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, ROOT)
            if is_ignored(rel, globs):
                skipped += 1
                continue
            tracked.append(rel)
            try:
                sizes.append((os.path.getsize(full), rel))
            except OSError:
                pass
            if os.path.splitext(fn)[1].lower() in BINARY:
                continue
            try:
                with io.open(full, encoding="utf-8", errors="ignore") as fh:
                    txt = fh.read()
            except OSError:
                continue
            for m in SECRET.finditer(txt):
                hits.append((rel, m.group(0)[:48]))
            # An exact live credential, matched by value rather than by shape.
            for k in known:
                if k in txt:
                    hits.append((rel, k))
            # Report the line number against the original text, not the
            # colour-stripped copy, or the number sends a reader to the wrong line.
            for m in CONTROL.finditer(ANSI.sub(lambda x: " " * len(x.group()), txt)):
                mangled.append((rel, txt[:m.start()].count("\n") + 1,
                                f"0x{ord(m.group()):02x}"))

    total = sum(s for s, _ in sizes)
    print(f"\n  REPO AUDIT — {os.path.basename(ROOT)}")
    print("  " + "-" * 66)
    print(f"    {len(tracked):>6,}  files would be committed  "
          f"({total / 1e6:.1f} MB)")
    print(f"    {skipped:>6,}  files excluded by .gitignore")

    if a.list_largest:
        print("\n  LARGEST")
        for s, rel in sorted(sizes, reverse=True)[:a.list_largest]:
            print(f"    {s/1e6:>7.2f} MB  {rel}")

    print(f"\n  SECRET-SHAPED MATCHES: {len(hits)}")
    seen = set()
    for rel, m in hits:
        key = (rel, m[:24])
        if key in seen:
            continue
        seen.add(key)
        print(f"    {rel:<58} {m}")
    if not hits:
        print("    none")

    print(f"\n  MANGLED TEXT — control characters: {len(mangled)}")
    for rel, line, code in mangled[:40]:
        print(f"    {rel}:{line}  {code}")
    if not mangled:
        print("    none")
    print()
    # An EOA address is public by construction — it is on chain, in every
    # explorer, and in our own deploy receipts. It appears in .secrets only
    # because the key file records which address the key controls, so matching it
    # is not a leak. Treating it as fatal would make the audit fail forever on
    # correct behaviour, which is how a security check gets switched off.
    def is_public_address(v):
        return bool(re.fullmatch(r"0x[a-fA-F0-9]{40}", v))

    # A 64-hex match is usually a transaction hash and usually fine, so this
    # reports rather than exits non-zero — the judgement is a human's. It exits
    # non-zero only for the literals we know are credentials.
    fatal = [h for h in hits
             if re.search(r"APP20\d{13,}|PRIVATE[_-]?KEY\s*[=:]\s*[\"']?(0x)?"
                          r"[A-Fa-f0-9]{32,}|BEGIN [A-Z ]*PRIVATE KEY",
                          h[1], re.I)
             or (h[1] in known and not is_public_address(h[1]))]
    if fatal:
        print(f"  {len(fatal)} match(es) are known credentials. Do not commit.\n")
        return 1
    if mangled:
        print(f"  {len(mangled)} control character(s) in tracked text. These render"
              "\n  as nothing, so they delete words without looking like damage.\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
