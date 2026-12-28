### BA.problem

Anh/chị muốn làm một trang web gia phả. Tôi tạm hiểu khó khăn có thể là lần qua nhiều đời mà không lẫn hai người cùng tên. Tôi đề xuất thử cho người giữ tư liệu tự ghi một nhánh nhỏ rồi nhờ người khác chỉ lại từng người nối giữa hai đời. Nếu nối nhầm ngược về tổ tiên, trang phải chỉ ra lỗi và cho chọn lại. Nếu khó nhất là hai nhánh kể khác nhau, một sổ so nguồn có thể hữu ích hơn. Đây là đề xuất để kiểm tra, chưa có xác nhận của anh/chị.

### BA.scope

Hành trình rộng hơn gồm thu thập, đối chiếu nguồn, lập gia phả, tra cứu, đính chính, chia sẻ có phép và bàn giao. Đề xuất thử A vì một nhánh đã biết đủ để phân biệt rõ câu trả lời đúng và sai qua một lần quay lại. B cần người có quyền phân xử mà hiện chưa biết là ai. Chọn sai sẽ tốn công chép những điều chưa chắc, thậm chí làm người tra tin một nhánh sai.

[priority] Ưu tiên đúng người, đúng chiều và tra lại được sau khi sửa. Phải phân biệt từng người trước khi ghi quan hệ rồi mới có thể lần theo đời. Phép thử rẻ nhất là đưa các phiếu có mã và danh sách cặp cho người đọc tìm tổ tiên của An (C) bằng tay, kể cả khi có đính chính, trước khi đầu tư vào cách trình bày rộng hơn.

Bản thử cục bộ bắt đầu trống, cho tạo người, nối hoặc gỡ từng quan hệ, xem cha/mẹ và con trực tiếp của từng người rồi đi tiếp qua nhiều đời. Sau khi mở lại vẫn tra được điều đã lưu. Nếu việc tìm nguồn lấn át việc tra, bước tiếp theo là thử sổ đối chiếu trên giấy với người biên soạn. Nếu khó phân biệt cùng người ở hai nguồn, giải quyết nhận diện trước khi tăng số nhánh.

### BA.decisions

Dữ kiện duy nhất từ khách là yêu cầu làm trang web gia phả. Thử nội bộ theo giới hạn đã giao. Hai câu cần người có thẩm quyền trả lời trước khi phát triển rộng hơn là lần gần nhất gia đình vướng ở việc tra hay ở việc thống nhất lời kể, và ai có thể phân biệt hai người cùng tên dựa trên dấu hiệu nào.

[risk] TRA VALUE | Công tra và sửa nhầm người đáng để giảm trước công đối chiếu nguồn | Từ gia phả gợi nhu cầu lần theo các đời nhưng chưa có quan sát | Có thể mất công nhập mà người đọc vẫn phải hỏi lại | So tra và sửa trên phiếu, ghi lúc phải dừng để hỏi nguồn | Nếu phiếu rẻ hơn và đúng ngang nhau thì dừng mở rộng, nếu bất đồng chi phối thì thử B | Khách quyết định mục tiêu sau khi xem công của cả hai vai

[risk] DINHDANH DESIGN | Mỗi người trong một bộ phiếu đã có mã riêng và một loại quan hệ cha/mẹ chung đủ cho câu hỏi | Chỉ bộ giả bảo đảm được việc này | Mã từ hai nguồn có thể trùng và khác biệt nuôi, sinh có thể biến mất | Thử hai sổ cùng mã và một người có hai loại cha/mẹ, hỏi điều gì phải giữ | Khi cần phân biệt, bổ sung mã nguồn và loại cho từng liên hệ, tốn công rà từng người và nối lại từng cặp từ phiếu gốc, thiếu nguồn thì để ngỏ | Người giữ tư liệu do gia đình chỉ định quyết định ý nghĩa, khách duyệt phạm vi

### BA.flow

Người nhập nhận phiếu giả, ghi từng người và nhìn lại tên kèm mã. Chọn người ở vai cha/mẹ rồi người ở vai con, so lại với phiếu trước khi lưu. Chỉ khi ghi thành công mới tính là đã nối. Chuyển máy cho người tra chọn An (C), tìm Bình (B) rồi lần tiếp đến An (A). Không cần tài khoản thứ hai.

