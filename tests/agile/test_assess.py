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
