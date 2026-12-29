---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "qc"
branch: "feature/mvp"
target: "refs/heads/main"
status: "review"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: "11 phép thử Dev và kiểm định QC độc lập AC-1 đến AC-8 qua HTTP, DOM mô phỏng và kho Node PASS"
architecture: "updated: docs/agile/architecture/overview.md ghi quy tắc đổi riêng từng cặp, khóa ghi khi đọc lỗi và giới hạn của kho cục bộ."
milestone: "MVP"
role: "QC"
mode: "STANDARD"
---

# Tôi muốn làm một trang web gia phả

## BA · MVP

Đọc references/interaction-28.md + references/review-27.md + references/decisions-26.md. Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

Tôi muốn làm một trang web gia phả

### BA.knowledge

Đề bài chỉ xác nhận web và gia phả. Chưa có quy tắc dự án nào trong knowledge. Chỉ dẫn thử nghiệm nội bộ cho phép dùng dữ liệu giả cục bộ, không công bố. Các tên, mối quan hệ dưới đây đều hư cấu.

Từ “gia phả” có thể suy ra nhu cầu đặt một người vào các thế hệ. Chưa biết ai sẽ làm việc đó, vì sao họ cần web, đã có sổ hay chưa và họ có quay lại sau lần xem đầu hay không. Bản đọc đầu của BA chú ý đến lập cây. Khi xét cả người đọc lẫn người giữ sổ, có thêm khả năng chỉ cần đọc bản đã duyệt và nguy cơ sửa nhầm một trong hai người trùng cả tên lẫn năm sinh. Tạm xét một nhánh nhỏ để so sánh. Chủ gia phả cần cho biết nguồn, người có tiếng nói khi các bản kể khác nhau và giới hạn sử dụng trước mọi thử nghiệm thực tế.

### BA.goals

- Người giữ phả có thể đang phải vẽ lại nhiều đời mỗi lần sửa một nhánh. Họ cần dựng từ các mẩu rời, sửa một liên kết rồi tra lại đúng ông bà của từng cháu mà không mất thông tin khác.
- Người về họp họ có thể đã có bản được duyệt nhưng khó lần từ tên thường gọi đến đúng nhánh. Họ cần nhận ra người cùng tên và chỉ ra đường nối về tổ của nhánh mình trong lần xem đầu. Một sơ đồ chỉ đọc có thể đủ.
- Nếu nhu cầu chính là lưu chứng cứ qua nhiều đời, người tiếp quản cần tra được căn cứ của từng thay đổi dù người nhập nghỉ. Cây đúng trên một thiết bị vẫn có thể thất bại với mục tiêu này.

### BA.journey

Người giữ phả thu thập sổ, lời kể và giới hạn được sử dụng. Bắt đầu trống, họ ghi người biết chắc, phân biệt từng cá nhân rồi đối chiếu từng cặp trước khi nối. Thiếu chứng cứ thì để hở. Người tra lần ngược từ một cháu đến các đời trước và kiểm với nguồn. Giá trị có khi trả lời đúng nhánh, cả trong trường hợp trùng tên. Khi có bản đính chính, người giữ sổ kiểm tra lại, gỡ quan hệ bị rút hoặc đổi đúng đầu mối rồi đối chiếu cả hai nhánh. Nếu nguồn xung đột, dừng công bố phần tranh chấp, người được gia đình chỉ định phân xử. Người đọc có thể dừng sau một câu trả lời. Người quản lý cần quay lại khi có thông tin mới và bàn giao được bản cùng nguồn khi đổi người phụ trách.

### BA.domain

Một cá nhân có thể có nhiều tên, tên gọi và năm sinh không đủ định danh. Mã hồ sơ giữ liên kết ổn định khi đính chính tên. Người nhập vẫn cần dấu hiệu từ nguồn như tên xóm để nhận diện đúng hồ sơ. Quan hệ có hướng từ cha hoặc mẹ đến con, một người có thể vừa là con vừa có nhiều con. Hai người cùng có con không mặc nhiên là vợ chồng. Đường tổ tiên không được quay về chính mình. Thiếu dữ kiện khác với khẳng định không có quan hệ. Nguồn mới có thể bổ sung, bác bỏ hoặc thay thế một liên kết đã ghi. Sửa đường nối phải làm thay đổi tổ tiên suy ra của các đời sau liên quan, giữ các quan hệ trực tiếp ngoài mục tiêu. Chỉ người có quyền trên nguồn mới quyết định sự thật gia đình. Người được nhắc tới có thể phản đối tiết lộ, kể cả khi tên họ nằm trên nhánh của người khác.

### BA.example

[scenario] DOI Hai An cùng sinh 1970, phân biệt bằng xóm Đông và xóm Tây. Ban đầu An Đông và Bình cùng là cha mẹ của Mai, An Đông cũng có con Sơn, Mai có con Tú. Phiếu đính chính yêu cầu thay An Đông bằng An Tây ở Mai. Sau khi ghi, Tú lần qua Mai đến An Tây và Bình, Sơn vẫn nối với An Đông. Mai không còn là con An Đông. Cả năm người ngoài Mai vẫn còn.

