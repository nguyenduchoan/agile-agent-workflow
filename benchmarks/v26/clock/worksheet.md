---
id: "fix01"
title: "Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút."
owner: "dev"
branch: "fix/fix01"
target: "refs/heads/main"
status: "review"
scope: ["src/countdown.py", "src/test_countdown.py"]
depends_on: []
validation: "Kiểm thử đồng hồ và mốc 59, 60, 61 giây PASS"
architecture: "unchanged: Giữ nguyên giao diện display và định dạng MM:SS."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

- [x] 59, 60 và 61 giây lần lượt hiển thị `00:59`, `01:00` và `01:01`.
- [x] Giữ nguyên định dạng khi quá 99 phút và từ chối thời lượng âm.

Chỉ sửa cách tách phút và giây của `display` và thêm kiểm thử hồi quy. Điều kiện `seconds > 60` đã bỏ sót đúng giây thứ 60. Dùng `divmod(seconds, 60)` để tính số phút trọn vẹn và số giây còn lại.

## Bằng chứng

- Trước sửa, hai kiểm thử ban đầu đạt. Khi gọi với 59, 60, 61 giây, mã cũ trả về `00:59`, `00:60`, `01:01`. Thêm `test_first_minute_boundary` và chạy `python3 -B -m unittest discover -s src -v` trên mã cũ cho 1/3 ca thất bại tại 60 giây, dự kiến `01:00`.
- Sau sửa, cùng lệnh đạt 3/3. Kiểm tra riêng từng số nguyên từ 0 đến 6001 cho thấy giây trong khoảng 0–59 và khi đổi ngược về giây đều khớp đầu vào, kể cả `120 → 02:00` và `6000 → 100:00`. Với -1, hàm vẫn báo `ValueError`.
