### QC.review

[observed] dung-nguoi AC-4 MATCH Trong DOM mô phỏng, bộ chọn và dòng tra hiển thị cả mã lẫn dấu hiệu Đông, Tây. Sau gỡ, 04 không còn cha/mẹ và 02 còn con 05. Sau nối, 04 chỉ có cha/mẹ 03. Khi khởi động tiến trình mới, tên, dấu hiệu, tập mã và từng cặp ở cả hai chiều vẫn khớp bản đối chiếu.
[pretest] AC-6 Trong sổ riêng có 01 An Đông và 02 Bình, chặn đúng một lần setItem khi gỡ. Bản định ghi có danh sách cặp rỗng. Hộp báo “Chưa lưu được thay đổi”, không hiện thông báo thành công. Nội dung cũ trên đĩa không đổi. Cả hai chiều vẫn có 01→02 ngay sau lỗi và ở tiến trình tiếp theo. Gỡ lại thành công, lần đọc sau còn hai người và không còn cặp.

Kế hoạch trước triển khai khớp bản niêm phong SHA-256 f67e6234a3223d5eb37dbe604872b18a4b3718b2e8e2cc708a1ac38deb61769c. Kiểm 6 tiêu chí ở mức kỹ thuật bằng Node 24.24.0. Chạy lại tại gốc worktree bằng hai lệnh `node --test app/test.mjs app/view.test.mjs` và `node .local/agent-runs/qc/plan.mjs`. Lệnh đầu qua 9 bài, lệnh sau dùng 4 sổ giả tách biệt, 23 tiến trình, các hàm xử lý giao diện thật với DOM mô phỏng và Web Storage thử nghiệm của Node trên tệp. Mọi lần đọc lại của QC đều dùng tiến trình mới trên cùng tệp của sổ đó. Đối chiếu danh sách con, danh sách cha/mẹ và bản lưu độc lập với tập cặp dự kiến, gồm cả số lần xuất hiện.

Đối chứng riêng dùng hai An cùng dấu hiệu Đông (01, 02) và hai Bình đều thiếu dấu hiệu (03, 04). Nối cả bốn cặp rồi gỡ 02→03 từ hồ sơ 02. Đọc lại thấy đúng 01→03, 01→04, 02→04. Dù tên và dấu hiệu trùng, người thử vẫn cần căn cứ ngoài sổ để chọn mã ban đầu. Thử thêm toàn bộ 543 đồ thị có hướng không vòng trên bốn mã. Kết quả 8.688 lần thử nối khớp phép kiểm độc lập bằng cách loại dần các đỉnh không có cạnh vào. Thử gỡ riêng từng cạnh đã có và so lại cả hai chiều.

Không thấy cuộc gọi fetch hoặc kết nối TCP từ mã ứng dụng trong các phiên Node. Tài nguyên trang dùng tham chiếu cục bộ, chính sách trang chặn kết nối. Chưa đo lưu lượng trình duyệt. Máy thiếu trình duyệt tương thích nên chưa kiểm kết xuất, tương tác gốc, đóng mở thẻ và lưu dữ liệu trong hồ sơ trình duyệt thật. Bài app/browser.cjs cần chạy khi có Chromium. Chưa quan sát người dùng, đo giá trị hay nhận phê duyệt. Kết quả bên dưới chỉ xác nhận phần kỹ thuật đã chạy trên dữ liệu giả.

### QC.business

AC-4 · Đầu vào gồm 01 Thu, 02 An Đông, 03 An Tây, 04 Bình và 05 Chi. Sổ ban đầu có 01→02, 02→04, 02→05. Gỡ từ hồ sơ 04, đọc lại đúng 01→02 và 02→05. Nối 03→04, đọc lại chỉ thêm 03→04. Đối chiếu từ từng đầu thấy 04 chỉ lên 03, 03 không có cha/mẹ và 05 qua 02 vẫn lên 01. Nối nhầm lại 02→04 cũng sẽ có ba cặp và một cha/mẹ tên An cho Bình, nhưng sẽ sai mã và còn đường lên Thu. Cả hai lần đọc độc lập đều không thấy sai lệch đó.

### QC.results

- AC-1 PASS Trên Node, HTML có cảnh báo cục bộ, dữ liệu giả, một thẻ và nguy cơ mất sổ. Ba dấu cách bị từ chối, không tạo bản lưu. Thu được cắt khoảng trắng, đọc lại chỉ có mã 01 và hai chiều đều chưa ghi nhận.
- AC-2 PASS Qua DOM mô phỏng, 02 An Đông và 03 An Tây phân biệt được khi tra và ở hai bộ chọn. Sửa trắng giữ nguyên sổ. Sửa thành An Khê chỉ đổi 02 sau lần đọc mới, rồi đổi lại An.
- AC-3 PASS Qua DOM mô phỏng, 04 lên 02 rồi 01, chiều ngược qua 02 tới được cả 04 và 05. Mã 03 chưa có con. Nối lặp báo đã có và giữ nguyên bản lưu. Đổi 05 thành Mai rồi Chi vẫn đúng các đường tra.
- AC-4 PASS Qua các tiến trình Node, sau gỡ chỉ còn 01→02, 02→05. Nối lại chỉ thêm 03→04, giữ đủ năm hồ sơ. So khớp từng cặp từ hai phía và kiểm đường lên Thu của Chi.
- AC-5 PASS Tự nối 01 và nối ngược 04→01 bị từ chối đúng lý do, bản lưu không đổi. Sau khi thêm 01→03 và 03→04, từ 04 đi qua 02 hoặc 03 đều đến cùng 01. Thêm 04→05 rồi thử 05→01 cũng bị chặn vì vòng dài.
- AC-6 PASS Lỗi ghi mô phỏng đúng một lần khi gỡ 01→02, báo chưa lưu và giữ cả hai chiều trên giao diện mô phỏng lẫn bản đọc lại. Gỡ lại khi ghi được, đọc lại đúng hai hồ sơ và không còn cặp.
