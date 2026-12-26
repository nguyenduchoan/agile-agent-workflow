### BA.problem

Dự thảo trao đổi với khách, chưa có phản hồi.

“Anh/chị muốn làm một trang web gia phả. Em tạm hiểu người ghi gia phả đang khó ghép các lời kể, dễ gắn nhầm cả một nhánh khi hai người trùng tên. Em đề xuất thử lập một nhánh trên máy, mở lại rồi chỉ ra được ai là con của ai.

Chẳng hạn, người ghi nhập An, Bình, Chi và một người khác cũng tên An. Khi so lại với người đưa tư liệu, họ thấy Chi là cha/mẹ của An nhỏ. Nếu chọn nhầm An lớn, chính là ông hoặc bà của Chi, trang sẽ báo vòng tổ tiên để chọn lại. Chỉ khi lưu thành công, người ghi mới dùng nhánh vừa nối để đối chiếu lần sau. Nếu gia đình đã có bản phả đáng tin, tìm tổ tiên chung có thể hữu ích hơn nhưng cần chuẩn bị và soát bản phả trước.”

### BA.scope

Chọn A cho thử nghiệm vì chưa có nguồn để nạp và có thể kiểm chứng ngay cả khâu tạo, sửa lẫn đọc một nhánh. Kết quả này cũng cho biết dữ liệu đầu vào có dùng được cho B hay không.

Từ thẻ giả, một người nhập tên, nhận mã phân biệt, nối cha/mẹ với con, đọc phả hệ nhiều đời, sửa tên hoặc gỡ và nối lại, rồi mở lại cùng nơi để soát. Sau đó mới đến xác minh chung, công bố có giới hạn, tra cứu liên nhánh và tiếp nhận đính chính. Nếu người dùng đã có bản phả, ưu tiên tiếp theo là thử B với một mẫu nạp giả được soát tay. Nếu nút thắt là không phân biệt nổi người, thử thêm thông tin nhận diện trước. Chưa làm nhập hàng loạt, xóa người, quan hệ vợ chồng, phân loại huyết thống, tính vai vế, chia sẻ, đồng biên tập hay sao lưu.

### BA.decisions

Khách mới nêu loại trang web. Mốc thử tại máy và dữ liệu hư cấu do bên tổ chức thử quy định. BA đề xuất ba câu hỏi sau cho khách, tất cả còn mở.

| Câu hỏi | Giả định dùng trong đợt thử và cách kiểm tra | Khi nào đổi hướng và ai quyết định |
| --- | --- | --- |
| Anh/chị cần lập sổ hay tìm quan hệ trong sổ đã có? | Thử lập từ đầu, quan sát chỗ phải nhờ giúp khi xếp thẻ. | Khách có sổ đủ dùng và cần tra cứu thì chuyển sang B, dành công cho chuyển đổi và soát nguồn. |
| Khi hai người cùng tên, người ghi dựa vào gì để phân biệt? | Dùng mã hồ sơ ổn định kèm tên, nhờ người nhập ghi mã lên thẻ rồi tìm lại. | Nếu vẫn nhầm, khách chọn thêm dấu hiệu có thể biết như năm sinh hoặc tên gọi trong nhà. Tránh bắt nhập năm chưa rõ. |
| Ai được sửa và ai được xem khi nguồn kể khác nhau? | Một người giữ bộ thẻ tự soát tại máy, để ngỏ chỗ chưa biết. Thử cho họ nhận một thẻ đính chính. | Muốn nhiều người góp ý, chủ tư liệu phải chỉ định người duyệt, quyền xem và cách xử lý tranh chấp trước khi mở chia sẻ. |

Giả định có thể đổi bằng cách bỏ bộ thử. Các quyết định liên quan dữ liệu thật và công bố nằm ngoài đợt này. Chưa có sự đồng ý của khách cho các mục đó.

### BA.flow

Người thử thấy cây trống và cách bắt đầu. Từ thẻ đầu tiên, nhập tên, lưu và chép mã hồ sơ lên thẻ. Sau khi tạo đủ hai đầu, chọn cha/mẹ và con theo tên kèm mã. Xem đúng chiều rồi lưu. Thành công thì quan hệ xuất hiện trên cây. Nếu bị từ chối, đọc lý do, sửa lựa chọn, gửi lại. Đối chiếu cây với thẻ, sửa tên trực tiếp hoặc gỡ riêng quan hệ sai. Có thể dừng ở trạng thái chưa nối nếu thiếu chứng cứ. Lần sau mở lại cùng trình duyệt và địa chỉ, đọc cây đã lưu và bổ sung quan hệ đúng.

