# Agile Agent Workflow – Quy trình cho trợ lý lập trình

![Agile Agent Workflow](brand/social-preview.png)

[English guide](README.md) · [Hướng dẫn cho trợ lý](plugins/agile-agent-workflow/skills/agile-agent-workflow/SKILL.md) · [Giấy phép MIT](LICENSE)

**Bản thử nghiệm công khai 2.11.0.** Gọi `$agile-agent-workflow` trong Codex hoặc `/agile-agent-workflow` khi cài vào dự án dùng Claude Code.
Mỗi công việc có một người phụ trách, một thư mục Git riêng và kết quả kiểm chứng trước khi gộp mã.
Có thể dùng trực tiếp bằng dòng lệnh. Không cần máy chủ điều phối.

[Cài lần đầu](#cài-vào-một-dự-án) · [Nâng cấp](#nâng-cấp-dự-án-cũ) · [Dự án đã cài](#khi-tải-dự-án-đã-cài-về-máy) · [Giao việc](#bắt-đầu-một-công-việc)

Bản [tiện ích thử nghiệm](plugins/agile-agent-workflow) dùng chung tên và biểu tượng cho Codex và Claude Code.
Có thể [xem bộ nhận diện](brand/README.md) và thử trên máy trong thời gian thu thập phản hồi.

## Có gì mới ở bản 2.11

[Kiểm tra thao tác](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/continuity-211.md)
giữ lại khác biệt nghiệp vụ quan trọng khi thu hẹp MVP. QC độc lập kiểm đích thực sự,
chiều ngược và kết quả khi mở lại nếu có cam kết. Việc đang làm và luồng bảo trì
giữ quy tắc cũ.

## Có gì mới ở bản 2.10

[Đánh giá sản phẩm](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/product-210.md) theo sát một nhu cầu đặc trưng từ phác thảo,
phương án thay thế đến bản chạy thử và kiểm tra độc lập. MVP web mới cần bằng chứng
trình duyệt trước khi đóng. Đối chiếu trạng thái kiểm thử với hai phản biện đã khóa.
Đo riêng nhu cầu bỏ sót và khả năng bắt lỗi. Giữ quy tắc cũ cho hồ sơ đang chạy và LIGHT.

## Có gì mới ở bản 2.9

So sánh hai quyết định sau khi khóa bản tự đọc. BA xác định dữ kiện cần giữ và trạng thái khi lỗi.
QC kiểm tra đối chứng đúng và sai trên cùng bản giao. Lỗi nhỏ vẫn đi theo luồng gọn.

[2.9](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/evidence-29.md)

## Có gì mới ở bản 2.8

BA xác định ảnh hưởng gián tiếp, trạng thái khi ghi lỗi và cách người khác tiếp tục việc dở dang.
SA và QC thử hai kết quả sai trước Dev. QC kiểm tra lại sau khi nhận mã. Lệnh `lessons` chỉ tổng hợp
số lần trả lại và câu hỏi kiểm tra dùng chung. Lỗi nhỏ vẫn đi theo luồng gọn.

[Hướng dẫn](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/interaction-28.md)
· [Chấm mù bốn đợt và đối chiếu 2.7](benchmarks/v28/REPORT.vi.md)

## Có gì mới ở bản 2.7

Khi cần đánh giá độc lập, BA và SA viết nhận định tự do và khóa cả hai bản trước khi đọc
hướng dẫn phân tích. QC lập kế hoạch từ đề xuất BA, sau đó phản biện thiết kế trước khi Dev
nhận việc. Xem [quy trình và quyết định](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/review-27.md)
và [so sánh chấm mù với 2.6](benchmarks/v27/REPORT.vi.md). Lỗi nhỏ cục bộ vẫn dùng LIGHT
với một Dev. Dùng `--assessment` khi cần ghi nhận hậu quả khó suy ra từ tiêu đề.

## Có gì mới ở bản 2.6

BA chọn một tình huống trọng tâm, mô tả trạng thái trước và sau, điều cần bảo toàn và kết quả
bị cấm. SA tự lập phương án trước khi nhận đề xuất của BA trong lượt độc lập. SA và QC dùng
`cross-check` để đối chiếu các mô tả bằng lời và kiểm tra lại khi nội dung thay đổi. Xem
[hướng dẫn theo từng vai](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/decisions-26.md)
và [báo cáo chấm mù so với 2.5](benchmarks/v26/REPORT.vi.md).

## Phân tuyến và kiểm chứng từ bản 2.5

Trước khi chọn LIGHT, xem hậu quả đối với người dùng và dữ liệu. Dùng `--impact unknown` khi
chưa rõ, hoặc `--impact money`, `privacy`, `access`, `integrity`, `irreversible` cho rủi ro cao.
Có thể bổ sung qua `extend` mà không cần thêm đường dẫn. Lỗi nhỏ vẫn do một Dev xử lý.

Với MVP mới, BA so chi phí và điểm hòa vốn, thử cả hai chiều sai và ghi cam kết gắn với một
quy tắc. SA kiểm tra giả định, phương án rẻ hơn và khả năng giao diện hứa quá mức. Khi có hai
bản đọc đầu độc lập, dùng [qc-plan](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/independent.md)
trước quyết định của SA. QC kiểm chứng lại trên sản phẩm. Duyệt riêng đề xuất
`knowledge_proposal` trước khi đưa vào bộ quy tắc dùng chung.

Xem [so sánh hai bản, bài chạy bốn vai và cách thử lại](benchmarks/v25/REPORT.vi.md).

## Chọn quy trình theo yêu cầu

Chạy `route --title TEXT --scope PATH` để phân loại trước khi giao việc. Với lỗi hẹp đã rõ
hành vi, dùng `start --kind fix`, bỏ `--milestone` kể cả trong dự án MVP. Dev tái hiện lỗi,
sửa và thử thêm tình huống lân cận. Thêm tệp kiểm thử đi kèm vẫn có thể dùng LIGHT.
Dùng `knowledge` để đọc quy tắc và `--intent delta --rule ID` khi chỉ thay đổi một phần nghiệp vụ.
Rủi ro cao có thể nâng mức kiểm tra ở mọi luồng. Xem [hướng dẫn chọn luồng](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/adaptive.md).

Mọi nhiệm vụ có đăng ký, kể cả nhiệm vụ đang mở khi nâng cấp, cần chạy `verify` trên mã hiện tại.
Dùng `--label NAME --run COMMAND ...` để thực thi bộ kiểm tra bắt buộc hoặc ghi kết quả quan sát
có tên rồi xác nhận bằng `--result PASS`. Kiểm thử lại nếu mã thay đổi. Sau khi chuẩn bị đóng,
dùng `reopen --id ID --owner OWNER` để tiếp tục chỉnh sửa. Báo cáo riêng trạng thái nghiệm thu,
khả năng sử dụng và giá trị sản phẩm.

Với bài toán mơ hồ có thể [tách lượt đọc đầu của BA và SA](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/independent.md).
Xem [các phép đo và bằng chứng thử nghiệm](benchmarks/README.md).

## Domain Discovery trước khi chọn phạm vi MVP

Với MVP mới, `--scope` chỉ giữ chỗ cho đường dẫn được sửa. BA ghi nguyên văn đề bài, tách dữ kiện,
suy luận, giả định và điều phải hỏi khách. Khi đề bài mơ hồ, xét ít nhất hai mục tiêu, người hưởng lợi
và kết quả quan sát được. Khảo sát từ lúc trống đến khi có giá trị và lần dùng sau, ai tạo, kiểm tra,
sửa sai và phân xử. Mô tả khái niệm, nguồn dữ liệu, quyền và vòng đời. Thử hai trường hợp gần giống
nhưng cần kết quả khác nhau. So sánh các phương án theo giá trị, rủi ro, chi phí, khả năng đảo ngược,
phụ thuộc và nêu dữ kiện khiến mình đổi ý. [Hướng dẫn hai bước của BA](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/domain-discovery.md).

Sau khi lưu bản khám phá mới đề xuất một chu trình, giải thích lựa chọn, nối quy tắc với mã AC,
ghi bước thủ công, phần hoãn và cách kiểm chứng. SA đối chiếu đề bài với bản khám phá ở `SA.discovery`,
nêu giả định có thể đổi phạm vi hoặc kiến trúc, cách thử và hậu quả nếu sai. Ở `SA.evolution`,
SA chỉ ra lựa chọn thiết kế có thể cản trở nhu cầu đã hoãn và cách tháo gỡ.

Xem từng bản ở `status --all` trong `tasks.<id>.domain_discovery` trên cùng bản sao Git. Khi đổi tiêu đề
hoặc nội dung khám phá, trả về BA để ghi bản mới rồi xem lại đề xuất. CLI kiểm tra thứ tự và nội dung
các mục đã ghi. Agent đánh giá chất lượng lập luận. Chỉ MVP mới cần bước khám phá đầy đủ.
Sau khi nâng cấp, kiểm chứng lại mọi nhiệm vụ đang mở. Nếu chỉ phân tích, dùng `brief` ngoài Git rồi dừng ở mức được yêu cầu.

Xem [lượt thử MVP với bốn agent](examples/gia-pha/README.md) để đối chiếu bản khám phá,
quyết định của SA, mã nguồn và kết quả QC. Các tệp này nằm ngoài gói cài đặt.

## Business Review trước khi giao Dev

Giữ bốn vai trò. Với công việc mới có mốc MVP, UAT hoặc PROD, BA phải mô tả lúc chưa có dữ liệu,
một vòng nghiệp vụ trọn vẹn và ranh giới giữa thử nghiệm với sản phẩm. SA tự tìm trường hợp kết quả
sai nhưng kiểm tra cũ vẫn đạt. QC chạy lại trường hợp ấy và đối chiếu mã AC ở `QC.business`.

| Lựa chọn của SA | Hệ quả |
| --- | --- |
| `PASS` | Cho phép bàn giao Dev theo nội dung đã xét. Ghi rõ lý do, không suy ra khách đã nghiệm thu. |
| `RETURN` | Trả về BA trong cùng lệnh, cần `--to-owner ba` và `--reason`. Sau khi sửa phải duyệt lại. |
| `BLOCK` | Tạm dừng khi cần khách quyết định. Ghi câu hỏi và hệ quả, không tự tạo câu trả lời. |

Ví dụ khi thiếu cách bắt đầu, SA chạy `python3 "$helper" business-review --id slots --owner sa --decision RETURN --to-owner ba --reason "Chưa rõ ai mở ca đầu tiên và khi hết ca khách làm gì."`.
Nếu thay đổi phần đã xét, kể cả mở rộng phạm vi tệp, phải quay lại vai trò liên quan và duyệt lại.
Công cụ kiểm tra nội dung đã duyệt có đổi hay thiếu bằng chứng. Agent chịu trách nhiệm đánh giá nghiệp vụ.
Xem [cách đánh giá và lệnh](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/business-review.md).
Nhiệm vụ từ bản 2.1 hoặc không chọn mốc không phải bổ sung Business Review.
Khi nâng cấp hãy đồng bộ cả gói trên các thư mục làm việc.

## Từ yêu cầu chung chung tới bản có thể nghiệm thu

Bắt đầu với một câu của khách. Ví dụ có thể giao cho agent như sau.

> $agile-agent-workflow Khách chỉ nói “Tôi muốn làm web đặt lịch cho salon”.
> Hãy làm BA trước, cho tôi xem luồng đề xuất, rủi ro nghiệp vụ, những gì cần hỏi và mock thô
> nếu cần. Sau đó để SA phản biện phương án MVP. Dừng trước khi viết mã.

Xem [cách BA trả lời và SA phản biện bằng tiếng Việt](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/example.vi.md)
và [mock có thể bấm thử](examples/salon.html) (tải xuống và mở trong trình duyệt).
BA cần làm rõ **khi nào khách thật sự có lịch**. SA cần phân biệt **hai khách cùng đặt một giờ**
với **một khách gửi lại vì mất phản hồi**. Mỗi tình huống cần kết quả khác nhau.

| Mốc cần đạt | Nội dung phải làm rõ trước khi Dev | Điều cần chứng minh |
| --- | --- | --- |
| MVP | Ai gặp vấn đề, giả thuyết về giá trị, một luồng trọn vẹn, lỗi chính và giới hạn | Demo thành công và thất bại, cách đo xem có nên làm tiếp |
| UAT | Vai trò, dữ liệu mẫu, kịch bản nghiệm thu, tích hợp, người quyết định và điều kiện đạt | Kết quả từng kịch bản, lỗi đã kiểm tra lại, trạng thái xác nhận thực tế của khách |
| PROD | Dữ liệu thật, tải, phân quyền, giám sát, đầu mối xử lý sự cố và điều kiện dừng | Kiểm tra phát hành, cảnh báo, diễn tập khôi phục và rủi ro còn lại |

Chọn mốc cho từng phần việc. Có thể bắt đầu thẳng ở UAT hay PROD. Nếu chưa rõ, BA đề xuất MVP
để trao đổi. Mốc sản phẩm và mức rủi ro kỹ thuật độc lập. MVP và UAT tối thiểu là `STANDARD`,
PROD luôn là `STRICT`. Sửa lỗi kỹ thuật thông thường vẫn dùng lệnh cũ khi bỏ `--milestone`.

Để giao trọn một vòng khi dự án đã cài công cụ, có thể dùng mẫu sau.

> $agile-agent-workflow Thực hiện [yêu cầu] ở mốc [MVP/UAT/PROD]. Dùng agent riêng cho
> BA, SA, Dev và QC nếu có thể. BA trao đổi với tôi bằng tiếng Việt và đưa ra đề xuất trước khi hỏi.
> SA tìm điểm sai trong đề xuất rồi thiết kế. Chỉ giao Dev phần đủ rõ. QC kiểm tra độc lập từng tiêu chí,
> trả lỗi về đúng vai trò. Chuẩn bị bản để tôi duyệt. Chưa đẩy mã, gộp nhánh hay triển khai.

### Thử ngay từ thư mục mã nguồn

```sh
python3 plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py brief --milestone mvp --lang vi
```

Lệnh chỉ in mẫu làm việc, chưa cần dự án Git. Agent dùng [hướng dẫn khám phá yêu cầu](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/discovery.md)
để phát triển câu trả lời. Muốn triển khai, hãy cài bộ công cụ và lưu thiết lập vào nhánh nền trước.

### Bàn giao trong dự án đã cài

Ví dụ dùng dự án cục bộ, nhánh `main` và các đường dẫn minh họa. Chạy từ gốc dự án, thay phạm vi
theo mã thực tế. Mỗi lệnh bàn giao chỉ chạy sau khi vai trò tương ứng đã hoàn thành công việc.

```sh
helper=.agents/skills/agile-agent-workflow/scripts/workflow.py
python3 "$helper" sync --no-fetch
python3 "$helper" status --format text
python3 "$helper" start --id slots --owner ba --milestone mvp --title "Đặt khung giờ" \
  --base main --target main --scope src/slots.py --scope tests/test_slots.py
cd .local/worktrees/slots
python3 "$helper" check --id slots --owner ba
```

1. Với MVP mới, BA chỉ điền từ `BA.brief` tới `BA.signals` rồi chạy
   `python3 "$helper" domain-discovery --id slots --owner ba` trong worktree được giao.
   Tiếp theo, BA điền các mục `BA.*` còn lại, gồm tiêu chí thành công và thất bại. Phân biệt
   dữ kiện, giả định, đề xuất và quyết định còn chờ. Ghi `BLOCKER` nếu có điểm chưa thể giao Dev.
   Sau đó chạy `python3 "$helper" handoff --id slots --from-owner ba --to-owner sa --to-role SA`.
2. SA đối chiếu mã, phản biện quy tắc, chọn phương án và ánh xạ từng mã AC với phép kiểm tra.
   Điền `SA.challenge` và khi có hai bản độc lập, điền `SA.comparison`.
   Với MVP có hai bản độc lập, điều phối viên dùng `qc-plan` để xuất đầu vào từ BA và niêm phong kế hoạch của QC trước khi SA duyệt.
   Khi đủ căn cứ, chạy `python3 "$helper" business-review --id slots --owner sa --decision PASS --reason "Lễ tân đối chiếu được một lịch duy nhất sau khi khách gửi lại."`.
   Sau đó dùng `python3 "$helper" handoff --id slots --from-owner sa --to-owner dev --to-role DEV`.
3. Dev triển khai, ghi tệp và kiểm thử theo từng AC, điền `architecture` và kết quả đạt có tên
   kèm `PASS` vào `validation`. Chạy `python3 "$helper" verify --id slots --owner dev --result PASS` rồi `python3 "$helper" handoff --id slots --from-owner dev --to-owner qc --to-role QC`.
4. QC kiểm thử từng AC và phản ví dụ độc lập. Nếu có lỗi, ví dụ dùng
   `python3 "$helper" handoff --id slots --from-owner qc --to-owner dev --to-role DEV --reason "AC-2 cho phép đặt trùng"`.
   Nếu đúng, đánh dấu tiêu chí, điền `QC.results`, chuyển `status` sang `"review"`, chạy
   `python3 "$helper" verify --id slots --owner qc --result PASS`, `python3 "$helper" check --id slots --owner qc` và `python3 "$helper" prepare-close --id slots --owner qc`.

Mỗi người nhận chạy `check` với tên của mình. Khi trả việc, giữ ghi chú, bỏ đánh dấu các AC,
kiểm thử lại và cập nhật bằng chứng. Đổi nội dung đã bàn giao phải quay về đúng vai trò.
Xem [định dạng và điều kiện bàn giao](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/delivery.md).

Có thể dùng bốn agent nếu môi trường hỗ trợ, hoặc một agent lần lượt đóng bốn vai và dùng cùng
tên cho `--from-owner` và `--to-owner`. CLI quản lý hồ sơ và kiểm tra cấu trúc. Việc khởi chạy
agent do môi trường thực hiện. Đạt kiểm tra kỹ thuật chưa đồng nghĩa khách đã nghiệm thu hay cho phép phát hành.

## Cài vào một dự án

Dùng Python 3.10 trở lên và Git hỗ trợ `git worktree list --porcelain -z` trên Linux hoặc macOS.
Nếu dự án đã có bộ công cụ, hãy [kiểm tra bản đang dùng](#khi-tải-dự-án-đã-cài-về-máy).
Để cài lần đầu, mở thư mục gốc của dự án Git cần cài. Nếu có bản ZIP, giải nén thành thư mục
`../agile-agent-workflow` và bỏ qua lệnh clone. Nếu chưa có mã nguồn, tải kho phân phối về thư mục bên cạnh.

```sh
git clone https://github.com/nguyenduchoan/agile-agent-workflow.git ../agile-agent-workflow
```

Sau khi kiểm tra mã nguồn của bộ cài, vẫn đứng trong dự án của bạn. Ba lệnh dưới đây lần lượt
xem trước, cài đặt và kiểm tra bản cài. Chỉ lệnh thứ hai ghi tệp.

```sh
../agile-agent-workflow/install-agile.sh --repo . --lang vi --guides --dry-run
../agile-agent-workflow/install-agile.sh --repo . --lang vi --guides
../agile-agent-workflow/install-agile.sh --repo . --lang vi --guides --check
```

- Mặc định cài vào `.agents/skills/agile-agent-workflow/`. Thêm `--claude` để cài thêm bản cho Claude Code.
  Nếu đã có chính sách phiên bản 1 trong `.codex/`, bộ cài giữ vị trí đó.
- `--guides` tạo `AGENTS.md` nếu thiếu. Khi dùng cùng `--claude`, lệnh cũng tạo `CLAUDE.md` nếu thiếu.
  Nếu đã có hướng dẫn, bộ cài giữ nguyên và in đường dẫn để bạn đối chiếu. Bỏ `--guides` nếu muốn tự viết.
- `--check` đối chiếu tệp của gói với bản nguồn và kiểm tra chính sách dự án. Lệnh trả mã lỗi khi còn
  thiếu tệp hoặc có xung đột. Dùng cùng các tùy chọn ở cả ba bước.
- Dùng `--kinds feature,hotfix` nếu dự án chỉ cho phép hai tiền tố nhánh này. Mục đầu là mặc định.
  Chính sách tài liệu mặc định cảnh báo. Dùng `--markdown enforce` khi muốn chặn tài liệu sai quy định.
- Bộ cài tạo chính sách, khung tổng quan kiến trúc nếu thiếu và thêm mục loại trừ dữ liệu tạm vào
  `.gitignore`. Tệp bị xung đột sẽ được báo để đối chiếu. Bộ cài giữ nguyên hướng dẫn dự án và cấu hình cá nhân.
- Kiểm tra `git status --short`, điền kiến trúc theo mã thực tế, rồi đưa riêng các thay đổi thiết lập vào
  nhánh nền theo quy trình của nhóm. Bộ cài không tự lưu hay đẩy mã.

Nếu cần bổ sung vào hướng dẫn đang có, có thể dùng dòng sau với đường dẫn mà bộ cài in ra.

> Khi thay đổi mã qua nhiều bước, dùng `$agile-agent-workflow` và đọc `.agents/skills/agile-agent-workflow/SKILL.md`.

## Khi tải dự án đã cài về máy

Khi nhóm đã lưu bộ công cụ vào Git, các thành viên nhận được cùng phiên bản khi tải dự án.
Sau khi xem mã nguồn, chạy lệnh dưới đây ngay trong dự án. Với chính sách `.codex/workflow-policy.json`,
thay `.agents` bằng `.codex` trong lệnh.

```sh
python3 .agents/skills/agile-agent-workflow/scripts/workflow.py check
```

Giờ có thể giao việc bằng `$agile-agent-workflow`. Nếu trợ lý không tự tìm thấy bộ kỹ năng,
hãy chỉ cho nó đường dẫn `SKILL.md` trong hướng dẫn của dự án. Mỗi bản sao Git giữ khóa công việc riêng.

## Một công việc, một hồ sơ

Bạn có thể giao mục tiêu, điều kiện phải giữ và bằng chứng muốn xem. Trợ lý tự đọc mã, chọn cách
triển khai, kiểm tra giả định quan trọng nhất và xử lý lỗi trong phạm vi được phép. Ví dụ khi đổi
định dạng dữ liệu, có thể giao việc như sau.

> Đọc được cả định dạng sự kiện cũ và mới. Giữ tương thích với bên gửi hiện tại.
> Kiểm tra cả hai định dạng và trường hợp dữ liệu sai. Chuẩn bị nội dung để tôi duyệt, chưa gộp mã.

| Mức kiểm tra | Khi dùng | Bằng chứng cần có |
| --- | --- | --- |
| `LIGHT` (gọn) | Sửa lỗi nhỏ, dễ hoàn tác | Một kiểm tra tập trung chứng minh lỗi đã hết |
| `STANDARD` (thông thường) | Tính năng hoặc tích hợp | Kết quả chính, trường hợp lỗi và khả năng tương thích |
| `STRICT` (chặt chẽ) | Đổi dữ liệu, giao diện công khai, bảo mật hoặc phát hành | Kiểm thử, rủi ro, cách triển khai và khôi phục |

Ví dụ trên cần mức chặt chẽ dù có thể chỉ sửa một tệp. Dùng `--mode strict` khi đổi giao diện công khai.
Công cụ tự nâng mức nếu phạm vi đăng ký hoặc thay đổi thực tế chạm đường dẫn nhạy cảm. Với mức
`STRICT`, ghi `risks` (rủi ro), `rollout` (triển khai), `rollback` (khôi phục) và tên phép kiểm tra
đã đạt kèm `PASS` trong `validation`. Khi thay đổi kiến trúc, ghi quyết định lâu dài vào tài liệu kiến trúc.
Xem [quy tắc kiểm chứng](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/decisions.md).

## Bắt đầu một công việc

Ví dụ dưới đây dùng nhánh chính trên máy chủ `origin/main`. Với dự án chỉ có trên máy, dùng `main`
cho cả `--base` (điểm bắt đầu) và `--target` (nhánh nhận thay đổi), đồng thời dùng `sync --no-fetch`
để bỏ qua bước tải dữ liệu từ máy chủ. Chạy từ gốc dự án đã cài.

```sh
helper=.agents/skills/agile-agent-workflow/scripts/workflow.py
python3 "$helper" sync
python3 "$helper" status --format text
python3 "$helper" start --id api-timeout --owner dev-a --title "Giới hạn thời gian chờ" \
  --base origin/main --target origin/main --mode standard --scope src/client.py --scope tests/test_client.py
```

1. Mở thư mục trả về trong trường `path`. Mỗi công việc có một `worktree` (thư mục làm việc Git riêng).
   Điền mục tiêu và tiêu chí có thể kiểm tra vào hồ sơ ở trường `document`.
2. Chạy `python3 "$helper" check --id api-timeout --owner dev-a` ở thư mục đó. Chỉ thay đổi các đường dẫn
   đã đăng ký. Chạy kiểm thử của chính dự án, ghi lệnh và kết quả vào `validation`, ghi ảnh hưởng kiến trúc
   vào `architecture`, đánh dấu tiêu chí đã đạt và chuyển `status` sang `"review"` (chờ đánh giá).
   Chạy `python3 "$helper" verify --id api-timeout --owner dev-a --result PASS` sau khi kiểm thử đạt.
3. Chạy `python3 "$helper" prepare-close --id api-timeout --owner dev-a`. Công cụ kiểm tra bằng chứng,
   tạo nội dung đề xuất gộp mã và xóa hồ sơ đang mở. Kiểm tra thay đổi trước khi lưu, gồm cả phần xóa nếu
   hồ sơ từng được Git theo dõi. Nhóm tự quyết định khi nào đẩy và gộp mã.
4. Sau khi gộp trên máy chủ, chạy `python3 "$helper" sync`. Mặc định công cụ chỉ xác nhận khi lịch sử Git
   chứng minh nhánh đích đã chứa thay đổi. Với cách gộp nhiều bản lưu thành một, hãy đối chiếu
   [hướng dẫn tích hợp](plugins/agile-agent-workflow/skills/agile-agent-workflow/references/integration.md).

## Làm việc song song và khôi phục

- Nếu cùng công việc cần sửa thêm tệp, hãy đăng ký tệp đó trước khi sửa. Ví dụ, trong thư mục được giao,
  chạy `python3 "$helper" extend --id api-timeout --owner dev-a --scope docs/agile/architecture/overview.md`.
  Lệnh giữ nguyên nhánh và ghi chú, kiểm tra xung đột và tính lại mức rủi ro. Công việc đang chờ đánh giá
  sẽ quay lại trạng thái đang làm. Cập nhật kết quả kiểm thử trước khi đề nghị đánh giá lại.
- Hai công việc cùng đích không được giữ phạm vi chồng lấn. Ngoại lệ là một tệp đã được Git theo dõi
  mà cả hai khai báo bằng `--scope` và `--shared-path`. Phải kiểm thử kết quả gộp, kể cả khi Git không báo xung đột.
- Hai đích khác nhau có thể sửa cùng đường dẫn. Nhánh cục bộ và nhánh được theo dõi trên máy chủ được
  coi là cùng đích. Mỗi người viết vẫn cần nhánh và thư mục riêng.
- Khi mất thư mục, xem `sync --dry-run --no-fetch` trước. `release-stale` chỉ trả khóa sau khi đã xác minh
  người phụ trách dừng làm việc. Tác vụ được trả khóa không được coi là đã hoàn thành.
- Khi nâng cấp, so sánh từng tệp trong `skill-manifest.txt` với bản dự án và giữ các tùy chỉnh cần thiết.
  Dùng cùng một phiên bản công cụ cho các thư mục làm việc dùng chung sổ đăng ký.
  Không sao chép chính sách, hồ sơ, kiến trúc hay dữ liệu điều phối từ dự án khác.

## Nâng cấp dự án cũ

Từ phiên bản 2, tên kỹ năng và tiện ích đều là `agile-agent-workflow`. Dự án đã cài
`agile-software-delivery` vẫn dùng lệnh và tệp cũ. Bộ cài sẽ dừng khi thấy thư mục kỹ năng cũ trong
`.agents`, `.codex` hoặc `.claude` để tránh chạy hai phiên bản song song.

1. Dùng công cụ cũ để hoàn thành hoặc bàn giao công việc đang mở. Thống nhất phiên bản với nhóm.
2. Tạo nhánh nâng cấp riêng, lưu lại các tùy chỉnh và đối chiếu danh sách tệp. Sau khi sao lưu,
   chuyển các bản kỹ năng cũ ra khỏi thư mục nhận diện của trợ lý. Giữ nguyên chính sách, tài liệu
   kiến trúc, hồ sơ công việc và dữ liệu điều phối của dự án.
3. Đổi các tham chiếu tới tên cũ trong chính sách, hướng dẫn và lệnh tự động. Xem trước và làm theo
   [hướng dẫn cài đặt](#cài-vào-một-dự-án) với cấu hình sẵn có. Đối chiếu thay đổi rồi chạy `--check`.
4. Thử trên bản sao Git mới trước khi dùng chung. Nếu cần quay lại, hoàn tác bản ghi nâng cấp
   để khôi phục kỹ năng và các tham chiếu trước đó.

Nếu đã dùng một bản thử cùng tên, hãy so sánh các tệp kỹ năng với
[danh sách đóng gói](plugins/agile-agent-workflow/skills/agile-agent-workflow/skill-manifest.txt) trên nhánh
nâng cấp, kể cả khi hai bản có cùng số phiên bản. Giữ tùy chỉnh của dự án và chạy `--check` với bản
nguồn đã chọn. Bộ cài sẽ dừng khi gặp tệp khác nội dung.

## Góp ý khi dùng thử

Bạn có thể [báo lỗi hoặc đề xuất cải tiến](https://github.com/nguyenduchoan/agile-agent-workflow/issues).
Hãy mô tả các bước thực hiện, kết quả mong đợi, kết quả thực tế và phiên bản Git, Python.
Xem [cách báo vấn đề bảo mật](SECURITY.md) trước khi chia sẻ thông tin nhạy cảm.
