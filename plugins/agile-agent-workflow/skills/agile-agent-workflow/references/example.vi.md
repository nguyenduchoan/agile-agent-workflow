# Từ một câu của khách tới một lát cắt có thể kiểm thử

> Tôi muốn làm web đặt lịch cho salon.

Đây là bài tập giả lập. Chỉ câu trên là đầu vào. Các câu trả lời, dữ liệu và thiết kế bên dưới
đều để minh họa. Không dùng làm yêu cầu mặc định cho khách khác.

## Domain Discovery trước khi đề xuất

### BA.brief

Tôi muốn làm web đặt lịch cho salon.

### BA.knowledge

Khách chỉ nêu web đặt lịch. Có thể tiệm muốn bớt chờ trả lời. Chưa biết cách phân ca.
Tạm giả định lễ tân có thể cung cấp lịch. Chủ tiệm cần xác nhận nguồn, công suất và quyền chốt.

### BA.goals

Khách phải chờ tiệm trả lời có thể tự lấy được giờ trong một lần truy cập.
Nếu tiệm mất doanh thu vì khách không đến, kết quả đáng đo lại là số ca được trả sớm và có khách khác đặt.

### BA.journey

Chưa có lịch, chủ tiệm phân ca, lễ tân kiểm tra với nhân viên rồi mở giờ. Khách hẹn,
kiểm tra lại trước khi đến và nhận dịch vụ. Khi nhầm giờ, lễ tân đối chiếu xác nhận,
chủ tiệm xử lý tranh chấp. Khách quay lại để đổi giờ hoặc đặt lần sau.

### BA.domain

Nhân viên có ca làm, mỗi dịch vụ chiếm một khoảng trong ca. Lịch phân công do tiệm quản lý.
Yêu cầu có thể bị từ chối hoặc trở thành cuộc hẹn rồi được thực hiện, hủy hoặc ghi nhận vắng mặt.
Chỉ người có thẩm quyền mới được giải phóng chỗ đã giữ.

### BA.example

[scenario] slotA Lan chọn ca 10 giờ còn trống và nhận một mã đối chiếu.
Lan đã nhận mã hẹn 10 giờ. Mai chọn cùng nhân viên, cùng giờ thì phải chọn lại vì chỗ đã thuộc về Lan.

### BA.exception

[variant] slotB Cùng yêu cầu nhưng bị mất phản hồi sau khi lưu.
Nếu chính yêu cầu cũ của Lan đến lại sau mất mạng, phải trả mã cũ. Báo hết chỗ có thể khiến Lan đặt thêm ca.

### BA.capabilities

[loss] Chỉ ghi giờ sẽ gộp hai thợ, phải giữ định danh thợ khi đổi lịch.
[coverage] Lễ tân kiểm tra ca từ mở lịch đến đối soát, dừng nhận khi hai nguồn khác nhau hoặc thiếu ca.
[interruption] Khi mất phản hồi, tìm mã cũ trước khi lập yêu cầu mới.
[inverse] Hai người đặt cùng giờ không thể nhận chung một mã, một khách gửi lại cũng không nên nhận hai mã.

Tiệm cần công bố sức phục vụ và đối soát. Khách cần biết giờ có thể đặt, bằng chứng giữ chỗ và cách báo thay đổi.
Nhân viên cần lịch làm thực tế. Lễ tân có thể nhận thay đổi qua điện thoại nếu ghi được vào cùng lịch.

### BA.optionA

Tự chốt một dịch vụ giảm chờ ngay. Cần lịch chung và thử tranh chỗ, tốn công đồng bộ,
có thể ngừng nhận mới nhưng vẫn phải giữ hẹn đã xác nhận.

### BA.optionB

Nhận yêu cầu rồi để lễ tân gọi xác nhận giúp thử nhu cầu trước khi đầu tư đồng bộ.
Chi phí xây thấp, dễ quay về điện thoại nhưng phụ thuộc ca trực và có nguy cơ khách vẫn chờ lâu.

### BA.signals

[cost] Giả sử lễ tân mất 4 phút mỗi cuộc gọi, phải chuẩn bị 30 phút mỗi tuần.
[value] K*(F*d-M)>=C với K tuần, F lượt/tuần, d phút tiết kiệm/lượt, M chênh công tuần và C chênh công đầu so với điện thoại tính bằng phút. Nếu còn 1 phút hỗ trợ mỗi lượt, 10 lượt mỗi tuần mới bù công chuẩn bị, chưa kể xây dựng.
[switch] Nhiều cuộc bị lỡ và khách tự điền được | Thử đặt lịch giới hạn | Khách vẫn cần nhân viên nhập hộ | Giữ kênh điện thoại | Chủ tiệm dừng nếu nhân viên từ chối tăng ca

