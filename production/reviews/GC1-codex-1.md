## Vấn đề quan trọng nhất

### C1: Hạc giấy vẫn khó thấy nên gửi đơn thiếu khoảnh khắc thưởng

- **Severity:** MAJOR
- **Pillar / priority:** Growth; ưu tiên core loop.
- **Lens:** intuition audit mục 6–7 (Immediate/Post), fun-review (phản hồi của hành động), calm-game Peak-End.
- **Evidence:** Trong PT-GD1-R2, người chơi gửi ba đơn và vẫn chỉ thấy “chấm trắng nhỏ”; ảnh [37-37-send-crane-day.jpg](/C:/Users/Admin/Desktop/diorama/.orchestra/playtest/PT-GD1-R2/37-37-send-crane-day.jpg) và ảnh sau 5 giây cho thấy hạc nhỏ trên đảo, khó phân biệt với nền trời. HEAD vẫn dùng `scale.setScalar(1.5)` và thời gian bay 3 giây trong [`dao-coi-nuoc.html:3815`](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3815).
- **Vì sao ảnh hưởng người chơi:** Gửi đơn là một hành động chủ chốt của vòng kiếm xu, nhưng phản hồi hình ảnh không xác nhận rõ rằng đơn đã rời đảo. Điều này làm yếu cả cảm giác tiến triển lẫn điểm nhấn của phiên chơi.
- **Bản sửa nhỏ nhất:** Làm hạc lớn và dễ đọc hơn, cho nó bay qua vùng trời trống đủ lâu, đồng thời để ledger nhường chỗ trong lúc bay. Brief GD1-R8 đã mô tả hướng sửa.
- **Level / cost / priority:** Signifier; thấp–vừa; **P1**. Đây là GD2 C5 đã được chấp nhận, nhưng GC1 nâng mức ưu tiên: lỗi Immediate/Post vẫn lặp lại qua ba lần gửi.

### C2: Lên cấp làm lựa chọn mở ra dồn thành một đợt

- **Severity:** MAJOR
- **Pillar / priority:** Growth và Discovery; ưu tiên meaningful progression.
- **Lens:** intuition audit mục 3 và 9 (số điều mới cùng lúc, lệ thuộc giải thích), tutorial-review (thời điểm dạy), feedback-loop-review (vòng tiến triển).
- **Evidence:** PT-GD1-R2 ghi người chơi “hơi choáng vì nhiều thứ cùng lúc” khi lên cấp 2: bạn mới, đơn mới và các lựa chọn xây dựng. Ảnh [16-15-gui-don-crane.jpg](/C:/Users/Admin/Desktop/diorama/.orchestra/playtest/PT-GD1-R2/16-15-gui-don-crane.jpg) cho thấy toast lên cấp xuất hiện cùng HUD đêm và ledger. Trong code, `Grow.open()` đưa vào danh sách mọi dự án có thể xây ở cấp hiện tại ([`dao-coi-nuoc.html:3045`](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3045)); bảng xây dựng hiển thị danh sách đó tại [`dao-coi-nuoc.html:3854`](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3854).
- **Vì sao ảnh hưởng người chơi:** Người chơi khó nhận ra lựa chọn nào mở hành động mới và nên làm gì tiếp theo. Điểm cấp tăng theo nhiều nguồn, nên một lần lên cấp có thể gom nhiều phần thưởng và lựa chọn không cùng nhịp.
- **Bản sửa nhỏ nhất:** Chỉ đưa dự án kế tiếp vào danh sách khi dự án trước của khu vực đã xây hoặc dự án đó mở hoạt động mới; gom các nâng cấp còn lại dưới một dòng. Giữ nguyên các mở khóa trong hệ thống, chỉ phân lớp cách giới thiệu chúng.
- **Level / cost / priority:** Signifier; vừa; **P1**. Đây là GD2 C2 đã được chấp nhận một phần ở mức MINOR; GC1 nâng ưu tiên vì playtest xác nhận quá tải và audit mục 3 chạm trực tiếp khả năng hiểu tiến triển.

## Kiểm tra các phản hồi đã chấp nhận

Đã đối chiếu GD2 C1, C2, C3, C5, C6, C7 và C8; cùng UI1 C1, C2, C9. C1 về thời lượng đêm và C7 về lý do chờ chưa được nêu lại: R7b đã sửa lý do chờ trong code, còn việc tua đêm đã được nhận vào kế hoạch GD2-N1. C6 về hướng dẫn tìm nguyên liệu đã có gợi ý trên thẻ đơn trong HEAD. C8 đã sửa các dòng cụ thể được báo cáo trong R6/R7. Các C2 và C5 được nêu ở trên vì GC1 cung cấp căn cứ để đổi mức ưu tiên của chúng.

## Kiểm toán trực giác

