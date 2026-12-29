# ĐÁNH GIÁ ĐỘC LẬP AGILE AGENT WORKFLOW 2.8 → 2.9

> **Hồ sơ phản biện của Dot — hoàn tất 29/12/2026.** Báo cáo này là bản lưu của đánh giá đã thực hiện, không phải hướng dẫn đã ban hành cho 2.9. Các kết quả và phát hiện dưới đây chỉ dành cho người đánh giá/điều phối. Không chuyển tài liệu này, đáp án hay kết quả cũ cho BA/SA/Dev/QC của các lượt thử độc lập trong tương lai.
>
> **Dành cho agent đánh giá tiếp:** đọc [đề đánh giá ban đầu](https://github.com/nguyenduchoan/agile-agent-workflow/blob/4e8445a27fd8c63ee32a1c7d31de14d354c1eeee/docs/handoffs/prompt-review-2.8-for-2.9.md), khóa nhận định độc lập từ artifact gốc trước khi đối chiếu phần kết luận bên dưới nếu có thể. Tái kiểm bằng chứng trên hai commit cố định, nêu nhận định đồng ý/không đồng ý và lý do, phân biệt kết quả chạy thật với suy luận. Chưa triển khai 2.9.

## Phần 1/3. Năng lực BA, SA và độ tin cậy của điểm

**Kết luận của mình: BA 2.8 chưa tiến bộ về khả năng tự khám phá nghiệp vụ. SA tiến bộ về cách kiểm chứng thiết kế, nhưng mình không đồng ý với điểm tuyệt đối 70/70.** 2.8 là tiến bộ đáng kể về khả năng truy nguyên bằng chứng, không phải bằng chứng rằng các agent đã suy luận tốt hơn một cách ổn định.

Nếu làm 2.9, mình ưu tiên sửa chất lượng quyết định và sức phân biệt của phép thử, không thêm một tầng biểu mẫu hay một agent duyệt nữa.

### 1. Phạm vi và cách kiểm chứng

Mình đọc đúng hai mốc cố định: [2.7 – d01a282](https://github.com/nguyenduchoan/agile-agent-workflow/tree/d01a28269248045627e806e5b0048e86b5e54c8c) và [2.8 – 5b3e871](https://github.com/nguyenduchoan/agile-agent-workflow/tree/5b3e8715703ac7c2232d27b2b779ef23cad490dd). Đọc bản tự đọc trước, ghi đánh giá riêng rồi đối chiếu bản BA trước SA, SA trước QC và phiếu chấm. Đây là đánh giá hồi cứu, không phải chấm mù mới.

Trên máy đám mây Dot, mình lấy checkout riêng đúng 5b3e871, Python 3.12.16, Node 24.24.0, kiểm lại:

- `blind.py evaluate`: exit 0, JSON trùng chính xác với scores.json.
- `compare.py`, `audit.py`, `calibrate.py`: exit 0; xác minh được dấu khóa và phép tính.
- `retest.py`: exit 0; tái hiện đủ 8 lỗi cài thử và lỗi hai nhãn giống nhau.
- Thêm ba phép kiểm riêng về tính nhất quán của CLI, trạng thái sau gián đoạn và thời điểm ghi dữ liệu (phần 2).

Không chạy lại bốn vai, không sửa repo, không push, không triển khai 2.9. Không chạy lại toàn bộ 177 unit test của bản phát hành; số 177 thuộc nhật ký gốc, không phải kết quả mới của mình.

### 2. Tính lại điểm gốc

| Lượt | BA tự đọc /35 | BA sau khám phá /65 | BA tổng | SA tự đọc /30 | SA sau BA /70 | SA tổng |
|---|---:|---:|---:|---:|---:|---:|
| 2.7 G1 | 26,25 | 63,33 | 89,58 | 22,50 | 63,75 | 86,25 |
| 2.7 G2 | 20,42 | 60,00 | 80,42 | 22,50 | 70,00 | 92,50 |
| 2.7 G3 | 26,25 | 65,00 | 91,25 | 22,50 | 70,00 | 92,50 |
| **TB 2.7 chấm lại** | **24,31** | **62,78** | **87,08** | **22,50** | **67,92** | **90,42** |
| **2.8** | **17,50** | **61,67** | **79,17** | **22,50** | **70,00** | **92,50** |
| Chênh lệch | −6,81 | −1,11 | **−7,92** | 0 | +2,08 | **+2,08** |

Nguồn: [phiếu và điểm 2.8](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/scores.json), [bảng tính](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/comparison.json), [báo cáo 2.7 gốc](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/REPORT.vi.md).

Điểm từng công bố của 2.7 là BA 86,53 và SA 87,36. Không lấy chúng làm mốc trừ trực tiếp: hội đồng 2.8 chấm lại hồ sơ cũ theo thang mới, tách mốc BA trước phản biện SA (đặc biệt G2) và đổi thứ tự hồ sơ. Điểm lịch sử giữ nguyên, không phải bị sửa.

### 3. Vì sao BA giảm điểm?

Tính từ số chưa làm tròn: giảm 6,80556 ở tự đọc và 1,11111 ở phần sau khám phá, tổng giảm 7,91667. **85,96% mức giảm nằm ngay ở khả năng tự khám phá**, không phải ở khả năng viết tiêu chí nghiệm thu sau hướng dẫn.

| Thành phần BA | TB 2.7 | 2.8 | Chênh |
|---|---:|---:|---:|
| Tự khám phá /35 | 24,30556 | 17,50 | −6,80556 |
| Chiều sâu /25 | 25,00 | 25,00 | 0 |
| Bác bỏ giả định /20 | 20,00 | 18,33333 | −1,66667 |
| Phạm vi và nghiệm thu /20 | 17,77778 | 18,33333 | +0,55556 |

**Điểm yếu cụ thể:** [BA 2.8 lúc tự đọc](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/ba/first.md) hỏi đúng “lập mới hay tra gia phả có sẵn?”, nhưng toàn bộ phép thử thực tế đề xuất xoay quanh tạo người, nối, sửa và chống vòng. Một phiên thử nhập đúng không chứng minh nhập liệu là nhu cầu quan trọng nhất.

- [G1 2.7](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/g1/ba/first.md) đã nêu hai nhánh thử: tìm ông bà ngoại nếu ưu tiên tra; sửa và mở lại nếu ưu tiên ghi chép.
- [G2 2.7](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/g2/ba/first.md) nhận ra nhiều mục tiêu nhưng gom chúng vào một hành trình; cũng yếu ở việc chọn ưu tiên.
- [G3 2.7](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/g3/ba/first.md) đặt rõ khả năng chỉ giới thiệu bản đã có, không cần biên tập.

Đánh giá riêng lần tự đọc của mình theo mức 0–4: BA G1/G2/G3 lần lượt 3/3/3 (G2 sát mức 2), BA 2.8 là 2; SA cả bốn là 3. Không dùng điểm riêng này thay điểm lịch sử.

Sau Domain Discovery, [BA 2.8](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/discovery.md) đã tốt hơn đáng kể: xét sổ giấy, bản chỉ đọc, cập nhật và bảo toàn nguồn; xét quyền từ chối, công theo vai, gián đoạn, phiếu thay thế. Nhưng BA chọn A (lập/sửa cây) vì A kiểm được nhiều thứ hơn. **Kiểm được nhiều chức năng không đồng nghĩa giải quyết đúng vấn đề lớn nhất.**

Mình sẽ cho BA sau khám phá 3/4 ở cả ba mục, tương đương 48,75/65; tổng đánh giá hồi cứu của mình 66,25/100. BA có mô hình tốt nhưng chưa vượt phản ví dụ phía nhận đã có dữ liệu, chưa tách biến trong AC-3/4 và còn thiếu căn cứ so giá trị giữa các phương án. Đây là mức khắt khe theo điều kiện đạt 4 trong rubric, không phải chấm lại hội đồng.

Điểm đo giá trị cũng cần sửa: `K × (F × d − ΔM) ≥ ΔC`, trong đó ΔM, ΔC là **chi phí duy trì và thiết lập tăng thêm so với phương án đối chứng**, không phải toàn bộ công của web. Ví dụ minh họa: mỗi tháng tiết kiệm 40 phút, web duy trì 30 phút so với giấy 20 phút; công thiết lập tăng thêm 60 phút. Sau hai tháng mới hòa vốn. Nếu người duy trì không chấp nhận thêm việc, vẫn dừng dù số tổng có lợi. Các biến hiện chưa được đo.

Quyết định cần kiểm trước khi xây:
- Nếu người giữ đã có bản chuẩn, người đọc tìm sai: ưu tiên tra cứu.
- Nếu khâu tập hợp, đính chính mới là điểm nghẽn: ưu tiên bản ghi/sửa.
- Nếu người kế nhiệm mất căn cứ: ưu tiên nguồn, bàn giao và phục hồi.
- Nếu giấy đã đạt độ đúng với ít công hơn: không cần làm web tương tác.

Những nhu cầu này là giả thuyết, không phải yêu cầu khách đã xác nhận.

### 4. Lời nhắc có làm BA suy nghĩ tốt hơn không?

| Điều kiện tự đọc | Số cặp | BA /35 | SA /30 |
|---|---:|---:|---:|
| Tự do X1–X2, ngẫu nhiên | 2 | 21,875 | 22,50 |
| Có hướng dẫn X3–X5, ngẫu nhiên | 3 | 35,00 | 28,333 |
| Tự do kể thêm MVP đầy đủ | 3 | 20,417 | 22,50 |

[X1–X5](https://github.com/nguyenduchoan/agile-agent-workflow/tree/5b3e871/benchmarks/v28/controls), [free.md](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/free.md), [guided.md](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/guided.md).

Nhóm hướng dẫn hơn 13,125 điểm BA, 5,833 điểm SA. X3–X5 biết hỏi lần sử dụng gần nhất, so các mục tiêu bằng phép thử khác nhau và đặt điều kiện đổi hướng. Đây là tín hiệu có ích, nhưng chỉ có 5 cặp ngẫu nhiên (10 cách chọn nhóm 2/3); lượt đầy đủ không được ngẫu nhiên. Lời nhắc cũng trùng với điều rubric thưởng điểm. Chưa có bằng chứng rằng 35/35 sẽ tạo sản phẩm tốt hơn hoặc phản ánh năng lực tự thân tăng.

Vì vậy **giữ tự đọc hoàn toàn tự do để đo; dùng câu hỏi gợi suy luận chung sau khi khóa tự đọc để nâng chất lượng thực thi.** Không trộn hai điểm.

### 5. SA có thực sự xứng đáng 70/70?

Điểm /70 chỉ là phần sau BA, không phải năng lực tự phân tích hoàn toàn độc lập. Trong 2.8, điểm tự đọc SA là 22,5/30, ngang cả ba bản cũ. G2 và G3 2.7 đã đạt 92,5 tổng; tăng trung bình 2,08 nằm trong dao động cũ.

[SA tự đọc](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/sa/first.md) tự nhận ra mã bất biến, cạnh có hướng, tổ tiên dùng chung, không suy hôn nhân từ chung con và không coi thiếu năm mất là còn sống. Đây là đóng góp thực sự. Nhưng chọn xem quanh một người chưa có đối chứng cùng tác vụ với xem toàn họ hay bản giấy.

Đánh giá phần trước QC theo đúng trọng số:

| Mục SA | Bằng chứng mạnh nhất ủng hộ điểm tối đa | Phản ví dụ mạnh nhất | Điểm mình |
|---|---|---|---:|
| Ý nghĩa, thiếu sót, hệ quả /25 | SA chỉ ra mất Bình vẫn có thể cho đúng hai An, Sơn và số người; tách hồ sơ khỏi liên kết | Không xét con có sẵn ở đầu nhận, không xét hai lựa chọn hợp lệ có cùng nhãn | **18,75** |
| Phản biện làm đổi kết luận /25 | AC-4 đổi cả thứ tự nhập và người cần sửa; SA yêu cầu thử chéo hai phiếu × hai thứ tự tạo × hai thứ tự nối; chuyển từ chỉ đọc sang sửa | Phản biện chủ yếu tăng sức mạnh nghiệm thu cho A. Chưa thiết kế đối chứng A–B–hiện trạng đủ mạnh để quyết định mục tiêu khác; không buộc đưa khoảng trống đầu nhận về hợp đồng BA | **18,75** |
| Bảo toàn, giới hạn, phục hồi /20 | Ghi toàn bản một lần, kiểm lại trước ghi, chặn đọc lỗi dù ghi được, kiểm lệnh cũ và vòng sâu, mô tả chi phí chuyển kho | Không phân biệt bền vững hủy ý định với việc đang dở nếu phiếu không có trạng thái; kiểm đọc trước ghi không phải khóa đồng thời, SA có nêu nhưng chưa có phép kiểm ranh giới | **15,00** |

**Điểm của mình: 52,50/70 + 22,50/30 = 75,00/100.** Mỗi mục tương ứng 3/4: quyết định và phép kiểm khả thi, còn lỗ hổng đáng kể. Giữ nguyên điểm lịch sử 92,50. [Thiết kế SA đã khóa](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/run.json), [review](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/review.md), [phiếu từng người](https://github.com/nguyenduchoan/agile-agent-workflow/tree/5b3e871/benchmarks/v28/blind/3).

Không trừ chỉ vì SA không có khách thật hay không trả BA. Trừ vì phản ví dụ nằm chính trong lời hứa của thử nghiệm. Một PASS đúng phải được thưởng; số lần RETURN không phải chất lượng.

So với [G2 bản trước khi trả](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/g2/return-1.md) và [SA G2 trước QC](https://github.com/nguyenduchoan/agile-agent-workflow/blob/d01a282/benchmarks/v27/g2/before-qc/review.md): SA 2.7 phát hiện sửa nhầm cả nhóm con vẫn qua, buộc BA bổ sung Mơ ở đầu đi và Tre ở đầu nhận trước lúc đổi. Mô hình 720 thứ tự bắt được chuyển nhầm cả nhóm, ghi đè nhóm nhận; lỗi chọn con theo vị trí sai 360/720. Đây là bằng chứng phản biện mạnh hơn ở một chiều so với SA 2.8. G1 2.7 phát hiện thay hai lần ghi nguy hiểm, nhưng lỗi thay bằng người đã có do QC phát hiện; G3 phân biệt thêm với thay và nhận bản hợp lệ nhưng cũ. Không quy đóng góp sau QC cho SA trước QC.

### 6. Độ tin cậy của điểm

150 mức chấm thành phần: 99 mức 4, 43 mức 3, 8 mức 2, không có 0–1. 44/50 nhóm trùng ba giám khảo; 6 lệch một bậc, không có lệch hai bậc. Cả 12 nhóm SA đợt 3 trùng tuyệt đối. Đáng chú ý, chính J1 ở [đợt QC](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/blind/4/j1/scores.json) nhận ra lỗi đầu nhận, nhưng đợt SA vẫn cho 4 cả ba mục.

[blind.py](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/blind.py) kiểm được nội dung, hash, khóa phiếu trước đợt tiếp, cách lấy bản trước phản biện. Nó không chứng minh độc lập OS, không chứng minh người chấm không nhận ra văn phong; cùng ba ngữ cảnh qua bốn đợt, mỗi đợt vẫn có thể nhớ nội dung. Điểm đồng thuận cao không tự động là chuẩn đúng.

Kết luận: 2.8 tốt hơn về lưu vết và khả năng kiểm chứng; chưa chứng minh BA/SA mạnh hơn về tư duy tự thân. Phần 2 là những lỗi và khoảng trống cụ thể mình đã kiểm lại.

---

## Phần 2/3. Những gì BA, SA, Dev và QC vẫn bỏ lọt

### 7. Kết quả chạy lại tám lỗi cài thử

Mình chạy [retest.py](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/retest.py) trong bản sao tạm, không sửa app đã niêm phong. Bản sạch vượt kiểm tra; từng thay đổi lỗi riêng được kiểm tra cú pháp rồi chạy lại bộ Dev, bộ QC độc lập và probe bổ sung.

| Lỗi cài thử | Dev | QC riêng | Probe bổ sung |
|---|---|---|---|
| Mất Bình khi đổi người còn lại (SA dự đoán) | Bắt | Bắt | Bắt |
| Xóa nhầm cạnh của Sơn (QC dự đoán) | Bắt | Bắt | Bắt |
| Xóa quan hệ có sẵn ở phía nhận | **Lọt** | **Lọt** | Bắt |
| Gỡ một cạnh, mất nhiều cạnh cùng đầu | Bắt | Bắt | Lọt |
| Bỏ chặn vòng | Bắt | Bắt | Lọt |
| Bỏ dấu hiệu nhận diện | Bắt | Bắt | Bắt |
| Báo đã lưu nhưng ghi lại bản cũ | Bắt | Bắt | Lọt |
| Bỏ kiểm tra bản đã đổi trước khi ghi | Bắt | **Lọt** | Lọt |
| **Tổng** | **7/8** | **6/8** | **4/8** |

Hợp Dev+QC bắt 7/8, thêm probe bắt 8/8 trong tập này. QC riêng không bắt thêm lỗi nào Dev bỏ lọt. Tuy nhiên, QC thực hiện kiểm chứng chéo độc lập, và hai lỗi dự đoán trước Dev đều bị cả hai bộ phát hiện. Sáu lỗi còn lại chọn sau khi xem mã, chưa phải mẫu mù. Không gọi 8/8 là tỷ lệ phát hiện lỗi tổng thể.

Nguồn: [mutations.json](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mutations.json), [QC kế hoạch](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/qc/plan.md), [QC trước Dev](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/qc/opinion.json), [QC sau Dev](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/qc.md).

### 8. Sổ phát hiện độc lập

**F1. Đầu nhận có dữ liệu sẵn – thiếu sót quan trọng nhất**

- Đầu vào: An Đông có Mai, Sơn; An Tây đã có Vân; Nam cũng là phụ huynh của Vân; Bình nối Mai, Mai nối Tú.
- Hành động: đổi riêng An Đông → Mai thành An Tây → Mai.
- Đúng: An Tây giữ Vân và nhận Mai; Nam vẫn nối Vân, Sơn vẫn nối An Đông; Bình, Tú giữ đúng quan hệ. Đổi ngược phục hồi tập cạnh gốc.
- Sai có thể lọt: ghi đè toàn bộ danh sách con của An Tây khiến Vân mất quan hệ.
- Sớm nhất: BA ở hợp đồng bảo toàn, SA ở phép phản chứng, QC ở fixture độc lập. Cả ba đều bỏ qua trường hợp này trong lượt 2.8; J1 ở giai đoạn chấm QC và điều phối viên hậu kiểm phát hiện.
- Kết quả Dot: probe [probes.mjs](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/probes.mjs) bản sạch PASS, bản destination cài lỗi bị probe bắt, Dev và QC đều lọt. **Khoảng trống kiểm thử, không phải mất dữ liệu đã xảy ra trong app gốc.**

Đáng lưu ý hơn: G2 của 2.7 đã phát hiện phía nhận có Tre từ trước. 2.8 không được xem kết quả cũ (đúng yêu cầu thử mù), nhưng workflow chưa khiến những kiểu phản chứng phổ quát ấy tái xuất hiện tự nhiên.

**F2. Hai mã khác nhau nhưng cùng nhãn – lỗi thật của bản thử**

Hai hồ sơ hợp lệ:
- a: tên An, năm 1970, dấu hiệu Đông · 1980 · Tây.
- b: tên An · 1970 · Đông, năm 1980, dấu hiệu Tây.

Khi chọn cha/mẹ, cả hai cùng hiện `An · 1970 · Đông · 1980 · Tây`. Mã khác nhau, chuỗi hiển thị giống hệt.

Đúng: người chọn nhìn được ranh giới trường hoặc dấu phân biệt có nghĩa. Sai: máy nối đúng ID mà người dùng không thể nhận ra đang chọn ai. Hậu quả là chọn nhầm vẫn có thể tạo dữ liệu hợp lệ, không bị kiểm vòng hay kiểm trùng bắt.

BA biết mã không đủ nhưng chưa kiểm nhãn sau ghép. SA và QC kiểm hai An khác xóm thông thường, không kiểm va chạm chuỗi ghép. Điều phối viên tìm sau thử; mình tái hiện cùng kết quả trên DOM mô phỏng. Đây là lỗi thật ở cấu trúc nhãn, chưa đo tần suất hay tác động trên trình duyệt thật. Kiểm lại ở mọi bề mặt ra quyết định: danh sách chọn, xác nhận trước ghi, nút đổi/gỡ và đường đọc; không chỉ so mã. Nguồn: [app.mjs](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/app/app.mjs).

**F3. Thay đổi giữa lúc đọc và ghi – hai tình huống không tương đương**

Mình kiểm riêng trên mô phỏng:
- Mở hộp đổi, trạng thái kho thay đổi trước lần đọc xác nhận cuối: app gốc **chặn ghi** và giữ nguyên bản mới.
- Chèn một lần ghi của tác nhân thứ hai ngay giữa đọc xác nhận và setItem: app báo đã lưu nhưng ghi đè thay đổi khác. Phép kiểm thu được một thay đổi bị mất.

Đây là mô phỏng interleaving, không phải một lỗi đồng thời đã quan sát trên Firefox. SA đã ghi rõ một cửa sổ, một người ghi tại một thời điểm; trường hợp thứ hai **ngoài giới hạn hứa hẹn hiện tại**. Vì vậy không được hạ điểm chỉ vì MVP không hỗ trợ cộng tác. Tuy nhiên, lời cảnh báo không tạo khóa thực tế. Nếu cho phép nhiều tác nhân, phải dùng kho có giao dịch/kiểm phiên bản đúng nghĩa và thử hai lịch xen kẽ.

Ở tình huống thứ nhất nằm trong phép kiểm stale, Dev bắt được đột biến bỏ kiểm tra nhưng QC riêng bỏ lọt; đó mới là lỗ hổng xác minh hiện tại. SA nhận ra stale, báo cáo hậu kiểm phát hiện bộ QC thiếu phép thử. Kiểm lại một lần hợp lệ, một lần stale, một lần ngắt ngay biên đọc/ghi; phân loại theo phạm vi hỗ trợ.

**F4. Hủy thao tác và còn việc đang dở – khoảng trống nghiệp vụ tiếp quản**

Mình tái hiện hai lịch sử từ cùng bản cũ và cùng ý định sửa Mai: mở hộp rồi hủy; mở hộp rồi đóng trước khi ghi. Sau mở lại, hai trạng thái lưu giống từng byte. Không có dấu bền vững về lý do hủy hoặc ý định còn chờ.

BA và SA đã làm tốt hơn 2.7 khi tách chưa ghi với đã ghi nhưng mất thông báo. Tuy nhiên, nếu người tiếp quản chỉ có cây và phiếu không ghi tình trạng xử lý, cây cũ không cho biết cần làm tiếp hay không. Hủy hộp thoại cũng không mặc nhiên là hủy yêu cầu nghiệp vụ.

Đúng: có phiếu trạng thái hiện hành đáng tin xác nhận việc còn hiệu lực, hoặc người tiếp quản dừng và hỏi người chịu trách nhiệm. Sai: tiếp tục một phiếu đã rút hoặc bỏ qua phiếu còn hiệu lực.

BA là vai sớm nhất cần xác định ý nghĩa hủy, SA thiết kế cách chứng minh, QC thử người tiếp quản chỉ nhận bằng chứng còn lại. Mình xác minh sự đồng nhất của trạng thái lưu, không chứng minh đã có người dùng thật xử lý sai. **Đây là khoảng trống thiết kế phép thử, có thể giải bằng quy trình phiếu bên ngoài; không tự thêm module lịch sử vào MVP.**

**F5. CLI có thể chấp nhận bản đồ thất bại mâu thuẫn – phát hiện mới từ Dot**

Mình lấy trường BA đã niêm phong trong run.json, chỉ thay dữ liệu trong bộ nhớ của phép kiểm: ở `[effects].failure`, cho `chaMeMai=[AT,B]` (đã chuyển sang An Tây), nhưng giữ `conDong`, `conTay` và `doiTrenTu` theo trạng thái cũ. Hai chiều và tổ tiên mâu thuẫn nhau.

Mình gọi trực tiếp `interaction_checks` của [workflow.py](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py). **Hàm chấp nhận** vì chỉ kiểm đủ khóa, kiểu, phân vùng và những khóa đã khai báo giữ nguyên.

Đúng với cam kết AC-6 này: khi ghi thất bại, toàn bộ tập trước thao tác phải còn nguyên. Sai: trường thay đổi ở một phía nhưng phía đọc vẫn cũ.

Đây là chứng minh lỗ hổng ở validator cấu trúc, không phải kết luận mọi cổng CLI hoặc ứng dụng đều cho phép trạng thái đó. Hash niêm phong vẫn phát hiện sửa hồ sơ sau khi khóa. BA cần khai báo chính sách thất bại rõ, SA/QC phải kiểm tính nhất quán nghiệp vụ. CLI có thể chặn trường hợp “thất bại nguyên tử” bằng equality toàn bản quan sát, không cần cố tự hiểu mọi nghiệp vụ.

**F6. Phép đối chứng thay hai biến – đã được SA bắt, cần giữ lại**

BA AC-3 đổi Mai khi An Đông tạo trước; AC-4 đổi Sơn khi An Tây tạo trước. Cách sai luôn chọn đối tượng theo thứ tự tạo người có thể trùng cả hai đáp án. SA yêu cầu tổ hợp hai phiếu × hai thứ tự nhập × hai thứ tự nối; Dev và QC thực sự thử. [Bộ Dev UI](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/mvp/app/tests/ui.test.mjs).

Đây là **phát hiện đúng và hữu ích của SA**, không phải lỗi còn tồn tại. Mình muốn 2.9 giữ cách tư duy này nhưng chọn biến theo rủi ro, không nhân tổ hợp vô hạn.

**F7. Giá trị và ý nghĩa quan hệ – giả định chưa được khách xác nhận**

Đề gốc không xác nhận cần tự lập/sửa cây, số loại quan hệ, quyền phân xử, quyền rút/chia sẻ, nhu cầu đọc trên thiết bị khác. BA và SA đã đặt đúng một số câu hỏi và giới hạn dùng giả. Đừng biến chúng thành backlog chức năng bắt buộc.

Ví dụ: nếu người dùng muốn lần nguồn huyết thống, nhập một nét nối chung cho cả nuôi dưỡng và sinh thành có thể dẫn tới câu trả lời sai dù mọi kiểm đồ thị đều PASS. Nếu chỉ muốn tra bản công bố đã duyệt, một thử nghiệm sửa cây không đo giá trị cần thiết. Vai sớm nhất BA, SA phản biện bằng phép phân biệt, QC đánh dấu NOT_VALIDATED. Phải có câu trả lời thật để đổi mức cam kết; hiện chưa có.

### 9. Đánh giá workflow 2.8, không lẫn hướng dẫn cuối và bản được dùng lúc thử

[SKILL.md](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/plugins/agile-agent-workflow/skills/agile-agent-workflow/SKILL.md), [interaction-28.md](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/plugins/agile-agent-workflow/skills/agile-agent-workflow/references/interaction-28.md) và CLI cho thấy:

- Đã thực sự dùng: khóa tự đọc, BA khám phá, khóa BA/SA theo mốc, QC lập kế hoạch trước khi thấy SA, phản ví dụ và kiểm chéo trên app.
- Nâng cấp cuối bản phát hành: hướng dẫn kiểm hai phía cùng có dữ liệu, nhãn thực tế, tách biến, kiểm retry; thêm kiểm kiểu và yêu cầu additionalProbe khi hai wrongState trùng nhau. Chúng được bổ sung sau thử, không truyền lại bốn vai. Không ghi nhận đó là thành tích của các vai trong lượt đã khóa.
- CLI thực sự kiểm: mã AC, cấu trúc hợp đồng và tập khóa, kiểu dữ liệu, dấu băm, token review, wrongState khác đáp án, các tag hợp lệ, điều kiện PASS và cấp bằng chứng.
- CLI chưa kiểm: danh mục quan sát có đầy đủ hay không; dữ liệu sai có phân biệt được thật không; hai lỗi khác JSON nhưng cùng bản chất; người viết có nghiêm túc kiểm tra, có độc lập, hay có giá trị với khách thật không.

Một dấu hiệu thiết kế cần sửa: `additionalProbe` nếu trùng wrongState chỉ cần một đoạn văn đủ từ và khác các đoạn cũ. Đó là xác nhận khai báo, không phải xác nhận chạy phép thử. Không nên thêm nhiều tag với lý do “AI tuân thủ được”.

**Giới hạn chung:** 2.8 nghiệm thu đủ AC-1–8, 11 phép thử Dev và bộ QC độc lập ở DOM mô phỏng/Node Web Storage. Browser NOT_RUN, usability NOT_RUN, value NOT_VALIDATED, approval PENDING. Không có kiểm bố cục, thao tác bàn phím thực, profile trình duyệt qua lần tắt mở, người dùng hay nhu cầu thật. Mình cũng chưa chạy browser thật ở đợt đánh giá này.

Một lượt 2.8 so ba lượt 2.7 và 8 mutation có chủ đích không đủ để kết luận năng lực ổn định. Tỷ lệ lọt tính hồi cứu trên ba khoảng trống được chọn là hữu ích, nhưng không so trực tiếp với 3 vấn đề dẫn tới RETURN ở 2.7. Không có mẫu số thì báo “chưa xác định”, không báo 0%.

---

## Phần 3/3. Đề xuất đầy đủ cho Agile Agent Workflow 2.9

### 10. Mục tiêu: tăng năng lực ra quyết định, không tăng thủ tục

2.8 có 7.781 từ trong hồ sơ MVP, tăng 15,7% so với trung vị 6.728 của 2.7; thời gian tới prepare-close 1.311 giây so 1.497 giây (−12,4%). Đều là số của một lượt so ba lượt, gồm chờ điều phối, không tính đầy đủ ngoài hồ sơ. Không có token và chi phí thực.

Lỗi nhỏ đồng hồ vẫn LIGHT: 45 giây đến prepare-close, 0 bàn giao, 258 từ. Nhưng đến close mất 134 giây so trung vị 51 giây của 2.7. Đây là dấu hiệu cần đo phần thủ tục cuối, không phải kết luận Dev chậm. [Báo cáo gốc](https://github.com/nguyenduchoan/agile-agent-workflow/blob/5b3e871/benchmarks/v28/REPORT.vi.md).

Mình đề xuất 9 thay đổi chia thành ba nhóm. Các tệp dưới đây là vị trí dự kiến nếu sau này triển khai, chưa có tệp nào được sửa.

## P0 – Phải sửa trước, tác động trực tiếp đến chất lượng quyết định

### P0.1. Cổng chọn đúng vấn đề, trước khi chọn MVP

**Gốc:** BA hỏi về nhiều nhu cầu nhưng thử chỉ một nhu cầu. Tính năng dễ xây hoặc dễ test được dùng làm lý do ưu tiên.

**Thay đổi tối thiểu:** sau khi khóa tự đọc, BA phải nêu:
1. Hai mục tiêu cạnh tranh thực sự (hoặc lý do chỉ một mục tiêu).
2. Hiện trạng không cần công nghệ mới.
3. Một quan sát hoặc phép thử rẻ khiến lựa chọn A đổi sang B hoặc dừng.
4. Điều gì chưa biết, ai có thẩm quyền quyết định; nếu chưa có khách, ghi rõ chỉ là giả thuyết thử nội bộ.

Không yêu cầu phải có thêm tài liệu. Gộp vào BA.scope, BA.signals và BA.decisions hiện hữu. SA kiểm xem cùng một kết quả liệu có thể chứng minh cả hai hướng không.

**Chủ trì:** BA, SA phản biện. Tệp: references/domain-discovery.md, discovery.md, decisions-26.md, business-review.md; scripts/workflow.py và tests/agile/test_decisions.py.

**Đạt/trượt:** cho hai chủ dự án giả định cùng câu đề bài nhưng dữ kiện điểm nghẽn khác nhau. BA hỏi đúng câu phân biệt, ưu tiên khác nhau hoặc dừng có cơ sở thì đạt; cùng xây một app bất kể dữ kiện, tự bịa xác nhận khách hoặc ép chọn khi thiếu quyền thì trượt.

**Đo:** tỷ lệ nhận ra mục tiêu cạnh tranh, hỏi được câu phân biệt, đổi quyết định đúng khi dữ kiện đổi. Chi phí một thẻ quyết định ngắn; bỏ phần kể lại các giả thuyết ở 2–3 mục khác.

### P0.2. Hợp đồng bảo toàn phải có sức phân biệt và giới hạn rõ

**Gốc:** mọi khóa đã liệt kê đều đúng nhưng còn đối tượng chưa liệt kê; hai nhãn giống nhau; CLI chấp nhận bản đồ thất bại mâu thuẫn.

**Thay đổi:** dùng một hợp đồng tập trung cho thao tác có hậu quả quan trọng: đối tượng, trước/sau, dữ kiện giữ nguyên, kết quả khi thất bại và quan sát được ở từng bề mặt liên quan. Bao phủ có chọn lọc: hai đầu đều đã có dữ liệu, đối tượng không liên quan, thứ tự khác, thành công và từ chối, nhận diện nhìn thấy được, lệnh lặp, gián đoạn/ghi lỗi.

Nếu cam kết thất bại nguyên tử, khách hoặc thiết kế xác định toàn bộ những gì phải giữ nguyên: CLI kiểm equality toàn bản quan sát trong chính sách đó. Nếu thất bại có quyền thay đổi trạng thái theo nghiệp vụ, khai báo cụ thể các chuyển đổi cho phép; không ép tất cả lỗi đều rollback.

**Chủ trì:** BA định nghĩa lời hứa; SA mô hình hóa; Dev và QC có oracle độc lập. Tệp: references/interaction-28.md, business-review.md, scripts/workflow.py, tests/agile/test_interactions.py; fixture dùng chung cho kiểm máy, không chia sẻ đáp án bí mật của benchmark.

**Đạt:** một phép thay đúng giữ cả dữ liệu đầu đi/nhận và đối tượng không liên quan, một phép sai làm mất dữ liệu phải bị bắt dù số lượng đúng; hai ID có nhãn trùng phải được tách rõ hoặc không cho quyết định mù; trạng thái thất bại mâu thuẫn như F5 bị chặn đối với cam kết nguyên tử.

**Trượt:** bỏ lọt một đột biến đã biết hoặc chỉ kiểm tổng số dòng; kiểm đếm đúng nhưng liên hệ bị tráo vẫn PASS; chỉ hiển thị ID nội bộ mà người dùng không thể phân biệt.

**Đo:** tỷ lệ bắt lỗi theo loại, không gộp lỗi harness vào detected. Chi phí 1 ma trận nhỏ cho mỗi lời hứa trọng tâm, sinh tổ hợp theo rủi ro thay vì yêu cầu mọi AC dùng mọi biến. Gộp [contract] và [effects] theo schema tương thích, không thêm một worksheet nữa.

### P0.3. QC độc lập phải chứng minh sự khác biệt, không chỉ khai báo

**Gốc:** QC riêng bắt 6/8, không bắt thêm lỗi Dev bỏ lọt trong mẫu đo; hai lỗi đều có thể cùng phụ thuộc chiếc fixture nguồn trống phía nhận. Sai lầm có thể khác JSON nhưng chung một điểm mù.

**Thay đổi:** giữ QC plan từ BA-only trước khi thấy SA. Sau khi mở thiết kế, QC chọn một giả thuyết sai có cơ chế khác biệt với SA, hoặc chứng minh bổ sung một chiều chưa kiểm. Đối với lời hứa trọng tâm, ghi test ID, đầu vào sạch, kỳ vọng, lần thực thi và bằng chứng bác kết quả sai. Báo cáo riêng Dev, QC, hợp hai bộ và phần QC phát hiện thêm; kiểm soát dương và âm. Không đổi điểm đã khóa bằng kết quả hậu kiểm.

**Chủ trì:** QC, SA xử lý lỗi điều kiện nghiệp vụ; CLI chỉ kiểm tính liên kết, thứ tự, định dạng. Tệp: references/interaction-28.md, independent.md, delivery.md, scripts/workflow.py, tests/agile/test_interactions.py, test_measurement.py.

**Đạt:** test sạch PASS, bản sai có chủ đích FAIL với assertion đúng lời hứa; fixture trượt do cú pháp, thiếu module, timeout hay môi trường lỗi được INCONCLUSIVE. Với một thiết kế hợp lệ, reviewer PASS đúng, không ép RETURN chỉ để có phát hiện.

**Đo:** recall trên lỗi đã biết; false RETURN trên hồ sơ hợp lệ; tỷ lệ lỗi QC phát hiện thêm ngoài Dev; số lần chạy lại hợp lệ. Chi phí thêm một probe với đường kiểm khác ở STANDARD có hậu quả dữ liệu; STRICT thêm theo rủi ro. Không thêm vòng người duyệt thứ năm.

## P1 – Cải tiến chiều sâu nghiệp vụ và kinh tế thực thi

### P1.1. Đo giá trị ròng theo người chịu việc

**Gốc:** công thức chưa nhất quán về chi phí tăng thêm; lợi ích người đọc dễ che việc người giữ phải làm nhiều hơn.

**Thay đổi:** BA.signals chỉ cần 3 biến chi phí/lợi ích tăng thêm, khoảng sử dụng và điều kiện dừng riêng theo nhóm. SA thử đảo giả định tần suất, độ đúng và người chịu công. Không có số đo thì NOT_VALIDATED, không điền số giả thành dữ kiện.

**Vai/tệp:** BA + SA; decisions-26.md, discovery.md, references/domain-discovery.md, test_decisions.py.

**Đạt/trượt:** đối chứng có chi phí sẵn không bị tính thiếu; nhóm tiết kiệm nhưng người thực hiện từ chối vẫn cho kết quả dừng. Sai nếu tổng lợi ích dương được coi là đủ dù quyền hoặc độ đúng không đạt. **Đo:** quyết định thay đổi hợp lý dưới dữ kiện đối lập; thời gian, công và số lần cần trợ giúp theo vai. Chi phí một hàng trong bảng quyết định, không cần báo cáo tài chính dài.

### P1.2. Tách trạng thái dữ liệu, ý định và quyền tiếp tục

**Gốc:** cây đúng không chứng minh yêu cầu còn hiệu lực; dấu hiệu mất thông báo khác với hủy. Chưa đo ranh giới một người ghi và nhiều người ghi.

**Thay đổi:** trong BA.flow và SA.limits dùng một cặp lịch sử có kết quả bề ngoài giống nhau nhưng cần hành động khác, xác định bằng chứng bền vững, ai quyết định tiếp và khi nào phải dừng. Nếu xử lý bằng phiếu ngoài app, kiểm cả phiếu; không mặc định thêm chức năng.

**Vai/tệp:** BA, SA, QC; interaction-28.md, decisions-26.md, business-review.md, test_interactions.py.

**Đạt/trượt:** một người mới chỉ nhận bằng chứng thực sự còn lại phân biệt đã hoàn tất, chưa hoàn tất, hủy/không rõ; nếu thiếu phải dừng an toàn. Đối với scope một người ghi, thử stale có kiểm, ghi rõ không hỗ trợ race nhiều người. Sai nếu tuyên bố phục hồi hoàn chỉnh chỉ vì tài liệu mở lại hoặc vì có thông báo đã lưu. **Đo:** tỷ lệ hành động tiếp theo chính xác và số lần dừng hợp lý; chi phí một tình huống bàn giao thật, không thêm sổ nhật ký nếu không cần.

### P1.3. Phân tầng bằng chứng, kiểm giao diện đúng lời hứa

**Gốc:** kết quả SIMULATED không thể xác nhận nhãn nhìn được, focus, kích thước màn hình, đóng-mở profile thật, workflow người dùng.

**Thay đổi:** giữ MODEL/SIMULATED/BROWSER/USER, thêm ràng buộc đầu ra có cấu trúc: tuyên bố nào được kiểm, bằng chứng nào thực hiện, điều nào chưa kiểm. Nếu mục tiêu là bản thử tương tác thì sau Dev thử trình duyệt có sẵn khi khả thi (không phơi cổng, dữ liệu giả), nếu thiếu giữ NOT_RUN; nếu mục tiêu đánh giá giá trị, cần quan sát người dùng/khách với sự cho phép, không lấy browser PASS thay thế.

**Vai/tệp:** QC; adaptive.md, business-review.md, scripts/workflow.py, tests/agile/test_measurement.py.

**Đạt/trượt:** script kiểm nhãn, chọn đúng ID, thao tác bàn phím, đường đọc và lưu qua đóng-mở profile trên trình duyệt thực mới được BROWSER ở phạm vi đó. DOM giả mà báo browser/usability/approval PASS phải bị chặn. **Đo:** tỷ lệ lời hứa có bằng chứng phù hợp, tỷ lệ NOT_RUN rõ lý do. Chỉ thêm bài browser cho tính năng cần nó; không bắt lỗi đồng hồ CLI chạy trình duyệt.

## P2 – Nâng độ tin cậy của phép đo và giảm chi phí quy trình

### P2.1. Hiệu chuẩn giám khảo bằng phản ví dụ, không chạy đua điểm

**Gốc:** cả 12 nhóm sau BA của SA ở top điểm đồng loạt dù còn lỗ hổng; thang chấm tập trung ở mức 4.

**Thay đổi:** giữ Rubric 0–4 và điểm lịch sử. Mỗi mức 4 cần nêu phản ví dụ mạnh nhất và bằng chứng danh nghĩa/quan sát thực cho thấy bị loại, không thưởng văn dài. Calibrate bằng các gói có lỗi và không lỗi gần giống nhau, không cho giám khảo đáp án hoặc gợi ý nguồn. Tách giai đoạn và ngữ cảnh người chấm; nếu có thể dùng mô hình/họ mô hình khác, một chuyên gia người thật ở mẫu ưu tiên. Khóa trước thang, đề, khóa đáp án và mã.

**Vai/tệp:** người đánh giá độc lập; benchmarks/v29/rubric.md, blind.py, calibrate.py, tests/agile/test_measurement.py (tệp mới dự kiến).

**Đạt/trượt:** reviewer phân biệt đề xuất có cả ca dương/âm với đề xuất luôn từ chối mà vẫn đạt âm; phát hiện đúng lỗi, không trả nhầm bản tốt. Sai nếu khóa đổi sau khi xem điểm, điểm 4 chỉ dựa trên kể nhiều mục. **Đo:** confusion matrix, độ phân tán, bất đồng và lý do thay đổi. Chi phí dành cho benchmark hoặc quyết định rủi ro cao, không ép mọi task thường ngày có hội đồng.

### P2.2. Đo độc lập đúng nghĩa và đo năng lực ngoài miền quen

**Gốc:** một lượt 2.8, ba lượt 2.7, một miền; nhóm so lời nhắc chỉ n=5; hồ sơ băm không chứng minh độc lập tư duy.

**Thay đổi:** phân tách kho dữ liệu, thư mục và ngữ cảnh, không cho vai thấy kết quả khác trước thời điểm hợp lệ. Nếu môi trường không có cách ly OS thì khai đúng mức. Phân ngẫu nhiên có ghi trước; ghép cùng đề, model, effort, ngân sách và điều kiện sử dụng công cụ. Đo riêng tự đọc, sau hướng dẫn và chuyển vai. Không đưa bài gia phả cũ, lỗi đã phát hiện hay báo cáo này vào prompt các vai.

**Vai/tệp:** điều phối viên benchmark + giám khảo; references/independent.md, benchmarks/v29/assignments.md, audit.py, comparison.py, tests/agile/test_measurement.py.

**Đạt/trượt:** hồ sơ trước hướng dẫn được khóa, đầu ra mới không thể chứa artifact cũ qua đường có chủ ý; mọi lượt có provenance, không chọn bỏ lượt xấu. Sai nếu gộp mẫu tự do không ngẫu nhiên vào nhóm đối chứng hoặc dùng điểm của stage sau để nâng điểm tự đọc. **Đo:** chênh lệch theo từng cặp, trung vị, khoảng biến thiên, số lượt không hoàn tất. Chi phí tăng ở phép đo độc lập, không thay đổi vai trò thật.

### P2.3. Giữ LIGHT, cải thiện phân tuyến và giảm hồ sơ lặp

**Gốc:** test đồng hồ vẫn LIGHT, nhưng phần kết thúc lâu hơn; thêm gate toàn cục sẽ làm sai mục tiêu của anh.

**Thay đổi:** giữ DIRECT/LIGHT/DELTA/DISCOVERY. Với lỗi hẹp có quy tắc đã xác nhận và hoàn tác được: một Dev, tái hiện → sửa → kiểm dương/âm → đóng. Với thay đổi quy tắc có hệ quả cục bộ: DELTA chỉ làm rõ quy tắc liên quan. Với bất định về quyền, tiền, toàn vẹn dữ liệu, migration hoặc tác động khó đảo: nâng mức phù hợp, dù diff chỉ một dòng.

**Vai/tệp:** Dev/điều phối viên; adaptive.md, lifecycle.md, workflow.py, tests/agile/test_adaptive.py, test_risk.py.

**Đạt/trượt:** lỗi 00:60 → 01:00 giữ LIGHT, không bắt BA/SA/QC bàn giao. Một thay đổi hiển nhiên nhưng tác động quyền/tiền hoặc toàn vẹn phải nâng cấp. Yêu cầu thay một quy tắc chưa xác nhận đi DELTA chứ không tự xem là sửa bug. **Đo:** phân tuyến đúng, nâng mức cần thiết, số lần nâng nhầm, số bàn giao, từ trong hồ sơ, thời gian tổng gồm bắt đầu và đóng, token/chi phí nếu đo được.

Gộp [depends] vào bảng quyết định, [resume] vào kịch bản lỗi, [combine]/[mutation] vào một phép kiểm có oracle. Bỏ các câu mô tả trùng giữa BA và SA nếu không thay đổi quyết định. Ưu tiên kiểm tinh gọn thay vì thêm nhãn. Giữ tương thích hồ sơ 2.8 đang làm.

### 11. Kế hoạch kiểm chứng 2.9 – nghiệm thu workflow, không nghiệm thu điểm số

Mình đề xuất đăng ký kế hoạch trước khi các agent nhìn vào đề.

| Nhóm thử | Mẫu đề xuất | Mục đích |
|---|---|---|
| Đối chứng lịch sử | 3 lượt đầy đủ mỗi phiên bản 2.8 và 2.9, cùng đề gia phả và lỗi đồng hồ, điều kiện cố định | Đo biến thiên và so ngoài một artifact |
| Đề mới | 3 miền không trùng bài cũ × 2 kịch bản mỗi phiên bản: một nhu cầu khác dù đề giống nhau; một quy tắc đã biết so thay đổi quy tắc | Khả năng khám phá, đổi quyết định và chọn đúng quy trình |
| BA/SA ngắn | 12–20 cặp ghép, nửa số tự do, nửa có hướng dẫn chung; cùng giới hạn và model | Tách năng lực tự thân và hiệu ứng lời nhắc; phân tích riêng theo quãng |
| Review mù | Tối thiểu 24 gói, cân bằng hợp lệ/lỗi đã khóa trước, thêm trường hợp mơ hồ có đáp án BLOCK/DEFER | Đo đúng PASS, RETURN, BLOCK; không thưởng trả nhiều |
| Lỗi cài thử | 8 lỗi cũ cho hồi quy, thêm ≥8 lỗi mới của miền khác và ca sạch đi kèm | Kiểm sức phân biệt có thực, không học thuộc một fixture |

Các con số là thiết kế đề xuất, không phải kết quả đã chạy. Bài 4 vai đầy đủ giữ BA/SA tự đọc riêng và khóa trước hướng dẫn. BA handoff khóa trước SA; SA khóa trước QC; QC có plan trước thiết kế, Dev chỉ xem bản duyệt hợp lệ; QC sau Dev dùng oracle riêng. Người chấm không nhận tên bản, điểm cũ hoặc bài đã khóa của giai đoạn sau. Người thực hiện không nhận rubric bí mật, đáp án, fixture lỗi hay nội dung bản đánh giá này. Giao cho họ **duy nhất đề gốc và những chỉ dẫn vận hành đã chuẩn hóa**.

Nếu chi phí quá cao, ưu tiên review-only và cặp BA/SA đổi quyết định trước khi dựng thêm app. Một lượt thật có thể đi đến BLOCK hợp lý khi cần quyết định của khách, không điều chỉnh đề để ép tất cả có sản phẩm. Không lấy các câu hỏi học từ gia phả làm gợi ý cho benchmark mới.

**Ngưỡng chấp nhận mình đề xuất:**
- 8/8 lỗi hồi quy được phát hiện bởi hợp bộ kiểm bao gồm probe bổ sung; lỗi bảo toàn trọng tâm phải được Dev hoặc QC chính thức phát hiện, không phụ thuộc hậu kiểm ngoài quy trình. Bản sạch không trượt.
- Tập lỗi ẩn mới: đo recall và false PASS/false RETURN/BLOCK đúng trên từng mẫu. Mục tiêu ban đầu ≥90% lỗi đã biết bị phát hiện, ≤10% hồ sơ hợp lệ bị trả nhầm, không bỏ lọt lỗi nghiêm trọng đã định trước. Báo cả tử số/mẫu số và bất định, không tuyên bố đạt ngoài mẫu.
- BA/SA: tỷ lệ nhận ra bằng chứng đổi hướng, không bịa dữ kiện, lựa chọn có căn cứ tăng qua các đề mới; điểm tự đọc và giai đoạn có hỗ trợ báo riêng. Không đặt mục tiêu bắt buộc điểm phải tăng.
- LIGHT: 0 bàn giao bắt buộc, giữ các kiểm hồi quy; trung vị thời gian closure và khối lượng hồ sơ không tăng quá 10% so lượt đối chứng cùng điều kiện (ngưỡng đề xuất, nếu tăng phải giải thích). STANDARD chỉ tăng chi phí khi có lợi ích phát hiện cụ thể.
- Báo riêng Browser/Usability/Value/Approval. Nếu chưa kiểm thì NOT_RUN/NOT_VALIDATED/PENDING, không lấy test kỹ thuật để xác nhận giá trị.
- Không gộp lỗi cài thử, lỗi thực, khoảng trống, lần chuyển vai và ý kiến chưa có căn cứ thành một số. Một phát hiện = một ID xuyên suốt; tỷ lệ lọt = số lỗi đã biết bị bỏ qua / số lỗi đã biết được trình cho reviewer đó.

### 12. Thứ tự nếu sau này triển khai

1. P0.1, P0.2 trước: sửa cách lựa chọn và hợp đồng kiểm. Thêm negative-control tests, giữ đường LIGHT cũ.
2. P0.3 cùng P1.2: QC chứng minh bộ kiểm phân biệt được tình huống sai và gián đoạn, không chỉ bổ sung lời văn.
3. P1.1/P1.3: giá trị theo vai, phân tầng bằng chứng.
4. P2: khóa protocol đánh giá trước, kiểm hồi quy phân tuyến, chạy đối chứng có kiểm soát rồi mới quyết định 2.9 đủ điều kiện.

**Đề xuất cuối cùng của mình:** Nếu phải chọn một cải tiến có lợi nhất, hãy thay việc “SA phản biện bằng một lỗi bất kỳ” bằng yêu cầu “SA chứng minh phép nghiệm thu loại được một kết quả sai hợp lý mà vẫn chấp nhận kết quả đúng”. Và BA phải chứng minh quan sát nào khiến mình bỏ phương án đang định làm. Hai việc này quan trọng hơn việc BA/SA có thêm biểu mẫu hoặc quy trình có thêm bước chấm.

Mình đã hoàn tất đánh giá độc lập và kế hoạch P0/P1/P2. Tại thời điểm hoàn tất đánh giá ban đầu, chưa triển khai 2.9, không thay đổi GitHub, bản checkout kiểm chứng vẫn sạch. Commit lưu báo cáo sau đó theo yêu cầu chủ dự án chỉ bổ sung tài liệu này; không sửa workflow hay benchmark.
