#!/usr/bin/env python3
"""
build_register.py — assemble The Register from every tool's output.

Ten tools each answer one question about a token. Nobody can hold ten answers in
their head, so this joins them into one row per token, adds the Stage ladder, and
emits the dataset the site renders.

    conformance sweep  ->  does it implement the standard
    probe scan         ->  does its gate actually fire
    circularity        ->  does it hold other tokens
    self-check         ->  is each vector we used even able to fail
    red run            ->  proven on a fixture, under fault injection

------------------------------------------------------------------------------
THE LADDER, AND WHAT IT IS FOR

An earlier version of this file argued that a score is "opaque and gameable" and
that the ladder was better because it refused to score. That argument does not
survive the evidence.

S&P Global Ratings publishes Stablecoin Stability Assessments: an ordinal score,
1 (Very Strong) to 5 (Weak), across eleven named issuers, each one dated. It
works. The 26 Nov 2025 cut of USDT from 4 to 5 was covered by Bloomberg and
Reuters and cited by HSBC in a de-pegging note; S&P publishes the numbers on
chain via Chainlink. A public, dated, comparable grade list is a proven format,
and an ordinal score is not automatically opaque.

So the honest reason for a ladder is not that scoring is wrong. It is that S&P's
number is credible because it is S&P's — an NRSRO with decades of standing. A new
entrant has no such standing, and asking a reader to simply trust an unbranded
number asks for the one thing we cannot supply.

The ladder does instead what a score cannot: it makes every requirement
individually re-checkable by the reader. "Stage 1" is not our opinion of a token.
It is the claim that five named binary questions all answered yes, each one
runnable by a stranger against the same block, on published vectors. Verifiability
is what replaces brand.

    Stage 0   the gate is observable at all
    Stage 1   + credential substance is checked, and disclosure is stated
    Stage 2   + refusals are durable, and exit is proven

A token that cannot be observed gets NO STAGE — never Stage 0, because "we could
not look" is not a grade. That distinction is the ladder's whole integrity.

One thing S&P's product also establishes, which this register must not overstate:
S&P's is subscription-gated. That a published register is credible does not prove
a free one is demanded. We publish free because verifiability is the product; that
is a strategy, not an observed market fact.

Usage:
    python build_register.py --out register.json
"""

from __future__ import annotations
import argparse, io, json, os, sys, glob, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ------------------------------------------------------------------ the ladder
STAGES = {
    0: {
        "name": "Stage 0",
        "summary": "The gate is observable.",
        "requirements": [
            ("gate_observable",
             "Can a stranger observe this token's transfer gate reach a decision?"),
            ("erc20_answers",
             "Does the contract answer basic ERC-20 reads, proving it is live?"),
        ],
    },
    1: {
        "name": "Stage 1",
        "summary": "Credential substance is checked and the terms are stated.",
        "requirements": [
            ("refuses_uncredentialed",
             "Is an address holding no credential actually refused?"),
            ("checks_substance",
             "Is the credential checked for substance — KYC, expiry — not just existence?"),
            ("disclosure_stated",
             "Are the insolvency waterfall and price basis stated on-chain?"),
        ],
    },
    2: {
        "name": "Stage 2",
        "summary": "Refusals are durable and exit is proven.",
        "requirements": [
            ("refusals_durable",
             "Does a refusal survive its own transaction, with the rule named?"),
            ("exit_exists",
             "Can a holder exit — redeem, or transfer to a reachable counterparty?"),
            ("no_seizure",
             "Is the issuer unable to pause, freeze, seize or upgrade?"),
        ],
    },
}


# Networks are named from the chain id the sweep actually recorded, never from
# the short key. "base" reads as Base mainnet to every reader; the measurements
# were taken on Base Sepolia, and a register that blurs the two is asserting
# something about production it never checked.
NETWORK_NAMES = {
    84532: "Base Sepolia",
    8453: "Base",
    10143: "Monad Testnet",
    143: "Monad",
    11155111: "Ethereum Sepolia",
    1: "Ethereum",
    80002: "Polygon Amoy",
    137: "Polygon",
    97: "BNB Smart Chain Testnet",
    56: "BNB Smart Chain",
    133: "HashKey Chain Testnet",
    177: "HashKey Chain",
}


def network_name(chain, chain_id):
    return NETWORK_NAMES.get(chain_id, f"{chain} ({chain_id})" if chain_id else chain)



