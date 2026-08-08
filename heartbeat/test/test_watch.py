#!/usr/bin/env python3
"""Unit tests for watch.py.

A dead-man indexer's whole output is an accusation of silence. The three ways it can
be wrong all produce a confident false alarm about a named party:

  1. alarming with no established cadence
  2. blaming an asset for a gap in OUR observation
  3. losing an observation and inventing the silence that follows
"""

from __future__ import annotations
import io, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
WDIR = os.path.dirname(HERE)
sys.path.insert(0, WDIR)

import watch  # noqa: E402

TOK = "0x" + "11" * 20
DAY = 86400


def beat(ts, supply, token=TOK, symbol="TEST"):
    return {"ts": ts, "block": ts, "chain": "test", "token": token,
            "symbol": symbol, "signals": {"totalSupply": supply}}


class NoAlarmWithoutBaseline(unittest.TestCase):

    def test_a_single_observation_never_alarms(self):
        rep = watch.analyse([beat(0, 100)], min_beats=3, now=999 * DAY)
        a = rep["assets"][0]
        self.assertEqual(a["state"], "NO_BASELINE")
        self.assertEqual(rep["tally"].get("OVERDUE", 0), 0)

    def test_two_pulses_are_not_enough_when_three_are_required(self):
        beats = [beat(0, 100), beat(DAY, 101), beat(2 * DAY, 102)]
        rep = watch.analyse(beats, min_beats=3, now=100 * DAY)
        self.assertEqual(rep["assets"][0]["state"], "NO_BASELINE")

    def test_no_baseline_says_the_silence_is_unmeasured_not_overdue(self):
        rep = watch.analyse([beat(0, 100)], min_beats=3, now=999 * DAY)
        self.assertIn("unmeasured", rep["assets"][0]["detail"])

    def test_observations_without_change_produce_no_pulses(self):
        """Us looking is not the asset acting. A flat value is not a heartbeat."""
        beats = [beat(i * DAY, 100) for i in range(10)]
        rep = watch.analyse(beats, min_beats=3, now=10 * DAY)
        self.assertEqual(rep["assets"][0]["pulses"], 0)
        self.assertEqual(rep["assets"][0]["state"], "NO_BASELINE")


class OurGapIsNotTheirSilence(unittest.TestCase):

    def test_a_gap_in_our_watching_is_reported_as_ours(self):
        # Regular daily pulses, then we stopped observing for a year.
        beats = [beat(i * DAY, 100 + i) for i in range(6)]
        rep = watch.analyse(beats, min_beats=3, now=400 * DAY)
        a = rep["assets"][0]
        self.assertEqual(a["state"], "COVERAGE_GAP")
        self.assertIn("may be ours", a["detail"])
        self.assertEqual(rep["tally"].get("OVERDUE", 0), 0)

    def test_overdue_only_when_we_were_actually_watching(self):
        # Daily pulses for 5 days, then observations continue but the value stops
        # changing — that is real silence, and we were present for it.
        beats = [beat(i * DAY, 100 + i) for i in range(6)]
        beats += [beat((6 + i) * DAY, 105) for i in range(6)]
        now = 11 * DAY + 60
        rep = watch.analyse(beats, min_beats=3, now=now)
        a = rep["assets"][0]
        self.assertEqual(a["state"], "OVERDUE")
        self.assertGreater(a["silent_seconds"], a["cadence_seconds"] * 2)


class AlarmIsAMeasurementNotAVerdict(unittest.TestCase):

    def test_overdue_text_makes_no_claim_about_why(self):
        beats = [beat(i * DAY, 100 + i) for i in range(6)]
        beats += [beat((6 + i) * DAY, 105) for i in range(6)]
        rep = watch.analyse(beats, min_beats=3, now=11 * DAY + 60)
        d = rep["assets"][0]["detail"]
        self.assertIn("makes no claim about why", d)
        for word in ("default", "fraud", "insolvent", "scam", "failed"):
            self.assertNotIn(word, d.lower())

    def test_a_healthy_asset_is_beating(self):
        beats = [beat(i * DAY, 100 + i) for i in range(8)]
        rep = watch.analyse(beats, min_beats=3, now=7 * DAY + 100)
        self.assertEqual(rep["assets"][0]["state"], "BEATING")

    def test_cadence_uses_the_median_so_one_outage_does_not_reset_it(self):
        # Daily, then a single 30-day gap, then daily again.
        ts, supply, beats = 0, 100, []
        for gap in (DAY, DAY, DAY, 30 * DAY, DAY, DAY, DAY):
            beats.append(beat(ts, supply))
            ts += gap
            supply += 1
        beats.append(beat(ts, supply))
        rep = watch.analyse(beats, min_beats=3, now=ts + 60)
        self.assertEqual(rep["assets"][0]["cadence_seconds"], DAY,
                         "one long outage must not become the new normal")


class StateIntegrity(unittest.TestCase):

    def test_append_is_durable_and_ordered(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "beats.jsonl")
            for i in range(25):
                watch.append_beat(p, beat(i * DAY, 100 + i))
            got = watch.read_beats(p)
            self.assertEqual(len(got), 25)
            self.assertEqual([g["ts"] for g in got], [i * DAY for i in range(25)])

    def test_a_corrupt_record_is_reported_not_silently_skipped(self):
        """Silently skipping a bad line turns a damaged history into a clean one."""
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "beats.jsonl")
            watch.append_beat(p, beat(0, 100))
            with io.open(p, "a", encoding="utf-8") as f:
                f.write("{not json\n")
            watch.append_beat(p, beat(DAY, 101))

            got = watch.read_beats(p)
            self.assertEqual(len(got), 3)
            rep = watch.analyse(got, min_beats=3, now=2 * DAY)
            self.assertEqual(rep["corrupt_records"], 1)

    def test_reading_a_missing_state_file_is_empty_not_an_error(self):
        self.assertEqual(watch.read_beats("/nonexistent/beats.jsonl"), [])

    def test_multiple_assets_are_tracked_independently(self):
        other = "0x" + "22" * 20
        beats = [beat(i * DAY, 100 + i) for i in range(8)]
        beats += [beat(i * DAY, 500, token=other, symbol="FLAT") for i in range(8)]
        rep = watch.analyse(beats, min_beats=3, now=7 * DAY + 100)
        states = {a["token"]: a["state"] for a in rep["assets"]}
        self.assertEqual(states[TOK], "BEATING")
        self.assertEqual(states[other], "NO_BASELINE")


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(WDIR, "watch.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_no_mode_exits_2(self):
        r = self.run_cli()
        self.assertEqual(r.returncode, 2)

    def test_min_beats_below_two_exits_2(self):
        r = self.run_cli("--report", "--min-beats", "1")
        self.assertEqual(r.returncode, 2)
        self.assertIn("two pulses", r.stderr)

    def test_report_with_no_history_exits_2_and_explains_why(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_cli("--report", "--state", os.path.join(d, "none.jsonl"))
            self.assertEqual(r.returncode, 2)
            self.assertIn("elapsed time", r.stderr)

    def test_observe_against_a_dead_rpc_exits_4_and_writes_nothing(self):
        """Recording a false silence into an append-only file cannot be undone."""
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "beats.jsonl")
            r = self.run_cli("--observe", "--chain", "monad",
                             "--rpc", "http://127.0.0.1:9", "--state", p)
            self.assertEqual(r.returncode, 4)
            self.assertFalse(os.path.exists(p), "wrote state from a dead RPC")

    def test_alarm_flag_is_documented(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--alarm-on-silence", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
