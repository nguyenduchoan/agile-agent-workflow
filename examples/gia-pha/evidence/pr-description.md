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

- [x] AC-1 Mở trang tiếng Việt tại máy khi chưa có dữ liệu, thấy cây trống, cách thêm người và lưu ý chỉ nhập dữ liệu giả, lưu tại máy có thể mất khi xóa dữ liệu trình duyệt. Tên toàn khoảng trắng bị chặn, sửa thành “ An ” và lưu thì có đúng một An với mã hiển thị.
- [x] AC-2 Tạo tiếp Bình, Chi và một An nữa. Mở lại cùng địa chỉ trong cùng hồ sơ trình duyệt thấy bốn người với bốn mã ổn định, phân biệt được cả hai An trong cây và khi chọn hai đầu quan hệ.
- [x] AC-3 Lưu An 1 → Bình 2 và Bình 2 → Chi 3. Sau khi mở lại, đọc được trên cây ba đời theo đúng chiều của hai cặp, An 4 đứng riêng.
- [x] AC-4 Với cây AC-3, thử nối Bình 2 với chính mình và thêm lần nữa Bình 2 → Chi 3. Từng lần đều bị ngăn hoặc có thông báo lý do, mở lại vẫn chỉ có hai cặp và có thể tiếp tục chọn cặp khác.
- [x] AC-5 Từ AC-3, nối Chi 3 → An 1 bị từ chối vì vòng tổ tiên, mở lại vẫn đúng hai cặp. Đổi con sang An 4 thì lưu được, mở lại thấy chuỗi bốn người qua đúng ba cặp, hai An vẫn riêng.
- [x] AC-6 Từ AC-3, sửa Bình 2 thành tên trống bị chặn, tên cũ còn nguyên. Sửa thành Bảo rồi mở lại, mã 2 giữ nguyên giữa An 1 và Chi 3, không phát sinh người mới.
- [x] AC-7 Từ AC-3, tạo Hà 5 và nối Hà 5 → Chi 3. Mở lại thấy Chi 3 có cả Bình 2 và Hà 5 là cha/mẹ, đúng ba cặp trên toàn cây, không có liên kết tự sinh giữa Bình và Hà.
- [x] AC-8 Từ kết quả AC-5, gỡ Chi 3 → An 4 rồi mở lại thấy bốn người, An 4 đứng riêng và hai cặp ban đầu. Nối Bình 2 → An 4 và mở lại thấy Bình có hai con Chi 3 và An 4, không còn cặp đã gỡ.
- [x] AC-9 Từ AC-3, mô phỏng ghi tại máy thất bại khi gỡ Bình 2 → Chi 3. Trang báo chưa lưu, bản đã lưu vẫn đủ hai cặp khi mở lại. Khi ghi được trở lại, thử gỡ lại thành công, mở lại chỉ còn An 1 → Bình 2 và vẫn đủ bốn người.

## SA · MVP

### SA.review

Chi có hai cha/mẹ là Bình và Hà. Người biên soạn phát hiện đã nối sai Hà. Nếu nút gỡ chỉ mang mã Chi, ứng dụng có thể gỡ Bình mà cây vẫn còn đủ năm người và hai cặp. Phải thấy rõ cả hai đầu khi gỡ và kiểm lại đúng nhánh sau khi mở lại. Quy tắc gỡ riêng một cặp đã có ở BA.rules. Có thể xử lý bằng thiết kế và phép thử giao nhau giữa các tiêu chí, không cần sửa đề xuất.

### SA.design

Dự án mới. Khi nhận bàn giao, docs/agile/architecture/overview.md còn là mẫu, chưa có điểm vào, mã ứng dụng, kho dữ liệu hay kiểm thử. Đề xuất trang tĩnh trong src, chỉ phục vụ trên địa chỉ lặp cục bộ cố định, không cần dịch vụ ngoài. Trình duyệt hiển thị tiếng Việt và coi tên là văn bản. Mỗi lựa chọn và thao tác gỡ mang đúng mã, người dùng nhìn thấy tên kèm mã và chiều cha/mẹ → con. Hiển thị cả người đứng riêng và mọi đường nối khi nhiều nhánh gặp nhau.

Mô hình gồm phiên bản, danh sách người (mã duy nhất và tên đã cắt khoảng trắng hai đầu) và các cặp có thứ tự (mã cha/mẹ, mã con). Tạo mới cấp mã riêng, sửa tên tra theo mã. Không nhận tên rỗng. Chỉ nối hai mã có thật và khác nhau. Loại cặp trùng. Từ con duyệt hết các nhánh xuống dưới, đánh dấu mã đã thăm, từ chối nếu gặp cha/mẹ đề xuất. Gỡ theo đúng hai mã. Lưu một trường cha/mẹ trên mỗi người đơn giản hơn nhưng sẽ mất một nhánh của Chi.

