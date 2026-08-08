#!/usr/bin/env python3
"""
audit.py — the artifact an issuer can hand upward.

The Register answers a reader's question: is this token any good. That earns
attention. It does not earn money, because the reader is not the one with a
budget line.

The buyer is the issuer, and what an issuer needs is narrower and more boring:
a dated document, in their name, that states what was checked, what the answer
was, what could not be checked and why, and that a third party produced it. That
is the thing already bought from auditors today, and it is the only artifact in
this project a compliance officer could put in front of a supervisor.

WHAT MAKES THIS DIFFERENT FROM A SCREENSHOT OF THE TABLE
  - It is content-addressed. The report carries the sha256 of its own findings,
    so a copy that has been edited stops matching.
  - It cites the block and the RPC for every measurement, so the reader can
    re-run it rather than trust it.
  - It states its own gaps in the same voice as its findings. A vector that
    could not run appears in the report, not just in our conscience.
  - It never grades what it did not observe. "Not observable" is printed as a
    distinct outcome from "failed", exactly as on the site.

Usage:
    python register/audit.py --data register/register.json --out register/site
    python register/audit.py --token 0x9262... --chain monad --json
"""

from __future__ import annotations
import argparse, hashlib, io, json, os, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)


def vector_detail(chain, address):
    """Pull the per-vector record for one token out of the sweep that measured
    it, so the report cites the actual run rather than restating a summary."""
    import glob
    for f in glob.glob(os.path.join(ROOT, "conformance", "results-*.json")):
        with io.open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        if d.get("chain") != chain:
            continue
        for r in d.get("results", []):
            if (r.get("token") or "").lower() == address.lower():
                return d, r
    return None, None


def build_report(reg: dict, row: dict) -> dict:
    chain = row["chain"]
    addr = (row["token"] or "")
    sweep, rec = vector_detail(chain, addr)
    net = (reg.get("networks") or {}).get(chain, {})

    vectors = []
    for v in (rec or {}).get("vectors", []):
        grade = (reg.get("vector_grades") or {}).get(v.get("id"), {})
        vectors.append({
            "id": v.get("id"),
            "status": v.get("status"),
            "clause": v.get("clause") or v.get("cites"),
            "detail": v.get("detail") or v.get("why"),
            # The instrument's own credibility travels inside the report, so a
            # supervisor is never asked to weigh a verdict without knowing
            # whether the check that produced it has ever been able to fail.
            "check_proven_able_to_fail": grade.get("injected") == "PROVEN",
            "check_grade_observed": grade.get("observed"),
            "check_grade_injected": grade.get("injected"),
        })

    c = row["conformance"]
    findings = {
        "subject": {
            "symbol": row.get("symbol"),
            "address": addr,
            "network": row.get("network") or chain,
            "chain_id": net.get("chain_id"),
            "implementation": (row.get("implementation") or {}).get("id"),
            "implementation_kind": (row.get("implementation") or {}).get("kind"),
            "shared_with": max(0, ((row.get("implementation") or {})
                                   .get("siblings") or 1) - 1),
        },
        "measurement": {
            "suite": (sweep or {}).get("suite"),
            "suite_version": (sweep or {}).get("suite_version"),
            "standard": ((sweep or {}).get("spec") or {}).get("standard"),
            "standard_url": ((sweep or {}).get("spec") or {}).get("url"),
            "rpc": (sweep or {}).get("rpc"),
            "chain_id": (sweep or {}).get("chain_id"),
        },
        "outcome": {
            "stage": row["stage"]["label"],
            "stage_level": row["stage"]["stage"],
            "blocking": row["stage"]["blocking"],
            "gate": row["gate"]["verdict"],
            "passed": c["passed"],
            "failed": c["failed"],
            "not_observable": c["not_observable"],
            "not_applicable": c["not_applicable"],
            "failed_ids": c["failed_ids"],
        },
        "vectors": vectors,
        "gaps": {
            "vectors_that_produced_no_verdict": c["not_observable"],
            "why": "A vector that could not run is reported here rather than "
                   "omitted. It is never counted as a pass, and it is never "
                   "counted as a failure.",
            "checks_never_shown_able_to_fail": sorted(
                v["id"] for v in vectors
                if v["id"] and not v["check_proven_able_to_fail"]),
        },
        "limits": {
            "network": ("Measured on "
                        + str(row.get("network") or chain)
                        + (f" (chain {net['chain_id']})"
                           if net.get("chain_id") else "")
                        + ". Nothing here is a statement about a mainnet "
                          "deployment."),
            "scope": "This report covers transfer-control conformance against a "
                     "published ERC-3643 vector set. It is not an audit of the "
                     "issuer, the underlying asset, custody, or reserves.",
            "not_a_rating": "This is a record of what was observed, not an "
                            "opinion on creditworthiness or suitability.",
        },
    }

    body = json.dumps(findings, sort_keys=True, separators=(",", ":")).encode()
    return {
        "report": "Plumb transfer-control conformance record",
        "generated": reg.get("generated"),
        "issued_by": "Plumb — plumb.vercel.app",
        "findings_sha256": hashlib.sha256(body).hexdigest(),
        "reproduce": (f"python conformance/conform.py --token {addr} "
                      f"--rpc {(sweep or {}).get('rpc', '<rpc>')}"),
        **findings,
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Generate audit records.")
    p.add_argument("--data", default=os.path.join(HERE, "register.json"))
    p.add_argument("--out", default=os.path.join(HERE, "site"))
    p.add_argument("--token")
    p.add_argument("--chain")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    with io.open(a.data, encoding="utf-8") as f:
        reg = json.load(f)
    import render as rd

    rows = reg["rows"]
    if a.token:
        rows = [r for r in rows
                if (r["token"] or "").lower() == a.token.lower()
                and (not a.chain or r["chain"] == a.chain)]
        if not rows:
            sys.stderr.write("ERROR: no such token in the register.\n")
            return 2
        rep = build_report(reg, rows[0])
        print(json.dumps(rep, indent=2))
        return 0

    outdir = os.path.join(a.out, "audit")
    os.makedirs(outdir, exist_ok=True)
    expected, written = set(), 0
    for r in rows:
        if not r["token"]:
            continue
        slug = rd.token_slug(r)
        expected.add(f"{slug}.json")
        with io.open(os.path.join(outdir, f"{slug}.json"), "w",
                     encoding="utf-8") as f:
            json.dump(build_report(reg, r), f, indent=2)
        written += 1
    stale = [f for f in os.listdir(outdir)
             if f.endswith(".json") and f not in expected]
    for f in stale:
        os.remove(os.path.join(outdir, f))

    print(f"  wrote {written} audit record(s) into {os.path.relpath(outdir, ROOT)}"
          + (f", removed {len(stale)} stale" if stale else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
