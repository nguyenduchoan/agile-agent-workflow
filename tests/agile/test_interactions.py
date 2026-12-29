"""Enforce observable differences without interpreting product decisions."""
import json
import unittest

from .support import workflow as wf
from .test_decisions import worksheet


class InteractionTest(unittest.TestCase):
    def setUp(self):
        self.record = {"quality_version": 28}
        self.doc = worksheet()
        self.doc["QC.review"] += ("\n[recheck] AC-1 | Exactly one row saved | Losing claimant sees nothing"
                                  " | Another clerk checked reference | Failed save retained staff")

    def reject(self, key, before, after):
        with self.subTest(key=key, before=before, after=after):
            self.assertIn(before, self.doc[key])
            altered = {**self.doc, key: self.doc[key].replace(before, after)}
            with self.assertRaises(ValueError):
                wf.interaction_checks(self.record, altered, wf.ROLES)

    def test_partition_and_failure_invariants(self):
        wf.interaction_checks(self.record, self.doc, wf.ROLES)
        for old, new in [('["rows"]', '["rows","rows"]'), ('["rows"]', '[]'),
                         ('"preserve":["staff"]', '"preserve":["rows"]'),
                         ('"failure":{"rows":0', '"failure":{"rows":false'),
                         ('"failure":{"rows":0,', '"failure":{'),
                         ('"failure":{"rows":0', '"failure":{"rows":0,"rows":0'),
                         ('"failure":{"rows":0,"staff":1', '"failure":{"rows":0,"staff":2')]:
            self.reject("BA.rules", old, new)

    def test_interactions_and_recovery(self):
        for key, tag in (("BA.flow", "resume"), ("BA.decisions", "depends"), ("SA.checks", "combine"),
                         ("SA.challenge", "mutation"), ("QC.review", "recheck")):
            self.reject(key, "[" + tag + "]", "[missing]")
        self.reject("BA.flow", "[resume] AC-3", "[resume] AC-8")
        self.reject("BA.decisions", "[depends] A1", "[depends] A1 A1")
        self.reject("BA.decisions", "[depends] A1", "[depends] A2")
        self.reject("SA.checks", "[combine] AC-2", "[combine] AC-9")
        self.reject("SA.challenge", "[mutation] AC-1", "[mutation] AC-2")
        self.reject("QC.review", "[recheck] AC-1", "[recheck] AC-2")
        self.reject("QC.review", "Exactly one row saved", "Losing claimant sees nothing")

    def test_mutation_needs_one_real_consequence(self):
        for wrong in (None, {}, {"rows": 3}, {"rows": 1, "staff": 1}, {"rows": True, "staff": 1}):
            with self.assertRaises(ValueError):
                wf.mutation(self.doc, wrong)
        self.assertEqual(wf.mutation(self.doc, {"rows": 1, "staff": 0}), ["staff"])

    def test_stage_lock_and_scope(self):
        wf.freeze_stage(self.record, "### BA.flow\n\nFirst version", "BA")
        wf.freeze_stage(self.record, "### BA.flow\n\nLater version", "BA")
        self.assertEqual(self.record["stage_seals"]["BA"]["fields"], {"BA.flow": "First version"})
        for legacy in ({}, {"quality_version": 27}):
            wf.interaction_checks(legacy, {}, wf.ROLES)
            wf.freeze_stage(legacy, "", "BA")
            self.assertNotIn("stage_seals", legacy)
        doc = {k: v for k, v in self.doc.items() if k.startswith("BA.")}
        wf.interaction_checks(self.record, doc, ["BA"])

    def test_count_transfers_without_leaking_domain_information(self):
        events = [dict(event="handoff", from_role="BA", to_role="SA"),
                  dict(event="qc-review", decision="RETURN", cause="interaction", reason="sensitive"),
                  dict(event="handoff", from_role="SA", to_role="BA", cause="interaction"),
                  dict(event="qc-review", decision="RETURN", cause="sensitive")]
        summary = wf.review_summary([dict(self.record, events=events), {"quality_version": 27, "events": events}])
        self.assertEqual(summary["forward"], {"BA": 1})
        self.assertEqual(summary["returns"], {"interaction": 2})
        self.assertNotIn("sensitive", json.dumps(summary))
