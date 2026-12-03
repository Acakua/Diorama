# L4d B5 — đáy đảo + lòng đảo (Gầm đảo), kèm 3 P2 của B4

Đo trên Chrome headless của `tools/orchestra/playtest.mjs`, khung 1904×985, máy bàn có GPU rời (không phải Iris Xe). Mỗi lần đo là một run mới ("saved" = save mới; "max" = mọi khu ở bậc cao nhất, chuồng gà bậc 3, ba trụ cấp 10).

## Đã đổi gì

- Đáy đảo cũ (bát đất nâu + proxy bóng, đá nón, rễ que, ống mạch xanh lơ, tinh thể cũ, tim đá, rêu sáng: 11 trong 18 lượt vẽ của `buildBowl` + `buildDepths` ở max) được thay bằng **một mesh `underside`** dựng trong Blender (`blender/under.py`) với atlas riêng 1024² (`blender/under_sheet.py`: màu×AO + pháp tuyến + mặt nạ phát sáng), 2 `InstancedMesh` tinh thể và 1 mesh tim đá. Tổng 4 lượt vẽ (3 khi zone deep dưới bậc 2).
- Hình: vách phân tầng lộn ngược — 2 dải đất (đất mặt + đất cái) có đá lẫn và rễ, 8 lớp đá xen kẽ đá ấm (nhô) / đá phiến (lùi), biên lớp lượn + nghiêng + đứt gãy ở 6 khe nứt; khe lộ mạch tinh thể tím nhạt phát sáng; mảnh đá treo, 8 khối treo lớn, 7 "móng vuốt" ở chóp ôm tim đá; 13 rễ lớn thõng + 44 rễ con, 18 dây leo có lá (hoa từ bậc 3), rêu trên mặt gờ.
- Vật cũ vẫn được dựng lúc khởi động (giữ nguyên chuỗi `rng()` của trang và làm dự phòng) rồi bị gỡ khi `dao-under.js` nạp xong. Halo, hai thác mảnh, đá trôi, bóng đất, đảo xa giữ nguyên chỗ; thác chính không đụng.
- LOD: L0 dưới 80, L1 dưới 130, L2 xa hơn; mức Thấp lùi một bậc (góc mặc định: Cao = L0, Thấp = L1). Bóng luôn vẽ bằng L2. `underCull/underCollect` giữ nguyên (đo lại danh sách sau khi thay).
- Mùa đông: tuyết chỉ ở mặt hướng lên trong khoảng 0,9–1,7 dưới mép cỏ.
- P2 của B4: mái cầu tan dần (dither) khi máy quay cách cầu 4–6,5; mặt nạ cỏ sân gà theo bậc đã dựng; cỏ quanh trại co đều thay vì ép dẹt.

## Tam giác của mesh đáy (bản xuất cuối)

| LOD | Băng "0+" | Băng "3+" (hoa dây leo) |
|---|---:|---:|
| L0 | 26 972 | 900 |
| L1 | 9 462 | 270 |
| L2 (cũng là bản bóng) | 2 906 | 0 |

46 466 đỉnh cho cả ba LOD, 231 khối đá, 21 cụm tinh thể (86 tím + 20 lục lam instance, 48 tam giác mỗi viên), tim đá 384 tam giác.

`C:\Users\Admin\Desktop\diorama\dao-under.js`: 1 152 449 byte (hình học gzip 602 334, màu WebP 73 126, pháp tuyến WebP 187 066; phần còn lại là base64).

## drawReport (run mới)