**10/10 mục đã đánh giá; 12/20.** Điểm này phản ánh trải nghiệm được ghi nhận trong hai playtest, có hiệu chỉnh bằng code HEAD cho các lỗi đã sửa. PT-GD1-R1 chạy sau R1; PT-GD1-R2 ghi rõ không kiểm tra commit. Vì vậy, ảnh và lời kể trong hai báo cáo không chứng minh rằng mọi sửa đổi sau đó đã được thấy trong một lượt chơi mới.

| # | Điểm | Lý do |
|---|---:|---|
| 1. 30 giây đầu | 1/2 | Người chơi hiểu mình là Mun qua phần mở đầu, nhưng R1 ghi hướng dẫn hơi dài và nút xác nhận chưa nổi bật. |
| 2. Affordance sai | 1/2 | Xây dựng và thao tác camera trở nên dễ hiểu hơn trong R2; nhưng ba lần gửi đơn vẫn không làm hạc giấy đọc rõ được. |
| 3. Số điều mới cùng lúc | 1/2 | Người chơi R2 nói choáng khi lên cấp 2; cấp mở nhiều dự án cùng bạn mới và đơn mới. |
| 4. Mapping tự nhiên | 1/2 | Nhờ Linh làm việc và gửi hàng có kết quả trực tiếp, nhưng một số thao tác vẫn phụ thuộc đọc ledger và điều khiển camera. |
| 5. Pre-feedback | 1/2 | Thẻ việc báo lý do chờ như mưa hoặc hết giờ; nhưng sự kiện và một số giới hạn của lịch chưa phải lúc nào cũng được báo trước đủ rõ. |
| 6. Immediate feedback | 1/2 | Xếp việc và xây dựng có phản hồi UI; hạc giấy sau khi gửi đơn là trường hợp yếu đã nêu ở C1. |
| 7. Post-feedback | 1/2 | Linh ngắm công trình và ghi nhật ký tạo hậu quả dễ cảm nhận; hiệu ứng gửi đơn còn mờ, và toast lên cấp có thể chen vào cảnh khác. |
| 8. Coupling và chiều sâu lựa chọn | 2/2 | Có lựa chọn thật giữa giữ củi để xây và bán để lấy xu; người chơi chủ động chọn mục tiêu xây nhà. |
| 9. Lệ thuộc giải thích | 1/2 | Hướng dẫn ban đầu giúp định vị vai trò, nhưng R2 phải thử việc Pha thuốc mới biết cách tạo nguyên liệu cho đơn. R7 thêm hướng dẫn này vào thẻ đơn. |
| 10. Đọc được thất bại | 2/2 | Code HEAD phân biệt chờ vì hẹn, mưa, lịch đã kín hoặc hết giờ; thẻ đơn cũng chỉ việc nào tạo ra hàng còn thiếu. |

**Giới hạn chứng cứ:** Chưa có playtest bình thường sau các sửa đổi R7/R7b trong dữ liệu được cung cấp. Báo cáo R7b dùng giờ và danh sách việc được chèn trực tiếp; nó xác nhận câu trạng thái, không chứng minh toàn bộ hành trình chơi. Ảnh R2 là bằng chứng cho các hành động trong lượt chơi đó, nhưng không chứng minh trạng thái hiện tại sau HEAD.

## Hai nguyên nhân gốc

1. **Phản hồi tiến triển dựa nhiều vào ledger/toast hơn là một khoảnh khắc nhìn thấy được.** Điều này nối điểm thấp ở mục 6–7 với việc hạc khó nhận ra; thêm chữ sẽ không khắc phục tốt bằng làm hình ảnh hành động rõ hơn.
2. **Nhịp mở khóa gom nội dung theo điểm cấp, thay vì theo quyết định người chơi vừa làm.** Điều này nối mục 3 và 9: danh sách dài lên cùng lúc khiến người chơi khó biết mở khóa nào đổi cách chơi và bước kế tiếp là gì.

## Những điểm đang hiệu quả, cần giữ

- **Linh có đời sống riêng:** người chơi R2 muốn quay lại vì các hành động nhỏ và nhật ký của cô. Giữ lịch sinh hoạt và phản ứng với công trình.
- **Xây nhà tạo gắn bó:** các khoảnh khắc chuyển vào nhà, treo mũ và chạy nghe tiếng bạn lạ là những đỉnh cảm xúc được người chơi nhắc riêng.
- **Đổi củi lấy xu hoặc giữ củi để xây** tạo lựa chọn kinh tế thật; đừng biến hai nguồn lực này thành phần thưởng tự động, không cần cân nhắc.
- **Đêm không phạt khi thua** hỗ trợ Serenity; giữ tính chất thư thái này khi rút ngắn thời gian chờ.
- **Đảo phát triển nhìn ấm cúng và dễ đọc:** GD1 dùng cảnh đảo phát triển làm chuẩn hình ảnh; giữ ngôi nhà làm điểm nhấn và công trình làm thay đổi khu vực thật.

OPEN BLOCKER: 0
OPEN MAJOR: 2
OPEN MINOR: 0
VERDICT: CONTINUE