# The four ways a gate can fail to be observed, and who each one is about. The
# public Monad RPC caps eth_getLogs at a 100-block range, which makes holder
# discovery cost ~4,000 calls per token — so "we could not find an actor" is by
# far the commonest reason, and it is ours, not the issuer's.
UNOBSERVABLE_REASONS = {
    "no_supply": ("Nothing exists to move",
                  "The token has no supply, so no transfer could be attempted. "
                  "This is a fact about the token, and not a failing."),
    "no_credentialed_holder_known": (
        "No credentialed holder known to us",
        "A transfer gate cannot be driven without a funded, credentialed sender "
        "and a receiver. The public RPC limits log queries to 100 blocks, so "
        "holder discovery is expensive and our holder set is a lower bound. This "
        "is a limit on our reach, not on the token."),
    "contract_did_not_answer": (
        "The contract did not answer",
        "Basic reads did not return, so nothing could be established either way."),
    "gate_not_reachable": (
        "The gate did not reach a decision",
        "Actors existed and the contract answered, but no transfer path produced "
        "a verdict. This one is about the token."),
}

def read_json(path):
    try:
        with io.open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def load_sources():
    """Every tool output we can find. Absent sources are recorded, not assumed."""
    s = {"conformance": [], "scan": [], "circularity": [],
         "selfcheck": None, "redrun": None, "missing": []}

    for f in sorted(glob.glob(os.path.join(ROOT, "conformance", "results-*.json"))):
        d = read_json(f)
        if d:
            s["conformance"].append(d)
    for f in sorted(glob.glob(os.path.join(ROOT, "probe", "results", "scan-*.json"))):
        d = read_json(f)
        if d:
            s["scan"].append(d)
    for f in sorted(glob.glob(os.path.join(ROOT, "circularity", "cycles-*.json"))):
        d = read_json(f)
        if d:
            s["circularity"].append(d)

    s["selfcheck"] = read_json(os.path.join(ROOT, "conformance", "selfcheck.json"))
    s["redrun"] = read_json(os.path.join(ROOT, "conformance", "redrun.json"))
    s["implementations"] = read_json(os.path.join(HERE, "implementations.json"))
    if s["implementations"] is None:
        s["missing"].append("implementations")

    for name, val in (("selfcheck", s["selfcheck"]), ("redrun", s["redrun"])):
        if val is None:
            s["missing"].append(name)
    if not s["conformance"]:
        s["missing"].append("conformance sweeps")
    return s


def scan_index(scans):
    """(chain, token) -> the prober's verdict about whether its gate fires.

    Keyed by chain AND address. Keying by address alone silently merged the same
    A-Token deployed on several chains — aUSDC lives at 0xaC0893…f20D on both Monad
    and Base — so whichever scan file loaded last decided the verdict for both.

    It stayed invisible while only Monad had ever been probed. The moment the other
    five chains were scanned, Stage 0 fell from 25 to 20: newly added evidence was
    overwriting older evidence rather than joining it. Adding data must never demote
    a token, and when it does the index is wrong, not the data.
    """
    idx = {}
    for d in scans:
        for r in d.get("results", []):
            t = (r.get("token") or "").lower()
            c = (r.get("chain") or d.get("chain") or "").lower()
            if t:
                idx[(c, t)] = r
    return idx


def assess(tok, conf, scan, disclosure_known: bool) -> dict:
    """Answer every ladder requirement for one token, or say we could not."""
    a = {}

    # ---- Stage 0
    a["erc20_answers"] = bool(conf.get("interface_reachable"))
    sv = (scan or {}).get("verdict")
    if sv in ("ENFORCING", "DECORATIVE"):
        a["gate_observable"] = True
    elif sv in ("GATE_NOT_OBSERVABLE", "NO_SUPPLY", None):
        a["gate_observable"] = None      # unknown, not false
    else:
        a["gate_observable"] = None

    # Why it could not be observed. Only one of these is a statement about the
    # token; the rest are statements about our reach, and collapsing them would
    # let our own limits read as someone else's failing.
    if a["gate_observable"] is True:
        a["unobservable_because"] = None
    elif sv == "NO_SUPPLY":
        a["unobservable_because"] = "no_supply"
    elif not conf.get("holder"):
        a["unobservable_because"] = "no_credentialed_holder_known"
    elif not conf.get("interface_reachable"):
        a["unobservable_because"] = "contract_did_not_answer"
    else:
        a["unobservable_because"] = "gate_not_reachable"

    # ---- Stage 1
    a["refuses_uncredentialed"] = (
        True if conf.get("controls", {}).get("negative") == "PASS"
        else (False if conf.get("controls", {}).get("negative") == "FAIL" else None))

    # Substance means checking the KYC hash / expiry, not merely that a pass exists.
    # No deployed token in the universe exposes an identity registry at all, so this
    # is knowably false for them rather than merely unobserved.
    a["checks_substance"] = False if conf.get("identity_registry") is None else None

    a["disclosure_stated"] = True if disclosure_known else None

    # ---- Stage 2
    a["refusals_durable"] = None    # only true for a token wired to a RefusalLedger
    a["exit_exists"] = None
    a["no_seizure"] = None
    return a


