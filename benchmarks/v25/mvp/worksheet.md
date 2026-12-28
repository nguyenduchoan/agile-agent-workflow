---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "qc"
branch: "feature/mvp"
target: "refs/heads/main"
status: "review"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: "Node 24 DOM mô phỏng và Web Storage tệp, 9 bài, 23 tiến trình và 543 đồ thị PASS"
architecture: "updated: docs/agile/architecture/overview.md ghi điểm vào, quy tắc sổ, khóa cục bộ và lệnh tái kiểm."
milestone: "MVP"
role: "QC"
mode: "STANDARD"
---

# Tôi muốn làm một trang web gia phả

## BA · MVP

Bước 1 · Chạy domain-discovery sau BA.signals, trước khi viết đề xuất.

### BA.brief

Tôi muốn làm một trang web gia phả

### BA.knowledge

- Dữ kiện từ đề bài duy nhất là mong muốn có một trang web về gia phả. Lệnh knowledge trả về danh sách trống, chưa có quyết định nghiệp vụ nào để kế thừa.
- Giới hạn từ nhiệm vụ thử nghiệm là MVP cục bộ, dữ liệu giả, không công bố, không liên hệ khách. Chưa có quan sát về cách làm hiện tại, chi phí hoặc phản hồi.
- Suy luận cần kiểm chứng là giá trị có thể nằm ở chỗ tìm lại một mối quan hệ hoặc ở việc thống nhất căn cứ cho quan hệ ấy. Hai việc cần người và bằng chứng khác nhau.
- Tạm giả định có thể thử từng việc với một người giữ sổ và tư liệu hư cấu trên một máy. Vai trò thực, nhu cầu ưu tiên, quyền xem, cách gọi quan hệ và người phân xử còn phải do gia đình xác định.

### BA.goals

1. Tra cứu. Nếu mỗi lần có người hỏi mình thuộc nhánh nào, người giữ gia phả phải dò tên qua nhiều trang, tên trùng có thể dẫn đến nhận sai ông bà. Kết quả có ích là lần sau lần đúng chuỗi người qua các đời, chỉ ra được chỗ chưa biết mà không cần hỏi lại.
2. Đính chính. Nếu các chi đang giữ bản chép khác nhau, việc chép đè theo lời người báo sau có thể làm mất căn cứ cũ. Người tổng hợp cần biết chỗ nào còn tranh cãi, đã hỏi ai và sau khi xem xét thì căn cứ nào dẫn đến kết luận nào.
3. Bàn giao. Nếu chỉ một người biết cách đọc sổ, người kế nhiệm cần tự tìm lại được quan hệ và nguồn đã dùng sau khi đổi người trông coi. Dấu hiệu thành công là kiểm lại được một nhánh mà không cần người cũ chỉ dẫn.

### BA.journey

Từ sổ trống, người giữ gia phả tìm trang sổ, lời kể hoặc ghi chú đầu tiên mà họ được phép dùng. Nếu chỉ biết một người, họ ghi người ấy, để ngỏ thế hệ trước. Người cung cấp giúp nhận diện từng người, phân biệt trùng tên, rồi chỉ rõ ai là con của ai và dựa vào đâu. Người giữ sổ rà lại chiều quan hệ, nguồn và chỗ thiếu trước khi cho đối tượng phù hợp tra. Lần đầu có giá trị khi người tra tự lần đúng qua từng đời hoặc biết phải hỏi thêm ở đâu. Khi có thông tin mới, họ chỉ ra đúng người và mắt xích nghi sai. Người giữ đối chiếu, sửa hoặc chuyển cho người có thẩm quyền trong gia đình, ghi phần còn bất đồng và kiểm lại các nhánh chịu ảnh hưởng. Lần sau người tra cần thấy kết quả mới. Khi bàn giao, người nhận tự đối chiếu với nguồn để phát hiện sai lệch.

### BA.domain

Một người có thể mang nhiều tên, trùng tên và cả năm sinh với người khác. Một tên trong sổ là dấu hiệu nhận diện, chưa đủ để gộp người. Quan hệ cha hoặc mẹ với con có chiều, có thể có nhiều con chung một phụ huynh và nhiều phụ huynh cho một con. Không suy quan hệ vợ chồng từ con chung, không mặc định quan hệ nuôi dưỡng là huyết thống. Một người có thể xuất hiện theo hai lối đi tới cùng tổ tiên. Điều đó khác với việc trở thành tổ tiên của chính mình.

Mỗi lời ghi về một quan hệ có nguồn và người cung cấp. Có thể đi từ chưa rõ sang được đề nghị, đã đối chiếu, bị nghi vấn, rồi được xác nhận lại, thay thế hoặc rút. Vắng một lời ghi không chứng minh quan hệ không tồn tại. Người báo tin cung cấp căn cứ, người giữ sổ đối chiếu và người được gia đình giao quyền mới phân xử khi nguồn xung đột. Quyền sửa và quyền phổ biến thông tin, nhất là của người còn sống, cần xét riêng. Chưa rõ quy ước, thời hạn giữ bản cũ hay quyền rút của từng gia đình.

### BA.example

Trong sổ giả, Thu là mẹ của An và An là cha của Bình. Một mục khác nói Thu là mẹ của Chi, em của An. Nếu cả hai lần nhắc Thu cùng chỉ một người thì có thể dùng lại hồ sơ Thu, có hai con là An và Chi. Dò từ Bình lên hai đời gặp Thu qua An. Có thêm một con không làm thay đổi đường này.

### BA.exception

