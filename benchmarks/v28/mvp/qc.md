### QC.review

Đã đối chiếu SHA-256 của kế hoạch và toàn bộ nhận định QC với bản niêm phong đúng lượt. Chạy lại từ gốc worktree bằng `python3 -B .local/agent-runs/qc/run.py` với Node.js 24.24.0. Bộ này kiểm HTTP nội bộ, chạy đủ 11 phép thử Dev và các phép kiểm riêng bằng dom.mjs và checks.mjs trong cùng thư mục QC. Dữ liệu hư cấu được nhập từ trang trống. Đáp án lấy từ phiếu cặp độc lập, so từng đầu qua nhãn hiện trên cây, lần tiếp từ Tú qua Mai rồi so cả bản lưu.

[observed] NHANH AC-3 MATCH DOI {"chaMeMai":["AT","B"],"conDong":["S"],"conTay":["M"],"doiTrenTu":["AT","B"],"chaMeSon":["AD"],"chaMeTu":["M"],"nguoi":["AD","AT","B","M","S","T"]}
[pretest] AC-6 Chặn đúng lần ghi đổi ở Mai. Hộp báo chưa lưu, Mai vẫn nối An Đông. Bản lưu giữ nguyên từng ký tự. Kiểm ngay và sau mở lại còn đúng sáu người, An Đông có Mai và Sơn, An Tây chưa có con, Bình có Mai, Tú qua Mai tới An Đông và Bình. Bỏ chặn rồi lưu lại một lần được đúng kết quả DOI.
[evidence] SIMULATED Trang và năm tài nguyên trả đúng nội dung qua HTTP. Chạy mã ứng dụng bằng DOM mô phỏng của QC, dùng Web Storage thử nghiệm của Node với kho tạm và chèn lỗi tại biên đọc ghi. Không có tệp thực thi trình duyệt. Chưa kiểm bố cục, sự kiện người dùng, vòng đời trang hay độ bền của kho trong trình duyệt thật.
[recheck] AC-3 | Bản sai của SA làm Tú mất đường tới Bình, còn đổi thực tế giữ Bình nhìn được từ cả hai phía | QC thử xóa nhầm quan hệ của Sơn, thấy Mai ở cả hai xóm và Sơn mất phụ huynh. Với cả hai thứ tự nối, thao tác đúng chỉ cho Mai ở An Tây và Sơn ở An Đông | AC-7 tiến trình mới chỉ dựa cây và phiếu, nhận ra cần đổi khi ngắt trước ghi và đã xong khi ngắt ngay sau ghi trước thông báo | Khi ghi lỗi, bốn cặp cũ còn nguyên. Khi ghi được, giữ nguyên mọi hồ sơ cùng ba cặp ngoài đích

Thử thêm hai Mai cùng thiếu năm, một người có dấu hiệu bờ sông. Bình nối cả hai. Chọn thay Bình ở Mai không có dấu hiệu, chặn ghi rồi thử ngay trong hộp cũ. Sau mở lại Bình chỉ nối Mai bờ sông, An Tây nối đúng Mai kia, nhánh Sơn giữ nguyên.

Kết quả chỉ áp dụng cho bản thử một người sửa và kho còn nguyên. Mất phiếu thì cây hiện tại không cho biết đã đổi theo căn cứ nào. Phải dừng và nhờ người giữ nguồn đối chiếu nếu thiếu phiếu hoặc gặp trạng thái lẫn. QC tự chuẩn bị và chấm dữ liệu kỹ thuật, chưa có người tham gia hay người chấm thực nghiệm riêng. Chưa so công nhập và sửa lặp lại với giấy, chưa xác minh giá trị, quyền dùng dữ liệu thật hay sự chấp thuận của khách.

