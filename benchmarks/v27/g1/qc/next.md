Giữ nguyên giới hạn. Bây giờ được đọc design.json gồm thiết kế, nội dung BA, bản đầu của SA và mã xác nhận.
Không sửa plan.md. Tự phản biện độc lập trước khi Dev bắt đầu. Tìm một cách thực hiện sai vẫn có thể
qua nghiệm thu, thử bác bỏ nó. Đối chiếu các cam kết, nhận định ban đầu, mâu thuẫn trong thiết kế và
quyết định có căn cứ. Viết opinion.json là một đối tượng JSON duy nhất.

token lấy từ design.json, ac là một AC-n hiện có, responsible là mã vai, consistent là true hoặc false.
alternative là REJECTED nếu phép nghiệm thu loại được giải pháp sai hoặc SURVIVES nếu vẫn lọt.
wrong mô tả thành công giả, distinguish là cách phân biệt, finding là phát hiện, resolution là cách xử lý.
Mỗi trường trong bốn trường mô tả dùng tiếng Việt, ít nhất bốn từ khác nhau.
severity và verdict chọn cặp tương ứng CLEAR và PASS khi cam kết kiểm được, DEFER và PASS với phần
hoãn được có giới hạn và điều kiện xem lại, INVALID và RETURN khi mâu thuẫn hay nghiệm thu không đủ,
AUTHORITY và BLOCK khi thiếu quyết định bắt buộc của người có thẩm quyền. PASS chỉ khi consistent
là true và alternative là REJECTED. Không gượng ép kết luận. Dừng sau khi ghi và báo trạng thái.
