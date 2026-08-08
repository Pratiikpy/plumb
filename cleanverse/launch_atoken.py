#!/usr/bin/env python3
"""
launch_atoken.py — issue a real Cleanverse A-Token, and prove it landed.

This is the CVA half of the Track 1 requirement, done rather than described. For
most of this project's life we believed it was impossible: we had published that
the A-Token write path was "closed by a role we were not granted". That was false.
21 cooperate endpoints require an AES-encrypted body (see crypto.py) and we had
been posting plain JSON, so their refusals described our request and not our
rights. Retracted in research/14-sandbox-access/.

The compliance rule is not incidental. `min_tier` is set to a real floor, which is
the requirement Cleanverse's own deployed gate does not make — the gap this whole
project exists to measure. So the token we issue enforces the substance check we
argue for, and it is graded in our own Register under the same vectors as everyone
else's.

WHAT IS DELIBERATE HERE
  * The admin wallet is generated locally and lives only in .secrets/. The
    deployer key used elsewhere in this repo was exposed in a working transcript,
    and an exposed key must never hold a permanent admin role.
  * The payload is validated against the documented field list BEFORE anything is
    sent, because a rejected application still leaves a record.
  * --dry-run prints exactly what would go on the wire, decrypted, so the request
    can be reviewed before it exists.
  * Submission returns only a requestId. Success is `applyStatus == ISSUED`, so
    this polls rather than assuming, and reports the terminal state it actually
    saw.

Usage:
    python cleanverse/launch_atoken.py --dry-run
    python cleanverse/launch_atoken.py --submit
    python cleanverse/launch_atoken.py --status <requestId>
    python cleanverse/launch_atoken.py --list [--limit 10]
"""

from __future__ import annotations
import argparse, io, json, os, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from client import Cleanverse, load_credentials          # noqa: E402
import crypto                                            # noqa: E402

ADMIN_ENV = os.path.join(ROOT, ".secrets", "atoken-admin.env")
RECEIPT = os.path.join(HERE, "atoken-launch.json")

CHAIN = "monad"
TOKEN_NAME = "Plumb Verified Receivable"
# A FAILED launch still reserves its symbol: resubmitting PVRCV after an
# ISSUE_FAILED returned code 12002, "Duplicate issue request: the same token symbol
# already exists." So the symbol is a CLI argument — a retry must not require
# editing source, and the burnt symbols are recorded here rather than rediscovered.
BURNT_SYMBOLS = ("PVRCV",)          # ISSUE_FAILED, symbol now unusable
TOKEN_SYMBOL = "PVREC"
DECIMALS = 6
ICON = "https://plumb.vercel.app/icon-512.png"

# The floor Cleanverse's own gate does not enforce. A credential must be tier 10
# or above to hold this asset, so "holds an A-Pass" is not sufficient — which is
# the exact distinction the Register records as unmeasured across the ecosystem.
RULE = {
    "allowed_group": "",
    "allowed_sub_group": "",
    "min_tier": 10,
    "min_sub_tier": 0,
}

REQUIRED = ("chain", "token_name", "token_symbol", "decimals",
            "admin_address", "rule", "icon")


def admin_address() -> str:
    """Read the admin address only. The key stays on disk and out of this process
    — nothing here signs anything, so loading it would be a needless exposure."""
    if not os.path.exists(ADMIN_ENV):
        raise SystemExit(
            f"  {ADMIN_ENV} not found.\n"
            "  Generate an admin wallet first; do not reuse the repo deployer key,\n"
            "  which was exposed in a transcript and must not hold an admin role.")
    with io.open(ADMIN_ENV, encoding="utf-8") as f:
        m = re.search(r"^ATOKEN_ADMIN_ADDRESS\s*=\s*(0x[a-fA-F0-9]{40})\s*$",
                      f.read(), re.M)
    if not m:
        raise SystemExit(f"  no ATOKEN_ADMIN_ADDRESS in {ADMIN_ENV}")
    return m.group(1)


def payload(symbol: str = None, min_tier: int = None, chain: str = None) -> dict:
    rule = dict(RULE)
    if min_tier is not None:
        rule["min_tier"] = min_tier
    return {"chain": chain or CHAIN, "token_name": TOKEN_NAME,
            "token_symbol": symbol or TOKEN_SYMBOL, "decimals": DECIMALS,
            "admin_address": admin_address(), "rule": rule, "icon": ICON}


