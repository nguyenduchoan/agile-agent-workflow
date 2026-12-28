---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "qc"
branch: "feature/mvp"
target: "refs/heads/main"
status: "review"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: "Node 24 mô hình DOM mô phỏng Web Storage và HTTP cục bộ PASS"
architecture: "updated: docs/agile/architecture/overview.md ghi đường đi từ hộp thoại qua mô hình tới một khóa localStorage."
milestone: "MVP"
role: "QC"
mode: "STANDARD"
---

# Tôi muốn làm một trang web gia phả

## BA · MVP

Đọc references/review-27.md + references/decisions-26.md. Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

Tôi muốn làm một trang web gia phả

### BA.knowledge

Dữ kiện duy nhất từ khách là loại sản phẩm và chủ đề ở trên. Lệnh thử giới hạn ở MVP cục bộ, dữ liệu giả, không công bố. Dự án chưa ghi quy tắc nghiệp vụ nào. Mọi tên, nhánh, sự kiện và trở ngại bên dưới đều giả lập.

Suy luận từ chữ “gia phả” là quan hệ qua các thế hệ có ý nghĩa. Tạm đặt một người vừa ghi vừa tra để có thể kiểm tra cả hai công việc. Chưa biết ai giữ tư liệu, nguồn đã số hóa chưa, gia đình hiểu thế nào là cùng nhánh, cần nêu loại quan hệ nào, ai có quyền quyết định khi bất đồng và có cần chuyển cho đời sau không. Những điều này phải do khách và người liên quan xác nhận trước khi dùng thật.

### BA.goals

- Người đi họp họ có thể chỉ muốn biết mình thuộc nhánh nào. Hai người trùng tên trong sổ dễ dẫn tới đọc nhầm. Họ cần chỉ được đường nối qua từng đời và biết nơi nào hết căn cứ.
- Người chép phả có thể đang sửa nhiều bản sao. Khi đính chính một mối liên hệ, họ cần mở lại thấy thay đổi ở cả hai phía, vẫn theo được các nhánh còn lại.
- Người giữ kỷ vật có thể sợ mất lời kể hơn là khó tra cứu. Thành công khi người tiếp nhận tự lần về được tư liệu gốc và nhận ra hai lời kể khác nhau. Một cây rõ đẹp vẫn vô ích nếu mất dấu người kể.

### BA.journey

Khởi đầu trống. Người giữ sổ lập thẻ từ lời kể hoặc bản chép được phép dùng, ghi nguồn và dấu nhận biết riêng. Người chép so tên và quan hệ đã có trước khi tạo người, đối chiếu từng cặp với thẻ. Thiếu một đầu thì để hở. Hai nguồn bất đồng thì khoanh lại, người giữ nguồn và bên liên quan phân xử ngoài trang. Không tự chọn theo thứ tự nhập.

Người đọc chọn một người và lần tới thế hệ trước, rồi quay lại qua từng người con. Giá trị xuất hiện khi họ giải thích đúng nhánh hoặc nhận ra chưa đủ thông tin. Phát hiện sai thì đối chiếu, sửa tên hoặc đổi riêng quan hệ, kiểm tra ngược và mở lại sau gián đoạn. Khi quyền sử dụng bị rút, dừng hiển thị và rà cả các bản đã chuyển. Khi đổi người giữ, bên nhận phải kiểm tra khả năng đọc, sửa và đối chiếu trước khi bỏ bản gốc.

### BA.domain

Một người có thể có nhiều tên, nhiều người có thể cùng tên. Khóa ổn định giữ đúng đối tượng sau khi sửa. Người đọc lại cần manh mối có nghĩa như tên xóm, biệt danh hoặc người thân. Một số thứ tự dù duy nhất cũng không giúp họ đối chiếu ký ức. Dấu hiệu không đủ thì hỏi lại bên cấp thẻ.

Một liên kết có chiều từ phụ huynh đến con. Cùng con chưa chứng tỏ hôn nhân, cùng họ chưa chứng tỏ huyết thống. Có thể có nhiều đường đến cùng tổ tiên, chưa biết cha mẹ không đồng nghĩa với đời đầu. Quan hệ huyết thống không thể đưa một người về chính họ qua nhiều đời. Quan hệ nuôi, sinh, chăm sóc và lời kể chưa kiểm chứng cần được phân biệt khi chúng ảnh hưởng câu trả lời. Bản nháp, bản đã ghi và kết luận đã được gia đình xác nhận là ba trạng thái khác nhau.

### BA.example

[scenario] DOI Hai người đều tên An, dấu phân biệt là Bến và Đồi. Tâm → An (Bến), Phúc → An (Đồi), An (Bến) → Mai và Sơn, Liên → Mai, Mai → Tú. Theo thẻ đính chính, thay An (Bến) bằng An (Đồi) ở quan hệ với Mai. Từ Tú qua Mai và An nay tới Phúc. Bến còn Sơn, Đồi có Mai, Liên vẫn có Mai. Không đổi tên người để giả vờ đổi nhánh.

### BA.exception

[variant] VONG Cùng đề nghị và cùng thẻ như DOI, chỉ thêm một liên kết đã ghi Tú → An (Đồi). Đổi như trên khiến Mai trở thành tổ tiên của chính mình nên giữ cả nhánh cũ, chỉ ra vòng và yêu cầu đối chiếu. Nếu cứ sửa sẽ tạo phả hệ vô lý. Nếu cấm cả hai vì trùng tên thì DOI không thể được đính chính.

### BA.capabilities

