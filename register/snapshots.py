#!/usr/bin/env python3
"""
snapshots.py — the Register's history, and the one thing nobody can copy.

Every measurement this project makes is reproducible: the vectors are published,
the RPCs are named, and a stranger can re-run any row. That is the point, and it
also means the current table is not defensible on its own — anyone could compute
it tomorrow.

What they cannot compute is what was true yesterday. A register cannot be
backfilled. If a token silently loses its identity registry, or a gate that was
enforcing goes decorative after an upgrade, the only way to know is to have been
watching before it happened. Today is the earliest possible start date and every
day not captured is lost permanently.

So each run stores the whole register, content-addressed, and appends one
immutable record to an index that is never rewritten.

DESIGN, following archive/ so the project has one integrity model:
  1. APPEND ONLY. A correction is a new record, never an edit.
  2. CONTENT-ADDRESSED. Bodies live under sha256(content), so a day where
     nothing moved costs nothing to store.
  3. MEASUREMENT DIGEST. The change detector hashes the measurements with the
     timestamp removed. Otherwise every run would look like a change, and
     "changed" would stop meaning anything.
  4. ANCHORED. Each snapshot records the head block of every chain measured, so
     a row can be placed against the state that was true when it was read.
  5. HONEST ABOUT ITS OWN AGE. With one snapshot there is no history, and the
     page says exactly that rather than implying a trend from a single point.

Usage:
    python register/snapshots.py take                 # capture register.json
    python register/snapshots.py list
    python register/snapshots.py diff <from> <to>     # dates, or 'latest'
    python register/snapshots.py verify               # re-hash every blob
"""

from __future__ import annotations
import argparse, datetime, hashlib, io, json, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "archive"))

from capture import append_atomically, sha256, utc_now   # noqa: E402

HISTORY = os.path.join(HERE, "history")
STORE = os.path.join(HISTORY, "store")
INDEX = os.path.join(HISTORY, "index.jsonl")
UA = "plumb-register/1.0 (+snapshot)"

# Fields that change on every run without any measurement changing. Hashing
# them would make every snapshot read as a change, which would make the word
# useless exactly when it matters.
VOLATILE = ("generated",)


def canonical(d: dict) -> bytes:
    """The measurements, with volatile fields removed, in a stable order."""
    stripped = {k: v for k, v in d.items() if k not in VOLATILE}
    return json.dumps(stripped, sort_keys=True, separators=(",", ":")).encode()


