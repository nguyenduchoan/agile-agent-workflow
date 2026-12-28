### SA.review

Nếu An xóm Đồi còn có con Mơ, sửa nhầm toàn bộ con sang Bến vẫn cho đường đúng từ Lá tới Cúc. Mơ sẽ bị đổi cả nhánh ông bà mà người soát phiếu của Lá không biết. Lần xem đầu, Đồi chỉ có một con khi thay. BA đã bổ sung AC-8. Thử lại với Mơ và Tre có sẵn cho thấy tiêu chí này còn bắt được lỗi ghi đè làm mất con của Bến. Vì vậy giữ phép thay theo đủ hai đầu của cạnh cũ, xác nhận kèm tên và dấu hiệu, đối chiếu cả hai nhánh khi mở lại.

QC chỉ ra rằng phép kiểm ban đầu ở AC-4 vẫn đạt nếu chỉ dò hai bước. Tôi đã tái hiện lỗi trên mô hình. AC-9 bổ sung đường xa hơn qua Na, rồi cắt một cạnh để yêu cầu cùng phép thay phải thành công. Hai kết quả đối lập loại cả cách từ chối mọi lần thay khi Lá có con.

### SA.design

Dự án mới, chưa có mã ứng dụng, kho quyết định rỗng. Đề xuất phục vụ trang tĩnh trong app/ qua HTTP trên máy thử với địa chỉ và cổng cố định. Không cần dịch vụ dữ liệu. Trang gọi hàm xử lý lệnh, nhận bản dự kiến hoặc lỗi, lưu bản hợp lệ rồi dựng lại sơ đồ từ bản đã lưu. Hai danh sách họ hàng lưu riêng dễ lệch nhau sau khi ghi dở.

- Một bản có phiên bản định dạng, danh sách người (mã bất biến, tên, dấu hiệu tùy chọn) và các cặp mã (phụ huynh, con). So cặp tên và dấu hiệu theo từng trường sau chuẩn hóa Unicode NFC, bỏ khoảng trắng hai đầu và chuyển chữ thường tiếng Việt. Chặn tên rỗng và cặp trùng với mã khác. Hiển thị hai trường tách bạch dưới dạng văn bản, ghi rõ dấu hiệu còn thiếu. Giữ dấu tiếng Việt. Mã làm giá trị chọn, không dùng vị trí dòng, tên hay chuỗi ghép làm khóa.
- Lệnh thay mang đủ mã con, mã cũ và mã mới. Buộc cạnh cũ tồn tại và người thay khác người cũ. Trên bản sao bỏ riêng cặp cũ, kiểm tra đầu mút, tự nối, lặp, giới hạn hai người và đường đi từ con tới phụ huynh mới qua mọi thế hệ trước khi thêm cạnh mới. Gỡ riêng cũng cần đủ hai mã. Từ chối lệnh cũ nếu đã áp dụng. Không sửa tên hay ghi trạng thái gỡ tạm.
- Dùng chung phép phát hiện vòng khi nối và thay. Từ tất cả các cạnh còn lại, lập danh sách con cho từng mã. Đưa mã người con vào hàng đợi, đánh dấu từng mã đã duyệt và lần theo mọi nhánh đến khi gặp mã phụ huynh dự kiến (từ chối) hoặc hết hàng đợi. Chỉ bỏ qua mã đã duyệt khi hai nhánh hội tụ. Ba đời là giới hạn trình bày. Luôn kiểm toàn bộ đường đi có thể tới được trước khi ghi.
- Khi chọn thay, giữ dòng đã ghi. Trong phần dự kiến ghi rõ tên và dấu hiệu của người con, người bị thay và người thay thế, cho hủy. Xóa dự kiến khi đổi hồ sơ hoặc sửa dữ liệu. Sau xác nhận ghi trọn sổ vào một khóa localStorage bằng một lần setItem. Chỉ khi thành công mới đổi bản trong bộ nhớ và vẽ lại. Nếu ghi lỗi, giữ bản cũ, báo chưa lưu. Nếu đọc lỗi, sai cấu trúc, phiên bản lạ hoặc sai ràng buộc, khóa ghi và yêu cầu mở lại. Chỉ khi đọc được và khóa vắng mới khởi đầu trống.
- Từ người được chọn, nhóm ông bà theo từng phụ huynh, chỉ rõ chiều từng liên kết và hiển thị các con. Cho chọn người ở mỗi đầu để đi tiếp. Cùng một người xuất hiện trên hai đường phải dẫn về cùng hồ sơ. Phân biệt “chưa ghi” với “không có”.

