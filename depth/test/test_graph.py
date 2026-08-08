#!/usr/bin/env python3
"""Unit tests for graph.py.

A depth number is the easiest figure in this whole category to inflate — counting
the same dollar at every layer is exactly how ~$447M of TVL got double-counted.
These tests defend the two things that stop that: wrapper edges must not add depth,
and an undecidable edge must widen an interval rather than pick a side.
"""

from __future__ import annotations
import os, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
GDIR = os.path.dirname(HERE)
sys.path.insert(0, GDIR)

import graph  # noqa: E402

TOKEN = "0x" + "11" * 20
EOA = "0x" + "22" * 20
VAULT = "0x" + "33" * 20
PLAIN = "0x" + "44" * 20

W = lambda n: "0x" + format(n, "x").rjust(64, "0")  # noqa: E731


class Rpc:
    def __init__(self, code=(), supply=()):
        self.url = "fake://"
        self.code = {c.lower() for c in code}
        self.supply = {s.lower() for s in supply}

    def call(self, method, params, timeout=30):
        if method == "eth_getCode":
            return {"result": "0x6000" if params[0].lower() in self.code else "0x"}
        return {"error": {"message": "unsupported"}}

    def eth_call(self, to, data, frm=None):
        if data[:10] == graph.SEL["totalSupply"]:
            if to.lower() in self.supply:
                return {"result": W(1000)}
            return {"error": {"message": "execution reverted"}}
        if data[:10] == graph.SEL["balanceOf"]:
            return {"result": W(5)}
        return {"error": {"message": "unsupported"}}


class EdgeClassification(unittest.TestCase):

    def test_an_eoa_holder_is_terminal_and_adds_no_depth(self):
        c = graph.classify(Rpc(), TOKEN, EOA)
        self.assertEqual(c["kind"], "TERMINAL")
        self.assertIn("no further layer", c["why"])

    def test_a_contract_issuing_no_claim_is_terminal(self):
        """It holds the asset but nobody stands behind it, so there is no layer."""
        c = graph.classify(Rpc(code=[PLAIN]), TOKEN, PLAIN)
        self.assertEqual(c["kind"], "TERMINAL")
        self.assertIn("issues no claim", c["why"])

    def test_a_claim_issuing_contract_is_unclassified_not_assumed_credit(self):
        """Assuming credit here is exactly the double-count. Assuming wrapper would
        hide real depth. Neither is decidable from one read, so neither is picked."""
        c = graph.classify(Rpc(code=[VAULT], supply=[VAULT]), TOKEN, VAULT)
        self.assertEqual(c["kind"], "UNCLASSIFIED")
        self.assertIn("not decidable", c["why"])
        self.assertIn("depth_max", c["why"])


class BalanceReading(unittest.TestCase):

    def test_unreadable_balance_is_none_not_zero(self):
        class Dead:
            url = "fake://"

            def eth_call(self, to, data, frm=None):
                return {"error": {"message": "execution reverted"}}

        self.assertIsNone(graph.balance_of(Dead(), TOKEN, EOA))

    def test_empty_returndata_is_none(self):
        class Empty:
            url = "fake://"

            def eth_call(self, to, data, frm=None):
                return {"result": "0x"}

        self.assertIsNone(graph.balance_of(Empty(), TOKEN, EOA))


class MeasuredConstants(unittest.TestCase):

    def test_transfer_topic_is_the_real_keccak(self):
        """Hashed with cast keccak from Transfer(address,address,uint256). If this
        drifts, holder enumeration silently returns nothing and depth reads as 1."""
        self.assertEqual(
            graph.TRANSFER_TOPIC,
            "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef")

    def test_log_span_limits_match_the_measured_ones(self):
        self.assertEqual(graph.LOG_SPAN["monad"], 100)
        self.assertEqual(graph.LOG_SPAN["base"], 2000)


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(GDIR, "graph.py"), *args],
                              capture_output=True, text=True, env=env, timeout=240)

    def test_a_chain_without_history_refuses_to_produce_a_depth(self):
        """The load-bearing refusal: no holder set, no depth. Guessing the holder
        set would make every downstream number fiction."""
        r = self.run_cli("--chain", "monad", "--rpc", "https://testnet-rpc.monad.xyz")
        self.assertEqual(r.returncode, 5, r.stderr[:300])
        self.assertIn("Refusing to produce one", r.stderr)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--chain", "base", "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)

    def test_half_a_block_range_exits_2(self):
        r = self.run_cli("--chain", "base", "--from-block", "100")
        self.assertEqual(r.returncode, 2)
        self.assertIn("go together", r.stderr)

    def test_inverted_block_range_exits_2(self):
        r = self.run_cli("--chain", "base", "--from-block", "200", "--to-block", "100")
        self.assertEqual(r.returncode, 2)

    def test_help_explains_the_interval(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        flat = " ".join(r.stdout.split())
        self.assertIn("--require-exact", flat)
        self.assertIn("false precision", flat)


if __name__ == "__main__":
    unittest.main(verbosity=2)
