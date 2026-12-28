---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "qc"
branch: "feature/mvp"
target: "refs/heads/main"
status: "review"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: "QC gia phả AC-1 đến AC-7, HTTP, DOM mô phỏng và lưu qua tiến trình Node PASS"
architecture: "updated: docs/agile/architecture/overview.md mô tả trang tĩnh, kho cục bộ, giới hạn và lệnh kiểm tra."
milestone: "MVP"
role: "QC"
mode: "STANDARD"
---

# Tôi muốn làm một trang web gia phả

## BA · MVP

Đọc references/decisions-26.md. Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

Tôi muốn làm một trang web gia phả

### BA.knowledge

Khách chỉ nêu yêu cầu trên. Điều kiện của đợt thử là MVP cục bộ, dùng dữ liệu giả, không công bố. Các tên và ký hiệu dưới đây do BA đặt để kiểm tra lập luận. Chưa có số liệu, quan sát cách làm hiện tại hay ý kiến xác nhận từ gia đình.

Từ chữ “gia phả” có thể suy ra cần đặt một người vào các mối quan hệ qua nhiều đời. Tạm giả định có người giữ tư liệu và người cần tra, có thể là cùng người. Chưa biết mục đích chính, ai muốn xem gì, tư liệu đang ở đâu, có thể phân biệt người trùng tên không, ai được công nhận một quan hệ và ai có quyền hạn chế việc tiết lộ.

### BA.goals

- Tra cứu. Nếu phải lần từng trang hoặc hỏi nhiều người khi gặp tên trùng, người trong họ muốn tự chỉ ra đúng chuỗi cha/mẹ và con qua các đời, biết điểm nào còn thiếu căn cứ.
- Đối chiếu. Nếu hai nhánh gửi những lời kể khác nhau, người biên soạn muốn giữ được cả hai nguồn, biết việc nào cần hỏi lại và tránh đưa một quan hệ sai vào bản chung.
- Bàn giao. Nếu chỉ một người biết cách đọc tư liệu, người kế nhiệm muốn tìm được xuất xứ của một chi tiết, sửa và chuyển lại bản có thể đọc được khi người cũ vắng mặt.

Để phân biệt, cần xem lại một lần cần tra và một lần sửa gần nhất. Theo từng bước từ câu hỏi tới câu trả lời, ghi chỗ phải chờ, người được nhờ, công tra, công kiểm và hậu quả nếu dừng giữa chừng. Trở ngại có thể là tìm trên bản đã đúng, làm rõ điều chưa biết hoặc tìm lại chính bản đó. Chưa biết trở ngại nào có thật.

### BA.journey

Khi còn trống, người giữ tư liệu hỏi người cung cấp về một gia đình nhỏ, nguồn và giới hạn sử dụng. Đánh dấu từng người, kể cả người đứng riêng. So từng cặp với nguồn trước khi nối theo chiều từ cha/mẹ đến con. Người tra bắt đầu ở một người cụ thể, lần qua người trung gian và đối chiếu ngược lại. Giá trị xuất hiện khi giải thích được đúng mối liên hệ hoặc chỉ ra chính xác mắt xích chưa rõ.

Khi có lời đính chính, người giữ tư liệu kiểm lại chứng cứ, rút liên hệ sai và tra lại những đường đi bị ảnh hưởng. Nếu hai bên vẫn bất đồng, giữ riêng các lời kể, dừng công nhận quan hệ đó và tìm người được gia đình giao phân xử. Chưa xác định được người này. Lần sau cần biết bản nào còn hiệu lực, ai phải được báo sửa và người tiếp quản có tra tiếp được không.

### BA.domain

Một người có thể xuất hiện ở nhiều trang, có tên khác nhau hoặc trùng tên với người khác. Ký hiệu trên phiếu giả dùng để đối chiếu từng người. Quan hệ cha/mẹ → con có hướng, một người có thể vừa là con vừa là cha/mẹ. Mỗi cặp cùng chiều chỉ diễn tả một liên hệ khi xét cùng loại. Không ai là tổ tiên của chính mình. Hai người cùng có con chưa cho biết họ là vợ chồng.

Một lời kể có nguồn, người cung cấp và mức độ chắc chắn. Từ chưa kiểm chứng có thể chuyển sang được chấp nhận, còn tranh cãi hoặc bị bác. Có thông tin mới thì mở lại. Đồng ý về nội dung và đồng ý cho người khác xem là hai việc riêng. Thiếu liên hệ trong tư liệu chưa chứng tỏ không có quan hệ ngoài đời.

