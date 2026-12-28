# From discovery to a verified increment

One product task covers one demonstrable outcome. One owner writes at a time. Roles represent
responsibilities. The helper validates records, it does not launch models, certify the truth of a
report, obtain customer sign-off or deploy software. If the host permits several agents, give each
the role below, the current task, the relevant evidence and authority limits. Use one writer and the
existing [coordination rules](multi-agent.md). Otherwise perform separate passes and disclose that.

## Coordinate distinct agents when requested

The coordinator keeps the customer conversation, backlog order and integration decision. When the
user requests separate agents and the host supports them, invoke one role at a time. Give QC a
fresh review context. If an agent can only read the project, have it return findings to the owner
for recording. Do not invent agents, answers or approvals. Adapt this assignment to the current role.

> You own the [role] pass for [task ID] at [milestone]. Read the project skill, your role below
> and the evidence at [document]. Work only in [worktree] as [owner] within [scope]. The customer
> wants [outcome]. Preserve [constraints]. Verify [highest-risk claim]. Report the evidence and
> either the next role, a specific return with reason, or a decision needed from the customer.
> Stop writing before the coordinator transfers ownership. Do not publish or deploy.

For discovery before registration, supply the original brief and context instead of Git details.
After each pass, check the actual evidence, resolve contradictions, confirm the writer has stopped,
then run the appropriate handoff. If the outcome changes, identify affected ACs, move unaffected
work forward when possible and return just the affected slice. Stop at the requested boundary.

## Choose the target for this iteration

Use the outcome the user requests, even if they start at UAT or PROD. Retain the useful evidence
from earlier iterations and check it against the current build. Do not require three separate projects,
or repeat every document at each milestone. When a later increment changes a rule, link the earlier
decision, identify affected ACs and rerun the affected tests.

| Target | BA must resolve | SA must design | Dev and QC must demonstrate |
| --- | --- | --- | --- |
| MVP · test value | One hypothesis, real actor, complete useful path, most damaging exception, learning signal, explicit exclusions | Smallest viable boundary, source of truth, invariant, safe shortcut and trigger to revisit it | Working vertical slice, failed path, reproducible demo and what remains unvalidated |
| UAT · test business fit | Role-by-state scenarios, data examples and expected side effects, exceptions, business owner, defect tolerance and exit condition | Representative environment, permissions, contracts, fixture reset, integrations, substitutes and discrepancies | Repeatable scenarios, observed vs expected outcomes, regression, defect severity, retest and real acceptance status |
| PROD · prepare to operate | Confirm scope and acceptance evidence, real-data impact, support and exception handling, escalation and stop authority | Capacity and measurable service goals, access and data lifecycle, compatibility, rollout, rollback, observability, recovery and owners | Production-like checks, migration or compatibility evidence, monitoring and recovery rehearsal, residual risks and go/no-go advice |

All milestones preserve applicable access, privacy, data integrity and project rules. A demo with
real customer data may need STRICT. MVP and UAT start at STANDARD or above. PROD always needs
[STRICT evidence](decisions.md). Record targets as proposals until their source is established.
A pending sign-off may be reported for **preparing** UAT. If acceptance or release is part of the
promised outcome, keep it open until the authorized person and evidence are recorded. QC cannot
approve on the customer's behalf. Permission to implement does not grant permission to deploy.

## Business Review is a separate decision before Dev

For all new milestone tasks follow [Business Review](business-review.md) alongside the role instructions.
Use the product boundary, start and cycle tests in both passes. SA owns the decision. A PASS permits
a Dev handoff. RETURN transfers to BA with a reason. BLOCK leaves a customer decision pending.
Do not skip a decision or treat it as customer acceptance. In a hands-off trial, the coordinator
only relays the recorded outcome and saves snapshots. Agents initiate their own decisions.

## Run one role at a time

**BA** — Follow [discovery](discovery.md). For analysis only, print a worksheet outside Git
and stop at the requested boundary. Once implementation is authorized, use [the lifecycle](lifecycle.md)
and add `--milestone MVP`, `UAT` or `PROD` to `start` or `adopt`. Reserve file paths with `--scope`.
For a new MVP, follow [Domain Discovery](domain-discovery.md). Fill BA.brief through BA.signals
only, then run `domain-discovery` before editing the proposal or criteria. Keep earlier answers
and project templates intact during discovery. After recording, justify the chosen outcome.
Review the BA output with the customer whenever a material product decision needs their input.

**SA** — For new MVP work compare the brief, discovery and choice independently. Write SA.discovery
and SA.evolution. Read the project architecture and follow a request through the actual entry point, domain
logic, persistence, dependencies and tests. Cite paths or label a greenfield assumption. Start with a
counterexample to the BA's most consequential promise. Look for a race, retry, privilege boundary,
partial failure or contradictory rule. If the correct business response is unclear, return it to BA
with options and impact. Otherwise explain where the design enforces the rule, what gets committed
together, data and error contracts, recovery and compatibility. Compare a credible simpler option
and its cost. Map every AC to a component and check. Order the work by risk and dependency. Name the
smallest experiment that could invalidate the design. Record any durable change in the architecture
overview. Confirm the agreed scope, known risk and the absence of material blockers before Dev.

