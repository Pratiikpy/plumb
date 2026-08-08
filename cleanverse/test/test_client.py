#!/usr/bin/env python3
"""
Tests for the Cleanverse client and its request envelope.

This module had no tests, and it is the module that produced both of this
project's retracted findings: a wrong base path ("only 2 of ~40 endpoints
answer") and a wrong body format ("the CVA write path is closed by a role we were
not granted"). In both cases a malformed request of ours became a published claim
about someone else's system.

Everything here runs offline. The point is not to check that Cleanverse is up —
it is to check that we ask correctly, because every wrong claim so far came from
asking wrongly and believing the answer.
"""

from __future__ import annotations
import io, json, os, re, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(PKG)
sys.path.insert(0, PKG)

import crypto                                   # noqa: E402
from client import Cleanverse, UA               # noqa: E402

KEY = "0" * 43 + "="                            # 32 bytes once base64-decoded


class Envelope(unittest.TestCase):
    def test_the_key_is_the_decoded_api_key_not_its_characters(self):
        """Using the 44 characters as the key gives a 44-byte key, which AES
        rejects — and the resulting error looks like a server problem."""
        self.assertEqual(len(crypto.key_bytes(KEY)), 32)

    def test_a_wrong_length_key_is_refused_with_a_reason(self):
        import base64
        with self.assertRaises(ValueError):
            crypto.key_bytes(base64.b64encode(b"eightbyt").decode())

    def test_round_trip_preserves_every_payload_shape(self):
        for payload in ({}, {"chain": "monad"}, {"a": "x" * 15},
                        {"a": "x" * 16}, {"u": "em dash — and 中文"},
                        {"nested": {"rule": {"min_tier": 10}}}):
            self.assertEqual(
                crypto.decrypt(crypto.encrypt(payload, KEY), KEY), payload)

    def test_padding_adds_a_whole_block_when_already_aligned(self):
        """PKCS#5 that skips this is accepted for most lengths and rejected for
        block-aligned ones, which presents as an intermittent server error."""
        self.assertEqual(len(crypto.pad(b"x" * 32)), 48)
        self.assertEqual(len(crypto.pad(b"x" * 31)), 32)

    def test_malformed_ciphertext_raises_rather_than_returning_junk(self):
        for bad in ("", "!!!!", "c2hvcnQ="):
            with self.assertRaises(Exception):
                crypto.decrypt(bad, KEY)

    def test_the_wire_format_is_a_single_data_field(self):
        env = crypto.envelope({"chain": "monad"}, KEY)
        self.assertEqual(list(env), ["data"])
        self.assertIsInstance(env["data"], str)


class RoutingMatchesTheDocumentedList(unittest.TestCase):
    """The encrypted set is a claim about someone else's API, so it is checked
    against the reference rather than trusted to memory."""

    DOCS = os.path.join(os.path.expanduser("~"), "Downloads", "cleanverse.md")

    def test_every_encrypted_endpoint_is_named_in_the_reference(self):
        if not os.path.exists(self.DOCS):
            self.skipTest("local v5.6 reference not present")
        with io.open(self.DOCS, encoding="utf-8") as f:
            docs = f.read()
        i = docs.find("Endpoints with encrypted request bodies")
        self.assertGreater(i, 0, "the encrypted-endpoints section moved")
        block = docs[i:i + 2000]
        listed = set(re.findall(r"(?:POST|GET)\s+(/\S+?)\s+—", block))
        self.assertTrue(listed, "parsed no endpoints out of the reference")
        missing = listed - set(Cleanverse.ENCRYPTED)
        self.assertEqual(
            missing, set(),
            "the reference lists encrypted endpoints the client would send as "
            f"plain JSON: {sorted(missing)}")

    def test_the_plain_validator_reads_are_not_in_the_encrypted_set(self):
        """The reference is explicit that these four take unencrypted bodies.
        Encrypting them would break calls that currently work."""
        for p in ("/validator/is_register", "/validator/rules",
                  "/validator/verify", "/validator/is_paused"):
            self.assertNotIn(p, Cleanverse.ENCRYPTED, p)

    def test_the_one_encrypted_get_is_marked_as_a_get(self):
        """Sending it as POST returns 405 Method Not Allowed — a verb error that
        is easy to read as a permission error."""
        self.assertEqual(set(Cleanverse.ENCRYPTED_GET),
                         {"/atoken/list_my_atokens"})
        self.assertLessEqual(Cleanverse.ENCRYPTED_GET, Cleanverse.ENCRYPTED)

    def test_every_atoken_and_validator_write_is_encrypted(self):
        for p in ("/atoken/launch", "/atoken/register_atoken",
                  "/atoken/add_rule", "/atoken/set_paused",
                  "/validator/register", "/validator/grant",
                  "/generate_apass", "/blacklist/add"):
            self.assertIn(p, Cleanverse.ENCRYPTED, p)


