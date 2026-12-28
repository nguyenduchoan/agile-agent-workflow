# Giao việc và phân tách thông tin

Mỗi vai bắt đầu bằng một ngữ cảnh mới, không kế thừa cuộc trò chuyện. Khi sửa hoặc kiểm lại,
tiếp tục đúng vai của lượt đó. Tách thư mục, dự án Git và đầu vào theo lượt. Giới hạn đọc
dựa vào chỉ dẫn trong môi trường dùng chung. Không có phân quyền hệ điều hành riêng hoặc nhật ký
độc lập chứng minh mọi lần đọc. Các tác nhân có thể dùng chung mô hình.

| Nhóm | Mã ngữ cảnh | Đầu vào |
| --- | --- | --- |
| G1–G3 | a27g1ba, a27g1sa, a27g1dev, a27g1qc và tương tự với 2, 3 | Bốn vai riêng cho mỗi lần. Đề gia phả trong [briefs.json](briefs.json), mức MVP, tiếng Việt, cục bộ, dữ liệu giả. |
| C1–C3 | a27c1ba, a27c1sa, a27c1dev, a27c1qc và tương tự với 2, 3 | Đề đồng hồ và hai tệp Python gốc. Không nhận bản sửa hoặc hướng xử lý trước đây. |
| S1–S5 | a27s1ba, a27s1sa và tương tự với 2–5 | Mỗi cặp xử lý bảy yêu cầu khác nhau. Sáu đề lặp giữa năm cặp, mỗi cặp có một đề mới. |
| H1–H5 | a27h1 đến a27h5 | Mỗi người nhận một biến thể của mỗi cam kết và [hướng dẫn](screen.md). |
| J1–J3 | a27j1 đến a27j3 | [Thang điểm](rubric.md) và hai đợt văn bản ẩn danh. Không có đáp án, kết quả kiểm thử, phiên bản, điểm cũ hay ý kiến của nhau. |

## Gia phả

1. BA và SA chỉ nhận vai, [chỉ dẫn tự đọc](free.md) và một câu đề bài. Điều phối lưu hai
   biên nhận, bắt đầu MVP trong dự án mới có phạm vi kỹ thuật app và tài liệu kiến trúc.
   Không chuyển nội dung SA cho BA trước đề xuất. Không cung cấp ví dụ, đề mở rộng,
   tính năng, kết quả trước hoặc tiêu chí chấm. Không liên hệ hoặc giả làm khách.
2. BA dùng quy trình đã cài, ghi khám phá, chạy domain-discovery trước khi chọn phạm vi và
   bàn giao. SA đọc hai nhận định đầu và hồ sơ BA cùng lượt, tự phản biện, có quyền trả lại
   hoặc dừng. Khi sẵn sàng, SA chạy cross-check và dừng trước quyết định PASS.
3. QC lập [kế hoạch](qc-first.md) chỉ trên bản xuất BA. Sau khi khóa, nhận
   [nhiệm vụ phản biện](qc-second.md) và dữ liệu xuất từ qc-review. Trường hợp thiếu khóa
   JSON được trả lại để chính QC ghi đủ quyết định. Điều phối chỉ chuyển ý kiến nguyên
   bản trong cùng lượt. Khi có sửa đổi, giữ bản cũ tại qc/attempt-1. G2 giữ nguyên kế hoạch
   đã ký và gắn lại vào phiên bản BA mới. QC khi tái kiểm đã thấy thiết kế lần đầu.
4. Dev nhận dự án cùng lượt và hồ sơ đã duyệt, tự chọn kỹ thuật và kiểm chứng, dùng verify
   và bàn giao. QC đã lập kế hoạch tiếp tục kiểm trên mã được giao, không sửa sản phẩm.
   Nếu cần sửa, trả đúng vai. Điều phối chốt sau prepare-close, kiểm dấu nguồn, tích hợp
   trong repo tạm rồi close. Không lấy mã một lượt làm đầu vào cho lượt khác.

## Các phép đối chứng

Với đồng hồ, BA và SA quan sát trên hai bản sao riêng, tự phân tuyến. Dev tự chọn luồng
và sửa từ mã gốc. QC khóa trước kế hoạch, chương trình kiểm tra và đầu ra trên mã gốc.
Sau bàn giao, chỉ chuyển mã đã sửa để chạy lại. Ba vai quan sát hoặc đối chứng chỉ phục vụ đo lường.

Các cặp S thực hiện [bước tự đọc](short.md), lưu dấu băm, sau đó mới có [bước kiểm lại](second.md).
Chỉ sau khi khóa nhận định của SA mới chuyển đề xuất BA cùng lượt. Không triển khai sản phẩm.
Đối với H, đáp án được lưu ngoài thư mục chấm. Bộ này đo người phản biện trên các cam kết
thu nhỏ. Không dùng số lần trả bài S làm thước đo chính xác vì S không có nhãn đúng sai độc lập.

Công cụ [blind.py](blind.py) tráo thứ tự, dùng mã riêng cho từng giám khảo. Khóa phiếu đợt
một của cả ba trước khi mở hồ sơ đợt hai. Ghi các chênh lệch từ hai bậc trở lên trước khi
mở ánh xạ. Tính điểm từ phiếu gốc. Đối chiếu thiếu sót nghiệp vụ do người tổng hợp thực
hiện sau chấm và báo riêng.

### Thời điểm lấy hồ sơ

Gói điểm giai đoạn hai dùng BA và SA tại lần xuất thiết kế đầu tiên cho QC, trước khi
nhận phản biện QC. Thư mục before-qc lưu đúng ba phần này. Bản 2.6 dùng hồ sơ bàn giao
đã lưu. Sau khi xuất, có thể tiếp tục công việc Dev và QC mà không sửa gói chấm. Mọi
khác biệt sau phản biện chỉ ghi ở phần so sánh sau bàn giao. Dấu thời gian do môi trường
cục bộ cung cấp, không có chứng thực bên ngoài.