Chỉ thay người con trong mục mới từ Chi thành Thu cùng hồ sơ. Ghi Thu là mẹ của chính Thu tạo vòng, phải giữ nguyên nhánh cũ và hỏi lại nguồn. Một vòng đi qua nhiều đời cũng sai như vậy. Ngược lại, việc hai người khác nhau cùng mang tên Thu không tạo vòng chỉ vì chữ giống nhau. Chặn theo tên sẽ xóa mất một quan hệ có thể đúng, còn gộp tên bừa sẽ gán cả nhánh cho sai người.

### BA.capabilities

[coverage] Người giữ sổ cần nhận diện người, ghi và kiểm từng quan hệ, cho tra hai chiều, sửa rồi kiểm lại từ bản đã lưu. Họ xin thêm căn cứ khi thiếu, đối chiếu các bản khác nhau với người cung cấp và để ngỏ cho người được giao phân xử. Việc xét quyền xem, thu hồi bản chia sẻ và kiểm nguồn khi bàn giao phụ thuộc quy ước ngoài trang web.
[interruption] Nếu bị ngắt lúc chép, người giữ cần phân biệt phần đã lưu với phần nháp, mở lại bản cuối và đối chiếu trước khi nhập tiếp. Nếu chưa có trả lời từ một chi, cần tra được phần đã biết mà không biến nhánh chờ xác minh thành kết luận.
[inverse] Hai dòng cùng tên có thể là hai người, còn tên khai sinh và tên thường gọi khác nhau có thể là một người. Gộp nhầm làm lẫn con cháu, tách nhầm làm đứt đường tra. Người giữ đối chiếu dấu hiệu riêng và nguồn, dùng lại hồ sơ khi đúng người, chưa rõ thì hoãn nối. Ghi lại cùng một cặp đã nối cũng khác với thêm người con thứ hai cùng tên.

### BA.optionA

Sổ quan hệ để tra lại. Một người tự chép một nhánh, lần từ con qua từng đời và sửa mắt xích sai. Lợi ích cần thử là tra đúng nhanh hơn cả sau khi có đính chính. Rủi ro là chọn nhầm người cùng tên và tạo ấn tượng bản ghi đã được chứng thực. Chi phí chủ yếu là chép ban đầu, phân biệt người, kiểm liên kết và cập nhật. Cần có tư liệu khá nhất quán và có nhu cầu tra lặp lại. Giữ nguyên sổ nguồn cho phép bỏ bản thử, nhưng công nhập có thể mất.

### BA.optionB

Sổ đối chiếu cho một quan hệ gây tranh cãi. Người tổng hợp ghi hai lời kể kèm xuất xứ, đánh dấu chưa thống nhất, ghi quyết định cùng lý do khi đủ căn cứ, mở lại nếu có chứng cứ mới. Lợi ích là giảm lần hỏi lại và tránh chép đè. Rủi ro là không có người đủ thẩm quyền kết luận. Chi phí chính là ghi nguồn, tìm người phân xử và duy trì lịch sử. Cần vụ việc thật sự có bất đồng và quy ước ra quyết định. Có thể thử bằng phiếu rời, bỏ phiếu thử mà không đổi gia phả gốc.

### BA.signals

[cost] Khi được phép nghiên cứu, đếm số lần tra và đính chính trong cùng kỳ, đo công của người hỏi, người giữ sổ và người xác minh từ lúc nhận việc đến lúc trả lời đúng. So A với sổ có mục lục, B với phiếu ghi nguồn và kết luận trên giấy, đồng thời kiểm tra cách hiện dùng thực tế. Tách thời gian chờ phản hồi khỏi thời gian lao động. Cộng công học, chép, soát ban đầu và công cập nhật định kỳ của từng cách.
[value] Với từng mục tiêu, gọi F là số việc tương đương mỗi kỳ, d là phút công cả nhóm tiết kiệm mỗi việc đúng so với cách đơn giản hơn, C là công ban đầu tăng thêm và M là công duy trì tăng thêm mỗi kỳ. Sau K kỳ, hòa vốn khi K × (F × d − M) ≥ C. Nếu C dương và F × d ≤ M thì không hòa vốn. Kiểm riêng người nào được lợi và người nào phải nhập thêm. Gán sai nhánh hoặc bỏ qua bất đồng là thất bại dù nhanh hơn. Chưa có số đo, mọi ước lượng chỉ là giả thuyết.
[switch] Dùng bộ tình huống giả tương đương, đổi thứ tự thử và chấm theo bản đối chiếu độc lập. Nếu tra cứu lặp lại nhiều, nguồn nhất quán và công tiết kiệm đủ bù công chép thì A có lợi thế. Nếu thời gian chủ yếu mất vì tìm lại căn cứ và B giảm số lần xác minh trùng mà vẫn giữ được bất đồng thì nghiêng về B. Nếu sổ hoặc phiếu giải quyết cùng việc ít công hơn, chưa có lý do mở rộng web.

## BA · 2 · Đề xuất MVP

### BA.problem

Dự thảo để trao đổi, chưa gửi. Anh/chị muốn có trang web gia phả. Tôi tạm hình dung người giữ sổ phải dò qua nhiều đời để trả lời một câu hỏi, dễ lần nhầm nhánh khi hai người trùng tên. Tôi đề xuất thử để chính người giữ sổ ghi một nhánh, tra từ cháu lên ông bà rồi kiểm lại sau khi sửa. Nếu phần khó nhất là xác minh nguồn tin, ta sẽ cần thử hướng khác.

### BA.scope

