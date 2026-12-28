# Business Review before Dev

For every new milestone task BA makes the business case, SA independently evaluates it after
design and records the decision. Dev implements the reviewed scope. QC tests the counterexample.
Keep four roles. This is an internal scope decision, never a substitute for a customer's consent.

## BA prepares a product proposal

Read [discovery](discovery.md). For a new MVP, record [Domain Discovery](domain-discovery.md)
before writing the proposal. The customer may name a product without specifying a use case.
Consider at least two plausible goals if the brief is ambiguous. Recommend one and explain what
evidence would reverse that choice. Draft your first response as a proposal, with unanswered
questions clearly separate. Never simulate customer confirmation. Describe the broader service,
then choose the smallest useful cycle. A thin slice may use manual work when a real person can
perform it. Identify who does that work, with what input and how it is checked.

1. **BA.start** — Start a new user with nothing prepared. Where does the first trusted input come
   from, who can provide it, and what happens if it is absent, incomplete or wrong? For an existing
   service, verify the actual upstream dependency and explain the empty state. Cite the AC that
   exercises entry. A supplied fixture alone cannot establish that someone can start.
2. **BA.cycle** — Trace one concrete case through action, lasting outcome, correction or recovery
   and subsequent use. Name the responsible people and the evidence each can see. For a one-off
   service describe the delivered result and how to detect a mistaken outcome. Cite covering ACs.
3. **BA.boundary** — Separate the usable product, the hypothesis under test, what is manual or
   deferred, who decides and what would stop deployment. Keep assumptions reversible. A mock may
   settle an interaction question. A prefilled demonstration alone cannot count as a usable MVP
   when the service depends on user-created state. If the request is only for exploration,
   deliver the analysis or proof and state what would still be necessary.

Write one testable outcome per line in BA.criteria. Include recovery and a discriminating
observation. Check whether two different business outcomes can produce the same apparent success.
Use only synthetic inputs for a trial. Scope product work to the user's actual authorization.

## SA performs the review independently

Read the original words first. For new MVP reservations, compare the discovery snapshot against
the request and chosen goal. In **SA.discovery** describe an assumption capable of changing scope
or architecture, how to test it and the consequences if wrong. In **SA.evolution** identify a
design decision that might prevent a deferred need, its cost and a trigger to change it. Return
the proposal to BA if the goal is unsupported or an essential rule is missing.

Read the criteria. Specify what you would observe if the proposed
solution were wrong. Then read the BA rationale, challenge its assumptions and inspect the
technical design. A field filled out by BA is a claim to test. Record your own reasoning in
the following sections, with concrete inputs and expected states.

| Section | Evidence required |
| --- | --- |
| SA.start | Walk through first use with no hidden setup. Cite at least one of the same ACs as BA.start. Check that operators have the needed information and authority. |
| SA.cycle | Reconstruct the full path, interrupt or correct it and verify the later benefit. Cite at least one AC from BA.cycle. Distinguish what works from what needs an operator or future decision. |
| SA.counterexample | Give a realistic wrong outcome that a weak check would accept. Identify its ACs, the two outcomes and a reliable observation that tells them apart. Check that this difference is covered by the proposed tests. |

If the actual business rule, required outcome or criteria must change, return the task. SA may
correct its own technical design and checks directly. Never change BA's accepted criteria on its
behalf. If no achievable subset exists, explain what prevents it. Do not force rework for its own
sake. A review can pass on the first attempt. Use the [milestone matrix](delivery.md) as well.

- **MVP** needs a credible way to start and complete one useful cycle now. State what the trial
  proves and how to learn whether people value it. Focus on one safe, achievable slice.
- **UAT** needs representative starting data, expected end states, exception scenarios, actual
  business actors and acceptance conditions. Identify the limits of substitutes.
- **PROD** needs evidence for live operation, permissions, recovery, owners and escalation.
  Verify that recovery preserves business decisions. Release authority remains separate.

## SA chooses the outcome

In the assigned worktree run exactly the applicable command below. Substitute real task and owner
IDs. Use a specific one-line reason without sensitive data. The system never chooses PASS by itself.

```sh
# PASS records the current decision. Then transfer to Dev as usual.
python3 "$helper" business-review --id slots --owner sa --decision PASS \
  --reason "Staff can open a slot, a client can book and replay returns one desk record."
python3 "$helper" handoff --id slots --from-owner sa --to-owner dev --to-role DEV

# RETURN records the reason and transfers to BA atomically. Do not hand off a second time.
python3 "$helper" business-review --id slots --owner sa --decision RETURN --to-owner ba \
  --reason "The slot source is missing. Specify who opens it and how the client recovers if none exists."

# BLOCK pauses this task when a material customer decision is indispensable.
python3 "$helper" business-review --id slots --owner sa --decision BLOCK \
  --reason "The operator must decide whether a confirmation is binding before we can promise it."
```

A RETURN can be issued before SA completes its design. Use the registry reason to revise BA's
answer, repeat BA → SA and perform a fresh review. BLOCK sets status to blocked. Resolve and document
the decision before restoring in_progress and reviewing again. If BA must change, return to BA.
During an autonomous trial, do not solicit invented input. Report a genuine block as the result.

The registry ties PASS to the milestone, title, reserved paths and reviewed BA and SA sections.
A changed decision, a different SA before handoff or an extension of reserved paths needs a fresh
review. After assignment to Dev or QC, return to the earliest affected role with a reason first.
A correction confined to Dev's implementation can retain the review. Keep business evidence in
visible worksheet text outside code fences. Extra files and architecture notes require manual
inspection. `status --all` shows previous decisions. The review draft includes the final one.

## Dev and QC

Dev implements the reviewed outcome and the failure behavior, then tests them. QC reproduces
SA's counterexample and records all its AC IDs, input and observed difference in `QC.business`.
Also seek an independent case in `QC.review`. Cover every criterion in `QC.results` and retest
after rework. Report limits honestly. A technical PASS cannot establish customer acceptance.

## Pivotal rule check for new MVPs

Follow the worksheet tags and [discovery evidence format](domain-discovery.md). During review, read
the rule, product boundary and proposed actor-visible behavior side by side. State the strongest
plausible objection, harm if ignored and a cheaper test with a decision threshold. Use MATCH only
when the same rule and AC lead to the promised behavior including its exclusions. An unresolved
CONFLICT or MISMATCH requires RETURN or BLOCK. For independent assignments, distinguish each author's
prior position and what evidence changed it. Follow [independent review](independent.md) for QC timing.

QC independently compares the words, controls and actual outcome after a restart or interruption
against both the promise and the excluded claim. Record the observation even if a unit test passed.
The helper detects broken references, explicit conflicts, missing evidence and stale reviews.
A reviewer must still catch plausible prose that contradicts the product.
