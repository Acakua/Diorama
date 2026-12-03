# L4d vòng B2: lối sỏi cuội (Vector, 2026-12-03)

Máy: GTX 1660 SUPER, Chrome không đầu, canvas 1904×985, save mới, mùa thu, 12h, trời quang. "Dựng hết" = xem trước bậc cao
nhất của mọi khu (`GrowArt.apply`). "Trước" = trang ngay sau vòng B1. Chưa đo trên Iris Xe.

## Đã làm gì

- `blender/paths.py`: **dải đá cuội nướng** 1024×256 (256 px mỗi đơn vị, lặp theo chiều dài lối). Đá hộc nhiều cỡ (ô Voronoi,
  to ở giữa lối, nhỏ dần ra mép) nằm trong khe đất `#4d3221`, đá xám ấm `#8f8880` / `#7d766e`, vài viên đá phiến, rêu `#5f6c34`
  bò từ mép vào. Mép lối không có đường cắt: viên nào thiếu thì alpha = 0 và mặt đất hiện ra. Dựng thành lưới cao độ thật
  trong scene "PathSheet", render Cycles từ trên xuống (màu × AO, rồi pháp tuyến). Cùng file có một dải đá trơn cho viên nổi
  và một dải sơn trung tính cho hoa. Hai lưới viên nổi (gần 18 tam giác, xa 12) dựng bằng bmesh. Ảnh: `blender-cobble-sheet.jpg`.
- `dao-paths.js` (103 515 byte): atlas màu có alpha, atlas pháp tuyến, hai lưới viên nổi.
- Trang, `loadPaths`: dựng **một dải lưới mỏng** chạy theo đúng `PATHS` trên mặt đất (4 điểm mỗi mặt cắt, hơi vồng, pháp
  tuyến theo địa hình), qua cả mặt cầu; **hoa ven lối** (thân + 5 cánh) và thân nấm nằm chung lưới đó; **viên nổi** là một
  `InstancedMesh` khoảng 4,5 viên mỗi đơn vị, có hình gần và hình xa. Các bậc là đoạn chỉ số liền nhau: mạng gần (bậc 2),
  các lối còn lại (bậc 3), mặt cầu, rồi hoa (bậc 4). `pathLod`: viên nổi hình gần khi máy quay cách tâm đảo < 42, hình xa
  < 85, ngoài đó không vẽ; mức Thấp lùi một bậc.
- Cỏ: lá cỏ trong phạm vi 0,45 quanh tim lối không còn được giữ lại (trước 0,3), nên không còn cỏ đâm qua mặt lát. Lá bị
  loại vẫn dùng đúng các số ngẫu nhiên cũ, nên phần còn lại của thảm cỏ giữ nguyên bố cục.
- Mùa đông: vật liệu lối có đoạn shader riêng: tuyết lấp khe đất, chỉ phủ mờ mặt đá, nên lối vẫn đọc được (sỏi cũ không nhận
  tuyết; dùng `addSnow` thường thì lối trắng xóa).
- Giữ của trang: mũ nấm phát sáng (đổi quả cầu dày sang khối 80 tam giác), búi cỏ lối mòn bậc 0, đá bước bậc 1-2, đèn đường.
  Nếu `dao-paths.js` không nạp được thì 2 715 viên sỏi cũ và hoa cũ vẫn còn.

## Tam giác và lượt vẽ của lối (đảo dựng hết)

| | Trước | Sau |
|---|---|---|
| Dải lát + hoa + thân nấm | 217 200 (sỏi) + 33 788 (hoa, nấm) | 3 393 |
| Viên nổi | (là chính số sỏi trên) | 294 viên × 18 = 5 292 (gần), × 12 = 3 528 (xa), 0 (rất xa) |
| Mũ nấm phát sáng | nằm trong 33 788 | 1 600 |
| Tổng khi nhìn gần, mức Cao | 250 988 | 10 285 |
| Lượt vẽ | 3 | 3 (dải lát, viên nổi, mũ nấm) |

## `drawReport` trước → sau

"Lối" = các dải `paths …` của `buildYard` cộng `loadPaths` (không gồm đèn đường của `buildPlaces`).