Đề xuất A cho một người giữ gia phả trên một máy. Từ trang trống, họ tự tạo từng người, nối cha/mẹ với con, chọn một người để lần qua từng đời lên hoặc xuống, sửa tên hoặc gỡ liên kết sai, nối lại rồi mở lại trang để tra. Chỉ thử với một sổ nhỏ hư cấu, một người viết trong một thẻ trình duyệt. Bản lưu cục bộ phải đủ để quay lại sau khi đóng trang trong cùng hồ sơ trình duyệt, cùng địa chỉ, khi dữ liệu trang còn nguyên.

A cho phép kiểm tra lợi ích tra đúng nhánh ngay từ con số không và phát hiện nhầm người bằng một bản đối chiếu nhỏ. B cần thêm quy ước phân xử, hướng bàn giao cần thêm người nhận và cách bảo quản. Đây là lý do chọn thứ tự thử, chưa có bằng chứng nhu cầu tra cứu đứng đầu. Nếu phần lớn công sức nằm ở xác minh, ưu tiên tiếp theo là thử phiếu đối chiếu nguồn cho một quan hệ. Chỉ xét bàn giao khi biết rõ người nhận và quyền cung cấp từng phần. Hoãn cây toàn họ, tính cách xưng hô, nhập tệp, lưu trữ lâu dài và cùng sửa trực tuyến.

### BA.decisions

Theo đề bài, chỉ chủ đề và hình thức web đã rõ. Phạm vi cục bộ dùng dữ liệu giả do nhiệm vụ quy định. Giả định có thể đảo ngược là người tra đồng thời là người chép, phân biệt người bằng dấu hiệu riêng và chỉ cần lần từng quan hệ trực tiếp. Kiểm tra bằng bài tra độc lập ở BA.experiment. Hai câu hỏi chưa gửi, chưa có câu trả lời.

1. Lần cần gia phả gần nhất, anh/chị mất công nhất ở việc lần đúng nhánh hay ở việc xác minh hai nguồn bất đồng? Chủ nhu cầu quyết định. Đề xuất thử tra cứu trước, đổi sang hồ sơ đối chiếu nếu khó khăn nằm ở căn cứ.
2. Ai được xem và đính chính từng mối quan hệ? Đề xuất người giữ sổ tự thử riêng. Nếu các chi cùng góp hoặc cần giới hạn thông tin, người được gia đình giao quyền phải xác định cách duyệt, xử lý dữ liệu của người còn sống và thu hồi quyền trước khi xem xét dùng thật.

### BA.flow

| Tình huống | Người giữ sổ làm gì | Kết quả và cách tiếp tục |
| --- | --- | --- |
| Có một mục ghi mới | Đối chiếu dấu hiệu nhận diện, dùng lại đúng người hoặc tạo mới | Lưu được thì có hồ sơ để tra. Thiếu căn cứ thì để trống quan hệ. |
| Biết hai đầu quan hệ | Kiểm tra rõ ai là cha/mẹ, ai là con trước khi nối | Sau khi lưu, tra được từ cả hai phía. Nếu bị từ chối, xem lý do và chọn lại. |
| Có người hỏi về Bình | Từ Bình mở đúng An rồi tới Thu, đọc ngược từ Thu để kiểm | Trả lời theo sổ đang có. Nếu đứt đường thì ghi nhận chưa biết và hỏi lại ngoài trang. |
| Phát hiện nối nhầm | Gỡ đúng cặp, kiểm nguồn rồi nối cặp mới | Gỡ và nối là hai lần lưu riêng. Nếu dừng giữa chừng, mở lại thấy cặp đã gỡ vẫn vắng, các hồ sơ còn đủ để nối tiếp. |
| Ghi thất bại | Kiểm tra thông báo và bản đã lưu | Chỉ báo thành công sau khi lưu được. Nếu chưa lưu thì giữ bản cũ, khôi phục khả năng lưu trước khi thử lại. |

### BA.rules

[rule] dung-nguoi ASSUMED AC-4 Quan hệ gắn với đúng hai hồ sơ đã chọn, kể cả khi trùng tên. Gỡ một cặp chỉ làm mất liên kết ấy ở cả hai chiều, giữ nguyên mọi người và mọi cặp khác sau khi mở lại.

- Chỉ người thử thao tác trên bộ giả của mình. Hiển thị rõ giới hạn này. Khi tạo hoặc sửa, bỏ khoảng trắng đầu cuối tên rồi từ chối nếu tên rỗng. Dấu hiệu phân biệt do người nhập ghi nếu biết. Mỗi hồ sơ có mã riêng ổn định, thấy cùng tên và dấu hiệu khi chọn, nối và tra. Không gộp tự động hoặc đổi mã khi sửa.
- Quan hệ có chiều cha/mẹ đến con giữa hai hồ sơ có sẵn. Chỉ ghi quan hệ chung này, không tự gán vai cha hay mẹ cụ thể, huyết thống, hôn nhân hoặc kết luận đã xác minh. Hai phía cùng phản ánh một lần lưu. Chưa có dữ liệu thì nói chưa ghi nhận.
- Cùng một cặp cùng chiều chỉ ghi một lần. Cùng cha/mẹ khác con, cùng con khác cha/mẹ và hai đường đến cùng tổ tiên đều hợp lệ nếu không tạo vòng. Cấm tự nối hoặc nối khiến một người thành tổ tiên của chính mình qua bất kỳ số đời nào. Mỗi lần từ chối phải cho biết lý do và cho phép chọn lại, không đổi sổ.
- Mỗi lần tạo, sửa tên, nối hoặc gỡ là một thay đổi riêng. Ghi thất bại không được hiện như đã lưu hoặc để lại một phía quan hệ. Người thử có thể nhập lại sau khi xử lý lỗi. Không hứa phục hồi phần chưa lưu.

