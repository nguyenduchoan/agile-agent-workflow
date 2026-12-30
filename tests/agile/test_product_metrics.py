import importlib.util
import unittest

from .support import ROOT

spec = importlib.util.spec_from_file_location("product_metrics", ROOT / "benchmarks/product.py")
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)


class ProductMetrics(unittest.TestCase):
    def test_faults_keep_inconclusive_and_defensive_separate(self):
        key = {code: dict(scope="contract", effect="e", critical=True) for code in "abcdefgh"}
        key["h"]["scope"] = "defensive"
        hit = dict(clean="PASS", mutant="ASSERTION", effect="e")
        miss = dict(clean="PASS", mutant="PASS")
        dev = dict(a=hit, b=hit, c=miss, d=miss, e=dict(hit, effect="irrelevant"), f=hit, h=miss)
        qc = dict(a=hit, b=miss, c=hit, d=miss, e=hit, f=dict(hit, clean="FAIL"), h=hit)
        result = p.faults(key, dev, qc)
        self.assertEqual(result["defensive"]["paired_rate"], 1)
        main = result["contract"]
        self.assertEqual(main["scheduled"], 7)
        self.assertEqual(main["paired_rate"], 3 / 7)
        self.assertEqual(main["inconclusive"], 3)
        self.assertEqual(main["clean_qc_failed"], 1)
        self.assertEqual(main["critical_unresolved"], 4)
        for k in ("dev_only", "qc_only", "both", "escape"):
            self.assertEqual(main[k], 1)
        self.assertIsNone(p.faults({"h": key["h"]}, {}, {})["contract"]["paired_rate"])
        with self.assertRaises(ValueError):
            p.faults(key, dev, dict(qc, unknown=miss))

    def test_no_majority_over_a_critical_gap(self):
        key = dict(primary=True, details=False, interaction=False)
        vote = dict(result="PASS", basis="visible after reopening")
        a = dict(judge="a", items=dict(primary=vote, details=vote, interaction=vote))
        b = dict(judge="b", items=dict(primary=dict(vote, result="GAP"), details=vote))
        report = p.product(key, [a, b])
        self.assertEqual(report["critical"], {"disputed": 1})
        self.assertEqual(report["capabilities"], dict(disputed=1, unverified=1, supported=1))
        self.assertEqual(p.product(key, [])["critical"], {"unverified": 1})
        for invalid in ([a, a], [dict(a, items={"other": vote})], [dict(a, items={"primary": {}})]):
            with self.assertRaises(ValueError):
                p.product(key, invalid)