### SA.checks

Thực hiện theo thứ tự phụ thuộc. Dữ liệu dưới đây là dữ liệu thử. Ngoài mô hình phản ví dụ, chưa có mã hoặc kết quả giao diện.

1. AC-1 kiểm hàm nhận diện và biểu mẫu từ trống. Từ chối tên trắng, cặp trùng sau đổi kiểu chữ và thêm khoảng trắng. Tìm và sửa riêng từng An không năm sinh.
2. AC-5 kiểm hàm xử lý cạnh, lý do từ chối từng thao tác và tập cạnh không đổi. Gỡ Sơn rồi mở lại, đối chiếu cả Lá lẫn Sơn trước và sau nối lại.
3. AC-3 kiểm thay theo đúng hai đầu trên bản sao, so toàn bộ cạnh và mã người trước và sau, lặp khi đảo thứ tự nhập hai An. AC-8 kiểm khi cả hai An có con khác từ trước. Đảo thứ tự tạo cạnh của Mơ và Lá, so đủ tám hồ sơ và sáu cạnh ngay sau thay rồi sau mở lại. Kiểm thêm lệnh lặp không ghi lần nữa và thay ngược phục hồi đúng các cạnh. AC-4 kiểm đường Lá → Cúc → Bến, từ chối và giữ nguyên năm cạnh, cho thay bằng Mai.
   AC-9 đối chiếu đủ sáu cặp cũ khi có đường Lá → Na → Cúc → Bến, kiểm cả thuận và ngược. Đối chiếu năm cặp sau khi gỡ riêng Na → Cúc rồi thay. Kiểm mã nguồn không dừng duyệt ở số đời hiển thị. Thử thêm chuỗi dài, hai nhánh cùng tới một người và lệnh nối mới gây vòng khi còn chỗ cho phụ huynh.
4. AC-7 làm kho lưu phát sinh lỗi khi ghi và khi đọc riêng biệt. Kiểm bản trong bộ nhớ, cảnh báo, dữ liệu còn nguyên sau mở lại và lần ghi hợp lệ sau phục hồi.
5. AC-2 kiểm từ màn hình trống đến sơ đồ ba đời, chọn từng An, hủy và tải lại khi còn dự kiến. Lặp AC-3, AC-4, AC-8 và AC-9 trên giao diện ngay lúc xác nhận và sau mở lại. Thử đổi lựa chọn khi còn bản dự kiến để phát hiện dòng xác nhận sai đối tượng. AC-6 kiểm sửa trùng thất bại, đổi tên thành Bình rồi tra cả Cúc, Lá, Mơ và An còn lại.

### SA.limits

Một người thử trên một thẻ, sổ nhỏ, cùng nguồn trang và hồ sơ trình duyệt. Hai thẻ cùng đọc rồi ghi có thể làm mất bản sửa. Không có xác thực, sao lưu, lịch sử hay bằng chứng quan hệ. Giữ phiếu giả riêng để dựng lại nếu mất bản trên máy. Thử nghiệm chỉ kiểm thao tác, không xác nhận giá trị hoặc quyền dùng dữ liệu thật.

### SA.start

AC-1 và AC-2 cần người thử có phiếu hư cấu ghi rõ xóm của hai An và chiều của từng quan hệ. Người ghi tự tạo phiếu rồi khai từ trang trống. Thiếu tên thì chờ, thiếu căn cứ cho cạnh thì lập hồ sơ rời. Hai dấu hiệu khác nhau về chữ chưa chứng minh có hai người. Nếu cả hai từng ở xóm Đồi, dừng chọn và đối chiếu lại phiếu trước khi nối. Không để người đọc đoán theo thứ tự.

### SA.cycle

