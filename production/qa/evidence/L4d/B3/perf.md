# L4d vòng B3: thông + cây non

Ngày đo: 2026-12-03. Máy: GTX 1660 SUPER (ANGLE D3D11), Chrome qua `tools/orchestra/playtest.mjs`, khung 1920×1080.
Chưa commit. Người chấm: Vector tự chấm (`self-review.md` cùng thư mục).

## Đã đổi gì

### Thông (6 cây, `PINES`)
- Dựng trong Blender bằng `blender/pines.py` (xuất `blender/out/pines/pines.json`), đóng gói bằng `blender/pack_pines.py`
  thành `dao-pines.js` (125 567 byte, nạp sau `dao-paths.js`).
- 3 biến thể: A (cao, 6 tầng), B (rộng, 5 tầng, khe hở lớn), C (non, vẹo, 5 tầng). Thân cong, ngọn nghiêng; mỗi tầng là hai lớp
  cành rủ mép lượn sóng, phía quay ra mép đảo ngắn hơn, vài cành bỏ trống để lộ thân.
- Màu đỉnh: lá kim họ `#2c4f33` (trong tối và lạnh, mép trên sáng), vỏ `#54392a`, nhân AO bắn tia trong Blender. Không có ảnh
  texture nào.

  | Biến thể | LOD0 | LOD1 | LOD2 (cũng là bản bóng) |
  |---|---|---|---|
  | A | 2 815 | 317 | 118 |
  | B | 2 503 | 275 | 98 |
  | C | 2 383 | 275 | 98 |

- Trên trang: `loadPines()` tạo 3 `InstancedMesh` (mỗi biến thể 2 cây), một vật liệu `MeshStandardMaterial` chung: đung đưa theo
  gió, sọc lá kim tỏa từ thân, tuyết theo `uSnow` chỉ trên mặt trên từng tầng. Ba LOD là ba đoạn chỉ số của cùng một geometry.
- `pineLod()` chạy mỗi khung: LOD0 khi cây gần nhất cách máy quay < 70, LOD1 < 110, xa hơn LOD2; mức Thấp lùi một bậc. Ở các
  góc chuẩn: Cao = LOD0, Thấp = LOD1. Bóng luôn vẽ LOD2 (`onBeforeShadow`).
- Dự phòng: nếu `dao-pines.js` không nạp được thì nón cũ + thân cũ vẫn hiện (đã thử bằng cách đổi tên file; không lỗi console).
- Thân thông thủ tục cũ tách khỏi mesh vỏ chung để gỡ được khi bản mới nạp xong. Chuỗi `rng()` của trang giữ nguyên
  (checksum vị trí cỏ, hoa, thẻ lá trước = sau).

### Cây non (dải Sửa đảo) và "cây trẻ" (meadow bậc 4)
- `sapling()`: thân mảnh uốn cong + 2 cành nhỏ, đầu lá là 3 tán L4a thu nhỏ chồng nhau; mùa đông trơ cành.
- Tán thuộc từng dải dựng bằng `bandCrown()`: `InstancedMesh` nhỏ dùng chung geometry và vật liệu tán L4a, đổi màu theo mùa
  cùng các tán lớn; không đổ bóng.
- **Sửa lỗi có sẵn:** 4 tán của cây trẻ bậc 4 trước đây nằm trong mesh tán toàn đảo nên lơ lửng giữa trời khi save chưa tới
  bậc 4. Giờ chúng thuộc dải của mình và chỉ hiện cùng thân.

### `drawReport`
- Mesh dùng chung geometry (tán L4a, tán dải) tự báo đoạn đang vẽ qua `userData.drawRange()`, để số tam giác không bị đếm
  cả geometry.
- Cột `castTris` của `drawReport` đếm theo đoạn vẽ chính, nên với thông ở Cao nó ghi 15 402 dù lượt bóng chỉ vẽ LOD2 (628).

## Tam giác và lượt vẽ của riêng thông

| | Trước | Sau, Thấp (LOD1) | Sau, Cao (LOD0) |
|---|---|---|---|
| Tam giác lượt chính | 2 126 (Thấp) / 2 366 (Cao) | 1 734 | 15 402 |
| Tam giác lượt bóng | như lượt chính | 628 | 628 |
| Lượt vẽ lượt chính | 1 (+ thân nằm trong mesh vỏ chung) | 3 | 3 |

Đích "tam giác thông không tăng ở mức Thấp": đạt (2 126 → 1 734). Ở Cao thông tăng khoảng 13 000 tam giác, đổi lấy cành thật.
Lượt vẽ tăng 2 vì ba biến thể là ba `InstancedMesh`; xem câu hỏi trong báo cáo.

## `__dao.drawReport()` trước → sau (lượt chính)

| Trạng thái | Lượt vẽ | Tam giác | Vật đổ bóng | Tam giác đổ bóng (theo `drawReport`) |
|---|---|---|---|---|
| saved-low-wide | 203 → 203 | 332 529 → 330 504 | 24 → 27 | 148 462 → 146 362 |
| saved-low-iso | 148 → 147 | 319 849 → 317 662 | 24 → 27 | 148 462 → 146 362 |
| saved-high-wide | 205 → 203 | 906 655 → 917 886 | 76 → 79 | 243 572 → 254 928 |
| saved-high-iso | 147 → 150 | 887 480 → 897 781 | 69 → 71 | 226 772 → 237 168 |
| max-low-wide | 359 → 360 | 576 773 → 576 993 | 28 → 32 | 187 424 → 187 440 |
| max-low-iso | 302 → 305 | 561 633 → 561 857 | 27 → 31 | 187 388 → 187 404 |
| max-high-wide | 364 → 363 | 1 162 795 → 1 176 710 | 105 → 108 | 297 938 → 311 014 |
| max-high-iso | 303 → 306 | 1 148 230 → 1 162 153 | 96 → 99 | 280 142 → 293 218 |

