# P-lowend — tối ưu cho laptop yếu và làm lại asset bằng Blender

*Mở 2026-12-03. Người dùng: "dùng blender để tạo lại toàn bộ các asset và đồ họa của dự án,
yêu cầu tối ưu lại dự án vì hiện tại tôi hay chơi trên laptop dell precision 3560 và luôn phải
chơi ở mức đồ họa thấp, mà không đạt được kết quả tốt ... loại bớt các công nghệ không cần thiết,
các đảo phía xa không sử dụng thì có thể để là ảnh tĩnh ... lặp đi lặp lại liên tục cho tới khi
sửa và tối ưu hệ thống tốt gấp 100 lần mà không ảnh hưởng tới việc chơi game và chất lượng hình ảnh".*

Vai: **Vector** (app, Claude Fable 5.2) viết code và làm Blender. **Gemini 4 Hydrogen** (agy) chấm
ảnh tới khi hết hạn mức, rồi Vector chấm. **Claude Code** chỉ điều hành: brief, đo, soát, commit.

## Máy đích

Dell Precision 3560: Core i5/i7 thế hệ 11, GPU tích hợp **Intel Iris Xe** (một số bản có thêm
NVIDIA T500 2 GB), màn 1920×1080. Iris Xe yếu hơn GTX 1660 SUPER khoảng 4–5 lần về GPU, CPU
laptop chậm hơn máy bàn. Cần người dùng chạy bench trong trang trên laptop để xác nhận.

## Mốc đo (2026-12-03, máy bàn GTX 1660 SUPER, khung 1024×768, trưa)

| Mức | ms/khung (bench) | Lượt vẽ | Tam giác | GPU cảnh (timer) |
|---|---|---|---|---|
| Thấp | 4,96 | 305 | 494 577 | 4,2–5,9 ms |
| Vừa | 4,94 | 312 | 602 678 | — |
| Cao | 5,58 | 316 | 964 066 | 4,3 ms |
| Tối đa | 5,43 | 315 | 964 064 | — |

Hậu kỳ (AO, DOF, bloom, tia nắng, màu cuối) cộng lại < 0,5 ms GPU: **lượt vẽ cảnh là chỗ nặng**.
CPU logic ~1,1 ms; CPU dựng lệnh cảnh ~3–4 ms.

Kiểm kê cảnh (mức tự động = Cao): 192 mesh hiện, ~862k tam giác.
- Một mesh 327 080 tam giác (mặt đất mức cao), cỏ 76 000 bản × 3 = 228 000, một mesh 45 840,
  bản sao 15 520 × 2 = 31 040; Linh (VRM) ~33k tam giác.
- Vật liệu: 144 MeshStandardMaterial, 6 MeshPhysicalMaterial, 34 ShaderMaterial.
- 77 vật đổ bóng (~152k tam giác trong pass bóng), bóng PCFSoft 2048.
- Render target nửa float (HalfFloat) có MSAA 4× ở mức Cao.

## Mục tiêu đo được

"Gấp 100 lần" không đo thẳng được; dùng các số này, đo trên máy bàn ở **1920×1080** mức Thấp:
1. GPU lượt vẽ cảnh ≤ 1 ms (từ ~5 ms) và tổng GPU khung ≤ 1,5 ms → Iris Xe ước ≤ 8 ms: 60 khung/giây.
2. Lượt vẽ ≤ 120, tam giác ≤ 120k ở Thấp; ≤ 250k ở Cao.
3. CPU khung (logic + dựng lệnh) ≤ 2,5 ms.
4. Hình: Gemini (hoặc Vector) chấm ảnh chuẩn trước/sau ở mức Thấp và Cao, không tụt điểm; người
   dùng nhìn mức Thấp mới thấy đẹp hơn mức Thấp cũ.
5. Chơi: smoke và các hook thử (`__dao.simStart`, `def.simNight`, …) vẫn qua.

## Các vòng

- **L1 – Đo chuẩn:** thêm `__dao.perfReport()` (bench 1080p mỗi mức, GPU từng bước, lượt vẽ,
  tam giác, top mesh) để mọi vòng đo cùng một cách; ảnh chuẩn trước khi sửa.
- **L2 – Đảo xa thành ảnh tĩnh:** Vector dựng đảo xa trong Blender, render thành ảnh nền
  (hoặc thẻ billboard ít lượt vẽ); bỏ hình học đảo xa đang trôi.
