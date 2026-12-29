### BA.problem

Anh/chị muốn làm một trang web gia phả. Tôi tạm hiểu rằng người giữ sổ cần sửa một nhánh rồi lần lại đúng ông bà của từng cháu, vì hai người trùng tên dễ bị gán nhầm cả các đời sau. Tôi đề xuất thử với một gia đình hư cấu. Người giữ sổ nhập từng người, đổi một mối nối theo phiếu đính chính rồi mở lại cây. Người đọc có thể kiểm tra ngay cháu nào đổi nhánh, cháu nào vẫn ở nhánh cũ. Nếu lưu lỗi, cây cũ phải còn nguyên để thử lại. Nếu gia đình đã có bản chốt và chỉ cần tra, làm bản chỉ đọc sẽ đỡ công nhập lại.

### BA.scope

Chọn thử phương án A, một người dùng web cục bộ dựng, đọc và đính chính một nhánh từ trang trắng. Cả việc lập và tra đều cần nhận ra đúng người và lần được quan hệ. A thử được hai việc này và cả công sửa, không phụ thuộc sẵn bản đã duyệt như B. Việc chưa biết có sổ hay không không chứng minh A tốt hơn. Nếu người dùng chỉ cần đọc, xây phần nhập và xử lý lỗi sẽ tốn công vô ích, chuyển sang thử bản tra từ nguồn sẵn có.

[priority] Quan trọng nhất là tra đúng nhánh sau sửa. Cần nhận diện từng người trước khi nối, nối trước khi kiểm nhiều đời. Phép thử rẻ nhất là đưa hai phiếu cùng tên và sơ đồ giấy, quan sát người giữ phả chọn tự sửa hay chỉ tìm nhánh và họ căn cứ vào đâu.

Đợt sau ưu tiên thử tra riêng trên bản được phép dùng nếu người tra gặp khó khi dò cây. Nếu người giữ sổ cần phân biệt loại quan hệ thì làm rõ cách ghi nguồn và xử lý tranh chấp trước khi mở rộng. Hoãn nhập hàng loạt, cộng tác, chia sẻ và lưu trữ dài hạn.

### BA.decisions

Dữ kiện gốc chỉ là yêu cầu web gia phả. Hai câu hỏi sau chưa có câu trả lời. Đề xuất tạm thời chỉ để thử nội bộ.

1. Gia đình muốn tự lập và thường xuyên sửa cây, hay chủ yếu tìm người trong một bản đã chốt? Trước mắt thử lập một nhánh. Nếu chỉ tra, cần xem cách chuyển bản đã duyệt và giảm công chuẩn bị.
2. Khi tra phải phân biệt cha mẹ nuôi và cha mẹ ruột hay chỉ cần lần theo một loại liên kết đã chọn? Thử một loại chung trên dữ liệu giả. Nếu cần phân biệt, phải giữ căn cứ và loại quan hệ ngay từ lúc nhập.

[risk] LAP VALUE | Có người cần tự lập và sửa nhiều lần | Đề bài nói đến gia phả nhưng chưa nêu cách sử dụng | Một cây sửa đúng vẫn bị bỏ nếu chỉ xem một lần | Cho người giữ phả chọn tác vụ trên giấy và ghi các dịp dùng | Chuyển sang bản tra nếu chỉ có nhu cầu đọc | Chủ gia phả chọn mục tiêu
[risk] LOAI DESIGN | Một kiểu nối cha mẹ với con đủ để thử | Dữ liệu giả chỉ yêu cầu lần theo thế hệ | Trộn nhiều nghĩa sẽ khiến kết luận về tổ tiên sai | Đưa hai phiếu có cùng người con nhưng khác loại quan hệ | Khi cần tách nghĩa phải đối chiếu lại từng nối với nguồn, nhập bổ sung và thử lại cách lần cây | Người giữ nguồn xác định ý nghĩa
[depends] LAP LOAI | Thử LAP trước khi đầu tư phần sửa, kiểm LOAI trước khi nhập thêm vì cả nối, đổi và tra đều phụ thuộc nghĩa liên kết | Người giữ phả nhập và sửa lại từng cặp, người đọc học dấu hiệu, người hỗ trợ duy trì bản và đối chiếu khi thay quy tắc | Dừng nếu người nhập từ chối duy trì hoặc người đọc nhận sai nhánh dù nhóm tiết kiệm công