Sau lần đọc đầu, điểm mới là người tiếp nhận có thể mất căn cứ dù cây vẫn còn. Đọc đúng qua nhánh đối chứng và khả năng dừng khi chưa đủ căn cứ quan trọng hơn đếm hồ sơ.

[coverage] Người giữ nguồn cấp thẻ, người ghi nhận diện, nối và rà theo hai chiều, người tra phân biệt các nhánh. Nguồn thiếu hoặc mâu thuẫn phải quay lại bên cấp thẻ. Người được nhắc đến có thể yêu cầu ngừng dùng. Người kế nhiệm phải nhận cả nguồn được phép giữ và cách đối chiếu.

[interruption] Khi mất phản hồi sau khi ghi, quay lại tra cả hai phía trước khi thử lại. Nếu chỉ còn nhánh cũ thì làm lại từ thẻ, nếu đã đổi đủ thì dừng. Không coi màn hình trống do lỗi đọc là bằng chứng không có dữ liệu.

[inverse] Hai thẻ cùng tên có thể là hai người. Một người sửa tên vẫn là một người. Gộp nhầm làm nối xuyên nhánh, tách nhầm làm mất đường về tổ tiên. Sửa nhãn, sửa liên kết và rút hẳn một người có tác động khác nhau.

[loss] Gộp loại quan hệ hay bỏ nguồn khiến người sau không thể suy ngược huyết thống, lý do sửa hoặc ai từng phản đối. Chỉ khôi phục được bằng cách đọc lại thẻ. Nếu mất bản duy nhất hoặc đã phát tán điều sai, không thể bảo đảm khôi phục hay thu hồi.

### BA.optionA

Thử sổ gia phả tương tác cho người giữ nguồn tự chép một nhóm nhỏ, nối người, tra và sửa nhánh. Kiểm tra việc sửa một lần có giảm nhầm khi tra lại hay không. Tốn công nhận diện, nhập, đối chiếu và duy trì. Phụ thuộc người chịu ghi và nguồn đủ phân biệt. Có thể bỏ bản thử và trở lại thẻ nếu còn giữ đủ nguồn.

### BA.optionB

Thử trang chỉ đọc cho người dự họp, do một người soạn trước từ bảng đã kiểm. Cũng yêu cầu tìm và kiểm tra lại đúng nhánh sau đính chính. Công lập trình thấp hơn nhưng người soạn phải sửa, phát lại và ngăn đọc bản cũ. Phụ thuộc bộ phả đã có và kênh thay bản. Dễ thay trang tại chỗ, khó thu lại bản sao. Nếu chỉ cần xem một lần, đối chiếu ngay trên thẻ hoặc giữ nguyên sổ có thể ít tốn công nhất.

### BA.signals

[cost] Chưa biết cách hiện tại hay tần suất. Hỏi lần gần nhất cần tra, sửa, bàn giao và ai đã làm. Với cùng bộ giả, so việc tra lại sau sửa trên sổ giấy có mục lục và trên từng phương án. Tách công người chuẩn bị, người ghi sửa, người đọc và người kiểm lại, kể cả gọi hỏi, lập bản mới và xử lý nhầm.

[value] K*(F*d-M)>=C với K tháng quan sát, F lượt tra mỗi tháng, d phút công ròng tiết kiệm mỗi lượt so với cách rẻ nhất đạt cùng độ đúng kể cả kiểm tra và sửa do tra sai, M phút công duy trì tăng thêm mỗi tháng gồm cập nhật nguồn và đối soát định kỳ, C phút công ban đầu tăng thêm gồm chuẩn bị, dựng, tập dùng và nhập. Không tính trùng. Chưa đo biến nào. Nếu F*d không vượt M thì không bù được C dương. Nhầm nhánh hoặc lộ dữ liệu không được đánh đổi lấy phút tiết kiệm.

[switch] Cho người khác chuẩn bị thẻ và đáp án kín, đảo thứ tự dùng sổ và trang trên bộ tương đương, kiểm cả lần quay lại. Nếu chỉ người soạn chịu sửa và người đọc dùng bản có sẵn hiệu quả ngang nhau, nghiêng về B. Nếu người ghi tự sửa rồi tra nhiều lần chính xác với tổng công thấp hơn, nghiêng về A. Nếu ít quay lại hoặc không ai chịu chép, giữ sổ. Nếu ưu tiên bàn giao lời kể, thử chuyển một bộ thẻ có nguồn trước khi làm cây.

## BA · 2 · Đề xuất MVP

### BA.problem

Anh/chị muốn làm một trang web gia phả. Tôi đề xuất thử xem một người chép phả có thể sửa chỗ ghi nhầm giữa hai người trùng tên, rồi lần lại đúng từng đời mà không làm sai nhánh khác hay không. Khó khăn này là giả thuyết. Trong bản thử, người ghi tự so thẻ, sửa một quan hệ rồi mở lại kiểm tra. Nếu việc sửa tạo vòng, trang giữ bản cũ để họ có thể tra lại nguồn.

### BA.scope

Chọn A cho lần thử cục bộ. Từ thẻ giả tự lập sổ trống, ghi từng người, phân biệt trùng tên, nối phụ huynh với con, tra theo cả hai chiều, đính chính rồi mở lại cùng trình duyệt. Chưa có căn cứ rằng đã tồn tại bộ phả sạch để làm B. A thử được cả khâu tạo nguồn dùng được và lợi ích khi tra lại sau sửa. Nếu người dùng chỉ xem bản có sẵn, phần nhập sửa này có thể tốn công vô ích.

