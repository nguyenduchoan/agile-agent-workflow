"""Regression tests for new MVPs. An AC, its data, and a working link are distinct."""
import unittest

from .support import workflow as wf
from .test_decisions import worksheet


class ContinuityTest(unittest.TestCase):
    def setUp(self):
        self.s = worksheet()
        self.s["SA.design"] = self.s["SA.design"].replace(
            "RESULT LIVE request receipt", "BOTH REOPEN source object")
        self.lines = ["AAW_VISIT AC-1 " + rest for rest in
                      ("OPEN source object", "RELOAD object object", "BACK object source", "RESTORE source source")]
        self.r = {"quality_version": 211, "independent": True}

    def test_actual_endpoints_and_order(self):
        receipt = wf.visit_receipt(self.s, self.lines)
        self.assertEqual(receipt["steps"], ["OPEN", "RELOAD", "BACK", "RESTORE"])
        self.assertNotIn("object", str(receipt))
        for broken in ([], self.lines[:3], self.lines[::-1], self.lines + self.lines[:1],
                       [self.lines[0].replace("object", "source")] + self.lines[1:],
                       [self.lines[0].replace("AC-1", "AC-2")] + self.lines[1:],
                       self.lines[:2] + [self.lines[2].replace("source", "object")] + self.lines[3:]):
            with self.assertRaises(ValueError):
                wf.visit_receipt(self.s, broken)

    def test_missing_or_stale_independent_proof(self):
        wf.continuity_checks(self.r, self.s, ["BA", "SA"], "AC-1")
        with self.assertRaisesRegex(ValueError, "stale"):
            wf.continuity_checks(self.r, self.s, wf.ROLES, "AC-1")
        self.r["checks"] = {"QC": {"visits": wf.visit_receipt(self.s, self.lines)}}
        wf.continuity_checks(self.r, self.s, wf.ROLES, "AC-1")
        self.s["SA.design"] = self.s["SA.design"].replace("source object", "source different")
        with self.assertRaisesRegex(ValueError, "stale"):
            wf.continuity_checks(self.r, self.s, wf.ROLES, "AC-1")
        wf.continuity_checks(dict(self.r, independent=False), self.s, wf.ROLES, "AC-1")

    def test_modes(self):
        for mode, indices in [("BOTH LIVE", [0, 2]), ("ONE REOPEN", [0, 1]),
                              ("ONE LIVE", [0]), ("RESULT LIVE", [0]), ("RESULT REOPEN", [0, 1])]:
            s = dict(self.s)
            s["SA.design"] = s["SA.design"].replace("BOTH REOPEN", mode)
            wf.visit_receipt(s, [self.lines[i] for i in indices])
            with self.assertRaises(ValueError):
                wf.visit_receipt(s, self.lines)

    def test_missing_ambiguous_or_unbound_journey(self):
        for field, a, b in (("BA.mock", "distinction", "missing"),
                            ("BA.mock", "distinction] AC-1", "distinction] AC-2"),
                            ("SA.design", "journey] AC-1", "journey] AC-2"),
                            ("SA.design", "BOTH", "MISSING"), ("SA.design", "REOPEN", "MAYBE"),
                            ("SA.design", "source object", "source SOURCE"),
                            ("SA.design", "source object", "source ../object")):
            s = dict(self.s)
            s[field] = s[field].replace(a, b)
            with self.assertRaises(ValueError, msg=b):
                wf.continuity_checks(self.r, s, ["BA", "SA"], "AC-1")
            wf.continuity_checks(dict(self.r, quality_version=210), s, wf.ROLES, "AC-1")
