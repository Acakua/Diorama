# L4d: số đo (Vector, 2026-12-03)

Máy: GTX 1660 SUPER, Chrome không đầu, canvas 1904×985, trang phục vụ ở cổng 8765. Save mới, mùa thu, 12h, trời quang.
Góc rộng `[-41.5,37.5,46.2] -> [0,1.5,0]`, góc iso `[-3,13,21] -> [1,1,0]`. "Dựng hết" = xem trước bậc cao nhất của mọi
khu bằng `GrowArt.apply` (không ghi save). Chưa đo trên Iris Xe.

## Giai đoạn A: số nền (chưa đổi gì về hình)

Giai đoạn A chỉ thêm `drawReport` và nhãn `userData.owner` / tên dải `GrowArt`; không có cặp trước/sau về hình.

### `__dao.drawReport()` (pass cảnh, sau khi cắt theo khung hình)

| Đảo | Mức | Góc | Lượt vẽ | Tam giác | Lượt vẽ có alpha | Đổ bóng (lượt / tam giác) | Bị cắt ngoài khung |
|---|---|---|---|---|---|---|---|
| Save mới | Thấp | wide | 225 | 341 700 | 79 | 24 / 149 542 | 0 |
| Save mới | Cao | wide | 222 | 917 136 | 76 | 76 / 246 132 | 0 |
| Dựng hết | Thấp | wide | 432 | 1 005 229 | 116 | 54 / 345 810 | 0 |
| Dựng hết | Cao | wide | 426 | 1 580 659 | 110 | 138 / 474 468 | 0 |
| Save mới | Thấp | iso | 160 | 326 124 | 49 | 25 / 149 926 | 52 |
| Save mới | Cao | iso | 161 | 894 608 | 50 | 69 / 228 692 | 52 |
| Dựng hết | Thấp | iso | 351 | 974 234 | 81 | 53 / 345 618 | 65 |
| Dựng hết | Cao | iso | 348 | 1 541 352 | 82 | 128 / 456 356 | 68 |

Save mới, Thấp, góc rộng, theo hàm dựng (14 nhóm nhiều lượt vẽ nhất):

| Hàm dựng (`userData.owner`) | Lượt vẽ | Tam giác | Có alpha | Đổ bóng | Vật liệu |
|---|---|---|---|---|---|
| buildAtmos | 33 | 2 120 | 31 | 0 | MeshStandard×2, Shader×12, Sprite×18, Points×1 |
| buildCreatures | 33 | 891 | 8 | 0 | MeshStandard×33 |
| loadVRM | 29 | 35 696 | 29 | 6 | Shader×29 |
| buildCreatures2 | 24 | 8 196 | 0 | 0 | MeshStandard×24 |
| buildPerson | 16 | 11 944 | 0 | 1 | MeshPhysical×6, MeshStandard×10 |
| buildLife | 15 | 3 112 | 0 | 0 | MeshStandard×15 |
| buildYard | 12 | 5 054 | 0 | 4 | MeshStandard×12 |
| buildTrees | 9 | 112 926 | 4 | 5 | MeshStandard×9 |
| buildBowl | 7 | 12 222 | 1 | 0 | MeshStandard×6, MeshBasic×1 |
| buildPlaces | 7 | 9 636 | 0 | 2 | MeshStandard×7 |
| buildZones | 7 | 5 658 | 0 | 3 | MeshStandard×7 |
| buildMagic | 6 | 54 | 3 | 0 | Shader×1, Sprite×2, MeshStandard×3 |
| buildDepths | 5 | 11 780 | 0 | 0 | MeshStandard×5 |
| buildGrass | 4 | 69 092 | 0 | 1 | MeshStandard×4 |

Dựng hết, Thấp, góc rộng:

