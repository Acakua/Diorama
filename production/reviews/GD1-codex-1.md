## Vấn đề người chơi gặp trước tiên

### C1: Xây xong, camera vẫn lao sát công trình và có thể che mất phần thưởng
- Severity: MAJOR
- Pillar / priority: Growth / core loop
- Evidence: `production/qa/playtests/PT-GD1-R1.md`, phần lỗi 1: camera vào tán cây sau khi dựng Đồng cỏ, rồi vào trong nhà sau khi dựng Nhà gỗ; người chơi mất khoảng hai giờ đảo để lấy lại góc nhìn. Trong [dao-coi-nuoc.html](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3064), `Grow.view(z)` vẫn dùng khoảng cách 11–16 và chỉ xoay camera theo hướng nhìn hiện tại. Brief R5 mô tả rõ cách đặt góc và khoảng cách mới, nhưng chưa được thực hiện.
- Why it matters for the player: Người chơi không thấy công trình mới xuất hiện trọn vẹn, rồi bị mất góc nhìn toàn đảo—đúng lúc game cần cho họ thấy tiến triển.
- Smallest fix: Thực hiện brief R5: đặt góc nhìn có khung ổn định cho từng khu, kiểm tra tránh tán cây/mặt đất, rồi trả camera về góc đã lưu sau reveal nếu người chơi chưa tương tác.

### C2: Việc Linh chờ sang ngày mai không cho biết lý do, khiến đơn hàng bị lỡ
- Severity: MAJOR
- Pillar / priority: Growth / core loop
- Evidence: `production/qa/playtests/PT-GD1-R1.md`, lỗi 3: ngày 2 lúc 12:33, hai thẻ “Pha thuốc” hiện “để mai” dù các khung giờ 12:45 và 14:30 còn phía trước; đơn 36 xu bị lỡ. Code xác nhận `Mun.fits` từ chối cả khi việc đó trùng lịch Linh (`own===a`) và khi lịch là một trong các việc `KEEP`; [Mun.state](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3749) chỉ trả trạng thái chung “để mai”.
- Why it matters for the player: Người chơi không biết vì sao không thể giao việc, cũng không biết liệu Linh còn kịp làm đơn đang chờ hay không.
- Smallest fix: Thực hiện phần brief R6 về việc gộp việc trùng lịch của Linh vào task và hiện lý do chờ theo thứ tự đã nêu trong brief.

### C3: Nhật ký và hoạt động vẫn nhắc tới nơi hoặc vật chưa được mở
- Severity: MAJOR
- Pillar / priority: Belonging / Linh
- Evidence: [ACT.lunch](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:2564) luôn nói canh bí và về nhà dù không có vườn/nhà. [Mun.step](/C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html:3724) tạo câu bắt đầu task từ `ACT[t.a].go`, nên “Pha thuốc” vẫn nhắc tháp khi Linh pha ở lều trại. Playtest ghi thêm nhật ký “ngắm vườn” khi chưa có vườn và sự kiện Mandrake bỏ nhà dù chưa có vườn.
- Why it matters for the player: Những chi tiết này làm hỏng cảm giác Linh đang sống trên chính hòn đảo người chơi xây, nhất là ở giai đoạn đầu khi phần lớn địa điểm chưa tồn tại.
- Smallest fix: Thực hiện phần brief R6 về văn bản theo tier, đổi câu bắt đầu việc theo `fitAct`, và chỉ chọn sự kiện khi địa điểm tương ứng đã được xây.

### C4: Nền khu đất nhà có cỏ trước và sau round R4, ảnh hiện không chứng minh thay đổi
- Severity: MINOR
- Pillar / priority: Visual cohesion
- Evidence: Ảnh `12-R4-before-tier0.jpg` và `13-R4-after-tier0.jpg` cho thấy khu đất nhà đều là cỏ; ảnh trước/sau tier 3 cũng gần như không đổi. Trong code, shader mới nhân trọng số đất khu nhà với `uHouseOn`, nên thay đổi thực sự xuất hiện ở tier 0 khi build house-tier 1. Ảnh tier 0 không cho thấy phần thưởng đó đã xảy ra; hai ảnh overview tier 3 cũng không làm rõ việc giữ nguyên diện mạo cũ.
- Why it matters for the player: Tiêu chí R4 là làm khu đất trống thành cỏ để lều trại trở thành tiêu điểm. Ảnh mới không xác nhận thay đổi này; ở tier 0, cảnh trông như đã vậy từ trước.
- Smallest fix: Chụp trước/sau ngay tại thời điểm xây Nhà gỗ: ảnh tier 0 trước khi xây và ảnh sau khi xây, cùng góc camera.

## Những điểm tốt cần giữ

- R1 sửa được lỗi pha thuốc ở trại; báo cáo chơi thử xác nhận Linh làm đủ hai chai để gửi đơn đầu tiên.
- Mỗi công trình bậc 1 có dòng “Mở ra” nêu hoạt động hoặc nội dung được mở, giúp lựa chọn xây dựng dễ hiểu hơn.
- R2 cho Linh đi xem công trình và ghi lời nhận xét riêng; ảnh R2 cho thấy cô đang ở cạnh khu vườn mới.
- R3 đưa sổ sang một bên khi reveal và cho hạc giấy bay khi gửi đơn; đây là các phản hồi hợp chủ đề và làm rõ hành động.
- Các lượt R1–R4 giữ thay đổi trong một trang HTML; nhà tier 0 dùng cỏ thay vì mảng đất trống.

## Brief R5 và R6

R5 nhắm đúng lỗi camera được báo cáo. R6 cũng nhắm đúng các vấn đề về task và văn bản; code hiện tại xác nhận các nguyên nhân nêu trong brief còn tồn tại. Cả hai nên được xem là việc cần hoàn thành trước khi kết luận vòng GD1 đã cải thiện trọn vẹn 30 phút đầu.

## Đánh giá R1–R4

R1–R3 cải thiện rõ việc hiểu công trình mở gì, phản hồi xây dựng và khoảnh khắc gửi hàng. R2 có thêm một hành vi gắn Linh với công trình. Tuy nhiên, báo cáo PT-GD1-R1 được chạy sau R1, nên nó chưa chứng minh toàn bộ trải nghiệm sau R2–R4; các ảnh mới hỗ trợ một phần, còn lỗi camera và văn bản chưa đúng theo đảo vẫn mở. R4 có sửa shader trong code, nhưng ảnh tier 0 trước/sau không thể hiện thay đổi.

OPEN BLOCKER: 0
OPEN MAJOR: 3
OPEN MINOR: 1
VERDICT: CONTINUE