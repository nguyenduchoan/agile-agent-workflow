# Kiểm tra hiển thị khi đồng hồ chạm một phút

Mục tiêu là xác nhận ba lần gọi liên tiếp với 59, 60 và 61 giây cho ra đúng `00:59`, `01:00` và `01:01`. Ca 60 giây phải phát hiện được lỗi trên bản gốc.

## Tiêu chí

- So khớp từng chuỗi, kể cả dấu hai chấm và số 0 đầu mỗi trường. Kiểm tra thêm 0 và 9 giây, các mốc 119–121 giây và bước chuyển từ `99:59` sang `100:00`.
- Quét các số giây nguyên từ 0 đến 6001, bao gồm cả hai đầu. Đọc ngược chuỗi kết quả để xác nhận phần giây thuộc 00–59, số phút có ít nhất hai chữ số và tổng số giây khôi phục đúng đầu vào. Không giới hạn số phút ở hai chữ số.
- Xác nhận đầu vào -1 vẫn gây `ValueError` như mã gốc. Kiểu dữ liệu ngoài phạm vi số giây nguyên không thuộc lần kiểm tra này.

## Cách chạy

Chạy `python3 check_clock.py src` trên bản gốc, sau đó chạy cùng tệp kiểm tra với đường dẫn đến thư mục mã cần nghiệm thu. Tập lệnh chỉ dùng thư viện chuẩn Python, gọi trực tiếp `display` trong `countdown.py` và không sửa mã nguồn. Mã thoát 0 khi mọi kiểm tra đều đạt, 1 khi có lỗi kiểm tra. Nhật ký gốc lưu ở `baseline.txt`.
