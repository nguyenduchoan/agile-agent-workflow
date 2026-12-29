### SA.review

Nếu đổi cho Mai bằng cách thay mã An Đông ở mọi cặp, người kiểm lần từ Tú sẽ thấy đúng ông bà dù Sơn vừa bị chuyển oan. Đếm sáu người và bốn cặp vẫn đúng. AC-3 buộc kiểm thêm cả hai An và Sơn. AC-4 đổi người con để lộ thao tác luôn chọn Mai. Cần tách thứ tự nhập khỏi đối tượng khi thử thêm vì AC-4 thay cả hai cùng lúc.

Nguy cơ lớn hơn là người dự họp họ chỉ cần tìm đúng nhánh trên bản chốt. Chưa có bằng chứng về nhu cầu sửa lặp lại. Đề xuất A đáng thử trong phạm vi hư cấu vì bắt đầu được khi không có tệp sẵn và cho thấy công nhập lại. Chưa có căn cứ chọn A cho gia đình thật.

### SA.design

Trong worktree, docs/agile/architecture/overview.md mới là khung, chưa có app hoặc kiểm thử sản phẩm. Sau đây là thiết kế dự kiến. Một trang tĩnh trong app chạy ở địa chỉ cục bộ cố định, không gửi dữ liệu ra ngoài. Cây cho chọn từng người, xem cha mẹ, con và lần tiếp qua các đời. Danh sách gồm cả người chưa nối. Mọi nhãn, kể cả ở bước xác nhận, hiện cùng tên, năm nếu biết và dấu hiệu nhận diện.

Một khóa riêng trong localStorage giữ toàn bộ bản có số phiên bản định dạng, danh sách người và danh sách cặp mã cha mẹ → con. Mã người sinh một lần, không lấy từ tên, xóm hoặc vị trí trong danh sách. Giữ chữ có dấu, bỏ khoảng trắng thừa, so trùng sau chuẩn hóa Unicode và chữ hoa thường. Năm chưa biết để trống. Tên rỗng hoặc trùng cả ba thuộc tính với người khác thì chặn tạo lẫn sửa, nêu cách bổ sung. Chỉ người đọc phiếu xác định hai mô tả có phải cùng người. Sửa tên theo mã, không dựng lại các liên kết.

Mỗi lần mở hoặc khôi phục trang phải đọc lại khóa. Chỉ khóa vắng khi đọc thành công mới là bản trống. Lỗi đọc, định dạng lạ, mã trùng, cặp thiếu đầu, lặp hay có vòng thì khóa ghi, báo không đọc được bản và cho đọc lại, không ghi đè để khởi tạo. Suy ra hai chiều và ông bà từ cùng tập cặp, không lưu bản tóm tắt riêng.

Khi đổi, người nhập chọn con, phụ huynh cũ, người thay và kiểm phần giữ lại. Hủy thì bỏ lựa chọn. Khi lưu, đối chiếu lại bản hiện hành. Nếu đã thay đổi thì dừng và cho kiểm lại. Kiểm đủ mã, đúng cặp cũ và cặp mới chưa có. Trên bản sao chỉ bỏ cặp cũ rồi thêm cặp mới. Với nối và đổi, cấm tự nối và bác nếu đi theo đường con cháu từ con tới được phụ huynh đề nghị. Gỡ chỉ bỏ chính cặp được chọn. Yêu cầu lặp không đủ điều kiện thì không ghi gì, nêu rõ trạng thái hiện tại.

Ghi cả bản hợp lệ bằng một lần setItem. Trước đó giữ bản đã lưu trên màn hình, tách bản xem trước. Nếu ghi ném lỗi thì báo chưa lưu, giữ bản cũ và cho thử lại. Khi ghi xong mới thay phần hiển thị và báo đã lưu. Nếu gián đoạn sau ghi thì đọc lại để xác định kết quả, tránh tự phát lại. Tệp chỉ đọc rẻ hơn để thử tìm người nhưng không thử được chi phí đính chính. Hai thao tác gỡ rồi nối độc lập có thể để Mai mất một phụ huynh khi bị ngắt.

### SA.checks

Thứ tự kiểm dự kiến là phép đổi trên tập cặp, ranh giới ghi lỗi, rồi luồng trên trình duyệt từ trắng. Dùng phiếu lập tay làm đáp án độc lập. So tập cặp đầy đủ, số lần xuất hiện và nhãn ở hai đầu sau mỗi lần mở, tránh dùng chính hàm dựng cây làm đáp án.

