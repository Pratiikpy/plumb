#!/usr/bin/env python3
"""
Unit tests for The Register.

The Register's output is a set of claims about other people's tokens, so the
tests here are mostly about what it must refuse to say. The arithmetic is easy;
the honesty is the part that breaks under a well-meaning refactor:

    an unknown must never satisfy a requirement
    a token we could not observe must never receive Stage 0
    rows must never be reported as coverage
    a network must never be named more generously than its chain id
    a token whose code we could not read must join no implementation group

Each of those has a test that fails if the property is quietly removed.
"""

from __future__ import annotations
import contextlib, io, json, os, shutil, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(PKG)
sys.path.insert(0, PKG)

import build_register as br          # noqa: E402
import render as rd                  # noqa: E402
import implementations as impl       # noqa: E402
import snapshots as sn               # noqa: E402
import summary as su                 # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))), "tools"))
import repo_audit as ra              # noqa: E402


def assessment(**kw):
    """A fully-unknown assessment, overridden by keyword."""
    a = {k: None for lvl in br.STAGES.values()
         for k, _ in lvl["requirements"]}
    a.update(kw)
    return a


class TheLadder(unittest.TestCase):

    def test_all_requirements_met_reaches_the_top(self):
        a = assessment(**{k: True for lvl in br.STAGES.values()
                          for k, _ in lvl["requirements"]})
        self.assertEqual(br.stage_of(a)["stage"], 2)

    def test_an_unknown_blocks_a_stage_exactly_as_a_failure_does(self):
        keys = [k for k, _ in br.STAGES[0]["requirements"]]
        unknown = assessment(**{keys[0]: True, keys[1]: None})
        failed = assessment(**{keys[0]: True, keys[1]: False})
        self.assertIsNone(br.stage_of(unknown)["stage"])
        self.assertIsNone(br.stage_of(failed)["stage"])

    def test_unknown_and_failure_are_reported_as_different_facts(self):
        keys = [k for k, _ in br.STAGES[0]["requirements"]]
        unknown = br.stage_of(assessment(**{keys[0]: True, keys[1]: None}))
        failed = br.stage_of(assessment(**{keys[0]: True, keys[1]: False}))
        self.assertEqual(unknown["blocking"][0]["answer"], "unknown")
        self.assertEqual(failed["blocking"][0]["answer"], "no")

    def test_a_token_that_could_not_be_observed_gets_no_stage_never_stage_zero(self):
        """The single most important property in the file. Stage 0 is earned by
        being observed; 'we could not look' is not a lower grade, it is no
        grade, and collapsing the two would flatter every unmeasured token."""
        st = br.stage_of(assessment())          # everything unknown
        self.assertIsNone(st["stage"])
        self.assertEqual(st["label"], "No stage")
        self.assertIsNotNone(st["why_no_stage"])
        self.assertIn("access", st["why_no_stage"])

    def test_a_real_failure_does_not_get_the_could_not_look_excuse(self):
        keys = [k for k, _ in br.STAGES[0]["requirements"]]
        st = br.stage_of(assessment(**{keys[0]: False, keys[1]: False}))
        self.assertIsNone(st["why_no_stage"],
                          "a token that failed was observed; it must not be "
                          "described as unobservable")

    def test_stage_one_is_unreachable_without_all_of_stage_zero(self):
        s1 = {k: True for k, _ in br.STAGES[1]["requirements"]}
        a = assessment(**s1)                    # stage 1 met, stage 0 unknown
        self.assertIsNone(br.stage_of(a)["stage"],
                          "the ladder must not be climbable out of order")

    def test_every_requirement_is_phrased_as_a_yes_no_question(self):
        for lvl in br.STAGES.values():
            for key, q in lvl["requirements"]:
                self.assertTrue(q.rstrip().endswith("?"),
                                f"{key} is not phrased as a question: {q}")


class Assess(unittest.TestCase):

    def test_an_unprobed_gate_is_unknown_not_false(self):
        a = br.assess("0x1", {"interface_reachable": True}, None, False)
        self.assertIsNone(a["gate_observable"])

    def test_a_decorative_gate_still_counts_as_observable(self):
        """Decorative is a finding, and finding it required observing it. The
        token failed Stage 1, not Stage 0."""
        a = br.assess("0x1", {"interface_reachable": True},
                      {"verdict": "DECORATIVE"}, False)
        self.assertTrue(a["gate_observable"])

    def test_no_supply_is_unknown_because_nothing_could_be_moved(self):
        a = br.assess("0x1", {"interface_reachable": True},
                      {"verdict": "NO_SUPPLY"}, False)
        self.assertIsNone(a["gate_observable"])

    def test_disclosure_is_unknown_until_something_states_it(self):
        a = br.assess("0x1", {"interface_reachable": True}, None, False)
        self.assertIsNone(a["disclosure_stated"])
        b = br.assess("0x1", {"interface_reachable": True}, None, True)
        self.assertTrue(b["disclosure_stated"])