Nguồn chuẩn là một bản JSON trong một khóa localStorage dành riêng cho ứng dụng. Chỉ khi thiếu khóa mới bắt đầu rỗng. Lỗi đọc, bản hỏng hoặc phiên bản chưa hỗ trợ thì báo lỗi, chặn ghi đè và cho mở lại sau khi kiểm tra nơi lưu. Mỗi thao tác tạo một bản kế tiếp, kiểm tra quy tắc, ghi cả bản một lần rồi mới đổi cây và báo thành công. Khi sai quy tắc, nêu lý do để sửa. Khi ghi lỗi, giữ nguyên cây đã lưu, báo chưa lưu và cho thử lại. Sau gián đoạn, đọc lại trước khi lặp thao tác. Gỡ rồi nối lại là hai lần lưu có chủ đích.

### SA.checks

Thứ tự dự kiến trong src và tests. Trước hết thử gỡ đúng một cặp của Chi khi có hai cha/mẹ, gây lỗi ghi rồi mở lại và thử lại. Sai nhánh hay mất cặp ngay lần đầu là đủ bác bỏ cách lưu. Sau đó kiểm tra các quy tắc và chạy toàn bộ luồng bằng trình duyệt. Mỗi nhánh thử dùng bản xuất phát riêng.

| Mã | Nơi thực thi và quan sát dự kiến |
| --- | --- |
| AC-1 | Trang trống và biểu mẫu. Kiểm tra hướng dẫn, giới hạn dữ liệu giả và cảnh báo mất dữ liệu. Tên trắng không sinh hồ sơ, “ An ” sinh đúng một An có mã. |
| AC-2 | Kho người, cây và hai ô chọn. Mở lại và so bốn mã với thẻ, hai An vẫn chọn riêng ở cả hai ô. |
| AC-3 | Cây sau nạp. Đọc từ 1 đến 2 rồi 3 theo chiều cha/mẹ tới con, 4 rời. |
| AC-4 | Kiểm tra cặp. Từ chối 2 → 2 và 2 → 3 đã có, so lại cả hai cặp đã lưu, thử chọn cặp khác. |
| AC-5 | Duyệt hậu duệ. 3 → 1 bị chặn vì vòng, mở lại còn hai cặp. 3 → 4 thành công, mở lại thấy đúng đường 1 → 2 → 3 → 4. |
| AC-6 | Đổi tên theo mã. Tên trắng giữ Bình, đổi thành Bảo rồi mở lại vẫn bốn người và 1 → 2 → 3. |
| AC-7 | Cây nhiều cha/mẹ. Thêm 5 → 3, mở lại so đúng ba cặp gồm cả 2 → 3 và 5 → 3, không nối 2 với 5. |
| AC-8 | Gỡ theo cặp. Sau khi gỡ 3 → 4, mở lại thấy 4 rời. Lưu 2 → 4, mở lại thấy 2 có đúng hai con 3 và 4. Thử thêm trường hợp gỡ khi có hai cha/mẹ bên dưới. |
| AC-9 | Kho lưu. Làm lần ghi gỡ 2 → 3 thất bại, đối chiếu thông báo và bản cũ trước và sau khi mở lại. Cho ghi lại và gỡ lần nữa, mở lại còn bốn người và duy nhất 1 → 2. |

### SA.limits

Đủ điều kiện thử A ở mức STANDARD với một người, một thẻ trình duyệt, cây nhỏ hư cấu. Mất dữ liệu trình duyệt thì phải dựng lại từ thẻ giấy. Nhiều cửa sổ có thể ghi đè nhau. Chưa có cơ chế xác minh, chia sẻ hay khôi phục bản cũ. Trước khi mở rộng phải đánh giá lại quyền truy cập và lưu giữ với chủ tư liệu. Chưa có xác nhận nhu cầu hay quyền công bố từ khách.

### SA.start

AC-1, AC-2. Người tổ chức mở địa chỉ cục bộ ghi trong README bằng hồ sơ trình duyệt có thể lưu. Người thử tự đặt tên giả, có quyền sửa bộ thẻ của mình. Nếu không có tên thì vẫn xem được cách bắt đầu. Thử tên trắng rồi tạo An. Chép mã ngay lên từng thẻ, đặc biệt khi tạo An thứ hai. Đóng và mở lại đúng giao thức, máy chủ, cổng và hồ sơ. So cả bốn mã trước khi nối. Thiếu căn cứ thì để rời. Không cần có sẵn tệp gia phả.

