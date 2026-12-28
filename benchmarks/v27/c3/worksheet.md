---
id: "fix01"
title: "Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút."
owner: "dev"
branch: "fix/fix01"
target: "refs/heads/main"
status: "review"
scope: ["src/countdown.py", "src/test_countdown.py"]
depends_on: []
validation: "Kiểm thử hiển thị đồng hồ và mốc 59, 60, 61 giây PASS"
architecture: "unchanged: Chỉ sửa phép tách phút và giây trong display, giữ nguyên giao diện và quy tắc định dạng."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

- [x] Hiển thị đúng `01:00` ở giây thứ 60.
- [x] Giữ nguyên hiển thị trước và sau mốc một phút, kể cả khi số phút vượt 99.
- [x] Tiếp tục từ chối thời lượng âm.

## Tái hiện và kiểm tra

Chạy `python3 -B -m unittest discover -s src -v` trên mã gốc, hai kiểm thử đều đạt vì chỉ bao phủ 0 và 75 giây. Thêm `test_first_minute`, chạy lại trước khi sửa hàm, chỉ trường hợp 60 giây thất bại. Điều kiện `seconds > 60` bỏ sót đúng mốc 60. Dùng `divmod(seconds, 60)` để tính số phút và phần giây còn lại. Sau khi sửa, cả ba kiểm thử đều đạt.

Kết quả gọi trực tiếp `display` từ mô-đun `countdown` với `PYTHONPATH=src` trước và sau khi sửa được ghi bên dưới.

| Giây | Trước | Sau |
| --- | --- | --- |
| 0 | 00:00 | 00:00 |
| 59 | 00:59 | 00:59 |
| 60 | 00:60 | 01:00 |
| 61 | 01:01 | 01:01 |
| 75 | 01:15 | 01:15 |
| 120 | 02:00 | 02:00 |
| 6000 | 100:00 | 100:00 |
| -1 | ValueError | ValueError |