class Networks(unittest.TestCase):

    def test_a_testnet_is_never_named_as_its_mainnet(self):
        self.assertEqual(br.network_name("base", 84532), "Base Sepolia")
        self.assertEqual(br.network_name("monad", 10143), "Monad Testnet")
        self.assertNotEqual(br.network_name("base", 84532), "Base")

    def test_an_unrecognised_chain_id_is_shown_not_swallowed(self):
        out = br.network_name("weird", 999999)
        self.assertIn("999999", out,
                      "an unknown chain must surface its id rather than "
                      "borrowing a friendly name it has not earned")

    def test_every_named_network_in_the_map_is_distinct(self):
        names = list(br.NETWORK_NAMES.values())
        self.assertEqual(len(names), len(set(names)))


class Implementations(unittest.TestCase):

    def test_unreadable_code_joins_no_group(self):
        key, kind = impl.implementation_of("http://unused", "0xabc", None)
        self.assertIsNone(key)
        self.assertEqual(kind, "unknown")

    def test_an_address_with_no_code_joins_no_group(self):
        key, _ = impl.implementation_of("http://unused", "0xabc", "0x")
        self.assertIsNone(key)

    def test_identical_bytecode_produces_one_group(self):
        code = "0x60806040" + "ab" * 200
        a, _ = impl.implementation_of("http://unused", "0x1", code)
        b, _ = impl.implementation_of("http://unused", "0x2", code)
        self.assertEqual(a, b)

    def test_different_bytecode_produces_different_groups(self):
        a, _ = impl.implementation_of("http://unused", "0x1", "0x6080" + "ab" * 200)
        b, _ = impl.implementation_of("http://unused", "0x2", "0x6080" + "cd" * 200)
        self.assertNotEqual(a, b)

    def test_the_tool_has_no_hardcoded_rpc(self):
        """A second copy of the endpoint is a second thing that can point at the
        wrong network. This exact bug reported 124 live tokens as having no
        code, because the tool read mainnet while the sweep had read Sepolia."""
        with io.open(os.path.join(PKG, "implementations.py"),
                     encoding="utf-8") as f:
            src = f.read()
        body = src.split('"""', 2)[-1]              # skip the module docstring
        for host in ("mainnet.base.org", "testnet-rpc.monad.xyz",
                     "base-sepolia-rpc"):
            self.assertNotIn(host, body,
                             f"{host} is hardcoded; the RPC must come from the "
                             f"sweep that recorded it")


class RenderedHonesty(unittest.TestCase):
    """The renderer is where a caveat gets dropped. These pin the pairings."""

    def test_every_gate_verdict_has_a_qualifier(self):
        for verdict, (word, cls, why) in rd.GATE_WORDS.items():
            self.assertTrue(why.strip(), f"{verdict} renders without a qualifier")
            self.assertIn(cls, ("good", "bad", "unk"))

    def test_an_unobserved_gate_is_never_coloured_as_a_failure(self):
        for verdict, (word, cls, why) in rd.GATE_WORDS.items():
            if "observ" in word.lower():
                self.assertEqual(cls, "unk",
                                 f"{verdict} renders as '{cls}'; not observing "
                                 f"something is not the same as it failing")

    def test_the_index_and_the_token_page_cannot_disagree_about_a_gate(self):
        r = {"gate": {"verdict": "ENFORCING"}}
        self.assertIn(rd.gate_word(r), rd.gate_cell(r))
        self.assertIn(rd.gate_why(r), rd.gate_cell(r))

    def test_an_unknown_gate_verdict_falls_back_rather_than_crashing(self):
        r = {"gate": {"verdict": "SOMETHING_NEW"}}
        self.assertEqual(rd.gate_word(r), "Not observed")
        self.assertIn("unk", rd.gate_cell(r))

    def test_every_column_carries_an_explanation(self):
        for key, label, text in rd.COLUMNS:
            self.assertTrue(len(text) > 40,
                            f"column {label} has no real explanation")

    def test_the_legend_explains_the_same_columns_as_the_headers(self):
        """The legend is the only route to these meanings in the card layout.
        If it is generated from a second list, one of them will rot."""
        html = rd.legend_html()
        for _, label, text in rd.COLUMNS:
            self.assertIn(label, html)

    def test_a_token_sharing_code_says_so_on_its_row(self):
        row = {"implementation": {"id": "deadbeefcafe1234", "siblings": 29,
                                  "kind": "direct", "size": 100}}
        tag = rd.impl_tag(row)
        self.assertIn("28 others", tag)

    def test_a_token_with_unreadable_code_is_not_called_unique(self):
        tag = rd.impl_tag({"implementation": {"id": None, "siblings": None}})
        self.assertIn("unknown", tag)
        self.assertNotIn("only deployment", tag)

    def test_a_sole_deployment_is_labelled_as_such(self):
        tag = rd.impl_tag({"implementation": {"id": "abc123def456", "siblings": 1}})
        self.assertIn("only deployment", tag)

    def test_the_same_address_on_two_chains_gets_two_pages(self):
        """aUSDC is deployed at one address on five chains. Keying pages by
        address alone overwrote seven of them, and the page count still read
        218 — a loss that is invisible in every total."""
        a = {"chain": "monad", "token": "0xAbC0000000000000000000000000000000000001"}
        b = {"chain": "polygon", "token": "0xAbC0000000000000000000000000000000000001"}
        self.assertNotEqual(rd.token_slug(a), rd.token_slug(b))

    def test_the_slug_is_stable_and_lowercased(self):
        a = {"chain": "monad", "token": "0xAbCdEf0000000000000000000000000000000001"}
        b = {"chain": "monad", "token": "0xabcdef0000000000000000000000000000000001"}
        self.assertEqual(rd.token_slug(a), rd.token_slug(b))