| Trạng thái | Lượt vẽ trước | Lượt vẽ sau | Tam giác trước | Tam giác sau | castTris trước | castTris sau |
|---|---:|---:|---:|---:|---:|---:|
| saved-low-wide | 198 | 194 | 326 130 | 317 482 | 146 806 | 146 806 |
| saved-low-iso | 144 | 144 | 315 751 | 312 369 | 148 655 | 148 655 |
| saved-low-default | 196 | 195 | 326 126 | 317 484 | 146 806 | 146 806 |
| saved-high-wide | 198 | 196 | 915 088 | 919 876 | 256 722 | 266 950 |
| saved-high-iso | 143 | 145 | 898 789 | 912 930 | 242 214 | 265 722 |
| saved-high-default | 200 | 196 | 915 975 | 920 759 | 257 605 | 267 833 |
| max-low-wide | 372 | 363 | 516 458 | 492 366 | 189 992 | 189 608 |
| max-low-iso | 315 | 305 | 507 333 | 499 762 | 196 861 | 196 477 |
| max-low-default | 370 | 365 | 516 376 | 492 292 | 189 992 | 189 608 |
| max-high-wide | 374 | 367 | 1 123 528 | 1 113 740 | 320 471 | 331 599 |
| max-high-iso | 306 | 309 | 1 117 710 | 1 131 030 | 313 576 | 337 984 |
| max-high-default | 372 | 367 | 1 123 206 | 1 113 422 | 320 151 | 331 279 |

Lượt vẽ dao động ±3 giữa hai lần đo liền nhau (sinh vật, hạt). Lần đo lặp lại nằm trong `numbers-after-repeat.json`.

`castTris` tăng ở mức Cao chỉ trên giấy: `drawReport` đếm đoạn vẽ chính của mesh (27 872), còn lượt bóng thật vẽ L2 (2 906 tam giác; trước đây proxy bóng + đá = 21 224).

## perfReport

| Save | Mức | calls trước | calls sau (lần 1 / lần 2) | tris trước | tris sau (lần 1 / lần 2) | benchMs trước | benchMs sau (lần 1 / lần 2) |
|---|---|---:|---:|---:|---:|---:|---:|
| saved | low | 235 | 232 / 231 | 417 825 | 411 461 / 411 603 | 4.21 | 5.19 / 3.68 |
| saved | high | 305 | 297 / 296 | 1 203 643 | 1 193 485 / 1 193 245 | 5.83 | 6.09 / 5.82 |
| max | low | 417 | 411 / 411 | 649 273 | 624 805 / 624 949 | 5.14 | 5.1 / 4.96 |
| max | high | 513 | 503 / 500 | 1 470 245 | 1 445 517 / 1 445 273 | 6.18 | 6.13 / 6.09 |

`benchMs` nhiễu mạnh trên máy này (saved/low: 5,19 rồi 3,68 ở hai run liền nhau, cùng file), nên chỉ đọc được là "không đổi trong sai số"; calls và tris là số đáng tin.

## Theo owner

| Trạng thái | Owner | Trước (lượt vẽ / tam giác) | Sau (lượt vẽ / tam giác) |
|---|---|---:|---:|
| max-high-wide | loadUnder | – | 4 / 33 344 |
| max-high-wide | buildBowl | 8 / 19 502 | 5 / 4 482 |
| max-high-wide | buildDepths | 10 / 28 214 | 2 / 6 |
| max-high-wide | loadSmall | 9 / 11 165 | 10 / 11 165 |
| max-low-wide | loadUnder | – | 4 / 15 204 |
| max-low-wide | buildBowl | 8 / 12 302 | 5 / 1 122 |
| max-low-wide | buildDepths | 10 / 28 214 | 2 / 6 |
| max-low-wide | loadSmall | 9 / 3 810 | 10 / 3 810 |
| saved-high-wide | loadUnder | – | 3 / 31 484 |
| saved-high-wide | buildBowl | 8 / 19 502 | 5 / 4 482 |
| saved-high-wide | buildDepths | 5 / 11 780 | – |
| saved-high-wide | loadSmall | 6 / 3 366 | 6 / 3 366 |
| saved-low-wide | loadUnder | – | 3 / 13 974 |
| saved-low-wide | buildBowl | 7 / 12 062 | 5 / 1 122 |
| saved-low-wide | buildDepths | 5 / 11 780 | – |
| saved-low-wide | loadSmall | 6 / 1 950 | 6 / 1 950 |