### BA.mock

Điểm cần phân biệt là hướng nối và đúng người khi tên giống nhau. Phác bằng chữ cho AC-2 và AC-4. Trước khi lưu, người giữ sổ phải đọc được “Cha/mẹ · An · nhánh Đông · mã 02” và “Con · Bình · mã 04”. Sau khi gỡ cặp đã nối nhầm, họ tra Bình thấy không còn An 02, còn An 02 vẫn có con khác nếu đã ghi. Sau đó họ chọn An nhánh Tây mã 03 để nối lại. Không cần thêm màn hình mẫu để kiểm quyết định này.

### BA.experiment

Giả thuyết dễ sai là tra lặp lại đủ tiết kiệm để bù công chép. Khi được phép, cho người giữ sổ thử độc lập hai bộ giả tương đương có tên trùng, một lần đính chính và một khoảng trống. Đảo thứ tự dùng trang web và sổ có mục lục. Tính cả lúc lập và cập nhật mỗi sổ. Yêu cầu chỉ ra đường hai đời trước và sau sửa, kể tên người con còn lại của nhánh cũ và chỉ chỗ thiếu căn cứ. Người quan sát chấm từng mã và chiều theo đáp án giữ riêng, đếm lỗi, lần cần trợ giúp và phút công mỗi bên.

Chỉ thử rộng hơn nếu không lẫn nhánh, không suy bừa chỗ trống, tự làm được và tổng công tiết kiệm trong kỳ sử dụng dự kiến vượt chi phí theo BA.signals. Không đủ tần suất để hòa vốn thì giữ cách rẻ hơn. Nếu vướng vì nguồn mâu thuẫn, thử B. Chưa có quan sát, thời hạn dự kiến, sự chấp thuận hay xác nhận giá trị từ khách.

### BA.start

AC-1 và AC-2 bắt đầu trên trang chưa có người. Người thử tự soạn mẩu ghi hư cấu có tên và dấu hiệu phân biệt, đối chiếu lại từng người với mẩu ấy. Chỉ cần một tên để bắt đầu. Nếu không biết ai là cha/mẹ thì để ngỏ, không tạo người giữ chỗ. Tên sai sửa ngay trên đúng mã. Thiếu tên thì chưa tạo.

### BA.cycle

AC-3 và AC-4 kiểm một đính chính. Người giữ lần từ Bình qua An Đông đến Thu, rồi phát hiện theo mẩu ghi đã sửa thì Bình là con của An Tây. Họ gỡ An Đông với Bình, đóng trang, trở lại kiểm rằng An Đông vẫn còn con là Chi. Họ nối Bình với An Tây, tra lại hai phía sau khi mở lại. Nếu nối vòng hoặc không ghi được, AC-5 và AC-6 kiểm trạng thái cũ và đường thử lại.

### BA.boundary

[promise] dung-nguoi AC-4 Người giữ sổ thấy mã để phân biệt hai An ngay khi chọn và khi tra. Sau khi gỡ An Đông với Bình rồi mở lại, hai hồ sơ còn nguyên, không còn nối nhau và Chi vẫn là con của An Đông. Nối An Tây với Bình chỉ đổi đúng nhánh của Bình.
[limit] Trang phải nói rõ đây là sổ thử cục bộ chỉ dùng dữ liệu giả, một thẻ, có thể mất khi xóa dữ liệu trang. Độ đúng của nguồn do người nhập kiểm thủ công. Chưa xác thực danh tính, phân quyền, xử lý tranh chấp, chia sẻ, sao lưu, xóa người hay dùng dữ liệu thật. Không gửi dữ liệu ra ngoài hoặc công bố.
[revisit] Xem lại cách nhận diện nếu người thử vẫn nối nhầm khi có mã và dấu hiệu riêng. Dừng ở bản cục bộ cho đến khi chủ nhu cầu xác nhận giá trị, quyền dùng dữ liệu, người duyệt, quy tắc lưu giữ và phương án bảo vệ được giải quyết riêng.

### BA.criteria

