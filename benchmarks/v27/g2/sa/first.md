# Nhận định ban đầu của SA

Đề bài chỉ xác nhận mong muốn làm website gia phả. Chưa rõ người dùng muốn xem tư liệu đã có hay tự lập và cập nhật phả hệ. Đây là điểm cần làm rõ trước khi chọn cách lưu dữ liệu và phân quyền.

## Giả thuyết MVP để kiểm chứng

Thử với một gia đình và ba thế hệ dữ liệu giả. Từ một người, người xem có thể nhận diện đúng người đó, tìm cha mẹ và con, rồi chọn người thân để xem tiếp. Danh sách theo quan hệ đủ để kiểm tra luồng này. Nếu mục tiêu chính là nhìn toàn dòng họ, cần thử sơ đồ nhiều đời ngay từ đầu.

Nếu cần cập nhật, thử thêm một người, liên kết với người đã có và gỡ liên kết nhập sai mà vẫn giữ hồ sơ hai bên. Nếu chỉ tra cứu, có thể dùng bộ dữ liệu dựng sẵn, chưa cần màn hình biên tập.

## Cấu trúc và căn cứ

- Mỗi người có mã riêng, tên hiển thị và năm sinh nếu biết. Cho phép trùng tên và thiếu năm vì tư liệu gia đình có thể không đầy đủ.
- Lưu riêng từng cặp cha mẹ và con theo chiều từ cha hoặc mẹ đến con. Nhờ vậy có thể ghi nhận một bên chưa rõ và dùng lại cùng một hồ sơ khi người đó xuất hiện ở nhiều nhánh.
- Khi thêm quan hệ, kiểm tra hai hồ sơ tồn tại, tránh liên kết trùng, tự liên kết và vòng tổ tiên. Thử với A là cha của B, B là mẹ của C. Hệ thống phải từ chối đặt C làm cha hoặc mẹ của A.
- Chưa suy ra quan hệ hôn nhân từ việc có con chung. Cần xác nhận có ghi nhận vợ chồng, cha mẹ nuôi hoặc nhiều cuộc hôn nhân không.

## Điều cần hỏi trước khi chốt

Ai được xem và sửa, đặc biệt với người còn sống? Hiện có dữ liệu ở dạng nào, khoảng bao nhiêu người và bao nhiêu đời? Câu trả lời quyết định cách nhập liệu, mức chi tiết được hiển thị và cách trình bày các nhánh. Bản thử chỉ chạy cục bộ, không công bố.
