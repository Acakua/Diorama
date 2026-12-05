# C1 · Tomori — dáng người làm vườn (U1 farm look)

Phiên: C1 · Brief: `production/briefs/C1-U1-farm-look.md` · Mốc: `production/art/baseline-astra.md` · Bản chấm đợt 2: `production/qa/evidence/C1/review-astra-1.md` (7,1 · FAIL) · Bản chấm đợt 3: `production/qa/evidence/C1/review-astra-2.md` (7,8 · FAIL)
Máy chụp và đo: GTX 1660 SUPER, Chrome headless 1600×900 (ANGLE D3D11). **Không phải** laptop Iris Xe của chủ dự án.
Chưa sửa `dao-coi-nuoc.html`, chưa commit. Ghi chú này không tự chấm.

Ảnh tiền tố `r4-` là của **đợt 4** (mục ngay dưới); mọi ảnh khác ở thư mục này là của **đợt 3**, giữ nguyên. Ảnh và ghi chú đợt 2 nằm nguyên trong `production/qa/evidence/C1/round2/`.

---

# ĐỢT 4 — sửa P1 còn lại: C1-01, dấu nghề nhìn từ sau ở 57–67 đơn vị

Theo `production/qa/evidence/C1/review-astra-2.md`, mục "P1 · C1-01" và "Phép duyệt lại". Ghi chú này không tự chấm.

## 0. Tóm tắt

| Việc Astra giao | Đã làm | Ảnh chính |
|---|---|---|
| Chỉ sửa bản xa: mở **một cánh yếm** lệch sang hông–lưng thành mảng lanh có đáy cắt ngang váy tím, thấp hơn ngọn tóc; chừa váy sẫm liền bên đối diện. Hoặc túi — không cả hai. | Chọn **cánh yếm, không đụng túi**. Ở bản xa (`C1_Skirt_L1`) cánh **bên phải** của vạt quấn tiếp qua hông ra lưng tới 162° tính từ chính diện, giữ nguyên bề rộng đó tới đáy, góc dưới vuông. Cánh trái, túi, dải eo, nơ, váy, mũ: như đợt 3. | `r4-far-walkC-*`, `r4-sheet-far-turnaround.jpg` |
| Phép duyệt lại: walkC, waterA, walkA · 57/67 · Cao/Thấp · cùng camera, ánh sáng, cỡ người · đối chứng đợt 3 | Chụp đủ 12 khung cho bản sửa và 12 khung đối chứng (model đợt 3, chụp lại cùng phiên, cùng kịch bản, cùng pha bước). | bảng ở mục 2 |
| Không thêm nhãn, viền phát sáng, lượt vẽ | Không thêm gì trong số đó. Không đổi atlas, vật liệu, shader, mã trang, cỡ nhân vật. Bản xa của váy thêm 20 tam giác (792 → 812). | mục 4 |

Không làm trong đợt này: hai P2 còn mở (vải xuyên bến khi ngồi, tay giao vành mũ), P3 ngưỡng đổi bản gần/xa. `dao-coi-nuoc.html` không bị phiên này sửa; chưa commit.

## 1. Đã đổi gì — chỉ một thứ

| Bản xa `C1_Skirt_L1` | Đợt 3 | Đợt 4 |
|---|---|---|
| Cánh **phải** của vạt: quấn tới (tính từ chính diện) | 138° ở eo → 116° phía dưới, góc dưới bo tròn | **162° ở mọi độ cao, góc dưới vuông** |
| Cánh trái | 138° → 116°, góc bo | không đổi |
| Váy sẫm còn lộ ở lưng | 84° ở eo, 128° phía dưới, chia đều hai bên sống lưng | 60° ở eo, 82° phía dưới, **lệch về sau hông trái** (từ 18° bên phải sống lưng tới mép cánh trái) |
| Chiều dài vạt, độ đứng ra khỏi váy, túi, dải eo, nơ, váy trơn | — | không đổi |
| Tam giác | 792 | 812 |

- Đáy cánh ở cùng cao độ với đáy vạt trước (0,58 chiều dài váy ≈ 0,645 m trên đất ở tư thế nghỉ). Ngọn tóc sau lưng ở 0,74–0,80 m: đáy cánh thấp hơn ngọn tóc khoảng 10–15 cm, và bên dưới nó còn 26 cm váy sẫm.
- **Vì sao cánh phải:** (1) nơ buộc sau hông trái, nên bên trái–sau là chỗ để lại váy sẫm liền như Astra yêu cầu, nơ vẫn nằm trên nền sẫm; (2) khung quyết định `walkC` nhìn cô từ sau, lệch 140° về bên **phải** của cô. Nói thẳng: lý do (2) nghĩa là khung duyệt lại rơi đúng hướng thuận của cánh này. Hướng nghịch xem mục 3.
- **Vì sao 162°:** nhìn từ chính lưng, phần cánh nằm trong đường bao váy khi đó là (1 − sin 162°) / 2 ≈ 35% bề ngang thân dưới — mức "khoảng một phần ba" Astra nêu. Tóc che một phần trong số đó.
- **Vì sao không chọn túi:** túi nằm ở phía trước–phải (tâm túi cách đường giữa thân 10,5 cm theo cung); từ sau không thấy nó, muốn thấy phải dời túi ra hông–lưng, tức bản xa đặt túi khác chỗ với bản gần.
- Chỉ dựng **một** phương án (162°, cùng chiều dài). Có cân nhắc cho cánh sau dài hơn vạt trước nhưng không làm: thêm 5 cm chỉ là khoảng 0,4 điểm ảnh ở 67 đơn vị, lại ăn vào dải váy sẫm bên dưới.
- Mặt vải của cánh lấy từ lề của chính ô `apron_panel` trong atlas (kéo giãn hơn trước); không vẽ thêm gì.
- Hằng số: `FAR_APRON_WING = (-1, 162°)` và `FAR_APRON_WING_COLUMNS = 2` trong `prototypes/c1-tomori/blender/tomori_outfit.py`. Sau khi dựng lại, 13 lưới `C1_*` còn lại được so trong Blender (đỉnh, mặt, UV) và trùng từng số với đợt 3.

## 2. Ảnh theo phép duyệt lại

