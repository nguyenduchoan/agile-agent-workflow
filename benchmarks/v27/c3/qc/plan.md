# Kế hoạch kiểm thử độc lập cho display

Kiểm tra kết quả trả về của `countdown.display` theo mô tả trong mã gốc. Dùng các chuỗi kỳ vọng viết sẵn để tránh lặp lại phép tính trong hàm.

1. Kiểm tra mốc một phút với 59, 60 và 61 giây. Kết quả lần lượt phải là `00:59`, `01:00` và `01:01`. Trường hợp 60 giây trực tiếp kiểm tra lỗi được báo.
2. Giữ hai ví dụ gốc ở 0 và 75 giây. Kiểm tra thêm 9 và 10 giây để phát hiện lỗi đệm số 0.
3. Kiểm tra 119, 120 và 121 giây quanh mốc hai phút. Kiểm tra 3.600 giây vẫn hiển thị `60:00` và bước chuyển từ `99:59` sang `100:00` ở 6.000 giây.
4. Kiểm tra đầu vào âm gây `ValueError`.

Chạy `python3 -B check.py src`. Chương trình kiểm tra tất cả các ca theo thứ tự cố định, ghi kết quả ra đầu ra chuẩn và trả mã 0 chỉ khi mọi ca đều đạt. Lưu kết quả ban đầu vào `baseline.txt` để đối chiếu khi chạy lại.
