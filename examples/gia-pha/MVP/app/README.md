# Sổ gia phả

Bản thử giúp một người lập, sửa và đọc lại một nhánh gia phả nhỏ. Chỉ dùng tên và quan hệ hư cấu. Mỗi người có mã riêng, kể cả khi trùng tên. Mũi tên đi từ cha/mẹ xuống con.

## Mở trên máy

Từ thư mục dự án có `src/`, dùng Python 3 để phục vụ các tệp tĩnh trên máy.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory src
```

Mở [Sổ gia phả](http://127.0.0.1:8000/) trong một thẻ trình duyệt hiện đại có bật JavaScript và cho phép lưu dữ liệu. Dùng lại đúng địa chỉ, cổng và hồ sơ trình duyệt khi mở lại. Dừng máy chủ bằng Ctrl+C.

Cây nằm trong một khóa `localStorage` của trình duyệt. Trang không gửi tên hay quan hệ tới máy chủ. Dùng một hồ sơ thử riêng và một thẻ duy nhất để tránh ghi đè giữa các cửa sổ. Xóa dữ liệu trình duyệt hoặc đóng phiên riêng tư có thể làm mất cây. Hãy giữ thẻ giấy để dựng lại nếu cần.

## Thử một lần từ đầu

1. Mở với hồ sơ thử trống. Nhập toàn dấu cách để thấy thông báo. Sau đó thêm lần lượt “ An ”, “Bình”, “Chi” và “An”. Chép các mã 1, 2, 3, 4 lên bốn thẻ.
2. Chọn cha/mẹ An 1, con Bình 2 rồi lưu. Nối tiếp Bình 2 → Chi 3. Mở lại và đọc nhánh ba đời. An 4 vẫn đứng riêng.
3. Chọn Chi 3 → An 1. Trang phải báo vòng tổ tiên. Đổi con thành An 4 và lưu. Mở lại để kiểm tra chuỗi bốn người.
4. Trong danh sách dưới cây, gỡ đúng Chi 3 → An 4. Mở lại, nối Bình 2 → An 4. Bình 2 có hai con là Chi 3 và An 4.
5. Thêm Hà 5 và nối Hà 5 → Chi 3. Gỡ riêng cặp này. Chi 3 vẫn nối với Bình 2. Chọn Bình trên cây, đổi tên thành Bảo và mở lại để kiểm tra mã 2 cùng các quan hệ.

Nếu trang báo chưa lưu, kiểm tra quyền lưu và dung lượng rồi đối chiếu cây khi mở lại trước khi thử tiếp. Nếu không đọc được bản lưu, trang dừng chỉnh sửa để tránh ghi đè. Chưa có sao lưu, đồng bộ, phục hồi dữ liệu đã xóa hay xác minh nguồn tư liệu.

## Kiểm thử

Dùng Node.js 20 trở lên để kiểm tra các quy tắc và kho lưu giả lập.

```sh
node --test tests/tree.test.mjs tests/graphs.test.mjs
```

Bộ kiểm tra giao diện dùng LinkeDOM 0.18.12 để nạp HTML và chạy các trình xử lý của trang. Nếu môi trường đã cài gói `linkedom`, chạy `node --test tests/ui.test.mjs`. Nếu có bản mô-đun độc lập `worker.js` dưới tên `linkedom.mjs`, chỉ đường dẫn qua biến `LINKEDOM_PATH`. Trong môi trường thử hiện tại dùng lệnh sau từ worktree.

```sh
LINKEDOM_PATH=../../test-runtime/linkedom.mjs node --test tests/*.test.mjs
```

Các bài kiểm tra mô phỏng lỗi ghi, bản hỏng và mở lại bằng một DOM mới cùng kho giả. Cần chạy lại kịch bản thủ công trong trình duyệt để đánh giá bố cục, mũi tên, thao tác bằng bàn phím và độ bền thực tế của dữ liệu tại máy.