Mùa thu, trời quang, góc toàn đảo mặc định, 1600×900. Mỗi tình huống: 57 và 67 đơn vị × Cao và Thấp.

| Tình huống | Máy quay nhìn cô từ (tính từ chính diện) | Khung nguyên cỡ, **đợt 4** | Khung nguyên cỡ, **đối chứng đợt 3** | Hai cột ĐỢT 3 · ĐỢT 4, cắt 1:1 | Cùng hai cột, phóng 6× không làm mịn |
|---|---|---|---|---|---|
| **walkC** · đi giữa hai luống (8:12) | 140° về bên phải của cô (từ sau–phải) | `r4-far-walkC-57-high.jpg`, `r4-far-walkC-67-high.jpg`, `r4-far-walkC-57-low.jpg`, `r4-far-walkC-67-low.jpg` | `r4-ctrl-r3-walkC-57-high.jpg`, `r4-ctrl-r3-walkC-67-high.jpg`, `r4-ctrl-r3-walkC-57-low.jpg`, `r4-ctrl-r3-walkC-67-low.jpg` | `r4-far-walkC-compare-high.jpg`, `r4-far-walkC-compare-low.jpg` | `r4-far-walkC-zoom-high.jpg`, `r4-far-walkC-zoom-low.jpg` |
| **waterA** · tưới, chỗ đứng 2 | 49° về bên phải (từ trước–phải) | `r4-far-waterA-57-high.jpg`, `r4-far-waterA-67-high.jpg`, `r4-far-waterA-57-low.jpg`, `r4-far-waterA-67-low.jpg` | `r4-ctrl-r3-waterA-57-high.jpg`, `r4-ctrl-r3-waterA-67-high.jpg`, `r4-ctrl-r3-waterA-57-low.jpg`, `r4-ctrl-r3-waterA-67-low.jpg` | `r4-far-waterA-compare-high.jpg`, `r4-far-waterA-compare-low.jpg` | `r4-far-waterA-zoom-high.jpg`, `r4-far-waterA-zoom-low.jpg` |
| **walkA** · đi trên lối sỏi cạnh vòng đá (13:30) | 31° về bên phải ở khung 57; 10° về bên trái ở khung 67 (cô đang rẽ) | `r4-far-walkA-57-high.jpg`, `r4-far-walkA-67-high.jpg`, `r4-far-walkA-57-low.jpg`, `r4-far-walkA-67-low.jpg` | `r4-ctrl-r3-walkA-57-high.jpg`, `r4-ctrl-r3-walkA-67-high.jpg`, `r4-ctrl-r3-walkA-57-low.jpg`, `r4-ctrl-r3-walkA-67-low.jpg` | `r4-far-walkA-compare-high.jpg`, `r4-far-walkA-compare-low.jpg` | `r4-far-walkA-zoom-high.jpg`, `r4-far-walkA-zoom-low.jpg` |

Chỗ cần nhìn trong khung nguyên cỡ (toạ độ đầu cô, điểm ảnh từ góc trên trái; trùng với đợt 3): **(1031, 348)** trong `walkC-57`, **(999, 362)** trong `walkC-67`; **(1012, 356)** trong `waterA-57`, **(982, 369)** trong `waterA-67`; **(602, 504)** trong `walkA-57`, **(632, 496)** trong `walkA-67`.

**Cách chụp, và chỗ khác đợt 3 (khai rõ):**
- Cùng save cấp 10, cùng kế hoạch ngày, cùng chuỗi bước và cùng máy quay `hero` 57/67 như `r3-far-*.json` (kế hoạch mới: `prototypes/c1-tomori/tools/plans/r4-far-<high|low>-<r3|r4>.json`). Không phóng nhân vật, không đổi ánh sáng.
- **Đối chứng** là `prototypes/c1-tomori/page-r3.html`: bản sao `page.html` chỉ đổi đường dẫn model sang bản sao đợt 3 trong `prototypes/c1-tomori/build/r3/`. Bản sửa chạy trên `page.html`. `page.html` **không** được tạo lại trong đợt này (trang chính đang có phiên khác sửa), nên hai cột chạy cùng một mã trang, chỉ khác model.
- Đối chứng được **chụp lại hôm nay**, không dùng lại khung `r3-far-*`. Lý do: pha bước của cô phụ thuộc quãng cô đi được theo giờ thật trong lúc trang nạp, nên mỗi lần nạp một khác. Đợt này kế hoạch đặt pha bước về 0 ngay sau bước `setup`; nhờ vậy hai model được bắt ở cùng pha (ví dụ `walkC-57`: 3,31 và 3,31). Khung `r3-far-*` cũ ở pha khác các khung hôm nay.
- Khung 67 được vẽ sau khung 57 vài phần mười bước (như đợt 3), nên tay và chân ở hai cự ly không trùng nhau.
- Ảnh thô PNG ở `stage/` (tiền tố `r4-far-`), kèm `stage/r4-far-shots.json`; khung nguyên cỡ ở đây là JPG chất lượng 95 từ các PNG đó. Không lỗi console ở cả sáu lần nạp.

**Quầng phép:** quả cầu sáng đi theo cô là của trang. Trong `walkC` nó chạm vành mũ phía trái hình; trong `waterA` nó ở trên chóp mũ, vòng phép tím nằm dưới chân; trong `walkA` nó cạnh vành mũ bên trái. Ở cả ba, thân từ vai xuống không bị nó che.

**Điều các khung cho thấy, nói đúng như ảnh (không phải kết luận):**
- `walkC`, 57: ở đợt 3, bên phải mái tóc là một cột sáng hẹp (tay áo và mép vạt). Ở đợt 4 cột đó nối xuống một mảng xô thơm rộng hơn nằm dưới ngọn tóc, đáy là một cạnh cắt qua váy; dưới cạnh đó và bên trái nó còn váy tím.
- `walkC`, 67: cùng thay đổi, nhỏ hơn. Trong ô 20 × 16 điểm ảnh dưới đầu cô, số điểm ảnh sáng lên từ 30 mức luma trở lên là 18 (Cao) và 18 (Thấp); ở 57 là 27 và 27. Dải sáng liền dài nhất trên một hàng ở nửa dưới ô đó: 6 → 9 điểm ảnh (67 Cao), 5 → 9 (67 Thấp); dải này gồm cả cột tay áo có sẵn. Phần mới thêm nằm dưới ngọn tóc, rộng khoảng 5 điểm ảnh, cao 3–4 điểm ảnh ở 67.
- Tôi không nói mảng đó có được nhận ra là "yếm" hay không; đó là việc của Astra trên khung nguyên cỡ.
- `waterA` (từ trước–phải): mảng vạt và dải tím dưới nó như đợt 3. Khác biệt duy nhất về hình: mép phải của vạt nay kéo tới sát đường bao hông phải, chỗ đợt 3 còn một khe váy sẫm. Hạt nước và tia sáng trong vùng này đổi chỗ giữa hai lần nạp.
- `walkA` (từ trước): không thấy khác biệt về hình ngoài các hạt di động.