New reservations require SA.challenge. Challenge the objective itself, a simpler test
of the same objective and what evidence would change the decision. For sealed benchmarks
also complete SA.comparison following [independent review](independent.md). Before SA PASS,
the coordinator privately exports the BA-only input and seals the QC plan. Keep its original
bytes outside the developer checkout. Do not send QC the design or implementation at this stage.

**DEV** — Check owner and scope. Pick a failing example from the agreed criteria, implement one
working path including its failure behavior and verify the affected contracts. Use `extend` before
writing additional paths. Send changed rules to BA and changed boundaries to SA. Map ACs to actual
file paths and tests, fill `architecture` and put commands and observed results in `validation`.
Run the checks. Do not tick tests you did not run or edit the customer's criteria to fit the code.

**QC** — Start from BA rules and the milestone, then inspect the diff. For an independent MVP,
verify the saved plan against the registered SHA-256, replay the cases, and include the negative
case's AC and actual observation under [pretest]. Compare the delivered interface to the pivotal
rule and boundary under [observed]. Reproduce in an appropriate
environment with known data. Compare expected state, actual state and side effects for each AC.
Independently try a nearby case missed by Dev and recheck unaffected behavior. For each defect,
record steps, expected/actual, severity, impact and retest. Route to Dev for an implementation defect,
SA for a design flaw, BA for ambiguous intent. When the evidence holds, tick only verified criteria,
record the milestone-specific outcome and remaining uncertainty, then set `status` to `"review"`.
Run [verify](adaptive.md) as QC against the same sources as Dev before preparation.
Run `check` and `prepare-close`. Preserve durable decisions in the project's accepted location. The
open record is removed at preparation, and its body is included in the local review draft.

**Review** — Demo the working path and the failure to the customer. Compare the observed outcome
with the learning signal or exit criteria. Carry feedback and deferred items into the ordered backlog
with an owner and next decision. For the next slice use a new ID and the same milestone if necessary.
Take one process improvement from a missed rule or escaped defect into the next iteration.

## Commands and evidence format

The CLI accepts lowercase arguments. In generated Markdown keep the exact `### ROLE.field` headings.
Replace the prompt in each section with evidence. Use paragraphs, lists or tables. For the two
structured sections use one line per AC, without wrapped lines or code fences. The code below shows
the **shape** of an example, not executed tests.

```markdown
### BA.criteria
- [x] AC-1 A free 10:00 slot becomes confirmed for one client.
- [x] AC-2 A second client cannot confirm that slot and may choose another.

### SA.checks
AC-1 and AC-2 use the same write constraint. Test two simultaneous requests.

### DEV.changes
AC-1 and AC-2 are covered by tests/test_slots.py against the reservation store.

### QC.results
- AC-1 PASS test_free_slot returned one reservation at 10:00.
- AC-2 PASS test_race returned a conflict to the second client and left one row.
```

Start with unchecked criteria. Add as many distinct positive numeric IDs as needed. Include each ID
in `SA.checks`, `DEV.changes` and exactly once in `QC.results`. Require named passing checks in
`validation` before QC and closure. Record a literal `BLOCKER` in visible text for a pending material
decision. SA can review it but cannot pass it to Dev. Use `status: "blocked"` to pause all forward
handoffs. Resume with `"in_progress"` when the issue is resolved.

```sh
# Outside Git, print a worksheet. No project files are created.
python3 "$helper" brief --milestone mvp --lang vi

# In the assigned worktree for a new MVP, record discovery BEFORE writing the proposal.
python3 "$helper" domain-discovery --id slots --owner ba

# After the BA proposal, run each transition only after that role's work.
python3 "$helper" handoff --id slots --from-owner ba --to-owner sa --to-role SA
python3 "$helper" business-review --id slots --owner sa --decision PASS \
  --reason "The operator can reopen and verify one appointment after a retry."
python3 "$helper" handoff --id slots --from-owner sa --to-owner dev --to-role DEV
# After testing final sources and filling validation
python3 "$helper" verify --id slots --owner dev --result PASS
python3 "$helper" handoff --id slots --from-owner dev --to-owner qc --to-role QC
# Example of a return instead of preparing closure
python3 "$helper" handoff --id slots --from-owner qc --to-owner dev --to-role DEV \
  --reason "AC-2 allowed two reservations after a retry"
```

Run `check --id slots --owner OWNER` as the incoming owner. Replace the example IDs and owners.
The same owner may perform successive roles. Omitting `--to-role` only transfers ownership.
Forward transitions check all sections through the departing role. Prior reviewed text is pinned
except for ticking criteria. To revise it, return to that role with a non-sensitive `--reason`.
This resets `validation` and the affected handoffs. Read the reason via `status --all`, keep prior
notes for diagnosis, uncheck all BA criteria, replace stale results and re-run the checks before
advancing. Use the same task and worktree throughout. Keep private data out of review material.