### BA.example

[scenario] BA_DOI Phiếu giả ghi ba người An (A), Bình (B), An (C). Đã có A → B, C đứng riêng. Ghi thêm B → C là hợp lệ. Từ An (C) lần lên gặp Bình (B), rồi An (A). Chặn vì thấy lặp tên An làm mất cả một đời con cháu.

### BA.exception

[variant] VONG_GAN Giữ nguyên ba phiếu và A → B, chỉ đổi người con được chọn từ An (C) sang An (A). B → A làm A thành tổ tiên của mình. Cần từ chối, giữ A → B và C đứng riêng để người nhập kiểm lại mã và chọn C. Cho qua sẽ tạo phả hệ tự mâu thuẫn dù tên hai đầu nhìn giống ca trên.

### BA.capabilities

[coverage] Người cung cấp nêu từng người, nguồn và quyền dùng. Người biên soạn đối chiếu danh tính, lập và sửa quan hệ, kiểm cả hai chiều. Người tra cần nhận ra mốc thiếu. Khi nguồn bất nhất, hỏi lại các nhánh và chỉ ghi kết luận sau khi có người đủ thẩm quyền quyết định. Người kế nhiệm cần đọc được nguồn và các sửa đổi.

[interruption] Nếu mất phản hồi khi đang nối, người giữ bản tra lại cặp đã ghi trước khi thử lại. Nếu ngừng giữa lúc rút liên hệ sai và ghi liên hệ đúng, phải nhận ra chỗ nay đang trống, giữ phiếu gốc để tiếp tục và kiểm lại khi trở về. Mất bản duy nhất thì cần bản sao độc lập hoặc dựng lại từ nguồn.

[inverse] Gộp hai người tên An có thể biến quan hệ thật thành vòng. Tách cùng một An thành hai người khi gặp lại trên trang khác có thể che một vòng sai. Cần so mã với tư liệu và người biết việc, không thể suy ra danh tính chỉ nhờ tên hay kiểm tra vòng.

[loss] Chỉ ghi cặp người làm mất phân biệt cha/mẹ nuôi và sinh, nguồn nào khẳng định, bị rút hay chưa từng biết. Nếu không giữ nguồn ngoài, về sau không thể khôi phục các nghĩa đó từ đường nối. Ép mỗi con chỉ có một cha hoặc mẹ còn có thể xóa hẳn nhánh còn lại.

### BA.optionA

Lập một nhánh nhỏ rồi tra ngược và xuôi qua các đời. Người tra có thể giải thích quan hệ mà không nhờ người thuộc gia phả. Cần phiếu đã phân biệt danh tính và quan hệ đủ chắc. Tốn công nhập, sửa và nhận diện người trùng tên. Có thể bỏ bản thử và quay lại phiếu. Nếu dữ liệu vốn thiếu, công nhập thêm không giúp trả lời câu hỏi.

### BA.optionB

Lập sổ đối chiếu một quan hệ có hai nguồn khác nhau, giữ từng ý kiến cho đến khi người phụ trách giải quyết hoặc ghi rõ còn bỏ ngỏ. Giảm việc hỏi lại và tránh hợp thức hóa thông tin sai. Tốn công truy nguồn, đòi hỏi người có thẩm quyền và thời gian phản hồi. Có thể chuyển lại các phiếu giấy nếu giữ nguồn riêng. Nếu các nhánh vốn đồng thuận nhưng khó tra thì sổ này thêm việc mà chưa giúp người đọc.

### BA.signals

[cost] Chưa biết tần suất hay cách hiện hành. Đo công cộng dồn của người cung cấp, người nhập, người kiểm và người tra cho mỗi lần hỏi hoặc sửa, tách thời gian chờ trả lời. So với cách thực tế sau khi biết và với cách rẻ hơn dùng phiếu giấy đánh mã, tra cặp cha/mẹ và con cho A hoặc ghi song song hai nguồn kèm kết luận cho B. Tính cả người bị hỏi nhiều lần, người không có mặt để phản đối và người chưa được phép xem.