## 3. Hướng yếu và giới hạn

- **Một cánh nghĩa là có một hướng không có nó.** `r4-sheet-far-turnaround.jpg`: một vòng tám hướng quanh cô, hàng 1 bản xa đợt 3, hàng 2 bản xa đợt 4, hàng 3 bản gần. Tờ này chụp trên **trang thử nền trơn, không phải ánh sáng của đảo, và ở cỡ lớn hơn nhiều** so với 57–67 đơn vị; nó chỉ cho thấy hướng nào thấy gì. Từ chính lưng, 160° phải và 135° phải: thấy cánh mới. Từ **135° trái (sau–trái)**: chỉ có váy sẫm và mép cánh trái ngắn, y như đợt 3.
- **Không có khung trong cảnh từ chính lưng hay từ sau–trái.** Tôi đã thử xoay máy quay quanh cô ở đúng lúc `walkC`: ở chính lưng cổng vòm hoa che cô, ở sau–trái tán cây che hết, nên không giữ khung nào. Một lượt dò các chuyến đi khác cho thấy có đoạn cô đi mà góc mặc định nhìn từ sau–trái rồi từ chính lưng (đi từ vườn sang chỗ chặt củi), nhưng hai lần thử chụp tôi không dựng lại được đúng đoạn đó, nên không có khung nào.
- Nhìn từ bên phải (90°) ở bản xa, cả hông tới mép sau nay là xô thơm; dải váy tím bên dưới còn nguyên.
- Bản gần không đổi, nên ở ngưỡng đổi bản (20–24 đơn vị) hai bản nay khác nhau thêm ở phía sau–phải (so hàng 2 và hàng 3 của tờ một vòng). Vẫn chưa có bằng chứng động qua ngưỡng — P3 của Astra còn nguyên.
- Chỉ chụp mùa thu. Ba mùa kia dùng cùng lưới với màu váy khác; chưa chụp ở xa.
- Chưa kiểm cánh sau ở tư thế ngồi (bản xa).
- Chưa đo ms/khung; chưa chạy trên Iris Xe.

## 4. Số đo đợt 4 (đầy đủ: `numbers.json`, mục `round4`)

| | Đợt 3 | Đợt 4 |
|---|---|---|
| File VRM | 18 728 880 byte | 18 729 672 (+792) |
| JS base64 nạp kèm (2 file) | 24 971 930 | 24 972 986 |
| Atlas PNG | 2 614 233 | không đổi |
| Riêng model, xa, không viền | 19 lượt vẽ / 29 662 tam giác | 19 / 29 682 |
| Riêng model, gần, có viền | 30 / 64 216 | 30 / 64 216 |
| Váy bản xa (tam giác) | 792 | 812 |

Lượt vẽ cả trang ở các khung đã nộp (đối chứng → bản sửa, mỗi model nạp một lần cho mỗi mức):

| | walkA 57 | walkA 67 | waterA 57 | waterA 67 | walkC 57 | walkC 67 |
|---|---|---|---|---|---|---|
| Cao | 203 → 197 | 189 → 189 | 196 → 195 | 195 → 195 | 192 → 192 | 192 → 192 |
| Thấp | 142 → 141 | 134 → 135 | 139 → 140 | 139 → 139 | 136 → 136 | 136 → 136 |

- Số lượt vẽ của trang xê dịch vài lượt giữa các lần nạp với **cả hai** model (vật trong cảnh đến rồi đi). Hai khung Thấp ở trên (walkA-67, waterA-57) hơn đối chứng 1 lượt, một khung (walkA-57) kém 1 lượt; nạp lại lần hai ở mức Thấp thì bản sửa ra 134 / 139 / 139 / 136 ở walkA-67 / waterA-57 / waterA-67 / walkC-57, bằng đối chứng. Model không thêm lưới hay vật liệu nào, nên tự nó không thể thêm lượt vẽ.
- Tối đa ở mức Thấp trong các khung đã chụp đợt này: 145 (đối chứng, walkA-57, lần nạp hai); bản sửa: 141. Trần 150.

## 5. File của đợt 4

- Đổi: `prototypes/c1-tomori/blender/tomori_outfit.py` (hai hằng số, phần dựng vạt), `prototypes/c1-tomori/build/outfit.glb`, `prototypes/c1-tomori/build/tomori.vrm`, `prototypes/c1-tomori/build/tomori-report.json`, `prototypes/c1-tomori/build/tomori-outfit.blend`, `dao-tomori-1.js`, `dao-tomori-2.js`, `prototypes/c1-tomori/index.html` (thêm tham số `?from=` để nạp model của đợt trước), `prototypes/c1-tomori/code-notes.md`, `numbers.json`.
- Thêm: `prototypes/c1-tomori/build/r3/` (model, lưới và script đợt 3 — bản Astra đã chấm), `prototypes/c1-tomori/page-r3.html` (chỉ để chụp đối chứng), `prototypes/c1-tomori/tools/page-yaw.js`, các kế hoạch `r4-*.json`.
- Không đổi: `prototypes/c1-tomori/page.html`, 11 chỗ thay, atlas, `paint_atlas.py`, `build_tomori.py`, `make_page.py`. Kiểm chỉ-đọc hôm nay: cả 11 chuỗi cũ vẫn khớp đúng một lần trong `dao-coi-nuoc.html` hiện tại.

**QUESTIONS (cho Astra):**
1. Hướng sau–trái không có cánh (theo đúng đề xuất "chừa váy sẫm liền bên đối diện"). Hướng đó có cần dấu nghề riêng không, hay một cánh là đủ?
2. Nếu cần khung trong cảnh từ chính lưng hoặc sau–trái để duyệt, xin chỉ định tình huống; tôi chưa tìm được chỗ không bị che.

