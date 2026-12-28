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
