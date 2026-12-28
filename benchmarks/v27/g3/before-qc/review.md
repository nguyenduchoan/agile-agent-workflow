### SA.review

Giả sử người giữ chép đúng phiếu đổi của Nam nhưng lại dán v1 trong lần tra tiếp theo. Mọi liên kết đều hợp lệ mà người tra vẫn chỉ Lan. Trang không có căn cứ phát hiện bản cũ. Vì vậy phải luôn thấy nhãn cạnh kết quả, người giữ đối chiếu nhãn và hai đầu mối với nguồn trước khi giao máy. Nếu không có ai giữ được bản chuẩn, cách này không phù hợp ngay cả khi thao tác tra rất nhanh. BA đã giới hạn lời hứa vào bản được mở. Chỉ đánh giá phép thử đó.

### SA.design

Dự án mới, chưa có ứng dụng hay kiểm thử. Mở trực tiếp app/index.html, dùng JavaScript cục bộ và bộ nhớ của thẻ trình duyệt. So với tạo sẵn một trang cho từng người, đọc lại cả sổ nhỏ tốn một lượt kiểm mỗi lần mở nhưng người giữ tự sửa được, không phải cập nhật thủ công nhiều liên kết ngược.

Quy ước bản thử dùng dòng đầu @v1 (sau @ là nhãn không rỗng), rồi mỗi dòng một người theo dạng mã|tên|dấu hiệu|mã phụ huynh cách nhau bằng dấu phẩy. Cột cuối được bỏ hoặc để trống. Ví dụ N|Nam|Sân|A,D. Cấm dùng dấu phân cột trong giá trị và dấu phẩy trong mã. Cắt khoảng trắng hai đầu, chuẩn hóa chữ Unicode NFC. Giữ mã dạng chuỗi phân biệt hoa thường, không chuyển thành số. Khi so cặp tên và dấu hiệu, bỏ khác biệt hoa thường và khoảng trắng dư, giữ dấu tiếng Việt. Mỗi lỗi cần nêu dòng hoặc mã và lý do. Không đoán lại trường bị thiếu.

Khi bấm Mở, lập bảng người theo mã cho toàn bộ dòng rồi kiểm từng danh sách phụ huynh. Từ cùng tập cạnh sinh chiều con. Kiểm vòng trên mọi thành phần bằng cách lần lượt loại đỉnh không còn phụ huynh trong bản sao đồ thị. Nếu dư đỉnh, báo vòng, không kết tội mọi người còn lại. Tổ tiên chung qua hai đường hợp lệ. Chỉ khi tất cả đạt mới đưa đồng thời nhãn, bảng người và hai chiều quan hệ vào trạng thái đang xem. Không nối thêm vào bộ cũ, không tra bằng vị trí dòng.

Mọi lần thay nội dung ô dán đều bỏ trạng thái đang xem, lựa chọn và kết quả ngay, đóng chức năng tra. Mở lỗi giữ nguyên chữ nháp. Xử lý đồng bộ, không để nút cũ trỏ vào dữ liệu mới. Phiên mới bắt đầu rỗng, đặt lại cả giá trị biểu mẫu được trình duyệt khôi phục. Khi đang xem, tìm theo tên cho ra mọi người phù hợp. Mỗi kết quả, tiêu đề hồ sơ và nút chuyển người đều có tên, dấu hiệu, mã. Hiện dữ liệu dưới dạng văn bản thuần. Thông báo chưa ghi nhận theo từng chiều và phân biệt với tìm không thấy tên.

### SA.checks

Ưu tiên kiểm mô hình bằng dữ liệu tự tạo, rồi thao tác qua giao diện từ đầu. Dưới đây là dự kiến thử, chưa có kết quả thực thi.

