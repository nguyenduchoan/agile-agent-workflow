"""Exercise the actual multilingual worksheets and role gates in disposable Git worktrees."""

import json
import sys
from pathlib import Path

from .support import FIRST_SA, SKILL, workflow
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

    def discover(self, ok=True, owner=None):
        result = self.cli("domain-discovery", "--id", "t1", "--owner", owner or self.owner,
                          cwd=self.work, ok=ok)
        return json.loads(result.stdout) if ok else result.stderr

    def fill_discovery(self):
        sections = workflow.delivery_sections(self.body())
        values = workflow.delivery_sections(example())
        for key in workflow.DISCOVERY:
            self.replace(sections[key], values[key])

    def fill(self, *roles):
        # Exercise the real worked example for all BA and SA fields shared by the milestones.
        sections = workflow.delivery_sections(self.body())
        if "BA" in roles and "BA.brief" in sections and "domain_discovery" in self.registry()["tasks"]["t1"]:
            self.fill_discovery()
            self.discover()
            sections = workflow.delivery_sections(self.body())
        values = workflow.delivery_sections(example())
        values.update({
            "BA.scenarios": "The desk verifies two clients, one slot and exactly one confirmation.",
            "SA.environment": "Reset the slot fixture and isolate both client sessions before each run.",
            "QC.acceptance": "Demo completed on fixture A, actual business approval pending the salon owner.",
            "BA.operations": "Desk reconciles missing appointments. Pause on the first duplicate.",
            "SA.resilience": "Disable new bookings, retain reads, verify the booking count after restore.",
            "QC.readiness": "Alert and recovery exercise on synthetic records showed identical counts.",
            "DEV.changes": "src/a.py covers AC-1 AC-2 AC-3 AC-4 using the slot fixture.\n[demo] AC-1 src/a.py | python3 src/a.py on local fixture | check the returned confirmation\n"
                           '[implemented] R1 AC-1 MATCH slotA {"rows": 1, "staff": 1}',
            "QC.business": "AC-3 lost reply replayed. Desk shows one row with the original code.",
            "QC.review": ('[observed] R1 AC-1 MATCH slotA {"rows": 1, "staff": 1}\n'
                          '[recheck] AC-1 | One row after single request | No empty ledger on success | Second clerk checked identifier | Failure left original staff unchanged\n'
                          '[experience] AC-1 | Final selection reviewed carefully | Read back the exact confirmation | Refusal left prior selection intact | Isolated fixture without real participants\n[evidence] MODEL One fixture checked with no browser'),
            "QC.results": "- AC-1 PASS created one row\n- AC-2 PASS conflict hid customer data\n"
                          "- AC-3 PASS same identifier\n- AC-4 PASS changed time rejected",
        })
        for key, old in sections.items():
            if key.partition(".")[0] in roles and key not in workflow.DISCOVERY:
                self.replace(old, values[key])
        if "DEV" in roles:
            self.write(self.work, "src/a.py", "A = 2\n")
            self.task(self.work, validation="fixture test PASS", architecture="unchanged: existing slot contract")
        if "QC" in roles:
            self.replace("- [ ] AC-", "- [x] AC-")
            self.task(self.work, status="review")
            record = self.registry()["tasks"]["t1"]
            if record.get("quality_version") in (29, 210, 211) and workflow.panel(record):
                args = ("verify", "--id", "t1", "--owner", self.owner, "--label", "paired controls")
                self.cli(*args, "--result", "PASS", cwd=self.work, ok=False)
                self.cli(*args, "--run", sys.executable, "-c", "print('OK')", cwd=self.work, ok=False)
                run = """for label, wrong in [('SA', 2), ('QC', 0)]:
    for rows, outcome in [(1, 'CLEAN'), (wrong, 'REJECT')]:
        assert (rows == 1) == (outcome == 'CLEAN')
        print('AAW_PROBE AC-1', label, 'rows-' + label, outcome)
        import json
        print('AAW_STATE AC-1', label, 'rows-' + label, outcome, json.dumps({'rows': rows, 'staff': 1}))
"""
                if record.get("quality_version") == 211:
                    self.cli(*args, "--run", sys.executable, "-c", run, cwd=self.work, ok=False)
                    run += "print('AAW_VISIT AC-1 OPEN request receipt')\n"
                if record.get("quality_version") in (210, 211):
                    self.cli(*args, "--run", sys.executable, "-c", run.replace("AAW_STATE ", "IGNORED "),
                             cwd=self.work, ok=False)
                gap = self.cli(*args, "--run", sys.executable, "-c", run + "print('AAW_GAP mismatch')",
                               cwd=self.work, ok=False)
                self.assertEqual(json.loads(gap.stdout)["result"], "FAIL")
                result = self.cli(*args, "--run", sys.executable, "-c", run, cwd=self.work)
                self.assertEqual(set(json.loads(result.stdout)["probes"]["pairs"]), {"SA", "QC"})
            else:
                self.attest(self.work)

    def route(self, role, *extra, owner=None, ok=True):
        recipient = owner or self.owner
        args = ["handoff", "--id", "t1", "--from-owner", self.owner, "--to-owner", recipient]
        if role:
            args.extend(("--to-role", role))
        if ok and role and role.upper() == "QC":
            self.attest(self.work)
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

    def test_discovery_is_a_separate_ba_checkpoint_before_proposal(self):
        self.begin()
        self.assertIn("DD=0", self.cli("status", "--format", "text").stdout)
        self.fill_discovery()
        self.discover(owner="other", ok=False)
        original = self.body()
        self.set_body(self.work, example())
        before = self.registry()
        self.assertIn("Domain Discovery", self.route("SA", ok=False))
        self.assertIn("as registered", self.discover(ok=False))
        self.assertEqual(before, self.registry())
        self.set_body(self.work, original)
        self.assertEqual(self.discover()["domain_discovery"], 1)
        self.assertEqual(self.discover()["domain_discovery"], 1)
        self.assertIn("BA.scope", self.route("SA", ok=False))
        self.set_body(self.work, example())
        self.route("SA")
        self.discover(ok=False)
        self.assertIn("DD=1", self.cli("status", "--all", "--format", "text").stdout)
        entry = json.loads(self.cli("status", "--all").stdout)["tasks"]["t1"]["domain_discovery"][0]
        self.assertEqual(entry["owner"], "agent-a")
        self.assertEqual(entry["snapshot"]["fields"]["BA.brief"], "Tôi muốn làm web đặt lịch cho salon.")
        self.assertNotIn("BA.scope", entry["snapshot"]["fields"])

    def test_discovery_rejects_empty_copied_hidden_or_premature_answers(self):
        self.begin()
        self.assertIn("BA.brief", self.discover(ok=False))
        self.fill_discovery()
        good = self.body()
        sections = workflow.delivery_sections(good)
        before = self.registry()
        for bad in ("", "TBD", "BA.optionB", "#### Tradeoffs and selection", "<!-- Hidden draft only -->",
                    "~~~\nInvisible analysis here\n~~~", " ".join(sections["BA.optionA"].upper().split()) + "!",
                    *workflow.DISCOVERY["BA.optionB"], workflow.DISCOVERY["BA.goals"][1]):
            with self.subTest(bad=bad):
                self.set_body(self.work, good.replace(sections["BA.optionB"], bad))
                self.assertIn("BA.optionB", self.discover(ok=False))
        self.set_body(self.work, good + "\n### BA.domain\n\nAnother model here.\n")
        self.assertIn("BA.domain", self.discover(ok=False))
        for key in ("BA.scope", "BA.criteria", "BA.experiment", "SA.design"):
            self.set_body(self.work, good.replace(sections[key], "The choice is already made."))
            self.assertIn("as registered", self.discover(ok=False))
        self.assertEqual(before, self.registry())

    def test_changed_discovery_requires_ba_and_fresh_review_but_preserves_history(self):
        self.begin()
        self.fill("BA", "SA")
        self.task(self.work, title="New request")
        self.assertIn("Domain Discovery", self.route("SA", ok=False))
        self.task(self.work, title="Fixture task")
        self.route("SA", owner="sa")
        self.decision()
        self.replace("Mai chọn", "Đào chọn")
        self.assertIn("Domain Discovery", self.route("DEV", ok=False))
        self.decision(ok=False)
        self.discover(ok=False)
        self.decision("RETURN", "--to-owner", "ba", reason="Revisit competing requests")
        self.owner = "ba"
        self.assertIn("Domain Discovery", self.route("SA", ok=False))
        self.assertEqual(self.discover()["domain_discovery"], 2)
        history = self.registry()["tasks"]["t1"]["domain_discovery"]
        self.assertIn("Mai chọn", history[0]["snapshot"]["fields"]["BA.example"])
        self.assertIn("Đào chọn", history[1]["snapshot"]["fields"]["BA.example"])
        self.route("SA", owner="sa")
        self.route("DEV", ok=False)
        self.decision()
        self.route("DEV")
        self.fill("DEV")
        self.route("QC")
        self.fill("QC")
        self.replace("Đào chọn", "An chọn")
        self.assertIn("Domain Discovery", self.prepare(ok=False).stderr)
        self.route("BA", "--reason", "Check competing requests again", owner="ba")
        self.assertEqual(self.registry()["tasks"]["t1"]["reviewed"], {})

    def test_sa_must_evaluate_discovery_and_deferred_needs(self):
        self.begin()
        self.fill("BA", "SA")
        self.route("SA")
        good = self.body()
        sections = workflow.delivery_sections(good)
        for key in workflow.DISCOVERY_REVIEW:
            for bad in ("", sections["BA.domain"], workflow.DISCOVERY_REVIEW[key][0]):
                self.set_body(self.work, good.replace(sections[key], bad))
                self.assertIn(key, self.decision(ok=False))
        self.set_body(self.work, good)
        self.decision()
        self.replace("Khóa theo mã ca", "Dùng mã ca")
        self.assertIn("Business Review", self.route("DEV", ok=False))

    def test_mvp_adoption_preserves_earlier_scope_but_requires_discovery(self):
        previous = workflow.delivery_body("MVP", "en")
        for key in {**workflow.DISCOVERY, **workflow.DISCOVERY_REVIEW}:
            previous = previous.replace("### " + key + "\n\n" + workflow.delivery_sections(previous)[key], "")
        previous = previous.replace(workflow.delivery_sections(previous)["BA.scope"], "Earlier proposal from backlog")
        self.write(self.root, "docs/agile/architecture/worksheet.md", previous)
        self.set_policy(task_template="docs/agile/architecture/worksheet.md")
        self.git("switch", "-c", "feature/t1")
        self.begin(command="adopt")
        self.assertIn("Earlier proposal from backlog", self.body())
        self.fill_discovery()
        self.discover()
        self.assertIn("Earlier proposal from backlog", self.body())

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
        self.assertIn("Domain Discovery", self.route("SA", ok=False))
        self.route("DEV", ok=False)
        self.route("QC", ok=False)
        self.assertEqual(before, (self.registry(), self.doc(self.work).read_bytes()))
        self.ready(self.work)
        self.prepare(ok=False)
        self.doc(self.work).write_bytes(before[1])
        self.task(self.work, status="in_progress")
        self.fill_discovery()
        self.discover()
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
        self.attest(self.work)
        self.prepare()

    def test_uat_rejects_missing_scenarios_untraced_criteria_and_false_passes(self):
        self.begin("uat")
        self.discover(ok=False)
        self.assertNotIn("BA.brief", self.body())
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
        self.discover(ok=False)
        self.assertNotIn("SA.discovery", self.body())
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

    def test_active_22_review_remains_valid_without_discovery(self):
        self.begin()
        self.fill("BA", "SA")
        previous = self.registry()
        entry = previous["tasks"]["t1"]
        entry.pop("challenge")
        entry.pop("domain_discovery")
        entry.pop("initial_proposal")
        for field in {**workflow.DISCOVERY, **workflow.DISCOVERY_REVIEW}:
            value = workflow.delivery_sections(self.body())[field]
            self.replace("### " + field + "\n\n" + value, "")
        metadata, body = workflow.parse_task(self.doc(self.work).read_text())
        proof = workflow.delivery_proof(metadata, body, "SA", business=True, discovery=False)
        entry.update(role="SA", reviewed={"BA": proof["BA"]},
                     business_review=dict(decision="PASS", digest=workflow.business_digest(metadata, proof),
                                          reason="Reviewed on 2.2", owner=self.owner, at=workflow.now()))
        self.task(self.work, role="SA")
        (self.root / ".git/agent-workflow/registry.json").write_text(json.dumps(previous))
        self.discover(ok=False)
        self.route("DEV")
        self.fill("DEV")
        self.route("QC")
        self.fill("QC")
        self.prepare()

    def test_older_active_worksheet_keeps_original_handoffs(self):
        self.begin()
        self.fill("BA", "SA", "DEV")
        # A 2.1 reservation has no business_review key and was signed without these sections.
        previous = self.registry()
        previous["tasks"]["t1"].pop("challenge")
        previous["tasks"]["t1"].pop("business_review")
        previous["tasks"]["t1"].pop("domain_discovery")
        previous["tasks"]["t1"].pop("initial_proposal")
        registry = self.root / ".git/agent-workflow/registry.json"
        registry.write_text(json.dumps(previous))
        for field in {**workflow.BUSINESS_FIELDS, **workflow.DISCOVERY, **workflow.DISCOVERY_REVIEW}:
            value = workflow.delivery_sections(self.body())[field]
            self.replace("### " + field + "\n\n" + value, "")
        self.route("SA")
        self.route("DEV")
        self.route("QC")
        self.fill("QC")
        self.prepare()

    def test_stale_dev_sources_and_ambiguous_qc_results_are_rejected(self):
        self.begin()
        self.fill("BA", "SA")
        self.route("SA", owner="sa")
        self.decision()
        self.route("DEV", owner="dev")
        self.fill("DEV")
        self.route("QC", owner="qc")
        self.fill("QC")
        self.replace("AC-3 PASS same identifier", "AC-3 PASS SKIP browser unavailable")
        self.prepare(ok=False)
        self.replace("AC-3 PASS SKIP browser unavailable", "AC-3 PASS same identifier")
        self.write(self.work, "src/a.py", "A = 999\n")
        self.prepare(ok=False)
        self.cli("verify", "--id", "t1", "--owner", "qc", "--result", "PASS", cwd=self.work, ok=False)
        self.write(self.work, "src/a.py", "A = 2\n")
        self.prepare()

    def test_weak_review_hidden_tags_and_rule_disagreement(self):
        self.begin()
        self.fill_discovery()
        good = self.body()
        self.replace("[inverse]", "<!-- [inverse] -->")
        self.assertIn("inverse", self.discover(ok=False))
        self.set_body(self.work, good)
        self.discover()
        complete = example() + "\n## DEV · MVP" + self.body().split("## DEV · MVP")[1].split("### SA.challenge")[0]
        self.set_body(self.work, complete)
        self.replace("[promise] R1", "[promise] R2")
        self.assertIn("BA.boundary", self.route("SA", ok=False))
        self.set_body(self.work, complete)
        self.route("SA")
        good = self.body()
        challenge = workflow.delivery_sections(good)["SA.challenge"]
        for bad in ("Tôi đồng ý với phương án của BA.", challenge.replace("MATCH", "CONFLICT"),
                    challenge.replace("[counter]", "[impact]"), challenge.replace("R1 AC-1", "R1 AC-4")):
            self.set_body(self.work, good.replace(challenge, bad))
            self.assertIn("SA.challenge", self.decision(ok=False))
        self.set_body(self.work, good)
        self.decision(reason="Đề xuất hợp lý.", ok=False)
        self.decision()
        self.route("DEV")
        self.fill("DEV")
        self.route("QC")
        self.fill("QC")
        self.replace("[observed] R1 AC-1 MATCH", "[observed] R1 AC-1 CONFLICT")
        self.assertIn("QC.review", self.prepare(ok=False).stderr)
        self.replace("CONFLICT", "MATCH")
        draft = json.loads(self.prepare().stdout)["knowledge_proposal"]
        self.assertEqual(draft["state"], "PENDING_REVIEW")
        self.assertEqual(draft["entries"]["R1"]["status"], "ASSUMED")
        self.assertIn("AC-1", draft["entries"]["R1"]["source"])
        self.assertFalse((self.work / "docs/agile/architecture/domain.json").exists())

    def audit(self, field):
        view = json.loads(self.cli("cross-check", "--id", "t1", "--owner", self.owner, cwd=self.work).stdout)
        text = view["fields"][field]
        self.replace(text, text + "\n[audit] " + view["token"] + " | Could confirm twice on retry"
                     " | Checked identical input against desk count | One row after both actions")

    def test_independent_plan_is_early_bound_and_must_be_replayed(self):
        receipts = []
        for role, owner in (("BA", "agent-a"), ("SA", "sa")):
            directory = self.base / role
            self.write(directory, "first.md", FIRST_SA if role == "SA" else "Independent read")
            self.cli("seal", "--directory", str(directory), "--role", role, "--owner", owner,
                     "--brief", workflow.delivery_sections(example())["BA.brief"])
            receipts += ["--" + role.lower() + "-note", directory / "receipt.json"]
        self.begin("MVP", *receipts, "--scope", "docs/agile/architecture")
        self.fill("BA")
        self.route("SA", owner="sa")
        cmd = ["qc-plan", "--id", "t1", "--owner", "sa"]
        exported = json.loads(self.cli(*cmd, "--export", cwd=self.work).stdout)
        self.assertEqual(set(exported), {"BA.brief", "BA.scope", "BA.rules", "BA.boundary", "BA.criteria"})
        plan = self.base / "cases.md"
        text = ("[positive] AC-1 One booking opens on screen\n[negative] AC-2 Two users race the same slot\n"
                "[oracle] Exactly one customer sees a receipt\n")
        plan.write_text(text.replace("AC-2", "AC-99"))
        cmd.extend(("--file", plan, "--author"))
        self.cli(*cmd, "qc", cwd=self.work, ok=False)
        plan.write_text(text)
        self.cli(*cmd, "sa", cwd=self.work, ok=False)
        self.write(self.work, "docs/agile/architecture/decision.md", "Design notes by SA")
        self.write(self.work, "src/a.py", "premature code")
        self.cli(*cmd, "qc", cwd=self.work, ok=False)
        self.git("restore", "src/a.py", cwd=self.work)
        comparison = ("[shared] Both discuss appointment availability now\n[ba] Prioritise confirmed appointment codes\n"
                      "[sa] Consider delay at the desk\n[gap] Opening changes were not priced\n"
                      "[change] Monitor missed calls before automating")
        tail = "\n## DEV · MVP" + self.body().split("## DEV · MVP")[1].split("### SA.challenge")[0]
        self.set_body(self.work, example() + tail + "\n### SA.comparison\n" + comparison + "\n")
        self.assertIn("qc-plan", self.decision(ok=False))
        result = json.loads(self.cli(*cmd, "qc", cwd=self.work).stdout)
        self.assertEqual(result["negative"], "AC-2")
        self.cli(*cmd, "qc", cwd=self.work, ok=False)
        self.replace(comparison, "Hai bên đã trao đổi và đi đến thống nhất.")
        self.assertIn("SA.comparison", self.decision(ok=False))
        self.replace("Hai bên đã trao đổi và đi đến thống nhất.", comparison)
        self.assertIn("audit", self.decision(ok=False))
        self.replace(comparison, comparison + "\n[origin] Confirm the right reservation")
        self.audit("SA.challenge")
        self.assertIn("qc-review", self.decision(ok=False))
        check = ["qc-review", "--id", "t1", "--owner", "sa", "--author", "qc",
                 "--first", self.base / "SA" / "first.md"]
        self.write(self.work, "src/a.py", "premature code after sealing")
        self.assertIn("first Dev handoff", self.cli(*check, "--export", cwd=self.work, ok=False).stderr)
        self.git("restore", "src/a.py", cwd=self.work)
        self.cli(*check, "--export", cwd=self.work, ok=True)
        self.cli(*check[:-1], self.base / "BA" / "first.md", "--export", cwd=self.work, ok=False)
        self.cli(*check[:6], "dev", *check[7:], "--export", cwd=self.work, ok=False)
        packet = json.loads(self.cli(*check, "--export", cwd=self.work).stdout)
        data = dict(token=packet["token"], cause="other", wrongState={"rows": 0, "staff": 1},
                    severity="CLEAR", verdict="PASS", ac="AC-1",
                    wrong="Always show a success confirmation", distinguish="Compare saved rows against issued codes",
                    finding="Second claimant receives no extra confirmation", responsible="SA",
                    resolution="Reject the competing request without disclosing details",
                    alternative="REJECTED", consistent=True)
        target = self.base / "opinion.json"
        for patch in (dict(token="prior"), dict(consistent=False), dict(severity="INVALID"),
                      dict(alternative="SURVIVES"), dict(ac="AC-99"), dict(cause="details"),
                      dict(wrongState={"staff": 1}), dict(wrongState={"rows": 1, "staff": 1}),
                      dict(wrongState={"rows": 2, "staff": 1})):
            target.write_text(json.dumps({**data, **patch}))
            self.cli(*check, "--file", target, cwd=self.work, ok=False)
        target.write_text(json.dumps(data))
        self.cli(*check, "--file", target, cwd=self.work)
        self.cli(*check, "--file", target, cwd=self.work, ok=False)
        self.decision()
        self.write(self.work, "src/a.py", "premature code after approval")
        self.assertIn("first Dev handoff", self.route("DEV", owner="dev", ok=False))
        self.git("restore", "src/a.py", cwd=self.work)
        self.route("DEV", owner="qc", ok=False)
        public_view = self.route("DEV", owner="dev")
        self.assertEqual(public_view["second_opinion"]["verdict"], "PASS")
        self.assertNotIn("evidence", public_view["second_opinion"])
        self.fill("DEV")
        self.assertNotIn("evidence", self.route("QC", owner="qc")["second_opinion"])
        self.fill("QC")
        self.assertIn("pretest", self.prepare(ok=False).stderr)
        self.replace("[observed]", "[pretest] AC-3 Only one confirmation appeared\n[observed]")
        self.prepare(ok=False)
        self.replace("[pretest] AC-3", "[pretest] AC-2")
        self.audit("QC.review")
        self.replace("created one row", "created two rows")
        self.assertIn("cross-check", self.prepare(ok=False).stderr)
        self.replace("created two rows", "created one row")
        self.prepare()
        stages = self.registry()["tasks"]["t1"]["stage_seals"]
        self.assertEqual(set(stages), {"BA", "SA", "QC"})
        self.assertEqual(stages["SA"]["fields"], packet["fields"])
        self.assertTrue(all(k.startswith("BA.") for k in stages["BA"]["fields"]))
        for stage in stages.values():
            self.assertEqual(workflow.digest(stage["fields"]), stage["sha256"])
        self.cli("lessons", cwd=self.work)

    def test_in_flight_24_mvp_has_no_retroactive_format_requirements(self):
        self.begin()
        legacy = self.registry()
        legacy["tasks"]["t1"].pop("quality_version")
        (self.root / ".git/agent-workflow/registry.json").write_text(json.dumps(legacy))
        self.fill_discovery()
        for tag in ("[coverage]", "[value]"):
            self.replace(tag, "Evidence")
        self.discover()
        values = workflow.delivery_sections(example())
        for key, old in workflow.delivery_sections(self.body()).items():
            if key in values and key not in workflow.DISCOVERY:
                self.replace(old, values[key].replace("[rule]", "Rule").replace("[claim]", "Claim"))
        self.route("SA")
        self.decision()
        self.route("DEV")
        self.fill("DEV")
        self.route("QC")
        self.fill("QC")
        self.replace("[observed]", "Observed")
        self.assertNotIn("knowledge_proposal", json.loads(self.prepare().stdout))

    def test_rule_proposal_cannot_approve_or_replace_confirmed_knowledge(self):
        sections = workflow.delivery_sections(example())
        record = {"id": "pilot", "business_review": {"digest": "reviewed"}}
        old = {"R1": {"statement": "Use the current book", "status": "CONFIRMED",
                      "source": "desk owner", "revisit": "opening hours change"}}
        before = workflow.digest(old)
        for tag in ("ASSUMED", "INFERRED", "UNKNOWN"):
            rule = sections["BA.rules"].replace("ASSUMED", tag)
            draft = workflow.knowledge_candidate(record, dict(sections, **{"BA.rules": rule}), old)
            self.assertEqual(draft["entries"]["R1"]["status"], tag)
            self.assertEqual(draft["action"], "REVIEW_EXISTING")
            self.assertEqual(draft["previous"], workflow.digest(old["R1"]))
            self.assertEqual(workflow.digest(old), before)
        sections["BA.rules"] = sections["BA.rules"].replace("ASSUMED", "CONFIRMED")
        with self.assertRaisesRegex(ValueError, "BA.rules"):
            workflow.knowledge_candidate(record, sections, old)
