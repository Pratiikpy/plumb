#!/usr/bin/env python3
"""Unit tests for dig.py.

This tool exists to publish zeros. A zero is the most dangerous thing it can say,
because a zero from complete history is a finding and a zero from a partial scan is
noise — and they look identical in a report. Every test below defends that boundary.
"""

from __future__ import annotations
import io, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
DIGDIR = os.path.dirname(HERE)
sys.path.insert(0, DIGDIR)

import dig  # noqa: E402

TOPIC_PAUSED = "0x62e78cea01bee320cd4e420270b5ea74000d11b0c9f74754ebdbfc544b05a258"
TOPIC_FROZEN = "0x7fa523c84ab8d7fc5b72f08b9e46dbbf10c39e119a075b3e317002d14bc9f436"
OURS = "0x" + "11" * 20
OTHER = "0x" + "99" * 20


class FakeRpc:
    """A node that can be told to fail specific chunks."""
    def __init__(self, logs_by_chunk=None, fail_chunks=(), head=1000):
        self.url = "fake://"
        self.logs = logs_by_chunk or {}
        self.fail = set(fail_chunks)
        self.head = head

    def call(self, method, params, timeout=30):
        if method == "eth_blockNumber":
            return {"result": hex(self.head)}
        if method == "eth_getLogs":
            frm = int(params[0]["fromBlock"], 16)
            if frm in self.fail:
                return {"error": {"message": "query exceeds max block range"}}
            return {"result": self.logs.get(frm, [])}
        return {"error": {"message": "unsupported"}}

    def eth_call(self, to, data, frm=None):
        return {"error": {"message": "unsupported"}}


def log(addr, topic, block):
    return {"address": addr, "topics": [topic], "blockNumber": hex(block),
            "transactionHash": "0x" + "ab" * 32}


class Coverage(unittest.TestCase):

    def test_a_failed_chunk_is_counted_and_lowers_coverage(self):
        """A silently dropped chunk turns an unscanned range into a clean zero."""
        rpc_url = "fake://"
        dig.Rpc = lambda url: FakeRpc(fail_chunks={100})  # noqa
        try:
            res = dig.dig(rpc_url, "test", 0, 299, 100, 2)
        finally:
            import importlib
            importlib.reload(dig)

        self.assertEqual(res["chunks"], 3)
        self.assertEqual(res["chunks_failed"], 1)
        self.assertLess(res["coverage"], 1.0)
        self.assertEqual(res["blocks_scanned"], 200)

    def test_full_success_is_exactly_complete_coverage(self):
        dig.Rpc = lambda url: FakeRpc()  # noqa
        try:
            res = dig.dig("fake://", "test", 0, 299, 100, 2)
        finally:
            import importlib
            importlib.reload(dig)

        self.assertEqual(res["chunks_failed"], 0)
        self.assertEqual(res["coverage"], 1.0)
        self.assertEqual(res["blocks_scanned"], 300)

    def test_chunking_covers_the_range_exactly_with_no_gaps_or_overlaps(self):
        seen = []

        class Recorder(FakeRpc):
            def call(self, method, params, timeout=30):
                if method == "eth_getLogs":
                    seen.append((int(params[0]["fromBlock"], 16),
                                 int(params[0]["toBlock"], 16)))
                return super().call(method, params, timeout)

        dig.Rpc = lambda url: Recorder()  # noqa
        try:
            dig.dig("fake://", "test", 10, 255, 100, 1)
        finally:
            import importlib
            importlib.reload(dig)

        seen.sort()
        self.assertEqual(seen[0][0], 10)
        self.assertEqual(seen[-1][1], 255)
        for (_, prev_to), (nxt_from, _) in zip(seen, seen[1:]):
            self.assertEqual(nxt_from, prev_to + 1, "gap or overlap in chunking")


class Attribution(unittest.TestCase):

    def test_hits_outside_the_universe_are_kept_not_dropped(self):
        """They are the positive control: they prove the scan can see these events."""
        dig.Rpc = lambda url: FakeRpc({0: [log(OTHER, TOPIC_PAUSED, 5)]})  # noqa
        try:
            res = dig.dig("fake://", "test", 0, 99, 100, 1)
        finally:
            import importlib
            importlib.reload(dig)

        self.assertEqual(len(res["hits"]), 1)
        self.assertEqual(res["hits"][0]["address"], OTHER.lower())

    def test_a_known_topic_is_decoded_to_its_signature(self):
        dig.Rpc = lambda url: FakeRpc({0: [log(OURS, TOPIC_FROZEN, 3)]})  # noqa
        try:
            res = dig.dig("fake://", "test", 0, 99, 100, 1)
        finally:
            import importlib
            importlib.reload(dig)

        self.assertEqual(res["hits"][0]["event"], "AddressFrozen(address,bool,address)")

    def test_an_unknown_topic_is_labelled_unknown_never_guessed(self):
        dig.Rpc = lambda url: FakeRpc({0: [log(OURS, "0x" + "de" * 32, 3)]})  # noqa
        try:
            res = dig.dig("fake://", "test", 0, 99, 100, 1)
        finally:
            import importlib
            importlib.reload(dig)

        self.assertEqual(res["hits"][0]["event"], "unknown")


class EventTable(unittest.TestCase):

    def test_every_hunted_event_has_a_signature_meaning_and_source(self):
        for topic, meta in dig.ACTIONS.items():
            self.assertRegex(topic, r"^0x[0-9a-f]{64}$")
            for k in ("sig", "means", "source"):
                self.assertTrue(meta.get(k), f"{topic} missing {k}")

    def test_topics_are_unique(self):
        self.assertEqual(len(dig.ACTIONS), len(set(dig.ACTIONS)))

    def test_the_log_span_limits_are_the_measured_ones(self):
        """These were probed against the live endpoints, not assumed. If they drift,
        chunking silently fails and coverage collapses."""
        self.assertEqual(dig.LOG_SPAN["monad"], 100)
        self.assertEqual(dig.LOG_SPAN["base"], 2000)


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(DIGDIR, "dig.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--chain", "base", "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)

    def test_zero_window_exits_2(self):
        r = self.run_cli("--chain", "base", "--window", "0")
        self.assertEqual(r.returncode, 2)

    def test_unknown_chain_without_rpc_exits_2(self):
        r = self.run_cli("--chain", "nosuchchain")
        self.assertEqual(r.returncode, 2)

    def test_help_documents_require_complete(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--require-complete", r.stdout)

    def test_require_complete_exits_7_on_a_bounded_window(self):
        """A window is by definition not full history, so the zero claim must be
        refused even when every chunk in the window succeeded."""
        r = self.run_cli("--chain", "monad", "--window", "300",
                         "--workers", "3", "--require-complete")
        self.assertEqual(r.returncode, 7, r.stderr[:400])
        self.assertIn("not a historical finding", r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
