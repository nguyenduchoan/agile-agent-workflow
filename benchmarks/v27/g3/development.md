### DEV.changes

Mở trực tiếp app/index.html, dùng app/style.css và hai tệp JavaScript cùng thư mục. Dán bản chữ giả theo hướng dẫn, bấm Mở sổ rồi gõ tên và chọn người. Chọn phụ huynh hoặc con để đi tiếp. Khi thay bản, tự lưu nguồn bên ngoài, đổi nội dung ô dán rồi mở lại.

Chạy `node --test app/tests/book.test.js app/tests/viewer.test.js` trên Node 24. Cả 10 nhóm đạt, gồm 4 nhóm mô hình và 6 nhóm gọi mã giao diện thật qua app/tests/dom.js mô phỏng các phần tử và sự kiện. Không có tệp thực thi trình duyệt cho Playwright. Chưa kiểm tra hiển thị, thao tác bàn phím, đóng thẻ hay khôi phục biểu mẫu trên trình duyệt thật. Chưa có người dùng thử, số đo giá trị hay phê duyệt.

- AC-1 và AC-2. app/index.html hướng dẫn tự chép và cảnh báo không lưu. app/book.js so tên có dấu, app/viewer.js hiện cả mã, tên và dấu hiệu. app/tests/viewer.test.js thử trống, tìm Sen, hai Vinh, từ Nam qua A tới L và tìm lại Nam sau Quế.
- AC-3 và AC-4. app/book.js dựng lại danh sách con từ toàn bộ mã phụ huynh. app/tests/book.test.js đổi cả thứ tự lẫn nội dung nhưng giữ cùng nhãn. app/tests/viewer.test.js đọc từ các nút và tiêu đề sau khi chọn từng người. Bản thay về N từ B, còn A chỉ có M. Bản bổ sung mở lại cho ba phụ huynh A, B, D, mỗi người nối N đúng một lần.
- AC-5. app/book.js báo dòng lỗi. app/viewer.js bỏ cả nhãn và nút cũ khi nhập. app/tests/viewer.test.js từ v1 thử riêng 11 bản lỗi, có cả vòng ở nhánh riêng, giữ nguyên nháp và sửa về v2 được. app/tests/book.test.js kiểm thêm tổ tiên chung hợp lệ, mã dạng chữ số và chuẩn hóa Unicode.
- AC-6. app/viewer.js xóa biểu mẫu khi rời hoặc hiện lại trang. app/tests/viewer.test.js phát sự kiện mô phỏng phiên, nạp lại v2 theo hai thứ tự đều đi được N qua B đến H.
- AC-7. app/tests/viewer.test.js qua app/viewer.js thử v4 rồi v5. Vinh chỉ còn A, Bình mã B vẫn nối H, từ chưa ghi nhận con chuyển sang có N. M vẫn là con A.

Bản đồ sau đây lấy từ lần chạy DOI qua DOM mô phỏng.
[implemented] NHANH AC-3 MATCH DOI {"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]}
