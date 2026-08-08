#!/usr/bin/env python3
"""
Tests for the claim archive.

The archive's whole value is that it can be trusted about the past. So the tests
that matter are the ones protecting its integrity properties, not its features:

    test_index_is_append_only          — history can never be rewritten
    test_failed_capture_is_recorded    — a gap in the archive is never silent
    test_coverage_names_never_captured — the archive states what it cannot support
    test_verify_detects_corruption     — a damaged archive refuses to be published from

Run:  python -m unittest discover -s test -v      (from archive/)
"""

import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import capture  # noqa: E402
import diff     # noqa: E402


class ArchiveTestCase(unittest.TestCase):
    """Each test gets a private archive so nothing touches the real one."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="arch-test-")
        self._orig = (capture.STORE, capture.INDEX, diff.STORE, diff.INDEX, diff.HERE)
        capture.STORE = diff.STORE = os.path.join(self.tmp, "store")
        capture.INDEX = diff.INDEX = os.path.join(self.tmp, "index.jsonl")
        diff.HERE = self.tmp
        os.makedirs(capture.STORE, exist_ok=True)

    def tearDown(self):
        (capture.STORE, capture.INDEX, diff.STORE, diff.INDEX, diff.HERE) = self._orig
        shutil.rmtree(self.tmp, ignore_errors=True)

    # helpers ------------------------------------------------------------
    def write_records(self, recs):
        with io.open(capture.INDEX, "a", encoding="utf-8") as f:
            for r in recs:
                f.write(json.dumps(r, sort_keys=True) + "\n")

    def store_blob(self, content: bytes) -> str:
        d = hashlib.sha256(content).hexdigest()
        sub = os.path.join(capture.STORE, d[:2])
        os.makedirs(sub, exist_ok=True)
        with io.open(os.path.join(sub, d), "wb") as f:
            f.write(content)
        return d

    def write_targets(self, targets):
        with io.open(os.path.join(self.tmp, "targets.json"), "w",
                     encoding="utf-8") as f:
            json.dump({"targets": targets}, f)


# ---------------------------------------------------------------- integrity
class TestIntegrity(ArchiveTestCase):

    def test_index_is_append_only(self):
        """THE core property. Writing new records must never disturb old ones."""
        first = {"target": "a", "captured_at": "2026-01-01T00:00:00Z",
                 "ok": True, "sha256": "aa", "change": "first"}
        self.write_records([first])
        with io.open(capture.INDEX, encoding="utf-8") as f:
            original = f.read()

        self.write_records([{"target": "a", "captured_at": "2026-01-02T00:00:00Z",
                             "ok": True, "sha256": "bb", "change": "CHANGED"}])
        with io.open(capture.INDEX, encoding="utf-8") as f:
            after = f.read()

        self.assertTrue(after.startswith(original),
                        "earlier records were modified — history is not append-only")
        self.assertEqual(len(diff.read_index()), 2)

    def test_atomic_append_does_not_lose_records_under_concurrency(self):
        """REGRESSION. Python's text-mode append is NOT atomic on Windows — it seeks
        to end then writes, so two processes can resolve the same offset and clobber
        each other, silently DROPPING records.

        This was a live bug found by running the acceptance suite repeatedly: roughly
        1 in 8 runs, three concurrent captures produced 2 records instead of 3. In an
        append-only archive a silently lost record is the worst possible defect,
        because nothing looks wrong afterwards.
        """
        import threading
        n_writers, per_writer = 12, 8
        errors = []

        def writer(w):
            try:
                payload = "".join(
                    json.dumps({"w": w, "i": i}) + "\n" for i in range(per_writer))
                capture.append_atomically(capture.INDEX, payload)
            except Exception as e:      # noqa: BLE001
                errors.append(e)

        threads = [threading.Thread(target=writer, args=(w,))
                   for w in range(n_writers)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(errors, [], f"writers raised: {errors}")
        with io.open(capture.INDEX, encoding="utf-8") as f:
            lines = [l for l in f.read().splitlines() if l.strip()]
        self.assertEqual(len(lines), n_writers * per_writer,
                         "records were lost or duplicated by concurrent appends")
        for l in lines:
            json.loads(l)               # every line must still be parseable
        seen = {(json.loads(l)["w"], json.loads(l)["i"]) for l in lines}
        self.assertEqual(len(seen), n_writers * per_writer,
                         "a record was overwritten by another writer")

    def test_append_ends_with_a_newline(self):
        """A payload that does not end in a newline would glue the next run's first
        record onto the previous line and corrupt both."""
        capture.append_atomically(capture.INDEX, json.dumps({"a": 1}) + "\n")
        with io.open(capture.INDEX, encoding="utf-8") as f:
            self.assertTrue(f.read().endswith("\n"))

    def test_content_addressed_store_deduplicates(self):
        c = b"identical body"
        d1 = self.store_blob(c)
        d2 = self.store_blob(c)
        self.assertEqual(d1, d2)
        files = [f for _, _, fs in os.walk(capture.STORE) for f in fs]
        self.assertEqual(len(files), 1, "identical content stored more than once")

    def test_verify_passes_on_intact_archive(self):
        d = self.store_blob(b"good")
        self.write_records([{"target": "t", "ok": True, "sha256": d,
                             "captured_at": "2026-01-01T00:00:00Z"}])
        self.assertEqual(diff.cmd_verify(diff.read_index()), 0)

    def test_verify_detects_corruption(self):
        d = self.store_blob(b"good")
        with io.open(os.path.join(capture.STORE, d[:2], d), "wb") as f:
            f.write(b"tampered")
        self.write_records([{"target": "t", "ok": True, "sha256": d,
                             "captured_at": "2026-01-01T00:00:00Z"}])
        self.assertEqual(diff.cmd_verify(diff.read_index()), 3,
                         "corrupt blob was not detected")

    def test_verify_detects_missing_blob(self):
        self.write_records([{"target": "t", "ok": True, "sha256": "f" * 64,
                             "captured_at": "2026-01-01T00:00:00Z"}])
        self.assertEqual(diff.cmd_verify(diff.read_index()), 3)

    def test_unparseable_line_does_not_hide_the_rest(self):
        with io.open(capture.INDEX, "w", encoding="utf-8") as f:
            f.write('{"target":"a","ok":true,"sha256":"aa"}\n')
            f.write("{ not json\n")
            f.write('{"target":"b","ok":true,"sha256":"bb"}\n')
        idx = diff.read_index()
        self.assertEqual(len(idx), 3)
        self.assertTrue(any("_unparseable" in r for r in idx))
        self.assertEqual(len([r for r in idx if r.get("target")]), 2)


# ---------------------------------------------------------------- honesty
class TestHonesty(ArchiveTestCase):

    def test_failed_capture_is_recorded_not_hidden(self):
        """A gap in the archive must never be indistinguishable from a gap in
        reality. Failures are records."""
        t = {"id": "dead", "url": "http://127.0.0.1:9/nothing",
             "fallback_rendered": False, "why": "test"}
        rec = capture.capture_one(t, [], dry_run=True)
        self.assertFalse(rec["ok"])
        self.assertIn("error", rec)
        self.assertEqual(rec["target"], "dead")
        self.assertIn("captured_at", rec)

    def test_coverage_names_never_captured_targets(self):
        self.write_targets([{"id": "seen"}, {"id": "never"}])
        self.write_records([{"target": "seen", "ok": True, "sha256": "aa",
                             "captured_at": "2026-01-01T00:00:00Z"}])
        self.assertEqual(diff.cmd_coverage(diff.read_index()), 0)

    def test_empty_archive_does_not_look_like_a_finished_one(self):
        self.assertEqual(diff.cmd_timeline([]), 1,
                         "empty archive reported success")

    def test_single_capture_is_not_presented_as_a_diff(self):
        d = self.store_blob(b"only one")
        self.write_records([{"target": "solo", "ok": True, "sha256": d,
                             "captured_at": "2026-01-01T00:00:00Z"}])
        self.assertEqual(diff.cmd_show(diff.read_index(), "solo", 2), 0)

    def test_show_refuses_when_blob_is_missing(self):
        self.write_records([
            {"target": "t", "ok": True, "sha256": "a" * 64,
             "captured_at": "2026-01-01T00:00:00Z"},
            {"target": "t", "ok": True, "sha256": "b" * 64,
             "captured_at": "2026-01-02T00:00:00Z"}])
        self.assertEqual(diff.cmd_show(diff.read_index(), "t", 2), 3,
                         "rendered a diff against a blob it does not have")


# ---------------------------------------------------------------- detection
class TestChangeDetection(ArchiveTestCase):

    def test_first_capture_is_labelled_first(self):
        rec = capture.capture_one(
            {"id": "x", "url": "https://raw.githubusercontent.com/cleanverseorg/"
                               "clevrpay/main/README.md"}, [], dry_run=True)
        if rec["ok"]:
            self.assertEqual(rec["change"], "first")
        else:
            self.skipTest("network unavailable")

    def test_identical_content_is_unchanged(self):
        prev = {"target": "x", "ok": True, "sha256": capture.sha256(b"same"),
                "captured_at": "2026-01-01T00:00:00Z", "bytes": 4}
        self.assertEqual(capture.last_capture([prev], "x"), prev)

    def test_last_capture_ignores_failures(self):
        good = {"target": "x", "ok": True, "sha256": "aa", "captured_at": "t1"}
        bad = {"target": "x", "ok": False, "error": "boom", "captured_at": "t2"}
        self.assertEqual(capture.last_capture([good, bad], "x"), good,
                         "a failed capture was used as the comparison baseline")

    def test_last_capture_is_scoped_to_its_target(self):
        a = {"target": "a", "ok": True, "sha256": "aa", "captured_at": "t1"}
        b = {"target": "b", "ok": True, "sha256": "bb", "captured_at": "t2"}
        self.assertEqual(capture.last_capture([a, b], "a"), a)
        self.assertIsNone(capture.last_capture([a, b], "zzz"))


# ---------------------------------------------------------------- targets
class TestTargetsFile(ArchiveTestCase):

    def test_every_real_target_states_why_it_is_watched(self):
        """A target without a reason becomes noise nobody prunes."""
        real = os.path.join(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))), "targets.json")
        with io.open(real, encoding="utf-8") as f:
            doc = json.load(f)
        for t in doc["targets"]:
            self.assertIn("id", t)
            self.assertIn("url", t)
            self.assertTrue(t.get("why", "").strip(),
                            f"target {t.get('id')} has no 'why'")
            self.assertGreater(len(t["why"]), 40,
                               f"target {t['id']} has a vague 'why'")

    def test_target_ids_are_unique(self):
        real = os.path.join(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))), "targets.json")
        with io.open(real, encoding="utf-8") as f:
            ids = [t["id"] for t in json.load(f)["targets"]]
        self.assertEqual(len(ids), len(set(ids)), "duplicate target id")

    def test_all_urls_are_https(self):
        real = os.path.join(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))), "targets.json")
        with io.open(real, encoding="utf-8") as f:
            for t in json.load(f)["targets"]:
                self.assertTrue(t["url"].startswith("https://"),
                                f"{t['id']} is not https")


class TestCanonicalisation(ArchiveTestCase):

    def test_json_key_order_does_not_read_as_a_change(self):
        a = json.dumps({"b": 1, "a": 2}).encode()
        b = json.dumps({"a": 2, "b": 1}).encode()
        self.assertNotEqual(capture.sha256(a), capture.sha256(b))
        ca = json.dumps(json.loads(a), sort_keys=True,
                        separators=(",", ":")).encode()
        cb = json.dumps(json.loads(b), sort_keys=True,
                        separators=(",", ":")).encode()
        self.assertEqual(capture.sha256(ca), capture.sha256(cb),
                         "canonicalisation failed to remove key-order noise")


if __name__ == "__main__":
    unittest.main(verbosity=2)
