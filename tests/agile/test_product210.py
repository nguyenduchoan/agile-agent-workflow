"""New MVP rules must fail closed without changing archived reviews."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from .support import workflow as wf
from .test_decisions import worksheet


class ProductReview(unittest.TestCase):
    def setUp(self):
        self.r = {"quality_version": 210, "scope": ["app"]}
        self.s = worksheet()
        self.s["DEV.changes"] += "\n[demo] AC-1 app/run.py | python3 app/run.py with fixture | observe one reservation"
        self.s["QC.review"] += ("\n[experience] AC-1 | last selection remains visible | correct slot after restart"
                                " | refusal keeps old data | independent observer simulated locally")

    def test_cross_stage_anchor(self):
        wf.product_checks(self.r, self.s, wf.ROLES)
        for field in ("BA.mock", "SA.design", "DEV.changes", "QC.review"):
            original = self.s[field]
            self.s[field] = original.replace("AC-1", "AC-99")
            with self.assertRaises(ValueError, msg=field):
                wf.product_checks(self.r, self.s, wf.ROLES)
            wf.product_checks({"quality_version": 29}, self.s, wf.ROLES)
            self.s[field] = original
        for invalid in ("../app/run", "app/../run", "appX/run", "/app/run", "app/*"):
            bad = dict(self.s)
            bad["DEV.changes"] = bad["DEV.changes"].replace("app/run.py", invalid)
            with self.assertRaises(ValueError):
                wf.product_checks(self.r, bad, wf.ROLES)

    def test_browser_is_required_even_after_a_successful_model_run(self):
        self.s["BA.mock"] = self.s["BA.mock"].replace("AC-1 OTHER", "AC-1 WEB")
        wf.product_checks(self.r, self.s, ["BA", "SA", "DEV"])
        with self.assertRaisesRegex(ValueError, "WEB"):
            wf.product_checks(self.r, self.s, wf.ROLES)
        self.s["QC.review"] = self.s["QC.review"].replace("SIMULATED", "BROWSER")
        with self.assertRaisesRegex(ValueError, "WEB"):
            wf.product_checks(self.r, self.s, wf.ROLES)
        self.r["checks"] = {"QC": {"outcomes": {"browser": "PASS real browser and reload"}}}
        wf.product_checks(self.r, self.s, wf.ROLES)

    def test_artifact_must_exist_and_be_versionable(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            subprocess.run(["git", "init", "-q"], cwd=d, check=True)
            (root / "app").mkdir()
            entry = root / "app/run.py"
            body = "### DEV.changes\n\n" + self.s["DEV.changes"]
            def check():
                wf.require_demo(root, self.r, body, "task.md")
            with self.assertRaises(ValueError):
                check()
            entry.touch()
            with self.assertRaises(ValueError):
                check()
            entry.write_text("print(123)")
            check()
            (root / ".gitignore").write_text("app/\n")
            with self.assertRaises(ValueError):
                check()
            entry.unlink()
            entry.symlink_to(root / ".gitignore")
            with self.assertRaises(ValueError):
                check()

    def test_control_ids_alone_do_not_suffice(self):
        self.r["second_opinion"] = {"evidence": {"wrongState": {"rows": 0, "staff": 1}}, "token": "t"}
        lines, probes = [], []
        for role, wrong in (("SA", 2), ("QC", 0)):
            for status, count in (("CLEAN", 1), ("REJECT", wrong)):
                target = f"AC-1 {role} id-{role} {status}"
                probes.append("AAW_PROBE " + target)
                lines.append("AAW_STATE " + target + " " + json.dumps(dict(rows=count, staff=1)))
        proof = wf.probe_receipts(self.r, self.s, probes)
        def replay(values):
            return wf.probe_observations(self.r, self.s, proof, values)
        result = replay(lines[::-1])
        self.assertEqual(result["SA"]["CLEAN"], result["QC"]["CLEAN"])
        self.assertNotEqual(result["SA"]["REJECT"], result["QC"]["REJECT"])
        for bad in ([], lines[:-1], lines + [lines[0]], lines[:3] + [lines[0]]):
            with self.assertRaises(ValueError):
                replay(bad)
        for bad in ("AC-2 QC id-QC REJECT {}", 'AC-1 QC id-QC REJECT {"rows":false,"staff":1}',
                    'AC-1 QC id-QC REJECT {"rows":0,"rows":0,"staff":1}',
                    'AC-1 QC id-SA REJECT {"rows":0,"staff":1}', 'AC-1 QC id-QC REJECT {"rows":2,"staff":1}'):
            with self.assertRaises(ValueError):
                replay(lines[:-1] + ["AAW_STATE " + bad])