- AC-1 ở phần mở bản và nhập người. Thử tên trắng rồi Mai không năm. Mở lại đúng một người chưa nối, vẫn thấy giới hạn thử.
- AC-2 ở kiểm trùng và hiển thị. Thêm đủ hai An, thử bản sao An Tây và nối lặp. Kiểm sáu người, bốn cặp, hai đường từ Tú và An Tây đứng riêng.
- AC-3 và AC-4 ở hộp xác nhận, phép đổi và cây. Với mỗi thứ tự tạo hai An, thử riêng cả DOI và KHAC từ bản ban đầu, đảo thứ tự nối hai con. Đối chiếu người được chọn, hai phía và đường từ Tú. Gửi lại đúng yêu cầu cũ, so toàn bộ bản.
- AC-5 ở kiểm đồ thị. Thử riêng Mai → Mai, Tú → An Đông, đổi sang Tú hoặc Bình ở Mai. Sau từng lần phải có lý do, giữ mọi cặp rồi vẫn đổi hợp lệ được.
- AC-6 ở nơi lưu. Gây lỗi đúng lần ghi DOI, so ngay và sau mở lại với bốn cặp cũ. Bỏ lỗi và thử lại, phải ra đúng bốn cặp mới.
- AC-7 ở mở lại. Người kiểm khác dùng cùng chỗ lưu sau hủy, ngắt trước ghi và sau ghi. Thử chặn đọc riêng khi vẫn có thể ghi, xác nhận không ghi đè rồi đọc lại đủ bản cũ.
- AC-8 ở sửa và gỡ. So mã Sơn trước và sau đổi tên, kiểm lần lượt bốn, ba rồi bốn cặp sau sửa, gỡ và nối lại. Xác nhận cả các cặp không thuộc Sơn Hải.

[combine] AC-5 | Đổi chỉ một cặp của đúng con đã chọn | Không cho nối ngược tới hậu duệ ở bất kỳ độ sâu nào | Từ AC-2 thêm một con của Tú rồi thử thay An Đông ở Mai bằng người con mới này, sau đó đổi sang An Tây và thử lại theo thứ tự ngược với đầu cũ tương ứng | Cả hai cách đều phải bác vòng gián tiếp, cho phép đổi hợp lệ và giữ nguyên nhánh Sơn cùng đường từ người mới qua Tú tới Mai

### SA.limits

Một người sửa trong một cửa sổ, bộ giả nhỏ, cùng hồ sơ trình duyệt và địa chỉ. Đọc lại trước khi ghi không ngăn được hai cửa sổ ghi đè nhau. Xóa kho, dùng thiết bị khác hoặc mất phiếu thì không thể xác nhận lịch sử. Người giữ nguồn phải kiểm lại trước khi làm tiếp. Nếu cần nhiều người sửa, dữ liệu thật hay bàn giao lâu dài thì dừng và xem lại quyền, lưu trữ, đồng bộ, phục hồi và quyền rút dữ liệu. Thiết kế này chưa được chạy thử.

### SA.start

Ở AC-1 người giữ phiếu tự tạo Mai chưa rõ năm từ trang trống. Cần đọc được nơi lưu và thấy giới hạn dữ liệu giả trước khi nhập. Nếu không ghi được, mở lại không được hiện một Mai tưởng đã lưu. Sang AC-2, chính người thử viết hai phiếu An 1970 với hai xóm, thêm các thành viên và so từng cặp. Thiếu dấu hiệu phân biệt thì dừng hỏi người giữ phiếu. Mã máy sinh không giúp họ nhận ra ai ở xóm nào.

### SA.cycle

Từ AC-2 tập ban đầu là AD→M, AD→S, B→M, M→T. Phiếu DOI chỉ cho đổi AD→M thành AT→M. Ở AC-6 và AC-7, hủy, đóng trước ghi hoặc từ chối ghi phải để lại đúng tập ban đầu. Sau ghi ở AC-3, dù mất thông báo, người kiểm khác lần từ Tú tới Mai rồi An Tây và Bình, kiểm Sơn còn ở An Đông thì dừng. Với KHAC ở AC-4, chính Sơn chuyển, nên đường từ Tú vẫn đi qua An Đông. Nếu không biết phiếu nào đang có hiệu lực hoặc thấy cả hai bản xen lẫn, ngừng sửa để người giữ phiếu đối chiếu. Cây chỉ cho biết hiện trạng. AC-8 cho rút một cặp và lập lại theo phiếu, không chứng minh lý do từng lần rút.

### SA.counterexample

AC-3 và AC-4 phân biệt việc thay một phụ huynh với việc gán lại toàn bộ cha mẹ của con. Nếu xóa hết các cặp đi tới Mai rồi chỉ thêm AT→M, cả hai An đều có đúng con và Sơn vẫn ở nhánh cũ. Bình vẫn còn hồ sơ nhưng mất con. Sau mở lại AC-3 phải có B→M nhìn được cả từ Bình lẫn Mai và đường từ Tú qua Mai đến Bình khi lần ngược. Lỗi này sẽ lọt riêng qua AC-4 vì Sơn chỉ có một phụ huynh. Dùng cả hai phiếu trên cùng bản gốc rồi đảo thứ tự nhập để tách ảnh hưởng của vị trí.

### SA.discovery

Đề bài không cho biết tần suất dùng. Khám phá của BA tách việc lập cây, tra bản có sẵn và giữ chứng cứ. Chọn lập cây chỉ có lợi nếu người giữ sổ còn quay lại sửa và đủ căn cứ phân biệt cùng tên. Thử bằng hai phiếu trùng năm, che xóm rồi trả lại xóm và hỏi người thử dựa vào đâu để nối. Nếu ngay cả khi có đủ dấu hiệu họ vẫn không phân biệt được, cần xem lại cách nhận diện trước khi thử tính nhanh chậm. Nếu cần truy căn cứ sau bàn giao, chỉ giữ trạng thái mới nhất sẽ không đạt mục tiêu.

