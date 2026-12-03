# L4d vòng B4: công trình nhỏ + vật giữ chỗ

Ngày đo: 2026-12-03. Máy: GTX 1660 SUPER (ANGLE D3D11), Chrome qua `tools/orchestra/playtest.mjs`, khung 1920×1080.
Chưa commit. Người chấm: Vector tự chấm (`self-review.md` cùng thư mục).

## Đã đổi gì

### Blender
- `blender/small.py` dựng 10 mesh trong một scene, dùng lại `Builder`, `roof_rows`… của `blender/house.py` nên ngói, gỗ, vữa,
  đá lấy đúng các ô atlas kiến trúc B1. Xuất `blender/out/small/small.json` + `small.bin`; `blender/pack_small.py` đóng gói
  thành `dao-small.js` (842 295 byte, **không chứa ảnh texture nào**: dùng lại atlas màu + pháp tuyến của `dao-house.js`).
- Mỗi mesh có 3 LOD; mỗi LOD chia đoạn chỉ số theo **băng bậc** (ví dụ cầu: "0-1" thân cây đổ, "1-2" cầu ván, "2-3" trụ đầu
  lan can, "2+" vòm đá + lan can, "3+" mái ngói + đèn). AO bắn tia trong Blender, nhân vào màu đỉnh; phần chỉ có ở bậc sau
  không làm tối phần của bậc trước.
- `blender/small_preview.py` render ảnh xem trước (`blender-*.jpg` trong thư mục này).

Tam giác theo LOD (số sau "L0:" là từng băng theo thứ tự cột "Băng bậc"):

| Mesh | Băng bậc | LOD0 | LOD1 | LOD2 (cũng là bản bóng) | Theo băng |
|---|---|---|---|---|---|
| bridge | 0-1, 1-2, 2-3, 2+, 3+ | 6 363 | 2 526 | 580 | L0: 721+824+176+1714+2928 · L1: 324+380+112+634+1076 · L2: 72+104+32+208+164 |
| dock | 1+, 2+, 3+, 4+ | 4 587 | 2 278 | 775 | L0: 994+676+600+2317 · L1: 493+401+308+1076 · L2: 203+144+92+336 |
| coop | 1-2, 1+, 2+, 3+ | 3 601 | 1 895 | 395 | L0: 64+995+902+1640 · L1: 48+547+514+786 · L2: 8+93+66+228 |
| mill | 1+, 2+, 3+ | 5 442 | 2 468 | 738 | L0: 2662+808+1972 · L1: 1242+700+526 · L2: 474+214+50 |
| sails | 1+ | 564 | 348 | 188 | L0: 564 · L1: 348 · L2: 188 |
| camp | 0-1 | 2 603 | 1 411 | 528 | L0: 2603 · L1: 1411 · L2: 528 |
| pillar | 1+ | 606 | 346 | 108 | L0: 606 · L1: 346 · L2: 108 |
| crystal | 1+ | 96 | 96 | 24 | L0: 96 · L1: 96 · L2: 24 |
| rune | 1+ | 192 | 192 | 192 | L0: 192 · L1: 192 · L2: 192 |
| cap | 1+ | 396 | 204 | 126 | L0: 396 · L1: 204 · L2: 126 |

Trụ phòng thủ = `pillar` + `crystal` + `rune` + `cap`, mỗi thứ một `InstancedMesh` cho cả 3 trụ (như trước).

### Trang (`dao-coi-nuoc.html`)
- `loadSmall()` chạy sau `loadHouse()`, dùng chính vật liệu atlas của nhà (`anim.arch`). Mỗi công trình **1 mesh, 1 lượt vẽ**
  (cối xay 2: thân + cánh quay; trụ 4 lượt instanced cho cả 3 trụ). Bậc và LOD chọn bằng `geometry.groups`/`drawRange`,
  không tạo mesh theo bậc.
- `smallLod()` mỗi khung: LOD0 khi cách máy quay < 30, LOD1 < 72, xa hơn LOD2; mức Thấp lùi một bậc. Góc chuẩn (rộng, iso, mặc
  định): Cao = LOD1, Thấp = LOD2; cận cảnh: Cao = LOD0, Thấp = LOD1. Bóng luôn vẽ LOD2 (`onBeforeShadow`).
