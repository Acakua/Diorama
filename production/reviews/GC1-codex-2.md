### C1: Hạc giấy vẫn khó thấy — **AGREE**

HEAD vẫn đặt hạc ở `scale.setScalar(1.5)` và kết thúc chuyến bay sau 3 giây trong `Orders.stepCrane`. Báo cáo PT-GD1-R2 ghi người chơi gửi ba đơn nhưng chỉ thấy “chấm trắng nhỏ”; brief GD1-R8 đưa ra một phạm vi sửa cụ thể phù hợp với lỗi này. Đưa R8 lên ngay sau GD2-P1 là hợp lý cho ưu tiên core loop và phản hồi Immediate/Post.

### C2: Lên cấp dồn lựa chọn — **AGREE**

Báo cáo PT-GD1-R2 ghi người chơi “hơi choáng vì nhiều thứ cùng lúc” ở cấp 2; ảnh `16-15-gui-don-crane.jpg` xác nhận toast lên cấp xuất hiện cạnh HUD đêm và ledger. Code trong `Grow.open()` trả về dự án kế tiếp của từng khu khi đủ cấp, còn bảng xây dựng hiển thị danh sách đó. Giới hạn mặc định hai dòng, gom phần còn lại dưới một dòng mở rộng, và giữ dấu “mới” đến khi xem thẻ là thay đổi cách trình bày, không đổi luật mở khóa. Chờ toast lên cấp và bạn mới đến bình minh cũng phù hợp với việc tránh chồng nội dung HUD đêm. GD2-N1 được nhận vào hàng đợi trong GD2-defense-1; GD2-U1 chưa có trong `production/briefs/`, nên các chi tiết của nó hiện mới được nêu trong defense.

**Điểm tốt cần giữ**

- Linh có lịch sinh hoạt và những phản ứng riêng với công trình; người chơi nói muốn quay lại vì các chi tiết đó.
- Gửi đơn vẫn là lựa chọn kinh tế thật giữa bán củi và giữ củi để xây dựng.
- Đêm thua không phạt người chơi, hỗ trợ trụ cột Serenity.
- Các công trình thay đổi đảo nhìn thấy được; đảo phát triển là chuẩn hình ảnh cần giữ.

OPEN BLOCKER: 0
OPEN MAJOR: 0
OPEN MINOR: 0
VERDICT: ROUND OK