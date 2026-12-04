# Đảo Cối Nước — mốc «trước» C1/U1 | Astra, lần chấm 1

**Tổng thể: 5,6/10.** Đảo đã có chất nông trại; phần người chơi đọc và chạm vào thì chưa. Ở ảnh I3–03, muốn biết có thể bán gì, mắt phải đi qua bản tin sáng, ba thông báo và một bảng giá. Với Tomori thì ngược lại: một vành mũ là đủ nhận ra phù thủy, nhưng nhìn từ lưng, chưa có chi tiết nào nói rõ cô vừa từ luống vườn về. Hai việc đáng sửa nhất là **cho người chơi thấy ngay việc cần làm** và **cho trang phục kể được nghề của Tomori**.

**Căn cứ.** Đã mở từng ảnh: 21 JPG của I3 trong dự án `diorama-gameplay` và 4 tờ Tomori của B10 trong dự án `diorama`. Số I3 dưới đây là tiền tố tên ảnh; giờ là đồng hồ nhìn thấy trong khung. Trên cả bốn tờ B10, nhãn in trên ảnh là **BEFORE ở hàng trên, AFTER ở hàng dưới**, không phải trái/phải. Chấm hàng AFTER, gồm các góc bên phải (hông, lưng, góc bị khuất); không lấy hàng BEFORE làm hiện trạng. Các tờ này không hiện giờ. Đã đối chiếu art bible §7–8, game brief v3, brief C1/U1, thiết kế UX v2 và ghi chú I3; B10 không có ghi chú tên `notes.md`, nên dùng bản tự chấm B10 để hiểu cách chụp, không mượn điểm. Đây là nhận xét ảnh tĩnh, không phải nghiệm thu trang chạy.

| Đợt | Hạng mục | Điểm /10 | Điều nên giữ |
|---|---|---:|---|
| U1 | HUD, giờ, lời kể, bản tin sáng | 5,5 | Đồng hồ serif lớn; lời kể đi cùng giờ chứ không lẫn với báo giao dịch. |
| U1 | Sổ của Nao, tab, đơn hàng, thẻ khách | 5,5 | Có lý do khóa bằng tiếng Việt; giá, số thiếu và hành động không phải đoán. |
| U1 | Bộ icon kho, khách, sổ và điều khiển | 4,5 | Có nền tảng nét đơn; xu và tinh thể đã khác đường bao. |
| U1 | Dấu trên đảo và phản hồi sự kiện | 6,0 | Dấu nằm gần đúng vật; có tên khách và thời gian, không chỉ báo bằng màu. |
| U1 | Bố cục màn hẹp | 4,0 | Khi chưa mở thẻ, đảo vẫn là hình lớn nhất và nút Sổ vẫn có tên. |
| C1 | Dáng phù thủy và nhận diện ở cận cảnh | 7,0 | Vành mũ rộng, tóc dài tách lọn, mặt dịu; không cần thay nhân vật. |
| C1 | Trang phục và nhận diện nghề làm vườn | 5,0 | Đã có tạp dề, túi và miếng vá để phát triển, không phải làm lại từ số không. |
| C1 | Màu, chất vải và độ tách lớp ở góc cận | 6,0 | Bộ kem–chàm, đường may và viền tóc hợp mô hình thủ công. |

U1 **5,1/10**, C1 **6,0/10**; mỗi đợt có trọng số ngang nhau ở điểm tổng. Không tính điểm cho phần không có ảnh phù hợp.

## U1 — giao diện và icon

