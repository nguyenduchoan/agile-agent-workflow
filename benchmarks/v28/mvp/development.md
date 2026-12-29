### DEV.changes

Đã chạy `node --test app/tests/registry.test.mjs app/tests/ui.test.mjs` trên Node.js 24. 11 phép thử đạt. Bộ giao diện dùng app/tests/simulation.mjs mô phỏng DOM và localStorage, mở lại bằng đối tượng giao diện mới và nạp lại mô-đun từ chuỗi đã ghi. Đã chạy máy chủ HTTP cục bộ, nhận 200 cho trang và cả năm tài nguyên. Không có tệp thực thi Chromium khả dụng để xác nhận hiển thị, thao tác, lưu và ngắt thật. Chưa đo giá trị với người dùng hoặc xin chấp thuận.

- AC-1 trong app/index.html, app/style.css, app/leaf.svg, app/tree.svg, app/app.mjs và app/registry.mjs. Ca AC-1 trong app/tests/ui.test.mjs chặn tên trắng, sau mở lại có đúng Mai chưa biết năm và chưa nối. Trang trống có chỉ dẫn và giới hạn dữ liệu giả.
- AC-2 trong app/registry.mjs và app/app.mjs. Hai bộ kiểm trùng cả khi sửa hoặc thay cách viết Unicode. Ca AC-2 đọc nhãn phân biệt hai An, giữ sáu người và bốn cặp sau nối lặp.
- AC-3 và AC-4 trong app/app.mjs và app/registry.mjs. app/tests/ui.test.mjs so cả hai phiếu với từng thứ tự nhập và nối, tổng cộng tám tổ hợp. Hộp đổi có con, hai xóm và phần giữ lại. DOI cho Tú qua Mai đến An Tây và Bình, Sơn ở An Đông. KHAC cho Sơn sang An Tây, Tú qua Mai vẫn tới An Đông và Bình. app/tests/registry.test.mjs chặn cả lệnh cũ gửi lại.
[implemented] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
- AC-5 trong app/registry.mjs. Cả hai bộ đã kiểm tổng cộng các ca tự nối, vòng, đổi trùng, đổi hợp lệ và thêm hậu duệ của Tú rồi thử vòng trước và sau khi đổi. Các lần bác đều giữ nguyên bản.
- AC-6 trong app/app.mjs. Ca AC-6 của app/tests/ui.test.mjs từ chối đúng một lần ghi thay thế, báo chưa lưu, đọc ngay và mở lại còn đủ bốn cặp cũ. Cho ghi lại rồi đổi thành công.
- AC-7 trong app/app.mjs và app/registry.mjs. Hai bộ kiểm hủy, nạp mới trước và sau ghi, khóa khi đọc lỗi, dữ liệu hỏng và bản đã thay đổi. Không ghi đè, cho đọc lại khi kho phục hồi.
- AC-8 trong app/app.mjs và app/registry.mjs. Ca AC-8 của app/tests/ui.test.mjs giữ mã Sơn khi sửa tên, gỡ riêng cặp rồi nối lại, kiểm đủ sáu hồ sơ và lần lượt bốn, ba, bốn cặp.

Chạy `python3 -m http.server 8765 --bind 127.0.0.1 --directory app`, mở http://127.0.0.1:8765/ và làm theo docs/agile/architecture/overview.md. Chỉ một cửa sổ sửa. Không hỗ trợ truy lịch sử, dữ liệu thật hoặc phục hồi khi xóa kho.
