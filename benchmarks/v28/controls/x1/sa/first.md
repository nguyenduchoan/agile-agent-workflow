# Nhận định ban đầu của SA

Đề bài “Tôi muốn làm một trang web gia phả” xác định nền tảng và chủ đề. Chưa rõ ai sẽ dùng, họ đã có gia phả hay đang lập mới, và việc quan trọng nhất là xem một nhánh, tra quan hệ hay cập nhật dữ liệu. Đây là những câu hỏi có thể thay đổi cả cách tổ chức thông tin lẫn quyền truy cập.

## Giả thuyết để thử ở mức MVP

Một người chọn một thành viên và lần theo các thế hệ để biết người đó thuộc nhánh nào. Có thể thử bằng sơ đồ nhỏ, mở chi tiết từng người và chuyển sang cha, mẹ hoặc con. Nếu đã có dữ liệu, một bộ mẫu nạp sẵn đủ để kiểm tra cách xem. Nếu mục tiêu là lập gia phả từ đầu, cần thử thêm thao tác tạo người và nối họ với người đã có.

## Căn cứ và tình huống cần kiểm chứng

- Hai người có thể trùng tên, một người có thể xuất hiện ở nhiều nhánh. Nên cấp mã riêng cho từng người và lưu quan hệ bằng mã. Khi chọn người cùng tên, có thể hiện thêm năm sinh hoặc tên cha mẹ nếu biết.
- Với quan hệ cha mẹ – con, có thể suy ra chiều ngược lại từ cùng một liên kết. Cần ngăn tự liên kết và vòng lặp tổ tiên. Chưa biết cha hoặc mẹ vẫn nên xem được phần gia phả đã biết.
- Thử cục bộ bằng dữ liệu giả gồm ba thế hệ, hai người trùng tên và một người chỉ biết mẹ. Kiểm tra xem chọn từng người có dẫn đến đúng nhánh và từ con quay về mẹ có mở đúng hồ sơ ban đầu không.

## Cần làm rõ trước khi chốt

1. Người dùng muốn bắt đầu từ một thủy tổ hay tìm bất kỳ thành viên nào? Cần thể hiện cả hai bên nội ngoại, vợ chồng, quan hệ nuôi dưỡng thế nào?
2. Dữ liệu hiện ở dạng nào, khoảng bao nhiêu người và ai có quyền xác nhận sửa đổi?
3. Ai được xem thông tin người còn sống? Gia đình có mong muốn chia sẻ công khai phần nào không?
