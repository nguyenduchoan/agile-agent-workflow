"""Where enforceable facts end and an independent reading begins."""
import unittest

from .support import SKILL, V2_POLICY, workflow as wf


def worksheet():
    data = wf.delivery_sections((SKILL / "references/example.vi.md").read_text(encoding="utf-8"))
    state = 'R1 AC-1 MATCH slotA {"staff": 1, "rows": 1}'
    data["DEV.changes"] = "[implemented] " + state
    data["QC.review"] = "[observed] " + state + "\n[evidence] SIMULATED In-memory desk and no participants"
    return data


class DecisionTest(unittest.TestCase):
    def test_order_independent_and_type_sensitive(self):
        for number in range(1, 21):
            doc = {k: v.replace("slotA", "slot" + str(number)) for k, v in worksheet().items()}
            self.assertEqual(wf.check_consequence({}, doc, wf.ROLES), "SIMULATED")
        for field in ("DEV.changes", "SA.challenge", "QC.review"):
            doc = worksheet()
            doc[field] = doc[field].replace('"rows": 1', '"rows": true')
            with self.assertRaisesRegex(ValueError, "contradicts"):
                wf.check_consequence({}, doc, wf.ROLES)

    def test_evidence_is_bounded_by_observations(self):
        doc = worksheet()
        for level in ("BROWSER", "USER"):
            doc["QC.review"] = worksheet()["QC.review"].replace("SIMULATED", level)
            with self.assertRaisesRegex(ValueError, "browser"):
                wf.check_consequence({}, doc, wf.ROLES)
        outcomes = {"browser": "PASS observed"}
        record = {"checks": {"QC": {"outcomes": outcomes}}}
        with self.assertRaisesRegex(ValueError, "user observation"):
            wf.check_consequence(record, doc, wf.ROLES)
        outcomes["usability"] = "PASS participant"
        self.assertEqual(wf.check_consequence(record, doc, wf.ROLES), "USER")
        with self.assertRaisesRegex(ValueError, "upgrade"):
            wf.check_consequence(record, worksheet(), wf.ROLES)

    def test_value_claim_requires_independent_scoring(self):
        outcomes = dict(browser="PASS exercise", usability="PASS observation", value="PASS measurement")
        record = {"checks": {"QC": {"outcomes": outcomes}}}
        doc = worksheet()
        doc["QC.review"] = doc["QC.review"].replace("SIMULATED", "USER")
        with self.assertRaisesRegex(ValueError, "study"):
            wf.check_consequence(record, doc, wf.ROLES)
        doc["QC.review"] += "\n[study] p1 | p2 | P1 | paper desk | measured difference | small pilot"
        with self.assertRaisesRegex(ValueError, "distinct study"):
            wf.check_consequence(record, doc, wf.ROLES)
        doc["QC.review"] = doc["QC.review"].replace("P1", "p3")
        self.assertEqual(wf.check_consequence(record, doc, wf.ROLES), "USER")

    def test_explicit_risk_beats_document_copy(self):
        title = "Sửa lỗi chính tả chữ thanh toán trong hướng dẫn"
        policy = wf.Policy(V2_POLICY, "routing")
        for paths, impacts, expected in ((["docs/guide.md"], [], "DIRECT"),
                                         (["docs/guide.md"], ["unknown"], "STANDARD"),
                                         (["docs/guide.md"], ["money"], "STRICT"),
                                         (["billing/guide.md"], [], "STRICT")):
            self.assertEqual(wf.classify(title, paths, policy, impacts=impacts)["route"], expected)

    def test_blocking_risk_cannot_pass(self):
        for change in ("STOP", "OTHER"):
            with self.assertRaises(ValueError):
                wf.assumptions({"BA.decisions": worksheet()["BA.decisions"].replace("VALUE", change)})