| Mức | Ảnh, chỗ nhìn | Vấn đề → thay đổi đề nghị |
|---|---|---|
| **P1 · U1-01** | 01, 08:13: bản tin trái và phần «Trong lúc bạn vắng…» trong Sổ phải. 03, 08:12: thêm ba thông báo giữa ngọn cây và thẻ lái buôn đè lên lời kể. | Bốn nơi cùng đòi đọc; việc có ích nhất là bán 8 củi lại nằm gần đáy. Cho màn trở lại chỉ một phiếu của Nao: **«13 củi chờ thu · Rương ở bến»**, một hành động chính, một lối «Xem bản tin». Khi đang giao dịch, chỉ hiện phản hồi của giao dịch đang mở; đơn mới/lên cấp về chấm Sổ và nhật ký. Dành riêng dải đặt giờ và lời kể, không cho thẻ khách lấn vào. Nghiệm thu bằng chính bố cục 03: trong hai giây chỉ đúng việc làm được, không phải đọc ba dải chữ trước. |
| **P1 · U1-02** | 17, 13:38 và 17b, 13:41, cặp màn hẹp được QA ghi là 412 px. | Khi đóng, biển «Lái buôn còn 2 giờ» chạm mép trái, mất phần đầu có hình thuyền. Khi mở, thẻ nằm ngay trên sườn đảo, che phần lớn nửa dưới bên phải và cắt ngang câu kể; ba hàng lệnh đều khóa nhưng vẫn chiếm chừng ấy chỗ. Giữ đủ biểu tượng và nhãn cách biên ít nhất 12 px; gần mép thì đổi hướng nhãn. Mở giao dịch thành phiếu kéo từ đáy, ban đầu tối đa 45% chiều cao, có cuộn trong phiếu và nút đóng luôn thấy. Khi phiếu mở, thu gọn lời kể thay vì để lộ nửa câu; giữ Tomori và tâm đảo phía trên. Đích chạm 44 px, hình bên trong không cần to tương ứng. |
| **P1 · U1-03** | 03, 08:12, dải kho góc trái: củi là một nét ngang ngắn cạnh 13/18, trứng gần như một vòng rỗng; góc phải có cặp chấm/vòng khó đoán. 14, 11:20; 15, 12:31; 16, 12:43: dấu thuyền, hạc và rương đều phải dựa nhiều vào chữ. | Vẽ lại **cả bộ**, không chỉ tô màu nét cũ. Một lưới SVG 24 px, vùng hình 20 px, nét chính 1,75–2 px, đầu nét tròn, tối đa một nét trong ở bản 16 px. Củi = hai khúc lệch đầu cắt; trứng = dáng quả lê cụt không viền trong; hạt = hạt nứt có mầm; thuốc = cổ chai + nút; món nấu = bát có quai; cá = thân liền đuôi chẻ. Cho xu một lỗ dập, tinh thể một mặt cắt. Lấy **buồm tam giác, cổ hạc gấp, nắp rương cong** từ chính ba vật trong ảnh 14–16; đừng dùng chung hình phong bì cho hạc và đơn. Cùng họ nét ấy cho bí, cấp đảo, vòm, tháp, khách, Sổ, nhật ký, máy quay, cài đặt, trợ giúp. Sổ có gáy và dấu chân Nao; nhật ký có thẻ đánh dấu. Thử bảng icon ở 16/20/24 px, một màu, không nhãn; cần phân biệt được từng cặp trước khi thêm màu. Các icon không xuất hiện trong I3 là yêu cầu vòng sau, không phải lỗi đã thấy. |
| **P2 · U1-04** | 01 và 05, 08:34, năm tab và thẻ đơn; 11, 10:40, Sổ cuộn đến «Kệ đồ lạ · 2/20». | Kính rừng giúp chữ nổi nhưng từ tab đến kệ đều là những dòng trên cùng một mặt tối. «Thiếu 2 thuốc» bị kể lại, còn La bàn mây và Lông vũ xanh chỉ là hai dòng chữ: đọc được giá mà chưa thấy niềm vui sưu tầm. Giữ kính `#14201f` ở HUD nhỏ; cho trang Sổ màu giấy `#e4d8bf`, mực `#392d24`, gáy vải nâu và **một** dấu chân ở đầu trang. Tab là thẻ giấy, tab chọn có mép hổ phách `#e9b872`. Mỗi đơn còn ba phần: hình món + số có/cần, thưởng, nút; lý do thiếu viết một lần ngay cạnh nút. Kệ có hai ô minh họa đã nhận + số 2/20, không trải 18 ô trống. Tiêu đề Literata 18–20 px, nhãn Be Vietnam Pro 14–16 px, hàng chữ đủ cao để dấu tiếng Việt không chạm nhau; bo 3 px, không viền gỗ dày. |
| **P2 · U1-05** | 03–04, 08:12/08:30, bán củi và thiếu xu; 06, 08:40, mua La bàn; 09–10, 10:15/10:18, đổi Lông vũ; 02, 08:18, mở rương. | «Còn thiếu 32 xu» và nút «Đổi» là hai cách chỉ dẫn tốt. Sau giao dịch, tin trên đầu màn hình và chữ bay trên cảnh lại nói cùng một việc; ở 10 chữ bay nhạt trên lá vàng. Cho kết quả xuất hiện **tại nơi đổi**: dấu lông vũ + «Đã nhận Lông vũ xanh» trên phiếu nhỏ nền đặc; trong Sổ cập nhật ô sưu tầm. Khi bán, đặt «8 củi → 16 xu» ngay trên nút, lý do khóa ở ngay hàng mua. Dùng hổ phách cho hành động chính hoặc chấm báo, tím chỉ cho tinh thể; không buộc người chơi phân biệt nhờ màu. Mục tiêu chữ thường tương phản ít nhất 4,5:1 ở nền bất lợi nhất; đây là đích kiểm, không phải số đã đo từ JPG. |
| **P2 · U1-06** | 07a, 08:57: «còn 1 phút»; 07c, 09:20: khách rời; 08a–08c: báo hạc đến, vào khung từ trái rồi đậu. 12–13, 12:12/12:18: cùng dấu lái buôn ở Thấp/Cao. | Nhãn tối cùng hình chữ nhật cho mọi khách và mọi giai đoạn; ở 08b nó chạm mép trước khi hạc dễ nhận ra. Giữ tên + thời gian bình thản như 07a, không thêm đỏ đếm ngược. Làm biển gỗ nhỏ có đầu chỉ vào vật; icon khách 20–24 px, tên chính 14 px, giờ phụ 12–13 px. Khi khách ngoài biên, dùng huy hiệu sát biên trỏ hướng; khi vào hẳn mới trải nhãn. Kiểm nền trời sáng như 14 và lá dày như 15 ở cả Thấp/Cao. |
| **P3 · U1-07** | 12–13, hàng tốc độ cạnh đồng hồ và cụm nút máy quay góc đối diện; 17, 13:38, cụm tiện ích xuống hai hàng. | Giữ đồng hồ serif và dấu chọn 1× kín đáo. Gộp tốc độ thành một dải có bốn nấc; trạng thái chọn có gạch chân 2 px, không tô vàng cả nút. Màn hẹp ưu tiên «Sổ của Nao», gom góc máy và tiện ích dưới một nút phụ có tên. Bảng hiệu năng không mở trong ảnh: chưa chấm; vòng sau cần ảnh bảng mở, sử dụng cùng chữ số và khoảng cách với HUD, không giành vị trí của nút Sổ. |

