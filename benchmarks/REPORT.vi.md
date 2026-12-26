# Đánh giá workflow 2.4 và hai lần chạy độc lập

**Ngày 26/12/2026 · Môi trường thử cục bộ · Chỉ dùng dữ liệu giả**

Kết quả đáng chú ý nhất của bài gia phả là hai agent đều tự phân biệt công việc của người tra cứu và người giữ tư liệu trước khi đọc kết quả của nhau. Sau khi đối chiếu, SA đã thay đổi đề xuất ban đầu và nêu được điều kiện nên dừng đầu tư. Bài đồng hồ cho thấy có thể giữ luồng chính chỉ gồm Dev, đồng thời kiểm tra độc lập để đo chất lượng.

## 1. Cách tổ chức và phạm vi kết luận

| Bài | Đầu vào | Luồng chính | Kiểm chứng thêm |
| --- | --- | --- | --- |
| Đồng hồ | “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.” | LIGHT, một Dev sở hữu nhiệm vụ từ đầu đến cuối | BA và SA xem bản gốc riêng biệt. QC nhận hai bản mã nguồn sau sửa để thử đối chứng. |
| Gia phả | “Tôi muốn làm một trang web gia phả” | MVP, BA → SA → Dev → QC | BA và SA đọc độc lập trước khi chốt phạm vi. SA đối chiếu sau bàn giao. |

Tôi chọn lỗi định dạng đồng hồ vì anh chưa chỉ định một bug cụ thể. Đây là bài có lỗi chủ đích để đo khả năng tái hiện và chi phí quy trình. Mỗi lượt chính dùng bốn agent riêng với `fork_turns=none`. Thư mục được tách và các agent được chỉ định giới hạn đọc. Đây là giới hạn ở mức chỉ dẫn trên cùng máy, không có cơ chế cách ly hệ điều hành giữa các agent. Bản ghi cho phép kiểm tra đầu vào và thứ tự bàn giao, không chứng minh tuyệt đối mọi thao tác đọc.

- [Lời giao việc](trials/assignments.json) ghi cả bước điều phối và trao đổi kỹ thuật với Dev. Phần đường dẫn gốc được viết gọn.
- [Hướng dẫn chung cho lượt đọc đầu](trials/independent.md) chỉ mô tả phương pháp. Hai tác giả dùng hai thư mục trống, không nhận gợi ý tính năng, sản phẩm cũ hoặc phản hồi giả của khách.
- [BA trước đối chiếu](trials/mvp/ba/first.md) và [SA trước đối chiếu](trials/mvp/sa/first.md) được lưu kèm mã SHA-256 trước khi tạo nhiệm vụ. BA không đọc bản của SA khi đề xuất. Sau khi BA bàn giao, SA được đọc cả hai bản.
- Dev và QC làm việc với dữ liệu bàn giao trong chính lượt chạy đó. Không đưa hồ sơ các lần chạy trước vào gói cài. Các agent không tự đẩy mã ra ngoài.
- Mốc thời gian của CLI dùng UTC. Các con số dưới đây đo một lượt cụ thể. Không có nhóm đối chứng ngẫu nhiên hay dữ liệu token để suy ra tỷ lệ tăng năng suất.

## 2. Những thay đổi đã triển khai

| Mức | Hạng mục | Cách kiểm tra |
| --- | --- | --- |
| P0 | Chặn lỗi kiểm thử ở cả LIGHT, STANDARD và STRICT | `verify` lưu kết quả, `prepare-close` yêu cầu bộ bắt buộc có tên và đạt. Từ chối các dòng mâu thuẫn như `PASS SKIP`. |
| P0 | Ngăn dùng lại kết quả cũ | So nội dung và chế độ tệp Git, kể cả thay đổi chưa commit và tệp mới không bị bỏ qua. Đối chiếu khi bàn giao, chuẩn bị đóng và tích hợp. `reopen` phục hồi nhiệm vụ cần kiểm tra lại. |
| P0 | Tự phân loại và giảm thủ tục | `route` và `start/adopt` xét ý định, hậu quả và đường dẫn. `check` xét lại diff. DIRECT dành cho thay đổi vụn vặt, LIGHT dùng một Dev khi hành vi đã rõ. |
| P1 | Khám phá phần thay đổi và tái sử dụng kiến thức | `knowledge` đọc quyết định có nguồn trong `domain.json`. `--rule` ghim phiên bản quy tắc. DELTA yêu cầu thay đổi, phần cần bảo toàn, phản biện và hồi quy. |
| P1 | Phản biện mục tiêu | Nhiệm vụ sản phẩm mới yêu cầu `SA.challenge` trước PASS. Khi có hai bản đầu, `SA.comparison` cũng được ràng buộc vào nội dung đã duyệt. |
| P1 | Tách bằng chứng | Theo dõi riêng kỹ thuật, trình duyệt, khả năng sử dụng, giá trị và chấp thuận. `--require-outcome` đưa điều kiện cần thiết thành bắt buộc. |
| P2 | Phân tích độc lập và benchmark | `seal` đối chiếu tác giả, yêu cầu và nội dung hai bản đầu. Chạy hai bài với agent và một bộ 12 tình huống kiểm tra định tuyến bằng mã. |

