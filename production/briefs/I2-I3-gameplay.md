# I2 + I3: bản tin sáng, nhặt tinh thể, sửa tháp; khách và đồ lạ (Vector, phiên gameplay)

## Chỗ làm (bắt buộc)
- Làm trong **`C:\Users\Admin\Desktop\diorama-gameplay`** (git worktree, nhánh `gameplay-i2`), **không** làm trong
  `C:\Users\Admin\Desktop\diorama`. Thư mục kia có phiên khác đang sửa `dao-coi-nuoc.html` (vòng B10 tối ưu đồ họa).
- Server riêng: `python -m http.server 8790` trong thư mục này; playtest `PT_PORT=9395`.
- Không commit. Người điều phối sẽ gộp nhánh này với B10.
- Không đụng phần đồ họa/LOD/asset (`dao-*.js`, `blender/`, `loadX`/`xLod`, `drawReport`). Chỉ sửa luật chơi, UI và
  hoạt cảnh nhỏ cần cho luật. Để việc gộp dễ, sửa thành **khối mới** hoặc hàm mới, hạn chế sửa rải rác ở các dòng cũ.
- Không sửa `dao-model-*.js`.

## Đọc trước
- `AGENTS.md`;
- `design/game-brief.md` mục "Phạm vi v3";
- `production/plans/I-ghe-tham.md` (luật, số liệu, mốc, câu hỏi mở);
- `HANDOFF.md` mục 9;
- `design/game-craft.md` (thang bằng chứng §10);
- `production/qa/evidence/I1/notes.md`.

## Luật giữ nguyên
- Không thua, không hạn chót, không điều khiển nhân vật, không mini-game, đêm tự đánh.
- Hàng theo giờ thật.
- Mỗi lần ghé 1–3 phút.

## I2: bản tin sáng sau đêm
1. **Bản tin sáng.**
   - Lần ghé đầu sau một đêm, hiện một thẻ ngắn (3–5 dòng): đêm qua vòm giữ được bao lâu, có gì rơi, tháp có sứt không, Tomori đã làm gì.
   - Đọc xong là tắt, không chặn.
   - Văn phong theo `design/ux` và các thẻ có sẵn.
2. **Tinh thể rơi ở mép đảo.**
   - Sau đêm có 1–4 tinh thể nằm ở mép đảo, dùng dấu trên đảo như I1 (`Pins`).
   - Bấm là nhặt vào kho, có "+1 tinh thể" bay lên.
   - Để lâu không mất, nhưng tối đa một số nhất định.
   - Tinh thể dùng vào việc đã có (nâng trụ phòng thủ, công trình…), không bày thêm tiền tệ mới.
3. **Tháp sứt để sửa.**
   - Đêm mạnh có thể làm sứt một chỗ (trụ hoặc vòm), hiện bằng dấu.
   - Bấm sửa tốn ít củi hoặc thuốc.
   - Không sửa thì chỉ yếu hơn một chút, không thua.
4. **Câu hỏi mở trong kế hoạch.** "Đêm theo ngày đảo hay giờ thật": đề xuất một cách, ghi lý do, làm bản đơn giản nhất không phá I1.

## I3: khách và đồ lạ
- Thỉnh thoảng (khoảng 1 lần mỗi 1–2 lần ghé) có một vị khách (ví dụ thương nhân trên thuyền mây, chim đưa thư, mèo hoang) hoặc một món đồ lạ trôi tới.
- Khách hoặc đồ ở lại vài giờ thật rồi đi.
- Khách mua món đang dư hoặc đổi đồ hiếm. Đây là **chỗ tiêu xu cuối game**: câu hỏi mở "xu dồn lại sau ~28 lần ghé".
- Dùng mô hình và sinh vật có sẵn nếu được. Chỉ dựng hình nhỏ bằng code nếu thật cần, và báo lại để vòng đồ họa sau làm đẹp.

## Kiểm
- Smoke `tools/orchestra/smoke-page.js` phải qua (`fail: []`, `errors: 0`). Thêm mục kiểm cho luật mới nếu được.
- Mô phỏng:
  - `__dao.box.skip(giờ)`;
  - `node tools/orchestra/playtest.mjs away <giờ>` cho các ca vắng 1 giờ, 8 giờ, 2 ngày;
  - save cũ vẫn tải được.
- Ảnh:
  - bản tin sáng;
  - dấu tinh thể và dấu sứt trên đảo;
  - lúc nhặt hoặc sửa;
  - khách đến và đi;
  - mức Thấp và Cao.

Ghi vào `production/qa/evidence/I2/` (`notes.md` + ảnh + số mô phỏng). Báo STATUS khi xong I2, rồi làm tiếp I3 vào `production/qa/evidence/I3/`.

## Hướng chính (người dùng, 2026-12-04)
Gameplay định hướng theo kiểu game nông trại.
