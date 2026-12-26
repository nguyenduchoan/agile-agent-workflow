# Quan sát độc lập của SA

“Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.”

**Rủi ro thấp. Không cần SA tham gia luồng chính.** Lỗi cục bộ trong hàm định dạng, dễ đảo ngược và đã có quy ước `MM:SS`. Lệnh `route --intent fix` với phạm vi `src/countdown.py` và `src/test_countdown.py` trả về `LIGHT`, chỉ cần `DEV`, không có mốc bàn giao. `knowledge` trả về `{}`.

Gọi trực tiếp `display(60)` cho `00:60` thay vì `01:00`, nên lỗi tái hiện ngay cả khi không có bộ đếm thời gian. Điều kiện `seconds > 60` ở dòng 8 của `src/countdown.py` khiến số phút vẫn bằng 0 tại đúng 60 giây. Các mốc 59, 61 và 120 giây lần lượt cho đúng `00:59`, `01:01` và `02:00`. Hai kiểm thử hiện có đều đạt nhưng chỉ xét 0 và 75 giây.