Bộ phân loại dùng quy tắc nhận diện tiếng Việt, tiếng Anh, mức rủi ro và đường dẫn. Agent cần đối chiếu ngữ cảnh thực tế và chọn `--intent` nếu gợi ý tự động không phù hợp. Mức rủi ro từ chính sách vẫn có hiệu lực. Khai báo `--milestone` dành cho đợt bàn giao sản phẩm. Không tự thêm cờ này vào mọi lỗi trong một dự án đang ở MVP.

## 3. Bài sửa lỗi nhỏ

[BA](trials/clock/ba.md) và [SA](trials/clock/sa.md) tự xác nhận hợp đồng hiển thị đã có. Không cần quyết định nghiệp vụ hoặc kiến trúc mới. [Hai bài test ban đầu](trials/clock/original/src/test_countdown.py) đều qua dù lỗi tồn tại.

Ở [lượt thăm dò](trials/clock/pilot-route.json), bộ phân loại đếm tệp kiểm thử đi kèm như một thành phần sản phẩm thứ hai và đề xuất STANDARD. Sau khi sửa, tôi tạo lại repo từ bản lỗi gốc và dùng bốn ngữ cảnh mới. [Định tuyến chính thức](trials/clock/route.json) cho LIGHT với đúng hai tệp. Gặp tệp xác thực hay nhiều thành phần sản phẩm, mức kiểm tra vẫn có thể tăng.

| Giây | Bản gốc | Bản sửa |
| ---: | --- | --- |
| 59 | 00:59 | 00:59 |
| 60 | 00:60 | 01:00 |
| 61 | 01:01 | 01:01 |
| 6001 | 100:01 | 100:01 |

Dev viết [test hồi quy](trials/clock/change/src/test_countdown.py) và ghi [kết quả thất bại trước sửa](trials/clock/regression-before.txt) rồi thay phép tính bằng [divmod](trials/clock/change/src/countdown.py). [Ba test sau sửa](trials/clock/verify.txt) đều đạt. [QC](trials/clock/qc.md) tạo đầu vào theo chiều ngược lại, dùng từng cặp phút và giây hợp lệ làm đáp án. Bản gốc sai đúng một trường hợp trong 6.060 trường hợp. Bản sửa đúng toàn bộ, vẫn từ chối đầu vào âm.

[Nhật ký chính](trials/clock/run.json) có bốn sự kiện start, verify, prepare-close và close. Không có handoff, Domain Discovery hay Business Review. Từ start đến prepare-close là 46 giây. Số này không gồm chuẩn bị môi trường, quan sát độc lập hoặc chờ tích hợp. Các vai quan sát là chi phí đo thử theo yêu cầu của anh. Workflow thường ngày chỉ đề xuất Dev cho tình huống này.

## 4. Năng lực tự phân tích của BA và SA

### Từng agent tự phát hiện gì?

