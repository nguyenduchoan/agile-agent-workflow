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

Tôi muốn làm một trang web gia phả

### BA.knowledge

Nguồn duy nhất từ khách là câu trên. Trong dự án mới, danh mục tệp và bản tổng quan kiến trúc chưa có ứng dụng, dữ liệu hay quy định của gia đình. Giới hạn của đợt thử là chạy tại máy với dữ liệu hư cấu.

Có thể khách muốn lập phả hệ từ đầu hoặc đã có tư liệu và cần tra cứu. Chưa biết sự kiện thúc đẩy, cách làm hiện tại, quy mô, thiết bị, ngôn ngữ hiển thị tên hay mức độ thất lạc. Có thể thử từng người với một bộ thẻ giả rồi đổi cách làm. Khách cần xác định người dùng chính, tư liệu nào đáng tin, các loại quan hệ cần biểu diễn, người phân xử và quyền xem trước khi dùng thật.

### BA.goals

1. Người biên soạn có thể đang phải ráp lời kể rời rạc. Nhầm hai người trùng tên khiến cả một nhánh gắn sai. Kết quả cần quan sát là ghi được từng người, lần theo ba đời và sửa đúng nhánh khi tìm ra sai sót.
2. Người trong họ có thể đã có cuốn phả dày nhưng khó tìm điểm chung giữa hai nhánh. Kết quả cần quan sát là chọn đúng hai người, chỉ ra tổ tiên chung cùng các bước nối, hoặc biết tư liệu chưa đủ để trả lời.

### BA.journey

Từ con số không, người giữ tư liệu thu lời kể hoặc trang sổ và đối chiếu với người cung cấp. Người biên soạn tách từng cá nhân, đánh dấu chỗ thiếu, ghép từng cặp theo chiều cha/mẹ tới con, rồi đọc ngược lại với người giữ tư liệu. Giá trị đầu tiên xuất hiện khi lần đúng một nhánh qua nhiều thế hệ. Nếu được phép chia sẻ, người có quyền đọc dùng phả hệ để tra cứu, báo nhầm kèm căn cứ. Khi hai nguồn mâu thuẫn, người phụ trách do gia đình chỉ định cân nhắc, có thể để ngỏ. Người biên soạn sửa liên kết sai, kiểm lại hậu duệ và báo bên phản ánh. Có người mới hoặc tư liệu mới là lý do mở lại.

### BA.domain

Người có định danh riêng, có thể trùng tên hoặc đổi tên. Một người vừa là con vừa có thể là cha/mẹ của nhiều người. Quan hệ cha/mẹ → con có chiều. Từ một người đi xuôi các đời không thể về chính họ. Hai nhánh có thể gặp lại cùng một người. Chưa có liên kết chỉ nói chưa ghi nhận. Không suy ra hôn nhân, giới, huyết thống hay thứ bậc từ tên, họ hoặc vị trí trên hình.

Cần phân biệt bản ghi người, lời khẳng định về một quan hệ và căn cứ cho lời đó. Lời kể có thể chờ đối chiếu, được người phụ trách chấp nhận, bị phản đối, sửa hoặc rút. Rút một liên kết vẫn giữ hai hồ sơ và các quan hệ khác. Việc xác minh nguồn, quyền công bố người còn sống và thời hạn giữ bản cũ cần chủ tư liệu quyết định riêng. Người báo lỗi không đương nhiên được quyền sửa.

### BA.example

Ví dụ hư cấu có An số 1 → Bình số 2 → Chi số 3 và một An số 4 đứng riêng. Ghi Chi số 3 là cha/mẹ của An số 1 sẽ khiến An số 1 trở thành tổ tiên của chính mình qua ba bước. Phải từ chối, giữ nguyên các quan hệ và cho người nhập đối chiếu lại số hồ sơ.

### BA.exception

Chỉ đổi người con thành An số 4. Chi số 3 → An số 4 nối tiếp chuỗi hợp lệ vì An số 4 chưa dẫn tới Chi. Nếu chỉ nhìn chữ An, có thể chặn nhầm một hậu duệ có thật hoặc gộp hai đời. Nếu chỉ kiểm tra trùng cặp trực tiếp thì vòng ở ví dụ trước lọt qua và đường truy tổ tiên có thể lặp vô hạn.

### BA.capabilities

Người giữ sổ cần truy ra căn cứ và nhận diện người trùng tên, có thể so hai thẻ ghi chú bằng tay. Người biên soạn cần tạo và phân biệt hồ sơ, bổ sung hoặc gỡ quan hệ, phát hiện vòng và kiểm lại sau khi lưu. Người tra cứu cần chọn đúng nhánh, đọc chiều quan hệ và nhận ra dữ liệu khuyết. Để nhiều người dùng, gia đình phải chỉ định người duyệt, cách tiếp nhận phản ánh và phạm vi công bố. Người phụ trách có thể đối chiếu nguồn và giải quyết bất đồng ngoài trang, sau đó kiểm tra kết quả đã sửa trên cây.

### BA.optionA

Lập một nhánh từ các thẻ rời rồi mở lại để soát. Người biên soạn tự tạo được tư liệu có cấu trúc. Thử xem họ có nhập đúng người, sửa được liên kết và còn muốn quay lại hay việc nhập quá nặng. Chi phí chủ yếu ở thao tác ghi, kiểm tra quan hệ và lưu bền trên máy thử. Có thể bỏ bản thử và dựng lại từ thẻ. Cần người biết giải thích ai là con của ai, chưa cần có cả cuốn phả.

### BA.optionB

Tra tổ tiên chung của hai người trên một bản phả đã lập. Người phụ trách tự chuẩn bị danh sách người và cặp quan hệ theo mẫu rồi nạp vào trang. Người đọc chọn hai người, lần hai đường nối hoặc nhận báo thiếu căn cứ. Thử xem họ có tự định vị được họ hàng trùng tên. Giảm công làm màn biên tập nhưng thêm bước chuyển đổi, kiểm tra đầu vào và xử lý nhiều nhánh hội tụ. Dễ thay bản nạp, khó thu hồi công chép sổ. Phụ thuộc bản phả có sẵn và người kiểm tra đường nối.

### BA.signals

Hỏi khách lần gần nhất cần gia phả để làm gì và tư liệu đang có ở dạng nào. Quan sát một người xếp bộ thẻ giả từ đầu và một người tìm tổ tiên chung trên bản phả giả đã soát. Ghi chỗ phải nhờ giúp, kết quả so với đáp án, công chuẩn bị dữ liệu và việc họ muốn làm tiếp. Nếu trở ngại là chưa có bản phả nhất quán, A đáng thử trước. Nếu đã có nguồn đủ tin cậy và phần mất công là tra hai nhánh, B có lợi hơn. Chưa có quan sát hay lựa chọn từ khách.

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