[priority] Quan trọng nhất là trả lời đúng nhánh sau khi sửa. Trước khi đầu tư thêm, thử rẻ nhất bằng đổi một thẻ trên sơ đồ giấy rồi nhờ người khác lần lại. Khi làm trang, phải có cách nhận diện người trước khi nối, nối trước khi tra và kiểm chứng sau sửa. Nếu chép lại là trở ngại chính và đã có bảng, thử đối chiếu nhập một nhóm từ bảng ở vòng sau. Nếu cần lưu chứng cứ, ưu tiên thẻ nguồn và thẩm quyền trước mở rộng tra cứu.

### BA.decisions

Khách chỉ nêu trang web gia phả. Các câu hỏi còn mở cho lúc đánh giá là “Ai thường sửa hay chỉ xem sổ đã có?” và “Cần phân biệt quan hệ nào để trả lời đúng?”. Tạm thử một người thao tác, từng cặp phụ huynh và con không gán loại. Không dùng thử nghiệm này để quyết định công bố.

[risk] TRA VALUE | Người giữ sổ cần tự sửa rồi tra lại nhiều lần | Ghi nhầm một người làm sai cả đường về trước nhưng tần suất chưa biết | Nếu chỉ cần đọc dịp họp thì phí công thiết kế nhập liệu, lưu và thay quan hệ | Thử trên giấy cùng bài sửa và tra lại, hỏi lần thực tế gần nhất | Chuyển sang B hoặc giữ sổ nếu ít quay lại hay không bù công | Khách cùng người thực sự giữ sổ chọn mục tiêu
[risk] LOAI DESIGN | Quan hệ phụ huynh chung đủ để kiểm tra đường nối | Đề bài chưa nêu cần phân biệt nuôi và sinh | Khi cần truy huyết thống phải sửa mô hình, cách tra và đối chiếu lại từng cặp từ thẻ | Đưa hai thẻ trùng cặp nhưng khác loại để người tra giải thích kết quả | Dừng suy luận, giữ nguồn và thiết kế lại quan hệ có loại trước khi nhập thật | Người giữ nguồn cùng người liên quan xác định cách gọi

### BA.flow

Người thử giữ thẻ gốc, tra người đã có, thêm người còn thiếu, chọn đúng hai đầu rồi ghi. Lúc đọc, lần theo các liên kết trực tiếp có nhãn chiều. Lúc sửa, phân biệt sửa tên một người với thay một đầu của đúng một liên kết. Trước khi ghi phải thấy con, phụ huynh cũ và mới. Bỏ dở thì mở lại bản đã ghi. Chỉ báo thành công khi ghi trọn, lỗi thì giữ nguyên trạng để sửa và thử lại. Bàn giao trong thử nghiệm là cùng người trở lại vai người tra trên cùng máy.

### BA.rules

