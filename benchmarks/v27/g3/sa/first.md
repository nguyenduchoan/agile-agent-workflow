# Nhận định ban đầu của SA

Đề bài chỉ xác nhận mong muốn làm một trang web gia phả. Chưa rõ gia đình đã có dữ liệu để tra cứu hay cần cùng nhau lập phả hệ từ đầu. Câu trả lời sẽ quyết định có cần chức năng nhập liệu và phân quyền ngay trong bản thử hay không.

## Giả thuyết để thử ở mức MVP

Có thể kiểm tra giá trị của trang bằng một việc cụ thể là tìm một người, xem cha mẹ và con của người đó, rồi chuyển sang một người thân để xem tiếp. Dùng một bộ dữ liệu giả ba thế hệ, có người trùng tên, người chưa rõ năm sinh và người chỉ biết một bên cha hoặc mẹ. Những trường hợp này giúp phát hiện khi giao diện khiến người xem nhận nhầm người hoặc hiểu nhầm thông tin còn thiếu.

Mỗi người nên có mã riêng, tên hiển thị và năm sinh nếu biết. Lưu từng liên kết cha/mẹ – con bằng mã của hai người. Cách này cho phép cùng một người xuất hiện ở nhiều nhánh mà không cần nhân bản hồ sơ. Không tự suy ra quan hệ vợ chồng từ việc có con chung. Nếu thử nhập liệu, cần kiểm tra liên kết trùng và ngăn một người trở thành tổ tiên của chính mình.

Nếu mục tiêu chỉ là tra cứu, có thể thử cục bộ với dữ liệu mẫu trong một tệp và giao diện hiển thị vài thế hệ quanh người đang chọn. Nếu nhiều người cần cập nhật chung, cần xem xét nơi lưu dữ liệu tập trung, quyền sửa và cách xử lý hai thay đổi mâu thuẫn. Chưa đủ căn cứ để chọn kiến trúc triển khai.

## Những điểm cần làm rõ trước khi chốt phạm vi

- Ai sử dụng trang đầu tiên và họ cần làm việc gì thường xuyên nhất?
- Dữ liệu hiện ở dạng nào, có khoảng bao nhiêu người và bao nhiêu đời?
- Gia đình cần xem theo một dòng họ hay cả hai phía? Cần thể hiện những quan hệ nào ngoài cha mẹ và con?
- Ai được xem thông tin người còn sống, ai được chỉnh sửa và ai xác nhận khi có ý kiến khác nhau?

Bản thử chỉ dùng dữ liệu giả tại máy, không công bố.
