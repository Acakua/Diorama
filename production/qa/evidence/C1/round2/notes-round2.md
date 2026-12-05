# C1 · Tomori — dáng người làm vườn (U1 farm look) · ĐỢT 2

Phiên: C1 · Brief: `production/briefs/C1-U1-farm-look.md` · Mốc đối chiếu: `production/art/baseline-astra.md` (C1-01, C1-02, C1-03)
Máy chụp và đo: GTX 1660 SUPER, Chrome headless 1600×900 (ANGLE D3D11). **Không phải** laptop Iris Xe của chủ dự án.
Chưa sửa `dao-coi-nuoc.html`, chưa commit. Mọi ảnh trong thư mục này là của đợt 2 (ảnh đợt 1 đã xoá và chụp lại hết).

---

## 1. Làm gì, bằng cách nào

Tomori vẫn là mô hình VRM gốc (mặt, tóc, xương, biểu cảm, khối licence giữ nguyên từng byte). Tôi **không vẽ đè lên áo choàng cũ**
mà thay hẳn bộ quần áo:

1. Trang phục dựng thủ tục trong Blender bằng `prototypes/c1-tomori/blender/tomori_outfit.py` (mũ, áo cánh, váy, tạp dề quấn, túi da,
   khăn, ủng, bộ mùa đông), gắn trọng số theo xương của chính Tomori, xuất `prototypes/c1-tomori/build/outfit.glb`.
2. `prototypes/c1-tomori/tools/paint_atlas.py` vẽ một atlas 2048² — bốn mùa nằm ở bốn góc, đổi mùa chỉ là dời `map.offset`
   (không tạo vật liệu hay shader mới giữa phiên, đúng art bible §9).
3. `prototypes/c1-tomori/tools/build_tomori.py` ghép vào VRM ở mức JSON/BIN: bỏ 3 primitive áo/quần/giày cũ cùng ảnh của chúng,
   cắt phần da bị quần áo che (10 022 → 6 856 tam giác), thêm 14 mesh `C1_*` (7 phần × 2 mức chi tiết), 3 vật liệu MToon,
   6 chuỗi lò xo váy; ghi ra `dao-tomori-1.js` và `dao-tomori-2.js`.
4. `prototypes/c1-tomori/tools/make_page.py` tạo bản thử `prototypes/c1-tomori/page.html` từ trang thật bằng đúng 7 chỗ thay chuỗi
   (chi tiết ở `prototypes/c1-tomori/code-notes.md`). `node tools/orchestra/check-page.mjs prototypes/c1-tomori/page.html` → `0 failed`.

Vì sao làm vậy thay vì phủ thêm lưới lên áo choàng của trang: áo choàng thủ tục cũ là nguyên nhân của "phù thủy mặc váy dài" —
nó che cả thân nên yếm/túi/ủng không có chỗ để đọc. Thay quần áo ngay trong model còn làm trang **nhẹ đi** (mục 6).

## 2. Đợt 1 → đợt 2: đối chiếu từng mục của baseline

### P1 · C1-01 — nghề làm vườn phải đọc được

