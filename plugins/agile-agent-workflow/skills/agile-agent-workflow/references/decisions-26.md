# Review an MVP decision / Đối chiếu quyết định MVP

For MVP records with quality_version 29, 210 or 211, after sealing the free reads apply
[the updated evidence rules](evidence-29.md) wherever they differ below.
For 210 and 211 also apply [product review](product-210.md).

Applies to new MVPs only. Use the customer's language. Keep each tag on one visible line, with
at least four distinct words of evidence, outside fences and comments. Identifiers use ASCII
letters, digits, dots, hyphens or underscores. No access to old runs, answer keys or examples.
Use synthetic data, never claim customer validation from an internal test.

## BA

Before scope, explore the competing outcomes. Map the life of a case, missing/conflicting inputs,
recovery after interruption, opposite mistakes and who can decide. Separate brief, inference,
unknown and synthetic data. Cover beneficiaries, operators, cost bearers and excluded stakeholders.
In BA.example and BA.exception use [scenario] CASE and [variant] OTHER with distinct IDs.
In BA.capabilities add [loss] for distinctions the proposed simplification could erase.
In BA.signals begin [value] with K*(F*d-M)>=C then define K periods, F uses/period, d net saving
per use, M ongoing cost/period, C setup cost, same units. Include preparation and correction time,
the cheaper alternative and a reversal criterion. No invented estimates. For nonfinancial
goals use effort and a separate qualitative constraint. If gain is nonpositive, state the limit.
Run domain-discovery before touching the proposal.

In BA.scope use [priority] to separate importance, dependency order and the cheapest first test.
State what choosing the wrong goal costs. In BA.decisions give 1–3 distinct one-line entries

    [risk] ID LEVEL | assumption | grounds | consequence | cheap falsification | reversal | decision owner

LOCAL can be reversed locally. DESIGN changes the model, give a migration cost. VALUE invalidates
the goal, test first. STOP means a binding decision is missing, remove the action or resolve
before handoff. Do not silently downgrade. Reuse the pivotal [rule] and [promise] IDs.
In BA.rules add exactly one literal JSON line (angle brackets below denote substitutions)

    [contract] RULE AC-n CASE {"before":<map>,"after":<map>,"keep":["<key>"],"forbid":<map>}

Use CASE from discovery, also as a standalone word on the AC line. Maps are nonempty JSON objects
with stable identifier keys and string, integer, boolean or string-array values. Same keys before
and after. Keep at least one unchanged fact. Each forbidden value is independently prohibited.
Choose facts distinguishing the correct result from a plausible false success. Name the visible
consequence and scope limit in prose. Only one pivotal path is machine-compared, review the rest.

## SA, Dev and QC

Resolve competing goals before implementation. SA compares both first reads and challenges the
most consequential risk. Begin [counter] with a VALUE risk ID if any, otherwise a listed ID.
Start [test] with the pivotal AC. Record which decision actually changed, and why. Check for
lossy transformations and an evolution path with cost, recoverability and remaining ambiguity.
Use one of these in the specified field. Only the actual after-map follows the CASE, no prose.

    SA.challenge    [alignment] RULE AC-n MATCH CASE <map>
    DEV.changes     [implemented] RULE AC-n MATCH CASE <map>
    QC.review       [observed] RULE AC-n MATCH CASE <map>

Record discrepancies honestly. Return, block or fix before claiming MATCH. Never copy the
expected state as evidence of an observation. QC independently prepares the negative case and
oracle before Dev via qc-plan. Record user-visible results and any inaccessible layers in prose.
QC.review adds [evidence] MODEL|SIMULATED|BROWSER|USER followed by basis and limitations.
MODEL checks logic. SIMULATED includes a test double. BROWSER needs a browser PASS. USER requires
browser and usability PASS. Keep real value and approval distinct. A valid comparison uses
independent preparation and scoring, equivalent initial data, baseline, repeated use and total
effort. Record who prepared and who judged it, confounds and what is still untested.

For independent runs SA before business-review PASS and QC before prepare-close must read

    python3 .agents/skills/agile-agent-workflow/scripts/workflow.py cross-check --id ID --owner OWNER

Read fields side by side. Try to refute the rule against both examples, chosen scope, AC, design,
interface, observed results and remaining limits as applicable. Append to SA.challenge or QC.review

    [audit] TOKEN | plausible discrepancy | actual independent comparison | resolution or limit

Use at least four distinct words per explanation. Repeat after changes. The CLI validates
declarations, traceability and freshness. The reviewer owns meaning and truth. A new token
cannot cure a contradiction. Never sign if the comparison fails.

## Tóm tắt

Chỉ áp dụng cho MVP mới. Trước khi chốt phạm vi phải lưu khám phá, làm rõ xung đột, phần bị mất,
chi phí chọn sai và cách đảo quyết định. CASE lấy từ khám phá, đứng riêng trên dòng AC. Các mốc
thời gian, công ban đầu và công duy trì phải cùng đơn vị. Cả ba vai đối chiếu bản đồ trạng thái
sau bằng JSON, không viết thêm lời trên dòng JSON. SA và QC trong lần chạy độc lập đọc cross-check
rồi ghi [audit] kèm mã mới, nghi vấn, đối chiếu và kết luận. Thử mô phỏng không phải bằng chứng
người thật. Tách người chuẩn bị dữ liệu và người đánh giá. Thiếu bằng chứng thì ghi rõ giới hạn.

## Optional value claim

Only when reporting value PASS for a new MVP, use USER with browser and usability evidence.
Add this line in QC.review using three different pseudonymous identifiers, never personal details.

    [study] preparer | participant | scorer | baseline | measured result | limitations

Include repeated use and total effort. Keep approval separate. Without independent validation
leave value NOT_VALIDATED. Khi chưa đo giá trị với người dùng và người chấm riêng, giữ
NOT_VALIDATED. Không suy ra khách đã duyệt từ kết quả thử.