- **L3 – Mức Thấp gọn:** mức Thấp bỏ MSAA và render target nửa float, bỏ AO/DOF/tia nắng/bloom
  hoặc gộp vào một pass màu cuối; vật liệu Lambert/toon thay Standard; bóng 1024, vẽ lại thưa hoặc
  nướng sẵn; cỏ thưa + LOD theo khoảng cách; mặt đất lưới nhẹ.
- **L4 – Asset Blender:** Vector làm lại các asset (nhà, cối nước, cây, đá, đồ đạc) low-poly, nướng
  AO/ánh sáng vào màu đỉnh hoặc atlas, gộp theo vật liệu để giảm lượt vẽ; xuất glTF như `dao-soft.js`.
- **L5 – Mức Cao:** áp cùng asset mới, giữ hậu kỳ ở Cao nếu còn đáng giá.
- Mỗi vòng: brief → Vector làm → Claude đo (`perfReport`), chụp, đọc diff, chạy check-page và
  smoke → Gemini chấm → sửa tới khi qua → commit.

## Nhật ký

- 2026-12-03: mốc đo ở trên.
- 2026-12-03 L1: `__dao.perfReport()` (Vector). 1080p: Thấp 319 lượt vẽ / 594k tam giác / cảnh ~3,4–4,4 ms;
  Cao 320 / 1,06M / ~6–7 ms. Hậu kỳ < 0,5 ms mỗi pass; pass cảnh chiếm gần hết.
- 2026-12-03 L3a: mức Thấp vẽ thẳng cảnh → màu cuối (không AO/DOF/bloom). Ảnh gần như y hệt.
- 2026-12-03 L3b: bát trời 240×96 → 120×40 (45,8k → ~9,6k tam giác); Thấp: bóng 1024, PCF thường, vẽ lại 6 lần/giây.
- 2026-12-03 L4a: tán cây Blender (`blender/crowns.py`, `dao-crowns.js` 75 KB) thay quả cầu 80 tam giác;
  mức Thấp tắt 15 520 tấm lá alpha-test. 4 vòng Gemini: 4 → 5 → 6 → **PASS** (r4: thu đẹp hơn tán cũ,
  hạ/xuân ngang). Trong trang: 272 lượt vẽ, ~753k tam giác ở Thấp (tán ~128k/pass); máy 1660 đo
  nhiễu, không thấy khác biệt ms — lợi ích chính là bỏ vẽ chồng alpha trên Iris Xe, cần đo trên laptop.
  Smoke PASS, console sạch, mùa đông cây trơ cành như cũ. Gemini còn gợi ý (P1): hạ mềm pháp tuyến +
  tương phản màu, xuân gom hoa thành cụm, thu thêm 15–20% đỏ thẫm, thân cây sáng hơn lúc 18h.
- 2026-12-03 L4b (2 vòng): mức Thấp 760k → 438k tam giác (góc rộng), bóng 294k → 61k, vật đổ bóng 81 → 22,
  lượt vẽ 328 → 256 (rộng) / 264 → ~200 (iso). Bóng tán = cầu 80 tam giác nắn theo lá; đá/thân cây bản nhẹ ở
  Thấp; tán Thấp 75% lá; cỏ 2 lá rộng hơn 20%; đá trôi gộp instancing (mọi mức). Gemini v1 8→7 FAIL, v2 8/8
  **PASS**. Smoke PASS. Chưa đạt 250k/200; phần còn: tán 101k, đáy đảo 48k, cỏ 46k, đồ vật 41k, Tomori 67k.

## L4c vòng 1 (2026-12-03)
- Đáy đảo (`underCull`): ẩn khi camera không thể thấy. Vector kiểm 880 vị trí camera, 146k tia: 0 điểm lộ.
  Góc nghiêng gần: -7k đến -11k tam giác ở mức Thấp, -25k đến -28k ở mức Cao, khoảng -10 lượt vẽ. Góc rộng không đổi
  (đáy luôn thấy). Ảnh trước/sau giống nhau: duyệt.
