### BA.problem

Anh/chị muốn làm trang web gia phả. Tôi đoán khi hai người cùng tên, người trong nhà dễ lần sang nhầm nhánh. Tôi đề xuất thử để người giữ sổ đưa vào một bản chép nhỏ, người tra chọn đúng Vinh ở Bến rồi tự tìm lên đến Huệ. Nếu sổ chỉ ghi “Vinh”, ta cần hỏi lại trước khi nối. Bản giấy có đánh dấu cũng đáng thử vì đỡ công chép.

### BA.scope

Chọn A để thử nội bộ. “Gia phả” gợi quan hệ qua nhiều đời, điều mục lục lưu trữ không cho biết trực tiếp. Chưa có bằng chứng sổ sắp hỏng. Từ nguồn giả, người giữ tự lập và lưu bản chữ trên máy, dán nguyên bản vào trang, người tra tìm một người, đi lên và xuống, báo sai, người giữ sửa nguồn và nạp lại. Trang chỉ đọc bản đang nạp. Giữ được sổ sau khi đóng trang là trách nhiệm thủ công.
[priority] Quan trọng nhất là lần đúng nhánh dù đổi bản. Phải có bản chép phân biệt được người trước khi tra. Thử rẻ nhất bằng hai phiếu cùng tên và trang giấy có mục lục. Nếu ưu tiên thật là bảo tồn thì đầu tư vào đường tra sẽ lãng phí công và để lỡ cơ hội giữ tư liệu. Khi đó chuyển sang thử nhận bàn giao và phục hồi trước.
Hoãn sơ đồ toàn họ, phả hệ theo loại, đồng biên tập, cập nhật trong trang, phát hành và lưu trữ. Nếu tra đúng nhưng ngại chép lại, bước sau thử nhập từ định dạng sổ thực tế được phép dùng.

### BA.decisions

Câu hỏi để xác minh về sau, chưa có trả lời từ khách. Lần gần nhất gia đình cần tìm một nhánh hay cần giữ nguồn cho đời sau? Sổ có dấu hiệu nhận ra từng người và có cần phân biệt cha mẹ nuôi với sinh thành không? Ai có quyền cho xem, sửa hoặc rút thông tin? Chỉ quyết định phép thử giả. Không mặc định người giữ giấy có quyền đưa lên mạng.
[risk] TRA VALUE | Gia đình cần tra lặp lại và có người chịu soát bản chữ | Đề bài nêu gia phả nhưng không nói đến tần suất | Sai mục tiêu làm phí công lập mã và phải đổi từ tra từng người sang quản lý nguồn, cách bàn giao và tiêu chí phục hồi | Quan sát lần tra trên giấy và thử chuyển một sổ giả cho người khác | Dừng tra cứu nếu giấy đủ dùng hoặc chuyển sang bảo tồn nếu họ mất dấu nguồn | Khách chọn mục đích cùng người giữ sổ
[risk] KIEU DESIGN | Liên kết phụ huynh chung đủ trả lời câu hỏi lần nhánh trong bản chép | Đề bài chưa yêu cầu truy huyết thống | Nếu cần phân loại phải đọc lại từng mối và bổ sung loại cùng nguồn, không suy ngược từ tên | Đưa phiếu có cả người sinh thành và người nuôi rồi hỏi cần lần theo ai | Nếu câu trả lời phụ thuộc loại thì ngừng dùng quan hệ chung cho bài đó, đổi mẫu và soát lại từng mối với nguồn | Người phụ trách gia phả do gia đình chọn

### BA.flow

Người giữ lưu bản chữ có nhãn phiên bản và dán vào ô trống. Đang soạn thì chưa tra được. Khi yêu cầu mở, trang kiểm toàn bản. Nếu sai, nêu chỗ cần sửa, giữ bản nháp, không hiện nhánh. Nếu đạt, hiện nhãn bản đang xem và cho tra theo tên. Người giữ đối chiếu lại đường đi trước khi mời xem. Khi có phản ánh, ngừng cho xem, sửa hoặc rút liên kết trong nguồn, đổi nhãn rồi mở lại toàn bản. Nếu bị ngắt, đọc lại bản đã lưu ngoài trang.

### BA.rules