`loadUnder` ở max-high-wide: `underside` 27 872 + tinh thể tím 4 128 + tinh thể lục lam 960 + tim đá 384. Ở Thấp `underside` là L1 = 9 732. `loadSmall` +1 lượt vẽ ở max vì cầu bậc 3 tách mái thành lượt vẽ riêng (để tan dần).

## Kiểm

- `node tools/orchestra/check-page.mjs`: `ok script 1 (715393 bytes)`, `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`, run mới): `pass true`, `fail []`, `errors 0`.
- `pathCheck`, `farmPathCheck`, `waterPathCheck`, `sitePathCheck`, `v3bPathCheck`, `marksPathCheck` = `[]`; `campPathCheck` 3 mục và `meadowPathCheck` 2 mục có từ trước B4, không đổi.
- Checksum: hoa `[112, -699550726]`, ba tán, thẻ lá `-71299731`, meadow `540` giống trước B5. Cỏ `-417223824` → `-90627071` do bỏ hộp tĩnh sân gà (cỏ nay bị ẩn bằng uniform theo bậc).
- Dự phòng: đổi tên tạm `dao-under.js`, mở run mới → bát cũ còn nguyên (`Deep.old` 13 vật, `Deep.rock` rỗng), smoke `pass true`, `errors 0`; đã đổi tên lại.

## Ảnh (`production/qa/evidence/L4d/B5/`)

36 bộ ba `before-<tên>.jpg` / `after-<tên>.jpg` / `compare-<tên>.jpg`, cùng máy quay, cùng giờ:

- `compare-below-22h.jpg`
- `compare-below-far-22h.jpg`
- `compare-below-far-high.jpg`
- `compare-below-far-low.jpg`
- `compare-below-far-t0-high.jpg`
- `compare-below-far-t1-22h.jpg`
- `compare-below-far-winter.jpg`
- `compare-below-high.jpg`
- `compare-below-low.jpg`
- `compare-default-22h.jpg`
- `compare-default-max-high.jpg`
- `compare-default-max-low.jpg`
- `compare-default-max-winter.jpg`
- `compare-default-saved-high.jpg`
- `compare-default-saved-low.jpg`
- `compare-heart-22h.jpg`
- `compare-heart-high.jpg`
- `compare-p2-bridge-high.jpg`
- `compare-p2-camp-close-high.jpg`
- `compare-p2-camp-seat-high.jpg`
- `compare-p2-coop-t1-high.jpg`
- `compare-p2-coop-t2-high.jpg`
- `compare-p2-coop-t3-high.jpg`
- `compare-rim-high.jpg`
- `compare-rim-low.jpg`
- `compare-rim-winter.jpg`
- `compare-side-18h.jpg`
- `compare-side-22h.jpg`
- `compare-side-high.jpg`
- `compare-side-low.jpg`
- `compare-side-winter.jpg`
- `compare-zone-t0-high.jpg`
- `compare-zone-t1-high.jpg`
- `compare-zone-t2-high.jpg`
- `compare-zone-t3-22h.jpg`
- `compare-zone-t3-high.jpg`

Ảnh `zone-*` và `heart-*` "trước" chụp bằng góc mới của "sau" để so cùng khung (góc zone cũ của trang là (0,−14,22)→(0,−6,0)). Xem trước Blender (bản xuất cuối, L0/L1/L2): `blender-under-sheet.jpg` và 6 ảnh `blender-under-*.jpg`.

## Chưa kiểm

- Iris Xe (máy đích); số trên là máy bàn GPU rời.
- Mức Vừa và Tối đa bằng ảnh (smoke có chạy qua cả bốn mức).
- Xuân, hạ, mưa; chỉ chụp thu và đông.
- Chuyển LOD và dither mái cầu khi máy quay đang chuyển động (chỉ có ảnh tĩnh).
- Save thật đi lên từng bậc của Gầm đảo và hoạt cảnh mở khu; các bậc được ép bằng `GrowArt`.
- Thời gian nạp trang với thêm 1,15 MB.