| Gợi ý của giám khảo | Đợt 2 đã làm | Khác gợi ý? |
|---|---|---|
| Tạp dề thành yếm lanh xanh xô thơm `#788563` trên áo yến mạch `#d9c7a5` | Tạp dề **quấn** (pinafore): thân vòng quanh hông 158° mỗi bên ở eo, yếm ngực rộng có thêu trăng + sao, hai dây yếm rộng. Áo cánh yến mạch đúng `#d9c7a5` (thu). | **Có — màu nhạt hơn**: thân tạp dề `#a6b89f` (thu). Xem lý do ngay dưới bảng. `#788563` vẫn có mặt ở họ màu dây lưng, nơ, dây yếm, viền gấu (`#70805f`). |
| Hai dây vòng qua hông, nơ lệch để vẫn thấy từ sau | Dây lưng vòng kín, nơ to **lệch sau hông trái** với hai dải dài rủ. Phía sau tạp dề hở chữ V lộ váy. | Không. |
| Một túi dụng cụ màu đất `#98604a`, rộng ~1/3 thân trước, miệng sáng, nhô khỏi hông | Một túi da đúng `#98604a`, rộng ~11 cm, nhô 3,4 cm, miệng sáng `#d8b48a`, khuy đồng, 2 quai treo vào dây lưng, bên **hông phải** cô; trong túi có cán bay và nhánh cây theo mùa. Bỏ 2 túi vải may chìm của đợt 1. | Không. |
| Xắn tay tới giữa cẳng tay | Tay áo phồng, gấu xắn thành vòng **ngay trên khuỷu**; cả cẳng tay để trần. | **Có.** Vòng xắn chỉ bám xương bắp tay nên không gãy nếp khi gập khuỷu (cuốc, tưới, câu); lộ cả cẳng tay cũng là dấu "đang làm việc" rõ hơn. Nếu giám khảo cần đúng giữa cẳng tay thì là một tham số trong script. |
| Thu gấu tới giữa bắp chân, lộ cổ ủng nâu `#674936` | Gấu váy ở 38,5 cm trên mặt đất, **sát mép cổ ủng**, có viền váy lót ló ra; ủng nâu đúng `#674936` (thu). | **Hơi khác**: gấu thấp hơn "giữa bắp chân" một chút — thấy trọn thân ủng nhưng không lộ khoảng chân trần giữa váy và ủng. |
| Giữ tóc, mặt, chóp mũ, viền ấm | Giữ nguyên tóc, mặt; mũ vẫn là mũ chóp nhọn (mục C1-02). | Không. |
| **Đích:** nhận ra mũ + yếm hoặc túi ở ~67 đơn vị | Xem "Đọc ở xa" bên dưới — **mới đạt một phần**. | — |

**Vì sao tạp dề nhạt hơn hex gợi ý.** Tôi đã dựng đúng `#788563` trước. Qua ánh sáng + tone-map của trang nó ra khoảng `#9a9a69`
(độ sáng ~0,59), gần trùng cỏ `#999361` (~0,57) → ở 57–67 đơn vị thân người **lẫn vào cỏ**. Bản nhạt giữ đúng sắc xô thơm nhưng cho
một khối sáng tách khỏi cỏ và khỏi váy tím. Ảnh A/B cùng máy quay: `sheet-apron-value-far.jpg` (TRƯỚC | xô thơm đậm | xô thơm nhạt,
ở 30 / 57 / 67 đơn vị). Cái giá: ở cận cảnh áo và tạp dề khác sắc nhưng gần bằng độ sáng (xem mục 7).

**Đọc ở xa (đích của C1-01).** Góc mặc định của trang tôi đo được là **57 đơn vị**, không phải 67; tôi chụp cả hai.
Ở 1600×900 Tomori cao ~12–14 px ở cự ly đó.
- ~25–30 đơn vị: đọc được mũ chóp + dải đất nung, khối tạp dề sáng, chấm túi nâu, ủng (`compare-hero-walk-25-zoom-*.jpg`).
- 57–67 đơn vị: đọc được **mũ + khối tạp dề sáng**; túi chỉ còn 1–2 px, **không đọc được** (`compare-hero-*-zoom-*.jpg`, `compare-hero-*-67-*.jpg`).
- Nói thật: ở 57–67, bản TRƯỚC đọc **mạnh hơn một chút** về khối, vì áo choàng dài chạm đất cho mảng kem + tím lớn hơn thân người thật.
  Bản SAU đổi khối đó lấy dáng người có eo, tay trần và ủng.

### P2 · C1-02 — mũ và góc ngồi

- **Nâng mép trước 10–15°:** mũ đặt ngả sau 17°, nhưng chỉ **nửa trước** vành giữ độ ngả đó (lộ mắt); nửa sau vành nằm ngang nên
  từ trên cao mũ vẫn là một đĩa rộng. Vành không thu nhỏ — rộng hơn: bán kính 0,46 (đợt 1: 0,40; đơn vị của model). **17° nhỉnh hơn khoảng 10–15° gợi ý.**