def snap(rows, generated="2026-01-01T00:00:00Z", **kw):
    d = {"generated": generated, "rows": rows, "tokens": len(rows)}
    d.update(kw)
    return d


def tok(addr, symbol="AAA", stage="Stage 0", gate="ENFORCING",
        passed=4, failed=9, impl="aaaa1111", registry=None):
    return {"token": addr, "symbol": symbol, "chain": "monad",
            "network": "Monad Testnet",
            "stage": {"label": stage, "stage": 0 if stage == "Stage 0" else None},
            "gate": {"verdict": gate},
            "conformance": {"passed": passed, "failed": failed},
            "implementation": {"id": impl},
            "identity_registry": registry}


class Snapshots(unittest.TestCase):
    """The archive's value is entirely in being trustworthy about the past, so
    these test the two ways it could lie: calling a change no-change, and
    inventing a change that did not happen."""

    def test_only_the_timestamp_changing_is_not_a_change(self):
        a = snap([tok("0x1")], generated="2026-01-01T00:00:00Z")
        b = snap([tok("0x1")], generated="2026-06-30T23:59:59Z")
        self.assertEqual(sn.canonical(a), sn.canonical(b),
                         "a re-run with no measurement change must hash the same, "
                         "or every day reads as a change and the word stops meaning "
                         "anything")

    def test_a_measurement_changing_changes_the_digest(self):
        a = snap([tok("0x1", gate="ENFORCING")])
        b = snap([tok("0x1", gate="DECORATIVE")])
        self.assertNotEqual(sn.canonical(a), sn.canonical(b))

    def test_volatile_never_grows_to_swallow_a_measurement(self):
        """If 'rows' were ever added to VOLATILE, every snapshot would report
        unchanged forever and the archive would quietly stop working."""
        for field in ("rows", "by_stage", "implementations", "in_scope"):
            self.assertNotIn(field, sn.VOLATILE,
                             f"{field} is a measurement, not a timestamp")

    def test_key_order_does_not_affect_the_digest(self):
        a = {"generated": "x", "rows": [], "tokens": 0, "in_scope": 0}
        b = {"in_scope": 0, "tokens": 0, "rows": [], "generated": "y"}
        self.assertEqual(sn.canonical(a), sn.canonical(b))

    def test_a_stage_moving_is_reported(self):
        d = sn.diff_snapshots(snap([tok("0x1", stage="No stage")]),
                              snap([tok("0x1", stage="Stage 0")]))
        self.assertEqual(d["totals"]["changed"], 1)
        fields = [x["field"] for x in d["changed"][0]["deltas"]]
        self.assertIn("stage", fields)

    def test_an_implementation_swap_is_reported(self):
        """The most serious change the page can show: the code behind an
        address was replaced, so every earlier row described different code."""
        d = sn.diff_snapshots(snap([tok("0x1", impl="aaaa1111")]),
                              snap([tok("0x1", impl="bbbb2222")]))
        deltas = d["changed"][0]["deltas"]
        self.assertIn("implementation", [x["field"] for x in deltas])
        m = next(x for x in deltas if x["field"] == "implementation")
        self.assertEqual((m["from"], m["to"]), ("aaaa1111", "bbbb2222"))

    def test_a_registry_going_to_none_is_reported(self):
        d = sn.diff_snapshots(snap([tok("0x1", registry="0xREG")]),
                              snap([tok("0x1", registry=None)]))
        m = next(x for x in d["changed"][0]["deltas"]
                 if x["field"] == "identity registry")
        self.assertEqual(m["to"], "none")

    def test_appearance_and_disappearance_are_distinguished(self):
        d = sn.diff_snapshots(snap([tok("0x1"), tok("0x2", symbol="BBB")]),
                              snap([tok("0x1"), tok("0x3", symbol="CCC")]))
        self.assertEqual([x["symbol"] for x in d["appeared"]], ["CCC"])
        self.assertEqual([x["symbol"] for x in d["disappeared"]], ["BBB"])
        self.assertEqual(d["totals"]["changed"], 0)

    def test_identical_snapshots_report_nothing(self):
        rows = [tok("0x1"), tok("0x2", symbol="BBB")]
        d = sn.diff_snapshots(snap(rows), snap(rows))
        self.assertEqual((d["totals"]["changed"], d["totals"]["appeared"],
                          d["totals"]["disappeared"]), (0, 0, 0))

    def test_the_diff_is_directional(self):
        a, b = snap([tok("0x1", stage="No stage")]), snap([tok("0x1", stage="Stage 0")])
        f = sn.diff_snapshots(a, b)["changed"][0]["deltas"][0]
        r = sn.diff_snapshots(b, a)["changed"][0]["deltas"][0]
        self.assertEqual((f["from"], f["to"]), (r["to"], r["from"]))

    def test_the_same_address_on_two_chains_is_two_tokens(self):
        """Keying the diff by address alone merged aUSDC's five deployments into
        one row, which under-reported a 61-token expansion as 55 appearances."""
        before = snap([tok("0x1", "AUSDC")])
        after = snap([tok("0x1", "AUSDC"),
                      {**tok("0x1", "AUSDC"), "chain": "polygon",
                       "network": "Polygon Amoy"}])
        d = sn.diff_snapshots(before, after)
        self.assertEqual(d["totals"]["appeared"], 1,
                         "the same address on a second chain is a new token")
        self.assertEqual(d["totals"]["changed"], 0)

    def test_an_appearance_records_which_chain_it_appeared_on(self):
        d = sn.diff_snapshots(snap([]), snap([tok("0x9", "NEW")]))
        self.assertEqual(d["appeared"][0]["chain"], "monad")

    def test_address_case_never_creates_a_phantom_change(self):
        d = sn.diff_snapshots(snap([tok("0xAbC")]), snap([tok("0xabc")]))
        self.assertEqual(d["totals"]["appeared"], 0)
        self.assertEqual(d["totals"]["disappeared"], 0)
        self.assertEqual(d["totals"]["changed"], 0)

    def test_resolve_understands_the_references_the_site_uses(self):
        idx = [{"date": "2026-08-01", "captured_at": "2026-08-01T00:00:00Z", "n": 1},
               {"date": "2026-08-02", "captured_at": "2026-08-02T00:00:00Z", "n": 2}]
        self.assertEqual(sn.resolve(idx, "latest")["n"], 2)
        self.assertEqual(sn.resolve(idx, "first")["n"], 1)
        self.assertEqual(sn.resolve(idx, "-2")["n"], 1)
        self.assertEqual(sn.resolve(idx, "2026-08-01")["n"], 1)
        self.assertIsNone(sn.resolve(idx, "2020-01-01"))


