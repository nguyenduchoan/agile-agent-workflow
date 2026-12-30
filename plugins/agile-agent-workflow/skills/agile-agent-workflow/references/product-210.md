# Product review for new MVPs · 2.10

Use after free readings, on MVP records with `quality_version` 210 or 211. For 211 add [continuity checks](continuity-211.md). Keep the 2.9
evidence rules. This adds no stage to LIGHT, DELTA, UAT, PROD or older tasks.
Write in the customer's language. Replace repeated prose in the existing fields.
Keep each tagged line outside comments and code fences. Use distinct, concrete
clauses of at least three different words each after the first pipe.

## Before choosing scope

BA, infer what a first-time beneficiary expects to accomplish from the product
category. Keep separate the operator's task, the reader's or recipient's task,
and any uncertain expectations. How could a generic record editor satisfy all
your tests but still disappoint the person who asked? Consider two plausible
answers before choosing. An expectation inferred this way is not authorization.
For BA.signals keep [switch]. Hold the baseline, inputs and stakes constant.
Name one variable and the two possible values in its first and third parts.
Include an irrelevant variation that must not change the decision. For frequency
claims compare genuinely different levels of demand, not repeated measurements.
Prefer an explicit unknown and a way to settle it over made-up estimates.

## At proposal and design

After domain-discovery, BA.mock must contain a short usable sketch of the
primary interaction (entry, context visible together, action, outcome).
This can be a text walkthrough for nonvisual products. Reference a real BA.criteria
line that tests this benefit, even if it is different from the data contract.

    [experience] AC-n WEB | who needs what outcome | distinctive capability and observable test | what a plausible shortcut would hide

Use WEB for a browser deliverable, UI for another interactive interface or OTHER
for other products. A different interface needs explicit reasoning against the
original request. Test whether a newcomer can complete the job without memorizing
disappearing context. Separate postponing scale from omitting a minimal capability.

SA, start with the original goal and find the strongest missing capability, even
if BA never mentioned it. Compare a minimal alternative under the same constraints.
Walk through a rough view or transcript before authorizing implementation. Check
ambiguity, legibility, hierarchy, orientation, small displays where relevant,
and whether the goal remains attainable. Return a material gap to BA. For an
exclusion give the cost, fallback and trigger to revisit. In SA.design use

    [walkthrough] AC-n | first view and resulting view | cheaper alternative or missing need | observation that changes the design

Reuse the experience AC throughout. Also test the actual decision variable of
[decision] against a no-change control. If a wrong answer can still pass, revise
the AC, not just the reasoning. The independent QC author should first note a
possible omitted need from the original brief and seal it in the BA-only plan.
Record the assessment in finding and resolution at qc-review.

## Build, inspect, replay

Dev, provide a nonempty, versionable local entry file, use synthetic inputs and
document how to try the primary task. DEV.changes requires

    [demo] AC-n path/to/entry | exact way to run | expected visible outcome

The path is relative to the worktree and within scope. Use a script or README
with actual instructions for a service. Never auto-execute a command from text.
Check what is promised by each visible control. Include one input unique to an
alternate path and one nonmatch. Consider equivalent inputs from different sources.
Follow visible links in both directions when available. Assert the destination itself
and its context, including after reopening when promised. Matching labels, correct
storage and a fresh search cannot verify the action taken by a control.

QC, compare the final intent (including changing one's mind), preview, exact meaning
of the response, persisted result and affected bystanders. Test an interruption
followed by a retry in the same context and a fresh read. Separate concurrent
writes outside scope. Use a different mechanism from Dev. Record in QC.review

    [experience] AC-n | final intent and preview | exact confirmation and read-back | interruption and recovery | independent observation and limits

For WEB, exercise the shipped interface in a real browser, first use through
the outcome, and reload if persistence is promised. Compare narrow and wide views.
Include [evidence] BROWSER and `--outcome 'browser=PASS concrete evidence'`.
If tools are unavailable, report unverified and leave close pending. Do not
claim usability, value or approval without their separate human evidence.
For UI and OTHER use a relevant runtime. Never infer presentation quality from
storage assertions. Share the demo with the requester, keeping evaluation keys private.

For independent QC retain the paired AAW_PROBE messages. Also emit the actual
observed state as compact JSON for SA and QC for each outcome, after assertions.

    AAW_STATE AC-n SA test-id CLEAN {…}
    AAW_STATE AC-n SA test-id REJECT {…}

Use the pivotal contract AC and the exact matching probe ID. Repeat with QC.
CLEAN must match the full after map. REJECT must match that reviewer's sealed
wrong state. EXTRA is still required when probes coincide, with AAW_PROBE only.
Only use synthetic, nonsecret observations. The helper compares state and retains
digests. Matching output cannot establish execution. Inspect and rerun the
reviewed checks in an isolated copy with fixed source, inputs and runner digests.

## Evaluate separately

Before disclosure freeze a domain-specific user task outside the product packet.
Have an independent reviewer try to disprove the product claim, separately from
the AC checks. Report missing needs, visible usability issues, and uncertainty
even if the worksheet passes. Do not reward a mandatory number of findings.
For experiments score blind ballots separately from unseen faults. Report Dev
and QC individually, overlap, exclusive catches, escapes, clean failures and
inconclusive runs. Hold out critical cases before testing. Never improve the
original score by pooling later diagnostic tests.