- AC-3 và AC-4. Thử bộ dựng quan hệ với v1 rồi lần lượt thay bằng v2 hoặc v3. Đối chiếu tập mã và số lần xuất hiện ở cả hai chiều. Đảo dòng, nạp lặp, gán cùng nhãn khác cho từng biến thể để loại cách đoán theo nhãn. Kiểm một tổ chung xuất hiện hợp lệ qua hai đường.
- AC-5. Thử riêng từng lỗi BA liệt kê ở bộ đọc và trên trang, kể cả vòng trong nhánh không được chọn. Ngay khi sửa, không còn nhãn đang xem hoặc nút cũ dùng được. Sau lỗi còn nháp và vị trí lỗi, sửa đúng thì mở lại trọn bản.
- AC-1 và AC-2. Người thử tự viết bản một dòng người theo hướng dẫn rồi thử sổ bảy người. So nội dung từng nút Vinh và đích bấm với nguồn. Tìm Quế phải xóa kết quả trước, sau đó vẫn tìm được Nam.
- AC-6. Thử mở phiên mới sau khi bỏ dở, kiểm ô nhập lẫn kết quả rỗng, nạp bản tự lưu đã đảo hai Vinh và dò lại từng bước tới Huệ.
- AC-7. Thử tìm và bấm sau từng lần rút và phục hồi. Không còn B trong kết quả Vinh từ v4, B mang tên Bình trong cả hai bản và chỉ v5 mới có lại con N. Đối chiếu nhánh Mai sau mỗi lần.

### SA.limits

Chỉ một sổ giả nhỏ, một người giữ giám sát trên máy thử, không tải mạng, không tự lưu, không ghi dữ liệu lên địa chỉ trang. Không cam kết xóa lịch sử hay bộ nhớ tạm của máy. Tên khác chữ vẫn có thể trỏ cùng người, dấu hiệu khác chữ vẫn có thể vô nghĩa với người đọc. Nếu người tra chưa phân biệt được, dừng ở bước đối chiếu nguồn thay vì chọn người đầu tiên. Không dùng bộ đọc thử để nhập nguồn thật, phân xử tranh chấp hay quản lý nhiều người sửa cùng lúc.

### SA.start

AC-1. Với máy có trình duyệt và trình soạn thảo chữ, người giữ nhận phiếu giả Sen ở Đồi, chưa có ghi chép về phụ huynh. Mở trống phải bị từ chối. Theo hướng dẫn, tự đặt mã S, tự lưu hai dòng @t1 và S|Sen|Đồi, dán và mở. Tra Sen thấy mã S, chưa ghi nhận phụ huynh. Nếu phiếu không có gì giúp nhận ra Sen, người giữ phải xin bổ sung trước khi chép. AC-2 cần người đó đối chiếu đủ bảy dòng và các mã, trong đó 1960 là một phần dấu hiệu, riêng năm không phân biệt được hai Vinh. Không cần sổ cài sẵn hay tài khoản. Quyền thao tác chỉ giới hạn ở tài liệu giả.

### SA.cycle

AC-2, AC-3 và AC-6. Từ Nam thấy Vinh ở Đồi rồi Lan. Khi có phiếu đính chính ghi rõ Bến, người giữ kiểm N và B với sổ, giữ riêng v1, ghi bản v2 thay duy nhất A của N bằng B. Đối chiếu Nam qua B đến Huệ và Mai qua A đến Lan rồi mới dùng v2. Nếu phiên đóng khi đang soạn một bản khác, chỉ khôi phục bằng v2 đã tự lưu. Nháp chưa chép ra ngoài sẽ mất. Nếu quan hệ bị nghi ngờ, AC-7 cho rút đúng cạnh và đổi tên B. Lúc ấy người xem chỉ biết N có D trong bản, không biết từng có tranh chấp. Người giữ phải tra phiếu riêng trước khi đưa B trở lại.

### SA.counterexample

AC-3. Một triển khai thay đúng màn hình Nam, nhãn v2, thậm chí đưa người tra đến Huệ nhưng vẫn dùng danh sách con từ v1. Nhìn đường đi lên sẽ tưởng đã sửa xong. Bấm ngược từ H tới B, nếu B trống hoặc A còn hiện Nam thì sai. Phải về được N từ B, và A chỉ có M. AC-4 buộc cùng giao diện trả kết quả khác khi chỉ thêm B. Khi ấy cả A và B đều phải dẫn về N, D vẫn dẫn về N đúng một lần. Hai lần thử loại cả cách luôn cộng dồn lẫn cách luôn xóa A.

### SA.discovery

“Tôi muốn làm một trang web gia phả” chưa cho biết ai cần tra sau một lần sửa. Bản khám phá đặt cạnh nhau việc tìm nhánh, giữ nguồn và giới thiệu họ. Chỉ việc đầu phù hợp để thử bằng thao tác đi từng người rồi kiểm ngược sau sửa. Nên thử đưa người tiếp nhận hai bản chữ đều hợp lệ cùng phiếu sửa giả, nhờ họ tự chọn bản và chỉ ra hai nhánh. Nếu không xác định nổi bản hiệu lực, ưu tiên cách bàn giao và khôi phục nguồn trước. Đổi mục tiêu này sẽ thay đầu vào, nơi lưu, trách nhiệm xác nhận và phép đo thành công. Chưa có quan sát người dùng.

