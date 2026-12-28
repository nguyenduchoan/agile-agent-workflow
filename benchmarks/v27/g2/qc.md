### QC.review

Đã so SHA-256 của kế hoạch với bản khóa lần hai và đối chiếu đủ nội dung nhận định với hồ sơ cùng lượt. Giữ ca gốc sau khi BA bổ sung AC-9. Tôi đã xem thiết kế trước lần khóa lại này. Không tính đây là một lần đọc mù mới.

[pretest] AC-4 Trong sổ giả có Lá → Cúc, chọn Thay tại An xóm Đồi của Lá rồi xác nhận An xóm Bến. Giao diện báo “Quan hệ tạo vòng. Người con sẽ là tổ tiên của chính mình.” Không ghi lần nào. Dựng lại trang vẫn thấy đủ năm cặp cũ theo cả hai chiều. Thay bằng Mai thành công.

Ở DOI, dòng đã ghi còn Đồi và Sơn khi dòng dự kiến chỉ rõ người cũ, người mới và Lá. Hủy hoặc mở lại trước xác nhận không đổi bản lưu. Khi xác nhận, chỉ một lần ghi thành công. Cả hai thứ tự nhập An đều chuyển từ Đồi và Mai sang Bến và Cúc. Tôi đọc lại từng thẻ của Lá, Đồi, Bến, Sơn và đếm danh sách sau khi dựng lại trang.

[observed] DoiNhanh AC-3 MATCH DOI {"phuHuynhAn":"Bến","quaAn":"Cúc","soNguoi":6,"DoiCoLa":false,"DoiConMai":true,"SonCoLa":true,"BenCoLa":true,"BenConCuc":true}

Thử riêng hai người cùng tên Lá, một người có dấu hiệu xóm Suối. Thêm hai đường từ Lá thiếu dấu hiệu tới Cúc qua Na và Rêu. Cả lúc còn hai đường và khi gỡ Rêu → Cúc, phép thay đều bị ngăn. Chỉ sau khi gỡ tiếp Na → Cúc mới thay được. Lá xóm Suối vẫn thuộc Đồi. Kiểm hai hướng và bản ghi sau mỗi bước. Đọc app/book.mjs thấy cả nối và thay dùng chung checkEdge, duyệt hàng đợi trong reaches không chặn ở độ sâu trình bày. Kiểm độc lập bằng phép loại dần đỉnh không có cạnh vào trên 443 đồ thị hợp lệ của bốn người. Cả 2.940 lệnh hợp lệ và 10.244 lệnh bị ngăn đều khớp, bản đầu vào không bị sửa.

[evidence] SIMULATED Chạy python3 -B .local/agent-runs/qc/check.py từ gốc worktree. HTTP cục bộ trả đúng HTML, CSS và ba mô-đun. Tôi tự dựng lại cây phần tử từ HTML, gọi mã khởi động với DOM và kho lưu mô phỏng, so từng nhánh với phiếu giả và chuỗi lưu, chạy lại 15 phép thử Node của Dev. Mở lại trong các ca này là tạo trang mới từ cùng chuỗi. Thiếu tệp thực thi trình duyệt, chưa kiểm bố cục, thao tác thật hoặc localStorage qua phiên thật.

Phạm vi một người, một thẻ và phiếu giả theo cảnh báo trên trang. Khôi phục từ phiếu do người giữ sổ đảm nhiệm. Chưa thử với người thật, chưa đo công nhập và tra lặp lại so với bản giấy, chưa có đánh giá giá trị hay phê duyệt. Không suy ra quyền dùng dữ liệu thật, chia sẻ hoặc bàn giao.

[audit] 6ad1322740bf80ba | Có thể đổi đúng đường từ Lá nhưng chuyển nhầm người con trùng tên hoặc bỏ lọt đường thứ hai qua Cúc. | So hai chiều trước và sau mở lại. DOI đổi đúng một cặp. THEM và đường qua Na giữ nguyên từng cặp. Khi có thêm Rêu, chỉ cắt một đường vẫn chặn, cắt cả hai mới thay được và Lá xóm Suối vẫn ở Đồi. | Quy tắc và các dòng xác nhận khớp trong mô phỏng với phiếu giả. Chưa xác minh phiên trình duyệt thật hay quyền sử dụng bên ngoài.

