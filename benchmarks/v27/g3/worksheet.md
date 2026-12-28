---
id: "mvp"
title: "Tôi muốn làm một trang web gia phả"
owner: "qc"
branch: "feature/mvp"
target: "refs/heads/main"
status: "review"
scope: ["app", "docs/agile/architecture"]
depends_on: []
validation: "Node 24 AC1 đến AC7 mô hình và DOM mô phỏng Dev QC PASS"
architecture: "updated: docs/agile/architecture/overview.md · đọc toàn bản cục bộ, dựng hai chiều theo mã và hủy kết quả khi sửa nháp."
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

Dữ kiện duy nhất từ khách là câu trên. Ràng buộc của lượt thử là dữ liệu giả, cục bộ, không công bố. Kho quyết định dự án trống. Chưa biết ai sẽ dùng, tư liệu hiện có, sự kiện thúc đẩy, cách giải quyết hiện nay hay quyền đối với thông tin từng người.
Lần đầu tôi suy ra nhu cầu tra nhiều đời và có thể cần nhập liệu. Đọc lại, tôi thấy một tên và cả năm sinh có thể vẫn chỉ hai người. Mã tách được bản ghi nhưng người tra cần một dấu hiệu họ nhận ra trong nguồn. Một trang hoàn hảo cũng có thể bị bỏ nếu gia đình chỉ cần bản in dịp họp mặt, thiếu người soát bản chép hoặc không muốn lưu thông tin trên máy chung. Đây đều là giả thuyết. Tạm xét một người giữ sổ và một người tra cùng máy. Khách cần định mục đích, phạm vi gia đình và quyền sử dụng trước bất kỳ ứng dụng thật nào.

### BA.goals

Tra gốc một nhánh. Nếu tên lặp lại trên nhiều trang, con cháu có thể lần nhầm lên đời ông bà. Họ cần chỉ ra từng người trung gian bằng dấu hiệu trong sổ, hoặc dừng khi thiếu căn cứ.
Bảo tồn. Nếu sổ độc bản sắp hỏng hoặc người trông coi sắp nghỉ, người kế nhiệm cần nhận được bản đọc được, biết lời kể nào còn tranh cãi và khôi phục sau mất máy. Tra nhanh chưa giải quyết được mất nguồn.
Giới thiệu trong buổi họp. Nếu chỉ cần nhìn vị trí các chi cùng lúc, người tổ chức cần một sơ đồ đã được duyệt để mọi người cùng xem, có thể dùng một tờ giấy.

### BA.journey

Người giữ sổ xin phép dùng từng nguồn, chép các cá nhân đã phân biệt, đối chiếu từng quan hệ và chỉ đưa phần đủ căn cứ cho người tra. Chưa có nguồn thì chưa lập phả. Người tra bắt đầu bằng tên và manh mối, kiểm từng bước lên hoặc xuống, đối chiếu được đường nối thì có câu trả lời. Nếu thấy sai, báo đúng hai đầu mối cho người giữ sổ. Người này tạm rút mối nghi vấn, hỏi bên cung cấp, phân biệt thay thế với bổ sung, sửa rồi nhờ người tra kiểm cả hai chiều. Lần sau dùng bản đã soát. Khi đổi người giữ, cần giao cả nguồn và danh sách điều chưa rõ, thu hồi bản cũ theo quyền đã thống nhất.

### BA.domain

Một cá nhân có thể có nhiều cách gọi, nhiều người có thể cùng tên. Phân biệt mã đối chiếu ổn định trong một sổ với tên và dấu hiệu do người biết gia đình xác nhận. Mỗi quan hệ đi từ một phụ huynh đến một con. Có thể nhiều con, nhiều phụ huynh, nhiều lối lên cùng một tổ tiên nhưng không ai là tổ tiên của chính mình. Không có ghi chép không chứng minh không có quan hệ. Cùng có con không chứng minh hôn nhân.
Nguồn có thể là trang sổ hoặc lời kể. Quan hệ đi từ đề nghị đến đủ căn cứ, bị nghi vấn, sửa hoặc rút. Người giữ sổ soát bản chép, người cung cấp làm rõ nguồn. Khi hai bên không thống nhất, giữ riêng để chờ người được gia đình ủy quyền phân xử. Người có thông tin liên quan phải có đường yêu cầu dừng sử dụng. Chưa xác định ai có quyền thực tế. Các tên, mã và địa danh dưới đây đều giả.

