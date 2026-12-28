# Lượt đọc đầu của SA cho MVP gia phả

“Tôi muốn làm một trang web gia phả” xác nhận mong muốn về hình thức. Chưa rõ ai dùng, để làm gì và ai chịu trách nhiệm khi thông tin thay đổi. Các khả năng dưới đây là giả thuyết để kiểm tra. Phạm vi vẫn mở.

## Mục tiêu nào cần kiểm tra trước?

Tôi tạm hiểu công việc chính có thể là giúp một người tìm đúng họ hàng và lần theo quan hệ giữa hai người. Một khả năng khác là giúp người giữ gia phả đối chiếu và cập nhật dữ liệu từ nhiều nhánh.

**Phản ví dụ.** Hai nhánh cùng ghi một người bằng tên thường gọi và tên khai sinh, nhưng ghi khác năm sinh. Một cây hiển thị đẹp vẫn có thể khiến người xem tưởng đó là hai người. Nếu khó khăn chính nằm ở việc xác minh danh tính, làm cho cây dễ tra cứu hơn vẫn để nguyên phần tốn công nhất.

## Câu hỏi và bằng chứng cần tìm

1. Lần gần nhất cần đến gia phả, ai bắt đầu, họ muốn có kết quả gì và mắc ở bước nào? Xin mô tả lại thao tác bằng dữ liệu giả. Việc phải dò nhiều trang để tìm đường nối khác với việc phải hỏi lại nhiều người để xác minh một bản ghi.
2. Gia đình cần thể hiện những quan hệ nào? Khi hai nguồn mâu thuẫn, ai được quyết định và thông tin nào phải giữ lại? Cách xử lý một quan hệ nuôi dưỡng song song với quan hệ huyết thống sẽ cho biết mô hình một cặp cha mẹ duy nhất có làm mất dữ liệu hay không.
3. Ai được xem, sửa hoặc chia sẻ thông tin người còn sống? Cần xác định liệu cùng một người dùng có được thấy tên, ngày sinh và liên kết họ hàng hay chỉ một phần. Ẩn tên vẫn có thể để lộ danh tính qua người thân.

## Ranh giới và tính nhất quán

Cần phân biệt một người với các tên gọi và lời khai về người đó. Gộp nhầm hai người có thể nối sai cả nhánh. Nếu có sửa dữ liệu, cần thử trường hợp thao tác bị gián đoạn giữa lúc chuyển quan hệ và xóa bản trùng. Sau khi mở lại, kiểm tra có mất liên kết, còn liên kết tới người đã xóa hay có người trở thành tổ tiên của chính mình không.

## Phép so sánh ít tốn công

Trước khi xây trang web, dùng cùng một bộ dữ liệu giả cục bộ để so sánh bản danh sách có thể tìm kiếm kèm mã người thân với bản phác cây trên giấy. Thử tìm đường quan hệ giữa hai người trùng tên với người khác trong họ, rồi xử lý một lời khai trái với bản ghi cũ. Đổi thứ tự hai cách thử, ghi thời gian, số lần chọn nhầm người và thông tin bị mất sau khi sửa.

Nếu danh sách cho kết quả đúng tương đương và nhanh ngang hoặc hơn, ưu tiên kiểm tra tiếp cách tổ chức dữ liệu đơn giản. Đảo hướng sang thử giao diện cây nếu người thử liên tục dò sai nhánh trên danh sách và tìm đúng nhanh hơn trên cây. Nếu cả hai cùng vướng ở việc xác minh, cần làm rõ quy trình đối chiếu trước. Đây là đề xuất thử nghiệm, chưa có kết quả thực tế.
