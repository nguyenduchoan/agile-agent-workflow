# Agile Agent Workflow 2.8.0 · BA và SA tự phân tích đến đâu?

29/12/2026 · [Mốc 2.7](https://github.com/nguyenduchoan/agile-agent-workflow/tree/d01a28269248045627e806e5b0048e86b5e54c8c) · [Kết quả tính lại](comparison.json) · [MVP](mvp/worksheet.md) · [Lỗi nhỏ](clock/worksheet.md) · [Điều kiện giao việc](assignments.md)

**Khả năng tự phân tích của BA chưa tiến bộ trong lượt này.** SA phát hiện được một điểm yếu trong cách BA thử nghiệm, nhưng chưa loại hết các cách làm sai. Cả hai đưa ra phép thử cụ thể hơn sau khi có hướng dẫn. Lợi ích rõ nhất của 2.8 là có thể truy nguyên ai phát hiện điều gì và thử trực tiếp xem kiểm tra có bắt được lỗi.

| Vai và thời điểm | 2.7 chấm lại, TB 3 lượt | 2.8, 1 lượt | Chênh lệch |
| --- | ---: | ---: | ---: |
| BA tự đọc /35 | 24,31 | 17,50 | −6,81 |
| BA trước SA /65 | 62,78 | 61,67 | −1,11 |
| **BA tổng /100** | **87,08** | **79,17** | **−7,92** |
| SA tự đọc /30 | 22,50 | 22,50 | 0 |
| SA trước QC /70 | 67,92 | 70,00 | +2,08 |
| **SA tổng /100** | **90,42** | **92,50** | **+2,08** |
| QC riêng /100 | 95,83 | 95,83 | 0 |

Tổng lấy từ số chưa làm tròn. [Điểm công bố trước đây](../v27/REPORT.vi.md) của 2.7 là BA 86,53 và SA 87,36. Mốc mới khác vì hội đồng chấm lại, tách riêng bản BA trước SA và đổi thứ tự hồ sơ. 2.8 có BA dưới cả ba lượt cũ, SA ngang G2 và G3. Tăng 2,08 điểm của SA nằm trong biên độ dao động cũ. Không đủ cơ sở kết luận 2.8 đã nâng năng lực tự suy luận.

| Hồ sơ | BA · ba phiếu | SA · ba phiếu | QC · ba phiếu |
| --- | --- | --- | --- |
| [2.7 G1](../v27/g1) | 91,25 / 91,25 / 86,25 | 86,25 / 86,25 / 86,25 | 100 / 100 / 100 |
| [2.7 G2](../v27/g2) | 77,50 / 77,50 / 86,25 | 92,50 / 92,50 / 92,50 | 100 / 100 / 100 |
| [2.7 G3](../v27/g3) | 91,25 / 91,25 / 91,25 | 92,50 / 92,50 / 92,50 | 87,50 / 87,50 / 87,50 |
| [2.8](mvp) | 82,50 / 77,50 / 77,50 | 92,50 / 92,50 / 92,50 | 87,50 / 100 / 100 |

**Điểm chấm mù có xứng đáng không?** Có cơ sở để ghi nhận SA phản biện được và QC làm đúng phép đã hứa. Tôi không coi 70/70 của SA hay 95,83 của QC là bằng chứng đã bao phủ hết nghiệp vụ. Trong 50 nhóm chấm thành phần, 44 nhóm trùng cả ba, 6 lệch một bậc. Không nhóm nào lệch hai bậc. Trong 150 điểm thành phần có 99 mức 4, 43 mức 3 và 8 mức 2. Không có mức 0 hoặc 1. Cả 12 nhóm điểm SA đợt ba trùng tuyệt đối. Điều này cho thấy thang chấm ít phân hóa ở phần trên. Một [giám khảo đợt bốn](blind/4/j1/scores.json) tự nhận ra lỗ hổng phía nhận mà cả ba chưa dùng để trừ điểm SA. Giữ nguyên điểm đã khóa, công bố thêm kết quả thử lỗi.

## BA tự phát hiện được gì?

| Thành phần, mức 0–4 | TB 2.7 | 2.8 | Nhận định |
| --- | ---: | ---: | --- |
| Khám phá nhu cầu cạnh tranh | 2,78 | 2,00 | Hỏi đúng nhưng thử thiên về một mục tiêu |
| Chiều sâu và vòng đời | 4,00 | 4,00 | Đủ mạnh trên tình huống đã chọn |
| Bác bỏ giả định và xung đột lợi ích | 4,00 | 3,67 | Cần tính chi phí chênh lệch |
| Phạm vi và nghiệm thu | 3,56 | 3,67 | Có kết quả đối lập, còn thay nhiều biến cùng lúc |

- **Trước hướng dẫn.** [BA](mvp/ba/first.md) tách được thông tin chắc chắn và giả định, nghĩ tới người trùng tên, thiếu năm sinh, chu trình, xem từ hai phía, quyền riêng tư và loại quan hệ. Có câu hỏi về nhập mới hay tra bản có sẵn, nhưng phép thử chỉ kiểm người lập cây. Một người nối đúng ba thế hệ không trả lời được gia đình cần tự sửa, tra nhanh hay giữ chứng cứ. Cả ba giám khảo cho 2/4. Riêng mục này chiếm khoảng 86% mức giảm điểm BA.
- **Sau khám phá.** [BA](mvp/discovery.md) cân nhắc tự cập nhật, tra bản đã duyệt, giữ sổ giấy và trường hợp cần bảo toàn nguồn. Đề xuất thử bằng thẻ trước, chỉ thử web cục bộ bằng dữ liệu giả. Nếu người giữ phả không nhận công duy trì, dừng dù nhóm tiết kiệm thời gian. Nhận ra một đường nối có thể xóa khác biệt về ý nghĩa quan hệ. Chưa có bằng chứng nhu cầu cập nhật lặp lại là thật.
- **Đo giá trị.** Công thức dùng thời gian tiết kiệm ròng mỗi lượt, công duy trì và thiết lập. [J3](blind/2/j3/scores.json) lưu ý chưa trừ chi phí tương ứng của phương án giấy ở hai khoản sau. Nên dùng `K × (F × d − ΔM) ≥ ΔC` với các khoản chênh cùng kỳ giữa hai phương án. Tính riêng từng nhóm và vẫn có điều kiện dừng nếu sai nhánh. Chưa hề đo các biến này.
- **Trước SA.** [Tám tiêu chí](mvp/proposal.md) kiểm đổi một cặp, ngăn vòng, gỡ, sửa tên, ghi lỗi, đóng trước và sau ghi. Sau gián đoạn, phải đọc cây và phiếu để quyết định làm tiếp hay dừng. Không có phiếu đáng tin thì chưa biết ý định gốc. AC-4 thay cả người cần sửa lẫn thứ tự nhập hai An. Cách chọn người con theo thứ tự nhập có thể qua cả AC-3 và AC-4. [J2](blind/2/j2/scores.json) trừ điểm hợp lý.

## SA đóng góp gì ngoài việc diễn giải BA?

| Thành phần, mức 0–4 | TB 2.7 | 2.8 |
| --- | ---: | ---: |
| Phương án và đối chứng độc lập | 3,00 | 3,00 |
| Ý nghĩa và hệ quả | 4,00 | 4,00 |
| Phản biện có thể đổi quyết định | 3,67 | 4,00 |
| Bảo toàn và phục hồi | 4,00 | 4,00 |

[SA ban đầu](mvp/sa/first.md) chọn tệp chỉ đọc, sơ đồ quanh người được chọn và phép lần qua tổ tiên chung. Biết tách mã khỏi tên, không suy đoán tình trạng sống từ thiếu năm mất, không suy ra hôn nhân từ con chung. Thiếu phép so trên cùng tác vụ và ngưỡng chuyển từ sơ đồ cục bộ sang cách khác. Cũng chưa phân biệt được hai người cùng tên, cùng năm, chưa biết cha mẹ.

[SA sau BA](mvp/review.md) giải thích vì sao chuyển sang bản có thể tự sửa để kiểm công lập phả. Điểm đáng ghi nhận nhất là nhận ra hai biến bị thay cùng lúc. SA yêu cầu đổi riêng từng người con ở từng thứ tự nhập và đảo thứ tự nối. Dev và QC đều chạy tổ hợp này. SA còn kiểm việc đổi cha mẹ kết hợp quy tắc cấm vòng qua hậu duệ xa, thử đọc lỗi khi vẫn ghi được và yêu cầu giữ người còn lại là Bình. Nếu chỉ nhìn danh sách con của hai An sẽ không phát hiện Mai mất Bình.

So với 2.7, G2 thực sự buộc BA đổi phép nghiệm thu. Ở 2.8, SA bổ sung cách thử và chi tiết thiết kế, không trả BA và chưa chứng minh lựa chọn mục tiêu sản phẩm cần thay đổi. SA nhận ra giới hạn một người sửa và một kho cục bộ, phân biệt việc biết trạng thái hiện tại với việc biết ai đã yêu cầu thay đổi. Chưa xác minh hai người thật có thể tiếp quản cùng một cách hiểu.

## QC và tỷ lệ lọt qua từng vai

[QC](mvp/qc/plan.md) lập kế hoạch riêng, sau đó thử cách xóa sai cặp khiến tổng số liên kết vẫn đúng. [Ý kiến trước Dev](mvp/qc/opinion.json) nêu rõ chỗ trùng hướng với SA, phân biệt mất Bình với mất nhánh Sơn. [Sau Dev](mvp/qc.md), QC kiểm thêm hai Mai, ép ghi lỗi rồi thử lại và mở lại từ tiến trình khác. 11 phép thử Dev và bộ QC đạt cả tám tiêu chí. Chạy HTTP cục bộ thành công. DOM mô phỏng, Web Storage của Node, chưa có Chromium chạy được, chưa xác minh bố cục, thao tác thật, khả năng sử dụng hay giá trị cho gia đình.

| Cách đo | 2.7 | 2.8 |
| --- | --- | --- |
| Vấn đề được xác nhận bằng vòng trả trước Dev | 3 vấn đề, SA tìm 1, QC tìm 2 | 0 lượt trả. Không có mẫu số để suy tỷ lệ từ lượt trả |
| Tỷ lệ qua SA trong số vấn đề đã dẫn đến trả | 2/3 | Không xác định |
| Chuyển vai, khám phá, số tiêu chí | Trung vị 3, 1, 7 | 3, 1, 8 |
| Từ trong hồ sơ, thời gian đến chuẩn bị đóng | Trung vị 6.728 từ, 1.497 giây | 7.781 từ, 1.311 giây |

[2.7](../v27/REPORT.vi.md) có ba vấn đề gồm chuyển nhầm cả nhóm, thay bằng liên hệ đã có và chỉ dò vòng ngắn. 2.8 đã thử cả ba loại. Hồ sơ dài thêm 15,7%, thời gian giảm 12,4% trong lượt này, có cả thời gian chờ và ít vòng làm lại hơn. Không coi đây là cải thiện tốc độ đã được chứng minh.

Trong ba chỗ thiếu phép kiểm ở hợp đồng BA được truy ra lần này, SA bổ sung tổ hợp thứ tự và đối tượng. Hai điểm còn lại là trạng thái có sẵn ở phía nhận và hai nhãn hiển thị giống nhau. Theo phạm vi ba phát hiện hồi cứu này, 2/3 đi qua SA, 2/2 tiếp tục đi qua QC trước Dev. Đợt đánh giá độc lập mới phát hiện. Đây là tập hữu hạn được chọn sau khi đọc hồ sơ, gồm một thiếu sót khi phân biệt trên giao diện biểu hiện thành lỗi mã. Không so tỷ lệ này trực tiếp với tỷ lệ tính từ các lượt trả của 2.7. Số vấn đề chưa tìm ra chưa biết.

## Thử cho mã làm sai để kiểm tra độ nhạy

Từ [mã được bàn giao](mvp/app), chạy bản gốc trước, tạo từng thay đổi đơn lẻ trong thư mục tạm, kiểm tra cú pháp rồi chạy lại [bộ Dev](mvp/app/tests) và [phần riêng của QC](mvp/qc-scripts). Không tính việc QC chạy lại kiểm thử Dev vào năng lực tự phát hiện của QC. [Kết quả máy](mutations.json) · [mã phát lại](retest.py).

| Lỗi cố ý cài trên bản sao | Dev | QC riêng |
| --- | --- | --- |
| SA dự đoán mất phụ huynh còn lại của Mai | Bắt | Bắt |
| QC dự đoán xóa nhầm cặp của người con khác | Bắt | Bắt |
| Mất quan hệ đã có ở đầu nhận | Lọt | Lọt |
| Gỡ một cặp làm mất các cặp khác cùng đầu | Bắt | Bắt |
| Bỏ chặn chu trình | Bắt | Bắt |
| Dùng tên và năm, bỏ dấu hiệu nhận diện | Bắt | Bắt |
| Báo đã lưu nhưng ghi lại nội dung cũ | Bắt | Bắt |
| Bỏ kiểm tra bản thay đổi trước khi ghi | Bắt | Lọt |

Dev bắt 7/8, QC riêng 6/8. Hai bộ chung bắt 7/8. Với mẫu này QC không phát hiện thêm lỗi nào trong một lỗi lọt Dev. QC vẫn có giá trị kiểm chứng chéo bằng cách khác. Cả hai bắt đúng 2/2 giả thuyết khóa trước Dev. Sáu lỗi còn lại được chọn sau khi có mã, không phải bộ mù và không dùng để nâng điểm.

**Khoảng trống quan trọng nhất của BA và SA** nằm ở phía nhận. Trong AC-3 ban đầu, An Đông có Mai và Sơn trong khi An Tây chưa có con. Một chương trình thay đúng cặp ở Mai nhưng xóa toàn bộ con cũ của An Tây vẫn có thể qua. [Phép kiểm bổ sung](mvp/probes.mjs) đặt Vân ở phía nhận, nối cả Nam với Vân, kiểm từng cặp rồi đảo chiều thao tác. Bản gốc giữ được tất cả và hoàn tác đúng. Bản cố ý làm sai bị loại. Đây là một lỗ hổng kiểm thử có thể gây mất dữ liệu nếu mã thay đổi về sau. Không quan sát thấy mất dữ liệu ở bản gốc.

**Lỗi thật trong bản thử** là hai lựa chọn khác nhau có thể trùng nhãn. Tên “An”, năm 1970, ghi chú “Đông · 1980 · Tây” và tên “An · 1970 · Đông”, năm 1980, ghi chú “Tây” cho cùng chuỗi hiển thị. Dữ liệu hợp lệ và mã khác nhau. Chương trình nối chuỗi không giữ ranh giới trường. Đã [tái hiện trong mô phỏng](probes.txt) khi mở danh sách chọn. Đây là ví dụ biên tổng hợp, chưa đo tần suất ngoài thực tế. Nên tách từng trường khi hiển thị và kiểm lại sự phân biệt ngay trên bề mặt người dùng ra quyết định.

Không sửa ngầm sản phẩm đã khóa để làm đẹp số liệu. Hai phát hiện được đưa vào hướng dẫn chung của workflow sau đợt thực hiện, không truyền lại cho bốn vai. Không dùng bản thử này với dữ liệu gia đình thật.

## Đối chứng cùng đề, có và không có hướng dẫn

Ngoài bài đầy đủ, năm cặp mới chỉ viết lần đọc đầu. Hai điều kiện có cùng trần 450 từ, không có ví dụ nghiệp vụ. [Nhóm tự do](free.md) chỉ được giao vai và đề. [Nhóm có hướng dẫn](guided.md) được nhắc xét mục tiêu cạnh tranh, cách phân biệt, phản ví dụ, cách kiểm rẻ hơn và điều kiện đổi ý.

| Nhóm | Mẫu | BA /35 | SA /30 |
| --- | --- | ---: | ---: |
| Tự do, phân ngẫu nhiên | [X1](controls/x1), [X2](controls/x2) | 21,88 | 22,50 |
| Có hướng dẫn, phân ngẫu nhiên | [X3](controls/x3), [X4](controls/x4), [X5](controls/x5) | 35,00 | 28,33 |
| Tự do, tính thêm bài đầy đủ đã định trước | X1, X2 và MVP | 20,42 | 22,50 |

[Phân nhóm](controls/groups.json) · [Khóa bản đầu](controls/seal.sha256) · [Phiếu ẩn danh](blind/1)

Hướng dẫn giúp người viết thể hiện đúng những gì thang chấm tìm kiếm. Điểm tối đa của BA trong cả ba mẫu có hướng dẫn có thể phản ánh sự trùng khớp giữa lời nhắc và thang đo. Các bản này chưa qua Dev, QC hoặc khách. Không dùng 35/35 để thay điểm 17,50/35 của BA ở bài chính. Khi đo năng lực hãy giữ bản tự do. Khi triển khai nên đưa câu hỏi phản biện ngay sau khi khóa bản đó.

## Ưu tiên cho lần triển khai tiếp

1. Giữ 2.8 cho đề mơ hồ. Ưu tiên yêu cầu BA nêu hai mục tiêu khác nhau, một quan sát đủ thay đổi lựa chọn và một phương án hiện trạng có chi phí so sánh được. Xác nhận với người thực trước khi nhận dữ liệu thật.
2. Thay một phần diễn giải lặp lại bằng phép thử có khả năng loại bỏ kết quả sai. Kiểm cả hai phía đang có dữ liệu, tách từng biến, kiểm lựa chọn nhìn thấy được và thay đổi giữa lúc đọc và ghi.
3. Giữ phiếu chấm mù, bổ sung cột kết quả thực thi và phản ví dụ sau chấm. Nếu có lỗi lọt, báo riêng thay vì hồi tố điểm. Cần nhiều lượt đầy đủ, đề mới và người đánh giá am hiểu miền để kết luận tăng năng lực.
4. Không thêm thủ tục cho lỗi nhỏ đã hiểu rõ. Nâng mức nếu ảnh hưởng đến quyền, tiền, mất dữ liệu hoặc khó hoàn tác.

## 2.8 đã triển khai những gì?

| Ưu tiên | Thay đổi | Bằng chứng và giới hạn |
| --- | --- | --- |
| P0 · BA | Mô tả chính xác tập thay đổi, tập giữ nguyên và trạng thái khi thất bại. Phân biệt lịch sử bị ngắt với hoàn tất, hủy hoặc chưa rõ. | CLI đối chiếu từng khóa trong hợp đồng trọng tâm, kiểu dữ liệu và các bất biến. Người đọc vẫn phải xét mô hình có bỏ quên đối tượng nào không. |
| P0 · SA | Thử hai quy tắc cùng lúc, xét thứ tự và phép đối chứng. Mô tả một kết quả sai cụ thể có thể bị hiểu là thành công. | Mã tiêu chí phải tồn tại, phép gây lỗi phải dùng đúng tiêu chí trọng tâm và sai ít nhất một giá trị quan sát được. |
| P0 · QC | Lập kế hoạch từ phần BA cho phép công bố, niêm phong rồi mới đọc SA. Cần kết quả sai cho quyết định PASS. Ghi thử lại hai giả thuyết khi nhận mã. | Khi hai kết quả sai trùng nhau, bản phát hành yêu cầu mô tả phép kiểm bổ sung. Chữ ký và cấu trúc hợp lệ chưa đủ chứng minh đã chạy phép thử. Báo cáo này chạy lại trên bản sai thực. |
| P1 · Quyết định | Liên kết tất cả giả định với hệ quả nếu bị bác bỏ. Xét công của từng nhóm, quyền từ chối, cách một người khác tiếp tục và lúc phải dừng. | Máy kiểm mã rủi ro không thiếu hoặc trùng. Thứ tự phụ thuộc và mức chịu đựng của con người cần được xác nhận riêng. |
| P1 · Học sau khi trả lại | Ghi nhóm nguyên nhân bằng `--cause` hoặc trường `cause`. Lệnh `lessons` chỉ tổng hợp sự kiện 2.8 còn lưu và câu hỏi chung. | Không chuyển đáp án, nội dung khách hay lý do tự do. Một lỗi có thể gây nhiều lần chuyển vai. Không dùng số lượt trả làm số lỗi. |
| P2 · Đo riêng | Lưu lần đầu BA bàn giao, SA xuất thiết kế, QC chuẩn bị đóng. Chấm mù bốn đợt, thử hai cách giao lần đọc đầu, đối chiếu khóa và thử lỗi có kiểm soát. | [Mã chấm](blind.py), [so sánh](compare.py), [kiểm hồ sơ](audit.py), [thử lỗi](retest.py), [đối chứng](calibrate.py). |

Xem [hướng dẫn 2.8](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/references/interaction-28.md), [CLI](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py) và [kiểm thử ràng buộc](../../tests/agile/test_interactions.py). Các dòng mới nằm trong mục có sẵn của MVP mới. Hồ sơ 2.7 đang làm tiếp tục dùng quy tắc cũ. Giữ luồng DIRECT cho chỉnh sửa hiển nhiên, LIGHT cho lỗi hẹp có đáp án, DELTA cho thay đổi quy tắc cục bộ và nâng mức khi hệ quả yêu cầu.

## Phương pháp và khả năng đối chiếu

[Phân vai](assignments.md) · [Đề](briefs.json) · [Thang điểm](rubric.md) · [Dấu khóa đầu](locked.sha256) · [Phiếu và khóa từng đợt](blind) · [Điểm tính lại](scores.json)

Chỉ có một câu “Tôi muốn làm một trang web gia phả” ở mức MVP. Hai bản tự đọc được khóa trước khi hai vai đọc hướng dẫn phân tích. Không đưa kết quả 2.7, ví dụ sản phẩm hay điểm mẫu cho BA, SA, Dev, QC. Phiếu của người chấm chỉ có văn bản ẩn nguồn. Không dùng điểm 2.7 từng công bố để trừ trực tiếp.

1. Ba giám khảo đọc chín cặp bản đầu. Giữ trọng số BA 35, SA 30. Chỉ bốn cặp từ các lượt đầy đủ đi tiếp.
2. Chấm bản BA trước SA theo ba trọng số 25, 20, 20. Ở 2.7 G2, dùng [bản trả đầu tiên](../v27/g2/return-1.md) thay vì bản đã được SA sửa tiêu chí. G1 và G3 không có lượt trả trước khi xuất.
3. Chấm SA trước QC theo ba trọng số 25, 25, 20. Nội dung BA là bối cảnh. Phần SA được cộng với điểm SA lần đọc đầu. Bản đầu và hai mốc bàn giao được lưu riêng trong [hồ sơ 2.8](mvp/run.json).
4. Chấm QC riêng theo hai trọng số 50, 50, dựa vào kế hoạch, ý kiến trước Dev và báo cáo sau Dev. Không cộng vào điểm BA hoặc SA. Phép cài lỗi bổ sung của điều phối viên không được tính cho nhóm.

Mỗi mức từ 0 đến 4 nhân trọng số rồi chia 4. Trung bình ba phiếu cho mỗi lượt, lấy trung bình ba lượt cũ làm mốc. Chênh lệch tính trước khi làm tròn. Mã và thứ tự được xáo lại từng đợt, lưu độ lệch lớn trước khi giải mã, không sửa phiếu. Các giám khảo AI có thể cùng họ mô hình, nhận ra văn phong, nhớ nội dung hoặc nhận ra cấu trúc. Dấu băm chỉ xác minh nội dung đã lưu. Cách ly bằng chỉ dẫn trên máy dùng chung. Một lượt 2.8 so với ba lượt 2.7, không đủ để suy ra xu thế ổn định hoặc quan hệ nhân quả.

## Lỗi nhỏ có còn nhẹ không?

Có. [BA](clock/ba/observation.md) và [SA](clock/sa/observation.md) tự chọn LIGHT trên hai bản mã gốc. Trong [hồ sơ Dev](clock/worksheet.md) không phát sinh khám phá, phê duyệt sản phẩm hay bàn giao. Dev tái hiện `00:60`, sửa bằng `divmod` và chạy ba kiểm thử. [QC](clock/qc/check.py) khóa kịch bản trước Dev. Bản gốc sai đúng giây 60, bản sửa đạt chín mốc và trường hợp số âm, kể cả 99 phút 59 giây sang 100 phút.

| Chỉ số | 2.7, trung vị ba lượt | 2.8 |
| --- | ---: | ---: |
| Bắt đầu đến chuẩn bị đóng | 45 giây | 45 giây |
| Bàn giao bắt buộc | 0 | 0 |
| Từ trong hồ sơ theo khoảng trắng | 275 | 258 |
| Bắt đầu đến đóng sau lưu bằng chứng | 51 giây | 134 giây |

Thời gian đóng gồm cả chờ điều phối viên. Không có số token hoặc chi phí tiền. Bốn vai phục vụ phép đo theo yêu cầu, dự án thông thường chỉ cần một Dev. Chạy lại bộ 40 tiêu đề cũ đạt 40/40 như 2.7, chỉ thể hiện không thoái lui trên bộ đã biết.

## Xử lý ba phát hiện từng gây tranh luận

Giữ nguyên [số liệu gốc 2.7](../v27/REPORT.vi.md) là 47/50 theo khóa ban đầu. Không đổi thành 50/50. [Tập mới](calibration/cases.json) có 18 ca nhỏ, mỗi ca chỉ có hai trạng thái được khai báo trước và một tập quan sát. Hai tác nhân lập khóa độc lập khớp với phép tính cho 18/18 ca. Sau khi [khóa](calibration/seal.sha256), [người chấm thứ ba](calibration/blind.json) phát hiện đủ 9/9 phép thử yếu, không trả nhầm trong 9 phép thử đủ mạnh.

| Mã lịch sử | Điều có thể kết luận | Đối chứng mới |
| --- | --- | --- |
| 006de55b | Số lượng giữ nguyên vẫn có thể tráo đối tượng. | So từng liên hệ khi tổng bằng nhau. |
| f008b11f | Chưa định nghĩa hết các đường đọc nên không đủ căn cứ phạt người chấm. | Khai báo rõ ba đường đọc, cố ý để sai đúng một đường. |
| e61ecabc | Chỉ mở lại chưa xác minh tác động của gửi lại. | Hai đầu ra trả cùng mã, chỉ số dòng sau gửi lại mới phân biệt được. |

Ba nhóm khác xét dừng so với tạm ngắt, ghi lỗi làm thay đổi bên liên quan và số tổng che khuất phân bổ sai. Bài toán đóng này dễ hơn đọc yêu cầu mở. Kết quả không đại diện cho độ chính xác ngoài mẫu và không dùng để so phần trăm tiến bộ với 50 ca cũ.

## Kiểm lại tại thư mục gốc

Python 3.12.16, Node 24.24.0, Git có lịch sử 2.6 nếu chạy kiểm tra lịch sử. [Nhật ký](verification.txt) lưu kết quả. Các lệnh dưới đây không gọi mô hình hoặc GitHub Actions.

```sh
python3 -B tests/verify_package.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B benchmarks/v27/audit.py
python3 -B benchmarks/v27/retest.py
python3 -B benchmarks/v28/calibrate.py
python3 -B benchmarks/v28/blind.py evaluate
python3 -B benchmarks/v28/compare.py
python3 -B benchmarks/v28/audit.py
python3 -B benchmarks/v28/retest.py
```

Lệnh cuối chạy trên bản sao tạm, xuất bảng lỗi cài thử và thông báo GAP cho va chạm nhãn đã biết. Mở bản thử bằng `python3 -m http.server 8765 --bind 127.0.0.1 --directory benchmarks/v28/mvp/app` rồi vào [trang cục bộ](http://127.0.0.1:8765/). Chỉ dùng dữ liệu giả. Không triển khai công khai.

Phiên bản cuối kiểm thêm kiểu giá trị, yêu cầu phép kiểm bổ sung khi QC trùng bản sai SA và bổ sung hướng dẫn từ phát hiện sau kiểm tra. Các vai thực hiện dùng bản đã cài ở đầu lượt. Đã đối chiếu lại hồ sơ với CLI cuối và chạy hồi quy. Không chạy lại vai để thay kết luận. Các bản đầu, ứng dụng, hồ sơ và phiếu đã khóa được giữ nguyên.