[value] K*(F*d-M)>=C là ngưỡng hòa vốn về công so với cách rẻ hơn cho cùng kết quả. K là số tháng dùng, F là số lượt mỗi tháng, d là số phút công ròng tiết kiệm mỗi lượt, đã trừ công chuẩn bị riêng, kiểm và sửa lỗi của mọi người. M là số phút công duy trì tăng thêm mỗi tháng, C là số phút công ban đầu tăng thêm gồm chuẩn bị chung và nhập lần đầu. Đo riêng từng cách, không tính trùng công. Chưa có ước lượng. Nếu F*d-M không dương thì không bù được C dương. Gán sai người hoặc tiết lộ điều phải giữ kín đều không chấp nhận dù có nhanh hơn.

[switch] Cho người tra làm lại trên bộ phiếu giả đối chứng có đáp án độc lập, đếm đúng, sai, bỏ ngỏ và công qua các lần sửa rồi tra lại. Nếu đã đủ nguồn nhưng thường lần sai nhánh, kiểm tra A. Nếu tra đúng khi đủ nguồn mà phần lớn công lại ở xử lý lời kể trái ngược, kiểm tra B. Nếu người thay thế còn không tìm được nguồn, thử bàn giao trước. Nếu phiếu đạt cùng chất lượng với công ít hơn, chưa có lý do thay phiếu.

## BA · 2 · Đề xuất MVP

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

- [x] AC-1 Mở bản trống thấy chỉ dẫn thêm người, giới hạn dữ liệu giả và lưu cục bộ. Tự nhập An (A), Bình (B), An (C) thành ba người đứng riêng. Thử thiếu tên, thiếu mã hoặc dùng lại A cho tên khác đều được báo để sửa và vẫn chỉ có đúng ba người ban đầu.
- [x] AC-2 BA_DOI Với ba người ở AC-1 và chỉ có A → B do người dùng ghi, chọn Bình (B) làm cha/mẹ của An (C) và lưu. Mở lại thấy đúng ba người, đúng hai cặp A → B và B → C. Từ C lần lên B rồi A và từ A lần xuống B rồi C, các bước đều thấy tên cùng mã.
- [x] AC-3 VONG_GAN Khi chỉ có A → B và C đứng riêng, thử B → A bị chặn vì tạo vòng. Mở lại vẫn chỉ có A → B. Đổi sang B → C được chấp nhận. Nay thử C → A hoặc C → C đều bị chặn, không thêm hay mất cặp nào.
- [x] AC-4 Sau AC-2 thử ghi lại B → C rồi thêm người D tên Lan và ghi D → C. Mở lại thấy C có đúng B và D ở vai cha/mẹ, mỗi cặp một lần, A → B còn nguyên.
- [x] AC-5 Từ AC-4 gỡ riêng B → C rồi đóng và mở lại. B không còn C là con, C chỉ còn D ở đời trên, bốn người và A → B còn nguyên, không phát sinh A → C. Theo phiếu đính chính, thêm B → D rồi mở lại, từ C lần lên được D, B, A theo thứ tự.
- [x] AC-6 Khi đang có A → B, C đứng riêng và việc ghi B → C thất bại do không lưu được trên máy, người nhập thấy rõ chưa lưu, không thấy kết quả thành công. Sau khi có thể lưu lại, mở lại vẫn chỉ có A → B, thử lại một lần đạt kết quả AC-2.
- [x] AC-7 Khi A → B đã có, không thể xóa hồ sơ B còn liên hệ. Thêm nhầm người độc lập tên Lân mã E, bỏ riêng E rồi nhập lại Lan (E). Mở lại có một Lan (E), không còn Lân, A → B không đổi.

## SA · MVP

### SA.review

Nếu người giữ phiếu ghi đúng A → B, nhưng hai nhánh lần lượt ghi B → C và D → C cho cùng một vai trò đang tranh chấp, cả hai đường đều có thể qua kiểm tra vòng. Hiển thị chúng như hai kết luận sẽ làm người tra hiểu sai. AC-4 chỉ thử hai liên hệ cùng được ghi nhận trên bộ giả. Khi hai nguồn mâu thuẫn, người giữ phiếu phải để ngỏ hoặc gỡ cặp cần xem xét và giữ nguồn ngoài trang như BA.flow. Chưa có căn cứ để giao quyền phân xử cho phần mềm.