### SA.cycle

AC-3, AC-5, AC-8, AC-9. Sau khi dựng ba đời, thử nối Chi với An đầu, đọc lý do từ chối rồi chọn An còn lại. Người thử nhận đính chính, gỡ 3 → 4 và dừng. Mở lại phải nhận ra ngay An 4 đang đứng riêng. Nối 2 → 4 rồi chỉ ra được hai con của Bình và đối chiếu với thẻ. Nếu ghi thất bại, căn cứ để làm tiếp là các cặp còn thấy sau khi mở lại. Người thử tự quyết định thẻ nào đúng, trang chỉ ngăn mâu thuẫn cấu trúc.

### SA.counterexample

AC-7, AC-8. Bắt đầu với 1 → 2, 2 → 3, 5 → 3 và An 4 rời. Gỡ riêng Hà 5 → Chi 3 rồi mở lại. Cả kết quả đúng và sai đều có năm người và hai cặp. Đúng khi còn 1 → 2 → 3, Hà 5 và An 4 rời. Nếu còn 1 → 2 và 5 → 3 thì đã mất nhánh Bình dù số lượng khớp. Đối chiếu chính xác mã cha/mẹ của Chi trên cây và cặp còn lưu.

### SA.discovery

Câu “Tôi muốn làm một trang web gia phả” chưa phân biệt nhập sổ với tra cứu. Bản khám phá lần 1 đặt cả hai mục tiêu. Chọn A có cơ sở cho lần thử vì người dùng tự tạo được dữ liệu để đối chiếu, còn B phụ thuộc bản phả đã soát. Rủi ro của A là hai mã khác nhau vẫn vô ích nếu người ghi quên gắn mã với thẻ. Đưa hai thẻ cùng tên, không nhắc chép mã, đổi thứ tự thẻ khi quay lại và quan sát người thử sửa đúng nhánh không cần trợ giúp hay không. Nếu nhầm, thử thêm dấu hiệu nhận diện do người ghi biết. Nếu công việc thực là tìm quan hệ trên sổ có sẵn, chuyển trọng tâm sang nạp và kiểm tra đường nối trên mẫu giả.

### SA.evolution

Lưu cả cây theo địa chỉ trình duyệt giúp thử ngay nhưng mã chỉ duy nhất trong một bản. Ghép hai bản có thể nhập nhầm hai người cùng mã. Khi cần chuyển thiết bị hoặc nhiều người cùng sửa, trước khi nhập chung cần thiết kế định danh xuyên bản, ánh xạ cặp, quyền ghi và kiểm tra phiên bản khi lưu. Công chuyển đổi gồm so khớp thủ công hồ sơ mơ hồ và đối chiếu từng nhánh sau chuyển. Giữ quy tắc đồ thị tách khỏi nơi lưu để dùng lại.

## DEV · MVP

### DEV.changes

Đã triển khai trang tĩnh một người dùng với dữ liệu hư cấu. Cách chạy, trình tự đối chiếu thẻ và giới hạn ở README.md. Bắt đầu bằng phép thử gỡ Hà 5 → Chi 3 khi Chi 3 có hai cha/mẹ và ghi thất bại. Phép thử ban đầu chưa chạy được do thiếu src/tree.mjs. Sau triển khai, bản trước lỗi và sau khi thử lại đều giữ đúng Bình 2 → Chi 3.

Các kết quả giao diện dưới đây dùng tests/ui.test.mjs nạp src/index.html và src/app.mjs bằng LinkeDOM 0.18.12. Mỗi lần mở lại tạo DOM mới dùng chung bản JSON trong kho giả. Các kiểm tra độc lập ở tests/tree.test.mjs chạy trực tiếp với src/tree.mjs.

