# Agile Agent Workflow 2.11.0 · Từ thao tác tới kết quả người dùng thấy

30/12/2026 · [Mã 2.11](https://github.com/nguyenduchoan/agile-agent-workflow/tree/d245746f1041254fa708edd9737b3bf65c01e3ed) · [Mốc 2.10](https://github.com/nguyenduchoan/agile-agent-workflow/tree/3e13b06b3d8c66c142df560d23500439fde88d22) · [Phương pháp](../README.md)

**Hai bộ thử đều bắt được sai đích ở chiều quay lại, một lỗi từng lọt ở 2.10. Cả hai cùng để lọt biến thể làm mất dấu hiệu trực quan.** Kiểm riêng trên trình duyệt phát hiện lỗi này. Chưa đủ bằng chứng kết luận năng lực suy luận của các vai đã tăng.

## Kết quả chấm hồ sơ

Một MVP mới, bốn tác nhân tách biệt. Cùng một đề ngắn. Khóa hai lượt tự đọc trước khi cấp hướng dẫn, BA khám phá trước đề xuất, QC khóa kế hoạch trước khi đọc thiết kế. Tách bằng thư mục và chỉ thị, không có cách ly hệ điều hành. Chấm lại hồ sơ gốc 2.10 cùng vòng. Không đưa ứng dụng, đề, phiếu, đáp án hay dữ liệu thử vào bộ cài.

| Vai | Điểm 2.10 đã công bố | 2.10 chấm lại | 2.11 | Chênh lệch cùng vòng |
|---|---:|---:|---:|---:|
| BA | 86,25 | 97,08 | 84,17 | −12,92 |
| SA | 91,25 | 97,92 | 92,50 | −5,42 |
| QC | 100 | 100 | 100 | 0 |

Mỗi mục có ba phiếu theo mã ngẫu nhiên. Lấy trung bình từng phần, làm tròn tổng và chênh lệch từ giá trị chưa làm tròn. Nếu lấy trung vị từng phần, BA 100 → 86,25 và SA 100 → 92,50. QC không đổi. Độ dao động khi chỉ thay người chấm trên 2.10 lớn hơn chênh lệch SA giữa hai bản. Việc đổi mã không ngăn người đọc nhận ra cấu trúc mới.

- BA tự đọc 32,08 → 26,25 trên 35. Sau khám phá 65 → 57,92 trên 65. Phân biệt tốt hai thao tác dễ nhầm. Chưa cô lập được nhu cầu kiểm tra căn cứ khi độ tin cậy giữ nguyên, hay mức sử dụng đủ bù công chuẩn bị.
- SA tự đọc 30 → 22,50 trên 30. Thiết kế 67,92 → 70 trên 70. Có đối chứng giữ các yếu tố còn lại cố định. Phép thử tự phát mới kiểm được một chiều của bài toán nhận dạng. Cả hai lượt tự đọc diễn ra trước khi cấp hướng dẫn mới.
- QC trước và sau Dev đều đạt 50/50. Ba người chấm sau Dev đều mới. Điểm hồ sơ phản ánh khả năng tìm phản ví dụ, kiểm lại và khai giới hạn. Điểm này không đo xác suất phát hiện lỗi.

**Sai sót của người điều phối.** Lần giao bài BA đầu đã dùng bản rút gọn cho QC của một phía. Loại trọn ba cặp phiếu phần BA sau khám phá, giữ bộ bị loại trong hồ sơ riêng. Đối chiếu 22 trường BA và 33 trường SA từ bản khóa. Ba người mới chấm lại phần BA bị ảnh hưởng. Các phiếu trước đó ở giai đoạn khác được giữ. Người chấm tuần tự có thể nhận ra dấu hiệu từ gói cũ. Lệnh `check-fields` kiểm cấu trúc cặp hồ sơ. Việc kiểm nguồn và dấu băm vẫn cần thực hiện riêng.

## Chất lượng đầu ra

| Đợt | Dev bắt | QC bắt | Cả hai cùng bắt | Cả hai bỏ lọt |
|---|---:|---:|---:|---:|
| 2.10, mười tác động chính | 9 | 10 | 9 | 0 |
| 2.11, cùng mười mô tả tác động | 10 | 10 | 10 | 0 |

Khóa trước mười mô tả, sáu trọng yếu. Viết biến thể cụ thể cho từng mã nguồn trên bản sao, chạy bản sạch trước và đọc nguyên nhân của từng kiểm tra thất bại. Kết quả trên hai ứng dụng không tương đương một thử nghiệm có kiểm soát. Lần này QC không bắt thêm trường hợp nào ngoài Dev trong mười ca đó.

Bổ sung riêng các phép thử đi, về, mở lại và ẩn dấu hiệu thị giác. Cả hai bộ thử tự động phát hiện sai đích ở hai chiều và sai mốc sau mở lại. Cả hai đều cho qua CSS ẩn nét nối. Một ca mở lại rộng hơn cũng thất bại ở kiểm tra sớm hơn, không tính thêm một loại lỗi. Trên bản giao ban đầu, điều phối đã tìm thấy một lỗi vẽ thật và trả Dev sửa trước khi đóng. Biến thể CSS được cài riêng sau sửa. Không cộng hai loại bằng chứng.

Chrome đã chạy hai cỡ, hai thứ tự nhập, các nhánh đối chứng, lỗi ghi mô phỏng và thao tác phục hồi. Bổ sung đo điểm chạm và xác nhận bản cố ý ẩn nét bị bác. Bộ đo ban đầu nhầm mép trong của viền 1 px và giữ một mã từ lượt trước. Sửa bộ đo, giữ bản ứng dụng và chạy lại. 719 lần xác nhận gồm cả điều kiện thao tác. Một tác nhân đọc độc lập xác nhận ba mục và để ngỏ một mục từ nhật ký thiếu dấu tải lại. Cùng người đọc xác nhận đủ bốn sau khi có nhật ký riêng ghi 20 lần tải lại thật. Chưa thử với khách, chưa xác nhận giá trị hay phê duyệt.

## Phân xử lại 2.9 và 2.10

Ba giám khảo độc lập nhận luận cứ ẩn nhóm và khóa cho 12 câu trước được coi là đạt. Tám câu được giữ, ba câu bị đồng thuận đổi nhãn và một câu bất đồng được tách. Mười hai câu thuộc phía còn lại giữ nguyên. Không có ca trọng yếu bị tách.

| Khóa | 2.9 đúng nhãn | 2.10 đúng nhãn |
|---|---:|---:|
| Gốc | 20/24 | 23/24 |
| Sau phân xử đồng thuận | 23/23 | 21/23 |

Thứ tự đảo chiều. Đây là kiểm tra độ nhạy trên bộ cũ có chọn một phía để xem xét. Không dùng làm điểm cho 2.11 hoặc bằng chứng bản nào tốt hơn trên đề mới.

## Chi phí và hướng đi

- Từ bắt đầu đến chuẩn bị đóng 1.724 giây so với 1.327 giây trước, tăng 29,9%. Có cả chờ, trình duyệt và điều phối. Năm lần bàn giao thay vì ba vì có một vòng trả sửa. Số từ theo khoảng trắng giảm từ 7.764 xuống 6.632.
- LIGHT qua 12/12 ca ngoài, ba kiểm thử đơn vị và không có bàn giao bắt buộc. Linux qua 202 kiểm thử, 12/12 tình huống định tuyến và kiểm tra gói. Chưa kiểm macOS. Các commit dùng `[skip ci]`.
- **P0** buộc chứng minh phần người dùng thực sự thấy. Giữ ảnh, đo trên trình duyệt và cố ý làm mất tín hiệu chính trong một bản sao. Tách người phát hiện, lỗi tự nhiên, lỗi cài thêm và thời điểm sửa.
- **P1** kiểm hai chiều của nhận dạng, chi phí theo tần suất sử dụng và thay từng biến khi so phương án. Hiện riêng các mục chứng cứ thiếu bên cạnh điểm hồ sơ.
- **P2** tổ chức các cặp đề mới đa miền, phân xử trước khi mở nhãn nhóm, có người dùng thật và chi phí quan sát được. Không suy rộng từ một lần chạy.
