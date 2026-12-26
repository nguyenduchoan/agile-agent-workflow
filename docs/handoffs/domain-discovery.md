# Bàn giao triển khai Domain Discovery trước khi BA chốt MVP

## Nhiệm vụ của agent điều phối

Làm trọn ba phần trong một lượt. Sửa workflow dùng chung, chạy thử thực tế với bốn agent độc lập và đưa thay đổi đã kiểm tra lên thẳng nhánh `main` của [nguyenduchoan/agile-agent-workflow](https://github.com/nguyenduchoan/agile-agent-workflow). Báo cáo bằng tiếng Việt. Không dừng ở việc lập kế hoạch.

Mốc tham chiếu là bản 2.2.0 tại [35f73bd](https://github.com/nguyenduchoan/agile-agent-workflow/commit/35f73bd28f56901ec40c15dd3f2933c7cef71d73). Khi bắt đầu, lấy **main mới nhất**, kiểm tra trạng thái và giữ các thay đổi đã có sau mốc này. Đây là tài liệu điều phối, để ngoài gói cài đặt và ngoài dự án chạy thử. Bốn agent không đọc tài liệu này.

## 1. Sửa quy trình dùng chung

Vấn đề cần giải quyết là BA có thể chọn quá sớm một tính năng dễ làm rồi chỉ phân tích sâu tính năng đó. Business Review hiện tại kiểm tra tính dùng được của phương án đã chọn. Domain Discovery phải giúp BA hiểu toàn bộ bài toán trước khi chọn phương án.

Thứ tự mong muốn cho công việc MVP mới là tiếp nhận nguyên văn → BA thực hiện Domain Discovery → BA đề xuất phạm vi MVP và tiêu chí nghiệm thu → SA phản biện và thiết kế → SA quyết định Business Review → Dev → QC. Giữ bốn vai. Business Review vẫn có PASS, RETURN và BLOCK.

### Bằng chứng BA cần tạo trước khi chọn phạm vi

- Phân biệt dữ kiện, điều suy ra, giả định và quyết định cần khách xác nhận. Nếu đề bài mơ hồ, nêu ít nhất hai mục tiêu hợp lý, ai được lợi, vấn đề hiện tại và kết quả có thể quan sát của từng mục tiêu.
- Mô tả cách công việc diễn ra từ lúc chưa có dữ liệu đến khi phát sinh giá trị và lần sử dụng tiếp theo. Ai tạo, kiểm tra, sử dụng, sửa sai và quyết định khi có bất đồng? Điều gì khiến người dùng quay lại hoặc coi công việc đã xong?
- Nêu các khái niệm và quan hệ chính, vòng đời, nguồn dữ liệu, quyền hạn và quy tắc đặc thù. Dùng một ví dụ và một trường hợp gần giống nhưng phải xử lý khác. Chỉ ra hậu quả nếu mô hình hóa sai.
- Trình bày các năng lực của sản phẩm theo nhu cầu. So sánh các phương án MVP theo giá trị, rủi ro cần kiểm chứng, chi phí, khả năng đảo ngược và phụ thuộc. Nêu dữ kiện nào sẽ khiến BA đổi lựa chọn.
- Sau bước khám phá mới chọn một chu trình hữu ích. Nối các quy tắc quan trọng với tiêu chí nghiệm thu, nêu rõ phần thủ công, phần hoãn, rủi ro còn lại và cách kiểm chứng với người dùng. Có thể phác giao diện nhanh nếu cần giải quyết một điểm dễ hiểu sai.

SA phải tự đối chiếu đề bài với bản khám phá. Nêu một giả định có thể làm thay đổi phạm vi hoặc kiến trúc, cách kiểm tra và hậu quả nếu giả định sai. Xem xét điều gì trong thiết kế có thể cản trở nhu cầu đã hoãn. SA có quyền trả BA nếu chọn sai mục tiêu hay bỏ sót quy tắc quan trọng. Không ép SA trả hồ sơ để tạo kịch bản đẹp.

### Gợi ý triển khai và điều kiện đạt

Đọc `CONTRIBUTING.md` và thư mục `plugins/agile-agent-workflow/skills/agile-agent-workflow/`. Kiểm tra `SKILL.md`, `references/discovery.md`, `references/delivery.md`, `references/business-review.md`, `scripts/workflow.py`, `scripts/init.py` và `tests/agile/test_delivery.py`. Tận dụng cơ chế hiện có. Cập nhật hướng dẫn Việt/Anh, ví dụ ngoài lĩnh vực chạy thử, manifest và metadata liên quan nếu thay đổi.

- Biến Domain Discovery thành bước có bằng chứng riêng **trước** lúc chốt phạm vi. Có thể dùng hai pha trong vai BA với một lệnh xác nhận bản khám phá. Lưu được bản trước khi chọn MVP để đối chiếu. Chỉ thêm một đoạn nhắc trong prompt là chưa đủ.
- CLI phải ngăn bàn giao khi thiếu bước, chỉ chép đề mục hoặc dùng lại kết quả cũ sau khi thay đổi nội dung liên quan. Phân biệt phạm vi nghiệp vụ với `--scope` vốn chỉ giới hạn đường dẫn được sửa. Việc khai báo đường dẫn khi khởi tạo không phải quyết định sản phẩm.
- Giữ luồng trả việc, khóa duyệt theo nội dung, kiểm tra của QC và các nhiệm vụ đang chạy từ bản trước. Tránh làm hỏng UAT, PROD, công việc bảo trì và chế độ chỉ phân tích. Chỉ khẳng định CLI kiểm được những gì thật sự có thể kiểm bằng mã.
- Thêm kiểm thử cục bộ cho luồng thành công, bỏ bước, bằng chứng rỗng hoặc sao chép, sửa sau duyệt, trả về đúng vai và tương thích ngược. Kiểm tra lại cài đặt trên repo sạch. Có thể chạy các lệnh sau từ gốc repo.

```sh
python3 tests/verify_package.py
python3 -B -m unittest discover -s tests -p 'test_delivery.py'
git diff --check
```

## 2. Chạy thử độc lập, không can thiệp nghiệp vụ

Hoàn thiện và cố định phiên bản workflow trước khi chạy. Dùng dự án Git trống riêng, cài đúng gói vừa sửa, ghi lại mã commit hoặc mã kiểm tra của gói. Không sao chép mã, mẫu, báo cáo hoặc hồ sơ từ lần chạy trước. Không nhúng quy tắc, từ khóa hay đáp án riêng của bài thử vào workflow.

**Đầu vào nghiệp vụ duy nhất**

> Tôi muốn làm một trang web gia phả

**Mốc** MVP.

Tạo đúng bốn agent mới, tên vai BA, SA, Dev, QC. Dùng ngữ cảnh riêng không kế thừa cuộc trò chuyện, chẳng hạn `fork_turns="none"` nếu công cụ hỗ trợ. Có thể gọi tuần tự theo bàn giao. Mỗi vai chỉ nhận câu trên, mốc, vai và owner, thư mục dự án sạch, cách dùng quy trình đã cài và điều kiện chạy cục bộ. Chỉ dùng dữ liệu giả, không triển khai công khai. Không cho các vai xem báo cáo cũ, lời nhận xét của điều phối hoặc gợi ý tính năng.

- BA tự khám phá, tự chọn phạm vi và ghi các câu hỏi còn mở. Không giả lập câu trả lời của khách. SA tự quyết định Business Review. Dev thực sự triển khai phần được duyệt. QC chạy sản phẩm, thử phản ví dụ của SA và tự tìm thêm tình huống độc lập.
- Điều phối chỉ lo môi trường, khởi chạy đúng vai, lưu bản chụp và chuyển nguyên lý do do agent ghi trong CLI. Không đặt câu hỏi dẫn dắt, bổ sung tiêu chí, chọn kiến trúc, sửa bài, tự duyệt hay ép làm lại. Khi trả việc, gọi lại đúng agent đã nhận vai đó.
- Nếu BLOCK thực sự, giữ nguyên kết quả, nêu lý do và các vai chưa chạy. Nếu thiếu công cụ tạo agent độc lập, báo đúng giới hạn. Không dùng một phiên đóng bốn vai rồi ghi nhận là bốn agent độc lập.

## 3. Push và bàn giao kết quả

Đưa thay đổi workflow lên thẳng `main` bằng Git hoặc kết nối GitHub có quyền ghi. Kiểm tra lại HEAD từ xa ngay trước khi ghi, giữ công việc của người khác, không force-push. Với cập nhật thường dùng `[skip ci]` trong thông điệp commit. Chỉ chạy GitHub Actions đa môi trường cho cập nhật lớn hoặc khi chốt phiên bản theo yêu cầu của chủ repo. Không tự tạo release hay tag cho lần thử này. Đọc lại commit trên GitHub và cung cấp liên kết.

Lưu [ứng dụng thử nghiệm, báo cáo và nhật ký](../../examples/gia-pha/README.md) trực tiếp trên `main`
theo cập nhật của chủ repo sau lượt thử. Giữ các tệp này ngoài gói cài đặt và ngoài ngữ cảnh của
các agent ở những lượt thử độc lập tiếp theo. Báo cáo gồm bốn phần sau.

1. Đường dẫn commit, thay đổi chính, cách sử dụng và kết quả kiểm tra thực tế.
2. Nguyên văn bản Domain Discovery trước khi chọn MVP, bản BA sau khi chọn, các phương án đã loại và lý do. Tách rõ điều đã biết với điều chưa được khách xác nhận.
3. Phản biện của SA, quyết định Business Review, mô hình kỹ thuật, các lượt trả việc và kết quả Dev/QC theo từng tiêu chí.
4. Đề bài và chỉ dẫn đã gửi cho từng agent, nhật ký chuyển vai, mã nguồn bản thử, hướng dẫn chạy và bằng chứng kiểm thử. Nêu cả điểm yếu còn lại. Chỉ đánh giá sau khi các agent đã dừng, không đưa nhận xét trở lại lượt chạy.