| Mã | Tệp và kết quả quan sát |
| --- | --- |
| AC-1 | src/index.html, src/style.css, src/tree.mjs và bài cây trống. Có hướng dẫn và cảnh báo, tên toàn khoảng trắng không tạo hồ sơ, “ An ” thành An mã 1. |
| AC-2 | src/app.mjs, src/diagram.mjs và bài cây trống. Sau mở lại đủ bốn mã, cả hai ô chọn cùng có An 1 và An 4. |
| AC-3 | src/diagram.mjs và bài vòng bị chặn. Hai đường SVG mang cặp 1 → 2, 2 → 3, đúng danh sách văn bản. Mã 4 đứng riêng. |
| AC-4 | src/tree.mjs và bài vòng bị chặn. Hai lần thử 2 → 2, 2 → 3 đều báo lý do và giữ nguyên bản JSON. |
| AC-5 | src/tree.mjs, src/app.mjs và bài vòng bị chặn. 3 → 1 bị từ chối, đổi con sang 4 thì mở lại thấy đủ ba cặp. |
| AC-6 | src/app.mjs, src/tree.mjs và bài sửa tên. Tên trắng không thay Bình. Bảo giữ mã 2 cùng hai cặp ban đầu. |
| AC-7 | src/diagram.mjs và bài hai cha/mẹ. Sau 5 → 3 thấy đúng 1 → 2, 2 → 3, 5 → 3, chỉ một thẻ Chi. |
| AC-8 | src/app.mjs, src/tree.mjs và hai bài sửa nhánh, hai cha/mẹ. Gỡ 3 → 4 rồi mở lại, 4 rời. Nối 2 → 4 thì 2 có đúng hai con. Thử riêng gỡ 5 → 3, còn 1 → 2 → 3 và 4, 5 rời. |
| AC-9 | src/app.mjs, src/tree.mjs và bài gỡ khi không ghi được. Lỗi setItem để nguyên hai cặp và báo chưa lưu. Gỡ lại 2 → 3 khi ghi được, mở lại còn 1 → 2 và bốn người. |

tests/graphs.test.mjs kiểm tra thêm toàn bộ 4.096 tổ hợp cặp có hướng khác mã trên bốn người trùng tên. Đối chiếu bằng phép đóng bắc cầu, đúng 543 đồ thị không có vòng. Với mỗi đồ thị hợp lệ, kiểm tra thứ tự các hàng, gỡ từng cặp và thử cả 12 cặp. Thử riêng bản JSON hỏng, phiên bản lạ và tên có dấu ngoặc HTML trong tests/ui.test.mjs.

Chưa xác nhận kích thước và vị trí hiển thị SVG, thao tác bằng bàn phím hay lưu bền thật trong trình duyệt. Chromium hệ thống thiếu tệp thực thi sau trình khởi động, Playwright chưa có trình duyệt cài sẵn. Khi có trình duyệt cần chạy lại kịch bản trong README.md ở địa chỉ cục bộ, kiểm tra tên và mã cùng chiều mũi tên trên màn hình. Chưa có thử nghiệm hoặc xác nhận của khách.

## QC · MVP

### QC.review

Đã soát mã trong src, các bài kiểm thử, README.md và bản cập nhật kiến trúc. Trong hai lượt thử bổ sung, mỗi bước khởi chạy một tiến trình Node.js 24.24.0 mới, dùng chung một tệp Web Storage tạm trong từng lượt. LinkeDOM 0.18.12 nhận HTML qua HTTP tại máy, chạy các mô-đun tương ứng từ src và mô phỏng hội thoại, chọn mục, ResizeObserver. Đối chiếu bản JSON với tên và mã trên thẻ, hai ô chọn, người đứng riêng, thứ tự hàng, cặp mã trên đường SVG và danh sách quan hệ. Khóa thử khác vẫn nguyên vẹn.

Trường hợp độc lập cho AC-5, AC-6, AC-7, AC-8. Sau khi thử gỡ Hà, đổi Hà 5 thành Bình và tạo thêm Chi 6. Giữ 1 → 2, nối đủ bốn cặp từ hai Bình (2, 5) tới hai Chi (3, 6). Cả bốn dòng trùng tên hai đầu. Ban đầu 6 → 1 bị chặn. Gỡ riêng 2 → 6 rồi mở lại còn 1 → 2, 2 → 3, 5 → 3, 5 → 6. Thử 6 → 5 vẫn bị chặn. Giờ nối ngược 6 → 2 thành công, mở lại thấy đúng cặp mới. Thử 3 → 5 vẫn bị từ chối. Không có cặp bị gỡ nhầm hay dấu vết đường cũ gây chặn sai.

Hồi quy lưu. Mô phỏng setItem ném QuotaExceededError khi gỡ cặp, thêm người, nối cặp và đổi tên. Cả bốn lần đều báo chưa lưu, cây và bản ghi vẫn khớp bản trước lỗi. Trong tiến trình mới gỡ lại được. Các bài bản hỏng, phiên bản lạ, tên chứa dấu HTML và 4.096 đồ thị đều qua. Chưa phát hiện lỗi cần trả lại trong phạm vi thử.