| Chủ đề | BA khi chưa đọc SA | SA khi chưa đọc BA |
| --- | --- | --- |
| Mục tiêu | Tra quan hệ, giữ tư liệu gốc, theo dõi đề nghị sửa từ các nhà | Nghiêng về tra quan hệ. Đưa đối chiếu lời kể làm giả thuyết cạnh tranh. |
| Nhận diện | Trùng tên, nhiều tên của cùng người, năm sinh khuyết | Trùng tên ở hai chi, tránh gộp theo tên. |
| Quan hệ | Hôn nhân, nuôi dưỡng, huyết thống, thiếu thông tin | Chỉ cho ghi một cha có thể làm sai thực tế. Chưa biết khác với không có quan hệ. |
| Quyền và nguồn | Nguồn mâu thuẫn, quyền phê duyệt, nguy cơ lộ nhánh ẩn qua người thân | Quyền xem người còn sống, ai đưa thông tin, cần giữ hai lời kể khác nhau. |
| Cách thử ít tốn công | So sánh hai phương án cho từng mục đích. Hỏi cách làm hiện tại có thực sự gây khó không. | Danh sách tĩnh có mã, đo khả năng tự tìm đường, hoãn sơ đồ nếu danh sách đủ dùng. |

### BA

[Domain Discovery](trials/mvp/discovery.md) được ghi lúc 21:06:32 giờ Việt Nam. [Đề xuất](trials/mvp/proposal.md) bàn giao lúc 21:09:28. BA nêu ba nhóm người hưởng lợi, phân biệt người giữ sổ với người cần tra, nhận ra một nguồn có thể chứng minh nhiều quan hệ và một quan hệ có thể có nhiều nguồn. BA tự tìm được tình huống ngoại lệ và xác định ai chịu trách nhiệm khi dữ liệu chưa chắc chắn.

**Điểm mạnh nhất** là BA nêu được cách bác bỏ lựa chọn của mình. Cùng một công việc được thử trên phiếu giấy và website với hai bộ dữ liệu tương đương, đảo thứ tự, tính công nhập và sửa. BA đề xuất chỉ mở rộng khi người thử tự đi đúng từng bước và nhanh hơn giấy, hoặc tránh được lỗi mà không tăng thời gian. Chọn sai nhánh thì dừng để xem lại nhận diện.

**Điểm cần nâng** là bằng chứng ưu tiên. BA chọn thử một đường đi lên giữa hai người đã xác định vì có thể kiểm tra bằng một bộ phiếu nhỏ. Chưa biết khách có thường xuyên cần tra như vậy hay chủ yếu cần bảo tồn nguồn. Người dùng cũng có thể chỉ biết một đầu cần tìm. Chưa đo chi phí chép sổ cũ hoặc xác định tần suất sử dụng đủ bù công nhập ban đầu. Không thể suy từ việc làm được bản thử sang kết luận nhu cầu đã được xác nhận.

### SA

[SA phản biện](trials/mvp/review.md) và [thiết kế kiến trúc](trials/mvp/architecture.md) cho thấy SA đã cân nhắc lại đề xuất danh sách tĩnh của chính mình. Dữ liệu nạp sẵn bỏ qua công tạo sổ và nguy cơ gỡ nhầm. Vì thế SA chọn thử cả vòng nhập, tra, đính chính, mở lại. SA vẫn giữ phương án giấy làm đối chứng và nêu điều kiện dừng đầu tư.

**Phản ví dụ tốt nhất** là trước và sau khi đổi nhánh, chữ “Chi → Bình → An” và số quan hệ đều có thể giống hệt nhau. SA yêu cầu kiểm tra mã đích mới, đích cũ phải hết đường, đối chiếu từng cặp sau khi mở lại. SA cũng chỉ ra hai lựa chọn có thể cùng hợp lệ về cấu trúc nhưng chỉ một lựa chọn khớp với phiếu. Đây là rủi ro nghiệp vụ thực sự mà kiểm tra vòng không giải quyết được.

**Điểm cần nâng** là ranh giới giữa tính đúng của sổ và trải nghiệm của người dùng. Khi gỡ và nối lại là hai lần lưu riêng, người quay lại phải nhớ quan hệ nào còn chờ sửa. Nếu hai hồ sơ thực ra là một người thì chưa có đường hợp nhất. Lưu cả sổ trên một máy có giới hạn về độ lớn và khôi phục chưa được đo. SA đã nêu rõ giới hạn dùng một thẻ trình duyệt, chưa có bằng chứng cho dữ liệu thật, nhiều người ghi hoặc triển khai công khai.

### Nhận xét chung

