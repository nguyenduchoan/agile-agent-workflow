---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "sa"
branch: "feature/mvp"
target: "refs/heads/main"
status: "in_progress"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: ""
architecture: ""
milestone: "MVP"
role: "SA"
mode: "STANDARD"
---

# Tôi muốn làm một trang web gia phả

## BA · MVP

Đọc references/review-27.md + references/decisions-26.md. Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

Tôi muốn làm một trang web gia phả

### BA.knowledge

Dữ kiện duy nhất từ khách là câu trên. Không có quyết định nghiệp vụ trong kho hiện tại. Giới hạn của lần thử nội bộ là MVP cục bộ, chỉ dữ liệu hư cấu, không công bố. Cụm “gia phả” gợi đến quan hệ giữa các đời. Chưa biết ai dùng, dịp nào, có nguồn nào, đã ghi theo nhánh nào, quy mô, tần suất, quyền sửa hay nhu cầu chia sẻ. Tạm giả định một người có thể đọc và đối chiếu các ghi chép. Khách và những người liên quan mới có thể quyết định mục đích, cách ghi quan hệ và phạm vi tiết lộ thực tế.

### BA.goals

Các trở ngại sau là giả thuyết.

- Khi họp họ, người đọc khó phân biệt người trùng tên. Thành công nếu tự chỉ được đường nối tới đúng ông bà ngay cả sau một lần đính chính.
- Người giữ tư liệu muốn chống thất lạc. Điều họ cần có thể là người kế nhiệm mở được bản gốc lẫn xuất xứ khi máy cũ hỏng. Tra cứu nhanh trên một máy vẫn có thể thất bại ở mục tiêu này.
- Người tổ chức chỉ cần in một bản đúng cho một dịp. Họ có thể không muốn nhập lại dữ liệu dù cây tương tác hoàn hảo.

### BA.journey

Từ trang trắng, người giữ phả thu lời kể hoặc bản ghi được phép sử dụng, ghi riêng nguồn, phân biệt từng người rồi nối những quan hệ đủ căn cứ. Người cung cấp rà lại tên và cả hai đầu mỗi liên kết. Người thân chọn đúng người rồi lần ngược từng đời, chỉ ra nhánh liên quan. Lúc này mới biết việc chép có ích. Khi phát hiện sai, báo người giữ phả kèm nguồn. Nếu bất đồng, tách quan hệ chưa chắc khỏi phần đang dùng, giữ các lời kể riêng và nhờ người có thẩm quyền trong gia đình xử lý. Quay lại kiểm cả nhánh cũ và mới. Nếu chỉ dùng một lần thì kết thúc sau khi kiểm bản giao. Nếu dùng lâu dài, phải xác định người nhận bàn giao và thử đọc lại từ bản lưu độc lập trước khi bỏ bản cũ.

### BA.domain

Người và lời khẳng định về quan hệ là hai đối tượng khác nhau. Một người có thể vừa là con vừa là cha hoặc mẹ, có nhiều con và được gặp lại qua nhiều đường. Cùng tên, năm hay cùng cha mẹ đều chưa đủ chứng minh là một người. Mã nội bộ giữ tham chiếu khi đổi tên. Dấu hiệu mà người đọc đã biết từ nguồn mới giúp chọn đúng người. Năm sinh có thể thiếu. Cạnh từ phụ huynh tới con có chiều, không tự trỏ, không vòng tổ tiên. Hai phụ huynh cùng có con chưa chứng minh họ kết hôn. Quan hệ sinh thành, nuôi dưỡng, hôn phối và lời kể bị tranh chấp có thể cần ghi riêng.

Nguồn tin đi từ chưa kiểm đến được dùng, bị sửa hoặc bị rút. Rút một lời khẳng định không đồng nghĩa xóa người. Người cung cấp có thể phản đối tiết lộ dù liên hệ đúng. Người ghi không tự có quyền phán quyết, công khai hoặc bỏ bản nguồn.

### BA.example

[scenario] DOI Hai người cùng tên An, chưa biết năm sinh. An xóm Đồi là con của Mai, An xóm Bến là con của Cúc. Lá đang được ghi là con của An xóm Đồi và Sơn. Phiếu đính chính giả thay đúng An xóm Đồi bằng An xóm Bến cho Lá. Lần lại từ Lá phải gặp Cúc qua An xóm Bến, không còn gặp Mai, vẫn gặp Sơn. Cả hai An vẫn thuộc đúng nhánh gốc.

### BA.exception

[variant] THEM Giữ nguyên phiếu và mọi dữ kiện khác nhưng Lá đã có thêm người con của chính mình là Cúc. Thay như trên tạo vòng Lá → Cúc → An xóm Bến → Lá nên từ chối cả lần thay. Mất An xóm Đồi do gỡ trước khi kiểm cũng sai. Ngược lại, từ chối ca DOI chỉ vì hai tên giống nhau sẽ duy trì nhầm nhánh.