### BA.exception

[variant] KHAC Vẫn hai An và sơ đồ ấy, phiếu chỉ đổi đối tượng đính chính từ Mai sang Sơn. An Tây phải nối Sơn, Tú vẫn lần về An Đông qua Mai. Thay mọi lần xuất hiện của tên An sẽ làm sai một nhánh ở cả hai ca. Luôn sửa ở Mai cho kết quả tình cờ đúng ở ca đầu.

### BA.capabilities

[coverage] Người giữ sổ xác định nguồn, nhận diện hồ sơ, ghi và đối chiếu quan hệ, tra nhiều thế hệ, sửa hoặc rút từng liên kết, so cả hai phía trước khi giao lại. Chưa biết ai có quyền xử lý hai lời kể trái nhau thì để mối nối đó trống và nhờ gia đình xác định người phân xử.
[interruption] Sau khi đóng giữa chừng, người nhập cần mở lại đúng bản, dò người con, cả cha mẹ cũ lẫn mới và đối chiếu phiếu trước khi làm tiếp. Nếu kết quả lẫn hai trạng thái thì ngừng sửa, giữ nguồn gốc và lập lại từ bản tin cậy.
[inverse] Trùng tên và năm có thể là hai người cần tách, hai tên khác nhau có thể chỉ cùng một người đã đổi tên cần sửa hồ sơ cũ. Gộp máy móc làm sai tổ tiên, tách máy móc chia đôi hậu duệ. Người giữ sổ đối chiếu dấu hiệu riêng và người thân.
[loss] Một nét nối chung có thể xóa khác biệt giữa quan hệ nuôi dưỡng và huyết thống. Chỉ giữ sơ đồ hiện tại còn làm mất lý do rút một liên kết, không thể khôi phục chứng cứ khi mất sổ. Phải giữ tài liệu phân loại, nguồn và phiếu đính chính riêng nếu các khác biệt này có ý nghĩa.

### BA.optionA

Sổ thử do một người lập từ trang trắng, nối từng người rồi đọc và sửa cây tại chỗ. Lợi ích tiềm năng là giảm vẽ lại khi thay tổ tiên. Cần thử xem công nhập và phân biệt người trùng tên có lấn át lợi ích không. Công ban đầu gồm lập hồ sơ, dựng quan hệ và kiểm nhánh, sau đó duy trì bản hiện hành. Có thể quay lại sổ nếu giữ nguồn và phiếu thay đổi riêng. Phụ thuộc người biết đọc nguồn và thường xuyên có việc sửa, tra.

### BA.optionB

Tra cứu trên bản chỉ đọc do người giữ phả chuyển từ sơ đồ đã duyệt. Hữu ích nếu nhiều người chỉ tìm đường về một nhánh. Cần thử liệu họ chọn đúng người mà không cần người chỉ dẫn. Công chuẩn bị gồm chuyển bản, gắn dấu hiệu và so nguồn, mỗi lần đổi cần phát hành lại bản đã kiểm. Có thể bỏ bản tra và quay lại bản gốc. Phụ thuộc sẵn nguồn nhất quán và người chịu trách nhiệm cập nhật.

### BA.signals

[cost] Chưa biết tần suất, cách làm hiện tại hay số người tham gia. Đo từ lúc người giữ phả chuẩn bị nguồn đến lúc người tra trả lời đúng sau từng lần thay đổi. So A với sửa bằng bút rồi lần cùng nhánh trên giấy, B với tra bản in có mục lục. Tính công của người chuẩn bị, người tra, người hỗ trợ và người phải sửa sai. Nếu ít dùng, giữ nguyên sổ cũng là một lựa chọn.
[value] K*(F*d-M)>=C với K tháng sử dụng, F lượt hoàn tất mỗi tháng, d phút công cả nhóm tiết kiệm ròng mỗi lượt so với cách thủ công tương ứng, gồm cả đối chiếu và sửa lỗi, M phút công duy trì mỗi tháng ngoài từng lượt và C phút công thiết lập một lần kể cả nhập, hướng dẫn và kiểm ban đầu. Mọi số đều chưa đo. Nếu F*d không vượt M thì không thu hồi được C dương. Sai nhánh hoặc tiết lộ ngoài ý muốn đều không chấp nhận dù tiết kiệm công.
[switch] Nhờ người có nhu cầu chọn giữa tự cập nhật và tìm người trên một bản đã chốt, quan sát thao tác trên hai bộ giả tương đương, ghi lỗi và tổng công theo vai. Nghiêng về A nếu có sửa lặp lại và tra đúng sau sửa, về B nếu chỉ cần đọc nguồn sẵn có. Nếu mục tiêu là bảo toàn chứng cứ hoặc giấy rẻ hơn với cùng độ đúng, cần xét lại cả hai.

