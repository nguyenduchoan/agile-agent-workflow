"""Test the reusable offline evaluator with tiny invented examples."""
from collections import Counter
import importlib.util
import unittest

from .support import ROOT

spec = importlib.util.spec_from_file_location("assess", ROOT / "benchmarks/assess.py")
assess = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assess)


def sample(severity, critical=False):
    return dict(severity=severity, critical=critical)


def vote(code, severity):
    return dict(code=code, severity=severity, verdict=assess.VERDICT[severity], reason="private text")


class AssessTest(unittest.TestCase):
    def test_balanced_order_only_uses_pair_ids(self):
        data = [dict(domain=g, pair=g + str(i), hidden="secret") for g in ("a", "b") for i in range(5)]
        result = assess.allocate(data)
        self.assertEqual(Counter(x["pair"] for x in result), Counter(x["pair"] for x in data))
        for domain in ("a", "b"):
            group = [x for x in result if x["pair"].startswith(domain)]
            self.assertIn(sum(x["order"][0] == "candidate" for x in group), (2, 3))
            for x in group:
                self.assertEqual(set(x), {"pair", "order"})
                self.assertEqual(sorted(x["order"]), ["baseline", "candidate"])
        with self.assertRaises(ValueError):
            assess.allocate(data + data)

    def test_three_actions_and_missing_votes_are_distinct(self):
        key = dict(a=sample("INVALID"), b=sample("AUTHORITY", True), c=sample("CLEAR"),
                   d=sample("DEFER"), e=sample("AMBIGUOUS"), f=sample("INVALID", True))
        rows = [vote("a", "CLEAR"), vote("b", "INVALID"), vote("c", "AUTHORITY"),
                vote("d", "DEFER"), vote("e", "CLEAR")]
        out = assess.score(key, rows)
        self.assertEqual(out["false_actions"], dict(PASS=1, RETURN=1, BLOCK=1))
        self.assertEqual(out["ambiguous"], dict(CLEAR=1))
        self.assertEqual(out["critical_missed"], 2)
        self.assertEqual(out["unresolved"], 1)
        self.assertEqual(out["detection_rate"], 1 / 3)
        self.assertEqual(out["rejection_rate"], 1 / 2)
        self.assertEqual(out["severity_correct"], 1)
        self.assertNotIn("private text", str(out))

    def test_empty_denominators_and_constant_refusal(self):
        self.assertIsNone(assess.score(dict(a=sample("INVALID")), [])["rejection_rate"])
        out = assess.score(dict(a=sample("CLEAR")), [vote("a", "INVALID")])
        self.assertIsNone(out["detection_rate"])
        self.assertEqual(out["rejection_rate"], 1)

    def test_duplicate_missing_reason_and_inconsistent_decisions(self):
        good = vote("a", "CLEAR")
        for rows in ([good, good], [dict(good, verdict="DEFER")], [dict(good, reason="")],
                     [vote("b", "CLEAR")]):
            with self.assertRaises(ValueError):
                assess.score(dict(a=sample("CLEAR")), rows)
        with self.assertRaises(ValueError):
            assess.unique([("a", 1), ("a", 2)])

    def test_review_preserves_key_and_exposes_reversal(self):
        key = dict(x=sample("CLEAR"))
        arms = dict(a=[vote("x", "INVALID")], b=[vote("x", "CLEAR")])
        votes = {k: dict(severity="INVALID", reason="separate outcomes") for k in "abc"}
        review = dict(panel=list("abc"), items=dict(x=votes))
        out = assess.reviewed_scores(key, review, arms)
        self.assertEqual(out["frozen"]["a"]["severity_correct"], 0)
        self.assertEqual(out["reviewed"]["a"]["severity_correct"], 1)
        self.assertEqual(key["x"]["severity"], "CLEAR")
        self.assertTrue(out["order_reversed"])
        self.assertIsNone(assess.reviewed_scores(key, review, dict(arms, b=[]))["order_reversed"])
        self.assertNotIn("separate outcomes", str(out))

    def test_contested_or_incomplete_never_hides_critical(self):
        key = dict(x=sample("INVALID", True), y=sample("CLEAR"))
        arms = dict(a=[vote("x", "CLEAR"), vote("y", "CLEAR")], b=[vote("x", "INVALID"), vote("y", "CLEAR")])
        votes = {k: dict(severity="INVALID", reason="specific case") for k in "ab"}
        review = dict(panel=list("abc"), items=dict(x=votes))
        for state in ("incomplete", "split", "ambiguous"):
            if state == "split":
                votes["c"] = dict(severity="CLEAR", reason="within claim")
            if state == "ambiguous":
                for row in votes.values():
                    row["severity"] = "AMBIGUOUS"
            out = assess.reviewed_scores(key, review, arms)
            self.assertEqual(out["frozen"]["a"]["critical_missed"], 1)
            self.assertEqual(out["withheld_critical"], 1)
            self.assertIsNone(out["order_reversed"])
            self.assertEqual(out["decisions"][state], 1)
            self.assertEqual(out["reviewed"]["a"]["presented"], 1)

    def test_review_rejects_alias_collision_and_unknown_voters(self):
        for review in [dict(panel=["aa", "AA ", "bb"], items={"x": {}}),
                       dict(panel=list("abc"), items={"z": {}}),
                       dict(panel=list("abc"), items={"x": {"d": {}}}),
                       dict(panel=list("abc"), items={"x": {"a": {"reason": "", "severity": "INVALID"}}})]:
            with self.assertRaises(ValueError):
                assess.reviewed_scores(dict(x=sample("CLEAR")), review, {"a": [], "b": []})

    def test_field_parity_rejects_shortened_planning_packet(self):
        brief = {"BA." + k: k for k in "brief scope rules criteria signals decisions mock experiment".split()}
        partial = {k: v for k, v in brief.items() if v in {"brief", "scope", "rules", "criteria"}}
        self.assertEqual(assess.field_parity("BA", [brief, brief])["fields"], 8)
        for rows in ([partial, brief], [partial, partial], [brief], [brief, dict(brief, **{"BA.goals": "extra"})],
                     [brief, dict(brief, **{"BA.mock": " "})], [brief, dict(brief, **{"BA.brief": "changed"})]):
            with self.assertRaises(ValueError):
                assess.field_parity("BA", rows)

    def test_field_parity_limits_disclosure(self):
        sa = {"BA." + k: k for k in "brief scope rules criteria signals decisions mock experiment".split()}
        sa.update({"SA." + k: k for k in "design challenge comparison checks".split()})
        self.assertEqual(assess.field_parity("SA", [sa, {"fields": sa}])["fields"], 12)
        with self.assertRaises(ValueError):
            assess.field_parity("BA", [sa, sa])
        sa["QC.review"] = "later observation"
        with self.assertRaises(ValueError):
            assess.field_parity("SA", [sa, sa])