---

# ĐỢT 3 — sửa hai P1 theo thứ tự của bản chấm, và hai P2 được giao

## 0. Tóm tắt

| Việc Astra giao | Đã làm | Ảnh chính |
|---|---|---|
| **P1 (1) · C1-01** — ở 57–67 đơn vị đọc được mũ + yếm hoặc túi, không nhờ hiệu ứng | Bản xa của trang phục (`*_L1`) được làm phẳng thành mảng lớn: **váy sẫm liền một màu**, vạt yếm ngắn hơn và đứng ra khỏi váy, túi to hơn và nhô hơn, dải eo rộng hơn. Không thêm hào quang, nhãn, không phóng nhân vật. | `r3-far-walkA-*`, `r3-far-waterA-*`, `r3-far-waterB-*`, `r3-far-walkC-*` |
| **P1 (2) · ủng mất mũi và đế** | Tìm ra **hai nguyên nhân, đều ở trang chứ không ở lưới ủng**: (a) đảo nhấp nhô ±0,06 đơn vị nhưng Tomori đứng yên trong cảnh; (b) lớp sỏi và đá lát nằm cao hơn mặt đất mà nhân vật bước lên. Sửa bằng 4 chỗ thay trong trang: thân cô theo nhịp nổi của đảo, và đế ủng đặt lên đúng mặt được vẽ. | `r3-feet-stand-*`, `r3-feet-walk-*`, `r3-feet-feed-water-*`, `r3-feet-flat-vs-gravel.jpg` |
| **P2 · độ tách áo–yếm** | Giữ mặt yếm sáng. Dải eo rộng hơn và sẫm hơn; yếm ngực có viền cùng màu dải eo; vạt ngắn lại để lộ thêm váy. | `r3-near-apron-blouse-high.jpg` |
| **P2 · gấu thu** | Dải ruy băng, đường zíc-zắc và lá ở gấu thu pha về màu váy, vẽ mảnh hơn. | `r3-near-apron-blouse-high.jpg` |

**Không làm đợt này** (P2 khác trong bản chấm, không nằm trong việc được giao): váy/yếm xuyên bến khi ngồi; bàn tay giao với vành mũ ở tư thế giật mình. Xem mục 6.

## 1. P1 (1) · C1-01 — đọc nghề ở 57–67 đơn vị

### Vì sao đợt 2 không đọc được
Ở cự ly này Tomori cao 11–14 px; một điểm ảnh ≈ 11–13 cm của cô. Bản đợt 2 có ba chỗ hỏng cùng lúc:
- tạp dề quấn gần kín hông (158°) nên từ mọi hướng thân dưới là **một khối sáng** — áo yến mạch và yếm xô thơm nhập làm một;
- phần váy lộ ra chỉ còn 26% chiều dài, lại mang tartan + ruy băng vàng + zíc-zắc + viền váy lót: **nhiều sọc nhỏ** nhấp nháy;
- trên lối sỏi (nền xám-be sáng) cả khối sáng lẫn dải sọc đều lẫn vào nền.

### Đã chọn cách nào, và vì sao là cách nhẹ nhất có tác dụng
Astra nêu ba hướng: tách sườn yếm khỏi áo ở LOD xa; lộ một mảng váy sẫm liền; nới vạt 10–15% hoặc cho túi nhô. Tôi thử lần lượt trong cảnh (đi và tưới, 57 và 67):

1. **Thử 1:** váy bản xa một màu (màu váy pha 45% về sắc sẫm của nó), vạt dài 0,58, quấn 128°→104° → có mảng sẫm ở 57, nhưng ở 67 nó còn nhạt, chưa tách khỏi vạt.
2. **Thử 2:** váy sẫm hơn (pha 85%), vạt ngắn và hẹp hơn (dài 0,52, quấn 112°→90°) → dải sẫm rõ ở cả 57 và 67; nhưng nhìn từ sau chỉ còn váy sẫm, mất hai cánh yếm, và bản xa khác bản gần quá nhiều.
3. **Bản giao:** váy pha 70%, vạt dài 0,58, quấn 138°→116°, đứng ra khỏi váy 2,2 cm → vạt sáng đủ lớn, dưới nó là dải váy sẫm cao khoảng 2 px, hai cánh yếm còn ló ra từ sau.

Ảnh của hai lần thử không giữ lại; chỉ bản giao có trong thư mục.

Tất cả chỉ nằm trong **bản xa** (`*_L1`, bản trang tự bật khi viền tắt) và trong **một ô atlas mới**; không đổi shader, không thêm vật liệu, không thêm lượt vẽ, số tam giác bản xa của váy giảm (888 → 792).

| | Bản gần (đợt 3) | Bản xa `_L1` (đợt 3) | Đợt 2 (cả hai bản) |
|---|---|---|---|
| Váy | tartan + gấu trang trí (đã dịu) + váy lót | **một màu sẫm liền**, không hoạ tiết, bỏ váy lót (thu `#4a3062`, xuân `#56428d`, hạ `#3e6598`, đông `#602841`) | tartan + gấu vàng + váy lót |
| Vạt yếm: dài (phần chiều dài váy) | 0,64 | **0,58**, đứng ra khỏi váy 2,2 cm (≈ rộng hơn 7%) | 0,74 |
| Vạt yếm: quấn mỗi bên (eo → dưới) | 158° → 138° | 138° → 116° | 158° → 138° |
| Túi | rộng 11 cm, nhô 3,4 cm | **rộng ×1,3, nhô ×1,7** về phía hông | như bản gần |
| Dải eo | 5,8 cm | 9,3 cm | 4,3 cm |

Màu yếm không đổi (`#a6b89f`, đã được chấp nhận). Mũ không đổi.

### Ảnh — đúng bộ Astra yêu cầu: đi và tưới · 57 và 67 · Cao và Thấp · cùng ánh sáng/camera · 1600×900
Bốn tình huống, mỗi tình huống có đủ bốn khung (57/67 × Cao/Thấp):