- **Chóp:** cao 0,56 (đợt 1: 0,46), dựng thẳng trong thế giới rồi mới cong ở 1/3 trên (đợt 1 ngả hẳn ra sau, ở xa chỉ còn một vệt).
- **Nỉ chàm `#49405a`** (thu; đông `#453c56`), **dải mũ đất nung `#a76b4e`** rộng + nơ cùng màu.
- **Viền sáng tách tóc khỏi gỗ:** không thuộc phần model. `styleLinh` của trang đã đặt viền kem `#ead9c2` cho tóc
  (giám khảo gợi ý `#e2d2c0`) — tôi không đổi; nếu cần đúng hex thì là một dòng trong trang, việc của người điều phối.
- **Ảnh ngồi ngang mắt, không cột chắn:** `compare-fish-sit-front-high.jpg`, `compare-fish-sit-front-low.jpg`,
  `compare-fish-sit-side-high.jpg`, `compare-sunset-sit-*.jpg`.
- **Lựa chọn của tôi, giám khảo có thể bác:** mũ **xuân và hạ bằng rơm** (cùng hình chóp), nỉ chàm ở thu và đông. Brief cho đổi theo
  mùa; baseline thì nói "giữ nỉ chàm". Đổi lại chỉ là vẽ lại một ô atlas, không đụng lưới.

### P2 · C1-03 — ba chất liệu mảng lớn, bốn mùa

- Ba chất: **nỉ mờ** (mũ), **lanh sáng** (tạp dề, một đường chỉ `#5a6a50`), **da sẫm** (túi, ủng; miệng túi sáng).
  Không tăng lưới để thêu vân: mọi hoạ tiết nằm trong atlas.
- Tay áo có một nếp phồng lớn gom vào vòng xắn.
- Bốn mùa giữ **cùng hình túi, cùng sắc tạp dề, cùng áo yến mạch**; thứ đổi là váy, khăn, hình thêu, nhánh cây, ủng, mũ:

| Mùa | Váy | Tạp dề (thêu gần gấu) | Khăn cổ | Mũ | Ủng |
|---|---|---|---|---|---|
| Xuân | tím `#6c55a6`, trơn | `#aebfa3`, mầm cây | hồng `#e9899f` chấm bi | rơm `#dcb569` | nâu `#70503a` |
| Hạ | xanh `#4f7bb0`, gingham | `#abbda5`, hướng dương | đỏ `#d9564c` gingham | rơm `#e3c178` | cao su ô liu `#6b7a3d` |
| Thu | tím `#5e3f78`, tartan | `#a6b89f`, bí ngô | vàng mù tạt `#dca43c` chấm bi | nỉ `#49405a` | nâu `#674936` |
| Đông | đỏ mận `#7a3552`, fair-isle | `#a3b3a0`, bông tuyết | mận `#7d3f57` + khăn len dày | nỉ `#453c56` | nâu `#5f4332` |

  Mùa đông thêm tay áo dài dưới vòng xắn và tất len (phần `C1_Winter`). Áo, túi và dải mũ chỉ xê dịch vài đơn vị màu giữa các mùa
  (áo `#d9c7a5`–`#e6d8b9`, túi `#935c47`–`#a0664d`, dải mũ `#9c5f4a`–`#b9755c`); nhánh cây trên mũ và trong túi vẽ theo mùa.

- **Mốc mũ theo cấp đảo:** cấp ≤ 4 dây thừng + miếng vá + nhánh cây; cấp ≥ 5 dải đất nung + nơ; cấp ≥ 9 thêm lông vũ phát sáng.
- **Quy tắc ẩn/hiện** (dùng lại luật sẵn có của trang): mũ ẩn khi ở trong nhà, khi ngủ, khi trú ở lều; váy ẩn khi đắp chăn; bộ đông chỉ hiện mùa đông.

## 3. Ảnh bằng chứng

Mọi ảnh `compare-*` là **TRƯỚC | SAU cùng máy quay, cùng giờ, cùng mức**, nhãn ghi mức chất lượng và số lượt vẽ của khung đó.
Tên: `compare-<góc>-<high|low>.jpg`. Ảnh thô ở `stage/`.