MVP đạt các phép thử chức năng bằng dữ liệu giả trong môi trường trên. Chromium hệ thống thiếu tệp thực thi, Playwright chưa có trình duyệt. Các kết quả mở lại dưới đây kiểm chứng qua DOM mới và tệp lưu Node. Cần thử trực tiếp theo README.md để xác nhận bố cục, hướng mũi tên thực tế, bàn phím và độ bền khi mở lại cùng địa chỉ và hồ sơ trình duyệt. Chưa có quan sát người dùng hay chấp thuận của khách. Cần cho người thử tự chép mã và sửa nhánh theo bộ thẻ để biết họ có phân biệt đúng hai An mà không cần trợ giúp. Không dùng dữ liệu thật hoặc công bố.

### QC.business

AC-7, AC-8. Từ An 1 → Bình 2 → Chi 3, Hà 5 → Chi 3 và An 4 rời, gỡ đúng dòng Hà 5 → Chi 3 rồi mở lại. JSON, đường SVG theo mã và danh sách cùng còn đúng 1 → 2 và 2 → 3. Chi 3 chỉ còn cha/mẹ mã 2. An 4 và Hà 5 đều rời. Nếu giữ 5 → 3 thay cho 2 → 3 thì vẫn đủ năm người, hai cặp nhưng sai cha/mẹ của Chi. Phép đối chiếu từng cặp loại được kết quả sai đó.

### QC.results

- AC-1 PASS Trang tiếng Việt rỗng có hướng dẫn và cảnh báo mất dữ liệu giả lưu tại máy. Tên trắng không ghi. “ An ” tạo đúng An mã 1.
- AC-2 PASS Mở lại thấy An 1, Bình 2, Chi 3, An 4 trên bốn thẻ và cả hai ô chọn, cùng mã trong bản lưu.
- AC-3 PASS Mở lại thấy đúng 1 → 2 → 3 theo thứ tự ba hàng và hai dòng, 4 rời.
- AC-4 PASS Nối 2 → 2 báo phải khác người, 2 → 3 báo đã có. Mở lại giữ hai cặp, chọn được cặp mới.
- AC-5 PASS Nối 3 → 1 báo vòng, mở lại còn hai cặp. Đổi sang 3 → 4 rồi mở lại thấy 1 → 2 → 3 → 4 với hai An riêng.
- AC-6 PASS Tên trắng bị chặn và vẫn là Bình. Đổi thành Bảo, mở lại đúng mã 2 giữa 1 và 3, vẫn bốn người.
- AC-7 PASS Thêm Hà 5 → Chi 3 rồi mở lại đúng 1 → 2, 2 → 3 và 5 → 3. Không phát sinh quan hệ giữa 2 và 5.
- AC-8 PASS Gỡ 3 → 4 rồi mở lại còn bốn người, 4 rời, 1 → 2 → 3. Nối 2 → 4 rồi mở lại thấy 2 có đúng hai con 3, 4 và 3 → 4 đã mất.
- AC-9 PASS Lỗi ghi khi gỡ 2 → 3 báo chưa lưu. Mở lại đủ hai cặp cũ. Gỡ lại thành công, mở lại còn đúng 1 → 2 với bốn người.

## Kiểm chứng

LINKEDOM_PATH=../../test-runtime/linkedom.mjs node --test tests/*.test.mjs — PASS 14/14 (7 quy tắc và lưu, 1 vét cạn 4.096 đồ thị, 6 giao diện bằng DOM mô phỏng). Python ThreadingHTTPServer và urlopen trên 127.0.0.1:8000 — PASS 7/7 tệp HTTP 200 đúng nội dung và kiểu. git diff --check — PASS. QC chạy lại bộ trên — PASS 14/14. QC chạy ThreadingHTTPServer ở 127.0.0.1:8000 — PASS 7/7 tệp đúng mã 200, MIME và nội dung. LinkeDOM với node --experimental-webstorage --localstorage-file=<tệp thử> --input-type=module — PASS 9/9 và 12/12 bước bằng các tiến trình riêng. Chưa chạy được trình duyệt thật.

## Kiến trúc

updated: docs/agile/architecture/overview.md ghi điểm vào, định dạng phiên bản 1 trong khóa gia-pha.ban-thu, nguyên tắc lưu và hiển thị cặp theo mã.

Mức kiểm tra áp dụng: STANDARD

Mốc: MVP · Vai trò: QC

## Business Review

PASS · sa · 2026-12-26T05:18:36Z · Một người có thể lập cây giả từ thẻ, sửa đúng cặp theo mã và đối chiếu lại từng nhánh sau khi mở lại hoặc gặp lỗi ghi.

---
Task `mvp` · branch `feature/mvp` → `main`
