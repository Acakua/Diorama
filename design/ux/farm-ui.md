# Giao diện nông trại — Đảo Cối Nước (U1, 2026-12-05, đợt 3)

Bản thiết kế cho yêu cầu của chủ dự án: "thiết kế lại UI mới cho phù hợp với game nông trại, các icon cũng cần phải
thiết kế lại hết". Nó kế thừa `design/ux/redesign-v2.md` (phân cấp, vị trí, luật màu vàng) và trả lời bản chấm mốc
`production/art/baseline-astra.md` (U1-01 … U1-07).

- Trang thử: `prototypes/u1-farm-ui/index.html` (màn chính), `prototypes/u1-farm-ui/icons.html` (bộ icon).
- CSS đề xuất cho trang: `prototypes/u1-farm-ui/farm-ui.css`. Icon: `assets/ui/icons/`.
- Trạng thái: **chờ duyệt**. Chưa có gì được nhập vào `dao-coi-nuoc.html`.
- Đợt 2 sửa theo từng điểm U1-01 … U1-06 của bản chấm mốc và các điểm còn mở trong
  `production/qa/evidence/U1/review-astra-1.md`. Những luật mới của đợt 2 có ghi **(đợt 2)**.
- Đợt 3 sửa hai điểm của `production/qa/evidence/U1/review-astra-2.md`: nút «Nhận đơn» khi Sổ đã đủ 3 đơn (P1) và chữ
  «Giỏ đã đầy» / «Kho đã đầy» (P3). Luật mới có ghi **(đợt 3)**.
- Ba phép kiểm chạy được trên trang thử, kết quả lưu cạnh ảnh: `layout-audit.json` (bố cục), `contrast-audit.json`
  (tương phản), `icon-audit.json` (icon). Cách chạy: `production/qa/evidence/U1/tools/README.md`.

## 1. Ý chính: ba chất liệu, mỗi chất một việc

Bản cũ dùng một mặt kính tối cho mọi thứ, nên sổ, thẻ khách và bảng hiệu năng trông như cùng một loại bảng. Bản này
chia theo câu hỏi "vật này thuộc về đâu":

| Chất | Thuộc về | Dùng cho | Không dùng cho |
|---|---|---|---|
| **Kính** rừng thông `#14201f` 85% | ống kính: thứ máy quay phủ lên cảnh | dải trạng thái, nút góc nhìn, đồng hồ, dải tốc độ, băng đêm, cài đặt, điều khiển, mùa và thời tiết, hiệu năng | thứ người chơi đọc lâu |
| **Giấy** `#e4d8bf`, mực `#392d24` | Nao: thứ Nao đọc, đếm và quyết | Sổ của Nao, phiếu của Nao, bản tin sáng, thẻ khách, thẻ chỗ làm, phiếu báo, nhật ký của Tomori | phủ lên cảnh khi không ai mở |
| **Gỗ** `#5b3f2c` | hòn đảo: thứ cắm ngay trên đảo | biển chờ thu, biển khách, huy hiệu sát mép | bảng, thẻ, nút trong sổ |

Vì sao hợp game nông trại: sổ tay giấy có gáy vải và thẻ tab, biển gỗ có mũi chỉ vào vật, icon có màu của củi, bí,
trứng. Vì sao vẫn là Đảo Cối Nước: kính, hổ phách, hai font và bo 3 px của art bible §7 được giữ nguyên; giấy lấy đúng
màu vữa kem `#e4d8bf`, gỗ lấy từ gỗ sẫm của nhà.

**Chỗ khác art bible §7 và cần art director ghi lại khi duyệt:** §7 chỉ có kính. Bản này thêm giấy và gỗ, và cho icon có
màu. Luật "hổ phách chỉ có nghĩa bật hoặc bấm ở đây" không đổi.

## 2. Màu