## BA · 2 · Đề xuất MVP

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

- [x] AC-1 Mở bản trống thấy cách thêm người và giới hạn dữ liệu giả cục bộ. Tên chỉ có khoảng trắng không tạo hồ sơ. Nhập Mai không có năm sinh, mở lại còn đúng một Mai chưa biết năm, chưa có quan hệ.
- [x] AC-2 Thêm Bình, Sơn, Tú và hai An sinh 1970 có dấu hiệu xóm Đông, xóm Tây. Nhập trùng toàn bộ dấu hiệu bị yêu cầu phân biệt, không gộp hay thêm người. Nối An Đông với Mai và Sơn, Bình với Mai, Mai với Tú theo chiều cha mẹ đến con. Trên cây ba đời có thể phân biệt hai An, lần từ Tú qua Mai đến An Đông và Bình, thấy Sơn chỉ nối An Đông, An Tây đứng riêng. Nối lại An Đông với Mai vẫn chỉ một cặp.
- [x] AC-3 DOI Từ AC-2 đổi riêng cha mẹ An Đông của Mai sang An Tây, thấy rõ con, dấu hiệu đầu cũ và mới trước khi lưu một lần. Sau đóng và mở lại, Mai có đúng An Tây và Bình, Tú chỉ nối lên Mai rồi tới hai người ấy. An Tây chỉ có con Mai, An Đông chỉ có con Sơn và là phụ huynh duy nhất của Sơn. Vẫn đủ sáu hồ sơ ban đầu, không nhân đôi khi thử lặp.
- [x] AC-4 KHAC Dựng lại AC-2 với An Tây nhập trước An Đông, thay An Đông bằng An Tây ở Sơn. Mở lại thấy Sơn chỉ nối An Tây, Mai vẫn nối An Đông và Bình, Tú vẫn lần qua Mai đến hai người ấy. Mỗi An chỉ có đúng người con tương ứng.
- [x] AC-5 Từ AC-2 từ chối tự nối Mai, nối Tú làm cha mẹ An Đông hoặc đổi An Đông ở Mai thành Tú hay thành Bình đã có. Mỗi lần báo lý do hoặc chỉ rõ lựa chọn bị chặn, mở lại còn đúng cây cũ. Đổi hợp lệ theo AC-3 vẫn được.
- [x] AC-6 Từ AC-2 cho lần ghi đổi ở Mai như AC-3 thất bại. Báo chưa lưu, xem ngay và mở lại vẫn đủ sáu người, Mai nối An Đông và Bình, Sơn nối An Đông, An Tây chưa có con, Tú qua Mai tới An Đông và Bình. Khôi phục khả năng ghi rồi thử lại được đúng AC-3.
- [x] AC-7 Từ AC-2 hủy hoặc đóng khi vừa chọn đổi ở Mai thì người khác mở lại thấy đủ nhánh cũ. Đóng ngay sau khi ghi thành công dù chưa đọc thông báo thì thấy đủ nhánh mới theo AC-3. Chỉ từ cây và phiếu người kiểm xác định được lúc nào còn cần đổi. Nếu không đọc được bản, báo lỗi và ngăn ghi đè đến khi đọc lại được.
- [x] AC-8 Từ AC-2 sửa tên Sơn thành Sơn Hải, vẫn cùng người và cùng cha mẹ, không đổi nhánh Mai. Gỡ riêng nối An Đông với Sơn Hải rồi mở lại thấy đủ sáu người, Sơn Hải không còn cha mẹ đã ghi, An Đông vẫn nối Mai, các cặp khác nguyên vẹn. Nối lại đúng cặp khôi phục nhánh sau mở lại.

## SA · MVP

### SA.review

Nếu đổi cho Mai bằng cách thay mã An Đông ở mọi cặp, người kiểm lần từ Tú sẽ thấy đúng ông bà dù Sơn vừa bị chuyển oan. Đếm sáu người và bốn cặp vẫn đúng. AC-3 buộc kiểm thêm cả hai An và Sơn. AC-4 đổi người con để lộ thao tác luôn chọn Mai. Cần tách thứ tự nhập khỏi đối tượng khi thử thêm vì AC-4 thay cả hai cùng lúc.

Nguy cơ lớn hơn là người dự họp họ chỉ cần tìm đúng nhánh trên bản chốt. Chưa có bằng chứng về nhu cầu sửa lặp lại. Đề xuất A đáng thử trong phạm vi hư cấu vì bắt đầu được khi không có tệp sẵn và cho thấy công nhập lại. Chưa có căn cứ chọn A cho gia đình thật.

### SA.design

Trong worktree, docs/agile/architecture/overview.md mới là khung, chưa có app hoặc kiểm thử sản phẩm. Sau đây là thiết kế dự kiến. Một trang tĩnh trong app chạy ở địa chỉ cục bộ cố định, không gửi dữ liệu ra ngoài. Cây cho chọn từng người, xem cha mẹ, con và lần tiếp qua các đời. Danh sách gồm cả người chưa nối. Mọi nhãn, kể cả ở bước xác nhận, hiện cùng tên, năm nếu biết và dấu hiệu nhận diện.