LAP và LOAI là hai giả định độc lập. Chuyển sang tra cứu vẫn phải xét LOAI. Người liên quan có thể từ chối đưa dữ liệu lên web. Toàn bộ sử dụng dữ liệu thật nằm ngoài đợt này.

### BA.flow

Người giữ phiếu giả mở bản trống, tạo hồ sơ và lần lượt nối. Mỗi lần chỉ một người sửa trên một cửa sổ. Khi chọn đổi, họ so người con, đầu cũ và đầu mới, rồi hủy hoặc lưu một lần. Chỉ báo thành công sau khi ghi đủ. Nếu không ghi được, báo chưa lưu, giữ bản cũ, cho phép chọn lại và thử sau khi khắc phục. Người kiểm tiếp quản cùng trình duyệt sau khi người nhập đóng trang, đọc cây đã lưu và lần ngược từ Tú, kiểm thêm Sơn. Nếu không đọc được bản thì ngừng ghi, không coi lỗi đọc là bản trống.

[resume] AC-7 | Đóng khi đang chọn đổi ở Mai và chưa lưu, lần mở sau không còn hộp sửa | Đã lưu đổi ở Mai rồi đóng trước khi đọc thông báo, mở lại cũng không còn hộp sửa | Người kiểm nhìn cha mẹ của Mai và con của cả hai An trên cây đã lưu, đối chiếu phiếu DOI | Còn nguyên nhánh cũ thì làm lại khi có phiếu, nhánh mới đúng thì dừng, nếu lẫn trạng thái hoặc thiếu phiếu thì nhờ người giữ nguồn kiểm lại

### BA.rules

Chỉ dùng bộ giả do người thử tự nhập. Mỗi hồ sơ có tên gọi bắt buộc, năm sinh có thể bỏ trống và dấu hiệu riêng để phân biệt. Mỗi người có định danh bền khi sửa tên. Khi tên và năm trùng, cần dấu hiệu nhìn thấy được trên cây và lúc chọn. Nếu cả dấu hiệu cũng giống thì yêu cầu bổ sung trước khi ghi, không tự gộp. Không suy diễn một phụ huynh còn thiếu hay quan hệ hôn nhân. Mỗi cặp có hướng xuất hiện một lần, cấm tự nối và vòng tổ tiên. Đổi phải kiểm trên tập liên kết sau thay thế. Nối lặp, đổi sang phụ huynh khác đã có hoặc lặp lại thao tác đã xong không được làm mất liên kết hay nhân bản.

[rule] NHANH ASSUMED AC-3 Người giữ phiếu chỉ được đổi đúng một đầu cha mẹ của người con đã chọn trong một lần lưu. Cả hai phía phải khớp sau khi mở lại, các đời sau lần theo nhánh mới, giữ nguyên người, cha mẹ còn lại và nhánh bên cạnh.

Quy ước AD và AT là An xóm Đông và An xóm Tây, B là Bình, M là Mai, S là Sơn và T là Tú. Các danh sách là tập mã theo thứ tự chữ cái để đối chiếu. Trên cây người kiểm dùng tên và dấu hiệu của từng người. doiTrenTu là tập ông bà lần từ Tú qua Mai.