### BA.capabilities

[coverage] Điểm mới sau lần đọc đầu là phải nhận ra người từ nguồn ngay lúc nhập, chọn, đính chính và đọc lại. Người giữ phả ghi dấu hiệu phân biệt, tra hai chiều, sửa thông tin, bổ sung, thay hoặc rút một liên kết. Thiếu căn cứ thì để trống và nhờ người kể đối chiếu. Muốn chuyển người giữ sổ phải kiểm đủ nguồn, quyền và khả năng phục hồi.
[interruption] Phân biệt chọn thử với đã ghi. Sau gián đoạn mở lại bản đã lưu, kiểm đúng người và nhánh trước khi thử lại. Mất máy hoặc mất quyền đọc thì chỉ nguồn độc lập mới giúp dựng lại.
[inverse] Hai An cần tồn tại riêng dù giống tên và cùng khuyết năm sinh. Đổi cách viết tên một An vẫn phải giữ đúng các liên kết cũ. Tự gộp làm sai họ hàng, tạo mới khi đính chính làm đứt nhánh.
[loss] Đơn giản hóa về một nhánh làm mất phía còn lại. Cạnh chung làm mất loại quan hệ và độ chắc chắn. Dùng nguồn riêng để đối chiếu, không suy diễn từ chỗ trống. Khi đã bỏ nguồn, không thể suy ra lại lời kể cũ. Rút trên máy không thu hồi được bản đã bị sao chép.

### BA.optionA

Sổ quan hệ trên web để người giữ phả tự nhập, sửa và cho người thân lần theo các đời. Thử xem người khác có nhận đúng người sau đính chính. Tốn công chép, đối chiếu và cập nhật, phụ thuộc dấu hiệu nhận biết có sẵn. Có thể bỏ thử nghiệm nếu giữ nguyên bản gốc. Nhập nhầm mà không phát hiện sẽ nhân sai qua nhiều đời.

### BA.optionB

Web chỉ mục trỏ về từng trang tư liệu đã đánh số, giữ nguyên lời kể để người kế nhiệm kiểm nguồn. Thử tìm cùng đường họ hàng và bàn giao khi thiếu người chép. Ít công chuẩn hóa nhưng tốn công số hóa, kiểm quyền và cập nhật tham chiếu khi đổi bản. Có thể bỏ chỉ mục, giữ nguồn. Nếu chỉ dùng một lần, so thêm với tra nguyên sổ hoặc sơ đồ giấy không thay đổi gì.

### BA.signals

[cost] Chưa rõ gia đình đang tra thế nào. Ghi nhật ký số lần cần tìm và sửa theo kỳ. Đo riêng công người chuẩn bị, người nhập, người đọc và người rà soát trên cùng việc tra và đính chính bằng sổ gốc, sơ đồ giấy, chỉ mục và sổ quan hệ.
[value] K*(F*d-M)>=C với K số kỳ sử dụng, F lượt tra mỗi kỳ, d phút công ròng tiết kiệm mỗi lượt đúng so với cách rẻ nhất cùng kết quả, M phút công duy trì tăng thêm mỗi kỳ gồm rà soát, sửa và đối chiếu lại, C phút chuẩn bị ban đầu tăng thêm gồm nhập, kiểm, học dùng. Không tính trùng công. Chưa có số đo. Nếu F*d-M không dương thì không bù được công đầu tư dương. Dù hòa vốn cũng không chấp nhận sai nhánh hoặc tiết lộ trái ý.
[switch] Cho người đọc tra lại sau khi đảo thứ tự và đổi nguồn, chấm bằng đáp án độc lập. Nếu chỉ mục cũng đúng với ít công hơn thì giảm việc nhập. Nếu mục đích là bảo tồn, ưu tiên thử phục hồi nguồn. Dừng với từng nhóm khi người đọc nhầm, người nhập không kham nổi công duy trì hoặc người có thông tin phản đối việc dùng dữ liệu của họ.

## BA · 2 · Đề xuất MVP

### BA.problem

Anh chị muốn làm một trang web gia phả. Tôi tạm hiểu người nhà cần lần đúng nhánh khi sổ có nhiều người trùng tên. Nếu chép nhầm một người, cả nhánh ông bà có thể sai. Tôi đề nghị thử với hai người tên An. Sau khi người giữ phả sửa một liên kết, người khác mở lại phải tự chỉ ra được Lá là cháu ai và qua người nào.

### BA.scope

Thử một sổ nhỏ do một người quản lý tại một trình duyệt. Ghi người từ phiếu giả, nối phụ huynh với con, chọn một người để xem các đời, sửa nhầm rồi mở lại và tra tiếp. Chọn vì quan hệ qua các đời là giá trị đặc thù có thể kiểm ngay từ trang trắng dù chưa có kho tư liệu. Một chỉ mục giấy rẻ hơn khi ít thay đổi nhưng sau mỗi lần sửa phải dò lại các đường liên quan.

