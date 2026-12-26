# Kiến trúc sổ gia phả thử nghiệm

## Phạm vi và nguồn dữ liệu

Thiết kế MVP cho trang tĩnh trong `app/`, phục vụ từ một địa chỉ loopback cố định. Tài nguyên đặt cục bộ. Một người thao tác trong một thẻ trình duyệt. Chỉ dùng phiếu giả ghi quan hệ cha/mẹ ruột và con. Người giữ phiếu chịu trách nhiệm xác minh từng cặp. Chưa hỗ trợ dữ liệu thật, chia sẻ, phân quyền, sao lưu hoặc nhiều người cùng ghi.

## Từ nhập liệu tới tra cứu

- Giao diện nhận tên, dấu phân biệt và lựa chọn người theo mã. Hiện tên như văn bản, kèm dấu phân biệt và mã. Tên có thể đổi hoặc trùng. Mã giữ nguyên.
- Sổ gồm các hồ sơ và các cặp có hướng giữa hai mã tồn tại. Cấm tự nối, lặp cặp và tạo vòng. Trước khi thêm cha/mẹ P cho con C, từ P lần ngược lên. Nếu đã tới được C thì phải từ chối. Nhiều đường hội tụ ở cùng tổ tiên vẫn hợp lệ.
- Tra cứu đi từ con lên, trả một đường theo các cặp hiện hành giữa hai người khác nhau. Khi đổi đầu tra hoặc sửa sổ, xóa hoặc tính lại kết quả. Không tìm thấy đường chỉ nói lên giới hạn của dữ liệu đang có.

## Ghi và khôi phục

Một khóa localStorage có phiên bản giữ cả sổ. Chỉ tạo sổ trống khi khóa chưa tồn tại. Nếu không đọc được hoặc dữ liệu không hợp lệ, báo lỗi và tránh ghi đè. Tạo bản mới, kiểm tra, ghi cả bản rồi đọc đối chiếu trước khi xác nhận. Khi bị từ chối ghi, giữ bản cũ để thử lại. Nếu chưa xác minh được kết quả, đọc lại trước thao tác tiếp theo.

Đính chính gồm hai lần lưu riêng. Sau khi gỡ thành công, có thể đóng rồi mở lại để bổ sung cặp đúng từ phiếu. Không lưu lịch sử. Khi cần xử lý tranh chấp, phải thiết kế lại cách lưu nguồn và quyết định trước khi dùng sổ cho việc đó.

## Cách kiểm tra thiết kế

Nhập từ sổ trống, đổi nhánh giữa hai người cùng tên, kiểm cả hai mã đích sau khi mở lại. Thử gỡ khi nơi lưu từ chối ghi, kiểm bản cũ còn nguyên. Với hai đường cùng tới một tổ tiên, gỡ bước đầu của một đường rồi kiểm từng bước của đường còn lại.
