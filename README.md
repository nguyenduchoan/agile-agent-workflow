# Agile Agent Workflow

![Agile Agent Workflow by nguyenduchoan. One task. One worktree. Verified changes.](brand/social-preview.png)

[Tiếng Việt](README.vi.md) · [Agent instructions](plugins/agile-agent-workflow/skills/agile-agent-workflow/SKILL.md) · [MIT license](LICENSE)

**Public preview 2.11.0** · [Give feedback](https://github.com/nguyenduchoan/agile-agent-workflow/issues)

Use `$agile-agent-workflow` in Codex or `/agile-agent-workflow` as a project skill in Claude Code.
Reserve files, assign Git worktrees and verify changes with one or more coding agents.
The tools also work from the command line with Git and the Python standard library.
No hosted coordination service or global configuration is required.

[Install](#install-in-a-project) · [Upgrade](#upgrading-an-existing-project) · [After pulling](#after-pulling-a-project) · [First task](#first-task) · [Plugin preview](brand/README.md)

## New in 2.11

[Continuity checks](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/continuity-211.md)
tie an important distinction to a concrete interaction. Independent QC checks the actual
destination and, where promised, the reverse control and reopened state. Existing tasks
and maintenance routes keep their original rules.

## New in 2.10

[Product review](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/product-210.md) traces one distinctive user task through a sketch,
an alternative, a runnable demo and a fresh check. New browser MVPs need browser
evidence before close. Probe states are checked against both sealed reviews.
Measure omissions separately from test detection. Existing tasks and LIGHT keep their rules.

## New in 2.9

Compare alternatives after sealing independent readings. Define ordered and unordered facts,
limit failures and check paired controls on the delivered revision. LIGHT keeps its short path.

[2.9](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/evidence-29.md)

## New in 2.8

BA identifies collateral effects, failure states and who can resume interrupted work. SA and QC
challenge the design with explicit incorrect results. QC checks both after delivery. The local
`lessons` command lists return counts and generic checks. Small fixes keep their existing route.

[Interaction checks](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/interaction-28.md)
· [Four-stage blind comparison with 2.7 in Vietnamese](benchmarks/v28/REPORT.vi.md)

## New in 2.7

For independent MVPs, seal free BA and SA interpretations before guided analysis. QC first
plans from BA evidence alone and then challenges the design before Dev starts. Read the
[review procedure](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/review-27.md)
and the [blind comparison against 2.6 in Vietnamese](benchmarks/v27/REPORT.vi.md).
Small local fixes still use one developer in LIGHT. Use `--assessment` to record consequences
that a short title can obscure.

## New in 2.6

Trace one pivotal case from discovery through acceptance, design, implementation and observed state.
Identify what must survive and which outcomes are forbidden. Independent SA and QC reviewers
run `cross-check` and explain discrepancies before signing. Edits invalidate the relevant review.
See the [role instructions](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/decisions-26.md)
and [blind comparison with 2.5 in Vietnamese](benchmarks/v26/REPORT.vi.md).

## Routing and verification since 2.5

Consider the consequence before choosing LIGHT. Use `--impact unknown` when unsure or declare
`money`, `privacy`, `access`, `integrity` or `irreversible` for high-impact work. Escalate with
`extend` even if paths stay the same. A bounded regression still takes one Dev.

For new MVPs, compare break-even costs, challenge the goal and trace a pivotal rule to a visible
promise. For independent assignments [seal the QC plan](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/independent.md)
before SA approval. Verify that promise and the planned counterexample against the delivered
behavior. Review the local `knowledge_proposal` before promoting any shared domain rule.

[Trial evidence and comparison with 2.4 in Vietnamese](benchmarks/v25/REPORT.vi.md)

## Adaptive delivery

Run `route --title TEXT --scope PATH` before assigning roles. For a narrow known defect
use `start --kind fix` without a milestone, even on an MVP project. Dev reproduces the issue,
fixes it and tests a neighboring case. An accompanying test file does not by itself require QC.
Use `knowledge` and `--intent delta --rule ID` when only one existing rule is affected.
Sensitive paths and consequences independently raise the risk floor. See the
[routing guide](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/adaptive.md).

All managed tasks, including open assignments being upgraded, now require `verify` on current
sources. Use a named required suite with `--label NAME --run COMMAND ...`, or record named
actual results then attest them with `--result PASS`. Repeat on code changes. A prior pass
cannot cover a different source tree. Use `reopen --id ID --owner OWNER` after preparation if
further changes are needed. Approval and product value are reported separately.

[Independent BA/SA first reads](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/independent.md)
are optional for ambiguous products. [Run the benchmarks](benchmarks/README.md).

## Domain Discovery before choosing MVP scope

On new MVP tasks, BA records the customer's own words, explores competing goals, maps the service
and tests a rule with two similar cases. Compare possible MVPs before choosing one. Reserve write
paths with `--scope`. Run `domain-discovery` before editing the product proposal or criteria.
See the [two BA passes](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/domain-discovery.md).

Use `status --all` to inspect local snapshots. If the brief, title or discovery changes, BA records
a revision and reconsiders the proposal. SA independently tests a pivotal assumption and checks
whether today's design obstructs deferred needs. The CLI checks sequence and worksheet evidence.
People and agents judge the reasoning. Domain Discovery applies only to new MVP reservations.
Use fresh verification for every open assignment after upgrading.

See the [four-agent MVP trial](examples/gia-pha/README.md) for the original discovery,
scope decision, working application and QC evidence. Trial files stay outside the installed plugin.

## Business Review before Dev

For new milestone tasks BA describes first use, a complete business cycle and what is deferred.
SA tests those claims against a plausible false positive. Record a reasoned decision with
`business-review`. PASS is required for Dev. RETURN transfers back to BA with `--to-owner`.
BLOCK pauses the task. QC must replay the counterexample. See the
[decision guide](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/business-review.md).
The gate checks structure, traceability and reviewed content. Agents judge business value.
The four roles remain BA, SA, Dev and QC. Existing 2.1 reservations and tasks without milestones
do not gain a Business Review gate. Install the complete new package on all worktrees together.

## From a vague brief to a testable increment

> $agile-agent-workflow A salon wants online booking. Start as BA, replay the customer journey,
> identify the decisions that could change scope and sketch the key interaction if helpful.
> Have SA challenge the MVP design. Stop before implementation.

Read the [discovery guide](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/discovery.md),
[role handoffs](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/delivery.md),
[worked Vietnamese example](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/example.vi.md)
and [interactive local mock](examples/salon.html). Two clients competing for a slot and one client
retrying a lost response need different outcomes.

| Milestone | What BA and SA resolve | What Dev and QC demonstrate |
| --- | --- | --- |
| MVP | A value hypothesis, end-to-end slice, critical exception, safe design limits | A working demo, failure recovery and learning signal |
| UAT | Roles, scenarios, sample data, integration fidelity and exit criteria | Scenario outcomes, defects, retests and real business approval status |
| PROD | Real-data impact, capacity, access, support, monitoring and stop conditions | Release checks, alerts, recovery rehearsal and residual risk |

Choose one milestone per increment. Teams can start at UAT or PROD. If unclear, propose MVP for
discovery. MVP and UAT require at least STANDARD verification. PROD requires STRICT. Omit
`--milestone` for the existing maintenance flow. Preview a worksheet from this distribution without
creating a Git task. Use `--lang vi` for Vietnamese.

```sh
python3 plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py brief --milestone mvp --lang en
```

Once installed and committed on the base, work from the target project. This local-only example
uses branch `main`. Substitute real paths. Run each handoff **after** finishing the corresponding
role's work in the returned task document.

```sh
helper=.agents/skills/agile-agent-workflow/scripts/workflow.py
python3 "$helper" sync --no-fetch
python3 "$helper" status --format text
python3 "$helper" start --id slots --owner ba --milestone mvp --title "Book a time slot" \
  --base main --target main --scope src/slots.py --scope tests/test_slots.py
cd .local/worktrees/slots
python3 "$helper" check --id slots --owner ba
```

1. BA completes only `BA.brief` through `BA.signals`, then runs
   `python3 "$helper" domain-discovery --id slots --owner ba` for a new MVP.
   Next, record the problem, scope, rules, open decisions and testable success and failure criteria.
   Flag material unknowns with `BLOCKER`. Run `python3 "$helper" handoff --id slots --from-owner ba --to-owner sa --to-role SA`.
2. SA challenges assumptions, traces the actual code, compares designs and maps each AC to a check.
   Complete `SA.challenge` and, for sealed reads, `SA.comparison`.
   For an independent MVP the coordinator must also export BA-only inputs and seal the QC plan with `qc-plan` before PASS.
   If the checks support it, run `python3 "$helper" business-review --id slots --owner sa --decision PASS --reason "The desk verifies one booking after a retry."`.
   Then run `python3 "$helper" handoff --id slots --from-owner sa --to-owner dev --to-role DEV`.
3. Dev implements, maps ACs to files and tests, records `architecture` and a named `PASS` in `validation`.
   Run `python3 "$helper" verify --id slots --owner dev --result PASS` then `python3 "$helper" handoff --id slots --from-owner dev --to-owner qc --to-role QC`.
4. QC tests each AC and an independent counterexample. Return a defect with
   `python3 "$helper" handoff --id slots --from-owner qc --to-owner dev --to-role DEV --reason "AC-2 allowed duplicate bookings"`.
   On success, tick the criteria, fill `QC.results`, mark `status` as `"review"`, then run
   `python3 "$helper" verify --id slots --owner qc --result PASS`, `python3 "$helper" check --id slots --owner qc` and `python3 "$helper" prepare-close --id slots --owner qc`.

Run `check` as each incoming owner. To change reviewed evidence, return to that role, uncheck the ACs,
retest and update the record. One agent may use the same owner for successive roles. Hosts that
support multiple agents can assign the roles separately. The CLI manages records and structural
checks. It does not launch agents, confer business acceptance or authorize deployment.

## Install in a project

Use Python 3.10+ and Git supporting `git worktree list --porcelain -z` on Linux or macOS.
If the project already contains the skill and policy, [check that installation](#after-pulling-a-project).
For a new installation, start in the target project. If using a source ZIP, extract it as
`../agile-agent-workflow` and skip the clone. Otherwise clone the distribution beside the project once.

```sh
git clone https://github.com/nguyenduchoan/agile-agent-workflow.git ../agile-agent-workflow
```

Review the source revision and use that checkout for all three commands. Run them from your project.

```sh
../agile-agent-workflow/install-agile.sh --repo . --guides --dry-run
../agile-agent-workflow/install-agile.sh --repo . --guides
../agile-agent-workflow/install-agile.sh --repo . --guides --check
```

The first command previews changes. The second installs. The third compares installed files against
the distribution, checks the project policy and exits with a nonzero status if setup is incomplete.
It leaves customized guidance, architecture and policy intact. Keep the same options across all three steps.
The launcher runs `python3 plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/init.py` from the distribution with the supplied arguments.

The installer copies only the Agile manifest into `.agents/skills/agile-agent-workflow/`.
Use `--claude` to also install under `.claude/skills/`. An existing `.codex/workflow-policy.json`
keeps the legacy layout. The installer creates a policy and architecture overview when absent and
appends missing ignore entries for working data. Project instructions and user settings remain intact.
The installer refuses conflicting files before writing. Review any existing package differences manually.

| Setting for new projects | Default | Example |
| --- | --- | --- |
| Project guidance | Keep existing files | `--guides` creates missing `AGENTS.md` and, with `--claude`, `CLAUDE.md` |
| Record and message language | English | `--lang vi` |
| Allowed branch prefixes | `feature,fix,hotfix,chore,spike` | `--kinds topic,hotfix` |
| Markdown policy | Warn about unexpected paths or content | `--markdown enforce` |
| Squash matching | Off | Set `integration.detect_squash` in the [policy](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/policy.md) after review |

Inspect `git status --short` in the project. Describe the real system in the overview and commit
the reviewed setup to the intended base before starting a task. The installer never stages, commits
or pushes. It does not install Git hooks or change discovery settings outside the selected checkout.

If a guide already exists, `--guides` preserves it. Review the link printed by the installer.
When appropriate, include a line like the following in your existing project instructions.

> For multi-step Git changes, use `$agile-agent-workflow` and read `.agents/skills/agile-agent-workflow/SKILL.md`.

## After pulling a project

Once the setup is tracked, a fresh clone of your project includes the skill. From that project,
review the installed code, then check it locally. No distribution checkout is needed.
For legacy projects with `.codex/workflow-policy.json`, substitute `.codex` for `.agents`.

```sh
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py check
```

Ask an agent to use `$agile-agent-workflow`. If it does not discover skills automatically,
point it to the project's `SKILL.md` at the path above. Each clone has its own local reservations.

## One task, proportional verification

Start with a goal, the constraints that must survive and the evidence that will convince a reviewer.
Let the agent investigate, choose an implementation and test its assumptions. One example is a public format change.

> Read both versions of the public event format. Existing producers must keep working.
> Show me a test for each version and for a malformed event. Prepare a review, without merging.

This change deserves `STRICT` even if it touches a single file with an ordinary name.
A small, reversible correction can use `LIGHT` and a focused regression check. Most changes use
`STANDARD`. The same skill works across models. It has no provider-specific settings or mandatory
delegation. See [risk and architecture](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/decisions.md).

## First task

Run these commands in the target project. Substitute real files and a real branch.
Local-only projects can use `main` for both branch arguments and `sync --no-fetch`.

```sh
helper=.agents/skills/agile-agent-workflow/scripts/workflow.py
python3 "$helper" sync
python3 "$helper" status --format text
python3 "$helper" start --id api-timeout --owner dev-a --title "Limit request time" \
  --base origin/main --target origin/main --mode standard --scope src/client.py --scope tests/test_client.py
```

Work in the returned `path`. Fill in the returned `document`, run project checks and record the
results. Use `check --id api-timeout --owner dev-a` to verify the assignment. When acceptance criteria
are met, set the record to `review`. After successful checks, run `verify --id api-timeout --owner dev-a --result PASS`. `prepare-close` checks evidence, removes the open record and
produces a proposed review description. Review and commit the changes, including any tracked record
deletion. After a web merge run `sync` to check integration. For the full sequence see the
[skill](plugins/agile-agent-workflow/skills/agile-agent-workflow/SKILL.md).

If the same change needs an additional file, reserve it before editing. For example, run
`python3 "$helper" extend --id api-timeout --owner dev-a --scope docs/agile/architecture/overview.md`
in the assigned worktree. This keeps the branch and existing notes, rechecks conflicts and risk, and
returns a task under review to active work. Update the evidence before requesting review again.

- [Parallel changes and handoffs](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/multi-agent.md) cover
  target aliases, mutual file sharing with `--shared-path` and testing a trial merge.
- [Integration](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/integration.md) covers forks, local merges,
  squash verification and CI.
- [Recovery](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/troubleshooting.md) explains missing worktrees,
  `release-stale` and safe cancellation.

## Upgrading an existing project

Version 2 uses `agile-agent-workflow` for both the skill and plugin. Existing
`agile-software-delivery` installations keep working with their original commands and files.
The new installer stops when it finds the old skill under `.agents`, `.codex` or `.claude`.

1. Finish or hand off ongoing work using the old helper. Agree on one version across worktrees.
2. On a separate upgrade branch, preserve local edits and compare the old and new manifests.
   Move the old skill copies out of the discovery directories after saving them for rollback.
   Keep the project policy, architecture, task records and local reservations in place.
3. Update explicit skill references in the policy, project guides and automation. Preview the
   [installation](#install-in-a-project) using your existing settings. Review the diff, then run `--check`.
4. Test a fresh clone before adopting the change. Revert the upgrade commit to restore the
   previous skill and references if needed. Avoid mixing versions in a shared checkout.

For a previous preview with the same ID, compare its tracked skill files to this checkout's
[manifest](plugins/agile-agent-workflow/skills/agile-agent-workflow/skill-manifest.txt) on an upgrade branch.
Review differences even when the version strings match. Keep project customizations and run `--check`
against the intended revision. The installer refuses to overwrite differing files.

## Contributing and feedback

Try the workflow in a disposable project. [Report issues or suggest improvements](https://github.com/nguyenduchoan/agile-agent-workflow/issues)
with reproduction steps and the Git and Python versions you used. Follow [security guidance](SECURITY.md)
for sensitive reports. See [contributing](CONTRIBUTING.md) for local tests and [the changelog](CHANGELOG.md)
for compatibility notes. This preview is available from GitHub for evaluation before marketplace submission.
