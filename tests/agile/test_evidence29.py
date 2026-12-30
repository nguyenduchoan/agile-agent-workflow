"""Strict only for new MVPs. Machine evidence does not establish human decisions."""
import unittest

from .support import workflow as wf
from .test_decisions import worksheet


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.doc = worksheet()
        self.record = {"quality_version": 29}

    def test_handoff_does_not_disclose_the_private_opinion(self):
        review = dict(owner="reviewer", token="binding", verdict="PASS", at="timestamp",
                      evidence={"wrongState": {"hidden": "probe"}}, future="private")
        self.record["second_opinion"] = review
        public = wf.public(self.record)["second_opinion"]
        self.assertEqual(public, dict(owner="reviewer", token="binding", verdict="PASS", at="timestamp"))
        self.assertIn("evidence", self.record["second_opinion"])
        self.assertEqual(wf.public(dict(self.record, quality_version=28))["second_opinion"], review)

    def test_choices_incremental_and_qualitative(self):
        wf.validate_exploration(self.doc, 29)
        old = self.doc["BA.signals"]
        self.doc["BA.signals"] = old.replace("F*d-M)>=C", "F*d-ΔM)>=ΔC")
        wf.validate_exploration(self.doc, 29)
        with self.assertRaises(ValueError):
            wf.validate_exploration(self.doc, 28)
        self.doc["BA.signals"] = old.replace(wf.one_line(old, "value"),
            "NOT_VALIDATED calls take staff time | measure unassisted requests | stop on increased burden")
        wf.validate_exploration(self.doc, 29)
        for bad in ("same answer for all observations",
                    "input one here | retain old system | input two here | Retain old system. | owner must decide"):
            self.doc["BA.signals"] = old.replace(wf.one_line(old, "switch"), bad)
            with self.assertRaises(ValueError):
                wf.validate_exploration(self.doc, 29)
            wf.validate_exploration(self.doc, 28)

    def test_failure_is_explicit_and_backward_compatible(self):
        s = self.doc["BA.rules"].replace('"failure":{"rows":0', '"failure":{"rows":3')
        self.doc["BA.rules"] = s
        wf.interaction_checks({"quality_version": 28}, self.doc, ["BA"])
        with self.assertRaisesRegex(ValueError, "transition"):
            wf.interaction_checks(self.record, self.doc, ["BA"])
        self.doc["BA.rules"] = s.replace('"unchanged"', '["rows"]')
        wf.interaction_checks(self.record, self.doc, ["BA"])
        self.doc["BA.rules"] = s.replace('"unchanged"', '["staff"]')
        with self.assertRaises(ValueError):
            wf.interaction_checks(self.record, self.doc, ["BA"])

    def test_types_sets_and_sequences(self):
        a = {"members": ["a", "b"], "history": ["b", "a", "a"]}
        original = dict(before=a, after=a, forbid={"members": ["a"]})
        rules = '[semantics] {"sets":["members"],"ordered":["history"],"failure":"unchanged"}'
        sections = {"BA.rules": rules}
        wf.state_semantics(sections, original, a, dict(a, history=["a", "b", "a"]))
        for bad in (["b", "a"], ["a", "a"], 1):
            with self.assertRaises(ValueError):
                wf.state_semantics(sections, original, a, dict(a, members=bad))
        for variant in ('[]', '["members"]', '["history","history"]'):
            with self.assertRaises(ValueError):
                wf.state_semantics({"BA.rules": rules.replace('["history"]', variant)}, original, a)
        with self.assertRaises(ValueError):
            wf.state_semantics(sections, dict(original, forbid={"history": False}), a)

    def test_separate_authority_even_with_simulation(self):
        for claim in ("PASS Đã xác nhận bằng mô phỏng nội bộ", "PASS a | a | a b c",
                      "PASS unknown | rec9 | a b c", "PASS a | rec9 | OK"):
            self.record["checks"] = {"QC": {"outcomes": {"approval": claim}}}
            with self.assertRaisesRegex(ValueError, "Approval"):
                wf.check_consequence(self.record, self.doc, wf.ROLES)
            self.assertEqual(wf.check_consequence(dict(self.record, quality_version=28), self.doc, wf.ROLES),
                             "SIMULATED")
        wf.approval_evidence({"approval": "PASS board7 | record88 | approve prototype scope"})
        wf.approval_evidence({"approval": "PENDING"})

    def test_paired_and_converging_controls(self):
        data = {"wrongState": {"rows": 0, "staff": 1}}
        self.record["second_opinion"] = dict(evidence=data, token="stable")
        lines = [f"AAW_PROBE AC-1 {role} test-{role} {outcome}"
                 for role in ("SA", "QC", "EXTRA") for outcome in ("CLEAN", "REJECT")]
        self.assertEqual(wf.probe_receipts(self.record, self.doc, lines[:4])["design"], "stable")
        for bad in (lines, lines[:3], lines[:3] + [lines[2]], [s.replace("test-QC", "test-SA") for s in lines[:4]],
                    [s.replace("AC-1", "AC-2") for s in lines[:4]]):
            with self.assertRaises(ValueError):
                wf.probe_receipts(self.record, self.doc, bad)
        data["wrongState"]["rows"] = 2
        with self.assertRaises(ValueError):
            wf.probe_receipts(self.record, self.doc, lines[:4])
        wf.probe_receipts(self.record, self.doc, lines)