def validate(p: dict) -> list:
    """Every documented constraint, checked before submission.

    A rejected application is still an application: it lands in
    list_my_atokens as ISSUE_FAILED, and 13 of the 241 records there are exactly
    that. Validating first is the difference between a considered request and a
    guess with a permanent receipt.
    """
    bad = []
    if str(p.get("token_symbol", "")).upper() in {s.upper() for s in BURNT_SYMBOLS}:
        bad.append(f"token_symbol {p['token_symbol']} was burnt by an earlier "
                   "ISSUE_FAILED and will be rejected as a duplicate")
    for k in REQUIRED:
        if p.get(k) in (None, ""):
            bad.append(f"{k} is required and is empty")
    if not re.fullmatch(r"0x[a-fA-F0-9]{40}", str(p.get("admin_address", ""))):
        bad.append("admin_address is not a 20-byte hex address")
    if not isinstance(p.get("decimals"), int) or not 0 <= p["decimals"] <= 18:
        bad.append("decimals must be an integer in 0..18")
    if not str(p.get("icon", "")).startswith("https://"):
        bad.append("icon must be an https URL")
    r = p.get("rule") or {}
    for f in ("min_tier", "min_sub_tier"):
        v = r.get(f)
        if not isinstance(v, int) or not 0 <= v <= 99:
            bad.append(f"rule.{f} must be an integer in 0..99")
    for f in ("allowed_group", "allowed_sub_group"):
        v = r.get(f)
        if v is None or not isinstance(v, str):
            bad.append(f"rule.{f} must be a string (empty = no restriction)")
        elif v and not 1 <= len(v) <= 2:
            bad.append(f"rule.{f} must be 1-2 characters when set")
    if len(str(p.get("token_symbol", ""))) > 12:
        bad.append("token_symbol looks too long")
    return bad


def reachable(url: str) -> tuple:
    """The icon URL becomes part of a permanent record, so it is fetched rather
    than trusted. A token whose icon 404s is a sloppy artifact forever."""
    import urllib.request, urllib.error
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "plumb/1.0"})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.headers.get("content-type"), len(r.read())
    except Exception as e:                                  # noqa: BLE001
        return None, f"{type(e).__name__}: {e}", 0


# ------------------------------------------------------------------- commands
def cmd_dry_run(cv, a) -> int:
    p = payload(getattr(a, 'symbol', None), getattr(a, 'min_tier', None),
                getattr(a, 'chain', None))
    print("\n  LAUNCH A-TOKEN — DRY RUN, nothing is sent")
    print("  " + "-" * 64)
    print(json.dumps(p, indent=2))
    st, ctype, n = reachable(p["icon"])
    print(f"\n    icon {p['icon']}")
    print(f"      -> {st} {ctype} {n} bytes")
    problems = validate(p)
    if st != 200:
        problems.append("the icon URL does not serve 200")
    blob = crypto.envelope(p, cv.api_key)
    print(f"\n    encrypted envelope: {len(blob['data'])} base64 chars")
    print(f"    round-trips back to the same payload: "
          f"{crypto.decrypt(blob['data'], cv.api_key) == p}")
    print(f"\n  {len(problems)} problem(s)")
    for b in problems:
        print(f"    - {b}")
    if not problems:
        print("    none — this payload is submittable\n")
    return 1 if problems else 0


def cmd_submit(cv, a) -> int:
    p = payload(getattr(a, 'symbol', None), getattr(a, 'min_tier', None),
                getattr(a, 'chain', None))
    problems = validate(p)
    st, _, _ = reachable(p["icon"])
    if st != 200:
        problems.append(f"the icon URL returned {st}, not 200")
    if problems:
        sys.stderr.write("  REFUSING to submit:\n")
        for b in problems:
            sys.stderr.write(f"    - {b}\n")
        return 1

    print("\n  SUBMITTING /atoken/launch")
    print("  " + "-" * 64)
    for k in ("chain", "token_name", "token_symbol", "decimals", "admin_address"):
        print(f"    {k:<16} {p[k]}")
    print(f"    rule             min_tier={p['rule']['min_tier']} "
          f"min_sub_tier={p['rule']['min_sub_tier']}")

    ok, resp = cv.coop_auto("/atoken/launch", p)
    print(f"\n    ok={ok}")
    print("    " + json.dumps(resp, ensure_ascii=False)[:600])
    d = (resp or {}).get("data") or {}
    rid = d.get("requestId") or d.get("request_id")
    record = {"submitted_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
              "request": p, "response": resp, "requestId": rid}
    with io.open(RECEIPT, "w", encoding="utf-8") as f:
        json.dump(record, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"\n    receipt -> {os.path.relpath(RECEIPT, ROOT)}")
    if not ok or not rid:
        print("\n    No requestId. The application was NOT accepted; nothing to poll.\n")
        return 1
    print(f"    requestId {rid}\n")
    return cmd_status(cv, argparse.Namespace(request_id=rid, wait=a.wait))