[priority] Quan trọng nhất là không dẫn người đọc sang sai tổ tiên. Phải phân biệt được người trước khi nối, lưu được trước khi tra lại. Thử rẻ nhất bằng hai bộ phiếu và sơ đồ giấy trước khi đầu tư thêm. Nếu nhu cầu chính là lưu nguồn, công nhập quan hệ sẽ bị phí và phải đổi sang quản lý bản tư liệu, phiên bản và bàn giao.

Sau thử nghiệm, nếu tra cứu thực sự được dùng nhưng chép lại quá tốn công, khảo sát định dạng sổ hiện có và thử đối chiếu nhập hàng loạt. Nếu cần giữ lâu dài, ưu tiên phục hồi và chuyển giao trước mở rộng sử dụng. Chưa làm cả hai trong vòng này.

### BA.decisions

Ngoài đề bài, các lựa chọn dưới đây đều là giả định để thử. Hai câu cần kiểm chứng khi có khách là gia đình thường muốn tra đường họ hàng hay giữ nguyên chứng tích, và dấu hiệu nào trong sổ giúp phân biệt người trùng tên? Chưa có quyết định dùng dữ liệu thật.

[risk] Tra VALUE | Độc giả cần tự lần đúng nhánh nhiều lần sau đính chính | Gia phả gợi quan hệ nhiều đời nhưng chưa rõ tần suất | Sai mục tiêu thì bỏ công dựng cây và cơ chế cập nhật, phải chuyển sang tra bản nguồn | Thử đầu tiên bằng phiếu và sổ tay, xem độc giả cần đường nối hay bản gốc | Giữ cách cũ nếu đủ dùng hoặc thử chỉ mục khi cần nguồn | Khách quyết định mục tiêu sau khi hỏi người đọc và người giữ phả
[risk] Nhan DESIGN | Tên kèm dấu hiệu từ sổ đủ phân biệt trong nhóm nhỏ | Tên và năm sinh có thể cùng thiếu thông tin phân biệt | Nhận sai làm lệch cả nhánh, muốn đổi phải rà lại từng hồ sơ và hai đầu từng liên kết | Trộn thẻ của hai An khi ẩn mã, nhờ người khác chọn theo nguồn | Dừng nhập ca mơ hồ, bổ sung đối chiếu nguồn trước khi mở rộng | Người giữ phả xác nhận dấu hiệu với người cung cấp

### BA.flow

Người ghi và người đọc sử dụng lần lượt, cùng máy. Đây là vai trò trong buổi thử, không có cơ chế phân quyền. Người ghi đối chiếu phiếu, lưu từng hồ sơ, chọn con và phụ huynh, kiểm chiều và lưu. Người đọc tìm theo tên, đối chiếu dấu hiệu rồi xem nhánh. Nếu báo sai, người ghi kiểm lại phiếu trước khi sửa. Không tin cậy thì rút quan hệ khỏi sơ đồ, chờ chứng cứ rồi thêm lại.

| Trước thao tác | Việc của người ghi | Kết quả sau khi lưu | Nếu không thành công |
|---|---|---|---|
| Lá đã có hai phụ huynh | Chọn đúng liên kết cũ, xem người thay thế và xác nhận | Chỉ một liên kết đổi, hai hướng tra đều cập nhật | Hủy hoặc ngắt trước xác nhận thì bản cũ vẫn còn |
| Thay gây vòng | Xem cảnh báo và kiểm lại phiếu | Giữ trọn nhánh cũ | Chọn lại người hợp lệ |
| Chưa rõ lần ghi vừa rồi có thành công | Mở lại và tra cả hai phía | Dùng bản đã lưu để quyết định có cần làm lại | Nếu không đọc được thì dừng, không ghi đè bằng cây trắng |

### BA.rules

[rule] DoiNhanh ASSUMED AC-3 Một lần xác nhận thay phụ huynh phải đổi đúng một liên kết của đúng người con và cập nhật mọi đường tra liên quan đồng thời, kể cả khi hai phụ huynh cùng tên. Không sửa hồ sơ người cũ thành người mới.
[contract] DoiNhanh AC-3 DOI {"before":{"phuHuynhAn":"Đồi","quaAn":"Mai","DoiCoLa":true,"BenCoLa":false,"SonCoLa":true,"DoiConMai":true,"BenConCuc":true,"soNguoi":6},"after":{"phuHuynhAn":"Bến","quaAn":"Cúc","DoiCoLa":false,"BenCoLa":true,"SonCoLa":true,"DoiConMai":true,"BenConCuc":true,"soNguoi":6},"keep":["SonCoLa","DoiConMai","BenConCuc","soNguoi"],"forbid":{"phuHuynhAn":"Đồi","quaAn":"Mai","DoiCoLa":true,"BenCoLa":false,"SonCoLa":false}}
Đồi và Bến viết tắt cho dấu hiệu xóm của An. “quaAn” là người ở đời trên An theo đường từ Lá. “CoLa” nghĩa là có con trực tiếp là Lá. Đọc từng đường trên sơ đồ, loại cả trường hợp xuất hiện đồng thời hai nhánh An.

