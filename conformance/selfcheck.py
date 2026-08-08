#!/usr/bin/env python3
"""
selfcheck.py — does each conformance vector actually WORK?

A test that cannot fail is not a test. Certora built Gambit for exactly this
reason: *"Live mutants -- those that pass all tests -- are indications of
potential shortcomings in the test suite."* The same logic applies to a
conformance suite, and nobody had applied it to ours.

So before The Register grades 134 tokens, every vector is graded first, on its
own observed track record across the whole population:

    PROVEN        it has PASSED and it has FAILED on live data.
                  Load-bearing: it discriminates, and we have watched it do so.

    ONE-SIDED     it has only ever returned one answer on live data.
                  Either universally satisfied, or unable to fail. NOT
                  DISTINGUISHED, and said so, because the two look identical
                  from the outside.

    UNEXERCISED   it has never produced any verdict at all -- every run was
                  NOT_OBSERVABLE or NOT_APPLICABLE. A candidate tautology. It
                  may be tested against a mock, but it has never run for real.

------------------------------------------------------------------------------
WHY THIS GATES THE REGISTER:

You cannot publish a table grading other people's tokens using vectors that have
never been shown able to fail. One person checking destroys the whole thing. So
The Register renders each vector's own grade beside its results, and
`--require-proven` exits 11 if a vector marked MUST is UNEXERCISED.

This is the same defect class we already caught in our own TransferDesk: a
control that could not fail, wearing the appearance of one that could.

Usage:
    python selfcheck.py                       # read saved sweep results
    python selfcheck.py --json --out sc.json
    python selfcheck.py --require-proven      # exit 11 on an unexercised MUST

Exit codes:
    0   completed
    2   bad arguments, or no sweep results to read
    11  --require-proven and at least one MUST vector is UNEXERCISED
"""

from __future__ import annotations
import argparse, io, json, os, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))

# The four statuses a vector run can produce. Only the first two are verdicts;
# the other two mean "we did not get to find out", which is the whole point.
VERDICTS = ("PASS", "FAIL")
NON_VERDICTS = ("NOT_OBSERVABLE", "NOT_APPLICABLE")


def load_vectors(path: str | None = None) -> dict:
    p = path or os.path.join(HERE, "vectors.json")
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)


def load_sweeps(paths: list[str] | None = None) -> list[dict]:
    """Read every saved sweep. Each carries per-token results we can tally."""
    files = paths or sorted(glob.glob(os.path.join(HERE, "results-*.json")))
    out = []
    for f in files:
        try:
            with io.open(f, encoding="utf-8") as fh:
                d = json.load(fh)
            d["_file"] = os.path.basename(f)
            out.append(d)
        except (OSError, ValueError) as e:
            sys.stderr.write(f"WARNING: could not read {f}: {e}\n")
    return out


def tally(vectors: dict, sweeps: list[dict]) -> dict:
    """Count, per vector, how many verdicts of each kind it produced on live data.

    A sweep stores the full per-token result list, so a vector's status on each
    token is recoverable. Older sweeps stored only the `failed` id list; those
    still yield FAIL counts, and the absence of a PASS count is itself reported
    rather than assumed to be zero.
    """
    ids = [v["id"] for v in vectors["vectors"]]
    counts = {i: {"PASS": 0, "FAIL": 0, "NOT_OBSERVABLE": 0,
                  "NOT_APPLICABLE": 0, "UNKNOWN": 0} for i in ids}
    tokens = 0
    detailed = 0     # tokens whose full per-vector status we could read
    coarse = 0       # tokens where only the failed-id list was available

    for d in sweeps:
        for r in d.get("results", []):
            if r.get("category") != "atoken":
                continue          # scope rule: only tokens that claimed the standard
            tokens += 1
            per = r.get("vectors") or r.get("results")
            if isinstance(per, list) and per and isinstance(per[0], dict):
                detailed += 1
                for row in per:
                    vid, st = row.get("id"), row.get("status")
                    if vid in counts:
                        counts[vid][st if st in counts[vid] else "UNKNOWN"] += 1
            else:
                coarse += 1
                for vid in r.get("failed", []):
                    if vid in counts:
                        counts[vid]["FAIL"] += 1

    return {"counts": counts, "tokens": tokens,
            "tokens_detailed": detailed, "tokens_coarse": coarse}