### BA.example

[scenario] DOI Hai người cùng tên Vinh, cùng sinh năm 1960. A ở Đồi là con Lan (L), B ở Bến là con Huệ (H). Nam (N) đang nối với A và Diệp (D), Mai (M) cũng nối với A. Phiếu đính chính bảo thay riêng A của N bằng B. Sau sửa, từ N qua Vinh phải tới H, từ M vẫn tới L. N vẫn nối D và A không còn chỉ tới N.

### BA.exception

[variant] THEM Giữ nguyên sổ, chỉ đổi nội dung phiếu thành bổ sung B cho N. Khi ấy N phải nối cả A, B và D. Cứ thêm sẽ giữ nhánh sai ở DOI, cứ thay hoặc giới hạn hai người lại xóa căn cứ đúng ở THEM. Nếu phiếu chỉ ghi “Vinh” mà không phân biệt được hai người thì chưa đủ để quyết định.

### BA.capabilities

[coverage] Cần nhận nguồn, phân biệt người, soát liên kết, tra theo hai chiều, sửa và bàn giao. Người giữ kiểm thủ công với trang gốc, yêu cầu bổ sung dữ kiện thiếu, tách lời kể bất đồng để người có thẩm quyền xử lý. Người tra kiểm lại đường đi sau sửa.
[interruption] Người đang chép cần phân biệt nháp với bản đã soát. Khi ngắt, dùng lại bản đã đối chiếu, tra trước khi làm lại để không nhân đôi. Khi đổi người giữ phải xác định bản nào còn hiệu lực.
[inverse] Hai Vinh cùng tên và năm vẫn có hai nhánh. Ngược lại một biệt danh khác chữ có thể vẫn là một người. Tự gộp làm lẫn con, tự tách làm mất đường về cùng một tổ.
[loss] Gộp cha mẹ nuôi và sinh thành thành một kiểu liên kết sẽ không trả lời được câu hỏi huyết thống. Phải giữ nguồn riêng để mã hóa lại nếu cần. Mất nguồn hoặc phát tán bản cũ có thể khiến việc phục hồi ý nghĩa hay rút thông tin không còn khả thi.

### BA.optionA

Trang tra nhánh từ bản chép có mã do người giữ chuẩn bị. Có thể dò đúng hai chiều qua nhiều đời và thay bản khi sửa. Cần nguồn có dấu hiệu đủ phân biệt và người chịu công chép, soát rồi nạp lại. Thử xem người tra có còn lẫn hai Vinh hoặc dùng nhầm bản cũ. Có thể bỏ trang và giữ sổ gốc, công chép có thể mất.

### BA.optionB

Lập mục lục nguồn và bản sao có chú thích để người kế nhiệm tự tìm trang rồi phục hồi bản thất lạc. Cần quyền sao, nơi giữ bản độc lập và người nhận kiểm tra. Sao và soát từng trang tốn công nhưng giảm nhu cầu chuẩn hóa tên. Thử tìm một ghi chú mâu thuẫn sau bàn giao. Có thể thêm tra nhánh sau, khó thu hồi bản đã chuyển.
Đối chứng rẻ hơn là giữ nguyên cách hỏi người giữ sổ hoặc đánh dấu trang bằng giấy. Không cần chép lại nhưng phụ thuộc người biết sổ, không khắc phục mất nguồn. Nếu chỉ xem một lần có thể dừng ở đó.

### BA.signals

[cost] Chưa biết tần suất. Ghi riêng phút người tra tìm, hỏi, kiểm lại và phút người giữ trả lời, chuẩn bị, sửa, soát và bàn giao. Đo cùng câu hỏi với sổ nguyên trạng và mục lục giấy. Với bảo tồn so cùng bài phục hồi bản sao thủ công.
[value] K*(F*d-M)>=C với K số tháng sử dụng, F lượt mỗi tháng, d số phút công ròng tiết kiệm mỗi lượt so với cách rẻ nhất đạt cùng kết quả sau khi tính hỏi và sửa sai mỗi lượt, M phút duy trì mỗi tháng gồm cập nhật và kiểm lại, C phút thiết lập thêm gồm chuẩn bị và đối chiếu ban đầu. Chưa có số đo. Nếu F*d không vượt M thì không bù được C dương bằng tiết kiệm công. Không đánh đổi một nhánh sai lấy tốc độ.
[switch] Hỏi việc gần nhất buộc phải mở sổ, quan sát một người khác lần nhánh và một người nhận thử tìm lại nguồn giả. Nếu hay tra nhầm tên và giảm được lỗi khi có mã cùng dấu hiệu thì nghiêng về A. Nếu trở ngại là không tìm lại nguồn sau chuyển giao thì nghiêng về B. Nếu giấy đạt độ đúng tương đương với ít công hơn thì chưa cần xây.

