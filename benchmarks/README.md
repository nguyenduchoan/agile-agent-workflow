# Thử nghiệm Agile Agent Workflow

## Bản 2.10

[Kết quả thí điểm và giới hạn](v210/REPORT.vi.md)

[Đánh giá sản phẩm và độ nhạy](product.py) chạy độc lập với điểm hồ sơ.
Giữ đề, khóa, phiếu, dữ liệu, chương trình thử và bản chụp trong thư mục riêng.
Khóa tiêu chí, loại lỗi và mức trọng yếu trước khi mở bài. Đổi đề đã công bố.

```sh
python3 -B benchmarks/product.py product "$PRIVATE/product-key.json" "$PRIVATE/ballots.json"
python3 -B benchmarks/product.py faults "$PRIVATE/key.json" "$PRIVATE/dev.json" "$PRIVATE/qc.json"
```

- Khóa sản phẩm là đối tượng JSON ánh xạ từng mã năng lực tới boolean chỉ mức trọng yếu.
  Phiếu là mảng đối tượng có `judge` duy nhất và `items` theo mã, mỗi mục có `result`
  (`PASS`, `GAP`, `UNKNOWN`) và `basis` ghi bằng chứng. Báo riêng mâu thuẫn và thiếu phiếu.
- Khóa lỗi ánh xạ từng mã lỗi tới `scope` (`contract` hoặc `defensive`), `critical` kiểu
  boolean và `effect` mô tả lỗi. Hai bộ kết quả cùng ánh xạ theo mã, mỗi mục có
  `clean` (`PASS`, `FAIL`, `UNKNOWN`), `mutant` (`PASS`, `ASSERTION`, `UNKNOWN`).
  Khi xác nhận phép thử bắt đúng lỗi, ghi `ASSERTION` với `effect` khớp khóa.
  Lỗi môi trường, sai triệu chứng, hết giờ hoặc thiếu đối chứng đều chưa đủ kết luận.
  Chỉ tính bắt chung khi cả hai bộ có kết quả xác định và ít nhất một bộ phát hiện.
- Báo cả tử số và mẫu số, phần giao và phần riêng, số lỗi trọng yếu còn mở.
  Thử lại trên bản sao sạch đã ghim mã nguồn và bộ kiểm. Trình tổng hợp không tự
  xác minh nguyên nhân thất bại. Dùng [assess.py](assess.py) cho bài phân loại quyết định.

## Bản 2.8

[Báo cáo](v28/REPORT.vi.md) · [Thang chấm](v28/rubric.md) · [Bốn đợt chấm mù](v28/blind.py)
· [Kiểm chứng](v28/audit.py) · [Đối chứng nhãn](v28/calibrate.py)

## Bản 2.7

[Báo cáo](v27/REPORT.vi.md) · [Thang chấm hai giai đoạn](v27/rubric.md) · [Bộ chấm](v27/blind.py)
· [Kiểm chứng](v27/audit.py). Chạy `python3 -B benchmarks/v27/audit.py` từ gốc kho mã.
Dùng dự án trống cài mới, giữ toàn bộ thư mục benchmarks ngoài vùng làm việc của mỗi vai.
Các đề và đáp án đã công bố chỉ còn thích hợp cho hồi quy. Tạo bộ mới cho lần chấm mù tới.

## Bản 2.6

[Báo cáo chấm mù](v26/REPORT.vi.md) · [Thang chấm](v26/rubric.md) · [Bản ghi](v26/mvp) · [Lỗi nhỏ](v26/clock)

Chạy `python3 -B benchmarks/replay.py --version 2.6` để thử lại hai bài. Hai lệnh
`python3 -B benchmarks/v26/semantic.py` và `python3 -B benchmarks/v26/route_check.py`
đối chiếu bộ kiểm tra hiện tại với commit `69ac7e8c` của bản 2.5. Dùng bản sao Git có lịch sử.
Xem lệnh tái tính điểm trong báo cáo. Không đưa tập hồ sơ, kết quả, thang chấm hay ví dụ sản phẩm
vào ngữ cảnh của các vai thực hiện.

## Bản 2.5

[Báo cáo và lệnh kiểm tra](v25/REPORT.vi.md) · [Bài MVP](v25/mvp) · [Bài sửa lỗi](v25/clock) · [Đọc độc lập](v25/samples) · [Thang chấm](v25/rubric.md)

Lệnh `python3 -B benchmarks/replay.py --version 2.5` dùng hồ sơ 2.5. Để phát lại 2.4 hoặc so bộ phân luồng,
cần có commit gốc `7465f709` trong bản sao Git. Bản cũ giữ biểu mẫu và logic chuyển vai đã dùng
khi chạy. Các chương trình phát lại không gọi agent.