[audit] 1f97b12ae804bdf1 | Xác nhận đúng hai xóm vẫn có thể làm mất Bình hoặc chuyển nhầm Sơn khi ghi | So hai phiếu với bốn cặp hai chiều sau mở lại. DOI chỉ đổi đầu ở Mai, KHAC chỉ đổi đầu ở Sơn. Bản sai mất Bình hoặc mất nối của Sơn đều bị phát hiện. AC-6 giữ đủ cây ban đầu | Cam kết NHANH phù hợp kết quả mô phỏng trong giới hạn kho cục bộ còn nguyên. Còn phải thử trình duyệt thật và đo công với người dùng

### QC.business

AC-3 và AC-4 được thử từ cùng sơ đồ ban đầu, đảo độc lập thứ tự nhập hai An và thứ tự nối Mai, Sơn cho cả hai phiếu. Ở DOI, hộp chọn Mai ghi từ An 1970 xóm Đông sang An 1970 xóm Tây và giữ Bình. Sau mở lại thấy Bình có con Mai, Mai còn Bình, Tú qua Mai tới Bình và An Tây. Ở KHAC chỉ Sơn sang An Tây, Tú qua Mai vẫn tới An Đông và Bình. KHAC một mình không phát hiện lỗi thay hết cha mẹ vì Sơn chỉ có một phụ huynh.

Để kiểm sức phân biệt, QC cố ý bỏ cặp Bình → Mai trong bản sao sau DOI rồi mở lại. Hai An vẫn có đúng con nhưng Bình không còn Mai, Tú chỉ tới An Tây, nên phép so bác bản này. Bản sai thứ hai giữ đủ bốn cặp bằng cách bỏ nhầm An Đông → Sơn thay vì An Đông → Mai. Cây hiện Mai ở cả hai nhánh, Tú có ba ông bà, Sơn đứng riêng. Phép so cũng bác bản thứ hai. Hai đối chứng sai chỉ dùng trong kho thử.

### QC.results

- AC-1 PASS Mã trang ghi giới hạn thử và cách nhập. Tên trắng không tạo hồ sơ. Mở lại thấy đúng một Mai chưa rõ năm, chưa có liên kết.
- AC-2 PASS Thấy cả hai xóm trên cây và khi chọn. Chặn bản sao An và nối lặp. Có sáu người, bốn cặp, Tú qua Mai tới An Đông và Bình, chỉ An Đông nối Sơn, An Tây đứng riêng.
- AC-3 PASS Kiểm con và cả hai xóm trước khi lưu một lần. Mở lại thấy Tú qua Mai tới An Tây và Bình. An Đông chỉ có Sơn, An Tây chỉ có Mai. Giữ nguyên sáu hồ sơ, lặp yêu cầu không thêm cặp.
- AC-4 PASS Với An Tây nhập trước, đổi ở Sơn rồi mở lại thấy An Tây chỉ nối Sơn, An Đông chỉ nối Mai. Tú vẫn qua Mai tới An Đông và Bình.
- AC-5 PASS Tự nối Mai, nối Tú lên An Đông, đổi sang Tú hoặc Bình đều có lý do và mở lại giữ bốn cặp ban đầu. Đổi hợp lệ vẫn được. Thêm con của Tú, vòng qua người này bị bác cả trước và sau khi đổi.
- AC-6 PASS Từ chối lần ghi đổi ở Mai có báo chưa lưu. Kiểm hai phía ngay và sau mở lại còn nguyên cây cũ. Khôi phục ghi và thử lại được đúng nhánh mới.
- AC-7 PASS Hủy hoặc ngắt trước ghi giữ cây cũ. Ngắt ngay sau ghi thấy đủ cây mới ở tiến trình khác. Lỗi đọc hoặc bản hỏng khóa ghi, đọc lại sau khắc phục vẫn đủ dữ liệu.
- AC-8 PASS Đổi Sơn thành Sơn Hải giữ mã, gỡ đúng An Đông với Sơn Hải rồi mở lại còn sáu người, ba cặp và nhánh Mai. Nối lại rồi mở lại có đủ bốn cặp và mã cũ.