- Mỗi hồ sơ có tên không trống và dấu hiệu tùy chọn. So cặp tên và dấu hiệu sau khi bỏ khoảng trắng đầu cuối và không phân biệt chữ hoa thường. Nếu trùng cặp với người khác khi thêm hoặc sửa thì yêu cầu phân biệt hoặc dùng người đã có. Không tự gộp. Mã ổn định giúp giữ liên kết khi sửa. Không yêu cầu năm sinh.
- Từ không đến hai phụ huynh trực tiếp khác nhau theo quy ước của phép thử. Khoảng trống chỉ là chưa ghi. Không tự nối, tạo vòng dài bất kỳ, lặp liên kết hoặc thêm người thứ ba. Đánh giá trên kết quả dự kiến khi thay. Có thể có nhiều con. Gỡ một cạnh giữ nguyên các hồ sơ. Ghi lỗi không được báo thành công hoặc mất bản đã lưu.

### BA.mock

Phác chữ cho AC-3 và AC-4 để thấy nguy cơ chọn nhầm hai An. Khi xem Lá, dòng “Đã ghi · An (xóm Đồi) và Sơn” vẫn đứng riêng với dòng “Dự kiến thay An (xóm Đồi) bằng An (xóm Bến) cho Lá”. Có thể xác nhận hoặc hủy. Nếu tạo vòng, báo rõ “Không thể thay vì Lá sẽ là tổ tiên của chính mình”, giữ nguyên dòng đã ghi và cho chọn lại. Chỉ đổi dòng đã ghi sau khi lưu thành công.

### BA.experiment

Giả thuyết dễ sai nhất là gia đình cần tra lại thường xuyên đến mức đáng công chép. Một người chuẩn bị hai bộ phiếu giả tương đương có tên trùng và một lần đính chính. Người giữ sổ nhập và sửa, người đọc khác tự tra sau khi mở lại, người chấm riêng so đường đi từng đời với phiếu gốc. Đổi thứ tự giữa sổ giấy và web, đổi bộ phiếu cho lượt sau để tránh nhớ đáp án. Ghi lỗi từng nhánh, thời gian cả chuẩn bị, sửa và tra nhiều lượt, nhu cầu quay lại cùng cách người đọc chọn người. Sai một nhánh thì dừng, kiểm khâu nhận diện. Nếu cùng đúng mà không hòa vốn trong thời gian dự kiến, giữ cách rẻ hơn. Chưa thử với người dùng, chưa xác nhận giá trị.

### BA.start

AC-1 và AC-2 bắt đầu từ sổ trống, không cần mẫu cài sẵn. Người thử tự viết phiếu hư cấu, đối chiếu tên, xóm và chiều quan hệ khi nhập. Chưa rõ tên thì chờ, chưa rõ quan hệ thì giữ hồ sơ riêng. Không điền năm sinh ước đoán để vượt kiểm tra.

### BA.cycle

Từ sáu người đã nhập, người đọc tra nhánh Lá và báo nghi sai. Người ghi kiểm phiếu, thử hủy trước khi lưu, sau đó thay An đúng một lần. Khi quay lại, người đọc kiểm cả hai An, Sơn và đường ngược lên Cúc (AC-2, AC-3). Nếu phiếu tạo vòng thì giữ liên kết cũ và chọn lại (AC-4). Phiếu bị rút thì gỡ quan hệ, có thể phục hồi từ nguồn (AC-5). Khi sửa thông tin người hay gặp lỗi lưu, kiểm bản đã ghi trước khi thử tiếp (AC-6, AC-7). Khi mỗi An đã có con khác từ trước, tra riêng từng người con sau khi sửa Lá để phát hiện việc chuyển nhầm cả nhóm hoặc làm mất con của nhánh nhận (AC-8).

### BA.boundary

[promise] DoiNhanh AC-3 Trong sổ giả cục bộ, sau khi thay và mở lại, Lá chỉ tới Cúc qua An xóm Bến, vẫn có Sơn, mất đường qua An xóm Đồi và hai hồ sơ An vẫn riêng biệt.
[limit] Một thẻ trình duyệt, một người thao tác tại một thời điểm, cùng địa chỉ và hồ sơ trình duyệt còn dữ liệu. Người thử tự giữ phiếu, xác minh, phân xử và bàn giao máy. Không tự chứng thực quan hệ, phân loại sinh hay nuôi, quản lý vợ chồng, xóa hay gộp hồ sơ, lưu lịch sử, sao lưu, chuyển máy, quản lý quyền hoặc phát hành. Mất lưu trữ chỉ dựng lại thủ công từ nguồn. Không nhập dữ liệu thật.
[revisit] Trước khi dùng ngoài thử nghiệm, khách và người liên quan phải quyết định loại quan hệ, đồng thuận, ai được xem, sửa, yêu cầu rút, phân xử và nhận bàn giao. Chưa có căn cứ cho phép chia sẻ, chưa kiểm phục hồi thì không triển khai. Nếu cần chuyển máy, nhiều người sửa hoặc nhiều loại phụ huynh thì xem lại thiết kế ngay.

