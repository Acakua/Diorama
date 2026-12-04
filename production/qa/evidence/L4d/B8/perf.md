# L4d / B8: mây, khói, sương, hạt + ba đổi công nghệ

Trang: `dao-coi-nuoc.html` (825 340 byte, gzip 283 136; trước B8 814 570 / 278 356). Không có file tài nguyên mới, không dùng Blender.
Số đo thô: `numbers-before.json` (= số "sau" của B7, cùng trang với commit 1ae1078), `numbers-after.json`, `env-refresh.json` trong thư mục này.
Máy đo: máy phát triển (GPU rời), Chromium qua playtest; "wide" là góc rộng 12h, "saved" = save mới, "max" = dựng hết, "all" = dựng hết + đủ bạn đảo.

## Đã đổi gì

### Khí quyển: một lượt vẽ
- Đối tượng `Air`: **một** `Mesh` dùng `InstancedBufferGeometry` gồm các thẻ quay mặt về máy quay, một `ShaderMaterial`, hoà trộn alpha nhân sẵn
  (`One / OneMinusSrcAlpha`), nên thẻ phát sáng (alpha 0) và thẻ che phủ vẽ chung một lượt. Mỗi thẻ có vị trí, kích thước/tỉ lệ/góc xoay/loại, màu, và hai số phụ
  (độ cao cắt phẳng chân, ô ảnh). Sức chứa 3 216 thẻ; lúc không mưa tuyết chỉ vẽ 616.
- Các loại thẻ: mây (372, Thấp bỏ một phần ba và phóng to phần còn lại), mây tưới vườn (11), sương thác (22), khói (40), lá/cánh hoa rơi (70), tia lửa/vụn gỗ/giọt nước (60),
  ánh lửa lò (1), đom đóm (40), mưa hoặc tuyết (2 600, rơi trong vertex shader; cùng một trường hạt chia theo `rainK`/`snowK`).
- Một ảnh 256² bốn ô (hai làn khói, một đụn bông, một ô trống) thay hai texture 128² cũ.
- Bỏ: 12 `InstancedMesh` mây (2 material), 18 + 22 + 1 `Sprite` khói/sương/lửa (mỗi cái một material riêng), `InstancedMesh` lá rơi, `InstancedMesh` tia lửa,
  `Points` đom đóm, `LineSegments` mưa, `Points` tuyết, 11 `Sprite` mây tưới.
- Mây: đụn bông tròn mép mềm, chân cắt phẳng ở một độ cao chung của từng đám, màu bóng (`sky0.c2`) dồn về chân, đỉnh sáng hơn; nhìn từ trên vẽ chân trước đỉnh sau, từ dưới thì ngược lại,
  các đám sắp xa → gần. Thẻ mây viết lại mỗi 3 khung (mây trôi khoảng 1 mm một khung).
- Khói ống khói: phun từ miệng ống (sửa lỗi có sẵn `anim.chimneyTop` trỏ chung vào `anim.chimneyHigh`, nên khói ra ở thân ống thấp hơn 1,1 m), làn mảnh hơn và dày nhịp hơn
  (bếp đỏ 0,22 s một cụm thay 0,32 s; thức 0,55 s thay 1,2 s; 40 cụm thay 18), mỗi cụm xoay dần và lắc nhẹ khi lên cao, hiện ngay từ miệng ống, màu lấy theo giờ như cũ.
  Sửa thêm: nhịp phun không còn kẹt 99 s sau một quãng đêm (trước đây khói vắng tới 99 s sau khi Tomori thức).
- Sương sáng sớm (`anim.haze`, mới): **một** mesh shader gồm vành dưới gầm đảo và mảng trên ao; hiện 4h24–8h36 (đậm nhất 5h24–7h), và nhẹ khi trời sương/mưa/tuyết; ẩn hẳn ngoài các lúc đó.
- Mưa: vệt có đầu sáng đuôi mờ dài 1,2–2,8 m thay đoạn thẳng 0,5 m; bản cũ có khoảng 40 đoạn kéo dài 30 m do hai đầu đoạn thẳng quấn vòng lệch nhau, nay hết.
- Thời tiết, giờ, mùa, sự kiện I1 giữ nguyên; hạt Magic (1 `Points`) và tia sét (`anim.bolt`) không đụng.
- Chuỗi `rng()`/`rand()`/`pick()` lúc dựng giữ nguyên: checksum cỏ/hoa/tán và các giá trị dựng sau khí quyển (koi, chim, đom đóm, lá, mây) trùng bản trước.

