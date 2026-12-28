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
architecture: "unchanged: Giữ cách hiển thị MM:SS và quy tắc từ chối thời lượng âm."
mode: "LIGHT"
---

# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

Hàm display chỉ tính phút khi thời lượng lớn hơn 60 giây. Dùng divmod để lấy phút và giây dư ở mọi mốc.

- [x] Tái hiện 00:60 trên mã cũ bằng kiểm thử mới.
- [x] Xác nhận 59, 60 và 61 giây lần lượt hiển thị 00:59, 01:00 và 01:01.
- [x] Hai kiểm thử tại 0 và 75 giây vẫn đạt.

Kiểm tra thêm mọi thời lượng nguyên từ 0 đến 86.400 giây. Mỗi chuỗi quy đổi đúng về thời lượng đầu vào và phần giây luôn dưới 60. 6.000 giây hiển thị 100:00. Đầu vào -1 vẫn gây ValueError.
