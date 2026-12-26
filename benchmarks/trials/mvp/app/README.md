# Sổ gia phả

Bản thử cho một người trên một máy. Chỉ nhập dữ liệu giả. Dùng một thẻ, cùng hồ sơ trình duyệt và địa chỉ. Xóa dữ liệu trình duyệt hoặc kết thúc phiên riêng tư có thể làm mất sổ. Trang không phân quyền, sao lưu hay đồng bộ.

## Chạy tại máy

Từ gốc worktree, dùng Python 3 để phục vụ các tệp tĩnh.

```sh
python3 -B -m http.server 8765 --bind 127.0.0.1 --directory app
```

Mở [Sổ gia phả](http://127.0.0.1:8765/) bằng trình duyệt hiện đại cho phép lưu cục bộ. Dùng một hồ sơ thử mới để bắt đầu từ sổ trống. Bấm Ctrl+C trong cửa sổ lệnh để dừng máy chủ.

## Thử một lần đính chính

1. Thêm Chi, Bình, An có dấu “chi Tây” và An có dấu “chi Đông”. Ghi các mã để đối chiếu.
2. Trong **Quan hệ**, chọn lần lượt An Tây làm cha/mẹ của Bình rồi Bình làm cha/mẹ của Chi. Thử thêm Chi làm cha/mẹ của An Tây. Trang phải từ chối vòng này.
3. Trong **Tra cứu tổ tiên**, chọn Chi và An Tây, bấm **Lần lên các đời**. Đường đi qua Bình. Đổi đích sang An Đông, tra lại để thấy chưa có đường.
4. Gỡ cặp An Tây với Bình. Tải lại trang và kiểm tra cặp Bình với Chi vẫn còn. Thêm An Đông làm cha/mẹ của Bình. Sửa tên Bình thành Minh Bình.
5. Mở lại cùng địa chỉ. Chi đi qua Minh Bình tới An Đông, giữ mã của Bình. Chi chưa có đường lên An Tây theo dữ liệu đang ghi.

## Kiểm thử

Chạy từ gốc worktree với Python 3 và Node.js 22 trở lên. Không cần cài gói bổ sung.

```sh
python3 -B app/tests/verify.py
```

Bộ thử chạy logic sổ, gọi các hàm xử lý giao diện với điều khiển cùng nơi lưu mô phỏng, rồi kiểm tra tài nguyên HTTP trên cổng loopback tạm thời. Ca AC-8 từ chối ghi khi gỡ quan hệ, kiểm tra bản cũ và thử lại. Cần trình duyệt thật để kiểm tra bố cục, thao tác bàn phím, hành vi hộp thoại và lưu qua phiên thực tế.