| Vai trò | Hex | Biến CSS |
|---|---|---|
| Kính, kính đặc | `#14201fd9`, `#14201f` | `--glass`, `--glass-solid` |
| Chữ trên kính: chính, phụ, viền | `#f4efe2`, `#f4efe2bd`, `#f4efe240` | `--ink`, `--ink-dim`, `--ink-faint` |
| Giấy, giấy sáng (ô, nút mực), giấy sẫm (tab chưa chọn), mép giấy | `#e4d8bf`, `#efe6d0`, `#d5c7a8`, `#b3a17c` | `--paper`, `--paper-hi`, `--paper-lo`, `--paper-edge` |
| Mực: chính, phụ, kẻ dòng | `#392d24`, `#655443`, `#392d2430` | `--pen`, `--pen-dim`, `--pen-faint` |
| Gáy vải của sổ | `#7a5a44`, `#5d4433` | `--cloth`, `--cloth-lo` |
| Gỗ: mặt, mép sáng, viền, chữ, chữ phụ | `#5b3f2c`, `#80593d`, `#3c281b`, `#f6ecd8`, `#f6ecd8c7` | `--wood`, `--wood-hi`, `--wood-lo`, `--wood-ink`, `--wood-dim` |
| Hổ phách: nút nên bấm, chấm báo, mép tab chọn, gạch dưới mục đang bật | `#e9b872`, viền `#a8762c`, chữ `#1d1710` | `--amber`, `--amber-edge`, `--on-amber` |
| Tím: **chỉ** tinh thể | trên kính `#b79bff`, trên giấy `#5d43ab` | `--violet`, `--violet-pen` |
| Thiếu, đủ (trên giấy, luôn đi kèm chữ) | `#9a3d28`, `#3c6328` | `--short-pen`, `--have-pen` |
| Vòm yếu (băng đêm) | `#e07a5f` | `--low` |

**Giấy ban đêm.** Một trang giấy sáng mở trên cảnh đêm sẽ chói. Khi `body[data-time="night"]`, giấy sẫm và ấm hơn như
dưới đèn: `#d3c5a6`, giấy sáng `#dfd3b6`, giấy sẫm `#c2b392`; mực phụ, màu thiếu, màu đủ và tím đậm lên tương ứng
(`#5a4a3b`, `#862f1d`, `#345821`, `#543b9f`). Biển gỗ tối đi 14%. Ảnh: `after/night-ledger-1600.jpg`.

**Tương phản** (tính theo công thức WCAG từ mã hex; kính tính ở nền bất lợi nhất là trời trưa `#b9d2cf` và mây trắng):

| Cặp | Màu | Tỉ lệ |
|---|---|---|
| mực trên giấy | `#392d24` trên `#e4d8bf` | 9,4:1 |
| mực phụ trên giấy | `#655443` trên `#e4d8bf` | 5,1:1 |
| nhãn tab chưa chọn | `#392d24` trên `#d5c7a8` | 8,0:1 |
| lý do thiếu trên giấy | `#9a3d28` trên `#e4d8bf` | 4,8:1 |
| giá tinh thể trên giấy | `#5d43ab` trên `#e4d8bf` | 5,2:1 |
| đã đủ trên giấy | `#3c6328` trên `#e4d8bf` | 4,9:1 |
| chữ nút hổ phách | `#1d1710` trên `#e9b872` | 9,8:1 |
| mực phụ trên giấy đêm | `#5a4a3b` trên `#d3c5a6` | 5,0:1 |
| lý do thiếu, tím, đủ trên giấy đêm | `#862f1d`, `#543b9f`, `#345821` trên `#d3c5a6` | 5,0 · 4,9 · 4,8:1 |
| chữ kem trên kính, trời sáng nhất | `#f4efe2` trên `#2d3b39` | 10,2:1 |
| chữ kem mờ trên kính, mây trắng | `#c3c2b8` trên `#374141` | 5,9:1 |
| chữ và chữ phụ trên biển gỗ | `#f6ecd8`, `#d4c6b2` trên `#5b3f2c` | 8,2 · 5,7:1 |

Mọi cặp chữ đều từ 4,8:1 trở lên. Đây là số tính từ mã màu, không đo từ ảnh JPG.

**Đo trên trang thử (đợt 2).** `contrast-audit.js` đọc màu chữ và chồng nền thật của từng dòng chữ đang hiện; chỗ nền
không đặc (kính, chữ nằm thẳng trên cảnh) thì lấy điểm ảnh sáng nhất hoặc tối nhất của ảnh đảo ngay dưới dòng chữ.
36 màn × 2 cỡ (1600 và 412): dòng thấp nhất 4,84:1 («Còn thiếu 32 xu» trên giấy), không dòng nào dưới 4,5:1, kể cả
chữ trên nút đang khóa (thấp nhất 4,97:1). Phép đo này bắt được hai lỗi của đợt 1 và đã sửa: món kho bằng 0 và ô chạn
trống từng được làm mờ cả khối, kéo chữ xuống 3,1:1 và 2,7:1. Luật mới: **làm mờ hình, không làm mờ chữ**.

## 3. Chữ

