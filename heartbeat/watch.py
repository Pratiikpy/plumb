#!/usr/bin/env python3
"""
watch.py — the dead-man indexer. The alarm is the SILENCE.

Every monitoring tool in this category watches for a bad event. The failures that
actually happened did not announce themselves with an event: RealT's ledger kept
working while the houses sat vacant, and Lofty holders reported missing K-1s and
no distributions long before anything on-chain looked wrong.

So this watches for the thing that should have happened and did not. A missed
distribution, a NAV that stopped refreshing, an attestation nobody renewed. It
needs no holdings and no permission, which is why it reaches the gated
private-credit assets a real-money sentinel can never enter.

------------------------------------------------------------------------------
THREE RULES, ENFORCED IN CODE:

 1. NO ALARM WITHOUT A BASELINE. With fewer than --min-beats observations there is
    no established cadence, and the honest output is NO_BASELINE — never "missed".
    An alarm from one data point is a guess with a siren attached.

 2. NO ALARM WHILE WE WERE NOT WATCHING. If this tool was not running, silence
    proves nothing. Every observation records when it was taken, and a gap in OUR
    coverage is reported as our gap, not the asset's.

 3. ABSENCE IS NOT A VERDICT ABOUT A PARTY. The output is "no distribution
    observed in 34 days, against an established cadence of 7". It is never "the
    issuer has defaulted". Publishing a legal conclusion about a named party is a
    liability with no undo, and the reader draws it, not us.

State is append-only JSONL, like the claim archive. A history you can rewrite is
not evidence, and the whole value here accrues from days that already passed.

Usage:
    python watch.py --chain monad --observe          # take one observation now
    python watch.py --report                         # what has gone quiet?
    python watch.py --report --json
    python watch.py --observe --state ./beats.jsonl

Exit codes:
    0  completed
    2  bad arguments
    4  RPC unusable
    8  --alarm-on-silence was given and at least one asset is overdue
"""

from __future__ import annotations
import argparse, io, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "probe"))

from scan import Rpc, SEL, preflight, enc_addr, DEFAULT_RPC  # noqa: E402

UNIVERSE = os.path.join(ROOT, "probe", "results", "tokens.tsv")
DEFAULT_STATE = os.path.join(HERE, "beats.jsonl")

# What counts as a pulse. Each is a cheap, permissionless read whose CHANGE means
# the asset is still being administered by someone.
SIGNALS = {
    "totalSupply": {
        "selector": SEL["totalSupply"],
        "means": "issuance or redemption activity — someone is still minting or burning",
    },
}