Đo thời gian phản hồi và xem cách ghi lịch tại quầy. Nếu lịch rời rạc thì ưu tiên duyệt tay.
Nếu khách bỏ đi khi phải đợi và tiệm quản lý được một nguồn duy nhất, tự chốt có lợi hơn.

## Sau khi BA chạy domain-discovery

Lúc này mới đề xuất và thảo luận. Phần dưới minh họa bước tiếp theo, không điền trước vào hồ sơ.

“Em hiểu khách muốn tự chọn giờ trên web. Em đang giả định tiệm muốn giảm việc nhắn tin qua lại.
Nếu mục tiêu chính là giảm khách đặt rồi không đến, mình sẽ ưu tiên một hướng khác.

Em đề xuất thử một dịch vụ ở một cơ sở. Khách chọn 10 giờ, xem lại thông tin và xác nhận.
Lễ tân thấy lịch vừa đặt. Nếu người khác lấy mất giờ đó trong lúc khách đang nhập, web giữ lại
thông tin trên màn hình và mời chọn 10 giờ 30. Mình cần thống nhất ba việc trước khi chốt luồng.”

| Câu hỏi cho chủ tiệm | Khuyến nghị ban đầu | Nếu câu trả lời khác |
| --- | --- | --- |
| Khách cần giảm thời gian chờ tiệm trả lời hay tiệm muốn giảm lượt vắng mặt? | Đo số lượt tự đặt thành công nếu ưu tiên giảm chờ. | Nếu ưu tiên giảm vắng mặt, kiểm chứng nhắc và hủy hẹn trước khi mở rộng lịch. |
| Bấm xong là có lịch hay vẫn phải đợi lễ tân duyệt? | Xác nhận ngay nếu mọi kênh dùng chung lịch. | Nếu còn sổ giấy độc lập, hiển thị “Đã gửi yêu cầu” và quy định người duyệt, hạn trả lời. |
| Một giờ có thể phục vụ mấy người? | Bắt đầu với một nhân viên và dịch vụ 30 phút nếu đúng thực tế. | Nếu có nhiều nhân viên hoặc dịch vụ dài ngắn khác nhau, cần kiểm tra cả khoảng thời gian và tài nguyên. |

**Phác nhanh để hỏi lại** — Sau khi chọn giờ, khách thấy “Cắt tóc · 10:00–10:30 · Xác nhận”.
Nếu hết chỗ, thay nút bằng “Giờ 10:00 vừa có người đặt · Chọn 10:30”. Chưa tự chuyển giờ.
Hỏi chủ tiệm khi nào khách có quyền tin rằng lịch đã được giữ. Dừng ở đây nếu chỉ cần tư vấn.

## Hồ sơ mẫu sau khi làm rõ

Giả sử chủ tiệm chọn giảm chờ, dùng chung lịch, xác nhận ngay và đồng ý thử với một nhân viên.
Các mục BA và SA dưới đây minh họa nội dung thay cho lời nhắc trong hồ sơ MVP.

### BA.problem

Đề bài gốc chỉ nêu đặt lịch trên web. Theo câu trả lời giả lập, khách chờ nhắn tin để biết
còn chỗ. Kết quả cần quan sát là khách tự đặt được và lễ tân thấy cùng một lịch đã xác nhận.

### BA.scope

[priority] Ưu tiên cam kết đúng lịch, cần lịch chung trước, thử ghi sổ với hai khách trước khi xây.
Tổng thể gồm mở khung giờ, chọn dịch vụ, đặt, thay đổi, đến tiệm và xử lý vắng mặt.
Đợt này dùng giờ mở sẵn cho một người, một loại dịch vụ 30 phút, khách chọn và xác nhận,
lễ tân đọc lịch. Đổi hoặc hủy qua điện thoại theo quy trình cũ. Đưa tự hủy vào lượt tiếp nếu
lễ tân mất thời gian xử lý thay đổi. Chưa thu cọc, nhắn SMS hoặc quản lý nhiều cơ sở.

### BA.decisions

[depends] A1 | Chỉ A1 chi phối xác nhận tức thì | Quầy nhập lại khi rớt mạng, khách đợi xác minh, chủ kiểm sổ mỗi ngày | Quầy ngừng nhận khi phát hiện trùng