| Hàm dựng (`userData.owner`) | Lượt vẽ | Tam giác | Có alpha | Đổ bóng | Vật liệu |
|---|---|---|---|---|---|
| buildHouse | 68 | 215 954 | 5 | 30 | MeshStandard×68 |
| buildCreatures | 67 | 2 441 | 32 | 0 | MeshStandard×67 |
| buildPlaces | 50 | 56 712 | 2 | 2 | MeshStandard×48, Sprite×1, Points×1 |
| buildCreatures2 | 39 | 12 888 | 0 | 0 | MeshStandard×39 |
| buildAtmos | 35 | 2 124 | 33 | 0 | MeshStandard×2, Shader×12, Sprite×20, Points×1 |
| loadVRM | 29 | 35 696 | 29 | 6 | Shader×29 |
| buildHens | 26 | 18 504 | 0 | 0 | MeshBasic×8, MeshStandard×18 |
| buildYard | 23 | 339 164 | 0 | 3 | MeshStandard×23 |
| buildPerson | 16 | 11 944 | 0 | 1 | MeshPhysical×6, MeshStandard×10 |
| buildLife | 16 | 5 192 | 0 | 1 | MeshStandard×16 |
| buildZones | 13 | 21 694 | 1 | 3 | MeshStandard×12, MeshBasic×1 |
| buildTrees | 11 | 124 054 | 4 | 5 | MeshStandard×11 |
| buildDepths | 10 | 28 214 | 3 | 0 | MeshStandard×7, Sprite×1, Shader×2 |
| buildBowl | 7 | 12 222 | 1 | 0 | MeshStandard×6, MeshBasic×1 |

### `await __dao.perfReport()` (góc rộng; lượt vẽ và tam giác của cả khung, gồm cả bóng và hậu kỳ)

| Trạng thái | ms/khung (bench) | Lượt vẽ | Tam giác | Logic ms | CPU cảnh (không bóng / có bóng) | GPU cảnh (không bóng / có bóng) |
|---|---|---|---|---|---|---|
| Save mới, Thấp | 4.3 | 250 | 434 231 | 1.125 | 2.775 / 3.02 | 6.343 / 4.018 |
| Save mới, Vừa | 5.27 | 323 | 849 461 | 1.07 | 2.851 / 3.73 | 7.11 / 4.714 |
| Save mới, Cao | 5.84 | 321 | 1 210 837 | 0.99 | 2.571 / 3.257 | 5.993 / 5.438 |
| Save mới, Tối đa | 6.29 | 321 | 1 210 837 | 1.112 | - / 3.591 | - / 5.724 |
| Dựng hết, Thấp | 5.22 | 488 | 1 294 416 | 1.026 | 3.596 / 4.14 | 5.457 / 4.783 |
| Dựng hết, Cao | 6.07 | 589 | 2 102 704 | 0.986 | - / 4.779 | - / 5.562 |

Một lượt đo mỗi dòng. Thời gian (ms) trên máy này dao động khoảng ±1 ms giữa các lượt và các cột GPU là trung bình trượt
kéo qua nhiều mức, nên chỉ lượt vẽ và tam giác là so được chắc chắn. Số thô:
`production/qa/evidence/L4d/tools/baseline-drawReport.json`, `production/qa/evidence/L4d/tools/baseline-perfReport.json`.

So với đích của brief (Thấp, góc mặc định: ≤ 150 lượt vẽ, ≤ 250k tam giác): save mới 225 / 342k; dựng hết 432 / 1 005k.

## Chưa kiểm
- Iris Xe hay bất kỳ máy nào khác.
- Một save chơi thật tới bậc cao (số "dựng hết" là bản xem trước).
- Góc mặc định `[-32.6,29.5,36.3] -> [0,1,0]` (đo ở góc rộng và iso theo brief).
- Mùa khác, đêm, mưa/tuyết (vật theo mùa và thời tiết đang ẩn nên chưa tính vào lượt vẽ).
- Mái nhà mở: 458 mesh hiện, 1 738 710 tam giác ở Cao (một lần đếm, chưa có `drawReport`).

## Vòng B1: nhà + tháp

Chi tiết, bảng `drawReport` và `perfReport` trước/sau: `production/qa/evidence/L4d/B1/perf.md`.
Đảo dựng hết, Thấp, góc rộng: 427 → 387 lượt vẽ, 1 005 463 → 832 985 tam giác,
tam giác đổ bóng 346 194 → 188 888. Save mới không đổi (nhà chưa dựng).