`saved` = save mới, `max` = dựng hết; `wide` = `[-41.5,37.5,46.2] → [0,1.5,0]`, `iso` = `[-3,13,21] → [1,1,0]`.
Cột "sau" đo trên file cuối cùng. Lượt vẽ cả cảnh dao động khoảng ±4 và tam giác vài trăm giữa các lần đo vì sinh vật và lá bay
(lần đo trước đó trên cùng code thông cho 201 / 146 / 199 / 145 / 364 / 305 / 366 / 306 lượt vẽ). Phần do B3: thông +2, tán cây non +1, tán cây trẻ
+1 khi tới bậc 4, batch đĩa lá cũ của cây non −1.

## `__dao.perfReport(['low','high'])` trước → sau (cả khung, gồm bóng và hậu kỳ)

Đo xen kẽ trước/sau, hai lần mỗi bên, trang "trước" là bản trước B3 mở từ file tạm (đã xóa).

| Trạng thái | Lượt vẽ | Tam giác | ms/khung (bench) |
|---|---|---|---|
| Save mới, Thấp | 231 / 228 → 236 / 232 | 424 789 / 424 464 → 420 580 / 420 397 | 3.67 / 3.61 → 4.08 / 3.73 |
| Save mới, Cao | 298 / 299 → 302 / 303 | 1 197 605 / 1 197 670 → 1 203 825 / 1 203 652 | 5.78 / 5.78 → 5.86 / 4.52 |
| Dựng hết, Thấp | 399 / 399 → 406 / 404 | 708 550 / 708 231 → 706 860 / 706 681 | 4.8 / 5.11 → 5.06 / 5.15 |
| Dựng hết, Cao | 492 / 495 → 500 / 501 | 1 508 662 / 1 508 731 → 1 521 017 / 1 520 844 | 6.06 / 6.04 → 6.1 / 6.1 |

Bảng A/B trên đo trước lần chỉnh dáng cây non cuối cùng (cây cao hơn một chút, ba tán tách tầng, mức Thấp vẽ 60% lá thay vì 50%).
Một lượt đo lại trên file cuối cùng:

| Trạng thái | Lượt vẽ | Tam giác | ms/khung (bench) |
|---|---|---|---|
| Save mới, Thấp | 235 | 421 205 | 3.93 |
| Save mới, Cao | 306 | 1 205 609 | 5.06 |
| Dựng hết, Thấp | 407 | 707 266 | 5.35 |
| Dựng hết, Cao | 500 | 1 520 877 | 6.09 |

Lượt vẽ cả khung tăng 4–8 (lượt chính +2…3 và lượt bóng +2…3). Thời gian nằm trong mức nhiễu của máy này (±1 ms).
Số thô: `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\B3\numbers-before.json`, `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\B3\numbers-after.json`, `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\B3\numbers-ab.json`.

## Ảnh

Mỗi tên có ba file: `before-<tên>.jpg`, `after-<tên>.jpg`, `compare-<tên>.jpg` (trước | sau), đều trong thư mục này.

| Tên | Nội dung |
|---|---|
| `pines-close-high` | Cận rừng thông, Cao, 12h |
| `pines-lowangle-high` | Cận từ thấp, Cao |
| `pines-right-high` | Hai cây thông phía sau tháp, Cao |
| `pines-close-18h` | Cận rừng thông, 18h |
| `pines-close-low` | Cận rừng thông, Thấp |
| `pines-close-winter` | Cận rừng thông, mùa đông |
| `default-max-high`, `default-max-low`, `default-max-winter` | Góc mặc định, đảo dựng hết |
| `sapling-close-high`, `sapling-close-low`, `sapling-close-winter` | Cận cây non |

Ảnh dựng trong Blender: `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\B3\blender-pines-front.jpg`, `C:\Users\Admin\Desktop\diorama\production\qa\evidence\L4d\B3\blender-pines-above.jpg`.

## Đã kiểm
- `node tools/orchestra/check-page.mjs`: `ok script 1 (695834 bytes) / 0 failed`.
- Smoke trên run mới (`tools/orchestra/smoke-page.js`): `pass true, fail [], errors 0`.
- `__dao.growArt.v3bPathCheck()` = `[]`. `meadowPathCheck()` trả 2 mục "glow mushroom:edge:wj-tree-1", giống hệt trang trước B3.
- Console trống ở các trạng thái đã chụp; gió bão không làm vỡ hình thông.
- Đã nhìn: 12h, 18h, 22h, mùa thu, mùa đông, mức Thấp và Cao.

## Chưa kiểm
- Iris Xe hay bất kỳ máy nào khác; mức Vừa và Tối đa.
- Thông và cây non trong mưa, mùa xuân, mùa hạ (chỉ xem thu và đông).
- Chuyển LOD khi máy quay đang chuyển động (chỉ xem ở các góc đứng yên; chưa biết có giật hình lúc đổi bậc không).
- Save chơi thật lên từng bậc meadow (dùng bản xem trước dựng hết).
- Cây trẻ bậc 4 sau khi sửa: thấy chúng hiện/ẩn đúng qua số instance, chưa có ảnh cận rõ vì bị tán lớn che.
