# Phân vai và điều kiện thực nghiệm

Hai [đề gốc](briefs.json) giữ nguyên. Mỗi vai thực thi là một ngữ cảnh riêng tạo mới, không kế thừa hội thoại. Một vai tiếp tục bằng chính ngữ cảnh đó khi đến lượt. Tối đa ba vai phụ đồng thời. Quyền đọc được chỉ định theo thư mục trên cùng máy, không có chứng nhận cách ly của hệ điều hành. Không cung cấp lịch sử, kết quả khác, ví dụ sản phẩm hay gợi ý chức năng. Các lần tiếp tục chỉ dẫn cách vận hành, vị trí tệp và mốc dừng. Không giả lập câu trả lời khách hàng. Thử cục bộ với dữ liệu giả.

## MVP

1. b28ba và b28sa chỉ có vai, đề và [hướng dẫn tự đọc](free.md). Nhận hai tệp đầu và khóa bằng CLI trước khi mở quy trình. BA đọc hướng dẫn theo vai, tự khám phá, chạy domain-discovery, viết đề xuất và bàn giao. SA sau đó được xem bản BA, tự phản biện và kiểm chéo. SA được quyền trả lại hoặc chặn.
2. b28qc nhận [chỉ dẫn đầu](qc-first.md) và [trích xuất BA](mvp/qc/input.json), chưa thấy SA hay mã. Sau khi khóa kế hoạch, nhận [chỉ dẫn tiếp](qc-second.md) và thiết kế. QC tự quyết ý kiến, SA tự quyết duyệt. Điều phối viên chuyển tệp và chạy lệnh nhập xuất theo vai sở hữu. Không viết hộ nội dung.
3. b28dev nhận hồ sơ được duyệt trong worktree, không có kế hoạch QC riêng. Dev tự chọn kỹ thuật, kiểm thử và bàn giao. b28qc nhận mã sau bàn giao, tự viết phép kiểm riêng, kiểm chéo và quyết định có thể chuẩn bị đóng hay cần trả lại. Điều phối viên lưu bằng chứng và đóng bằng Git trong dự án thử riêng. Các commit thử không phải lịch sử main.
4. Ô đối chứng là năm cặp BA và SA mới, b28x1 đến b28x5. Trước khi giao, xáo ngẫu nhiên hai lượt [tự do](free.md) và ba lượt [có hướng dẫn chung](guided.md), cùng mức MVP và tối đa 450 từ. Hai vai mỗi cặp làm riêng. Lượt đầy đủ luôn tự do, không thuộc phân bổ ngẫu nhiên. Các cặp đối chứng dừng ở lần đọc đầu.

## Đồng hồ

b28cqc nhận mã gốc, đề và [chỉ dẫn riêng](clock-qc.md). Chạy kiểm tra, lưu đầu ra lỗi rồi khóa cả kế hoạch lẫn mã kiểm tra trước Dev. b28cdev nhận mã gốc riêng, tự phân tuyến, sửa và đóng theo LIGHT. BA và SA quan sát độc lập trên hai bản mã gốc, không nhận bản sửa. Hai nhận xét này không đi vào vòng duyệt của Dev. QC chạy lại nguyên phép kiểm trên bản sửa. Đây là bốn vai của bài đo, chỉ Dev là bắt buộc trong dự án.

## Chấm mù

b28j1, b28j2 và b28j3 chỉ có thang chấm, đề và các hồ sơ đã ẩn nguồn. Họ chấm lại cả nội dung 2.7 dưới mã ngẫu nhiên, không nhận điểm, đáp án hay nhận xét cũ. Lệnh giao việc từng đợt ở trường task trong commitment.json. Khóa cả ba phiếu trước khi chuyển đợt. Cùng giám khảo qua bốn đợt nên dù đổi mã vẫn có thể nhận ra nội dung. Chấm độc lập với phân tích thử lỗi của điều phối viên. Ba ngữ cảnh khác b28keya, b28keyb và b28check lập hai khóa và một phiếu mù cho tập đối chứng tổng hợp, không tiếp xúc với sản phẩm.
