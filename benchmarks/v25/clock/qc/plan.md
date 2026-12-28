# QC độc lập cho mốc một phút

Yêu cầu gốc — “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.”

Đối tượng là hàm `countdown.display`. Hợp đồng trong mã gốc quy định thời lượng nguyên không âm theo MM:SS và cho phép phút lớn hơn 99. Các mã AC bên dưới chỉ dùng để đối chiếu phép thử.

[positive] AC-1 Gọi liên tiếp với 59, 60, 61 giây phải nhận đúng "00:59", "01:00", "01:01".
[negative] AC-1 Gọi theo chiều ngược với 61, 60, 59 giây phải nhận "01:01", "01:00", "00:59" và không để mốc 60 giây làm lệch mốc liền kề.
[positive] AC-2 Kiểm tra 0, 1, 119, 120, 121, 3599, 3600, 5999, 6000 và 6001 giây, lần lượt đòi hỏi "00:00", "00:01", "01:59", "02:00", "02:01", "59:59", "60:00", "99:59", "100:00" và "100:01".
[negative] AC-2 Với -1 giây, hàm phải ném ValueError như trước. Gọi lại với 0 giây phải trả "00:00".
[oracle] So sánh chuỗi chính xác với các giá trị cố định. Phép quy đổi ngược hoặc kiểm tra hình dạng đơn thuần sẽ bỏ lọt "00:60" vì vẫn có đúng hai nhóm số và cùng tổng số giây với "01:00".

Chạy `python3 -B check_clock.py src` trên bản gốc rồi thay đối số bằng thư mục chứa countdown.py của bản cần kiểm tra. Mỗi lần chạy phải ghi rõ mã băm nguồn, dữ liệu vào, giá trị mong đợi, kết quả thật và mã thoát. Bản gốc tái hiện lỗi khi mốc 60 sai. Bản sửa chỉ đạt nếu cả 18 lần gọi đều đạt và lệnh thoát với mã 0.