| Giám khảo cần | Ảnh |
|---|---|
| Trước – nghiêng – lưng, đứng làm vườn | `compare-water-front-high.jpg` (**nền hàng rào tối**), `compare-water-quarter-high.jpg`, `compare-water-back-high.jpg`, `compare-practice-front-high.jpg`, `compare-practice-side-high.jpg` (bên trái cô — nơ), `compare-practice-back-high.jpg` (chính sau lưng), `compare-practice-back-quarter-high.jpg`, `compare-practice-face-high.jpg` |
| Ngồi | `compare-fish-sit-front-high.jpg` (ngang mắt), `compare-fish-sit-side-high.jpg`, `compare-sunset-sit-high.jpg` |
| Toàn đảo, cả Cao và Thấp | 57 đơn vị: `compare-hero-water-*.jpg`, `compare-hero-walk-*.jpg`, `compare-hero-practice-high.jpg`, `compare-hero-fish-high.jpg`; 67 đơn vị: `compare-hero-water-67-*.jpg`, `compare-hero-walk-67-high.jpg`; 25 đơn vị: `compare-hero-walk-25-*.jpg` |
| Cắt phóng quanh Tomori (6× / 3×, không làm mịn) | `compare-hero-*-zoom-high.jpg`, `compare-hero-*-zoom-low.jpg` |
| Tầm trung | `compare-water-mid-high.jpg`, `compare-practice-mid-*.jpg`, `compare-winter-mid-high.jpg` |
| Mức Thấp | `compare-water-front-low.jpg`, `compare-practice-front-low.jpg`, `compare-practice-back-low.jpg`, `compare-walk-low.jpg`, `compare-fish-sit-front-low.jpg`, `compare-sunset-sit-low.jpg` |
| Hoạt cảnh | `compare-walk-high.jpg`, `compare-eggs-kneel-high.jpg`, `compare-chop-high.jpg`, `compare-feed-high.jpg`, `compare-fly-high.jpg`, `compare-breakfast-in-high.jpg` (trong nhà, không mũ), `compare-sleep-in-high.jpg` (đắp chăn), `sheet-after-poses.jpg` |
| Bốn mùa | `compare-spring-high.jpg`, `compare-summer-high.jpg`, `compare-winter-high.jpg`, `compare-winter-b-high.jpg`, `sheet-after-four-seasons-turnaround.jpg` (4 mùa × trước / trái / lưng / phải) |
| Mốc mũ theo cấp | `sheet-after-hat-levels.jpg` |
| Mức chi tiết gần/xa | `sheet-after-lod.jpg` |
| Chi phí dựng | `numbers.json`, `sheet-atlas.jpg` (atlas 4 mùa) |
| Lý do màu tạp dề | `sheet-apron-value-far.jpg` |

**Cách chụp (có đường tắt, khai rõ):**
- Trang thật bản thử (`page.html`), không phải ảnh dựng trong Blender. Save đảo cấp 10 được bơm thẳng bằng `prototypes/c1-tomori/tools/page-save.js`
  (không chơi tay lên cấp 10). `prototypes/c1-tomori/tools/page-setup.js` ép việc Tomori đang làm (`W.plan` / `W.focus`), ép mùa, thời tiết quang, ẩn UI.
  `prototypes/c1-tomori/tools/page-tomo.js` nhảy giờ, giữ khung bằng `perf.drive` rồi đặt máy quay quanh Tomori hoặc ở góc toàn đảo.
- TRƯỚC = trang thật nguyên trạng; SAU = cùng trang + 7 chỗ thay. Hai lượt chạy riêng nên mây, hạt, vị trí Mun có thể lệch chút ít.
- Các tờ `sheet-after-*` chụp ở trang thử riêng `prototypes/c1-tomori/index.html` (chỉ có model, nền trung tính) — **không** phải ánh sáng của trang.
- Điều khiển Chrome qua CDP bằng `prototypes/c1-tomori/tools/shoot.mjs` (`PT_PORT=9383`), kế hoạch chụp ở `prototypes/c1-tomori/tools/plans/`.
- Không lỗi console ở mọi lượt chụp.

## 4. Số đo trước / sau (đầy đủ trong `numbers.json`)

