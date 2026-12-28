### BA.problem

Dự thảo để trao đổi, chưa gửi. Anh/chị muốn có trang web gia phả. Tôi tạm hình dung người giữ sổ phải dò qua nhiều đời để trả lời một câu hỏi, dễ lần nhầm nhánh khi hai người trùng tên. Tôi đề xuất thử để chính người giữ sổ ghi một nhánh, tra từ cháu lên ông bà rồi kiểm lại sau khi sửa. Nếu phần khó nhất là xác minh nguồn tin, ta sẽ cần thử hướng khác.

### BA.scope

Đề xuất A cho một người giữ gia phả trên một máy. Từ trang trống, họ tự tạo từng người, nối cha/mẹ với con, chọn một người để lần qua từng đời lên hoặc xuống, sửa tên hoặc gỡ liên kết sai, nối lại rồi mở lại trang để tra. Chỉ thử với một sổ nhỏ hư cấu, một người viết trong một thẻ trình duyệt. Bản lưu cục bộ phải đủ để quay lại sau khi đóng trang trong cùng hồ sơ trình duyệt, cùng địa chỉ, khi dữ liệu trang còn nguyên.

A cho phép kiểm tra lợi ích tra đúng nhánh ngay từ con số không và phát hiện nhầm người bằng một bản đối chiếu nhỏ. B cần thêm quy ước phân xử, hướng bàn giao cần thêm người nhận và cách bảo quản. Đây là lý do chọn thứ tự thử, chưa có bằng chứng nhu cầu tra cứu đứng đầu. Nếu phần lớn công sức nằm ở xác minh, ưu tiên tiếp theo là thử phiếu đối chiếu nguồn cho một quan hệ. Chỉ xét bàn giao khi biết rõ người nhận và quyền cung cấp từng phần. Hoãn cây toàn họ, tính cách xưng hô, nhập tệp, lưu trữ lâu dài và cùng sửa trực tuyến.

### BA.decisions

Theo đề bài, chỉ chủ đề và hình thức web đã rõ. Phạm vi cục bộ dùng dữ liệu giả do nhiệm vụ quy định. Giả định có thể đảo ngược là người tra đồng thời là người chép, phân biệt người bằng dấu hiệu riêng và chỉ cần lần từng quan hệ trực tiếp. Kiểm tra bằng bài tra độc lập ở BA.experiment. Hai câu hỏi chưa gửi, chưa có câu trả lời.

1. Lần cần gia phả gần nhất, anh/chị mất công nhất ở việc lần đúng nhánh hay ở việc xác minh hai nguồn bất đồng? Chủ nhu cầu quyết định. Đề xuất thử tra cứu trước, đổi sang hồ sơ đối chiếu nếu khó khăn nằm ở căn cứ.
2. Ai được xem và đính chính từng mối quan hệ? Đề xuất người giữ sổ tự thử riêng. Nếu các chi cùng góp hoặc cần giới hạn thông tin, người được gia đình giao quyền phải xác định cách duyệt, xử lý dữ liệu của người còn sống và thu hồi quyền trước khi xem xét dùng thật.

### BA.flow

| Tình huống | Người giữ sổ làm gì | Kết quả và cách tiếp tục |
| --- | --- | --- |
| Có một mục ghi mới | Đối chiếu dấu hiệu nhận diện, dùng lại đúng người hoặc tạo mới | Lưu được thì có hồ sơ để tra. Thiếu căn cứ thì để trống quan hệ. |
| Biết hai đầu quan hệ | Kiểm tra rõ ai là cha/mẹ, ai là con trước khi nối | Sau khi lưu, tra được từ cả hai phía. Nếu bị từ chối, xem lý do và chọn lại. |
| Có người hỏi về Bình | Từ Bình mở đúng An rồi tới Thu, đọc ngược từ Thu để kiểm | Trả lời theo sổ đang có. Nếu đứt đường thì ghi nhận chưa biết và hỏi lại ngoài trang. |
| Phát hiện nối nhầm | Gỡ đúng cặp, kiểm nguồn rồi nối cặp mới | Gỡ và nối là hai lần lưu riêng. Nếu dừng giữa chừng, mở lại thấy cặp đã gỡ vẫn vắng, các hồ sơ còn đủ để nối tiếp. |
| Ghi thất bại | Kiểm tra thông báo và bản đã lưu | Chỉ báo thành công sau khi lưu được. Nếu chưa lưu thì giữ bản cũ, khôi phục khả năng lưu trước khi thử lại. |

