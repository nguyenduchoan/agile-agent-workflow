# Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.

Phạm vi chỉ gồm phép tách phút, giây và kiểm thử của hàm `display`.
Tại 60 giây, mã ban đầu trả về `00:60` dù cả hai kiểm thử cũ đều đạt.

- [x] 59, 60 và 61 giây lần lượt hiển thị `00:59`, `01:00` và `01:01`.
- [x] Giữ định dạng cho 0 giây, 75 giây, hai phút và thời lượng vượt 99 phút. Vẫn từ chối thời lượng âm.

Thay điều kiện bỏ sót 60 giây bằng `divmod(seconds, 60)`.
Kiểm thử mới thất bại ở 60 giây trước khi sửa. Sau khi sửa, cả 3 kiểm thử đạt với
`python3 -B -m unittest discover -s src -v`. Kiểm tra trực tiếp tại 120 và 6001 giây
cho kết quả `02:00` và `100:01`. Đầu vào −1 giây gây lỗi `ValueError` như trước.

## Kiểm chứng

Hồi quy hiển thị và mốc 59, 60, 61 giây PASS

## Kiến trúc

unchanged: giữ nguyên giao diện display và định dạng MM:SS

Mức kiểm tra áp dụng: LIGHT

## Evidence

9b3166146d909217250afb5e3eabc2e1f1c9479dfe4ffc04eeb42a038736fb38
- technical · PASS
- browser · NOT_RUN
- usability · NOT_RUN
- value · NOT_VALIDATED
- approval · PENDING

---
Task `fix01` · branch `fix/fix01` → `main`
