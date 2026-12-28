# Kế hoạch kiểm thử hiển thị đồng hồ

Mục tiêu chính là xác nhận đồng hồ chuyển từ 00:59 sang 01:00 rồi 01:01 khi thời lượng tăng từng giây. Dùng các chuỗi kỳ vọng viết sẵn, độc lập với cách tính trong mã nguồn.

| Phạm vi | Đầu vào (giây) | Kết quả kỳ vọng theo thứ tự |
| --- | --- | --- |
| Mốc một phút | 59, 60, 61 | 00:59, 01:00, 01:01 |
| Khởi động và thêm số 0 | 0, 1, 9, 10 | 00:00, 00:01, 00:09, 00:10 |
| Trong phút thứ hai và chuyển phút tiếp theo | 75, 119, 120, 121 | 01:15, 01:59, 02:00, 02:01 |
| Đủ một giờ | 3599, 3600 | 59:59, 60:00 |
| Phút vượt hai chữ số | 5999, 6000, 6001 | 99:59, 100:00, 100:01 |
| Thời lượng âm | -1, -60 | Cả hai lần đều phát sinh ValueError |

Chạy `python3 -B check.py src` trên mã gốc và lưu đầu ra chuẩn vào `baseline.txt`. Chạy cùng bộ kiểm tra trên thư mục mã cần đánh giá. Mỗi ca so sánh chính xác chuỗi hiển thị hoặc loại ngoại lệ. Bộ kiểm tra chạy hết các ca theo thứ tự cố định và chỉ trả mã thoát 0 khi tất cả đều đạt.