| | Trước | Sau |
|---|---|---|
| File VRM | 21 047 556 byte | **18 745 684** (−2 301 872) |
| JS base64 nạp kèm | 28 063 540 (3 file) | **24 994 338** (2 file) |
| Texture GPU của model | 41 | 40 |
| Da (tam giác) | 10 022 | 6 856 |
| Lò xo (spring) | 22 | 14 |
| Riêng model, gần, có viền | 29 lượt vẽ / 67 344 tam giác | 30 / 64 216 (đông: 32 / 66 092) |
| Riêng model, xa, không viền | 18 / 35 696 | 19 / 29 758 |

"Riêng model, trước" **chưa tính** áo choàng + mũ thủ tục mà trang khoác thêm; trong trang thật thì:

| Trong trang, cùng góc | Lượt vẽ (SAU − TRƯỚC) | Tam giác | Tối đa SAU |
|---|---|---|---|
| **Cao** (31 góc so được) | −8 … −18, trung bình **−15,3** | −18 733 … −27 747, trung bình −21 496 | 208 lượt |
| **Thấp** (11 góc) | −4 … −8, trung bình **−6,2** | −15 467 … −22 505, trung bình −18 062 | **137** lượt (≤ 150) |

- Tam giác trang phục: Base 3220, Skirt 2318, Hat 1380, HatWorn 402, HatRibbon 428, Feather 16, Winter 938;
  bản xa `_L1`: 1424 / 888 / 436 / 210 / 216 / 16 / 438.
- Góc `water-back` không tính vào trung bình: hai khung khác trạng thái cảnh (141 so với 183 lượt), đã đánh dấu `comparable:false`.
- **Chưa đo ms/khung**, và chưa chạy trên Iris Xe. Chỉ có lượt vẽ và tam giác.
- Đã thử giả thuyết "mip của atlas làm loãng màu ở xa": không phải nguyên nhân → không thêm gì vào trang.

## 5. Licence

- Khối `VRMC_vrm.meta` (tác giả, điều khoản) **không đổi một byte**; `build_tomori.py` so trước/sau và dừng với lỗi nếu khác.
- Thêm `asset.extras.derivedBy` ghi rõ đây là bản dẫn xuất và licence vẫn là của bản gốc.
- Điều khoản gốc vẫn áp dụng cho bản dẫn xuất: phi thương mại, không phải CC0, không phân phối lại/bán lại model, không ngụ ý được pixiv bảo trợ.
- Quần áo mới là hình thủ tục do script sinh ra; không lấy lưới hay ảnh từ nguồn ngoài.

## 6. Điểm yếu đã biết

1. **Đích 67 đơn vị mới đạt một phần** (mục 2): đọc mũ + khối tạp dề, không đọc túi; khối tổng thể nhỏ hơn bản áo choàng.
2. **Tương phản áo–tạp dề ở cận cảnh chỉ vừa phải** (khác sắc, gần bằng độ sáng) — hệ quả của việc chọn tạp dề nhạt để tách khỏi cỏ.
3. **Chính sau lưng**, tóc dài che gần hết lưng: nghề chỉ đọc qua hai cánh tạp dề, dải nơ hai bên và dải mũ. Chếch sau thì rõ.
4. **Khi ngồi**, váy + tạp dề phồng thành khối tròn ở đùi và xuyên qua mặt cầu tàu / ghế. Lò xo váy chỉ biết va chân. (Áo choàng cũ cũng xuyên.)
5. Chấm bi trên khăn tam giác bị kéo dài; hình vẽ sẵn trên da gốc vẫn nằm dưới quần áo (không lộ ở các góc đã chụp);
   chỏm tóc tai hiện khi bỏ mũ (như bản cũ).
6. Ảnh `compare-fly-high.jpg` lệch khung (cô đang bay, máy quay bám không kịp).
7. Ba chỗ lệch gợi ý của giám khảo: màu tạp dề, tay xắn trên khuỷu, độ ngả mũ 17°; và mũ rơm xuân/hạ.
8. Chưa có số ms/khung, chưa thử trên Iris Xe, chưa thử với save thật của người chơi (chỉ save bơm).

## 7. Tự chấm theo art bible §8