### BA.rules

Một người thử quản lý một bản phả giả tại máy, mỗi lần mở một thẻ trình duyệt. Mũi tên trong hồ sơ này đi từ cha/mẹ tới con. Mã ổn định dùng để đối chiếu. Các số trong ví dụ là ký hiệu cho các mã nhận được, không quy định định dạng.

| Trước khi lưu và thao tác | Kết quả hoặc cách phục hồi | Kiểm chứng |
| --- | --- | --- |
| Nhập hoặc sửa tên | Bỏ khoảng trắng hai đầu, từ chối tên trống. Hai lượt tạo có chủ đích dù cùng tên vẫn là hai người. Sửa tên giữ mã và mọi liên kết. | AC-1, AC-2, AC-6 |
| Chọn hai người đã lưu | Cho nối cả khi con đã có một cha/mẹ khác. Mỗi cặp có chiều xuất hiện một lần. Không tự thêm quan hệ giữa các cha/mẹ. Mô hình thử chỉ ghi nhận cặp, không phán đoán loại hay số cha/mẹ theo phong tục. | AC-3, AC-4, AC-7 |
| Hai đầu trùng mã hoặc từ người con đã đi được tới cha/mẹ đề xuất qua một hay nhiều bước | Chặn trước khi ghi, cho chọn lại. Cùng tên khác mã chưa đủ căn cứ để chặn. | AC-4, AC-5 |
| Chọn gỡ một cặp đã ghi | Giữ hai người và các cặp khác, kể cả khi một người trở thành đứng riêng. Người ghi có thể nối lại sau. | AC-8 |
| Mọi thay đổi | Chỉ báo đã lưu khi đã ghi được tại máy. Nếu ghi thất bại, báo chưa lưu và giữ bản thành công gần nhất để thử lại. | AC-9 |

### BA.mock

Phác thảo bằng chữ cho AC-5 nhằm kiểm tra người ghi có nhìn ra An nào đang được chọn trước khi lưu.

| Khi nối | Cha/mẹ | Con | Phản hồi và thao tác |
| --- | --- | --- | --- |
| Đang chọn | Chi · 3 | An · 1 | “Chi · 3 là cha/mẹ của An · 1” — Lưu quan hệ |
| Bị chặn | Chi · 3 | An · 1 | “Chưa lưu. Quan hệ này tạo vòng tổ tiên.” — Chọn lại người con |
| Đổi con và lưu được | Chi · 3 | An · 4 | “Đã lưu” — Đọc lại nhánh An · 1 → Bình · 2 → Chi · 3 → An · 4 |

Câu hỏi cần quan sát là người nhập có đối chiếu được mã với thẻ mà không cần ai nhắc. Nội dung minh họa, giao diện có thể dùng cách trình bày khác.

### BA.experiment

Giả thuyết dễ sai nhất là người biên soạn sẽ tự phân biệt được hai An bằng mã và thấy có ích khi quay lại. Đưa cho người thử bốn thẻ hư cấu và các cặp quan hệ, không hướng dẫn thao tác. Khi họ mở lại, đưa đính chính rằng An nhỏ là con của Bình thay vì Chi. Nhờ họ sửa và chỉ ra hai người con của Bình. Người quan sát so tên lẫn mã và từng cặp với đáp án, ghi số lượt tự làm trọn vẹn, nhầm nhánh, cần giúp và lý do muốn quay lại. Nếu cây nhìn đúng nhưng chọn nhầm An, ưu tiên dấu hiệu nhận diện. Nếu lập đúng mà chỉ cần hỏi quan hệ trong sổ sẵn có, thử B. Chưa đo với khách.

### BA.start

AC-1 và AC-2 bắt đầu tại địa chỉ chạy cục bộ với nơi lưu trống. Người thử có thể tự viết các tên giả lên giấy rồi ghi mã trang cấp cạnh từng tên, không cần tệp nạp hay tài khoản. Chưa biết tên thì để cây trống hoặc bỏ qua người đó. Tên sai có thể sửa theo AC-6. Chỉ ghi liên kết khi đối chiếu được cả hai đầu với thẻ. Tư liệu mâu thuẫn thì tạm để rời.