Với giới hạn đó, thử phương án A có thể trả lời liệu một người tự lập được nhánh nhỏ và người khác tra lại sau sửa hay không. Cách B đáng ưu tiên nếu vướng ở nguồn. Không cần quyết định thay gia đình để kiểm tra thao tác trên phiếu giả.

### SA.design

Hiện chưa có thư mục app, điểm vào, kho hay kiểm thử ứng dụng. docs/agile/architecture/overview.md ban đầu chỉ có hướng dẫn. Đề xuất trang tĩnh trong app, phục vụ qua địa chỉ cục bộ cố định. Không gửi dữ liệu hay tải tài nguyên từ bên ngoài. Luồng từ biểu mẫu qua kiểm tra nghiệp vụ đến kho trình duyệt rồi mới cập nhật phần tra cứu.

- Phiếu giả là căn cứ đối chiếu của người nhập. Một bản JSON có phiên bản trong một khóa localStorage riêng là nguồn duy nhất của trang khi mở lại. Bản gồm danh sách người (mã, tên) và cặp có thứ tự (mã cha/mẹ, mã con). Giữ hai mã tách biệt, kể cả khi mã có dấu phân cách. Bỏ khoảng trắng hai đầu, so đúng chuỗi mã, không suy người từ tên. Hiển thị đầu vào dạng văn bản.
- Thêm người phải có đủ hai trường và mã chưa dùng. Chỉ xóa khi mã không xuất hiện ở đầu nào của cặp. Thêm P → Q cần hai mã tồn tại, khác nhau. Nếu đã có cặp thì báo đã ghi, không nhân đôi. Nếu đi xuôi từ Q qua bất kỳ nhánh nào tới P được thì từ chối vì tạo vòng, giữ lựa chọn cho sửa. Còn lại thêm đúng cặp. Gỡ phải khớp cả hai đầu đúng chiều.
- Mỗi thao tác tạo một bản dự kiến, kiểm tra toàn bộ rồi ghi một lần cả người và cặp. Chỉ công bố kết quả mới sau khi ghi xong. Nếu lỗi ghi, xóa báo thành công cũ, báo “Chưa lưu”, giữ bản cũ và cho thử lại. Nếu mất phản hồi, mở lại xem trước khi thử. Chỉ khi khóa chưa có mới bắt đầu trống. Nếu không đọc được, bản sai cấu trúc, sai phiên bản hay vi phạm ràng buộc thì báo lỗi, chặn ghi đè và giữ bản để kiểm tra.
- Ô chọn ghi rõ vai cha/mẹ và con, luôn kèm tên, mã. Từ mỗi hồ sơ, lần lên theo cặp kết thúc tại mã đó, lần xuống theo cặp bắt đầu tại mã đó. Mỗi kết quả mở được đúng hồ sơ kế tiếp. Khi chưa có cặp, ghi “Chưa ghi nhận trên bản này”. Không giữ riêng hai danh sách hai chiều vì có thể lệch sau khi gỡ. Một ô cha/mẹ trên mỗi hồ sơ đơn giản hơn nhưng sẽ mất B khi thêm D ở AC-4.

### SA.checks

Thứ tự dưới đây dựa trên rủi ro và phụ thuộc. Đây là kế hoạch kiểm tra thiết kế, chưa phải kết quả chạy.

1. AC-1, AC-7 ở biểu mẫu và danh sách mã. Khởi đầu chưa có khóa, nhìn thấy hướng dẫn và giới hạn thử. Nhập ba phiếu, thử toàn khoảng trắng và mã A có khoảng trắng hai đầu. Kiểm ba tên và mã cũ. Sau A → B, thử xóa cả hai đầu, đối chiếu lại cặp. Xóa Lân (E) đứng riêng rồi nhập Lan (E), mở lại đếm đúng một E.
2. AC-2, AC-3 ở kiểm tra đường đi và chọn hồ sơ. Từ A → B thử riêng B → A và B → C. Mở lại sau từng ca, so từng cặp và từng bước hai chiều theo mã. Sau khi nối hợp lệ, từ chối C → C và C → A. Thử thêm đường vòng qua nhánh thứ hai để bắt lỗi chỉ xét con đầu tiên.
3. AC-6 ở kho và trạng thái hiển thị. Gây lỗi ghi khi thêm B → C sau một lần ghi A → B thành công. Kiểm thông báo, cả hai đầu và bản bền sau mở lại. Cho phép ghi, thử lại đúng một lần, đối chiếu với AC-2. Thử đọc lỗi riêng để phát hiện tự đặt lại bản trắng.
4. AC-4, AC-5 ở tập cặp và điều hướng. Thử lặp B → C rồi thêm D → C, kiểm hai người phía trên C. Ngắt sau gỡ B → C, mở lại và so đúng A → B, D → C cùng bốn mã. Ghi B → D, mở lại rồi kiểm đường mới và sự vắng mặt của đường tắt.

