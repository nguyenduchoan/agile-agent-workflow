### QC.review

Tôi kiểm tra trên dữ liệu giả, chạy lại 13 ca Node và 9 tài nguyên HTTP của Dev. Bộ đối chứng riêng ở `.local/agent-runs/qc/check.py` chạy lại toàn bộ các phép thử đó, kiểm tra liên kết tài nguyên và nhãn trong HTML, rồi gọi mã khởi động thật qua điều khiển DOM mô phỏng. Các lượt mở lại dùng 24 tiến trình Node 24.24 độc lập, chia thành sáu bộ phiếu. Mỗi bộ bắt đầu với tệp localStorage mới trên đĩa qua Web Storage thử nghiệm của Node. Lỗi từ chối ghi được chèn tại setItem.

Đối chứng độc lập — bốn hồ sơ đều tên Hà và đều mang dấu H. P003 và P004 cùng là cha/mẹ của P002, P002 là cha/mẹ của P001. Hủy gỡ P004 giữ nguyên dữ liệu. Xác nhận gỡ P004 xóa đúng một cặp và vẫn tra được từ P001 qua P002 lên P003. Sau đó nối P001 làm cha/mẹ của P003 bị chặn vòng. Chỉ thay người con bằng P004 thì mở lại thấy P004 → P001 → P002 → P003, không có đường ngược. Chỉ mã mới phân biệt được cả bốn người.

Đối chiếu riêng với ma trận bắc cầu trên 1.024 tập cạnh tuân theo một thứ tự định trước của năm hồ sơ giống tên và dấu. 379.775 lượt tra, 25.600 lần thử thêm và 5.120 lần gỡ đều khớp về khả năng đi tới, tính hợp lệ từng cạnh, lý do từ chối và việc giữ nguyên bản đầu vào. Đây là các đồ thị nhỏ, chưa đo khả năng chịu tải.

Kết quả dưới đây chỉ là kiểm tra kỹ thuật. Không có tệp chạy Chromium hoặc trình duyệt Playwright để thử hồ sơ trình duyệt thật. Chưa quan sát bố cục, hộp thoại, bàn phím, lưu qua phiên trong trình duyệt, hành vi của người dùng hay hiệu quả so với giấy. Chưa có phản hồi hay phê duyệt. Phạm vi vẫn chỉ một người ghi trong một thẻ, dữ liệu giả cục bộ.

### QC.business

AC-3 và AC-6. Chép riêng mã Chi P001, Bình P002, An chi Tây P003 và An chi Đông P004. Trước sửa, chỉ P001 → P002 → P003 khớp hai cặp trên phiếu. Sau gỡ cặp P003 với P002, kết quả cũ trống ngay. Mở lại giữa hai lần sửa còn đúng P002 với P001 và cả hai đích An đều chưa có đường. Thêm P004 với P002 rồi mở lại, chỉ P001 → P002 → P004 còn đúng. Tra P003 báo chưa thấy đường. Hai đầu kỳ đều có hai cặp và chuỗi tên Chi, Bình, An. Kiểm cả hai mã đích và cặp lưu trên đĩa mới loại trừ đường cũ.

### QC.results

- AC-1 PASS Mô phỏng từ kho trống thấy chỉ dẫn thêm người, có cảnh báo dữ liệu giả và lưu cục bộ trong HTML. Tên toàn khoảng trắng không ghi, sửa thành Chi lưu một lần. Mở lại có một P001 và không có cặp.
- AC-2 PASS Sau mở lại có bốn mã P001 đến P004. Hai danh sách tra tách An chi Tây P003 và An chi Đông P004.
- AC-3 PASS Lần từ P001 qua P002 đến P003. Đổi đích xóa ngay kết quả. P001 tới P004 và P003 tới P001 đều báo chưa thấy đường. Tra không ghi sổ.
- AC-4 PASS Từ chối đúng ba lý do trùng, tự nối và vòng mà không ghi. Mở lại còn hai cặp. Đổi mã con của P001 từ P003 sang P004 thì lưu được và tra thấy P004 → P001 → P002 → P003.
- AC-5 PASS Bốn cặp sau mở lại. Mỗi con P001 và P005 đều qua P002 đến từng An. Không có đường giữa hai An theo cả hai chiều.
- AC-6 PASS Gỡ khi còn kết quả rồi mở lại có bốn người, một cặp P002 với P001. Thêm P004 với P002 và mở lại, P001 qua P002 tới đúng P004, không tới P003.
- AC-7 PASS Đổi tên xóa kết quả cũ. Mở lại thấy Minh Bình vẫn mang mã P002 giữa P001 và P004. Sổ có bốn người và hai cặp.
- AC-8 PASS Chèn lỗi từ chối ghi khi gỡ. Báo chưa lưu, không có thông báo thành công. Bản trên đĩa giữ nguyên và sau mở lại còn hai cặp. Bỏ lỗi rồi thử lại, chỉ còn P002 với P001.
- AC-9 PASS Ghi nhánh Mai trước. Lan lên Hà qua Mai và Nhi. Gỡ Mai với Lan rồi tra lại ngay và sau mở lại đều qua Sơn và Nam. Sổ còn năm cặp.
