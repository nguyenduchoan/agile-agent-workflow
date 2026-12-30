# Domain Discovery for a new MVP

For MVP records with quality_version 29, 210 or 211, after sealing the free reads apply
[the updated evidence rules](evidence-29.md) wherever they differ below.
For 210 and 211 also apply [product review](product-210.md).

The customer's words are the starting point. BA owns two passes in the same task. SA makes a
separate decision after the design. A file reservation such as `--scope src` only limits writes.
Choose a neutral title and reserve likely paths without deciding which outcome to implement.
Use `extend` for additional paths before editing. Follow [delivery](delivery.md) for later steps.

## 1. BA explores the whole service

For an authorized implementation, use `start` or `adopt` with `--milestone MVP`. In the assigned
worktree, check ownership and complete **only** these worksheet sections. An adopted proposal is
input to challenge. Leave all pre-existing proposal and later-role answers unchanged in this pass.

| Evidence | What to work out |
| --- | --- |
| BA.brief, BA.knowledge | Capture the original request verbatim. Separate facts and sources, inferences, reversible assumptions and decisions for the customer. Never invent answers. Keep private data out of the worksheet and registry. |
| BA.goals | When the brief is ambiguous, explore at least two plausible goals. For each, name the beneficiary, today's obstacle and a result they could observe. For a specified goal, explain the constraint. |
| BA.journey | Trace empty start, creation, checks, use, correction and dispute resolution. Identify each responsible person, the moment of value and the reason to return or declare completion. |
| BA.domain, BA.example, BA.exception | Map concepts and relationships, states and transitions, sources, authorities and domain rules. Change one condition in a concrete case so that the right outcome differs. Explain what a mistaken model would cost. |
| BA.capabilities | Map needs across the journey to capabilities. Include the work people do outside the product, the decisions it depends on and who can verify them. |
| BA.optionA, BA.optionB, BA.signals | Compare credible MVP alternatives on benefit, risk to test, effort, reversibility and dependencies. State the evidence that would change the preference and how to obtain it. Leave the choice open. |

Use the [discovery probes](discovery.md) and write visible, distinct answers beneath the exact headings.
Keep evidence outside comments and code blocks. Replace each prompt, including its TODO marker.
Then run the command below as the current BA, substituting the task ID and owner.

```sh
python3 "$helper" domain-discovery --id slots --owner ba
python3 "$helper" status --all
```

The first command checks ownership, assigned worktree, status, reserved paths and worksheet structure.
It rejects missing or duplicate fields, common placeholders, normalized prompt copies, repeated answers
and changes to the registered later fields before the first snapshot. It stores the title, discovery
answers, BA owner and time in the local registry. `status --all` shows revisions under
`tasks.<id>.domain_discovery`. Text status shows the count (DD). A count alone never proves freshness.

## 2. BA proposes one cycle

Only after recording discovery, write the remaining BA sections. In BA.scope name the chosen goal,
why it outranks alternatives, what would change the choice and what is deferred. Map critical
rules to AC IDs, including recovery. Describe what works manually, who verifies it, unresolved
decisions, residual risk and a user experiment capable of disproving the value hypothesis.
Sketch only if useful. Follow [Business Review](business-review.md) for entry, cycle and boundary.
Hand off to SA. A snapshot records the comparison, without implying approval.

## Independent challenge and revisions

SA starts from the original words and compares them with discovery and the proposed scope. Fill
SA.discovery and SA.evolution before PASS. Return a material omission or unsupported goal to BA.
A justified first-pass approval is valid. BLOCK only for an indispensable unresolved decision.

A changed title or discovery answer requires BA to run `domain-discovery` again and reconsider
the proposal before handoff. Return to BA first if another role owns the task. Earlier snapshots
remain available. Identical retries do not add revisions. A proposal-only change needs a new BA
handoff and SA review. A path extension keeps the comparison but invalidates a previous PASS.
Handoffs, PASS and preparation recheck the current worksheet. A return can always explain a gap
without first producing a passing document.

Checks cover recognized fields and sequence within this clone. They cannot judge truth, distinguish
all paraphrases or prove when someone formed a preference. Review the reasoning and supporting files.
For analysis or mock only, use `brief --milestone MVP` outside Git, keep the two passes in order
and stop there. No reservation, recorded decision or implementation is implied.

## Evidence format for new MVP work

Use the one-line tags in the new worksheet. Do not choose scope before the discovery checkpoint.
Describe the lifecycle, interrupted work, equivalent-looking inputs, the reverse error, missing or
conflicting information and who resolves it. Compare current/manual effort against the same outcome,
including setup and maintenance, frequency, beneficiaries, who pays and a break-even threshold.
Mark illustrative numbers as hypotheses. Record an observation that would reverse the decision.

After discovery, use a single pivotal rule in BA.rules, with an identifier, provisional status
and the AC that exposes it. The promise in BA.boundary and the alignment and observation lines in
SA.challenge and QC.review must use the same identifier and AC. Give each tag its own line,
starting with the bracketed tag and a space. Follow the metadata with a full, specific sentence
(at least four words of substance). Keep other rules and narrative as needed. Do not assert MATCH
without comparing the promised boundary against the visible language, available actions and actual
behavior. Return a conflict. An SA PASS needs a concrete one-line reason with at least six distinct words.
For independent MVPs see [the QC sequence](independent.md). On prepare-close, inspect
knowledge_proposal in the local task record. Review the candidate and its source separately before
promoting it into domain.json. It never changes the shared file or grants customer approval.
