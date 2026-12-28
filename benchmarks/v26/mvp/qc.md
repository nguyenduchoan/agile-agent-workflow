### QC.review

[observed] DOI AC-2 MATCH BA_DOI {"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]}
[pretest] AC-3 Đã đối chiếu SHA-256 của kế hoạch phiên bản 1 với bản niêm phong. Khi chỉ có A → B, B → A báo vòng và giữ hai lựa chọn. Mở lại vẫn chỉ có A → B, C đứng riêng. Ghi B → C thành công. C → A báo vòng, C → C báo nối chính mình. Mở lại còn đúng hai cặp.
[evidence] SIMULATED Từ gốc worktree chạy `python3 -B .local/agent-runs/qc/replay.py`. Chạy lại bảy nhóm của Dev, nhận đúng sáu tài nguyên qua HTTP cục bộ và kiểm độc lập bằng 17 tiến trình Node 24.24.0 với Web Storage trên đĩa. Mỗi tiến trình dựng DOM mô phỏng từ HTML và nạp mô-đun ứng dụng. Đọc các nhãn, đi theo nút từng đời, so hai danh sách trực tiếp với phiếu và bản lưu. Thiếu trình duyệt thực thi nên chưa kiểm tra đóng thẻ thật, cách hiển thị, tương tác hay độ bền của kho trình duyệt.

Ca độc lập có A → B, A → C, B → D, C → D và D → F. Thử F → A bị chặn. Gỡ B → D từ phía người có con, F → A vẫn bị chặn dù đường qua B đã mất. Mở lại đi từ F qua D, C tới A, còn B hết con. B và F cùng tên Bình nhưng chọn đúng từng mã. Phép thử này phát hiện trường hợp gỡ một nhánh khiến chương trình bỏ sót vòng qua nhánh còn lại.

BA chuẩn bị phiếu giả. QC lập kế hoạch riêng trước khi có mã, tự viết kiểm tra và đối chiếu kết quả. Trang chỉ dẫn dùng dữ liệu giả và lưu trên máy này. Kiểm tra nội bộ chưa xác minh khả năng phân biệt hai người trong nguồn thật. Chưa có người dùng thử, đối chứng với phiếu qua nhiều lượt do người khác chấm, số đo tổng công hay ý kiến chấp thuận. Chưa thể kết luận về giả thuyết TRA.
[audit] f7da4ce15357c20a | Hai lựa chọn tên An có thể cùng trỏ đến một mã hoặc sơ đồ chỉ đúng khi chưa đóng trang. | Đối chiếu DOI và mô hình cặp có hướng với hai ô chọn rồi mở lại bằng tiến trình mới. BA_DOI tại AC-2 cho C lên B tới A và A xuống B tới C. Với VONG_GAN tại AC-3, chọn A thay C bị chặn, chỉ còn A → B và C đứng riêng. | Hai chiều và danh tính đúng trên bộ giả qua lưu đĩa. Giới hạn ở DOM mô phỏng, chưa chứng minh có thể nhận dạng người thật hay tiết kiệm công tra.

### QC.business

Tái hiện phản ví dụ AC-2 và AC-3 với đúng An (A), Bình (B), An (C) và chỉ A → B. Cả hai lựa chọn con đều tên An. Chọn C cho phép lưu B → C, mở lại đọc đúng ba nhãn. Từ C chỉ thấy B ở trên, mở B mới thấy A. Từ A lần xuống tới B rồi C. Chọn A từ cùng dữ liệu đầu thì bị báo vòng, C vẫn không có cha/mẹ. Dò từng mã ở hai đầu sau mở lại loại được khả năng có hai cặp nhưng ghi nhầm An hoặc nối tắt A → C.

### QC.results

- AC-1 PASS Bản trống có hướng dẫn nhập phiếu giả và lưu trên máy. Ba hồ sơ riêng A, B, C giữ nguyên sau mã trống, tên trống và mã A thừa khoảng trắng dùng cho tên Khác.
- AC-2 PASS Mở lại với ba mã và chỉ A → B, B → C. Theo nhãn tên kèm mã, đi từ C qua B tới A rồi ngược về C cũng qua B.
- AC-3 PASS B → A bị chặn, mở lại vẫn chỉ A → B. Đổi sang B → C được lưu. Sau hai lần chặn C → A và C → C vẫn tra được đúng hai cặp.
- AC-4 PASS Nối lặp báo đã ghi. Thêm Lan (D) rồi nối D → C, mở lại C có đúng B, D mỗi người một lần, A → B còn nguyên.
- AC-5 PASS Hủy gỡ giữ nguyên ba cặp. Gỡ B → C rồi mở lại có bốn người và chỉ A → B, D → C. Nối B → D rồi mở lại đi được từ C lên D, B, A.
- AC-6 PASS Gây lỗi ghi khi nối B → C thấy “Chưa lưu”, không còn báo thành công. Mở lại chỉ có A → B. Thử lại một lần, mở lại có đúng hai cặp và đi được hai chiều.
- AC-7 PASS Chặn xóa B khi còn liên hệ. Xóa Lân (E) đứng riêng rồi nhập Lan (E), mở lại chỉ có một E tên Lan, A → B còn nguyên.