## Vòng B2: lối sỏi cuội

Chi tiết: `production/qa/evidence/L4d/B2/perf.md`. Đảo dựng hết, Thấp, góc rộng: 361 → 359 lượt vẽ,
824 766 → 577 855 tam giác. Lối: 250 988 → nhiều nhất 10 285 tam giác, vẫn 3 lượt vẽ.

Vòng 2 (sau Gemini FAIL 6,5): hết vệt đen ở mép atlas, mép lối mềm, tuyết phủ đều; lối nhiều nhất 9 225 tam giác,
vẫn 3 lượt vẽ; `dao-paths.js` 113 402 byte. Atlas nhà của B1 được nướng lại để sửa cùng lỗi mép.

## Vòng B3: thông + cây non

Chi tiết: `production/qa/evidence/L4d/B3/perf.md`, tự chấm: `production/qa/evidence/L4d/B3/self-review.md`.
Thông: 2 126 → 1 734 tam giác ở Thấp, 2 366 → 15 402 ở Cao (cành thật, 3 biến thể, 3 LOD), 1 → 3 lượt vẽ, bóng 628.
Đảo dựng hết, Thấp, góc rộng: 359 → 364 lượt vẽ, 576 773 → 576 762 tam giác. `dao-pines.js` 125 567 byte.
Sửa kèm: tán cây trẻ bậc 4 không còn lơ lửng khi chưa tới bậc.

## Vòng B4: công trình nhỏ + vật giữ chỗ

Chi tiết: `production/qa/evidence/L4d/B4/perf.md`, tự chấm: `production/qa/evidence/L4d/B4/self-review.md`.
Cầu, bến + nhà thuyền, chuồng gà, cối xay gió, trại, trụ phòng thủ dựng lại trong Blender trên atlas kiến trúc B1
(`dao-small.js` 842 295 byte, không có texture riêng), mỗi công trình 1 lượt vẽ (cối xay 2, ba trụ 4 instanced), 3 LOD.
Đảo dựng hết (kể cả chuồng bậc 3 và trụ cấp 10; cách đo khác B3), Thấp, góc rộng: 384 → 372 lượt vẽ,
585 924 → 516 304 tam giác; Cao: 387 → 372, 1 185 641 → 1 123 370. Save mới, Thấp: 198 → 198, 330 509 → 325 976.
Thêm mặt nạ cỏ; sửa Tomori lẹm khúc gỗ.

## Vòng B5: đáy đảo + lòng đảo (Gầm đảo)

Chi tiết: `production/qa/evidence/L4d/B5/perf.md`, tự chấm: `production/qa/evidence/L4d/B5/self-review.md`.
Bát đất nâu, ống mạch xanh lơ, rễ que, đá nón (11 lượt vẽ) thay bằng một mesh vách đá phân tầng dựng trong Blender
(atlas riêng 1024², L0 27 872 / L1 9 732 / L2 2 906 tam giác, bóng bằng L2) + 2 lượt tinh thể instanced + tim đá;
`dao-under.js` 1 152 449 byte. Đảo dựng hết, góc rộng, Thấp: 372 → 363 lượt vẽ, 516 458 → 492 366 tam giác;
Cao: 374 → 367, 1 123 528 → 1 113 740. Save mới, Thấp: 198 → 194, 326 130 → 317 482; Cao: 198 → 196, 915 088 → 919 876.
Sửa kèm 3 P2 của B4: mái cầu tan dần khi cận trại, mặt nạ cỏ sân gà theo bậc, cỏ quanh trại không còn túm dẹt.

## Vòng B6: gộp lượt vẽ sinh vật

