# Kiểm tra hiển thị đồng hồ

Gọi trực tiếp hàm `display` trong tệp `countdown.py` của thư mục được chỉ định. So sánh chính xác chuỗi trả về, kể cả chữ số 0 ở đầu.

- Kiểm tra thời điểm chuyển phút với 59, 60 và 61 giây. Kết quả lần lượt phải là `00:59`, `01:00` và `01:01`.
- Giữ hai trường hợp có sẵn là 0 và 75 giây, đồng thời kiểm tra thêm 9 giây và mốc hai phút.
- Kiểm tra chuyển từ `99:59` sang `100:00` để bảo đảm phần phút có thể dài hơn hai chữ số.
- Kiểm tra đầu vào âm vẫn gây ra `ValueError`.

Chạy `python3 -B check.py src`. Mã thoát 0 khi mọi trường hợp đều đạt, 1 khi có lỗi.
