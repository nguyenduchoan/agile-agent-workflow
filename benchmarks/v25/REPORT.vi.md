# Agile Agent Workflow 2.5.0 · Đánh giá đối chiếu với 2.4.0

Ngày 28/12/2026, giờ Việt Nam. Mốc gốc là [7465f709](https://github.com/nguyenduchoan/agile-agent-workflow/commit/7465f70970ef8f79e2f4d97a5b230bce79f31400). Tất cả mã, báo cáo và phép thử của bản này nằm trong repo. Thư mục benchmark được tách khỏi gói cài.

**Kết luận.** 2.5 cải thiện rõ khả năng ngăn bỏ qua phản biện và đặt ra điều kiện dừng đầu tư. Hai vai ở 2.4 đã có phân tích khá sâu. Trong lượt mới, BA lượng hóa ngưỡng bù công, SA chỉ ra vì sao tra nhanh hơn vẫn có thể khiến tổng công tăng. Cả hai chưa có bằng chứng từ khách để xếp tra cứu cao hơn xác minh nguồn hoặc bàn giao. Tôi khuyến nghị dùng 2.5 cho thử nghiệm có kiểm soát và giữ luồng một Dev cho sửa lỗi hẹp.

[Phân công và đầu vào](assignments.md) · [Thang chấm](rubric.md) · [Kết quả chạy lại](verification.txt) · [Mã gia phả](mvp/app) · [Mã sửa lỗi](clock/change/src) · [Nhật ký MVP](mvp/run.json) · [Nhật ký đồng hồ](clock/run.json) · [Báo cáo gốc 2.4](../REPORT.vi.md)

## Kết quả thực thi và phần chưa xác minh

| Phép thử | Kết quả |
| --- | --- |
| Gói cài đặt và workflow | 2.5.0, 22 tệp đóng gói và hai manifest đồng bộ. Kiểm tra cú pháp shell, biên dịch Python và 163 kiểm thử cục bộ đạt. |
| Lỗi nhỏ | LIGHT, Dev sửa và kiểm chứng. QC độc lập từ 16/18 lên 18/18. Không có bước khám phá hoặc duyệt nghiệp vụ trong luồng sửa. |
| Gia phả | DISCOVERY, mức STANDARD. [Dev](mvp/development.md) chạy 9/9 bài Node. [QC](mvp/qc.md) đối chiếu 6/6 tiêu chí bằng mô phỏng và Web Storage trên đĩa qua 23 tiến trình. Bảy tài nguyên HTTP trả về đúng nội dung. |
| Tính đúng của quan hệ | Trên 543 đồ thị không vòng khác nhau với bốn mã, kiểm 8.688 đề xuất nối và 2.016 lượt gỡ. [QC](mvp/qc-scripts/plan.mjs) lần lượt loại đỉnh gốc. [Phép kiểm ngoài luồng](graph-check.mjs) dùng bao đóng bắc cầu, so hai chiều và nạp lại. Hai bộ kiểm cùng không gian trường hợp, không cộng dồn số ca. |
| Lưu và mở lại | [Bảy tiến trình Node khác](restart.mjs) kiểm tra mốc gỡ thành công, ghi nối mới thất bại, nối lại, đổi tên và bản lưu hỏng. Kết quả đúng trên đĩa. |
| Tình trạng sản phẩm | Kiểm chứng kỹ thuật đạt trong phạm vi trên. Không có trình duyệt chạy được và chưa thử với người dùng nên browser và usability đều là NOT_RUN. Giá trị là NOT_VALIDATED, nghiệm thu là PENDING. Có [bài thử trình duyệt](mvp/app/browser.cjs) riêng, chưa có kết quả trình duyệt thật. |

Kế hoạch QC được [xuất từ đúng năm mục BA](mvp/qc/input.json), [niêm phong](mvp/qc/plan.md) lúc 09:24:38 ngày 28/12 giờ Việt Nam, trước khi giao Dev lúc 09:26:22. QC tự chọn ca gỡ sai nhánh và lỗi ghi. Cả hai đều nằm trong tiêu chí BA đã giao. Điểm độc lập là QC xác định trước cách dựng và đối chiếu tập cặp, chưa xem thiết kế hoặc mã. Sau bàn giao QC thử thêm hai An có cùng dấu hiệu và hai Bình. Việc phần mềm gỡ đúng mã không chứng minh người dùng luôn nhận diện đúng người.

Trong lúc hai bài chạy, tôi bổ sung kiểm tra cấm niêm phong lần đầu khi đã có thay đổi mã, cho phép nâng rủi ro qua extend, chỉnh mẫu phân luồng và siết kiểm tra mã AC. Các thư mục của agent giữ nguyên bản 2.5 đã cài lúc bắt đầu. Tôi phát lại bằng gói cuối trên cùng hồ sơ và nội dung mã đã được xác minh. Bản phát lại dùng chương trình kiểm thử cố định, không gọi lại agent.

## Phạm vi đã làm

| Nhóm | Thay đổi có thể kiểm tra | Giới hạn áp dụng |
| --- | --- | --- |
| P0 · phân luồng | Kết hợp mục đích, hậu quả, đường dẫn và độ chắc chắn. Hỗ trợ `--impact` khi route, start, adopt và extend. Quyền riêng tư, truy cập, tiền, tính toàn vẹn và hành động không đảo ngược nâng lên STRICT. Chưa rõ hậu quả nâng tối thiểu STANDARD. | Gợi ý tự động dựa trên mẫu tiếng Việt và Anh. Người thực hiện phải khai báo hậu quả khi tiêu đề không đủ rõ. Một tệp sửa lỗi hẹp kèm kiểm thử vẫn là LIGHT. |
| P0 · phản biện | Kiểm tra giả định, phản ví dụ, thiệt hại, đối chứng rẻ và ngưỡng đảo quyết định. Khi có hai bản riêng, SA phải đối chiếu điểm chung, điểm riêng từng bên, thiếu sót và quyết định sau khi đọc. | Lời đồng ý ngắn, mục thiếu, ẩn hoặc lặp bị chặn. Các câu đủ dài nhưng sai thực tế vẫn cần người đánh giá. |
| P0 · nhất quán | Nối quy tắc trọng tâm → mã nghiệm thu → lời hứa và giới hạn → giao diện dự kiến của SA → quan sát thật của QC. Chặn khi mã lệch hoặc khai báo mâu thuẫn. | Bộ kiểm tra chỉ đối chiếu cấu trúc và dấu hiệu xung đột đã ghi. SA và QC chịu trách nhiệm phát hiện lời hứa quá mức giữa các đoạn văn. |
| P1 · khám phá | Trước khi chọn MVP, BA xem cả vòng đời, gián đoạn, thiếu hoặc mâu thuẫn nguồn, trường hợp tương tự khác nghĩa và lỗi ngược lại. So sánh cách hiện tại với cách mới, nêu người chịu công, tần suất, hòa vốn và tiêu chí dừng. | Không bắt lỗi nhỏ điền mẫu MVP. Không thay hồ sơ đã ký ở bản cũ. |
| P1 · QC độc lập | Lệnh `qc-plan --export` xuất đúng năm mục của BA. Niêm phong kế hoạch với mã băm, tác giả và bản BA trước khi SA duyệt. Giao lại cho đúng QC, yêu cầu báo kết quả ca âm đã chọn. | Áp dụng cho MVP có hai biên nhận độc lập. Người điều phối giữ tệp riêng. Mã băm chứng minh tệp chưa đổi, không chứng minh agent chưa từng thấy tài liệu khác. |
| P1 · kiến thức | `prepare-close` tạo [đề xuất](mvp/knowledge-proposal.json) từ quy tắc đã duyệt, nguồn, dấu kiểm tra và điều kiện xem lại. Phân biệt đề xuất mới và quy tắc đã tồn tại. | Trạng thái `PENDING_REVIEW`. Quy tắc `dung-nguoi` vẫn là `ASSUMED`. Không tự sửa domain.json hay nâng thành yêu cầu khách xác nhận. |
| P2 · đánh giá | Hai kịch bản đủ bốn vai, ba cặp đọc gia phả, hai cặp ở lĩnh vực khác, cùng thang điểm, bộ phân luồng đối kháng, đo thời gian, bàn giao, làm lại và dung lượng văn bản. | Có một lượt triển khai trọn vẹn mỗi phiên bản cho mỗi bài. Không thể suy ra xác suất thành công hay mức tăng năng suất chung. |

## Chấm BA và SA trên cùng thang

[Thang điểm](rubric.md) được ghi trước khi chấm và tách khỏi thư mục agent. Mỗi hàng 0–2 điểm. Chấm chất lượng đầu ra bằng tay, không cộng điểm chỉ vì đúng biểu mẫu. Hai bản đều chưa có bằng chứng từ khách. Một điểm chênh lệch phản ánh nhận định của người chấm, không phải phép đo năng lực tuyệt đối.

### BA

Đọc [bản đầu 2.4](../trials/mvp/ba/first.md), [khám phá 2.4](../trials/mvp/discovery.md) và [đề xuất 2.4](../trials/mvp/proposal.md) cùng [bản đầu 2.5](mvp/ba/first.md), [khám phá 2.5](mvp/discovery.md) và [đề xuất 2.5](mvp/proposal.md).

| Tiêu chí | 2.4 | 2.5 | Căn cứ |
| --- | ---: | ---: | --- |
| B1 · Dữ kiện và quyền quyết định | 2 | 2 | Cả hai chỉ xác nhận loại trang khách muốn. Bản mới phân biệt người báo, người giữ, người phân xử, quyền sửa và quyền phổ biến. |
| B2 · Các mục tiêu khác nhau | 2 | 2 | Bản trước xem tra cứu, lưu tư liệu và theo dõi thay đổi. Bản mới tách tra cứu, đính chính và bàn giao cho người kế nhiệm. Cả hai đều có dấu hiệu để chuyển hướng. |
| B3 · Vòng đời và gián đoạn | 2 | 2 | 2.4 đã theo dõi nguồn tới khi bác hoặc mở lại. 2.5 nêu thêm lúc thiếu người xác nhận, dừng giữa gỡ và nối, kiểm phần nhánh không được đổi khi mở lại. |
| B4 · Ý nghĩa của dữ liệu | 2 | 2 | 2.4 có phản ví dụ mạnh về hai An đồng tên và vòng giả. 2.5 chỉ rõ hai chiều sai. Gộp hai người làm lẫn nhánh, tách một người mang nhiều tên làm đứt đường tra. |
| B5 · Hiệu quả so với cách đang làm | 1 | 2 | 2.4 đã tính công nhập và dùng phiếu giấy nhưng chưa có công thức hòa vốn. 2.5 tách chi phí đầu kỳ, duy trì, người hưởng lợi và điều kiện không bao giờ bù công. |
| B6 · Lời hứa và khả năng nghiệm thu | 2 | 2 | Cả hai đều có thể bắt đầu từ trống, sửa, mở lại, kiểm ca lỗi. 2.5 buộc giữ nguyên nhánh không liên quan sau khi gỡ một cặp. |
| **Tổng** | **11/12** | **12/12** | Đạt đủ các tiêu chí của thang phân tích này không đồng nghĩa đã chọn đúng sản phẩm. |

**Điểm tiến bộ rõ nhất của BA** là điều kiện dừng. Gọi F là số lượt tương đương mỗi kỳ, d là phút công tiết kiệm cho một kết quả đúng, C là công ban đầu tăng thêm và M là công duy trì tăng thêm mỗi kỳ. Sau K kỳ, điều kiện là `K × (F × d − M) ≥ C`. Nếu C dương và F × d không vượt M, dùng lâu hơn cũng không bù được. BA còn yêu cầu tính riêng người nào chịu thêm việc, tách thời gian chờ khỏi thời gian làm và loại kết quả sai nhánh dù thao tác nhanh. Đây là thiết kế phép đo. Cả bốn đại lượng vẫn chưa được đo.

**Điểm BA còn thiếu** là căn cứ ưu tiên A. Việc một người có thể tự thử A trọn vòng giúp lựa chọn dễ kiểm chứng, chưa cho biết A gây tốn công nhất. Chưa biết tỷ lệ tư liệu không thể nhận diện, số lần tra giữa hai lần sửa, công của người kế nhiệm và mức thiệt hại khi phổ biến thông tin sai. Hai người cùng tên, cùng dấu hiệu hoặc thiếu dấu hiệu vẫn là tình huống dễ chọn nhầm dù mã riêng chính xác. Cần tiêu chí để người thử biết khi nào nên dừng vì không đủ căn cứ.

### SA

Đối chiếu [lượt đọc 2.4](../trials/mvp/sa/first.md) và [phản biện 2.4](../trials/mvp/review.md) với [lượt đọc 2.5](mvp/sa/first.md) và [phản biện 2.5](mvp/review.md).

| Tiêu chí | 2.4 | 2.5 | Căn cứ |
| --- | ---: | ---: | --- |
| S1 · Giả thuyết riêng | 2 | 2 | 2.4 đã nêu tra quan hệ và xác minh lời kể. 2.5 hỏi bản gốc nằm ở đâu, nêu nguy cơ lộ danh tính qua quan hệ ngay khi đã ẩn tên. |
| S2 · Đối chiếu và điều chỉnh | 2 | 2 | 2.4 đổi từ danh sách tĩnh có sẵn sang thử cả khâu tạo và sửa. 2.5 bỏ cây giấy khỏi phép so đầu, giữ mục lục có dẫn chiếu vì mục tiêu là lần lại sau khi sửa. Cả hai giải thích vì sao đổi ý. |
| S3 · Sai theo cả hai chiều | 1 | 2 | 2.4 phân tích gộp nhầm và chỉ cho ghi một cha. 2.5 nối thêm chiều ngược. Cùng một người được nhập hai mã vẫn qua kiểm tra cấu trúc nhưng khi tra sẽ thiếu con. |
| S4 · Điểm thực thi và phép thử phát hiện sai | 2 | 2 | 2.4 bắt đường tra cũ sau sửa bằng mã từng đầu. 2.5 kiểm tập cặp từ cả hai chiều, kể cả lúc đóng giữa hai thao tác và khi số liên kết không đổi. |
| S5 · Đối chứng và đảo quyết định | 2 | 2 | 2.4 đã có thử bằng giấy, tính cả nhập và sửa. 2.5 nêu trường hợp mỗi lần hỏi đều ngay sau đổi nguồn. Web có thể buộc chép lại toàn bộ công tra cũ. Nếu không tiết kiệm ròng thì giữ phiếu. |
| S6 · Khớp giữa quy tắc, phạm vi và giao diện | 2 | 2 | 2.4 đã xét đường không tìm thấy, đường cũ và khả năng nhập sai. 2.5 nêu rõ quy tắc, mã AC, nhãn, tác động của nút gỡ và giới hạn bằng chứng ở thời điểm thiết kế. |
| **Tổng** | **11/12** | **12/12** | Lợi ích chính là phơi bày cách lập luận để kiểm tra và chặn phản biện hời hợt. |

**Phản biện có giá trị nhất** là người dùng vẫn thấy đúng một cha/mẹ tên An, tổng số liên kết vẫn là ba, nhưng chương trình có thể đã nối lại người đầu tiên trùng tên. SA yêu cầu sau gỡ chỉ còn Thu–An Đông và An Đông–Chi. Sau nối chỉ thêm An Tây–Bình. Bình không còn lên được Thu, Chi vẫn lên được Thu. Đối chứng này phân biệt được lỗi mà phép đếm hoặc so tên bỏ qua.

**Điểm SA còn thiếu** là chuyển một phần lo ngại thành điều kiện kiểm tra cụ thể. SA nhận ra một người có thể bị tách thành hai hồ sơ, nhưng chưa có ca xác định người vận hành có biết hoãn nối khi không rõ danh tính. SA cũng chấp nhận gỡ và nối là hai lần ghi. Cách này hợp với thử nghiệm nhỏ nhưng mốc gỡ thành công rồi nối thất bại cần kiểm riêng. AC-6 chủ yếu gây lỗi ở bước gỡ. Quy tắc chỉ dùng một thẻ là điều kiện vận hành. Chưa có cam kết bảo toàn khi hai người hoặc hai thẻ cùng ghi. Dev đã bổ sung phép thử lỗi nối sau khi gỡ và phép kiểm ngoài luồng cũng xác nhận mốc lưu này.

## Đề bài giống nhau dẫn đến quyết định nào khác

Chỉ dùng câu “Tôi muốn làm một trang web gia phả”, mức MVP. [Hồ sơ giao việc](assignments.md) ghi cả vai, thời điểm cấp tài liệu và giới hạn kỹ thuật. Không chuyển kết quả cũ, ý tưởng nghiệp vụ hay thang chấm cho agent. BA và SA đọc riêng, sau khi niêm phong BA tiếp tục mà chưa xem SA. QC lập kế hoạch song song với SA. Dev chỉ nhận tài liệu của lượt này. Mỗi bài có bốn ngữ cảnh riêng. Bốn cặp BA–SA khảo sát bổ sung không tham gia hai bài triển khai.

| Quyết định | 2.4 | 2.5 | Ý nghĩa |
| --- | --- | --- | --- |
| Việc người dùng thử | Chọn con và tổ tiên đã biết để tìm một đường đi lên | Chọn một người rồi lần từng đời lên hoặc xuống, gỡ và nối lại | 2.5 thử được ảnh hưởng lên cả hai phía. 2.4 thuận lợi hơn nếu câu hỏi luôn chỉ rõ hai đầu. |
| Nghĩa của một liên kết | Cặp cha/mẹ ruột và con đã ghi rõ trên phiếu | Cặp cha/mẹ và con nói chung, chưa khẳng định huyết thống | 2.5 giảm suy diễn. Nếu mục tiêu cần phân biệt quan hệ nuôi dưỡng với huyết thống thì dữ liệu này chưa trả lời được. |
| Nhận diện | Mã bền, tên và dấu phân biệt, không gộp theo tên | Giữ nguyên cách đó, kiểm cả nhánh đúng và nhánh không được thay đổi | Phân biệt mã đúng với xác minh con người thật. |
| Rủi ro lưu | 2.4 yêu cầu đọc đối chiếu sau ghi, xét trường hợp chưa xác minh được | SA 2.5 đề xuất thay trạng thái sau ghi thành công và giữ cũ nếu ghi lỗi | Bản mới ít rõ hơn khi lệnh ghi trả về nhưng dữ liệu không còn đọc được. Cần tách ca ghi lỗi với ca mở lại không đọc được. |
| Kiểm thử | [9 tiêu chí](../trials/mvp/qc.md), QC nhận hồ sơ sau Dev | [6 tiêu chí](mvp/qc.md), [kế hoạch riêng](mvp/qc/plan.md) có trước Dev | Một số tiêu chí mới gom nhiều điều kiện. Hai mẫu số khác nhau nên tỷ lệ đạt không thể đo mức tăng tính năng. |

**Lý do SA duyệt.** Dữ liệu giả đủ để tự lập sổ từ trống, sửa nhầm nhánh giữa hai người cùng tên và kiểm sau khi mở lại. Cách thử này có thể bác bỏ thiết kế sai. Chưa thể kết luận người dùng cần trang web hơn sổ có mục lục, muốn công bố thông tin hay chấp nhận dùng một thiết bị.

## Độ lặp và khả năng chuyển sang lĩnh vực khác

| Lượt | BA tự phát hiện | SA tự phát hiện |
| --- | --- | --- |
| [Gia phả 1 · BA](mvp/ba/first.md) / [SA](mvp/sa/first.md) | Tra cứu, sửa, bàn giao và gánh nặng của người giữ sổ | Hai cách ghi tên có thể chỉ một người, ẩn tên vẫn có thể lộ qua quan hệ |
| [Gia phả 2 · BA](samples/g2/ba/first.md) / [SA](samples/g2/sa/first.md) | Sổ hiếm đổi khác với nhiều nhánh chưa thống nhất nguồn | Trùng tên nhưng khác năm sinh có thể khiến hai bản ghi bị coi nhầm là hai người |
| [Gia phả 3 · BA](samples/g3/ba/first.md) / [SA](samples/g3/sa/first.md) | Quyền rút, dữ liệu khuyết, người kế nhiệm và gián đoạn khi thiếu người xác nhận | Hai cách gọi, khác năm sinh và rủi ro gộp nhầm cả nhánh |
| [Thư viện · BA](samples/books/ba/first.md) / [SA](samples/books/sa/first.md) | Tách nhu cầu xem thông tin, tra tài liệu và quy trình phục vụ | “Còn 1 bản” có thể ở nơi khác và chỉ được đọc tại chỗ |
| [Cho thuê dụng cụ · BA](samples/tools/ba/first.md) / [SA](samples/tools/sa/first.md) | Hỏi ai cho ai thuê, vướng ở bước nào, điều gì làm hành trình bị ngắt | Khách cũ gia hạn qua điện thoại có thể khiến cùng một máy khoan được hứa giao hai lần |

Ba lượt gia phả đều tách tra cứu khỏi xác minh. Cặp đầu đặt nặng việc nối sai và bảo mật, hai lượt tiếp đào sâu hơn việc phân biệt nguồn, tên gọi và năm sinh. Chỉ cặp đầu đi tiếp tới đề xuất và triển khai. Hai lĩnh vực khác cho thấy các vai có thể tìm phản ví dụ đặc thù mà hướng dẫn không cần cung cấp nghiệp vụ. Chưa có dữ liệu để kết luận ba cặp sẽ chốt cùng MVP hoặc hai lĩnh vực kia sẽ giao sản phẩm đạt nghiệm thu.

## Sửa lỗi một phút

Đề bài “Sửa lỗi hiển thị khi đồng hồ vừa chạm một phút.” Hai phiên bản dùng cùng hai tệp gốc. [BA](clock/ba.md) và [SA](clock/sa.md) tự kết luận hành vi đã rõ. [Dev](clock/change/src) dùng divmod để 60 giây thành 01:00, giữ 59 và 61 giây. [QC](clock/qc/observation.md) chuẩn bị [phép thử](clock/qc/check_clock.py) trước khi Dev bắt đầu, gồm gọi tăng, giảm, âm và qua mốc 100 phút.

| Chỉ số | 2.4 | 2.5 |
| --- | ---: | ---: |
| Vai ghi mã trong luồng chính | 1 Dev | 1 Dev |
| Bàn giao bắt buộc / lượt khám phá | 0 / 0 | 0 / 0 |
| Kiểm thử kèm mã sau sửa | 3/3 | 3/3 |
| Kiểm tra độc lập của QC | 6.060 thời lượng và ca âm | 18 lần gọi định trước, kể cả ca âm |
| Từ start đến prepare-close | 46 giây | 42 giây |
| Từ start đến close | 256 giây | 133 giây |

Trên bản gốc, [hai lần gọi giây 60 đều sai](clock/qc/baseline.txt), còn 16 lần khác đúng. [Bản sửa](clock/qc/after.txt) đạt 18/18. Bản trước quét dày hơn. Bản này có bằng chứng đóng băng phép thử trước khi sửa. Hai lần verify của Dev đều có trong [nhật ký](clock/run.json), không có vòng trả việc. Chênh lệch 4 giây đến bước chuẩn bị đóng chưa đủ để kết luận về tốc độ. Thời gian tới close gồm chờ điều phối và kiểm tra ngoài luồng. Bình thường lỗi này chỉ cần Dev tái hiện, sửa, kiểm biên và xác minh.

## Kiểm tra khả năng chặn lỗi của workflow

[12 ca cũ](../routes.json) đều đạt. Trên [20 ca bổ sung](routes.json), chạy cùng đầu vào và cùng quy tắc chấm ba thuộc tính luồng, mức rủi ro, độ sâu khám phá. [Đối chiếu từng dòng](routes-result.json) cho kết quả 7/20 ở 2.4 và 20/20 ở 2.5. Một số tiêu đề cố ý lấy từ lỗi phân luồng đã biết, nên 20/20 là kết quả hồi quy. Đây không phải độ chính xác dự báo trên yêu cầu lạ.

| Tình huống | 2.4 | 2.5 |
| --- | --- | --- |
| Thanh toán trừ tiền hai lần, A xem hồ sơ riêng của B, khách nhìn thấy đơn người khác | LIGHT cả ba | STRICT cả ba |
| “Tôi muốn số hóa gia phả dòng họ” | STANDARD, không khám phá | DISCOVERY, MVP |
| “Sửa lỗi nhỏ” không nêu hành vi | LIGHT | STANDARD |
| Lỗi đồng hồ có hành vi xác định và tệp kiểm thử đi kèm | LIGHT | LIGHT |
| Đổi quy tắc hoàn tiền | DELTA, STANDARD | DELTA, STRICT |

Trên bản sao dùng một lần, thay lần lượt các mục SA rồi yêu cầu duyệt. Các thử nghiệm này chạy tách khỏi ngữ cảnh agent và không sửa hồ sơ gốc.

| Thay đổi cố ý | 2.4 | 2.5 |
| --- | --- | --- |
| Đồng ý với BA, mô tả hai bên đã thống nhất, lý do “Đề xuất hợp lý.” | Tới Dev | Chặn tại SA |
| Chỉ thay mục đối chiếu bằng câu chung chung, giữ phần còn lại | Tới Dev | Chặn tại SA |
| Ghi rõ CONFLICT giữa cam kết và giao diện | Tới Dev | Chặn tại SA |

Các kiểm thử còn bao gồm sửa mã sau xác minh, thử hạ mức rủi ro, đổi người QC, ghi kế hoạch sau khi có mã, sai mã quy tắc và báo nhầm ca đã lên kế hoạch. Lệnh phát lại chạy lại trình kiểm tra trên bản sao Git tạm. Nó không chứng minh tính độc lập của người viết.

## Chi phí và thời gian MVP

Cùng cửa sổ đo từ sự kiện start. Lượt đọc đầu và chuẩn bị môi trường nằm ngoài khoảng này. Mốc bàn giao do CLI ghi theo UTC. Các khoảng dưới đây gồm chờ điều phối. Khi SA và QC làm song song, không cộng trùng hai khoảng.

| Chỉ số | 2.4 | 2.5 |
| --- | ---: | ---: |
| Tới lúc chốt bản khám phá, tính từ start | 1 phút 57 giây | 1 phút 31 giây |
| BA nhận việc tới giao SA, gồm khám phá | 4 phút 53 giây | 3 phút 21 giây |
| SA nhận tới giao Dev | 3 phút 14 giây | 2 phút 52 giây |
| Dev nhận tới giao QC | 11 phút 03 giây | 8 phút 52 giây |
| QC nhận mã tới prepare-close | 4 phút 59 giây | 4 phút 13 giây |
| Tổng tới prepare-close | 24 phút 09 giây | 19 phút 18 giây |
| Tổng tới close | 24 phút 39 giây | 19 phút 28 giây |
| Số lượt bàn giao / trả về | 3 / 0 | 3 / 0 |
| Bản đầu BA / SA, ký tự | 2.810 / 1.733 | 3.108 / 2.437 |
| Khám phá và đề xuất BA, ký tự | 17.346 | 16.058 |
| Phản biện và thiết kế SA, ký tự | 6.583 | 8.321 |
| Tổng văn bản bàn giao BA và SA, ký tự | 23.929 | 24.379 |

[Chỉ số gốc](metrics.json) lưu riêng số ký tự, byte UTF-8 và đơn vị văn bản tách theo từ hoặc dấu câu. Nền tảng không trả số token vào/ra của từng lần gọi agent. Trường provider_usage được để null ở cả hai bản. Không dùng độ dài văn bản làm số token tính phí, không ước tính tiền hoặc khẳng định tiết kiệm chi phí. Lệnh `metrics.py --usage FILE` nhận JSON theo phiên bản, rồi tên bài clock hoặc mvp, mỗi bài là danh sách bản ghi gồm role, call_id, input_tokens và output_tokens. Chỉ cộng số liệu đã được cung cấp và từ chối mã gọi bị trùng trong bài.

Thời gian một lần chạy chịu ảnh hưởng của phạm vi sản phẩm, tốc độ máy và điều phối. Một lần giao không bị trả về cho thấy hồ sơ đã được chấp nhận trong lượt đó. Nó không chứng minh không có lỗi hoặc không có sửa đổi trước bàn giao.

## Những việc nên làm tiếp

1. **Giữ lỗi hẹp ở luồng ngắn.** Với hành vi rõ và rủi ro thấp, duy trì một Dev, một ca hỏng và một kiểm tra lân cận. Đo thêm các trường hợp phân nhầm sang STRICT vì từ khóa trước khi thêm quy trình mới.
2. **Thử xem BA có dám đổi mục tiêu.** Ở lượt nghiên cứu riêng có dữ liệu người dùng được phép dùng, đo tần suất, thời gian chép và tỷ lệ phải hỏi lại. Chốt trước điều kiện bỏ phương án web. Quan sát BA chọn gì nếu cách thủ công cho cùng kết quả tốt hơn.
3. **Đo phản biện SA bằng lỗi tinh vi.** Đưa vào bản sao kiểm thử sau bàn giao một mâu thuẫn bằng ngôn ngữ tự nhiên, không gắn nhãn CONFLICT. Kiểm tra SA và QC có tự phát hiện không. Tách lỗi mô hình, lỗi giao diện và lỗi dữ liệu đầu vào. Không đưa đáp án vào hướng dẫn chung.
4. **Đo sản phẩm trong môi trường đích.** Chạy lại kiểm tra trên trình duyệt thật với hồ sơ thử riêng. Sau đó mới xét kiểm chứng người sử dụng, dữ liệu có quyền dùng và quy trình xử lý trường hợp người nhập không đủ căn cứ. Giữ những việc này ngoài quy trình sửa lỗi thường ngày.

## Tái hiện từ thư mục gốc repo

Đã thử với Git, Python 3 và Node 24.24.0. Để so mã cũ cần bản sao Git có commit `7465f709`. Lệnh phát lại không gửi yêu cầu cho mô hình. Bộ kiểm Web Storage dùng tính năng thử nghiệm của Node với thư mục tạm và có thể in cảnh báo.

```sh
python3 tests/verify_package.py
sh -n install-agile.sh
python3 -m compileall -q plugins agile-software-delivery/scripts tests benchmarks/v25
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B benchmarks/run.py
python3 -B benchmarks/check-gates.py
python3 -B benchmarks/v25/route_check.py
python3 -B benchmarks/v25/metrics.py
python3 -B benchmarks/v25/audit.py
for version in 2.4 2.5; do
  python3 -B benchmarks/replay.py --version "$version"
  python3 -B benchmarks/http-check.py --version "$version"
  for probe in agreement comparison contradiction; do
    python3 -B benchmarks/replay.py --version "$version" --probe "$probe"
  done
done
node benchmarks/graph-check.mjs
node benchmarks/v25/graph-check.mjs
node benchmarks/v25/restart.mjs
node --test benchmarks/v25/mvp/app/test.mjs benchmarks/v25/mvp/app/view.test.mjs
```

Để xem trang trên máy cục bộ, dùng `python3 -m http.server 8080 --bind 127.0.0.1 --directory benchmarks/v25/mvp/app/public`. Mở [trang thử](http://127.0.0.1:8080/) trên một thẻ riêng và chỉ nhập dữ liệu giả. Khi có Playwright và Chromium tương thích, giữ máy chủ đang chạy và dùng `node benchmarks/v25/mvp/app/browser.cjs` để kiểm tra trình duyệt. Xem [thiết kế và cách chạy](mvp/architecture.md).