- Đảo xa: 5 khối nón (~3 900 tam giác, 5 vật liệu) thành 1 InstancedMesh 5 thẻ dựng trong Blender (`dao-far.js` 64 KB).
  Đẹp hơn rõ (thác, nhà, tháp, cây). Gemini FAIL (không P0): thác sáng vào đêm và thẳng; mùa đông tán rậm bị tẩy xám;
  18h đáy bệt vàng; xuân không thấy hoa. Gửi Vector vòng 2: `production/briefs/L4c-r2-gemini.md`.
- Check-page 0 failed. Chưa đo trên Iris Xe.

## L4c vòng 2 (2026-12-03)
- Vector sửa đảo xa theo Gemini: thác cong, mờ dần, tối theo giờ; mùa đông tán trụi, tuyết chỉ ở mặt trên; hoa xuân;
  đèn cửa sổ trên thẻ. `dao-far.js` 137 KB (≤150 KB), vẫn 1 lượt vẽ cho 5 đảo.
- Gemini: PASS, nón cũ 3.5/10, thẻ mới 7.5/10. Còn P2: mây che đảo xa; đèn cửa sổ chỉ sáng khi đã mở khóa (đúng luật cũ);
  góc thấp lộ mặt trên thẻ; đáy đá mùa đông hơi lạnh; đêm 22h đảo không nhà hơi chìm.
- Vector ghi lượt vẽ Thấp góc rộng 282 (vòng 1: 257), chưa rõ nguyên nhân: cần đo lại.

## Gộp bản gameplay I1 từ git (2026-12-03)
- Fast-forward `main` lên `origin/main` (c2251e2, "the island runs in real time and waits to be visited").
- `dao-coi-nuoc.html` gộp ba chiều sạch, không xung đột; bản nháp trước khi gộp ở `.orchestra/patches/pre-merge-local.html`.
- Check-page 0 failed; smoke mới của I1: fail [], 0 lỗi; ảnh `production/qa/evidence/merge-I1/wide-12.jpg`.

## Hướng mới từ chủ dự án (2026-12-03)
"Chấm và cải thiện toàn bộ asset; không nhất thiết low poly, có thể làm chi tiết; quan trọng là giảm bớt công nghệ không
sử dụng và tối ưu như game AAA." → Ngân sách tính theo **khung** (Thấp, góc mặc định: ≤ 150 lượt vẽ, ≤ 250k tam giác sau
LOD), không theo asset gốc. Skill Blender §3/§4 sửa theo (LOD chain, impostor, atlas, nướng chi tiết).
- L4d (`production/briefs/L4d-low-draws-tris.md`): A = kiểm kê + chấm mọi asset và mọi công nghệ render
  (`drawReport`, `asset-audit.md`, `tech-audit.md`); B = làm lại từng nhóm theo thứ tự xấu nhất + đắt nhất.
- Đo trên bản đã gộp I1: Thấp góc rộng 228 lượt vẽ, 426k tam giác (canvas 1584×805, save mới).
- L4d A xong (Vector): `drawReport`, `asset-audit.md`, `tech-audit.md`. Phát hiện chính: đảo dựng hết ở Thấp = 488 lượt
  vẽ / 1,29M tam giác (save mới chỉ 250 / 434k) → đo ngân sách ở đảo dựng hết. Lối sỏi một mình 217k; nhà 178k / 60
  lượt / 44 vật đổ bóng; sinh vật ~125 lượt.
- Gemini duyệt A (`L4d/gemini-audit-review.md`): hạ điểm nhiều asset (đáy đảo 3.5, trụ 3, cầu/đá/vòng đá 4.5), đổi thứ
  tự (nhà+tháp trước), cấm 8 thay đổi công nghệ (giữ đèn điểm 3–4, HalfFloat, AO Vừa, bump tới khi có atlas, không
  Lambert, bloom/DOF/refreshEnv cần A/B). → `production/briefs/L4d-B-rebuild.md`, Vector làm B1 (nhà+tháp).
- L4d B1 vòng 1 (nhà + tháp, Blender: `blender/trim_sheet.py`, `blender/house.py`, `dao-house.js` 1,1 MB): đảo dựng hết,
  Thấp góc rộng 427 → 387 lượt vẽ, 1,005M → 833k tam giác, bóng 346k → 189k / 55 → 29 lượt; nhà 177k → 4,7k–27k tam
  giác, 58 → 18 lượt. Smoke PASS, check-page 0 failed. Gemini 6.5 → 7.8, FAIL vì 4 P1 (nóc đứt bậc, miếng vá vàng
  lòi sang bậc 2, dây cờ xuyên mái hiên, ống khói sọc gắt) → Vector sửa vòng 2.