### BA.criteria

- [ ] AC-1 Từ trình duyệt trống thấy hướng dẫn khai người đầu tiên, giới hạn dữ liệu giả và lưu cục bộ. Tên trắng bị từ chối. Nhập An (xóm Đồi) không năm sinh, thử thêm cùng cặp khác hoa thường và khoảng trắng hai đầu bị chặn, đổi dấu hiệu thành xóm Bến thì thêm được. Tìm An thấy đúng hai người phân biệt được khi chọn, sửa và xem.
- [ ] AC-2 Thêm Mai, Cúc, Lá, Sơn. Ghi Mai → An xóm Đồi, Cúc → An xóm Bến, An xóm Đồi → Lá và Sơn → Lá, mũi tên từ phụ huynh tới con. Từ Lá thấy sơ đồ ba đời qua Đồi tới Mai và cả Sơn. Chọn từng An thấy đúng cha mẹ và con. Thử thay Đồi bằng Bến rồi hủy hoặc tải lại trước xác nhận vẫn cho đúng bản cũ.
- [ ] AC-3 DOI Từ AC-2 xác nhận thay An xóm Đồi bằng An xóm Bến cho Lá, kiểm ngay và sau đóng mở lại. Lá chỉ có An xóm Bến và Sơn, đi qua An chỉ tới Cúc. Bến có Lá, Đồi không có Lá, Sơn có Lá, Đồi vẫn là con Mai, Bến vẫn là con Cúc, đủ sáu người. Làm lại với thứ tự tạo hai An đảo ngược vẫn ra đúng nhánh.
- [ ] AC-4 THEM Từ AC-2 thêm Lá → Cúc rồi thử cùng phép thay như AC-3. Báo vòng, sau mở lại còn nguyên năm cạnh. Chọn thay Đồi bằng Mai thì thành công, Lá có Mai và Sơn, vẫn là phụ huynh của Cúc.
- [ ] AC-5 Từ AC-2 thử nối Lá với chính mình, ghi lại Sơn → Lá và thêm Cúc làm phụ huynh thứ ba cho Lá. Từng lần phải ngăn và giải thích, giữ nguyên cây. Gỡ riêng Sơn → Lá, mở lại thấy cả hai người, mất đúng cạnh đó cả hai chiều. Thêm lại được đúng một lần.
- [ ] AC-6 Từ AC-3 thêm con tên Mơ cho An xóm Bến. Sửa Bến thành trùng cặp với An xóm Đồi bị chặn. Đổi tên An xóm Bến thành Bình, mở lại thấy Bình xóm Bến vẫn là con Cúc và có hai con Lá, Mơ, chỉ còn một An xóm Đồi thuộc Mai.
- [ ] AC-7 Từ AC-2 gây lỗi ghi khi thay Đồi bằng Bến, báo chưa lưu và giữ bản cũ khi mở lại. Thử lỗi đọc khi mở, không cho ghi đè bằng sổ trống. Khôi phục khả năng đọc ghi, mở lại vẫn đúng AC-2 và thử thay thành công như AC-3.
- [ ] AC-8 Từ AC-2, trước khi sửa Lá, thêm An xóm Đồi → Mơ và An xóm Bến → Tre. Xác nhận thay Đồi bằng Bến riêng cho Lá. Kiểm ngay và sau đóng mở lại, đủ tám người. Đồi chỉ có con Mơ, Bến có đúng hai con Tre và Lá, Sơn chỉ có con Lá. Tra ngược từ Mơ chỉ gặp Đồi rồi Mai, từ Tre chỉ gặp Bến rồi Cúc, từ Lá gặp Sơn và Bến rồi Cúc qua Bến. Lặp lại khi tạo liên kết của Mơ trước liên kết của Lá vẫn chỉ chuyển Lá.

## SA · MVP

### SA.review

Nếu An xóm Đồi còn có con Mơ, sửa nhầm toàn bộ con sang Bến vẫn cho đường đúng từ Lá tới Cúc. Mơ sẽ bị đổi cả nhánh ông bà mà người soát phiếu của Lá không biết. Lần xem đầu, Đồi chỉ có một con khi thay. BA đã bổ sung AC-8. Thử lại với Mơ và Tre có sẵn cho thấy tiêu chí này còn bắt được lỗi ghi đè làm mất con của Bến. Vì vậy giữ phép thay theo đủ hai đầu của cạnh cũ, xác nhận kèm tên và dấu hiệu, đối chiếu cả hai nhánh khi mở lại.

### SA.design

