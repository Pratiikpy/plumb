#!/usr/bin/env python3
"""Unit tests for cycles.py.

The asymmetry this tool rests on is easy to break and expensive to get wrong:

    "a cycle exists"    -- provable from a partial graph
    "no cycle exists"   -- requires a complete one

Most tests below exist to keep those two from ever being reported the same way.
"""

from __future__ import annotations
import os, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CDIR = os.path.dirname(HERE)
sys.path.insert(0, CDIR)

import cycles  # noqa: E402

A = "0x" + "aa" * 20
B = "0x" + "bb" * 20
C = "0x" + "cc" * 20
D = "0x" + "dd" * 20


class CycleDetection(unittest.TestCase):

    def test_a_two_node_cycle_is_found(self):
        """The canonical shape: a backstop denominated in the thing it backstops."""
        got = cycles.find_cycles({A: {B: 5}, B: {A: 7}})
        self.assertEqual(len(got), 1)
        self.assertEqual(sorted(got[0]), sorted([A, B]))

    def test_a_three_node_cycle_is_found(self):
        got = cycles.find_cycles({A: {B: 1}, B: {C: 1}, C: {A: 1}})
        self.assertEqual(len(got), 1)
        self.assertEqual(len(got[0]), 3)

    def test_an_acyclic_chain_yields_nothing(self):
        self.assertEqual(cycles.find_cycles({A: {B: 1}, B: {C: 1}, C: {D: 1}}), [])

    def test_a_cycle_is_reported_once_not_once_per_rotation(self):
        """A->B->C->A, B->C->A->B and C->A->B->C are one fact, not three."""
        got = cycles.find_cycles({A: {B: 1}, B: {C: 1}, C: {A: 1}})
        self.assertEqual(len(got), 1)

    def test_two_distinct_cycles_are_both_reported(self):
        got = cycles.find_cycles({A: {B: 1}, B: {A: 1}, C: {D: 1}, D: {C: 1}})
        self.assertEqual(len(got), 2)

    def test_max_length_bounds_the_search(self):
        graph = {A: {B: 1}, B: {C: 1}, C: {D: 1}, D: {A: 1}}
        self.assertEqual(cycles.find_cycles(graph, max_len=3), [])
        self.assertEqual(len(cycles.find_cycles(graph, max_len=4)), 1)

    def test_a_self_loop_is_not_treated_as_a_cycle(self):
        """A contract holding its own token is not circular collateral, and the
        pair list never generates it — but assert the detector agrees."""
        self.assertEqual(cycles.find_cycles({A: {A: 5}}), [])

    def test_an_empty_graph_is_handled(self):
        self.assertEqual(cycles.find_cycles({}), [])

    def test_a_dense_graph_does_not_recurse_into_the_stack(self):
        """Iterative DFS: a big universe must not blow the stack and kill the run."""
        nodes = ["0x" + f"{i:040x}" for i in range(40)]
        dense = {n: {m: 1 for m in nodes if m != n} for n in nodes}
        got = cycles.find_cycles(dense, max_len=3)
        self.assertGreater(len(got), 0)


class BalanceReading(unittest.TestCase):

    class Rpc:
        def __init__(self, result):
            self.url = "fake://"
            self.result = result

        def eth_call(self, to, data, frm=None):
            return self.result

    def test_zero_balance_is_zero_not_unreadable(self):
        r = self.Rpc({"result": "0x" + "0" * 64})
        self.assertEqual(cycles.balance_of(r, A, B), 0)

    def test_an_unreadable_pair_is_none_not_zero(self):
        """Collapsing these would turn an unread pair into a confidently absent
        edge, which is exactly what a false 'no cycle' would be built from."""
        r = self.Rpc({"error": {"message": "execution reverted"}})
        self.assertIsNone(cycles.balance_of(r, A, B))

    def test_empty_returndata_is_unreadable_not_zero(self):
        self.assertIsNone(cycles.balance_of(self.Rpc({"result": "0x"}), A, B))

    def test_unparseable_returndata_is_unreadable(self):
        self.assertIsNone(cycles.balance_of(self.Rpc({"result": "0xzz"}), A, B))


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(CDIR, "cycles.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--chain", "monad", "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)

    def test_limit_below_two_exits_2(self):
        r = self.run_cli("--chain", "monad", "--limit", "1")
        self.assertEqual(r.returncode, 2)
        self.assertIn("at least 2", r.stderr)

    def test_max_cycle_below_two_exits_2(self):
        r = self.run_cli("--chain", "monad", "--max-cycle", "1")
        self.assertEqual(r.returncode, 2)

    def test_unknown_chain_exits_2(self):
        r = self.run_cli("--chain", "nosuchchain")
        self.assertEqual(r.returncode, 2)

    def test_help_documents_the_completeness_flag(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--require-complete-graph", r.stdout)
        self.assertIn("present or absent", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
