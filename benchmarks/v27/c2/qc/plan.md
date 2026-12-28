# Kế hoạch kiểm tra hiển thị thời gian

Kiểm tra trực tiếp hàm `countdown.display` theo mô tả trong mã gốc. So sánh toàn bộ chuỗi với các giá trị cố định để phát hiện cả lỗi tính thời gian và lỗi định dạng.

- Tại 59, 60 và 61 giây, kết quả lần lượt phải là `00:59`, `01:00` và `01:01`. Mốc 60 giây là ca tái hiện lỗi chính.
- Giữ hai ca đã có, gồm 0 giây cho `00:00` và 75 giây cho `01:15`.
- Kiểm tra 119, 120 và 121 giây để xác nhận đồng hồ chuyển sang phút thứ hai đúng lúc.
- Kiểm tra 5.999 và 6.000 giây để xác nhận phần phút có thể tăng từ 99 lên 100 mà không bị cắt hoặc đổi sang giờ.
- Với −1 giây, hàm phải phát sinh `ValueError`.

Chạy `python3 -B check.py src > baseline.txt` trên mã gốc. Khi có bản sửa, chạy cùng bộ kiểm tra với đường dẫn thư mục nguồn tương ứng và giữ nguyên kết quả gốc. Mỗi ca được báo theo thứ tự cố định. Chỉ chấp nhận khi mọi ca đều đạt và chương trình trả mã 0.