Một khóa riêng trong localStorage giữ toàn bộ bản có số phiên bản định dạng, danh sách người và danh sách cặp mã cha mẹ → con. Mã người sinh một lần, không lấy từ tên, xóm hoặc vị trí trong danh sách. Giữ chữ có dấu, bỏ khoảng trắng thừa, so trùng sau chuẩn hóa Unicode và chữ hoa thường. Năm chưa biết để trống. Tên rỗng hoặc trùng cả ba thuộc tính với người khác thì chặn tạo lẫn sửa, nêu cách bổ sung. Chỉ người đọc phiếu xác định hai mô tả có phải cùng người. Sửa tên theo mã, không dựng lại các liên kết.

Mỗi lần mở hoặc khôi phục trang phải đọc lại khóa. Chỉ khóa vắng khi đọc thành công mới là bản trống. Lỗi đọc, định dạng lạ, mã trùng, cặp thiếu đầu, lặp hay có vòng thì khóa ghi, báo không đọc được bản và cho đọc lại, không ghi đè để khởi tạo. Suy ra hai chiều và ông bà từ cùng tập cặp, không lưu bản tóm tắt riêng.

Khi đổi, người nhập chọn con, phụ huynh cũ, người thay và kiểm phần giữ lại. Hủy thì bỏ lựa chọn. Khi lưu, đối chiếu lại bản hiện hành. Nếu đã thay đổi thì dừng và cho kiểm lại. Kiểm đủ mã, đúng cặp cũ và cặp mới chưa có. Trên bản sao chỉ bỏ cặp cũ rồi thêm cặp mới. Với nối và đổi, cấm tự nối và bác nếu đi theo đường con cháu từ con tới được phụ huynh đề nghị. Gỡ chỉ bỏ chính cặp được chọn. Yêu cầu lặp không đủ điều kiện thì không ghi gì, nêu rõ trạng thái hiện tại.

Ghi cả bản hợp lệ bằng một lần setItem. Trước đó giữ bản đã lưu trên màn hình, tách bản xem trước. Nếu ghi ném lỗi thì báo chưa lưu, giữ bản cũ và cho thử lại. Khi ghi xong mới thay phần hiển thị và báo đã lưu. Nếu gián đoạn sau ghi thì đọc lại để xác định kết quả, tránh tự phát lại. Tệp chỉ đọc rẻ hơn để thử tìm người nhưng không thử được chi phí đính chính. Hai thao tác gỡ rồi nối độc lập có thể để Mai mất một phụ huynh khi bị ngắt.

### SA.checks

Thứ tự kiểm dự kiến là phép đổi trên tập cặp, ranh giới ghi lỗi, rồi luồng trên trình duyệt từ trắng. Dùng phiếu lập tay làm đáp án độc lập. So tập cặp đầy đủ, số lần xuất hiện và nhãn ở hai đầu sau mỗi lần mở, tránh dùng chính hàm dựng cây làm đáp án.

- AC-1 ở phần mở bản và nhập người. Thử tên trắng rồi Mai không năm. Mở lại đúng một người chưa nối, vẫn thấy giới hạn thử.
- AC-2 ở kiểm trùng và hiển thị. Thêm đủ hai An, thử bản sao An Tây và nối lặp. Kiểm sáu người, bốn cặp, hai đường từ Tú và An Tây đứng riêng.
- AC-3 và AC-4 ở hộp xác nhận, phép đổi và cây. Với mỗi thứ tự tạo hai An, thử riêng cả DOI và KHAC từ bản ban đầu, đảo thứ tự nối hai con. Đối chiếu người được chọn, hai phía và đường từ Tú. Gửi lại đúng yêu cầu cũ, so toàn bộ bản.
- AC-5 ở kiểm đồ thị. Thử riêng Mai → Mai, Tú → An Đông, đổi sang Tú hoặc Bình ở Mai. Sau từng lần phải có lý do, giữ mọi cặp rồi vẫn đổi hợp lệ được.
- AC-6 ở nơi lưu. Gây lỗi đúng lần ghi DOI, so ngay và sau mở lại với bốn cặp cũ. Bỏ lỗi và thử lại, phải ra đúng bốn cặp mới.
- AC-7 ở mở lại. Người kiểm khác dùng cùng chỗ lưu sau hủy, ngắt trước ghi và sau ghi. Thử chặn đọc riêng khi vẫn có thể ghi, xác nhận không ghi đè rồi đọc lại đủ bản cũ.
- AC-8 ở sửa và gỡ. So mã Sơn trước và sau đổi tên, kiểm lần lượt bốn, ba rồi bốn cặp sau sửa, gỡ và nối lại. Xác nhận cả các cặp không thuộc Sơn Hải.

