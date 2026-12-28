# Tổng quan kiến trúc

## Phạm vi thử gia phả

Thiết kế dành cho một người thao tác trong một thẻ trình duyệt tại địa chỉ cục bộ cố định. Chỉ dùng phiếu giả. Người giữ phiếu xác định danh tính và đối chiếu nguồn bên ngoài trang. Mọi người dùng cùng hồ sơ trình duyệt có thể xem và sửa bản trên máy.

## Quyết định thiết kế

- Mỗi hồ sơ có một mã riêng. Tên có thể trùng. Mỗi liên hệ lưu một cặp mã theo chiều cha/mẹ đến con. Hai đầu phải tồn tại, mỗi cặp chỉ ghi một lần và không được có đường quay về chính mình.
- Phần tra cứu đọc cả hai chiều từ cùng tập cặp. Mỗi bước cho thấy tên và mã của người liên quan trực tiếp. Hồ sơ đứng riêng vẫn hợp lệ. Thiếu liên hệ chỉ có nghĩa là bản này chưa ghi nhận.
- Lưu chung người và cặp trong một bản có phiên bản ở localStorage. Chỉ hiển thị kết quả thay đổi sau khi ghi thành công. Không thay bản lỗi bằng bản trống. Ghi cả bản giảm nguy cơ lệch hai đầu nhưng chỉ phù hợp với nhánh nhỏ, một người thao tác và còn phiếu để dựng lại.
- Khi cần phân biệt loại quan hệ, lưu nguồn, dùng nhiều máy hay chia quyền, phải xem lại mô hình trước khi chuyển dữ liệu. Không thể suy những thông tin này chỉ từ đường nối.

## Cách kiểm tra

Tạo hai An khác mã ở hai đầu chuỗi ba đời. Mở lại và lần từng bước hai chiều. Đổi người con sang đúng tổ tiên để kiểm tra chặn vòng. Thử gỡ một cặp rồi ngắt quãng và thử lỗi ghi trước khi nối lại. Mỗi lần mở lại phải thấy đúng các cặp đã ghi thành công.

## Chạy bản thử cục bộ

Từ thư mục gốc của dự án, chạy `python3 -m http.server 8026 --bind 127.0.0.1 --directory app` và mở `http://127.0.0.1:8026/`. Dùng lại cùng địa chỉ và hồ sơ trình duyệt để đọc bản đã lưu. Dừng máy chủ bằng Ctrl+C.

- `app/index.html` nạp `app/app.mjs` để xử lý biểu mẫu và tra từng đời. Trang lấy toàn bộ tài nguyên từ máy này.
- `app/book.mjs` kiểm tra các cặp theo mã rồi ghi một bản JSON phiên bản 1 vào khóa `gia-pha.ban-thu`. Nếu không đọc được hoặc bản thay đổi ngoài trang, dừng ghi để kiểm tra.
- `node --test app/test.mjs` dùng Node.js với DOM và localStorage mô phỏng. Cần kiểm tra riêng cách hiển thị và lưu trên trình duyệt thật.
