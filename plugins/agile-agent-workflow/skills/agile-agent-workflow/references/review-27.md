# Independent MVP challenge · 2.7

For MVP records with quality_version 29, 210 or 211, after sealing the free reads apply
[the updated evidence rules](evidence-29.md) wherever they differ below.
For 210 and 211 also apply [product review](product-210.md).

Use only after free first reads. Keep old answers and evaluation criteria out of the project.
Each author saves an unstructured first.md, no tags required. Seal both before sharing any
checklist. BA does not see SA until handoff. Use the customer's language. Keep the existing
worksheet and [state checks](decisions-26.md). Do not add sections or repeat material.

## Second reading

BA uses discovery to explain which discoveries are new. Seek different underlying goals and
low-cost alternatives, including no change. Distinguish what is easiest to test from what matters
most. Consider who loses even if the aggregate outcome improves, their decision rights and stop
conditions per group. Ask how a perfect implementation might still go unused. In the existing
fields cover acquisition, recognition by a human versus internal identity, correction,
replacement, interruption, withdrawal and transfer where material. Explain irreversible losses.
Map the most consequential assumption to decisions that would need rework. Use contrasting
cases that expose constant answers, lucky guesses, wrong subjects, changed order or a misleading
intermediate promise. Keep exclusions explicit. Do not turn a checklist into extra features.

After BA handoff, SA compares both first reads and challenges the goal. Describe independent
discoveries, what changed and why, and what would invalidate the chosen architecture. Check
where a human may confuse distinct states or objects, including after corrections. For independent
MVPs append to SA.comparison one exact contiguous excerpt from your own sealed first.md

    [origin] at least four original words on a single line

Use the existing SA.challenge audit after completing the comparison. Commit to the strongest
plausible wrong outcome and how the AC would distinguish it. Return invalid acceptance criteria.
Do not invent customer decisions. Stop for the independent QC check before business-review PASS.

## Second opinion

The coordinator first seals the [BA-only plan](independent.md). Only now let the same QC receive
the design, checked against the sealed SA note. The coordinator runs these commands within the
worktree with the assigned IDs. Do not give the developer the private QC plan.
Before the first Dev handoff the worktree may only change the task sheet and Markdown
in the configured architecture directory. This check covers the plan, the second opinion
and the approval through handoff. On subsequent returns the existing implementation can stay.

    workflow.py qc-review --id ID --owner SA_OWNER --author QC_OWNER --first SA_FIRST_PATH --export
    workflow.py qc-review --id ID --owner SA_OWNER --author QC_OWNER --first SA_FIRST_PATH --file FILE

For a new 2.8 MVP provide cause on every verdict and the [wrong outcome](interaction-28.md) on PASS.
QC independently tries to refute the promise, reconcile first thoughts with the current account
and find a wrong implementation that could pass. Return one JSON object. Use token from export,
ac as one current AC-n, responsible as a role ID. Use four distinct words minimum per field
wrong (false success), distinguish (discriminating observation), finding and resolution.
Choose exactly one pair severity / verdict

- CLEAR / PASS for a testable promise with no material gap.
- DEFER / PASS for an explicit, reversible exclusion with a limit and a revisit condition.
  Supply those two distinct descriptions in additional fields limit and revisit.
- INVALID / RETURN for a contradiction, untestable promise or viable false success.
- AUTHORITY / BLOCK if a necessary decision belongs to someone else.

Set consistent to a boolean and alternative to REJECTED if the AC rules out the wrong result
or SURVIVES otherwise. Only consistent true and REJECTED allow PASS. Return gaps to the relevant
owner. Amend evidence before another review, reseal the plan for a new BA version. Do not erase
first reads. QC still checks the delivered work. A signature binds a judgment, it does not
establish the truth of a statement.

## After delivery

Only a separate evaluator sees previous results. Compare retained, new, deliberately removed and
unexplained missing capabilities, including disruptions to the lifecycle. Separate these findings
from blind ratings. Keep the holdout set private until all ratings are sealed.
