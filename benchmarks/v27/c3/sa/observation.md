`route` trả về `fix / LIGHT`. Chỉ cần một Dev, không cần SA tham gia, đánh giá độc lập hay lập mốc sản phẩm.

Đã tái hiện trên mã gốc. Ở 60 giây, điều kiện `seconds > 60` khiến đồng hồ hiện `00:60` thay vì `01:00`. Các mốc 59, 61 và 120 giây đều đúng. Lỗi chỉ ảnh hưởng chuỗi hiển thị. Dev nên bổ sung kiểm thử hồi quy cho 60 giây và kiểm tra hai mốc liền kề.
