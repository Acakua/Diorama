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