Giữ hai font của art bible. Thêm một độ đậm cho mỗi font vì chữ sẫm trên nền sáng trông mảnh hơn chữ sáng trên nền tối.

| Loại | Font, cỡ, đậm | Biến |
|---|---|---|
| Đồng hồ | Literata 44 px (34 px ở màn hẹp), số đều cột | |
| Lời kể của Tomori | Literata nghiêng 18 px/1,4 (16 px ở màn hẹp) | |
| Tên sổ, tên thẻ | Literata nghiêng 500, 20 px | `--fs-title` |
| Đầu mục trong sổ | Literata nghiêng 500, 17 px/1,35, chữ thường, có icon 20 px **(đợt 2)** | |
| Tên hàng trong danh sách | Literata 500, 16 px/1,35 **(đợt 2)** | |
| Nhãn tab của sổ | Be Vietnam Pro 14 px (13 px ở màn hẹp); tab thường 400, tab chọn 600 **(đợt 2)** | |
| Con số (kho, giá, có/cần) | Literata 500, 17 px, số đều cột; xu và tinh thể ở HUD 19 px | `--fs-num` |
| Chữ để đọc trên giấy | Literata 15 px/1,55 | `--fs-read` |
| Nút, nhãn | Be Vietnam Pro 500, 14 px; nút hổ phách 600 | `--fs-label` |
| Chú thích, giờ, lý do | Be Vietnam Pro 13 px/1,4–1,5 | `--fs-meta` |

- Không chữ nào dưới 13 px. Dòng cao từ 1,3 (nhãn một dòng) đến 1,55 (đoạn đọc) để dấu tiếng Việt không chạm nhau.
- Bỏ đầu mục chữ hoa giãn chữ màu hổ phách của bản cũ: trên giấy hổ phách không đủ tương phản, và hổ phách chỉ để nói
  "bấm ở đây".
- Link font: `Be+Vietnam+Pro:wght@400;500;600` và `Literata:ital,opsz,wght@0,7..72,400..600;1,7..72,400..600`
  (hiện trang nạp 400;500 và Literata 400). Thêm một file Be Vietnam Pro 600; Literata là font biến thiên.

## 4. Khoảng cách và hình

- Lưới 4 px: 4, 8, 12, 16. Mép màn hình 16 px (12 px ở màn hẹp). Đệm thẻ 14–16 px; hàng trong sổ đệm dọc 10 px.
- Bo góc 3 px ở mọi nơi (`--r`). Không viền gỗ dày, không bo tròn kiểu ứng dụng di động. Chấm báo và chấm cấp là hình
  tròn 8 px.
- Bóng: giấy và gỗ có bóng đổ ngắn (`0 10px 28px #0a121180`) để tách khỏi cảnh; kính không có bóng.
- Đích chạm: 36 px ở máy bàn (link phụ như «Bỏ đơn» 28 px), **44 px cho mọi nút ở màn hẹp (đợt 2)**: nút trong sổ,
  trong phiếu, hàng của «Thêm», nấc trong bảng, nút đóng, biển gỗ. Hình bên trong giữ nguyên cỡ.
- Sổ rộng `clamp(400px, 28vw, 440px)` ở máy bàn **(đợt 2)**.

## 5. Icon

88 hình trong `assets/ui/icons/`, sinh từ một file nguồn `build_icons.py`.

| Luật | Giá trị |
|---|---|
| Lưới | 24 × 24, vùng vẽ 20 × 20 (từ 2 đến 22) |
| Nét | 1,8, đầu và góc tròn, màu `currentColor` |
| Thứ tự | hình phải đọc được chỉ bằng nét; màu chỉ tô phẳng dưới nét, không mang nghĩa một mình |
| Nét không cắt nhau | vật phía trước có đường bao riêng, khép kín |
| Bản 16 px | tối đa một nét trong; nét trong thứ hai mang lớp `d2` và ẩn ở 16 px. `icon-audit.js` đếm: 88/88 đạt, 88/88 nằm trong vùng vẽ **(đợt 2)** |
| Nét trên mảng màu | lớp `in`: trên giấy là mực, trên kính và gỗ lấy màu nền (`--ic-in`) để không lẫn vào mảng sáng |
| Màu hay một màu | **vật** (kho, khách, chỗ làm, giấy tờ) có màu; **lệnh** (góc nhìn, cài đặt, đóng, tốc độ) một màu (`.mono`) |
| Cỡ dùng | 16 (chú thích), 18 (trong dòng số), 20 (mặc định), 22–24 (biển, nút Sổ), 28–32 (ô hình trong sổ) |