AC-2 và AC-3 bắt đầu với Lá có Đồi và Sơn. Hủy hay ngắt trước khi xác nhận vẫn thấy Mai qua Đồi. Sau khi xác nhận thành công, mở lại cùng địa chỉ, tra Lá thấy Bến nối tới Cúc và thấy Sơn. Chọn ngược từ Đồi không còn Lá. AC-4 thêm Lá → Cúc trước phép thay thì Bến là hậu duệ của Lá, phải giữ nguyên cả Đồi và Sơn. Chọn Mai thay Đồi hợp lệ. Ở AC-9, nếu phiếu cho biết Lá → Na → Cúc, vẫn phải ngăn thay bằng Bến. Kiểm ngay và sau mở lại từ từng hồ sơ, cả con và phụ huynh. Chỉ khi phiếu thử rút Na → Cúc mới thực hiện lại phép thay, sau đó Lá vẫn có con Na và chỉ đổi Đồi thành Bến. AC-7 nếu mất thông báo sau thao tác, đọc lại hai đầu trước khi làm tiếp. Trong AC-8 người ghi đối chiếu từng phiếu, người đọc thử tra độc lập cả Mơ qua Đồi tới Mai lẫn Tre qua Bến tới Cúc. Người ngoài phiếu vẫn giữ nguyên nhánh cũ.

### SA.counterexample

AC-3, AC-4 và AC-6. Tôi thử hai hàm trên tập cạnh giả, một hàm chỉ thay cặp (Đồi, Lá), một hàm thay mọi cặp có phụ huynh Đồi. Cả hai cùng cho bốn cạnh Bến → Lá, Sơn → Lá, Mai → Đồi, Cúc → Bến ở DOI. Cả hai giữ nguyên năm cạnh khi gặp vòng ở THEM và đều thay được bằng Mai. Đảo thứ tự tạo An không làm lộ lỗi. AC-6 chỉ thêm Mơ sau khi thay.

AC-8 đặt Mơ ở Đồi và Tre ở Bến trước khi thay. Với 720 thứ tự của sáu cạnh trong mô hình độc lập, thay đúng cặp giữ đủ sáu cạnh mong muốn trong cả 720 lần. Chuyển cả nhóm làm Mơ sang Bến, ghi đè nhóm nhận làm Tre mất Bến, mỗi lỗi sai cả 720 lần. Chọn con đầu tiên của Đồi thay cho người chỉ định sai 360 lần. Đây là kiểm tra mô hình, chưa chạy ứng dụng. Trên giao diện phải tra từ hai An và từng người con ngay sau ghi và sau mở lại. Đồi chỉ có Mơ, Bến có đúng Tre và Lá, Sơn chỉ có Lá. Đảo thứ tự nhập liên kết Mơ và Lá phơi bày lỗi chọn theo vị trí.

AC-9 theo phản biện của QC. Hàm chỉ dò con và cháu chấp nhận Bến → Lá, kết quả vẫn có sáu cặp nhưng mất Đồi → Lá và tạo vòng. Sau từ chối phải còn nguyên bốn cặp của AC-2 cùng Lá → Na và Na → Cúc, hoàn toàn vắng Bến → Lá. Trong mô hình, khi gỡ Na → Cúc rồi thay, còn Mai → Đồi, Cúc → Bến, Sơn → Lá, Lá → Na và Bến → Lá. Tôi so phép tìm đường với kiểm tra thứ tự tô pô trên 65 độ dài khác nhau giữa Lá và Cúc, mỗi độ dài thử thay bằng Bến, thay bằng Mai và thay bằng Bến sau khi cắt đường. Cả 195 trường hợp khớp. Hai nhánh cùng tới Mận chỉ ngăn thay bằng Bến khi Mận dẫn tiếp tới Cúc. Chưa có kết quả trình duyệt.

### SA.discovery

Đề bài chỉ nêu website gia phả. Bản khám phá cho thấy một lần tìm đúng không chứng minh cần công cụ cập nhật. Thử yêu cầu người đọc tra đường họ hàng từ phiếu đã sửa rồi tự tìm bằng chứng họ tin cậy. Nếu họ phải trở về bản nguồn mỗi lần, sơ đồ chỉ có thể làm chỉ mục. Nếu cần bảo tồn sau bàn giao thì bản lưu trong trình duyệt không đáp ứng, phải ưu tiên thử đọc lại bản nguồn trên máy khác.

### SA.evolution

