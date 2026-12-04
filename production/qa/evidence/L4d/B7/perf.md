# L4d / B7: công trình nhỏ còn lại, đá và đạo cụ

Trang: `dao-coi-nuoc.html` (814 570 byte, gzip 278 356; trước B7 788 535 / 269 898).
Tài nguyên mới: `dao-props.js` (1 268 372 byte, gzip 934 821; không có texture riêng), dựng bằng
`blender/props.py` → `blender/out/props/props.bin` + `props.json` → `blender/pack_props.py`.
Số đo thô: `numbers-before.json`, `numbers-after.json` trong thư mục này. Máy đo: máy phát triển (GPU rời), Chromium qua playtest;
"wide" là góc rộng 12h, "saved" = save mới, "max" = dựng hết, "all" = dựng hết + đủ bạn đảo.

## Thứ tự làm (theo drawReport trước B7, dựng hết, Cao)

| owner | lượt vẽ | tam giác | gồm |
|---|---|---|---|
| buildPlaces | 41 | 37 730 | vườn trăng 19 lượt, đèn đường 6, đồ trước hiên 4, bàn trà/xích đu/nấm phát sáng 7 |
| buildHouse (phần cối nước) | 10 | 39 020 | bánh xe 6 736, máng 1 620, đá kè 23 580, bánh xe thứ hai 7 084 |
| buildYard | 8 | 35 592 | vườn + kho củi + ghế/gốc cây (2 mesh 28 444 tam giác, có đổ bóng) |
| buildZones | 13 | 21 694 | vòng đá, sàn đài, vòng nấm |
| buildGrass (đá tảng + nấm gốc cây) | 2 | 29 552 | 1 mesh đá 320 tam giác/viên, 46 nấm 236 tam giác/cây |

## Đã đổi gì

- Một file mới `dao-props.js` theo đúng công thức B4 (`loadSmall`): mỗi đạo cụ một mesh trên atlas kiến trúc B1, 3 LOD nằm nối nhau, bậc là các
  dải chỉ số liền nhau (`drawRange`), bóng dùng LOD xa; "piece" được trang đặt lên đúng mặt đất của nó.
- 13 mesh theo bậc: `wheel` (bánh xe; bánh thứ hai vẽ lại cùng geometry), `works` (trục, giá đỡ, máng gỗ có nước, thùng chứa),
  `stream` (đèn lồng tre, hoa súng, giá bánh xe thứ hai), `garden`, `crops` (cây trồng 4 mùa, "bậc" là chỉ số mùa), `moon` (vườn trăng),
  `circle` (vòng đá), `deck` (sàn đài sao), `wood` (kho củi), `porch`, `yard` (ghế, gốc cây, khúc gỗ đổ, dây phơi, giỏ đồ), `meadow` (cành + bàn trà), `swing`.
- 4 hình lặp, mỗi loại 1 lượt vẽ: đá tảng (4 biến thể gộp một mesh), sỏi/đá kè/đá lối (1 `InstancedMesh`), nấm (1 `InstancedMesh`: vòng nấm tiên,
  nấm gốc cây, nấm phát sáng; màu mũ và phát sáng theo instance), đèn đường (1 `InstancedMesh`; giỏ hoa bậc 4 là dải chỉ số cuối).
- Đá tự nhiên (đá tảng, sỏi, đá dựng, đá trôi dưới đảo) vẽ bằng vân đá của trang (`stoneMat.map`, không bump) thay vì atlas, vì atlas không có dải đá tự nhiên.
- Vật động của vườn trăng: 5 hoa trăng → 1 `InstancedMesh`, 4 khóm chuông → 1, bẫy ruồi 7 mesh → 3.
- Đá trôi dưới đảo: 4 `InstancedMesh` → 1. Cọc mốc công trường của các khu (mỗi khu hai mesh khi chưa dựng) → 1 mesh chung (khu đã dựng thì dải chỉ số của nó bị gập về 0).
- Cỏ: thuộc tính theo instance `aBald`, lá cỏ nằm dưới vật đặt trên đất (ghế, gốc cây, kho củi, xe cút kít, thùng nước, bàn trà, đá dựng/đá đổ…) co lại; tính lại khi đổi bậc, không tốn gì mỗi khung.
- Bóng ở Thấp: trong các đạo cụ mới chỉ bánh xe, giá/máng, hàng rào vườn, kho củi, vòng đá, sàn đài và đá tảng còn đổ bóng.
- Nước ở cối: hạt nước bắn ở chân bánh xe và rót từ ống tre vào máng (dùng hệ hạt `Magic` sẵn có, không thêm lượt vẽ).
- Chấm nhỏ còn dựng bằng code (hoa đồng cỏ, đốm sáng trên luống, đèn và sao của sàn đài): quả cầu 216 tam giác → khối 20 mặt.
- Dự phòng: thiếu `dao-props.js` thì mọi thứ cũ còn nguyên (đã thử: 0 lỗi, 230 lượt vẽ ở all-high-wide).
- Không đổi: chuỗi `rng()` lúc dựng (các builder cũ vẫn chạy rồi mới bị thay), vị trí mọi vật, đường đi và chỗ đứng của Tomori, bí ngô và củi động,
  tinh thể đèn + quầng sáng, rune phát sáng (dời lên mặt đá mới), vải phơi, đốm sáng, chuông gió, mặt trời nhỏ, vòm bùa.

