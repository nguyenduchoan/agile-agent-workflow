# Preserve the user's intent through an interaction · 2.11

For new MVPs with `quality_version=211`, use after sealing both independent readings.
Apply [product review](product-210.md) and the existing evidence rules. Keep the same
roles, worksheet and handoffs. Replace repeated arguments with observations. No product
examples or evaluation answers should reach either first reading.

## Scope and design

BA, before narrowing scope, compare what the person receiving the result can actually
tell apart. Take one distinction that a simpler design could erase. Identify the
consequence for that person and whether they can recover. Retain a minimal, observable
form, or explicitly bound the claim and state who decides when to revisit it. Show a
credible wrong shortcut that would pass the other tests. If it matters to the main
task, update its acceptance test. Test the closest boundary and a case in which the
decision should stay unchanged. Do not invent facts or settle uncertainties for a user.

Add one line in BA.mock using the [experience] AC. Use at least three distinct words
in each part after the first pipe. Keep tags visible outside code and comments.

    [distinction] AC-n | outcomes at risk of confusion | impact or fallback | test that separates them

SA, review each original reading before accepting a narrower proposal. Which useful
capability vanished? State how it is retained, deferred or returned. Test the choice
with the decisive evidence removed, then restored, holding all other facts constant.
Explain what cannot be inferred or committed, what is still safe, and what the user
sees when evidence returns. If no such evidence is needed, use unavailable then
restored input or service. A gap that changes the promise requires a return.

Choose one representative interaction for that same AC and identify endpoints by
distinct stable, nonsecret fixture aliases (1–64 ASCII letters, digits, dot, hyphen
or underscore, starting with a letter or digit). Add one line in SA.design.

    [journey] AC-n BOTH REOPEN start end | what is removed | safe limit without it | restored behavior and rationale for the chosen route

Use BOTH when a reverse control exists. Use ONE only for a one-way control. RESULT
is for a product without navigation, where the input leads to an identifiable
outcome. Use REOPEN when the destination must survive reopening, LIVE when there
is no such promise. Explain narrower modes. A stored change and a persistent
view are separate promises. Include how observed endpoints map to the aliases.

## Reproduce the journey

Dev and QC, take the actual control. Read the target identity and context at the
destination before any new search. When a return path exists, take it, even if
the destination can be found directly. Keep a competing target with a similar
label. Try a control whose caption is right and whose action is wrong. Explain
actual scope and unresolved limits in the existing experience review. Also check
the missing-evidence example, including the no-change case. Do not claim a human
decision, a usability result or a real browser run from simulated controls.

Independent QC must emit these ordered lines from `verify --run` after assertions on
the running code. Keep [AAW_PROBE and AAW_STATE](product-210.md) for the separate
pivotal AC. Substitute the experience AC and observed aliases. No other visit lines.

    AAW_VISIT AC-n OPEN start end
    AAW_VISIT AC-n RELOAD end end
    AAW_VISIT AC-n BACK end start
    AAW_VISIT AC-n RESTORE start start

Omit RELOAD and RESTORE for LIVE. Omit BACK and RESTORE for ONE or RESULT. Each
line reports the observed source and destination. On a mismatch, fail the run.
The helper binds order and endpoint aliases to the reviewed design and keeps a
digest. It cannot prove the interaction happened. Inspect the runner and compare
against a real runtime. For WEB, the browser requirement still applies. Ordinary
MVPs use the same reasoning without the independent command protocol.

## Compare outcomes

Test at least one unfamiliar reader's primary task on a frozen copy separately
from worksheet scoring. Keep inferred usability separate from human evidence.
When grading controlled trials, collect independent readings of the disputed
items without revealing the key or the arms. Preserve the original scores, show
agreement and missing votes, and test whether the ranking depends on contested
labels. Avoid fine-tuning prompts to a leaked answer set.