| Đảo | Mức | Góc | Lượt vẽ cả cảnh | Tam giác cả cảnh | Lối: lượt vẽ | Lối: tam giác |
|---|---|---|---|---|---|---|
| Save mới | Thấp | wide | 195 → 204 | 333 514 → 332 809 | 1 → 1 | 2 390 → 2 390 |
| Save mới | Thấp | iso | 141 → 152 | 320 827 → 320 144 | 1 → 1 | 2 390 → 2 390 |
| Save mới | Cao | wide | 197 → 203 | 908 480 → 907 069 | 1 → 1 | 2 390 → 2 390 |
| Save mới | Cao | iso | 145 → 153 | 889 326 → 887 928 | 1 → 1 | 2 390 → 2 390 |
| Dựng hết | Thấp | wide | 361 → 359 | 824 766 → 577 855 | 3 → 2 | 250 988 → 4 993 |
| Dựng hết | Thấp | iso | 303 → 302 | 805 469 → 562 086 | 3 → 3 | 250 988 → 8 521 |
| Dựng hết | Cao | wide | 363 → 363 | 1 407 467 → 1 163 386 | 3 → 3 | 250 988 → 8 521 |
| Dựng hết | Cao | iso | 300 → 300 | 1 392 010 → 1 149 693 | 3 → 3 | 250 988 → 10 285 |

Lượt vẽ cả cảnh dao động vài đơn vị giữa các lần đo (chim, hạt); ở save mới lối chỉ là búi cỏ lối mòn và không đổi.

## `perfReport(['low','high'])` trước → sau (góc rộng, cả khung)

| Đảo | Mức | Lượt vẽ | Tam giác | ms/khung (bench) |
|---|---|---|---|---|
| Save mới | Thấp | 230 → 236 | 426 303 → 435 860 | 3.8 → 3.7 |
| Save mới | Cao | 299 → 304 | 1 203 463 → 1 200 448 | 5.79 → 5.76 |
| Dựng hết | Thấp | 398 → 402 | 956 859 → 720 230 | 5.1 → 5.06 |
| Dựng hết | Cao | 494 → 497 | 1 755 246 → 1 509 571 | 6.24 → 6 |

Thời gian ms dao động khoảng ±1 ms trên máy này; lượt vẽ và tam giác là kết quả chắc chắn. Số thô: `numbers-before.json`,
`numbers-after.json` (đo trước khi thêm đoạn shader tuyết; đoạn đó không đổi lượt vẽ hay tam giác).

## Ảnh (trước | sau)

- Cận lối trước nhà và sân, mức Cao: `compare-path-close-max-high.jpg`, `compare-yard-max-high.jpg`; mức Thấp:
  `compare-path-close-max-low.jpg`, `compare-yard-max-low.jpg`.
- Mỗi bậc `paths` 0-4 (các khu khác dựng hết): `compare-yard-paths0-high.jpg` … `compare-yard-paths4-high.jpg`.
- Cầu: `compare-bridge-max-high.jpg`. 18h có đèn: `compare-yard-max-18h.jpg`. Mùa đông: `compare-yard-max-winter.jpg`,
  và `after-default-max-winter.jpg` (chỉ có bản sau).
- Góc mặc định: `compare-default-max-high.jpg`, `compare-default-max-low.jpg`.
- Blender: `blender-cobble-sheet.jpg` (trên: dải lát đặt trên nền cỏ qua alpha; giữa: màu; dưới: pháp tuyến).

## Kiểm

- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` → `ok script 1 (683421 bytes)`, `0 failed`.
- Smoke trên save mới → `pass: true, fail: [], errors: 0`; `GrowArt.v3bPathCheck()` trả về 0 lỗi; console trang rỗng.

## Tự chấm theo art bible mục 8 (ý kiến của Vector)

- (a) lối đọc rõ là lối lát đá ở góc gần và góc mặc định, không tranh tiêu điểm với nhà.
- (b) 12h, 18h và mùa đông đã xem; đêm và mưa chưa.
- (c) đá hộc xếp tay trong đất, mép lởm chởm có rêu: thủ công hơn hàng cầu sỏi đều cỡ; không còn cỏ đâm xuyên.
- (d)-(g): không đụng tới.

## Chưa kiểm

- Iris Xe; mức Vừa/Tối đa; mưa, đêm 22h; xuân và hạ.
- Tomori đi trên lối: chỉ qua smoke (chạy 30×), chưa nhìn bằng mắt bàn chân trên mặt lát (dải lát cao hơn mặt đất 2-3,6 cm).
- Lúc viên nổi đổi hình hoặc biến mất khi máy quay lùi xa.
- Save chơi thật lên từng bậc `paths` (ảnh dùng xem trước).
- Số lá cỏ sau khi nới vùng trống quanh lối (tôi không đếm lại).
- Tấm đất sân trước nhà (shader mặt đất) giữ nguyên; Gemini từng chê nó nhạt.

---

## Vòng 2 (sau `gemini-r1.md`: 6,5/10, FAIL)

### P0: vệt đen cắt ngang lối ở mỗi U nguyên

- Nguyên nhân đúng như Gemini chỉ: lưới `PathGrid` đặt đỉnh ở tâm điểm ảnh nên nửa điểm ảnh ngoài cùng hai bên của khung
  camera trực giao không có hình học, Cycles nướng nền đen vào đó.
- Sửa trong `blender/paths.py`: lưới nướng thêm 3 cột mỗi bên lấy dữ liệu **lặp tuần hoàn** (`x % WIDTH`) và 3 hàng mỗi
  bên lặp mép, nên khung camera được phủ kín. Hạt đá cũng lùi khỏi mép trên/dưới ít nhất bán kính + 12 điểm ảnh.
- Đọc điểm ảnh (trung bình RGB mọi hàng của `blender/out/paths/cobble_albedo_rgb.png`): cột 0 / 1 / 1022 / 1023 =
  **103,5 / 102,9 / 105,9 / 104,5** (vòng 1: cột 0 = 85, cột 1 = 116, cột cuối = 81). Pháp tuyến: 168,2 / 167,6 / 168,5 / 168,4.
  Chênh trung bình giữa cột cuối và cột đầu (chỗ nối khi lặp) là 3,2 mức, giữa hai cột kề nhau ở mép là 2,6, ở giữa ảnh là 1,4.
  Ảnh `r2-blender-cobble-sheet.jpg` xếp hai ô liền nhau, mũi tên đỏ chỉ chỗ nối.
- **Atlas của B1 có cùng lỗi** (`blender/trim_sheet.py` dựng lưới cùng cách) nên tôi sửa luôn và nướng lại; lưới nhà không
  đổi, `dao-house.js` đóng gói lại (1 160 167 byte). Sau sửa, `trim_albedo.png` cột 0 / 1 / 1022 / 1023 = 105,6 / 105,0 / 106,1 /
  106,0 (trung bình RGB mọi hàng). Số ghi lúc sửa, đo trên vùng hàng khác: cột 0 từ 86,9 lên 118,7, cột 1 là 118,0.
  B1 đã PASS trước lần nướng lại này; ảnh B1 chưa chụp lại.

### P1: mép lối cắt cứng, viên sát mép bị xén

- Trong atlas: đá kết thúc ở khoảng 1,22 bán kính (hết "ngón" dài), nền dưới đá là tấm đất + rêu mềm loang ra ngoài viên,
  alpha làm mềm (làm nhòe 15 điểm ảnh × 4 lần, cộng nhiễu, `smoothstep`), rêu rìa nhiều hơn. Không viên nào chạm mép ảnh
  nên không còn viên bị xén phẳng.
- Trên trang: dải lát thành **decal trong suốt** (`transparent`, `alphaTest .03`, không ghi độ sâu, `renderOrder -1`,
  `polygonOffset`), màu đỉnh có alpha. Mỗi đoạn lối kéo dài 0,3 quá hai đầu và mặt cắt đầu/cuối có alpha 0, nên lối không
  còn dừng ở một đường thẳng; mặt cầu cũng mờ dần hai đầu.
- Dải lát lúc đầu có ghi độ sâu: lượt AO của trang (đọc độ sâu) vẽ một đường viền đứt nét quanh mép dải và một mảng mờ chữ
  nhật ở đầu đoạn, thấy rõ trên nền tuyết. Bỏ ghi độ sâu thì hết (ảnh `r2-path-close-max-winter.jpg`).

### P1: mùa đông khe thành lưới trắng

- Vòng 1 tuyết lấp khe trước. Giờ tuyết là lớp phủ mỏng đều có nhiễu, không phân biệt khe hay đá:
  \( s = u_{snow}\,(0{,}03 + 0{,}30\,n(2{,}1\,p) + 0{,}09\,n(8\,p)) \), màu trộn về `vec3(.78,.82,.88)`; riêng ở rìa dải lát
  (alpha thấp) \( s \) tiến về \( 0{,}5\,u_{snow} \) để mép hòa vào nền tuyết.
- Ảnh: `r2-yard-max-winter.jpg`, `r2-path-close-max-winter.jpg`, `r2-default-max-winter.jpg`, `r2-compare-yard-max-winter.jpg`.

### P2 đã làm

- Đá trong atlas: bóp méo miền ±8 điểm ảnh (hết cạnh Voronoi thẳng), mặt cắt viên `(mép − khe) / 8`.
- Viên nổi: dẹt hơn (cao 2,5–4 cm, vai ở 0,78–0,9 chiều cao), hình gần 6 cạnh (18 tam giác), hình xa 5 cạnh (15, vòng 1 là 12);
  màu = xám bảng màu chia cho `#8a8279` nên rơi đúng `#8f8880` / `#7d766e` / `#9b8f80` / `#857a6e`. Viên nổi giờ đặt ngay
  dưới mặt dải lát chừng 4 mm (vòng 1 chân viên chìm dưới dải nên chỉ thấy chóp), chân viên tối dần về 0,34 trong màu đỉnh,
  để ở mức Thấp (không có AO) viên vẫn "ngồi" trên mặt lát.
