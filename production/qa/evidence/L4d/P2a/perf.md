# L4d P2a — đánh bóng đáy đảo + thông (chỉ Blender)

Ngày: 2026-12-04. Người làm: Vector (phiên 2, chạy song song với B8). Không sửa `dao-coi-nuoc.html`, không commit.
Máy: GTX 1660 SUPER (ANGLE D3D11), Chrome không đầu của `tools/orchestra/playtest.mjs` với `PT_PORT=9390`, khung 1904×985. Chưa đo trên Iris Xe.

## Đã đổi gì

Chỉ bốn file: `blender/under.py`, `blender/pines.py` (nguồn) và `dao-under.js`, `dao-pines.js` (đóng gói bằng `blender/pack_under.py`, `blender/pack_pines.py` không sửa).
Định dạng hai file asset giữ nguyên (cùng khóa, cùng thang số, chỉ số vẫn Uint16, atlas đáy đảo không vẽ lại), nên trang nạp được mà không sửa code.

### Đáy đảo (`blender/under.py`)
- **Khối đá có khối và mặt vát thật.** Mỗi khối giờ là một hòn đá: mặt phồng nhẹ về một hoặc hai điểm cao, vành vát phẳng chạy quanh mặt (sáng ở mép trên, tối ở mép dưới), khoảng 30 % góc bị bẻ, 26 % khối cao tách thành hai hòn lệch nhau. Má khối chỉ dựng ở chỗ nhìn thấy.
- **Bớt "bánh tầng".** Các lớp nghiêng theo một hướng (đường phương quay về góc máy mặc định nên lớp chạy chéo qua khung), dày mỏng thất thường và có thể vát mỏng tới 0,45; đứt gãy ở khe nứt lớn gần gấp đôi; từng đoạn của một lớp đổi sang loại đá kia; 17 trụ đá (9 ở nửa trên, 8 ở nửa dưới) là cột khối nhô ra chạy xuyên 2–3 lớp. Biên dạng thân lồi lõm hơn ở nửa dưới.
- **Mảnh đá treo.** Mọc thành cụm (một mảnh lớn + 0–4 mảnh nhỏ), có đoạn gờ để trống; cỡ theo phân bố lệch (đa số nhỏ, vài mảnh dài khoảng 3); màu theo từng mảnh (xám ấm, son, xám lạnh, sẫm; 18 % mảnh khác loại đá với cụm); 30 % gãy cụt thay vì nhọn; gốc sẫm, mũi nhạt.
- **Dây leo.** Lá gập theo gân giữa (hai nửa hai pháp tuyến), mũi rủ, mọc đôi ở đốt, lá non gần ngọn nhỏ và nhạt, thỉnh thoảng một lá già to; dây nằm vắt qua khối nhô thay vì xuyên qua đá.
- Dọn kèm: đệm rêu và rễ tơ ít tam giác hơn; rêu không còn nổi trước mặt trụ đá; `surface_radius` biết khối nhô lên/thõng xuống và trụ đá (rễ, dây leo, mảnh treo, tinh thể bám đúng mặt).
- Giữ nguyên: dải đất, lõi, mạch tinh thể trong 6 khe nứt, 7 móng vuốt và điểm neo tim đá `[1.183, -12.05, -0.823]`, môi đá dưới hai thác mảnh, 13 rễ lớn, số cụm tinh thể (21). Trụ đá tránh khoảng 31°–89° (thác chính 59°, hai thác mảnh 41° và 79°).

### Thông (`blender/pines.py`)
- **LOD0:** mỗi cành là một quạt ngắn rồi chia nhánh: lớp dưới 3 nhánh, lớp trên và vòng ngọn 2 nhánh. Mỗi nhánh là một sống lá có hai sườn rủ, vai rộng rồi nhọn; nhánh bên ngắn hơn và rủ hơn. Nửa trong của cành vẫn liền để tầng giữ được khối.
- **Chồi ngọn:** nụ thon phình nhẹ + hai vòng chồi non hếch lên (6 và 5 chồi); vòng ngọn 7 cành thay vì 6.
- **LOD1 (mức Thấp):** mỗi tầng là hai váy chồng nhau như hai lớp cành ở LOD0 (váy dưới dài rủ, váy trên ngắn và phẳng hơn), thêm váy nhỏ cho vòng ngọn và ngọn thon thay cho nón mập. Thân còn 4 cạnh × 3 vòng. Ngân sách giữ theo `MIDDLE_BUDGET`.
- **LOD2:** cùng số tam giác; chỉ khe giữa các mũi sâu hơn một chút.
- Tuyết: ở LOD0 tuyết phủ sống lá, mũi nhánh còn xanh; LOD1 còn viền xanh ở mũi.
- LOD0 được nâng sáng 0,05 trong bước nướng AO vì các nhánh che nhau nhiều hơn lưỡi cành cũ.

