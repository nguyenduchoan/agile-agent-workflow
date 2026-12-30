"""Regression coverage for routing, evidence integrity and reusable decisions."""
import json
from pathlib import Path
import subprocess
import sys

from .support import FIRST_SA, ROOT, workflow
from .test_workflow import WorkflowCase


class AdaptiveTest(WorkflowCase):
    def prepare(self, root, ok=True):
        return self.cli("prepare-close", "--id", "t1", "--owner", "agent-a", cwd=root, ok=ok)

    def command(self, root, source, ok=True):
        return self.cli("verify", "--id", "t1", "--owner", "agent-a", "--label", "required suite",
                        "--run", sys.executable, "-B", "-c", source, cwd=root, ok=ok)

    def test_routing_corpus_and_no_reservation(self):
        rows = json.loads(subprocess.check_output([sys.executable, "-B", str(ROOT / "benchmarks/run.py")]))
        self.assertGreaterEqual(len(rows), 12)
        result = json.loads(self.cli("route", "--title", "Sửa lỗi hiển thị", "--scope", "src/a.py",
                                     "--scope", "src/test_a.py").stdout)
        self.assertEqual(result["roles"], ["DEV"])
        self.assertEqual(result["mode"], "LIGHT")
        self.assertFalse((self.root / ".git/agent-workflow").exists())

    def test_bug_uses_single_writer_then_escalates_on_diff(self):
        args = self.start_args(scope="src")
        out = json.loads(self.cli(*args, "--kind", "fix").stdout)
        root = Path(out["path"])
        self.assertEqual(out["plan"]["roles"], ["DEV"])
        self.assertNotIn("milestone", out)
        self.assertNotIn("BA.", self.doc(root).read_text())
        self.write(root, "src/a.py", "A = 2\n")
        self.write(root, "src/test_a.py", "assert True\n")
        self.assertIn("LIGHT", self.cli("check", "--id", "t1", "--owner", "agent-a", cwd=root).stdout)
        self.write(root, "src/b.py", "B = 2\n")
        self.assertIn("STANDARD", self.cli("check", "--id", "t1", "--owner", "agent-a", cwd=root).stdout)
        self.write(root, "src/auth/c.py", "C = 3\n")
        self.assertIn("STRICT", self.cli("check", "--id", "t1", "--owner", "agent-a", cwd=root).stdout)

    def test_negative_or_missing_results_never_pass(self):
        for value in ("regression FAIL", "lint PASS, test SKIP", "regression PASS NOT_RUN",
                      "a PASS / b SKIPPED", "unit PASS NOT TESTED", "PASS", "tests NOT PASS", "PASS\nFAIL"):
            self.assertFalse(workflow.passing_validation(value), value)
        for mode in ("light", "standard"):
            name = "case-" + mode
            out = json.loads(self.cli(*self.start_args(task_id=name, scope="src/" + name, owner=name),
                                      "--mode", mode).stdout)
            root = Path(out["path"])
            self.ready(root, name)
            for state in workflow.RESULTS[1:]:
                self.task(root, name, validation="regression " + state)
                self.cli("verify", "--id", name, "--owner", name, "--result", state, cwd=root)
                self.task(root, name, validation="regression PASS")
                self.cli("prepare-close", "--id", name, "--owner", name, cwd=root, ok=False)

    def test_real_exit_and_mutations_invalidate_prior_pass(self):
        root = self.start(scope="src")
        self.ready(root)
        fail = self.command(root, "raise SystemExit(12)", ok=False)
        self.assertEqual(json.loads(fail.stdout)["result"], "FAIL")
        self.prepare(root, ok=False)
        self.command(root, "assert 2 + 2 == 4")
        self.command(root, "open('src/a.py', 'w').write('new')", ok=False)
        self.prepare(root, ok=False)
        self.command(root, "assert open('src/a.py').read() == 'new'")
        self.write(root, "src/a.py", "another revision")
        self.assertIn("stale", self.prepare(root, ok=False).stderr)
        self.command(root, "assert open('src/a.py').read() == 'another revision'")
        self.write(root, "src/new.py", "new file")
        self.prepare(root, ok=False)
        self.git("add", "src", cwd=root)
        self.command(root, "assert open('src/new.py').read() == 'new file'")
        self.task(root, validation="substituted command PASS")
        self.prepare(root, ok=False)

    def test_changed_sources_block_integration_even_without_worktree(self):
        root = self.start()
        self.write(root, "src/a.py", "verified")
        self.ready(root)
        self.prepare(root)
        self.write(root, "src/a.py", "not reviewed")
        self.commit(root, "different revision")
        self.git("merge", "--ff-only", "feature/t1")
        for missing in (False, True):
            if missing:
                self.git("worktree", "remove", str(root))
            report = self.sync("--no-fetch")
            self.assertFalse(report["closed"])
            self.assertIn("Stale verification", str(report["warnings"]))

    def test_reopen_reuses_assignment_and_requires_fresh_checks(self):
        root = self.start()
        self.ready(root)
        self.prepare(root)
        self.write(root, "src/a.py", "new version")
        self.cli("reopen", "--id", "t1", "--owner", "other", cwd=root, ok=False)
        self.cli("reopen", "--id", "t1", "--owner", "agent-a", cwd=root)
        self.task(root, status="review", validation="old check PASS")
        self.prepare(root, ok=False)
        self.attest(root)
        self.assertEqual(json.loads(self.prepare(root).stdout)["outcomes"]["approval"], "PENDING")

    def test_optional_claims_and_required_browser(self):
        root = Path(json.loads(self.cli(*self.start_args(), "--require-outcome", "browser").stdout)["path"])
        self.ready(root)
        self.prepare(root, ok=False)
        self.attest(root, "t1", "--outcome", "browser=SKIP no browser installed")
        self.prepare(root, ok=False)
        self.attest(root, "t1", "--outcome", "browser=PASS fixture browser evidence")
        result = json.loads(self.prepare(root).stdout)
        self.assertEqual(result["outcomes"]["value"], "NOT_VALIDATED")
        self.assertEqual(result["outcomes"]["usability"], "NOT_RUN")

    def test_rule_delta_and_stale_dependency(self):
        name = "docs/agile/architecture/domain.json"
        rule = dict(statement="Use one time zone per branch", status="CONFIRMED",
                    source="policy 11", revisit="branch operating hours change")
        self.write(self.root, name, json.dumps({"R1": rule}))
        self.commit(self.root, "rules")
        self.assertEqual(json.loads(self.cli("knowledge", "--rule", "R1").stdout), {"R1": rule})
        args = [*self.start_args(), "--intent", "delta", "--scope", name]
        self.cli(*args, "--rule", "absent", ok=False)
        result = json.loads(self.cli(*args, "--rule", "R1").stdout)
        self.assertEqual(result["plan"]["route"], "DELTA")
        root = Path(result["path"])
        self.assertNotIn("BA.journey", self.doc(root).read_text())
        self.ready(root)
        self.prepare(root, ok=False)
        self.set_body(root, "- [x] checked\n### BA.delta\nR1 now also for closures\n"
                      "### SA.challenge\nTry a paper calendar first\n### DEV.regression\n"
                      "Retained offset and checked closures\n")
        self.write(root, name, json.dumps({"R1": dict(rule, status="ASSUMED")}))
        self.attest(root)
        self.assertIn("Domain context changed", self.prepare(root, ok=False).stderr)
        self.git("restore", name, cwd=root)
        self.attest(root)
        self.prepare(root)

    def test_receipts_detect_tampering_and_role_swaps(self):
        paths = []
        for role in ("BA", "SA"):
            path = self.base / role
            self.write(path, "first.md", FIRST_SA if role == "SA" else "Independent analysis")
            args = ["seal", "--directory", str(path), "--role", role, "--brief", "Build an app",
                    "--owner", "agent-a" if role == "BA" else "agent-b"]
            self.cli(*args)
            self.cli(*args, ok=False)
            paths.append(str(path / "receipt.json"))
        args = [*self.start_args(), "--milestone", "MVP", "--ba-note", paths[0]]
        self.cli(*args, ok=False)
        self.cli(*args, "--sa-note", paths[0], ok=False)
        self.write(self.base / "SA", "first.md", "edited")
        self.cli(*args, "--sa-note", paths[1], ok=False)
        self.write(self.base / "SA", "first.md", FIRST_SA)
        out = json.loads(self.cli(*args, "--sa-note", paths[1]).stdout)
        self.assertIn("SA.comparison", self.doc(Path(out["path"])).read_text())
        self.assertEqual(out["independent"]["BA"]["brief"], "Build an app")

    def test_zero_exit_cannot_hide_skipped_or_failed_required_checks(self):
        root = self.start()
        self.ready(root)
        for output, status in (("OK (skipped=2)", "SKIP"), ("Ran 0 tests in 0.0s", "SKIP"),
                               ("# skipped 1", "SKIP"), ("ℹ skipped 2", "SKIP"), ("ℹ tests 0", "SKIP"),
                               ("AC-3 PASS SKIP browser unavailable", "SKIP"), ("2 passed, 1 failed", "FAIL"),
                               ("FAILED (failures=1)", "FAIL")):
            result = self.command(root, "print(" + repr(output) + ")", ok=False)
            self.assertEqual(json.loads(result.stdout)["result"], status)
            self.prepare(root, ok=False)
        self.command(root, "print('2 passed, 0 failed')")
        self.cli("verify", "--id", "t1", "--owner", "agent-a", "--result", "FAIL", cwd=root)
        self.prepare(root, ok=False)

    def test_rule_source_uses_committed_baseline_without_dirty_main(self):
        path = "docs/agile/architecture/domain.json"
        entry = dict(status="INFERRED", source="desk interview", revisit="new hours", statement="Open on Fridays")
        self.write(self.root, path, json.dumps({"R1": entry}))
        self.commit(self.root, "record inferred rule")
        self.write(self.root, path, "{}")
        result = json.loads(self.cli(*self.start_args(), "--rule", "R1").stdout)
        self.assertEqual(result["rules"]["R1"], workflow.digest(entry))
        self.assertEqual((self.root / path).read_text(), "{}")

    def test_adversarial_routing_and_declared_impact(self):
        policy = workflow.Policy(self.policy, "test")
        for name, title, scopes, *expected in json.loads(
                (ROOT / "benchmarks/v25/routes.json").read_text(encoding="utf-8")):
            with self.subTest(case=name):
                plan = workflow.classify(title, scopes, policy)
                self.assertEqual([plan[k] for k in ("route", "mode", "discovery")], expected)
        for impact, mode in (("unknown", "STANDARD"), ("money", "STRICT"), ("privacy", "STRICT"),
                             ("integrity", "STRICT"), ("access", "STRICT"), ("irreversible", "STRICT")):
            result = json.loads(self.cli("route", "--mode", "light", "--intent", "trivial", "--impact", impact,
                                         "--scope", "a.py", "--title", "Typo").stdout)
            self.assertEqual(result["mode"], mode)
        args = [*self.start_args(), "--kind", "fix", "--impact", "privacy", "--mode", "light"]
        record = json.loads(self.cli(*args).stdout)
        self.assertEqual(record["mode"], "STRICT")
        self.assertEqual(record["plan"]["impacts"], ["privacy"])
        self.assertEqual(record["plan"]["roles"], ["SA", "DEV", "QC"])

    def test_consequences_override_light_and_cosmetic_intent(self):
        policy = workflow.Policy(self.policy, "test")
        for title, path in [("Fix typo", "src/payment.py"), ("Fix card charged twice", "src/a.py"),
                            ("Sửa lỗi xem đơn của người khác", "docs/info.md")]:
            result = workflow.classify(title, [path], policy, "trivial", "LIGHT", impacts=["limited"])
            self.assertEqual(result["route"], "STRICT")

    def test_new_consequence_raises_floor_and_invalidates_pass_without_path_change(self):
        out = json.loads(self.cli(*self.start_args(), "--kind", "fix").stdout)
        work = Path(out["path"])
        self.ready(work)
        cmd = ["extend", "--id", "t1", "--owner", "agent-a"]
        self.cli(*cmd, cwd=work, ok=False)
        for impact, mode in (("unknown", "STANDARD"), ("irreversible", "STRICT"), ("limited", "STRICT")):
            updated = json.loads(self.cli(*cmd, "--impact", impact, cwd=work).stdout)
            self.assertEqual(updated["mode"], mode)
            self.assertEqual(updated["checks"], {})
            self.assertIn("unknown", updated["plan"]["impacts"])
        self.assertEqual(updated["plan"]["roles"], ["SA", "DEV", "QC"])

    def test_local_presentation_variants_do_not_inherit_unrelated_route(self):
        policy = workflow.Policy(self.policy, "test")
        for title in ["Sửa lỗi hiển thị khác màu", "Sửa lỗi nhãn số hóa", "Fix spelling in the digitize button"]:
            self.assertEqual(workflow.classify(title, ["view.css"], policy)["mode"], "LIGHT")
        self.assertEqual(workflow.classify("Fix a bug", ["view.css"], policy)["mode"], "STANDARD")

    def test_structured_assessment_carries_through_route_and_start(self):
        evidence = self.base / "impact.json"
        args = ["--assessment", evidence]
        route = ["route", "--title", "Fix update", "--scope", "src/a.py", *args]
        evidence.write_text('{"impacts":["limited"]}')
        self.cli(*route, ok=False)
        assessment = dict(affected="Warehouse clerk", change="Adjust balance", repeat="Duplicate movement",
                          restore="Manual reconciliation", impacts=["integrity"])
        evidence.write_text(json.dumps(assessment))
        self.assertEqual(json.loads(self.cli(*route).stdout)["mode"], "STRICT")
        task = json.loads(self.cli(*self.start_args(), "--kind", "fix", *args).stdout)
        self.assertEqual(task["mode"], "STRICT")
        self.assertEqual(task["assessments"], [assessment])

    def test_unstructured_first_reads(self):
        paths = []
        for role, owner, message in (("BA", "agent-a", "Find out what is already working."),
                                     ("SA", "sa", "Consider two alternative end goals.")):
            folder = self.base / role
            self.write(folder, "first.md", message)
            self.cli("seal", "--role", role, "--owner", owner, "--brief", "Build an app", "--directory", folder)
            paths.extend(["--" + role.lower() + "-note", folder / "receipt.json"])
        out = json.loads(self.cli(*self.start_args(), "--milestone", "MVP", *paths).stdout)
        self.assertEqual(out["quality_version"], 210)