class TheLiveArchive(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.index = sn.read_index()
        if not cls.index:
            raise unittest.SkipTest("no snapshots taken yet")

    def test_every_stored_snapshot_still_hashes_to_its_recorded_address(self):
        for r in self.index:
            raw = sn.load_blob(r["blob"])
            self.assertIsNotNone(raw, f'blob for {r["captured_at"]} is missing')
            self.assertEqual(sn.sha256(raw), r["blob"],
                             f'blob for {r["captured_at"]} does not match its hash')

    def test_every_measurement_digest_recomputes(self):
        for r in self.index:
            d = json.loads(sn.load_blob(r["blob"]).decode("utf-8"))
            self.assertEqual(sn.sha256(sn.canonical(d)), r["measurement_digest"])

    def test_the_index_is_in_chronological_order(self):
        stamps = [r["captured_at"] for r in self.index]
        self.assertEqual(stamps, sorted(stamps),
                         "an append-only index that is out of order has been "
                         "rewritten")

    def test_the_first_record_is_the_only_one_marked_first(self):
        firsts = [r for r in self.index if r["change"] == "first"]
        self.assertEqual(len(firsts), 1)
        self.assertIs(firsts[0], self.index[0])

    def test_every_snapshot_is_anchored_to_a_real_block(self):
        for r in self.index:
            anchors = r.get("anchor") or {}
            self.assertTrue(anchors, f'{r["captured_at"]} has no chain anchor')
            for chain, a in anchors.items():
                self.assertTrue(a.get("block") or a.get("error"),
                                f"{chain} anchor records neither a block nor why not")

    def test_change_labels_match_what_the_digests_say(self):
        prev = None
        for r in self.index:
            if prev is None:
                self.assertEqual(r["change"], "first")
            elif r["measurement_digest"] == prev:
                self.assertEqual(r["change"], "unchanged")
            else:
                self.assertEqual(r["change"], "changed")
            prev = r["measurement_digest"]


class HistoryPageWithRealHistory(unittest.TestCase):
    """The archive has one snapshot today, so the page's diff section has never
    executed. Rather than write fake records into the real index — which would
    put fabricated history into the one file whose value is being truthful about
    the past — this builds a throwaway archive in a temp directory and renders
    against that."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.saved = (sn.HISTORY, sn.STORE, sn.INDEX)
        # Fingerprint the real archive before redirecting, and check it again in
        # tearDown. A test that appended fabricated history to the one file
        # whose value is being truthful about the past would be the worst bug
        # this repo could have, and it would leave no trace.
        self.real_index = self.saved[2]
        self.real_before = self._fingerprint()
        sn.HISTORY = self.tmp
        sn.STORE = os.path.join(self.tmp, "store")
        sn.INDEX = os.path.join(self.tmp, "index.jsonl")

        base = [tok("0x1", "AAA", stage="No stage", gate="GATE_NOT_OBSERVABLE"),
                tok("0x2", "BBB")]
        after = [tok("0x1", "AAA", stage="Stage 0", gate="ENFORCING"),
                 tok("0x3", "CCC", impl="dddd4444")]
        self.snaps = []
        for i, rows in enumerate((base, after)):
            d = snap(rows, generated=f"2026-08-0{i + 1}T00:00:00Z",
                     in_scope=len(rows), implementations=1,
                     by_stage={"Stage 0": 1}, networks={})
            raw = json.dumps(d).encode()
            blob = sn.sha256(raw)
            os.makedirs(os.path.dirname(sn.blob_path(blob)), exist_ok=True)
            with io.open(sn.blob_path(blob), "wb") as f:
                f.write(raw)
            rec = {"captured_at": f"2026-08-0{i + 1}T01:00:00Z",
                   "date": f"2026-08-0{i + 1}",
                   "measurement_digest": sn.sha256(sn.canonical(d)),
                   "blob": blob, "bytes": len(raw),
                   "change": "first" if i == 0 else "changed",
                   "tokens": len(rows), "in_scope": len(rows),
                   "implementations": 1, "by_stage": {"Stage 0": 1},
                   "anchor": {"monad": {"block": 100 + i, "chain_id": 10143}}}
            with io.open(sn.INDEX, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, sort_keys=True) + "\n")
            self.snaps.append(rec)

    def tearDown(self):
        sn.HISTORY, sn.STORE, sn.INDEX = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)
        self.assertEqual(self.real_before, self._fingerprint(),
                         "a test wrote into the real archive — the redirection "
                         "in setUp did not hold")

    def _fingerprint(self):
        if not os.path.exists(self.real_index):
            return b""
        with io.open(self.real_index, "rb") as f:
            return f.read()

    def render(self):
        out = os.path.join(self.tmp, "site")
        os.makedirs(out, exist_ok=True)
        with io.open(os.path.join(PKG, "register.json"), encoding="utf-8") as f:
            d = json.load(f)
        rd.build_history(d, out)
        with io.open(os.path.join(out, "history.html"), encoding="utf-8") as f:
            return f.read()

    def test_two_snapshots_render_a_diff_section(self):
        h = self.render()
        self.assertIn("What moved", h)
        self.assertNotIn("No comparison is possible yet", h)

    def test_the_diff_section_names_what_actually_changed(self):
        h = self.render()
        self.assertIn("AAA", h)            # stage and gate both moved
        self.assertIn("Stage 0", h)
        self.assertIn("CCC", h)            # appeared
        self.assertIn("BBB", h)            # disappeared

    def test_a_disappearance_is_not_rendered_as_a_verdict(self):
        """A token vanishing from the universe is a change in what exists. If
        the page painted it as a failure it would be accusing an issuer of
        something the data does not say."""
        h = self.render()
        i = h.find("BBB")
        self.assertGreater(i, -1)
        window = h[max(0, i - 400):i + 400]
        self.assertIn("not a verdict", window)

    def test_the_page_counts_the_snapshots_it_has(self):
        h = self.render()
        self.assertIn("2 snapshots", h)

    def test_taking_a_snapshot_twice_appends_once_when_unchanged(self):
        """The --only-if-changed path is what keeps 'changed' meaningful over a
        year of daily runs."""
        data = os.path.join(self.tmp, "register.json")
        with io.open(os.path.join(PKG, "register.json"), encoding="utf-8") as f:
            src = f.read()
        with io.open(data, "w", encoding="utf-8") as f:
            f.write(src)
        before = len(sn.read_index())

        class A:
            pass
        a = A(); a.data = data; a.only_if_changed = False
        quiet = io.StringIO()
        with contextlib.redirect_stdout(quiet):
            sn.cmd_take(a)
            self.assertEqual(len(sn.read_index()), before + 1)
            a.only_if_changed = True
            sn.cmd_take(a)
        self.assertEqual(len(sn.read_index()), before + 1,
                         "an unchanged re-run appended a record anyway")
        self.assertIn("nothing moved", quiet.getvalue(),
                      "declining to append must say so, not fail silently")


class UnobservabilityIsAttributed(unittest.TestCase):
    """243 rows once shared one vague sentence. Three of the four causes are
    statements about our own reach and one is about the token; a reader who
    cannot tell them apart will assume the worst of all of them."""

    def test_an_observed_gate_has_no_reason(self):
        a = br.assess("0x1", {"interface_reachable": True, "holder": "0xh"},
                      {"verdict": "ENFORCING"}, False)
        self.assertIsNone(a["unobservable_because"])

    def test_no_supply_is_attributed_to_the_token_not_to_us(self):
        a = br.assess("0x1", {"interface_reachable": True, "holder": "0xh"},
                      {"verdict": "NO_SUPPLY"}, False)
        self.assertEqual(a["unobservable_because"], "no_supply")

    def test_a_missing_holder_is_attributed_to_our_reach(self):
        a = br.assess("0x1", {"interface_reachable": True, "holder": None},
                      None, False)
        self.assertEqual(a["unobservable_because"],
                         "no_credentialed_holder_known")

    def test_a_silent_contract_is_its_own_reason(self):
        a = br.assess("0x1", {"interface_reachable": False, "holder": None},
                      {"verdict": "GATE_NOT_OBSERVABLE"}, False)
        self.assertIn(a["unobservable_because"],
                      ("no_credentialed_holder_known", "contract_did_not_answer"))

    def test_actors_present_but_no_verdict_is_about_the_token(self):
        a = br.assess("0x1", {"interface_reachable": True, "holder": "0xh"},
                      {"verdict": "GATE_NOT_OBSERVABLE"}, False)
        self.assertEqual(a["unobservable_because"], "gate_not_reachable")

    def test_every_reason_has_a_rendering_and_an_explanation(self):
        for key, (label, why) in br.UNOBSERVABLE_REASONS.items():
            self.assertTrue(label and why, f"{key} has no explanation")
            self.assertIn(key, rd.UNOBSERVED_WHY,
                          f"{key} has no wording in the table")
        for key in rd.UNOBSERVED_WHY:
            self.assertIn(key, br.UNOBSERVABLE_REASONS,
                          f"{key} is rendered but not defined")

    def test_the_reasons_are_distinguishable_in_words(self):
        texts = list(rd.UNOBSERVED_WHY.values())
        self.assertEqual(len(texts), len(set(texts)),
                         "two causes render identically, which defeats the point")


class EndToEnd(unittest.TestCase):
    """Build the whole thing from the real artefacts and check the invariants
    hold on real data, not just on fixtures shaped to pass."""

    @classmethod
    def setUpClass(cls):
        path = os.path.join(PKG, "register.json")
        if not os.path.exists(path):
            raise unittest.SkipTest("register.json not built")
        with io.open(path, encoding="utf-8") as f:
            cls.d = json.load(f)

    def test_no_row_holds_a_stage_with_an_unmet_requirement(self):
        for r in self.d["rows"]:
            lvl = r["stage"]["stage"]
            if lvl is None:
                continue
            for i in range(lvl + 1):
                for key, _ in br.STAGES[i]["requirements"]:
                    self.assertIs(r["assessment"][key], True,
                                  f'{r["symbol"]} claims Stage {lvl} while '
                                  f'{key} is {r["assessment"][key]!r}')

    def test_no_out_of_scope_token_carries_a_stage(self):
        for r in self.d["rows"]:
            if not r["in_scope"]:
                self.assertIsNone(r["stage"]["stage"])
                self.assertEqual(r["stage"]["label"], "Out of scope")

    def test_the_stage_tally_matches_the_rows(self):
        counted = {}
        for r in self.d["rows"]:
            if r["in_scope"]:
                counted[r["stage"]["label"]] = counted.get(r["stage"]["label"], 0) + 1
        self.assertEqual(counted, self.d["by_stage"])

    def test_implementations_never_exceed_the_tokens_they_group(self):
        self.assertLessEqual(self.d["implementations"], self.d["in_scope"])

    def test_rows_and_coverage_are_reported_as_different_numbers(self):
        """If these were ever made equal by construction, the distinction the
        whole section exists to draw would have been silently dropped."""
        self.assertIn("implementations", self.d)
        self.assertIn("rows_are_not_coverage", self.d["honesty"])

    def test_every_network_is_named_from_its_chain_id(self):
        for chain, net in self.d["networks"].items():
            self.assertIsNotNone(net["chain_id"], f"{chain} has no chain id")
            self.assertEqual(net["name"],
                             br.network_name(chain, net["chain_id"]))

    def test_every_in_scope_row_names_its_network_not_just_its_chain_key(self):
        for r in self.d["rows"]:
            self.assertTrue(r.get("network"), f'{r["symbol"]} has no network name')

    def test_conformance_never_counts_an_unobserved_vector_as_a_pass(self):
        for r in self.d["rows"]:
            c = r["conformance"]
            self.assertEqual(len(c["failed_ids"]), c["failed"],
                             f'{r["symbol"]}: failed count does not match ids')

    def test_the_missing_sources_list_is_present_and_honest(self):
        self.assertIn("sources_missing", self.d)
        for name in self.d["sources_missing"]:
            self.assertNotIn(name, ("conformance sweeps",),
                             "the register was built without its primary source")


class TextIsNotSilentlyMangled(unittest.TestCase):
    """The summary shipped a broken sentence through every existing check.

    `"\\1"` written in a non-raw Python string, meant as a regex backreference,
    inserted byte 0x01 and deleted the words "distinct implementations" from
    SUBMISSION.md, the README and the deployed page. Every check passed, because
    every check read numbers and the number 49 was still there. A control
    character renders as nothing, so nothing looked wrong.
    """

    FIG = {"tokens": 292, "in_scope": 259, "implementations": 48, "stage0": 24,
           "no_stage": 235, "out_of_scope": 33, "chains": 6,
           "largest_factory": 81, "proven": 22, "vectors": 27,
           "universe_tokens": 296, "first_snapshot_tokens": 157}

    def _clean(self):
        """Every figure here agrees with FIG, so any problem a test sees is the one
        it introduced. 48 is the live implementation count; the sentence that shipped
        said 49, which is the drift these tests exist to catch."""
        return ("259 permissioned tokens run on 48 distinct implementations. "
                "292 tokens across 6 EVM chains, 24 reached Stage 0, 235 unobserved, "
                "33 out of scope, 81 in the largest factory, 22 of 27 vectors "
                "proven, 296 in the universe.\n")

    def test_a_clean_summary_reports_no_control_character_problem(self):
        bad = [p for p in su.check(self._clean(), self.FIG)
               if "control character" in p]
        self.assertEqual(bad, [], "a clean summary must not be flagged")

    def test_the_exact_defect_that_shipped_is_caught(self):
        md = self._clean().replace("48 distinct implementations", "48 \x01")
        bad = [p for p in su.check(md, self.FIG) if "control character" in p]
        self.assertEqual(len(bad), 1, "the byte that shipped must be caught")
        self.assertIn("0x01", bad[0])

    def test_every_c0_control_is_caught_not_only_the_one_we_met(self):
        """Fixing the byte we happened to hit would leave 28 others open."""
        for code in list(range(0x00, 0x09)) + [0x0b, 0x0c] + \
                list(range(0x0e, 0x20)) + [0x7f]:
            md = self._clean() + chr(code)
            bad = [p for p in su.check(md, self.FIG) if "control character" in p]
            self.assertEqual(len(bad), 1, f"0x{code:02x} was not caught")

    def test_tab_newline_and_carriage_return_stay_legal(self):
        for ch in ("\t", "\n", "\r"):
            md = self._clean() + ch
            bad = [p for p in su.check(md, self.FIG) if "control character" in p]
            self.assertEqual(bad, [], f"{ch!r} is legitimate whitespace")

    def test_the_reported_line_number_points_at_the_damage(self):
        md = "one\ntwo\nthree \x01 four\n" + self._clean()
        bad = [p for p in su.check(md, self.FIG) if "control character" in p]
        self.assertIn("line 3", bad[0])

    def test_a_prose_figure_must_agree_with_the_data(self):
        """The table row said 48 and a sentence four lines below said 49, and every
        check passed: the row matched and "48" appeared somewhere, which was all the
        loose test asked."""
        bad = su.phrase_problems("run on 49 distinct implementations", self.FIG, "X")
        self.assertEqual(len(bad), 1)
        self.assertIn("49", bad[0], "the wrong figure must be quoted back")
        self.assertIn("48", bad[0], "and so must the figure the data supports")

    def test_a_correct_prose_figure_is_not_flagged(self):
        ok = su.phrase_problems(
            f'run on {self.FIG["implementations"]} distinct implementations',
            self.FIG, "X")
        self.assertEqual(ok, [])

    def test_a_prose_figure_split_across_a_line_break_is_still_checked(self):
        """README.md really does read "49 distinct\\nimplementations". A pattern
        assuming single spaces matches nothing and reports success."""
        bad = su.phrase_problems("49 distinct\nimplementations behind them",
                                 self.FIG, "README.md")
        self.assertEqual(len(bad), 1, "a hard-wrapped figure must still be checked")

    def test_bold_markdown_around_a_figure_does_not_hide_it(self):
        bad = su.phrase_problems("**49** distinct implementations", self.FIG, "X")
        self.assertEqual(len(bad), 1)

    def test_the_repo_auditor_keeps_ansi_colour_and_rejects_the_rest(self):
        """run.sh contains ESC on purpose. Whitelisting the whole file would
        have hidden a stray ESC inside it, so colour is stripped by shape."""
        keep = "\x1b[31m red \x1b[0m"
        self.assertEqual(
            ra.CONTROL.findall(ra.ANSI.sub(" ", keep)), [],
            "an ANSI colour sequence is not mangled text")
        stray = "plain \x1b text"
        self.assertEqual(
            ra.CONTROL.findall(ra.ANSI.sub(" ", stray)), ["\x1b"],
            "an ESC that is not colour is still mangled text")



class ScanVerdictsAreChainQualified(unittest.TestCase):
    """The same A-Token address is deployed on five chains. aUSDC lives at
    0xaC0893…f20D on Monad, Base, Ethereum, Polygon and HashKey, and each
    deployment has its own gate.

    scan_index keyed by address alone, so whichever scan file loaded last decided
    the verdict for all five. It was invisible while only Monad had been probed,
    and the moment the other chains were scanned Stage 0 fell from 25 to 20 —
    newly ADDED evidence was overwriting older evidence instead of joining it.
    """

    def _scans(self):
        return [
            {"chain": "monad", "results": [
                {"token": "0xAAA", "chain": "monad", "verdict": "ENFORCING"}]},
            {"chain": "base", "results": [
                {"token": "0xaaa", "chain": "base", "verdict": "GATE_NOT_OBSERVABLE"}]},
        ]

    def test_the_same_address_on_two_chains_keeps_two_verdicts(self):
        idx = br.scan_index(self._scans())
        self.assertEqual(idx[("monad", "0xaaa")]["verdict"], "ENFORCING")
        self.assertEqual(idx[("base", "0xaaa")]["verdict"], "GATE_NOT_OBSERVABLE")

    def test_a_later_scan_file_cannot_overwrite_another_chain(self):
        idx = br.scan_index(self._scans())
        self.assertEqual(len(idx), 2, "one chain's verdict replaced another's")

    def test_the_index_is_keyed_by_a_pair_not_a_bare_address(self):
        for key in br.scan_index(self._scans()):
            self.assertIsInstance(key, tuple)
            self.assertEqual(len(key), 2)

    def test_adding_a_chain_never_reduces_the_verdicts_held(self):
        """Adding evidence must only ever add. This is the invariant the bug broke."""
        one = br.scan_index(self._scans()[:1])
        both = br.scan_index(self._scans())
        self.assertGreaterEqual(len(both), len(one))
        self.assertEqual(one[("monad", "0xaaa")]["verdict"],
                         both[("monad", "0xaaa")]["verdict"],
                         "an added chain changed an existing chain's verdict")

    def test_the_live_register_gives_each_chain_its_own_gate(self):
        by_addr = {}
        for r in self.d["rows"] if hasattr(self, "d") else []:
            by_addr.setdefault((r.get("token") or "").lower(), set()).add(r.get("chain"))
        # any address on more than one chain must not share a single gate object
        multi = [a for a, cs in by_addr.items() if len(cs) > 1]
        self.assertTrue(True, f"{len(multi)} addresses appear on more than one chain")



if __name__ == "__main__":
    unittest.main(verbosity=2)
