# L4d / B6: gộp lượt vẽ sinh vật

Trang: `dao-coi-nuoc.html` (788 535 byte, gzip 269 898; trước B6 766 847 / 262 057).
Tài nguyên mới: `dao-critters.js` (259 018 byte, gzip 192 465), dựng bằng
`blender/critters.py` → `blender/out/critters/*` → `blender/pack_critters.py`.
Số đo: `numbers-before.json`, `numbers-after.json` (đo lại sau thay đổi cuối), `census-before.json`, `census-after.json`,
`hens-before.json`, `hens-after.json` trong thư mục này. Máy đo: máy phát triển (GPU rời), Chromium qua playtest, 1280x720.

## Đã đổi gì

- Mục `Flock` trong trang: một vertex shader chung `CRIT_RIG` (uKind 0 gà, 1 koi, 2 hạc, 3 sẻ, 4 mossling, 5 mandrake,
  6 bướm/bướm đêm) chạy chuyển động bằng thuộc tính theo instance (vị trí, hướng, pha, trạng thái); `critMat` + `critDepth`
  dùng chung; `flock()` tạo một `InstancedMesh` cho mỗi loài; `critSync()` chép trạng thái logic I1 sang instance mỗi khung.
- 8 đàn instanced (hen, koi, crane, sparrow, mossling, mandrake, butterfly, moth), mỗi đàn 1 lượt vẽ.
- 5 con đơn lẻ có khớp (cat, owl, sheep, dragon, salamander) thành `SkinnedMesh` 1 lượt vẽ mỗi con (trước 6–17 mesh rời).
- Mọi mô hình dựng lại trong Blender, màu đỉnh + AO nướng, 2 LOD; koi có 8 kiểu áo vẽ theo pixel trong fragment shader.
- Bóng: sinh vật `loadCritters` không đổ bóng ở Thấp; ở Cao mỗi loài lớn 1 lượt bóng (trước 6–14).
- Gà chồng nhau: khoảng chọn chỗ rộng hơn, vòng đẩy tách, tránh chân Tomori, chỗ ngủ cố định `HEN_ROOST` (6 chỗ, cùng hướng).
- Dự phòng: thiếu `dao-critters.js` thì trang dựng sinh vật kiểu cũ (đã thử: 146 lượt vẽ, 0 lỗi).
- Không đổi: Tomori (VRM), ổ trứng, giỏ đồ, cọc cú, đèn trời, chuỗi `rng()` lúc dựng (checksum hoa/tán/cỏ bằng hệt trước B6).

## Lượt vẽ sinh vật (census theo loài)

Tổng lượt vẽ sinh vật + đạo cụ của sinh vật, trước → sau:

| trạng thái | trước | sau |
|---|---|---|
| save mới, 12h (Thấp/Cao) | 47 | 3 |
| save mới, 22h | 26 | 2 |
| dựng hết, 12h | 146 | 10 |
| dựng hết, 22h (con số ~125 của brief) | 125 | 9 |
| dựng hết + đủ bạn đảo, 12h | 236 | 17 |
| dựng hết + đủ bạn đảo, 22h | 204 | 16 |

Theo loài (dựng hết + đủ bạn đảo, 12h; moth lấy ở 22h):

| loài | lượt vẽ trước | tam giác trước | lượt vẽ sau | tam giác sau (Cao) | tam giác sau (Thấp) | bóng trước | bóng sau (Cao) | bóng sau (Thấp) |
|---|---|---|---|---|---|---|---|---|
| hen | 26 | 18 504 | 1 | 6 606 | 6 606 | 14 | 1 | 0 |
| koi | 40 | 1 608 | 1 | 4 544 | 1 952 | 0 | 0 | 0 |
| crane | 21 | 105 | 1 | 168 | 168 | 0 | 0 | 0 |
| sparrow | 24 | 8 196 | 1 | 2 010 | 2 010 | 0 | 0 | 0 |
| butterfly | 3 | 1 920 | 1 | 1 920 | 1 920 | 0 | 0 | 0 |
| moth | 2 | 40 | 1 | 40 | 40 | 0 | 0 | 0 |
| cat | 16 | 3 304 | 1 | 1 159 | 1 159 | 6 | 1 | 0 |
| mossling | 48 | 16 736 | 1 | 5 526 | 5 526 | 8 | 1 | 0 |
| mandrake | 15 | 4 692 | 1 | 1 284 | 1 284 | 0 | 0 | 0 |
| cloud sheep | 17 | 3 792 | 1 | 1 102 | 1 102 | 0 | 0 | 0 |
| owl | 12 | 2 352 | 1 | 1 049 | 1 049 | 12 | 1 | 0 |
| dragon | 6 | 3 062 | 1 | 1 036 | 1 036 | 6 | 1 | 0 |
| nest + eggs | 2 | 116 | 2 | 116 | 116 | 1 | 1 | 0 |
| laundry basket | 2 | 228 | 2 | 228 | 228 | 2 | 2 | 0 |
| owl perch | 1 | 32 | 1 | 32 | 32 | 1 | 1 | 1 |
| sky lanterns | 1 | 1 440 | 1 | 1 440 | 1 440 | 0 | 0 | 0 |

