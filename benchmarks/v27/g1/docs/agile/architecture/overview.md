# Kiến trúc sổ gia phả cục bộ

Bản thử với thẻ giả dùng HTML, CSS và JavaScript thuần. Một người ghi và tra trên cùng một thẻ trình duyệt, cùng hồ sơ và địa chỉ máy chủ tĩnh cục bộ. Nội dung sổ chỉ ở trình duyệt. Cần giữ thẻ gốc để đối chiếu hoặc nhập lại nếu mất dữ liệu.

- Mã người giữ nguyên khi sửa tên và dấu nhận biết. Dùng hai trường này để lựa chọn và kiểm tra trùng. Mỗi liên kết đi từ mã phụ huynh tới mã con. Hai chiều tra cứu đọc cùng một tập liên kết. Chưa phân loại quan hệ hoặc xác minh nguồn.
- Mọi thay đổi được kiểm tra trên bản sao. Thay phụ huynh chỉ bỏ cặp đã chọn và thêm cặp mới. Từ chối đầu thiếu, cặp trùng hay vòng. Chỉ ghi trọn một bản có phiên bản vào một khóa localStorage. Sau khi ghi thành công mới cập nhật phần tra cứu.
- Không đọc được sổ thì ngừng ghi. Không tự ghi đè bằng sổ rỗng. Lỗi ghi giữ dữ liệu cũ. Kiểm tra bằng cách mở lại, lần từ con lên và từ cả hai phụ huynh xuống. Thử cả thay hợp lệ, tạo vòng và nơi lưu từ chối ghi.

Phải xem lại thiết kế trước khi có người ghi đồng thời, cần phân biệt nguồn hoặc loại quan hệ, dùng dữ liệu thật hay chuyển sổ.

## Đường đi của một lần sửa

Mở `app/index.html` từ máy chủ tĩnh cục bộ theo [hướng dẫn](../../../app/README.md). `app/main.js` tách dự định trong hộp thoại khỏi sổ đã lưu. `app/model.js` so tên và dấu sau khi cắt khoảng trắng hai đầu, chuẩn hóa NFC và chuyển về chữ thường tiếng Việt. Mã số riêng của người không đổi khi sửa thẻ. Đồ thị đi từ phụ huynh xuống con, có thể có nhiều đường đến cùng một người. Duyệt bằng ngăn xếp khi thêm cặp để chặn vòng qua nhiều đời.

`app/store.js` kiểm sổ phiên bản 1 gồm `people` chứa các thẻ có `id`, `name`, `note` và `links` chứa các cặp mã theo chiều trên. Chỉ khi thiếu khóa `so-gia-pha` mới coi sổ trống. Khi ghi, kiểm toàn bộ bản dự kiến và gọi một lần `setItem` trên khóa đó. Khi đọc hoặc ghi lỗi, giữ nơi lưu để có thể đối chiếu lại. Không đồng bộ giữa các cửa sổ.