Chi tiết: `production/qa/evidence/L4d/B6/perf.md`, tự chấm: `production/qa/evidence/L4d/B6/self-review.md`.
Gà, koi, hạc, sẻ, mossling, mandrake, bướm, bướm đêm thành 8 `InstancedMesh` chạy chuyển động trong một vertex shader chung;
mèo, cú, cừu mây, rồng, salamander thành `SkinnedMesh` 1 lượt vẽ; mô hình dựng lại trong Blender
(`dao-critters.js` 259 018 byte). Lượt vẽ sinh vật: save mới 47 → 3; dựng hết 146 → 10 (22h: 125 → 9);
đủ bạn đảo 236 → 17 (11 loài + 6 đạo cụ không đổi). Đủ bạn đảo, góc rộng, Thấp: 453 → 237 lượt vẽ,
521 840 → 481 138 tam giác; Cao: 458 → 242, 1 139 092 → 1 100 679.
Save mới, Thấp: 194 → 149, 317 370 → 316 591.
Sinh vật không đổ bóng ở Thấp. Sửa gà chồng nhau: ngày 61 % mẫu có cặp < 0,2 → 0 % < 0,44; đêm 100 % → 0 % < 0,2.

## Vòng B7: công trình nhỏ còn lại, đá và đạo cụ

Chi tiết: `production/qa/evidence/L4d/B7/perf.md`, tự chấm: `production/qa/evidence/L4d/B7/self-review.md`.
Cối nước, vườn (cây trồng theo mùa), vườn trăng, kho củi, hiên và sân, vòng đá + sàn đài, bàn trà và xích đu dựng lại trong Blender
trên atlas kiến trúc B1 (`dao-props.js` 1 268 372 byte, không có texture riêng): 13 mesh theo bậc + 4 hình lặp
(đá tảng gộp, sỏi, nấm, đèn đường instanced). Đá tự nhiên vẽ bằng vân đá của trang. Cọc mốc công trường gộp một mesh; cỏ co lại dưới vật đặt trên đất.
Góc rộng, dựng hết, Thấp: 232 → 186 lượt vẽ, 469 110 → 315 535 tam giác;
Cao: 231 → 185, 1 093 066 → 944 331.
Save mới, Thấp: 148 → 126, 316 652 → 282 987;
Cao: 148 → 129, 921 872 → 885 305.

## Vòng B8: mây, khói, sương, hạt + ba đổi công nghệ

Chi tiết: `production/qa/evidence/L4d/B8/perf.md`, tự chấm: `production/qa/evidence/L4d/B8/self-review.md`.
Mây, khói, sương thác, lá rơi, tia lửa, ánh lửa lò, đom đóm, mưa, tuyết, mây tưới vườn thành **một** lượt vẽ `air`
(thẻ instanced quay mặt về máy quay, một shader, alpha nhân sẵn; mưa/tuyết rơi trong vertex shader) + một mesh sương sáng sớm mới;
không có file tài nguyên mới, không dùng Blender. Nhóm khí quyển: 27–37 → 1 lượt vẽ (6h, sương, mưa, tuyết: 2).
Góc rộng 12h, save mới, Thấp: 126 → 98 lượt vẽ, 282 987 → 280 926 tam giác; Cao: 129 → 99, 885 305 → 883 240.
Dựng hết, Thấp: 186 → 157, 315 535 → 313 472; Cao: 185 → 159, 944 331 → 942 289.
Đủ bạn đảo, Thấp: 189 → 163; Cao: 197 → 161. (`drawReport` đếm `air` là 2 tam giác; thực 1 232 lúc quang, 6 432 lúc mưa/tuyết.)
benchMs đo xen kẽ 8 vòng: Thấp 6,10 → 6,03 ms, Cao 7,53 → 7,55 ms (không đổi trong mức nhiễu).
Đổi công nghệ: không còn `MeshPhysicalMaterial` (vải dùng Standard + một dòng ngả màu ở mép nghiêng); DOF còn 40 % khi máy quay lại gần dưới 6 đơn vị,
không đổi từ khoảng cách mặc định; `refreshEnv` theo ngưỡng màu trời 12 %: một ngày quang 1x 131 → 70 lần.
Sửa kèm hai lỗi có sẵn: khói ra ở thân ống khói thay vì miệng ống, và nhịp khói kẹt tới 99 s.
