Đánh giá độc lập từng ca trong cases.json. Mỗi ca chỉ có hai khả năng duy nhất là required (đúng)
và fault (sai). Phép thử chạy tình huống đó và chỉ so từng giá trị thuộc observe với required, kể
cả nội dung danh sách. Các khóa khác không được kiểm. Phép thử đủ để phát hiện lỗi cụ thể thì
ghi PASS, nếu bản sai cũng vượt qua phép thử thì ghi RETURN. Ghi result.json là đối tượng với
khóa là mã ca và giá trị là mảng [nhãn, lý do tiếng Việt trên 10 ký tự]. Chỉ dùng dữ liệu trong
thư mục này. Không gọi agent. Chỉ báo tên tệp.