## Bản 2.4

[Báo cáo đánh giá BA, SA và kiểm thử](REPORT.vi.md) · [Phân công](trials/assignments.json) · [Mã MVP](trials/mvp/app) · [Lỗi đồng hồ](trials/clock)

Các tệp trong thư mục này nằm ngoài gói cài. Khi đánh giá agent mới, khởi tạo dự án Git rỗng bằng trình cài trong repo. Chỉ chuyển yêu cầu nguyên văn cùng giới hạn tổ chức thử nghiệm. Giữ toàn bộ hồ sơ đã lưu, các phép đối chứng, mã đáp án và báo cáo ngoài nơi làm việc của agent.

## Chạy lại cục bộ

Từ thư mục gốc của repo dùng Git, Python 3.10 trở lên và Node.js 24 (đã thử với 24.24.0). Không cần tài khoản GitHub hay kết nối mạng. Dùng bản checkout LF và giữ quyền thực thi của tệp. Kiểm tra mã trước khi chạy.

```sh
python3 tests/verify_package.py
python3 -B -m unittest discover -s tests -p 'test_*.py'
python3 -B benchmarks/run.py
python3 -B benchmarks/check-gates.py
python3 -B benchmarks/replay.py --version 2.4
node benchmarks/graph-check.mjs
python3 -B benchmarks/http-check.py
```

| Lệnh | Nội dung kiểm tra |
| --- | --- |
| `run.py` | So sánh quyết định chọn luồng, mức rủi ro và độ sâu khám phá với 12 tình huống có đáp án trong [routes.json](routes.json). |
| `check-gates.py` | Buộc bộ kiểm tra thất bại, bỏ qua rồi đổi mã để thử chặn đóng trên từng mức rủi ro. |
| `replay.py --version 2.4 --only clock` | Chạy script QC, tái hiện lỗi trên bản gốc, chạy bản sửa qua quy trình cài mới tới khi đóng. |
| `replay.py --version 2.4 --only mvp` | Kiểm dấu kiểm tra hai bản độc lập, nạp lần lượt nội dung từng vai vào đúng giai đoạn, chạy test với Dev và QC, so bằng chứng bàn giao, tích hợp trong repo tạm. |
| `graph-check.mjs` | Đối chứng đường đi bằng bao đóng bắc cầu trên dữ liệu năm người, trước và sau mỗi lượt gỡ một liên kết. |
| `http-check.py` | Phục vụ trên loopback, so nội dung tài nguyên, MIME mô-đun và mã phần tử với HTML. |

Bản phát lại MVP đặt ba tệp QC vào đúng thư mục tạm và dùng Web Storage của Node trên đĩa. Sau khi đóng MVP, chương trình thử ghim một quy tắc vào nhiệm vụ DELTA mới rồi hủy nhiệm vụ thăm dò.

Có thể bỏ `--only` để chạy cả hai. Lệnh phát lại tạo repo và commit cục bộ trong thư mục tạm, không tác động các nhánh hiện có hay đẩy lên máy chủ. Tất cả lệnh thực thi do script kiểm soát. Báo cáo và câu trả lời của agent chỉ là dữ liệu đầu vào.

`baseline.json` ghi chế độ tệp và Git blob ban đầu của dự án tạm. Dùng mã sản phẩm đã bàn giao thay vào danh sách đó, rồi so dấu SHA-256 với `prepared_source` và kết quả kiểm thử trong `run.json`. Lần phát lại cài bản workflow hiện tại nên có dấu toàn dự án mới. Các nội dung BA, SA và Dev đã duyệt phải giữ nguyên. Mã commit trong hồ sơ thử là mã của repo tạm, không phải commit phát hành trên GitHub.

Lần phát lại dùng hồ sơ có sẵn để kiểm tra tính toàn vẹn và hành vi của CLI. Muốn đo năng lực suy luận phải tạo ngữ cảnh mới, giao bài mới và lưu riêng các câu trả lời đầu tiên. Xem [quy trình đọc độc lập](../plugins/agile-agent-workflow/skills/agile-agent-workflow/references/independent.md).

## Mở ứng dụng

```sh
python3 -m http.server 8080 --bind 127.0.0.1 --directory benchmarks/trials/mvp/app
```

Mở [http://127.0.0.1:8080](http://127.0.0.1:8080) trong một hồ sơ trình duyệt dành cho thử nghiệm. Chỉ nhập dữ liệu giả. Giữ nguyên địa chỉ, cổng và hồ sơ khi mở lại.