## BA · 2 · Đề xuất MVP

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

- [x] AC-1 Từ trang trống, thấy hướng dẫn nhập, cảnh báo chỉ dùng dữ liệu giả và phải tự lưu ngoài trang. Mở bản trống không cho tra. Tự tạo bản t1 chỉ có Sen mã S dấu hiệu Đồi, mở được và tìm thấy S với trạng thái chưa ghi nhận phụ huynh, không suy là không có cha mẹ.
- [x] AC-2 Mở v1 từ nguồn giả (mã, tên một từ, phần sau tên đến trước chữ “con” là dấu hiệu) gồm L Lan Vườn, H Huệ Hồ, D Diệp Làng, A Vinh 1960 Đồi con L, B Vinh 1960 Bến con H, N Nam Sân con A và D, M Mai Phố con A. Tìm “Vinh” thấy đủ hai người kèm mã và dấu hiệu, chọn từng người thấy đúng phụ huynh và con, từ Nam qua A tới L. Tìm “Quế” báo không có kết quả, tìm lại “Nam” được.
- [x] AC-3 DOI Sau v1 mở v2 đảo thứ tự dòng và chỉ thay A bằng B trong danh sách của N. Thấy nhãn v2, tìm Nam thấy đúng B Vinh 1960 Bến và D Diệp Làng, đi qua B tới H Huệ Hồ và quay qua B tới N. B chỉ có con N, A Vinh 1960 Đồi chỉ có con M, từ M vẫn qua A tới L. Kiểm cả mã và dấu hiệu ngay trên từng liên kết.
- [x] AC-4 THEM Từ v1 chỉ bổ sung B cho N trong bản v3. Mở hai lần vẫn thấy đúng ba phụ huynh A, B, D, từ A thấy M và N, từ B và D mỗi người thấy N đúng một lần. N lần tới cả L và H qua hai Vinh tương ứng.
- [x] AC-5 Khi đang xem v1, bắt đầu sửa bản dán thì ẩn kết quả cũ. Thử riêng từng lỗi trong bản thay thế gồm thiếu nhãn, thiếu mã, tên hoặc dấu hiệu, mã người trùng, hai Vinh cùng dấu hiệu, phụ huynh lặp, mã lạ, tự nối và cho L là con N tạo vòng. Mỗi lần mở đều chỉ ra lỗi tương ứng, giữ nháp để sửa, không cho tra một phần hoặc báo đã lưu. Sửa về bản v2 hợp lệ thì tra đúng như AC-3.
- [x] AC-6 Đã tự lưu v2 ngoài trang. Đang soạn dở bản khác thì đóng, mở phiên mới thấy trang trống. Dán lại v2 đã giữ, kiểm nhãn và lần được N qua B tới H. Đổi thứ tự hai Vinh rồi nạp lại, kết quả vẫn vậy.
- [x] AC-7 Rút riêng B của N đang tranh cãi từ v2 và đổi tên hiển thị B thành Bình trong bản v4. Mở v4, N chỉ còn D, tìm Vinh chỉ còn A, tìm Bình thấy B vẫn nối H, chưa ghi nhận con. Trong bản v5 chỉ thêm lại B vào N, từ N thấy D và Bình mã B, từ B có lại N, liên kết M với A giữ nguyên.

## SA · MVP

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

## DEV · MVP

### DEV.changes

Mở trực tiếp app/index.html, dùng app/style.css và hai tệp JavaScript cùng thư mục. Dán bản chữ giả theo hướng dẫn, bấm Mở sổ rồi gõ tên và chọn người. Chọn phụ huynh hoặc con để đi tiếp. Khi thay bản, tự lưu nguồn bên ngoài, đổi nội dung ô dán rồi mở lại.