def load_universe(chain: str, limit: int | None) -> list[dict]:
    rows = []
    with io.open(UNIVERSE, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("\t")
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 4:
                continue
            rec = dict(zip(header, parts))
            if rec.get("chain") != chain:
                continue
            if not (rec.get("address", "").startswith("0x") and len(rec["address"]) == 42):
                continue
            rows.append(rec)
    return rows[:limit] if limit else rows


# ---------------------------------------------------------------- state
def append_beat(path: str, rec: dict) -> None:
    """Append one observation. Binary mode with an explicit flush+fsync, because
    Python's text-mode append is NOT atomic on Windows — that exact bug silently
    lost records in the claim archive, and a lost observation here would
    manufacture a false silence."""
    line = (json.dumps(rec, sort_keys=True) + "\n").encode("utf-8")
    with io.open(path, "ab") as f:
        f.write(line)
        f.flush()
        os.fsync(f.fileno())


def read_beats(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    out = []
    with io.open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except ValueError:
                # A corrupt line is reported, never skipped silently — a parser that
                # quietly drops records turns a damaged history into a clean-looking one.
                out.append({"_corrupt": True, "_line": n})
    return out


# ---------------------------------------------------------------- observing
def observe_one(rpc_url: str, rec: dict, now: int, block: int) -> dict:
    rpc = Rpc(rpc_url)
    obs = {"ts": now, "block": block, "chain": rec["chain"],
           "token": rec["address"].lower(), "symbol": rec.get("symbol", ""),
           "signals": {}}
    for name, sig in SIGNALS.items():
        r = rpc.eth_call(rec["address"], sig["selector"])
        if "result" in r and r["result"] not in ("0x", "", None):
            try:
                obs["signals"][name] = int(r["result"], 16)
            except ValueError:
                obs["signals"][name] = None
        else:
            obs["signals"][name] = None
    return obs


# ---------------------------------------------------------------- analysis
def analyse(beats: list[dict], min_beats: int, now: int) -> dict:
    corrupt = [b for b in beats if b.get("_corrupt")]
    beats = [b for b in beats if not b.get("_corrupt")]

    by_token: dict[str, list[dict]] = {}
    for b in beats:
        by_token.setdefault(b["token"], []).append(b)
    for v in by_token.values():
        v.sort(key=lambda x: x["ts"])

    assets = []
    for token, obs in sorted(by_token.items()):
        symbol = obs[-1].get("symbol", "")
        # A "pulse" is an observation where a watched value CHANGED from the one
        # before it. Observations themselves are just us looking; only a change is
        # the asset doing something.
        pulses = []
        for prev, cur in zip(obs, obs[1:]):
            for name in SIGNALS:
                a, b2 = prev["signals"].get(name), cur["signals"].get(name)
                if a is not None and b2 is not None and a != b2:
                    pulses.append({"ts": cur["ts"], "signal": name,
                                   "from": a, "to": b2})
                    break

        entry = {
            "token": token, "symbol": symbol,
            "observations": len(obs),
            "watched_since": obs[0]["ts"],
            "last_observed": obs[-1]["ts"],
            "pulses": len(pulses),
            "last_pulse": pulses[-1]["ts"] if pulses else None,
        }

        # RULE 1 — no cadence, no alarm.
        if len(pulses) < min_beats:
            entry["state"] = "NO_BASELINE"
            entry["detail"] = (
                f"{len(pulses)} pulse(s) observed; {min_beats} are required before a "
                "cadence exists. Silence here is unmeasured, not overdue."
            )
            assets.append(entry)
            continue

        gaps = [b["ts"] - a["ts"] for a, b in zip(pulses, pulses[1:])]
        cadence = sorted(gaps)[len(gaps) // 2]  # median resists one long outage
        since = now - pulses[-1]["ts"]
        entry["cadence_seconds"] = cadence
        entry["silent_seconds"] = since

        # RULE 2 — if we stopped watching, our gap is not their silence.
        watch_gap = now - obs[-1]["ts"]
        if watch_gap > cadence:
            entry["state"] = "COVERAGE_GAP"
            entry["detail"] = (
                f"We last observed this asset {watch_gap}s ago, longer than its "
                f"{cadence}s cadence. The silence may be ours. Not an alarm."
            )
        elif cadence > 0 and since > cadence * 2:
            entry["state"] = "OVERDUE"
            # RULE 3 — a measurement, never a verdict about the issuer.
            entry["detail"] = (
                f"No pulse in {since}s against an established cadence of {cadence}s "
                f"({since / cadence:.1f}x). This states what was not observed; it "
                "makes no claim about why."
            )
        else:
            entry["state"] = "BEATING"
            entry["detail"] = f"last pulse {since}s ago, cadence {cadence}s"
        assets.append(entry)

    tally: dict[str, int] = {}
    for a in assets:
        tally[a["state"]] = tally.get(a["state"], 0) + 1

    return {
        "assets": assets,
        "tally": tally,
        "total_observations": len(beats),
        "corrupt_records": len(corrupt),
        "overdue": [a for a in assets if a["state"] == "OVERDUE"],
        "note": (
            "A dead-man indexer is longitudinal by construction: it is worth exactly "
            "as much as the number of days it has been running. One observation "
            "establishes nothing, and the tool says NO_BASELINE rather than "
            "pretending otherwise."
        ),
    }


# ---------------------------------------------------------------- cli
def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Dead-man indexer: alarm on the absence of an expected signal.")
    p.add_argument("--chain", default="monad")
    p.add_argument("--rpc")
    p.add_argument("--observe", action="store_true", help="take one observation now")
    p.add_argument("--report", action="store_true", help="analyse recorded history")
    p.add_argument("--state", default=DEFAULT_STATE)
    p.add_argument("--limit", type=int)
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--min-beats", type=int, default=3,
                   help="pulses required before a cadence is considered established")
    p.add_argument("--alarm-on-silence", action="store_true",
                   help="exit 8 if any asset is OVERDUE")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if not a.observe and not a.report:
        sys.stderr.write("ERROR: give --observe, --report, or both.\n")
        return 2
    if a.min_beats < 2:
        sys.stderr.write("ERROR: --min-beats must be at least 2; a cadence needs two "
                         "pulses to have an interval at all.\n")
        return 2
    if a.limit is not None and a.limit < 1:
        sys.stderr.write("ERROR: --limit must be at least 1\n")
        return 2

    now = int(time.time())

    if a.observe:
        rpc_url = a.rpc or DEFAULT_RPC.get(a.chain)
        if not rpc_url:
            sys.stderr.write(f"ERROR: no RPC known for '{a.chain}'. Pass --rpc.\n")
            return 2
        rpc = Rpc(rpc_url)
        pf = preflight(rpc)
        if pf["state"] != "HEALTHY":
            sys.stderr.write(
                f"ERROR: RPC is {pf['state']} ({pf.get('detail','')}).\n"
                "Recording an observation now would write a false silence into an "
                "append-only history that cannot be corrected. Refusing.\n")
            return 4
        hb = rpc.call("eth_blockNumber", [])
        block = int(hb["result"], 16) if "result" in hb else 0

        try:
            universe = load_universe(a.chain, a.limit)
        except OSError as e:
            sys.stderr.write(f"ERROR: could not read the token universe: {e}\n")
            return 2
        if not universe:
            sys.stderr.write(f"ERROR: no tokens for chain '{a.chain}'.\n")
            return 2

        with ThreadPoolExecutor(max_workers=a.workers) as ex:
            obs = list(ex.map(lambda r: observe_one(rpc_url, r, now, block), universe))
        for o in obs:
            append_beat(a.state, o)
        reachable = sum(1 for o in obs if any(v is not None for v in o["signals"].values()))
        sys.stdout.write(
            f"  recorded {len(obs)} observations at block {block:,} "
            f"({reachable} answered, {len(obs) - reachable} did not)\n")

    if a.report:
        beats = read_beats(a.state)
        if not beats:
            sys.stderr.write(
                f"ERROR: no observations in {a.state}. There is nothing to report on "
                "yet — run --observe first, then again later. This tool measures "
                "elapsed time, so it cannot produce a finding from a single moment.\n")
            return 2
        rep = analyse(beats, a.min_beats, now)
        rep["state_file"] = a.state

        if a.json:
            print(json.dumps(rep, indent=2))
        else:
            print()
            print("  DEAD-MAN INDEXER")
            print("  " + "-" * 66)
            print(f"  observations   {rep['total_observations']}")
            if rep["corrupt_records"]:
                print(f"  CORRUPT        {rep['corrupt_records']} unparseable record(s) "
                      "— reported, not skipped")
            print(f"  assets         {len(rep['assets'])}")
            print()
            for st in ("OVERDUE", "COVERAGE_GAP", "BEATING", "NO_BASELINE"):
                rows = [x for x in rep["assets"] if x["state"] == st]
                if not rows:
                    continue
                print(f"  {st}  ({len(rows)})")
                for x in rows[:15]:
                    print(f"    {x['symbol'][:14]:<15} {x['token']}  {x['detail']}")
                if len(rows) > 15:
                    print(f"    … and {len(rows) - 15} more")
                print()
            print(f"  {rep['note']}")
            print()

        if a.alarm_on_silence and rep["overdue"]:
            sys.stderr.write(f"ALARM: {len(rep['overdue'])} asset(s) OVERDUE.\n")
            return 8

    return 0


if __name__ == "__main__":
    sys.exit(main())