- Vật thủ tục cũ (cối xay, cánh, cầu, bến, nhà thuyền, chuồng gà, lều, vòng đá, khúc gỗ, hòm, trụ) được gỡ khi bản mới nạp
  xong. Nếu `dao-small.js` không nạp được thì vật cũ giữ nguyên (đã thử bằng bản tạm đổi tên file: không lỗi, cối xay cũ hiện).
- Hook `GrowArt` của bridge/dock/coop/mill/house được bọc để đặt băng bậc; `GrowArt.shown[z]` ghi bậc đang hiện.
- Đèn (kính đèn cầu, bến, chuồng, lều, cửa sổ cối xay) là dải phát sáng trong cùng mesh, sáng theo `lanternMat`/than trại;
  rune trên trụ sáng theo tinh thể.
- **Mặt nạ cỏ** `artBare(x,z)`: mái cầu, sàn bến trên bờ, nhà thuyền, chái + sân chuồng gà, xe đẩy cối xay, giá cần, ghế,
  thềm hiên, chân cối nước. Lá cỏ vẫn được tạo (giữ chuỗi `rng()`), chỉ đặt scale 0. Quanh trại cắt ngắn bằng uniform
  `U.camp`/`U.campK`, chỉ khi nhà còn bậc 0.
- Tomori lẹm khúc gỗ: khúc gỗ mới đẽo phẳng mặt trên, đặt vuông góc hướng lửa, mặt ngồi cao 0.236
  (`compare-camp-seat-close-high.jpg`).
- Chuỗi `rng()`: checksum hoa, thẻ lá, tán, meadow trước = sau; chỉ checksum cỏ đổi (do scale 0 ở vùng mặt nạ).

### Thay đổi ngoài brief (cần người điều phối biết)
1. Giá cần câu dời từ (4, 4.2) sang (6.25, 5.55): chỗ cũ nằm trong sân gà bậc 3.
2. Cọc cuối dây cờ cối xay dời vào trong đảo (cọc cũ đứng ngoài mép đảo, lơ lửng).
3. Cối xay 2 cánh → 4 cánh (hai cánh cuốn bớt vải).
4. Mái cầu cao hơn (đỉnh 1.94) để Tomori đội mũ đi lọt.
5. Lều, vòng đá, khúc gỗ, hòm ở trại giờ đổ bóng (trước không).

## Số đo

"saved" = save mới (nhà bậc 0, có trại). "max" = xem trước mọi khu bậc cao nhất **kể cả chuồng gà bậc 3 và 3 trụ cấp 10**
(khác cách đo B3, nên không so thẳng với bảng B3). Trước = trang ngay trước B4. Một lượt đo mỗi bên.
Số đầy đủ: `numbers-before.json`, `numbers-after.json`.

### drawReport (lượt vẽ cảnh chính, tam giác, vật đổ bóng, tam giác đổ bóng)

| Trạng thái | Lượt vẽ | Tam giác | Vật đổ bóng | castTris |
|---|---|---|---|---|
| saved-low-wide | 198 → 198 | 330 509 → 325 976 | 26 → 28 | 145 978 → 146 806 |
| saved-low-iso | 144 → 145 | 317 822 → 315 599 | 26 → 28 | 145 978 → 148 655 |
| saved-low-default | 200 → 198 | 330 513 → 325 976 | 26 → 28 | 145 978 → 146 806 |
| saved-high-wide | 201 → 200 | 918 057 → 914 938 | 79 → 81 | 254 928 → 256 722 |
| saved-high-iso | 145 → 146 | 897 928 → 898 650 | 71 → 73 | 237 168 → 242 214 |
| saved-high-default | 199 → 198 | 918 053 → 915 817 | 79 → 81 | 254 928 → 257 605 |
| max-low-wide | 384 → 372 | 585 924 → 516 304 | 32 → 35 | 187 440 → 189 992 |
| max-low-iso | 327 → 308 | 568 086 → 505 798 | 31 → 34 | 187 404 → 196 861 |
| max-low-default | 384 → 370 | 585 846 → 516 222 | 32 → 35 | 187 440 → 189 992 |
| max-high-wide | 387 → 372 | 1 185 641 → 1 123 370 | 108 → 111 | 311 014 → 320 471 |
| max-high-iso | 326 → 309 | 1 169 718 → 1 117 571 | 99 → 102 | 293 218 → 313 576 |
| max-high-default | 388 → 370 | 1 185 325 → 1 123 048 | 107 → 110 | 310 694 → 320 151 |

