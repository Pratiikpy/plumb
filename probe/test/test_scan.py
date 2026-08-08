#!/usr/bin/env python3
"""
Tests for scan.py.

The most important test in this file is test_never_decorative_without_positive_control.
Everything this project publishes rests on that invariant: we may never call a gate
decorative unless we have proved the gate is observable at all. If that test ever fails,
the tool is unsafe to publish from.

Run:  python -m unittest discover -s test -v      (from probe/)
"""

import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scan  # noqa: E402


# --------------------------------------------------------------------- fakes
class FakeRpc:
    """Scriptable RPC. Each entry in `script` maps a call-shape to a response."""

    def __init__(self, total_supply=1000, balances=None, transfers=None,
                 allow_set_storage=True):
        self.total_supply = total_supply
        self.balances = balances or {}
        self.transfers = transfers or {}
        self.allow_set_storage = allow_set_storage
        self.set_storage_calls = []

    def set_storage(self, addr, slot, value):
        self.set_storage_calls.append((addr, slot, value))
        if self.allow_set_storage:
            for h, s in scan.BALANCE_SLOT.items():
                if s == slot:
                    self.balances[h.lower()] = value
            return True
        return False

    def eth_call(self, to, data, frm=None):
        if data.startswith(scan.SEL["totalSupply"]):
            if self.total_supply is None:
                return {"error": {"message": "no such contract"}}
            return {"result": hex(self.total_supply)}
        if data.startswith(scan.SEL["balanceOf"]):
            who = "0x" + data[-40:]
            return {"result": hex(self.balances.get(who.lower(), 0))}
        if data.startswith(scan.SEL["transfer"]):
            to_addr = "0x" + data[10:74][-40:]
            outcome = self.transfers.get(to_addr.lower(), "allow")
            if outcome == "allow":
                return {"result": "0x" + "0" * 63 + "1"}
            return {"error": {"message": "execution reverted", "data": outcome}}
        return {"error": {"message": "unexpected call"}}


NO_PASS_L = scan.NO_PASS.lower()
H0 = scan.KNOWN_HOLDERS[0].lower()
H1 = scan.KNOWN_HOLDERS[1].lower()
NOAPASS_REVERT = "0xa6725971" + "0" * 24 + scan.NO_PASS[2:].lower()


# --------------------------------------------------------------------- decoding
class TestRefusalDecoding(unittest.TestCase):

    def test_known_selector_decodes_to_signature(self):
        sel, text = scan.decode_refusal(NOAPASS_REVERT)
        self.assertEqual(sel, "0xa6725971")
        self.assertIn("NoAPass(address)", text)

    def test_address_argument_is_extracted(self):
        _, text = scan.decode_refusal(NOAPASS_REVERT)
        self.assertIn("a1", text.lower())

    def test_unknown_selector_is_never_guessed(self):
        sel, text = scan.decode_refusal("0xdeadbeef" + "0" * 64)
        self.assertEqual(sel, "0xdeadbeef")
        self.assertIn("UNKNOWN", text)

    def test_empty_returndata_is_reported_honestly(self):
        _, text = scan.decode_refusal(None)
        self.assertIn("without returndata", text)

    def test_no_argument_error_decodes_without_arg(self):
        sel, text = scan.decode_refusal("0xc8fb0862")
        self.assertEqual(sel, "0xc8fb0862")
        self.assertIn("TokenNotTransferable()", text)
        self.assertNotIn("arg:", text)


class TestRevertExtraction(unittest.TestCase):
    """Nodes disagree about where revert data lives. All shapes must work."""

    def test_flat_data_field(self):
        self.assertEqual(scan.revert_data({"error": {"data": NOAPASS_REVERT}}),
                         NOAPASS_REVERT)

    def test_nested_data_field(self):
        r = {"error": {"data": {"data": NOAPASS_REVERT}}}
        self.assertEqual(scan.revert_data(r), NOAPASS_REVERT)

    def test_selector_embedded_in_message(self):
        r = {"error": {"message": f'execution reverted, data: "{NOAPASS_REVERT}"'}}
        self.assertEqual(scan.revert_data(r), NOAPASS_REVERT)

    def test_no_revert_data_returns_none(self):
        self.assertIsNone(scan.revert_data({"error": {"message": "out of gas"}}))