Mã người có thể dùng lại khi chuyển kho, nhưng cặp phụ huynh và con mất loại quan hệ, nguồn dẫn và đính chính cũ. Trước yêu cầu đầu tiên về tranh chấp, nuôi dưỡng hoặc chuyển người quản sổ, dự trù rà từng người, từng cạnh với phiếu, gắn nguồn và trạng thái cho từng lời kể rồi kiểm lại các đường đi. Không suy ngược phần đã mất nếu thiếu nguồn. Trước khi có nhiều người ghi cần kho chung kiểm phiên bản, quyền sửa, khôi phục và thử chuyển giao trên bản sao.

### SA.challenge

[claim] Một gia đình cần tự tra lại nhánh đã sửa đủ thường xuyên để bù công chép và kiểm tra hai chiều.
[counter] Tra Người đọc chỉ tra một lần để in sơ đồ. Sau đính chính họ cần bản ghi đã được người cung cấp xác nhận, dù web đã nối đúng ông bà.
[impact] Người giữ phả phải chép và sửa hai nơi, người nhận vẫn không có nguồn tin cậy khi đổi máy.
[test] AC-3 Cho một người chuẩn bị hai bộ phiếu giả tương đương. Đảo thứ tự tra qua sơ đồ giấy và sổ gốc, dùng phiếu khác ở lượt sau. Người chấm riêng so đường từng đời sau đính chính. Đo cả công chép, sửa, rà và số lần cần tra lại, dùng cùng phép đo khi thử web.
[decision] Giữ cách rẻ hơn nếu cùng đúng và công tiết kiệm sau duy trì không bù công chuẩn bị trong số kỳ cần dùng. Dừng nếu nhầm một nhánh. Cần nguồn để bàn giao thì thử chỉ mục trước.
Từ bốn cặp ở DOI, tôi thay riêng đầu Đồi trong cặp có con Lá và tính lại từng đường theo cả hai chiều. Kết quả dưới đây là trạng thái của mô hình sáu người. Với THEM, đường từ Lá đến Bến qua Cúc buộc từ chối cả lệnh. Phiên bản tám người được kiểm riêng ở AC-8.
[alignment] DoiNhanh AC-3 MATCH DOI {"soNguoi":6,"DoiConMai":true,"BenConCuc":true,"phuHuynhAn":"Bến","quaAn":"Cúc","DoiCoLa":false,"BenCoLa":true,"SonCoLa":true}
[audit] a67845b2f6bf1fc7 | Chỉ dò hai bước vẫn chặn THEM nhưng bỏ lọt vòng qua Na. Đường từ Lá cũng có thể đúng khi Mơ hoặc Tre đổi nhánh. | DOI cho Lá qua Bến tới Cúc, THEM và AC-9 phải giữ Đồi. Mô hình cho phép thay lại sau khi cắt Na → Cúc. AC-8 phân biệt cả nhánh của Mơ và Tre. | Tách giới hạn vẽ sơ đồ khỏi việc duyệt đồ thị, so từng cặp theo cả hai chiều. Chỉ cập nhật phần đã ghi sau khi lưu. Chưa thử giao diện hoặc lưu trên trình duyệt.

### SA.comparison

[shared] Cả hai đặt việc ghi và tra quan hệ nhiều đời cạnh khả năng chỉ xem, để mở mục đích và quyền truy cập.
[ba] BA đề xuất người thứ hai tra ông bà qua hai người trùng tên, rồi kiểm lại sau tải lại. Bản đầu của tôi chưa có phép thử nhận diện này.
[sa] Tôi tách mã người khỏi cạnh có chiều, lưu một hồ sơ trên nhiều đường và tránh suy ra hôn nhân từ con chung.
[gap] Cả hai bản đầu chưa kiểm người con khác bị tác động khi sửa, cũng chưa biết người đọc có nhận ra dấu hiệu sau khi người ghi sửa chúng không.
[change] Tôi bỏ phương án chỉ xem danh sách từng bước. Đường qua từng phụ huynh phải hiện cùng lúc để phát hiện sơ đồ đúng tên nhưng sai nhánh. Chọn thay một cặp trong một lần lưu vì gỡ và thêm riêng sẽ mất nhánh nếu bước sau bị chặn.
[origin] Từ một người, người xem có thể nhận diện đúng người đó, tìm cha mẹ và con, rồi chọn người thân để xem tiếp. Danh sách theo quan hệ đủ để kiểm tra luồng này.
