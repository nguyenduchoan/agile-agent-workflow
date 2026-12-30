# Interaction checks for new MVPs · 2.8

For MVP records with quality_version 29, 210 or 211, after sealing the free reads apply
[the updated evidence rules](evidence-29.md) wherever they differ below.
For 210 and 211 also apply [product review](product-210.md).

After free readings have been sealed, apply these checks alongside decisions-26.md and review-27.md.
No new sections. Put each tag on its own line in the named field. Each pipe-delimited part after
the first must be different, at least three distinct words. Use the customer's language.
Do not add these fields to maintenance work. For a narrow rule change apply only the relevant
checks in existing evidence. Escalate according to consequences.

## BA, after domain-discovery

For each material operation identify who can act, the target, indirect effects, unaffected
parties, and recovery after failure. Check for effects outside the selected scope. Describe the
observable state after failure in prose. For the pivotal contract in BA.rules add one JSON line

    [effects] {"change":[...],"preserve":[...],"failure":{...}}

Partition every key from before exactly once. change lists precisely the keys that differ in
after. preserve lists all others. failure is the full predicted state after the chosen failure,
same keys and value format. Invariants in keep must also hold on failure. Inspect both sides,
including how to detect a partial write. Do not assume every operation must change a value.

In BA.flow contrast two histories where the same visible outcome could require a different next
action. Consider work not begun, in progress, complete, cancelled, failed/interrupted and
unknown as relevant. A second person must be able to choose using only retained evidence.
If that is deliberately outside scope, give a safe stop, who decides, and a revisit condition.
Never manufacture requirements or customer answers. Tie the distinction to one real AC.

    [resume] AC-n | first history | competing history | evidence left for a different actor | safe next step

In BA.decisions identify the dependency order and what must be reconsidered if assumptions fail.
Name independent assumptions explicitly in prose. Include costs of setup, rework and maintenance
by affected group, who may decline, and a reason to stop even if the total improves.

    [depends] ALL_RISK_IDS_SEPARATED_BY_SPACES | dependency and affected decisions | burdens per group | stop or reverse

## SA before approval

Challenge interactions, even where each rule works alone. Try reversing order, varying size and
testing both allowed and rejected outcomes. In SA.checks add

    [combine] AC-n | first rule | second rule | combined counterexample | distinguishing check

In SA.challenge specify one plausible faulty implementation and try to make it pass. Return to BA
if a material error survives. Specify the pivotal AC and a complete incorrect result in the same
format as the after map. It must disagree with an observable fact. Include a positive control.

    [mutation] AC-n | faulty operation | discriminating test | observation that rejects it
    [wrong-state] {...}

## QC before and after implementation

Form your own false-success hypothesis in the BA-only plan before seeing SA. After sealing the
plan, independently check the candidate and your own competing hypothesis. For qc-review JSON,
include cause from the vocabulary below (other if clear). For PASS, also include wrongState,
a complete hypothetical wrong after-map for the pivotal AC. The ac field may flag a different
current criterion. Explain both when different. If the two probes converge, disclose it and
test an additional independent way to fail. When both wrong maps are identical, add a distinct
additionalProbe string with this test (four or more distinct words). Do not pass a surviving alternative.

Dev tests the approved criteria. QC must actually run the SA and QC discriminators on delivery.
Use a second actor or fresh context for the interruption case, record remaining ambiguity,
and test that unaffected facts survive failure. In QC.review cite the pivotal AC and add

    [recheck] AC-n | SA probe and observed result | independent QC probe and result | resumption by another actor | collateral and failure observations

Use cross-check only after completing these lines. Structural checks cannot judge prose,
independence, test execution or real-world value. Reopen gaps rather than declaring success.

## Learning after a return

Use --cause on business-review RETURN or backward handoff, or cause on qc-review.
Choose impact, interaction, acceptance, interruption, assumption, handover, cost or other.
The lessons command aggregates retained events into counts and generic questions only.
Use them to select future checks, outside the free reading. Never transfer a product decision,
customer data, previous answers or benchmark outcomes. A QC referral and a subsequent BA
handoff may describe one issue. Count findings separately from transfers. First accepted BA
handoff, initial SA design exported for review, and first QC close are preserved in the
local registry for a separate evaluator. Hashes bind contents, not the identity of the writer.

## Independent checks after selecting a candidate

Use these prompts selectively after sealing. Do not give benchmark participants any trial data.

- If an operation affects more than one side, test with pre-existing, unrelated state on **each**
  side at once. Change the target and input order separately. Compare exact identities and
  associations as well as totals. Apply the inverse and verify what can actually be recovered.
- If people choose between objects, compare the rendered choices, including combined labels,
  empty values, truncation and separators, against what a person can distinguish. Check each
  relevant read surface explicitly. Correct internal identifiers alone do not prove usability.
- State the action that triggers each observation. If retry matters, actually retry. Compare
  the persisted result and side effects with the promised state after each attempt.
- In a disposable fixture, run the clean case first. Introduce one explicit fault at a time.
  A broken harness or syntax error is inconclusive. Keep misses, distinguish untested cases,
  and report the number of faulty results detected over the number actually exercised.
  Never change a sealed answer key after observing a disagreement. Resolve ambiguity in a new set.

For a blind benchmark, keep a separate issue register. Record the earliest statement with the
gap, who found it, the distinguishing input, observed consequence and the reassessment. Count
each finding once even if it causes multiple transfers. Divide known gaps missed by a reviewer
by known gaps presented to that reviewer. Use unknown if the denominator is empty. Keep
synthetic injections, real findings, referrals, and first-pass grades separate.
