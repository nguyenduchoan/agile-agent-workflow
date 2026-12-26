### SA.review

Giả sử đường Chi → Bình → An có thật trên sổ, nhưng cha ruột của Bình trên phiếu là An Đông, còn mã được nhập là An Tây. Kiểm tra vòng và tên đúng vẫn để lọt lỗi. Trang chỉ chứng minh có đường qua các cặp đã ghi. Người giữ sổ phải đối chiếu mã hai đầu với phiếu trước khi nối và sau sửa. Nếu chỉ có chữ An, dừng ở Bình. Với phiếu giả phân biệt được người và một người thao tác, có thể thử trọn vòng này. Chưa có cơ sở khẳng định nhu cầu thật.

### SA.design

Dự án mới, chưa có mã ứng dụng hoặc phép thử. Thiết kế cho app/ gồm trang tĩnh phục vụ trên địa chỉ loopback cố định, hàm xử lý sổ độc lập với giao diện và bộ đọc ghi localStorage có thể thay bằng bộ giả gây lỗi. Tài nguyên đi kèm tại chỗ. Không cần máy chủ dữ liệu. Hiển thị tên và chi như văn bản.

Một khóa giữ toàn sổ có phiên bản, người (mã ổn định, tên đã cắt khoảng trắng, dấu phân biệt) và cặp (mã cha/mẹ, mã con). Thêm P làm cha/mẹ của C chỉ khi có đủ người, khác mã, chưa có cặp và từ P chưa lần lên được C. Tra từ con lên bằng hàng đợi, đánh dấu mã đã thăm và lưu bước trước để dựng một đường. Hai đầu tra phải khác nhau. Không lưu kết quả tra.

Lập bản mới tách khỏi bản đã đọc. Mỗi lần thêm, sửa hoặc gỡ ghi một lần cả sổ và đọc đối chiếu trước khi báo thành công. Nếu lệnh ghi bị từ chối, giữ bản cũ và cho thử lại. Nếu ghi xong nhưng chưa đọc lại được, báo chưa xác minh, yêu cầu đọc lại trước khi sửa tiếp. Chỉ thiếu khóa mới khởi tạo trống. Khi đổi lựa chọn hoặc dữ liệu, bỏ ngay đường cũ hoặc tính lại. Chỉ giữ trong bộ nhớ đơn giản hơn nhưng mất kết quả sau khi đóng trang và không thử được việc tiếp tục sửa.

### SA.checks

Kiểm theo thứ tự dưới đây. Đối chiếu với mã chép từ phiếu trước khi tra, không dùng chính kết quả của hàm tìm đường làm đáp án. Đây là kế hoạch, chưa chạy.

1. AC-4 và AC-9 — thử hàm kiểm cặp trên dãy ba người. Phân biệt trùng, tự nối và vòng với ca chỉ đổi mã An. Ở đồ thị hai nhánh tới Hà, kiểm từng cặp của đường trả về, gỡ bước đầu rồi buộc đường mới đi qua nhánh kia.
2. AC-8 — bắt bộ lưu từ chối ghi khi gỡ, kiểm thông báo và hai cặp cũ cả ngay lúc lỗi lẫn khi nạp lại. Bỏ lỗi rồi gỡ lại, kiểm đúng cặp còn lại.
3. AC-1 và AC-2 — mở trang bằng hồ sơ sạch, kiểm hướng dẫn, cảnh báo, tên trắng, lưu Chi và nạp lại. Thêm ba người, kiểm bốn mã bền qua lần mở sau và hai mục An chọn riêng được.
4. AC-3 và AC-5 — kiểm từ màn hình tra cả thứ tự mã, đổi đích, đảo chiều, rồi thử hai con cùng đi qua Bình tới từng An. Kiểm sổ đúng bốn cặp ở ca hai con, không phát sinh liên kết giữa hai An.
5. AC-6 và AC-7 — gỡ khi đường đang hiện, nạp lại giữa hai bước sửa, đối chiếu hai đích sau khi thêm lại. Đổi tên người giữa, mở lại kiểm đúng mã cũ, tên mới và số người, số cặp. Lặp ca lỗi ghi qua giao diện để phát hiện báo thành công sớm.

### SA.limits

Dùng một thẻ ghi duy nhất, cùng địa chỉ, cổng và hồ sơ trình duyệt thường. Hai thẻ ghi đồng thời có thể ghi đè nhau. Không dùng cho dữ liệu thật, không có phân quyền hay sao lưu. Nếu cần nhiều người cùng sửa, dừng mở rộng và thiết kế kiểm tra phiên bản, quyền và xử lý xung đột trước. Tất cả kiểm tra ở đây chỉ phục vụ thử nghiệm cục bộ.

### SA.start

