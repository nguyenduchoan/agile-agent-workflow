# Sổ gia phả thử nghiệm

Sổ nhỏ để một người nhập từ phiếu giả, phân biệt người cùng tên và lần quan hệ qua từng đời. Giả thuyết cần kiểm chứng là người đọc sẽ dùng lại đủ thường xuyên để bù công nhập và sửa. Chưa có xác nhận của khách.

## Mở và kiểm tra

Từ thư mục gốc chạy `python3 -m http.server 8000 --bind 127.0.0.1 --directory app`, mở `http://127.0.0.1:8000/` trong trình duyệt hiện đại có hỗ trợ mô-đun JavaScript, dialog và localStorage. Dùng một thẻ, một người ghi, cùng địa chỉ, cổng và hồ sơ trình duyệt. Dừng máy chủ bằng Ctrl+C. Chỉ dùng dữ liệu hư cấu và giữ phiếu riêng.

Từ sổ trống, thêm hai An với dấu hiệu xóm Đồi và xóm Bến, rồi thêm Mai, Cúc, Lá, Sơn. Chọn An xóm Đồi, nối phụ huynh Mai. Nối Cúc cho An xóm Bến. Mở Lá và nối An xóm Đồi, Sơn. Từ Lá, chọn Thay tại An xóm Đồi, đối chiếu dự kiến rồi xác nhận An xóm Bến. Mở lại và lần tới Cúc. Muốn thử lỗi, thay ngược để khôi phục, nối Lá làm phụ huynh của Cúc rồi thay Đồi bằng Bến. Kiểm báo vòng và nhánh cũ.

Chạy `node --test app/test/book.test.mjs app/test/view.test.mjs` với Node.js 22 trở lên. Bộ thử không cần cài gói ngoài. Kiểm riêng giao diện thực tế, thao tác bàn phím, bố cục và lưu qua các lần mở trình duyệt. DOM và kho lưu trong bộ thử là mô phỏng.

## Từ biểu mẫu tới bản lưu

- `app/index.html` và `app/style.css` trình bày danh sách, sơ đồ và hộp xác nhận. `app/main.mjs` khởi động `app/view.mjs`. Sơ đồ nhóm ông bà theo từng phụ huynh của người đang xem, cho tra tiếp qua mỗi thẻ. Mã trong phần sau dấu # chỉ chọn người, không mang dữ liệu quan hệ.
- `app/book.mjs` giữ một bản định dạng 1 tại khóa `so-gia-pha`. Mỗi người có mã số bất biến, tên và dấu hiệu. Phân biệt theo từng trường sau khi bỏ khoảng trắng hai đầu, chuẩn hóa NFC và so không phân biệt hoa thường tiếng Việt. Người dùng chịu trách nhiệm đối chiếu phiếu trước khi ghi.
- Mỗi cạnh là một cặp mã phụ huynh và con. Cả hai hướng tra lấy từ cùng tập cạnh. Lệnh thay tách đúng cặp trên bản dự kiến, kiểm cả hai đầu, cấm trùng, tự nối, quá hai phụ huynh và vòng qua mọi nhánh. Tìm đường từ con tới phụ huynh dự kiến bằng hàng đợi không giới hạn số đời. Chỉ ghi một lần khi trọn lệnh hợp lệ. Gỡ không xóa người.
- Chỉ đổi bản đang xem sau khi ghi thành công. Hủy hoặc mất bản dự kiến thì tra lại người đã lưu. Ghi lỗi giữ nguyên bản cũ. Chỉ bắt đầu sổ trống nếu đọc được và khóa vắng. Lỗi đọc, cấu trúc hỏng, phiên bản lạ hay vi phạm quy tắc sẽ khóa nhập tới lần mở lại.

## Khi cần xem lại

Không có xác thực, phân quyền, phân loại quan hệ, nguồn chứng thực, sao lưu hoặc lịch sử. Hai thẻ ghi đồng thời có thể đè nhau. Mất kho lưu phải dựng lại từ phiếu. Trước khi cần chuyển máy, chia sẻ, dùng dữ liệu thật hay phân loại quan hệ, phải xác định quyền và đồng thuận, rà lại từng người và cạnh với nguồn, thử phục hồi và thiết kế kiểm tra xung đột.
