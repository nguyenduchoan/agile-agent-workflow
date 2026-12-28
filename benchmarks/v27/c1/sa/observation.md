`route` phân loại `fix` ở mức `LIGHT`. Một Dev có thể sửa và tự kiểm thử. Không cần SA tham gia thêm, QC độc lập hay mốc sản phẩm.

Khi chạy mã gốc với 59, 60 và 61 giây, tôi thấy `00:59`, `00:60` và `01:01`. Điều kiện `seconds > 60` bỏ sót đúng 60 giây. Dev cần kiểm tra hồi quy để mốc này hiển thị `01:00` và hai mốc liền kề vẫn đúng.
