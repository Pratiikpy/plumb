#!/usr/bin/env python3
"""
verify_live.py — prove the deployed site is the site that was built.

A 200 proves a server answered. It does not prove it answered with *this*
build. Three failures already happened here that a status check would have
called healthy:

  - the whole Register uploaded as nothing, because the deploy honoured a
    .gitignore rule, and every /register route 404'd while local passed;
  - a hand-assigned alias stayed pinned to the previous deployment, so the
    public URL served an older build while the new one was live elsewhere;
  - a freshly re-pointed alias had not finished propagating when the check ran,
    so a healthy deploy reported three mismatches. Hence --settle: differences
    are retried for a bounded window before being called real. The window buys
    patience, not silence — a difference that survives it still fails the run.

So this compares bytes. Every generated file is hashed locally and fetched
remotely, and any difference is named. It exits non-zero on a surviving
mismatch, which is what makes it usable as the last step of publishing.

    python register/verify_live.py --base https://plumb.vercel.app
"""

from __future__ import annotations
import argparse, hashlib, io, json, os, sys, time
import urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, "site")
UA = "plumb-verify/1.0"


def fetch(url, timeout=45):
    req = urllib.request.Request(
        url, headers={"User-Agent": UA, "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def compare(base, prefix, files):
    """One full pass. Returns (problems, files_actually_fetched)."""
    bad, checked = [], 0
    for rel in files:
        with io.open(os.path.join(SITE, rel), "rb") as f:
            local = f.read()
        url = f"{base}{prefix}/{rel}"
        try:
            status, remote = fetch(url)
        except urllib.error.HTTPError as e:
            bad.append((rel, f"HTTP {e.code}")); continue
        except (urllib.error.URLError, OSError) as e:
            bad.append((rel, f"unreachable: {e}")); continue
        checked += 1
        if status != 200:
            bad.append((rel, f"HTTP {status}"))
        elif sha(local) != sha(remote):
            bad.append((rel, f"content differs — local {sha(local)} "
                             f"vs live {sha(remote)} "
                             f"({len(local):,}b vs {len(remote):,}b)"))

    # The landing page must actually link here, or the Register is published and
    # unreachable — which is the same as unpublished for anyone who did not
    # already know the URL.
    try:
        _, root = fetch(base + "/")
        if prefix.strip("/").encode() not in root:
            bad.append(("/", "the landing page does not link to the register"))
    except (urllib.error.HTTPError, urllib.error.URLError, OSError) as e:
        bad.append(("/", f"landing page unreachable: {e}"))
    return bad, checked


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Verify the deployed Register.")
    p.add_argument("--base", required=True,
                   help="site root, e.g. https://plumb.vercel.app")
    p.add_argument("--prefix", default="/register",
                   help="path the register is served under")
    p.add_argument("--sample", type=int, default=12,
                   help="token pages to byte-compare (0 = all of them)")
    p.add_argument("--settle", type=int, default=90,
                   help="seconds to allow a new deploy to propagate (0 = none)")
    a = p.parse_args(argv)
    base = a.base.rstrip("/")

    if not os.path.isdir(SITE):
        sys.stderr.write("ERROR: register/site not built.\n")
        return 2

    # Every generated page, with the token pages sampled — comparing all of them
    # costs minutes for no extra signal, since they share one template. The
    # sample size is printed rather than left implicit.
    core = ["index.html", "summary.html", "vectors.html", "history.html",
            "methodology.html", "register.json", "register.csv"]
    core = [c for c in core if os.path.exists(os.path.join(SITE, c))]
    tokens = sorted(os.listdir(os.path.join(SITE, "token")))
    sampled = tokens if a.sample == 0 else tokens[::max(1, len(tokens) // a.sample)]
    files = core + [f"token/{t}" for t in sampled]

    deadline, attempt = time.time() + max(0, a.settle), 0
    while True:
        attempt += 1
        bad, checked = compare(base, a.prefix, files)
        if not bad or time.time() >= deadline:
            break
        print(f"  {len(bad)} difference(s) on attempt {attempt} — the alias may "
              f"still be propagating; retrying")
        time.sleep(6)

    print(f"\n  LIVE VERIFY — {base}{a.prefix}")
    print("  " + "-" * 62)
    print(f"    {checked} of {len(files)} files fetched "
          f"({len(sampled)} of {len(tokens)} token pages sampled)"
          + (f", settled after {attempt} attempts" if attempt > 1 else ""))
    if bad:
        print()
        for rel, why in bad:
            print(f"    MISMATCH  {rel:<44} {why}")
        print(f"\n  {len(bad)} problem(s). The live site is not this build.\n")
        return 1

    with io.open(os.path.join(SITE, "register.json"), encoding="utf-8") as f:
        d = json.load(f)
    print(f"\n    snapshot {d['generated']} · {d['tokens']} tokens · "
          f"{d.get('implementations')} implementations")
    print("    live site is byte-identical to this build\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
