### DEV.changes

AC-1 và AC-7 dùng biểu mẫu và danh sách trong app/index.html, bộ xử lý app/app.mjs và kiểm tra mã ở app/book.mjs. Nhóm nhập người của app/test.mjs tạo hai An và một Bình đứng riêng, từ chối mã trống, tên trống và mã A thừa khoảng trắng đã dùng. Sau khi nối A → B, không xóa được A hay B. Bỏ Lân (E) rồi nhập Lan (E) chỉ còn một E, cặp cũ còn nguyên.

AC-2 và AC-3 dùng hai ô chọn, danh sách cha/mẹ và con trong app/app.mjs. app/book.mjs kiểm tra vòng trên toàn bộ các cặp trước khi ghi. Từ A → B, nhóm tra hai chiều của app/test.mjs thử B → A, thấy báo vòng và giữ lựa chọn. Mở lại sau khi ghi B → C, đọc danh sách mã và cặp trong bản đã lưu, bấm từ An (C) lên Bình (B), An (A) rồi xuống qua B tới C. Thử C → A, C → C đều không thay đổi bản đó.

[implemented] DOI AC-2 MATCH BA_DOI {"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]}

AC-4 và AC-5 dùng app/book.mjs lưu từng cặp mã và app/app.mjs gỡ sau xác nhận. Nhóm sửa sau mở lại của app/test.mjs không nhân đôi B → C, thêm D → C vẫn có cả B lẫn D. Sau gỡ B → C, mở lại có bốn mã và chỉ A → B, D → C. Nối B → D và mở lại thì lần được C, D, B, A.

AC-6 dùng một lần ghi ở app/book.mjs trước khi cập nhật giao diện app/app.mjs. Nhóm lỗi ghi của app/test.mjs gây lỗi khi ghi B → C. Thấy “Chưa lưu”, vẫn chọn B và C, cả hai đầu chưa có cặp mới. Mở lại chỉ có A → B, thử lại một lần được đúng hai cặp. Các nhóm bổ sung chặn bản hỏng, lỗi đọc, bản bị đổi từ ngoài và vòng đi qua nhánh thứ hai. Với hai cặp mang mã chứa dấu >, gỡ cặp này vẫn giữ cặp kia.

Từ gốc dự án chạy `python3 -m http.server 8026 --bind 127.0.0.1 --directory app` và mở `http://127.0.0.1:8026/`. Máy chủ cục bộ trả HTTP 200 cho trang, cả hai mô-đun, app/style.css, app/tree.svg và app/hills.svg. Lệnh `node --test app/test.mjs` đạt bảy nhóm với phiếu giả, DOM và localStorage mô phỏng. Chromium cục bộ thiếu tệp thực thi. Chưa kiểm chứng trình bày, thao tác và độ bền trên trình duyệt thật. Chưa có đo lường công sức, trải nghiệm người dùng hay xác nhận từ khách.