| Tình huống | Khung nguyên cỡ 1600×900 (chỉ đợt 3, không cắt, không phóng) | Ba cột TRƯỚC · ĐỢT 2 · ĐỢT 3, cắt 1:1 | Cùng ba cột, phóng 6× không làm mịn |
|---|---|---|---|
| **Đi** trên lối sỏi cạnh vòng đá, nhìn chếch trước (13:30) | `r3-far-walkA-57-high.jpg`, `r3-far-walkA-67-high.jpg`, `r3-far-walkA-57-low.jpg`, `r3-far-walkA-67-low.jpg` | `r3-far-walkA-compare-high.jpg`, `r3-far-walkA-compare-low.jpg` | `r3-far-walkA-zoom-high.jpg`, `r3-far-walkA-zoom-low.jpg` |
| **Đi** giữa hai luống, nhìn **từ sau** (8:12) | `r3-far-walkC-57-high.jpg`, `r3-far-walkC-67-high.jpg`, `r3-far-walkC-57-low.jpg`, `r3-far-walkC-67-low.jpg` | `r3-far-walkC-compare-high.jpg`, `r3-far-walkC-compare-low.jpg` | `r3-far-walkC-zoom-high.jpg`, `r3-far-walkC-zoom-low.jpg` |
| **Tưới**, chỗ đứng 2 | `r3-far-waterA-57-high.jpg`, `r3-far-waterA-67-high.jpg`, `r3-far-waterA-57-low.jpg`, `r3-far-waterA-67-low.jpg` | `r3-far-waterA-compare-high.jpg`, `r3-far-waterA-compare-low.jpg` | `r3-far-waterA-zoom-high.jpg`, `r3-far-waterA-zoom-low.jpg` |
| **Tưới**, chỗ đứng 3 | `r3-far-waterB-57-high.jpg`, `r3-far-waterB-67-high.jpg`, `r3-far-waterB-57-low.jpg`, `r3-far-waterB-67-low.jpg` | `r3-far-waterB-compare-high.jpg`, `r3-far-waterB-compare-low.jpg` | `r3-far-waterB-zoom-high.jpg`, `r3-far-waterB-zoom-low.jpg` |

Chỗ cần nhìn trong khung nguyên cỡ: Tomori ở khoảng **(602, 505)** trong `walkA-57`, **(632, 496)** trong `walkA-67`; **(1012, 356)** trong `waterA-57`, **(982, 369)** trong `waterA-67`; **(1040, 343)** trong `waterB-57`, **(1006, 358)** trong `waterB-67`; **(1031, 348)** trong `walkC-57`, **(999, 362)** trong `walkC-67` (toạ độ đầu cô, điểm ảnh từ góc trên trái).

**Về quầng phép:** quả cầu sáng đi theo Tomori là của trang, không tắt được mà không sửa trang. Trong `walkA` nó nằm cạnh vành mũ, bên trái; trong `waterA` và `waterB` nó nằm phía trên chóp mũ; ở cả ba, **thân từ vai xuống không bị nó che**. Trong `walkC` (nhìn từ sau) nó chạm chóp mũ. Vòng phép tím dưới đất lúc tưới nằm sau/ dưới chân, không phủ lên thân.

**Điều các khung này cho thấy, nói đúng như ảnh:**
- Nhìn từ trước và chếch trước (`walkA`, `waterA`, `waterB`): dưới vành mũ có một mảng sáng (yếm ngực + vạt), **ngay dưới nó là một dải tím sẫm**, cạnh hông là một chấm nâu của túi (rõ ở 57, còn 1–2 px ở 67).
- Nhìn **từ sau** (`walkC`): thấy mũ, tóc và váy sẫm; yếm chỉ còn một dải sáng hẹp ở một bên hông. Đây là hướng yếu nhất của bộ đồ ở xa.
- So với bản TRƯỚC (áo choàng), mảng kem của áo choàng vẫn to hơn mảng yếm của bộ mới.

**Ngưỡng đổi bản gần/xa** nằm ở khoảng 20–24 đơn vị (Cao, 1600×900). Hai bản khác nhau nhìn thấy được nếu soi đúng lúc đổi: `r3-lod-switch-high.jpg` (trong cảnh, ép bản gần / ép bản xa ở 20, 24, 30 đơn vị) và `sheet-after-lod.jpg` (nền trơn, thu và đông). Tôi đã rút ngắn vạt bản gần (0,74 → 0,64) để hai bản gần nhau hơn; chưa có bằng chứng động về độ êm khi máy quay đi qua ngưỡng.

## 2. P1 (2) · ủng mất mũi và đế trên sỏi

### Nguyên nhân — đo được, không phải lưới ủng
Làm đúng phép thử Astra nêu: cùng tư thế trên mặt phẳng và trên lối sỏi, nhìn ngang mắt cá, rồi đo.

- **Lưới ủng không hỏng.** Trong Blender đế ủng ở 0,2 cm trên mặt đất (giày gốc: 0). Trên mặt phẳng, cùng tư thế, ủng có đủ mũi, gót, đế và ống liền bàn chân: `r3-feet-flat-vs-gravel.jpg`.
- **Nguyên nhân (a) — đảo nhấp nhô, Tomori thì không.** Trang cho cả nhóm `island` trôi lên xuống `sin(0,31·t)·0,06` đơn vị. Tomori (`P_.root`) gắn thẳng vào cảnh, không theo. Khi đảo ở đỉnh nhịp, mặt đất dâng 0,06 đơn vị (≈ 8 cm của cô) qua ủng; khi ở đáy nhịp, cô lơ lửng 0,06. Áo choàng dài trước đây che mất chuyện này. Ảnh đợt 2 tình cờ chụp gần đỉnh nhịp.
- **Nguyên nhân (b) — sỏi và đá lát nằm trên mặt đất mà nhân vật bước.** `groundAt` trả về độ cao đất nền; dải sỏi được vẽ cao hơn 0,02–0,05, đá rời trên đó cao tới 0,08. Đứng trên lối đi là đứng *trong* lớp lát.

Cộng lại, ở chỗ tập phép lúc đảo ở đỉnh nhịp, đế ủng đợt 2 nằm **dưới mặt được vẽ 0,096–0,112 đơn vị (≈ 13–15 cm)** — tới mắt cá. Đó chính là "hai ống nâu kết thúc đột ngột".

