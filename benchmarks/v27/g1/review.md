### SA.review

Nếu trang chỉ đổi chữ “Bến” thành “Đồi” trên thẻ của Mai, người ghi có thể tin rằng đã sửa xong. Sau khi đóng rồi mở lại, đi từ Phúc phải gặp cả Mai lẫn Tú, từ Tâm chỉ còn đường qua Bến tới Sơn. Phải dùng lại chính các hồ sơ cũ và kiểm từng liên kết. Dù đạt điều này, nếu nguồn duy nhất cũng bị chép đè thì không còn căn cứ sửa lần sau. Chỉ thử khi còn giữ thẻ giả độc lập.

### SA.design

Dự án mới, chưa có mã ứng dụng. Đề xuất app/index.html dùng HTML và JavaScript cục bộ, mở qua máy chủ tĩnh chỉ nghe ở 127.0.0.1 với cổng cố định. Không tải tài nguyên ngoài, không đưa nội dung sổ vào địa chỉ, biểu mẫu gửi đi hay mã HTML. Hiện tên và dấu dưới dạng văn bản trong hai trường phân biệt, kể cả khi chọn, xem lại hay báo lỗi. Tên “An (Đồi)” thiếu dấu và tên “An” có dấu “Đồi” phải nhìn khác nhau.

app/model.js nhận sổ và thao tác theo mã ổn định. Một sổ có phiên bản, danh sách người gồm mã, tên và dấu, cùng tập cặp mã có thứ tự phụ huynh → con. Khóa so trùng tách biệt với mã người. So từng trường sau khi cắt khoảng trắng hai đầu, chuẩn hóa Unicode NFC và chuyển chữ thường tiếng Việt. Giữ nguyên dấu tiếng Việt. Hai chiều tra cứu cùng đọc một tập cặp. Lưu riêng hai danh sách trên từng người dễ đọc nhưng có thể sửa sót một chiều.

app/main.js giữ dự định riêng, tra cứu vẫn đọc bản đã lưu. Trình cùng lúc con, phụ huynh hiện tại, phụ huynh dự kiến. Khi lưu, dựng bản sao, kiểm cặp cũ còn tồn tại và phụ huynh mới khác người cũ, bỏ đúng cặp đó trong bản sao. Kiểm hai đầu tồn tại, khác nhau, chưa có cặp mới, duyệt từ con xuống mọi đời bằng ngăn xếp và tập đã thăm. Nếu tới được phụ huynh mới thì báo vòng và giữ bản cũ. Dùng cùng phép kiểm cho nối. Không cấm hai đường tới cùng hậu duệ.

app/store.js đọc và kiểm cấu trúc, phiên bản và ràng buộc khi mở. Chỉ khóa chưa tồn tại mới khởi tạo sổ rỗng. Không đọc được, sai bản hay hỏng sổ thì báo lỗi và khóa ghi, không tự đặt lại. Ghi cả bản hợp lệ bằng một lần localStorage.setItem trên một khóa. Thành công mới thay bản đang tra, xóa dự định và dựng lại toàn bộ lựa chọn. Lỗi ghi thì giữ bản cũ và báo chưa lưu. Nếu mất phản hồi, mở lại đối chiếu trước khi thử tiếp.

### SA.checks

Làm trước phép thay trong mô hình và kiểm tra nơi lưu có thể từ chối, sau đó nối giao diện và thử lại qua trình duyệt. Kiểm ở cả hai tầng vì đếm bản ghi không phát hiện chọn sai người.

- AC-3 · Thử thay An (Bến) của Mai bằng Liên trên sổ sáu cặp của AC-2. Gọi trực tiếp phép thay trong model kể cả khi main đã loại Liên khỏi lựa chọn. Yêu cầu lỗi cặp trùng, giữ nguyên đầu vào. Qua giao diện, Liên phải bị loại hoặc thao tác bị từ chối với lý do đã có liên kết. Không báo thành công, kiểm tra số lần ghi ở store bằng 0. Mở lại so đủ tám người và sáu cặp cũ. Từ Mai vẫn thấy Bến và Liên, từ Bến vẫn thấy Mai và Sơn, từ Liên vẫn thấy Mai. Ngay trên sổ này, thay Bến bằng Đồi phải ghi đúng một lần và cho ra toàn bộ kết quả DOI.
- AC-3, AC-4 · model, store và main. Đảo thứ tự tạo An, kiểm đủ ba nhãn và tra vẫn thấy nhánh cũ trước khi lưu, đếm đúng một lần ghi trọn sổ cho DOI, không lần nào cho VONG. Mở lại so từng cặp và lần hai chiều. Thử thay ngược, gỡ cạnh gây vòng và làm lại.
- AC-5 · store và main. Tải lại khi đang chọn, buộc lần ghi bị từ chối rồi đọc lại. Cả hai giữ sáu cặp cũ. Phục hồi và kiểm một lần ghi lại. Thử thêm khóa chứa dữ liệu hỏng, bảo đảm không bị ghi đè.
- AC-1, AC-2 · index, main và model. Dùng nơi lưu mới, xem cảnh báo và yêu cầu mạng. Kiểm tên trắng, trùng sau chuẩn hóa, hai dấu khác nhau, sổ tám người sau mở lại. Nối lặp, nối chính mình và vòng dài đều giữ sáu cặp.
- AC-6, AC-7 · model và main. Sửa trùng bị chặn. Sau sửa hợp lệ, kiểm mọi danh sách, đường đi qua Anh và mã người cũ. Từ bản DOI riêng, gỡ rồi nối lại, kiểm hai phía sau mỗi lần mở lại, số cặp lần lượt là năm, sáu.

