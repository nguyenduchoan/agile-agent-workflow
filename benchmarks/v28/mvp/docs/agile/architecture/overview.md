# Sổ gia phả cục bộ

Bản thử dùng một người sửa, một cửa sổ và phiếu hư cấu. Tại thư mục gốc, chạy `python3 -m http.server 8765 --bind 127.0.0.1 --directory app`, rồi mở [trang cục bộ](http://127.0.0.1:8765/). Dùng lại đúng địa chỉ và hồ sơ trình duyệt để xem bản đã ghi. Lần đầu thử nên dùng hồ sơ riêng và giữ phiếu gốc.

## Từ phiếu đến cây

Thêm từng người. Khi trùng tên và năm, dùng dấu hiệu riêng lấy từ phiếu. Chọn người con trong danh sách, nhấn **Nối cha mẹ**, chọn một người rồi lưu. Từ thẻ cha mẹ, dùng **Đổi** để kiểm lại người con, đầu cũ, đầu mới và các cha mẹ còn lại trước khi lưu. **Gỡ** bỏ đúng một liên kết. **Sửa hồ sơ** giữ mã của người đang xem. Chọn người để lần tiếp, kể cả khi người đó chưa được nối.

Trang tĩnh trong `app/index.html` dùng `style.css`, `leaf.svg` và `tree.svg` tại chỗ. `app/app.mjs` dựng các thẻ ông bà, cha mẹ, người được chọn và con từ cùng danh sách liên kết. Nét nối chỉ biểu thị cặp đã ghi, không xác nhận huyết thống hoặc quan hệ hôn nhân. Người giữ phiếu chịu trách nhiệm đối chiếu ý nghĩa của từng cặp.

## Một lần lưu

Khóa localStorage `so-gia-pha.v1` chứa phiên bản 1, các hồ sơ có mã UUID, tên, năm và dấu hiệu riêng cùng các cặp mã có thứ tự cha mẹ → con. `app/registry.mjs` chuẩn hóa Unicode, khoảng trắng và kiểm trùng khi tạo, sửa hoặc đọc lại. Mọi thay đổi diễn ra trên bản sao. Khi đổi, thay đúng cặp đã chọn rồi kiểm cả đồ thị để chặn vòng và cặp trùng. Kiểm tra bản hiện hành trước khi ghi cả bản mới bằng một lần setItem. Chỉ đổi cây sau khi ghi thành công.

Nếu khóa vắng khi đọc thành công, bắt đầu sổ trống. Nếu đọc lỗi hoặc bản sai định dạng, dừng ghi và cho đọc lại. Ghi lỗi thì đối chiếu bản cũ với phiếu và thử lại khi đã khắc phục. Khi mở lại trang, kiểm cả hai đầu và nhánh bên trước khi tiếp tục. Bản lưu chỉ thể hiện hiện trạng. Mất kho không thể khôi phục nếu không còn phiếu. So sánh trước ghi không giải quyết hai cửa sổ cùng sửa.

## Kiểm thử và giới hạn

Chạy `node --test app/tests/registry.test.mjs app/tests/ui.test.mjs` với Node.js 24. Bộ đầu kiểm các quy tắc và định dạng. Bộ sau nạp lại mô-đun ứng dụng với DOM và kho mô phỏng từ `app/tests/simulation.mjs`, đối chiếu tên và từng cặp sau đổi, hủy, ngắt và lỗi lưu. Muốn thử lỗi ghi, chạy ca AC-6 trong bộ này. Mô phỏng không đo bố cục, thao tác thực tế, cơ chế lưu của trình duyệt hoặc giá trị sử dụng.

Nếu cần phân loại quan hệ, phải đối chiếu từng cặp với nguồn và chuyển sang phiên bản mới. Trước khi dùng dữ liệu thật, cộng tác hay bàn giao lâu dài, cần xử lý quyền, nguồn, phục hồi và lưu đồng thời.
