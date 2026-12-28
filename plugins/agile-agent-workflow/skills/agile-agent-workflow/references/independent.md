# Independent review for benchmarks or high uncertainty

Use fresh, authorized agents. Give BA and SA separate empty directories and the identical
verbatim brief, milestone and operational limits. No access to the other author, other
trials, product examples, customer simulations or proposed scope. Keep each first read
short enough to inspect. Use the customer's language. Never invent a customer decision.

* BA independently explores plausible goals, how work happens now, the domain and its
  exceptions, competing options and observations that could reverse a preference.
  Leave scope open. Separate confirmed statements, inferences, assumptions and unknowns.
* SA independently interprets the problem, develops a plausible competing explanation,
  and identifies a counterexample, risks, a simpler experiment and disconfirming evidence.
  Make no assumptions about BA's choices.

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

## Decision checks in 2.6

Follow [decision checks](decisions-26.md). Supply [first-read instructions](first-read.md) in
each private space. SA signs an independent goal, candidate, cheaper test, lock-in risk and
disconfirmation. Without a qualified first pass, start will reject the pair of receipts.
SA before PASS and QC after testing each read `cross-check` and sign their own comparison.
Keep the blind evaluator separate. Predeclare the weights, evidence boundaries and disagreement
rule. Strip version, identity and downstream results before scoring. Give graders reversed order,
seal both scorecards and review disagreements before revealing the mapping. Retain ties.

## Independent QC since 2.5

Use [the first-read instructions](first-read.md) for each separate first pass. After BA hands
off, the coordinator runs the following in the task worktree. Keep QC in a separate directory.
Share only the exported brief, scope, rules, boundary and criteria. Keep SA's analysis and all
implementation files out of this step. Have QC write one line per tag in plan.md with
`[positive] AC-n` and `[negative] AC-n` followed by a concrete input and expected result,
plus `[oracle]` explaining how to distinguish a false success. Use one AC per case.

```sh
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py qc-plan --id mvp --owner sa --export > "$QC/input.json"
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py qc-plan --id mvp --owner sa --author qc --file "$QC/plan.md"
```

Seal before SA PASS. Keep the plan outside the worktree, pin its digest and return the same QC
author to execute it after Dev. Require a new revision if the BA evidence changed. Record any
prior exposure on rework. Replanning after implementation is not a fresh blind trial.
An independent MVP requires four distinct owners. Do not use receipts to simulate independence.