## Tam giác trong file

| Mesh | Trước | Sau |
|---|---:|---:|
| Đáy L0 (băng 0+ / 3+) | 26 972 / 900 | 29 202 / 900 |
| Đáy L1 | 9 462 / 270 | 10 118 / 270 |
| Đáy L2 (cũng là bản bóng) | 2 906 | 2 612 |
| Đáy, đỉnh cả ba LOD | 46 466 | 58 151 |
| Thông A (L0 / L1 / L2) | 2 815 / 317 / 118 | 3 932 / 316 / 118 |
| Thông B | 2 503 / 275 / 98 | 3 510 / 272 / 98 |
| Thông C | 2 383 / 275 / 98 | 3 356 / 272 / 98 |

| File | Trước (byte) | Sau (byte) |
|---|---:|---:|
| `C:\Users\Admin\Desktop\diorama\dao-under.js` | 1 152 449 | 1 290 036 |
| `C:\Users\Admin\Desktop\diorama\dao-pines.js` | 125 567 | 210 838 |

Hình học đáy đảo sau gzip 602 334 → 705 518 byte; hai ảnh atlas không đổi (73 126 + 187 066).

## `__dao.drawReport()` (đảo dựng hết bằng `GrowArt`, thu, 12h, trời quang)

Hai lần đo mỗi bên, xen kẽ trước/sau; góc rộng `[-41.5,37.5,46.2] → [0,1.5,0]` và góc mặc định cho cùng số ở Thấp.

| Trạng thái | Lượt vẽ | Tam giác trước | Tam giác sau | `loadUnder` trước → sau | `loadPines` trước → sau |
|---|---:|---:|---:|---:|---:|
| Thấp, rộng | 158 → 158 | 315 300 / 315 272 | 315 958 / 316 070 | 15 204 → 15 764 | **1 734 → 1 720** |
| Cao, rộng | 160 → 160 | 944 102 / 944 074 | 952 542 / 952 654 | 33 344 → 35 478 | 15 402 → 21 596 |
| Cao, mặc định | 160 → 160 | 947 636 / 947 608 | 956 076 / 956 188 | 33 344 → 35 478 | 15 402 → 21 596 |

- **Thông ở mức Thấp không tăng: 1 734 → 1 720 tam giác** (LOD1), lượt bóng vẫn LOD2 = 628.
- Đáy đảo ở Thấp tăng 560 tam giác (mesh L1 +656, tinh thể −96: ít hơn 2 viên); cả khung ở Thấp +0,2 %. Bóng của đáy vẽ L2: 2 906 → 2 612.
- Ở Cao cả khung +8 440 tam giác (+0,9 %): thông +6 194, đáy +2 134. Lượt vẽ không đổi.

## `__dao.perfReport(['low','high'])` (góc rộng, cả khung gồm bóng và hậu kỳ)

| Mức | calls trước → sau | tris trước (2 lần) | tris sau (2 lần) | benchMs trước (2 lần) | benchMs sau (2 lần) |
|---|---:|---:|---:|---:|---:|
| Thấp | 203 → 203 | 414 381 / 414 353 | 415 039 / 415 151 | 6.85 / 8.42 | 7.51 / 6.72 |
| Cao | 276 → 276 | 1 206 363 / 1 206 335 | 1 214 509 / 1 214 621 | 9.82 / 8.87 | 9.02 / 7.58 |

`benchMs` lần này cao và nhiễu hơn các vòng trước (máy đang chạy cùng lúc một phiên Vector khác và Blender), nên chỉ đọc được là "không thấy khác trong sai số"; calls và tris là số so được. Số thô: `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\P2a\numbers.json`.

## Cách chụp

- "Trước" và "sau" chụp trên **cùng một bản chụp của trang** (chép `dao-coi-nuoc.html` lúc 10:50, thêm `<base href="/">` và cho tên hai file asset lấy từ query string), để mã trang đang được phiên B8 sửa không lẫn vào so sánh. Bản chép và hai bản asset tạm đã xóa sau khi chụp; hình học trong bản tạm trùng byte với file ở gốc repo (đã so băm của phần `bin` đã giải nén).
- Đảo dựng hết bằng `GrowArt.apply` (không ghi save), giờ, mùa, thời tiết và máy quay ép qua `__dao`.
- Sau khi ghi asset vào gốc repo: mở **trang thật hiện tại** (`dao-coi-nuoc.html`, không sửa) với cache tắt → `underside` 58 151 đỉnh, ba mesh thông 3 906 / 3 473 / 3 328 đỉnh, `Deep.old = null`, `pineSrc = null`, console trống; ảnh `real-*.jpg`.
- Công cụ: `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\P2a\tools\shoot.mjs`, `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\P2a\tools\harness.py`.