Hình lấy từ chính vật trong game theo đề nghị U1-03: củi là hai khúc lệch có đầu cắt; trứng dáng quả lê cụt không nét
trong; hạt nhọn nứt có mầm; thuốc có cổ chai và nút; món nấu là bát hai quai; cá thân liền đuôi chẻ; xu có lỗ dập vuông;
tinh thể có một mặt cắt; thuyền buồm tam giác; hạc giấy cổ gấp; rương nắp cong; Sổ có gáy và dấu chân; nhật ký là sách
mở có thẻ đánh dấu; khách đội nón lá.

**Đổi hình ở đợt 2.** Lõi sương là một vòng xoáy hở từ mép vào (trước là vòng kín có chấm, lẫn với xu); phần xoáy bên
trong là nét trong, nên trên kính và gỗ nó lấy màu nền và vẫn thấy trên mảng xanh nhạt. Hiệu năng là
mặt đồng hồ hở đáy có kim chéo (trước là nửa vòm, lẫn với vòm cổ ngữ). Thùng kho có thanh dọc, lông vũ có cán dài,
tinh thể rộng hơn. Gà, chuông và búa được kéo vào trong vùng vẽ. Đơn, bản tin, nhật ký, hôm nay, sổ, trợ giúp, thông
tin, cảnh báo bỏ bớt nét trong ở 16 px. Ba hình còn hơn một dấu trong và được ghi rõ trong `icon-audit.json`: ma
sương và Nao giữ hai chấm mắt; sổ giữ gáy và một dấu chân (brief yêu cầu cả hai).

Nhóm: kho 16 · đảo 15 · khách và đồ lạ 10 · nhân vật 4 · sổ sách 7 · trời 10 · lệnh 26. Tên và nghĩa: `icons.json` và
trang `icons.html`.

**Cách dùng trong trang.** `icons.js` cho `farmIcon('coin')` → một `<svg class="ic">` nội tuyến; thêm lớp `mono`, `s16`,
`s18`, `s22`, `s24`, `s28`, `s32`. Không dùng `<use>` với sprite cho trang game: trong lúc làm đã đo thấy Chrome không
truyền biến CSS vào nội dung `<use>` tạo sau lần vẽ đầu, nên chế độ một màu và màu nét trong không ổn định. Với svg nội
tuyến, cả ba việc đó là CSS thường. `sprite.svg` vẫn có cho trang tĩnh chỉ cần bản màu.

## 6. Thành phần

### Trên kính
- **Dải trạng thái** (trên trái): dòng ngày có icon mùa, thời tiết, tâm trạng; hàng kho: xu, tinh thể (19 px), cấp đảo,
  vạch ngăn, năm món kho; món đang bằng 0 thì **hình** mờ 50%, con số chuyển sang màu chữ phụ (vẫn 6:1) **(đợt 2)**. Dòng thứ ba "sắp tới" có icon: chỗ chờ thu, đơn
  gửi được, giờ đêm. Số tăng thì hiện "+16" cạnh số trong 0,8 giây.
- **Nút**: "Sổ của Nao" là nút lớn nhất, có icon sổ, tên và chấm báo. "Nhật ký" cạnh nó. Hàng dưới là nút vuông 36 px
  một màu: về toàn đảo, góc phim, đi theo Tomori (mũ của cô thay cho cặp dấu chân khó đoán), điều khiển, cài đặt. Nút
  đang bật: nền `#f4efe21f` và gạch dưới 2 px hổ phách.
- **Đồng hồ và lời kể** (dưới trái): dải này là của Tomori. Không thẻ nào được đặt đè lên nó; thẻ khách tự né lên trên.
- **Dải tốc độ**: một dải bốn nấc (dừng, 1×, 6×, 30×). Nấc chọn có gạch dưới 2 px, không tô vàng.
- **Băng đêm** (giữa trên): "Đêm 12 · Sóng 3/6", thanh vòm, "Tan 14 · +14 tinh thể", nút "Ngủ tới sáng".
- **Cài đặt**: danh sách có icon; mục bật/tắt có ô đánh dấu, mục mở bảng có mũi tên. **Điều khiển**, **Mùa và thời
  tiết**, **Hiệu năng** là bảng kính dưới hàng nút, không chiếm chỗ nút Sổ. Bảng hiệu năng dùng cùng chữ số Literata
  đều cột như HUD.