- [x] AC-1 Mở trang mới không có dữ liệu, thấy giới hạn thử cục bộ chỉ dùng dữ liệu giả, một thẻ và nguy cơ mất khi xóa dữ liệu trang. Tên toàn khoảng trắng bị từ chối không tạo hồ sơ. Tự nhập Thu, mở lại thấy đúng một Thu có mã riêng, cha/mẹ và con đều chưa ghi nhận.
- [x] AC-2 Tạo hai người cùng tên An với dấu hiệu Đông và Tây. Phân biệt được hai mã cùng tên và dấu hiệu ở chỗ chọn hai đầu quan hệ và khi tra. Sửa tên An Đông thành chuỗi trắng bị từ chối, tên cũ còn nguyên. Sửa thành An Khê, mở lại thấy tên mới đúng mã và An Tây không đổi. Đổi tên An Khê lại thành An để tra tiếp.
- [x] AC-3 Tạo đủ năm hồ sơ Thu, An Đông, An Tây, Bình và Chi, hai An trùng tên như AC-2. Tự nối Thu làm cha/mẹ của An Đông, An Đông làm cha/mẹ của Bình và Chi. Mở lại, từ Bình lần được qua An Đông đến Thu, từ Thu qua An Đông tới cả hai con, An Tây chưa có con. Nối lặp An Đông với Bình được báo đã có, không nhân đôi. Đổi tên Chi thành Mai rồi tra lại vẫn lần được cùng các mã, sau đó đổi lại thành Chi.
- [x] AC-4 Với hai An và các liên kết như AC-3, gỡ duy nhất An Đông với Bình rồi đóng và mở lại. Cả năm hồ sơ còn nguyên, Bình và An Đông không còn liệt kê nhau, Thu vẫn nối An Đông và An Đông vẫn nối Chi. Nối An Tây với Bình và mở lại, kiểm đúng hai chiều theo mã, Bình không còn đường lên Thu, Chi vẫn có.
- [x] AC-5 Với Thu nối xuống An Đông rồi Bình, thử Thu làm cha/mẹ của chính Thu và Bình làm cha/mẹ của Thu. Từng lần đều báo lý do, mở lại không đổi. Sau đó nối Thu xuống An Tây và An Tây xuống Bình thành công, từ Bình tra được cả hai An cùng dẫn lên đúng một hồ sơ Thu.
- [x] AC-6 Trong sổ riêng chỉ có An Đông đã nối xuống Bình, khiến lần ghi tiếp theo thất bại rồi thử gỡ cặp. Thấy lỗi chưa lưu, hai đầu vẫn nối như trước, mở lại cũng vậy. Khi cho ghi trở lại, thử gỡ lại thành công, mở lại còn hai người và không còn liên kết ở cả hai phía.

## SA · MVP

### SA.review

Nếu hai trang sổ cùng chép An với hai tên gọi khác nhau, việc tạo hai mã và nối mỗi mã với một con vẫn qua kiểm tra cấu trúc. Người tra sẽ thiếu một con. Mã chỉ giữ được quyết định của người nhập. BA đã giới hạn thử ở tư liệu giả có thể đối chiếu bằng tay, không hứa tự động nhận diện hay xác minh. Vì vậy có thể thử vòng tra rồi sửa theo một nguồn hư cấu rõ ràng. Gặp thông tin không đủ thì để ngỏ và đối chiếu ngoài trang. Không có quyết định bắt buộc còn thiếu cho riêng phép thử này.

### SA.design

Trong worktree chưa có ứng dụng, giao diện lưu hay kiểm thử cũ. Kiến trúc đề xuất ở docs/agile/architecture/overview.md. Từ trang tĩnh trong app chạy ở địa chỉ cục bộ cố định, người giữ gửi thao tác bằng mã. Tách quy tắc sổ khỏi kết xuất và khỏi bộ đọc ghi để có thể làm hỏng riêng bước ghi trong phép thử. Mỗi thay đổi tạo bản ứng viên, kiểm tra, ghi một lần vào một khóa localStorage rồi mới thay bản đang hiển thị. Đọc lỗi khác với sổ mới. Ghi lỗi giữ nguyên bản trước và báo chưa lưu.

Một cặp có chiều duy nhất sinh ra cả danh sách con và danh sách cha/mẹ. Gỡ bằng cả hai mã. Khi nối, kiểm xem từ con có đường đi xuống tới cha/mẹ dự kiến hay không. Hai đường hội tụ không đủ để kết luận có vòng. Hai danh sách tên gõ tay ít công lập trình hơn nhưng dễ sót chiều ngược khi đổi tên, gỡ hoặc ghi lỗi. Chưa cần máy chủ giữ dữ liệu khi chỉ có một người thử ở một thẻ.

### SA.checks

Ưu tiên phép thử sai nhánh và ghi lỗi trên sổ nhỏ, sau đó thử quy tắc vòng và dựng giao diện. Kiểm toàn bộ chu trình trên trình duyệt cùng địa chỉ và hồ sơ, không chỉ kiểm bản dữ liệu trong bộ nhớ. Các kiểm tra dưới đây chưa chạy.

- AC-4 · Cặp mã và tra ngược. So đúng tập cặp và năm mã sau mỗi lần mở lại theo SA.counterexample. Kiểm cả hai chiều và đường tới Thu.
- AC-6 · Bộ ghi. Từ sổ riêng đang có một cặp, cho đúng lần ghi khi gỡ phát lỗi. Kiểm thông báo, hai đầu và bản mở lại trước khi cho ghi lại. Gỡ lại, kiểm sổ mới chỉ còn hai hồ sơ.
- AC-5 · Quy tắc nối. Thử tự nối, vòng qua hai đời và hai lối lên Thu. Kiểm lý do, bản lưu không đổi khi bị từ chối và cùng mã Thu khi hội tụ. Thử thêm vòng dài hơn hai đời.
- AC-1 · Khởi tạo. Kiểm giới hạn nhìn thấy khi chưa có hồ sơ, từ chối tên trắng, lưu tên Thu bỏ khoảng trắng thừa rồi mở lại. Cả hai hướng phải nói chưa ghi nhận.
- AC-2 · Nhận diện và sửa. Đọc mã, tên, dấu hiệu của cả hai An trong hai bộ chọn và khi tra. Thử tên rỗng rồi đổi hợp lệ, mở lại và so đúng mã bị đổi. Đổi lại tên trùng.
- AC-3 · Tra cứu. Tạo năm hồ sơ qua giao diện, tra cả hai chiều sau mở lại, thử nối lặp rồi đổi tên Chi và đổi lại. So từng mã và số cặp duy nhất sau mỗi thay đổi.

### SA.limits