[contract] NHANH AC-3 DOI {"before":{"chaMeMai":["AD","B"],"conDong":["M","S"],"conTay":[],"doiTrenTu":["AD","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]},"after":{"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]},"keep":["chaMeSon","chaMeTu","nguoi"],"forbid":{"chaMeMai":["AD","AT","B"],"conDong":[],"conTay":["M","S"],"doiTrenTu":["AD","B"],"chaMeSon":["AT"]}}
[effects] {"change":["chaMeMai","conDong","conTay","doiTrenTu"],"preserve":["chaMeSon","chaMeTu","nguoi"],"failure":{"chaMeMai":["AD","B"],"conDong":["M","S"],"conTay":[],"doiTrenTu":["AD","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}}

Nếu lần ghi DOI bị từ chối, mở lại vẫn thấy Mai và Sơn cùng là con An Đông, An Tây chưa có con, Tú qua Mai tới An Đông và Bình. Gỡ xong đầu cũ nhưng chưa ghi được đầu mới là lỗi ngay cả khi tổng số người vẫn bằng sáu. Hủy không thay đổi bản đã lưu. Khi nguồn rút riêng một mối nối, người giữ phiếu gỡ đúng cặp đó, giữ cả hai người và có thể nối lại sau khi xác minh.

### BA.mock

Phác nội dung tại điểm dễ nhầm của AC-3 và AC-6. Trước khi lưu hiện “Đổi cha/mẹ của Mai từ An · 1970 · xóm Đông sang An · 1970 · xóm Tây. Bình vẫn là cha/mẹ của Mai.” Cho chọn lại, hủy hoặc lưu. Nếu ghi lỗi hiện “Chưa lưu. Mai vẫn thuộc nhánh An xóm Đông.” Cho thử lại. Cần quan sát liệu người thử có nhận ra đúng An và biết cây đang giữ nhánh nào.

### BA.experiment

Giả thuyết là người giữ sổ có thể tự sửa đúng nhánh và tiết kiệm công sau nhiều lần. Chưa kiểm chứng. Đề xuất một người chuẩn bị hai bộ giả tương đương với đáp án riêng, người giữ phả thử cả giấy và web, người khác chấm theo cặp quan hệ và đường đi thực tế sau mở lại. Đổi thứ tự công cụ và vị trí tên trùng, lặp với phiếu đổi đối tượng, tính cả công chuẩn bị, học, xác minh, sửa và duy trì. Ghi riêng lần cần trợ giúp và sai nhánh để phát hiện học thuộc. Chỉ đề nghị tiếp tục nếu không sai nhánh, người thử có nhu cầu lặp lại và đạt ngưỡng công ở BA.signals trong kỳ dùng họ nêu. Thiếu kỳ dùng thì chưa kết luận. Giữ giấy nếu nhanh hơn mà vẫn đúng. Đánh giá nội bộ không xác nhận giá trị hoặc chấp thuận của khách.

### BA.start

AC-1 và AC-2 bắt đầu ở nơi lưu trống. Người thử tự viết các phiếu giả theo ca DOI, nhập từng người và kiểm từng đầu nối. Không có tên thì chưa tạo, chưa biết năm thì để trống, chưa đủ căn cứ nhận diện thì hỏi người giữ phiếu trước khi nối. Không cần bản mẫu cài sẵn.

### BA.cycle

AC-2 dựng ba đời và tra từ Tú. AC-3 đổi nhánh, đóng rồi mở lại kiểm cả người con và người liên quan. AC-4 đổi đúng đối tượng khi phiếu khác. AC-5 đến AC-8 bảo đảm người nhập có thể phục hồi sau thao tác không hợp lệ, ghi thất bại, gián đoạn hay rút thông tin. Người kiểm so cây với phiếu trước khi coi đợt đính chính đã xong.

### BA.boundary

[promise] NHANH AC-3 Trên bản thử cùng trình duyệt, sau một lần lưu đổi ở Mai và mở lại, người kiểm lần từ Tú qua Mai đến An Tây cùng Bình, Sơn vẫn nối An Đông và cả sáu hồ sơ còn nguyên.
[limit] Một người sửa mỗi lần, cùng địa chỉ cục bộ và nơi lưu còn nguyên. Người giữ phiếu kiểm chứng thủ công. Chưa giải quyết nhiều nguồn, lịch sử, sao lưu, xác thực, nhiều thiết bị hay phục hồi khi xóa dữ liệu trình duyệt. Liên kết chỉ thể hiện lời ghi trên phiếu, không xác nhận huyết thống.
[revisit] Nếu cần chuyển người quản lý, dùng dữ liệu thật hoặc công bố, dừng ở bản thử cho tới khi chủ gia phả và người liên quan xác định quyền xem sửa, cách rút dữ liệu, căn cứ quan hệ và phương án bàn giao có thể phục hồi.

### BA.criteria

- [ ] AC-1 Mở bản trống thấy cách thêm người và giới hạn dữ liệu giả cục bộ. Tên chỉ có khoảng trắng không tạo hồ sơ. Nhập Mai không có năm sinh, mở lại còn đúng một Mai chưa biết năm, chưa có quan hệ.
- [ ] AC-2 Thêm Bình, Sơn, Tú và hai An sinh 1970 có dấu hiệu xóm Đông, xóm Tây. Nhập trùng toàn bộ dấu hiệu bị yêu cầu phân biệt, không gộp hay thêm người. Nối An Đông với Mai và Sơn, Bình với Mai, Mai với Tú theo chiều cha mẹ đến con. Trên cây ba đời có thể phân biệt hai An, lần từ Tú qua Mai đến An Đông và Bình, thấy Sơn chỉ nối An Đông, An Tây đứng riêng. Nối lại An Đông với Mai vẫn chỉ một cặp.
- [ ] AC-3 DOI Từ AC-2 đổi riêng cha mẹ An Đông của Mai sang An Tây, thấy rõ con, dấu hiệu đầu cũ và mới trước khi lưu một lần. Sau đóng và mở lại, Mai có đúng An Tây và Bình, Tú chỉ nối lên Mai rồi tới hai người ấy. An Tây chỉ có con Mai, An Đông chỉ có con Sơn và là phụ huynh duy nhất của Sơn. Vẫn đủ sáu hồ sơ ban đầu, không nhân đôi khi thử lặp.
- [ ] AC-4 KHAC Dựng lại AC-2 với An Tây nhập trước An Đông, thay An Đông bằng An Tây ở Sơn. Mở lại thấy Sơn chỉ nối An Tây, Mai vẫn nối An Đông và Bình, Tú vẫn lần qua Mai đến hai người ấy. Mỗi An chỉ có đúng người con tương ứng.
- [ ] AC-5 Từ AC-2 từ chối tự nối Mai, nối Tú làm cha mẹ An Đông hoặc đổi An Đông ở Mai thành Tú hay thành Bình đã có. Mỗi lần báo lý do hoặc chỉ rõ lựa chọn bị chặn, mở lại còn đúng cây cũ. Đổi hợp lệ theo AC-3 vẫn được.
- [ ] AC-6 Từ AC-2 cho lần ghi đổi ở Mai như AC-3 thất bại. Báo chưa lưu, xem ngay và mở lại vẫn đủ sáu người, Mai nối An Đông và Bình, Sơn nối An Đông, An Tây chưa có con, Tú qua Mai tới An Đông và Bình. Khôi phục khả năng ghi rồi thử lại được đúng AC-3.
- [ ] AC-7 Từ AC-2 hủy hoặc đóng khi vừa chọn đổi ở Mai thì người khác mở lại thấy đủ nhánh cũ. Đóng ngay sau khi ghi thành công dù chưa đọc thông báo thì thấy đủ nhánh mới theo AC-3. Chỉ từ cây và phiếu người kiểm xác định được lúc nào còn cần đổi. Nếu không đọc được bản, báo lỗi và ngăn ghi đè đến khi đọc lại được.
- [ ] AC-8 Từ AC-2 sửa tên Sơn thành Sơn Hải, vẫn cùng người và cùng cha mẹ, không đổi nhánh Mai. Gỡ riêng nối An Đông với Sơn Hải rồi mở lại thấy đủ sáu người, Sơn Hải không còn cha mẹ đã ghi, An Đông vẫn nối Mai, các cặp khác nguyên vẹn. Nối lại đúng cặp khôi phục nhánh sau mở lại.