class TestEncoding(unittest.TestCase):

    def test_address_is_left_padded_to_32_bytes(self):
        e = scan.enc_addr("0x00000000000000000000000000000000000000A1")
        self.assertEqual(len(e), 64)
        self.assertTrue(e.endswith("a1"))

    def test_uint_is_left_padded_to_32_bytes(self):
        self.assertEqual(len(scan.enc_uint(1)), 64)
        self.assertTrue(scan.enc_uint(255).endswith("ff"))


# --------------------------------------------------------------------- verdicts
class TestVerdicts(unittest.TestCase):

    def test_zero_supply_is_reported_as_no_supply_not_as_a_gate_claim(self):
        rpc = FakeRpc(total_supply=0)
        r = scan.scan_token(rpc, "monad", "DEAD", "0xtok")
        self.assertEqual(r["verdict"], "NO_SUPPLY")
        self.assertEqual(r["vectors"], {})

    def test_unreachable_token_is_reported_as_unreachable(self):
        rpc = FakeRpc(total_supply=None)
        r = scan.scan_token(rpc, "monad", "GHOST", "0xtok")
        self.assertEqual(r["verdict"], "UNREACHABLE")

    def test_enforcing_when_uncredentialed_recipient_refused(self):
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6},
                      transfers={NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "GOOD", "0xtok")
        self.assertEqual(r["verdict"], "ENFORCING")
        self.assertEqual(r["vectors"]["V1_positive_control"]["outcome"], "ALLOWED")
        self.assertEqual(r["vectors"]["V2_to_uncredentialed"]["outcome"], "REFUSED")

    def test_decorative_only_when_positive_control_passed(self):
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6}, transfers={})
        r = scan.scan_token(rpc, "monad", "OPEN", "0xtok")
        self.assertEqual(r["verdict"], "DECORATIVE")
        self.assertEqual(r["vectors"]["V1_positive_control"]["outcome"], "ALLOWED")

    def test_gate_not_observable_when_positive_control_fails(self):
        """The load-bearing case. If the control we expect to pass does not, we make
        NO claim about the gate — not 'enforcing', and above all not 'decorative'."""
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6},
                      transfers={H1: NOAPASS_REVERT, NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "OPAQUE", "0xtok")
        self.assertEqual(r["verdict"], "GATE_NOT_OBSERVABLE")
        self.assertIn("positive control failed", " ".join(r["notes"]))

    def test_never_decorative_without_positive_control(self):
        """THE INVARIANT. Exhaustive over every combination of V1/V2 outcomes:
        DECORATIVE may only ever appear when the positive control passed."""
        for v1_refused in (True, False):
            for v2_refused in (True, False):
                tr = {}
                if v1_refused:
                    tr[H1] = NOAPASS_REVERT
                if v2_refused:
                    tr[NO_PASS_L] = NOAPASS_REVERT
                rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6}, transfers=tr)
                r = scan.scan_token(rpc, "monad", "X", "0xtok")
                if r["verdict"] == "DECORATIVE":
                    self.assertFalse(
                        v1_refused,
                        "DECORATIVE was reported while the positive control failed")