BA thể hiện tốt khả năng mở rộng cách hiểu, mô hình hóa và thu hẹp thành giả thuyết có thể thử. SA thể hiện tốt khả năng tìm kết quả sai vẫn lọt qua kiểm thử và giải thích việc đổi ý. Hai bên cùng thiếu quan sát về tần suất cần tra, chất lượng nguồn và người thực sự chịu công đính chính. Ưu tiên tiếp theo để đánh giá sản phẩm là thử đối chứng đã thiết kế. Những khả năng ngoài phạm vi không tự động trở thành tính năng cần xây thêm.

## 5. Sản phẩm và kết quả kiểm chứng

[Mã nguồn MVP](trials/mvp/app) là sổ gia phả tiếng Việt chạy trên máy. Người thử nhập hồ sơ, phân biệt các hồ sơ cùng tên theo dấu nhận diện và mã, ghi quan hệ, tra một đường từ con lên tổ tiên, gỡ liên kết sai, sửa tên và mở lại sổ. [Thiết kế](trials/mvp/architecture.md) dùng một bản dữ liệu có phiên bản trong localStorage. Giao diện xóa kết quả cũ khi đổi lựa chọn hoặc thay dữ liệu. Không có máy chủ dữ liệu, tài khoản hay đồng bộ.

| Phép đo | Kết quả và giới hạn |
| --- | --- |
| Hồi quy workflow | 153 bài trên Linux, Python 3.12.16. Kiểm tra hai manifest, gói cài, nhánh, bàn giao, CLI và khôi phục nhiệm vụ. Không chạy ma trận GitHub Actions. |
| Phân loại | 12/12 tình huống khớp luồng, độ sâu và mức rủi ro dự kiến. Đây là tập ca thiết kế trước, không phải 12 dự án do agent tự xây. |
| Bằng chứng âm | [Kết quả theo mức](trials/gates.json) cho thấy cả ba mức đều chặn FAIL, SKIP và mã thay đổi sau kiểm thử. Chạy lại đúng phiên bản thì được chuẩn bị đóng. |
| Dev | [Ánh xạ AC tới mã và test](trials/mvp/development.md). 13/13 bài Node đạt, gồm 5 bài dữ liệu và 8 bài xử lý giao diện với đối tượng mô phỏng. Máy chủ loopback trả HTTP 200 đúng loại cho 9 tài nguyên. |
| QC | [Kết quả chi tiết](trials/mvp/qc.md) và [script](trials/mvp/qc-scripts). 1.024 đồ thị năm người, thứ tự mã khác thứ tự thế hệ, 379.775 lượt tra. 24 tiến trình Node kiểm tra thao tác qua nhiều lượt mở với Web Storage trên đĩa. |
| Kiểm tra bổ sung | [Đối chứng độc lập](graph-check.mjs) trên 1.024 cấu hình, 5.120 lần gỡ và 122.880 truy vấn giữa hai mã khác nhau. Tập này giao với tập của QC nên không cộng số liệu thành số tình huống duy nhất. [Kiểm tra HTTP](http-check.py) đối chiếu byte tài nguyên và mã phần tử tĩnh. |
| Trình duyệt | NOT_RUN. Thiếu tệp thực thi Chromium và trình duyệt Playwright trong môi trường. Chưa xác nhận bố cục, bàn phím, trình đọc màn hình hoặc lưu bền trong một hồ sơ trình duyệt thật. |
| Khả năng sử dụng, giá trị và chấp thuận | NOT_RUN, NOT_VALIDATED và PENDING. Không quan sát người dùng, không diễn vai khách hàng, không có phép đo so sánh với giấy. |

### Giới hạn cụ thể còn lại

Tôi thử tạo một người con và ba người cùng tên An, không có ghi chú. Cả ba liên kết đều được lưu và đọc lại, đường đi đến từng mã đều tồn tại. BA đã ghi rõ bản thử không kiểm tra số lượng cha mẹ sinh học. Đây là ranh giới đã chọn, nhưng người đọc có thể hiểu nhầm mức xác minh khi giao diện nói về cha mẹ ruột. Cần xác định ai đối chiếu các phiếu và xử lý nghi vấn trước khi dùng cho sổ thật.

Điều kiện quan trọng nhất để đánh giá hướng sản phẩm là người thật có nhận đúng hai đầu mà không cần nhắc, sau một khoảng gián đoạn và đính chính hay không. Các phép thử tự động đều biết đáp án. Một trang hiển thị đường đi đúng theo mã vẫn có thể dẫn người dùng đến kết luận sai nếu họ đã chọn nhầm hồ sơ.