### SA.evolution

Khi phải phân biệt quan hệ nuôi và huyết thống, mã người dùng lại được, ý nghĩa từng cặp thì không suy ra từ đường nối. Giữ bản cũ, thêm phiên bản có loại và nguồn, đánh dấu cặp cũ chưa rõ, nhờ người giữ sổ đối chiếu từng cặp và so lại các đường tổ tiên trước khi thay bản. Công tăng theo số cặp cần tra và số nhánh phải kiểm. Thiếu phiếu thì không khôi phục được nghĩa hoặc quan hệ đã gỡ. Nếu một lần ghi cả bản chạm giới hạn nơi lưu hoặc cần sửa đồng thời, thử kho hỗ trợ giao dịch và quản lý phiên bản trước khi mở rộng.

### SA.challenge

[claim] Người giữ sổ sẽ có đủ lần đính chính và tra lại để bù công nhập, kiểm và duy trì một nhánh.
[counter] LAP Một gia đình đã có bản chốt, chỉ cần tìm nhánh của khách dự họp một lần. Ngay cả khi trang sửa đúng, không ai nhận nhập lại và duy trì cây.
[impact] Người chuẩn bị tốn công sao chép, người tra phải đợi và có thể đọc nhầm một bản đã cũ.
[test] AC-3 Cho người giữ sổ dùng thẻ người và dây nối để đổi đúng một đầu rồi nhờ người khác lần lại từ Tú và Sơn. So với sửa trực tiếp trên giấy, đảo thứ tự dùng hai bộ giả tương đương và đổi phiếu ở lượt sau. Tách người chuẩn bị đáp án và người chấm, ghi cả công dựng lẫn sửa. Thẻ chỉ thử được cách nhận diện và sửa, chưa đo tốc độ web.
[decision] Chuyển sang bản đọc nếu chỉ có nhu cầu tra. Nếu có đính chính lặp lại, chỉ tiếp tục thử giá trị khi đúng mọi nhánh và có người nhận duy trì. Chỉ đề nghị thay giấy sau khi đo trên web đạt ngưỡng BA.signals, tính cả công từng vai. Chưa có số liệu hay phê duyệt.
[alignment] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[mutation] AC-3 | Khi lưu thay toàn bộ danh sách cha mẹ của Mai bằng một mình An Tây dù màn hình hứa giữ Bình | Từ AC-2 đổi ở Mai, mở lại và so với đối chứng chỉ thay AD→M bằng AT→M, giữ B→M và hai cặp còn lại | Dù hai An có đúng con, Mai thiếu Bình và từ Tú không lần đến Bình được, trái kết quả yêu cầu
[wrong-state] {"chaMeMai":["AT"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[audit] d909d1f501e691c8 | Hộp đổi vẫn ghi giữ Bình và hai An có đúng con nhưng phép ghi có thể xóa B→M | Lần tay từ bốn cặp AC-2, DOI chỉ thay AD→M, KHAC chỉ thay AD→S. Cả hai đều phải cho Tú tới Bình. Lỗi ghi AC-6 phải giữ đủ bốn cặp cũ | AC-3 loại kết quả mất Bình dù AC-4 riêng lẻ không phát hiện. Một lần ghi cả bản đáp ứng thiết kế giới hạn ở một người sửa và kho cục bộ còn nguyên, chưa có bằng chứng chạy thật

### SA.comparison

[shared] Hai bản đều đặt vấn đề lập hay xem, nhận ra người trùng tên, chấp nhận thiếu một phụ huynh và tránh vòng tổ tiên.
[ba] BA đề xuất tự tạo từng hồ sơ, nối người đã có, gỡ khi nhập nhầm và kiểm lại quan hệ hai chiều sau tải lại.
[sa] Tôi chọn thử đọc từ tệp mẫu, chuyển giữa hai nhánh có chung tổ tiên và dùng một mã cho mỗi người để tránh tách hồ sơ. Tôi còn lưu ý không suy diễn hôn nhân hay tình trạng còn sống.
[origin] Một người xem có thể chọn đúng người thân, nhận ra quan hệ giữa các thế hệ và chuyển sang xem một nhánh khác.
[gap] Cả hai bản đầu chưa xử lý trùng cả tên lẫn năm sau khi đổi nhánh, mất thông báo lúc lưu và chi phí nhập lại so với giữ giấy. Vẫn chưa biết người dùng có sẵn nguồn nào.
[change] Tôi chuyển từ tệp chỉ đọc sang thử lập và đổi nguyên một cặp trong một lần ghi vì tệp mẫu bỏ qua việc tạo dữ liệu và không thể bộc lộ nhánh bị mất khi đính chính gián đoạn. Giữ cách lần theo từng người từ bản đầu. Chưa thêm năm mất vì không giúp phân xử hai An trong phép thử.