[risk] A1 VALUE | Quầy cập nhật ngay | Chỉ suy từ luồng giả lập | Hai khách cùng có hẹn | Đối chiếu một buổi với sổ | Chuyển sang chờ xác nhận | Chủ tiệm
Theo kịch bản, chủ tiệm xác nhận một nguồn lịch và khách được chốt ngay. Giả định màn hình
lễ tân đã có đăng nhập. SA phải kiểm tra khi vào dự án thật. Dùng dữ liệu giả khi demo.
Nếu lễ tân vẫn ghi sổ riêng, dừng xác nhận ngay và hỏi lại phương án duyệt thủ công.

### BA.flow

[resume] AC-3 | Khách chưa gửi yêu cầu | Đã giữ chỗ nhưng mất phản hồi | Ca sau tìm mã yêu cầu trong sổ | Nếu không rõ thì dừng và nhờ chủ tiệm đối chiếu

Khách xem giờ trống → chọn 10:00 → nhập thông tin liên hệ → xác nhận. Chọn giờ chưa giữ chỗ.
Khi lưu thành công, khách thấy mã hẹn và lễ tân thấy đúng một lịch. Ca slotA dùng để đối chiếu. Nếu giờ vừa kín, khách chọn
giờ khác và xác nhận lại. Nếu mất phản hồi, khách kiểm tra lại cùng yêu cầu trước khi đặt mới.

### BA.rules

[semantics] {"sets":[],"ordered":[],"failure":"unchanged"}
[effects] {"change":["rows"],"preserve":["staff"],"failure":{"rows":0,"staff":1}}

[contract] R1 AC-1 slotA {"before":{"rows":0,"staff":1},"after":{"rows":1,"staff":1},"keep":["staff"],"forbid":{"rows":2}}
[rule] R1 ASSUMED AC-1 Khách chỉ nhận mã sau khi quầy có lịch hẹn tương ứng.

| Quy tắc | Điều kiện và hành động | Kết quả quan sát được |
| --- | --- | --- |
| R1 | Giờ còn trống khi lưu | Tạo một lịch đã xác nhận. Chỉ lễ tân có quyền xem danh sách chi tiết. |
| R2 | Hai khách khác nhau chọn cùng ca | Chỉ một người thành công. Người còn lại không thấy danh tính người đã đặt. |
| R3 | Cùng yêu cầu, cùng nội dung gửi lại | Trả đúng mã cũ. Không tạo lịch mới và không báo nhầm là người khác vừa đặt. |
| R4 | Cùng mã yêu cầu nhưng đổi giờ | Từ chối dùng lại mã. Người dùng xác nhận một yêu cầu mới cho giờ mới. |

### BA.mock

[distinction] AC-1 | Cùng giờ nhưng hai trạng thái giữ chỗ khác nhau | Nếu chưa xác nhận, khách chưa thể đến | Thử hai trạng thái trên cùng một khung giờ
[experience] AC-1 OTHER | Khách cần biết lịch nào đã chắc chắn | Dùng phiếu thử để đối chiếu giờ đã nhận với lịch quầy | Chỉ nhận yêu cầu vẫn có thể khiến khách đến nhầm

Màn chọn giờ cần ba trạng thái để phân biệt chọn tạm, đã xác nhận và hết chỗ.
Dùng bản phác trong phần phản hồi đầu tiên cho AC-1 và AC-2. Khi mạng chập chờn, hiển thị
“Chưa rõ kết quả · Kiểm tra lại” cho AC-3. Không để khách hiểu nhầm đã có lịch.

### BA.experiment

Cho người thử đặt giờ mà không nhờ lễ tân. Đếm lượt bắt đầu, lượt nhận mã hợp lệ và lượt cần
trợ giúp. Nếu họ gọi tiệm để xác minh dù đã có mã, sửa bước xác nhận trước khi thêm dịch vụ.
Chưa có số liệu thực tế. Chủ tiệm sẽ chọn ngưỡng đạt sau khi đo cách cũ.

### BA.start

AC-1 bắt đầu khi chưa có lịch hẹn. Trong ví dụ này lễ tân mở khung 10 giờ trên lịch chung
đã có, kiểm tra nhân viên rảnh rồi mới cho khách chọn. Nếu không có khung nào, hiển thị
chưa mở lịch và chỉ rõ cách liên hệ. Xác nhận nguồn lịch trước khi dùng dữ liệu thật.