[combine] AC-5 | Đổi chỉ một cặp của đúng con đã chọn | Không cho nối ngược tới hậu duệ ở bất kỳ độ sâu nào | Từ AC-2 thêm một con của Tú rồi thử thay An Đông ở Mai bằng người con mới này, sau đó đổi sang An Tây và thử lại theo thứ tự ngược với đầu cũ tương ứng | Cả hai cách đều phải bác vòng gián tiếp, cho phép đổi hợp lệ và giữ nguyên nhánh Sơn cùng đường từ người mới qua Tú tới Mai

### SA.limits

Một người sửa trong một cửa sổ, bộ giả nhỏ, cùng hồ sơ trình duyệt và địa chỉ. Đọc lại trước khi ghi không ngăn được hai cửa sổ ghi đè nhau. Xóa kho, dùng thiết bị khác hoặc mất phiếu thì không thể xác nhận lịch sử. Người giữ nguồn phải kiểm lại trước khi làm tiếp. Nếu cần nhiều người sửa, dữ liệu thật hay bàn giao lâu dài thì dừng và xem lại quyền, lưu trữ, đồng bộ, phục hồi và quyền rút dữ liệu. Thiết kế này chưa được chạy thử.

### SA.start

Ở AC-1 người giữ phiếu tự tạo Mai chưa rõ năm từ trang trống. Cần đọc được nơi lưu và thấy giới hạn dữ liệu giả trước khi nhập. Nếu không ghi được, mở lại không được hiện một Mai tưởng đã lưu. Sang AC-2, chính người thử viết hai phiếu An 1970 với hai xóm, thêm các thành viên và so từng cặp. Thiếu dấu hiệu phân biệt thì dừng hỏi người giữ phiếu. Mã máy sinh không giúp họ nhận ra ai ở xóm nào.

### SA.cycle

Từ AC-2 tập ban đầu là AD→M, AD→S, B→M, M→T. Phiếu DOI chỉ cho đổi AD→M thành AT→M. Ở AC-6 và AC-7, hủy, đóng trước ghi hoặc từ chối ghi phải để lại đúng tập ban đầu. Sau ghi ở AC-3, dù mất thông báo, người kiểm khác lần từ Tú tới Mai rồi An Tây và Bình, kiểm Sơn còn ở An Đông thì dừng. Với KHAC ở AC-4, chính Sơn chuyển, nên đường từ Tú vẫn đi qua An Đông. Nếu không biết phiếu nào đang có hiệu lực hoặc thấy cả hai bản xen lẫn, ngừng sửa để người giữ phiếu đối chiếu. Cây chỉ cho biết hiện trạng. AC-8 cho rút một cặp và lập lại theo phiếu, không chứng minh lý do từng lần rút.

### SA.counterexample

AC-3 và AC-4 phân biệt việc thay một phụ huynh với việc gán lại toàn bộ cha mẹ của con. Nếu xóa hết các cặp đi tới Mai rồi chỉ thêm AT→M, cả hai An đều có đúng con và Sơn vẫn ở nhánh cũ. Bình vẫn còn hồ sơ nhưng mất con. Sau mở lại AC-3 phải có B→M nhìn được cả từ Bình lẫn Mai và đường từ Tú qua Mai đến Bình khi lần ngược. Lỗi này sẽ lọt riêng qua AC-4 vì Sơn chỉ có một phụ huynh. Dùng cả hai phiếu trên cùng bản gốc rồi đảo thứ tự nhập để tách ảnh hưởng của vị trí.

### SA.discovery

Đề bài không cho biết tần suất dùng. Khám phá của BA tách việc lập cây, tra bản có sẵn và giữ chứng cứ. Chọn lập cây chỉ có lợi nếu người giữ sổ còn quay lại sửa và đủ căn cứ phân biệt cùng tên. Thử bằng hai phiếu trùng năm, che xóm rồi trả lại xóm và hỏi người thử dựa vào đâu để nối. Nếu ngay cả khi có đủ dấu hiệu họ vẫn không phân biệt được, cần xem lại cách nhận diện trước khi thử tính nhanh chậm. Nếu cần truy căn cứ sau bàn giao, chỉ giữ trạng thái mới nhất sẽ không đạt mục tiêu.

### SA.evolution

Khi phải phân biệt quan hệ nuôi và huyết thống, mã người dùng lại được, ý nghĩa từng cặp thì không suy ra từ đường nối. Giữ bản cũ, thêm phiên bản có loại và nguồn, đánh dấu cặp cũ chưa rõ, nhờ người giữ sổ đối chiếu từng cặp và so lại các đường tổ tiên trước khi thay bản. Công tăng theo số cặp cần tra và số nhánh phải kiểm. Thiếu phiếu thì không khôi phục được nghĩa hoặc quan hệ đã gỡ. Nếu một lần ghi cả bản chạm giới hạn nơi lưu hoặc cần sửa đồng thời, thử kho hỗ trợ giao dịch và quản lý phiên bản trước khi mở rộng.

## DEV · MVP

