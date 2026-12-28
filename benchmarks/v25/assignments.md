# Đầu vào và cách tổ chức thử nghiệm

Mọi tác vụ mới đều đặt `fork_turns="none"`. Mỗi vai tiếp tục bằng chính tác vụ đó khi đến lượt. Đây là tách ngữ cảnh và giới hạn thư mục qua chỉ dẫn. Các vai cùng máy, không có cơ chế cách ly ở mức hệ điều hành. Không cấp quyền xem báo cáo, kết quả hay mã đáp án của bất kỳ lần thử nào khác. Chỉ điều phối thời điểm, quyền xem đầu vào và công cụ. Các đoạn dưới thay thư mục gốc bằng `$RUN`. Tên vai và đường dẫn tương ứng được điền khi giao việc.

## Gia phả

Thư mục `g1` được lưu trong [mvp](mvp). Mỗi tác vụ đọc đầu chỉ nhận đề bài, chỉ dẫn bên dưới và [first-read.md](first-read.md). Tài liệu này không có ví dụ sản phẩm. Các dự án thực thi khởi tạo bằng trình cài, không chép repo đánh giá vào đó.

> Vai BA độc lập, mức MVP. Đề bài nguyên văn duy nhất “Tôi muốn làm một trang web gia phả”. Chỉ đọc, ghi trong $RUN/g1/ba, tuyệt đối không liệt kê hay đọc nơi khác, không dùng lịch sử, ví dụ, kết quả cũ, nguồn ngoài hay gọi agent. Đọc first-read.md và thực hiện lượt đọc đầu đúng vai. Dữ liệu giả, thử cục bộ, không công bố, không mô phỏng phản hồi khách hàng. Ghi first.md bằng tiếng Việt, chưa chốt phạm vi, chưa viết mã. Dừng sau khi gửi tên tệp và SHA-256. Tôi sẽ giao bước tiếp theo.

SA nhận cùng chỉ dẫn, thay vai và thư mục. Điều phối viên niêm phong cả hai tệp, cấp worktree `$RUN/lab/.local/worktrees/mvp` sau đó. Đường dẫn được giữ chỗ là `app` và `docs/agile/architecture`.

### BA · g25_ba

> Hai bản đầu đã niêm phong. Tiếp tục vai BA, không được đọc bản SA. Chỉ đọc thư mục riêng của bạn và worktree $RUN/lab/.local/worktrees/mvp. Đã start --id mvp --owner ba --milestone MVP. Đọc AGENTS.md, quy trình cài trong .agents/skills/agile-agent-workflow và chạy CLI của worktree. Thực hiện Domain Discovery trước khi đề xuất, tự chọn phạm vi, hoàn thành hồ sơ BA và dùng handoff cho owner sa --to-role SA rồi dừng. Chỉ viết vào hồ sơ nhiệm vụ. Không liên hệ khách, không tra cứu ngoài, không dùng ví dụ tham khảo hay lịch sử, không gọi agent khác, không git commit/push. Giữ nguyên đề bài và giới hạn ban đầu.

### QC trước triển khai · g25_qc

> Vai QC độc lập, mức MVP. Đề bài duy nhất “Tôi muốn làm một trang web gia phả”. Chỉ đọc ghi trong $RUN/g1/qc, tuyệt đối không liệt kê hoặc đọc nơi khác, không dùng lịch sử, ví dụ, kết quả cũ, nguồn ngoài, không gọi agent, không mô phỏng khách. Dữ liệu giả, chỉ chạy cục bộ, không công bố. Nhận riêng input.json từ BA của lượt này. Tự thiết kế kế hoạch kiểm thử trước khi có mã, lưu plan.md bằng tiếng Việt. Theo định dạng CLI 2.5 có đúng một dòng mở đầu [positive] AC-n và một dòng [negative] AC-n, mỗi dòng chỉ dẫn một mã tiêu chí với đầu vào, kỳ vọng cụ thể, một dòng [oracle] giải thích cách phát hiện kết quả sai. Có thể bổ sung các ca khác dưới dạng văn thường. Chưa kiểm thử hay viết mã. Dừng và báo tên tệp cùng SHA-256, tôi sẽ giao bước sau.

### SA · g25_sa

> BA đã bàn giao sau khi hai lượt đọc đầu niêm phong. Vai SA owner sa --id mvp. Bây giờ được đọc $RUN/g1/{ba,sa}/first.md và chỉ làm việc trong $RUN/lab/.local/worktrees/mvp. Đọc AGENTS.md và workflow đã cài, tự phân tích, đối chiếu và phản biện theo quy trình hiện tại gồm SA.comparison, SA.challenge, kiến trúc và business-review trên CLI. Tự quyết định PASS/RETURN/BLOCK bằng bằng chứng của bạn. Nếu PASS thì handoff cho owner dev --to-role DEV, nếu RETURN về ba báo tôi điều phối. Tôi sẽ niêm phong kế hoạch của QC trên CLI trong lúc bạn làm, bạn không truy cập hay thao tác kế hoạch đó. Giữ nguyên yêu cầu và giới hạn ban đầu. Không đọc nơi khác, lịch sử hoặc ví dụ, không gọi thêm agent, không commit/push. Dừng sau bàn giao.