## drawReport (góc rộng, 12h)

| trạng thái | lượt vẽ | tam giác | lượt bóng | tam giác bóng |
|---|---|---|---|---|
| saved-low-wide | 148 → 126 | 316 652 → 282 987 | 28 → 21 | 146 806 → 135 876 |
| saved-high-wide | 148 → 129 | 921 872 → 885 305 | 72 → 61 | 266 701 → 242 300 |
| max-low-wide | 232 → 186 | 469 110 → 315 535 | 35 → 36 | 189 608 → 158 858 |
| max-high-wide | 231 → 185 | 1 093 066 → 944 331 | 90 → 89 | 322 908 → 272 649 |
| all-low-wide | 237 → 189 | 481 201 → 327 622 | 36 → 36 | 189 640 → 149 158 |
| all-high-wide | 240 → 197 | 1 101 041 → 952 312 | 91 → 90 | 329 335 → 279 076 |

Theo owner (các owner thuộc phạm vi B7):

| trạng thái | owner | lượt vẽ | tam giác |
|---|---|---|---|
| saved-low-wide | loadProps | 0 → 7 | 0 → 3 683 |
| saved-low-wide | mergeSites | 0 → 1 | 0 → 3 000 |
| saved-low-wide | buildPlaces | 7 → 1 | 9 636 → 120 |
| saved-low-wide | buildHouse | 4 → 0 | 2 148 → 0 |
| saved-low-wide | buildZones | 7 → 0 | 5 658 → 0 |
| saved-low-wide | buildYard | 10 → 1 | 3 218 → 2 390 |
| saved-low-wide | buildGrass | 4 → 2 | 68 012 → 46 720 |
| saved-low-wide | buildTrees | 9 → 9 | 109 246 → 109 246 |
| saved-low-wide | buildBowl | 4 → 1 | 882 → 2 |
| saved-low-wide | buildLife | 1 → 1 | 192 → 192 |
| max-low-wide | loadProps | 0 → 24 | 0 → 11 807 |
| max-low-wide | buildPlaces | 41 → 7 | 37 730 → 1 014 |
| max-low-wide | buildHouse | 26 → 16 | 40 996 → 1 976 |
| max-low-wide | buildZones | 13 → 2 | 21 694 → 388 |
| max-low-wide | buildYard | 8 → 1 | 35 592 → 240 |
| max-low-wide | buildGrass | 4 → 2 | 68 012 → 46 720 |
| max-low-wide | buildTrees | 11 → 11 | 122 586 → 112 266 |
| max-low-wide | buildBowl | 5 → 1 | 1 122 → 2 |
| max-low-wide | buildCreatures | 4 → 2 | 344 → 116 |
| max-low-wide | buildLife | 2 → 2 | 2 272 → 2 272 |
| max-high-wide | loadProps | 0 → 24 | 0 → 28 267 |
| max-high-wide | buildPlaces | 41 → 7 | 37 730 → 1 014 |
| max-high-wide | buildHouse | 26 → 16 | 40 996 → 1 976 |
| max-high-wide | buildZones | 13 → 2 | 21 694 → 388 |
| max-high-wide | buildYard | 8 → 1 | 35 592 → 240 |
| max-high-wide | buildGrass | 4 → 2 | 262 032 → 232 480 |
| max-high-wide | buildTrees | 12 → 12 | 189 731 → 179 411 |
| max-high-wide | buildBowl | 5 → 1 | 4 482 → 2 |
| max-high-wide | buildCreatures | 4 → 2 | 344 → 116 |
| max-high-wide | buildLife | 2 → 2 | 2 272 → 2 272 |
| all-high-wide | loadProps | 0 → 24 | 0 → 28 267 |
| all-high-wide | buildPlaces | 41 → 7 | 37 730 → 1 014 |
| all-high-wide | buildHouse | 26 → 16 | 41 008 → 1 988 |
| all-high-wide | buildZones | 13 → 2 | 21 694 → 388 |
| all-high-wide | buildYard | 8 → 1 | 35 592 → 240 |
| all-high-wide | buildGrass | 4 → 2 | 262 032 → 232 480 |
| all-high-wide | buildTrees | 12 → 12 | 189 731 → 179 411 |
| all-high-wide | buildBowl | 5 → 1 | 4 482 → 2 |
| all-high-wide | buildCreatures | 5 → 3 | 376 → 148 |
| all-high-wide | buildLife | 2 → 2 | 2 272 → 2 272 |

