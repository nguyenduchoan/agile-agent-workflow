# BA discovery for an incomplete brief

Work from the user's words, trusted context and observable behavior. A customer who says
“we need online booking” has named an interaction. They may care about missed calls, conflicting
schedules or idle capacity. Each leads to a different first release. Find out which matters.

For MVP, complete [Domain Discovery](domain-discovery.md) before recommending a slice.
Use the service map and uncertainty probes below during discovery. Save the initial comparison,
then draft the customer response. Keep open questions separate from customer statements.

## First proposal to the customer

Use business language. Present these points in a short conversation before showing a backlog.

1. Replay the outcome in one sentence. Name the user, their current obstacle, the consequence
   and the visible improvement. Label inferences. Quote only the useful, non-sensitive facts.
2. Walk through one concrete transaction from the customer's side **and** from the operator's side.
   Include the moment success becomes binding, a likely failure and how someone can recover.
3. Recommend one useful slice. Explain what it proves, one credible alternative, its trade-off
   and what should wait. Point out a domain-specific issue that the brief left implicit.
4. Ask the smallest useful batch of questions, usually one to three. For each, offer a plausible
   answer, a different option and how the decision changes cost, behavior or risk. Use the
   [worked Vietnamese example](example.vi.md) for the level of detail.

First check whether the project, prior decisions, observed data or tests already answer a question.
Do not ask the customer to choose a database, list all screens or invent edge cases. If facts conflict,
show the conflict and ask the person who owns that decision. Do not force questions when the evidence
is sufficient. Keep exploring independent paths while waiting. Recap each answer and its impact once.

## Map the whole service before cutting a slice

Use these probes to discover gaps. Write only findings relevant to this product. Avoid filling pages
with generic features, invented stakeholder quotes, made-up volume or arbitrary service targets.

| Probe | What a useful answer exposes |
| --- | --- |
| Why now? | A real event, current workaround, delay or error, who absorbs it, what to measure and where. Identify missing baseline data. |
| Who participates? | Initiator, beneficiary, operator, approver, support and external systems. Which actions are forbidden, delegated or audited? |
| What has a lifecycle? | Entities, identifiers, states and the event that changes each. Include who can reverse a change, time limits and terminal states. |
| Where can the happy path lie? | Late or double submission, simultaneous edits, stale availability, lost reply, partial integration, time boundary, cancellation or reopening. Pick the ones that can actually occur. |
| What is the source of truth? | Owner, required inputs, validation, access, retention and reconciliation. Follow a record across system boundaries. |
| What changes the design? | Existing systems, connectivity, peak volume, cost, data sensitivity, accessibility, device and support constraints. Confirm material limits or plan a measurement. |

For the hardest rule, write one example where it applies and a near-identical case where it must
**not** apply. For a stateful action use a small decision table.

| Before and precondition | Actor and action | Result and side effect | Rejection and recovery |
| --- | --- | --- | --- |
| One free slot, two clients viewing it | Client submits | One confirmed reservation consumes the slot | Later request sees a conflict and keeps its entered details |

A distinct request for that slot and a retry of the winning request may look identical to the user.
Find out whether the outcome should differ. If a rule cannot be illustrated, it needs refinement.

## Make uncertainty actionable

Keep facts with sources, assumptions with a way to verify them, and recommendations explicitly separate
in `BA.decisions`. Record the decision owner, options, recommendation, impact and trigger for revisiting.
Use the literal marker `BLOCKER` for an unresolved decision that affects authorization, irreversible
effects, sensitive information, cost, public commitments or the definition of success. SA may help
evaluate options. Do not pass it to Dev. If it affects only a later slice, move that slice to the
backlog with its dependency. For a reversible detail, state a working assumption and continue.
Remove the marker only after recording the resolution or narrowing scope. Silence is never sign-off.

## Decide whether to sketch

Sketch when layout, sequence, ownership of an action or feedback after an error could change the
decision. Ask what a customer must be able to tell from the sketch. Use one annotated wireframe
or a tiny local HTML mock with synthetic data, one primary action and the consequential alternate
state. Show what stays editable, what was saved and what happens next. Include the affected AC IDs
and a question to answer. Reuse available components if cheaper. Skip branding, polished visual
design, real services and deployment. Stop when the decision is clear. For a backend-only rule, a
before/after example or state table is often sufficient. Explain the choice in `BA.mock`.

## Check viability from the first use

Prepare BA.start, BA.cycle and BA.boundary as described in [Business Review](business-review.md).
A prepared example is useful to show an interaction. Trace how the service would become useful
without that example and put this in the criteria. Identify upstream actors or dependencies and
what a returning user can recover. Narrow breadth before dropping an essential step.

## Cut the next increment

Map the full journey into ordered outcomes, then choose the smallest valuable **end-to-end** slice
for this iteration. Prioritize by value, uncertainty, dependency and downside. Name exclusions and
list the next slice with its trigger. Give every in-scope rule observable acceptance criteria
(`AC-1`, `AC-2`, …) using real-looking fictional inputs, action, expected result and side effects.
Include a failure or boundary and recovery. Avoid criteria such as “works well” or “has an API”.

Use the [milestone matrix and handoff rules](delivery.md) to select depth. Review the response
against this test before SA takes over. Could another person use it to say **which of two similar
outcomes is wrong, who can fix it and how we would know**? If the answer is no, refine the rule.
If the document could be reused for a different industry by replacing the nouns, revisit discovery.