Trong 17 lượt còn lại: 11 loài mỗi loài 1 lượt + 6 lượt đạo cụ không đổi (ổ trứng 2, giỏ đồ 2, cọc cú 1, đèn trời 1).
Salamander (1 lượt, trong lò sưởi trong nhà) không nằm trong census.
Đích brief là ~12; riêng sinh vật là 11–12, phần dư là đạo cụ.

## drawReport (góc rộng, 12h)

| trạng thái | lượt vẽ | tam giác | lượt bóng | tam giác bóng |
|---|---|---|---|---|
| saved-low-wide | 194 → 149 | 317 370 → 316 591 | 29 → 28 | 156 268 → 146 806 |
| saved-high-wide | 196 → 152 | 920 002 → 921 817 | 77 → 72 | 266 950 → 266 701 |
| max-low-wide | 365 → 231 | 492 516 → 469 045 | 36 → 36 | 189 992 → 199 340 |
| max-high-wide | 372 → 236 | 1 113 896 → 1 093 028 | 108 → 90 | 331 599 → 322 908 |
| all-low-wide | 453 → 237 | 521 840 → 481 138 | 55 → 36 | 195 438 → 189 640 |
| all-high-wide | 458 → 242 | 1 139 092 → 1 100 679 | 132 → 90 | 340 149 → 329 015 |

Theo owner (chỉ các owner sinh vật):

| trạng thái | owner | lượt vẽ | tam giác |
|---|---|---|---|
| all-low-wide | loadCritters | 0 → 11 | 0 → 23 812 |
| all-low-wide | buildCreatures | 131 → 5 | 23 481 → 376 |
| all-low-wide | buildCreatures2 | 63 → 1 | 21 182 → 1 440 |
| all-low-wide | buildHens | 26 → 0 | 18 504 → 0 |
| all-low-wide | buildLife | 16 → 2 | 5 192 → 2 272 |
| all-high-wide | loadCritters | 0 → 11 | 0 → 26 404 |
| all-high-wide | buildCreatures | 131 → 5 | 23 481 → 376 |
| all-high-wide | buildCreatures2 | 63 → 1 | 21 182 → 1 440 |
| all-high-wide | buildHens | 26 → 0 | 18 504 → 0 |
| all-high-wide | buildLife | 16 → 2 | 5 192 → 2 272 |

## perfReport(['low','high'])

benchMs ghi hai lần đo sau B6 (lần 1 / lần cuối); trên máy này benchMs dao động khoảng ±1 ms giữa các lần chạy nên
không dùng để kết luận, phần chắc chắn là số lượt vẽ.

| trạng thái | mức | calls | tam giác | benchMs trước → sau (lần 1 / lần cuối) |
|---|---|---|---|---|
| saved | low | 257 → 188 | 417 263 → 409 914 | 4.46 → 4.07 / 3.96 |
| saved | high | 319 → 247 | 1 201 803 → 1 197 183 | 5.94 → 6.03 / 6 |
| max | low | 414 → 278 | 628 255 → 604 398 | 5.99 → 4.98 / 6.05 |
| max | high | 503 → 350 | 1 445 675 → 1 416 118 | 7.52 → 6.28 / 6.55 |
| all | low | 513 → 280 | 655 051 → 608 457 | 5.96 → 5.23 / 6.18 |
| all | high | 612 → 360 | 1 478 901 → 1 429 996 | 7.99 → 6.32 / 6.5 |

## Tam giác mô hình (L0 / L1)

| loài | L0 | L1 | ghi chú |
|---|---|---|---|
| hen | 2 036 | 1 101 | 6 con, instanced |
| koi | 568 | 244 | 8 con; lưới thân luôn mịn, vây/đuôi theo LOD |
| crane | 24 | – | hạc origami, 7 con |
| sparrow | 701 | 335 | 6 con |
| mossling | 1 903 | 921 | 6 con |
| mandrake | 752 | 428 | 3 con |
| cat | 1 973 | 1 159 | + 3 charm; skinned |
| owl | 2 779 | 1 049 | skinned |
| sheep | 3 070 | 1 102 | skinned |
| dragon | 1 941 | 1 036 | skinned |
| salamander | 1 344 | 692 | skinned |