### Trên giấy
- **Phiếu của Nao** (khi quay lại đảo): thay cho bản tin sáng + "Trong lúc bạn vắng" + sổ tự mở của bản cũ. Mỗi dòng
  một việc đang chờ (icon, tên, thời hạn), **một** nút hổ phách, **một** lối "Xem bản tin sáng". Khi phiếu mở, dòng "sắp
  tới" trong dải trạng thái ẩn đi để không nói hai lần.
  - **Nút chỉ hứa điều sẽ xảy ra (đợt 2).** Kho củi 13/18, đống củi chờ 13: dòng ghi «13 khúc củi chờ thu · Kho củi còn
    5 chỗ», nút ghi **«Thu 5 khúc củi»**. Bấm xong, chính phiếu trả lời một lần: «Đã cất 5 · Còn 8 ở đống củi», dòng nhỏ
    «Kho củi đã đầy 18/18»; HUD hiện 18/18 và «+5»; biển trên đảo đổi thành «8 · kho đầy» và không mời bấm nữa.
    Nhãn nút luôn là `min(số chờ, chỗ trống của kho)`.
  - Kho đã đầy: nút «Thu củi» khóa và lý do «Kho củi đã đầy 18/18» đứng ngay cạnh nút; phiếu không có nút hổ phách.
    Ảnh: `compare-17-collect-pair.jpg`.
- **Bản tin sáng**: mở từ phiếu, thế chỗ phiếu. Gộp đêm qua và lúc vắng: mỗi dòng một icon và một câu. Một nút "Đã đọc".
- **Phiếu báo** (giữa trên): một dòng, mỗi lúc một phiếu. Mép trái theo loại (vàng: xu; tím: tinh thể) và luôn có icon.
  Đơn mới và lên cấp không dùng phiếu báo: chúng bật chấm ở nút Sổ và ghi vào nhật ký.
- **Sổ của Nao**: trang giấy, gáy vải nâu bên trái có đường chỉ, **một** dấu chân cạnh tên sổ. Năm thẻ tab giấy có icon
  và nhãn; tab chọn nối liền trang và có mép trên hổ phách 3 px.
  - **Một kiểu hàng** cho mọi thứ làm được trong sổ: ô hình 40 px · tên (và nơi) · thưởng hoặc giá ở bên phải; dòng dưới
    là số có/cần bên trái, nút bên phải. Nút đóng thì lý do viết **một lần** ngay cạnh nút, có icon khóa.
  - **Đơn hàng có đúng ba phần (đợt 2):** (1) hình từng món kèm số có/cần, ví dụ hình củi «5/4», hình thuốc «3/4»
    viền đỏ khi thiếu; (2) thưởng «→ +36 xu»; (3) nút. Tên người đặt là dòng đầu, «Bỏ đơn» là link phụ. Thiếu thì một
    câu ngay cạnh nút: «Thiếu 1 thuốc · vạc có thêm sau 35 phút». Không nhắc lại số thiếu ở chỗ khác.
  - **Nút theo trạng thái của Sổ (đợt 3).** Đầu mục «Đơn đang nhận» có số «3/3». Khi Sổ đã đủ 3 đơn, các lời đặt
    mới dưới «Hạc giấy mang tới» vẫn hiện đủ món cần và tiền thưởng để xem trước, nhưng **mọi** nút «Nhận đơn» dùng
    kiểu nút khóa (giống «Gửi hàng» đang thiếu hàng); lý do viết **một lần** ở đầu danh sách, có icon khóa: «Sổ đang
    nhận đủ 3 đơn. Gửi hoặc bỏ một đơn thì nhận thêm được». Gửi hoặc bỏ một đơn: số thành «2/3», dòng ấy đổi thành
    «Sổ còn chỗ cho 1 đơn nữa» (không khóa) và cả hai nút trở lại kiểu mực. Đơn vừa gửi để lại biên nhận ngay tại
    chỗ của nó («+15 xu · đã gửi 3 quả trứng cho Bà Sáu»), nên nút hổ phách kế tiếp không trượt vào dưới con trỏ.
    Không thêm câu giải thích thứ hai, không thêm phiếu báo. Ảnh: `compare-18-orders-full-pair.jpg`.
    Máy kiểm: luật `locked` của `layout-audit.js`.
  - **Thứ tự: việc làm được đứng trước (đợt 2).** Trong mọi danh sách, hàng bấm được xếp trên hàng đang khóa. Hàng
    khóa gọn lại: tên, giá, một dòng lý do, nút nhạt; ở màn hẹp bỏ luôn dòng mô tả.
  - Hôm nay: mục tiêu đảo, chờ thu (thanh đầy giỏ, "Xem chỗ"; dòng dưới thanh ghi «Giỏ đã đầy, dừng tới khi Nao
    thu» hoặc «Giỏ đầy sau 3 giờ 35 phút» **(đợt 3)**), Tomori ưu tiên, vườn gieo.
  - Buôn bán: đơn đang nhận đứng trước lời đặt mới; thuyền chợ; khách ghé đảo; **kệ đồ lạ** chỉ vẽ hai món đã có và số
    2/20, phần còn lại là một câu. Hai ô đứng trên một tấm ván gỗ; món vừa nhận có thẻ «mới» **(đợt 2)**.
  - Chấm cấp của vòm, tháp và thanh cấp đảo vẽ bằng **mực**, không bằng hổ phách **(đợt 2)**: hổ phách chỉ còn nghĩa
    «bấm ở đây» hoặc «có việc mới».
  - Bếp: chạn là bốn ô có hình món và số; đang nấu có thanh thời gian; công thức dùng kiểu hàng chung.
  - Xây đảo: cấp đảo, "Làm được ngay", "Chưa đủ đồ". Phòng thủ: tinh thể, lõi sương, số đêm; vòm và tháp có chấm cấp.
