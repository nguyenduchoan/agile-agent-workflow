# Tổng quan kiến trúc

## Phạm vi MVP được thiết kế

Trang tĩnh tiếng Việt phục vụ trên máy người thử, dùng tên và quan hệ hư cấu. Một người chỉnh sửa một cây nhỏ trong một thẻ trình duyệt. Chưa có tài khoản, đồng bộ hoặc công bố. Dữ liệu có thể mất khi xóa nơi lưu của trình duyệt.

## Từ thao tác đến cây gia phả

Biểu mẫu nhận tên và mã hồ sơ. Cây, bộ chọn và thao tác gỡ đều thể hiện tên kèm mã. Hiển thị tên dưới dạng văn bản. Tên có thể trùng, khi cắt khoảng trắng hai đầu phải còn ký tự. Mã ổn định khi sửa tên và mở lại.

Mỗi cặp cha/mẹ → con nối hai mã đã tồn tại. Đồ thị có hướng, không có vòng và không lặp cặp. Một con có thể có nhiều cha/mẹ. Khi nối, chặn hai đầu trùng nhau hoặc trường hợp đã đi được từ con xuống cha/mẹ đề xuất. Gỡ đúng cặp đã chọn, giữ mọi hồ sơ và cặp khác. Cây thể hiện cả các nhánh hội tụ và người đứng riêng.

## Lưu và phục hồi

Một khóa localStorage chứa một bản JSON có phiên bản, danh sách người và các cặp mã. Dùng cùng giao thức, máy chủ, cổng và hồ sơ trình duyệt để mở lại. Chỉ khóa vắng mới biểu thị lần đầu. Báo lỗi và tránh ghi đè khi không đọc được bản lưu, bản không hợp lệ hoặc phiên bản chưa hỗ trợ.

Kiểm tra bản kế tiếp trước khi ghi cả bản một lần. Cập nhật cây và báo thành công sau khi ghi được. Nếu ghi lỗi, báo chưa lưu, giữ bản trước để thử lại. Người thử có thể dựng lại từ thẻ giả khi mất nơi lưu. Trước khi cho nhiều người sửa, cần xem lại định danh, quyền ghi và cách giải quyết xung đột.

## Kiểm chứng

Tạo hai người trùng tên, nối ba đời, thử tạo vòng và kiểm tra lại sau khi mở trang. Thêm cha/mẹ thứ hai, mô phỏng lỗi ghi khi gỡ một cặp rồi thử lại. Đối chiếu từng mã và cặp có chiều trên cây sau mỗi lần mở lại.

## Điểm vào và hợp đồng của bản thử

Phục vụ `src/index.html` tại `http://127.0.0.1:8000/` theo README. `src/app.mjs` nối biểu mẫu với các phép biến đổi trong `src/tree.mjs`. Khóa `gia-pha.ban-thu` chứa `{version: 1, people: [{id, name}], links: [[parentId, childId]]}`. Mã là số nguyên dương an toàn, cấp tăng dần. Dữ liệu được kiểm tra cả khi mở lẫn trước khi ghi. Quy tắc duyệt hậu duệ và gỡ theo cặp dùng được với kho giả trong `tests/tree.test.mjs`.

`src/diagram.mjs` xếp mỗi người đã nối dưới tất cả cha/mẹ của họ và tách người chưa nối ra riêng. Độ cao chỉ là cách bố trí. Mỗi cặp còn có một dòng văn bản dưới hình để đối chiếu chính xác hai đầu khi các đường giao nhau. `tests/ui.test.mjs` kiểm tra các thao tác và cặp mã trên DOM mô phỏng. Hình học SVG và nơi lưu của trình duyệt cần được xem lại trong trình duyệt thật.
