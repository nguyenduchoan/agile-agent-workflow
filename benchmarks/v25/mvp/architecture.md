# Sổ gia phả thử cục bộ

Bản MVP tĩnh dành cho một người thử. Người thử tự ghi và lần từng quan hệ của một nhánh hư cấu. Trang không xác nhận huyết thống hay thẩm quyền của nguồn.

## Dữ liệu và thao tác

Trang tĩnh trong `app/public/` chạy trên máy thử tại cùng địa chỉ cục bộ qua các phiên. Chỉ dùng một thẻ, một hồ sơ trình duyệt và dữ liệu giả. Không gửi sổ ra ngoài. Trình bày dữ liệu người nhập dưới dạng văn bản. Tránh tải tài nguyên từ dịch vụ ngoài.

- Mỗi người có mã ổn định, tên sau khi loại khoảng trắng hai đầu phải còn nội dung và có thể kèm dấu hiệu nhận diện. Người trùng tên vẫn có mã riêng. Bộ chọn, nơi xem quan hệ và thao tác gỡ cùng dùng mã, tên và dấu hiệu để đối chiếu.
- Lưu mỗi liên kết một lần theo thứ tự mã cha/mẹ, mã con. Chỉ nối hai mã có sẵn, khác nhau và chưa có cặp cùng chiều. Từ con đi xuống bằng các cạnh có sẵn, nếu tới được cha/mẹ dự kiến thì từ chối. Gặp lại một đỉnh đã xét thì bỏ qua nhánh đó. Hai lối dẫn tới một tổ tiên là hợp lệ.
- Suy cả hai chiều từ cùng tập cặp. Sửa tên giữ nguyên mã. Gỡ chỉ bỏ đúng cặp có thứ tự đã chọn. Nối sang người khác là một lần lưu riêng. Thiếu liên kết nghĩa là chưa ghi nhận. Không tự suy diễn quan hệ khác.

## Khi lưu và khi mở lại

Khóa `gia-pha.so-thu.v1` trong localStorage chứa toàn bộ sổ nhỏ. Đọc khi mở trang. Khóa chưa tồn tại cho phép bắt đầu với sổ trống. Đọc lỗi hoặc không giải được bản lưu thì báo lỗi và dừng ghi để tránh thay bản cũ.

Mỗi thao tác tạo, sửa tên, nối hay gỡ tạo một bản dự kiến tách khỏi bản đang tra. Quy tắc sổ từ chối đầu vào sai kèm lý do trước khi ghi. Ghi toàn bộ bản dự kiến trong một lần, chỉ thay bản hiển thị và báo thành công sau khi ghi được. Nếu ghi lỗi, báo chưa lưu, giữ bản trước ở cả hai chiều và cho thử lại. Không lưu nháp.

Đổi địa chỉ, đổi hồ sơ hoặc xóa dữ liệu trang có thể làm mất khả năng tra lại. Không có đồng bộ, lịch sử nguồn, phân quyền hay sao lưu. Cần xem lại kho lưu và quyền đối với cả người và quan hệ trước khi đổi người giữ, chia sẻ hoặc cân nhắc dữ liệu thật.

## Điểm vào

`app/public/index.html` nạp `style.css` và `main.mjs`. Mã giao diện đọc hồ sơ theo mã, đưa chuỗi người dùng vào textContent hoặc value. Hai trường chọn luôn gửi mã. `family.mjs` có các phép biến đổi không sửa bản gốc, tra hai chiều và kiểm lại bản lưu theo cùng quy tắc. Vì bản thử không xóa người, mã lần lượt là 01, 02… theo thứ tự thêm. `storage.mjs` giữ toàn bộ sổ gồm version, people và links tại một khóa. Mỗi lần lưu thành công thực hiện một setItem trước khi đổi bản đang tra. Đọc sổ mới, bản hỏng và lỗi quyền có các đường xử lý riêng.

## Chạy cục bộ và kiểm thử

Từ thư mục gốc worktree, chạy `python3 -m http.server 8080 --bind 127.0.0.1 --directory app/public` và mở `http://127.0.0.1:8080/` trong một thẻ, dùng hồ sơ thử riêng. Không mở trực tiếp tệp HTML. Dừng máy chủ bằng Ctrl+C. Trang không cần cài gói ứng dụng.

- `node --test app/test.mjs app/view.test.mjs` kiểm quy tắc, giả lập kho ghi lỗi và chạy trình xử lý giao diện qua DOM mô phỏng. Cách này chưa chứng minh bố cục, tương tác gốc hoặc khả năng giữ dữ liệu của trình duyệt.
- Khi có Playwright cho Node và Chromium tương thích, giữ máy chủ ở địa chỉ trên rồi chạy `node app/browser.cjs`. Bài này dùng các ngữ cảnh nháp riêng, đóng rồi mở lại thẻ trong cùng ngữ cảnh và buộc một lần ghi bị từ chối. Không dùng hồ sơ cá nhân.
- Khi kiểm thủ công, ghi Thu, hai An với dấu hiệu Đông và Tây, Bình và Chi. Nối Thu với An Đông, An Đông với Bình và Chi. Chọn Bình để lần tới Thu. Dùng nút Gỡ ở hồ sơ Bình để thử đổi nhánh.


Chọn hai người trùng tên. Sau khi gỡ một liên kết, đóng trang rồi mở lại, kiểm từng mã ở cả hai chiều và người con còn lại của nhánh cũ. Thử nối sang nhánh kia, tạo vòng và tạo hai lối về cùng một tổ tiên. Buộc bộ ghi thất bại khi gỡ, kiểm cả trang đang xem lẫn lần mở lại trước khi thử lại thành công.