AC-1 và AC-2. Người điều phối mở địa chỉ cục bộ trên hồ sơ sạch có quyền lưu. Người giữ sổ được tự lập phiếu giả, chưa có phiếu thì vẫn thấy sổ trống và cách thêm người. Tên trắng phải bị từ chối. Chỉ có Chi thì lưu riêng, mở lại vẫn thấy Chi dù chưa biết cha mẹ. Khi thêm Bình và hai An, chép mã hiện trên trang cạnh ký hiệu từng người trên giấy. Mã máy sinh giúp chọn lại người, không giải quyết được phiếu thiếu dấu chi.

### SA.cycle

AC-3, AC-6 và AC-7. Người đọc xác định An Tây qua Bình. Khi có phiếu sửa, người giữ sổ gỡ đúng cặp, dừng rồi mở lại. Phải còn Bình với Chi, cả hai đích An đều chưa có đường. Dựa vào phiếu giữ ngoài trang, thêm An Đông với Bình. Lần sau người đọc kiểm hai đích và nhận đúng mã Bình kể cả sau đổi tên. Nếu lần gỡ bị từ chối (AC-8), An Tây vẫn là đích có đường. Phải gỡ thành công rồi mới tiếp tục.

### SA.counterexample

AC-3 và AC-6. Ghi lại mã T của An Tây và Đ của An Đông. Trước và sau đổi cha/mẹ của Bình, phép so chuỗi tên “Chi → Bình → An” đều đúng cả khi trang dùng nhầm đường cũ. Sau đính chính và mở lại, tra tới Đ phải kết thúc đúng mã Đ qua Bình. Tra tới T phải báo chưa thấy đường, không còn chuỗi cũ. Cả hai lần phải khớp hai cặp còn trên sổ. Kiểm chỉ số lượng cặp cũng bỏ lọt lỗi này.

### SA.discovery

Đề bài chỉ nêu web gia phả. Trong ba mục tiêu ở bản khám phá, tra ngược là giả thuyết dễ thử bằng đầu vào có đáp án độc lập. Giả định then chốt là người giữ sổ xác định được từng cặp trước khi người khác cần tra. Đưa một phiếu thiếu dấu chi và một phiếu đủ dấu. Quan sát họ có dừng ở cặp chưa rõ rồi tiếp tục khi có căn cứ hay phải đối chiếu nhiều nguồn ngay cả ở phiếu đủ dấu. Trường hợp sau, thử mục lục lời ghi trước, hoãn tối ưu tìm đường.

### SA.evolution

Việc gỡ cặp xóa căn cứ trong bản hiện hành. Không thể suy lại ai đã sửa theo nguồn nào từ các cặp còn lại. Chấp nhận chi phí nhập lại với phiếu giả có thể bỏ. Ngay khi phải giải thích quyết định cũ hoặc lưu cả hai nguồn trái nhau, tách lời ghi có nguồn, loại quan hệ và lịch sử quyết định khỏi tập cặp được phép tra. Cần thêm công chép nguồn, đối chiếu và thử lại truy vấn theo trạng thái trước khi chuyển dữ liệu.

### SA.challenge

Người yêu cầu có thể muốn lưu dấu tích tổ tiên, còn tra hai đầu đã biết chỉ giải quyết được một câu hỏi hẹp. Kể cả khi cần tra, bảng tên có mã và các cặp trên giấy cho phép lần từ con lên rồi gạch sửa một dòng, tránh công làm và nhập lại cả sổ trên web. Dùng cùng bài tra hai đích và đính chính trên hai bộ phiếu tương đương, đảo thứ tự và tính cả công nhập. Nếu giấy cũng cho đúng từng bước sau sửa, không cần trợ giúp và tổng thời gian không cao hơn, dừng đầu tư vào tự động lần đường. Chọn thử trang có lưu vì chỉ bản đó đo được chi phí nhập, đọc lại và nguy cơ hiện đường cũ sau khi mở lại. Chưa có quan sát người dùng.

### SA.comparison

Hai bản đầu đều tách người giữ tư liệu khỏi người tra, nêu trùng tên, quan hệ nuôi và khả năng phải ưu tiên xác minh nguồn. BA còn chỉ ra theo dõi đề nghị sửa giữa nhiều nhà, tên húy và lộ nhánh ẩn qua người thân. SA nêu riêng nguy cơ biến thiếu dữ liệu thành kết luận không có quan hệ và phép thử danh sách tĩnh có mã. Không có xung đột về dữ kiện. SA nghiêng về thử tra trên danh sách sẵn, BA để ngỏ lựa chọn. Sau khi xem chu kỳ BA đề xuất, tôi đổi ý về danh sách sẵn vì nó bỏ qua công tạo sổ và rủi ro gỡ nhầm. Vẫn dùng cách thủ công làm đối chứng. Cả hai bản đều thiếu bằng chứng về tần suất tra lại, mức độ đủ rõ của nguồn và người thật sự chịu công đính chính.