`loadProps` ở dựng hết: 24 lượt vẽ thay cho khoảng 70 lượt cũ của cùng những vật đó. `buildHouse` còn 16 lượt (theo vị trí và đoạn code: đồ đạc trong nhà và kính chái thảo dược), tôi không đụng tới.

## perfReport(['low','high'])

| trạng thái | mức | calls | tam giác | benchMs |
|---|---|---|---|---|
| saved | low | 185 → 153 | 409 971 → 371 036 | 3.66 → 4.17 |
| saved | high | 249 → 209 | 1 197 250 → 1 127 316 | 5.88 → 6.15 |
| max | low | 276 → 233 | 601 553 → 416 306 | 4.61 → 5.16 |
| max | high | 350 → 305 | 1 416 166 → 1 205 326 | 6.07 → 6.75 |
| all | low | 276 → 233 | 608 512 → 420 477 | 6.27 → 6.24 |
| all | high | 351 → 310 | 1 430 026 → 1 219 830 | 6.55 → 6.96 |

benchMs của bảng trên đo ở hai thời điểm khác nhau, lúc đo "sau" máy đang có việc khác nên không so được. Đo xen kẽ trước/sau liền nhau
(dựng hết, mỗi bản 2 lần): before: Thấp 6.44 ms, Cao 7.09 ms; after: Thấp 5.84 ms, Cao 6.8 ms; before: Thấp 5.58 ms, Cao 7.11 ms; after: Thấp 5.17 ms, Cao 7.05 ms. Tức là sau B7 bằng hoặc nhanh hơn một chút trên máy này; phần chắc chắn là số lượt vẽ và tam giác.

## Tam giác trong file (L0 / L1 / L2, mọi bậc cộng lại)

| đạo cụ | L0 | L1 | L2 |
|---|---|---|---|
| wheel | 1168 | 864 | 296 |
| works | 820 | 510 | 154 |
| stream | 2336 | 1272 | 388 |
| garden | 7771 | 3079 | 728 |
| crops | 6910 | 3614 | 1008 |
| moon | 1944 | 644 | 250 |
| circle | 2815 | 1240 | 360 |
| deck | 798 | 466 | 270 |
| wood | 2764 | 1806 | 580 |
| porch | 1216 | 572 | 256 |
| yard | 1212 | 658 | 168 |
| meadow | 596 | 368 | 170 |
| swing | 64 | 48 | 20 |
| boulder0 | 158 | 74 | 18 |
| boulder1 | 158 | 71 | 18 |
| boulder2 | 159 | 73 | 18 |
| boulder3 | 160 | 73 | 19 |
| pebble | 80 | 20 | 20 |
| mushroom | 168 | 85 | 27 |
| lamp | 628 | 250 | 64 |
| moonflower | 240 | 120 | 80 |
| bell | 360 | 168 | 112 |
| jaw | 94 | 46 | 28 |
| trapstalk | 82 | 52 | 16 |

`crops` chứa 4 mùa, mỗi lúc chỉ vẽ một mùa (ở L0: xuân 706, hạ 2 906, thu 2 058, đông 1 240).
LOD theo khoảng cách như B4: gần hơn 30 dùng L0, tới 72 dùng L1, xa hơn dùng L2; mức Thấp lùi một bậc.

## Ảnh