### BA.cycle

AC-1 và AC-3 theo từ lúc chọn ca đến khi khách kiểm tra lại mã, lễ tân mở lại lịch
và xử lý được một cuộc hẹn. Khi mất phản hồi, kiểm tra yêu cầu cũ trước khi đặt mới.

### BA.boundary

[promise] R1 AC-1 Màn xác nhận chỉ báo thành công khi lịch đã lưu.
[limit] Khách không được hứa đổi ca qua màn hình đặt.
[revisit] Xem lại nếu quầy không dùng lịch chung.

Lần này bàn giao luồng đặt và kiểm tra lại. Việc mở ca do lễ tân làm trên lịch hiện hữu.
Giả định này của bài tập phải được kiểm tra. Hủy qua điện thoại, chưa có quy tắc thu cọc.

### BA.criteria

- [ ] AC-1 Với ca 10:00 trống, khách xác nhận thì nhận một mã và lễ tân thấy đúng một lịch. Ca slotA dùng để đối chiếu.
- [ ] AC-2 Khi hai khách xác nhận cùng ca, chỉ một người nhận lịch. Người còn lại có thể chọn lại, không lộ thông tin khách khác.
- [ ] AC-3 Khi đã lưu nhưng mất phản hồi, gửi lại cùng yêu cầu trả đúng mã cũ và vẫn chỉ có một lịch.
- [ ] AC-4 Khi đổi giờ nhưng dùng lại mã yêu cầu cũ, hệ thống từ chối và giữ nguyên lịch ban đầu.

### SA.challenge

[mutation] AC-1 | Thêm hai dòng dù chỉ báo một mã | So số dòng trước và sau xác nhận | Hai dòng loại phương án này
[wrong-state] {"rows":2,"staff":1}

[claim] Việc giữ chỗ ngay có đáng công cập nhật không?
[counter] A1 Lễ tân vừa nhận hẹn điện thoại nhưng bảng giờ vẫn báo trống.
[impact] Khách đi đến tiệm dù không còn thợ.
[test] AC-1 Dùng sổ quầy và gửi mã thủ công rồi đo công tiếp nhận.
[decision] So sánh gửi mã và gọi trực tiếp | Nếu công gửi mã thấp hơn, thử đặt một ca | Nếu quầy vẫn phải gọi lại thì hoãn tự động hóa
[alignment] R1 AC-1 MATCH slotA {"rows": 1, "staff": 1}
Chỉ báo có hẹn khi quầy thấy lịch, nút chọn ca chưa xác nhận.

Nếu khách chỉ muốn biết lịch trống, quy trình giữ chỗ có thể thừa. Thử cho lễ tân công bố
các giờ trống trên một bảng và ghi nhận số lượt vẫn phải gọi lại để xác nhận. Nếu khách
luôn muốn gọi trước, so công cập nhật bảng với thời gian tiết kiệm trước khi làm đặt lịch.

### SA.review

Phản ví dụ cho cách “kiểm tra còn chỗ rồi lưu” là hai trình duyệt cùng đọc được trạng thái trống
trước khi một bên ghi. Tắt nút sau lần nhấn đầu chỉ xử lý được một trình duyệt. Nếu chỉ chặn
trùng giờ, khách gửi lại sau mất mạng sẽ tưởng mình thất bại dù đã có lịch. R3 và R4 cần hai
kịch bản riêng. Nếu BA chưa định nghĩa hai kết quả này, trả về BA trước khi giao Dev.

### SA.discovery

Đề bài không nói ai được xác nhận. Kiểm tra một ca nhận song song tại quầy và trên web.
Nếu lễ tân còn dùng sổ độc lập thì không thể bảo đảm giữ chỗ ngay. Trả BA để xem xét duyệt tay.

### SA.evolution

Khóa theo mã ca cố định gây khó khi dịch vụ kéo dài qua hai ca. Trước khi thêm thời lượng mới,
tách khoảng chiếm dụng theo nhân viên, chuyển dữ liệu hẹn cũ và kiểm tra giao nhau trước khi mở bán.

### SA.design

[journey] AC-1 RESULT LIVE request receipt | Chưa có quyết định của quầy | Không cấp mã khi còn chờ | Có quyết định mới hiện mã đúng giờ, phiếu một chiều
[walkthrough] AC-1 | Chọn giờ rồi xem phiếu xác nhận cùng mã | Gọi trực tiếp để lấy cùng kết quả | Giữ cách gọi nếu người dùng vẫn phải hỏi lại

