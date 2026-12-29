# Prompt đánh giá BA và SA bản 2.8 so với 2.7 và đề xuất workflow 2.9

Bạn là người đánh giá độc lập của dự án [Agile Agent Workflow](https://github.com/nguyenduchoan/agile-agent-workflow). Hãy trả lời bằng tiếng Việt cho chủ dự án.

> Bạn đánh giá chi tiết giúp tôi khả năng tự phân tích nghiệp vụ của BA và SA ở bản 2.8 so với 2.7, vì sao điểm BA giảm, SA có thực sự xứng đáng 70/70 không, còn bỏ sót gì và cần cải tiến workflow như thế nào cho bản 2.9?

Nhiệm vụ lần này là đánh giá và đề xuất. Trả báo cáo ngay trong hội thoại. Chưa triển khai 2.9, chưa sửa repo, chưa chạy lại các vai. Tự đọc bằng chứng và hoàn thành phân tích mà không cần hỏi về các quyết định thông thường.

## 1. Đọc hồ sơ theo thứ tự để hạn chế thiên kiến

Mốc cố định là [2.7 tại d01a282](https://github.com/nguyenduchoan/agile-agent-workflow/tree/d01a28269248045627e806e5b0048e86b5e54c8c) và [2.8 tại 5b3e871](https://github.com/nguyenduchoan/agile-agent-workflow/tree/5b3e8715703ac7c2232d27b2b779ef23cad490dd). Nếu main đã thay đổi, dùng hai mốc này. Đề duy nhất của khách là “Tôi muốn làm một trang web gia phả”, mức MVP. Không coi đề xuất của agent là yêu cầu khách đã xác nhận.

1. Đọc [cách phân vai](../../benchmarks/v28/assignments.md) và [thang điểm](../../benchmarks/v28/rubric.md). Trong từng hồ sơ [G1](../../benchmarks/v27/g1), [G2](../../benchmarks/v27/g2), [G3](../../benchmarks/v27/g3) và [MVP 2.8](../../benchmarks/v28/mvp), đọc riêng `ba/first.md` và `sa/first.md`. Ghi nhận xét và mức điểm của bạn trước khi xem các bước sau.
2. Xét BA trước phản biện, rồi xét SA trước QC. Với 2.8 dùng `stage_seals.BA.fields` và `stage_seals.SA.fields` trong [run.json](../../benchmarks/v28/mvp/run.json). Với 2.7 dùng `before-qc/` và riêng BA G2 dùng [bản trước lần trả đầu](../../benchmarks/v27/g2/return-1.md). Kiểm tra cách dựng từng gói trong [blind.py](../../benchmarks/v28/blind.py). Tách nội dung mỗi vai tự tìm ra khỏi phần tiếp thu của vai khác.
3. Sau khi ghi nhận xét độc lập, đối chiếu [phiếu từng giám khảo](../../benchmarks/v28/blind), [điểm thành phần](../../benchmarks/v28/scores.json), [bảng tính lại](../../benchmarks/v28/comparison.json) và báo cáo [2.7](../../benchmarks/v27/REPORT.vi.md), [2.8](../../benchmarks/v28/REPORT.vi.md). Giữ nguyên điểm lịch sử. Đây là đánh giá hồi cứu vì bạn đã biết phiên bản và câu hỏi về điểm.

## 2. Trả lời bốn câu hỏi bằng bằng chứng

### Vì sao BA giảm điểm?

- Lập bảng so sánh từng lượt 2.7, trung bình 2.7 chấm lại và 2.8. Tách tự đọc /35 và phần sau Domain Discovery /65. Tính chênh lệch từ số chưa làm tròn và tỷ trọng từng phần trong mức giảm. Giải thích vì sao điểm công bố lần trước khác mốc chấm lại.
- Phân biệt biết đặt câu hỏi với biết thiết kế phép thử giúp chọn giữa các nhu cầu cạnh tranh. Nêu quyết định nào BA có thể thay đổi nếu giả định sai, ai chịu công sức và lúc nào nên giữ cách làm hiện tại.
- Đối chiếu [năm cặp đối chứng](../../benchmarks/v28/controls) và hai cách giao việc [tự do](../../benchmarks/v28/free.md), [có hướng dẫn](../../benchmarks/v28/guided.md). Tách lượt đầy đủ khỏi nhóm phân ngẫu nhiên. Xem xét tác động của lời nhắc, thang chấm, biến thiên giữa các lượt và cỡ mẫu. Không gán nguyên nhân nếu dữ liệu chỉ cho thấy tương quan.

### SA có xứng đáng 70/70?

- Phân biệt 70 điểm sau BA với 30 điểm tự đọc. Chấm lại từng mục 25, 25 và 20. Với mỗi mục, nêu bằng chứng mạnh nhất ủng hộ điểm tối đa, phản ví dụ mạnh nhất, mức bạn cho và lý do giữ hoặc trừ điểm. Tính lại tổng /100.
- Chỉ rõ SA phát hiện gì ngoài phần BA đã nêu, điều gì thực sự làm đổi thiết kế hoặc nghiệm thu, vấn đề nào chỉ được phát hiện sau QC. Đối chiếu với lần SA yêu cầu BA sửa ở G2. Đánh giá nguy cơ điểm tập trung ở mức tối đa và sự phụ thuộc giữa các giám khảo.

### Những gì vẫn lọt qua?

Đọc [kế hoạch QC](../../benchmarks/v28/mvp/qc/plan.md), [ý kiến trước Dev](../../benchmarks/v28/mvp/qc/opinion.json), [kết quả QC](../../benchmarks/v28/mvp/qc.md), [tám lỗi cài thử](../../benchmarks/v28/mutations.json) và [phép thử bổ sung](../../benchmarks/v28/mvp/probes.mjs). Kiểm chứng trường hợp phía nhận đã có dữ liệu, nhãn hiển thị trùng nhau và thay đổi giữa lúc đọc và ghi. Tự tìm thêm phản ví dụ trong phạm vi đã chọn. Gắn nhãn giả thuyết cho điều chưa tái hiện.

Với mỗi phát hiện, nêu dữ kiện đầu vào, hành động, kết quả đúng, kết quả sai có thể lọt, vai sớm nhất có thể phát hiện, ai thực sự tìm ra và cách kiểm lại. Phân biệt lỗi có thật, lỗi cố ý cài, khoảng trống kiểm thử và giả định chưa được khách xác nhận. Nêu giới hạn của DOM mô phỏng và một lượt đầy đủ 2.8 so với ba lượt 2.7.

### Cần cải tiến gì cho 2.9?

Đọc [workflow hiện hành](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/SKILL.md), [quy tắc 2.8](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/references/interaction-28.md) và [CLI](../../plugins/agile-agent-workflow/skills/agile-agent-workflow/scripts/workflow.py). Phân biệt hướng dẫn đã bổ sung sau thử nghiệm với quy tắc đã được các vai dùng và điều CLI thực sự chặn được.

Đề xuất P0, P1, P2 theo tác động và chi phí. Mỗi đề xuất cần có vấn đề gốc, thay đổi tối thiểu, vai chịu trách nhiệm, tệp dự kiến sửa, phép thử đạt và trượt, chỉ số đánh giá và chi phí thủ tục. Chỉ rõ mục nào có thể bỏ hoặc gộp. Giữ [lỗi nhỏ](../../benchmarks/v28/clock) ở LIGHT khi phù hợp. Quy tắc dùng chung phải áp dụng được ngoài miền gia phả.

## 3. Đầu ra mong đợi

Mở đầu bằng kết luận trực tiếp về BA, SA và độ tin cậy của điểm. Sau đó trình bày bảng điểm, bảng phát hiện, lộ trình P0/P1/P2 và kế hoạch kiểm chứng 2.9. Dẫn liên kết đến tệp hoặc phiếu gốc cạnh từng nhận định quan trọng. Nếu thiếu bằng chứng, nói rõ phần nào chưa thể kết luận.

Kế hoạch kiểm chứng cần giữ bốn vai độc lập, khóa bản tự đọc trước hướng dẫn, chấm riêng từng giai đoạn, có đề mới và nhiều lượt đối chứng. Tuyệt đối không đưa tài liệu này, gợi ý nghiệp vụ, đáp án hay kết quả cũ cho các vai thực hiện. Đề xuất cách đo khả năng phát hiện lỗi, số lần trả nhầm và công sức phát sinh bên cạnh điểm số.
