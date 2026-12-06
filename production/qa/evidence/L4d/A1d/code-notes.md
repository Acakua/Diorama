# A1d · bàn giao cho phiên trang U1i

- Không sửa trang chính. `loadUnder()` đã lấy ngưỡng từ `F.bands`, cộng các range liên tiếp trong cùng LOD và dùng L2 cho lượt bóng. Không thêm hook deep hay mesh thứ hai.
- `loadSoft()` đã nhận đúng tên và material; thay hình không cần đổi shader, texture, trạng thái ngủ hoặc bộ điều khiển LOD. Bóng tiếp xúc từ dáng gối phải kiểm ở Thấp (không SSAO); không giả định thêm vertex AO vào glTF sẽ được material của trang đọc.
- Cả hai bundle đã được thay ở thư mục gốc sau QA. Khi phát hành, U1i cần đổi `ASSET_V` sang khóa mới của đợt phát hành để trình duyệt dùng cache cũ không trộn trang và asset. A1d không chỉnh trang.
- Khung đối chứng dưới ngược nắng cho thấy một lớp sáng phủ lên nhiều lớp đá. Dáng hốc và màu tường lùi là phần asset có thể sửa. Nếu AFTER vẫn có màn bạc, hãy so một cặp bật/tắt riêng halo/shaft **trên bản QA** để xác định nguồn; không giảm đèn mặt trời toàn đảo hoặc độ sáng tinh thể đêm để giấu lỗi. Chưa xác định nguyên nhân từ ảnh tĩnh.