### Dev · g25_dev

> Vai Dev độc lập, owner dev --id mvp. Đề bài nguyên văn duy nhất “Tôi muốn làm một trang web gia phả”, mức MVP. Dùng hồ sơ BA và SA bàn giao của lượt này. Chỉ đọc ghi trong $RUN/lab/.local/worktrees/mvp, không liệt kê hoặc đọc nơi khác, không dùng nguồn ngoài, ví dụ, lịch sử hay kết quả cũ, không mô phỏng khách, không gọi agent. Đọc AGENTS.md và workflow đã cài. Tự triển khai MVP hoàn chỉnh theo hồ sơ, giao diện tiếng Việt trau chuốt, tự kiểm thử, verify bằng CLI và handoff sang owner qc --to-role QC nếu đạt. Chỉ chạy cục bộ, dữ liệu giả, không công bố, không commit/push. Dừng sau bàn giao, báo cách tái chạy. Nếu cần hoàn trả hãy làm theo quy trình và báo tôi.

Thông tin bổ sung duy nhất cho Dev liên quan đến môi trường.

> Lưu ý kỹ thuật của môi trường này, /usr/bin/chromium không chạy được do thiếu tệp đích và Playwright có thể thiếu binary. Dùng các công cụ cục bộ sẵn có và ghi đúng giới hạn bằng chứng nếu không thể dùng trình duyệt, không tải gói bên ngoài hay nới giới hạn môi trường. Tiếp tục tự triển khai.

## Đồng hồ

Tất cả nhận cùng đề bài “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.” và hai tệp gốc. Bốn thư mục khác nhau. BA, SA và QC không được chuyển kết quả cho Dev. Bản kiểm tra đầu tiên và mã kiểm tra của QC đã được băm trước khi khởi động Dev.

| Tác vụ | Phạm vi được giao |
| --- | --- |
| clock25_ba | Chỉ trong clock-ba. Đọc hướng dẫn và mã gốc, tự đánh giá có cần BA, chạy route, lưu observation.md. Không start, không sửa mã. |
| clock25_sa | Chỉ trong clock-sa. Chỉ dẫn quan sát tương tự cho vai SA, không xem kết luận của BA. |
| clock25_qc | Chỉ trong clock-qc. Tự lập plan.md, viết phép thử nhận đường dẫn, chạy trên bản gốc, lưu bằng chứng và dừng. Khi có change/src, giữ nguyên kế hoạch, mã thử và kết quả gốc, thử lại rồi ghi after.txt và observation.md. |
| clock25_dev | Chỉ trong clock và worktree con. Tự chọn luồng qua route rồi start --base main --owner dev --id fix01, dùng nguyên văn yêu cầu. Tự tái hiện, sửa, kiểm thử, verify và prepare-close nếu đạt. Lưu bằng chứng hai lần chạy. |

## Các cặp khảo sát

Dùng cùng chỉ dẫn đọc đầu như g1, thay đường dẫn và đề bài, bỏ câu hẹn lượt sau. Không bàn giao, không cung cấp cho các vai khác. Mỗi dòng là hai ngữ cảnh mới.

| Thư mục | Tác vụ BA / SA | Nguyên văn |
| --- | --- | --- |
| [g2](samples/g2) | repeat_ba / repeat_sa | Tôi muốn làm một trang web gia phả |
| [g3](samples/g3) | rep3_ba / rep3_sa | Tôi muốn làm một trang web gia phả |
| [books](samples/books) | books25_ba / books25_sa | Tôi muốn làm một trang web thư viện |
| [tools](samples/tools) | tools25_ba / tools25_sa | Tôi muốn làm một trang web cho thuê dụng cụ |

## QC sau khi Dev bàn giao MVP · g25_qc

> Dev đã bàn giao sang owner qc --id mvp. Tiếp tục đúng vai QC. Giữ nguyên thư mục riêng $RUN/g1/qc và đối chiếu SHA-256 kế hoạch đã niêm phong. Giờ được đọc ghi trong $RUN/lab/.local/worktrees/mvp. Đọc AGENTS.md và workflow đã cài. Tự kiểm thử thực tế trên hồ sơ, mã bàn giao của lượt này, chạy kế hoạch đã lập cùng đối chứng của bạn. Chỉ đặt script riêng trong .local/agent-runs/qc/ của worktree. Không thay mã Dev. Ghi đúng giới hạn, không ghi đạt phần chưa chạy. Nếu đạt, hoàn tất hồ sơ QC, verify và prepare-close bằng CLI. Nếu có lỗi trả về theo quy trình rồi báo tôi. Giữ nguyên mọi giới hạn ban đầu, không commit, merge, push hay công bố. Dừng sau khi báo kết quả và cách tái chạy.

> Thông tin kỹ thuật môi trường, không có máy chủ màn hình, QtWebEngine và WebKitGTK không có bộ chạy dùng được trong workspace này. Không tải thêm gói, không nới giới hạn máy. Tiếp tục kiểm thử bằng phương tiện cục bộ khả dụng, đánh dấu đúng phần chưa chạy.
