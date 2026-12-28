### DEV.changes

Từ sổ trống, `app/index.html`, `app/style.css` và `app/main.mjs` mở trang do `app/view.mjs` điều khiển. `app/book.mjs` kiểm lệnh và ghi trọn bản trước khi cập nhật màn hình. Tôi bắt đầu bằng phép thử chuyển riêng Lá khi mỗi An còn có con khác, lúc chưa có mô-đun xử lý. Sau triển khai, `node --test app/test/book.test.mjs app/test/view.test.mjs` đạt 15 phép thử. Dữ liệu hư cấu, DOM và kho lưu mô phỏng. Đọc kết quả từ các thẻ và danh sách do hàm dựng giao diện sinh ra. Mở lại trong phép thử là tạo DOM mới và đọc lại chuỗi đã lưu.

- AC-1 · `app/view.mjs` và `app/book.mjs`, thử nhận diện trong cả hai tệp kiểm thử. Chặn tên trắng, chặn trùng cặp sau chuẩn hóa, tìm được hai An theo xóm, giữ cách viết người nhập. Tôi sửa kỳ vọng ban đầu của phép thử vì tìm không phân biệt hoa thường vẫn phải hiển thị đúng chữ đã nhập.
- AC-2 · `app/view.mjs`, thử dự kiến trong `app/test/view.test.mjs`. Lá có Đồi và Sơn, thấy Mai qua Đồi. Đổi lựa chọn cập nhật dự kiến. Hủy hoặc mở lại trước xác nhận giữ bốn cặp.
- AC-3 · `app/book.mjs` và `app/view.mjs`, hai lượt DOI trong `app/test/view.test.mjs` đối chiếu từng người ngay sau ghi và mở lại, đảo thứ tự hai An. Cùng kết quả trích từ thẻ đã dựng dưới đây. `app/test/book.test.mjs` kiểm lệnh cũ và phép thay ngược.

[implemented] DoiNhanh AC-3 MATCH DOI {"soNguoi":6,"phuHuynhAn":"Bến","quaAn":"Cúc","DoiCoLa":false,"DoiConMai":true,"BenCoLa":true,"BenConCuc":true,"SonCoLa":true}

- AC-4 · `app/book.mjs`, thử THEM trong `app/test/view.test.mjs`. Khi Lá có con Cúc thì báo vòng, giữ đủ năm cặp. Thay bằng Mai được, Sơn và Cúc vẫn đúng phía.
- AC-5 · `app/book.mjs` và `app/view.mjs`, thử gỡ trong `app/test/view.test.mjs`. Ba lý do từ chối riêng cho tự nối, lặp và người thứ ba. Gỡ riêng Sơn, mở lại mất liên kết cả hai chiều và nối lại được một lần.
- AC-6 · `app/book.mjs`, thử đổi tên trong `app/test/view.test.mjs`. Chặn sửa trùng. Bình xóm Bến còn nối Cúc, Lá, Mơ. An xóm Đồi vẫn thuộc Mai.
- AC-7 · `app/book.mjs` và `app/view.mjs`, thử lỗi trong cả hai tệp kiểm thử. Ghi lỗi báo chưa lưu, mở lại vẫn còn bản cũ. Đọc lỗi hoặc bản hỏng khóa ghi. Khôi phục kho rồi thay được.
- AC-8 · `app/book.mjs`, thử Mơ và Tre trong cả hai tệp kiểm thử. Với cả hai thứ tự tạo cạnh, kiểm đủ tám người hai chiều ngay sau thay và sau mở lại. Mơ còn ở Đồi, Bến có Tre và Lá, Sơn chỉ có Lá.
- AC-9 · `app/book.mjs`, thử vòng xa trong `app/test/view.test.mjs` giữ đúng sáu cặp hai chiều qua Na, gỡ Na → Cúc rồi thay được với đúng năm cặp. `app/test/book.test.mjs` thử thêm đường hội tụ và vòng dài hơn 120 người, chặn khi còn đường và cho nối sau khi cắt.

Máy chủ HTTP trên 127.0.0.1 trả đúng nội dung trang, CSS và ba mô-đun với kiểu nội dung phù hợp. Cách chạy và thử lại trong `docs/agile/architecture/overview.md`. Trình duyệt cục bộ thiếu tệp thực thi, chưa kiểm bố cục, sự kiện thật, lưu qua phiên thật, người dùng, giá trị hoặc phê duyệt. Chưa công bố.