- **Thẻ khách**: đầu thẻ có icon khách, tên, thời gian còn lại. Mỗi món một hàng; **hàng đổi được đứng đầu (đợt 2)**.
  Nút bán ghi luôn kết quả («8 củi → 16 xu», cạnh đó «1 củi → 2 xu» là nút mực). Hàng mua chưa đủ tiền ghi «Còn
  thiếu 32 xu» cạnh nút nhạt. Khi không đổi được gì, đầu thẻ có một dòng nói vì sao và bao giờ («Chưa đổi được gì lúc
  này. Giỏ củi đầy sau 1 giờ 39 phút»), các hàng bên dưới đều gọn.
- **Biên nhận tại chỗ (đợt 2).** Kết quả hiện đúng một lần, ở nơi vừa bấm, trên giấy nền đặc, có **hình món**:
  «+16 xu · đã bán 8 khúc củi» trong hàng vừa bán; «Đã nhận Lông vũ xanh · kệ đồ lạ 2/20» trong hàng vừa đổi; «Đã cất 5
  · Còn 8 ở đống củi» trên phiếu của Nao; «+10 tinh thể trong rương» trên biển chiếc rương vừa mở. Không thêm phiếu
  báo ở đầu màn hình, không chữ bay trên cảnh. Con số ở HUD nhảy kèm «+16» cạnh nó.
- **Trong lúc giao dịch (đợt 2):** chỉ có phản hồi của giao dịch đang mở. «Lên cấp 3», «có đơn mới», «lái buôn neo»
  bật chấm ở nút Sổ và thành ba dòng trong nhật ký, không thành ba thông báo.
- **Thẻ chỗ làm**: tên chỗ, một câu tình trạng, nút thu, nút ưu tiên.
- **Hai thứ có thể đầy, mỗi thứ một cách gọi (đợt 3).** «Giỏ» là chỗ hàng dồn lại ở từng chỗ làm; «kho» là nơi cất
  hàng sau khi thu. Trong thẻ, phiếu và Sổ không bao giờ chỉ viết «đầy» trống không:
  - Giỏ đầy, kho còn chỗ: dòng tình trạng **«Giỏ đã đầy · 19 khúc củi chờ thu»** đứng ngay trên nút hổ phách «Thu 19
    khúc củi». Nghĩa: chỗ làm đang dừng, thu thì chạy tiếp.
  - Kho đầy: câu «8 khúc củi chưa cất được. Bán hoặc dùng bớt củi thì thu tiếp được», dòng lý do có khóa **«Kho củi
    đã đầy 18/18»** ngay trên nút «Thu củi» đang khóa; thẻ **không có nút hổ phách**, «Dặn Tomori ưu tiên chỗ này» là
    nút mực. Phiếu của Nao dùng đúng câu lý do ấy.
  - Cả hai cùng đầy thì kho quyết định (không cất được). Giỏ đầy mà kho chỉ còn vài chỗ: «Giỏ đã đầy», nút ghi số
    cất được, như phiếu của Nao.
  - Biển trên đảo giữ nhãn ngắn: «đầy» (giỏ, nền hổ phách, bấm để thu) và «kho đầy» (chữ nhỏ, không mời bấm);
    `aria-label` đọc đủ «giỏ đã đầy» / «kho đầy, chưa cất được». Ảnh: `compare-19-basket-or-store-full.jpg`.
