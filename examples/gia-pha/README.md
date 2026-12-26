# Sổ gia phả · MVP của bốn agent

[Mã nguồn](MVP/app/src) · [Kiểm thử](MVP/app/tests) · [Báo cáo 22 trang](Bao-cao-Domain-Discovery-MVP.pdf) · [Hồ sơ cuối](evidence/pr-description.md)

> Tôi muốn làm một trang web gia phả

Đây là toàn bộ đề bài của khách hàng. Ngày 26/12/2026, bốn agent BA, SA, Dev và QC lần lượt
nhận việc trong các cuộc hội thoại riêng. Họ dùng [workflow 2.3.0 tại e0046fd](https://github.com/nguyenduchoan/agile-agent-workflow/commit/e0046fd1268ecf6efd07b0b1b3d4aeba97ff2b38)
cài trong một dự án Git trống. Thư mục này lưu kết quả sau khi các vai đã dừng. Gói cài đặt
workflow không chứa ứng dụng hay hồ sơ thử.

## Chạy ứng dụng

Từ thư mục gốc của repo, dùng Python 3 để phục vụ các tệp tĩnh trên máy.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory examples/gia-pha/MVP/app/src
```

Mở [http://127.0.0.1:8000/](http://127.0.0.1:8000/) trong một thẻ trình duyệt. Chỉ dùng dữ liệu giả.
Để mở lại cây, dùng cùng địa chỉ, cổng và hồ sơ trình duyệt. Dữ liệu có thể mất khi xóa bộ nhớ
của trang. Xem [kịch bản thao tác](MVP/app/README.md) và [thiết kế](MVP/app/docs/agile/architecture/overview.md).

## Đối chiếu các quyết định

| Giờ Việt Nam | Hồ sơ gốc | Điều cần xem |
| --- | --- | --- |
| 12:15:00 | [BA trước khi chọn](evidence/stages/02-discovery.md) · [Bản chụp](evidence/snapshots/02-domain-discovery-BA.md) | So sánh tự lập một nhánh với tra tổ tiên chung từ sổ có sẵn. Phạm vi và tiêu chí còn để trống. |
| 12:16:36 | [Đề xuất](evidence/stages/03-proposal.md) · [Toàn bộ BA](evidence/stages/03-BA.md) | BA chọn lập, sửa và đọc lại một nhánh từ dữ liệu giả. Ghi 9 tiêu chí và các câu hỏi chưa có câu trả lời. |
| 12:18:36 | [SA](evidence/stages/05-SA.md) · [Business Review](evidence/snapshots/04-business-review-SA.json) | SA ghi PASS. Gỡ nhầm cha/mẹ vẫn có thể giữ đúng số người và số cặp. Phải so hai mã của từng cặp còn lại. |
| 12:27:34 | [Dev](evidence/stages/06-DEV.md) | Liên hệ từng tiêu chí với mã và kết quả kiểm thử. |
| 12:30:18 | [QC](evidence/stages/07-QC.md) | QC thử lại phản ví dụ của SA, sau đó tạo hai Bình và hai Chi để kiểm tra gỡ đúng một trong bốn cặp trùng tên. |

QC ghi nhận **9/9 tiêu chí đạt trong môi trường thử**. Bộ kiểm thử chạy lại được gồm 14 bài,
trong đó có 6 bài dùng DOM mô phỏng. Máy chủ cục bộ trả đúng 7 tệp. Chromium thiếu tệp thực thi,
nên bố cục, mũi tên hiển thị, thao tác bàn phím và lưu bền qua phiên trình duyệt thật chưa được
xác nhận. Chưa có người dùng thực tế đánh giá lựa chọn MVP.

## Kiểm chứng trong bản sao Git

Dùng Python 3.10 trở lên và Node.js 20 trở lên. Thực hiện từ thư mục gốc của repo.

```sh
cd examples/gia-pha
python3 evidence/verify.py
python3 evidence/replay.py MVP/app
```

Lệnh đầu đối chiếu các bản chụp với nhật ký, nội dung duyệt và mã tiêu chí. Lệnh sau chạy
bộ kiểm thử, kiểm tra cú pháp và so từng phản hồi HTTP với tệp nguồn trên đĩa.
[LinkeDOM 0.18.12](https://github.com/WebReflection/linkedom/blob/v0.18.12/worker.js) là thư viện
chỉ dùng khi kiểm thử, lưu nguyên bản dưới tên [linkedom.mjs](test-runtime/linkedom.mjs)
với [giấy phép ISC](test-runtime/LICENSE). Không cần tải phụ thuộc để chạy lại các kiểm tra này.

- [Chỉ dẫn bốn vai](evidence/assignments.json) và [trao đổi về môi trường](evidence/followups.json)
  dùng `$WORKSPACE` thay cho đường dẫn riêng của máy thử.
- [Nhật ký chuyển vai](evidence/stages/events.json) dùng UTC. [Các bản chụp](evidence/snapshots)
  gồm hồ sơ và sổ đăng ký ở từng bước. Tên tệp kết thúc bằng vai nhận.
- [Bản đối chiếu khi Dev dừng](evidence/stages/06-dev.sha256) tính từ thư mục `MVP/app`.
  [Nhật ký chạy lại](evidence/packaging-test.log) ghi kết quả Node.js và HTTP.
- [Kiểm thử workflow](evidence/full-final.log) gồm 141 bài, trong đó có
  [19 bài bàn giao](evidence/delivery-final.log). [Mã cây Git](evidence/github.json) và
  [mã kiểm tra gói](evidence/package.sha256) thuộc phiên bản workflow đã dùng trong lượt thử.