[rule] NHANH ASSUMED AC-3 Trong từng bản, lần quan hệ theo mã cá nhân mà người tra đã nhận ra nhờ tên và dấu hiệu. Mở bản sửa thay toàn bộ bản xem. Bỏ A khỏi N và ghi B thay vào đó phải đổi cả chiều phụ huynh lẫn chiều con, giữ D của N và M của A. Không tự suy từ thứ tự hoặc từ tên.
[contract] NHANH AC-3 DOI {"before":{"ban":"v1","phuHuynhN":["A","D"],"conA":["M","N"],"conB":[],"quaVinh":"L","phuHuynhM":["A"]},"after":{"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]},"keep":["phuHuynhM"],"forbid":{"ban":"v1","phuHuynhN":["A","B","D"],"conA":["M","N"],"conB":[],"quaVinh":"L","phuHuynhM":["B"]}}
Mảng là tập mã hiển thị, đối chiếu theo thứ tự mã tăng dần. quaVinh là người ngay trên Vinh khi đi từ Nam. Không giới hạn số phụ huynh theo suy đoán. Quan hệ chỉ có nghĩa theo bản chép. Không khẳng định huyết thống.
Mỗi bản có nhãn, ít nhất một người, mỗi người có mã duy nhất, tên, dấu hiệu nhận biết và có thể có danh sách mã phụ huynh. Để trống danh sách là chưa ghi nhận. Từ chối trùng tên kèm cùng dấu hiệu, lặp mã phụ huynh của cùng con, tham chiếu thiếu và vòng tổ tiên. Người giữ tự gán mã theo nguồn, giữ ổn định qua các bản. Trang không xác minh mã xuyên phiên hay quyền của người dùng. Chỉ người giữ vận hành trên máy thử có giám sát.

### BA.mock

Chưa cần bản vẽ riêng. Hai trạng thái cần so ở AC-3 và AC-5 là “Đang xem v2” với tên, mã, dấu hiệu trên từng liên kết và “Bản nháp chưa mở” với lỗi, không còn nhánh đang xem. Người giữ cần thấy rõ bản đang tra và biết trang không lưu.

### BA.experiment

Giả thuyết dễ sai nhất là gia đình cần tra đủ thường xuyên để bù công giữ bản chép. Trước khi mở rộng, nhờ một người chuẩn bị hai sổ giả tương đương có người trùng tên, một người khác tra lặp lại trên giấy và trang theo thứ tự hoán đổi với câu hỏi mới. Người thứ ba chấm từng mắt xích bằng nguồn riêng. Ghi cả lần bỏ cuộc, sai nhánh, thời gian chép, sửa, tra và mở lại, tách công mỗi vai. Kiểm soát việc nhớ đáp án và mức quen ký hiệu. Hỏi tần suất thật trước khi tính hòa vốn.
Người tra nhầm nhánh thì dừng trình diễn để sửa cách nhận diện. Người giữ không thể duy trì hoặc phải gánh thêm việc ngoài khả năng thì dừng bản chép dù tổng phút giảm. Người được ghi nhận hay người cung cấp phản đối thì dừng dùng phần đó và xem lại cả liên kết có thể tiết lộ gián tiếp. Người không dự buổi tra và người không có máy chưa được đại diện. Chưa thử với người thật, chưa xác nhận giá trị hay phê duyệt.

### BA.start

AC-1 và AC-2. Trang trống có hướng dẫn tự tạo bản chữ, quy cách và cách giữ bản ngoài trang. Người giữ dùng bút đặt mã cho từng người trong nguồn giả, xác nhận dấu hiệu phân biệt rồi chép các mã phụ huynh đã rõ. Nếu chưa biết phụ huynh thì để trống, nếu chưa nhận diện được thì hoãn ghi. So số người và từng quan hệ với nguồn trước khi cho tra.

### BA.cycle

AC-2, AC-3 và AC-6. Người tra lần từ Nam tới Lan, báo lại hai mã N và A khi phát hiện nhầm Vinh. Người giữ so phiếu, thay A bằng B trong bản chữ lưu trên máy, mở lại và đối chiếu cả Mai. Lần sau mở bản mới để người tra tự chỉ ra Huệ. AC-4 phân biệt bổ sung với thay. AC-5 và AC-7 cho thấy cách sửa đầu vào và rút mối còn tranh cãi.

### BA.boundary

[promise] NHANH AC-3 Khi mở v2, người tra thấy Nam nối với Vinh ở Bến và Diệp, lần qua Vinh đến Huệ. Vinh ở Đồi chỉ còn Mai, Vinh ở Bến có Nam. Tên, mã, dấu hiệu và nhãn bản cho phép kiểm ngay cả khi đảo dòng.
[limit] Chỉ tra bản chữ giả đã mở trên một máy. Người giữ chịu trách nhiệm lưu nguồn, chọn đúng phiên bản và quản lý người ngồi trước máy. Trang không lưu, không đồng bộ, không chứng thực quan hệ, không biết bản nào mới nhất và không thu hồi được bản lọt ra ngoài. Không dùng dữ liệu thật.
[revisit] Khi phải giữ lịch sử, chuyển máy hay phục vụ người xem độc lập, dừng cách dùng chung máy. Cần khách xác định quyền, đường rút và người nhận bàn giao trước khi thiết kế lưu trữ hoặc chia sẻ.

### BA.criteria

- [ ] AC-1 Từ trang trống, thấy hướng dẫn nhập, cảnh báo chỉ dùng dữ liệu giả và phải tự lưu ngoài trang. Mở bản trống không cho tra. Tự tạo bản t1 chỉ có Sen mã S dấu hiệu Đồi, mở được và tìm thấy S với trạng thái chưa ghi nhận phụ huynh, không suy là không có cha mẹ.
- [ ] AC-2 Mở v1 từ nguồn giả (mã, tên một từ, phần sau tên đến trước chữ “con” là dấu hiệu) gồm L Lan Vườn, H Huệ Hồ, D Diệp Làng, A Vinh 1960 Đồi con L, B Vinh 1960 Bến con H, N Nam Sân con A và D, M Mai Phố con A. Tìm “Vinh” thấy đủ hai người kèm mã và dấu hiệu, chọn từng người thấy đúng phụ huynh và con, từ Nam qua A tới L. Tìm “Quế” báo không có kết quả, tìm lại “Nam” được.
- [ ] AC-3 DOI Sau v1 mở v2 đảo thứ tự dòng và chỉ thay A bằng B trong danh sách của N. Thấy nhãn v2, tìm Nam thấy đúng B Vinh 1960 Bến và D Diệp Làng, đi qua B tới H Huệ Hồ và quay qua B tới N. B chỉ có con N, A Vinh 1960 Đồi chỉ có con M, từ M vẫn qua A tới L. Kiểm cả mã và dấu hiệu ngay trên từng liên kết.
- [ ] AC-4 THEM Từ v1 chỉ bổ sung B cho N trong bản v3. Mở hai lần vẫn thấy đúng ba phụ huynh A, B, D, từ A thấy M và N, từ B và D mỗi người thấy N đúng một lần. N lần tới cả L và H qua hai Vinh tương ứng.
- [ ] AC-5 Khi đang xem v1, bắt đầu sửa bản dán thì ẩn kết quả cũ. Thử riêng từng lỗi trong bản thay thế gồm thiếu nhãn, thiếu mã, tên hoặc dấu hiệu, mã người trùng, hai Vinh cùng dấu hiệu, phụ huynh lặp, mã lạ, tự nối và cho L là con N tạo vòng. Mỗi lần mở đều chỉ ra lỗi tương ứng, giữ nháp để sửa, không cho tra một phần hoặc báo đã lưu. Sửa về bản v2 hợp lệ thì tra đúng như AC-3.
- [ ] AC-6 Đã tự lưu v2 ngoài trang. Đang soạn dở bản khác thì đóng, mở phiên mới thấy trang trống. Dán lại v2 đã giữ, kiểm nhãn và lần được N qua B tới H. Đổi thứ tự hai Vinh rồi nạp lại, kết quả vẫn vậy.
- [ ] AC-7 Rút riêng B của N đang tranh cãi từ v2 và đổi tên hiển thị B thành Bình trong bản v4. Mở v4, N chỉ còn D, tìm Vinh chỉ còn A, tìm Bình thấy B vẫn nối H, chưa ghi nhận con. Trong bản v5 chỉ thêm lại B vào N, từ N thấy D và Bình mã B, từ B có lại N, liên kết M với A giữ nguyên.
