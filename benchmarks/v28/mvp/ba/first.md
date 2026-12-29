# Nhận định ban đầu của BA

Đề bài “Tôi muốn làm một trang web gia phả” xác nhận loại sản phẩm và kênh sử dụng. Chưa rõ người dùng chính, công việc họ muốn làm, dữ liệu hiện có và ai được xem. Vì vậy, các đề xuất dưới đây là giả thuyết để kiểm tra trước khi chốt phạm vi.

## Nhu cầu có thể kiểm chứng

Giả sử một người đang ghi lại gia phả gia đình. Họ cần biết một thành viên thuộc nhánh nào, ai là cha mẹ và ai là con của người đó. Quan hệ giữa các thành viên là căn cứ để dựng cây. Chỉ lưu tên và năm sinh sẽ không đủ để xác định các nhánh.

Đề xuất thử một luồng nhỏ. Người lập gia phả tạo hồ sơ bằng tên thường dùng, có thể thêm năm sinh nếu biết. Từ hồ sơ đó, họ chọn người đã có hoặc tạo người mới để nối quan hệ cha mẹ – con. Họ xem lại ba thế hệ trên cây và có thể gỡ liên kết nhập nhầm mà vẫn giữ hai hồ sơ.

## Tình huống kiểm tra

Dùng dữ liệu giả trên máy cục bộ, chưa công bố trang web.

- Hai người trùng tên ở hai nhánh vẫn có hồ sơ riêng. Khi nối quan hệ, người nhập có thể phân biệt họ qua năm sinh hoặc người thân đã biết.
- Khi chỉ biết một phụ huynh, vẫn tạo được liên kết. Xem từ phía cha mẹ hoặc phía con đều thấy đúng quan hệ sau khi tải lại trang.
- Nếu A là cha của B và B là mẹ của C, hệ thống từ chối đặt C làm cha hoặc mẹ của A và giải thích vòng lặp.

## Cần làm rõ trước khi chốt

1. Mục đích đầu tiên là nhập gia phả từ đầu hay tra cứu cây có sẵn? Nếu đã có dữ liệu, cần biết định dạng và quy mô để đánh giá cách đưa lên web.
2. Ai được xem, sửa và xem thông tin của người còn sống? Câu trả lời quyết định cách giới hạn truy cập.
3. Gia đình muốn thể hiện những quan hệ nào, chẳng hạn vợ chồng, cha mẹ nuôi hay nhiều đời kết hôn? Điều này ảnh hưởng đến cách ghi nhận quan hệ và trình bày các nhánh.
