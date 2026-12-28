# Lượt đọc đầu của SA — Trang web thư viện

Đề bài duy nhất là “Tôi muốn làm một trang web thư viện”. Câu này cho biết hình thức mong muốn, chưa cho biết ai cần làm việc gì hoặc thư viện có loại tài liệu nào. Chưa đủ căn cứ chốt phạm vi MVP.

## Giả thuyết cần thử

Tôi tạm xét khả năng người đọc muốn biết nên tìm tài liệu ở đâu trước khi đến thư viện. Nếu đúng, kết quả hữu ích là người đọc xác định được bước tiếp theo. Tìm thấy tên sách mới giải quyết một phần việc đó.

**Phản ví dụ.** Một đầu sách có hai bản. Bản ở cơ sở gần người đọc đã được mượn, bản ở cơ sở khác chỉ được đọc tại chỗ. Dòng “còn 1 bản” có thể khiến người đọc đi nhầm nơi và vẫn không mượn được sách. Nếu nhu cầu chính là đọc tài liệu số từ xa, ngay cả thông tin hoàn hảo về cả hai bản cũng không giải quyết được việc đó.

## Những câu hỏi có thể đổi hướng thiết kế

1. **Ai dùng trang và sau khi dùng họ cần làm được gì?** Đề nghị xem vài yêu cầu gần nhất đã bỏ thông tin cá nhân, cùng cách xử lý và chỗ bị gián đoạn. Phân biệt nhu cầu tra cứu vị trí, truy cập nội dung và thực hiện giao dịch. Nếu vướng ở quyền đọc, cần làm rõ ai cấp quyền trước khi bàn về tìm kiếm.
2. **Ai giữ thông tin đáng tin cậy nhất và cập nhật khi nào?** Nếu có sách vật lý, cần đối chiếu cách nhận diện từng bản, địa điểm, điều kiện sử dụng và thời điểm ghi nhận mượn, trả. Nếu dữ liệu chỉ đến cấp đầu sách hoặc cập nhật theo đợt, chưa có cơ sở hứa rằng một bản đang cho mượn được.
3. **Trang chỉ cung cấp thông tin hay được phép xác nhận một giao dịch?** Nếu cần giữ chỗ, hãy xác định hệ thống có quyền quyết định khi hai người cùng chọn bản cuối. Thử thêm trường hợp mất kết nối sau khi ghi nhận rồi gửi lại. Kết quả cần kiểm tra là chỉ một người được xác nhận và lần gửi lại không tạo thêm lượt giữ.

## Đối chứng ít tốn công và điều kiện đổi hướng

Nếu nhu cầu tra cứu được xác nhận, trước khi xây công cụ tìm kiếm riêng, thử một danh mục tĩnh có thể tìm bằng trình duyệt, kèm vị trí và cách kiểm tra tình trạng. So với bản phác thảo có tìm kiếm và lọc trên cùng dữ liệu giả, dùng các nhiệm vụ tương đương và đổi thứ tự thử. Ghi số lần chọn đúng bước tiếp theo, số lần hiểu sai khả năng mượn, thời gian tra cứu và công cập nhật của người quản lý.

Ưu tiên cách đơn giản nếu kết quả tương đương. Đổi sang tìm kiếm riêng nếu người thử thường xuyên nhầm bản hoặc địa điểm và bộ lọc khắc phục được lỗi đó với công cập nhật chấp nhận được. Nếu cả hai cách cùng sai vì dữ liệu cũ, cần xem lại nguồn cập nhật trước. Đây là đề xuất thử cục bộ, chưa có kết quả thử hay phản hồi của khách hàng.
