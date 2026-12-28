# Kết quả QC độc lập

**Đạt 18/18 lần gọi** trên bản sửa, mã thoát 0. Mã băm của kế hoạch, phép thử và kết quả gốc khớp với lần chạy đầu.

- AC-1 đạt 6/6. Ở cả chiều tăng và giảm, 60 giây hiển thị `01:00` thay cho `00:60` trên bản gốc. Hai mốc liền kề vẫn hiển thị `00:59` và `01:01`.
- AC-2 đạt 12/12. Các mốc khác, gồm 100 phút, vẫn đúng. Đầu vào -1 vẫn gây `ValueError` và lần gọi kế tiếp với 0 trả về `00:00`.

Kết luận giới hạn ở hàm `countdown.display` và các đầu vào trong `plan.md`. Chi tiết từng lần gọi có trong `baseline.txt` và `after.txt`.