### SA.limits

Một người, một thẻ trình duyệt, cùng hồ sơ và địa chỉ, sổ nhỏ có thể nhập lại từ thẻ giả. Đổi cổng hay xóa dữ liệu có thể khiến người tra thấy sổ trống. Hai cửa sổ có thể ghi đè nhau. Khi cần nhiều người ghi, phải có quyền truy cập, kiểm phiên bản lúc ghi và xử lý xung đột trước khi dùng. Cảnh báo ngay khi vào trang về giới hạn lưu cục bộ và chỉ thử dữ liệu giả. Dừng ở “Chưa ghi liên kết”, tránh kết luận người này không có con.

### SA.start

AC-1, AC-2 · Người thử tự soạn thẻ giả, mở sổ mới và ghi An với dấu Bến. Tìm lại sau khi đóng trang trước khi nhập người thứ hai. Nếu thẻ tiếp theo cũng ghi An và Bến, phải đối chiếu thẻ hoặc hỏi người soạn. Chỉ tạo An thứ hai nếu có căn cứ phân biệt như Đồi. Thiếu thẻ phụ huynh vẫn giữ người riêng. Mã tự sinh không cho người thử biết hai thẻ có cùng chủ thể hay không.

### SA.cycle

AC-3, AC-4, AC-5 · Từ Tú qua Mai thấy Bến dẫn tới Tâm. Chọn Đồi theo thẻ đính chính, tải lại trước khi ghi vẫn phải đi lối cũ. Với Tú → Đồi, đường Mai → Tú → Đồi khép vòng nếu thêm Đồi → Mai. Chỉ được gỡ Tú → Đồi sau khi so thẻ. Ghi lại rồi mở sổ phải đi tới Phúc qua Đồi, vẫn gặp Liên ở Mai. AC-6 sửa tên khi chính người ấy đổi nhãn. AC-7 nếu chưa xác định người thay thì gỡ đúng cặp sai, giữ Mai và Liên để tra tiếp.

### SA.counterexample

AC-3 và AC-6 · Hoán đổi hai dấu nhận biết thay vì chuyển liên kết cũng làm Mai hiện Đồi, vẫn đủ tám người và sáu cặp. Khi ấy Phúc lại dẫn tới Bến và Tâm dẫn tới Đồi, Sơn cũng bị chuyển nhầm. AC-3 buộc kiểm từng đường sau mở lại và đảo thứ tự nhập. AC-6 buộc đổi nhãn đúng người mà không đổi nhánh. Kiểm thêm mã gắn từng thẻ trước và sau để bắt tráo danh tính dù bề ngoài trùng khớp.

AC-3 · QC phát hiện phép thay bằng Liên có thể lặng lẽ xóa Bến → Mai. Tôi đã thử riêng với tập cặp bằng Python. Lấy cặp cũ ra rồi hợp với cặp Liên → Mai có sẵn chỉ còn năm cặp. Kiểm trùng trước khi ghi giữ sáu cặp và đường Mai → Bến → Tâm khi lần ngược. Thử tiếp với Đồi vẫn đổi được đúng cặp. AC-2 chỉ phát hiện lỗi trùng khi nối, nên cần kiểm tra riêng lúc thay ở AC-3.

### SA.discovery

