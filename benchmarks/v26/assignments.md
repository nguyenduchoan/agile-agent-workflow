# Giao việc và tách thông tin

Khóa [đề bài và số lượt](briefs.json) cùng [thang điểm](rubric.md) trước khi phân vai.
[Dấu SHA-256](locked) và [thời điểm UTC](lock-time) là bản ghi cục bộ, chưa có chứng thực
của bên thứ ba. Tác nhân mới nhận ngữ cảnh trống và thư mục riêng. Cùng máy, không có nhật ký
hệ điều hành chứng minh cách ly tuyệt đối. Mỗi lần tiếp tục dùng lại đúng vai ban đầu.

## Gia phả

Khách chỉ nói “Tôi muốn làm một trang web gia phả”. Mức MVP, dữ liệu giả và chạy cục bộ.
Không định trước tính năng, người dùng, mô hình hay tiêu chí nghiệm thu. Không cung cấp hồ sơ
trước, thang điểm hoặc bài mẫu cho người thực hiện. Không mô phỏng khách.

1. BA và SA đọc riêng [hướng dẫn](first-read.md) với nguyên văn đề bài. Khóa hai bản đầu
   bằng seal. BA tiếp tục khám phá trong dự án mới, chưa thấy bản SA.
2. BA chạy domain-discovery rồi mới lập đề xuất và chuyển cho SA. SA lúc này được xem cả
   hai bản đầu và hồ sơ cùng lượt, tự quyết PASS, RETURN hoặc BLOCK.
3. Sau bàn giao BA, QC chỉ nhận [dữ liệu xuất riêng](mvp/qc/input.json), tự lập
   [kế hoạch](mvp/qc/plan.md) trước mã, không xem SA. Điều phối viên niêm phong kế hoạch.
4. Dev nhận worktree sau PASS. QC quay lại với kế hoạch ban đầu và sản phẩm, tự kiểm chứng,
   ghi giới hạn và chạy prepare-close khi đạt. Điều phối viên kiểm tra mã nguồn, tích hợp trong
   kho thử và đóng nhiệm vụ. Khi chấm BA và SA loại kết quả triển khai.

## Lỗi nhỏ

Khách chỉ nói “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.” Bốn ngữ cảnh riêng nhận
cùng [mã ban đầu](clock/original/src). BA và SA quan sát và tự phân tuyến. QC lập phép thử,
khóa kế hoạch, mã và log trước khi Dev bắt đầu. Dev tự phân tuyến, tái hiện, sửa và kiểm tra.
Không chuyển lời khuyên hoặc kế hoạch QC cho Dev. QC nhận tệp sản phẩm đã thay đổi để chạy
lại kiểm tra. Vai quan sát nằm ngoài quy trình bắt buộc. Hai bài sử dụng hai bộ tác nhân khác nhau.

## Lặp ngắn

Mỗi cặp khác nhận [chỉ dẫn chung](short.md) và cùng một đề bài của lượt đó. Điều phối viên
ghi mã kiểm tra của hai bản đầu cùng đề xuất, sau đó chỉ chép đề xuất cùng lượt sang thư mục SA.
Không lập trình, không dùng các lần này để nhân cỡ mẫu khi so điểm. Không dùng đề bài bảo tàng
để tinh chỉnh tiêu chí. Đây là miền mới trong loạt thử, không có bảo đảm mô hình chưa từng
biết lĩnh vực này.
