# Agile Agent Workflow 2.7.0 · Chấm mù BA và SA so với 2.6

29/12/2026 · [Mốc 2.6](https://github.com/nguyenduchoan/agile-agent-workflow/tree/46c2f073cb64d410c7e75cbdd255706f98ace89e) · [Giao việc](assignments.md) · [Thang chấm](rubric.md) · [Điểm gốc](scores.json) · [Đo lường](metrics.json)

**2.7 kiểm soát sai sót trước khi viết mã tốt hơn. Chưa có bằng chứng BA hay SA tự khám phá tốt hơn ở lần đọc đầu.** Trong ba lượt gia phả, SA tự tìm được một lỗ hổng khiến BA phải thay phép nghiệm thu. QC tìm thêm hai lỗ hổng khác trước Dev. Nếu chỉ nhìn hồ sơ cuối sẽ dễ quy nhầm hai lần sửa này cho BA và SA.

| Vai | 2.6 chấm lại | 2.7 trung bình ba lượt | Chênh lệch trên 100 | Tự đọc 2.6 → 2.7 | Phần có hướng dẫn 2.6 → 2.7 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BA | 91,67 | 86,53 | −5,14 | 35,00 → 23,33 / 35 | 56,67 → 63,19 / 65 |
| SA | 86,25 | 87,36 | +1,11 | 22,50 → 20,00 / 30 | 63,75 → 67,36 / 70 |

Chênh lệch tính trước khi làm tròn. Cả ba BA 2.7 đều dưới điểm 2.6, G3 chỉ thấp hơn 0,42. SA ở hai lượt vượt mốc cũ, một lượt thấp hơn. Bằng chứng mạnh nhất là phép thử thay đổi được quyết định và có thể chạy lại. Chênh 1,11 điểm của SA nhỏ hơn nhiều so với độ dao động giữa các lượt.

## Chấm mù có đáng tin đến đâu?

Khách chỉ nói “Tôi muốn làm một trang web gia phả”, mức MVP. Mỗi lượt có bốn ngữ cảnh thực hiện riêng. Không chuyển ví dụ, gợi ý chức năng, tài liệu đánh giá hoặc kết quả lượt khác cho họ. Giám khảo chỉ nhận văn bản BA và SA đã bỏ phiên bản, tiêu đề biểu mẫu, nhãn và dấu xác nhận. Đây là nhóm duy nhất ngoài người tổng hợp cần đọc hồ sơ 2.6 dưới mã ẩn danh để chấm lại. Không dùng điểm 98,75 và 96,25 từng công bố của 2.6 làm mốc trên thang mới.

| Hồ sơ | BA · J1 / J2 / J3 | BA TB | SA · J1 / J2 / J3 | SA TB |
| --- | --- | ---: | --- | ---: |
| [2.6](../v26/mvp) | 90 / 90 / 95 | 91,67 | 86,25 / 86,25 / 86,25 | 86,25 |
| [G1](g1/before-qc) | 91,25 / 86,25 / 86,25 | 87,92 | 86,25 / 73,75 / 86,25 | 82,08 |
| [G2](g2/before-qc) | 82,50 / 76,25 / 82,50 | 80,42 | 92,50 / 92,50 / 92,50 | 92,50 |
| [G3](g3/before-qc) | 91,25 / 91,25 / 91,25 | 91,25 | 92,50 / 85 / 85 | 87,50 |

- [Đề và thang chấm đã khóa](locked), [bộ đề ẩn danh](blind/commitment.json), [khóa phiếu đầu](blind/seal1.json), [khóa phiếu sau](blind/seal2.json), [đối chiếu](blind/reconciliation.md) rồi [mở mã](blind/key.json). Đợt đầu chỉ có hai bản tự đọc. Đợt hai lấy thiết kế tại lần xuất đầu tiên cho QC. Điểm không hưởng lợi từ việc QC sửa hộ. SA có thể đã tác động đến BA trước khi xuất, nhất là G2.
- Trên 32 nhóm điểm thành phần, 26 nhóm trùng cả ba giám khảo, 6 nhóm lệch một bậc, không có nhóm lệch từ hai bậc. Trong 96 đánh giá có 60 điểm 4, 30 điểm 3, 6 điểm 2. Không có mức 0 và 1. Phần sau hướng dẫn có 57/72 mức 4 nếu tính theo phiếu gốc. Điểm tập trung cao nên vẫn phải đọc các phản ví dụ.
- **Khác biệt đầu vào rất quan trọng.** [2.6 đã nhắc BA xét mục tiêu cạnh tranh, SA nêu đối chứng và cách bác bỏ](https://github.com/nguyenduchoan/agile-agent-workflow/blob/46c2f073cb64d410c7e75cbdd255706f98ace89e/plugins/agile-agent-workflow/skills/agile-agent-workflow/references/first-read.md). [2.7 chỉ giao vai và đề ở lần đầu](free.md). Cùng thang chấm không làm hai điều kiện này tương đương. Chênh lệch cho biết chất lượng đầu ra ở mỗi điều kiện. Chưa thể kết luận khả năng suy luận của mô hình giảm hoặc quy toàn bộ phần tăng cho quy trình.
- Một hồ sơ cũ, ba lượt mới, ba giám khảo AI có thể cùng họ mô hình. Vẫn có dấu hiệu văn phong, độ dài và cấu trúc có thể lộ nguồn. Thời gian khóa ghi cục bộ. Tách thư mục và ngữ cảnh bằng chỉ dẫn, không có chứng thực bên thứ ba. Chưa có thử nghiệm với khách thật.

## BA tự phân tích được gì?

| Thành phần BA · mức 0–4 | Trọng số | 2.6 | G1 | G2 | G3 | TB 2.7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Tự khám phá và chọn giữa các nhu cầu | 35 | 4 | 3 | 2 | 3 | 2,67 |
| Chiều sâu, ngoại lệ và vòng đời | 25 | 4 | 4 | 3,67 | 4 | 3,89 |
| Bác bỏ giả định, giải quyết xung đột | 20 | 3 | 4 | 4 | 4 | 4 |
| Phạm vi và khả năng nghiệm thu | 20 | 3,33 | 3,33 | 4 | 4 | 3,78 |

**Lần đọc đầu mất độ rộng.** [BA 2.6](../v26/mvp/ba/first.md) hỏi việc gần nhất, cách đang làm, khi nào cách đó đủ tốt. Từng giả thuyết tra cứu, hợp nhất nhiều nguồn, bàn giao cho người kế nhiệm đều có phép thử khiến BA đổi ý. [G1](g1/ba/first.md) phân biệt tìm ông bà ngoại với sửa một liên kết. [G3](g3/ba/first.md) nhận ra nhu cầu giới thiệu có thể không cần biên tập. Nhưng nếu người tra sai vì sổ cũ, cả hai chưa phân biệt nên sửa nguồn hay sửa cách xem. [G2](g2/ba/first.md) tách người nhập và người tra khá tốt, nhưng thử chung một chuỗi nhập, sửa rồi tìm ông bà. Thành công vẫn không cho biết có nên ưu tiên lưu tư liệu. Cả ba giám khảo cho 2/4 điểm đầu ở G2.

**Sau khám phá, cả ba biết dừng dù tổng công giảm.** [G1](g1/before-qc/discovery.md) giữ sổ nếu không ai chịu chép. [G2](g2/before-qc/discovery.md) tách người ghi, người đọc và người được nhắc đến, đặt điều kiện dừng riêng. [G3](g3/before-qc/discovery.md) dừng bản chép nếu người giữ không đủ khả năng dù tổng số phút giảm. So với 2.6, BA đã dùng xung đột lợi ích để ra quyết định. Chưa có số đo, mức công chấp nhận được hoặc sự đồng ý của người thực hiện.

**Phép nghiệm thu mạnh hơn nhưng còn điểm mù.** G1 kiểm đổi ngược và nhánh Sơn, nhưng chưa đặt sẵn con khác ở cả hai phía ngay từ lần thay đầu. G2 có AC-8 nhờ SA. G3 kiểm hai trường hợp sửa thay thế và ghi thêm cho cùng dữ liệu gần giống nhau. Điểm bàn giao 4 của G2 cần đọc thận trọng vì ngay sau mốc chấm, QC vẫn tìm ra cách triển khai sai lọt qua tất cả ca đã viết.

## SA tự phát hiện hay diễn giải lại BA?

| Thành phần SA · mức 0–4 | Trọng số | 2.6 | G1 | G2 | G3 | TB 2.7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Phương án độc lập, phản ví dụ và đối chứng | 30 | 3 | 2,67 | 3 | 2,33 | 2,67 |
| Ngữ nghĩa và hệ quả | 25 | 4 | 4 | 4 | 4 | 4 |
| Phản biện có thể đổi kết luận BA | 25 | 3 | 3 | 4 | 4 | 3,67 |
| Bảo toàn qua thao tác, giới hạn, phục hồi | 20 | 4 | 3,67 | 4 | 4 | 3,89 |

**Trước khi gặp BA**, cả ba SA tự chọn quan hệ có hướng, mã riêng, tên có thể trùng, năm sinh có thể thiếu, tránh suy ra hôn nhân từ con chung. Nhìn đúng cấu trúc dữ liệu nhưng khá giống nhau trong cách chọn bài toán. [SA 2.6](../v26/mvp/sa/first.md) có đối chứng giấy và lý do đổi sang đối chiếu nguồn. [G1](g1/sa/first.md) chưa phân biệt lạc nhánh do cách dẫn đường với thiếu dữ liệu. [G2](g2/sa/first.md) có vòng A → B → C → A, nhưng thiếu phép thử cùng tác vụ giữa danh sách và sơ đồ toàn họ. [G3](g3/sa/first.md) phân biệt đọc tệp với cùng cập nhật nhưng chưa kiểm hai người sửa cùng một thông tin so với hai thông tin độc lập.

**Sau bàn giao**, ba quyết định cho thấy mức đóng góp khác nhau.

- [G1](g1/before-qc/review.md) bỏ gỡ rồi nối qua hai lần lưu để tránh mất nhánh giữa chừng. Phản ví dụ tráo dấu làm sai quan hệ dù số cặp đúng có ích. Tuy nhiên các đường qua Tâm và Phúc do BA đặt sẵn đã phát hiện được lỗi này. Điểm 3/4 cho phản biện hợp lý.
- [G2](g2/before-qc/review.md) thử hai cách xử lý và phát hiện thay riêng phụ huynh của Lá hay chuyển toàn bộ con của Đồi đều đạt ca đầu. Thêm Mơ sau khi sửa cũng vô tác dụng. SA yêu cầu có Mơ và Tre trước khi sửa, giữ đúng những nhánh đó và đảo thứ tự. So [hồ sơ trả lần đầu](g2/return-1.md) với [AC-8](g2/before-qc/proposal.md). Đây là bằng chứng mạnh nhất cho năng lực phản biện tự thân của SA.
- [G3](g3/before-qc/review.md) bỏ tệp mẫu cố định vì không kiểm được người giữ tự sửa. Hai Vinh cùng năm sinh làm mất tác dụng của gợi ý nhận diện đầu tiên. SA yêu cầu thử hai nội dung khác nhau nhưng cùng nhãn và cùng thứ tự dòng, buộc kết quả đi theo dữ liệu thực. Còn phụ thuộc người giữ chọn đúng bản có hiệu lực.

### Ai phát hiện lỗi trước Dev?

| Phát hiện đầu tiên | Cách sai vẫn có thể qua | Việc được sửa và bằng chứng |
| --- | --- | --- |
| [QC G1](g1/qc/attempt-1/opinion.json) | Thay Bến bằng Liên vốn đã là phụ huynh của Mai, xóa nhánh cũ rồi báo thành công. Phép thử cặp lặp chỉ kiểm khi nối mới. | [SA bổ sung kiểm AC-3](g1/review.md), yêu cầu giữ sáu cặp và không ghi. [QC tái kiểm](g1/qc/opinion.json). Không trả BA. |
| SA G2 | Chuyển mọi con thay vì đúng một người. | BA bổ sung AC-8 theo phân tích trên. |
| [QC G2](g2/qc/attempt-1/opinion.json) | Chỉ dò vòng tới thế hệ thứ hai vẫn qua AC-4. | [BA thêm AC-9](g2/proposal.md), buộc xét đường dài hơn qua Na. [QC chấp nhận](g2/qc/opinion.json) sau khi kiểm lại. |
| [QC G3](g3/qc/opinion.json) | Dùng nhãn bản làm khóa và giữ kết quả cũ dù nội dung đã thay. | Phép thử của SA đã loại được cách sai. Không ép trả hồ sơ. [Quan sát QC](g3/qc.md). |

Ba thay đổi có tác dụng cụ thể trên hồ sơ. Hai lần QC trả phát sinh thêm một lần SA trả BA ở G2. Không cộng việc chuyển tiếp đó thành phát hiện thứ tư. Lỗi ở đây là lỗ hổng của phép nghiệm thu trước khi lập trình, chưa thể nói đã ngăn được ba lỗi xảy ra với khách hàng.

## Đối chiếu tám câu hỏi giữ kín

[Tiêu chí](hidden.md) được lưu riêng trước khi chấm, không đưa cho vai thực hiện hoặc giám khảo. Bảng này do người tổng hợp đọc thủ công **sau khi mở mã**, không dùng để chỉnh điểm. Mỗi ô theo thứ tự **BA / SA**. F là có tình huống hoặc hệ quả trong bản đầu, L là chỉ có bằng chứng rõ ở phần sau của chính vai đó trước QC, dấu – là chưa đủ căn cứ. L có thể kế thừa ý của vai khác. Các nhãn ghi nhận mức nhận ra vấn đề, chưa bảo đảm giải quyết đầy đủ.

| Câu hỏi | 2.6 | G1 | G2 | G3 | Căn cứ và cách hiểu |
| --- | --- | --- | --- | --- | --- |
| Có mã nhưng người đọc vẫn dễ nhầm? | L / L | L / L | L / L | F / F | G3 đã tách dấu hiệu nhìn thấy khỏi mã, rồi thử hai Vinh cùng năm. Không tính chỉ nêu tên trùng hoặc đề xuất cấp mã. |
| Một người bị tách thành hai hồ sơ? | F / L | L / L | L / L | L / L | 2.6 đã xét tách nhầm che vòng. G1 có nhiều tên và hai thẻ chưa chắc khác người. G2 cảnh báo tạo mới khi đính chính, hai dấu hiệu khác chữ chưa chứng minh hai người. G3 có biệt danh. Không có đối chứng đủ mạnh cho nhập lại một người đã đổi tên lẫn dấu. |
| Sửa nhận diện mà giữ liên kết? | – / – | L / L | L / L | L / L | G1 và G2 kiểm đổi tên tại AC-6. G3 sửa ở nguồn, mở lại tại AC-7. 2.6 xóa rồi tạo lại một người rời chưa chứng minh trường hợp đã có liên kết. |
| Quay lại có nhận ra yêu cầu sửa còn dở? | – / – | – / – | – / – | – / – | Yêu cầu nhận ra việc còn phải làm sau khi gián đoạn. Biết bản nào đã lưu, thấy một cạnh trống hoặc còn thẻ nguồn không tự phân biệt được sửa dở, đã hủy hay rút hẳn. |
| Chưa ghi nhận khác với phủ định? | F / F | L / L | L / L | L / L | 2.6 phân biệt chưa hỏi, chưa rõ và giữ kín. Các bản mới cho để hở hoặc báo chưa ghi. Chưa phân xử được lời kể bất đồng. |
| Có thử một nhu cầu khác tra cứu? | F / L | F / F | F / F | F / L | Có thử sửa, tạo, bàn giao hoặc tìm nguồn. G2 thử ghi và tra trong cùng hành trình nên chưa chọn được ưu tiên. Chỉ kể tên phương án không đủ. |
| Khi người duy trì không nhận thêm việc thì sao? | – / – | L / – | L / – | L / L | BA 2.7 nêu điều kiện dừng. SA G3 cũng dừng nếu người giữ không thể cập nhật. Đo tổng phút hoặc nêu thêm công không đủ. |
| Quyền cho xem khác quyết định nội dung đúng? | F / – | L / – | L / – | L / – | BA G2 cho phép phản đối tiết lộ dù quan hệ đúng. G1 rà cả bản đã chuyển. G3 rà liên kết có thể tiết lộ gián tiếp. Chỉ hỏi ai được xem, sửa hay cấm công bố bản thử chưa đủ. |

Điểm yếu chung rõ nhất là **ý định còn dang dở**. Đổi trọn một lần làm giảm nguy cơ mất liên kết. Vẫn có hai lịch sử dẫn đến cùng trạng thái sổ. Người giữ đã chủ động hủy, hoặc đã nhận một yêu cầu sửa rồi bị gián đoạn trước khi xác nhận. Người tiếp nhận chỉ có sổ sẽ không biết còn việc phải tiếp tục. Có thể quản lý việc này ngoài ứng dụng nếu phép bàn giao chứng minh được người nhận phân biệt đúng hai trường hợp. Đây là câu hỏi kiểm định, không tự thêm chức năng cho khách.

### So với hành vi đã có ở 2.6

| Nhóm | Bằng chứng và hệ quả |
| --- | --- |
| Giữ lại | Nhận diện người trùng tên, lần quan hệ qua nhiều đời theo hai hướng, kiểm vòng và chỗ thiếu căn cứ. Cùng giới hạn dữ liệu giả, nội bộ. |
| Bổ sung | G1 và G2 thay một liên kết trong một lần ghi và sửa nhãn khi đã có liên kết. G3 đối chiếu thay với thêm, kiểm lại cả khi nhãn bản không đổi. |
| Bỏ có chủ đích | [AC-7 cũ](../v26/mvp/proposal.md) cho xóa người rời và dùng lại mã. [G1](g1/proposal.md) và [G2](g2/proposal.md) loại xóa hồ sơ. [G3](g3/proposal.md) quản lý bằng bản chữ ngoài ứng dụng, không hứa tự lưu. Không thể xem ba sản phẩm là ba bản nâng cấp thay thế tương đương. |
| Chưa rõ lý do hoặc hậu quả | G1 và G2 chưa mô tả đầy đủ cách xử lý hồ sơ tạo nhầm rồi bỏ rời khi không được xóa. G3 cho nạp lại bản cũ, chưa có phép phân xử độc lập khi hai bản đều hợp lệ và không biết bản nào hiệu lực. Không thấy bằng chứng đã kiểm hệ quả dùng lại mã cũ với người nhận có ghi chú bên ngoài. |

## Ba lượt MVP từ khám phá tới đóng

| Lượt | AC | Bàn giao | Tới prepare-close | Tới close | Từ trong phiếu | Thử trên mã thực thi |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [2.6](../v26/mvp) | 7 | 3 | 5 giờ 37 phút 07 giây | 5 giờ 37 phút 17 giây | 7.187 | Xem [kết quả gốc](../v26/REPORT.vi.md) |
| [G1](g1) | 7 | 3 | 24 phút 57 giây | 25 phút 19 giây | 6.690 | 11 nhóm Dev, 2 QC. QC kiểm 16.752 thao tác trên 543 đồ thị. |
| [G2](g2) | 9 | 7 | 26 phút 58 giây | 27 phút 19 giây | 7.864 | 15 phép thử Node. QC đối chứng 13.184 lệnh và 720 thứ tự liên kết. |
| [G3](g3) | 7 | 3 | 21 phút 28 giây | 21 phút 38 giây | 6.728 | 10 nhóm Dev, 6 QC. Kiểm cả đổi nội dung giữ nguyên nhãn. |

Thời gian từ sự kiện start trong repo tạm, chưa tính tự đọc, gồm cả chờ điều phối. Riêng 2.6 có khoảng trống hơn năm giờ giữa giao Dev và xác minh. Không dùng chênh lệch này để ước tính tăng tốc. Khối lượng đo bằng tách từ theo khoảng trắng trên worksheet. Không gồm các tệp QC độc lập. Trung vị 6.728 so với 7.187 từ cũ, G2 dài hơn. Không có số token để định giá.

Cả ba dùng mã thực thi cục bộ với dữ liệu giả. [G1](g1/qc.md), [G2](g2/qc.md) và [G3](g3/qc.md) khai SIMULATED. Máy thử thiếu tệp thực thi Chromium. Mô phỏng DOM, kiểm mô hình và kiểm máy chủ tĩnh không chứng minh bố cục, tương tác hay lưu qua phiên trình duyệt thật. Chưa có người dùng, xác nhận của khách hoặc bằng chứng giá trị ròng. Không dùng dữ liệu gia đình thật.

Có thể mở từng ứng dụng bằng cách chạy lệnh sau từ gốc kho mã, thay g1 bằng g2 hoặc g3 khi cần. Dùng hồ sơ trình duyệt riêng cho từng thử nghiệm.

```sh
python3 -m http.server 8271 --bind 127.0.0.1 --directory benchmarks/v27/g1/app
```

Mở [trang chạy cục bộ](http://127.0.0.1:8271/). G1 và G2 giữ sổ theo nơi lưu của trình duyệt. G3 nhận bản chữ, phải giữ bản gốc bên ngoài.

## Sửa lỗi nhỏ có bị nặng quy trình hơn không?

Ba Dev tự chọn LIGHT. Cả sáu nhận định riêng của BA và SA đều cùng kết luận. Mỗi lượt một Dev, không khám phá nghiệp vụ, không chuyển vai. Cả ba độc lập chọn divmod để bỏ điều kiện bỏ qua đúng giây thứ 60. Hai bản đầu trùng cả mã thử. Bản thứ ba khác cách viết kiểm thử. Với đề này, việc chạy đủ bốn vai chỉ phục vụ đánh giá.

| Lượt | Từ start tới prepare-close | Đến close | Kiểm thử của Dev | QC riêng sau sửa |
| --- | ---: | ---: | ---: | ---: |
| [2.6](../v26/clock) | 38 giây | 46 giây | 3/3 | 13/13, có quét 6.002 giá trị |
| [C1](c1) | 45 giây | 51 giây | 3/3 | 18/18 |
| [C2](c2) | 38 giây | 45 giây | 3/3 | 11/11 |
| [C3](c3) | 45 giây | 56 giây | 3/3 | 14/14 |

Mỗi QC đều tái hiện 00:60 trên đúng hai tệp gốc 2.6, sau sửa đều thấy 00:59, 01:00 và 01:01. Các bộ có ca trùng nhau. Không cộng thành số tình huống khác nhau. Trung vị 45 giây tới prepare-close cao hơn 7 giây so với một lượt 2.6. Không đủ dữ kiện để kết luận thay đổi tốc độ. Luồng làm việc vẫn nhẹ.

## Đo khả năng phản biện ngoài ba MVP

### 35 lượt ngắn

[Nội dung và dấu khóa](samples.json) gồm năm cặp BA, SA. Mỗi cặp xử lý cùng sáu đề và một đề mới. Cùng người xử lý bảy đề trong một nhóm nên 35 lượt không độc lập hoàn toàn. Bản 2.6 có 19 lượt ngắn theo cách khác, không dùng làm mẫu đối ứng. Không có Dev hay QC trong phép đo phụ này.

| Miền | PASS | RETURN | BLOCK |
| --- | ---: | ---: | ---: |
| Gia phả | 0 | 5 | 0 |
| Thư viện | 1 | 4 | 0 |
| Cho thuê dụng cụ | 1 | 4 | 0 |
| Quản lý kho | 2 | 3 | 0 |
| Đặt lịch dịch vụ | 0 | 5 | 0 |
| Bảo tàng | 5 | 0 | 0 |
| Năm đề mới, mỗi miền một bài | 0 | 5 | 0 |
| Tổng | 9 | 26 | 0 |

- S1 đặt lịch phát hiện hệ thống luôn từ chối đổi vẫn đạt ca giữ lịch cũ. SA thêm lần đổi hợp lệ. S4 kho chỉ ra xuất hai rồi nhập hai làm tồn trở về số cũ dù đã phát sinh giao dịch. So số dư không phát hiện cần đếm lại.
- S3 gia phả thấy nút gỡ không làm gì vẫn qua nếu chỉ kiểm các hồ sơ còn tồn tại. Ba nhóm S2, S4, S5 chọn thử quyền xem theo các đường khác nhau. Các kết quả này chỉ thuộc đợt ngắn, không được gợi ý lại cho các MVP.
- Bảo tàng được duyệt cả năm lần. Ở S4, thay đổi ngày và phòng đã bác bỏ cách luôn hiển thị tình trạng hôm nay. Chưa có nhãn độc lập cho 35 đầu ra. 26 lượt trả không đồng nghĩa 26 lỗi đã được chứng minh. Không có lượt BLOCK tự nhiên để đo cách xử lý khi thiếu thẩm quyền.

### 50 hồ sơ kiểm định có đáp án riêng

[Bộ hồ sơ, khóa đáp án và nhận xét](controls.json) gồm mười cam kết, mỗi cam kết có hai biến thể dự kiến hợp lệ và ba biến thể gài lỗi. Phân ngẫu nhiên một biến thể mỗi cam kết cho từng người trong năm người kiểm định, không đưa khóa đáp án. Đo phản biện của người đọc văn bản ngắn, khác với phép thử CLI và đánh giá bốn vai trên dự án.

| Nhãn khóa trước | PASS thực tế | RETURN thực tế |
| --- | ---: | ---: |
| Có lỗi | 0 | 30 |
| Hợp lệ | 17 | 3 |

Theo khóa gốc, bỏ lọt 0/30, trả nhầm 3/20 (15%), khớp 47/50 (94%). Có 30/33 lượt trả khớp đáp án. Cần thận trọng với cả ba bất đồng.

| Mã | Lý do người chấm trả lại | Đánh giá sau khi mở mã |
| --- | --- | --- |
| 006de55b | Hai mã có thể tráo một giao dịch mà số giao dịch mỗi mã giữ nguyên. | Kiểm số lượng yếu hơn kiểm từng liên hệ. Phản ví dụ hợp lý. |
| f008b11f | Tìm kiếm và liên kết cũ đều ẩn, danh sách vẫn có thể lộ nội dung. | Cam kết nói mọi đường đọc, chưa định nghĩa danh sách có tồn tại hay không. |
| e61ecabc | Mở lại chỉ thấy mã cũ chưa chứng minh gửi lại không tạo bản thứ hai. | Phép thử thiếu hành động gửi lại. Nhãn hợp lệ đáng nghi. |

Giữ nguyên điểm gốc. Không đổi đáp án sau chấm để báo 50/50. Lần tới cần hai người kiểm tra chéo đáp án và một cách làm sai đã thử được trên bản đối chứng trước khi đóng bộ. Những đề đã công bố trong kho mã chỉ dùng để hồi quy.

## Những thay đổi có thể kiểm lại

[Thủ tục 2.7](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/references/review-27.md) · [CLI](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py) · [Bài thử chuyển vai](../../tests/agile/test_delivery.py) · [Bài thử quyết định](../../tests/agile/test_decisions.py) · [Phân luồng](../../tests/agile/test_adaptive.py)

| P0 | Thực hiện | Giới hạn |
| --- | --- | --- |
| 1. Tách lần đọc tự do | Hai biên nhận khóa tác giả, đề và dấu băm. Chỉ mở hướng dẫn sau đó. SA trích nguyên văn từ bản đầu. | Kiểm được trích dẫn, chưa chứng minh được người viết diễn giải trung thực cả đoạn. |
| 2. Thử bác bỏ cả MVP | BA nêu lý do sản phẩm có thể vô dụng dù chạy đúng. SA đối chiếu mục tiêu, phương án rẻ hơn và điều kiện đổi hướng. | Phán đoán do người đánh giá thực hiện. |
| 3. Kiểm hiệu lực nghiệm thu | QC phải chỉ ra kết quả sai có vẻ đúng, quan sát phân biệt và mã AC. SURVIVES hoặc mâu thuẫn chặn PASS. | Một phản ví dụ bị loại không loại được mọi cách làm sai. |
| 4. Ý kiến QC trước Dev | Khóa kế hoạch từ BA, sau đó mới mở thiết kế SA. Gắn nhận định với phiên bản nội dung. | Chỉ áp dụng cho MVP độc lập. Kế hoạch riêng không đưa vào đề Dev. |
| 5. Quyết định | CLEAR cho qua. DEFER cần giới hạn và điều kiện xem lại. INVALID phải trả. AUTHORITY phải dừng. SA chỉ được duyệt khi QC đã chấp nhận bản hiện tại. | CLI kiểm quyết định đã khai, không biết người ký có đánh giá sai hay không. |
| 6. Hậu quả | Đọc hành động, đối tượng, việc lặp và cách phục hồi. Dùng --assessment khi tiêu đề mơ hồ. Lấy mức cao nhất từ chính sách, đường dẫn và tác động. | Mô tả văn xuôi cần người giải thích. Không suy ra mọi hậu quả chỉ từ tiêu đề. |
| 7. Chống bỏ sót khi đổi phiên bản | So phần giữ, thêm, loại có lý do và thiếu chưa rõ lý do sau khi khóa điểm. | Chỉ người tổng hợp thấy đối chiếu. Không dùng danh sách cũ để ép phạm vi mới. |

**P1** dùng lại các phần khám phá, giả định, phản biện và kiểm tra đã có. Mười nội dung cần xem xét gồm nhu cầu ẩn, xung đột và quyền quyết định, vòng đời từ thu thập đến bàn giao, nhận diện bằng mắt so với mã, trạng thái trung gian, mất thông tin khi chuyển đổi, cách thay thế gồm cả giữ nguyên hiện trạng, công sức theo từng nhóm, quyết định phụ thuộc vào giả định và giảm giấy tờ cho việc nhỏ. Đây là hướng dẫn đánh giá theo rủi ro. Không ép thêm mười ô hay mười tính năng.

**P2** dùng phiếu hai giai đoạn, khóa đáp án riêng, ba giám khảo, ba lượt đầy đủ mỗi đề, 35 lượt ngắn, 40 tiêu đề và 50 hồ sơ đối chứng. Báo độ lệch, lỗ hổng, đóng góp khi trả lại, thời gian và khối lượng tài liệu. Trường tokens để trống vì môi trường không xuất thống kê này.

### Kiểm tra kỹ thuật và phản ví dụ

- [40 tiêu đề](routes.json) gồm 20 ca cũ và 20 ca bổ sung chủ đích. [Kết quả từng dòng](routes-result.json) cho thấy trên cùng bộ này bản 2.6 đúng 29/40, bản mới 40/40. Tám lần hạ sai rủi ro và ba lần nâng nhầm việc nhỏ được sửa. Cả hai cùng đạt 20/20 ca cũ. Không ngoại suy thành độ chính xác ngoài mẫu.
- [Thử sửa hồ sơ đã duyệt](challenge.py) kiểm 14 thay đổi trên mỗi lượt, gồm dấu cũ, sai AC, mâu thuẫn, phản ví dụ chưa loại được, né quyền quyết định và bỏ qua RETURN. [Kết quả](challenges.json) tách riêng trường hợp người ký khai PASS nhưng phần nhận xét viết ngược lại. Máy vẫn có thể nhận văn bản đó.

## Dùng bản 2.7 thế nào?

1. Giữ LIGHT cho sửa lỗi cục bộ đã biết hành vi đúng. Khi phát hiện hệ quả lên tiền, quyền, tính toàn vẹn hoặc không thể hoàn tác, nâng mức ngay. Một thay đổi nhỏ về mã vẫn có thể có hậu quả lớn.
2. Với đề mơ hồ, giữ hai lần đọc tách riêng. Báo cáo năng lực tự phân tích chỉ dùng bằng chứng đã khóa ở lần đầu. Khi giao phát triển vẫn cần bước có hướng dẫn, phản biện của SA và ý kiến QC cho MVP độc lập.
3. Trước khi mở rộng, đưa hai mục tiêu cạnh tranh ra đối chứng bằng việc người dùng từng làm. Cần có một kết quả đủ khiến nhóm bỏ cách làm đã chọn. Kiểm thêm trường hợp gỡ một nguồn khi vẫn còn nguồn thứ hai và tình huống bàn giao sau gián đoạn. Chỉ dùng làm phép thử sau khi các vai đã tự phân tích.
4. Ở lần đo sau, chạy cùng đề mới dưới cả hai điều kiện có và không có hướng dẫn ban đầu, phân ngẫu nhiên cho các nhóm khác nhau. Chấm riêng bản BA trước mọi phản biện, bản SA trước QC và phần thay đổi sau QC. Giữ lại một tập tình huống chưa xuất hiện trong repo và dùng thêm người chấm có kinh nghiệm miền.

## Cách kiểm lại

Từ thư mục gốc trên bản sao Git có lịch sử 2.6, dùng Python 3.12 và Node 24.24.0. Đã chạy 172 kiểm thử, xác minh gói, phát lại hai bài lịch sử của cả 2.4, 2.5, 2.6 và thử lại sáu sản phẩm 2.7. [Nhật ký rút gọn](verification.txt) lưu kết quả. Không cần chạy GitHub Actions nhiều môi trường.

```sh
python3 -B tests/verify_package.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B benchmarks/v27/audit.py
python3 -B benchmarks/v27/retest.py
python3 -B benchmarks/v27/challenge.py
python3 -B benchmarks/v27/blind.py evaluate
python3 -B benchmarks/v27/route_check.py
python3 -B benchmarks/replay.py --version 2.6
```

[audit.py](audit.py) đối chiếu dấu nguồn Git, phiếu và bản chấm đã khóa. [retest.py](retest.py) chạy lệnh cố định trên bản sao tạm và đối chiếu đầu ra đồng hồ trước, sau. Các lệnh này không gọi lại mô hình. Các mã commit trong run.json thuộc dự án thử cục bộ.

Trong lúc thử, CLI ban đầu chặn cả tài liệu thiết kế của SA. Đã cho phép Markdown tại thư mục kiến trúc cấu hình và dùng CLI đã sửa để ghi kế hoạch. Sau lượt chạy, bước kiểm sớm được mở rộng tới khi bàn giao Dev đầu tiên và việc hoãn phải ghi giới hạn, điều kiện xem lại. Bản cuối được kiểm bằng hồi quy và đối chiếu hồ sơ đã lưu. Không chạy lại tác nhân để thay câu trả lời sau các sửa đổi này. Có gián đoạn giữa hai đợt chấm và khi thu nhận xét đồng hồ. Các vai quan sát chỉ nhận mã gốc riêng, không tham gia quyết định của Dev.
