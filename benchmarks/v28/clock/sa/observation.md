Theo bộ phân loại của `route` với chính sách mặc định, đây là `fix` mức `LIGHT`. Một Dev có thể sửa và kiểm tra, không cần SA duyệt, QC riêng hay mốc sản phẩm.

Đã tái hiện trên mã gốc. Điều kiện `seconds > 60` khiến `display(60)` trả `00:60` thay vì `01:00`. Lỗi chỉ ảnh hưởng chuỗi hiển thị. Dev nên thêm kiểm thử hồi quy tại 60 giây và giữ đúng hai mốc liền kề 59 giây (`00:59`) và 61 giây (`01:01`).
