---
id: "fix01"
title: "Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút."
owner: "dev"
branch: "fix/fix01"
target: "refs/heads/main"
status: "review"
scope: ["src/countdown.py", "src/test_countdown.py"]
depends_on: []
validation: "python3 -B -m unittest discover -s src -v PASS"
architecture: "unchanged: Giữ giao diện display(seconds) và định dạng MM:SS."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

Chỉ sửa cách tách phút và giây trong `display` và bổ sung kiểm thử hồi quy.

- [x] Đúng 60 giây hiển thị `01:00`.
- [x] Hai mốc liền kề 59 và 61 giây vẫn hiển thị `00:59` và `01:01`.

## Tái hiện và kiểm chứng

Chạy `python3 -B -m unittest discover -s src -v` với mã gốc, cả hai kiểm thử cũ đều đạt. Thêm `test_first_minute_boundary` rồi chạy lại trước khi sửa, chỉ mốc 60 giây thất bại. Điều kiện `seconds > 60` bỏ qua thời điểm vừa đủ một phút. Dùng `divmod(seconds, 60)` để tính phút và phần giây còn lại, sau đó chạy lại cùng lệnh, cả 3 kiểm thử đều đạt.

| Số giây | Trước sửa | Sau sửa | Mong đợi |
| --- | --- | --- | --- |
| 59 | 00:59 | 00:59 | 00:59 |
| 60 | 00:60 | 01:00 | 01:00 |
| 61 | 01:01 | 01:01 | 01:01 |

Kiểm tra bổ sung sau sửa với từng số nguyên từ 0 đến 6060 cho thấy phần giây luôn dưới 60 và đổi ngược về tổng giây ban đầu chính xác. Mốc 6000 vẫn hiển thị `100:00`, đầu vào -1 vẫn gây `ValueError`.
