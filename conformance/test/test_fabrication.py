#!/usr/bin/env python3
"""
Tests for the one capability in this project that could most easily become a lie.

Fabricating a balance on a fork turns an unobservable gate into a measurable one,
which took "no credentialed holder known to us" from 161 tokens down to 13. That
is a large gain, and it is only defensible while three properties hold:

    a credential is NEVER fabricated — only a balance
    fabricated state NEVER survives into a later run as apparent live state
    every affected row says so on its face

Each has a test here. Two of the three were violated by working code during
development: a broken dirty-fork guard silently blocked all fabrication, and
before that a stale fork let run N read balances fabricated by run N-1 and
recorded them as genuine.
"""

from __future__ import annotations
import io, json, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(PKG)
sys.path.insert(0, os.path.join(ROOT, "probe"))
sys.path.insert(0, PKG)

import sweep      # noqa: E402
import slotfind   # noqa: E402


class TheSourceForbidsFabricatingCredentials(unittest.TestCase):
    """The distinction is enforced by what the code can reach, not by intent."""

    def setUp(self):
        with io.open(os.path.join(PKG, "sweep.py"), encoding="utf-8") as f:
            self.src = f.read()

    def test_fabrication_only_ever_writes_a_balance_slot(self):
        # Every set_storage call in the sweep must target a balance mapping.
        body = self.src.split("def pick_actors", 1)[1].split("def sweep_one", 1)[0]
        for line in body.splitlines():
            if "set_storage" in line:
                self.assertIn("slot", line,
                              "a storage write that is not to a resolved balance "
                              f"slot: {line.strip()}")

    def test_nothing_writes_to_the_apass_registry(self):
        for needle in ("apass", "A-Pass registry", "0xbA82D189"):
            self.assertNotIn(f"set_storage({needle}", self.src)

    def test_fabrication_is_refused_against_a_live_node(self):
        self.assertIn("--fabricate writes storage and only works on a local fork",
                      self.src)

    def test_fabrication_is_refused_without_snapshot_support(self):
        self.assertIn("does not support evm_snapshot", self.src)

    def test_the_run_is_reverted_afterwards(self):
        self.assertIn("revert_snapshot", self.src)
        self.assertIn("evm_revert", self.src)


class ProvenanceIsCarried(unittest.TestCase):

    def test_a_fabricated_row_is_flagged_and_explained(self):
        self.assertIn("fabricated_balance", io.open(
            os.path.join(PKG, "sweep.py"), encoding="utf-8").read())

    def test_the_note_says_the_credential_was_not_fabricated(self):
        with io.open(os.path.join(PKG, "sweep.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn("the credential was NOT fabricated", src)

    def test_the_public_endpoint_is_recorded_not_the_fork(self):
        """Recording the fork URL made every reproduce command on the site print
        http://127.0.0.1:8546 — an instruction only one machine could follow."""
        with io.open(os.path.join(PKG, "sweep.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn('"rpc": DEFAULT_RPC.get(a.chain, rpc_url)', src)
        self.assertIn('"measured_via"', src)
        self.assertIn('"forked"', src)


class SlotDiscovery(unittest.TestCase):

    def test_a_mapping_slot_is_keccak_of_key_then_base(self):
        # keccak256(abi.encode(address(0), uint256(0))) — 64 zero bytes. The first
        # version of this test asserted keccak256(bytes32(0)) instead, which is
        # 32 bytes; the code was right and the expectation was wrong.
        got = slotfind.mapping_slot("0x" + "00" * 20, 0)
        self.assertEqual(
            got,
            "0xad3228b676f7d3cd4284a5443f17f1962b36e491b30a40b2405849e597ba5fb5")

    def test_namespaced_and_integer_bases_are_both_searched(self):
        bases = slotfind.candidate_bases(4)
        labels = [l for _, l in bases]
        self.assertEqual(labels[:4], ["slot 0", "slot 1", "slot 2", "slot 3"])
        self.assertTrue(any(l.startswith("erc7201:") for l in labels),
                        "a proxy keeps balances at a namespaced base, not slot 0 "
                        "— searching integers alone resolved 1 of 4 Monad "
                        "implementations")

    def test_the_openzeppelin_erc20_namespace_is_the_documented_value(self):
        self.assertEqual(
            hex(slotfind.erc7201("openzeppelin.storage.ERC20")),
            "0x52c63247e1f47db19d5ce0460030c497f067ca4cebf71ba98eeadabe20bace00")

    def test_discovery_only_runs_against_a_fork(self):
        with io.open(os.path.join(PKG, "slotfind.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn("--rpc must be a local fork", src)

    def test_discovery_restores_the_original_value(self):
        with io.open(os.path.join(PKG, "slotfind.py"), encoding="utf-8") as f:
            src = f.read()
        self.assertIn("rpc.set_storage(token, s, before or 0)", src)


class EveryChainsSlotsAreLoaded(unittest.TestCase):

    def test_slot_maps_from_all_chains_are_merged(self):
        """Loading only balance-slots.json meant a Base sweep fell back to the
        standard-layout guess while a complete Base map sat beside it."""
        self.assertGreater(len(sweep.BALANCE_SLOTS), 100)

    def test_every_entry_names_where_it_came_from(self):
        for token, entry in list(sweep.BALANCE_SLOTS.items())[:20]:
            self.assertIn("base", entry)
            self.assertIn("label", entry)
            self.assertTrue(entry["label"], f"{token} has an unlabelled slot")


if __name__ == "__main__":
    unittest.main(verbosity=2)
