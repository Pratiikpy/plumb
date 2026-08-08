#!/usr/bin/env python3
"""Unit tests for reach.py.

These exist mainly to protect three claims that are easy to break silently:

  1. eligibility reach is NEVER presented as liquidity
  2. a negative control that comes back reachable INVALIDATES the run
  3. "nobody is reachable" and "we could not see anything" are different verdicts

Every one of those failure modes produces a confident, wrong, publishable number.
"""

from __future__ import annotations
import io, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
EXITDIR = os.path.dirname(HERE)
sys.path.insert(0, EXITDIR)

import reach  # noqa: E402

TOKEN = "0x" + "11" * 20
HOLDER = "0x" + "22" * 20
CP_GOOD = "0x" + "33" * 20
CP_BAD = "0x" + "44" * 20
NC = reach.NEGATIVE_CONTROL


class FakeRpc:
    """Stands in for a node. Records nothing it was not asked for."""
    def __init__(self):
        self.url = "fake://"


def install(test, *, policy, token, cred, bal=1000):
    """Patch the four boundary functions reach.py depends on."""
    test.addCleanup(setattr, reach, "policy_can_transfer", reach.policy_can_transfer)
    test.addCleanup(setattr, reach, "_simulate_transfer", reach._simulate_transfer)
    test.addCleanup(setattr, reach, "apass_data", reach.apass_data)
    test.addCleanup(setattr, reach, "balance_of", reach.balance_of)
    reach.policy_can_transfer = lambda r, t, f, to, a: policy(to)
    reach._simulate_transfer = lambda r, t, f, to, a: token(to)
    reach.apass_data = lambda r, who: cred(who)
    reach.balance_of = lambda r, t, who: bal


ALLOW = {"outcome": "ALLOWED"}
def refuse(sel="0xa6725971", why="NoAPass(address) — no credential"):
    return {"outcome": "REFUSED", "selector": sel, "refusal": why}


HAS_CRED = {"present": True, "tier": 20, "sub_tier": 9,
            "kyc_hash_is_zero": False, "expiry": 1863690034}
NO_CRED = {"present": False}


