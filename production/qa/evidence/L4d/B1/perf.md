# L4d vòng B1: nhà + tháp (Vector, 2026-12-03)

Máy: GTX 1660 SUPER, Chrome không đầu, canvas 1904×985, save mới, mùa thu, 12h, trời quang. "Dựng hết" = xem trước bậc cao
nhất của mọi khu (`GrowArt.apply`). "Trước" = trang ngay trước vòng B1 (đã có `drawReport`). Chưa đo trên Iris Xe.

## Đã làm gì

- `blender/trim_sheet.py`: **atlas kiến trúc chung** 1024×1024 (256 px mỗi đơn vị), mỗi dải lặp theo chiều ngang: ngói gỗ rêu
  (4 hàng), đá phiến (3 hàng), đá xây hàng (3 hàng), đá hộc, vữa, gỗ sẫm, ván, vải bạt, sơn trung tính, sắt, kính. Chi tiết
  dựng thành lưới cao độ thật trong scene "TrimSheet" rồi render Cycles từ trên xuống: màu × AO, và pháp tuyến. Công trình nhỏ
  ở các vòng sau dùng lại atlas này. Ảnh: `blender-trim-sheet.jpg`.
- `blender/house.py`: nhà + tháp dựng lại theo đúng số đo của `buildHouse` (sàn, cửa, cửa sổ, tháp, ống khói, hiên giữ nguyên
  chỗ nên nội thất, lối đi và các dấu I1 không đổi). Nóc võng 0,16; mái là các hàng ngói xếp chồng có bậc thật, mép mái hất
  nhẹ; xà vát cạnh; ống khói đá hộc thon, lệch từng lớp; hai cửa mái có má áp sát mái (bốn khối nêm trắng đã hết); con sơn
  dưới mái, đuôi kèo; cửa sổ lõm có khung, cánh chớp và bồn hoa; tháp đá xây từng hàng, cửa sổ có bệ và lanh tô, nón đá phiến
  nghiêng, trăng lưỡi liềm; ban công, nhà kính, dây cờ. AO nướng vào màu đỉnh (dò tia trên chính lưới này).
- Ba mức chi tiết và một **bản bóng nhẹ**; mỗi mức gồm một mesh thân và một mesh mái (mái vẫn nhấc lên được). Các bậc là các
  đoạn chỉ số liền nhau theo thứ tự 1-2, 1-3, 1+, 2+, 3+, 4+, 5+, nên đổi bậc chỉ là `setDrawRange`.
- `dao-house.js` (1 101 852 byte): lưới nén gzip 618 920 byte (vị trí Int16, pháp tuyến Int8, UV Uint16, màu
  Uint8), atlas màu WebP 72 502 byte (alpha = kính phát sáng), atlas pháp tuyến WebP 133 706 byte.
- Trang: `loadHouse` thay vỏ thủ tục bằng nhà mới; `houseLod` đổi mức theo khoảng cách (gần < 34, giữa < 75, xa; mức Thấp lùi
  một bậc); kính sáng theo `anim.glass` (tới 2,4, vẫn > 1 cho bloom); bản bóng nhẹ chỉ có tam giác trong lúc vẽ bản đồ bóng
  (giống proxy của mặt đất). Nếu `dao-house.js` không nạp được thì vỏ thủ tục cũ vẫn còn.
- Giữ nguyên của trang: cửa ra vào trên bản lề, biển hiệu, đèn hiên, đèn sương, vạch đếm ở hiên, dây pha lê, chong chóng mèo,
  kính nhà kính, toàn bộ nội thất và đồ vải.

## Tam giác của nhà mới

| | Thân | Mái | Cộng (mọi dải) | Bậc 5 đang hiện |
|---|---|---|---|---|
| LOD0 | 16 224 | 9 346 | 25 570 | 24 776 |
| LOD1 | 5 686 | 3 804 | 9 490 | 9 084 |
| LOD2 | 1 819 | 1 021 | 2 840 | 2 703 |
| Bản bóng | 106 | 264 | 370 | 350 |

Vỏ cũ ở bậc 5: khoảng 177 000 tam giác trong 42 mesh của các dải `house`, 30 (Thấp) đến 42 (Cao) mesh đổ bóng.
LOD0 ở bậc 5 là 24 776 tam giác, hơn mức 20 000 của skill mục 3 khoảng một phần tư: phần hơn là ngói nổi, đá nhô và hoa ở
cự ly gần; LOD1 và LOD2 nằm trong ngân sách.

## `drawReport` trước → sau

"Nhà" = các dải `house …` của `buildHouse` cộng `loadHouse` (không gồm cối nước, nội thất).