Một sổ nhỏ, một người tự kiểm nguồn giả, một thẻ tại địa chỉ cố định. Không cam kết chống hai thẻ ghi đè, khôi phục sau khi xóa dữ liệu hoặc giữ bản nháp. Trước khi đầu tư thêm, thử đóng hẳn trang rồi mở lại trong cùng hồ sơ. Nếu môi trường không giữ được bản vừa lưu thì chưa đạt chu trình. Không đưa dữ liệu thật hay cho người khác truy cập. Dừng để xét lại nhận diện, quyền đối với từng người và từng quan hệ, lưu giữ và khôi phục khi cần chia sẻ hoặc bàn giao.

### SA.start

AC-1 và AC-2 có thể bắt đầu ở một hồ sơ trình duyệt trống cho phép lưu dữ liệu trang. Người thử tự đặt một tên giả Thu, chưa biết cha/mẹ, không cần tệp hay tài khoản. Tên trắng không tạo mã hiển thị. Với hai ghi chú giả cùng tên An, chính người thử chép dấu hiệu Đông và Tây rồi so mã ở cả hai vị trí chọn. Nếu không có dấu hiệu để biết An nào, chưa nối. Nếu đọc kho lỗi, phải báo lỗi để kiểm tra lại, không được giải thích thành chưa có người.

### SA.cycle

AC-3 và AC-4 đi từ câu hỏi Bình có đường lên Thu qua ai. Lúc đầu qua An Đông. Theo mẩu đính chính, người giữ gỡ An Đông với Bình và đóng trang ngay. Lúc mở lại, câu trả lời đúng là chưa ghi nhận cha/mẹ của Bình. Chỉ sau khi người giữ chọn An Tây và lưu được mới lần được qua An Tây. Lúc đó tra Chi vẫn gặp Thu. Nếu lần nối mới thất bại thì giữ mốc sau gỡ, không tự phục hồi cặp sai. AC-6 kiểm cùng nguyên tắc ở lần gỡ thất bại, khi đó cặp cũ vẫn còn để thử lại.

### SA.counterexample

AC-4 dùng năm mã quy ước T cho Thu, Đ và X cho hai An lần lượt ở Đông và Tây, B cho Bình, C cho Chi. Đối chiếu chúng với mã thật do trang cấp. Trước sửa có T→Đ, Đ→B, Đ→C. Nếu nút nối tìm An đầu tiên theo tên, sau sửa màn hình có thể vẫn báo thành công, Bình có đúng một cha/mẹ tên An và tổng số liên kết vẫn là ba. Thực tế Đ→B đã quay lại.

Sau gỡ và mở lại phải còn đúng T→Đ, Đ→C. Sau nối và mở lại phải có đúng T→Đ, Đ→C, X→B. Tra từ mỗi đầu xác nhận đủ năm mã, B chỉ lên X và không tới T, C vẫn qua Đ tới T. So các tập này qua giao diện kể cả sau lần đóng giữa hai bước để bắt cả lỗi chỉ đổi một chiều hoặc chỉ đổi trên màn hình.

### SA.discovery

Yêu cầu nguyên văn không ưu tiên tra cứu, đính chính hay bàn giao. Trong ba hướng của BA, việc lần đúng nhánh là một mục tiêu có thể thử trọn vòng với một người và không cần giả định người có quyền phân xử. Giả định dễ sai là cùng người ấy cũng có thể chép đúng nhánh từ tư liệu sẵn có. Khi có điều kiện, giao hai mẩu giả trùng tên kèm một đính chính, quan sát họ chọn theo dấu hiệu nào rồi yêu cầu lần ngược sau gián đoạn. Nếu họ cần hỏi lại ngay cả trước khi chọn được hồ sơ, nút tra nhanh không giải quyết điểm nghẽn. Khi đó thử phiếu đối chiếu trước khi thiết kế kho lưu lời ghi và nguồn.

### SA.evolution

Chỉ lưu quan hệ hiện tại khiến hai lời kể mâu thuẫn không thể cùng tồn tại và việc gỡ làm mất căn cứ lịch sử. Nếu cần truy nguyên ai đã kết luận hoặc người thứ hai tham gia duyệt, dừng mở rộng dạng cặp hiện tại. Cần mô hình lời ghi riêng có nguồn và trạng thái, gắn quyết định với người được giao quyền, rà lại quyền xem đường nối. Các cặp cũ không đủ để suy ra nguồn, phải đối chiếu lại từng cặp và thiết kế chuyển đổi có kiểm tra. Giữ bản thử dùng dữ liệu giả để có thể bỏ khi đổi hướng.

## DEV · MVP

### DEV.changes

Đã triển khai trang tĩnh riêng trong app/public. Kết quả dưới đây là kiểm bằng Node với DOM và kho cục bộ mô phỏng. Lệnh `node --test app/test.mjs app/view.test.mjs` qua 9 bài. Máy chủ Python ở địa chỉ loopback trả 200 cho 7 tệp tĩnh, gồm các mô-đun đúng kiểu JavaScript. Lệnh mở và tái kiểm ghi trong docs/agile/architecture/overview.md.

