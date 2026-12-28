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
architecture: "unchanged: Giữ nguyên hàm display và quy tắc hiển thị MM:SS."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

Sửa cách tách phút và giây trong `display`. Điều kiện `seconds > 60` bỏ qua đúng thời điểm chạm một phút. Dùng `divmod(seconds, 60)` để tính đồng thời số phút tròn và số giây còn lại.

- [x] 60 giây hiển thị `01:00`.
- [x] Giữ đúng kết quả ở 59 giây, 61 giây và hai ca hiện có (0 và 75 giây).

## Tái hiện và kiểm chứng

Chạy `python3 -B -m unittest discover -v -s src`. Hai bài kiểm thử ban đầu đều đạt. Thêm `test_first_minute_boundary` rồi chạy lại trước khi sửa hàm. Chỉ ca 60 giây thất bại. Sau khi sửa, cả ba bài đều đạt.

| Giây | Trước sửa | Sau sửa | Mong đợi |
| --- | --- | --- | --- |
| 59 | 00:59 | 00:59 | 00:59 |
| 60 | 00:60 | 01:00 | 01:00 |
| 61 | 01:01 | 01:01 | 01:01 |

Kiểm tra bổ sung bằng Python cho từng số nguyên từ 0 đến 6001. Phần giây luôn có hai chữ số và nhỏ hơn 60. Đổi chuỗi về tổng số giây cho đúng giá trị ban đầu. Mốc 6000 giây vẫn hiển thị `100:00` và đầu vào -1 vẫn gây `ValueError`.