Cột castTris đếm theo đoạn vẽ chính của vật đổ bóng; lượt bóng thật của các mesh B4 vẽ LOD2 nên nhẹ hơn số này.

### perfReport (cả khung, gồm lượt bóng và hậu kỳ)

| Trạng thái | Mức | calls | Tam giác | benchMs | gpuFrame | cpuFrame |
|---|---|---|---|---|---|---|
| saved | low | 235 → 232 | 421 380 → 417 665 | 4.43 → 4.06 | 0.565 → 0.532 | 1.48 → 1.473 |
| saved | high | 304 → 306 | 1 205 780 → 1 203 491 | 6.15 → 6 | 2.969 → 2.663 | 3.114 → 2.27 |
| max | low | 429 → 419 | 716 193 → 649 123 | 5.82 → 6.14 | 0.78 → 0.8 | 1.742 → 1.968 |
| max | high | 525 → 513 | 1 529 810 → 1 470 091 | 6.27 → 6.31 | 2.814 → 2.839 | 2.877 → 2.846 |

ms nằm trong mức nhiễu của một lượt đo; không kết luận nhanh/chậm từ cột ms.

### Theo owner (lượt vẽ / tam giác / vật đổ bóng / castTris)

max-high-wide:

| Owner | Trước | Sau |
|---|---|---|
| `Seas.build` | 1 / 9 163 / 0 / 0 | 1 / 8 883 / 0 / 0 |
| `buildAtmos` | 27 / 2 108 / 0 / 0 | 28 / 2 110 / 0 / 0 |
| `buildDefence` | 4 / 1 032 / 1 / 96 | (không còn) |
| `buildPlaces` | 50 / 56 712 / 5 / 728 | 41 / 37 730 / 4 / 700 |
| `buildYard` | 20 / 88 736 / 4 / 28 556 | 8 / 35 592 / 3 / 28 448 |
| `loadSmall` | (không có) | 9 / 11 165 / 6 / 9 689 |

max-low-wide:

| Owner | Trước | Sau |
|---|---|---|
| `Seas.build` | 1 / 9 163 / 0 / 0 | 1 / 8 883 / 0 / 0 |
| `buildAtmos` | 26 / 2 106 / 0 / 0 | 30 / 2 114 / 0 / 0 |
| `buildDefence` | 4 / 1 032 / 1 / 96 | (không còn) |
| `buildPlaces` | 50 / 56 712 / 2 / 68 | 41 / 37 730 / 1 / 40 |
| `buildYard` | 20 / 88 736 / 3 / 28 552 | 8 / 35 592 / 2 / 28 444 |
| `loadSmall` | (không có) | 9 / 3 810 / 6 / 2 784 |

saved-low-wide:

| Owner | Trước | Sau |
|---|---|---|
| `Seas.build` | 1 / 9 163 / 0 / 0 | 1 / 8 883 / 0 / 0 |
| `buildAtmos` | 27 / 2 108 / 0 / 0 | 29 / 2 112 / 0 / 0 |
| `buildCamp` | 4 / 6 063 / 0 / 0 | 2 / 2 724 / 0 / 0 |
| `buildDefence` | 4 / 1 032 / 1 / 96 | (không còn) |
| `buildYard` | 12 / 5 054 / 4 / 552 | 10 / 3 218 / 4 / 552 |
| `loadSmall` | (không có) | 6 / 1 950 / 3 / 924 |

Tổng các owner có thay đổi ở max-high-wide: 102 lượt vẽ / 157 751 tam giác → 87 lượt / 95 480 tam giác (−15 lượt, −62 271 tam giác, khớp tổng của bảng drawReport).
Phần còn lại trong `buildPlaces`/`buildYard` là vật không thuộc B4 (cối nước, vườn, đống củi, gà…).