- **Nhật ký của Tomori**: giấy; ngày là đầu mục, mỗi dòng có giờ đều cột.

### Trên gỗ
- **Biển chờ thu**: icon món 22 px, số 18 px, nhãn "đầy" hoặc "chín" khi giỏ đầy (nghĩa «giỏ đã đầy», xem thẻ chỗ làm). Mũi nhọn chỉ xuống chỗ làm. Biển
  chưa thu được ghi lý do bằng hai chữ nhỏ («kho đầy») **(đợt 2)**.
- **Biển khách**: icon khách 24 px, tên 14 px đậm, thời gian 13 px. Không đếm ngược màu đỏ.
- **Ba giai đoạn của biển khách (đợt 2):** (1) khách còn ngoài khung: **huy hiệu** vuông 44 px chỉ có hình khách,
  cách mép 12 px, mũi chỉ ra phía khách; (2) khách vào hẳn: biển trải tên và thời gian, mũi chỉ xuống đỉnh buồm hoặc
  đầu hạc; (3) sắp đi: vẫn biển ấy, chỉ đổi chữ «còn 1 phút», không đổi màu, không nhấp nháy.
- **Đổi hướng**: hai biển gần nhau thì một biển đứng bên cạnh vật (mũi chỉ ngang). Vật sát mép màn hình thì biển đứng
  về phía trong; biển và biên nhận luôn cách mép ít nhất 12 px, không bao giờ bị cắt. Biển sẽ nằm dưới phiếu của Nao
  thì đứng sang bên **(đợt 2)**.
- Đã kiểm trên nền trời sáng (đỉnh buồm) và nền lá dày (hạc trên cỏ), mỗi nền ở chất lượng Thấp và Cao:
  `compare-12-guest-signs.jpg`. Gỗ đặc nên chữ trên biển giữ 8,2:1 và 5,7:1 trên mọi nền (ban đêm biển tối đi 14%:
  6,9:1 và 4,9:1).

### Luật nút
1. Mỗi khung nhìn (một tab sổ, một thẻ, một phiếu) có **nhiều nhất một** nút hổ phách: việc Nao nên làm trước. Không
   làm được gì thì không có nút hổ phách nào. `layout-audit.js` đếm điều này trên mọi màn **(đợt 2)**.
2. Việc khác đang làm được: nút mực (nền giấy sáng, viền mực).
3. Việc chưa làm được: nút nhạt, và lý do ngay cạnh nút.
4. Việc phụ (bỏ đơn, xem chỗ, xem bản tin): chữ gạch chân.

## 7. Màn hẹp (dưới 700 px, kiểm ở 412 × 860)

- Thứ tự trên cùng: dải trạng thái (xu, tinh thể, cấp, củi; các món khác xem trong sổ), rồi "Sổ của Nao" và "Thêm",
  rồi phiếu của Nao hoặc băng đêm.
- **«Thêm» có năm hàng (đợt 2):** Nhật ký của Tomori · Góc nhìn (ba nấc: Toàn đảo, Góc phim, Theo Tomori) · Chế độ
  ngắm · Điều khiển · Cài đặt. Mùa và thời tiết, hiệu năng, âm thanh, mái nhà, VRoid, chơi lại nằm trong «Cài đặt»,
  một bước vào, có nút quay lại. Khi «Thêm» hoặc một bảng mở, đồng hồ và lời kể nhường chỗ.
- Sổ và nhật ký trượt lên từ đáy, cao 70%. Đầu sổ có hàng kho.
- Thẻ khách **và thẻ chỗ làm** là phiếu từ đáy, mở ra cao **tối đa 45%** (thấp hơn nếu ít hàng), cuộn bên trong, nút
  đóng 44 px luôn thấy; kéo tay nắm thì lên 70%. Khi phiếu mở: lời kể và dải tốc độ gập lại, đồng hồ thành một nhãn nhỏ
  ngay trên phiếu (bám theo chiều cao thật của phiếu); biển của chính vị khách đó ẩn vì đầu phiếu đã ghi tên. Tomori và
  tâm đảo vẫn thấy ở nửa trên.
- Biển khách sát mép trái đứng sang phải vật, đủ hình và chữ, cách mép 12 px. Biên nhận trượt vào trong khung.
- Đảo đã lớn có bốn chỗ chờ thu: cả bốn biển đều hiện ở 412 px; hai biển đứng cạnh vật vì bếp, chuồng gà và bến cá
  cách nhau chưa tới 50 px **(đợt 2)**.
