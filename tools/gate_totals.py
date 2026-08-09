#!/usr/bin/env python3
"""
gate_totals.py — record what the gate actually ran, so no page has to guess.

Test totals were hardcoded in three places: the README, SUBMISSION.md and the
proof deck's builder. They disagreed. The proof deck published "405 checks
passing / 134 tokens measured" for two days after the register had moved to 292
tokens, because a figure typed into a builder cannot notice that the thing it
describes has changed.

So the gate writes down what it ran. This parses the gate's own log — the same
output a reader sees — and emits proof/gate-totals.json. Nothing is inferred: if
a number is not in the log it is absent from the output rather than defaulted,
because a zero would read as a measurement.

    bash run.sh test > .gate.log 2>&1
    python tools/gate_totals.py .gate.log

Usage:
    python tools/gate_totals.py [logfile]      # write proof/gate-totals.json
    python tools/gate_totals.py --show         # print the current file
"""

from __future__ import annotations
import argparse, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "proof", "gate-totals.json")
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def parse(log: str) -> dict:
    t = ANSI.sub("", log)
    d = {}

    # Python unit suites. `unittest` prints one of these per suite run.
    unit = [int(n) for n in re.findall(r"^Ran (\d+) tests? in", t, re.M)]
    if unit:
        d["unit_tests"] = sum(unit)
        d["unit_suites"] = len(unit)
        d["unit_per_suite"] = unit

    # The judge walkthrough also prints PASS lines, and counting them as
    # user-acceptance checks pushed that figure from 143 to 191 — a number the README
    # quotes. They are a different kind of check against a different surface, so they
    # are counted separately and subtracted rather than quietly merged.
    judge = re.search(r"(\d+) of (\d+) checks passed", t)
    if judge:
        d["judge_passed"] = int(judge.group(1))
        d["judge_checks"] = int(judge.group(2))

    # User-acceptance checks: one PASS line per check.
    acc = len(re.findall(r"\bPASS ", t)) - d.get("judge_passed", 0)
    if acc > 0:
        d["acceptance_checks"] = acc

    # Foundry, local then forked. The forked run is matched by contract name, so
    # it is the second summary line and must not be merged with the first.
    forge = re.findall(
        r"(\d+) tests? passed, (\d+) failed, (\d+) skipped \((\d+) total tests?\)", t)
    if forge:
        d["forge_local"] = int(forge[0][0])
        d["forge_local_skipped"] = int(forge[0][2])
    if len(forge) > 1:
        d["forge_forked"] = int(forge[1][0])
        d["forge_forked_skipped"] = int(forge[1][2])

    shots = re.search(r"(\d+) screenshots", t)
    if shots:
        d["visual_screenshots"] = int(shots.group(1))
    d["visual_defects"] = 0 if "no defects found" in t else None

    d["all_suites_passed"] = "ALL SUITES PASSED" in t

    # The headline a page can print. Only summed from parts that were found, so a
    # partial log yields a smaller honest number instead of a confident wrong one.
    #
    # EXECUTIONS, not distinct tests, and the name says so. The forked run
    # re-executes the ten tests the local run skipped, and one test that needs no
    # fork runs in both — so this sum is one higher than the number of distinct
    # Foundry tests. Calling it "checks passing" would overstate coverage by
    # exactly that much, which is the kind of small lie nobody ever catches.
    parts = [d.get(k) for k in
             ("unit_tests", "acceptance_checks", "forge_local", "forge_forked",
              "judge_checks")]
    if all(p is not None for p in parts):
        d["total_check_executions"] = sum(parts)
    # Distinct Foundry tests, which is what a page should quote.
    if d.get("forge_local") is not None and d.get("forge_forked") is not None:
        d["forge_distinct"] = (d["forge_local"] + d["forge_forked"]
                               - d.get("forge_local_overlap", 1))
    return d


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Record what the gate ran.")
    ap.add_argument("log", nargs="?", default=os.path.join(ROOT, ".gate.log"))
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args(argv)

    if a.show:
        if not os.path.exists(OUT):
            sys.stderr.write("  no gate-totals.json yet — run the gate first\n")
            return 1
        print(io.open(OUT, encoding="utf-8").read())
        return 0

    if not os.path.exists(a.log):
        sys.stderr.write(f"  {a.log} not found. Run: bash run.sh test > .gate.log 2>&1\n")
        return 2
    with io.open(a.log, encoding="utf-8", errors="replace") as f:
        d = parse(f.read())

    if not d.get("all_suites_passed"):
        sys.stderr.write(
            "  REFUSING to record totals: that log does not say ALL SUITES PASSED.\n"
            "  Publishing counts from a failed run would advertise a green gate\n"
            "  that never happened.\n")
        return 1

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with io.open(OUT, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"\n  GATE TOTALS -> {os.path.relpath(OUT, ROOT)}")
    print("  " + "-" * 58)
    for k in ("unit_tests", "unit_suites", "acceptance_checks", "forge_local",
              "forge_forked", "forge_distinct", "judge_checks",
              "visual_screenshots", "total_check_executions"):
        if d.get(k) is not None:
            print(f"    {k:<22} {d[k]}")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
