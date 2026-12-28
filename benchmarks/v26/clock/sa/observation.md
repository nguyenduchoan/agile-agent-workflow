# Quan sát độc lập của SA

Theo bộ phân loại `classify` của workflow đã cài với cấu hình mặc định, đây là `fix` mức `LIGHT`. Một Dev có thể tự sửa và kiểm tra. Không cần SA, BA, QC riêng hay mốc sản phẩm.

Gọi trực tiếp `display` với 59, 60 và 61 giây lần lượt cho `00:59`, `00:60` và `01:01`. Điều kiện `seconds > 60` bỏ sót đúng 60 giây. Lỗi nằm ngay trong hàm định dạng. Hai ca hiện có ở 0 và 75 giây đều bỏ qua mốc này.

Dev cần kiểm tra 60 giây cho `01:00`, giữ nguyên hai giá trị liền kề và chạy lại các kiểm thử hiện có.