def read_index() -> list[dict]:
    if not os.path.exists(INDEX):
        return []
    out = []
    with io.open(INDEX, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    # A truncated final line is a torn write, not a reason to
                    # discard the history that precedes it.
                    sys.stderr.write("  warning: skipped an unparseable index line\n")
    return out


def blob_path(digest: str) -> str:
    return os.path.join(STORE, digest[:2], digest + ".json")


def load_blob(digest: str):
    p = blob_path(digest)
    if not os.path.exists(p):
        return None
    with io.open(p, "rb") as f:
        return f.read()


def head_block(rpc: str):
    body = json.dumps({"jsonrpc": "2.0", "id": 1,
                       "method": "eth_blockNumber", "params": []}).encode()
    req = urllib.request.Request(
        rpc, data=body, headers={"content-type": "application/json",
                                 "user-agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return int(json.loads(r.read().decode())["result"], 16)
    except Exception:
        return None


# ------------------------------------------------------------------------ take
def cmd_take(a) -> int:
    src = a.data
    if not os.path.exists(src):
        sys.stderr.write(f"ERROR: {src} not found — run ./run.sh register first.\n")
        return 2
    with io.open(src, "rb") as f:
        raw = f.read()
    d = json.loads(raw.decode("utf-8"))

    digest = sha256(canonical(d))          # what changed
    blob = sha256(raw)                     # what was stored
    index = read_index()
    prev = index[-1] if index else None

    if prev and prev["measurement_digest"] == digest:
        change = "unchanged"
    elif prev:
        change = "changed"
    else:
        change = "first"

    if a.only_if_changed and change == "unchanged":
        print(f"\n  nothing moved since {prev['captured_at']} — no record written")
        print("  (the index stays append-only; this simply declines to append)\n")
        return 0

    os.makedirs(os.path.dirname(blob_path(blob)), exist_ok=True)
    if not os.path.exists(blob_path(blob)):
        with io.open(blob_path(blob), "wb") as f:
            f.write(raw)

    anchor = {}
    for chain, net in (d.get("networks") or {}).items():
        if net.get("rpc"):
            b = head_block(net["rpc"])
            anchor[chain] = {"chain_id": net.get("chain_id"), "block": b,
                             "rpc": net["rpc"],
                             **({} if b is not None else {"error": "unreachable"})}

    now = utc_now()
    rec = {
        "captured_at": now,
        "date": now[:10],
        "measurement_digest": digest,
        "blob": blob,
        "bytes": len(raw),
        "change": change,
        "snapshot_of": d.get("generated"),
        "tokens": d.get("tokens"),
        "in_scope": d.get("in_scope"),
        "implementations": d.get("implementations"),
        "by_stage": d.get("by_stage"),
        "anchor": anchor,
        "suite": d.get("suite_version"),
    }
    append_atomically(INDEX, json.dumps(rec, sort_keys=True) + "\n")

    print(f"\n  SNAPSHOT {rec['date']} — {change}")
    print("  " + "-" * 62)
    print(f"    {rec['tokens']} tokens · {rec['in_scope']} permissioned · "
          f"{rec['implementations']} implementations")
    for chain, an in anchor.items():
        blk = an.get("block")
        print(f"    {chain:<8} block {blk if blk is not None else 'unreachable'}")
    print(f"    digest {digest[:16]} · blob {blob[:16]}")
    print(f"    {len(index) + 1} snapshot(s) in the index\n")
    if change == "first":
        print("    This is the first. There is no history to compare against yet,")
        print("    and the site will say so rather than imply a trend.\n")
    return 0


# ------------------------------------------------------------------------ diff
def _rows(d: dict) -> dict:
    """Keyed by (chain, address). The same A-Token address is deployed on five
    chains, so keying by address alone silently merged them and under-reported
    a 61-token expansion as 55 appearances."""
    return {(r.get("chain"), (r["token"] or "").lower()): r
            for r in d.get("rows", [])}


def diff_snapshots(a: dict, b: dict) -> dict:
    """What actually moved between two registers. Every field compared here is
    a claim the site makes, so a change in any of them is news."""
    ra, rb = _rows(a), _rows(b)
    appeared = sorted(set(rb) - set(ra))
    disappeared = sorted(set(ra) - set(rb))
    changed = []
    for t in sorted(set(ra) & set(rb)):
        x, y = ra[t], rb[t]
        deltas = []
        if x["stage"]["label"] != y["stage"]["label"]:
            deltas.append(("stage", x["stage"]["label"], y["stage"]["label"]))
        if x["gate"]["verdict"] != y["gate"]["verdict"]:
            deltas.append(("gate", x["gate"]["verdict"], y["gate"]["verdict"]))
        cx, cy = x["conformance"], y["conformance"]
        if (cx["passed"], cx["failed"]) != (cy["passed"], cy["failed"]):
            deltas.append(("conformance",
                           f'{cx["passed"]}/{cx["passed"] + cx["failed"]}',
                           f'{cy["passed"]}/{cy["passed"] + cy["failed"]}'))
        ix = (x.get("implementation") or {}).get("id")
        iy = (y.get("implementation") or {}).get("id")
        if ix != iy:
            # The most serious change on this page: the code behind an address
            # was replaced. Every earlier measurement described different code.
            deltas.append(("implementation", ix or "unknown", iy or "unknown"))
        if x.get("identity_registry") != y.get("identity_registry"):
            deltas.append(("identity registry",
                           x.get("identity_registry") or "none",
                           y.get("identity_registry") or "none"))
        if deltas:
            changed.append({"token": t[1], "chain": t[0],
                            "symbol": y.get("symbol"),
                            "network": y.get("network"),
                            "deltas": [{"field": f, "from": p, "to": q}
                                       for f, p, q in deltas]})
    return {
        "appeared": [{"token": t[1], "chain": t[0],
                      "symbol": rb[t].get("symbol"),
                      "network": rb[t].get("network")} for t in appeared],
        "disappeared": [{"token": t[1], "chain": t[0],
                         "symbol": ra[t].get("symbol"),
                         "network": ra[t].get("network")} for t in disappeared],
        "changed": changed,
        "totals": {
            "appeared": len(appeared), "disappeared": len(disappeared),
            "changed": len(changed),
            "tokens_before": len(ra), "tokens_after": len(rb),
        },
    }


def resolve(index, ref):
    if ref in ("latest", "last"):
        return index[-1] if index else None
    if ref in ("first", "oldest"):
        return index[0] if index else None
    if ref.lstrip("-").isdigit():                 # -1 = previous
        i = int(ref)
        try:
            return index[i]
        except IndexError:
            return None
    for r in reversed(index):                     # a date, latest that day
        if r["date"] == ref or r["captured_at"].startswith(ref):
            return r
    return None


def cmd_diff(a) -> int:
    index = read_index()
    if len(index) < 2:
        print(f"\n  {len(index)} snapshot(s). A diff needs two.")
        print("  This is not a defect: an archive cannot be backfilled, so the")
        print("  first comparison is only possible after a second capture.\n")
        return 0 if a.tolerate_single else 3
    ra, rb = resolve(index, a.a), resolve(index, a.b)
    if not ra or not rb:
        sys.stderr.write("ERROR: could not resolve both snapshots.\n")
        return 2
    da = json.loads(load_blob(ra["blob"]).decode("utf-8"))
    db = json.loads(load_blob(rb["blob"]).decode("utf-8"))
    out = diff_snapshots(da, db)
    out["from"], out["to"] = ra["captured_at"], rb["captured_at"]

    if a.json:
        print(json.dumps(out, indent=2))
        return 0
    t = out["totals"]
    print(f"\n  {ra['date']} → {rb['date']}")
    print("  " + "-" * 62)
    print(f"    {t['changed']:>4}  tokens changed")
    print(f"    {t['appeared']:>4}  appeared")
    print(f"    {t['disappeared']:>4}  disappeared")
    for c in out["changed"][:25]:
        for dl in c["deltas"]:
            print(f"      {c['symbol'] or c['token'][:10]:<14} {dl['field']:<18} "
                  f"{str(dl['from'])[:22]:<24} -> {dl['to']}")
    print()
    return 0


# ------------------------------------------------------------------------ misc
def cmd_list(a) -> int:
    index = read_index()
    if not index:
        print("\n  no snapshots yet\n")
        return 0
    print(f"\n  {len(index)} SNAPSHOT(S)")
    print("  " + "-" * 62)
    for r in index:
        stages = r.get("by_stage") or {}
        s0 = stages.get("Stage 0", 0)
        print(f"    {r['captured_at']}  {r['change']:<9} "
              f"{r['tokens']:>4} tokens  {r.get('implementations','?'):>3} impls  "
              f"{s0:>3} stage-0  {r['measurement_digest'][:12]}")
    span = (index[-1]["date"], index[0]["date"])
    print(f"\n    history spans {span[1]} → {span[0]}")
    if len(index) == 1:
        print("    one snapshot: no comparison is possible yet, and none is shown\n")
    else:
        print()
    return 0


def cmd_verify(a) -> int:
    """Re-hash every stored blob. An archive whose integrity is assumed rather
    than checked is a claim, not a record."""
    index = read_index()
    bad, missing = [], []
    for r in index:
        raw = load_blob(r["blob"])
        if raw is None:
            missing.append(r); continue
        if sha256(raw) != r["blob"]:
            bad.append(r); continue
        if sha256(canonical(json.loads(raw.decode("utf-8")))) != r["measurement_digest"]:
            bad.append(r)
    print(f"\n  ARCHIVE VERIFY — {len(index)} record(s)")
    print("  " + "-" * 62)
    print(f"    {len(index) - len(bad) - len(missing):>4}  intact")
    if missing:
        print(f"    {len(missing):>4}  blob missing from the store")
    if bad:
        print(f"    {len(bad):>4}  CONTENT DOES NOT MATCH ITS HASH")
    print()
    return 1 if (bad or missing) else 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="The Register's history.")
    sub = p.add_subparsers(dest="cmd")

    t = sub.add_parser("take", help="capture the current register")
    t.add_argument("--data", default=os.path.join(HERE, "register.json"))
    t.add_argument("--only-if-changed", action="store_true",
                   help="decline to append when nothing moved")
    t.set_defaults(fn=cmd_take)

    l = sub.add_parser("list", help="every snapshot taken")
    l.set_defaults(fn=cmd_list)

    d = sub.add_parser("diff", help="what changed between two snapshots")
    d.add_argument("a", nargs="?", default="-2")
    d.add_argument("b", nargs="?", default="latest")
    d.add_argument("--json", action="store_true")
    d.add_argument("--tolerate-single", action="store_true",
                   help="exit 0 when there is only one snapshot")
    d.set_defaults(fn=cmd_diff)

    v = sub.add_parser("verify", help="re-hash every stored snapshot")
    v.set_defaults(fn=cmd_verify)

    a = p.parse_args(argv)
    if not getattr(a, "fn", None):
        p.print_help()
        return 0
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
