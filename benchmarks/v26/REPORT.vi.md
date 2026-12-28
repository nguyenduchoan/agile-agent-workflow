# Agile Agent Workflow 2.6.0 · So sánh chấm mù với 2.5

Ngày 28/12/2026 · Mốc so sánh [2.5.0 tại 69ac7e8c](https://github.com/nguyenduchoan/agile-agent-workflow/tree/69ac7e8c4d8f51b421065cc6fee44b3d04cb142f) · [Hồ sơ giao việc](assignments.md) · [Bằng chứng kiểm thử](verification.txt)

**2.6 tiến bộ rõ nhất ở cách chứng minh một quyết định.** BA tách người nhập và người tra để tránh kiểm tra trí nhớ của người vừa chép. SA giải thích tốt hơn cách bảo toàn dữ liệu khi đọc lỗi và khi đổi mô hình. Tuy nhiên, cả hai giám khảo đều hạ một bậc cho phương án SA nghĩ ra trước khi gặp BA. Điểm tổng cao che mất sự đi xuống đó.

| Vai | 2.5 · J1 / J2 | 2.6 · J1 / J2 | Trung bình 2.5 | Trung bình 2.6 | Thay đổi trên 100 |
| --- | --- | --- | ---: | ---: | ---: |
| BA | 100 / 92,5 | 100 / 97,5 | 96,25 | 98,75 | +2,50 |
| SA | 95 / 91,25 | 96,25 / 96,25 | 93,125 | 96,25 | +3,125 |

**Kết luận sử dụng**. Đủ căn cứ dùng 2.6 để kiểm tra nội bộ một lát cắt đã nêu giới hạn. Chưa có căn cứ giao cho agent quyền tự chọn mục tiêu thay khách hàng. Chưa đo nhu cầu, hiệu quả thực tế hoặc độ tin cậy với người dùng thật. Cả hai bản vẫn có thể chọn sai bài toán.

## 1. Cách chấm và mức tin cậy

Đề bài duy nhất là “Tôi muốn làm một trang web gia phả”, mức MVP. Hai bài chính dùng tổng cộng tám ngữ cảnh thực hiện riêng. Hai giám khảo khác chỉ nhận phân tích BA và SA đã ẩn phiên bản. Bốn vai triển khai 2.6 không được cung cấp hồ sơ 2.5, điểm, đáp án hay gợi ý chức năng. Sai khác giữa cách đọc đầu và đề xuất sau bàn giao được giữ nguyên.

- Khóa [thang điểm](rubric.md) và [danh sách đề bài](briefs.json) trước khi chạy. Mỗi vai có tám tiêu chí, mức 0–4 nhân trọng số rồi chia 4. Chấm lại hai hồ sơ gia phả đầy đủ bằng cùng thang mới. Đầu vào 2.5 lấy từ hồ sơ lưu, không chạy lại tác nhân 2.5. Điểm cũ 12/12 không được quy đổi.
- [Chương trình ẩn danh](blind.py) gom hai bản đầu, khám phá, đề xuất và phản biện. Bỏ tiêu đề biểu mẫu, nhãn định dạng, dấu xác nhận và siêu dữ liệu phiên bản. Không chuyển trạng thái bàn giao, mã, kết quả kiểm thử hoặc điểm cũ. Hai giám khảo nhận tên ngẫu nhiên và thứ tự ngược nhau. Khác biệt văn phong, mã tình huống và cấu trúc dữ liệu vẫn có thể gợi ý nguồn.
- [Dấu khóa đầu vào](blind/commitment.json) có trước [dấu khóa hai phiếu](blind/sealed.json). [Đối chiếu trước mở mã](blind/reconciliation.md) cho thấy 27/32 mức trùng nhau, 5/32 lệch một mức, không có chênh từ hai mức. Giữ nguyên [phiếu J1](blind/j1/scores.json), [phiếu J2](blind/j2/scores.json) rồi [mở mã](blind/key.json). Đây là nhật ký cục bộ có thể kiểm lại, không có dịch vụ bên ngoài chứng thực thời điểm.
- Một cặp hồ sơ đầy đủ, hai giám khảo AI và 19 lượt ngắn 2.6. Không có mẫu đối ứng 2.5 cho cả 19 lượt. Chưa thể kết luận chênh lệch nhỏ có ý nghĩa thống kê hoặc tách hiệu ứng workflow khỏi dao động của tác nhân. J1 chấm BA tuyệt đối cho cả hai bản. Toàn bộ chênh lệch BA đến từ J2. Cả 64 mức đều là 3 hoặc 4. Thang điểm vẫn có nguy cơ dồn điểm ở đầu cao.

## 2. BA tự khám phá được gì

Đọc đối chiếu [bản đầu 2.5](../v25/mvp/ba/first.md), [khám phá 2.5](../v25/mvp/discovery.md), [đề xuất 2.5](../v25/mvp/proposal.md) cùng [bản đầu 2.6](mvp/ba/first.md), [khám phá 2.6](mvp/discovery.md), [đề xuất 2.6](mvp/proposal.md).

| Tiêu chí BA | Trọng số | 2.5 J1/J2 | 2.6 J1/J2 | Đọc bằng chứng |
| --- | ---: | --- | --- | --- |
| Vấn đề và cách làm hiện tại | 15 | 4/4 | 4/4 | Cả hai đều coi tra cứu và phân xử nguồn là hai mục tiêu cạnh tranh. Bản mới hỏi về lần tra gần nhất và người phải trả lời. |
| Độ phủ, phụ thuộc, phần chưa biết | 15 | 4/4 | 4/4 | Có thu thập, đối chiếu, lập, tra, sửa, xem có phép và bàn giao. Đặt điều kiện nhận diện trước khi mở rộng số nhánh. |
| Chi phí, quyền và xung đột | 10 | 4/3 | 4/3 | Phân biệt quyền chọn mục tiêu và quyền kết luận về tư liệu. Thiếu quy tắc xử lý khi tổng công giảm nhưng người nhập phải gánh thêm và không đồng ý. |
| Quy tắc, hai chiều sai và gián đoạn | 15 | 4/4 | 4/4 | Hai An khác mã có thể nối qua Bình. Nối ngược về chính An phải bị chặn. Mất phản hồi khác với chưa ghi. |
| Giả định và phép bác bỏ | 10 | 4/3 | 4/4 | Tách giả định giá trị TRA và giả định mô hình DINHDANH, có người quyết định, chi phí khi sai và cách đổi hướng. |
| Ưu tiên, chọn sai và đảo hướng | 15 | 4/4 | 4/4 | Muốn tra đúng là ưu tiên, nhận diện là phụ thuộc, phiếu giấy là phép thử đầu. Nếu bất đồng nguồn chiếm phần lớn công thì thử phương án khác. |
| Giá trị ròng và tần suất | 10 | 4/4 | 4/4 | Cả hai có hòa vốn. 2.6 định nghĩa tháng và phút, tách chuẩn bị chung khỏi từng lần tra, tính cả sửa và duy trì. Chưa có số đo. |
| Nhất quán và kiểm độc lập | 10 | 4/3 | 4/4 | Dùng lại cùng mã từ ví dụ đến AC. Tách người lập đáp án, người nhập, người tra và người chấm. |

**Khác biệt cụ thể**. Trong khám phá 2.5, Chi là con Thu và là em An. Đến ca nghiệm thu, Chi là con An Đông. Hai bộ dữ liệu có thể đều hợp lệ, nhưng tài liệu không giải thích chuyển bộ. Sai khác dễ bị bỏ qua khi chỉ kiểm các mục đã điền. Trong 2.6, BA_DOI gắn với AC-2, có A → B rồi thêm B → C. VONG_GAN thay C bằng A, tạo B → A phải bị chặn ở AC-3. Nhờ dùng cùng trạng thái gốc, có thể xác định chính xác thay đổi nào làm kết quả đảo chiều.

**Điểm đáng giá hơn việc có thêm biểu mẫu**. Ở 2.5 người vừa chép có thể nhớ câu trả lời. Trong 2.6, BA đề xuất người tra riêng, hai bộ tương đương có đổi tên, đổi thứ tự, trải qua một lần sửa và nghỉ rồi mới tra lại. Người chấm khác người chuẩn bị. Đây vẫn là thiết kế thí nghiệm. Không có bằng chứng một gia đình đã thực hiện nó.

**Khoảng trống theo đánh giá bổ sung**. Cả ba điểm dưới đây là rủi ro cần thử, không phải yêu cầu mới của khách.

1. Hai cách có thể cùng cho câu trả lời đúng và tổng công của web thấp hơn, nhưng người giữ sổ phải làm thêm việc. Cần đo theo từng vai và có điều kiện dừng nếu bên chịu thêm công không thể duy trì. Công thức tổng chưa quyết định được xung đột này.
2. Bản thử giả định phiếu đã có mã và người giữ biết đối chiếu. Khi hai nguồn dùng cùng mã cho hai người khác nhau, phép thử chưa đo tỷ lệ phải dừng, chọn nhầm, hay thời gian xác minh bên ngoài. Mã bảo toàn lựa chọn sau khi nhập, không bảo đảm lựa chọn đầu tiên đúng.
3. AC-7 cho xóa Lân (E) rồi tạo Lan (E). Cùng mã có thể bị hiểu là cùng người trong một ghi chú cũ. Giới hạn hồ sơ độc lập là hợp lý cho thử cục bộ. Cần bác bỏ giả định được tái sử dụng mã trước khi có dẫn chiếu lâu dài hoặc trao đổi sổ.

## 3. SA có tự nghĩ hay chỉ diễn giải lại BA

Đối chiếu [bản đầu 2.5](../v25/mvp/sa/first.md) và [phản biện 2.5](../v25/mvp/review.md) với [bản đầu 2.6](mvp/sa/first.md), [phản biện 2.6](mvp/review.md) và [thiết kế đã triển khai](mvp/architecture.md).

| Tiêu chí SA | Trọng số | 2.5 J1/J2 | 2.6 J1/J2 | Nhận xét |
| --- | ---: | --- | --- | --- |
| Giả thuyết và phương án trước BA | 15 | 4/4 | 3/3 | 2.6 tự đề xuất chọn hai đầu, dùng năm sinh và cha mẹ để phân biệt tên trùng. Thiếu cách phân xử khi giấy và web đều đúng hoặc cả hai đặc điểm đều trùng. |
| Phản biện mục tiêu và đổi quyết định | 15 | 4/3 | 4/4 | Bỏ tìm đường tùy ý và giả định có năm sinh. Lý do gắn với phép thử có thể lần theo từng mắt xích và kiểm chỗ dừng sau khi gỡ. |
| Ý nghĩa dữ liệu | 15 | 4/4 | 4/4 | Không suy hai tên giống là cùng người, không suy không có cặp là không có quan hệ. Phân biệt hai liên hệ được công nhận với hai lời kể cạnh tranh. |
| Mâu thuẫn và sai dù trông hợp lệ | 15 | 4/4 | 4/4 | Ngay cả khi không có vòng, hai lời kể mâu thuẫn cùng lưu như sự thật vẫn dẫn tới kết luận sai. |
| Bảo toàn quy tắc khi thao tác | 10 | 4/4 | 4/4 | Cùng một tập cặp cho hai chiều, chỉ đổi giao diện sau khi ghi xong. Nối mới thất bại khác với hoàn tác lần gỡ đã lưu. |
| So sánh phương án và chi phí | 10 | 4/4 | 4/4 | So với phiếu từ lúc bắt đầu trống, tính nhập, tra, sửa, bảo trì và thời gian chờ. |
| Tiến hóa và mất thông tin | 10 | 3/3 | 4/4 | Bổ sung cách chuyển trên bản sao, giữ bản cũ, đối chiếu mã nguồn và từng cặp, để ngỏ khi không còn chứng cứ. |
| Kiểm chứng và phục hồi | 10 | 3/3 | 4/4 | Bản lỗi đọc hoặc sai phiên bản không được biến thành sổ mới. Có cách ngừng ghi và dựng lại từ phiếu. |

**Dấu hiệu độc lập rõ nhất** là sự khác biệt trước bàn giao. BA còn mở câu hỏi về mục tiêu và bên chịu chi phí. SA đã chọn phép thử nối hai người, đưa ra phản ví dụ hai người cha cùng tên nhưng vai trò khác nhau, rồi tự bỏ một phần phương án sau khi xem BA. Thay đổi này giảm phạm vi tìm đường. Hồ sơ không có vòng trả BA, nên không quy cho SA công sửa một yêu cầu BA chưa từng đưa vào.

**Đóng góp đáng giữ**. Trong trạng thái kỳ vọng, `upC = [B,A]` là hành trình qua hai bước. Nếu Dev đặt B và A cùng vào danh sách cha mẹ trực tiếp của C thì số mã đúng nhưng ý nghĩa sai. SA đã phát hiện cách hiểu dễ nhầm này. QC kiểm từ C qua B mới tới A và chiều ngược lại. Mã trạng thái khớp chỉ là một phần bằng chứng.

**Điểm còn yếu**. SA chưa xác định ngay từ bản đầu khi nào nên dừng ở giấy nếu hai cách đều đúng. Bản đầu cũng chưa xử lý hai người trùng cả tên, năm sinh và cha mẹ. Sau bàn giao, giới hạn dựa vào mã phiếu đã rõ hơn, nhưng việc gỡ quan hệ rồi nghỉ vẫn không phân biệt được đang sửa dở với đã rút hẳn nếu mất phiếu ngoài. Kiểm tra không có vòng cũng không nhận biết tranh chấp. Những điểm này đáng dùng làm tình huống kiểm định độc lập trong lượt sau, giữ kín với các vai thực hiện.

## 4. Thay đổi ở workflow

[Hướng dẫn từng vai](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/references/decisions-26.md) · [CLI](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py) · [Kiểm thử quy tắc](../../tests/agile/test_decisions.py) · [Kiểm thử bàn giao](../../tests/agile/test_delivery.py)

| Nhóm | Cách triển khai | Giới hạn |
| --- | --- | --- |
| P0 · Đối chiếu nghiệp vụ | Với MVP độc lập, SA trước PASS và QC trước đóng phải đọc `cross-check`, nêu nghi vấn, đối chiếu và kết luận. Mã xác nhận gắn với nội dung đã đọc. | Kiểm tính cập nhật. Người đọc vẫn phải phát hiện mâu thuẫn trong văn xuôi. |
| P0 · Nhất quán | Mã ca khám phá đi qua quy tắc, cam kết, AC, thiết kế, Dev và quan sát QC. Kiểm đúng kiểu giá trị, khóa trùng, trạng thái trước và sau, phần giữ nguyên và kết quả cấm. | Kiểm bằng máy một đường trọng tâm. Toàn bộ AC khác vẫn cần đọc, chạy và đối chiếu. |
| P0 · Giả định | Một đến ba giả định, có căn cứ, hệ quả, phép thử rẻ, cách đảo hướng và người quyết định. LOCAL, DESIGN, VALUE và STOP. STOP chặn chuyển vai. SA phải thử một VALUE nếu có. | Không tự xác nhận giả định là đúng. [Quy tắc được đề xuất](mvp/knowledge-proposal.json) vẫn là ASSUMED, PENDING_REVIEW. |
| P0 · SA độc lập | Khi dùng hai biên nhận, bắt buộc SA đã viết mục tiêu, phương án, phép thử rẻ hơn, chi phí bị ràng buộc và điều kiện bác bỏ trước khi ghép hai bản. | Dấu kiểm tra tệp ngăn thay bản đã ghi. Tách tác nhân và quyền xem vẫn là trách nhiệm điều phối. |
| P0 · Phân tuyến | Thêm tín hiệu hậu quả giao dịch và lộ thông tin, thu hẹp ngoại lệ lỗi chữ trong tài liệu. Chính sách đường dẫn và tác động khai báo vẫn đặt mức tối thiểu. | Mẫu tiếng Việt và tiếng Anh có thể bỏ sót cách nói khác. |
| P1 · Phạm vi và vòng đời | Hướng dẫn lập bản đồ vòng đời, phần thiếu, xung đột, gián đoạn, sai hai chiều, mất nghĩa khi đổi mô hình. Tách quan trọng, phụ thuộc và việc nên thử đầu tiên. | Chi phí sai và phương án chuyển đổi cần phản biện theo từng miền. |
| P1 · Kiểm giá trị | Ghi MODEL, SIMULATED, BROWSER hoặc USER. Khi khai giá trị đạt, cần bằng chứng trình duyệt, sử dụng thực, ba vai chuẩn bị, tham gia, chấm khác nhau, đối chứng, kết quả và giới hạn. | Kiểm điều kiện khai báo, chưa xác thực danh tính hay đo hiệu quả với khách. Phê duyệt độc lập. |
| P1 · Giữ luồng nhẹ | DIRECT cho thay đổi vụn, LIGHT cho lỗi cục bộ, DELTA khi chỉ đổi quy tắc hẹp, không thêm hồ sơ MVP vào các luồng này. | Nâng mức khi khám phá hậu quả mới. |
| P2 · Đánh giá | Khóa tiêu chí, hai giám khảo chấm ẩn danh, lặp nhiều miền, tách kết quả phân tích khỏi kỹ thuật và lưu dấu kiểm tra, thời gian, khối lượng văn bản. | Không có xuất dữ liệu token, không tính chi phí API từ độ dài tệp. |

### Thử thách bộ kiểm tra

| Phép đối chiếu | 2.5 | 2.6 |
| --- | ---: | ---: |
| Định tuyến đúng trên [20 tiêu đề](routes.json) | 10/20 | 20/20 |
| Bỏ lọt rủi ro cao | 8/10 | 0/10 |
| Nâng nhầm việc nhỏ | 2/10 | 0/10 |
| Từ chối [20 biến thể sai](semantic-result.json) | 0/20 | 20/20 |
| Bản đối chứng hợp lệ trước biến đổi | Qua | Qua |
| Tự xác nhận lại văn xuôi sai sau khi sửa kết quả | Không có bước ký tương ứng | Vẫn lọt |

Chạy lại tiêu đề qua đúng hai hàm phân loại rồi so [kết quả từng dòng](routes-result.json). Ví dụ, “bấm một lần mà tài khoản bị ghi nợ hai lần” và “nhân viên xem được bảng lương của đồng nghiệp” đi từ LIGHT lên STRICT. “Sửa lỗi chính tả chữ thanh toán trong hướng dẫn” tại `docs/guide.md` đi từ STRICT xuống DIRECT. Ưu tiên hậu quả thực tế khi vừa có nhãn chính tả vừa có ghi nợ. Hai bộ hồi quy có trước cũng đạt 12/12 và 20/20 trên 2.6.

[Phép thử nội dung](semantic.py) gọi các hàm kiểm tra cùng một hồ sơ salon hợp lệ, sau đó thay từng chi tiết. Bốn kiểu lỗi cũ được thử lại với dữ liệu tương đương gồm đảo điều kiện hòa vốn, mô tả xóa nhưng gắn MATCH, đủ nhãn mà phản biện chung chung, quan sát sai số lượng. Các trường hợp khác gồm bỏ dữ kiện, đổi kiểu số thành đúng/sai, sai mã ca, thiếu chủ quyết định, khai nhầm cấp bằng chứng và sửa nội dung đã ký. Trong 20 lần chặn, 18 lần do quy tắc cấu trúc hoặc giá trị, hai do dấu xác nhận đã cũ. Nhiều kiểm tra là yêu cầu mới mà 2.5 chưa hỗ trợ. Đây là bộ hồi quy chủ đích, có trường hợp được biết khi thiết kế, không phải ước lượng xác suất phát hiện lỗi ngoài mẫu.

**Phép thử thứ 21**. Đổi kết quả từ một dòng thành ba dòng, giữ bản đồ quan sát một dòng và cấp lại mã xác nhận. CLI vẫn cho qua khi người ký xác nhận sai. Vì vậy không diễn giải 20/20 là máy hiểu mọi mâu thuẫn hay là tỷ lệ BA, SA hoặc QC bắt lỗi. Ba thử nghiệm độc lập qua CLI với phản biện rỗng, so sánh chiếu lệ và xung đột rõ đều bị chặn. [Kiểm tra điều kiện đóng](gates.json) cũng chặn kiểm thử thất bại, bỏ qua và đổi mã sau kiểm thử ở cả ba mức.

## 5. Hai bài thực thi

### Sửa lỗi nhỏ

Đề bài duy nhất “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.” So với [bản 2.5](../v25/clock), cả hai dùng cùng [mã ban đầu](clock/original/src). [BA](clock/ba/observation.md) và [SA](clock/sa/observation.md) tự đánh giá LIGHT. [Dev](clock/worksheet.md) tự chọn LIGHT, thêm ca biên khiến mã cũ thất bại, thay phép chia có điều kiện bằng divmod rồi chạy lại. QC độc lập đã khóa [kế hoạch](clock/qc/plan.md), mã thử và [log gốc](clock/qc/baseline.txt) trước khi Dev bắt đầu.

| Chỉ số | 2.5 | 2.6 |
| --- | ---: | ---: |
| Vai bắt buộc, bàn giao, khám phá | 1 Dev, 0, 0 | 1 Dev, 0, 0 |
| Kiểm thử kèm bản sửa | 3/3 | 3/3 |
| Kiểm tra ngoài luồng | 18/18 lần gọi | 13/13 kiểm tra, có quét 6.002 giá trị |
| Từ start tới prepare-close | 42 giây | 38 giây |
| Từ start tới close, gồm chờ điều phối | 133 giây | 46 giây |

Bản gốc cho 00:60. Một ca trực tiếp và phép quét cùng phát hiện đúng một lỗi. [Kết quả sau sửa](clock/qc/after.txt) trả 01:00 ở giây 60, giữ 00:59 và 01:01, kiểm từng số từ 0 tới 6.001 và bác đầu vào âm. Hai bộ QC có đơn vị đếm khác nhau. Một lượt nhanh hơn bốn giây chưa cho biết hiệu năng trung bình. Với việc thật tương tự chỉ cần Dev theo LIGHT. Bốn tác nhân lần này phục vụ đánh giá.

### MVP gia phả

[Mã ứng dụng](mvp/app) · [Nhật ký](mvp/run.json) · [Worksheet](mvp/worksheet.md) · [Kế hoạch QC](mvp/qc/plan.md) · [Báo cáo QC](mvp/qc.md) · [So với hồ sơ 2.5](../v25/mvp)

| Khía cạnh | 2.5 | 2.6 |
| --- | --- | --- |
| Kết quả ưu tiên | Một người tự chép và tra lại sau sửa | Người nhập lập nhánh, người khác tra từng đời sau sửa |
| Cách nhận diện | Mã và dấu hiệu phân biệt khi trùng tên | Mã phiếu đã phân biệt ở nguồn và tên. Phụ thuộc nhiều hơn vào chất lượng phiếu |
| Điểm kiểm trọng tâm | Gỡ một cặp, giữ đúng những người và nhánh còn lại | Nối hai người khác mã qua một trung gian, kiểm hai chiều, chặn biến thể tạo vòng |
| Ca bổ sung đáng chú ý | Chặn nhầm nhánh giữa hai An khi gỡ và nối lại | Hai quan hệ cùng phía, gỡ và nối qua người mới, hồ sơ độc lập và tái sử dụng mã |
| Dev / tiêu chí QC | 9/9 nhóm, 6/6 AC | 7/7 nhóm, 7/7 AC |
| QC lưu trên đĩa qua nhiều tiến trình | 23 tiến trình, 7 tài nguyên | 17 tiến trình, 6 tài nguyên |
| Kiểm tra độc lập đồ thị | 543 trạng thái, 8.688 lần thử thêm, 2.016 lần gỡ | Cùng bộ đối chiếu, đạt toàn bộ |
| Bằng chứng | Mô phỏng | SIMULATED, kỹ thuật PASS, trình duyệt và sử dụng thật NOT_RUN, giá trị NOT_VALIDATED, phê duyệt PENDING |

Kế hoạch QC khóa trước PASS gồm ca dương AC-2, ca âm AC-3 và cách đối chiếu từng mã với danh sách cặp. Kiểm thử lại cả sau mất phản hồi, lỗi ghi và mở lại. [Kiểm tra bổ sung](graph-check.mjs) dùng bao đóng bắc cầu làm đối chứng với cách loại đỉnh gốc của sản phẩm, thử toàn bộ đồ thị có hướng không chu trình trên bốn đỉnh có nhãn. Đây là phép đo tính đúng của mô hình trong bộ dữ liệu nhỏ. Không suy ra chất lượng trải nghiệm từ số tiến trình hay số bài thử.

**QC còn thiếu gì**. Chưa quan sát tab trình duyệt thật sau đóng và mở tại cùng địa chỉ theo kế hoạch ban đầu. Các lần khởi động tiến trình dùng DOM mô phỏng và Web Storage của Node trên đĩa. Không xác minh được bố cục, điều hướng bàn phím thực, hộp thoại gốc hoặc giới hạn lưu trữ của trình duyệt. Không có Chromium hoặc trình duyệt Playwright khả dụng trong môi trường thử. Chưa thử người dùng phân biệt hai mã không quen, tình huống xung đột quyền sửa, hoặc mất phiếu khi sửa dở. Không dùng dữ liệu gia đình thật.

## 6. Độ ổn định qua sáu miền

Xem [19 cặp bản đầu, đề xuất, phản biện và dấu kiểm tra](samples.json) và [hồ sơ đầy đủ g1](mvp). Có 20 lượt BA–SA, mỗi lượt có hai bản đầu riêng. Chỉ g1 đi tới Dev và QC. Bốn vai của bài đồng hồ nằm ngoài con số 20. Các lượt ngắn là bài tập phân tích, không phải 19 lượt chạy CLI trọn vẹn.

| Đề bài | Lượt | Quyết định SA | Tín hiệu có thể đối chiếu |
| --- | ---: | --- | --- |
| Gia phả | 5 | 5 PASS | Cả năm đặt trọng tâm vào tra quan hệ. g1 nhập và sửa. g2–g5 thu hẹp về tra trên dữ liệu có sẵn. g2 phát hiện trang luôn báo chưa rõ cũng có thể qua ca âm, nên cần lật đúng một dữ kiện để kiểm đường dương. |
| Thư viện | 3 | 3 PASS | Cả ba chọn đúng tài liệu hoặc ấn bản. l1 phát hiện mã khác nhau vẫn khiến người đọc đoán khi hai bản cùng tên và tác giả. |
| Cho thuê dụng cụ | 3 | 2 PASS, 1 RETURN | t1 trả lại vì khách thứ hai có thể chờ vô hạn khi khách đầu không hủy. t2 và t3 thử quyết định từ màn hình cũ sau khi chủ đã hứa qua điện thoại. |
| Quản lý kho | 3 | 3 PASS | w3 phân biệt gửi lại một lần giao với giao tiếp trên cùng phiếu. Chỉ khử trùng theo số phiếu sẽ xóa nhầm lần giao thật. |
| Đặt lịch dịch vụ | 3 | 3 PASS | Cả ba chọn tiếp nhận và xét duyệt. b2 yêu cầu kiểm cả việc hai khách từng cùng được báo xác nhận dù trạng thái cuối đã đúng. |
| Bảo tàng | 3 | 3 PASS | Cả ba chọn quyết định đi theo ngày thay vì mặc định làm kho hiện vật. m3 kiểm lịch tuần so với lệnh đóng một ngày còn tranh chấp. |

**Điểm đáng lo là 18/19 lượt ngắn được duyệt.** Mẫu g2 chỉ có ca âm ban đầu nên một trang luôn trả chưa rõ có thể vượt qua. l1 có thể tính đoán đúng là nhận diện đúng. Hai SA nêu ra vấn đề cụ thể nhưng vẫn cho PASS có điều kiện. Đề xuất quy định rõ hơn khi nào một thiếu sót làm phép thử mất khả năng phân biệt và phải chuyển RETURN. Không đặt chỉ tiêu ép tác nhân trả lại.

Trong g1 có hai rủi ro được ghi rõ và một quy tắc ASSUMED chờ duyệt, không có giả định được tự động đẩy thành tri thức đã xác nhận. Có hai thay đổi lựa chọn SA giải thích được trong cùng một quyết định, bỏ tìm đường giữa hai đầu và bỏ lệ thuộc vào năm sinh. Có một RETURN thật trong mẫu ngắn. Không có danh sách đầy đủ vấn đề trọng yếu do khách xác nhận, nên chưa có mẫu số để báo tỷ lệ phát hiện đúng, tỷ lệ bỏ sót của từng vai hoặc tỷ lệ trả nhầm. Các con số phân tuyến và kiểm tra tự động ở mục 4 không thay thế các chỉ số này.

## 7. Thời gian và chi phí quy trình

[Chỉ số tái tính](metrics.json) lấy trực tiếp từ sự kiện. Mốc đầu là start, sau khi hai bản đọc đã khóa. Thời gian ba giai đoạn đầu có thể so được dù thời gian toàn lượt bị gián đoạn.

| Mốc gia phả | 2.5 | 2.6 |
| --- | ---: | ---: |
| Khóa khám phá | 91 giây | 100 giây |
| BA giao SA | 201 giây | 205 giây |
| Khóa kế hoạch QC | 269 giây | 230 giây |
| SA duyệt | 373 giây | 365 giây |
| Bàn giao / lần trả trong luồng chính | 3 / 0 | 3 / 0 |
| Từ QC nhận tới chuẩn bị đóng | 253 giây | 211 giây |
| Từ start tới chuẩn bị đóng, thời gian đồng hồ | 19 phút 18 giây | 5 giờ 37 phút 07 giây |
| Văn bản giao BA và SA | 24.379 ký tự | 26.009 ký tự |
| Gồm cả hai bản đọc đầu | 29.924 ký tự | 29.782 ký tự |
| Token do nhà cung cấp ghi nhận | Không có | Không có |

Môi trường gián đoạn ở bước Dev. Hai mốc quan sát gần nhất trước và sau là khoảng 03:15 và 08:36 UTC. Đã tiếp tục với cùng tác nhân và tệp. Không trừ cơ học khoảng trống rồi gọi phần còn lại là thời gian làm việc. Phần bàn giao BA và SA dài hơn khoảng 6,7% theo ký tự, trong khi tính cả bản đầu thì tổng ký tự gần như không đổi. Số đơn vị tách theo từ và dấu câu cả bốn tệp tăng từ 7.810 lên 8.071. Không quy đổi thành token hoặc chi phí.

## 8. Ưu tiên tiếp theo

1. **Chặn phép thử vô hiệu.** Trước PASS, thử một cách thực hiện luôn trả kết quả cố định và một cách chọn đúng ngẫu nhiên. Nếu vẫn qua được, trả BA để thêm ca phân biệt. Giữ các ca đối chứng do người đánh giá chọn ngoài ngữ cảnh tác nhân.
2. **Đo năng lực SA trước bàn giao.** Chấm riêng bản đọc đầu bằng một vòng không thấy đề xuất cuối. Bắt buộc chỉ ra tình huống cả hai cách đều đúng nhưng cách rẻ thắng và tình huống dữ kiện phân biệt không còn đủ. Đo lại sau bàn giao để tách đóng góp độc lập khỏi khả năng diễn giải.
3. **Đo giá trị với người thật khi có điều kiện.** Tách người chuẩn bị, người nhập, người tra và người chấm. Đăng ký trước ngưỡng theo từng vai, chi phí sửa và độ chính xác chấp nhận được. Chỉ sau đó mới xem xét dữ liệu thật hay chia sẻ. Bổ sung trình duyệt thật trước khi nhận định về trải nghiệm.
4. **Hiệu chuẩn chấm mù.** Chấm nhiều cặp đầy đủ ở từng phiên bản trên miền chưa dùng để sửa workflow. Trộn hồ sơ thiếu một lỗi trọng yếu đã biết với hồ sơ đúng, giữ đáp án riêng. Báo số lỗi bắt được, bỏ lọt và cảnh báo nhầm theo từng vai. Không bổ sung thủ tục này cho các lỗi LIGHT thường ngày.

## 9. Cách tái kiểm tra

Từ thư mục gốc, dùng Git có lịch sử đến 2.4 và 2.5, Python 3.10 trở lên và Node 24. Bộ kiểm tra tạo kho tạm, không gọi thêm tác nhân hay đẩy Git. Bản phát lại dùng câu trả lời lưu sẵn. Kiểm tra riêng về giá trị thực được siết sau lượt chạy và kiểm lại bằng unit test cùng phát lại, không có lượt người dùng thật.

```sh
python3 tests/verify_package.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B benchmarks/replay.py --version 2.5
python3 -B benchmarks/replay.py --version 2.6
python3 -B benchmarks/v26/route_check.py
python3 -B benchmarks/v26/semantic.py
python3 -B benchmarks/v26/blind.py evaluate
python3 -B benchmarks/v26/audit.py
node benchmarks/v26/graph-check.mjs
```

Xem bản thử bằng `python3 -m http.server 8026 --bind 127.0.0.1 --directory benchmarks/v26/mvp/app` rồi mở [trang cục bộ](http://127.0.0.1:8026/). Chỉ dùng dữ liệu giả. Bản thử lưu trong hồ sơ trình duyệt của chính địa chỉ đó.
