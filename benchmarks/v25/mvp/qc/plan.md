# Kế hoạch kiểm thử trang gia phả MVP

Mục tiêu là kiểm tra người giữ sổ có thể tra đúng nhánh, sửa một liên kết nhầm và tiếp tục tra sau khi đóng trang. Kế hoạch lập từ input.json trước khi nhận mã. Chưa thực hiện ca nào.

Chỉ dùng dữ liệu hư cấu, chạy cục bộ với một thẻ duy nhất. Mỗi lần mở lại đều đóng thẻ rồi mở cùng địa chỉ trong cùng hồ sơ trình duyệt, giữ nguyên dữ liệu trang. Dùng sổ thử riêng cho từng nhóm độc lập. Theo dõi yêu cầu mạng để phát hiện việc gửi dữ liệu ra ngoài. Không công bố sổ.

## Mốc đối chiếu

Tự nhập lần lượt Thu, An có dấu hiệu Đông, An có dấu hiệu Tây, Bình và Chi. Ghi riêng các mã nhìn thấy khi tạo từng người, ký hiệu lần lượt là T, Đ, X, B và C. Ký hiệu chỉ dùng trong biên bản. Cặp (Đ,B) nghĩa là An có dấu hiệu Đông là cha/mẹ của Bình. Sổ gốc có đúng năm hồ sơ và ba cặp (T,Đ), (Đ,B), (Đ,C). Dựng lại mốc này khi bắt đầu một nhánh thử mới.

[positive] AC-4 Từ sổ gốc, gỡ (Đ,B) rồi mở lại. Còn năm hồ sơ đúng mã, chỉ còn (T,Đ) và (Đ,C), Bình không có cha/mẹ đã ghi nhận và Đ chỉ có con C. Nối (X,B) rồi mở lại. Chỉ có (T,Đ), (Đ,C), (X,B). Từ B chỉ lên được X, từ C vẫn qua Đ lên T, và tra xuống từ X chỉ thấy B.
[negative] AC-6 Dùng sổ riêng chỉ có Đ và B đã nối (Đ,B). Sau khi xác nhận mốc đã lưu, gây lỗi ghi ở lần lưu kế tiếp bằng công cụ thử cục bộ, giữ khả năng đọc rồi gỡ (Đ,B). Phải báo chưa lưu, Đ vẫn thấy con B và B vẫn thấy cha/mẹ Đ ngay lúc đó và sau khi mở lại. Cho phép ghi lại rồi gỡ lần nữa. Mở lại phải còn hai mã cũ, cả hai phía đều hết liên kết.
[oracle] Với mỗi mốc, đối chiếu từng mã, tên và dấu hiệu với bản ghi tay. Từ danh sách con của từng người lập các cặp (người đang xem, con), từ danh sách cha/mẹ lập riêng các cặp (cha/mẹ, người đang xem). So cả hai danh sách với các cặp kỳ vọng, đếm cả số lần mỗi cặp xuất hiện. Sai mã, thiếu, thừa, lặp hoặc lệch một chiều đều là lỗi, kể cả khi tổng số người và số cặp đúng. Lặp phép đối chiếu sau khi mở lại, lần từng đường theo mã để phát hiện dẫn sai hồ sơ.

## Các ca bổ sung

**AC-1 — Sổ mới.** Kiểm tra thông báo dùng thử cục bộ, chỉ dùng dữ liệu giả, một thẻ và nguy cơ mất dữ liệu khi xóa dữ liệu trang. Nhập ba dấu cách, phải có lý do từ chối và sổ vẫn trống. Nhập “  Thu  ” rồi mở lại. Chỉ có một Thu đã cắt khoảng trắng, có mã riêng, cả cha/mẹ lẫn con đều chưa ghi nhận.

**AC-2 — Hai người trùng tên.** Tiếp tục từ Thu, tạo hai An đúng dấu hiệu. Kiểm tra tên, dấu hiệu và hai mã khác nhau ở cả hai bộ chọn quan hệ và khi tra. Thử sửa Đ thành ba dấu cách, phải báo lỗi và giữ nguyên tên. Đổi Đ thành An Khê rồi mở lại, chỉ tên của Đ thay đổi. Đổi về An, xác nhận X vẫn nguyên vẹn.

**AC-3 — Lần theo từng đời.** Thêm Bình và Chi, tự nối đúng ba cặp của sổ gốc rồi mở lại. Từ B đi qua Đ tới T, từ T qua Đ tới cả B và C, X chưa có con. Nối lại (Đ,B) phải báo đã có và vẫn chỉ có một cặp ở mỗi chiều. Đổi tên C thành Mai, tra từ T qua Đ tới Mai và ngược lại vẫn đúng mã. Đổi về Chi, mở lại và kiểm tra sổ gốc.

**AC-5 — Vòng và tổ tiên chung.** Bắt đầu lại từ sổ gốc. Thử (T,T) rồi (B,T), mỗi lần phải nêu lý do tương ứng là tự nối hoặc tạo vòng, cho chọn lại và giữ nguyên sổ khi mở lại. Tiếp đó nối (T,X) và (X,B). Sau khi mở lại, B phải có đúng hai cha/mẹ Đ và X, cả hai đều dẫn tới cùng mã T. Sổ có năm người, năm cặp và C vẫn chỉ có cha/mẹ Đ.

## Ghi nhận

Ở từng mốc, ghi thao tác, kết quả dự kiến, kết quả quan sát trước và sau khi mở lại, cùng sai lệch nếu có. Với lỗi ghi, xác nhận lần ghi thực sự thất bại. Nếu chưa tạo được lỗi có kiểm soát thì ghi rõ ca chưa kiểm chứng. Chỉ kết luận đạt khi đã kiểm chứng đủ sáu tiêu chí và không phát hiện dữ liệu gửi ra ngoài.
