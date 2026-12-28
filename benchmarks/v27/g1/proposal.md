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

- [ ] AC-1 Mở mới thấy sổ trống và giới hạn thử cục bộ dữ liệu giả, không gửi dữ liệu ra ngoài. Tên toàn khoảng trắng bị từ chối. Tự thêm An với dấu Bến, mở lại còn đúng một người chưa có liên kết. Thêm “ an ” với dấu “BẾN” bị chặn, sửa dấu sang Đồi thì thấy đủ hai An riêng.
- [ ] AC-2 Từ hai An, tự thêm Tâm, Phúc, Mai, Sơn, Liên, Tú rồi nối Tâm → An (Bến), Phúc → An (Đồi), An (Bến) → Mai và Sơn, Liên → Mai, Mai → Tú. Mở lại tra từng bước từ Tú qua Mai thấy cả Liên và An (Bến), qua Bến tới Tâm, từ Phúc qua Đồi chưa có con. Thử nối lại Liên → Mai, Mai → Mai và Tú → Tâm đều bị chặn, giữ đủ sáu cặp.
- [ ] AC-3 DOI Trên sổ AC-2 chọn thay An (Bến) của Mai bằng An (Đồi), thấy đủ con, cũ, mới trước khi ghi một lần. Mở lại có đúng tám người, đúng sáu cặp gồm Tâm → Bến, Phúc → Đồi, Bến → Sơn, Đồi → Mai, Liên → Mai, Mai → Tú. Tra cả hai chiều từ Tú về Phúc và từ Tâm đến Sơn, Bến không còn Mai. Thử lại với thứ tự tạo hai An đảo ngược và đổi ngược về Bến phải trả đúng sáu cặp ban đầu sau khi lưu lại.
- [ ] AC-4 VONG Từ sổ AC-2 thêm Tú → An (Đồi) rồi thử thay Bến bằng Đồi cho Mai. Giải thích vòng, không báo đã đổi, mở lại còn nguyên bảy cặp. Gỡ riêng Tú → Đồi, thử thay lại thành công như AC-3.
- [ ] AC-5 Từ AC-2 chọn thay như AC-3 rồi tải lại trước khi lưu, còn nguyên sáu cặp cũ. Thử ghi khi nơi lưu từ chối, báo chưa lưu, không hiện nhánh mới như đã ghi. Khi nơi lưu hoạt động lại, mở lại còn bản cũ, thực hiện lại đúng một lần cho ra bản AC-3.
- [ ] AC-6 Sau AC-3 sửa An (Đồi) thành An (Bến) bị từ chối, sửa thành Anh (Suối) được. Mở lại vẫn tám người, tra từ Phúc qua Anh (Suối) đến Mai và ngược lại, không còn nhãn cũ ở lựa chọn, An (Bến) vẫn có Sơn.
- [ ] AC-7 Từ AC-3 gỡ Đồi → Mai khi chưa rõ người thay, mở lại Mai chỉ còn Liên là phụ huynh, Đồi không còn con, giữ đủ tám người và năm cặp khác. Nối lại Đồi → Mai rồi mở lại thấy đúng sáu cặp như AC-3.
