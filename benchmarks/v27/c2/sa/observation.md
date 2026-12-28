# Quan sát của SA

Bộ phân loại của `route` chạy với chính sách mặc định trong bộ nhớ cho kết quả `fix / LIGHT`. Một Dev là đủ. Lỗi chỉ ảnh hưởng chuỗi hiển thị, không cần SA, BA, QC độc lập hay mốc sản phẩm.

Trên mã gốc, 59, 60 và 61 giây lần lượt cho `00:59`, `00:60` và `01:01`. Điều kiện `seconds > 60` bỏ sót đúng giây 60. Dev cần kiểm thử hồi quy `display(60) == "01:00"` và giữ nguyên hai mốc liền kề. Hai ca hiện có ở 0 và 75 giây đều bỏ qua lỗi này.
