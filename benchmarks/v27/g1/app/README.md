# Sổ gia phả cục bộ

Chỉ thử với thẻ giả. Giữ thẻ gốc. Dùng một thẻ trình duyệt tại một thời điểm.

## Mở sổ

Từ thư mục gốc dự án chạy lệnh sau bằng Python 3.

```sh
python3 -m http.server 8271 --bind 127.0.0.1 --directory app
```

Mở [sổ trên máy này](http://127.0.0.1:8271/). Dùng lại cùng địa chỉ, cổng và hồ sơ trình duyệt để đọc sổ cũ. Cần JavaScript, hộp thoại HTML và localStorage. Dừng máy chủ bằng Ctrl+C. Không mở trực tiếp tệp HTML. Dùng hồ sơ trình duyệt mới khi cần thử lại từ đầu.

## Thử đính chính

1. Ghi An có dấu Bến và An có dấu Đồi. Thêm Tâm, Phúc, Mai, Sơn, Liên, Tú. Tên hiển thị trên thẻ, dấu nhận biết ở dòng riêng.
2. Chọn **Nối phụ huynh và con** cho từng cặp. Nối Tâm → An có dấu Bến, Phúc → An có dấu Đồi, Bến → Mai, Bến → Sơn, Liên → Mai, Mai → Tú. Chọn Tú và tra lần lượt qua Mai, Bến tới Tâm.
3. Chọn Mai. Nhấn **Thay** bên dưới thẻ Bến. Đối chiếu con, người đang ghi và người dự kiến. Thử chọn Liên rồi lưu. Trang phải báo đã có liên kết và giữ nguyên sáu cặp.
4. Chọn Đồi và lưu. Tải lại rồi tra từ Tú qua Mai và Đồi đến Phúc. Kiểm thêm từ Tâm qua Bến vẫn còn Sơn. Dùng **Sửa thẻ** nếu chỉ muốn sửa tên hoặc dấu của cùng một người.
5. Đổi ngược về Bến, nối thêm Tú → Đồi. Thử thay Bến bằng Đồi cho Mai. Đường Mai → Tú → Đồi sẽ khép vòng. Trang phải từ chối, giữ bảy cặp. Đối chiếu lại thẻ rồi chọn Đồi, **Gỡ** ở thẻ Tú và xác nhận trước khi đổi lại.

Bỏ dở trước khi lưu sẽ bỏ dự định. Nếu không rõ đã lưu chưa, mở lại kiểm tra cả hai chiều trước khi làm tiếp. Nếu lỗi đọc, dừng ghi và kiểm tra quyền lưu cùng phiên bản sổ. Xóa dữ liệu trình duyệt có thể làm mất sổ. Không dùng cho dữ liệu thật, sao lưu, chia sẻ hoặc suy luận huyết thống.

## Kiểm tra tự động

Từ thư mục gốc dự án dùng Node.js 22 trở lên và Python 3. Không cần cài gói phụ thuộc.

```sh
node --test app/tests/model.test.js app/tests/ui.test.js
```

Bộ thử so mã người và từng cặp, đếm lần ghi, mô phỏng DOM và localStorage có thể báo lỗi. Một phép thử mở máy chủ tĩnh tạm trên 127.0.0.1, đọc các tệp chạy ứng dụng rồi dừng. Cần thử thêm trên trình duyệt thật để xác nhận hiển thị, thao tác bàn phím và lưu qua phiên.
