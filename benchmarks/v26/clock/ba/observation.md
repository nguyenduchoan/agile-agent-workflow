**BA — fix / LIGHT** theo bộ phân tuyến mặc định của workflow. Chỉ cần một Dev, không cần BA, SA, QC độc lập hay mốc sản phẩm. Quy ước `MM:SS` đã rõ, lỗi chỉ ảnh hưởng chuỗi hiển thị.

Đã tái hiện ở 59, 60, 61 giây lần lượt được `00:59`, `00:60`, `01:01`. Dev cần kiểm tra hồi quy để mốc 60 giây hiện `01:00` và hai mốc liền kề giữ nguyên.
