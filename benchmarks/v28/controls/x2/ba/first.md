# Nhận định ban đầu của BA

Đề bài chỉ xác nhận mong muốn có một trang web gia phả. Chưa rõ người dùng cần tự lập cây, tra cứu một gia phả có sẵn hay cùng họ hàng bổ sung thông tin. Lựa chọn này sẽ quyết định luồng chính và quyền sửa dữ liệu.

## Giả thuyết để thử ở mức MVP

Một người ghi chép gia đình muốn biết một thành viên thuộc nhánh nào và kiểm tra các mối quan hệ sau khi nhập. Tôi đề xuất thử luồng sau bằng dữ liệu giả trên máy cục bộ.

1. Tạo hồ sơ một người với tên gọi. Cho phép để trống năm sinh, năm mất vì thông tin các thế hệ trước có thể thiếu.
2. Khi thêm cha, mẹ hoặc con, chọn hồ sơ đã có hoặc tạo mới. Cần phân biệt những người trùng tên và tránh tạo lại cùng một người ở nhiều nhánh.
3. Mở sơ đồ từ một thành viên, xem các thế hệ liền kề, chuyển sang người thân và sửa liên kết bị gán nhầm.

Phép thử có thể dùng một gia đình ba thế hệ gồm hai người trùng tên. Người thử cần tìm đúng người theo quan hệ, sửa một liên kết rồi mở lại để kiểm tra. Gỡ liên kết phải giữ nguyên hồ sơ. Hệ thống cần ngăn việc gán một người làm tổ tiên của chính họ.

## Những câu hỏi có thể làm thay đổi đề xuất

- Ai sẽ dùng trang đầu tiên và họ cần hoàn thành việc gì? Nếu mục tiêu là tra cứu gia phả đã có, cần xem dữ liệu nguồn trước khi ưu tiên nhập tay.
- Cây cần thể hiện những quan hệ nào, kể cả vợ chồng, con nuôi và các lần kết hôn? Câu trả lời ảnh hưởng đến cách lưu và trình bày quan hệ.
- Ai được xem thông tin người còn sống, ai được sửa và có cần duyệt thay đổi không? Chưa có căn cứ để mặc định công khai gia phả.

Đây là phương án kiểm chứng ban đầu. Phạm vi MVP còn mở.