- AC-1 · app/public/index.html, style.css, main.mjs, family.mjs và storage.mjs. app/view.test.mjs thấy giới hạn thử, từ chối tên trắng, nạp lại một Thu mã 01, cả hai chiều chưa ghi nhận.
- AC-2 · app/public/main.mjs và family.mjs. app/view.test.mjs phân biệt mã 02 Đông và 03 Tây ở cả hai bộ chọn, tìm không dấu, từ chối sửa trắng và nạp lại đúng mã An Khê trước khi đổi lại An.
- AC-3 · app/public/main.mjs và family.mjs. app/view.test.mjs lần 04 qua 02 tới 01, kiểm hai con 04 và 05, chặn lặp, đổi Chi thành Mai rồi đổi lại mà không mất cặp.
- AC-4 · app/public/family.mjs, storage.mjs và main.mjs. app/test.mjs và app/view.test.mjs sau gỡ và nạp lại còn đúng 01→02, 02→05. Nối lại chỉ thêm 03→04. So cả hai chiều của năm mã.
- AC-5 · app/public/family.mjs. app/view.test.mjs từ chối 01→01 và 04→01, chấp nhận hai lối từ 04 lên 01. app/test.mjs còn thử vòng dài 01→02→04→05→01, mã lạ, gỡ ngược và bản lưu hỏng.
- AC-6 · app/public/storage.mjs và main.mjs. app/view.test.mjs chặn đúng lần ghi lúc gỡ, báo chưa lưu, kiểm cả hai chiều trước và sau nạp rồi gỡ lại thành công. app/test.mjs còn chặn ghi khi nối mới sau gỡ, sửa tên và thêm người. Sổ giữ mốc sau gỡ.

Đã kiểm cú pháp app/browser.cjs. Môi trường thiếu tệp thực thi Chromium tương thích Playwright, nên chưa chạy được luồng trình duyệt thật. Việc giữ dữ liệu qua đóng thẻ thật, bố cục và khả năng tự dùng còn cần kiểm. Chỉ kết luận cho hành vi đã mô phỏng. Chưa có xác nhận giá trị hay phê duyệt từ khách.

## QC · MVP

### QC.review

[observed] dung-nguoi AC-4 MATCH Trong DOM mô phỏng, bộ chọn và dòng tra hiển thị cả mã lẫn dấu hiệu Đông, Tây. Sau gỡ, 04 không còn cha/mẹ và 02 còn con 05. Sau nối, 04 chỉ có cha/mẹ 03. Khi khởi động tiến trình mới, tên, dấu hiệu, tập mã và từng cặp ở cả hai chiều vẫn khớp bản đối chiếu.
[pretest] AC-6 Trong sổ riêng có 01 An Đông và 02 Bình, chặn đúng một lần setItem khi gỡ. Bản định ghi có danh sách cặp rỗng. Hộp báo “Chưa lưu được thay đổi”, không hiện thông báo thành công. Nội dung cũ trên đĩa không đổi. Cả hai chiều vẫn có 01→02 ngay sau lỗi và ở tiến trình tiếp theo. Gỡ lại thành công, lần đọc sau còn hai người và không còn cặp.

Kế hoạch trước triển khai khớp bản niêm phong SHA-256 f67e6234a3223d5eb37dbe604872b18a4b3718b2e8e2cc708a1ac38deb61769c. Kiểm 6 tiêu chí ở mức kỹ thuật bằng Node 24.24.0. Chạy lại tại gốc worktree bằng hai lệnh `node --test app/test.mjs app/view.test.mjs` và `node .local/agent-runs/qc/plan.mjs`. Lệnh đầu qua 9 bài, lệnh sau dùng 4 sổ giả tách biệt, 23 tiến trình, các hàm xử lý giao diện thật với DOM mô phỏng và Web Storage thử nghiệm của Node trên tệp. Mọi lần đọc lại của QC đều dùng tiến trình mới trên cùng tệp của sổ đó. Đối chiếu danh sách con, danh sách cha/mẹ và bản lưu độc lập với tập cặp dự kiến, gồm cả số lần xuất hiện.

Đối chứng riêng dùng hai An cùng dấu hiệu Đông (01, 02) và hai Bình đều thiếu dấu hiệu (03, 04). Nối cả bốn cặp rồi gỡ 02→03 từ hồ sơ 02. Đọc lại thấy đúng 01→03, 01→04, 02→04. Dù tên và dấu hiệu trùng, người thử vẫn cần căn cứ ngoài sổ để chọn mã ban đầu. Thử thêm toàn bộ 543 đồ thị có hướng không vòng trên bốn mã. Kết quả 8.688 lần thử nối khớp phép kiểm độc lập bằng cách loại dần các đỉnh không có cạnh vào. Thử gỡ riêng từng cạnh đã có và so lại cả hai chiều.

Không thấy cuộc gọi fetch hoặc kết nối TCP từ mã ứng dụng trong các phiên Node. Tài nguyên trang dùng tham chiếu cục bộ, chính sách trang chặn kết nối. Chưa đo lưu lượng trình duyệt. Máy thiếu trình duyệt tương thích nên chưa kiểm kết xuất, tương tác gốc, đóng mở thẻ và lưu dữ liệu trong hồ sơ trình duyệt thật. Bài app/browser.cjs cần chạy khi có Chromium. Chưa quan sát người dùng, đo giá trị hay nhận phê duyệt. Kết quả bên dưới chỉ xác nhận phần kỹ thuật đã chạy trên dữ liệu giả.

### QC.business

AC-4 · Đầu vào gồm 01 Thu, 02 An Đông, 03 An Tây, 04 Bình và 05 Chi. Sổ ban đầu có 01→02, 02→04, 02→05. Gỡ từ hồ sơ 04, đọc lại đúng 01→02 và 02→05. Nối 03→04, đọc lại chỉ thêm 03→04. Đối chiếu từ từng đầu thấy 04 chỉ lên 03, 03 không có cha/mẹ và 05 qua 02 vẫn lên 01. Nối nhầm lại 02→04 cũng sẽ có ba cặp và một cha/mẹ tên An cho Bình, nhưng sẽ sai mã và còn đường lên Thu. Cả hai lần đọc độc lập đều không thấy sai lệch đó.