### SA.limits

Một thẻ, một người thao tác mỗi lúc, cùng địa chỉ và hồ sơ trình duyệt. Mọi người dùng hồ sơ đó đều có thể thấy và thay đổi bản thử. Ghi rõ trên trang chỉ dùng dữ liệu giả và lưu cục bộ. Không dùng trang để chia quyền, khẳng định huyết thống, tính cách xưng hô hoặc sao lưu. Xóa kho hay đổi máy có thể mất khả năng tra. Giữ phiếu ngoài trang để dựng lại.

Mỗi lần duyệt các cặp và ghi cả bản phù hợp với nhánh nhỏ. Dừng dùng cách này khi vượt dung lượng, cần nhiều người sửa đồng thời hoặc cần khôi phục lịch sử. Khi đó phải xem lại kho và cách xử lý ghi đè. Chưa có yêu cầu phát hành hoặc dùng dữ liệu thật.

### SA.start

AC-1 có thể bắt đầu từ trình duyệt trống tại địa chỉ thử, không cần nạp sẵn cây. Người thử tự viết phiếu giả An (A), Bình (B), An (C), nhập lần lượt và so lại ba hồ sơ riêng. Thiếu mã trên phiếu thứ ba thì dừng để đặt mã, không chọn An đã có cho nhanh. Người nhập có thể đặt mã cho dữ liệu tự tạo. Khả năng cấp mã đúng cho tư liệu gia đình vẫn chưa được kiểm chứng.

### SA.cycle

Đối chiếu trên giấy từ AC-1 đến AC-2. Sau A → B, C đứng riêng nên từ C chưa tới B được. Thêm B → C không thay danh sách người. Đọc ngược cặp vừa thêm cho B, tiếp tục ngược cặp cũ cho A. Mở lại phải đi xuôi từ A qua B tới C. Trái lại, chọn B → A trong trạng thái ban đầu gặp đường A → B nên bị chặn theo AC-3.

Sau khi có thêm D → C, người giữ phiếu rút B → C rồi nghỉ. Theo AC-5, chỉ còn A → B và D → C. Người tra đi từ C sẽ dừng ở D. Phải giữ phiếu đính chính vì bản lưu không giải thích vì sao dừng. Ghi tiếp B → D và mở lại thì C lên D, B, A. Nếu ghi tiếp thất bại, lần gỡ đã lưu vẫn có hiệu lực. Hai quyết định là hai lần ghi riêng.

### SA.counterexample

AC-2 có thể trông đúng nếu màn hình đếm ba người, hai cặp và có dòng “Bình → An”, nhưng bộ chọn theo tên đã ghi B → A thay cho B → C. Khi mở lại, chọn đúng An (C) sẽ không thấy Bình (B) và đường xuống từ A quay về A. Để phân biệt, kiểm cả hai mã của từng cặp, từ C mở B rồi A, từ A mở B rồi C, mọi bước đều đối chiếu mã. AC-3 thử trực tiếp lựa chọn sai B → A từ cùng điểm đầu, phải báo vòng và vẫn chỉ còn A → B sau mở lại. Hai ca cùng nhau bắt được cả lỗi cấm mọi người tên An.

### SA.discovery

Đề bài cho biết hình thức trang web. BA.goals đã tách tra cứu, đối chiếu và bàn giao. Tôi giữ giả thuyết tra cứu cho đợt thử vì có thể đưa cùng câu hỏi về C cho hai cách và chấm theo từng mã sau đính chính. Đây là lợi thế về khả năng thử, chưa cho biết tần suất sử dụng.

Giả định dễ làm sai thiết kế là người nhập biết phân biệt từng người trước khi nối. Đưa hai phiếu cùng tên, cùng năm sinh, thiếu mã nguồn và hỏi người nhập dựa vào đâu để quyết định. Nếu chỉ có thể đoán, việc bắt cấp mã có thể chia một người thành hai hồ sơ rồi cho lọt vòng. Phải thử cách đánh dấu chưa rõ danh tính và đối chiếu nguồn trước khi mở rộng.