def _find(cv, rid):
    """list_my_atokens is the authoritative view of an application's state."""
    page = 1
    while page <= 20:
        ok, resp = cv.coop_auto("/atoken/list_my_atokens",
                                {"page": page, "pageSize": 100})
        d = (resp or {}).get("data") or {}
        items = d.get("items") or []
        for it in items:
            if it.get("requestId") == rid:
                return it
        if not items or page * 100 >= (d.get("total") or 0):
            return None
        page += 1
    return None


def cmd_status(cv, a) -> int:
    rid = a.request_id
    deadline = time.time() + max(0, a.wait)
    seen = None
    while True:
        it = _find(cv, rid)
        if it and it.get("applyStatus") != seen:
            seen = it["applyStatus"]
            print(f"    {time.strftime('%H:%M:%S')}  {seen}"
                  + (f"  {it.get('atokenAddress')}" if it.get("atokenAddress") else ""))
        if it and seen in ("ISSUED", "ISSUE_FAILED", "REJECTED"):
            break
        if time.time() >= deadline:
            print(f"    still {seen or 'not listed'} after {a.wait}s — not a failure,"
                  " just not terminal yet")
            return 2
        time.sleep(6)

    print("\n  TERMINAL STATE")
    print("  " + "-" * 64)
    for k in ("requestId", "flowType", "applyStatus", "chain", "tokenSymbol",
              "tokenName", "atokenAddress", "txHash", "issuedAt"):
        if it.get(k):
            print(f"    {k:<15} {it[k]}")
    if os.path.exists(RECEIPT):
        with io.open(RECEIPT, encoding="utf-8") as f:
            rec = json.load(f)
        rec["terminal"] = it
        with io.open(RECEIPT, "w", encoding="utf-8") as f:
            json.dump(rec, f, indent=2, ensure_ascii=False)
            f.write("\n")
    print()
    return 0 if it.get("applyStatus") == "ISSUED" else 1


def cmd_list(cv, a) -> int:
    ok, resp = cv.coop_auto("/atoken/list_my_atokens",
                            {"page": 1, "pageSize": a.limit})
    d = (resp or {}).get("data") or {}
    print(f"\n  {d.get('total')} A-Token applications visible to this api-id")
    print("  " + "-" * 74)
    for it in (d.get("items") or [])[:a.limit]:
        print(f"    {it.get('createTime')}  {str(it.get('tokenSymbol'))[:10]:<10} "
              f"{str(it.get('flowType'))[:15]:<15} {str(it.get('applyStatus')):<13} "
              f"{it.get('atokenAddress') or ''}")
    print()
    return 0 if ok else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Issue a Cleanverse A-Token.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--submit", action="store_true")
    g.add_argument("--status", dest="request_id")
    g.add_argument("--list", action="store_true")
    ap.add_argument("--wait", type=int, default=300,
                    help="seconds to poll for a terminal state")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--symbol", help="override the token symbol; a failed launch "
                                     "burns its symbol permanently")
    ap.add_argument("--min-tier", type=int, default=None,
                    help="override rule.min_tier for this submission")
    ap.add_argument("--chain", default=None,
                    help="override the chain (monad, base, ...)")
    a = ap.parse_args(argv)

    cv = Cleanverse()
    if a.dry_run:
        return cmd_dry_run(cv, a)
    if a.submit:
        return cmd_submit(cv, a)
    if a.request_id:
        return cmd_status(cv, a)
    return cmd_list(cv, a)


if __name__ == "__main__":
    sys.exit(main())
