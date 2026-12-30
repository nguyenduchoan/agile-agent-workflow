# Evidence for new MVPs · 2.9

Use after the sealed free reads. Apply these changes to decisions-26.md, review-27.md
and interaction-28.md for quality_version 29, 210 or 211. For 210 and 211 add [product review](product-210.md). Keep existing fields and the
customer's language. No new gates for LIGHT, DELTA or earlier records.

## BA before domain-discovery

In BA.signals write the following on one line. Each part needs at least three distinct
words. Compare the same need under two observations. Vary the decisive fact. Where
the choice survives both, justify why and identify the actual stopping condition.

    [switch] observation A | action A | observation B | action B | unresolved case and who decides

For time use [value] K*(F*d-ΔM)>=ΔC. Plain M and C also denote differences
from an explicit feasible baseline. K periods, F uses per period, d time saved
per use, ΔM recurring extra time per period, ΔC additional initial effort.
Count each burden once, including transition, assistance and corrections.
State what remains unmeasured, which group may veto and why. If a time
comparison is inappropriate, use three distinct parts with at least three words each

    [value] NOT_VALIDATED baseline and burden | distinguishing observable | reversal or veto condition

Do not manufacture data or infer approval from benefit. Replace repeated prose with
these comparisons. Mark hypotheses and distinguish prioritisation from permission.

## BA after discovery, SA and QC

For each materially different risk of losing information, try one case with
nontrivial facts on both affected sides. Include a bystander. Inspect identity,
attributes and displayed distinctions before commitment, after success and on failure.
Use the existing [resume] to distinguish a retry after failure from repeating success.
Where work transfers, contrast equal data with unequal permission to resume. Escalate
if repeating could harm. Explicitly bound excluded actions.

In BA.rules, alongside [contract] and [effects], add one JSON line

    [semantics] {"sets":[],"ordered":[],"failure":"unchanged"}

Partition all list keys. Encode sets as unique strings sorted in Unicode code point
order in every state, including wrong states. Sort observations before comparing sets.
Preserve sequence order for ordered lists. Each key keeps one type. For a non-atomic
failure replace "unchanged" with the exact nonempty list of keys changing in that
failure. Explain why those changes are permitted. Never change a keep key.

In SA.challenge give three distinct parts, each at least three words. Independently
challenge the choice and test an alternative under matching conditions.

    [decision] competing option and comparison | finding that retains | finding that reverses

QC seals the BA-only plan first. On design review, give wrongState using the same
semantics. If identical to SA, supply additionalProbe and later run EXTRA. Test the
competing mechanism even if only one stored field distinguishes success from failure.

## Independent QC after Dev

Use verify --run on a stable revision. Run the actual checks. For each SA and QC
probe, and EXTRA when required, print exactly two standalone lines only after
assertions succeed. Substitute the pivotal AC and a distinct stable test ID per pair.

    AAW_PROBE AC-n SA test-id CLEAN
    AAW_PROBE AC-n SA test-id REJECT

CLEAN accepts a valid observation. REJECT detects a deliberately misleading
control for the intended reason. Use a disposable fixture or injected observation.
Exercise delivered code on the clean path. Spell out any simulated comparisons.
Use [recheck] to cite IDs, inputs, observed differences and limitations. Retain the
runner for inspection. Missing dependencies, crashes and timeouts are inconclusive.
Exit nonzero on failure. A line starting with "AAW_GAP " also fails verification.
The tool records IDs, design and revision. It cannot prove that assertions ran.

For any new MVP, use approval=PASS only with a separately verified decision

    --outcome 'approval=PASS authority-ID | record-ID | scope of approval'

Use nonsecret identifiers, verify authority and scope against that source for this
revision. CLI checks structure only. Without evidence keep PENDING. Report browser,
usability, value and approval separately. DOM simulation cannot establish focus,
readability, real interaction, user benefit or consent. Run browser checks only
where relevant, record the evidence level and leave unobserved claims at defaults.

## Disclosure boundary

Routine task output omits the contents of the independent second opinion. The
coordinator shares the explicit qc-review response only with the authorized reviewer
and decision owner. Withhold full status, the registry and QC checks from Dev.
This is output minimization. Enforce actual isolation with separate workspaces
and permissions where required. The original reviewer keeps the plan and opinion.