Chạy `node --test app/tests/book.test.js app/tests/viewer.test.js` trên Node 24. Cả 10 nhóm đạt, gồm 4 nhóm mô hình và 6 nhóm gọi mã giao diện thật qua app/tests/dom.js mô phỏng các phần tử và sự kiện. Không có tệp thực thi trình duyệt cho Playwright. Chưa kiểm tra hiển thị, thao tác bàn phím, đóng thẻ hay khôi phục biểu mẫu trên trình duyệt thật. Chưa có người dùng thử, số đo giá trị hay phê duyệt.

- AC-1 và AC-2. app/index.html hướng dẫn tự chép và cảnh báo không lưu. app/book.js so tên có dấu, app/viewer.js hiện cả mã, tên và dấu hiệu. app/tests/viewer.test.js thử trống, tìm Sen, hai Vinh, từ Nam qua A tới L và tìm lại Nam sau Quế.
- AC-3 và AC-4. app/book.js dựng lại danh sách con từ toàn bộ mã phụ huynh. app/tests/book.test.js đổi cả thứ tự lẫn nội dung nhưng giữ cùng nhãn. app/tests/viewer.test.js đọc từ các nút và tiêu đề sau khi chọn từng người. Bản thay về N từ B, còn A chỉ có M. Bản bổ sung mở lại cho ba phụ huynh A, B, D, mỗi người nối N đúng một lần.
- AC-5. app/book.js báo dòng lỗi. app/viewer.js bỏ cả nhãn và nút cũ khi nhập. app/tests/viewer.test.js từ v1 thử riêng 11 bản lỗi, có cả vòng ở nhánh riêng, giữ nguyên nháp và sửa về v2 được. app/tests/book.test.js kiểm thêm tổ tiên chung hợp lệ, mã dạng chữ số và chuẩn hóa Unicode.
- AC-6. app/viewer.js xóa biểu mẫu khi rời hoặc hiện lại trang. app/tests/viewer.test.js phát sự kiện mô phỏng phiên, nạp lại v2 theo hai thứ tự đều đi được N qua B đến H.
- AC-7. app/tests/viewer.test.js qua app/viewer.js thử v4 rồi v5. Vinh chỉ còn A, Bình mã B vẫn nối H, từ chưa ghi nhận con chuyển sang có N. M vẫn là con A.

