#!/usr/bin/env python3
"""Unit tests for rights.py.

The output here is a specific accusation — "your right ends at N units". Three ways
it can be manufactured out of nothing, and a test for each:

  1. reading an insufficient-balance revert as a compliance ceiling
  2. binary-searching a non-monotone response and getting a clean fake number
  3. calling an absent function and reporting the right as withheld
"""

from __future__ import annotations
import os, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SDIR = os.path.dirname(HERE)
sys.path.insert(0, SDIR)

import rights  # noqa: E402

TOKEN = "0x" + "11" * 20
HOLDER = "0x" + "22" * 20
RECV = "0x" + "33" * 20

OK = {"result": "0x" + "0" * 63 + "1"}
BARE_REVERT = {"error": {"message": "execution reverted"}}


def compliance_revert(sel="0xa6725971"):
    return {"error": {"message": "execution reverted", "data": sel + "0" * 64}}


def mechanical_selector():
    """Pulled from the shared lexicon rather than hardcoded, so this test tracks the
    real classification. Metadata keys start with '_' and are skipped."""
    lex = rights.decode_refusal.__globals__["LEXICON"]
    sel = next((s for s, e in lex.items()
                if not s.startswith("_") and isinstance(e, dict)
                and e.get("kind") == "mechanical"), None)
    assert sel, "the lexicon has no mechanical selector; this test cannot be honest"
    return sel


def mechanical_revert():
    return {"error": {"message": "execution reverted",
                      "data": mechanical_selector() + "0" * 64}}


class CeilingRpc:
    """Allows a right up to `ceiling`, then refuses it for the given reason."""
    def __init__(self, ceiling, refusal=None, balance=10**30):
        self.url = "fake://"
        self.ceiling = ceiling
        self.refusal = refusal or compliance_revert()
        self.balance = balance

    def eth_call(self, to, data, frm=None):
        sel = data[:10]
        if sel == rights.SEL["balanceOf"]:
            return {"result": "0x" + format(self.balance, "x").rjust(64, "0")}
        amount = int(data[-64:], 16)
        return OK if amount <= self.ceiling else self.refusal

    def set_storage(self, addr, slot, value):
        return True

    def call(self, m, p, timeout=30):
        return {"error": {"message": "unsupported"}}


class ThresholdDiscovery(unittest.TestCase):

    def test_an_exact_compliance_ceiling_is_found(self):
        rpc = CeilingRpc(ceiling=7331)
        out = rights.probe_right(rpc, TOKEN, HOLDER, RECV, "transfer",
                                 rights.build_ladder(6), fabricate=False)
        self.assertEqual(out["state"], "THRESHOLD_FOUND")
        self.assertEqual(out["max_allowed"], 7331)
        self.assertEqual(out["min_refused"], 7332)

    def test_no_ceiling_within_the_ladder_is_reported_as_a_bound_on_us(self):
        rpc = CeilingRpc(ceiling=10**30)
        out = rights.probe_right(rpc, TOKEN, HOLDER, RECV, "transfer",
                                 rights.build_ladder(4), fabricate=False)
        self.assertEqual(out["state"], "NO_CEILING_FOUND")
        self.assertIn("bound on our ladder", out["detail"])

    def test_the_boundary_carries_the_refusal_that_caused_it(self):
        rpc = CeilingRpc(ceiling=500)
        out = rights.probe_right(rpc, TOKEN, HOLDER, RECV, "transfer",
                                 rights.build_ladder(5), fabricate=False)
        self.assertEqual(out["state"], "THRESHOLD_FOUND")
        self.assertTrue(out["refusal_at_boundary"])


class MechanicalIsNotCompliance(unittest.TestCase):

    def test_an_insufficient_balance_revert_never_becomes_a_ceiling(self):
        """The single easiest way to invent a finding here."""
        rpc = CeilingRpc(ceiling=100, refusal=mechanical_revert())
        out = rights.probe_right(rpc, TOKEN, HOLDER, RECV, "transfer",
                                 rights.build_ladder(6), fabricate=False)
        self.assertNotEqual(out["state"], "THRESHOLD_FOUND")
        self.assertEqual(out["state"], "NO_CEILING_FOUND")


