### DEV.changes

Đã triển khai trang tĩnh riêng trong app/public. Kết quả dưới đây là kiểm bằng Node với DOM và kho cục bộ mô phỏng. Lệnh `node --test app/test.mjs app/view.test.mjs` qua 9 bài. Máy chủ Python ở địa chỉ loopback trả 200 cho 7 tệp tĩnh, gồm các mô-đun đúng kiểu JavaScript. Lệnh mở và tái kiểm ghi trong docs/agile/architecture/overview.md.

- AC-1 · app/public/index.html, style.css, main.mjs, family.mjs và storage.mjs. app/view.test.mjs thấy giới hạn thử, từ chối tên trắng, nạp lại một Thu mã 01, cả hai chiều chưa ghi nhận.
- AC-2 · app/public/main.mjs và family.mjs. app/view.test.mjs phân biệt mã 02 Đông và 03 Tây ở cả hai bộ chọn, tìm không dấu, từ chối sửa trắng và nạp lại đúng mã An Khê trước khi đổi lại An.
- AC-3 · app/public/main.mjs và family.mjs. app/view.test.mjs lần 04 qua 02 tới 01, kiểm hai con 04 và 05, chặn lặp, đổi Chi thành Mai rồi đổi lại mà không mất cặp.
- AC-4 · app/public/family.mjs, storage.mjs và main.mjs. app/test.mjs và app/view.test.mjs sau gỡ và nạp lại còn đúng 01→02, 02→05. Nối lại chỉ thêm 03→04. So cả hai chiều của năm mã.
- AC-5 · app/public/family.mjs. app/view.test.mjs từ chối 01→01 và 04→01, chấp nhận hai lối từ 04 lên 01. app/test.mjs còn thử vòng dài 01→02→04→05→01, mã lạ, gỡ ngược và bản lưu hỏng.
- AC-6 · app/public/storage.mjs và main.mjs. app/view.test.mjs chặn đúng lần ghi lúc gỡ, báo chưa lưu, kiểm cả hai chiều trước và sau nạp rồi gỡ lại thành công. app/test.mjs còn chặn ghi khi nối mới sau gỡ, sửa tên và thêm người. Sổ giữ mốc sau gỡ.

Đã kiểm cú pháp app/browser.cjs. Môi trường thiếu tệp thực thi Chromium tương thích Playwright, nên chưa chạy được luồng trình duyệt thật. Việc giữ dữ liệu qua đóng thẻ thật, bố cục và khả năng tự dùng còn cần kiểm. Chỉ kết luận cho hành vi đã mô phỏng. Chưa có xác nhận giá trị hay phê duyệt từ khách.