| Đảo | Mức | Góc | Lượt vẽ cả cảnh | Tam giác cả cảnh | Lượt vẽ đổ bóng | Tam giác đổ bóng | Nhà: lượt vẽ | Nhà: tam giác | Nhà: mesh đổ bóng |
|---|---|---|---|---|---|---|---|---|---|
| Save mới | Thấp | wide | 222 → 222 | 341 926 → 341 715 | 25 → 25 | 149 926 → 149 926 | 2 → 2 | 2 004 → 2 004 | 0 → 0 |
| Save mới | Thấp | iso | 153 → 161 | 324 897 → 326 147 | 25 → 25 | 149 926 → 149 926 | 2 → 2 | 2 004 → 2 004 | 0 → 0 |
| Save mới | Cao | wide | 224 → 224 | 917 612 → 917 161 | 77 → 76 | 246 452 → 246 132 | 2 → 2 | 2 004 → 2 004 | 1 → 1 |
| Save mới | Cao | iso | 156 → 166 | 893 394 → 896 006 | 69 → 69 | 228 692 → 228 692 | 2 → 2 | 2 004 → 2 004 | 1 → 1 |
| Dựng hết | Thấp | wide | 427 → 387 | 1 005 463 → 832 985 | 55 → 29 | 346 194 → 188 888 | 58 → 18 | 176 946 → 4 679 | 30 → 4 |
| Dựng hết | Thấp | iso | 357 → 327 | 974 430 → 811 779 | 53 → 28 | 345 618 → 188 852 | 55 → 17 | 176 274 → 11 024 | 28 → 3 |
| Dựng hết | Cao | wide | 429 → 386 | 1 581 149 → 1 414 806 | 139 → 104 | 474 788 → 299 538 | 58 → 18 | 176 946 → 11 060 | 42 → 8 |
| Dựng hết | Cao | iso | 365 → 325 | 1 545 060 → 1 395 940 | 128 → 96 | 456 356 → 282 062 | 55 → 17 | 176 274 → 26 716 | 39 → 7 |

Lượt vẽ cả cảnh dao động vài đơn vị giữa các lần đo (chim, hạt), nên ở save mới (nhà chưa dựng) hai cột coi như bằng nhau.
Trong 18 lượt vẽ còn lại của nhà, 2 là vỏ mới (thân + mái); 16 là đồ của trang giữ nguyên: cánh cửa, kính cửa, biển, đèn,
vạch đếm, dây pha lê, chong chóng, ba tấm kính nhà kính. Bản bóng nhẹ không nằm trong cột "mesh đổ bóng" vì nó không có tam
giác ở pass cảnh; nó thêm 2 lượt vẽ và 350 tam giác vào mỗi lần vẽ bản đồ bóng.

## `perfReport(['low','high'])` trước → sau (góc rộng, cả khung)

| Đảo | Mức | Lượt vẽ | Tam giác | ms/khung (bench) | CPU pass cảnh có bóng (ms) |
|---|---|---|---|---|---|
| Save mới | Thấp | 251 → 251 | 434 769 → 434 636 | 3.63 → 3.66 | 2.595 → 2.594 |
| Save mới | Cao | 320 → 319 | 1 210 989 → 1 210 854 | 5.86 → 5.85 | 3.345 → 3.12 |
| Dựng hết | Thấp | 489 → 426 | 1 294 584 → 965 226 | 5.22 → 4.88 | 3.998 → 3.748 |
| Dựng hết | Cao | 592 → 518 | 2 102 876 → 1 762 269 | 6.46 → 6.26 | 4.743 → 4.783 |

Tam giác trong pass bóng (đảo dựng hết, mức đang chạy lúc đo): 474 468 → 299 538;
vật đổ bóng 131 → 99. Thời gian ms trên máy này dao động khoảng ±1 ms, nên chỉ coi lượt vẽ và tam giác là kết quả chắc chắn.
Số thô: `numbers-before.json`, `numbers-after.json`.

## Ảnh (trong thư mục này)

- Trước | sau, cự ly gần, mức Cao, từng bậc: `compare-close-t1-high.jpg` … `compare-close-t5-high.jpg`; mặt sau bậc 5:
  `compare-back-t5-high.jpg`; cự ly gần mức Thấp: `compare-close-t5-low.jpg`.
- Góc mặc định, đảo dựng hết: `compare-default-max-high.jpg`, `compare-default-max-low.jpg`.
- 18h và 22h ở bậc 5: `compare-close-t5-18h.jpg`, `compare-close-t5-22h.jpg`.
- Mở mái: `compare-roof-open-t5.jpg`.
- Chỉ có bản sau: `after-porch-t5-high.jpg` (hiên, sát đất), `after-gable-t5-high.jpg` (đầu hồi và ống khói).
- Blender: `blender-house-previews.jpg` (LOD0, LOD1, LOD2 ở bậc 5; mặt sau; bậc 1; hiên), `blender-trim-sheet.jpg`.
- Các ảnh lẻ `before-*.jpg`, `after-*.jpg` là nguồn của các ảnh ghép. Góc gần: `[-4.1,10.3,13.2] -> [0.8,2.6,-3.6]`.