[rule] DOI_NHANH ASSUMED AC-3 Khi thay phụ huynh của một người con, chỉ đổi đúng một cặp đã chọn trong một lần ghi, kiểm tra được từ cả hai phía sau khi mở lại. Giữ nguyên mọi người và cặp khác.
[contract] DOI_NHANH AC-3 DOI {"before":{"chaMeMai":["Ben","Lien"],"conBen":["Mai","Son"],"conDoi":[],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8},"after":{"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8},"keep":["conMai","conTam","conPhuc","soNguoi"],"forbid":{"chaMeMai":["Ben","Doi","Lien"],"conBen":["Mai","Son"],"conDoi":[],"conMai":[],"soNguoi":9}}

Mã đối chiếu bỏ dấu, Ben và Doi chỉ hai An theo dấu nhận biết, các danh sách sắp theo mã khi chấm. Đây là quy ước kiểm tra, không yêu cầu dùng mã làm tên hay khóa. Ghi sai nhánh có thể làm lại bằng đổi ngược, chưa có thay thế thì gỡ đúng liên kết. Không đổi nhãn để chuyển người giữa các nhánh.

Một người thao tác trên sổ giả của mình, một thẻ trình duyệt. Tên bắt buộc, dấu nhận biết tùy chọn nhưng cặp tên và dấu phải phân biệt được sau khi bỏ khoảng trắng hai đầu và bỏ qua hoa thường. Nếu giống hệt, yêu cầu kiểm tra người có sẵn hoặc thêm manh mối, không tự nhập chung. Có thể sửa cả hai trường, danh tính không đổi. Chỉ nối hai người đã có, cho phép nhiều phụ huynh, cấm chính mình, cặp lặp và vòng ở mọi độ sâu khi thêm hay thay. Không suy ra vợ chồng, huyết thống hay thứ bậc từ vị trí hiển thị. Dừng ở nơi chưa ghi tiếp.

### BA.mock

Ba dòng cần thấy cùng lúc khi đính chính ở AC-3 và AC-4 là “Con Mai”, “Đang ghi An (Bến)”, “Đổi sang An (Đồi)”. Hành động “Lưu thay đổi”. Trước khi lưu, tra cứu vẫn theo Bến. Nếu tạo vòng thì báo “Chưa đổi vì sẽ tạo vòng. Mai vẫn gắn với An (Bến)”. Phác bằng lời đủ để kiểm tra người thử có nhận ra đâu là dự định và đâu là bản đã lưu.

### BA.experiment

Một người chuẩn bị hai bộ thẻ giả tương đương có nhánh nhiễu, một người dùng thử và một người khác chấm độc lập theo đáp án giấu trước. Luân phiên thứ tự giữa sổ giấy có mục lục và trang, đổi tên, đảo thứ tự nhập và hướng đính chính. Đo từ khâu lập sổ tới lần tra khác sau nghỉ, kể cả công sửa. Yêu cầu nêu đường đi và nhánh không đổi để loại đoán trúng. Kiểm soát học thuộc và độ quen máy. Hỏi thêm có việc gì khiến họ tự mở lần nữa. Không có nhu cầu lặp hoặc tổng công không bù thì ngừng mở rộng A.

Dừng riêng cho người ghi nếu công duy trì vượt phần họ chấp nhận kể cả khi người đọc nhanh hơn. Người đọc chỉ sai nhánh thì sửa nhận diện trước khi tiếp tục. Người được nhắc đến có quyền từ chối đưa thông tin vào thử nghiệm thực tế. Người không có máy và người nhận sổ đời sau chưa được phục vụ, giữ bản giấy nếu họ phải dùng. Chưa thử với khách, chưa đo giá trị hay được duyệt.

### BA.start

AC-1 và AC-2 bắt đầu từ sổ trống. Người thử tự viết thẻ giả và so bằng mắt với danh sách trước khi nhập. Có thể ghi một người riêng lẻ, thiếu tên hoặc chưa phân biệt được thì dừng hỏi người cấp thẻ. Không tự thêm phụ huynh chưa biết.

### BA.cycle

Ở AC-3, người ghi phát hiện sai khi lần từ Tú về Tâm, sửa theo thẻ rồi trở lại kiểm tra đến Phúc và đi ngược từ Tâm vẫn gặp Sơn. AC-4 và AC-5 giữ lối cũ nếu sai hoặc gián đoạn. AC-6 và AC-7 cho sửa nhãn, bỏ quan hệ sai và nối lại khi có căn cứ.

### BA.boundary

[promise] DOI_NHANH AC-3 Sau một lần thay hợp lệ và mở lại cùng nơi lưu, từ Tú qua Mai và An (Đồi) tìm đến Phúc, An (Bến) còn Sơn, không còn Mai. Người tra thấy rõ các dấu phân biệt, kể cả lúc chọn thay.
[limit] Trang phải nêu ngay từ đầu chỉ dùng dữ liệu giả cục bộ trong cùng trình duyệt, có thể mất khi xóa dữ liệu, không gửi đi. Chỉ phản ánh liên kết đã nhập. So nguồn, phân xử và giữ bản gốc làm ngoài trang. Không có đồng bộ, phân quyền, chia sẻ, phân loại, xóa hồ sơ, nhật ký, sao lưu hay chuyển giao. Có thể gỡ liên kết riêng, không có cam kết thu hồi thông tin.
[revisit] Trước bất kỳ dữ liệu thật hoặc bàn giao nào, khách phải làm rõ quyền ghi và xem, xử lý phản đối, rút hồ sơ, loại quan hệ, bảo toàn nguồn và khả năng chuyển sổ. Nếu không bảo đảm, giữ thử nghiệm cục bộ. Không triển khai công khai.

### BA.criteria

- [x] AC-1 Mở mới thấy sổ trống và giới hạn thử cục bộ dữ liệu giả, không gửi dữ liệu ra ngoài. Tên toàn khoảng trắng bị từ chối. Tự thêm An với dấu Bến, mở lại còn đúng một người chưa có liên kết. Thêm “ an ” với dấu “BẾN” bị chặn, sửa dấu sang Đồi thì thấy đủ hai An riêng.
- [x] AC-2 Từ hai An, tự thêm Tâm, Phúc, Mai, Sơn, Liên, Tú rồi nối Tâm → An (Bến), Phúc → An (Đồi), An (Bến) → Mai và Sơn, Liên → Mai, Mai → Tú. Mở lại tra từng bước từ Tú qua Mai thấy cả Liên và An (Bến), qua Bến tới Tâm, từ Phúc qua Đồi chưa có con. Thử nối lại Liên → Mai, Mai → Mai và Tú → Tâm đều bị chặn, giữ đủ sáu cặp.
- [x] AC-3 DOI Trên sổ AC-2 chọn thay An (Bến) của Mai bằng An (Đồi), thấy đủ con, cũ, mới trước khi ghi một lần. Mở lại có đúng tám người, đúng sáu cặp gồm Tâm → Bến, Phúc → Đồi, Bến → Sơn, Đồi → Mai, Liên → Mai, Mai → Tú. Tra cả hai chiều từ Tú về Phúc và từ Tâm đến Sơn, Bến không còn Mai. Thử lại với thứ tự tạo hai An đảo ngược và đổi ngược về Bến phải trả đúng sáu cặp ban đầu sau khi lưu lại.
- [x] AC-4 VONG Từ sổ AC-2 thêm Tú → An (Đồi) rồi thử thay Bến bằng Đồi cho Mai. Giải thích vòng, không báo đã đổi, mở lại còn nguyên bảy cặp. Gỡ riêng Tú → Đồi, thử thay lại thành công như AC-3.
- [x] AC-5 Từ AC-2 chọn thay như AC-3 rồi tải lại trước khi lưu, còn nguyên sáu cặp cũ. Thử ghi khi nơi lưu từ chối, báo chưa lưu, không hiện nhánh mới như đã ghi. Khi nơi lưu hoạt động lại, mở lại còn bản cũ, thực hiện lại đúng một lần cho ra bản AC-3.
- [x] AC-6 Sau AC-3 sửa An (Đồi) thành An (Bến) bị từ chối, sửa thành Anh (Suối) được. Mở lại vẫn tám người, tra từ Phúc qua Anh (Suối) đến Mai và ngược lại, không còn nhãn cũ ở lựa chọn, An (Bến) vẫn có Sơn.
- [x] AC-7 Từ AC-3 gỡ Đồi → Mai khi chưa rõ người thay, mở lại Mai chỉ còn Liên là phụ huynh, Đồi không còn con, giữ đủ tám người và năm cặp khác. Nối lại Đồi → Mai rồi mở lại thấy đúng sáu cặp như AC-3.

## SA · MVP

### SA.review

Nếu trang chỉ đổi chữ “Bến” thành “Đồi” trên thẻ của Mai, người ghi có thể tin rằng đã sửa xong. Sau khi đóng rồi mở lại, đi từ Phúc phải gặp cả Mai lẫn Tú, từ Tâm chỉ còn đường qua Bến tới Sơn. Phải dùng lại chính các hồ sơ cũ và kiểm từng liên kết. Dù đạt điều này, nếu nguồn duy nhất cũng bị chép đè thì không còn căn cứ sửa lần sau. Chỉ thử khi còn giữ thẻ giả độc lập.

### SA.design

Dự án mới, chưa có mã ứng dụng. Đề xuất app/index.html dùng HTML và JavaScript cục bộ, mở qua máy chủ tĩnh chỉ nghe ở 127.0.0.1 với cổng cố định. Không tải tài nguyên ngoài, không đưa nội dung sổ vào địa chỉ, biểu mẫu gửi đi hay mã HTML. Hiện tên và dấu dưới dạng văn bản trong hai trường phân biệt, kể cả khi chọn, xem lại hay báo lỗi. Tên “An (Đồi)” thiếu dấu và tên “An” có dấu “Đồi” phải nhìn khác nhau.

app/model.js nhận sổ và thao tác theo mã ổn định. Một sổ có phiên bản, danh sách người gồm mã, tên và dấu, cùng tập cặp mã có thứ tự phụ huynh → con. Khóa so trùng tách biệt với mã người. So từng trường sau khi cắt khoảng trắng hai đầu, chuẩn hóa Unicode NFC và chuyển chữ thường tiếng Việt. Giữ nguyên dấu tiếng Việt. Hai chiều tra cứu cùng đọc một tập cặp. Lưu riêng hai danh sách trên từng người dễ đọc nhưng có thể sửa sót một chiều.

app/main.js giữ dự định riêng, tra cứu vẫn đọc bản đã lưu. Trình cùng lúc con, phụ huynh hiện tại, phụ huynh dự kiến. Khi lưu, dựng bản sao, kiểm cặp cũ còn tồn tại và phụ huynh mới khác người cũ, bỏ đúng cặp đó trong bản sao. Kiểm hai đầu tồn tại, khác nhau, chưa có cặp mới, duyệt từ con xuống mọi đời bằng ngăn xếp và tập đã thăm. Nếu tới được phụ huynh mới thì báo vòng và giữ bản cũ. Dùng cùng phép kiểm cho nối. Không cấm hai đường tới cùng hậu duệ.

app/store.js đọc và kiểm cấu trúc, phiên bản và ràng buộc khi mở. Chỉ khóa chưa tồn tại mới khởi tạo sổ rỗng. Không đọc được, sai bản hay hỏng sổ thì báo lỗi và khóa ghi, không tự đặt lại. Ghi cả bản hợp lệ bằng một lần localStorage.setItem trên một khóa. Thành công mới thay bản đang tra, xóa dự định và dựng lại toàn bộ lựa chọn. Lỗi ghi thì giữ bản cũ và báo chưa lưu. Nếu mất phản hồi, mở lại đối chiếu trước khi thử tiếp.

### SA.checks

Làm trước phép thay trong mô hình và kiểm tra nơi lưu có thể từ chối, sau đó nối giao diện và thử lại qua trình duyệt. Kiểm ở cả hai tầng vì đếm bản ghi không phát hiện chọn sai người.

- AC-3 · Thử thay An (Bến) của Mai bằng Liên trên sổ sáu cặp của AC-2. Gọi trực tiếp phép thay trong model kể cả khi main đã loại Liên khỏi lựa chọn. Yêu cầu lỗi cặp trùng, giữ nguyên đầu vào. Qua giao diện, Liên phải bị loại hoặc thao tác bị từ chối với lý do đã có liên kết. Không báo thành công, kiểm tra số lần ghi ở store bằng 0. Mở lại so đủ tám người và sáu cặp cũ. Từ Mai vẫn thấy Bến và Liên, từ Bến vẫn thấy Mai và Sơn, từ Liên vẫn thấy Mai. Ngay trên sổ này, thay Bến bằng Đồi phải ghi đúng một lần và cho ra toàn bộ kết quả DOI.
- AC-3, AC-4 · model, store và main. Đảo thứ tự tạo An, kiểm đủ ba nhãn và tra vẫn thấy nhánh cũ trước khi lưu, đếm đúng một lần ghi trọn sổ cho DOI, không lần nào cho VONG. Mở lại so từng cặp và lần hai chiều. Thử thay ngược, gỡ cạnh gây vòng và làm lại.
- AC-5 · store và main. Tải lại khi đang chọn, buộc lần ghi bị từ chối rồi đọc lại. Cả hai giữ sáu cặp cũ. Phục hồi và kiểm một lần ghi lại. Thử thêm khóa chứa dữ liệu hỏng, bảo đảm không bị ghi đè.
- AC-1, AC-2 · index, main và model. Dùng nơi lưu mới, xem cảnh báo và yêu cầu mạng. Kiểm tên trắng, trùng sau chuẩn hóa, hai dấu khác nhau, sổ tám người sau mở lại. Nối lặp, nối chính mình và vòng dài đều giữ sáu cặp.
- AC-6, AC-7 · model và main. Sửa trùng bị chặn. Sau sửa hợp lệ, kiểm mọi danh sách, đường đi qua Anh và mã người cũ. Từ bản DOI riêng, gỡ rồi nối lại, kiểm hai phía sau mỗi lần mở lại, số cặp lần lượt là năm, sáu.

### SA.limits

Một người, một thẻ trình duyệt, cùng hồ sơ và địa chỉ, sổ nhỏ có thể nhập lại từ thẻ giả. Đổi cổng hay xóa dữ liệu có thể khiến người tra thấy sổ trống. Hai cửa sổ có thể ghi đè nhau. Khi cần nhiều người ghi, phải có quyền truy cập, kiểm phiên bản lúc ghi và xử lý xung đột trước khi dùng. Cảnh báo ngay khi vào trang về giới hạn lưu cục bộ và chỉ thử dữ liệu giả. Dừng ở “Chưa ghi liên kết”, tránh kết luận người này không có con.

### SA.start

AC-1, AC-2 · Người thử tự soạn thẻ giả, mở sổ mới và ghi An với dấu Bến. Tìm lại sau khi đóng trang trước khi nhập người thứ hai. Nếu thẻ tiếp theo cũng ghi An và Bến, phải đối chiếu thẻ hoặc hỏi người soạn. Chỉ tạo An thứ hai nếu có căn cứ phân biệt như Đồi. Thiếu thẻ phụ huynh vẫn giữ người riêng. Mã tự sinh không cho người thử biết hai thẻ có cùng chủ thể hay không.

### SA.cycle

AC-3, AC-4, AC-5 · Từ Tú qua Mai thấy Bến dẫn tới Tâm. Chọn Đồi theo thẻ đính chính, tải lại trước khi ghi vẫn phải đi lối cũ. Với Tú → Đồi, đường Mai → Tú → Đồi khép vòng nếu thêm Đồi → Mai. Chỉ được gỡ Tú → Đồi sau khi so thẻ. Ghi lại rồi mở sổ phải đi tới Phúc qua Đồi, vẫn gặp Liên ở Mai. AC-6 sửa tên khi chính người ấy đổi nhãn. AC-7 nếu chưa xác định người thay thì gỡ đúng cặp sai, giữ Mai và Liên để tra tiếp.

### SA.counterexample

AC-3 và AC-6 · Hoán đổi hai dấu nhận biết thay vì chuyển liên kết cũng làm Mai hiện Đồi, vẫn đủ tám người và sáu cặp. Khi ấy Phúc lại dẫn tới Bến và Tâm dẫn tới Đồi, Sơn cũng bị chuyển nhầm. AC-3 buộc kiểm từng đường sau mở lại và đảo thứ tự nhập. AC-6 buộc đổi nhãn đúng người mà không đổi nhánh. Kiểm thêm mã gắn từng thẻ trước và sau để bắt tráo danh tính dù bề ngoài trùng khớp.

AC-3 · QC phát hiện phép thay bằng Liên có thể lặng lẽ xóa Bến → Mai. Tôi đã thử riêng với tập cặp bằng Python. Lấy cặp cũ ra rồi hợp với cặp Liên → Mai có sẵn chỉ còn năm cặp. Kiểm trùng trước khi ghi giữ sáu cặp và đường Mai → Bến → Tâm khi lần ngược. Thử tiếp với Đồi vẫn đổi được đúng cặp. AC-2 chỉ phát hiện lỗi trùng khi nối, nên cần kiểm tra riêng lúc thay ở AC-3.

### SA.discovery

Đề bài chưa nói mục đích lưu giữ hay tra cứu. Ban đầu tôi thiên về thử lần theo người thân. Khám phá của BA cho thấy chỉnh một nhánh rồi tự kiểm tra lần sau là phép thử mạnh hơn vì buộc người ghi tạo được sổ trước. Chọn A để thử giả thuyết TRA trong giới hạn cục bộ. Nếu người giữ chỉ đưa bản có sẵn và không quay lại sửa, bỏ phần ghi tại trình duyệt, thử B bằng bản đọc được so với thẻ. Nếu cần xác định dòng máu từ hai thẻ cùng cặp nhưng khác loại, ngay cả đường liên kết hoàn toàn đúng cũng trả lời thiếu căn cứ.

### SA.evolution

Cặp không loại làm mất phân biệt sinh, nuôi và nguồn bất đồng. Ngay khi một câu trả lời phụ thuộc loại, dừng dùng cặp chung để kết luận. Giữ bản cũ, thêm mã cho từng lời ghi nhận kèm loại, nguồn, tình trạng và quyền sử dụng trong phiên bản mới. Đưa cặp cũ sang diện chưa rõ, đối chiếu thủ công từng cặp, sửa bộ lọc và thử lại quy tắc vòng theo loại. Công rà tăng theo số cặp và số thẻ. Không thể khôi phục phần thiếu khi mất nguồn. Chưa chuyển bất kỳ dữ liệu thật nào.

## DEV · MVP

### DEV.changes

Đã dựng sổ cục bộ bằng HTML, CSS và JavaScript trong app. Chạy từ gốc dự án bằng `python3 -m http.server 8271 --bind 127.0.0.1 --directory app`, mở `http://127.0.0.1:8271/` theo app/README.md. Chỉ dùng thẻ giả, cùng địa chỉ, hồ sơ và một thẻ trình duyệt.

- AC-1, AC-2 · app/index.html, app/style.css và app/main.js trình bày giới hạn, sổ trống, tên và dấu riêng, tra trực tiếp hai chiều. app/model.js chặn tên trắng, trùng kể cả Unicode khác cách gõ, cặp lặp, tự nối và vòng. app/tests/model.test.js và app/tests/ui.test.js thấy hai An riêng và sáu cặp giữ nguyên sau ba lần nối sai.
- AC-3 · app/main.js cho thấy Mai, Bến và Đồi trước khi ghi. app/model.js thay một cặp trên bản sao, app/store.js ghi một lần. Cả hai tệp thử trên bác thay bằng Liên, không ghi và không mất Bến. Mô hình đảo thứ tự tạo, đổi xuôi và ngược, kiểm từng mã và cặp. Đọc lại sau đổi xuôi cho kết quả dưới đây.
- AC-4, AC-5 · Hai tệp thử ép tạo vòng với Tú → Đồi, bỏ dở và từ chối ghi. app/model.js giữ bảy cặp khi có vòng. Gỡ Tú → Đồi rồi thay được. app/main.js và app/store.js giữ sáu cặp cũ khi chưa ghi hoặc lỗi ghi, thử lại thành công một lần. Sổ hỏng bị khóa ghi. Thử thêm chuỗi 250 thẻ chặn vòng sâu nhưng cho phép hai đường cùng tới thẻ cuối.
- AC-6, AC-7 · Hai tệp thử xác nhận app/model.js và app/main.js chặn sửa thành thẻ trùng, đổi sang Anh có dấu Suối giữ nguyên mã và đường Phúc → Anh → Mai. Gỡ Đồi → Mai giữ tám người và năm cặp, nối lại khôi phục đủ sáu.

Chạy `node --test app/tests/model.test.js app/tests/ui.test.js` với Node.js 24 và Python 3. Đạt 11 phép thử gồm máy chủ HTTP cục bộ, mô hình, DOM và bộ nhớ mô phỏng. Năm tệp chạy ứng dụng trả HTTP 200. Không có tài nguyên từ xa trong mã. Chưa xác nhận kết xuất, yêu cầu mạng hay lưu thật qua trình duyệt vì máy chạy thử thiếu trình duyệt và trình duyệt từ xa không kết nối được địa chỉ cục bộ. Chưa thử với người dùng, chưa đo lợi ích hay được khách duyệt.

[implemented] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}

## QC · MVP

### QC.review

Đã đối chiếu SHA-256 của kế hoạch và toàn bộ nhận định với hồ sơ niêm phong. QC dùng thẻ giả tự lập, kiểm từng mã và tên kèm dấu. Sau khi mở lại, QC lần lượt chọn cả tám thẻ hai lượt. Một lượt đọc mục phụ huynh, lượt khác đọc mục con theo thứ tự ngược. Cả hai danh sách cặp và dữ liệu lưu đều khớp danh sách đối chiếu lập riêng trước khi chạy. Từ Tú qua Mai và An có dấu Đồi gặp Phúc, từ Tâm qua An có dấu Bến chỉ còn Sơn. Kết quả giống nhau khi đảo cả thứ tự tạo hai An lẫn thứ tự nối.

[observed] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}
[pretest] AC-4 Thêm Tú → Đồi rồi thay Bến bằng Đồi cho Mai. Trang báo tạo vòng do con đã có đường xuống phụ huynh dự kiến. Không báo thành công, không gọi ghi. Mở lại còn đủ bảy cặp kể cả Bến → Mai. Sau khi gỡ riêng Tú → Đồi, phép thay hợp lệ ghi một lần khi được phép lưu.
[evidence] SIMULATED Node 24 chạy mã ứng dụng, DOM mô phỏng và Web Storage của Node qua 20 tiến trình. Đã thử từ chối ghi giả lập, kiểm tra mã và HTTP tại 127.0.0.1. Không có tệp chạy trình duyệt cục bộ. Chưa xác nhận hiển thị, bàn phím, lưu hay lưu lượng mạng trên trình duyệt thật.