Nếu báo vòng, so lại hai mã và chọn lại ngay. Khi không rõ đã ghi xong chưa, mở lại và kiểm tra cả hai đầu trước khi làm tiếp. Nếu nối sai nhưng hợp lệ về hình thức, người giữ phiếu gỡ đúng cặp, kiểm khoảng trống rồi nối lại khi đã chắc. Khi bằng chứng bất nhất, gỡ liên hệ cần xét lại, giữ hai lời kể ngoài bản thử và dừng ở đó.

### BA.rules

[rule] DOI ASSUMED AC-2 Xét từng người theo mã riêng trên phiếu. Cho phép nối qua hai người trùng tên khác mã nếu không tạo đường quay về chính người đó. Sau khi lưu phải lần đúng từng mã qua cả hai chiều.

[contract] DOI AC-2 BA_DOI {"before":{"people":["A","B","C"],"links":["A>B"],"upC":[]},"after":{"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]},"keep":["people"],"forbid":{"people":["A","B"],"links":["A>B","B>A"],"upC":["B"]}}

Trong ca này, people liệt kê mã người, links liệt kê cặp cha/mẹ đến con theo thứ tự mã, upC ghi lần lượt các mã gặp khi đi từ C lên từng đời, không tính C. Người tra phải phân biệt hai An cả khi chọn và khi xem lại. Chỉ nhìn số cặp hoặc thông báo thành công có thể bỏ sót nối ngược hay đường bị đứt.

- Một người thao tác trên một bản giả cục bộ. Mã và tên phải còn nội dung sau khi bỏ khoảng trắng ở hai đầu. Từ chối mã đang dùng và không ghi đè người cũ (AC-1). Người nhập tự đối chiếu mã, chỉ xóa hồ sơ nhập sai khi hồ sơ đó không còn liên hệ nào (AC-7).
- Mỗi cặp có hướng chỉ xuất hiện một lần, thêm cha/mẹ khác không thay thế người trước. Không nối một người với chính họ hoặc với tổ tiên của họ theo chiều đi xuống. Nếu bị chặn, giữ nguyên dữ liệu và cho sửa lựa chọn (AC-3, AC-4).
- Gỡ quan hệ chỉ tác động đúng cặp, không xóa người hay tự nối tắt hai đời. Chỗ trống nghĩa là chưa ghi nhận trên bản này. Không có nguồn thì không tự điền (AC-5). Lưu thất bại phải phân biệt được với thành công (AC-6).

### BA.mock

Câu hỏi cần kiểm là có phân biệt hai An khi chọn và khi lần ngược được không. Dùng hai trạng thái ở AC-2 và AC-3 để quan sát trực tiếp trên bản cục bộ. Chưa cần bản vẽ riêng vì phải thử cả việc mở lại sau khi ghi.

### BA.experiment

Giả thuyết dễ sai nhất là người tra tiết kiệm đủ công để bù việc người giữ bản phải nhập và sửa. Bắt đầu với phiếu có mã. Nếu còn nhu cầu, so với bản web bằng hai bộ giả tương đương, mỗi bộ đều bắt đầu trống, có tên trùng, một cặp sai phải sửa và lần tra lại sau gián đoạn. Đổi thứ tự hai cách giữa các lượt và dùng tên mới để giảm ảnh hưởng học thuộc.

Một người chuẩn bị phiếu và đáp án trước, người nhập và người tra làm việc riêng, một người khác độc lập đối chiếu với đáp án, ghi đúng từng mã, sai nhánh, bỏ ngỏ, số lần cần trợ giúp và phút công của từng vai. Đo lại khi đã quen, tính cả chuẩn bị và sửa. Dừng mở rộng nếu có nhầm nhánh chưa xử lý, không qua ngưỡng hòa vốn ở tần suất quan sát được hoặc phiếu đạt cùng chất lượng với ít công hơn. Thử nội bộ chưa cho biết nhu cầu thực, tần suất hay sự chấp nhận của gia đình.

### BA.start

AC-1 bắt đầu khi trình duyệt chưa có bản ghi nào. Người giữ tư liệu tự viết các phiếu giả có mã riêng và tên, đối chiếu mã với từng người rồi tự nhập, không cần bộ mẫu hay người kỹ thuật. Có thể ghi người đứng riêng nếu chưa biết cha/mẹ. Nếu thiếu tên hoặc mã thì bổ sung trên phiếu trước, nếu nguồn mâu thuẫn thì chưa nối.

### BA.cycle

AC-1 và AC-2 tạo ba người, ghi A → B rồi B → C. Người tra tự đi từ C qua B đến A và kiểm chiều ngược sau khi mở lại. Với cùng điểm đầu chỉ có A → B, chọn nhầm B → A phải bị chặn và đổi lại được theo AC-3. Nếu nguồn giả sau đó đính chính, người nhập gỡ B → C, có thể nghỉ giữa chừng và nối lại theo phiếu mới. Người tra kiểm đường mới và xác nhận đường cũ đã hết theo AC-5.

### BA.boundary

[promise] DOI AC-2 Sau khi mở lại bản cục bộ, người tra bắt đầu từ An (C) thấy Bình (B) là cha/mẹ đã ghi và từ Bình thấy An (A) ở đời trên, đi ngược lại cũng đúng. Hai An vẫn là hai người phân biệt được bằng mã.

[limit] Chỉ một người thao tác mỗi lúc trong một thẻ, cùng địa chỉ và hồ sơ trình duyệt còn dữ liệu. Trang phải ghi rõ chỉ dùng dữ liệu giả và lưu trên máy này. Không đưa dữ liệu ra ngoài. Không xác thực gia hệ, tự nhận ra cùng người khác mã, phân loại nuôi hay sinh, tính cách xưng hô, lưu chứng cứ tranh chấp, đồng bộ, sao lưu hay khôi phục sau xóa dữ liệu trình duyệt. Người phụ trách giữ phiếu để dựng lại nếu cần.

[revisit] Nếu cần bàn giao sang máy khác, lưu nguồn, dùng dữ liệu thật hoặc cho nhiều người xem, phải xem lại mô hình và cách phục hồi. Trước mọi sử dụng thật, gia đình phải chọn người phụ trách, thống nhất quyền ghi, xem, phản đối và quy trình sửa, rút thông tin. Đợt này không có quyết định cho phép công bố.

### BA.criteria

- [ ] AC-1 Mở bản trống thấy chỉ dẫn thêm người, giới hạn dữ liệu giả và lưu cục bộ. Tự nhập An (A), Bình (B), An (C) thành ba người đứng riêng. Thử thiếu tên, thiếu mã hoặc dùng lại A cho tên khác đều được báo để sửa và vẫn chỉ có đúng ba người ban đầu.
- [ ] AC-2 BA_DOI Với ba người ở AC-1 và chỉ có A → B do người dùng ghi, chọn Bình (B) làm cha/mẹ của An (C) và lưu. Mở lại thấy đúng ba người, đúng hai cặp A → B và B → C. Từ C lần lên B rồi A và từ A lần xuống B rồi C, các bước đều thấy tên cùng mã.
- [ ] AC-3 VONG_GAN Khi chỉ có A → B và C đứng riêng, thử B → A bị chặn vì tạo vòng. Mở lại vẫn chỉ có A → B. Đổi sang B → C được chấp nhận. Nay thử C → A hoặc C → C đều bị chặn, không thêm hay mất cặp nào.
- [ ] AC-4 Sau AC-2 thử ghi lại B → C rồi thêm người D tên Lan và ghi D → C. Mở lại thấy C có đúng B và D ở vai cha/mẹ, mỗi cặp một lần, A → B còn nguyên.
- [ ] AC-5 Từ AC-4 gỡ riêng B → C rồi đóng và mở lại. B không còn C là con, C chỉ còn D ở đời trên, bốn người và A → B còn nguyên, không phát sinh A → C. Theo phiếu đính chính, thêm B → D rồi mở lại, từ C lần lên được D, B, A theo thứ tự.
- [ ] AC-6 Khi đang có A → B, C đứng riêng và việc ghi B → C thất bại do không lưu được trên máy, người nhập thấy rõ chưa lưu, không thấy kết quả thành công. Sau khi có thể lưu lại, mở lại vẫn chỉ có A → B, thử lại một lần đạt kết quả AC-2.
- [ ] AC-7 Khi A → B đã có, không thể xóa hồ sơ B còn liên hệ. Thêm nhầm người độc lập tên Lân mã E, bỏ riêng E rồi nhập lại Lan (E). Mở lại có một Lan (E), không còn Lân, A → B không đổi.