class ReachLogic(unittest.TestCase):

    def test_bid_depth_is_always_reported_and_never_inferred_from_reach(self):
        """The single most dangerous error in this category: reporting eligibility
        reach as if it were depth. It must always be a separate, labelled field."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        self.assertEqual(rep["bid_depth"]["state"], "NOT_MEASURED")
        self.assertIn("absence of measurement", rep["bid_depth"]["detail"])
        self.assertIn("ELIGIBILITY REACH ONLY", rep["measures"])
        # and the verdict text must not let the reader merge them
        self.assertIn("NOT a bid", rep["verdict_plain"])

    def test_reachable_negative_control_invalidates_the_whole_run(self):
        """If an address with no credential is permitted, the gate is not filtering
        and no reach number from the run means anything."""
        install(self, policy=lambda to: ALLOW, token=lambda to: ALLOW,
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        self.assertEqual(rep["verdict"], "GATE_NOT_FILTERING")
        self.assertTrue(rep["negative_control"]["reachable"])
        self.assertIn("not filtering", rep["verdict_plain"])

    def test_negative_control_is_added_even_when_caller_omits_it(self):
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        addrs = [c["counterparty"].lower() for c in rep["counterparties"]]
        self.assertIn(NC.lower(), addrs)

    def test_negative_control_is_excluded_from_the_denominator(self):
        """Counting the control as a checked counterparty would understate reach."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD, CP_BAD], "test")

        self.assertEqual(rep["reach"]["checked"], 2)
        self.assertEqual(rep["reach"]["reachable"], 2)

    def test_unobservable_is_not_reported_as_nobody_reachable(self):
        """The load-bearing honesty split. A node that answers nothing must not
        produce 'this holder can exit to no one' — that is a claim about the asset."""
        blank = {"outcome": "REFUSED", "selector": "", "refusal": "reverted without returndata"}
        install(self, policy=lambda to: blank, token=lambda to: blank,
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD, CP_BAD], "test")

        self.assertEqual(rep["verdict"], "POLICY_NOT_OBSERVABLE")
        self.assertIn("NOT about the holder", rep["verdict_plain"])

    def test_genuinely_blocked_is_distinguished_from_unobservable(self):
        install(self, policy=lambda to: refuse(), token=lambda to: refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD, CP_BAD], "test")

        self.assertEqual(rep["verdict"], "NO_ELIGIBLE_COUNTERPARTY")
        self.assertEqual(rep["reach"]["reachable"], 0)
        self.assertEqual(rep["reach"]["checked"], 2)

    def test_every_refusal_carries_the_rule_that_caused_it(self):
        install(self, policy=lambda to: refuse(),
                token=lambda to: refuse(why="CountryBlacklisted(address)"),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD, CP_BAD], "test")

        for c in rep["counterparties"]:
            if c["counterparty"].lower() == NC.lower():
                continue
            self.assertTrue(c["blocked_by"])
            self.assertNotEqual(c["blocked_by"], "no revert reason returned")
        self.assertEqual(rep["blocked_by_rule"]["CountryBlacklisted(address)"], 2)

    def test_policy_and_token_disagreement_is_surfaced_not_smoothed(self):
        """A disagreement between Cleanverse's oracle and the token itself is a
        finding. Silently preferring one would hide it."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: refuse() if to == CP_GOOD else ALLOW,
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        good = [c for c in rep["counterparties"] if c["counterparty"] == CP_GOOD][0]
        self.assertIn("disagreement", good)
        self.assertFalse(good["reachable"], "the token's answer governs")

    def test_holder_is_never_counted_as_its_own_counterparty(self):
        """A self-transfer is always permitted and would inflate reach for free."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [HOLDER, CP_GOOD], "test")

        self.assertEqual(rep["reach"]["checked"], 1)
        addrs = [c["counterparty"] for c in rep["counterparties"]]
        self.assertNotIn(HOLDER, addrs)

    def test_zero_balance_is_labelled_hypothetical(self):
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED, bal=0)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        self.assertIn("hypothetical", rep)
        self.assertIn("not an exit they can take today", rep["hypothetical"])

    def test_size_larger_than_balance_is_labelled(self):
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED, bal=10)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 500, [CP_GOOD], "test")

        self.assertIn("hypothetical", rep)
        self.assertIn("exceeds the holder's balance", rep["hypothetical"])

    def test_reach_is_always_labelled_a_lower_bound(self):
        """4 of 4 known is not 4 of all, and the report must never let that slide."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        self.assertIn("LOWER BOUND", rep["reach"]["bound"])
        self.assertIn("NOT exhaustive", reach.load_counterparties(None)[1])

    def test_no_counterparties_is_a_coverage_gap_not_a_finding(self):
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [HOLDER], "test")

        self.assertEqual(rep["verdict"], "NO_COUNTERPARTIES_ENUMERATED")
        self.assertIn("coverage gap", rep["verdict_plain"])

    def test_supplying_a_venue_does_not_fabricate_a_zero_bid(self):
        """Emitting depth 0 for an unwired venue would read as 'no bids exist'."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test",
                            venue="0x" + "99" * 20)

        self.assertEqual(rep["bid_depth"]["state"], "NOT_IMPLEMENTED_FOR_VENUE")
        self.assertNotIn("depth", rep["bid_depth"].get("value", ""))

    def test_render_never_prints_reach_without_the_bid_caveat(self):
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")
        text = reach.render(rep)

        self.assertIn("ELIGIBILITY REACH", text)
        self.assertIn("BID DEPTH", text)
        self.assertIn("NOT_MEASURED", text)
        self.assertIn("LOWER BOUND", text)

    def test_render_marks_an_invalidated_run_inline(self):
        install(self, policy=lambda to: ALLOW, token=lambda to: ALLOW,
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        text = reach.render(reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test"))
        self.assertIn("INVALIDATES THIS RUN", text)

    def test_credential_context_accompanies_every_counterparty(self):
        """'Denied' is not actionable; 'tier 5, KYC hash is zero' is."""
        install(self, policy=lambda to: ALLOW,
                token=lambda to: ALLOW if to != NC else refuse(),
                cred=lambda w: NO_CRED if w == NC else HAS_CRED)
        rep = reach.analyse(FakeRpc(), TOKEN, HOLDER, 1, [CP_GOOD], "test")

        for c in rep["counterparties"]:
            self.assertIn("credential", c)


class CounterpartyLoading(unittest.TestCase):

    def test_file_overrides_builtin_and_records_provenance(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(f"# a comment\n{CP_GOOD}\n\n{CP_BAD}\n")
            p = f.name
        self.addCleanup(os.unlink, p)

        addrs, prov = reach.load_counterparties(p)
        self.assertEqual(addrs, [CP_GOOD, CP_BAD])
        self.assertIn("supplied by the caller", prov)

    def test_a_malformed_address_fails_loudly(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("0xnope\n")
            p = f.name
        self.addCleanup(os.unlink, p)

        with self.assertRaises(ValueError):
            reach.load_counterparties(p)


class Cli(unittest.TestCase):
    """The CLI contract. Exit codes are the only thing a script can rely on."""

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(EXITDIR, "reach.py"), *args],
                              capture_output=True, text=True, env=env, timeout=120)

    def test_bad_token_address_exits_2(self):
        r = self.run_cli("--token", "0xnope", "--holder", HOLDER)
        self.assertEqual(r.returncode, 2)
        self.assertIn("not a 20-byte address", r.stderr)

    def test_bad_holder_address_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--holder", "beef")
        self.assertEqual(r.returncode, 2)

    def test_negative_size_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--holder", HOLDER, "--size", "-1")
        self.assertEqual(r.returncode, 2)

    def test_empty_counterparty_file_exits_2_rather_than_reporting_zero_reach(self):
        """0/0 renders as a finding but is a coverage gap. It must never be produced."""
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("# nothing but a comment\n")
            p = f.name
        self.addCleanup(os.unlink, p)

        r = self.run_cli("--token", TOKEN, "--holder", HOLDER, "--counterparties", p)
        self.assertEqual(r.returncode, 2)
        self.assertIn("coverage gap", r.stderr)

    def test_dead_rpc_exits_4_and_refuses_to_guess(self):
        r = self.run_cli("--token", TOKEN, "--holder", HOLDER,
                         "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)
        self.assertIn("Refusing to guess", r.stderr)

    def test_missing_counterparty_file_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--holder", HOLDER,
                         "--counterparties", os.path.join(HERE, "does-not-exist.txt"))
        self.assertEqual(r.returncode, 2)

    def test_help_documents_that_reach_is_not_liquidity(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("NOT liquidity", r.stdout)

    def test_help_documents_require_bids(self):
        r = self.run_cli("--help")
        self.assertIn("--require-bids", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