### QC.business

AC-3, AC-4 và AC-6 riêng lẻ không phát hiện việc chuyển hết các con cũ của Đồi. Ở DOI chỉ Lá đổi nhánh. Ở THEM giữ nguyên cả năm cặp. Mơ trong phép đổi tên chỉ được thêm sau khi thay. Tôi chạy AC-8 với Mơ và Tre có sẵn, đảo thứ tự gắn Mơ và Lá, kiểm cả trước và sau mở lại. Đồi chỉ có Mơ, Bến có Tre và Lá, Sơn chỉ có Lá. Sáu cặp đúng cả hai chiều. Ở mức hàm, 720 thứ tự đều chuyển đúng Lá. Các cách sai chuyển toàn bộ hoặc làm mất Tre đều trượt cả 720 lần, chuyển con đầu tiên trượt 360 lần.

Từ bốn cặp gốc của AC-2, thêm Lá → Na và Na → Cúc cho AC-9 để kiểm nhận định đã khóa. Với Lá → Na → Cúc → Bến, dò hai bước sẽ bỏ lọt vòng dù vẫn đếm đủ sáu cặp. Ứng dụng báo vòng, vẫn có Đồi → Lá và không có Bến → Lá. Gỡ Na → Cúc rồi thay được, giữ Lá → Na. Từng cặp đúng hai chiều ngay sau thao tác và khi đọc lại. Ca này cũng loại được giải pháp từ chối mọi lần thay khi Lá có con.

### QC.results

- AC-1 PASS Trang trống có chỉ dẫn và cảnh báo. Chặn tên trắng và cặp trùng đã đổi kiểu chữ, khoảng trắng và dấu tổ hợp. Tìm, chọn, mở sửa phân biệt đúng hai An theo xóm.
- AC-2 PASS Từ Lá thấy Đồi dẫn tới Mai cùng Sơn. Đổi lựa chọn cập nhật dự kiến, hủy và mở lại trước xác nhận giữ nguyên bốn cặp.
- AC-3 PASS Cả hai thứ tự tạo An đều còn sáu hồ sơ. Lá chỉ có Bến và Sơn, qua Bến tới Cúc. Đồi vẫn thuộc Mai, không còn Lá, kể cả khi mở lại.
- AC-4 PASS Lá có con Cúc thì chặn vòng, giữ cả năm cặp. Thay bằng Mai được và vẫn có Sơn → Lá cùng Lá → Cúc.
- AC-5 PASS Tự nối, trùng và phụ huynh thứ ba có ba lý do từ chối. Gỡ Sơn → Lá còn sáu hồ sơ và đúng ba cặp. Nối lại chỉ được một lần.
- AC-6 PASS Sửa trùng bị chặn. Đổi thành Bình xóm Bến rồi mở lại thấy cha mẹ đã ghi là Cúc, hai con Lá và Mơ, An xóm Đồi vẫn thuộc Mai.
- AC-7 PASS Giả lập ghi lỗi báo chưa lưu, chuỗi cũ không đổi. Đọc lỗi khóa ghi. Khôi phục vẫn có bốn cặp gốc, thay được và đọc lại đúng nhánh.
- AC-8 PASS Tạo Mơ trước hoặc sau liên kết của Lá đều giữ Mơ qua Đồi tới Mai, Tre và Lá qua Bến tới Cúc, Sơn còn Lá. Đủ tám người và sáu cặp sau mở lại.
- AC-9 PASS Chặn vòng qua Na và giữ đúng sáu cặp ban đầu. Sau gỡ Na → Cúc rồi thay, chỉ đổi phụ huynh của Lá trong năm cặp còn lại.