Giả lập dự án mới dùng một ứng dụng và cơ sở dữ liệu quan hệ. Chọn một giao dịch trên kho lịch
dùng chung thay vì thêm dịch vụ khóa riêng. Mỗi ca có một định danh trong lịch nhân viên.
Ràng buộc duy nhất trên ca ngăn hai lịch cùng chiếm chỗ. Yêu cầu đặt có khóa thử lại gắn với
phiên và nội dung. Lưu kết quả cùng giao dịch. Khi xung đột, tra lại yêu cầu thuộc đúng phiên
trước khi trả lỗi hết chỗ. Không tiết lộ khách đã đặt. Lễ tân đọc qua quyền riêng.
Nếu dùng dự án có sẵn, cần đối chiếu đường ghi lịch và kiểm thử hiện tại trước khi chốt thiết kế.

### SA.checks

[combine] AC-2 | Mỗi chỗ chỉ có một khách | Gửi lại giữ nguyên mã cũ | Khách khác thử đặt trước lần gửi lại | Người cũ giữ mã, người mới không thấy thông tin

1. AC-1 kiểm tra giao dịch tạo lịch và truy vấn của lễ tân cùng trả một mã.
2. AC-2 cho hai phiên ghi đồng thời, đếm đúng một dòng và kiểm tra thông báo không có dữ liệu cá nhân.
3. AC-3 ngắt phản hồi sau khi ghi rồi gửi lại cùng khóa, đối chiếu mã trả về và số dòng.
4. AC-4 giữ khóa, đổi ca, kiểm tra lỗi và xác minh ca thứ hai chưa bị chiếm.

### SA.limits

Ràng buộc duy nhất theo ca chỉ đủ khi các ca rời nhau, cùng độ dài và không có hai nguồn lịch.
Trước khi nhận dịch vụ 45 phút hoặc đổi lịch, cần thiết kế lại quy tắc chồng lấn và giải phóng ca.
Nếu sửa schema thật, áp dụng STRICT kể cả ở MVP.

### SA.start

AC-1 phụ thuộc vào lịch chung do lễ tân duy trì. Mô phỏng mở một ca trên lịch trống,
đối chiếu thời điểm theo giờ địa phương và xác nhận cả hai màn hình cùng thấy ca đó.

### SA.cycle

AC-3 cần thử cả việc khách tải lại sau mất phản hồi và lễ tân mở lại lịch. Đối chiếu mã
và số lịch trong kho, bao gồm khi yêu cầu cũ tới muộn.

### SA.counterexample

AC-3 có thể trả mã đúng trên màn hình nhưng ghi hai lịch. Đếm số lịch và đối chiếu
mã ở phía lễ tân sau khi phát lại yêu cầu. Nếu chỉ xem thông báo thì lỗi này sẽ lọt.

## Cùng bài toán khi tăng độ sâu

| Mốc | BA bổ sung | SA bổ sung | Dev và QC cần chứng minh |
| --- | --- | --- | --- |
| MVP | Thử luồng đặt và phản hồi khi tranh chỗ. | Giao dịch và giới hạn ca cố định. | Demo ca trống, tranh chỗ, thử lại, đổi nội dung. Ghi số dòng và kết quả thật. |
| UAT | Lễ tân A, khách B và C, hai ca giả 10:00 và 10:30. Chủ tiệm đối chiếu lịch và quyết định nghiệm thu. | Chuẩn bị dữ liệu có thể đặt lại, hai phiên riêng, quyền lễ tân, mô phỏng mất phản hồi sau khi lưu. | Chạy từng vai, đối chiếu UI và kho lịch, tái kiểm lỗi. Ghi rõ mục nào còn chờ chủ tiệm xác nhận. |
| PROD | Chốt cách đối soát, ai hỗ trợ khi khách đã có mã nhưng lễ tân chưa thấy lịch và ai được dừng mở đặt. | Đo tải cao điểm, theo dõi trùng ca và lỗi, giới hạn dữ liệu liên hệ, thử khôi phục và tương thích phiên bản cũ. | Diễn tập tắt nhận lịch mới nhưng vẫn đọc được lịch đã đặt. Kiểm tra cảnh báo và không mất lịch sau hoàn tác. |

Không suy ra kết quả kiểm thử từ bản phân tích. Dev và QC chỉ điền bằng chứng sau khi làm trên
hệ thống thực. Xem [quy tắc bàn giao](delivery.md) để chạy hoặc trả lại một bước.
