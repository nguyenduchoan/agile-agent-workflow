# Agile Agent Workflow 2.10.0 · Kiểm định MVP và sửa lỗi nhỏ

30/12/2026 · [Mốc 2.9](https://github.com/nguyenduchoan/agile-agent-workflow/tree/b62364a2415ed2b99ac6dcee194de127c8f681fd) · [Mã 2.10](https://github.com/nguyenduchoan/agile-agent-workflow/tree/db6a970b35485fe7e4ef86ae22c8d9447b52516c) · [Cách đo](../README.md)

**Bản giao lần này thể hiện được tác vụ đặc trưng đã thiếu ở lượt trước.** Tác vụ đã có trong đề xuất của BA, được SA đối chiếu với phương án rẻ hơn và được kiểm tra trên Chrome. Vẫn còn khoảng trống khi xác nhận đích của một thao tác. Điểm hồ sơ tối đa của QC dễ che khuất vấn đề này.

## Đọc và chấm

Một MVP mới với bốn tác nhân BA, SA, Dev, QC. BA và SA đọc cùng yêu cầu ngắn, khóa riêng nhận định trước khi xem hướng dẫn chuyên môn. BA khám phá trước khi đề xuất. QC ghi kế hoạch từ gói BA rồi phản biện thiết kế trước Dev. Tách thư mục và quyền đọc bằng chỉ thị. Không có cách ly ở cấp hệ điều hành. Lượt mới so với bản gốc đã khóa của 2.9. Các cải tiến demo về sau không tham gia chấm.

Mỗi giai đoạn được chấm ba lần bằng gói đổi mã, cùng trọng số. Lấy trung bình điểm từng giai đoạn rồi cộng, làm tròn sau cùng. Không hòa giải. Hai giám khảo đọc tuần tự bốn giai đoạn đầu, khóa phiếu trước khi xem phần sau. Phần thực thi QC dùng ba người chấm mới. Nội dung hoặc biểu mẫu có thể gợi ra phiên bản.

| Vai | Điểm công bố 2.9 | Chấm lại 2.9 | Chấm 2.10 | Chênh lệch khi chấm lại cùng đợt |
|---|---:|---:|---:|---:|
| BA | 91,25 | 94,17 | 86,25 | −7,92 |
| SA | 86,25 | 86,25 | 91,25 | +5,00 |
| QC | 100 | 95,83 | 100 | +4,17 |

- BA cải thiện tiêu chí cho người xem. Hai giám khảo phát hiện một trường hợp hợp lệ mà tiêu chí chưa buộc kiểm đủ. Phần tự đọc giảm 2,92 điểm. Phần sau khám phá giảm 5 điểm.
- SA tăng ở phần tự đọc, từ 22,50 lên 27,50 trên 30. Phần thiết kế giữ 63,75 trên 70. Phép thử chưa cô lập được nguyên nhân khi thiếu căn cứ đầu vào. Vì hướng dẫn mới được giữ kín ở lượt tự đọc, chưa thể quy mức tăng cho hướng dẫn.
- QC đạt cả hai phần trên hồ sơ. Cần báo kèm độ nhạy và phản ví dụ độc lập. Dùng trung vị từng giai đoạn thì hai phiên bản cùng đạt 100 ở QC.

## Kiểm tra hành vi

- Bản sạch qua hai bộ thử. Trên 10 lỗi trong phạm vi đã khóa theo loại và tác động trước khi đọc mã, Dev phát hiện 9, QC phát hiện 10. Chín lỗi cùng phát hiện, một lỗi chỉ QC phát hiện, không có ca chưa kết luận hay lọt trong sáu ca trọng yếu. Phép biến đổi cụ thể được viết sau khi có mã.
- Trong sáu chẩn đoán bổ sung chọn sau khi xem mã, hai bộ cùng bỏ qua một đích điều hướng sai. Một phép thử bổ sung qua 56 lượt trên bản sạch và phát hiện hai hướng bị sửa sai. Giữ riêng hậu kiểm. Bổ sung hướng dẫn đối chiếu đích sau lần chạy.
- Bản gốc 2.9 phát hiện 8/10 khi gộp hai bộ, QC riêng 7/10. Các bộ lỗi khác nhau nên chưa đo được mức tăng trên dữ liệu tương đương.
- Sáu tiêu chí kỹ thuật được kiểm bằng mô phỏng và kiểm tra chéo trên Chrome ở 360 và 1.280 px. Một người chấm độc lập xem ảnh và nhật ký ủng hộ 4/4 năng lực, vẫn còn giới hạn về thiết bị và cách tiếp cận. Chưa thử với khách hàng. Giá trị chưa được xác nhận, phê duyệt còn chờ.

## Thử ngắn và chi phí

Bốn người đọc xử lý 12 cặp tình huống thuộc ba miền, mỗi người nhận một nửa cặp trong một điều kiện hướng dẫn. Cả hai điều kiện nhận diện đúng 9 hồ sơ cần sửa và 3 hồ sơ phải chặn. Theo khóa, nhóm cũ trả nhầm 4/12 hồ sơ hợp lệ, nhóm mới 1/12. Cả hai nhóm phản đối cùng một đáp án. Nhóm cũ còn nêu ba phản ví dụ riêng.

**Kết luận đảo chiều nếu xét lại chất lượng đề.** Theo khóa ban đầu, nhóm cũ đúng 20/24 và nhóm mới 23/24. Trong phân tích độ nhạy sau chấm, nếu chấp nhận ba phản ví dụ về biên, điều kiện đồng thời và mất ngữ cảnh thì kết quả lần lượt là 23/24 và 22/24. Nếu chấp nhận cả phản ví dụ thứ tư về biến gây nhiễu thì là 24/24 và 21/24. Giữ nguyên khóa gốc. Không coi chênh lệch trả nhầm là bằng chứng cải thiện. Cần người phân xử độc lập trước khi dùng đề mới. Cỡ mẫu nhỏ, khác người đọc, chưa chạy 12 cặp dự án đầy đủ.

| Chỉ số | 2.9 | 2.10 |
|---|---:|---:|
| Bàn giao MVP | 3 | 3 |
| Số từ theo khoảng trắng | 8.094 | 7.764 |
| Từ bắt đầu đến chuẩn bị đóng, giây | 1.285 | 1.327 |
| Bàn giao bắt buộc LIGHT | 0 | 0 |

Bài sửa lỗi nhỏ từ sai 1/12 thành đúng 12/12. Thời gian trên gồm cả chờ, chưa đo được công riêng của từng tác nhân. Thiết lập thử dùng bản ứng viên. Bản sau làm rõ lời nhắc phác thảo và tránh truy cập nhãn bằng chứng rỗng. Bộ kiểm workflow trên Linux qua 193 bài. Không suy rộng từ một lượt chạy.

Giữ riêng đề, ứng dụng, khóa, mã thử và phiếu gốc để tránh lộ đáp án trong gói cài. Ưu tiên lần sau là kiểm hai chiều bằng thao tác thật, tạo tình huống thiếu căn cứ và dùng đề mới để so sánh ghép cặp.
