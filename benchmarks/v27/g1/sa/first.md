# Nhận định ban đầu của SA

Đề bài chỉ xác nhận mong muốn làm một trang web gia phả. Chưa rõ người dùng muốn tra cứu một gia phả đã có hay cùng người thân lập cây từ đầu. Hai nhu cầu này dẫn đến cách nhập liệu và quản lý quyền sửa khác nhau.

## Giả thuyết cần kiểm chứng

Có thể thử một lát cắt nhỏ trên trình duyệt. Người xem chọn một người, nhận ra cha mẹ và con của họ, rồi chuyển sang một người thân mà vẫn biết mình đang xem nhánh nào. Nếu cần lập cây, thử thêm một người con, gắn với cha mẹ đã có và sửa một liên kết nhập nhầm. Qua đó có thể đánh giá riêng việc đọc cây và việc cập nhật gia phả.

## Mô hình đề xuất để thử

- Mỗi người có mã riêng, tên hiển thị và năm sinh nếu biết. Tên có thể trùng, năm sinh có thể thiếu, nên dùng mã để liên kết.
- Lưu quan hệ cha mẹ với con bằng cặp mã có hướng. Từ đó truy ra cả hai chiều khi hiển thị. Một người có thể xuất hiện ở nhiều nhánh mà vẫn dùng chung một hồ sơ. Không tự suy ra hôn nhân từ việc có con chung.
- Khi thêm liên kết, kiểm tra hai người tồn tại, tránh trùng cặp, tự liên kết và vòng tổ tiên. Gỡ liên kết vẫn giữ hồ sơ hai người để có thể sửa sai.

Một trang chạy cục bộ với dữ liệu giả ba thế hệ là đủ để thử giả thuyết đầu tiên. Dùng hai người trùng tên và một người chỉ biết mẹ để kiểm tra cách phân biệt và hiển thị thông tin thiếu. Chưa có căn cứ chọn dịch vụ lưu trữ hay cơ chế đăng nhập.

## Điểm cần làm rõ trước khi chốt

1. Ai sẽ xem, ai được sửa và thông tin nào cần giữ riêng tư?
2. Gia đình đã có dữ liệu ở dạng nào, khoảng bao nhiêu người và bao nhiêu đời?
3. Có cần thể hiện vợ chồng, cha mẹ nuôi hoặc nhiều cuộc hôn nhân ngay ở lần dùng đầu tiên không?
