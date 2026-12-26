---
id: "mvp"
title: "Trang web gia phả"
owner: "ba"
branch: "feature/mvp"
target: "refs/heads/main"
status: "in_progress"
scope: ["README.md", "docs/agile/architecture/overview.md", "src", "tests"]
depends_on: []
validation: ""
architecture: ""
milestone: "MVP"
role: "BA"
mode: "STANDARD"
---

# Trang web gia phả

## BA · MVP

Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

TODO(agile): Ghi nguyên văn yêu cầu ban đầu của khách.

### BA.knowledge

TODO(agile): Tách dữ kiện có nguồn, suy luận, giả định tạm thời và quyết định cần khách xác nhận.

### BA.goals

TODO(agile): Với từng mục tiêu, nêu người hưởng lợi, vấn đề hiện tại và kết quả quan sát được. Nếu mơ hồ, nêu ít nhất hai.

### BA.journey

TODO(agile): Từ lúc trống đến khi có giá trị và quay lại hoặc hoàn tất, ai tạo, kiểm tra, dùng, sửa và phân xử?

### BA.domain

TODO(agile): Mô tả khái niệm, quan hệ, vòng đời, nguồn dữ liệu, thẩm quyền và quy tắc đặc thù của toàn bộ dịch vụ.

### BA.example

TODO(agile): Minh họa một tình huống cụ thể và quy tắc quyết định kết quả.

### BA.exception

TODO(agile): Đổi một điều kiện. Vì sao trường hợp gần giống phải xử lý khác? Mô hình sai gây hậu quả gì?

### BA.capabilities

TODO(agile): Từ nhu cầu suốt hành trình, nêu năng lực cần có, các phụ thuộc và công việc thủ công.

### BA.optionA

TODO(agile): Mô tả một phương án MVP theo giá trị, rủi ro cần thử, chi phí, khả năng đảo ngược và phụ thuộc.

### BA.optionB

TODO(agile): So sánh một phương án MVP khác theo cùng năm yếu tố. Chưa chọn phương án.

### BA.signals

TODO(agile): Dữ kiện nào sẽ làm thay đổi lựa chọn giữa các phương án? Thu thập bằng cách nào?

## BA · 2 · Đề xuất MVP

### BA.problem

TODO(agile): Khách thực sự yêu cầu gì? Ai đang gặp khó ở bước nào, vì sao và kết quả nào cho thấy đã giải quyết?

### BA.scope

TODO(agile): Vẽ luồng tổng thể. Chọn phần làm được từ đầu đến cuối, ghi phần loại trừ và việc tiếp theo kèm lý do.

### BA.decisions

TODO(agile): Tách dữ kiện có nguồn, giả định, phương án và câu hỏi còn mở kèm tác động, người quyết định và đề xuất.

### BA.flow

TODO(agile): Nêu sự kiện bắt đầu, vai trò, chuyển trạng thái, bàn giao, lỗi và cách người dùng xử lý tiếp.

### BA.rules

TODO(agile): Nêu quy tắc và phản ví dụ. Ai được làm gì trên dữ liệu của ai? Điều gì phải luôn đúng?

### BA.mock

TODO(agile): Phác nhanh thao tác cần làm rõ và trạng thái lỗi, dẫn tới bản phác hoặc giải thích vì sao không cần mock.

### BA.experiment

TODO(agile): Giả thuyết nào dễ sai nhất về giá trị? Demo gì và dấu hiệu nào sẽ làm thay đổi quyết định tiếp theo?

### BA.start

TODO(agile): Dẫn mã AC. Khi chưa có dữ liệu chuẩn bị sẵn, ai tạo và kiểm chứng đầu vào đầu tiên?

### BA.cycle

TODO(agile): Dẫn mã AC. Theo một kết quả có ích đến lúc sửa sai hoặc phục hồi và khi người dùng quay lại.

### BA.boundary

TODO(agile): Tách giá trị sản phẩm, phần thử nghiệm, bước thủ công, phần hoãn và việc cần khách quyết định.

### BA.criteria

- [ ] AC-1 TODO(agile): Luồng đúng với dữ liệu và kết quả cụ thể.
- [ ] AC-2 TODO(agile): Lỗi hoặc tình huống biên và cách xử lý.

## SA · MVP

### SA.review

TODO(agile): Dùng tình huống cụ thể để phản biện giả định quan trọng nhất của BA. Ghi cách xử lý hoặc trả lại BA.

### SA.design

TODO(agile): Đối chiếu hệ thống hiện tại, ranh giới, hợp đồng, nơi quản lý dữ liệu và nhánh lỗi. So sánh cách đơn giản hơn.

### SA.checks

TODO(agile): Chỉ rõ từng mã AC được bảo đảm ở đâu, kiểm tra thế nào, rủi ro và thứ tự triển khai.

### SA.limits

TODO(agile): Chọn thiết kế tối thiểu an toàn. Giới hạn tạm thời nào phải xem lại và khi nào?

### SA.start

TODO(agile): Dẫn AC từ BA.start. Tự thử trên lý thuyết lần dùng đầu và chỉ rõ tiền đề nào dễ bị bỏ sót.

### SA.cycle

TODO(agile): Dẫn AC từ BA.cycle. Đối chiếu kết quả sau khi quay lại, gián đoạn hoặc sửa sai.

### SA.counterexample

TODO(agile): Dẫn mã AC. Nêu kết quả sai vẫn có thể lọt qua kiểm tra yếu và cách quan sát để phát hiện.

### SA.discovery

TODO(agile): Tự đối chiếu đề bài, bản khám phá và mục tiêu đã chọn. Nêu cách thử giả định then chốt và hệ quả nếu sai.

### SA.evolution

TODO(agile): Lựa chọn thiết kế nào có thể cản trở nhu cầu đã hoãn? Nêu chi phí, hướng thay đổi và thời điểm xem lại.

## DEV · MVP

### DEV.changes

TODO(agile): Đối chiếu từng mã AC với tệp đã sửa, kiểm thử và kết quả thực tế. Ghi mọi sai lệch.

## QC · MVP

### QC.review

TODO(agile): Thử một phản ví dụ độc lập, kiểm tra hồi quy và ghi kết quả thực tế cùng rủi ro còn lại.

### QC.business

TODO(agile): Thử lại SA.counterexample. Ghi các mã AC liên quan, đầu vào, kết quả thật và dấu hiệu phân biệt.

### QC.results

- AC-1 TODO(agile): PASS/FAIL + phép thử và kết quả thực tế
- AC-2 TODO(agile): PASS/FAIL + phép thử và kết quả thực tế