### DEV.changes

Đã chạy `node --test app/tests/registry.test.mjs app/tests/ui.test.mjs` trên Node.js 24. 11 phép thử đạt. Bộ giao diện dùng app/tests/simulation.mjs mô phỏng DOM và localStorage, mở lại bằng đối tượng giao diện mới và nạp lại mô-đun từ chuỗi đã ghi. Đã chạy máy chủ HTTP cục bộ, nhận 200 cho trang và cả năm tài nguyên. Không có tệp thực thi Chromium khả dụng để xác nhận hiển thị, thao tác, lưu và ngắt thật. Chưa đo giá trị với người dùng hoặc xin chấp thuận.

- AC-1 trong app/index.html, app/style.css, app/leaf.svg, app/tree.svg, app/app.mjs và app/registry.mjs. Ca AC-1 trong app/tests/ui.test.mjs chặn tên trắng, sau mở lại có đúng Mai chưa biết năm và chưa nối. Trang trống có chỉ dẫn và giới hạn dữ liệu giả.
- AC-2 trong app/registry.mjs và app/app.mjs. Hai bộ kiểm trùng cả khi sửa hoặc thay cách viết Unicode. Ca AC-2 đọc nhãn phân biệt hai An, giữ sáu người và bốn cặp sau nối lặp.
- AC-3 và AC-4 trong app/app.mjs và app/registry.mjs. app/tests/ui.test.mjs so cả hai phiếu với từng thứ tự nhập và nối, tổng cộng tám tổ hợp. Hộp đổi có con, hai xóm và phần giữ lại. DOI cho Tú qua Mai đến An Tây và Bình, Sơn ở An Đông. KHAC cho Sơn sang An Tây, Tú qua Mai vẫn tới An Đông và Bình. app/tests/registry.test.mjs chặn cả lệnh cũ gửi lại.
[implemented] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
- AC-5 trong app/registry.mjs. Cả hai bộ đã kiểm tổng cộng các ca tự nối, vòng, đổi trùng, đổi hợp lệ và thêm hậu duệ của Tú rồi thử vòng trước và sau khi đổi. Các lần bác đều giữ nguyên bản.
- AC-6 trong app/app.mjs. Ca AC-6 của app/tests/ui.test.mjs từ chối đúng một lần ghi thay thế, báo chưa lưu, đọc ngay và mở lại còn đủ bốn cặp cũ. Cho ghi lại rồi đổi thành công.
- AC-7 trong app/app.mjs và app/registry.mjs. Hai bộ kiểm hủy, nạp mới trước và sau ghi, khóa khi đọc lỗi, dữ liệu hỏng và bản đã thay đổi. Không ghi đè, cho đọc lại khi kho phục hồi.
- AC-8 trong app/app.mjs và app/registry.mjs. Ca AC-8 của app/tests/ui.test.mjs giữ mã Sơn khi sửa tên, gỡ riêng cặp rồi nối lại, kiểm đủ sáu hồ sơ và lần lượt bốn, ba, bốn cặp.

Chạy `python3 -m http.server 8765 --bind 127.0.0.1 --directory app`, mở http://127.0.0.1:8765/ và làm theo docs/agile/architecture/overview.md. Chỉ một cửa sổ sửa. Không hỗ trợ truy lịch sử, dữ liệu thật hoặc phục hồi khi xóa kho.

## QC · MVP

### QC.review

Đã đối chiếu SHA-256 của kế hoạch và toàn bộ nhận định QC với bản niêm phong đúng lượt. Chạy lại từ gốc worktree bằng `python3 -B .local/agent-runs/qc/run.py` với Node.js 24.24.0. Bộ này kiểm HTTP nội bộ, chạy đủ 11 phép thử Dev và các phép kiểm riêng bằng dom.mjs và checks.mjs trong cùng thư mục QC. Dữ liệu hư cấu được nhập từ trang trống. Đáp án lấy từ phiếu cặp độc lập, so từng đầu qua nhãn hiện trên cây, lần tiếp từ Tú qua Mai rồi so cả bản lưu.

[observed] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[pretest] AC-6 Chặn đúng lần ghi đổi ở Mai. Hộp báo chưa lưu, Mai vẫn nối An Đông. Bản lưu giữ nguyên từng ký tự. Kiểm ngay và sau mở lại còn đúng sáu người, An Đông có Mai và Sơn, An Tây chưa có con, Bình có Mai, Tú qua Mai tới An Đông và Bình. Bỏ chặn rồi lưu lại một lần được đúng kết quả DOI.
[evidence] SIMULATED Trang và năm tài nguyên trả đúng nội dung qua HTTP. Chạy mã ứng dụng bằng DOM mô phỏng của QC, dùng Web Storage thử nghiệm của Node với kho tạm và chèn lỗi tại biên đọc ghi. Không có tệp thực thi trình duyệt. Chưa kiểm bố cục, sự kiện người dùng, vòng đời trang hay độ bền của kho trong trình duyệt thật.
[recheck] AC-3 | Bản sai của SA làm Tú mất đường tới Bình, còn đổi thực tế giữ Bình nhìn được từ cả hai phía | QC thử xóa nhầm quan hệ của Sơn, thấy Mai ở cả hai xóm và Sơn mất phụ huynh. Với cả hai thứ tự nối, thao tác đúng chỉ cho Mai ở An Tây và Sơn ở An Đông | AC-7 tiến trình mới chỉ dựa cây và phiếu, nhận ra cần đổi khi ngắt trước ghi và đã xong khi ngắt ngay sau ghi trước thông báo | Khi ghi lỗi, bốn cặp cũ còn nguyên. Khi ghi được, giữ nguyên mọi hồ sơ cùng ba cặp ngoài đích

