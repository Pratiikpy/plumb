#!/usr/bin/env python3
"""
capture.py — the claim archive.

Captures what every RWA issuer CLAIMS, at the moment they claim it, hashed and
timestamped, cross-referenced to on-chain state at that same instant.

WHY THIS EXISTS
    21 of ~22 documented RWA failures happened off-chain, and every one of them was
    detectable from public record before or during the failure. But claims are
    ephemeral: issuers edit their sites, aggregators silently correct their numbers,
    and by the time a failure is investigated the evidence has already been rewritten.

    Three live examples this archive is built to preserve:
      - Anchored's docs still carry Ondo's URL slugs (#what-is-ondo-global-markets).
        Gone the day they notice.
      - rwa.xyz's front page reports $419.71B "Represented" value that is 90% one
        repo-turnover figure in the wrong field. It will be corrected.
      - DefiLlama showed Goldfinch's $56.1M borrowed drop to $0 the day AFTER the
        wind-down vote — a reclassification the whole market read as repayment. That
        transition is already invisible.

THE ONE PROPERTY THAT MATTERS
    An archive cannot be backfilled. Today is the earliest possible start date, and
    every day not captured is lost permanently. Nothing else about this system is
    urgent; that is.

DESIGN RULES
    1. APPEND ONLY. Nothing is ever rewritten or deleted. Corrections are new records.
    2. CONTENT-ADDRESSED. Bodies stored under sha256(content); identical content
       stored once, so daily capture of an unchanged page is nearly free.
    3. ANCHORED. Every capture records the chain head at capture time, so a claim can
       be placed against the on-chain state that was true when it was made.
    4. HONEST ABOUT FAILURE. A failed capture is itself recorded, with the reason. A
       gap in the archive must never be silently indistinguishable from a gap in
       reality.
    5. NO CREDENTIALS, NO PERMISSION. Public pages and public APIs only.

Usage:
    python capture.py                      # capture every enabled target
    python capture.py --tag cleanverse     # only targets with this tag
    python capture.py --list               # show targets, don't fetch
    python capture.py --dry-run            # fetch, hash, report; write nothing
"""

from __future__ import annotations
import argparse
import hashlib
import io
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "store")
INDEX = os.path.join(HERE, "index.jsonl")
UA = "plumb-archive/1.0 (+public-record capture; contact: see repo)"
JINA = "https://r.jina.ai/"


# ------------------------------------------------------------------ utilities
def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


# Serialises appends within THIS process. The OS lock below serialises across
# processes, but on Windows each thread opens its own handle and a byte-range lock can
# time out under contention — at which point the old code fell back to writing
# UNLOCKED and lost an entire writer's payload. This removes the intra-process race
# entirely instead of relying on the OS primitive succeeding.
_APPEND_LOCK = threading.Lock()


def append_atomically(path: str, payload: str) -> None:
    """Append to the index under an exclusive lock, then fsync.

    THIS IS NOT OPTIONAL. Python's text-mode append is NOT atomic on Windows: it
    seeks to end and writes, so two processes can resolve the same end offset and
    clobber one another. That silently DROPS records.

    It was caught by running the suites repeatedly — roughly 1 run in 8 lost records.
    In an append-only archive whose entire value is trustworthy history, a silently
    lost record is the worst possible defect: nothing looks wrong afterwards.

    TWO LAYERS, because one was not enough:
      _APPEND_LOCK  — a process-wide threading lock. Removes the intra-process race
                      outright. The first fix relied only on the OS primitive, which
                      can time out under contention; the old code then fell back to
                      writing UNLOCKED and lost an entire writer's payload.
      OS byte lock  — msvcrt.locking / fcntl.flock, non-blocking with bounded retry,
                      serialises separate PROCESSES sharing one index.

    If the OS primitive is unavailable on some platform we still write rather than
    refuse: a record with a small cross-process race risk beats no record at all, and
    the risk is stated here rather than hidden. Within a process there is no race.
    """
    if not payload:
        return
    if not payload.endswith("\n"):
        # Without this the next run's first record glues onto this line and corrupts
        # both records.
        payload += "\n"
    data = payload.encode("utf-8")

    with _APPEND_LOCK:                              # intra-process
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
        try:
            locked = False
            for attempt in range(40):               # inter-process, bounded retry
                try:
                    if os.name == "nt":
                        import msvcrt
                        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    locked = True
                    break
                except OSError:
                    time.sleep(0.05)                # another process holds it
                except Exception:
                    break                           # primitive unavailable here

            os.lseek(fd, 0, os.SEEK_END)
            written = 0
            while written < len(data):              # os.write may be partial
                written += os.write(fd, data[written:])
            os.fsync(fd)                            # survive a crash mid-run

            if locked:
                try:
                    if os.name == "nt":
                        import msvcrt
                        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(fd, fcntl.LOCK_UN)
                except Exception:
                    pass
        finally:
            os.close(fd)


def utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def load_targets(path: str | None = None) -> list[dict]:
    p = path or os.path.join(HERE, "targets.json")
    with io.open(p, encoding="utf-8") as f:
        doc = json.load(f)
    return [t for t in doc["targets"] if t.get("enabled", True)]


def read_index() -> list[dict]:
    """Every record ever written. Append-only, so this is the full history."""
    if not os.path.exists(INDEX):
        return []
    out = []
    with io.open(INDEX, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    # A malformed line must not hide the rest of the history.
                    out.append({"_unparseable": line[:200]})
    return out


def last_capture(index: list[dict], target_id: str) -> dict | None:
    for rec in reversed(index):
        if rec.get("target") == target_id and rec.get("ok"):
            return rec
    return None


# ------------------------------------------------------------------ fetching
def fetch(url: str, timeout: int = 45) -> tuple[bytes | None, dict]:
    """Direct fetch. Returns (body, meta). Never raises."""
    req = urllib.request.Request(url, headers={"user-agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read(), {"status": r.status, "final_url": r.geturl(),
                              "content_type": r.headers.get("content-type", "")}
    except urllib.error.HTTPError as e:
        return None, {"status": e.code, "error": f"HTTP {e.code}"}
    except Exception as e:
        return None, {"status": None, "error": f"{type(e).__name__}: {e}"[:200]}


def fetch_rendered(url: str, timeout: int = 90) -> tuple[bytes | None, dict]:
    """Jina Reader — for pages whose content only exists after JS runs."""
    body, meta = fetch(JINA + url, timeout=timeout)
    meta["via"] = "jina"
    return body, meta


def capture_one(t: dict, index: list[dict], dry_run: bool = False) -> dict:
    tid = t["id"]
    rec = {"target": tid, "url": t["url"], "captured_at": utc_now(),
           "tags": t.get("tags", []), "why": t.get("why", ""), "ok": False}

    mode = t.get("mode", "direct")
    body, meta = (fetch_rendered(t["url"]) if mode == "rendered" else fetch(t["url"]))

    if body is None and mode == "direct" and t.get("fallback_rendered", True):
        # A JS-only page or a 403 to plain fetchers is not a real absence.
        body, meta2 = fetch_rendered(t["url"])
        meta = {**meta, "fallback": meta2}

    rec["http"] = meta
    if body is None:
        rec["error"] = meta.get("error", "unknown")
        # A failed capture is still a record. Silence would be a lie.
        return rec

    if t.get("json"):
        # Canonicalise JSON so key ordering noise does not read as a real change.
        try:
            body = json.dumps(json.loads(body.decode("utf-8")),
                              sort_keys=True, separators=(",", ":")).encode()
            rec["canonicalised"] = True
        except Exception as e:
            rec["canonicalise_failed"] = str(e)[:120]

    digest = sha256(body)
    rec.update(ok=True, sha256=digest, bytes=len(body))

    prev = last_capture(index, tid)
    if prev is None:
        rec["change"] = "first"
    elif prev.get("sha256") == digest:
        rec["change"] = "unchanged"
    else:
        rec["change"] = "CHANGED"
        rec["previous_sha256"] = prev.get("sha256")
        rec["previous_captured_at"] = prev.get("captured_at")
        rec["bytes_delta"] = len(body) - (prev.get("bytes") or 0)

    if not dry_run:
        d = os.path.join(STORE, digest[:2])
        os.makedirs(d, exist_ok=True)
        blob = os.path.join(d, digest)
        if not os.path.exists(blob):           # content-addressed: store once
            with io.open(blob, "wb") as f:
                f.write(body)
            rec["stored"] = True
        else:
            rec["stored"] = False              # deduped against an earlier capture
    return rec


# ------------------------------------------------------------------ anchoring
def chain_anchor(rpc: str = "https://testnet-rpc.monad.xyz") -> dict:
    """Chain head at capture time, so a claim can be placed against the on-chain
    state that was true when it was made. Best-effort; never blocks a capture."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1,
                       "method": "eth_blockNumber", "params": []}).encode()
    req = urllib.request.Request(rpc, data=body,
                                 headers={"content-type": "application/json",
                                          "user-agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            n = json.loads(r.read().decode())["result"]
            return {"rpc": rpc, "block": int(n, 16), "at": utc_now()}
    except Exception as e:
        return {"rpc": rpc, "error": f"{type(e).__name__}"[:60], "at": utc_now()}


# ------------------------------------------------------------------ main
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default=None, help="only targets carrying this tag")
    ap.add_argument("--id", default=None, help="only this target id")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--targets", default=None)
    a = ap.parse_args()

    try:
        targets = load_targets(a.targets)
    except Exception as e:
        print(f"ERROR: cannot load targets: {e}", file=sys.stderr)
        return 2

    if a.tag:
        targets = [t for t in targets if a.tag in t.get("tags", [])]
    if a.id:
        targets = [t for t in targets if t["id"] == a.id]

    if not targets:
        print("ERROR: no targets matched — nothing was captured. This is not an "
              "empty archive, it is a filter that matched nothing.", file=sys.stderr)
        return 2

    if a.list:
        for t in targets:
            print(f"  {t['id']:<34} {','.join(t.get('tags', [])):<26} {t['url']}")
        print(f"\n  {len(targets)} targets")
        return 0

    os.makedirs(STORE, exist_ok=True)
    index = read_index()
    anchor = chain_anchor()
    # Include pid and nanosecond time: three runs starting in the same second with the
    # same index length previously collided on an identical run_id, which made the
    # concurrency bug above much harder to attribute.
    run_id = sha256(f"{time.time_ns()}{os.getpid()}{len(index)}".encode())[:12]

    print(f"capturing {len(targets)} targets  run={run_id}  "
          f"anchor={anchor.get('block', 'unavailable')}", file=sys.stderr)

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        recs = list(ex.map(lambda t: capture_one(t, index, a.dry_run), targets))

    for r in recs:
        r["run"] = run_id
        r["anchor"] = anchor

    if not a.dry_run:
        # APPEND ONLY, one locked write per run. See append_atomically — Python's
        # text-mode append silently drops records under concurrency on Windows.
        payload = "".join(json.dumps(r, sort_keys=True) + "\n" for r in recs)
        append_atomically(INDEX, payload)

    changed = [r for r in recs if r.get("change") == "CHANGED"]
    first = [r for r in recs if r.get("change") == "first"]
    failed = [r for r in recs if not r.get("ok")]

    print(f"\n  first capture : {len(first)}")
    print(f"  unchanged     : {sum(1 for r in recs if r.get('change') == 'unchanged')}")
    print(f"  CHANGED       : {len(changed)}")
    print(f"  failed        : {len(failed)}")

    for r in changed:
        print(f"\n  CHANGED  {r['target']}")
        print(f"    {r['previous_captured_at']} -> {r['captured_at']}")
        print(f"    {r['previous_sha256'][:16]} -> {r['sha256'][:16]}  "
              f"({r['bytes_delta']:+d} bytes)")
        if r.get("why"):
            print(f"    watching because: {r['why']}")

    if failed:
        print("\n  failures (recorded, not hidden):")
        for r in failed:
            print(f"    {r['target']:<34} {r.get('error', '')[:80]}")

    if a.dry_run:
        print("\n  DRY RUN — nothing written")
    else:
        print(f"\n  appended {len(recs)} records to index.jsonl")

    # A run where everything failed is not a capture. Do not exit 0 on it.
    if failed and len(failed) == len(recs):
        print("\nERROR: every target failed — this is a network or environment "
              "problem, not a finding.", file=sys.stderr)
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