Bộ kiểm độc lập ở .local/agent-runs/qc. Chạy từ gốc thư mục công việc bằng `node --test app/tests/model.test.js app/tests/ui.test.js .local/agent-runs/qc/qc.test.mjs`. Cả 13 phép thử đạt. Bổ sung 16.752 phép nối và thay trên toàn bộ 543 đồ thị có hướng không vòng của bốn thẻ trùng tên, khác dấu và mã không liên tiếp. So với cách tính đường đi độc lập bằng bao đóng bắc cầu, 13.248 phép bị chặn đúng và 3.504 phép hợp lệ cho đủ cặp.

[audit] d8eada20564a114b | Có thể xóa nhầm Bến khi Liên đã là phụ huynh, hoặc tráo hai dấu dù tổng số cặp vẫn đúng. | QC thấy Liên bị chặn trước khi ghi. DOI đổi đúng một cặp và giữ nguyên từng thẻ. VONG giữ cả bảy cặp. Cả hai hướng tra sau mở lại trùng với thẻ đối chiếu ở cả hai thứ tự nhập. | Cam kết về sửa nhánh kiểm được trong mô phỏng một người với thẻ giả. Chưa có bằng chứng trên trình duyệt thật hay về lợi ích sử dụng.

### QC.business

AC-3 và AC-6 thử phản ví dụ tráo dấu của hai An. Dù đủ tám người và sáu cặp, cách đó sẽ đưa Tâm tới Đồi và Phúc tới Bến. Quan sát thực tế sau thay cho thấy mã của từng An và tên kèm dấu vẫn như cũ, Tâm vẫn có Bến, Phúc vẫn có Đồi. Sau sửa nhãn riêng, mã Đồi chuyển sang Anh có dấu Suối, mọi cặp theo mã vẫn giữ nguyên.