### Tái sử dụng sau đợt thử

[Bản ghi bốn loại thông tin](trials/mvp/post-trial/domain.json) được tôi trích sau khi các vai đã hình thành quyết định, chỉ dùng cho phép thử tái sử dụng. Trong bản phát lại, sau khi đóng MVP, CLI đọc tệp này, ghim quy tắc IDENTITY vào một nhiệm vụ DELTA mới rồi hủy nhiệm vụ thăm dò. Không nạp tệp này vào lượt đọc đầu của bất kỳ agent nào. Chỉ câu khách nói được đánh dấu CONFIRMED.

Bản triển khai dùng lệnh kiểm thử có mã thoát và nhận diện một số định dạng báo bỏ qua phổ biến. Với công cụ tự viết, cần đặt mã thoát khác 0 khi kiểm tra bắt buộc chưa chạy. Xác nhận thủ công bằng `--result` phụ thuộc vào người báo cáo. Dấu kiểm tra chỉ ràng buộc tệp Git và tệp mới không bị bỏ qua, không xác minh chất lượng lời giải, dữ liệu ngoài dự án hoặc môi trường chạy.

## 6. Nghiệm thu và phát lại

**QC đạt 9/9 tiêu chí kỹ thuật trong môi trường thử.** Lượt kiểm cuối dùng 24 tiến trình qua sáu bộ dữ liệu. Bốn hồ sơ cùng tên và cùng dấu nhận diện vẫn sửa đúng cặp khi QC chọn theo mã. Kiểm tra này cho thấy ứng dụng giữ đúng mã, còn việc con người chọn đúng mã vẫn là giả thuyết.

| Bước trong [nhật ký MVP](trials/mvp/run.json) | Giờ Việt Nam ngày 26/12/2026 | Bằng chứng |
| --- | --- | --- |
| Ghi nhiệm vụ | 21:04:35 | Đã nhận hai bản đầu có tác giả và mã kiểm tra riêng |
| Domain Discovery | 21:06:32 | 11 trường, một lượt ghi trước đề xuất |
| BA → SA | 21:09:28 | Chín tiêu chí và phạm vi thử |
| SA duyệt | 21:12:39 | PASS có lý do, chỉ cho thử cục bộ |
| Dev kiểm chứng | 21:23:41 | 13 bài kiểm thử và 9 tài nguyên |
| QC kiểm chứng | 21:28:37 | Khớp dấu mã nguồn của Dev, thêm đối chứng độc lập |
| Chuẩn bị đóng | 21:28:44 | Đủ điều kiện kỹ thuật |
| Đóng trong repo thử | 21:29:14 | Git xác nhận tích hợp cục bộ |

Tôi đã chạy lại hai hồ sơ bằng [chương trình phát lại](replay.py) trong hai repo mới. Cả hai dấu mã nguồn gốc khớp. Luồng sửa lỗi kết thúc ở LIGHT và MVP kết thúc ở STANDARD với đầy đủ bước Discovery. Nội dung BA, SA, Dev đã duyệt và mã kiểm tra quyết định của SA khớp bản lưu. Bước thử dùng lại kiến thức đã chọn DELTA. Xem [kết quả phát lại](trials/replay.txt).

Trong lúc hai thử nghiệm đang chạy, tôi hoàn thiện bộ phân loại tệp kiểm thử và cách nhận diện kết quả bỏ qua của nhiều trình chạy. Mỗi dự án thử giữ nguyên bản cài từ lúc khởi tạo. Việc phát lại kiểm tra khả năng xử lý chính các hồ sơ này bằng mã phát hành cuối cùng. Không dùng kết quả phát lại để tính thêm lượt agent độc lập.

Chưa thể kết luận độ chính xác trên mọi lĩnh vực hoặc mức tiết kiệm token. Để đo tiếp, nên giữ nguyên đề bài và giới hạn vận hành, đổi ngữ cảnh mới ở mỗi lần, ghi số phát hiện riêng có căn cứ của BA và SA, số quyết định thay đổi sau đối chiếu, lỗi lọt qua và số lượt giao việc không cần thiết. Chỉ đưa đáp án kiểm tra cho người chấm sau khi agent hoàn thành.