Mỗi tên có `before-<tên>.jpg`, `after-<tên>.jpg`, `compare-<tên>.jpg` trong thư mục này (86 bộ):
bench-high, bench-low, boulders-high, boulders-low, boulders-winter, default-all-18h, default-all-high, default-all-low, default-all-winter, default-saved-high, default-saved-low, fairy-ring-high, fairy-ring-low, fairy-ring-night-high, fairy-ring-night-low, garden-t0-high, garden-t0-low, garden-t1-high, garden-t1-low, garden-t2-high, garden-t2-low, garden-t3-high, garden-t3-low, garden-t4-high, garden-t4-low, garden-t4-winter, lamp-high, lamp-low, lamp-night-high, lamp-night-low, laundry-high, laundry-low, moon-garden-high, moon-garden-low, moon-garden-night-high, moon-garden-night-low, moon-garden-winter, star-deck-high, star-deck-low, stones-night-high, stones-night-low, stones-t0-high, stones-t0-low, stones-t1-high, stones-t1-low, stones-t2-high, stones-t2-low, stones-t3-high, stones-t3-low, stones-t3-winter, stream-bank-high, stream-bank-low, stream-bank-night-high, stream-bank-night-low, stump-high, stump-low, tea-table-high, tea-table-low, tea-table-night-high, tea-table-night-low, wheel-t1-high, wheel-t1-low, wheel-t2-high, wheel-t2-low, wheel-t3-high, wheel-t3-low, wheel-t4-high, wheel-t4-low, wheel-t4-winter, wheel-two-high, wheel-two-low, wood-t0-high, wood-t0-low, wood-t1-high, wood-t1-low, wood-t2-high, wood-t2-low, wood-t3-high, wood-t3-low, wood-t3-winter, yard-t0-high, yard-t0-low, yard-t1-high, yard-t1-low, yard-t2-high, yard-t2-low.
Thêm `blender-props-1.jpg` … `blender-props-4.jpg` (khung nhìn trong Blender: cối nước, vườn, vòng đá + sàn đài, kho củi).

Ghi chú ảnh: các ảnh theo bậc dùng `GrowArt.preview`; ảnh vườn theo bậc chụp ở trạng thái dựng hết không có bạn đảo (cừu mây che máy), còn lại là đủ bạn đảo;
mây, lá rơi, đảo xa và sinh vật ở vị trí khác nhau giữa trước và sau; ảnh `laundry` sau bị mái kho củi mới (rộng hơn) lọt vào góc phải;
ảnh `star-deck` nhìn từ dưới mái bạt nên không thấy bạt, bạt thấy ở các ảnh `default-all-*`.

## Kiểm đã làm

- `node tools/orchestra/check-page.mjs`: `ok script 1 (763116 bytes)`, `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`, trang cuối): `pass: true`, `console errors: 0`; `window.__log` rỗng sau mọi lượt chụp và đo.
- Checksum cỏ/hoa/tán/thẻ lá/meadow ở Thấp (`grass [22800,-90627071]`…) và 8 phép kiểm đường đi (`pathCheck`, `farmPathCheck`, `waterPathCheck`,
  `campPathCheck`, `sitePathCheck`, `v3bPathCheck`, `meadowPathCheck`, `marksPathCheck`) giống hệt bản trước B7 (đo trên bản tạm của commit f56a1b0).
- Số đèn, vị trí đèn, số bí, số gà, số đá trôi không đổi.
- Trang không có `dao-props.js`: vật cũ hiện đủ, 0 lỗi.
- Đã xem mọi ảnh compare bản cuối (Cao, Thấp, từng bậc cối nước 1–4, vườn 0–4, kho củi 0–3, sân 0–2, vòng đá 0–3, đêm, 18h, đông).
- Chỗ đứng thu hoạch trong vườn (±1,5; 0) và điểm đi của Tomori: bao phân bón và giỏ thu hoạch mới đã dời ra dải phía đông luống, không nằm trên chỗ đứng.

## Chưa kiểm

- Máy yếu thật (Iris Xe); thời gian nạp thêm 1,27 MB của `dao-props.js`.
- Mức Vừa/Tối đa bằng ảnh (chỉ qua smoke `quality.mid`/`quality.max`).
- Xuân, hạ, mưa bằng ảnh trong trang (cây trồng xuân/hạ mới chỉ xem trong Blender); chỉ chụp thu và đông.
- Hạt nước ở chân bánh xe: hàm chạy không lỗi nhưng tôi không chụp được khung hình nào thấy rõ hạt (chân bánh xe khuất sau bờ và cỏ).
- Hoạt cảnh đang diễn ra (Tomori chẻ củi, thu bí, phơi đồ, tưới vườn, luyện phép ở vòng đá, hoạt cảnh mở bậc `Grow.reveal`): chỉ xem trạng thái tĩnh theo bậc.