Dự án mới, chưa có mã ứng dụng, kho quyết định rỗng. Đề xuất phục vụ trang tĩnh trong app/ qua HTTP trên máy thử với địa chỉ và cổng cố định. Không cần dịch vụ dữ liệu. Trang gọi hàm xử lý lệnh, nhận bản dự kiến hoặc lỗi, lưu bản hợp lệ rồi dựng lại sơ đồ từ bản đã lưu. Hai danh sách họ hàng lưu riêng dễ lệch nhau sau khi ghi dở.

- Một bản có phiên bản định dạng, danh sách người (mã bất biến, tên, dấu hiệu tùy chọn) và các cặp mã (phụ huynh, con). So cặp tên và dấu hiệu theo từng trường sau chuẩn hóa Unicode NFC, bỏ khoảng trắng hai đầu và chuyển chữ thường tiếng Việt. Chặn tên rỗng và cặp trùng với mã khác. Hiển thị hai trường tách bạch dưới dạng văn bản, ghi rõ dấu hiệu còn thiếu. Giữ dấu tiếng Việt. Mã làm giá trị chọn, không dùng vị trí dòng, tên hay chuỗi ghép làm khóa.
- Lệnh thay mang đủ mã con, mã cũ và mã mới. Buộc cạnh cũ tồn tại và người thay khác người cũ. Trên bản sao bỏ riêng cặp cũ, kiểm tra đầu mút, tự nối, lặp, giới hạn hai người và đường đi từ con tới phụ huynh mới qua mọi thế hệ trước khi thêm cạnh mới. Gỡ riêng cũng cần đủ hai mã. Từ chối lệnh cũ nếu đã áp dụng. Không sửa tên hay ghi trạng thái gỡ tạm.
- Khi chọn thay, giữ dòng đã ghi. Trong phần dự kiến ghi rõ tên và dấu hiệu của người con, người bị thay và người thay thế, cho hủy. Xóa dự kiến khi đổi hồ sơ hoặc sửa dữ liệu. Sau xác nhận ghi trọn sổ vào một khóa localStorage bằng một lần setItem. Chỉ khi thành công mới đổi bản trong bộ nhớ và vẽ lại. Nếu ghi lỗi, giữ bản cũ, báo chưa lưu. Nếu đọc lỗi, sai cấu trúc, phiên bản lạ hoặc sai ràng buộc, khóa ghi và yêu cầu mở lại. Chỉ khi đọc được và khóa vắng mới khởi đầu trống.
- Từ người được chọn, nhóm ông bà theo từng phụ huynh, chỉ rõ chiều từng liên kết và hiển thị các con. Cho chọn người ở mỗi đầu để đi tiếp. Cùng một người xuất hiện trên hai đường phải dẫn về cùng hồ sơ. Phân biệt “chưa ghi” với “không có”.

### SA.checks

Thực hiện theo thứ tự phụ thuộc. Dữ liệu dưới đây là dữ liệu thử. Ngoài mô hình phản ví dụ, chưa có mã hoặc kết quả giao diện.

1. AC-1 kiểm hàm nhận diện và biểu mẫu từ trống. Từ chối tên trắng, cặp trùng sau đổi kiểu chữ và thêm khoảng trắng. Tìm và sửa riêng từng An không năm sinh.
2. AC-5 kiểm hàm xử lý cạnh, lý do từ chối từng thao tác và tập cạnh không đổi. Gỡ Sơn rồi mở lại, đối chiếu cả Lá lẫn Sơn trước và sau nối lại.
3. AC-3 kiểm thay theo đúng hai đầu trên bản sao, so toàn bộ cạnh và mã người trước và sau, lặp khi đảo thứ tự nhập hai An. AC-8 kiểm khi cả hai An có con khác từ trước. Đảo thứ tự tạo cạnh của Mơ và Lá, so đủ tám hồ sơ và sáu cạnh ngay sau thay rồi sau mở lại. Kiểm thêm lệnh lặp không ghi lần nữa và thay ngược phục hồi đúng các cạnh. AC-4 kiểm cặp đối chứng có đường Lá → Cúc → Bến. Từ chối và giữ đủ năm cạnh, cho thay bằng Mai.
4. AC-7 làm kho lưu phát sinh lỗi khi ghi và khi đọc riêng biệt. Kiểm bản trong bộ nhớ, cảnh báo, dữ liệu còn nguyên sau mở lại và lần ghi hợp lệ sau phục hồi.
5. AC-2 kiểm từ màn hình trống đến sơ đồ ba đời, chọn từng An, hủy và tải lại khi còn dự kiến. Lặp AC-3, AC-4 và AC-8 trên giao diện ngay lúc xác nhận và sau mở lại. Thử đổi lựa chọn khi còn bản dự kiến để phát hiện dòng xác nhận sai đối tượng. AC-6 kiểm sửa trùng thất bại, đổi tên thành Bình rồi tra cả Cúc, Lá, Mơ và An còn lại.

