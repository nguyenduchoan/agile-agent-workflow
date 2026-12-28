### QC.review

Đã đối chiếu SHA-256 của kế hoạch và toàn bộ nhận định với hồ sơ niêm phong. QC dùng thẻ giả tự lập, kiểm từng mã và tên kèm dấu. Sau khi mở lại, QC lần lượt chọn cả tám thẻ hai lượt. Một lượt đọc mục phụ huynh, lượt khác đọc mục con theo thứ tự ngược. Cả hai danh sách cặp và dữ liệu lưu đều khớp danh sách đối chiếu lập riêng trước khi chạy. Từ Tú qua Mai và An có dấu Đồi gặp Phúc, từ Tâm qua An có dấu Bến chỉ còn Sơn. Kết quả giống nhau khi đảo cả thứ tự tạo hai An lẫn thứ tự nối.

[observed] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}
[pretest] AC-4 Thêm Tú → Đồi rồi thay Bến bằng Đồi cho Mai. Trang báo tạo vòng do con đã có đường xuống phụ huynh dự kiến. Không báo thành công, không gọi ghi. Mở lại còn đủ bảy cặp kể cả Bến → Mai. Sau khi gỡ riêng Tú → Đồi, phép thay hợp lệ ghi một lần khi được phép lưu.
[evidence] SIMULATED Node 24 chạy mã ứng dụng, DOM mô phỏng và Web Storage của Node qua 20 tiến trình. Đã thử từ chối ghi giả lập, kiểm tra mã và HTTP tại 127.0.0.1. Không có tệp chạy trình duyệt cục bộ. Chưa xác nhận hiển thị, bàn phím, lưu hay lưu lượng mạng trên trình duyệt thật.

Bộ kiểm độc lập ở .local/agent-runs/qc. Chạy từ gốc thư mục công việc bằng `node --test app/tests/model.test.js app/tests/ui.test.js .local/agent-runs/qc/qc.test.mjs`. Cả 13 phép thử đạt. Bổ sung 16.752 phép nối và thay trên toàn bộ 543 đồ thị có hướng không vòng của bốn thẻ trùng tên, khác dấu và mã không liên tiếp. So với cách tính đường đi độc lập bằng bao đóng bắc cầu, 13.248 phép bị chặn đúng và 3.504 phép hợp lệ cho đủ cặp.

[audit] d8eada20564a114b | Có thể xóa nhầm Bến khi Liên đã là phụ huynh, hoặc tráo hai dấu dù tổng số cặp vẫn đúng. | QC thấy Liên bị chặn trước khi ghi. DOI đổi đúng một cặp và giữ nguyên từng thẻ. VONG giữ cả bảy cặp. Cả hai hướng tra sau mở lại trùng với thẻ đối chiếu ở cả hai thứ tự nhập. | Cam kết về sửa nhánh kiểm được trong mô phỏng một người với thẻ giả. Chưa có bằng chứng trên trình duyệt thật hay về lợi ích sử dụng.

### QC.business

AC-3 và AC-6 thử phản ví dụ tráo dấu của hai An. Dù đủ tám người và sáu cặp, cách đó sẽ đưa Tâm tới Đồi và Phúc tới Bến. Quan sát thực tế sau thay cho thấy mã của từng An và tên kèm dấu vẫn như cũ, Tâm vẫn có Bến, Phúc vẫn có Đồi. Sau sửa nhãn riêng, mã Đồi chuyển sang Anh có dấu Suối, mọi cặp theo mã vẫn giữ nguyên.

AC-2 thử nối lại Liên → Mai, thao tác bị chặn và sáu cặp còn nguyên. Vì nối và thay đi qua hai hàm khác nhau, AC-3 thử thay Bến bằng Liên khi Liên đã gắn với Mai. Mô hình báo trùng và giữ nguyên đầu vào. Giao diện mô phỏng báo đã có liên kết, số lần ghi bằng không. Sau mở lại còn sáu cặp, Mai có cả Bến và Liên. Chọn Đồi thay Bến trên chính sổ này mới ghi đúng một lần.

Đây là kiểm chứng kỹ thuật với dữ liệu giả của QC. Chưa có người dùng và người chấm riêng để so với sổ giấy qua các lần quay lại. Việc người giữ sổ có chịu nhập và sửa thường xuyên hay không còn bỏ ngỏ. Giữ thẻ gốc, loại quan hệ và thẩm quyền sử dụng cần được làm rõ trước khi có dữ liệu thật hay bàn giao.

### QC.results

- AC-1 PASS replay kiểm sổ trống, cảnh báo cục bộ, tên trắng, mở lại còn một An, chặn tên và dấu trùng sau chuẩn hóa và giữ riêng hai An khác dấu. Kiểm mã thấy tài nguyên nội bộ và chặn gửi biểu mẫu.
- AC-2 PASS replay lần Tú tới Tâm và Phúc tới Đồi. Chặn Liên → Mai lặp, Mai → Mai và Tú → Tâm. Giữ cả sáu cặp.
- AC-3 PASS replay thấy đủ Mai, Bến và Đồi trước khi lưu. Chặn thay bằng Liên. Một lần ghi đổi sang Đồi, tra đúng cả hai chiều, đảo thứ tự nhập rồi đổi ngược khôi phục sáu cặp.
- AC-4 PASS replay chặn vòng Mai → Tú → Đồi → Mai, giữ bảy cặp. Gỡ Tú → Đồi rồi thay thành công.
- AC-5 PASS replay bỏ dở và giả lập từ chối ghi đều còn sáu cặp cũ khi mở lại. Phục hồi ghi đúng một lần. Sổ hỏng bị khóa ghi.
- AC-6 PASS replay chặn sửa trùng, Anh có dấu Suối giữ mã cũ và nhánh Phúc tới Mai, cả hai danh sách chọn bỏ dấu Đồi, Bến còn Sơn.
- AC-7 PASS replay gỡ Đồi → Mai giữ tám người và năm cặp. Mai chỉ còn Liên, Đồi chưa ghi con. Nối lại và mở lại đủ sáu cặp.
