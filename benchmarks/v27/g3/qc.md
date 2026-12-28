### QC.review

Đã so SHA-256 của kế hoạch với hồ sơ niêm phong và đối chiếu toàn văn nhận định đã đăng ký trước khi chạy. Tôi lập phiếu riêng gồm từng cặp mã con và phụ huynh từ nguồn giả. Đối chiếu từng mã, tên và dấu hiệu trên nút rồi bấm cả hai chiều, kể cả nhánh không sửa. Bản v1 cho N nối A và D, A có M và N, B chưa ghi nhận con. Sau khi nạp bản đảo dòng, tôi đọc được trạng thái sau từ các nút và tiêu đề.

[observed] NHANH AC-3 MATCH DOI {"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]}
[pretest] AC-5 Khi đang tra Huệ trên v1, thêm N vào dòng L, tạo vòng L → N → A → L. Ô tìm khóa ngay lúc sửa, nhãn cùng nhánh cũ biến mất. Mở báo vòng qua L ở dòng 2, giữ nguyên nháp với chữ “Bản nháp chưa mở”. Cả nút Huệ ngoài vòng cũng không tra được. Sửa sang v2 thì tra lại được.
[evidence] SIMULATED Node 24 chạy mã thật với bộ mô phỏng app/tests/dom.js của Dev. QC tự lập nguồn, phiếu chấm và sáu nhóm kiểm định riêng. Đã đọc HTML và CSS. Máy thiếu tệp chạy trình duyệt, chưa xác minh hiển thị, bàn phím, đóng thẻ hay cách trình duyệt phục hồi biểu mẫu. Chưa thử với người dùng, chưa đo công sức so với giấy, chưa xác nhận giá trị hay phê duyệt.

Kiểm thêm hai mã p và P của hai người cùng tên Bách. Khi bỏ cả Xuân và chuyển Cúc từ p sang P trong bản cùng nhãn, tìm Xuân không còn kết quả, Cúc chỉ dẫn lên P và p không còn con. Đối chiếu độc lập toàn bộ 4.096 đồ thị bốn mã không tự nối bằng bao đóng bắc cầu. Cả 543 đồ thị hợp lệ khớp hai chiều và 3.553 đồ thị còn lại đều bị từ chối vì vòng.

Chạy lại bằng `node --test app/tests/book.test.js app/tests/viewer.test.js .local/agent-runs/qc/check.test.js` trong worktree có mã kiểm định riêng. Bản thử chỉ đọc nguồn giả tại máy. Người giữ chịu trách nhiệm giữ bản ngoài trang và kiểm nguồn trước khi mở. Cần người chuẩn bị và người chấm riêng khi so với giấy, đổi thứ tự tra để giảm ảnh hưởng trí nhớ và tính cả công chép, sửa, kiểm lại qua nhiều lượt. Dừng nếu sai nhánh hoặc tốn công hơn giấy ở cùng độ đúng.
[audit] 8f2dc78f98523e39 | Giữ cùng nhãn bản khi đính chính có thể làm trang tái dùng danh sách con cũ. | Đối chiếu từng liên kết hai chiều với phiếu theo mã. Cùng nhãn và thứ tự dòng, THEM cho A có M và N, DOI cho A chỉ có M. Cả hai lần đều đi từ N qua B đến H rồi về N. Phiên mô phỏng mới trống, chỉ nạp lại v2 từ tệp riêng mới có nhánh đã sửa. | Khớp cam kết tra đúng bản đang mở. Chọn bản mới nhất và giữ nguồn vẫn do người giữ sổ thực hiện, chưa đo giá trị thực tế.

### QC.business

AC-3 và AC-4. Tôi thử giả thuyết tra lên đúng nhưng danh sách con còn sót. Trên v2 từ N qua Vinh ở Bến tới Huệ và bấm ngược về B rồi N. Vinh ở Đồi chỉ có M. Trên v3 mở hai lần, cả hai Vinh đều dẫn xuống N, D cũng chỉ có một N. Cùng thao tác với hai bản giữ nguyên nhãn @thu và thứ tự dòng, mở bản thêm rồi bản thay. N chuyển từ A, B, D sang B, D và A mất đúng N. B vẫn có N một lần, M vẫn qua A tới L. Kết quả loại được việc tái dùng bản cũ theo nhãn, nhưng trang không giúp chọn bản có hiệu lực.

### QC.results

- AC-1 PASS Kiểm hướng dẫn, cảnh báo giả và tự lưu trong HTML. Mở trống bị chặn. Tự lập t1 rồi tra Sen thấy S ở Đồi, chưa ghi nhận phụ huynh.
- AC-2 PASS v1 có đủ hai Vinh. A nối L và có M, N. B nối H và chưa ghi nhận con. Tìm Quế báo không có kết quả rồi tìm lại Nam đi qua A tới L.
- AC-3 PASS v2 đảo dòng cho N nối B ở Bến và D ở Làng. Lần qua B tới H và ngược về N. A ở Đồi chỉ có M, từ M vẫn tới L qua A. Mã và dấu hiệu trên nút khớp đích.
- AC-4 PASS Nạp v3 hai lần cho N nối đúng A, B, D. A có M, N. B và D mỗi người chỉ có N. Từ N đi lên được cả L lẫn H qua đúng hai Vinh.
- AC-5 PASS Mười một bản lỗi riêng đều nêu dòng và lý do, giữ nháp và chặn tra. Gồm các trường thiếu, trùng, mã lạ, tự nối, vòng qua L và vòng ở nhánh tách rời. Sửa thành v2 khôi phục đúng cả hai chiều.
- AC-6 PASS Ghi v2 vào tệp riêng, phát sự kiện rời trang khi có nháp dở rồi tạo phiên mô phỏng mới. Ô dán và kết quả trống. Đọc lại tệp, nạp lại trước và sau khi đảo hai Vinh đều thấy nhãn v2 và N qua B tới H.
- AC-7 PASS v4 chỉ còn D trên N, Vinh chỉ còn A, Bình mã B nối H và chưa ghi nhận con. v5 khôi phục N dưới Bình, N vẫn nối D, M vẫn nối A.