### SA.limits

Một người thử trên một thẻ, sổ nhỏ, cùng nguồn trang và hồ sơ trình duyệt. Hai thẻ cùng đọc rồi ghi có thể làm mất bản sửa. Không có xác thực, sao lưu, lịch sử hay bằng chứng quan hệ. Giữ phiếu giả riêng để dựng lại nếu mất bản trên máy. Thử nghiệm chỉ kiểm thao tác, không xác nhận giá trị hoặc quyền dùng dữ liệu thật.

### SA.start

AC-1 và AC-2 cần người thử có phiếu hư cấu ghi rõ xóm của hai An và chiều của từng quan hệ. Người ghi tự tạo phiếu rồi khai từ trang trống. Thiếu tên thì chờ, thiếu căn cứ cho cạnh thì lập hồ sơ rời. Hai dấu hiệu khác nhau về chữ chưa chứng minh có hai người. Nếu cả hai từng ở xóm Đồi, dừng chọn và đối chiếu lại phiếu trước khi nối. Không để người đọc đoán theo thứ tự.

### SA.cycle

AC-2 và AC-3 bắt đầu với Lá có Đồi và Sơn. Hủy hay ngắt trước khi xác nhận vẫn thấy Mai qua Đồi. Sau khi xác nhận thành công, mở lại cùng địa chỉ, tra Lá thấy Bến nối tới Cúc và thấy Sơn. Chọn ngược từ Đồi không còn Lá. AC-4 thêm Lá → Cúc trước phép thay thì Bến là hậu duệ của Lá, phải giữ nguyên cả Đồi và Sơn. Chọn Mai thay Đồi hợp lệ. AC-7 nếu mất thông báo sau thao tác, đọc lại hai đầu trước khi làm tiếp. Trong AC-8 người ghi đối chiếu từng phiếu, người đọc thử tra độc lập cả Mơ qua Đồi tới Mai lẫn Tre qua Bến tới Cúc. Người ngoài phiếu vẫn giữ nguyên nhánh cũ.

### SA.counterexample

AC-3, AC-4 và AC-6. Tôi thử hai hàm trên tập cạnh giả, một hàm chỉ thay cặp (Đồi, Lá), một hàm thay mọi cặp có phụ huynh Đồi. Cả hai cùng cho bốn cạnh Bến → Lá, Sơn → Lá, Mai → Đồi, Cúc → Bến ở DOI. Cả hai giữ nguyên năm cạnh khi gặp vòng ở THEM và đều thay được bằng Mai. Đảo thứ tự tạo An không làm lộ lỗi. AC-6 chỉ thêm Mơ sau khi thay.

AC-8 đặt Mơ ở Đồi và Tre ở Bến trước khi thay. Với 720 thứ tự của sáu cạnh trong mô hình độc lập, thay đúng cặp giữ đủ sáu cạnh mong muốn trong cả 720 lần. Chuyển cả nhóm làm Mơ sang Bến, ghi đè nhóm nhận làm Tre mất Bến, mỗi lỗi sai cả 720 lần. Chọn con đầu tiên của Đồi thay cho người chỉ định sai 360 lần. Đây là kiểm tra mô hình, chưa chạy ứng dụng. Trên giao diện phải tra từ hai An và từng người con ngay sau ghi và sau mở lại. Đồi chỉ có Mơ, Bến có đúng Tre và Lá, Sơn chỉ có Lá. Đảo thứ tự nhập liên kết Mơ và Lá phơi bày lỗi chọn theo vị trí.

### SA.discovery

Đề bài chỉ nêu website gia phả. Bản khám phá cho thấy một lần tìm đúng không chứng minh cần công cụ cập nhật. Thử yêu cầu người đọc tra đường họ hàng từ phiếu đã sửa rồi tự tìm bằng chứng họ tin cậy. Nếu họ phải trở về bản nguồn mỗi lần, sơ đồ chỉ có thể làm chỉ mục. Nếu cần bảo tồn sau bàn giao thì bản lưu trong trình duyệt không đáp ứng, phải ưu tiên thử đọc lại bản nguồn trên máy khác.

### SA.evolution

Mã người có thể dùng lại khi chuyển kho, nhưng cặp phụ huynh và con mất loại quan hệ, nguồn dẫn và đính chính cũ. Trước yêu cầu đầu tiên về tranh chấp, nuôi dưỡng hoặc chuyển người quản sổ, dự trù rà từng người, từng cạnh với phiếu, gắn nguồn và trạng thái cho từng lời kể rồi kiểm lại các đường đi. Không suy ngược phần đã mất nếu thiếu nguồn. Trước khi có nhiều người ghi cần kho chung kiểm phiên bản, quyền sửa, khôi phục và thử chuyển giao trên bản sao.

## DEV · MVP

### DEV.changes