def grade(vectors: dict, t: dict) -> dict:
    """Assign each vector its own falsifiability grade."""
    by_id = {v["id"]: v for v in vectors["vectors"]}
    rows = []
    for vid, c in t["counts"].items():
        v = by_id[vid]
        passed, failed = c["PASS"], c["FAIL"]
        verdicts = passed + failed

        if passed and failed:
            g = "PROVEN"
            why = (f"returned PASS {passed}x and FAIL {failed}x on live data - "
                   "it discriminates, and we have watched it do so")
        elif verdicts == 0:
            g = "UNEXERCISED"
            why = ("never produced a verdict on live data; every run was "
                   "not observable or not applicable. Candidate tautology - it "
                   "may pass against a mock and still be unable to fail for real")
        elif failed and not passed:
            g = "ONE-SIDED"
            why = (f"only ever FAILED ({failed}x). Either universally violated, "
                   "or unable to pass. Not distinguished")
        else:
            g = "ONE-SIDED"
            why = (f"only ever PASSED ({passed}x). Either universally satisfied, "
                   "or unable to fail. Not distinguished")

        rows.append({
            "id": vid, "class": v["class"], "level": v["level"],
            "title": v["title"], "grade": g, "why": why,
            "pass": passed, "fail": failed,
            "not_observable": c["NOT_OBSERVABLE"],
            "not_applicable": c["NOT_APPLICABLE"],
        })

    order = {"PROVEN": 0, "ONE-SIDED": 1, "UNEXERCISED": 2}
    rows.sort(key=lambda r: (order[r["grade"]], r["id"]))

    tot = collections_counter(r["grade"] for r in rows)
    unexercised_must = [r for r in rows
                        if r["grade"] == "UNEXERCISED" and r["level"] == "MUST"]

    return {
        "suite": vectors["suite"], "suite_version": vectors["version"],
        "tokens_observed": t["tokens"],
        "tokens_with_full_detail": t["tokens_detailed"],
        "tokens_with_failed_list_only": t["tokens_coarse"],
        "coverage_note": (
            "Vectors are graded only on runs where the full per-vector status was "
            "recorded. Sweeps that stored just the failed-id list contribute FAIL "
            "counts and no PASS counts, which can understate a vector - reported "
            "rather than silently corrected."
        ) if t["tokens_coarse"] else "Every sweep carried full per-vector detail.",
        "vectors": rows,
        "tally": tot,
        "unexercised_must": [r["id"] for r in unexercised_must],
        "verdict": _verdict(tot, unexercised_must, rows),
    }


def collections_counter(it):
    d = {}
    for x in it:
        d[x] = d.get(x, 0) + 1
    return d


def _verdict(tot, unexercised_must, rows):
    proven = tot.get("PROVEN", 0)
    total = len(rows)
    if unexercised_must:
        return (f"{len(unexercised_must)} MUST-level vector(s) have NEVER produced a "
                f"verdict on live data. The suite grades tokens using checks it has "
                f"not itself been shown able to fail. Publish the grades beside the "
                f"results, or do not publish.")
    if proven == total:
        return "Every vector has both passed and failed on live data. The suite discriminates."
    return (f"{proven} of {total} vectors are PROVEN able to discriminate on live data. "
            "The rest are one-sided and are labelled as such wherever they appear.")


def render(sc: dict) -> str:
    MARK = {"PROVEN": "PROVEN     ", "ONE-SIDED": "one-sided  ", "UNEXERCISED": "UNEXERCISED"}
    L = []
    a = L.append
    a("")
    a(f"  VECTOR SELF-CHECK — suite {sc['suite_version']}")
    a("  " + "-" * 68)
    a(f"  tokens observed        {sc['tokens_observed']}")
    a(f"  with full detail       {sc['tokens_with_full_detail']}")
    if sc["tokens_with_failed_list_only"]:
        a(f"  failed-list only       {sc['tokens_with_failed_list_only']}")
    a("")
    for r in sc["vectors"]:
        a(f"  [{MARK[r['grade']]}]  {r['id']:<28} pass={r['pass']:<4} fail={r['fail']:<4}"
          f" n/obs={r['not_observable']:<4} n/a={r['not_applicable']}")
    a("")
    t = sc["tally"]
    a(f"  PROVEN {t.get('PROVEN', 0)}   one-sided {t.get('ONE-SIDED', 0)}"
      f"   UNEXERCISED {t.get('UNEXERCISED', 0)}")
    a("")
    for line in _wrap(sc["coverage_note"], 66):
        a(f"  {line}")
    a("")
    a("  VERDICT")
    for line in _wrap(sc["verdict"], 66):
        a(f"    {line}")
    a("")
    return "\n".join(L)


def _wrap(s, w):
    words, out, cur = s.split(), [], ""
    for word in words:
        if len(cur) + len(word) + 1 > w:
            out.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    if cur:
        out.append(cur)
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(
        description="Grade each conformance vector on whether it has ever been "
                    "shown able to discriminate on live data.")
    p.add_argument("--results", nargs="*", help="sweep result files (default: results-*.json)")
    p.add_argument("--vectors")
    p.add_argument("--require-proven", action="store_true",
                   help="exit 11 if any MUST vector has never produced a verdict")
    p.add_argument("--out")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    try:
        vectors = load_vectors(a.vectors)
    except (OSError, ValueError) as e:
        sys.stderr.write(f"ERROR: could not load the vector set: {e}\n")
        return 2

    sweeps = load_sweeps(a.results)
    if not sweeps:
        sys.stderr.write(
            "ERROR: no sweep results found. Run `python sweep.py --chain <c> --out "
            "results-<c>.json` first — a self-check with no observations would "
            "report every vector as unexercised, which is a coverage gap and not a "
            "finding about the vectors.\n")
        return 2

    sc = grade(vectors, tally(vectors, sweeps))
    sc["sources"] = [d["_file"] for d in sweeps]

    if a.out:
        try:
            with io.open(a.out, "w", encoding="utf-8") as f:
                json.dump(sc, f, indent=2)
        except OSError as e:
            sys.stderr.write(f"ERROR: could not write --out: {e}\n")
            return 1

    sys.stdout.write(json.dumps(sc, indent=2) if a.json else render(sc))
    sys.stdout.write("\n")

    if a.require_proven and sc["unexercised_must"]:
        sys.stderr.write(
            f"ERROR: --require-proven was given and these MUST vectors have never "
            f"produced a verdict on live data: {', '.join(sc['unexercised_must'])}\n")
        return 11
    return 0


if __name__ == "__main__":
    sys.exit(main())
