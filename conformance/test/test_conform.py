#!/usr/bin/env python3
"""Unit tests for conform.py.

A conformance suite that is wrong is worse than no conformance suite, because it
launders a defect into a badge. These tests protect the four ways this one could
become that:

  1. an unrunnable vector rendering as a pass
  2. one missing function double-counted as a dozen failures
  3. a FAIL verdict standing without a passing positive control
  4. a vector drifting away from the clause of the standard it claims to test
"""

from __future__ import annotations
import io, json, os, subprocess, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CONFDIR = os.path.dirname(HERE)
sys.path.insert(0, CONFDIR)

import conform  # noqa: E402

TOKEN = "0x" + "11" * 20
HOLDER = "0x" + "22" * 20
RECEIVER = "0x" + "33" * 20
REGISTRY = "0x" + "44" * 20
COMPLIANCE = "0x" + "55" * 20

WORD_TRUE = "0x" + "0" * 63 + "1"
WORD_FALSE = "0x" + "0" * 64
def word_addr(a):  # noqa: E302
    return "0x" + "0" * 24 + a[2:].lower()


class FakeRpc:
    """A scriptable node. `routes` maps (to.lower(), selector) -> result or Exception."""
    def __init__(self, routes, default=None):
        self.url = "fake://"
        self.routes = {(k[0].lower(), k[1]): v for k, v in routes.items()}
        self.default = default

    def eth_call(self, to, data, frm=None):
        sel = data[:10]
        v = self.routes.get((to.lower(), sel), self.default)
        if v is None:
            return {"error": {"message": "execution reverted"}}
        if isinstance(v, dict):
            return v
        return {"result": v}


def base_routes(**over):
    """A minimally healthy ERC-3643-looking token."""
    r = {
        (TOKEN, "0x06fdde03"): WORD_TRUE,          # name
        (TOKEN, "0x95d89b41"): WORD_TRUE,          # symbol
        (TOKEN, "0x313ce567"): WORD_TRUE,          # decimals
        (TOKEN, "0x18160ddd"): WORD_TRUE,          # totalSupply
        (TOKEN, "0x134e18f4"): word_addr(REGISTRY),
        (TOKEN, "0x6290865d"): word_addr(COMPLIANCE),
        (TOKEN, "0x5c975abb"): WORD_FALSE,         # paused = false
        (TOKEN, "0xe5839836"): WORD_FALSE,         # isFrozen
        (TOKEN, "0x158b1a57"): WORD_FALSE,         # getFrozenTokens
        (TOKEN, "0xaba63705"): word_addr(REGISTRY),
        (TOKEN, "0x54fd4d50"): WORD_TRUE,          # version
        (TOKEN, "0x8da5cb5b"): word_addr(HOLDER),  # owner
        (TOKEN, "0x1ffbb064"): WORD_FALSE,         # isAgent
        (TOKEN, "0x70a08231"): "0x" + format(10**9, "x").rjust(64, "0"),  # balanceOf
        (REGISTRY, "0xb9209e33"): WORD_FALSE,      # isVerified
        (REGISTRY, "0x5dbe47e8"): WORD_FALSE,      # contains
        (REGISTRY, "0x7e42683b"): WORD_FALSE,      # investorCountry
        (COMPLIANCE, "0xe46638e6"): WORD_FALSE,    # canTransfer
        (COMPLIANCE, "0x993e8b95"): WORD_TRUE,     # isTokenBound
        (COMPLIANCE, "0x6a3edf28"): word_addr(TOKEN),
    }
    r.update(over)
    return r


def transfer_to(addr, allowed):
    """Route key for a simulated transfer. The runner encodes to+amount, so the
    selector alone identifies it; we discriminate on the recipient via a wrapper."""
    return (TOKEN, "0xa9059cbb")


class ScriptedTransferRpc(FakeRpc):
    """Lets a test say which recipients are allowed."""
    def __init__(self, routes, allow=(), default=None):
        super().__init__(routes, default)
        self.allow = {a.lower() for a in allow}

    def eth_call(self, to, data, frm=None):
        if data[:10] == "0xa9059cbb" and to.lower() == TOKEN.lower():
            recipient = "0x" + data[10:74][-40:]
            if recipient.lower() in self.allow:
                return {"result": WORD_TRUE}
            return {"error": {"message": "execution reverted",
                              "data": "0xa6725971" + "0" * 64}}
        return super().eth_call(to, data, frm)


VECTORS = conform.load_vectors()