TODO(agile): Đối chiếu từng mã AC với tệp đã sửa, kiểm thử và kết quả thực tế. Ghi mọi sai lệch. Mỗi nhãn một dòng. Thêm [implemented] RULE AC-n MATCH CASE JSON theo kết quả thực thi.

## QC · MVP

### QC.review

TODO(agile): Thử một phản ví dụ độc lập, kiểm tra hồi quy và ghi kết quả thực tế cùng rủi ro còn lại. Mỗi nhãn một dòng. [observed] ID AC-n MATCH kết quả người dùng thấy so với quy tắc và giới hạn. Trả lại nếu mâu thuẫn. Nếu có kế hoạch niêm phong thêm [pretest] AC-n kết quả tình huống âm đã dự kiến. Chỉ ghi [observed] RULE AC-n MATCH CASE JSON. Thêm [evidence] LEVEL căn cứ và giới hạn.

### QC.business

TODO(agile): Thử lại SA.counterexample. Ghi các mã AC liên quan, đầu vào, kết quả thật và dấu hiệu phân biệt.

### QC.results

- AC-1 TODO(agile): PASS/FAIL + phép thử và kết quả thực tế
- AC-2 TODO(agile): PASS/FAIL + phép thử và kết quả thực tế

### SA.challenge

[claim] Một gia đình cần tự tra lại nhánh đã sửa đủ thường xuyên để bù công chép và kiểm tra hai chiều.
[counter] Tra Người đọc chỉ tra một lần để in sơ đồ. Sau đính chính họ cần bản ghi đã được người cung cấp xác nhận, dù web đã nối đúng ông bà.
[impact] Người giữ phả phải chép và sửa hai nơi, người nhận vẫn không có nguồn tin cậy khi đổi máy.
[test] AC-3 Cho một người chuẩn bị hai bộ phiếu giả tương đương. Đảo thứ tự tra qua sơ đồ giấy và sổ gốc, dùng phiếu khác ở lượt sau. Người chấm riêng so đường từng đời sau đính chính. Đo cả công chép, sửa, rà và số lần cần tra lại, dùng cùng phép đo khi thử web.
[decision] Giữ cách rẻ hơn nếu cùng đúng và công tiết kiệm sau duy trì không bù công chuẩn bị trong số kỳ cần dùng. Dừng nếu nhầm một nhánh. Cần nguồn để bàn giao thì thử chỉ mục trước.
Từ bốn cặp ở DOI, tôi thay riêng đầu Đồi trong cặp có con Lá và tính lại từng đường theo cả hai chiều. Kết quả dưới đây là trạng thái của mô hình sáu người. Với THEM, đường từ Lá đến Bến qua Cúc buộc từ chối cả lệnh. Phiên bản tám người được kiểm riêng ở AC-8.
[alignment] DoiNhanh AC-3 MATCH DOI {"soNguoi":6,"DoiConMai":true,"BenConCuc":true,"phuHuynhAn":"Bến","quaAn":"Cúc","DoiCoLa":false,"BenCoLa":true,"SonCoLa":true}
[audit] 1168e1815d00cf45 | Sơ đồ của Lá có thể đúng trong khi Mơ bị chuyển nhầm hoặc Tre mất liên kết cũ. | Mô hình DOI cho Lá qua Bến tới Cúc, THEM vẫn giữ Đồi do vòng. AC-8 loại cả hai lỗi ngoài phiếu bằng tra ngược Mơ và Tre, kể cả khi đảo thứ tự. | Phần dự kiến tách khỏi bản đã ghi. Chỉ thay đúng cặp sau xác nhận, mở lại cùng trình duyệt để kiểm tra. Mô hình chưa chứng minh giao diện hay khả năng lưu thực tế.

### SA.comparison

[shared] Cả hai đặt việc ghi và tra quan hệ nhiều đời cạnh khả năng chỉ xem, để mở mục đích và quyền truy cập.
[ba] BA đề xuất người thứ hai tra ông bà qua hai người trùng tên, rồi kiểm lại sau tải lại. Bản đầu của tôi chưa có phép thử nhận diện này.
[sa] Tôi tách mã người khỏi cạnh có chiều, lưu một hồ sơ trên nhiều đường và tránh suy ra hôn nhân từ con chung.
[gap] Cả hai bản đầu chưa kiểm người con khác bị tác động khi sửa, cũng chưa biết người đọc có nhận ra dấu hiệu sau khi người ghi sửa chúng không.
[change] Tôi bỏ phương án chỉ xem danh sách từng bước. Đường qua từng phụ huynh phải hiện cùng lúc để phát hiện sơ đồ đúng tên nhưng sai nhánh. Chọn thay một cặp trong một lần lưu vì gỡ và thêm riêng sẽ mất nhánh nếu bước sau bị chặn.
[origin] Từ một người, người xem có thể nhận diện đúng người đó, tìm cha mẹ và con, rồi chọn người thân để xem tiếp. Danh sách theo quan hệ đủ để kiểm tra luồng này.