## C1 — Tomori, không thay cô ấy bằng một nhân vật khác

| Mức | Ảnh, chỗ nhìn | Vấn đề → thay đổi đề nghị |
|---|---|---|
| **P1 · C1-01** | B10 `round-high` và `round-low`, hàng AFTER: nhìn thẳng thấy túi qua nét may mảnh trên tạp dề kem; quay hông/lưng thì mảng váy chàm, tóc và mũ chiếm gần hết dáng. | Hiện tại đọc là **phù thủy mặc váy dài**, chưa đọc là **người làm vườn**. Không thêm họa tiết tí hon: biến tạp dề sẵn có thành yếm vải lanh xanh xô thơm `#788563` trên áo yến mạch `#d9c7a5`; hai dây vòng qua hông, buộc nơ lệch để vẫn thấy từ sau. Một túi dụng cụ màu đất `#98604a`, rộng khoảng một phần ba thân trước, miệng túi sáng và nhô khỏi hông một chút. Xắn tay tới giữa cẳng tay; thu gấu tới giữa bắp chân để lộ cổ ủng nâu `#674936`. Giữ tóc, nét mặt, chóp mũ, đường viền ấm. **Đích:** nhận ra mũ + yếm hoặc túi ở góc mặc định khoảng 67 đơn vị, không cần ánh đầu đũa hay nhãn tên. B10 không có khung toàn đảo ở đúng cự ly để xác nhận điều này. |
| **P2 · C1-02** | B10 `close-high` và `close-low`, hàng AFTER: ở góc ngồi phía trước, vành tím chắn vùng mắt, vạt kem phủ lên một mảng váy chàm rất lớn; ở góc ngoài cùng bên phải tóc lẫn với gỗ sẫm. | Giữ bề rộng vành, nâng nhẹ mép trước khoảng 10–15° thay vì thu nhỏ cả mũ. Giữ nỉ chàm `#49405a`, đổi dải mũ thành vải đất nung `#a76b4e` đủ rộng để đọc được ở góc nghiêng. Cách tách tóc khỏi gỗ là một cạnh sáng kem dịu `#e2d2c0`, không là hào quang. Chụp lại ảnh ngồi từ ngang mắt, không qua cột: hai ô sát phải có vật tiền cảnh che nên **không** dùng để kết luận mặt hỏng, tóc xuyên áo hay model lỗi. |
| **P2 · C1-03** | B10 `round-low`, hàng AFTER góc trước: túi gần đồng sắc với vạt, tay áo dài che cổ tay; `round-high` góc nghiêng: tóc có lọn và mũ có vân rõ hơn công dụng của quần áo. | Ưu tiên ba chất đọc được bằng mảng lớn: nỉ mờ ở mũ, lanh sáng hơn ở yếm, da sẫm ở túi/ủng. Một nếp gấp lớn ở khuỷu, một đường chỉ sáng ở miệng túi là đủ; không tăng lưới chỉ để thêu vân. Các mùa đổi khăn, dải mũ hoặc miếng vá; giữ tương phản áo–yếm và hình túi ở cả bốn mùa. Ảnh chưa chứng minh được chuyển mùa, hoạt cảnh hay chi phí dựng. |