class VectorSetIntegrity(unittest.TestCase):
    """The vector set is the product. If it drifts from the standard it is worthless."""

    def test_every_vector_cites_a_spec_clause(self):
        for v in VECTORS["vectors"]:
            self.assertTrue(v.get("spec_clause"), f"{v['id']} cites no clause")

    def test_every_vector_has_id_class_level_title(self):
        for v in VECTORS["vectors"]:
            for k in ("id", "class", "level", "title", "expect"):
                self.assertIn(k, v, f"{v.get('id')} missing {k}")

    def test_vector_ids_are_unique(self):
        ids = [v["id"] for v in VECTORS["vectors"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_classes_are_from_the_known_set(self):
        for v in VECTORS["vectors"]:
            self.assertIn(v["class"], ("interface", "wiring", "behaviour", "control"))

    def test_the_suite_names_the_standard_and_where_it_came_from(self):
        self.assertEqual(VECTORS["spec"]["standard"], "ERC-3643")
        self.assertIn("eips.ethereum.org", VECTORS["spec"]["url"])
        self.assertTrue(VECTORS["spec"]["retrieved"])

    def test_both_controls_are_present(self):
        ids = {v["id"] for v in VECTORS["vectors"]}
        self.assertIn("CTRL-POSITIVE", ids)
        self.assertIn("CTRL-NEGATIVE", ids)

    def test_the_suite_is_versioned(self):
        self.assertRegex(VECTORS["version"], r"^\d+\.\d+\.\d+$")


class Outcomes(unittest.TestCase):

    def test_a_conformant_token_passes_and_nothing_unrunnable_is_a_pass(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        self.assertEqual(rep["verdict"], "CONFORMANT_ON_OBSERVED")
        self.assertEqual(rep["controls"]["positive"], "PASS")
        self.assertEqual(rep["controls"]["negative"], "PASS")
        # Unrunnable vectors must be counted separately, never folded into PASS.
        # Assert the invariant, not a specific count: the previous version required
        # NOT_OBSERVABLE > 0, which only held because three vectors were hardcoded
        # unobservable. The test was coupled to the bug, so it broke when the bug
        # was fixed — exactly as it should have.
        unrunnable = rep["tally"]["NOT_OBSERVABLE"] + rep["tally"]["NOT_APPLICABLE"]
        self.assertGreater(unrunnable, 0, "some vectors should be unrunnable here")
        self.assertEqual(
            rep["tally"]["PASS"] + rep["tally"]["FAIL"] + unrunnable,
            len(rep["results"]),
            "every vector must land in exactly one bucket")
        for r in rep["results"]:
            self.assertIn(r["status"],
                          ("PASS", "FAIL", "NOT_OBSERVABLE", "NOT_APPLICABLE"))

    def test_the_freeze_vectors_are_not_hardcoded_unobservable(self):
        """They once returned NOT_OBSERVABLE unconditionally — three vectors that
        could never produce a verdict on any token. A tautology in the suite is the
        same defect the suite exists to find, so it is pinned here."""
        routes = base_routes()
        routes[(TOKEN, "0xe5839836")] = WORD_TRUE       # isFrozen -> true
        routes[(TOKEN, "0x158b1a57")] = "0x" + format(500, "x").rjust(64, "0")
        rpc = ScriptedTransferRpc(routes, allow=[])     # every transfer refused
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        for vid in ("BEHAV-FROZEN-SENDER", "BEHAV-FROZEN-RECEIVER", "BEHAV-FREE-BALANCE"):
            self.assertIn(got[vid], ("PASS", "FAIL"),
                          f"{vid} must be able to produce a verdict, not only NOT_OBSERVABLE")

    def test_a_decorative_freeze_is_caught(self):
        """The token reports a party as frozen and lets the transfer through anyway."""
        routes = base_routes()
        routes[(TOKEN, "0xe5839836")] = WORD_TRUE       # isFrozen -> true
        rpc = ScriptedTransferRpc(routes, allow=[RECEIVER, conform.PROBE_ADDRESS])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        self.assertEqual(got["BEHAV-FROZEN-SENDER"], "FAIL")
        row = [r for r in rep["results"] if r["id"] == "BEHAV-FROZEN-SENDER"][0]
        self.assertIn("decorative", row["detail"])

    def test_a_missing_registry_does_not_double_count_as_many_failures(self):
        """One absent function is one defect. Reporting every dependent vector as a
        separate FAIL would inflate a single problem into a dozen."""
        routes = base_routes()
        del routes[(TOKEN, "0x134e18f4")]  # identityRegistry() now reverts
        rpc = ScriptedTransferRpc(routes, allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        self.assertEqual(got["IFACE-IDENTITY-REGISTRY"], "FAIL")
        for dependent in ("IFACE-PRECHECK-ISVERIFIED", "IFACE-REGISTRY-CONTAINS",
                          "IFACE-REGISTRY-COUNTRY"):
            self.assertEqual(got[dependent], "NOT_OBSERVABLE",
                             f"{dependent} should not be counted as its own failure")

    def test_an_unreachable_contract_does_not_render_as_non_conformant(self):
        """If nothing answers, an absent function and a dead address are
        indistinguishable — and blaming the token would be a fabricated finding."""
        rpc = ScriptedTransferRpc({}, allow=[])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        self.assertFalse(rep["controls_detail"]["interface_reachability"]["passed"])
        for r in rep["results"]:
            if r["class"] in ("interface", "wiring"):
                self.assertNotEqual(r["status"], "FAIL",
                                    f"{r['id']} blamed a token we cannot reach")

    def test_reachability_control_is_reported_with_its_basis(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)
        c = rep["controls_detail"]["interface_reachability"]
        self.assertTrue(c["passed"])
        self.assertIn("ERC-20 getter", c["basis"])

    def test_behaviour_failure_without_a_positive_control_is_inconclusive(self):
        """The load-bearing rule. A gate that permits everything looks identical to a
        token we could not exercise, unless the positive control ran."""
        rpc = ScriptedTransferRpc(base_routes(), allow=[conform.PROBE_ADDRESS])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, receiver=None)

        self.assertEqual(rep["controls"]["positive"], "NOT_OBSERVABLE")
        self.assertEqual(rep["verdict"], "INCONCLUSIVE")
        self.assertIn("cannot tell a real defect", rep["verdict_plain"])

    def test_a_permitted_unidentified_address_is_gate_not_filtering(self):
        rpc = ScriptedTransferRpc(base_routes(),
                                  allow=[RECEIVER, conform.PROBE_ADDRESS])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        self.assertEqual(rep["controls"]["negative"], "FAIL")
        self.assertEqual(rep["verdict"], "GATE_NOT_FILTERING")

    def test_unpaused_token_makes_the_pause_vector_not_applicable_not_pass(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        self.assertEqual(got["BEHAV-PAUSED-BLOCKS"], "NOT_APPLICABLE")

    def test_an_unfunded_holder_makes_behaviour_unobservable_not_conformant(self):
        """A refusal from an empty wallet says nothing about the gate."""
        routes = base_routes()
        routes[(TOKEN, "0x70a08231")] = WORD_FALSE  # balance 0
        rpc = ScriptedTransferRpc(routes, allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        self.assertEqual(got["BEHAV-UNVERIFIED-RECEIVER"], "NOT_OBSERVABLE")
        self.assertEqual(got["CTRL-NEGATIVE"], "NOT_OBSERVABLE")

    def test_compliance_pointing_at_another_token_fails_the_wiring_vector(self):
        """A pointer that exists while the binding does not is a silent misconfiguration."""
        routes = base_routes()
        routes[(COMPLIANCE, "0x6a3edf28")] = word_addr("0x" + "99" * 20)
        rpc = ScriptedTransferRpc(routes, allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        got = {r["id"]: r["status"] for r in rep["results"]}
        self.assertEqual(got["WIRE-COMPLIANCE-REFLEXIVE"], "FAIL")
        self.assertEqual(rep["verdict"], "NON_CONFORMANT")

    def test_unbound_compliance_fails_with_a_plain_explanation(self):
        routes = base_routes()
        routes[(COMPLIANCE, "0x993e8b95")] = WORD_FALSE
        rpc = ScriptedTransferRpc(routes, allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)

        row = [r for r in rep["results"] if r["id"] == "WIRE-COMPLIANCE-BOUND"][0]
        self.assertEqual(row["status"], "FAIL")
        self.assertIn("binding does not", row["detail"])

    def test_a_self_transfer_is_refused_as_a_false_positive_control(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[HOLDER, RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, receiver=HOLDER)

        row = [r for r in rep["results"] if r["id"] == "CTRL-POSITIVE"][0]
        self.assertEqual(row["status"], "NOT_OBSERVABLE")
        self.assertIn("self-transfer", row["detail"])

    def test_coverage_states_how_many_vectors_actually_ran(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)
        ran = rep["tally"]["PASS"] + rep["tally"]["FAIL"]
        self.assertIn(f"{ran} of {len(rep['results'])}", rep["coverage"])

    def test_every_result_carries_its_spec_clause_into_the_artifact(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        rep = conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER)
        for r in rep["results"]:
            self.assertTrue(r["spec_clause"])

    def test_render_shows_unrunnable_vectors_distinctly_from_passes(self):
        rpc = ScriptedTransferRpc(base_routes(), allow=[RECEIVER])
        text = conform.render(conform.run(rpc, TOKEN, HOLDER, 1, VECTORS, RECEIVER))
        self.assertIn("not observable", text)
        self.assertIn("VERDICT", text)
        self.assertIn("controls:", text)


class Cli(unittest.TestCase):

    def run_cli(self, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        return subprocess.run([sys.executable, os.path.join(CONFDIR, "conform.py"), *args],
                              capture_output=True, text=True, env=env, timeout=180)

    def test_bad_token_exits_2(self):
        r = self.run_cli("--token", "0xnope")
        self.assertEqual(r.returncode, 2)

    def test_bad_receiver_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--receiver", "nope")
        self.assertEqual(r.returncode, 2)

    def test_zero_amount_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--amount", "0")
        self.assertEqual(r.returncode, 2)

    def test_dead_rpc_exits_4(self):
        r = self.run_cli("--token", TOKEN, "--rpc", "http://127.0.0.1:9")
        self.assertEqual(r.returncode, 4)
        self.assertIn("Refusing to guess", r.stderr)

    def test_missing_vector_file_exits_2(self):
        r = self.run_cli("--token", TOKEN, "--vectors", "/nonexistent/vectors.json")
        self.assertEqual(r.returncode, 2)

    def test_help_documents_the_exit_codes(self):
        r = self.run_cli("--help")
        self.assertEqual(r.returncode, 0)
        self.assertIn("--receiver", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