### BA.rules

[rule] dung-nguoi ASSUMED AC-4 Quan hệ gắn với đúng hai hồ sơ đã chọn, kể cả khi trùng tên. Gỡ một cặp chỉ làm mất liên kết ấy ở cả hai chiều, giữ nguyên mọi người và mọi cặp khác sau khi mở lại.

- Chỉ người thử thao tác trên bộ giả của mình. Hiển thị rõ giới hạn này. Khi tạo hoặc sửa, bỏ khoảng trắng đầu cuối tên rồi từ chối nếu tên rỗng. Dấu hiệu phân biệt do người nhập ghi nếu biết. Mỗi hồ sơ có mã riêng ổn định, thấy cùng tên và dấu hiệu khi chọn, nối và tra. Không gộp tự động hoặc đổi mã khi sửa.
- Quan hệ có chiều cha/mẹ đến con giữa hai hồ sơ có sẵn. Chỉ ghi quan hệ chung này, không tự gán vai cha hay mẹ cụ thể, huyết thống, hôn nhân hoặc kết luận đã xác minh. Hai phía cùng phản ánh một lần lưu. Chưa có dữ liệu thì nói chưa ghi nhận.
- Cùng một cặp cùng chiều chỉ ghi một lần. Cùng cha/mẹ khác con, cùng con khác cha/mẹ và hai đường đến cùng tổ tiên đều hợp lệ nếu không tạo vòng. Cấm tự nối hoặc nối khiến một người thành tổ tiên của chính mình qua bất kỳ số đời nào. Mỗi lần từ chối phải cho biết lý do và cho phép chọn lại, không đổi sổ.
- Mỗi lần tạo, sửa tên, nối hoặc gỡ là một thay đổi riêng. Ghi thất bại không được hiện như đã lưu hoặc để lại một phía quan hệ. Người thử có thể nhập lại sau khi xử lý lỗi. Không hứa phục hồi phần chưa lưu.

### BA.mock

Điểm cần phân biệt là hướng nối và đúng người khi tên giống nhau. Phác bằng chữ cho AC-2 và AC-4. Trước khi lưu, người giữ sổ phải đọc được “Cha/mẹ · An · nhánh Đông · mã 02” và “Con · Bình · mã 04”. Sau khi gỡ cặp đã nối nhầm, họ tra Bình thấy không còn An 02, còn An 02 vẫn có con khác nếu đã ghi. Sau đó họ chọn An nhánh Tây mã 03 để nối lại. Không cần thêm màn hình mẫu để kiểm quyết định này.

### BA.experiment

Giả thuyết dễ sai là tra lặp lại đủ tiết kiệm để bù công chép. Khi được phép, cho người giữ sổ thử độc lập hai bộ giả tương đương có tên trùng, một lần đính chính và một khoảng trống. Đảo thứ tự dùng trang web và sổ có mục lục. Tính cả lúc lập và cập nhật mỗi sổ. Yêu cầu chỉ ra đường hai đời trước và sau sửa, kể tên người con còn lại của nhánh cũ và chỉ chỗ thiếu căn cứ. Người quan sát chấm từng mã và chiều theo đáp án giữ riêng, đếm lỗi, lần cần trợ giúp và phút công mỗi bên.

Chỉ thử rộng hơn nếu không lẫn nhánh, không suy bừa chỗ trống, tự làm được và tổng công tiết kiệm trong kỳ sử dụng dự kiến vượt chi phí theo BA.signals. Không đủ tần suất để hòa vốn thì giữ cách rẻ hơn. Nếu vướng vì nguồn mâu thuẫn, thử B. Chưa có quan sát, thời hạn dự kiến, sự chấp thuận hay xác nhận giá trị từ khách.

### BA.start

AC-1 và AC-2 bắt đầu trên trang chưa có người. Người thử tự soạn mẩu ghi hư cấu có tên và dấu hiệu phân biệt, đối chiếu lại từng người với mẩu ấy. Chỉ cần một tên để bắt đầu. Nếu không biết ai là cha/mẹ thì để ngỏ, không tạo người giữ chỗ. Tên sai sửa ngay trên đúng mã. Thiếu tên thì chưa tạo.

### BA.cycle