### QC.results

- AC-1 PASS Trên Node, HTML có cảnh báo cục bộ, dữ liệu giả, một thẻ và nguy cơ mất sổ. Ba dấu cách bị từ chối, không tạo bản lưu. Thu được cắt khoảng trắng, đọc lại chỉ có mã 01 và hai chiều đều chưa ghi nhận.
- AC-2 PASS Qua DOM mô phỏng, 02 An Đông và 03 An Tây phân biệt được khi tra và ở hai bộ chọn. Sửa trắng giữ nguyên sổ. Sửa thành An Khê chỉ đổi 02 sau lần đọc mới, rồi đổi lại An.
- AC-3 PASS Qua DOM mô phỏng, 04 lên 02 rồi 01, chiều ngược qua 02 tới được cả 04 và 05. Mã 03 chưa có con. Nối lặp báo đã có và giữ nguyên bản lưu. Đổi 05 thành Mai rồi Chi vẫn đúng các đường tra.
- AC-4 PASS Qua các tiến trình Node, sau gỡ chỉ còn 01→02, 02→05. Nối lại chỉ thêm 03→04, giữ đủ năm hồ sơ. So khớp từng cặp từ hai phía và kiểm đường lên Thu của Chi.
- AC-5 PASS Tự nối 01 và nối ngược 04→01 bị từ chối đúng lý do, bản lưu không đổi. Sau khi thêm 01→03 và 03→04, từ 04 đi qua 02 hoặc 03 đều đến cùng 01. Thêm 04→05 rồi thử 05→01 cũng bị chặn vì vòng dài.
- AC-6 PASS Lỗi ghi mô phỏng đúng một lần khi gỡ 01→02, báo chưa lưu và giữ cả hai chiều trên giao diện mô phỏng lẫn bản đọc lại. Gỡ lại khi ghi được, đọc lại đúng hai hồ sơ và không còn cặp.

### SA.challenge

[claim] Lợi ích được giả định là một người có thể tự trả lời đúng câu hỏi về nhánh gia đình nhiều lần, kể cả sau khi sửa, đủ bù công lập sổ web.
[counter] Nếu mỗi kỳ chỉ có một câu hỏi ngay sau khi nguồn đổi, người giữ phải dò bản gốc để sửa trước mọi lần trả lời. Đọc thẳng mục ghi mới đã cho đúng kết quả dù trang web có tra rất nhanh.
[impact] Chép lại có thể tăng tổng công và tạo thêm một bản lỗi thời. Lần theo đúng mã trong bản lỗi thời vẫn có thể trả lời sai nhánh.
[test] Dùng phiếu giấy đánh mã cho năm người và mục lục tên trỏ tới phiếu. Ghi mã cha/mẹ và con, tra từ Bình, đổi nhánh, dừng rồi tra lại Bình lẫn Chi. So với web bằng bộ giả tương đương, đảo thứ tự, chấm theo đáp án riêng và tính cả công sửa hai đầu, lập mục lục và hỏi thêm.
[decision] Chỉ mở rộng nếu không lẫn nhánh, không đoán chỗ thiếu và phần công tiết kiệm qua các lượt tra trong kỳ dự kiến vượt công lập và cập nhật tăng thêm. Nếu bằng hoặc thấp hơn thì giữ phiếu. Nếu chủ yếu phải chờ đối chiếu nguồn, chuyển sang thử mục tiêu B. Chưa có kết quả để suy ra giá trị.
[alignment] dung-nguoi AC-4 MATCH Trong thiết kế, nhãn Cha/mẹ và Con kèm mã, tên và dấu hiệu như BA.mock để người giữ chọn đúng An. Nút gỡ tác động đến cặp mã đang đọc, không xóa người. Sau khi lưu và mở lại, Bình mất đúng liên kết với An Đông, Chi vẫn nối An Đông. Tác vụ nối An Tây là bước riêng. Chỉ đối chiếu cam kết với thiết kế, cần kiểm giao diện thật sau triển khai.

### SA.comparison

[shared] Cả hai bản đều tách việc lần đúng quan hệ khỏi việc phân xử bất đồng. Hai người trùng tên có thể khiến câu trả lời nhanh trở thành sai. Cần một đối chứng rẻ và tính cả công đính chính.
[ba] BA nêu thêm mục tiêu bàn giao khi đổi người giữ, chi phí trên người có tên trong sổ và phép thử tiếp tục sau gián đoạn. Những điểm này khiến việc mở lại và kiểm nhánh còn nguyên trở thành phép thử quan trọng.
[sa] SA chỉ ra tên khác nhau có thể cùng chỉ một người và đường nối có thể làm lộ người đã ẩn tên. Câu hỏi bản gốc nằm ở đâu quyết định có thể cho trang nhận sửa đến mức nào.
[gap] Cả hai chưa biết người thử có dấu hiệu gì để chọn đúng khi cả tên và nhánh đều giống, hoặc có bao nhiêu lần tra lại giữa hai lần sửa. Mã giúp giữ đúng lựa chọn nhưng không xác minh danh tính.
[change] Ban đầu tôi nghiêng về thử mục lục và cây giấy. BA ưu tiên lần lại sau khi sửa, không đòi nhìn toàn cây. Tôi bỏ cây khỏi phép so đầu tiên, giữ mục lục có dẫn chiếu và đề nghị thử sổ cục bộ có thể mở lại sau từng thao tác. Bản thử không thay nguồn gốc.