Thử thêm hai Mai cùng thiếu năm, một người có dấu hiệu bờ sông. Bình nối cả hai. Chọn thay Bình ở Mai không có dấu hiệu, chặn ghi rồi thử ngay trong hộp cũ. Sau mở lại Bình chỉ nối Mai bờ sông, An Tây nối đúng Mai kia, nhánh Sơn giữ nguyên.

Kết quả chỉ áp dụng cho bản thử một người sửa và kho còn nguyên. Mất phiếu thì cây hiện tại không cho biết đã đổi theo căn cứ nào. Phải dừng và nhờ người giữ nguồn đối chiếu nếu thiếu phiếu hoặc gặp trạng thái lẫn. QC tự chuẩn bị và chấm dữ liệu kỹ thuật, chưa có người tham gia hay người chấm thực nghiệm riêng. Chưa so công nhập và sửa lặp lại với giấy, chưa xác minh giá trị, quyền dùng dữ liệu thật hay sự chấp thuận của khách.

[audit] 1f97b12ae804bdf1 | Xác nhận đúng hai xóm vẫn có thể làm mất Bình hoặc chuyển nhầm Sơn khi ghi | So hai phiếu với bốn cặp hai chiều sau mở lại. DOI chỉ đổi đầu ở Mai, KHAC chỉ đổi đầu ở Sơn. Bản sai mất Bình hoặc mất nối của Sơn đều bị phát hiện. AC-6 giữ đủ cây ban đầu | Cam kết NHANH phù hợp kết quả mô phỏng trong giới hạn kho cục bộ còn nguyên. Còn phải thử trình duyệt thật và đo công với người dùng

### QC.business

AC-3 và AC-4 được thử từ cùng sơ đồ ban đầu, đảo độc lập thứ tự nhập hai An và thứ tự nối Mai, Sơn cho cả hai phiếu. Ở DOI, hộp chọn Mai ghi từ An 1970 xóm Đông sang An 1970 xóm Tây và giữ Bình. Sau mở lại thấy Bình có con Mai, Mai còn Bình, Tú qua Mai tới Bình và An Tây. Ở KHAC chỉ Sơn sang An Tây, Tú qua Mai vẫn tới An Đông và Bình. KHAC một mình không phát hiện lỗi thay hết cha mẹ vì Sơn chỉ có một phụ huynh.

Để kiểm sức phân biệt, QC cố ý bỏ cặp Bình → Mai trong bản sao sau DOI rồi mở lại. Hai An vẫn có đúng con nhưng Bình không còn Mai, Tú chỉ tới An Tây, nên phép so bác bản này. Bản sai thứ hai giữ đủ bốn cặp bằng cách bỏ nhầm An Đông → Sơn thay vì An Đông → Mai. Cây hiện Mai ở cả hai nhánh, Tú có ba ông bà, Sơn đứng riêng. Phép so cũng bác bản thứ hai. Hai đối chứng sai chỉ dùng trong kho thử.

### QC.results

- AC-1 PASS Mã trang ghi giới hạn thử và cách nhập. Tên trắng không tạo hồ sơ. Mở lại thấy đúng một Mai chưa rõ năm, chưa có liên kết.
- AC-2 PASS Thấy cả hai xóm trên cây và khi chọn. Chặn bản sao An và nối lặp. Có sáu người, bốn cặp, Tú qua Mai tới An Đông và Bình, chỉ An Đông nối Sơn, An Tây đứng riêng.
- AC-3 PASS Kiểm con và cả hai xóm trước khi lưu một lần. Mở lại thấy Tú qua Mai tới An Tây và Bình. An Đông chỉ có Sơn, An Tây chỉ có Mai. Giữ nguyên sáu hồ sơ, lặp yêu cầu không thêm cặp.
- AC-4 PASS Với An Tây nhập trước, đổi ở Sơn rồi mở lại thấy An Tây chỉ nối Sơn, An Đông chỉ nối Mai. Tú vẫn qua Mai tới An Đông và Bình.
- AC-5 PASS Tự nối Mai, nối Tú lên An Đông, đổi sang Tú hoặc Bình đều có lý do và mở lại giữ bốn cặp ban đầu. Đổi hợp lệ vẫn được. Thêm con của Tú, vòng qua người này bị bác cả trước và sau khi đổi.
- AC-6 PASS Từ chối lần ghi đổi ở Mai có báo chưa lưu. Kiểm hai phía ngay và sau mở lại còn nguyên cây cũ. Khôi phục ghi và thử lại được đúng nhánh mới.
- AC-7 PASS Hủy hoặc ngắt trước ghi giữ cây cũ. Ngắt ngay sau ghi thấy đủ cây mới ở tiến trình khác. Lỗi đọc hoặc bản hỏng khóa ghi, đọc lại sau khắc phục vẫn đủ dữ liệu.
- AC-8 PASS Đổi Sơn thành Sơn Hải giữ mã, gỡ đúng An Đông với Sơn Hải rồi mở lại còn sáu người, ba cặp và nhánh Mai. Nối lại rồi mở lại có đủ bốn cặp và mã cũ.

