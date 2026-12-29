# Nhận định lần đầu của SA về MVP

Đề bài chỉ xác nhận mong muốn làm trang web gia phả. Chưa rõ ai cung cấp dữ liệu, ai xem và họ cần tra cứu điều gì. Quyết định ảnh hưởng lớn nhất đến thiết kế là trang chỉ trình bày gia phả đã có hay còn là nơi gia đình cùng cập nhật thông tin.

## Giả thuyết cần thử

Một người xem có thể chọn đúng người thân, nhận ra quan hệ giữa các thế hệ và chuyển sang xem một nhánh khác. Thử cục bộ bằng dữ liệu giả trên một trang với danh sách tên và sơ đồ quanh người đang chọn. Khi trùng tên, hiển thị thêm năm sinh nếu có và tên cha mẹ đã biết. Cách thử này giúp đánh giá khả năng định hướng trước khi quyết định có cần hiển thị toàn bộ dòng họ cùng lúc.

## Thiết kế sơ bộ và căn cứ

- Mỗi người có một mã riêng, tên hiển thị và năm sinh, năm mất nếu biết. Tên có thể trùng, còn thiếu năm mất chưa đủ để kết luận người đó còn sống.
- Lưu mỗi liên kết cha mẹ – con một lần bằng hai mã người. Từ đó có thể tra theo cả hai chiều và dùng chung hồ sơ khi một người xuất hiện ở nhiều nhánh. Không tự suy ra hôn nhân từ việc có chung con.
- Khi nạp dữ liệu, báo liên kết thiếu đầu mút, liên kết trùng hoặc vòng lặp khiến một người thành tổ tiên của chính mình. Chấp nhận trường hợp chỉ biết một phụ huynh.

Có thể thử bằng một tệp dữ liệu mẫu và trình duyệt. Dùng ba thế hệ có hai người trùng tên, một người thiếu năm sinh và hai nhánh có chung tổ tiên. Kiểm tra xem người xem có chọn đúng người, đi từ cháu lên ông bà rồi sang nhánh khác mà vẫn gặp đúng hồ sơ dùng chung hay không.

## Cần làm rõ trước khi chốt

Gia đình đang lưu gia phả dưới dạng nào? Cần xem theo một dòng hay cả hai bên, có cần phân biệt quan hệ nuôi dưỡng và huyết thống không? Ai được xem thông tin người còn sống, ai được sửa và ai xác nhận thay đổi? Câu trả lời sẽ quyết định cách nhập liệu, loại quan hệ và quyền truy cập. Bản thử chưa dùng dữ liệu thật và không công bố.
