#!/usr/bin/env python3
"""Unit tests for routes.py.

The claim "there is a way around the gate" is serious, and the claim "the exposure
is acquirable" is more serious still. These tests keep the tool from making either
one on evidence it does not have.
"""

from __future__ import annotations
import os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
LDIR = os.path.dirname(HERE)
sys.path.insert(0, LDIR)

import routes  # noqa: E402

TOKEN = "0x" + "11" * 20
WRAPPER = "0x" + "22" * 20
EOA = "0x" + "33" * 20

W = lambda n: "0x" + format(n, "x").rjust(64, "0")  # noqa: E731
OK = {"result": W(1)}
REVERT = {"error": {"message": "execution reverted",
                    "data": "0xa6725971" + "0" * 64}}


class Rpc:
    """Scriptable node. `code` decides EOA vs contract; `balances` the holdings;
    `wrapper_moves` whether the wrapper will transfer to an uncredentialed party."""
    def __init__(self, balances=None, code=(), supply=None, wrapper_moves=False,
                 unreadable=()):
        self.url = "fake://"
        self.balances = balances or {}
        self.code = {c.lower() for c in code}
        self.supply = supply or {}
        self.wrapper_moves = wrapper_moves
        self.unreadable = {u.lower() for u in unreadable}

    def call(self, method, params, timeout=30):
        if method == "eth_getCode":
            return {"result": "0x60006000" if params[0].lower() in self.code else "0x"}
        return {"error": {"message": "unsupported"}}

    def eth_call(self, to, data, frm=None):
        sel = data[:10]
        if sel == routes.SEL["balanceOf"]:
            who = "0x" + data[10:74][-40:]
            if who.lower() in self.unreadable:
                return {"error": {"message": "execution reverted"}}
            return {"result": W(self.balances.get(who.lower(), 0))}
        if sel == routes.SEL["totalSupply"]:
            if to.lower() in self.supply:
                return {"result": W(self.supply[to.lower()])}
            return {"error": {"message": "execution reverted"}}
        if sel == routes.SEL["transfer"]:
            return OK if self.wrapper_moves else REVERT
        return {"error": {"message": "unsupported"}}


def patched(test, rpc):
    orig = routes.Rpc
    routes.Rpc = lambda url: rpc
    test.addCleanup(setattr, routes, "Rpc", orig)


class RouteDetection(unittest.TestCase):

    def test_a_real_route_requires_every_hop_verified(self):
        rpc = Rpc(balances={WRAPPER.lower(): 500}, code=[WRAPPER],
                  supply={WRAPPER.lower(): 1000}, wrapper_moves=True)
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, WRAPPER)

        self.assertEqual(r["state"], "ROUTE")
        self.assertEqual(len(r["hops"]), 2)
        for h in r["hops"]:
            self.assertTrue(h["verified"], "a hop was asserted without verification")

    def test_an_eoa_holder_is_not_a_route(self):
        """An EOA holds; it issues no claim, so there is nothing to acquire."""
        rpc = Rpc(balances={EOA.lower(): 900}, code=[])
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, EOA)
        self.assertEqual(r["state"], "EOA_HOLDER")

    def test_a_contract_with_no_claim_is_not_a_route(self):
        rpc = Rpc(balances={WRAPPER.lower(): 900}, code=[WRAPPER], supply={})
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, WRAPPER)
        self.assertEqual(r["state"], "CONTRACT_NO_CLAIM")

    def test_a_gated_wrapper_is_not_a_route(self):
        """The control surviving the hop is the whole point of testing hop 1."""
        rpc = Rpc(balances={WRAPPER.lower(): 900}, code=[WRAPPER],
                  supply={WRAPPER.lower(): 10}, wrapper_moves=False)
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, WRAPPER)
        self.assertEqual(r["state"], "WRAPPER_ALSO_GATED")
        self.assertIn("survives the hop", r["detail"])

    def test_a_zero_balance_candidate_is_dropped_entirely(self):
        rpc = Rpc(balances={}, code=[WRAPPER], supply={WRAPPER.lower(): 10})
        patched(self, rpc)
        self.assertIsNone(routes.examine("fake://", TOKEN, WRAPPER))

    def test_an_unreadable_balance_is_reported_not_treated_as_zero(self):
        """Silently treating it as zero would shrink the search without saying so."""
        rpc = Rpc(unreadable=[WRAPPER])
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, WRAPPER)
        self.assertEqual(r["state"], "UNREADABLE")
        self.assertIn("unexamined, not clear", r["detail"])


class TheLineItDoesNotCross(unittest.TestCase):

    def test_a_route_never_claims_the_exposure_is_acquirable(self):
        """A route that exists is not a route that is usable. Counting routes
        nobody can trade is how this measurement becomes marketing."""
        rpc = Rpc(balances={WRAPPER.lower(): 500}, code=[WRAPPER],
                  supply={WRAPPER.lower(): 1000}, wrapper_moves=True)
        patched(self, rpc)
        r = routes.examine("fake://", TOKEN, WRAPPER)

        self.assertIsNone(r["acquirable"])
        self.assertIn("not measured here", r["acquirable_note"])
        self.assertIn("exit/reach.py", r["acquirable_note"])

    def test_the_uncredentialed_probe_is_an_address_with_no_pass(self):
        self.assertEqual(routes.UNCREDENTIALED, routes.NO_PASS)


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(LDIR, "routes.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_bad_token_exits_2(self):
        self.assertEqual(self.run_cli("--token", "0xnope").returncode, 2)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--token", TOKEN, "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)

    def test_empty_candidate_file_exits_2_rather_than_reporting_no_routes(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("# nothing\n")
            p = f.name
        self.addCleanup(os.unlink, p)
        r = self.run_cli("--token", TOKEN, "--candidates", p)
        self.assertEqual(r.returncode, 2)
        self.assertIn("coverage gap", r.stderr)

    def test_malformed_candidate_file_exits_2(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("not-an-address\n")
            p = f.name
        self.addCleanup(os.unlink, p)
        self.assertEqual(self.run_cli("--token", TOKEN, "--candidates", p).returncode, 2)

    def test_help_states_that_acquirability_is_not_measured(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        # argparse re-wraps its own text, so compare on normalised whitespace
        # rather than letting a line break break the assertion.
        flat = " ".join(r.stdout.split())
        self.assertIn("STRUCTURAL routes only", flat)
        self.assertIn("not a route that is usable", flat)


if __name__ == "__main__":
    unittest.main(verbosity=2)
