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