## Tự chấm theo art bible mục 8 (ý kiến của Vector, chưa phải duyệt)

- (a) tiêu điểm đọc dưới 1 giây: đạt ở góc mặc định; mái có hàng lối rõ, tháp và ống khói tách nền.
- (b) giờ và mùa: 12h, 18h, 22h đã xem; cửa sổ sáng ấm lúc 18h và 22h. **Mùa đông chưa xem** (vật liệu mới đã qua `addSnow`,
  nhưng chưa chụp).
- (c) chất thủ công: đạt hơn bản cũ (ngói từng hàng, đá lệch, gỗ vát); không còn vân gỗ kéo giãn trên các mặt lớn.
- (d), (g): không đụng tới. (e): không đụng tới. (f): DOF và bloom giữ nguyên.

## Chưa kiểm
- Iris Xe; mức Vừa và Tối đa trong ảnh; mùa đông (tuyết trên mái mới), mưa.
- Khoảnh khắc đổi mức chi tiết khi kéo máy quay (có khoảng trễ 1,5 đơn vị, chưa xem bằng mắt khi chuyển động).
- Một save chơi thật lên từng bậc (ảnh dùng xem trước `GrowArt.apply('house', t)`); cảnh nâng cấp `revealTest` chỉ qua smoke.
- Trình duyệt không có `DecompressionStream` sẽ rơi về vỏ cũ (chưa thử).
- Cỏ đâm xuyên chân nhà, gà chồng nhau, Tomori lẹm khúc gỗ: chưa đụng (thuộc các vòng sau).

## Vòng 2: sửa theo Gemini (`gemini-r1.md`)

P1:
1. **Thanh nóc**: vòng 1 tôi cắt thanh nóc ở chỗ tháp bắt đầu (tưởng tháp đứng trên nóc; thật ra tháp cách nóc 0,2).
   Giờ là một khúc gỗ liền từ đầu hồi này tới đầu hồi kia, võng 0,16 theo mái (`build_roof`).
2. **Miếng vá mái**: chuyển sang dải `1-2` nên chỉ hiện ở bậc 1; làm bằng dải ván `#a0704c` có khe, không còn vàng.
3. **Dây pha lê tím** là của trang (lô `CR` trong `buildHouse`), nằm thấp hơn mặt ngói hiên mới. Đã dời ra trước diềm hiên và
   hạ xuống: `1.85-.2·sin → 1.6-.14·sin`, `z 2.92 → 3.03`. Dây cờ của nhà mới cũng hạ xuống dưới xà hiên.
4. **Ống khói**: dải đá hộc trong atlas đổi mạch vữa từ `#4d3221` tối sang `#6e6156`, đá về `#8f8880` / `#7d766e`, gờ nổi
   thấp hơn gần một nửa; AO nướng của ống khói còn 45%; các lớp đá lệch ±0,007 (trước ±0,018); đá nhô ít và dẹt hơn.
   AO của cả atlas dịu đi (0,5 + 0,5·AO).

P2:
- Hoa bồn cửa sổ: thành khóm, mỗi bông 5 cánh có nhụy, theo cụm cùng màu ở hai tầng cao, lá nhọn rủ qua mép bồn, một đệm lá
  bên dưới. Hoa trên mái bậc 5 cũng là bông có cánh.
- Đá móng, chân tháp, chân ống khói: đá xây hàng pha ấm về `#8f8880`, mạch vữa sáng hơn; hàng đá sát đất ngả xanh ẩm
  (màu đỉnh), hàng thứ hai một nửa.
- Rêu mái: ngả xanh theo từng góc ngói quanh chân ống khói, hai hốc cửa mái và dọc rìa mái, cộng các đệm rêu dẹt ở đúng
  những chỗ đó. Lượng rêu trong atlas giữ như vòng 1 (đã thử tăng cả atlas: mái ngả ô liu, bỏ).
- Trăng lưỡi liềm trên tháp: dày và vàng hơn (`#d8a63c`). Trong game đỉnh tháp thường nằm trong một đám mây, nên ảnh
  `r2-tower-top-t5-high.jpg` và `r2-tower-crescent-crop.jpg` **chụp khi đã ẩn mây** bằng lệnh từ ngoài trang.
- Mùa đông: `r2-winter-close-t5-high.jpg`, `r2-winter-gable-t5-high.jpg`, `r2-winter-default-max-high.jpg` (`U.snow` = 1).
  Tuyết phủ mái nhà, mái hiên, cửa mái, miệng ống khói, vẫn thấy bậc các hàng ngói. **Nón tháp không nhận tuyết** vì mặt
  nón dốc hơn ngưỡng của `addSnow`; tôi để nguyên.