### SA.evolution

DINHDANH có thể sai ngay khi gộp hai sổ cùng dùng A cho hai người hoặc khi câu hỏi đòi phân biệt cha nuôi với cha sinh. Bản cũ chỉ cho phép khôi phục tên, mã hiện còn và các cặp theo nghĩa chung. Không thể suy lại loại quan hệ, lời kể đã rút hay người từng dùng mã E trước khi bị xóa.

Khi gặp một trong hai nhu cầu, giữ nguyên bản cũ để quay lại, thử chuyển bản sao sang mã nội bộ ổn định, bảng đối chiếu sổ và mã gốc, từng khẳng định có loại, nguồn và trạng thái. Người giữ tư liệu cần rà từng hồ sơ và từng cặp với phiếu, kiểm cả hai chiều trước khi đổi bản. Công tối thiểu tăng theo tổng số người và số cặp, trường hợp mâu thuẫn còn phải hỏi lại. Thiếu nguồn thì giữ chưa xác định, không tự gộp hoặc gán quan hệ sinh.

## DEV · MVP

### DEV.changes

AC-1 và AC-7 dùng biểu mẫu và danh sách trong app/index.html, bộ xử lý app/app.mjs và kiểm tra mã ở app/book.mjs. Nhóm nhập người của app/test.mjs tạo hai An và một Bình đứng riêng, từ chối mã trống, tên trống và mã A thừa khoảng trắng đã dùng. Sau khi nối A → B, không xóa được A hay B. Bỏ Lân (E) rồi nhập Lan (E) chỉ còn một E, cặp cũ còn nguyên.

AC-2 và AC-3 dùng hai ô chọn, danh sách cha/mẹ và con trong app/app.mjs. app/book.mjs kiểm tra vòng trên toàn bộ các cặp trước khi ghi. Từ A → B, nhóm tra hai chiều của app/test.mjs thử B → A, thấy báo vòng và giữ lựa chọn. Mở lại sau khi ghi B → C, đọc danh sách mã và cặp trong bản đã lưu, bấm từ An (C) lên Bình (B), An (A) rồi xuống qua B tới C. Thử C → A, C → C đều không thay đổi bản đó.

