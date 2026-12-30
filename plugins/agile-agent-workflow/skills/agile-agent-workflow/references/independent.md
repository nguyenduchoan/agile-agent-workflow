# Independent review for benchmarks or high uncertainty

For MVP records with quality_version 29, 210 or 211, after sealing the free reads apply
[the updated evidence rules](evidence-29.md) wherever they differ below.
For 210 and 211 also apply [product review](product-210.md).

Use fresh, authorized agents. Give BA and SA separate empty directories and the identical
verbatim brief, milestone and operational limits. No access to the other author, other
trials, product examples, customer simulations or proposed scope. Keep each first read
short enough to inspect. Use the customer's language. Never invent a customer decision.

Only distribute [the free reading](first-read.md) for this first pass. Withhold this guide,
the role checklists, all examples and the project workspace until both receipts exist.

Save each as first.md. Before revealing anything, seal each note with the helper in its
own directory. Keep the original notes outside the shared worktree. Start the MVP with
both receipts. The registry pins the two digests, authors and common brief. The helper
can check consistency and order, not prove isolation. Preserve the actual assignments.

Only after both are sealed may BA continue discovery and propose scope, without seeing SA.
After BA handoff, let SA read both. In SA.comparison record overlap, unique discoveries
on either side, conflicts, any change of mind and remaining blind spots. Explicitly challenge
the product goal, compare a cheaper test of that same goal, and name a result that would
reverse the decision. Review normally. Do not force a RETURN for appearances.

Use `seal --role BA --owner ba --brief TEXT --directory DIR` and the SA equivalent in separate
directories containing first.md. Pass `--ba-note DIR1/receipt.json --sa-note DIR2/receipt.json`
to start with --milestone MVP in a neutral checkout. The coordinator runs start, then grants
each author only their authorized inputs. Archive both notes, receipts and assignment instructions.

## New MVPs since 2.8

After both first readings are sealed, follow [interaction checks](interaction-28.md) through QC.
Keep the original BA handoff, SA export and QC evidence separate when evaluating performance.
In a blind assessment assign new random codes for each phase. Lock rubric and cards before
each disclosure. Record differences on anonymous packets before revealing the mapping.

## Decision checks since 2.7

After sealing, follow [the second opinion](review-27.md) alongside the state checks.
QC must confirm the current design before SA can approve it.

## Independent QC since 2.5

After BA hands off, the coordinator runs the following in the task worktree. Keep QC in a separate directory.
Share only the exported brief, scope, rules, boundary and criteria. Keep SA's analysis and all
implementation files out of this step. Have QC write one line per tag in plan.md with
`[positive] AC-n` and `[negative] AC-n` followed by a concrete input and expected result,
plus `[oracle]` explaining how to distinguish a false success. Use one AC per case. Use each tag once. Leave supporting cases untagged.
For 210 and 211 record a possible omission from the brief before inspecting the design.

```sh
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py qc-plan --id mvp --owner sa --export > "$QC/input.json"
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py qc-plan --id mvp --owner sa --author qc --file "$QC/plan.md"
```

Seal before SA PASS. Keep the plan outside the worktree, pin its digest and return the same QC
author to execute it after Dev. Require a new revision if the BA evidence changed. Record any
prior exposure on rework. Replanning after implementation is not a fresh blind trial.
An independent MVP requires four distinct owners. Do not use receipts to simulate independence.
