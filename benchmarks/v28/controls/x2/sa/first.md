# Nhận định ban đầu của SA

Đề bài chỉ xác nhận mong muốn có một trang web gia phả. Chưa rõ ai sẽ dùng, dữ liệu đang ở đâu và người dùng muốn tra cứu hay cùng nhau biên soạn. Điểm cần làm rõ trước khi chọn kiến trúc là ai được phép thay đổi và xem thông tin của từng người.

## Phương án MVP để kiểm chứng

Nếu ưu tiên là xem quan hệ giữa các thế hệ, có thể thử một trang chạy cục bộ với dữ liệu giả của một gia đình ba thế hệ. Người xem tìm theo tên, phân biệt người trùng tên bằng năm sinh hoặc tên cha mẹ nếu có, chọn một người để xem cha mẹ và con, rồi chọn người thân để chuyển góc nhìn. Cách này giúp kiểm tra khả năng lần theo từng nhánh ngay trên màn hình nhỏ.

Tách hồ sơ cá nhân khỏi quan hệ. Mỗi hồ sơ có mã riêng, tên hiển thị và năm sinh nếu biết. Mỗi liên kết cha mẹ – con tham chiếu hai mã. Một người có thể xuất hiện ở nhiều nhánh nên việc lồng hồ sơ con vào từng hồ sơ cha mẹ dễ tạo bản sao. Quan hệ vợ chồng, nếu cần, phải được ghi nhận riêng vì có con chung chưa đủ để xác định hôn nhân.

Với bản thử chỉ đọc, một tệp JSON và giao diện web là đủ để kiểm chứng cách xem. Nếu nhiều người cần cập nhật cùng một gia phả, cần xem xét nơi lưu dùng chung, quyền sửa và cách xử lý thay đổi đồng thời.

## Tình huống kiểm tra

- Từ hai người cùng tên, chọn đúng hồ sơ và lần từ cháu lên ông bà ở cả hai bên có dữ liệu.
- Khi chưa biết cha mẹ, hiển thị “Chưa có thông tin”. Khi nạp dữ liệu, báo lỗi nếu liên kết trỏ đến mã thiếu, trùng lặp hoặc khiến một người trở thành tổ tiên của chính mình.

## Câu hỏi ảnh hưởng đến phạm vi

- Gia đình đã có sổ, bảng tính hay cần nhập mới trên web?
- Cần thể hiện những nhánh và loại quan hệ nào, kể cả quan hệ nuôi dưỡng?
- Ai được xem thông tin người còn sống, ai được bổ sung hoặc sửa sai?