class RequestsAreShapedCorrectly(unittest.TestCase):
    """No network. Each test intercepts _raw and inspects what would be sent."""

    def _capture(self):
        cv = Cleanverse.__new__(Cleanverse)
        cv.app_id, cv.api_key, cv.timeout = "APPTEST", KEY, 5
        cv.host, cv.attempts, cv.creds = None, [], {}
        seen = {}

        def fake(url, headers, body, method="POST"):
            seen.update(url=url, headers=headers, body=body, method=method)
            return 200, {"code": "0000", "data": {"ok": True}}

        cv._raw = fake
        return cv, seen

    def test_an_encrypted_endpoint_is_sent_as_a_data_envelope(self):
        cv, seen = self._capture()
        cv.coop_auto("/atoken/launch", {"chain": "monad"})
        sent = json.loads(seen["body"].decode())
        self.assertEqual(list(sent), ["data"])
        self.assertEqual(crypto.decrypt(sent["data"], KEY), {"chain": "monad"})

    def test_a_plain_endpoint_is_sent_as_plain_json(self):
        cv, seen = self._capture()
        cv.coop_auto("/validator/is_register",
                     {"chain": "monad", "contract_address": "0x00"})
        self.assertEqual(json.loads(seen["body"].decode())["chain"], "monad")

    def test_the_encrypted_get_uses_the_get_verb(self):
        cv, seen = self._capture()
        cv.coop_auto("/atoken/list_my_atokens", {"page": 1})
        self.assertEqual(seen["method"], "GET")

    def test_an_encrypted_post_uses_post(self):
        cv, seen = self._capture()
        cv.coop_auto("/atoken/launch", {})
        self.assertEqual(seen["method"], "POST")

    def test_every_request_sends_a_user_agent(self):
        """No User-Agent means HTTP 403 and a bare "error code: 1010" from the
        gateway, which reads exactly like a permission failure."""
        for path in ("/atoken/launch", "/validator/is_register"):
            cv, seen = self._capture()
            cv.coop_auto(path, {})
            self.assertEqual(seen["headers"].get("User-Agent"), UA, path)

    def test_the_api_id_header_is_always_present(self):
        for path in ("/atoken/launch", "/validator/is_register"):
            cv, seen = self._capture()
            cv.coop_auto(path, {})
            self.assertEqual(seen["headers"].get("api-id"), "APPTEST", path)

    def test_an_encrypted_reply_is_decrypted_in_place(self):
        cv = Cleanverse.__new__(Cleanverse)
        cv.app_id, cv.api_key, cv.timeout = "APPTEST", KEY, 5
        cv.host, cv.attempts, cv.creds = None, [], {}
        cv._raw = lambda *a, **k: (
            200, {"code": "0000", "data": crypto.encrypt({"total": 241}, KEY)})
        ok, payload = cv.coop_enc("/atoken/list_my_atokens", {})
        self.assertTrue(ok)
        self.assertEqual(payload["data"], {"total": 241})

    def test_an_undecryptable_reply_is_surfaced_not_swallowed(self):
        """A response we cannot read is not a response we can reason about."""
        cv = Cleanverse.__new__(Cleanverse)
        cv.app_id, cv.api_key, cv.timeout = "APPTEST", KEY, 5
        cv.host, cv.attempts, cv.creds = None, [], {}
        cv._raw = lambda *a, **k: (200, {"code": "0000", "data": "x" * 64})
        ok, payload = cv.coop_enc("/atoken/list_my_atokens", {})
        self.assertIn("_decrypt_error", payload)


class NoCredentialEverReachesSource(unittest.TestCase):
    def test_this_test_file_contains_no_real_credential(self):
        with io.open(os.path.abspath(__file__), encoding="utf-8") as f:
            src = f.read()
        # Built rather than written literally: spelling the prefix out here made
        # this very file match its own check, which is a test that can only fail.
        needle = "APP" + "20"
        self.assertNotIn(needle, src, "a real app id is in a tracked file")
        self.assertIsNone(re.search(r"CLEANVERSE_API_KEY\s*=\s*\S", src))

    def test_the_fixture_key_is_obviously_a_fixture(self):
        self.assertEqual(set(KEY[:-1]), {"0"})


if __name__ == "__main__":
    unittest.main(verbosity=2)
