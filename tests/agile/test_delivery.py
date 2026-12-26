"""Exercise the actual multilingual worksheets and role gates in disposable Git worktrees."""

import json
from pathlib import Path

from .support import SKILL, workflow
from .test_workflow import WorkflowCase


def example():
    return (SKILL / "references/example.vi.md").read_text(encoding="utf-8")


class DeliveryTest(WorkflowCase):
    def begin(self, milestone="mvp", *extra, command="start"):
        output = json.loads(self.cli(*self.start_args(command=command), "--milestone", milestone, *extra).stdout)
        self.assertEqual((output["milestone"], output["role"]), (milestone.upper(), "BA"))
        self.work = Path(output["path"])
        self.owner = output["owner"]
        return output

    def body(self):
        return workflow.parse_task(self.doc(self.work).read_text())[1]

    def replace(self, old, new):
        self.assertIn(old, self.body())
        self.set_body(self.work, self.body().replace(old, new))

    def fill(self, *roles):
        # Exercise the real worked example for all BA and SA fields shared by the milestones.
        sections = workflow.delivery_sections(self.body())
        values = workflow.delivery_sections(example())
        values.update({
            "BA.scenarios": "The desk verifies two clients, one slot and exactly one confirmation.",
            "SA.environment": "Reset the slot fixture and isolate both client sessions before each run.",
            "QC.acceptance": "Demo completed on fixture A, actual business approval pending the salon owner.",
            "BA.operations": "Desk reconciles missing appointments. Pause on the first duplicate.",
            "SA.resilience": "Disable new bookings, retain reads, verify the booking count after restore.",
            "QC.readiness": "Alert and recovery exercise on synthetic records showed identical counts.",
            "DEV.changes": "src/a.py covers AC-1 AC-2 AC-3 AC-4 using the slot fixture.",
            "QC.business": "AC-3 lost reply replayed. Desk shows one row with the original code.",
            "QC.review": "Tested a second device. The original reservation stayed visible to staff.",
            "QC.results": "- AC-1 PASS created one row\n- AC-2 PASS conflict hid customer data\n"
                          "- AC-3 PASS same identifier\n- AC-4 PASS changed time rejected",
        })
        for key, old in sections.items():
            if key.partition(".")[0] in roles:
                self.replace(old, values[key])
        if "DEV" in roles:
            self.write(self.work, "src/a.py", "A = 2\n")
            self.task(self.work, validation="fixture test PASS", architecture="unchanged: existing slot contract")
        if "QC" in roles:
            self.replace("- [ ] AC-", "- [x] AC-")
            self.task(self.work, status="review")

    def route(self, role, *extra, owner=None, ok=True):
        recipient = owner or self.owner
        args = ["handoff", "--id", "t1", "--from-owner", self.owner, "--to-owner", recipient]
        if role:
            args.extend(("--to-role", role))
        result = self.cli(*args, *extra, cwd=self.work, ok=ok)
        if ok:
            self.owner = recipient
            return json.loads(result.stdout)
        return result.stderr

    def decision(self, verdict="PASS", *extra, reason="Empty calendar and replay checked against desk records.",
                 ok=True, owner=None):
        result = self.cli("business-review", "--id", "t1", "--owner", owner or self.owner,
                          "--decision", verdict, "--reason", reason, *extra, cwd=self.work, ok=ok)
        return json.loads(result.stdout) if ok else result.stderr

    def prepare(self, ok=True):
        return self.cli("prepare-close", "--id", "t1", "--owner", self.owner, cwd=self.work, ok=ok)

    def test_brief_runs_without_git_and_matches_each_milestone(self):
        for milestone, field in (("mvp", "BA.experiment"), ("uat", "BA.scenarios"), ("prod", "SA.resilience")):
            for language in ("vi", "en"):
                output = self.cli("brief", "--milestone", milestone, "--lang", language, cwd=self.base).stdout
                self.assertIn(field, output)
                self.assertEqual("Khách" in output, language == "vi")
                self.assertIn("BA.mock", output)
                self.assertEqual(set(workflow.delivery_sections(output)),
                                 set(workflow.delivery_fields(milestone.upper())) | {"BA.criteria", "QC.results"})
        self.cli("brief", "--milestone", "other", cwd=self.base, ok=False)
        self.assertFalse((self.root / ".git/agent-workflow").exists())

    def test_mvp_real_example_handoffs_review_and_integration(self):
        self.set_policy(language="vi")
        self.assertEqual(self.begin("MVP", "--mode", "light")["mode"], "STANDARD")
        self.assertIn("Khách", self.body())
        self.fill("BA")
        self.assertEqual(self.route("sa", owner="alice")["role"], "SA")
        self.assertIn("MVP/SA", self.cli("status", "--format", "text").stdout)
        self.assertEqual(self.route(None, owner="bob")["role"], "SA")
        self.fill("SA")
        self.decision()
        self.route("dev", owner="dev")
        self.fill("DEV")
        self.route("qc", owner="qa")
        self.fill("QC")
        output = json.loads(self.prepare().stdout)
        draft = Path(output["pr_description"]).read_text()
        for word in ("MVP", "QC.results", "BA.rules", "SA.review", "AC-4 PASS"):
            self.assertIn(word, draft)
        self.commit(self.work, "deliver increment")
        self.git("merge", "--ff-only", "feature/t1")
        self.assertEqual(self.sync("--no-fetch")["closed"][0]["id"], "t1")

    def test_shallow_duplicate_fenced_blocked_or_skipped_work_stays_open(self):
        self.begin()
        before = self.registry(), self.doc(self.work).read_bytes()
        self.assertIn("BA.problem", self.route("SA", ok=False))
        self.route("DEV", ok=False)
        self.route("QC", ok=False)
        self.assertEqual(before, (self.registry(), self.doc(self.work).read_bytes()))
        self.ready(self.work)
        self.prepare(ok=False)
        self.task(self.work, status="in_progress")
        self.set_body(self.work, example())
        good = self.body()
        for body in ("~~~\n" + good + "\n~~~\n", good + "\n### BA.rules\nAnother rule\n",
                     good.replace("AC-2", "AC-1"), good.replace("### BA.flow", "### Renamed")):
            self.set_body(self.work, body)
            self.route("SA", ok=False)
        self.set_body(self.work, good + "\nBLOCKER clarify capacity\n")
        self.task(self.work, status="blocked")
        self.route("SA", ok=False)
        self.task(self.work, status="in_progress")
        self.route("SA")
        self.assertIn("BLOCKER", self.route("DEV", ok=False))

    def test_feedback_reopens_affected_reviews_and_requires_revalidation(self):
        self.begin()
        self.fill("BA", "SA", "DEV")
        self.route("SA")
        self.replace("R1 |", "R1 revised |")
        self.assertIn("Return to BA", self.route("DEV", ok=False))
        self.route("BA", ok=False)
        self.route("BA", "--reason", "ghp_" + "x" * 36, ok=False)
        self.route("BA", "--reason", "Clarify shared slots")
        self.route("SA")
        self.decision()
        self.route("DEV")
        self.route("QC", ok=False)
        self.task(self.work, validation="contract PASS")
        self.route("QC")
        self.fill("QC")
        self.replace("src/a.py covers", "src/a.py and a new component cover")
        self.assertIn("Return to DEV", self.prepare(ok=False).stderr)
        self.route("DEV", "--reason", "Retry returned a different code")
        self.assertEqual(self.registry()["tasks"]["t1"]["events"][-1]["reason"], "Retry returned a different code")
        self.route("QC", ok=False)
        self.task(self.work, validation="retry PASS")
        self.assertIn("unchecked", self.route("QC", ok=False))
        self.replace("- [x] AC-", "- [ ] AC-")
        self.route("QC")
        self.replace("- [ ] AC-", "- [x] AC-")
        self.task(self.work, status="review")
        self.replace("same identifier", "same identifier after retest")
        self.prepare()

    def test_uat_rejects_missing_scenarios_untraced_criteria_and_false_passes(self):
        self.begin("uat")
        self.fill("BA", "SA")
        self.replace("### BA.scenarios", "### Other")
        self.assertIn("BA.scenarios", self.route("SA", ok=False))
        self.replace("### Other", "### BA.scenarios")
        self.route("SA")
        self.replace("AC-3 ngắt", "AC-9 ngắt")
        self.assertIn("SA.checks", self.route("DEV", ok=False))
        self.replace("AC-9 ngắt", "AC-3 ngắt")
        self.decision()
        self.route("DEV")
        self.fill("DEV")
        self.replace("AC-4 using", "using")
        self.assertIn("DEV.changes", self.route("QC", ok=False))
        self.replace("AC-3 using", "AC-3 AC-4 using")
        self.route("QC")
        self.fill("QC")
        good = self.body()
        for change in ("AC-2 PASS duplicate", "AC-3 FAIL mismatch", "AC-3 PASS NOT PASS",
                       "AC-3 PASS", "AC-7 PASS unrelated", "AC-3 PASS TODO(agile)"):
            self.set_body(self.work, good.replace("AC-3 PASS same identifier", change))
            self.prepare(ok=False)
        self.set_body(self.work, good.replace("### QC.acceptance", "### Other"))
        self.assertIn("QC.acceptance", self.prepare(ok=False).stderr)
        self.set_body(self.work, good)
        self.prepare()

    def test_prod_adoption_preserves_custom_template_and_cannot_lower_risk(self):
        template = "docs/agile/architecture/custom.md"
        self.write(self.root, template, "# Project {id}\nPreserve this note.\n")
        self.set_policy(task_template=template)
        self.git("switch", "-c", "feature/prod")
        self.assertEqual(self.begin("prod", "--mode", "light", command="adopt")["mode"], "STRICT")
        self.assertIn("# Project t1\nPreserve this note.", self.body())
        self.fill("BA", "SA", "DEV")
        self.route("SA")
        self.decision()
        self.route("DEV")
        self.route("QC")
        self.fill("QC")
        self.task(self.work, mode="LIGHT")
        self.assertIn("rollback", self.prepare(ok=False).stderr)
        self.task(self.work, risks="concurrent bookings", rollout="one salon", rollback="disable writes")
        self.assertEqual(json.loads(self.prepare().stdout)["prepared_mode"], "STRICT")

    def test_repeated_boilerplate_and_copied_prompts_do_not_count_as_analysis(self):
        self.begin()
        self.fill("BA")
        sections = workflow.delivery_sections(self.body())
        for bad in ("TBD", "x", sections["BA.scope"], workflow.DELIVERY["BA.rules"][1]):
            self.replace(sections["BA.rules"], bad)
            self.assertIn("BA.rules", self.route("SA", ok=False))
            self.set_body(self.work, example())
        self.replace(sections["BA.criteria"], "- [ ] AC-1 Save this booking\n- [ ] AC-2 Save this booking")
        self.assertIn("BA.criteria", self.route("SA", ok=False))

    def test_registered_milestone_and_role_cannot_be_rewritten(self):
        self.begin()
        self.task(self.work, milestone="UAT")
        self.route("SA", ok=False)
        self.task(self.work, milestone="MVP", role="QC")
        self.cli("check", "--id", "t1", "--owner", self.owner, cwd=self.work, ok=False)
        self.ready(self.work)
        self.prepare(ok=False)
        metadata, body = workflow.parse_task(self.doc(self.work).read_text())
        metadata.pop("milestone")
        metadata.pop("role")
        self.doc(self.work).write_text(workflow.task_text(metadata, body))
        self.prepare(ok=False)

    def test_business_decision_is_bound_to_role_and_current_evidence(self):
        self.begin()
        self.fill("BA", "SA")
        self.decision(ok=False)
        self.route("SA", owner="sa")
        self.decision(owner="imposter", ok=False)
        self.assertIn("Business Review", self.route("DEV", ok=False))
        for invalid in ("PASS", "Still NOT PASS", "Open BLOCKER"):
            self.decision(reason=invalid, ok=False)
        self.decision(reason="ghp_" + "x" * 36, ok=False)
        self.decision(reason="unsafe\nline", ok=False)
        self.decision("PASS", "--to-owner", "someone", ok=False)
        decision = self.decision()["business_review"]
        self.assertEqual(decision["decision"], "PASS")
        self.assertEqual(decision["owner"], "sa")
        self.replace("lịch trống", "lịch chưa có cuộc hẹn")
        self.assertIn("Business Review", self.route("DEV", ok=False))
        self.decision()
        self.route(None, owner="new-sa")
        self.assertIn("PENDING", self.cli("status", "--format", "text").stdout)
        self.route("DEV", ok=False)
        self.decision()
        self.route("DEV")
        self.route("SA", "--reason", "revisit the existing calendar")
        self.route("DEV", ok=False)
        self.decision()
        self.route("DEV")
        self.decision(ok=False)

    def test_return_and_block_never_let_dev_start(self):
        self.begin()
        self.fill("BA")
        self.route("SA", owner="sa")
        before = self.registry(), self.doc(self.work).read_bytes()
        self.decision("RETURN", ok=False)
        self.assertEqual(before, (self.registry(), self.doc(self.work).read_bytes()))
        self.decision("RETURN", "--to-owner", "ba", reason="Calendar owner missing")
        self.owner = "ba"
        self.assertEqual(self.registry()["tasks"]["t1"]["role"], "BA")
        self.replace("người thử", "người dùng thử")
        self.route("SA", owner="sa")
        self.fill("SA")
        self.decision("BLOCK", reason="Customer must confirm source")
        self.decision(ok=False)
        self.route("DEV", ok=False)
        self.task(self.work, status="in_progress")
        self.route("DEV", ok=False)
        self.decision()
        self.route("DEV")
        events = self.registry()["tasks"]["t1"]["events"]
        self.assertEqual([e["decision"] for e in events if e["event"] == "business-review"],
                         ["RETURN", "BLOCK", "PASS"])

    def test_business_links_and_qc_replay_are_required(self):
        self.begin()
        self.fill("BA", "SA")
        base = self.body()
        for key, value in [("BA.start", "AC-99 Unknown scenario"), ("BA.cycle", "AC-1"),
                           ("BA.start", "New input with no AC reference")]:
            self.replace(workflow.delivery_sections(base)[key], value)
            self.assertIn(key, self.route("SA", ok=False))
            self.set_body(self.work, base)
        self.route("SA")
        for key, value in [("SA.start", "AC-4 Unrelated check"), ("SA.cycle", "AC-2 Wrong criterion"),
                           ("SA.counterexample", "AC-3 PASS")]:
            self.replace(workflow.delivery_sections(base)[key], value)
            self.assertIn(key, self.decision(ok=False))
            self.set_body(self.work, base)
        self.decision()
        self.route("DEV")
        self.fill("DEV")
        self.route("QC")
        self.fill("QC")
        self.replace("AC-3 lost reply", "AC-4 lost reply")
        self.assertIn("QC.business", self.prepare(ok=False).stderr)
        self.replace("AC-4 lost reply", "AC-3 lost reply")
        review = Path(json.loads(self.prepare().stdout)["pr_description"]).read_text()
        self.assertIn("## Business Review", review)
        self.assertIn("Empty calendar", review)

    def test_scope_extension_invalidates_business_pass(self):
        self.begin()
        self.fill("BA", "SA")
        self.route("SA")
        self.decision()
        self.route("DEV")
        self.cli("extend", "--id", "t1", "--owner", self.owner, "--scope", "src/b.py", cwd=self.work)
        self.fill("DEV")
        self.assertIn("Business Review", self.route("QC", ok=False))
        self.route("SA", "--reason", "Review extended scope")
        self.decision()
        self.route("DEV")
        self.task(self.work, validation="fixture PASS")
        self.route("QC")

    def test_older_active_worksheet_keeps_original_handoffs(self):
        self.begin()
        self.fill("BA", "SA", "DEV")
        # A 2.1 reservation has no business_review key and was signed without these sections.
        previous = self.registry()
        previous["tasks"]["t1"].pop("business_review")
        registry = self.root / ".git/agent-workflow/registry.json"
        registry.write_text(json.dumps(previous))
        for field in workflow.BUSINESS_FIELDS:
            value = workflow.delivery_sections(self.body())[field]
            self.replace("### " + field + "\n\n" + value, "")
        self.route("SA")
        self.route("DEV")
        self.route("QC")
        self.fill("QC")
        self.prepare()