## Đối chiếu bảy tiêu chí ảnh của art bible §8

| Tiêu chí | Kết quả mốc trước | Căn cứ và giới hạn |
|---|---|---|
| a · Tiêu điểm dưới 1 giây | **FAIL** | I3–03 có nhiều khối chữ tranh nhau với điểm giao dịch; ở góc rộng đóng thẻ 12–13, đảo vẫn nổi rõ. |
| b · Màu theo giờ/mùa | **NOT JUDGED** | I3 có buổi sáng/trưa mùa thu; không đủ đêm, thời tiết và bốn mùa để duyệt. |
| c · Chất thủ công cổ tích | **FAIL** trong phạm vi U1 | Vân mũ, vải, tóc đã hợp cảnh; Sổ và kệ ở 05/11 vẫn giống bảng danh mục hơn sổ tay của mèo quản gia. Không chấm lại kiến trúc đảo. |
| d · Nhân vật và sinh vật nổi rõ | **NOT JUDGED** toàn tiêu chí | Tomori dễ nhận diện ở góc xoay cận, khó đọc nghề từ lưng. Thiếu ảnh C1 trung/xa có kiểm soát; không dùng ảnh khách I3 để chấm model B10. |
| e · Mép/đáy đảo | **NOT JUDGED** | Không thuộc thay đổi C1/U1. |
| f · Hiệu ứng/DOF | **NOT JUDGED** | Không có chuỗi thử hiệu ứng; việc cột chắn máy ở ảnh cận không chứng minh lỗi DOF. |
| g · UI gọn, rõ trên cảnh | **FAIL** | 03 và 17b che lời kể; 17 mất đầu biển. Không quy lỗi cho riêng màu kính: ở 12–13 biển tối đọc được trên cả hai nền. |

**Bằng chứng cần cho lần chấm «sau».** U1 đặt lại đúng ba tình huống: quay về khi có hàng chờ thu (01); lái buôn thiếu 32 xu nhưng bán được 8 củi (03); cùng một khách ở màn 412 px, đóng rồi mở (17/17b). Thêm trang icon ở kích thước thật trên nền sáng/tối, Sổ với kệ 2/20 và bảng hiệu năng mở. C1 chụp cùng nhân vật, cự ly, tư thế và ánh sáng trước/sau: trước–nghiêng–lưng, đứng làm vườn và ngồi; một khung toàn đảo ở khoảng 67 đơn vị, cả Thấp/Cao. Chọn góc không có cột chắn, có một ảnh trên nền hàng rào tối. Số tam giác, lượt vẽ và hoạt cảnh cần bằng chứng riêng, không suy từ ảnh này.

VERDICT: FAIL

- **P1 · U1-01:** Thu gọn bản tin, Sổ và thông báo cạnh tranh; hành động có ích phải đọc được trước và không che lời kể.
- **P1 · U1-02:** Ở màn 412 px phải thấy trọn dấu khách; mở giao dịch vẫn thấy tâm đảo và không cắt ngang câu kể.
- **P1 · U1-03:** Vẽ lại bộ icon đồng nhất, phân biệt kho, khách và điều khiển bằng hình ngay ở 16–24 px, không phụ thuộc màu hay nhãn.
- **P1 · C1-01:** Làm rõ nghề làm vườn bằng dáng yếm, túi, tay xắn và ủng; giữ nhận diện Tomori và chứng minh đọc được cả từ hông/lưng lẫn góc toàn đảo.