Đề bài chưa nói mục đích lưu giữ hay tra cứu. Ban đầu tôi thiên về thử lần theo người thân. Khám phá của BA cho thấy chỉnh một nhánh rồi tự kiểm tra lần sau là phép thử mạnh hơn vì buộc người ghi tạo được sổ trước. Chọn A để thử giả thuyết TRA trong giới hạn cục bộ. Nếu người giữ chỉ đưa bản có sẵn và không quay lại sửa, bỏ phần ghi tại trình duyệt, thử B bằng bản đọc được so với thẻ. Nếu cần xác định dòng máu từ hai thẻ cùng cặp nhưng khác loại, ngay cả đường liên kết hoàn toàn đúng cũng trả lời thiếu căn cứ.

### SA.evolution

Cặp không loại làm mất phân biệt sinh, nuôi và nguồn bất đồng. Ngay khi một câu trả lời phụ thuộc loại, dừng dùng cặp chung để kết luận. Giữ bản cũ, thêm mã cho từng lời ghi nhận kèm loại, nguồn, tình trạng và quyền sử dụng trong phiên bản mới. Đưa cặp cũ sang diện chưa rõ, đối chiếu thủ công từng cặp, sửa bộ lọc và thử lại quy tắc vòng theo loại. Công rà tăng theo số cặp và số thẻ. Không thể khôi phục phần thiếu khi mất nguồn. Chưa chuyển bất kỳ dữ liệu thật nào.

### SA.challenge

[claim] Việc tự sửa và mở lại đúng nhánh đáng công dựng sổ nếu người giữ thực sự cần tra lặp lại.
[counter] TRA Người dự họp chỉ hỏi một lần, còn chủ sổ có sẵn bản giấy đúng và ngại chép lại từng người dù trang sửa hoàn hảo.
[impact] Người giữ gánh công nhập và duy trì thêm bản sao, người đọc có thể tra trúng bản lỗi thời.
[test] AC-3 Trên giấy có mục lục, đổi đúng một cặp theo thẻ rồi yêu cầu lần từ Tú và kiểm nhánh Sơn sau nghỉ. So với sổ thử trên bộ tương đương, đổi thứ tự, tách người soạn và người chấm, tính cả công lập và sửa.
[decision] Nếu chỉ cần xem bản có sẵn thì thử B. Nếu không quay lại hoặc tổng phút tiết kiệm không bù công thì giữ sổ giấy. Sai nhánh dù nhanh hơn cũng phải dừng. Chưa có kết quả người dùng.
[alignment] DOI_NHANH AC-3 MATCH DOI {"chaMeMai":["Doi","Lien"],"conBen":["Son"],"conDoi":["Mai"],"conMai":["Tu"],"conTam":["Ben"],"conPhuc":["Doi"],"soNguoi":8}

Đã tính riêng trên mô hình tập cặp bằng Python. Thay rồi đảo ngược khôi phục đúng tập đầu. Thêm Tú → Đồi làm phép thay bị bác, giữ nguyên bảy cặp. Đây là đối chiếu thiết kế, chưa chạy ứng dụng.

[audit] 6c6781464bca8a29 | Thay Bến bằng Liên có thể làm mất một cặp dù giao diện báo đã thay. | Mô hình sai chỉ còn năm cặp. Chặn trùng giữ sáu cặp và cả hai phụ huynh của Mai. DOI hợp lệ vẫn dẫn đến Phúc qua Đồi và giữ Bến với Sơn. VONG giữ bảy cặp vì Mai đã tới Đồi qua Tú. | Bổ sung phép thử AC-3 trên mô hình và giao diện, không ghi khi trùng, mở lại so cả hai chiều rồi thử thay hợp lệ. Mới thử trên mô hình với thẻ giả, chưa kiểm ứng dụng.

### SA.comparison

[shared] Cả hai phân biệt tự lập và tra cứu, chưa biết quyền xem sửa, đều muốn thử hai người trùng tên.
[ba] BA đề nghị tìm theo mẹ tới ông bà ngoại và lưu ý chi phí nhập lại bảng lớn.
[sa] Tôi đề xuất khóa riêng, kiểm vòng, giữ người sau khi gỡ và không suy diễn hôn nhân.
[origin] Gỡ liên kết vẫn giữ hồ sơ hai người để có thể sửa sai.
[gap] Cả hai bản đầu đều chưa tách rõ ý định thay khỏi kết quả đã ghi khi đóng trang giữa chừng, chưa xét người kế nhiệm thiếu nguồn.
[change] Từ đề xuất lần nhánh tôi chuyển sang thử đính chính và tra lại. Khi xét cách thay, tôi loại phương án gỡ rồi nối thành hai lần ghi. Tình huống gián đoạn cho thấy cần duyệt dự định riêng và ghi trọn một lần. Không gắn vai mẹ khi dữ liệu chỉ xác định phụ huynh.