### Cách sửa — đúng nguyên nhân, không nâng cả người một hằng số
Bốn chỗ thay trong trang (số 8–11 trong `prototypes/c1-tomori/tools/make_page.py`; chi tiết ở `prototypes/c1-tomori/code-notes.md`):
1. Gốc của Tomori cộng thêm nhịp nổi của đảo (tắt dần khi cô bay).
2. `treadAt(x, z)`: mặt lát cao hơn đất nền bao nhiêu tại một điểm — dải sỏi tính bằng đúng công thức mặt cắt của trang; đá rời dò bằng một tia xuống riêng lưới đá.
3. `treadPlant()`: sau khi chân đã vào tư thế, lấy bốn điểm đế (khớp mắt cá và khớp ngón, trừ độ cao lúc nghỉ) và dịch gốc sao cho **điểm đế thấp nhất nằm đúng trên mặt được vẽ dưới nó**. Vì tính từ tư thế thật nên chân trụ chạm đất ở từng pha bước, không trượt, không lơ lửng.
4. Ghi độ cao nghỉ của bốn điểm đế lúc nạp model.

Chỉ áp dụng khi cô đứng hoặc đi ngoài trời trên đất nền. Ngồi, quỳ, trong nhà, trên cầu, trên bến, đang bay: giữ như cũ (chỉ cộng nhịp nổi, vì ghế, sàn, bến cũng nổi theo đảo).

### Ảnh — đứng và hai pha bước, Cao và Thấp, ngang mắt cá, ĐỢT 2 | ĐỢT 3 cùng máy quay
| Ảnh | Nội dung |
|---|---|
| `r3-feet-stand-high.jpg`, `r3-feet-stand-low.jpg` | Đứng tập phép trên vòng đá lát: chếch trước, chính diện, chính lưng, chếch sau khi đảo ở **đỉnh** nhịp; và chếch trước khi đảo ở **đáy** nhịp. |
| `r3-feet-walk-high.jpg`, `r3-feet-walk-low.jpg` | Bước trên lối sỏi: pha một chân trụ, pha hai chân gần đất, pha chân sau rời đất. |
| `r3-feet-feed-water-high.jpg`, `r3-feet-feed-water-low.jpg` | Cho gà ăn (lối sỏi) và tưới vườn (đất luống, không có lớp lát — chỉ do nhịp nổi). |
| `r3-feet-flat-vs-gravel.jpg` | Cùng ba tư thế trên mặt phẳng (trang thử) và trên lối sỏi (trong cảnh). |
| `compare-practice-front-low.jpg`, `compare-practice-back-low.jpg`, `compare-practice-back-quarter-high.jpg`, `compare-feed-high.jpg` | Lại đúng bốn góc Astra đã nêu, toàn thân, TRƯỚC | SAU. |

Nhãn mỗi ô ghi số đo của khung đó. Bảng đầy đủ trong `numbers.json` (mục `soles`), đo bằng `prototypes/c1-tomori/tools/page-soles.js`:

| Điểm đế thấp nhất so với mặt được vẽ (đơn vị đảo; âm = chìm) | Đợt 2 | Đợt 3 |
|---|---|---|
| Đứng tập phép, đỉnh nhịp nổi | −0,112 | +0,006 |
| Đứng tập phép, đáy nhịp nổi | +0,008 (lơ lửng; chỗ không có lớp lát: +0,06) | +0,006 |
| Cho gà ăn, đỉnh nhịp | −0,095 | −0,001 |
| Tưới vườn, đỉnh nhịp | −0,061 | 0,000 |
| Bước, bốn pha đã chụp (Cao) | −0,049 … −0,103 | −0,016 … +0,024 |

(1 đơn vị đảo ≈ 1,35 m của Tomori; 0,01 đơn vị ≈ 1,35 cm.)

**Giới hạn còn lại của cách sửa này:**
- Cả người chỉ có một độ cao: khi một gót đứng trên viên đá rời, bàn chân kia hở mặt sỏi tới ~0,03 đơn vị (≈ 4 cm). Trong ảnh đứng (đợt 3, Cao) gót phải đang trên một viên đá như vậy.
- Đá cuội trang trí quanh vòng đá (`prop pebble`) không nằm trong phép dò: lúc bước qua, đế có thể chìm tới 0,03 đơn vị (khung `walk-n9` trong `numbers.json`: −0,014 ở Cao, −0,029 ở Thấp).
- Vị trí đá rời thay đổi theo mỗi lần nạp trang, nên khung chụp lại sẽ không trùng từng viên.
- Chưa đo ms/khung của `treadPlant` trong trang; mỗi tia dò đá ≈ 0,05 ms trên máy này, tối đa bốn tia một khung, và không dò lại cho bàn chân đứng yên.
- Mun, gà và các vật cầm tay: tôi không đổi và không kiểm xem chúng có theo nhịp nổi của đảo không.

## 3. P2 · độ tách áo – yếm – váy, và gấu thu

`r3-near-apron-blouse-high.jpg`: ĐỢT 2 | ĐỢT 3, cùng máy quay, bốn góc cận (tưới trước hàng rào tối dưới nắng sáng, tập phép chính diện, bên trái, chếch sau).

- **Dải eo** là ranh giới lớn giữa áo và yếm: rộng 5,8 cm (đợt 2: 4,3 cm), màu sẫm hơn (thu `#627152`; đợt 2 `#70805f`). Nơ, dây yếm và viền gấu tạp dề cùng màu đó.
- **Yếm ngực** có viền cùng màu dải eo dọc hai bên và mép trên, nên mép yếm là một đường trên nền áo.
- **Vạt** ngắn lại (0,74 → 0,64 chiều dài váy): váy lộ 36% thay vì 26%.
- **Gấu thu:** ruy băng `#e0aa42` → `#9f745d` và hẹp hơn; zíc-zắc → `#aa8072`, nét mảnh hơn, biên độ nhỏ hơn; lá nhỏ hơn và pha 45% về màu váy. Ba mùa kia giữ nguyên gấu.
- Mặt yếm vẫn là `#a6b89f`; không làm đậm cả yếm.

## 4. Bằng chứng khác của đợt 3 (model đã đổi nên chụp lại toàn bộ)

