### DEV.changes

- AC-1 và AC-2. `app/index.html`, `app/main.mjs`, `app/style.css` và `app/ui.mjs` mở sổ trống và hiển thị tên, dấu phân biệt, mã. `app/tests/ui.test.mjs` từ chối khoảng trắng, mở lại Chi, rồi kiểm bốn hồ sơ cùng hai mục An chi Tây P003 và An chi Đông P004.
- AC-3, AC-4 và AC-5. `app/book.mjs` cùng `app/ui.mjs` tra theo mã từ con lên. `app/tests/book.test.mjs` và `app/tests/ui.test.mjs` phân biệt trùng, tự nối, vòng ba người và người khác cùng tên. Tra ngược không có đường. Hai con tới từng An qua Bình, không nối hai An.
- AC-6 và AC-7. `app/ui.mjs`, `app/book.mjs` và `app/storage.mjs` gỡ đúng cặp và xóa kết quả cũ. Hai bộ thử xác nhận sau khi mở lại giữa hai lần sửa còn một cặp. Khi chuyển sang P004, đường P001 qua P002 tới P004 còn đúng sau đổi tên, tới P003 không có đường.
- AC-8. `app/storage.mjs` ghi cả sổ rồi đọc đối chiếu. `app/tests/ui.test.mjs` từ chối lệnh ghi khi gỡ, xác nhận không có báo thành công, hai cặp còn nguyên, sau mở lại cho phép ghi thì gỡ được. Nếu đã ghi nhưng không đọc được, trang ẩn sổ và yêu cầu đọc lại. Kiểm thêm sổ hỏng và bản bị thay bên ngoài, đều tránh ghi đè.
- AC-9. `app/book.mjs` duyệt theo hàng đợi. Cả hai bộ thử gỡ bước đầu của một đường từ Lan tới Hà và tìm được đường qua nhánh còn lại.

Từ gốc worktree chạy `python3 -B app/tests/verify.py`. Đã quan sát 13 phép thử Node.js đạt và 9 tài nguyên trả HTTP 200 đúng loại, gồm ba tệp SVG. Đã xem riêng các SVG bằng Inkscape. Các thao tác giao diện và việc mở lại chỉ được thử bằng điều khiển và nơi lưu mô phỏng, chưa kiểm chứng bố cục hay phiên trình duyệt thật do môi trường thiếu tệp thực thi Chromium. Chưa đánh giá người dùng, giá trị hay phê duyệt.

Chạy lại theo `app/README.md` bằng `python3 -B -m http.server 8765 --bind 127.0.0.1 --directory app` rồi mở `http://127.0.0.1:8765/`. Chỉ dùng phiếu giả và một thẻ.