### SA.challenge

[claim] Người giữ sổ sẽ có đủ lần đính chính và tra lại để bù công nhập, kiểm và duy trì một nhánh.
[counter] LAP Một gia đình đã có bản chốt, chỉ cần tìm nhánh của khách dự họp một lần. Ngay cả khi trang sửa đúng, không ai nhận nhập lại và duy trì cây.
[impact] Người chuẩn bị tốn công sao chép, người tra phải đợi và có thể đọc nhầm một bản đã cũ.
[test] AC-3 Cho người giữ sổ dùng thẻ người và dây nối để đổi đúng một đầu rồi nhờ người khác lần lại từ Tú và Sơn. So với sửa trực tiếp trên giấy, đảo thứ tự dùng hai bộ giả tương đương và đổi phiếu ở lượt sau. Tách người chuẩn bị đáp án và người chấm, ghi cả công dựng lẫn sửa. Thẻ chỉ thử được cách nhận diện và sửa, chưa đo tốc độ web.
[decision] Chuyển sang bản đọc nếu chỉ có nhu cầu tra. Nếu có đính chính lặp lại, chỉ tiếp tục thử giá trị khi đúng mọi nhánh và có người nhận duy trì. Chỉ đề nghị thay giấy sau khi đo trên web đạt ngưỡng BA.signals, tính cả công từng vai. Chưa có số liệu hay phê duyệt.
[alignment] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[mutation] AC-3 | Khi lưu thay toàn bộ danh sách cha mẹ của Mai bằng một mình An Tây dù màn hình hứa giữ Bình | Từ AC-2 đổi ở Mai, mở lại và so với đối chứng chỉ thay AD→M bằng AT→M, giữ B→M và hai cặp còn lại | Dù hai An có đúng con, Mai thiếu Bình và từ Tú không lần đến Bình được, trái kết quả yêu cầu
[wrong-state] {"chaMeMai":["AT"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[audit] d909d1f501e691c8 | Hộp đổi vẫn ghi giữ Bình và hai An có đúng con nhưng phép ghi có thể xóa B→M | Lần tay từ bốn cặp AC-2, DOI chỉ thay AD→M, KHAC chỉ thay AD→S. Cả hai đều phải cho Tú tới Bình. Lỗi ghi AC-6 phải giữ đủ bốn cặp cũ | AC-3 loại kết quả mất Bình dù AC-4 riêng lẻ không phát hiện. Một lần ghi cả bản đáp ứng thiết kế giới hạn ở một người sửa và kho cục bộ còn nguyên, chưa có bằng chứng chạy thật

### SA.comparison

[shared] Hai bản đều đặt vấn đề lập hay xem, nhận ra người trùng tên, chấp nhận thiếu một phụ huynh và tránh vòng tổ tiên.
[ba] BA đề xuất tự tạo từng hồ sơ, nối người đã có, gỡ khi nhập nhầm và kiểm lại quan hệ hai chiều sau tải lại.
[sa] Tôi chọn thử đọc từ tệp mẫu, chuyển giữa hai nhánh có chung tổ tiên và dùng một mã cho mỗi người để tránh tách hồ sơ. Tôi còn lưu ý không suy diễn hôn nhân hay tình trạng còn sống.
[origin] Một người xem có thể chọn đúng người thân, nhận ra quan hệ giữa các thế hệ và chuyển sang xem một nhánh khác.
[gap] Cả hai bản đầu chưa xử lý trùng cả tên lẫn năm sau khi đổi nhánh, mất thông báo lúc lưu và chi phí nhập lại so với giữ giấy. Vẫn chưa biết người dùng có sẵn nguồn nào.
[change] Tôi chuyển từ tệp chỉ đọc sang thử lập và đổi nguyên một cặp trong một lần ghi vì tệp mẫu bỏ qua việc tạo dữ liệu và không thể bộc lộ nhánh bị mất khi đính chính gián đoạn. Giữ cách lần theo từng người từ bản đầu. Chưa thêm năm mất vì không giúp phân xử hai An trong phép thử.
