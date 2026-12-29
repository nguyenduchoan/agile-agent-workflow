# Góc nhìn kiến trúc hệ thống

Đề bài mới xác định chủ đề. Quyết định tốn kém nhất lúc này là chọn cách lưu quan hệ và ai có quyền xem, sửa. Tôi sẽ hỏi “Lần đầu mở trang, ai cần làm được việc gì, và hiện họ lấy thông tin từ đâu?”

## Ba mục tiêu cần phân biệt

- **Xem một nhánh đã được biên soạn.** Nếu một người giữ bản gốc, chỉ thỉnh thoảng cập nhật và gửi lại cho họ hàng, có thể thử trang tĩnh sinh từ bản gốc. Xây trình biên tập riêng dễ tạo hai bản lệch nhau.
- **Tra quan hệ giữa hai người.** Nếu câu hỏi thường gặp là “Hai người này có chung tổ tiên nào?”, cần định danh từng người và lần theo quan hệ. Một sơ đồ đẹp vẫn có thể buộc người xem dò từng nhánh. Hỏi thêm liệu chỉ cần thấy đường nối hay phải suy ra cách xưng hô. Đây là hai tiêu chí khác nhau.
- **Cùng bổ sung và xác minh.** Nếu nhiều chi gửi đính chính, cần biết ai quyết định khi hai nguồn mâu thuẫn. Cho sửa trực tiếp có thể ghi đè dữ kiện đang tranh luận. Tuy nhiên, nếu mọi thay đổi đều qua một người, mẫu góp ý có thể đủ.

## Phép kiểm trước khi chọn

Dùng giấy hoặc tệp cục bộ với tên giả. Vẽ hai nhánh có người trùng tên, một người có cả cha mẹ ruột và nuôi. Thử tìm đúng người rồi thêm quan hệ mà vẫn giữ các liên kết cũ. Nếu phải sao chép hồ sơ hoặc xoá một quan hệ, nên tách người và quan hệ có loại, dùng mã ổn định. Phép thử này chưa đủ để kết luận cần cơ sở dữ liệu đồ thị.

Thử tiếp hai đề xuất khác nhau về cùng năm sinh. Chỉ cân nhắc lưu đề xuất, nguồn và lịch sử duyệt trên web nếu quy trình thực sự cần xử lý song song.

Trước khi chia sẻ, cần xác định người ngoài gia đình có được xem thông tin người còn sống không. Nếu quyền xem khác nhau, kiểm tra cả dữ liệu trình duyệt nhận được. Ẩn trên sơ đồ vẫn có thể để lộ thông tin trong tệp tải về.