| Góc | Máy quay → đích |
|---|---|
| default | `[-32.6,29.5,36.3] → [0,1,0]` |
| side | `[-27,1.5,31] → [0,-3.5,0]` |
| below-far / below-b | `[-22,-24,30] → [0.5,-6,0]` / `[21,-25,-27] → [0.5,-6,0]` |
| rim / vine / blocks | `[-14.5,-0.3,16] → [-8.7,-1.7,9.7]` / `[-15.4,-0.6,8.9] → [-11.26,-1.5,6.5]` / `[12.5,-3,21.5] → [6,-4.6,10.5]` |
| far / far-side (LOD2) | `[-80,60,89] → [0,-2,0]` / `[-95,-6,105] → [0,-4,0]` |
| pines-close / lowangle | `[-2,12,12] → [-8,3.6,-8]` / `[-4.5,3.2,4.5] → [-8.5,4.4,-8]` |
| pines-right / top | `[24,6.5,-17] → [9.6,3,-7.2]` / `[-3.5,10,0.5] → [-9.4,7.6,-7.6]` |

## Ảnh (`production/qa/evidence/L4d/P2a/`)

30 bộ ba `before-<tên>.jpg` / `after-<tên>.jpg` / `compare-<tên>.jpg` (trước | sau):

- Đáy đảo: `default-high`, `default-low`, `default-high-winter`, `side-high`, `side-low`, `side-high-18h`, `side-high-22h`, `side-high-winter`, `below-far-high`, `below-far-low`, `below-b-high`, `rim-high`, `rim-low`, `rim-high-winter`, `vine-high`, `vine-low`, `blocks-high`, `far-high`, `far-low`, `far-side-high`.
- Thông: `pines-close-high`, `pines-close-low`, `pines-close-high-18h`, `pines-close-high-winter`, `pines-close-low-winter`, `pines-lowangle-high`, `pines-lowangle-low`, `pines-right-high`, `pines-top-high`, `pines-top-low`.
- Trang thật sau khi thay asset: `real-default-high.jpg`, `real-default-low.jpg`, `real-side-high.jpg`, `real-pines-close-high.jpg`, `real-pines-close-low.jpg`.
- Blender: `blender-under-compare-side.jpg`, `blender-under-compare-rim.jpg`, `blender-under-compare-below.jpg` (trái là ảnh B5), `blender-under-after-side-l1.jpg`, `blender-pines-compare-front.jpg`, `blender-pines-compare-above.jpg`, `blender-pines-after-middle.jpg`.

![Đáy đảo nhìn ngang, trước | sau](compare-side-high.jpg)
![Thông cận, trước | sau](compare-pines-close-high.jpg)

## Đã kiểm

- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (chỉ đọc, trang hiện tại): `ok script 1 (773886 bytes)`, `0 failed`.
- Smoke `tools/orchestra/smoke-page.js` trên trang thật với asset mới, save xóa sạch trước khi chạy: `pass true`, `fail []`, `errors 0` (`smoke.json`).
- Console trống ở mọi lần chụp (trang chụp và trang thật).
- Giải mã lại hai file: cùng bộ khóa với bản cũ, `i16 = 1`, chỉ số lớn nhất 58 150, vòng đỉnh mép cỏ (y = 0, r > 13) vẫn 171 đỉnh, 21 cụm tinh thể.
- Đã nhìn: thu và đông; 12h, 18h, 22h; mức Cao và Thấp; LOD0, LOD1, LOD2.

## Chưa kiểm

- Iris Xe hay máy nào khác; mức Vừa và Tối đa bằng ảnh.
- Xuân, hạ, mưa, bão.
- Chuyển LOD khi máy quay đang chuyển động (chỉ ảnh tĩnh ở từng bậc).
- Thời gian nạp trang với thêm 223 KB (hai file cộng lại).
- Dự phòng khi thiếu file asset: không chạy lại vì mã nạp không đổi.
- Bản đồ bóng của thông và đáy đảo chỉ nhìn qua ảnh chung, không soi riêng.
