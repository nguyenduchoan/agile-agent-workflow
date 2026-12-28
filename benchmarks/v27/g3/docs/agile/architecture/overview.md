# Tổng quan kiến trúc

## Thiết kế đề xuất cho lần thử cục bộ

Người giữ sổ quản lý bản chữ giả và nguồn đối chiếu bên ngoài trình duyệt. Trang app/index.html chỉ dùng tài nguyên cục bộ. Trang không chọn bản mới nhất, không lưu thay người giữ và không xác minh quan hệ.

Mỗi bản có nhãn, mỗi người có mã riêng. Mỗi dòng người ghi tên, dấu hiệu nhận diện và các mã phụ huynh nếu có. Chỉ mục theo mã và danh sách con được dựng lại từ cùng một bản. Mỗi mối phải xuất hiện đúng một lần ở hai chiều. Mã khác nhau có thể cùng tên và năm. Người tra cần thấy mã kèm tên và dấu hiệu trên từng liên kết.

Sửa văn bản làm mất hiệu lực toàn bộ kết quả. Chỉ cho tra khi đã kiểm xong bản mới, kể cả những nhánh chưa được chọn. Nếu có lỗi, giữ nháp và nêu vị trí để sửa. Mở bản khác thay toàn bộ quan hệ. Cách này chấp nhận đọc lại sổ nhỏ để tránh giữ nhầm liên kết cũ.

Kiểm bằng hai bản có cùng cặp người trùng tên. Một bản thay phụ huynh, một bản bổ sung phụ huynh. Đảo dòng, tra cả hai chiều và đối chiếu nhánh không thay đổi. Kiểm thêm trường hợp nháp lỗi và phiên mới trống. Khi cần giữ lịch sử, phân loại quan hệ hoặc chia sẻ giữa nhiều người, phải xem lại mô hình và quyền sử dụng.