- L4d B1 vòng 2: Gemini **PASS 8.8/10**. Smoke PASS. Nhà còn 18 lượt (2 vỏ + 16 đồ trang giữ). → B2 lối sỏi.
- L4d B2 vòng 1 (lối sỏi, `blender/paths.py`, `dao-paths.js` 104 KB): lối 251k → 5–10k tam giác; đảo dựng hết Thấp góc
  rộng 825k → 578k tam giác (perfReport cả khung 957k → 720k). Smoke PASS. Gemini 5 → 6.5 FAIL: P0 vệt đen ở mép atlas
  lặp, P1 mép cắt cứng kiểu decal, P1 mùa đông khe thành lưới trắng → Vector sửa vòng 2.
- L4d B2 vòng 2: hết vệt đen (atlas lặp tuần hoàn; sửa luôn trim sheet B1, `dao-house.js` đóng gói lại), mép lối là decal
  mềm, tuyết mỏng đều; cỏ không mọc trên mặt cầu; mũ nấm gộp vào lưới hoa. Smoke PASS, check-page 0 failed.
  Gemini **hết hạn mức** (mở lại sau ~157 giờ) nên vòng 2 không được Gemini chấm; Claude soát ảnh: 3 lỗi vòng 1 đã hết.
  P2 còn: ở góc rộng lối chìm hơn sỏi trắng cũ, khó nhận ra hơn. **Tạm dừng theo yêu cầu chủ dự án.**

- 2026-12-03 B3 thông + cây non: Vector tự chấm 7.0/7.0 (cũ 4.5/3), Claude soát ảnh đồng ý, smoke PASS. Evidence `production/qa/evidence/L4d/B3/`.
- 2026-12-04 B4 công trình nhỏ (cầu, bến, nhà thuyền, chuồng gà, cối xay, trụ, trại): tự chấm 7–8, Claude đồng ý, smoke PASS. `dao-small.js` dùng atlas B1. Evidence `L4d/B4/`.
- 2026-12-04 B5 đáy đảo + gầm đảo: tự chấm 7.0/6.5, Claude đồng ý, smoke PASS. `dao-under.js`. Evidence `L4d/B5/`.
- 2026-12-04 B6 sinh vật gộp instancing (`dao-critters.js`): tự chấm 7.2 (cũ 5.6), dựng hết Thấp 414→278 lượt vẽ, smoke PASS. Evidence `L4d/B6/`.
- 2026-12-04 B7 công trình/đá/đạo cụ còn lại (`dao-props.js`): tự chấm +1.5…2.5 mỗi nhóm, dựng hết Thấp 276→233 lượt vẽ, 602k→416k tam giác, smoke PASS. Evidence `L4d/B7/`.
- 2026-12-04 B8 mây/khói/sương/hạt gộp 1–2 lượt vẽ + sheen→Standard, DOF cận, refreshEnv theo ngưỡng: dựng hết Thấp 233→202 lượt vẽ, smoke PASS. Evidence `L4d/B8/`. Từ đây Vector chạy 2 phiên song song.
- 2026-12-04 P2a (phiên 2, chỉ Blender): đáy đảo 7.0→7.6 (khối vát, lớp đứt, mảnh treo khác cỡ, lá gập), thông Cao 7.0→7.5 / Thấp 6.0→6.8 (chùm lá kim, chồi ngọn). Claude soát ảnh: đồng ý. Evidence `L4d/P2a/`.
- 2026-12-04 P2b (phiên 4, chỉ Blender): trụ rune 3 bộ (cần xoay trụ trong trang, patch ở `L4d/P2b/code-notes.md`), chân cột nhà thuyền, bao thóc, vải lều, mái cầu võng, dây leo, ụ rêu mossling, đốm cú, ria mèo L1, đá đổ vòng đá, kho củi hẹp, sàn đài sao; `dao-props.js` −7%. Claude soát ảnh: đồng ý.
- 2026-12-04 B9 LOD mặt đất Cao + đồ vải: Cao dựng hết −28% tam giác, smoke PASS. Đề xuất ngân sách `L4d/B9/budget.md`.
- 2026-12-04 B10: Thấp dựng hết 197 → 122 lượt vẽ; mười P2 code; xem L4d/B10/perf.md.