- 43 tờ `compare-<góc>-<high|low>.jpg`: cùng danh sách góc với đợt 2, **TRƯỚC | SAU (đợt 3)**. Vế TRƯỚC là khung của phiên chụp đợt 2 (trang đang chạy lúc đó); vế SAU chụp lại hôm nay.
- `sheet-after-four-seasons-turnaround.jpg`, `sheet-after-hat-levels.jpg`, `sheet-after-poses.jpg`, `sheet-after-lod.jpg`, `sheet-atlas.jpg`: chụp lại trên trang thử nền trơn — **không** phải ánh sáng của đảo.
- `numbers.json`: số đo đợt 3. Ảnh thô ở `stage/` (tiền tố `r3-`).

**Cách chụp (đường tắt, khai rõ):**
- Trang thật bản thử `prototypes/c1-tomori/page.html` (trang đang chạy + 11 chỗ thay). "ĐỢT 2" trong các tờ ba cột và các tờ chân là `prototypes/c1-tomori/page-r2.html`: model đợt 2 (bản sao trong `prototypes/c1-tomori/build/r2/`) + 7 chỗ thay của đợt 2 trên trang hiện tại.
- Save đảo cấp 10 bơm thẳng (`prototypes/c1-tomori/tools/page-save.js`), không chơi tay. Việc Tomori làm, mùa, thời tiết quang, ẩn UI: ép bằng `prototypes/c1-tomori/tools/page-setup.js`. Giờ, số bước mô phỏng, máy quay, và **đồng hồ cảnh** (để đặt đảo ở đỉnh/đáy nhịp nổi): `prototypes/c1-tomori/tools/page-tomo.js`.
- Khung "đi" lấy bằng cách cho mô phỏng chạy đến lúc cô đang bước rồi giữ khung; pha bước là pha tình cờ ở bước đó, giống nhau giữa các bản vì cùng kịch bản.
- Ảnh chân: máy quay ngắm vào điểm cách mặt đất dưới cô 0,16 đơn vị, không ngắm theo đầu cô, để hai bản dùng **cùng một máy quay** dù cô đứng cao thấp khác nhau.
- Chrome điều khiển qua CDP (`prototypes/c1-tomori/tools/shoot.mjs`, `PT_PORT=9383`). Không lỗi console ở mọi phiên chụp.

## 5. Số đo đợt 3 (đầy đủ trong `numbers.json`)

| | Trước | Đợt 2 | Đợt 3 |
|---|---|---|---|
| File VRM | 21 047 556 byte | 18 745 684 | **18 728 880** |
| JS base64 nạp kèm | 28 063 540 (3 file) | 24 994 338 (2 file) | **24 971 930** (2 file) |
| Atlas PNG | — | 2 626 262 | 2 614 233 |
| Riêng model, gần, có viền | 29 lượt vẽ / 67 344 tam giác | 30 / 64 216 | 30 / 64 216 |
| Riêng model, xa, không viền | 18 / 35 696 | 19 / 29 758 | 19 / **29 662** |
| Váy bản xa (tam giác) | — | 888 | 792 |

Trang, góc mặc định 57 và 67 đơn vị, ba bản nạp nối tiếp trong cùng một giờ, cùng máy quay:

| Lượt vẽ cả trang | Trước | Đợt 2 | Đợt 3 |
|---|---|---|---|
| Cao · lúc tưới | 211 | 195 | 195 |
| Cao · lúc đi giữa luống | 208 | 192 | 192 |
| Thấp · lúc tưới | 146 | 139 | **139** |
| Thấp · lúc đi giữa luống | 143 | 136 | 136 |

- Đợt 3 không thêm lượt vẽ nào so với đợt 2. Tối đa ở mức Thấp trong mọi khung đã chụp: 139 (≤ 150).
- Các tờ `compare-*` ghi lượt vẽ TRƯỚC theo phiên đợt 2; trang đang chạy từ đó đã được phiên khác sửa (hơn khoảng 1 lượt ở mọi góc), nên hiệu số trên nhãn các tờ đó chỉ để tham khảo. Hai góc không so được đã đánh dấu `comparable:false` trong `numbers.json`.
- **Chưa đo ms/khung**, chưa chạy trên Iris Xe.

## 6. Việc còn mở sau đợt 3

1. **P2 · váy/yếm xuyên bến khi ngồi** — chưa sửa. Lò xo váy chỉ biết va chân. (Từ đợt 3 cô nổi cùng bến và ghế, nên khoảng lệch do nhịp nổi không còn; phần vải phồng và xuyên ván thì còn nguyên: `compare-fish-sit-front-high.jpg`, `compare-fish-sit-side-high.jpg`, `compare-sunset-sit-high.jpg`.)
2. **P2 · bàn tay giao với vành mũ ở tư thế giật mình** — chưa sửa: `sheet-after-poses.jpg`, hai ô cuối.
3. Nhìn từ sau ở 57–67 đơn vị, yếm chỉ là một dải hẹp (mục 1).
4. Hai bản gần/xa khác nhau thấy được ở ngưỡng 20–24 đơn vị (mục 1).
5. Một bàn chân có thể hở ~4 cm khi bàn kia đứng trên đá rời; đá cuội trang trí chưa được tính (mục 2).
6. Bốn chỗ thay cho bàn chân đụng vào `stepAgent`, `applyVRM`, `loadVRM` của trang — vùng phiên khác đang sửa; cần so lại lúc nhập.
7. Như đợt 2: chấm bi khăn bị kéo dài; hình vẽ sẵn trên da gốc còn dưới quần áo; chỏm tóc tai hiện khi bỏ mũ; ảnh `compare-fly-high.jpg` lệch khung; ảnh quỳ nhặt trứng bị rào và Mun che chân.

---

## Báo cáo đợt 3

**STATUS:** Đợt 3 xong, chờ Astra chấm. Chưa nhập vào trang.

**SUMMARY:** (1) Bản xa của bộ đồ thành mảng lớn: váy sẫm liền, vạt yếm sáng ngắn hơn đứng ra khỏi váy, túi to và nhô hơn. (2) Ủng bị cắt là do trang: đảo nhấp nhô mà Tomori không theo, và lớp sỏi/đá nằm trên mặt đất cô bước; sửa bằng 4 chỗ thay để đế ủng đặt lên mặt được vẽ. (3) Dải eo rộng và sẫm hơn, yếm ngực có viền, vạt ngắn lại; gấu thu dịu đi.