class TestFabrication(unittest.TestCase):

    def test_no_fabrication_unless_explicitly_requested(self):
        rpc = FakeRpc(balances={}, transfers={NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "T", "0xtok", fabricate=False)
        self.assertEqual(rpc.set_storage_calls, [])
        self.assertEqual(r["verdict"], "GATE_NOT_OBSERVABLE")

    def test_fabrication_enables_positive_control_and_is_disclosed(self):
        rpc = FakeRpc(balances={}, transfers={NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "T", "0xtok", fabricate=True)
        self.assertTrue(rpc.set_storage_calls)
        self.assertTrue(r.get("fabricated_balance"))
        self.assertIn("fabricated", " ".join(r["notes"]))
        self.assertIn("credentials were NOT fabricated", " ".join(r["notes"]))
        self.assertEqual(r["verdict"], "ENFORCING")

    def test_failed_fabrication_yields_no_claim(self):
        rpc = FakeRpc(balances={}, transfers={}, allow_set_storage=False)
        r = scan.scan_token(rpc, "monad", "T", "0xtok", fabricate=True)
        self.assertEqual(r["verdict"], "GATE_NOT_OBSERVABLE")


class TestPolicyCrossCheck(unittest.TestCase):
    """Policy.canTransfer is asked independently of the token so the two answers can
    be compared. A disagreement is a finding, so it must never be swallowed."""

    class PolicyRpc:
        def __init__(self, allow_map):
            self.allow_map = allow_map

        def eth_call(self, to, data, frm=None):
            if data.startswith(scan.SEL["canTransfer"]):
                recip = "0x" + data[10 + 128:10 + 192][-40:]
                if self.allow_map.get(recip.lower(), True):
                    return {"result": "0x" + "0" * 63 + "1"}
                return {"error": {"message": "reverted", "data": NOAPASS_REVERT}}
            return {"error": {"message": "unexpected"}}

    def test_policy_allow_is_reported(self):
        r = scan.policy_can_transfer(self.PolicyRpc({}), "0xtok", H0, H1, 1)
        self.assertEqual(r["outcome"], "ALLOWED")

    def test_policy_refusal_is_decoded(self):
        rpc = self.PolicyRpc({NO_PASS_L: False})
        r = scan.policy_can_transfer(rpc, "0xtok", H0, scan.NO_PASS, 1)
        self.assertEqual(r["outcome"], "REFUSED")
        self.assertIn("NoAPass", r["refusal"])

    def test_disagreement_between_token_and_policy_is_recorded(self):
        """Token refuses, Policy allows — must be surfaced, not hidden."""
        class Mixed(FakeRpc):
            def eth_call(self, to, data, frm=None):
                if data.startswith(scan.SEL["canTransfer"]):
                    return {"result": "0x" + "0" * 63 + "1"}   # Policy: allow
                if data.startswith(scan.SEL["getAPassData"]):
                    return {"result": "0x" + "0" * 64 * 10}
                return super().eth_call(to, data, frm)
        rpc = Mixed(balances={H0: 10 ** 6, H1: 10 ** 6},
                    transfers={NO_PASS_L: NOAPASS_REVERT})   # token: refuse
        r = scan.scan_token(rpc, "monad", "MIX", "0xtok")
        self.assertTrue(r.get("token_policy_disagree"))
        self.assertIn("DISCREPANCY", " ".join(r["notes"]))

    def test_agreement_produces_no_discrepancy_flag(self):
        class Agree(FakeRpc):
            def eth_call(self, to, data, frm=None):
                if data.startswith(scan.SEL["canTransfer"]):
                    recip = "0x" + data[10 + 128:10 + 192][-40:]
                    if recip.lower() == NO_PASS_L:
                        return {"error": {"message": "r", "data": NOAPASS_REVERT}}
                    return {"result": "0x" + "0" * 63 + "1"}
                if data.startswith(scan.SEL["getAPassData"]):
                    return {"result": "0x" + "0" * 64 * 10}
                return super().eth_call(to, data, frm)
        rpc = Agree(balances={H0: 10 ** 6, H1: 10 ** 6},
                    transfers={NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "AGREE", "0xtok")
        self.assertFalse(r.get("token_policy_disagree"))


class TestApassDecoding(unittest.TestCase):
    """The credential struct is read on-chain rather than from an API that is
    currently returning HTTP 500 in production."""

    @staticmethod
    def _struct(status, tier, sub_tier, group_ascii, subgroup_ascii, expiry, kyc_zero):
        def w(n):
            return format(n, "x").rjust(64, "0")

        def a(s):
            return s.encode().hex().ljust(64, "0")
        return ("0x" + w(status) + w(tier) + w(sub_tier) + a(group_ascii)
                + a(subgroup_ascii) + w(expiry) + w(0) + w(0)
                + ("0" * 64 if kyc_zero else "f" * 64) + w(0))

    class R:
        def __init__(self, res):
            self.res = res

        def eth_call(self, to, data, frm=None):
            return self.res

    def test_full_record_decodes(self):
        raw = self._struct(1, 20, 9, "", "CD", 1863690034, False)
        d = scan.apass_data(self.R({"result": raw}), H0)
        self.assertTrue(d["present"])
        self.assertEqual((d["status"], d["tier"], d["sub_tier"]), (1, 20, 9))
        self.assertEqual(d["sub_group"], "CD")
        self.assertEqual(d["expiry"], 1863690034)
        self.assertFalse(d["kyc_hash_is_zero"])

    def test_zero_kyc_hash_is_detected(self):
        raw = self._struct(1, 5, 0, "", "", 0, True)
        d = scan.apass_data(self.R({"result": raw}), H0)
        self.assertTrue(d["kyc_hash_is_zero"],
                        "a credential with no KYC behind it was not flagged")

    def test_short_return_is_not_treated_as_a_credential(self):
        d = scan.apass_data(self.R({"result": "0x" + "0" * 64}), H0)
        self.assertFalse(d["present"])
        self.assertIn("short return", d.get("note", ""))

    def test_revert_is_reported_not_swallowed(self):
        d = scan.apass_data(self.R({"error": {"message": "execution reverted"}}), H0)
        self.assertFalse(d["present"])
        self.assertIn("error", d)


INSUFF_REVERT = "0xe450d38c" + "0" * 192


class TestPreflight(unittest.TestCase):
    """Three conditions look identical downstream and mean completely different
    things. Conflating RESTRICTED with 'contracts absent' would have produced a
    confident, wrong claim about Cleanverse's deployments on three chains."""

    class R:
        def __init__(self, chainid=None, call_ok=True):
            self.chainid, self.call_ok = chainid, call_ok

        def call(self, method, params, timeout=30):
            if method == "eth_chainId":
                if self.chainid is None:
                    return {"error": {"message": "rpc unreachable"}}
                return {"result": hex(self.chainid)}
            return {"error": {"message": "unexpected"}}

        def eth_call(self, to, data, frm=None):
            if self.call_ok:
                return {"result": "0x"}
            return {"error": {"message": "method eth_call is not available"}}

    def test_down_when_chainid_fails(self):
        h = scan.preflight(self.R(chainid=None))
        self.assertEqual(h["state"], "DOWN")
        self.assertNotIn("chain_id", h)

    def test_restricted_when_metadata_works_but_eth_call_does_not(self):
        h = scan.preflight(self.R(chainid=11155111, call_ok=False))
        self.assertEqual(h["state"], "RESTRICTED")
        self.assertEqual(h["chain_id"], 11155111)
        self.assertIn("eth_call", h["detail"])

    def test_healthy_when_both_work(self):
        h = scan.preflight(self.R(chainid=10143, call_ok=True))
        self.assertEqual(h["state"], "HEALTHY")
        self.assertEqual(h["chain_id"], 10143)


class TestMechanicalVsCompliance(unittest.TestCase):
    """A positive control that failed because the sender held nothing has told us
    nothing about the gate. Conflating the two was a real bug: CWUSD was reported
    GATE_NOT_OBSERVABLE when the sender simply had no balance."""

    def test_mechanical_selector_is_recognised(self):
        self.assertTrue(scan.is_mechanical("0xe450d38c"))

    def test_compliance_selector_is_not_mechanical(self):
        self.assertFalse(scan.is_mechanical("0xa6725971"))

    def test_unknown_selector_is_never_assumed_mechanical(self):
        """Assuming unknown == mechanical would let an unrecognised compliance error
        silently license a verdict."""
        self.assertFalse(scan.is_mechanical("0xdeadbeef"))
        self.assertFalse(scan.is_mechanical(None))
        self.assertFalse(scan.is_mechanical(""))

    def test_every_lexicon_entry_declares_a_kind(self):
        for sel, e in scan.LEXICON.items():
            if sel.startswith("0x"):
                # "registration" is a third kind: the engine declining to rule on a
                # token at all, which is neither a compliance decision nor a
                # mechanical failure. Collapsing it into either would misreport an
                # unregistered token.
                self.assertIn(e.get("kind"),
                              {"compliance", "mechanical", "registration", "unidentified"},
                              f"{sel} has no valid kind")

    def test_retry_fires_after_a_mechanical_failure(self):
        class Mech(FakeRpc):
            def __init__(self, **kw):
                super().__init__(**kw)
                self.transfer_calls = 0

            def eth_call(self, to, data, frm=None):
                if data.startswith(scan.SEL["transfer"]):
                    self.transfer_calls += 1
                    recip = "0x" + data[10:74][-40:]
                    if recip.lower() == NO_PASS_L:
                        return {"error": {"message": "r", "data": NOAPASS_REVERT}}
                    if self.transfer_calls == 1:      # first attempt: no funds
                        return {"error": {"message": "r", "data": INSUFF_REVERT}}
                    return {"result": "0x" + "0" * 63 + "1"}
                if data.startswith(scan.SEL["canTransfer"]):
                    recip = "0x" + data[10 + 128:10 + 192][-40:]
                    if recip.lower() == NO_PASS_L:
                        return {"error": {"message": "r", "data": NOAPASS_REVERT}}
                    return {"result": "0x" + "0" * 63 + "1"}
                if data.startswith(scan.SEL["getAPassData"]):
                    return {"result": "0x" + "0" * 64 * 10}
                return super().eth_call(to, data, frm)

        rpc = Mech(balances={H0: 10 ** 6, H1: 10 ** 6}, transfers={})
        r = scan.scan_token(rpc, "monad", "MECH", "0xtok", fabricate=True)
        self.assertIn("V1_first_attempt_mechanical", r["vectors"])
        self.assertEqual(r["vectors"]["V1_positive_control"]["outcome"], "ALLOWED")
        self.assertEqual(r["verdict"], "ENFORCING")
        self.assertIn("failed mechanically", " ".join(r["notes"]))

    def test_no_retry_without_fabricate(self):
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6},
                      transfers={H1: INSUFF_REVERT, NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "M2", "0xtok", fabricate=False)
        self.assertNotIn("V1_first_attempt_mechanical", r["vectors"])
        self.assertEqual(r["verdict"], "GATE_NOT_OBSERVABLE")

    def test_no_retry_on_an_unknown_failure(self):
        unknown = "0xdeadbeef" + "0" * 64
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6},
                      transfers={H1: unknown, NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "M3", "0xtok", fabricate=True)
        self.assertNotIn("V1_first_attempt_mechanical", r["vectors"])
        self.assertEqual(r["verdict"], "GATE_NOT_OBSERVABLE")

    def test_failure_reason_is_named_in_the_note(self):
        rpc = FakeRpc(balances={H0: 10 ** 6, H1: 10 ** 6},
                      transfers={H1: NOAPASS_REVERT, NO_PASS_L: NOAPASS_REVERT})
        r = scan.scan_token(rpc, "monad", "M4", "0xtok", fabricate=False)
        self.assertIn("on a compliance rule", " ".join(r["notes"]))


class TestNoDeadSelectors(unittest.TestCase):
    def test_every_declared_selector_is_actually_called(self):
        """A declared-but-unused selector implies capability the tool does not
        exercise. This test exists because five of them once did."""
        path = os.path.join(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))), "scan.py")
        with io.open(path, encoding="utf-8") as f:
            src = f.read()
        for name in scan.SEL:
            self.assertIn(f'SEL["{name}"]', src,
                          f"selector '{name}' is declared but never called")


class TestLexiconIntegrity(unittest.TestCase):

    def test_every_confirmed_entry_has_provenance(self):
        for sel, e in scan.LEXICON.items():
            if not sel.startswith("0x"):
                continue
            self.assertIn("signature", e, f"{sel} missing signature")
            self.assertIn("confirmed_by", e, f"{sel} has no provenance — unverified "
                                             f"entries must live under _pending")
            self.assertTrue(e["confirmed_by"].strip(), f"{sel} empty provenance")

    def test_selectors_are_well_formed(self):
        for sel in scan.LEXICON:
            if sel.startswith("0x"):
                self.assertEqual(len(sel), 10, f"{sel} is not a 4-byte selector")
                int(sel, 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