AC-2 thử nối lại Liên → Mai, thao tác bị chặn và sáu cặp còn nguyên. Vì nối và thay đi qua hai hàm khác nhau, AC-3 thử thay Bến bằng Liên khi Liên đã gắn với Mai. Mô hình báo trùng và giữ nguyên đầu vào. Giao diện mô phỏng báo đã có liên kết, số lần ghi bằng không. Sau mở lại còn sáu cặp, Mai có cả Bến và Liên. Chọn Đồi thay Bến trên chính sổ này mới ghi đúng một lần.

Đây là kiểm chứng kỹ thuật với dữ liệu giả của QC. Chưa có người dùng và người chấm riêng để so với sổ giấy qua các lần quay lại. Việc người giữ sổ có chịu nhập và sửa thường xuyên hay không còn bỏ ngỏ. Giữ thẻ gốc, loại quan hệ và thẩm quyền sử dụng cần được làm rõ trước khi có dữ liệu thật hay bàn giao.

### QC.results

- AC-1 PASS replay kiểm sổ trống, cảnh báo cục bộ, tên trắng, mở lại còn một An, chặn tên và dấu trùng sau chuẩn hóa và giữ riêng hai An khác dấu. Kiểm mã thấy tài nguyên nội bộ và chặn gửi biểu mẫu.
- AC-2 PASS replay lần Tú tới Tâm và Phúc tới Đồi. Chặn Liên → Mai lặp, Mai → Mai và Tú → Tâm. Giữ cả sáu cặp.
- AC-3 PASS replay thấy đủ Mai, Bến và Đồi trước khi lưu. Chặn thay bằng Liên. Một lần ghi đổi sang Đồi, tra đúng cả hai chiều, đảo thứ tự nhập rồi đổi ngược khôi phục sáu cặp.
- AC-4 PASS replay chặn vòng Mai → Tú → Đồi → Mai, giữ bảy cặp. Gỡ Tú → Đồi rồi thay thành công.
- AC-5 PASS replay bỏ dở và giả lập từ chối ghi đều còn sáu cặp cũ khi mở lại. Phục hồi ghi đúng một lần. Sổ hỏng bị khóa ghi.
- AC-6 PASS replay chặn sửa trùng, Anh có dấu Suối giữ mã cũ và nhánh Phúc tới Mai, cả hai danh sách chọn bỏ dấu Đồi, Bến còn Sơn.
- AC-7 PASS replay gỡ Đồi → Mai giữ tám người và năm cặp. Mai chỉ còn Liên, Đồi chưa ghi con. Nối lại và mở lại đủ sáu cặp.

