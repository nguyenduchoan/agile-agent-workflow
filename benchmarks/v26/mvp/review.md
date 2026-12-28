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