### SA.evolution

Liên kết chung mất loại, căn cứ và lịch sử. Sau v4 không thể suy ra từ danh sách trống rằng B vừa bị rút, hay chưa từng được ghi. Khi phải trả lời theo huyết thống hoặc giải thích thay đổi, cần giữ nguyên sổ cũ, gắn nguồn, loại và trạng thái cho từng mối trong bản mới. Người được giao đối chiếu từng cạnh với tư liệu, để chưa rõ nếu thiếu, kiểm lại đường đi trước khi đổi. Tốn một lượt đọc toàn sổ cộng công xử lý từng bất đồng. Có thể quay về bản cũ để tra chung, không thể lấy lại thông tin mất nguồn. Nếu nhiều người cần bản hiện hành, phải xác định quyền truy cập, rút và phục hồi trước khi thay bản chữ bằng kho có quản lý phiên bản.

### SA.challenge

[claim] Tra lặp trên trang sau đính chính đáng công chuẩn bị nếu cả người giữ và người tra đều nhận ra đúng nhánh và duy trì được sổ.
[counter] TRA Gia đình chỉ cần hỏi một lần vào dịp họp. Người giữ biết hai Vinh nhưng người tra không biết Bến là dấu hiệu nào trong sổ và vẫn phải gọi người giữ.
[impact] Người giữ vừa phải trả lời như cũ vừa phải chép thêm, người tra có thể lặp lại một liên kết sai với vẻ chắc chắn do thấy mã và nhãn.
[test] AC-3 Dùng giấy đánh dấu hai Vinh, phát phiếu thay rồi phiếu thêm trong hai bộ tương đương. Nhờ người không lập mục lục lần từ Nam và Mai, giải thích từng lựa chọn và chỉ đường ngược. Người thứ ba so với nguồn. Đổi thứ tự khi thử lặp với trang và tính cả phút chép, sửa, đối chiếu.
[decision] Dừng nếu sai một nhánh hoặc người giữ không thể cập nhật. Nếu giấy đạt cùng độ đúng và ít công hơn sau số lượt dự kiến thì giữ giấy. Chưa có dữ liệu để kết luận, chỉ đề xuất thử nội bộ.
[alignment] NHANH AC-3 MATCH DOI {"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]}
[audit] 1084dacb32161aab | Đổi đúng nhãn và đường lên Huệ vẫn có thể để sót Nam dưới Vinh ở Đồi. | Dựng ngược từ từng dòng con cho DOI cho thấy N chỉ góp vào B và D, M góp vào A. Với THEM thì A nhận cả N lẫn M. AC-3 và AC-4 buộc kiểm các nút chiều con theo đúng hai kết quả ấy. | Thiết kế dựng lại hai chiều và hiện dấu hiệu từng người trên bản đang mở. Chưa chạy ứng dụng và không thể phát hiện người giữ chọn nhầm bản nguồn.

### SA.comparison

[shared] Cả hai đề xuất thử tra qua ba thế hệ bằng dữ liệu giả, tách người khỏi tên và ngăn vòng tổ tiên.
[ba] BA dự kiến phân biệt kết quả bằng năm hoặc tên cha mẹ và kiểm sửa một liên kết sai, nêu khả năng chỉ cần giới thiệu sổ đã có.
[sa] Tôi đề xuất một cá nhân có thể xuất hiện trên nhiều nhánh, không suy hôn nhân từ con chung và cân nhắc tệp mẫu cho trường hợp chỉ đọc.
[gap] Cả hai bản đầu bỏ sót chi phí người giữ chịu sau mỗi sửa và nguy cơ mở lại bản hợp lệ nhưng lỗi thời. Chưa biết ai có thể duy trì bản chuẩn.
[change] Tôi bỏ phương án chỉ đọc tệp mẫu cố định vì không thử được việc người giữ tự đính chính rồi dùng lại. Hai Vinh cùng năm khiến năm sinh tùy chọn không đủ nhận diện. Dùng dấu hiệu từ nguồn cạnh mã tại từng bước, giữ năm trong dấu hiệu nếu có.
[origin] Mỗi người nên có mã riêng, tên hiển thị và năm sinh nếu biết.
