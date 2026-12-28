# SA · Lượt đọc đầu

“Tôi muốn làm một trang web cho thuê dụng cụ” xác định kênh và loại dịch vụ. Chưa rõ ai sở hữu dụng cụ, ai được quyền hứa giao hàng và kết quả nào đáng để đầu tư. Chưa chốt phạm vi MVP.

**Cách hiểu để kiểm tra.** Có thể người thuê cần biết dụng cụ nào phù hợp và còn dùng được trong thời gian họ cần. Nếu khó khăn chính là tìm đúng dụng cụ, thông tin để so sánh và cách hỏi nơi cho thuê có thể đã hữu ích. Nếu khó khăn là bị từ chối sau khi đã lên kế hoạch, cần xem xét độ tin cậy của lời xác nhận.

**Phản ví dụ giả định.** Cửa hàng chỉ có một máy khoan. Lịch cho thấy máy sẽ được trả sáng nay, nhưng người thuê trước xin gia hạn qua điện thoại. Nếu trang web vẫn xác nhận cho người khác đến lấy, cửa hàng đã hứa cùng một máy hai lần. Thêm lượt đặt trực tuyến có thể làm tăng số chuyến đi vô ích.

## Ba câu hỏi quyết định

1. Người thuê thường bỏ cuộc lúc tìm dụng cụ, chờ trả lời hay đến nhận? Nếu có, đối chiếu các yêu cầu không thành với lần giao thành công và lý do dừng. Số lượt xem trang không phân biệt được các nguyên nhân này.
2. Một đơn vị quản lý kho hay nhiều chủ dụng cụ tự duyệt? Ai có quyền xác nhận, gia hạn, hủy, kể cả qua kênh khác? Cần biết nơi ghi nhận cuối cùng và ai chịu trách nhiệm khi hai nơi ghi khác nhau.
3. Khi nào một chiếc thực sự sẵn sàng cho lượt tiếp theo? Đối chiếu giờ hẹn trả, giờ trả thực tế và kết quả kiểm tra máy. Cần làm rõ liệu có thể đổi sang chiếc tương đương và ai đồng ý đổi.

## Ranh giới cần kiểm tra

Gửi yêu cầu khác với được bảo đảm có máy. Nếu có cam kết, mọi kênh phải cùng tính phần số lượng đã cam kết trong khoảng thời gian trùng nhau. Hai yêu cầu đồng thời cho chiếc cuối cùng không thể cùng được xác nhận. Hủy một yêu cầu chỉ giải phóng phần của yêu cầu đó. Nếu máy trả trễ hoặc hỏng, cần biết ai xử lý lời hứa đã có và báo cho người bị ảnh hưởng.

## So sánh ít tốn kém

Thử cục bộ bằng dữ liệu giả. So sánh danh mục kèm yêu cầu và người giữ kho xác nhận thủ công với phương án kiểm tra lịch trước khi xác nhận. Dùng cùng chuỗi yêu cầu, gồm trùng giờ, gia hạn ngoài trang và trả máy hỏng. Đếm số cam kết không thể thực hiện, số lần phải xác minh lại và số thao tác của người giữ kho trên mỗi yêu cầu được giải quyết đúng.

Tạm ưu tiên thử cách thủ công vì chưa có bằng chứng rằng khâu xác nhận gây chậm. Đảo hướng nếu kiểm tra lịch giảm công xử lý lặp lại hoặc ngăn được cam kết trùng mà cách thủ công bỏ sót, đồng thời vẫn xử lý đúng thay đổi ngoài trang. Nếu cả hai cùng sai vì tin trả máy đến muộn, cần kiểm tra cách cập nhật kho trước. Phép thử này chỉ đánh giá tính nhất quán và công xử lý, chưa chứng minh nhu cầu hay hiệu quả kinh doanh.
