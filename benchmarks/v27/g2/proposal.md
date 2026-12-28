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

Từ sáu người đã nhập, người đọc tra nhánh Lá và báo nghi sai. Người ghi kiểm phiếu, thử hủy trước khi lưu, sau đó thay An đúng một lần. Khi quay lại, người đọc kiểm cả hai An, Sơn và đường ngược lên Cúc (AC-2, AC-3). Nếu phiếu tạo vòng thì giữ liên kết cũ và chọn lại (AC-4). Kể cả khi đường tạo vòng vượt quá ba đời đang xem, kiểm cả danh sách con lẫn phụ huynh của từng người để phát hiện mất hoặc đổi nhầm liên kết sau khi từ chối (AC-9). Phiếu bị rút thì gỡ quan hệ, có thể phục hồi từ nguồn (AC-5). Khi sửa thông tin người hay gặp lỗi lưu, kiểm bản đã ghi trước khi thử tiếp (AC-6, AC-7). Khi mỗi An đã có con khác từ trước, tra riêng từng người con sau khi sửa Lá để phát hiện việc chuyển nhầm cả nhóm hoặc làm mất con của nhánh nhận (AC-8).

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
- [ ] AC-9 Từ AC-2 thêm Lá → Na và Na → Cúc. Thử thay An xóm Đồi bằng An xóm Bến cho Lá phải báo vòng vì Lá → Na → Cúc → An xóm Bến → Lá. Ngay lúc từ chối và sau đóng mở lại, kiểm ở cả danh sách con của bên trái và phụ huynh của bên phải, chỉ có đúng sáu cặp Mai → An xóm Đồi, Cúc → An xóm Bến, An xóm Đồi → Lá, Sơn → Lá, Lá → Na và Na → Cúc. Gỡ riêng Na → Cúc rồi thử lại thì thay thành công, chỉ An xóm Đồi → Lá đổi thành An xóm Bến → Lá trong năm cặp còn lại.