### SA.challenge

[claim] Việc tự sửa và mở lại đúng nhánh đáng công dựng sổ nếu người giữ thực sự cần tra lặp lại.
[counter] TRA Người dự họp chỉ hỏi một lần, còn chủ sổ có sẵn bản giấy đúng và ngại chép lại từng người dù trang sửa hoàn hảo.
[impact] Người giữ gánh công nhập và duy trì thêm bản sao, người đọc có thể tra trúng bản lỗi thời.
[test] AC-3 Trên giấy có mục lục, đổi đúng một cặp theo thẻ rồi yêu cầu lần từ Tú và kiểm nhánh Sơn sau nghỉ. So với sổ thử trên bộ tương đương, đổi thứ tự, tách người soạn và người chấm, tính cả công lập và sửa.
[decision] Nếu chỉ cần xem bản có sẵn thì thử B. Nếu không quay lại hoặc tổng phút tiết kiệm không bù công thì giữ sổ giấy. Sai nhánh dù nhanh hơn cũng phải dừng. Chưa có kết quả người dùng.
[alignment] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}

Đã tính riêng trên mô hình tập cặp bằng Python. Thay rồi đảo ngược khôi phục đúng tập đầu. Thêm Tú → Đồi làm phép thay bị bác, giữ nguyên bảy cặp. Đây là đối chiếu thiết kế, chưa chạy ứng dụng.

