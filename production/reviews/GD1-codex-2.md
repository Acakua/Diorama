## Trả lời từng finding

### C1 — DOWNGRADE xuống MINOR

Mã nguồn đã thêm góc nhìn theo từng khu, kiểm tra vị trí camera với thân cây và mặt đất, lưu góc nhìn trước khi xây rồi tự quay lại sau reveal. Ảnh [17-R5](</C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD1/17-R5-meadow-framed.jpg>) và [19-R5](</C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD1/19-R5-house-framed.jpg>) cho thấy đồng cỏ và nhà hiện rõ; [18-R5](</C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD1/18-R5-back-to-island.jpg>) cho thấy camera đã về góc toàn đảo. Tuy nhiên, bằng chứng này không giải quyết lần camera không quay lại mà defense thừa nhận đã gặp một lần. Lỗi chính đã được sửa; còn lại là khả năng tái diễn chưa được kiểm chứng, nên hạ xuống MINOR và chờ PT-GD1-R2.

### C2 — AGREE

`Mun.fits` không còn từ chối kế hoạch của Linh chỉ vì `own===a`; `state()` trả lý do chờ và giao diện vẫn liệt kê việc đã xong, có bộ đếm việc đang mở. Ảnh [20-R6](</C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD1/20-R6-ledger-full-list.jpg>) xác nhận danh sách vẫn hiện và nút thêm việc báo đã kín sổ. Các điểm cốt lõi của finding đã được xử lý.

### C3 — AGREE

Mã nguồn đổi địa điểm uống trà và câu mở đầu việc theo `fitAct`, chọn canh bí hay canh nấm theo việc đã có vườn, đổi tên thuốc mọc rễ khi chưa có vườn, và lọc một số sự kiện theo địa điểm đã xây. Defense cũng nói rõ chưa rà toàn bộ nhật ký theo mọi tier; hiện tôi chưa có bằng chứng đã kiểm tra xác nhận một lỗi còn mở trong phạm vi finding cũ.

### C4 — AGREE

Ảnh crop [16-R4](</C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD1/16-R4-plot-crop-before-after.jpg>) cho thấy khu đất trống đổi từ nền đất nâu sang cỏ giữa hai trạng thái. Finding này được đóng.

## Finding mới

### C5: Lý do “ngày mai” có thể đổ lỗi nhầm cho việc hết giờ rảnh

- Severity: MINOR
- Pillar / priority: Growth / core loop
- Evidence: `dao-coi-nuoc.html`, `wetDay()` và `Mun.state(t)`. `Mun.fits()` từ chối việc ngoài trời khi dự báo `W.rain` giao với khung giờ, nhưng `wetDay()` chỉ kiểm tra `W.wxWant`. Vì vậy, khi trời mưa theo dự báo tự nhiên (không bị khóa bằng `wxWant`), `state()` có thể hiện “hôm nay hết giờ rảnh” thay vì lý do thời tiết.
- Why it matters for the player: Người chơi nhận được lý do sai cho việc phải chờ, đúng vào loại tình huống mà R6 định giải thích rõ.
- Smallest fix: Cho `state()` xét dự báo `W.rain` của ngày khi xác định việc ngoài trời bị hoãn vì thời tiết.

## Những điểm tốt cần giữ

- Góc camera reveal mới cho thấy công trình và có đường quay lại đảo.
- Sổ việc giữ lại các dòng đã xong và nêu lý do chờ.
- Câu chữ về trà, bữa trưa và thuốc thích ứng theo nơi đã xây.
- Ảnh crop R4 chứng minh khu đất trống đã đổi sang cỏ.

OPEN BLOCKER: 0
OPEN MAJOR: 0
OPEN MINOR: 2
VERDICT: ROUND OK