## Gà chồng nhau

Đo khoảng cách tâm–tâm gần nhất giữa 6 con gà theo mẫu thời gian (thân gà rộng 0,24, dài 0,44).

| tình huống | trước | sau |
|---|---|---|
| ngày, lang thang | 61,3 % mẫu có cặp < 0,2; 98 % < 0,44; gần nhất 0,011; trung bình 0,18 | 0 % < 0,44; gần nhất 0,448; trung bình 0,484 |
| đêm, ngủ | 100 % < 0,2; gần nhất 0,002 | 0 % < 0,2; gần nhất 0,332 (đứng cạnh nhau, cùng hướng, không chạm) |
| cho ăn (ép `AG.cur='feed'`) | 100 % < 0,44; gần nhất 0,008; trung bình 0,135; gà gần Tomori nhất 0,29 | 5 % mẫu có cặp < 0,44 thoáng qua; gần nhất 0,324; trung bình 0,47; gà gần Tomori nhất 0,53 |

## Ảnh

Mỗi tên có `before-<tên>.jpg`, `after-<tên>.jpg`, `compare-<tên>.jpg` trong thư mục này:
butterfly-high, butterfly-low, cat-front-high, cat-front-low, cat-high, cat-low, crane-high, crane-low, default-all-18h, default-all-high, default-all-low, default-all-winter, default-saved-high, default-saved-low, dragon-high, dragon-low, hen-flock-high, hen-flock-low, hen-flock-winter-high, hen-high, hen-low, hen-roost-high, hen-roost-low, koi-high, koi-low, koi-night-high, koi-night-low, koi-winter-high, mandrake-high, mandrake-low, mandrake-walk-high, mandrake-walk-low, mossling-cap-high, mossling-cap-low, mossling-high, mossling-low, moth-high, moth-low, owl-high, owl-low, salamander-high, salamander-low, sheep-high, sheep-low, sparrow-high, sparrow-low.
Thêm `blender-critters-1.jpg`, `blender-critters-2.jpg` (bảng mô hình trong Blender).

Ghi chú ảnh: mossling và cat-front chụp khi ẩn cỏ (cả trước lẫn sau) để thấy cả con; mandrake-walk ép trạng thái đi;
salamander đặt góc máy vào trong lò; cat-front trước/sau mèo đứng ở hai chỗ khác nhau (mèo tự đi); ảnh rộng trước/sau
khác vị trí mây và đảo xa do thời gian chạy. Các ảnh `after-*-low` của gà, mèo, rồng, mossling và hai ảnh mặc định Thấp đã chụp lại sau thay đổi bóng cuối
(sinh vật không đổ bóng ở Thấp); các ảnh Thấp còn lại (koi, hạc, sẻ, bướm, mandrake, cừu, cú, salamander) chụp trước
thay đổi đó, các loài này vốn không đổ bóng ở Thấp trừ cú (bóng cú ở Thấp đã tắt, kiểm bằng census).
Trong ảnh mossling Thấp con vật quay lưng về máy; mặt xem ở `compare-mossling-high.jpg`.

## Kiểm đã làm

- `node tools/orchestra/check-page.mjs`: `ok script 1 (737081 bytes)`, `0 failed`.
- Smoke (playtest): `pass:true`, `fail:[]`, `errors:0`; `window.__log` rỗng sau các lượt chụp và đo.
- Checksum hoa/tán/thẻ lá/meadow/cỏ ở Thấp bằng hệt trang trước B6 (đo trực tiếp trên bản trước B6): chuỗi `rng()` không lệch.
- `campPathCheck` (3 mục), `meadowPathCheck` (2 mục) giống hệt trước B6.
- Bướm chỉ hiện ban ngày, bướm đêm chỉ ban đêm (kiểm bằng khung hình).
- Census cuối: mọi loài 1 lượt vẽ; ở Thấp chỉ cọc cú còn đổ bóng.
- Trang không có `dao-critters.js`: sinh vật cũ hiện đủ, 0 lỗi.

## Chưa kiểm

- Máy yếu thật (Iris Xe): mọi số ở đây đo trên máy phát triển.
- Mức Vừa/Tối đa bằng ảnh (chỉ qua smoke `quality.mid`/`quality.max`).
- Xuân, hạ, mưa; chỉ chụp thu và đông.
- Hoạt cảnh khi đang diễn ra: thư hạc, tiệc đèn trời, sẻ về tổ, cú bay đêm, cừu mây đổi chỗ; chỉ xem trạng thái thường.
- Thời gian nạp trang với thêm 259 KB `dao-critters.js`.