**FILES CHANGED:**
- Ghi đè: `dao-tomori-1.js`, `dao-tomori-2.js` (model đợt 3).
- Sửa: `prototypes/c1-tomori/blender/tomori_outfit.py`, `prototypes/c1-tomori/blender/atlas_layout.json`, `prototypes/c1-tomori/tools/paint_atlas.py`, `prototypes/c1-tomori/tools/make_page.py` (11 chỗ thay), `prototypes/c1-tomori/tools/page-tomo.js`, `prototypes/c1-tomori/index.html`, `prototypes/c1-tomori/code-notes.md`.
- Mới: `prototypes/c1-tomori/tools/page-soles.js`, `prototypes/c1-tomori/tools/page-ground.js`, `prototypes/c1-tomori/tools/page-survey-ground.js`, `prototypes/c1-tomori/page-r2.html` (chỉ để so sánh).
- Bằng chứng: `production/qa/evidence/C1/` (ảnh đợt 3, `numbers.json`, `notes.md`); đợt 2 chuyển vào `production/qa/evidence/C1/round2/`.
- **Không đụng:** `dao-coi-nuoc.html`, `dao-model-*.js`, `design/`, `tools/orchestra/`, `production/briefs/`, `review-astra-1.md`. Không commit.

**VERIFIED:**
- `node tools/orchestra/check-page.mjs prototypes/c1-tomori/page.html` → `0 failed`; cả 11 chỗ thay khớp đúng một lần với trang hiện tại.
- Không lỗi console ở mọi phiên chụp, kể cả một lượt đi hết ngày (15 mốc giờ từ 6:30 đến 23:00): ngồi, quỳ, trong nhà, ngủ chỉ cộng nhịp nổi; bay không cộng.
- Số đo đế ủng ở 11 khung × 2 mức × 2 bản; lượt vẽ ở 10 khung × 2 mức × 3 bản.
- Khối licence của VRM không đổi (script dựng tự kiểm và sẽ dừng nếu khác).

**REQUESTS:**
- Người điều phối: nếu Astra duyệt, nhập 11 chỗ thay theo `prototypes/c1-tomori/code-notes.md`, thêm 2 file `dao-tomori-*.js`, đổi `ASSET_V`.
- Cần một lượt đo ms/khung trên Iris Xe (model và `treadPlant`).
- Người giữ trang: Tomori trước nay không theo nhịp nổi của đảo; nếu sinh vật khác cũng vậy thì cùng một cách sửa áp dụng được.

**QUESTIONS (cho Astra):**
1. Nhìn từ sau ở xa, yếm chỉ còn một dải hẹp bên hông. Có cần dấu nghề từ sau ở 57–67 không, hay "mũ + yếm" từ trước và chếch trước là đủ đóng C1-01?
2. Bản gần và bản xa giờ khác nhau rõ hơn (váy trơn, vạt ngắn). Có chấp nhận chỗ đổi ở 20–24 đơn vị không, hay muốn bản gần cũng dùng váy trơn?
3. Khi một gót đứng trên đá rời, bàn chân kia hở ~4 cm. Chấp nhận, hay muốn bỏ đá rời khỏi phép tính và để đá che đế?

**RISKS:**
- Bốn chỗ thay cho bàn chân nằm trong mã phiên khác đang sửa; `make_page.py` sẽ báo lỗi nếu chuỗi gốc đổi, không vá bừa.
- `treadAt` chép công thức mặt cắt dải sỏi của `loadPaths`; nếu ai đổi độ cao dải sỏi mà không đổi ở đây, đế sẽ lệch đúng bằng chỗ đổi.
- Cache `ASSET_V` cũ sẽ giữ model đợt 2 nếu quên đổi số.

---

# Từ đợt 2, còn hiệu lực (bản đầy đủ: `production/qa/evidence/C1/round2/notes-round2.md`)

- **Cách làm:** Tomori vẫn là VRM gốc (mặt, tóc, xương, biểu cảm, khối licence nguyên vẹn). Trang phục dựng thủ tục trong Blender (`prototypes/c1-tomori/blender/tomori_outfit.py`), vẽ atlas 2048² bốn mùa bốn góc (`prototypes/c1-tomori/tools/paint_atlas.py`), ghép vào VRM ở mức JSON/BIN (`prototypes/c1-tomori/tools/build_tomori.py`): bỏ áo/quần/giày cũ, cắt da bị che (10 022 → 6 856 tam giác), thêm 14 mesh `C1_*` (7 phần × 2 mức), 3 vật liệu MToon, 6 chuỗi lò xo váy. Đổi mùa chỉ là dời `map.offset`.
- **Thiết kế cận** (Astra giữ): tạp dề quấn xô thơm nhạt `#a6b89f` trên áo yến mạch `#d9c7a5`; một túi da `#98604a` miệng sáng bên hông phải; nơ lệch sau hông trái; tay xắn trên khuỷu; gấu sát cổ ủng nâu `#674936`; mũ chóp vành rộng ngả 17°, chỉ nửa trước vành ngả; nỉ chàm `#49405a` thu/đông, rơm xuân/hạ; dải mũ đất nung `#a76b4e`.
- **Bốn mùa:** xuân váy tím trơn + khăn hồng; hạ váy xanh gingham + ủng cao su ô liu; thu váy tím tartan + khăn vàng; đông váy mận fair-isle + khăn len, tay dài, tất len. Cùng hình túi và sắc yếm cả bốn mùa.
- **Mốc mũ theo cấp:** ≤ 4 dây thừng + miếng vá; ≥ 5 dải đất nung + nơ; ≥ 9 thêm lông vũ sáng. Mũ ẩn trong nhà, khi ngủ, khi trú lều; váy ẩn khi đắp chăn.
- **Licence:** `VRMC_vrm.meta` không đổi một byte (script so trước/sau và dừng nếu khác); thêm `asset.extras.derivedBy`. Điều khoản gốc vẫn áp dụng: phi thương mại, không CC0, không phân phối lại/bán lại, không ngụ ý được pixiv bảo trợ.
- **Vì sao yếm nhạt hơn `#788563`:** màu đó ra `#9a9a69` trên màn hình, gần trùng cỏ; ảnh A/B ở `production/qa/evidence/C1/round2/sheet-apron-value-far.jpg`.