- Cỏ trên mặt cầu: `buildGrass` bỏ lá trong \( |x - x_{cầu}| < 1{,}15 \) và \( |z - z_{cầu}| < 0{,}45 \), cùng cách ghi đè không đổi chuỗi
  ngẫu nhiên.
- Mũ nấm phát sáng gộp vào lưới hoa (`path flowers`): chỉ hàng texel trên cùng phát sáng, cường độ theo đèn đường. Bớt
  một lượt vẽ và 1 600 tam giác của `buildYard`.

### Tam giác và lượt vẽ của lối (đảo dựng hết, save mới chạy lại)

| | Trước | Vòng 1 | Vòng 2 |
|---|---|---|---|
| Dải lát | 217 200 (sỏi) | nằm trong 3 393 | 1 902 |
| Hoa + nấm (thân và mũ) | 33 788 | 3 393 − dải lát, + 1 600 (mũ) | 2 049 |
| Viên nổi | (chính là sỏi) | 294 × 18 / × 12 | 293 × 18 = 5 274 (gần), 293 × 15 = 4 395 (xa), 0 (rất xa) |
| Tổng khi nhìn gần, mức Cao | 250 988 | 10 285 | **9 225** |
| Lượt vẽ | 3 | 3 | 3 (dải lát, hoa + nấm, viên nổi) |

`dao-paths.js`: 103 515 → **113 402 byte** (vòng 1 → vòng 2).

### `drawReport` trước → vòng 1 → vòng 2

| Đảo | Mức | Góc | Lượt vẽ cả cảnh | Tam giác cả cảnh | Lối: lượt vẽ | Lối: tam giác |
|---|---|---|---|---|---|---|
| Save mới | Thấp | wide | 195 → 204 → 203 | 333 514 → 332 809 → 332 557 | 1 → 1 → 1 | 2 390 → 2 390 → 2 390 |
| Save mới | Thấp | iso | 141 → 152 → 146 | 320 827 → 320 144 → 319 864 | 1 → 1 → 1 | 2 390 → 2 390 → 2 390 |
| Save mới | Cao | wide | 197 → 203 → 202 | 908 480 → 907 069 → 906 677 | 1 → 1 → 1 | 2 390 → 2 390 → 2 390 |
| Save mới | Cao | iso | 145 → 153 → 151 | 889 326 → 887 928 → 887 534 | 1 → 1 → 1 | 2 390 → 2 390 → 2 390 |
| Dựng hết | Thấp | wide | 361 → 359 → 363 | 824 766 → 577 855 → 576 809 | 3 → 2 → 2 | 250 988 → 4 993 → 3 951 |
| Dựng hết | Thấp | iso | 303 → 302 → 301 | 805 469 → 562 086 → 561 659 | 3 → 3 → 3 | 250 988 → 8 521 → 8 346 |
| Dựng hết | Cao | wide | 363 → 363 → 364 | 1 407 467 → 1 163 386 → 1 162 823 | 3 → 3 → 3 | 250 988 → 8 521 → 8 346 |
| Dựng hết | Cao | iso | 300 → 300 → 303 | 1 392 010 → 1 149 693 → 1 148 258 | 3 → 3 → 3 | 250 988 → 10 285 → 9 225 |

