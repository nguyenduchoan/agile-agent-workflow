### DEV.changes

Đã dựng sổ cục bộ bằng HTML, CSS và JavaScript trong app. Chạy từ gốc dự án bằng `python3 -m http.server 8271 --bind 127.0.0.1 --directory app`, mở `http://127.0.0.1:8271/` theo app/README.md. Chỉ dùng thẻ giả, cùng địa chỉ, hồ sơ và một thẻ trình duyệt.

- AC-1, AC-2 · app/index.html, app/style.css và app/main.js trình bày giới hạn, sổ trống, tên và dấu riêng, tra trực tiếp hai chiều. app/model.js chặn tên trắng, trùng kể cả Unicode khác cách gõ, cặp lặp, tự nối và vòng. app/tests/model.test.js và app/tests/ui.test.js thấy hai An riêng và sáu cặp giữ nguyên sau ba lần nối sai.
- AC-3 · app/main.js cho thấy Mai, Bến và Đồi trước khi ghi. app/model.js thay một cặp trên bản sao, app/store.js ghi một lần. Cả hai tệp thử trên bác thay bằng Liên, không ghi và không mất Bến. Mô hình đảo thứ tự tạo, đổi xuôi và ngược, kiểm từng mã và cặp. Đọc lại sau đổi xuôi cho kết quả dưới đây.
- AC-4, AC-5 · Hai tệp thử ép tạo vòng với Tú → Đồi, bỏ dở và từ chối ghi. app/model.js giữ bảy cặp khi có vòng. Gỡ Tú → Đồi rồi thay được. app/main.js và app/store.js giữ sáu cặp cũ khi chưa ghi hoặc lỗi ghi, thử lại thành công một lần. Sổ hỏng bị khóa ghi. Thử thêm chuỗi 250 thẻ chặn vòng sâu nhưng cho phép hai đường cùng tới thẻ cuối.
- AC-6, AC-7 · Hai tệp thử xác nhận app/model.js và app/main.js chặn sửa thành thẻ trùng, đổi sang Anh có dấu Suối giữ nguyên mã và đường Phúc → Anh → Mai. Gỡ Đồi → Mai giữ tám người và năm cặp, nối lại khôi phục đủ sáu.

Chạy `node --test app/tests/model.test.js app/tests/ui.test.js` với Node.js 24 và Python 3. Đạt 11 phép thử gồm máy chủ HTTP cục bộ, mô hình, DOM và bộ nhớ mô phỏng. Năm tệp chạy ứng dụng trả HTTP 200. Không có tài nguyên từ xa trong mã. Chưa xác nhận kết xuất, yêu cầu mạng hay lưu thật qua trình duyệt vì máy chạy thử thiếu trình duyệt và trình duyệt từ xa không kết nối được địa chỉ cục bộ. Chưa thử với người dùng, chưa đo lợi ích hay được khách duyệt.

[implemented] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}
