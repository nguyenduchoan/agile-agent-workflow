---
id: "fix01"
title: "Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút."
owner: "dev"
branch: "fix/fix01"
target: "refs/heads/main"
status: "review"
scope: ["src/countdown.py", "src/test_countdown.py"]
depends_on: []
validation: "Kiểm thử hiển thị đồng hồ và chuyển phút ở giây 59, 60, 61 PASS"
architecture: "unchanged: Giữ nguyên giao diện display và định dạng MM:SS. Chỉ sửa phép tính phút và giây trong hàm."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

- [x] Đúng 60 giây, đồng hồ hiển thị `01:00`.
- [x] Hai mốc liền kề 59 và 61 giây vẫn hiển thị `00:59` và `01:01`.

## Tái hiện và kiểm tra hồi quy

Chạy `python3 -B -m unittest discover -s src -v` ở cả ba bước.

1. Hai kiểm thử gốc cho 0 và 75 giây đều đạt.
2. Trước khi sửa hàm, thêm `test_first_minute_rollover`. Một trong ba kiểm thử thất bại vì `display(60)` trả về `00:60` trong khi cần `01:00`. Điều kiện `seconds > 60` bỏ sót đúng mốc 60 giây.
3. Dùng `divmod(seconds, 60)` để lấy số phút và số giây còn lại. Chạy lại cùng bộ kiểm thử, cả ba đều đạt.

Kết quả gọi trực tiếp `display` trước và sau khi sửa như sau.

| Số giây | Trước | Sau |
| ---: | --- | --- |
| 59 | 00:59 | 00:59 |
| 60 | 00:60 | 01:00 |
| 61 | 01:01 | 01:01 |
| 120 | 02:00 | 02:00 |
| 6000 | 100:00 | 100:00 |