def stage_of(a: dict) -> dict:
    """Walk the ladder. A requirement that is unknown blocks the stage — it never
    counts as satisfied, and it is reported separately from a failure."""
    reached, blocked_at, detail = None, None, []
    for lvl in (0, 1, 2):
        reqs = STAGES[lvl]["requirements"]
        unmet = [(k, q) for k, q in reqs if a.get(k) is not True]
        if unmet:
            blocked_at = lvl
            detail = [{"key": k, "question": q,
                       "answer": ("no" if a.get(k) is False else "unknown")}
                      for k, q in unmet]
            break
        reached = lvl
    return {
        "stage": reached,
        "label": STAGES[reached]["name"] if reached is not None else "No stage",
        "blocked_at": blocked_at,
        "blocking": detail,
        "why_no_stage": (
            "The gate could not be observed, so no grade is defensible. This is a "
            "statement about our access, not a failure by the token."
            if reached is None and all(d["answer"] == "unknown" for d in detail)
            else None),
    }


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Assemble The Register.")
    p.add_argument("--out", default=os.path.join(HERE, "register.json"))
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    src = load_sources()
    if not src["conformance"]:
        sys.stderr.write(
            "ERROR: no conformance sweeps found. The Register grades tokens on the "
            "suite's output; with none, every row would read 'unknown', which is a "
            "coverage gap and not a finding.\n")
        return 2

    scans = scan_index(src["scan"])
    rows, chains, networks = [], set(), {}

    impls = (src["implementations"] or {}).get("tokens", {})
    impl_groups = {}
    for g in (src["implementations"] or {}).get("groups", []):
        impl_groups[(g["chain"], g["impl"])] = g

    for d in src["conformance"]:
        chain = d.get("chain")
        chains.add(chain)
        networks[chain] = {
            "name": network_name(chain, d.get("chain_id")),
            "chain_id": d.get("chain_id"), "rpc": d.get("rpc"),
            "forked": bool(d.get("forked")),
            "measured_via": d.get("measured_via"),
            "fork_note": d.get("fork_note"),
        }
        for r in d.get("results", []):
            tok = (r.get("token") or "").lower()
            in_scope = r.get("category") == "atoken"
            # Chain-qualified: see scan_index. A bare address lookup here would
            # reintroduce the cross-chain collision the index was fixed to prevent.
            sc = scans.get(((chain or "").lower(), tok))
            ass = assess(tok, r, sc, disclosure_known=False)
            st = stage_of(ass) if in_scope else {
                "stage": None, "label": "Out of scope", "blocked_at": None,
                "blocking": [], "why_no_stage":
                    "A plain ERC-20 never claimed the standard, so it is not graded."}

            t = r.get("tally", {})
            im = impls.get(tok, {})
            grp = impl_groups.get((chain, im.get("impl"))) if im.get("impl") else None
            rows.append({
                "token": r.get("token"), "symbol": r.get("symbol"),
                "chain": chain, "network": networks[chain]["name"],
                "in_scope": in_scope,
                "stage": st,
                "implementation": {
                    "id": im.get("impl"),
                    "kind": im.get("kind"),
                    "siblings": len(grp["members"]) if grp else None,
                    "size": im.get("size"),
                },
                "conformance": {
                    "verdict": r.get("verdict"),
                    "passed": t.get("PASS", 0), "failed": t.get("FAIL", 0),
                    "not_observable": t.get("NOT_OBSERVABLE", 0),
                    "not_applicable": t.get("NOT_APPLICABLE", 0),
                    "failed_ids": r.get("failed", []),
                },
                "gate": {
                    "verdict": (sc or {}).get("verdict"),
                    "known": sc is not None,
                },
                "identity_registry": r.get("identity_registry"),
                "compliance": r.get("compliance"),
                # How the observation was obtained, beside the observation.
                "provenance": {
                    "fabricated_balance": bool(r.get("fabricated_balance")),
                    "notes": r.get("provenance_notes") or [],
                    "holder": r.get("holder"),
                    "receiver": r.get("receiver"),
                },
                "assessment": ass,
            })

    in_scope = [r for r in rows if r["in_scope"]]
    by_stage = {}
    for r in in_scope:
        by_stage[r["stage"]["label"]] = by_stage.get(r["stage"]["label"], 0) + 1

    # The suite's own credibility travels with the table.
    vector_grades = {}
    if src["selfcheck"]:
        for v in src["selfcheck"]["vectors"]:
            vector_grades[v["id"]] = {"observed": v["grade"]}
    if src["redrun"]:
        for v in src["redrun"]["vectors"]:
            vector_grades.setdefault(v["id"], {})["injected"] = v["grade"]

    # Rows count deployments. Implementations count distinct code. Both travel
    # together, because thirteen Stage 0 rows behind one factory is one
    # implementation observed thirteen times, not thirteen findings.
    distinct_impls = {(r["chain"], r["implementation"]["id"])
                      for r in in_scope if r["implementation"]["id"]}
    unknown_impl = sum(1 for r in in_scope if not r["implementation"]["id"])

    out = {
        "generated": datetime.datetime.now(datetime.timezone.utc)
                     .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "chains": sorted(c for c in chains if c),
        "networks": networks,
        "tokens": len(rows),
        "in_scope": len(in_scope),
        "out_of_scope": len(rows) - len(in_scope),
        "implementations": len(distinct_impls),
        "implementation_unknown": unknown_impl,
        "by_stage": by_stage,
        "ladder": {str(k): v for k, v in STAGES.items()},
        "rows": sorted(rows, key=lambda r: (not r["in_scope"],
                                            r["stage"]["stage"] is None,
                                            -(r["stage"]["stage"] or 0),
                                            r["symbol"] or "")),
        "vector_grades": vector_grades,
        "sources_missing": src["missing"],
        "honesty": {
            "no_stage_is_not_stage_zero":
                "A token whose gate could not be observed gets NO STAGE. Stage 0 is "
                "an achievement; 'we could not look' is not.",
            "unknown_blocks_a_stage":
                "An unknown requirement blocks the stage exactly as a failure does, "
                "but is reported separately, because they are different facts.",
            "out_of_scope_excluded":
                "Plain ERC-20s are listed and ungraded. They never claimed the "
                "standard, and counting them would inflate every ratio.",
            "the_ruler_is_graded_too":
                "Each vector carries its own grade — observed on live data, and "
                "under fault injection. A vector never shown able to fail is "
                "labelled, not hidden.",
            "rows_are_not_coverage":
                "Rows count deployments; implementations count distinct code. "
                "Most of these tokens come from a factory, so a passing row is "
                "evidence about one contract repeated, not about many.",
            "fabrication_is_disclosed":
                "Where a gate could only be driven by fabricating a BALANCE on a "
                "local fork for an address that already held a real A-Pass, the "
                "row says so. A credential was never fabricated. A reader who "
                "distrusts the method can discard exactly those rows.",
            "networks_are_named_exactly":
                "Every network is named from the chain id the sweep recorded. "
                "These are testnets, and the table says so, because 'Base' and "
                "'Base Sepolia' are not interchangeable claims.",
        },
    }

    with io.open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    if a.json:
        print(json.dumps(out, indent=2))
    else:
        print(f"\n  THE REGISTER — {out['tokens']} tokens across "
              f"{', '.join(n['name'] for n in networks.values())}")
        print("  " + "-" * 62)
        for label, n in sorted(by_stage.items()):
            print(f"    {n:>4}  {label}")
        print(f"    {out['out_of_scope']:>4}  out of scope (ungraded)")
        print(f"\n    {out['implementations']:>4}  distinct implementations behind "
              f"{out['in_scope']} permissioned tokens")
        if unknown_impl:
            print(f"    {unknown_impl:>4}  whose implementation could not be read")
        if src["missing"]:
            print(f"\n  missing sources: {', '.join(src['missing'])}")
        print(f"\n  wrote {a.out}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