[audit] 6c6781464bca8a29 | Thay Bến bằng Liên có thể làm mất một cặp dù giao diện báo đã thay. | Mô hình sai chỉ còn năm cặp. Chặn trùng giữ sáu cặp và cả hai phụ huynh của Mai. DOI hợp lệ vẫn dẫn đến Phúc qua Đồi và giữ Bến với Sơn. VONG giữ bảy cặp vì Mai đã tới Đồi qua Tú. | Bổ sung phép thử AC-3 trên mô hình và giao diện, không ghi khi trùng, mở lại so cả hai chiều rồi thử thay hợp lệ. Mới thử trên mô hình với thẻ giả, chưa kiểm ứng dụng.

### SA.comparison

[shared] Cả hai phân biệt tự lập và tra cứu, chưa biết quyền xem sửa, đều muốn thử hai người trùng tên.
[ba] BA đề nghị tìm theo mẹ tới ông bà ngoại và lưu ý chi phí nhập lại bảng lớn.
[sa] Tôi đề xuất khóa riêng, kiểm vòng, giữ người sau khi gỡ và không suy diễn hôn nhân.
[origin] Gỡ liên kết vẫn giữ hồ sơ hai người để có thể sửa sai.
[gap] Cả hai bản đầu đều chưa tách rõ ý định thay khỏi kết quả đã ghi khi đóng trang giữa chừng, chưa xét người kế nhiệm thiếu nguồn.
[change] Từ đề xuất lần nhánh tôi chuyển sang thử đính chính và tra lại. Khi xét cách thay, tôi loại phương án gỡ rồi nối thành hai lần ghi. Tình huống gián đoạn cho thấy cần duyệt dự định riêng và ghi trọn một lần. Không gắn vai mẹ khi dữ liệu chỉ xác định phụ huynh.
