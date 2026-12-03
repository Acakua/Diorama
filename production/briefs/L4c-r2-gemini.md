# L4c vòng 2: sửa đảo xa theo Gemini (Vector)

Đọc trước: `production/briefs/L4c-underside-farisles.md`, `production/qa/evidence/L4c/perf.md`,
`tools/orchestra/vector-skills/blender-stylized-diorama.md`.

Phần đáy đảo (underCull) đã duyệt: ảnh trước/sau giống nhau, giữ nguyên, không sửa.

Gemini chấm đảo xa vòng 1: FAIL (không có P0). Hình khối 5 đảo, viền cắt alpha, màu thu và hướng sáng ban ngày
được khen; giữ nguyên những thứ đó. Cần sửa:

## P1
1. **Thác nước** (`after-far-wide-22.jpg`, `after-far-wide-18.jpg`):
   - Lúc 18h và 22h thác vẫn là vạch trắng/xanh sáng giữa trời tối. Thác phải tối theo giờ như phần đá
     (tia lấp lánh `m.b` cũng nhân với ánh sáng giờ, và rất nhỏ vào ban đêm).
   - Dáng thác thẳng như sợi dây. Trong Blender: uốn cong nhẹ ở mép bờ, rộng hơn một chút, và mờ dần về phía
     chân thác (alpha giảm dần) thay vì dải trắng đặc.
2. **Mùa đông** (`after-far-wide-12-winter.jpg`):
   - Tán lá rậm bị tẩy xám bệt, đáy đá cũng bị tẩy nhạt chìm vào trời.
   - Cách sửa: tán tròn mùa đông phải trụi hoặc thưa (đảo chính rụng lá). Ví dụ thêm một ảnh mùa đông trong cùng
     atlas, hoặc một kênh mask để ẩn tán lá tròn và hiện cành. Thông giữ màu tối, có tuyết ở mặt trên.
   - Tuyết chỉ phủ mặt trên (cỏ, mái, tán thông), **không** phủ đáy đá. Đáy đá giữ tông đất sẫm.

## P2
3. **18h:** đáy đảo bị phủ vàng-cam đều, mất khối sáng tối. Giữ vùng râm của đáy đá sẫm hơn trước khi cộng sương.
4. **Mùa xuân:** xuân và hè gần như giống hệt. Phải thấy rõ chấm hoa hồng `#f4a6c2` trên vài tán vào mùa xuân
   (uniform `uBloom` đã có, nhưng ảnh không thấy).
   - Đèn cửa sổ ở đảo có nhà/tháp phải thấy được lúc 18h–22h, ấm `#ffb35c`. Kiểm tra các ô đèn có thật nằm
     trên cửa sổ của ảnh và có sáng không.
5. **Thêm góc chụp:** 1–2 góc xoay ngang hoặc góc thấp để chứng minh thẻ không lộ phẳng khi xoay camera.

## Xong khi
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` báo `0 failed`.
- Ảnh mới trong `production/qa/evidence/L4c/` với tiền tố `r2-`, gồm:
  - 12h, 18h, 22h (mùa thu);
  - 12h mùa xuân, mùa hè, mùa đông;
  - 22h có đèn cửa sổ;
  - 1–2 góc xoay.
  - Mỗi ảnh chụp cùng góc rộng `[-41.5,37.5,46.2] -> [0,1.5,0]` trừ các ảnh góc xoay.
  - Render Blender mới: `r2-blender-far-isles.jpg`.
- `dao-far.js` vẫn ≤ 150 KB.
- Ghi vào cuối `production/qa/evidence/L4c/perf.md` một mục "Vòng 2": đã đổi gì, kích thước file, và những gì chưa kiểm.
- Tự chấm theo art bible mục 8 trước khi báo xong. Báo cáo theo khối STATUS trong `AGENTS.md`.