| Tiêu chí | Chấm | Ghi chú |
|---|---|---|
| (a) Tiêu điểm dưới 1 giây | not judged | Không đổi bố cục cảnh. |
| (b) Đồng bộ màu giờ và mùa | pass | Trang phục đổi theo 4 mùa, khớp bảng màu mùa của đảo. |
| (c) Phong cách thủ công cổ tích | pass | Nỉ, lanh, da; không bề mặt bóng. |
| (d) Độ nổi của nhân vật | **pass ở cận và trung; chưa trọn ở 57–67 đơn vị** | Xem điểm yếu 1. |
| (e) Mép đảo, đáy đảo | not judged | Ngoài phạm vi. |
| (f) Hiệu ứng, DOF | not judged | Không đổi. |
| (g) Giao diện | not judged | Chụp ẩn UI. |

Tự chấm các mục baseline: **C1-01 còn P2** (đọc nghề tốt ở cận/trung và từ hông; đích 67 đơn vị chưa trọn), **C1-02 đạt**
(trừ độ ngả 17° và mũ rơm chờ giám khảo quyết), **C1-03 đạt** (tương phản áo–tạp dề vừa phải).

---

## Báo cáo

**STATUS:** Đợt 2 xong, chờ Astra chấm. Chưa nhập vào trang.

**SUMMARY:** Thay áo choàng bằng bộ đồ làm vườn nằm ngay trong model: tạp dề quấn xô thơm, một túi da, nơ lệch sau hông, tay xắn, ủng,
mũ chóp nỉ chàm vành rộng với dải đất nung; đủ bốn mùa và ba mốc mũ theo cấp. Trang nhẹ đi ~15 lượt vẽ ở Cao, ~6 ở Thấp, file nhỏ hơn 2,3 MB.

**FILES CHANGED:**
- Mới ở gốc repo: `dao-tomori-1.js`, `dao-tomori-2.js`.
- Mới: `prototypes/c1-tomori/` (script Blender, công cụ dựng, trang thử, `code-notes.md`).
- Mới: `production/qa/evidence/C1/` (53 ảnh so sánh, 6 tờ sheet, `numbers.json`, `notes.md`, `stage/`).
- **Không đụng:** `dao-coi-nuoc.html`, `dao-model-*.js`, `design/`, `tools/orchestra/`, `production/briefs/`. Không commit.

**VERIFIED:**
- `check-page.mjs` trên bản thử: `0 failed`; 7 chỗ thay đều khớp đúng một lần với trang hiện tại (chạy lại lần cuối sau khi viết ghi chú này).
- Không lỗi console ở mọi lượt chụp; đủ 4 mùa, cấp 0/5/9, và các hoạt cảnh: tưới, tập phép, đi, nhặt trứng, bổ củi, câu cá, cho ăn, bay, ngắm hoàng hôn, ăn sáng trong nhà, ngủ.
- Khối licence không đổi (script tự kiểm).
- Số lượt vẽ / tam giác: 31 góc Cao + 11 góc Thấp.

**REQUESTS:**
- Người điều phối: nếu Astra duyệt, nhập 7 chỗ thay theo `prototypes/c1-tomori/code-notes.md`, thêm 2 file `dao-tomori-*.js`, đổi `ASSET_V`.
- Cần một lượt đo ms/khung trên Iris Xe — tôi không có máy đó.

**QUESTIONS (cho Astra):**
1. Tạp dề nhạt (`#a6b89f`) thay cho `#788563`: chấp nhận, hay muốn đậm hơn và chịu lẫn cỏ ở xa?
2. Mũ rơm cho xuân/hạ, hay nỉ chàm cả bốn mùa?
3. Tay xắn trên khuỷu có được không, hay phải đúng giữa cẳng tay?
4. Đích "túi đọc được ở 67 đơn vị" — ở 12–14 px chiều cao tôi không thấy cách nào trung thực để đạt; có chấp nhận "mũ + khối tạp dề" không?

**RISKS:**
- Trang đang được phiên khác sửa: nếu một trong 7 chuỗi gốc đổi, `make_page.py` sẽ báo lỗi chứ không vá bừa — cần so lại lúc nhập.
- Người chơi đang có cache `ASSET_V` cũ sẽ không thấy model mới nếu quên đổi số.
- Váy xuyên ghế khi ngồi có thể bị chấm P2 ở góc cận.