Kích thước: `dao-house.js` 1 159 807 byte (vòng 1: 1 101 852). Bậc 5: LOD0 27 554 tam giác (vòng 1: 24 776; thêm
do hoa có cánh, lá và đệm rêu), LOD1 9 480, LOD2 2 703, bản bóng 350. LOD0 hơn mức 20 000 của skill khoảng 38%.

`drawReport` trước → vòng 1 → vòng 2:

| Đảo | Mức | Góc | Lượt vẽ cả cảnh | Tam giác cả cảnh | Tam giác đổ bóng | Nhà: lượt vẽ | Nhà: tam giác |
|---|---|---|---|---|---|---|---|
| Save mới | Thấp | wide | 222 → 222 → 221 | 341 926 → 341 715 → 341 714 | 149 926 → 149 926 → 149 926 | 2 → 2 → 2 | 2 004 → 2 004 → 2 004 |
| Dựng hết | Thấp | wide | 427 → 387 → 386 | 1 005 463 → 832 985 → 833 234 | 346 194 → 188 888 → 188 888 | 58 → 18 → 18 | 176 946 → 4 679 → 4 691 |
| Dựng hết | Thấp | iso | 357 → 327 → 317 | 974 430 → 811 779 → 810 952 | 345 618 → 188 852 → 188 852 | 55 → 17 → 17 | 176 274 → 11 024 → 11 432 |
| Dựng hết | Cao | wide | 429 → 386 → 389 | 1 581 149 → 1 414 806 → 1 415 699 | 474 788 → 299 538 → 299 858 | 58 → 18 → 18 | 176 946 → 11 060 → 11 468 |
| Dựng hết | Cao | iso | 365 → 325 → 325 | 1 545 060 → 1 395 940 → 1 398 891 | 456 356 → 282 062 → 282 062 | 55 → 17 → 17 | 176 274 → 26 716 → 29 506 |

`perfReport(['low','high'])`, góc rộng, trước → vòng 1 → vòng 2:

| Đảo | Mức | Lượt vẽ | Tam giác | ms/khung (bench) |
|---|---|---|---|---|
| Save mới | Thấp | 251 → 251 → 253 | 434 769 → 434 636 → 434 879 | 3.63 → 3.66 → 4.43 |
| Save mới | Cao | 320 → 319 → 322 | 1 210 989 → 1 210 854 → 1 211 657 | 5.86 → 5.85 → 5 |
| Dựng hết | Thấp | 489 → 426 → 426 | 1 294 584 → 965 226 → 965 477 | 5.22 → 4.88 → 5.6 |
| Dựng hết | Cao | 592 → 518 → 520 | 2 102 876 → 1 762 269 → 1 763 478 | 6.46 → 6.26 → 7.06 |

Cột ms của vòng 2 cao hơn vòng 1 khoảng 0,7 ms ở ba trong bốn dòng trong khi lượt vẽ và tam giác không đổi; tôi coi đó là
nhiễu của máy (đã ghi ±1 ms) nhưng chưa đo lặp lại để chắc. Số thô: `numbers-r2.json`.

Kiểm: `check-page` → `ok script 1 (675236 bytes)`, `0 failed`; smoke trên save mới → `pass: true, fail: [], errors: 0`
(chạy trước lần chỉnh trăng lưỡi liềm cuối cùng, lần chỉnh đó chỉ đổi lưới trong `dao-house.js`); console trang rỗng.

Ảnh vòng 2 (tiền tố `r2-`): trước | sau `r2-compare-close-t1-high.jpg` … `r2-compare-close-t5-high.jpg`,
`r2-compare-back-t5-high.jpg`, `r2-compare-close-t5-18h.jpg`, `r2-compare-close-t5-22h.jpg`, `r2-compare-roof-open-t5.jpg`,
`r2-compare-default-max-high.jpg`, `r2-compare-default-max-low.jpg`, `r2-compare-close-t5-low.jpg`; ảnh lẻ `r2-porch-t5-high.jpg`,
`r2-gable-t5-high.jpg`, ba ảnh mùa đông, hai ảnh đỉnh tháp; Blender `r2-blender-house-previews.jpg` (LOD0/1/2, mặt sau, bậc 1,
bậc 2, hiên, ống khói, đỉnh tháp) và `r2-blender-trim-sheet.jpg`. Các ảnh `r2-*` trừ `r2-close-t5-high`, hai ảnh đỉnh tháp và
ảnh Blender được chụp trước lần chỉnh trăng lưỡi liềm; phần còn lại của nhà không đổi giữa hai lần.

Chưa kiểm ở vòng 2: Iris Xe; mưa/giông; mức Vừa/Tối đa; lúc đổi mức chi tiết khi máy quay chuyển động; save chơi thật lên
từng bậc; mùa xuân và hạ.