Hình học không đổi từ lúc đo: lần dựng lại cuối chỉ đổi màu đỉnh vải cánh quạt (bảng tam giác ở trên đọc từ
`blender/out/small/small.json` cuối cùng, khớp số lúc đo), nên không đo lại.

## Ảnh

Mỗi tên có ba file `before-<tên>.jpg`, `after-<tên>.jpg`, `compare-<tên>.jpg` (trái trước, phải sau), 49 tên:
`boathouse-18h`, `boathouse-back-18h`, `boathouse-back-close-high`, `boathouse-back-close-low`, `boathouse-back-winter`, `boathouse-close-high`, `boathouse-close-low`, `bridge-18h`, `bridge-close-high`, `bridge-close-low`, `bridge-t0-high`, `bridge-t1-high`, `bridge-t2-high`, `bridge-winter`, `camp-18h`, `camp-close-high`, `camp-close-low`, `camp-seat-18h`, `camp-seat-close-high`, `camp-seat-close-low`, `camp-winter`, `coop-18h`, `coop-close-high`, `coop-close-low`, `coop-t1-high`, `coop-t2-high`, `coop-winter`, `default-max-high`, `default-max-low`, `default-max-winter`, `dock-18h`, `dock-close-high`, `dock-close-low`, `dock-t1-high`, `dock-t2-high`, `dock-t3-high`, `dock-winter`, `mill-18h`, `mill-close-high`, `mill-close-low`, `mill-t1-high`, `mill-t2-high`, `mill-winter`, `pillar-18h`, `pillar-close-high`, `pillar-close-low`, `pillar-lv1-high`, `pillar-lv5-high`, `pillar-winter`.

`default-max-*` = góc mặc định, đảo dựng hết. `*-t<n>-high` = bậc n của công trình đó. `pillar-lv1/lv5` = trụ cấp 1/5.
Ảnh xem trước Blender: `blender-bridge.jpg`, `blender-dock.jpg`, `blender-coop.jpg`, `blender-mill.jpg`, `blender-camp.jpg`,
`blender-pillar.jpg`.

Ảnh "after" chụp trên file cuối cùng (sau lần chỉnh màu vải cánh quạt).

## Kiểm

Trên run fresh với file cuối:
- `node tools/orchestra/check-page.mjs`: `ok script 1 (704569 bytes)`, `0 failed`.
- `tools/orchestra/smoke-page.js`: `pass true`, `fail []`, `errors 0`.
- `pathCheck`, `farmPathCheck`, `waterPathCheck`, `sitePathCheck`, `v3bPathCheck`, `marksPathCheck`: `[]`.
- `campPathCheck`: `fire:spot:brew`, `tent:spot:brew`, `crate:spot:harvest`; `meadowPathCheck`: 2 mục `glow mushroom`.
  **Cả 5 mục này có y hệt trên trang trước B4** (đã chạy cùng script trên bản trước B4).
- Checksum trước/sau (run fresh cả hai): hoa `[112, -699550726]`, tán, thẻ lá `-71299731`, meadow `540` giống nhau;
  cỏ `-245378266` → `-417223824` (do mặt nạ cỏ).
- Đã xem bằng mắt: 12h, 18h, 22h, mùa đông, Thấp và Cao, mọi bậc cầu/bến/chuồng/cối xay, trụ cấp 1/5/10, Tomori ngồi khúc gỗ.

## Chưa kiểm
- Iris Xe hay bất kỳ máy nào khác; mức Vừa và Tối đa (chỉ smoke `quality.*`, chưa xem ảnh).
- Xuân, hạ, mưa.
- Chuyển LOD khi máy quay đang chuyển động (có thể giật hình ở ngưỡng 30 và 72).
- Một save chơi thật lên từng bậc, và hoạt cảnh reveal khi nâng bậc (các bậc ở đây là bản xem trước).
- Cảnh phòng thủ ban đêm (tia bắn từ trụ mới), Tomori ngủ/ngồi trong lều.
- Thời gian nạp trang thêm do `dao-small.js` 842 KB.