- Mọi nút cao và rộng ít nhất 44 px.

## 8. Chuyển động

- Thẻ, phiếu, danh sách hiện ra trong 160 ms (mờ dần và trượt 4 px); sổ lật vào trong 200 ms. Đường cong
  `cubic-bezier(.2,.8,.2,1)`. Nhấn nút lún 1 px trong 90 ms. Không nảy.
- Chỉ đổi `transform` và `opacity`. Nghỉ hẳn khi `prefers-reduced-motion`.

## 9. Nhẹ cho máy yếu

- Giấy và gỗ là nền đặc, **không** `backdrop-filter`. Bản cũ làm mờ nền 10 px dưới cả tấm sổ rộng 410 px; bản này chỉ
  còn làm mờ dưới các mảnh kính nhỏ. Chưa đo trên Iris Xe; phải đo sau khi nhập vào trang.
- Không ảnh bitmap: vân giấy, gáy sổ, biển gỗ đều là CSS. Icon là svg nội tuyến, `icons.js` 42 KB (8,6 KB khi nén gzip); `farm-ui.css` 36 KB (9,2 KB khi nén gzip).
- Biển trên đảo vẫn là một nút HTML bám điểm 3D như `Pins` hiện nay; số biển không đổi.

## 10. Nhập vào trang (sau khi được duyệt)

1. Thêm biến màu, khối icon và ba chất liệu từ `farm-ui.css` vào `<style>`; đổi link font.
2. Chép `window.FARM_ICON` và `farmIcon()` của `icons.js` vào module; thay 14 svg viết tay trong HTML và 5 svg của bảng `icons`
   ở tab Xây đảo.
3. `#ledger`, `#spot`, `#journal`, thẻ khách, bản tin sáng: đổi sang lớp `paper`; `.pin` sang `.sign`.
4. Việc cần đổi mã, ngoài CSS: phiếu của Nao (gộp bản tin và tóm tắt lúc vắng), biên nhận tại chỗ, biển đổi hướng và
   huy hiệu sát mép, thẻ khách né dải lời kể, nút "Thêm" ở màn hẹp, `data-time` trên `body`.
   **(đợt 3)** Nút «Nhận đơn» lấy `disabled` từ chính điều kiện mà hàm nhận đơn của game dùng để từ chối (số đơn đang
   nhận so với sức chứa của Sổ), không từ một cờ riêng của giao diện; vẽ lại danh sách ngay sau khi gửi hoặc bỏ đơn.
   Chữ «Giỏ đã đầy» đọc từ trạng thái dừng của chỗ làm, «Kho … đã đầy» đọc từ chỗ trống của kho.
5. Sửa `design/art-bible.md` §7 và `design/ui-taste.md` §1 cho khớp ba chất liệu (việc của art director).

## 11. Nên và không nên

| Nên | Không nên | Vì sao |
|---|---|---|
| Mở sổ, thẻ, phiếu bằng giấy | Dùng giấy cho thứ luôn nằm trên cảnh | Giấy sáng che đảo; kính thì lùi lại |
| Một nút hổ phách mỗi khung nhìn | Tô vàng mọi nút làm được | Vàng khắp nơi thì không còn chỉ đường |
| Viết lý do khóa cạnh nút, một lần | Lặp lại số thiếu ở ba chỗ | Người chơi đọc một câu là đủ |
| Cả danh sách đóng thì mọi nút trong đó đều khóa | Viết «đã đủ» ở đầu mục rồi để nút mực bên dưới | Nút mực là lời mời; lời mời phải làm được |
| «Giỏ đã đầy» và «Kho … đã đầy» | Chỉ viết «đầy» trong thẻ đang mở | Một bên mời thu, một bên chưa thu được |
| Báo kết quả ngay tại hàng vừa bấm | Thêm thông báo ở đầu màn hình cho cùng việc đó | Mắt đang ở chỗ bấm |
| Tím cho tinh thể | Tím để trang trí | Tím là phép của Tomori và là tiền của đêm |
| Icon có màu cho vật, một màu cho lệnh | Tô màu nút góc nhìn | Màu kéo mắt về thứ đáng đếm |
| Biển gỗ có mũi chỉ vào vật | Nhãn chữ nhật trôi cạnh vật | Mũi chỉ nói biển này của vật nào |