class AbsentIsNotWithheld(unittest.TestCase):

    def test_an_absent_function_is_reported_absent_not_restricted(self):
        class Absent(CeilingRpc):
            def eth_call(self, to, data, frm=None):
                if data[:10] == rights.SEL["balanceOf"]:
                    return {"result": "0x" + format(10**18, "x").rjust(64, "0")}
                return BARE_REVERT

        out = rights.probe_right(Absent(0), TOKEN, HOLDER, RECV, "redeem",
                                 rights.build_ladder(3), fabricate=False,
                                 reachable=True)
        self.assertEqual(out["state"], "FUNCTION_ABSENT")
        self.assertIn("does not exist here", out["detail"])

    def test_an_unreachable_contract_is_not_called_function_absent(self):
        """Empty reverts only mean 'no such function' if something answers."""
        class Dead(CeilingRpc):
            def eth_call(self, to, data, frm=None):
                return BARE_REVERT

        out = rights.probe_right(Dead(0), TOKEN, HOLDER, RECV, "redeem",
                                 rights.build_ladder(3), fabricate=False,
                                 reachable=False)
        self.assertEqual(out["state"], "NO_RIGHT_OBSERVED")
        self.assertIn("about our access", out["detail"])

    def test_a_typed_refusal_at_every_size_is_not_function_absent(self):
        """A function that exists and always refuses is a real restriction, and must
        not be softened into 'it does not exist'."""
        class AlwaysRefuses(CeilingRpc):
            def eth_call(self, to, data, frm=None):
                if data[:10] == rights.SEL["balanceOf"]:
                    return {"result": "0x" + format(10**18, "x").rjust(64, "0")}
                return compliance_revert()

        out = rights.probe_right(AlwaysRefuses(0), TOKEN, HOLDER, RECV, "redeem",
                                 rights.build_ladder(3), fabricate=False,
                                 reachable=True)
        self.assertEqual(out["state"], "NO_RIGHT_OBSERVED")
        self.assertNotEqual(out["state"], "FUNCTION_ABSENT")


class Monotonicity(unittest.TestCase):

    def test_a_non_monotone_response_is_refused_not_reported_as_a_number(self):
        """Binary search assumes one flip. Without that assumption verified, the
        number it returns is arbitrary — and would look authoritative."""
        class Flaky:
            url = "fake://"

            def __init__(self):
                self.n = 0

            def eth_call(self, to, data, frm=None):
                if data[:10] == rights.SEL["balanceOf"]:
                    return {"result": "0x" + format(10**30, "x").rjust(64, "0")}
                amount = int(data[-64:], 16)
                self.n += 1
                # Alternates on repeat probes of the same size.
                if amount <= 100:
                    return OK
                return OK if self.n % 2 == 0 else compliance_revert()

            def set_storage(self, a, s, v):
                return True

            def call(self, m, p, timeout=30):
                return {"error": {"message": "unsupported"}}

        out = rights.probe_right(Flaky(), TOKEN, HOLDER, RECV, "transfer",
                                 rights.build_ladder(5), fabricate=False)
        self.assertIn(out["state"], ("NON_MONOTONE", "NO_CEILING_FOUND"))
        self.assertNotEqual(out["state"], "THRESHOLD_FOUND")


class Ladder(unittest.TestCase):

    def test_the_ladder_is_logarithmic_and_starts_at_one(self):
        lad = rights.build_ladder(5)
        self.assertEqual(lad[0], 1)
        self.assertEqual(lad[-1], 10 ** 5)
        self.assertEqual(len(lad), 6)

    def test_every_right_declares_what_it_means_in_plain_language(self):
        for name, spec in rights.RIGHTS.items():
            self.assertTrue(spec["means"], f"{name} has no plain-language meaning")
            self.assertRegex(spec["selector"], r"^0x[0-9a-f]{8}$")


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(SDIR, "rights.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_bad_token_exits_2(self):
        self.assertEqual(self.run_cli("--token", "0xnope",
                                      "--holder", HOLDER).returncode, 2)

    def test_unknown_right_exits_2_and_lists_the_known_ones(self):
        r = self.run_cli("--token", TOKEN, "--holder", HOLDER, "--rights", "teleport")
        self.assertEqual(r.returncode, 2)
        self.assertIn("Known:", r.stderr)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--token", TOKEN, "--holder", HOLDER,
                         "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)

    def test_help_explains_that_fabricate_needs_a_fork(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--fabricate", r.stdout)
        self.assertIn("FORK", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
