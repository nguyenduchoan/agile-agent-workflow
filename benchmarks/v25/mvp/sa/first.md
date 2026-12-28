# Lượt đọc đầu của SA

Đề bài duy nhất là “Tôi muốn làm một trang web gia phả”. Câu này xác định hình thức và chủ đề. Chưa có căn cứ để chọn người dùng chính, việc họ cần hoàn thành hay cách lưu và sửa dữ liệu. Các nhận định dưới đây là giả thuyết để kiểm tra, chưa chốt phạm vi MVP.

## Cách hiểu cần thử

Một người có thể cần tra đúng người thân và hiểu quan hệ giữa hai người. Một nhu cầu khác là người giữ gia phả cần duy trì một bản đáng tin cậy khi nhiều nhánh báo thay đổi. Hai nhu cầu này dẫn tới quyết định khác nhau về việc trang web chỉ trình bày thông tin hay còn giữ bản gốc.

**Phản ví dụ.** Hai nhánh cùng ghi một người con với hai cách viết tên khác nhau. Nếu việc khó nhất là xác định hai bản ghi có cùng chỉ một người hay không, vẽ cây dễ đọc hơn vẫn có thể khiến gia đình tin rằng có hai người con. Gộp chỉ theo tên lại có thể đánh đồng hai người trùng tên.

## Câu hỏi theo mức ảnh hưởng

1. Lần gần nhất cần dùng gia phả, ai muốn biết hoặc thay đổi điều gì, và việc đó dừng ở đâu? Mô tả các bước và kết quả mong đợi bằng dữ liệu giả để phân biệt khó tìm thông tin với khó xác minh thông tin.
2. Khi hai nhánh ghi khác nhau, bản nào được dùng để đối chiếu, ai có quyền quyết định và khi chưa rõ thì hiển thị gì? Thử lần theo một đính chính giả từ lúc tiếp nhận đến khi xuất hiện ở cả hai nhánh, kể cả lúc xử lý bị ngắt. Nếu hai nơi có thể cùng sửa độc lập, cần làm rõ cách tránh ghi đè hoặc chỉ sửa một phía.
3. Ai được biết người nào và quan hệ nào? Kiểm tra một tình huống giả trong đó tên đã ẩn nhưng liên kết cha mẹ hoặc con vẫn tiết lộ danh tính. Cần phân biệt giới hạn xem hồ sơ với giới hạn xem quan hệ trước khi cân nhắc chia sẻ.

## So sánh ít tốn công

Trong thử nghiệm cục bộ, dùng cùng bộ dữ liệu giả để đối chiếu một danh sách có chỉ mục và dẫn chiếu người thân với bản phác thảo cây trên giấy. Cho cùng nhiệm vụ tìm đúng người trùng tên và giải thích đường quan hệ, đổi thứ tự hai cách giữa các lượt. Ghi số lần chọn sai, thời gian hoàn thành và số lần cần trợ giúp. Thử thêm một lần sửa quan hệ rồi kiểm tra cả hai đầu để nhận ra chi phí duy trì.

Tạm ưu tiên cách tra đơn giản nếu kết quả đúng tương đương và dễ duy trì hơn. Đảo lựa chọn nếu qua nhiều lượt cây giúp giảm nhầm lẫn hoặc rút ngắn rõ rệt thời gian tra mà không làm tăng lỗi cập nhật. Nếu cả hai cách đều vướng ở khâu xác minh, cần kiểm tra quy trình đính chính trước khi đầu tư vào giao diện. Chưa có kết quả thử hay phản hồi khách hàng.