Ngoài lối, so với vòng 1 chỉ có `buildGrass` giảm 180–320 tam giác (cỏ mặt cầu) và `buildYard` giảm 1 lượt vẽ, 1 600 tam giác
(mũ nấm cũ); phần còn lại là dao động của sinh vật và hạt. Số thô: `numbers-r2.json`.

### `perfReport(['low','high'])`: trang trước B2 và trang vòng 2, đo xen kẽ trong cùng một phiên

Hôm nay máy chậm hơn hôm đo vòng 1 (Blender đang mở và vừa nướng), nên số ms của `numbers-r2.json` không so được với
`numbers-before.json`. Tôi đo lại cả hai trang xen kẽ (trước, vòng 2, trước, vòng 2); mỗi ô ghi hai lần đo.

| Đảo | Mức | Lượt vẽ: trước → vòng 2 | Tam giác: trước → vòng 2 | ms/khung (bench): trước → vòng 2 |
|---|---|---|---|---|
| Save mới | Thấp | 227 / 232 → 227 / 227 | 426 357 → 424 455 | 5.28 / 4.92 → 5.11 / 5.64 |
| Save mới | Cao | 296 / 303 → 298 / 299 | 1 201 457 → 1 197 661 | 6.62 / 6.08 → 5.92 / 5.86 |
| Dựng hết | Thấp | 400 / 398 → 402 / 400 | 957 161 → 708 230 | 6.63 / 9.16 → 6.76 / 6.81 |
| Dựng hết | Cao | 497 / 495 → 495 / 495 | 1 755 168 → 1 508 724 | 7.54 / 9.42 → 7.72 / 7.62 |

Trong mức nhiễu của máy này (±1–2 ms hôm nay) không thấy dải lát trong suốt làm chậm khung hình. Số thô: `numbers-r2-ab.json`.

### Ảnh vòng 2

- Từng ảnh: `r2-yard-max-high.jpg`, `r2-path-close-max-high.jpg`, `r2-bridge-max-high.jpg`, `r2-yard-paths0-high.jpg` …
  `r2-yard-paths4-high.jpg`, `r2-yard-max-18h.jpg`, `r2-yard-max-22h.jpg`, `r2-default-max-high.jpg`, `r2-default-max-low.jpg`,
  `r2-yard-max-low.jpg`, `r2-path-close-max-low.jpg`, `r2-yard-max-winter.jpg`, `r2-path-close-max-winter.jpg`,
  `r2-default-max-winter.jpg`.
- Trước | vòng 2: `r2-compare-<tên>.jpg` cho yard-max-high, path-close-max-high, bridge-max-high, yard-paths0…4-high,
  yard-max-18h, default-max-high, default-max-low, yard-max-low, path-close-max-low, yard-max-winter. Không có ảnh "trước"
  cho 22h, cận lối mùa đông và góc mặc định mùa đông.
- Blender: `r2-blender-cobble-sheet.jpg` (hai ô atlas liền nhau trên nền cỏ, nền đất, nền tuyết, rồi pháp tuyến).

### Kiểm vòng 2

- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` → `ok script 1 (685904 bytes) / 0 failed`.
- Smoke trên save mới, chạy hai lần (lần cuối trên file cuối cùng, run `vector-L4d-B2-r2-final`) → `pass: true, fail: [],
  errors: 0`; `GrowArt.v3bPathCheck()` → `[]`.
- Console trang rỗng suốt bộ ảnh và lúc đo.

### Chưa kiểm ở vòng 2

- Iris Xe; mức Vừa/Tối đa; mưa; xuân và hạ.
- Tomori đi trên lối bằng mắt (chỉ qua smoke); lúc viên nổi đổi hình khi máy quay chuyển động; save chơi thật lên từng bậc.
- Thứ tự vẽ của dải lát trong suốt với nước, khói, sương ở góc máy lạ (dải vẽ trước mọi vật trong suốt khác và không ghi
  độ sâu; các góc đã chụp đều đúng).
- Bản dự phòng khi `dao-paths.js` không nạp được (không chạy thử lại ở vòng này).
- Bộ ảnh B1 sau khi nướng lại atlas nhà (nhà có mặt trong các ảnh r2 góc sân và góc mặc định, tôi không thấy khác).
- Viền sẫm răng cưa quanh viên nổi khi nhìn rất gần ở mức Cao là do lượt AO sẵn có của trang, không sửa.
