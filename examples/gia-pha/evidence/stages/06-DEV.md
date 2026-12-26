### DEV.changes

Đã triển khai trang tĩnh một người dùng với dữ liệu hư cấu. Cách chạy, trình tự đối chiếu thẻ và giới hạn ở README.md. Bắt đầu bằng phép thử gỡ Hà 5 → Chi 3 khi Chi 3 có hai cha/mẹ và ghi thất bại. Phép thử ban đầu chưa chạy được do thiếu src/tree.mjs. Sau triển khai, bản trước lỗi và sau khi thử lại đều giữ đúng Bình 2 → Chi 3.

Các kết quả giao diện dưới đây dùng tests/ui.test.mjs nạp src/index.html và src/app.mjs bằng LinkeDOM 0.18.12. Mỗi lần mở lại tạo DOM mới dùng chung bản JSON trong kho giả. Các kiểm tra độc lập ở tests/tree.test.mjs chạy trực tiếp với src/tree.mjs.

| Mã | Tệp và kết quả quan sát |
| --- | --- |
| AC-1 | src/index.html, src/style.css, src/tree.mjs và bài cây trống. Có hướng dẫn và cảnh báo, tên toàn khoảng trắng không tạo hồ sơ, “ An ” thành An mã 1. |
| AC-2 | src/app.mjs, src/diagram.mjs và bài cây trống. Sau mở lại đủ bốn mã, cả hai ô chọn cùng có An 1 và An 4. |
| AC-3 | src/diagram.mjs và bài vòng bị chặn. Hai đường SVG mang cặp 1 → 2, 2 → 3, đúng danh sách văn bản. Mã 4 đứng riêng. |
| AC-4 | src/tree.mjs và bài vòng bị chặn. Hai lần thử 2 → 2, 2 → 3 đều báo lý do và giữ nguyên bản JSON. |
| AC-5 | src/tree.mjs, src/app.mjs và bài vòng bị chặn. 3 → 1 bị từ chối, đổi con sang 4 thì mở lại thấy đủ ba cặp. |
| AC-6 | src/app.mjs, src/tree.mjs và bài sửa tên. Tên trắng không thay Bình. Bảo giữ mã 2 cùng hai cặp ban đầu. |
| AC-7 | src/diagram.mjs và bài hai cha/mẹ. Sau 5 → 3 thấy đúng 1 → 2, 2 → 3, 5 → 3, chỉ một thẻ Chi. |
| AC-8 | src/app.mjs, src/tree.mjs và hai bài sửa nhánh, hai cha/mẹ. Gỡ 3 → 4 rồi mở lại, 4 rời. Nối 2 → 4 thì 2 có đúng hai con. Thử riêng gỡ 5 → 3, còn 1 → 2 → 3 và 4, 5 rời. |
| AC-9 | src/app.mjs, src/tree.mjs và bài gỡ khi không ghi được. Lỗi setItem để nguyên hai cặp và báo chưa lưu. Gỡ lại 2 → 3 khi ghi được, mở lại còn 1 → 2 và bốn người. |

tests/graphs.test.mjs kiểm tra thêm toàn bộ 4.096 tổ hợp cặp có hướng khác mã trên bốn người trùng tên. Đối chiếu bằng phép đóng bắc cầu, đúng 543 đồ thị không có vòng. Với mỗi đồ thị hợp lệ, kiểm tra thứ tự các hàng, gỡ từng cặp và thử cả 12 cặp. Thử riêng bản JSON hỏng, phiên bản lạ và tên có dấu ngoặc HTML trong tests/ui.test.mjs.

Chưa xác nhận kích thước và vị trí hiển thị SVG, thao tác bằng bàn phím hay lưu bền thật trong trình duyệt. Chromium hệ thống thiếu tệp thực thi sau trình khởi động, Playwright chưa có trình duyệt cài sẵn. Khi có trình duyệt cần chạy lại kịch bản trong README.md ở địa chỉ cục bộ, kiểm tra tên và mã cùng chiều mũi tên trên màn hình. Chưa có thử nghiệm hoặc xác nhận của khách.
