# L4c — đáy đảo chỉ vẽ khi thấy được; đảo xa thành ảnh tĩnh dựng bằng Blender

Kế hoạch `production/plans/P-lowend.md`. Đọc trước hai skill trong `tools/orchestra/vector-skills/`.
Chủ dự án yêu cầu: "các đảo phía xa không sử dụng thì có thể để là ảnh tĩnh", và mọi thứ phải đẹp.

## 1. Đáy đảo (mọi mức, lời nhất ở Thấp)
Đáy đảo (bát đá, đá dính, rễ, đá trôi; ~48k tam giác, ~35 lượt vẽ ở Thấp) không thấy được khi camera
ở trên mép đảo và nhìn xuống đủ dốc. Ẩn chúng (`visible=false`, không xoá) khi chắc chắn không thấy
được, với vùng đệm để không nhấp nháy khi xoay camera; hiện lại tức thì khi camera hạ thấp. Kiểm chứng
bằng phép thử hình học (ví dụ: mọi điểm của vành đảo che hết phần dưới theo tia nhìn — có thể xấp xỉ
bằng góc nhìn so với mặt phẳng vành và bán kính đảo). Không thay đổi ảnh nào: chụp cặp ảnh cùng góc
(góc thấp nhất người chơi xoay được, góc mặc định, góc rộng) trước/sau, phải y hệt.

## 2. Đảo xa thành ảnh tĩnh (Blender)
Tìm các đảo xa (`deep.isles`/hàm dựng đảo xa). Trong Blender dựng lại chúng **đẹp hơn** (đảo nổi nhỏ có
cỏ, cây, thác nước mảnh, theo art bible), render mỗi đảo thành ảnh RGBA nhỏ (≤ 256×256, nền trong) ở góc
nhìn từ đảo chính, với 2 bộ ánh sáng nếu cần (ngày; đêm có thể tô tối bằng uniform). Trong trang thay hình
học đảo xa bằng thẻ (sprite hoặc plane quay về camera theo trục y), giữ chuyển động trôi nhẹ và sương mù
xa. Ảnh nhúng base64 trong một file `.js` mới (như `dao-soft.js`), tổng ≤ 150 KB. Thời tiết/giờ/mùa
phải hợp: thẻ nhận màu sương/ánh trời qua uniform; mùa đông có thể là ảnh thứ hai nếu đáng.

## Constraints
Không commit. Không đổi Tomori, nhà, cối. Console sạch. Không tạo shader mới khi đổi mức giữa phiên.

## Done when
1. `node tools/orchestra/check-page.mjs` → `0 failed`.
2. `production/qa/evidence/L4c/`: cặp ảnh trước/sau cho đáy đảo (3 góc), ảnh đảo xa trước/sau (góc rộng
   trưa, hoàng hôn, đêm), ảnh render Blender của đảo xa, `perf.md` (perfReport Thấp và Cao trước/sau).