### Đổi công nghệ
1. **Sheen → Standard.** Không còn `MeshPhysicalMaterial` nào trong trang. Bảy vật liệu vải của Tomori (áo choàng, áo, tất, tạp dề, váy, mũ nỉ, áo len) là `MeshStandardMaterial`
   giữ nguyên độ nhám và vân dệt; thay thuỳ sheen bằng một dòng trong shader: màu vải ngả về màu tuyết vải ở chỗ mặt vải quay nghiêng khỏi mắt
   (`mix(diffuse, nap, k·(1−N·V)²)`), và màu nền nhích 8 % về màu đó. Áo choàng đổi màu theo mùa như cũ.
2. **DOF dịu khi máy quay lại gần.** Bán kính mờ nhân thêm `soft = lerp(0.4, 1, sstep(6, 24, focus))`: từ khoảng cách mặc định (≥ 24) không đổi gì; dưới 6 đơn vị còn 40 %.
   Mờ của bầu trời giữ nguyên. Vừa và Cao vẫn bật DOF.
3. **`refreshEnv` theo màu trời.** Dựng lại môi trường khi một màu trời (thiên đỉnh, chân trời, mặt trời) lệch quá 12 % so với lần dựng trước, hoặc mặt trời lệch quá 0,16 rad (9°),
   hoặc độ đêm lệch quá 0,25, hoặc trăng lệch quá 0,3 rad; vẫn giới hạn 1,2 s một lần. Trước đây: cứ 0,18 giờ đảo một lần, kể cả trưa và đêm khi trời không đổi;
   và nếu lần đó rơi vào quãng giới hạn 1,2 s thì bị bỏ qua luôn tới mốc sau. Bộ đếm: `anim.envN`.

## Lượt vẽ và tam giác (drawReport, góc rộng 12h)

| trạng thái | mức | lượt vẽ trước → sau | tam giác trước → sau | buildAtmos trước → sau |
|---|---|---|---|---|
| save mới | Thấp | 126 → 98 | 282 987 → 280 926 | 29 → 1 |
| save mới | Cao | 129 → 99 | 885 305 → 883 240 | 31 → 1 |
| dựng hết | Thấp | 186 → 157 | 315 535 → 313 472 | 30 → 1 |
| dựng hết | Cao | 185 → 159 | 944 331 → 942 289 | 27 → 1 |
| đủ bạn đảo | Thấp | 189 → 163 | 327 622 → 325 565 | 27 → 1 |
| đủ bạn đảo | Cao | 197 → 161 | 952 312 → 950 250 | 37 → 1 |

Nhóm khí quyển theo giờ và thời tiết (đủ bạn đảo, Cao): 12h quang 1 (`air`); 6h 2 (`air` + `morning mist`); mưa 2; bão 1 (+1 tia sét khi chớp); 21h 1.
Hạt Magic của I1 vẫn là 1 `Points` thuộc `buildMagic`.

Lưu ý về số tam giác: `drawReport` đếm `air` là 2 tam giác vì nó là `Mesh` dùng `instanceCount` chứ không phải `InstancedMesh`. Thực tế là
\( 2 \times 616 = 1\,232 \) tam giác lúc quang và \( 2 \times 3\,216 = 6\,432 \) lúc mưa/tuyết (trước: khoảng 2 100 tam giác + 2 400 đoạn thẳng mưa hoặc 2 600 điểm tuyết).

perfReport(['low','high']), `calls` (cả bóng và hậu kỳ):

| trạng thái | Thấp trước → sau | Cao trước → sau |
|---|---|---|
| save mới | 153 → 126 | 209 → 183 |
| dựng hết | 233 → 202 | 305 → 275 |
| đủ bạn đảo | 233 → 204 | 310 → 279 |

Chương trình shader đang sống (đủ bạn đảo): 214 → 212; texture 93 → 92; geometry 226 → 225.

## benchMs: đo xen kẽ trước/sau (đủ bạn đảo, góc rộng 12h)

Máy có việc khác chạy nên một lần đo riêng lẻ không tin được (`numbers-after.json` có benchMs 7,9–11 ms vì đo lúc máy bận; không dùng để so).
8 vòng xen kẽ trang trước B8 / trang sau, lúc máy yên hơn:

| mức | trước (trung bình / trung vị) | sau (trung bình / trung vị) |
|---|---|---|
| Thấp | 6,10 / 6,05 ms | 6,03 / 5,97 ms |
| Cao | 7,53 / 7,56 ms | 7,55 / 7,39 ms |

Kết luận: benchMs **không đổi trong mức nhiễu**. 4 vòng có số chi tiết: CPU của lượt vẽ cảnh 3,58 → 3,18 ms (Thấp), 3,98 → 3,70 ms (Cao);
`logic` 1,44 → 1,52 ms (Thấp), 1,48 → 1,54 ms (Cao), tức việc viết thẻ mỗi khung tốn thêm khoảng 0,07 ms.
8 vòng đó đo trước bốn chỉnh nhỏ cuối (ảnh 256², mây viết lại mỗi 3 khung, điểm phun khói, độ sáng ánh lửa lò); 3 vòng đo lại trên bản cuối rơi vào lúc máy bận
(7–12 ms cả hai bên, xem `env-refresh.json`) nên không phân biệt được trước/sau.

## Số lần refreshEnv trong một ngày chơi

Một ngày quang ở tốc độ 1x (960 s thật), mức Vừa, đếm bằng `anim.envN` (trang trước B8 là bản tạm chèn đúng một bộ đếm, đã xoá):

| quãng giờ đảo | trước | sau |
|---|---|---|
| 0h–3h | 16 | 2 |
| 3h–6h | 17 | 18 |
| 6h–9h | 16 | 9 |
| 9h–12h | 16 | 5 |
| 12h–15h | 17 | 5 |
| 15h–18h | 17 | 8 |
| 18h–21h | 16 | 21 |
| 21h–24h | 16 | 2 |
| **cả ngày (23,8 h đo được)** | **131** | **70** |

Giảm 47 %. Bình minh và hoàng hôn dựng lại dày hơn bản cũ một chút (18 và 21 lần mỗi 3 giờ so với 16–17), trưa và đêm thưa hẳn.
Bản thử đầu với ngưỡng 6 % cho 138 lần (nhiều hơn bản cũ), nên đã nới lên 12 %; mô phỏng từ 2 401 mẫu màu trời cho 139 và 67, khớp số đo 138 và 70.
Ở 30x một ngày chỉ dài 32 s nên cả hai bản đều bị chặn bởi giới hạn 1,2 s (≤ 27 lần); không đo riêng.

## Kiểm tra

- `node tools/orchestra/check-page.mjs`: 0 failed.
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối: `pass: true | console errors: 0`.
- `window.__log` rỗng sau mọi loạt chụp.
- Checksum dựng (cỏ, hoa, 3 tán, thẻ lá, đồng cỏ) và các kiểm tra đường đi: trùng hoàn toàn bản trước B8 (hai mục `campPathCheck` và `meadowPathCheck` đã có sẵn từ trước, không đổi).
- Giá trị dựng sau khí quyển (koi, hạc, đom đóm, lá, mây): trùng bản trước, tức chuỗi `rand()` không lệch.
- Ảnh: 49 cặp `compare-*.jpg` và 4 ảnh cắt phóng to `compare-*-crop.jpg` (góc mặc định 6h/12h/18h/22h, mưa, tuyết, bão, sương ở Cao và Thấp; góc rộng; cận mây 12h/18h/22h và nhìn từ dưới; cận ống khói 7h/12h/20h;
  thác; đom đóm; lá rơi; cận mưa, cận tuyết; cận vải Cao và Vừa; DOF cận ở Vừa và Cao; mây tưới vườn; lò sưởi).

## Chưa kiểm được bằng ảnh

- Tia lửa/vụn gỗ/giọt nước (`spark()`): chỉ kiểm qua đường code và smoke không lỗi, chưa có ảnh trước/sau.
- Ánh lửa lò: có ảnh `compare-hearth-high.jpg` nhưng hai ảnh khác nhịp bập bùng và khác trạng thái nến nên không tách được phần của thẻ lửa; đã đọc bộ đệm thấy thẻ ở đúng chỗ và đúng màu.
- Sương buồn trên ao (khi tâm trạng thấp) và khói chú hỏng, khói mèo: dùng chung đường với khói/sương đã chụp, không chụp riêng.