### BA.cycle

Người biên soạn dựng An 1 → Bình 2 → Chi 3 (AC-3), tránh gắn ngược dòng khi thêm người trùng tên (AC-5). Sau khi nhận đính chính, họ gỡ Chi 3 → An 4 và kiểm tra An 4 còn riêng. Mở lại, nối Bình 2 → An 4 rồi kiểm tra Bình có hai người con đúng mã, Chi không còn là cha/mẹ của An 4 (AC-8). Nếu một lần ghi bị lỗi thì so lại với bản đã lưu trước khi thử lại (AC-9).

### BA.boundary

Bản dùng được trong lần thử là trang tiếng Việt cho một người tự dựng, sửa và đọc lại một cây nhỏ ngay trên máy. Cùng địa chỉ và hồ sơ trình duyệt, với dữ liệu lưu còn nguyên. Cần ghi rõ chỉ nhập dữ liệu giả, giới hạn lưu tại máy và nguy cơ mất khi xóa dữ liệu trình duyệt. Việc kiểm chứng thẻ và đánh giá giá trị do người thử và người quan sát làm thủ công. Trang chỉ kiểm tra cấu trúc, chưa xác minh sự thật về gia đình. Chưa kiểm chứng nhu cầu thực, nhiều phiên, chuyển máy hay khôi phục khi mất thiết bị. Trước khi đưa dữ liệu thật hoặc đưa lên mạng, cần khách và chủ tư liệu quyết định quyền sử dụng, truy cập, lưu giữ, sao lưu và xử lý đính chính. Đợt này không thực hiện các bước đó.

### BA.criteria

- [ ] AC-1 Mở trang tiếng Việt tại máy khi chưa có dữ liệu, thấy cây trống, cách thêm người và lưu ý chỉ nhập dữ liệu giả, lưu tại máy có thể mất khi xóa dữ liệu trình duyệt. Tên toàn khoảng trắng bị chặn, sửa thành “ An ” và lưu thì có đúng một An với mã hiển thị.
- [ ] AC-2 Tạo tiếp Bình, Chi và một An nữa. Mở lại cùng địa chỉ trong cùng hồ sơ trình duyệt thấy bốn người với bốn mã ổn định, phân biệt được cả hai An trong cây và khi chọn hai đầu quan hệ.
- [ ] AC-3 Lưu An 1 → Bình 2 và Bình 2 → Chi 3. Sau khi mở lại, đọc được trên cây ba đời theo đúng chiều của hai cặp, An 4 đứng riêng.
- [ ] AC-4 Với cây AC-3, thử nối Bình 2 với chính mình và thêm lần nữa Bình 2 → Chi 3. Từng lần đều bị ngăn hoặc có thông báo lý do, mở lại vẫn chỉ có hai cặp và có thể tiếp tục chọn cặp khác.
- [ ] AC-5 Từ AC-3, nối Chi 3 → An 1 bị từ chối vì vòng tổ tiên, mở lại vẫn đúng hai cặp. Đổi con sang An 4 thì lưu được, mở lại thấy chuỗi bốn người qua đúng ba cặp, hai An vẫn riêng.
- [ ] AC-6 Từ AC-3, sửa Bình 2 thành tên trống bị chặn, tên cũ còn nguyên. Sửa thành Bảo rồi mở lại, mã 2 giữ nguyên giữa An 1 và Chi 3, không phát sinh người mới.
- [ ] AC-7 Từ AC-3, tạo Hà 5 và nối Hà 5 → Chi 3. Mở lại thấy Chi 3 có cả Bình 2 và Hà 5 là cha/mẹ, đúng ba cặp trên toàn cây, không có liên kết tự sinh giữa Bình và Hà.
- [ ] AC-8 Từ kết quả AC-5, gỡ Chi 3 → An 4 rồi mở lại thấy bốn người, An 4 đứng riêng và hai cặp ban đầu. Nối Bình 2 → An 4 và mở lại thấy Bình có hai con Chi 3 và An 4, không còn cặp đã gỡ.
- [ ] AC-9 Từ AC-3, mô phỏng ghi tại máy thất bại khi gỡ Bình 2 → Chi 3. Trang báo chưa lưu, bản đã lưu vẫn đủ hai cặp khi mở lại. Khi ghi được trở lại, thử gỡ lại thành công, mở lại chỉ còn An 1 → Bình 2 và vẫn đủ bốn người.
