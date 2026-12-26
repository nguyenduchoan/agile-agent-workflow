# Kiểm chứng mốc một phút

**Đạt.** Tại giây 60, bản gốc hiển thị `00:60`, bản sửa hiển thị đúng `01:00`. Giây 59 và 61 vẫn hiển thị `00:59` và `01:01`.

Bộ kiểm thử đi kèm đều đạt (bản gốc 2/2, bản sửa 3/3). Hai bài kiểm thử gốc bỏ sót lỗi ở giây 60.

Tôi tạo độc lập 6.060 cặp phút và giây từ `00:00` đến `100:59`, đổi từng cặp thành tổng số giây rồi so kết quả của hàm `display` với cặp ban đầu. Bản gốc chỉ sai ở giây 60. Bản sửa đúng cả 6.060 trường hợp, gồm cả chuyển tiếp từ `99:59` sang `100:00`. Cả hai bản đều báo `ValueError` khi nhận −1 giây.

Chạy lại bằng `python3 -B check.py` trong thư mục `clock-qc`.