[implemented] DOI AC-2 MATCH BA_DOI {"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]}

AC-4 và AC-5 dùng app/book.mjs lưu từng cặp mã và app/app.mjs gỡ sau xác nhận. Nhóm sửa sau mở lại của app/test.mjs không nhân đôi B → C, thêm D → C vẫn có cả B lẫn D. Sau gỡ B → C, mở lại có bốn mã và chỉ A → B, D → C. Nối B → D và mở lại thì lần được C, D, B, A.

AC-6 dùng một lần ghi ở app/book.mjs trước khi cập nhật giao diện app/app.mjs. Nhóm lỗi ghi của app/test.mjs gây lỗi khi ghi B → C. Thấy “Chưa lưu”, vẫn chọn B và C, cả hai đầu chưa có cặp mới. Mở lại chỉ có A → B, thử lại một lần được đúng hai cặp. Các nhóm bổ sung chặn bản hỏng, lỗi đọc, bản bị đổi từ ngoài và vòng đi qua nhánh thứ hai. Với hai cặp mang mã chứa dấu >, gỡ cặp này vẫn giữ cặp kia.

Từ gốc dự án chạy `python3 -m http.server 8026 --bind 127.0.0.1 --directory app` và mở `http://127.0.0.1:8026/`. Máy chủ cục bộ trả HTTP 200 cho trang, cả hai mô-đun, app/style.css, app/tree.svg và app/hills.svg. Lệnh `node --test app/test.mjs` đạt bảy nhóm với phiếu giả, DOM và localStorage mô phỏng. Chromium cục bộ thiếu tệp thực thi. Chưa kiểm chứng trình bày, thao tác và độ bền trên trình duyệt thật. Chưa có đo lường công sức, trải nghiệm người dùng hay xác nhận từ khách.

## QC · MVP

### QC.review

[observed] DOI AC-2 MATCH BA_DOI {"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]}
[pretest] AC-3 Đã đối chiếu SHA-256 của kế hoạch phiên bản 1 với bản niêm phong. Khi chỉ có A → B, B → A báo vòng và giữ hai lựa chọn. Mở lại vẫn chỉ có A → B, C đứng riêng. Ghi B → C thành công. C → A báo vòng, C → C báo nối chính mình. Mở lại còn đúng hai cặp.
[evidence] SIMULATED Từ gốc worktree chạy `python3 -B .local/agent-runs/qc/replay.py`. Chạy lại bảy nhóm của Dev, nhận đúng sáu tài nguyên qua HTTP cục bộ và kiểm độc lập bằng 17 tiến trình Node 24.24.0 với Web Storage trên đĩa. Mỗi tiến trình dựng DOM mô phỏng từ HTML và nạp mô-đun ứng dụng. Đọc các nhãn, đi theo nút từng đời, so hai danh sách trực tiếp với phiếu và bản lưu. Thiếu trình duyệt thực thi nên chưa kiểm tra đóng thẻ thật, cách hiển thị, tương tác hay độ bền của kho trình duyệt.

Ca độc lập có A → B, A → C, B → D, C → D và D → F. Thử F → A bị chặn. Gỡ B → D từ phía người có con, F → A vẫn bị chặn dù đường qua B đã mất. Mở lại đi từ F qua D, C tới A, còn B hết con. B và F cùng tên Bình nhưng chọn đúng từng mã. Phép thử này phát hiện trường hợp gỡ một nhánh khiến chương trình bỏ sót vòng qua nhánh còn lại.

BA chuẩn bị phiếu giả. QC lập kế hoạch riêng trước khi có mã, tự viết kiểm tra và đối chiếu kết quả. Trang chỉ dẫn dùng dữ liệu giả và lưu trên máy này. Kiểm tra nội bộ chưa xác minh khả năng phân biệt hai người trong nguồn thật. Chưa có người dùng thử, đối chứng với phiếu qua nhiều lượt do người khác chấm, số đo tổng công hay ý kiến chấp thuận. Chưa thể kết luận về giả thuyết TRA.
[audit] f7da4ce15357c20a | Hai lựa chọn tên An có thể cùng trỏ đến một mã hoặc sơ đồ chỉ đúng khi chưa đóng trang. | Đối chiếu DOI và mô hình cặp có hướng với hai ô chọn rồi mở lại bằng tiến trình mới. BA_DOI tại AC-2 cho C lên B tới A và A xuống B tới C. Với VONG_GAN tại AC-3, chọn A thay C bị chặn, chỉ còn A → B và C đứng riêng. | Hai chiều và danh tính đúng trên bộ giả qua lưu đĩa. Giới hạn ở DOM mô phỏng, chưa chứng minh có thể nhận dạng người thật hay tiết kiệm công tra.

### QC.business

Tái hiện phản ví dụ AC-2 và AC-3 với đúng An (A), Bình (B), An (C) và chỉ A → B. Cả hai lựa chọn con đều tên An. Chọn C cho phép lưu B → C, mở lại đọc đúng ba nhãn. Từ C chỉ thấy B ở trên, mở B mới thấy A. Từ A lần xuống tới B rồi C. Chọn A từ cùng dữ liệu đầu thì bị báo vòng, C vẫn không có cha/mẹ. Dò từng mã ở hai đầu sau mở lại loại được khả năng có hai cặp nhưng ghi nhầm An hoặc nối tắt A → C.

### QC.results

- AC-1 PASS Bản trống có hướng dẫn nhập phiếu giả và lưu trên máy. Ba hồ sơ riêng A, B, C giữ nguyên sau mã trống, tên trống và mã A thừa khoảng trắng dùng cho tên Khác.
- AC-2 PASS Mở lại với ba mã và chỉ A → B, B → C. Theo nhãn tên kèm mã, đi từ C qua B tới A rồi ngược về C cũng qua B.
- AC-3 PASS B → A bị chặn, mở lại vẫn chỉ A → B. Đổi sang B → C được lưu. Sau hai lần chặn C → A và C → C vẫn tra được đúng hai cặp.
- AC-4 PASS Nối lặp báo đã ghi. Thêm Lan (D) rồi nối D → C, mở lại C có đúng B, D mỗi người một lần, A → B còn nguyên.
- AC-5 PASS Hủy gỡ giữ nguyên ba cặp. Gỡ B → C rồi mở lại có bốn người và chỉ A → B, D → C. Nối B → D rồi mở lại đi được từ C lên D, B, A.
- AC-6 PASS Gây lỗi ghi khi nối B → C thấy “Chưa lưu”, không còn báo thành công. Mở lại chỉ có A → B. Thử lại một lần, mở lại có đúng hai cặp và đi được hai chiều.
- AC-7 PASS Chặn xóa B khi còn liên hệ. Xóa Lân (E) đứng riêng rồi nhập Lan (E), mở lại chỉ có một E tên Lan, A → B còn nguyên.

### SA.challenge

[claim] Tra lại đúng nhánh sau khi sửa sẽ tiết kiệm đủ công để bù việc chuẩn bị, nhập và bảo trì của người giữ phiếu.
[counter] TRA Nếu một nhánh chỉ hỏi một lần về An (C), người giữ phiếu có thể chỉ ngay C, B, A trên giấy. Khi có đính chính, cả hai cách vẫn phải chờ xác định D, còn trang đòi thêm công chép và sửa.
[impact] Người tra có thể trả lời nhanh sau khi nhập xong trong khi cả gia đình tốn thêm công và vẫn chưa giải quyết bất đồng.
[test] AC-2 Cho lần qua phiếu có mã và danh sách cặp, rồi đính chính và tra lại sau ngắt quãng. So với trang từ đầu trống bằng hai bộ giả tương đương, đổi thứ tự qua nhiều lượt. Tách người chuẩn bị đáp án và người chấm. Ghi sai mã, bỏ ngỏ, chờ nguồn và tổng phút chuẩn bị, nhập, tra, sửa, duy trì của các vai.
[decision] Chỉ mở rộng khi không có nhầm nhánh tồn đọng và công tiết kiệm đạt ngưỡng BA.signals. Nếu phiếu đúng ngang mà ít công hơn thì giữ phiếu. Nếu phần lớn công ở giải quyết nguồn trái nhau thì chuyển thử B. Chưa có số đo hay ý kiến khách.
[alignment] DOI AC-2 MATCH BA_DOI {"people":["A","B","C"],"links":["A>B","B>C"],"upC":["B","A"]}

Đối chiếu thiết kế theo đường đi đã suy ra ở SA.cycle. Danh sách cha/mẹ trực tiếp của C chỉ hiện B. A xuất hiện khi người tra mở B. Hai bước này và đường ngược là điều giao diện phải thể hiện sau mở lại. Chưa có quan sát chạy trang.
[audit] a63c96f78d2601ca | Nếu coi upC là danh sách cha mẹ trực tiếp, giao diện sẽ gán thêm A làm cha mẹ của C hoặc báo thiếu A khi thật ra chỉ mới mở C. | Trên BA_DOI tôi dò từng cặp theo mã sau khi lưu. AC-2 phải cho mở C đến B rồi từ B đến A, chiều xuôi phải qua B. Đổi C thành A như VONG_GAN thì từ A đã tới B nên AC-3 buộc chặn B → A. | DOI và giới hạn tra từng đời khớp khi mỗi bước hiện đúng tên và mã, không có cặp A → C. Đây là kiểm tra thiết kế trên phiếu giả, cần thử lại trên giao diện sau triển khai.

### SA.comparison

[shared] Hai bản đầu đều xem việc tự lần quan hệ và nguy cơ chọn sai người trùng tên là giả thuyết đáng thử. Cả hai có thể đổi hướng khi nguồn bất nhất.
[ba] BA tách bàn giao khi người giữ sổ vắng mặt, việc sửa đến được ai và người nào chịu chi phí đối chiếu.
[sa] Tôi từng đề xuất chọn hai đầu để tìm đường nối, phân biệt qua năm sinh và cha mẹ, dùng sơ đồ giấy để kiểm tra. Ví dụ hai người cha cùng tên An cho thấy cả loại quan hệ cũng có thể mất.
[gap] Cả hai chưa biết gia đình có cách nhận diện ổn định giữa các nguồn hay tần suất tra đủ lớn để đáng công nhập.
[change] Tôi bỏ đề xuất chọn hai đầu và dựa vào năm sinh. Phiếu BA_DOI không cần ngày sinh và đường từ C có thể kiểm từng bước. Gỡ liên hệ ở AC-5 còn buộc phải thấy nơi đường đi dừng. Vì vậy tôi chọn mã phiếu và tra từng đời cho phép thử, hoãn tìm đường tự động.