AC-3 và AC-4 kiểm một đính chính. Người giữ lần từ Bình qua An Đông đến Thu, rồi phát hiện theo mẩu ghi đã sửa thì Bình là con của An Tây. Họ gỡ An Đông với Bình, đóng trang, trở lại kiểm rằng An Đông vẫn còn con là Chi. Họ nối Bình với An Tây, tra lại hai phía sau khi mở lại. Nếu nối vòng hoặc không ghi được, AC-5 và AC-6 kiểm trạng thái cũ và đường thử lại.

### BA.boundary

[promise] dung-nguoi AC-4 Người giữ sổ thấy mã để phân biệt hai An ngay khi chọn và khi tra. Sau khi gỡ An Đông với Bình rồi mở lại, hai hồ sơ còn nguyên, không còn nối nhau và Chi vẫn là con của An Đông. Nối An Tây với Bình chỉ đổi đúng nhánh của Bình.
[limit] Trang phải nói rõ đây là sổ thử cục bộ chỉ dùng dữ liệu giả, một thẻ, có thể mất khi xóa dữ liệu trang. Độ đúng của nguồn do người nhập kiểm thủ công. Chưa xác thực danh tính, phân quyền, xử lý tranh chấp, chia sẻ, sao lưu, xóa người hay dùng dữ liệu thật. Không gửi dữ liệu ra ngoài hoặc công bố.
[revisit] Xem lại cách nhận diện nếu người thử vẫn nối nhầm khi có mã và dấu hiệu riêng. Dừng ở bản cục bộ cho đến khi chủ nhu cầu xác nhận giá trị, quyền dùng dữ liệu, người duyệt, quy tắc lưu giữ và phương án bảo vệ được giải quyết riêng.

### BA.criteria

- [ ] AC-1 Mở trang mới không có dữ liệu, thấy giới hạn thử cục bộ chỉ dùng dữ liệu giả, một thẻ và nguy cơ mất khi xóa dữ liệu trang. Tên toàn khoảng trắng bị từ chối không tạo hồ sơ. Tự nhập Thu, mở lại thấy đúng một Thu có mã riêng, cha/mẹ và con đều chưa ghi nhận.
- [ ] AC-2 Tạo hai người cùng tên An với dấu hiệu Đông và Tây. Phân biệt được hai mã cùng tên và dấu hiệu ở chỗ chọn hai đầu quan hệ và khi tra. Sửa tên An Đông thành chuỗi trắng bị từ chối, tên cũ còn nguyên. Sửa thành An Khê, mở lại thấy tên mới đúng mã và An Tây không đổi. Đổi tên An Khê lại thành An để tra tiếp.
- [ ] AC-3 Tạo đủ năm hồ sơ Thu, An Đông, An Tây, Bình và Chi, hai An trùng tên như AC-2. Tự nối Thu làm cha/mẹ của An Đông, An Đông làm cha/mẹ của Bình và Chi. Mở lại, từ Bình lần được qua An Đông đến Thu, từ Thu qua An Đông tới cả hai con, An Tây chưa có con. Nối lặp An Đông với Bình được báo đã có, không nhân đôi. Đổi tên Chi thành Mai rồi tra lại vẫn lần được cùng các mã, sau đó đổi lại thành Chi.
- [ ] AC-4 Với hai An và các liên kết như AC-3, gỡ duy nhất An Đông với Bình rồi đóng và mở lại. Cả năm hồ sơ còn nguyên, Bình và An Đông không còn liệt kê nhau, Thu vẫn nối An Đông và An Đông vẫn nối Chi. Nối An Tây với Bình và mở lại, kiểm đúng hai chiều theo mã, Bình không còn đường lên Thu, Chi vẫn có.
- [ ] AC-5 Với Thu nối xuống An Đông rồi Bình, thử Thu làm cha/mẹ của chính Thu và Bình làm cha/mẹ của Thu. Từng lần đều báo lý do, mở lại không đổi. Sau đó nối Thu xuống An Tây và An Tây xuống Bình thành công, từ Bình tra được cả hai An cùng dẫn lên đúng một hồ sơ Thu.
- [ ] AC-6 Trong sổ riêng chỉ có An Đông đã nối xuống Bình, khiến lần ghi tiếp theo thất bại rồi thử gỡ cặp. Thấy lỗi chưa lưu, hai đầu vẫn nối như trước, mở lại cũng vậy. Khi cho ghi trở lại, thử gỡ lại thành công, mở lại còn hai người và không còn liên kết ở cả hai phía.