Bản đồ sau đây lấy từ lần chạy DOI qua DOM mô phỏng.
[implemented] NHANH AC-3 MATCH DOI {"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]}

## QC · MVP

### QC.review

Đã so SHA-256 của kế hoạch với hồ sơ niêm phong và đối chiếu toàn văn nhận định đã đăng ký trước khi chạy. Tôi lập phiếu riêng gồm từng cặp mã con và phụ huynh từ nguồn giả. Đối chiếu từng mã, tên và dấu hiệu trên nút rồi bấm cả hai chiều, kể cả nhánh không sửa. Bản v1 cho N nối A và D, A có M và N, B chưa ghi nhận con. Sau khi nạp bản đảo dòng, tôi đọc được trạng thái sau từ các nút và tiêu đề.

[observed] NHANH AC-3 MATCH DOI {"ban":"v2","phuHuynhN":["B","D"],"conA":["M"],"conB":["N"],"quaVinh":"H","phuHuynhM":["A"]}
[pretest] AC-5 Khi đang tra Huệ trên v1, thêm N vào dòng L, tạo vòng L → N → A → L. Ô tìm khóa ngay lúc sửa, nhãn cùng nhánh cũ biến mất. Mở báo vòng qua L ở dòng 2, giữ nguyên nháp với chữ “Bản nháp chưa mở”. Cả nút Huệ ngoài vòng cũng không tra được. Sửa sang v2 thì tra lại được.
[evidence] SIMULATED Node 24 chạy mã thật với bộ mô phỏng app/tests/dom.js của Dev. QC tự lập nguồn, phiếu chấm và sáu nhóm kiểm định riêng. Đã đọc HTML và CSS. Máy thiếu tệp chạy trình duyệt, chưa xác minh hiển thị, bàn phím, đóng thẻ hay cách trình duyệt phục hồi biểu mẫu. Chưa thử với người dùng, chưa đo công sức so với giấy, chưa xác nhận giá trị hay phê duyệt.

Kiểm thêm hai mã p và P của hai người cùng tên Bách. Khi bỏ cả Xuân và chuyển Cúc từ p sang P trong bản cùng nhãn, tìm Xuân không còn kết quả, Cúc chỉ dẫn lên P và p không còn con. Đối chiếu độc lập toàn bộ 4.096 đồ thị bốn mã không tự nối bằng bao đóng bắc cầu. Cả 543 đồ thị hợp lệ khớp hai chiều và 3.553 đồ thị còn lại đều bị từ chối vì vòng.

Chạy lại bằng `node --test app/tests/book.test.js app/tests/viewer.test.js .local/agent-runs/qc/check.test.js` trong worktree có mã kiểm định riêng. Bản thử chỉ đọc nguồn giả tại máy. Người giữ chịu trách nhiệm giữ bản ngoài trang và kiểm nguồn trước khi mở. Cần người chuẩn bị và người chấm riêng khi so với giấy, đổi thứ tự tra để giảm ảnh hưởng trí nhớ và tính cả công chép, sửa, kiểm lại qua nhiều lượt. Dừng nếu sai nhánh hoặc tốn công hơn giấy ở cùng độ đúng.
[audit] 8f2dc78f98523e39 | Giữ cùng nhãn bản khi đính chính có thể làm trang tái dùng danh sách con cũ. | Đối chiếu từng liên kết hai chiều với phiếu theo mã. Cùng nhãn và thứ tự dòng, THEM cho A có M và N, DOI cho A chỉ có M. Cả hai lần đều đi từ N qua B đến H rồi về N. Phiên mô phỏng mới trống, chỉ nạp lại v2 từ tệp riêng mới có nhánh đã sửa. | Khớp cam kết tra đúng bản đang mở. Chọn bản mới nhất và giữ nguồn vẫn do người giữ sổ thực hiện, chưa đo giá trị thực tế.

### QC.business

AC-3 và AC-4. Tôi thử giả thuyết tra lên đúng nhưng danh sách con còn sót. Trên v2 từ N qua Vinh ở Bến tới Huệ và bấm ngược về B rồi N. Vinh ở Đồi chỉ có M. Trên v3 mở hai lần, cả hai Vinh đều dẫn xuống N, D cũng chỉ có một N. Cùng thao tác với hai bản giữ nguyên nhãn @thu và thứ tự dòng, mở bản thêm rồi bản thay. N chuyển từ A, B, D sang B, D và A mất đúng N. B vẫn có N một lần, M vẫn qua A tới L. Kết quả loại được việc tái dùng bản cũ theo nhãn, nhưng trang không giúp chọn bản có hiệu lực.

### QC.results

- AC-1 PASS Kiểm hướng dẫn, cảnh báo giả và tự lưu trong HTML. Mở trống bị chặn. Tự lập t1 rồi tra Sen thấy S ở Đồi, chưa ghi nhận phụ huynh.
- AC-2 PASS v1 có đủ hai Vinh. A nối L và có M, N. B nối H và chưa ghi nhận con. Tìm Quế báo không có kết quả rồi tìm lại Nam đi qua A tới L.
- AC-3 PASS v2 đảo dòng cho N nối B ở Bến và D ở Làng. Lần qua B tới H và ngược về N. A ở Đồi chỉ có M, từ M vẫn tới L qua A. Mã và dấu hiệu trên nút khớp đích.
- AC-4 PASS Nạp v3 hai lần cho N nối đúng A, B, D. A có M, N. B và D mỗi người chỉ có N. Từ N đi lên được cả L lẫn H qua đúng hai Vinh.
- AC-5 PASS Mười một bản lỗi riêng đều nêu dòng và lý do, giữ nháp và chặn tra. Gồm các trường thiếu, trùng, mã lạ, tự nối, vòng qua L và vòng ở nhánh tách rời. Sửa thành v2 khôi phục đúng cả hai chiều.
- AC-6 PASS Ghi v2 vào tệp riêng, phát sự kiện rời trang khi có nháp dở rồi tạo phiên mô phỏng mới. Ô dán và kết quả trống. Đọc lại tệp, nạp lại trước và sau khi đảo hai Vinh đều thấy nhãn v2 và N qua B tới H.
- AC-7 PASS v4 chỉ còn D trên N, Vinh chỉ còn A, Bình mã B nối H và chưa ghi nhận con. v5 khôi phục N dưới Bình, N vẫn nối D, M vẫn nối A.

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
