# L4d / B11: dọn sáu P2 của B10

Chỉ sửa `dao-coi-nuoc.html`: 869 423 → 883 058 byte (gzip 300 320 → 305 782). Không sửa file asset nào, không dùng Blender (mục 4 làm bằng shader), không commit.
Số đo thô: `numbers.json`, `fold-before-*.json`, `fold-after-*.json`, `fold-steady.json`, `spike-before.json`, `spike-after.json`, `lod-fade-sweep.json`, `smoke.json`. Công cụ: `tools/` (xem `tools/README.md`).

Máy đo: máy phát triển (GTX 1660 SUPER), Chromium headless qua playtest (`PT_PORT=9381`, `PT_WEB=8767`), khung vẽ 1584×805. Trong lúc đo máy còn chạy Blender và một phiên playtest khác.
Trang "trước" là bản ở HEAD (60b1c22, đúng từng byte bản làm việc lúc bắt đầu vòng), mở trên cùng server, cùng bộ asset; bản sao tạm đã xoá. Save bị xoá trước mỗi phiên đo.
"dựng hết" = `tools/tiers.js` (xem trước trên save mới, như B10); "đủ bạn đảo" = thêm `pals10.js` + `pals.js`; **"save thật"** = `tools/buildsave.js`: mọi bậc nằm trong save, đảo cấp 10, mở lại trang.

## Đích ≤ 150 lượt vẽ ở Thấp: giữ được

`perfReport(['low']).calls`, khung có vẽ lại bóng, góc mặc định, 12h:

| trạng thái | Thấp trước → sau | Cao trước → sau |
|---|---|---|
| save mới | 76 → 75 | 124 → 124 |
| dựng hết (xem trước) | 121 → **118** | 176 → 173 |
| đủ bạn đảo (xem trước) | 126 → 123 | 183 → 180 |
| save thật, cấp 10, lúc Tomori ăn trưa | 137 → 133 | không đo |

Đủ bạn đảo, Thấp, các giờ: 6h 130 → 127, 19h 132 → 129, 22h 123 → 120; lúc mưa 129 → 128, 133 → 130, 125 → 122.
Ba lượt bớt đi là của mục 6 (hai ở cảnh, một ở bóng). Tam giác không đổi (369 367 → 369 150 ở Thấp, dựng hết).

**Điều B10 chưa nói:** con số 122 của B10 là ở trạng thái xem trước trên save mới. Một save thật ở cấp 10 vẽ nhiều hơn 12–16 lượt (đồ trang trí theo cấp đảo, bàn ăn, chuông gió, phơi đồ, bạn đảo),
và lên tới 146 lượt ở khung có bóng khi Tomori làm phép ngoài trời (bảng mục 2). Đích ≤ 150 vẫn đạt ở save thật, nhưng chỉ dư 4.

## Mục 1. `Fold` không chép lại cả lưới

Trước: mỗi khi một nguồn hay một hình mới xuất hiện, cả lưới gập của vật liệu đó được dựng lại từ đầu. Nay:
- **Chép nối thêm.** Mỗi hình của mỗi nguồn được chép đúng một lần vào cuối lưới; nguồn đổi chỗ hay đổi đỉnh thì ghi đè đúng đoạn của nó. Chỉ đoạn vừa ghi được gửi lên GPU (`addUpdateRange`).
- **Có ngân sách.** Mỗi khung chỉ chép tối đa 1,5 ms (`Fold.budget`, xem đồng hồ sau mỗi 2 048 đỉnh). Hình lớn chép qua vài khung; trong lúc đó nguồn tự vẽ như chưa gập.
- **Chỗ chứa đặt một lần.** Lần đầu, mảng của một lưới được đặt đủ cho mọi nguồn lưới đó biết (đang hiện hay chưa), nên mua bậc sau này không phải cấp mảng mới.
- **Gom lúc mở trang.** `Fold` đứng yên cho tới khi các file asset về hết (hoặc lỗi), tối đa 8 giây (`Fold.after`). Trước đây vật thế chỗ dựng bằng code bị chép vào lưới rồi bỏ đi khi file về:
  mở một đảo đã dựng thì khung đầu tiên chép 1,2 triệu đỉnh.
- Nguồn đứng một mình trong lưới không được chép nữa (không có gì để vẽ chung). Nguồn rời đi để lại chỗ trống; quá nửa lưới là chỗ trống thì lưới làm lại.

`Fold.step` đo bằng `tools/foldprobe.js` (móc từ khung đầu tiên), Thấp. "mua bậc" = `Grow.build` lần lượt từng vùng, cách nhau 4 giây:

| tình huống | khung chậm nhất của `Fold.step` | tổng thời gian chép | lần chép lâu nhất | số khung > 5 ms |
|---|---|---|---|---|
| mở trang, save mới | 55,6 → **6,0 ms** | 76,4 → 11,2 ms | 19,2 → 2,0 ms | 5 → 1 |
| mua bậc 1 của 13 vùng (từ save mới) | 36,4 → **3,2 ms** | 98,7 → 12,2 ms | 22,7 → 2,1 ms | 7 → 0 |
| mở trang, save đã dựng gần hết | 279 → **5,0 ms** | 314 → 36,1 ms | 98,9 → 4,6 ms | 3 → 0 |
| mua bậc cuối của 10 vùng | 4,4 → 5,0 ms | 5,4 → 4,5 ms | 4,1 → 2,2 ms | 0 → 0 |

Dòng cuối: trước B11 cũng đã nhẹ (bậc mới của đạo cụ Blender chỉ là một đoạn chỉ số khác); 5,0 ms là một khung không chép gì, tức nhiễu của máy.
Khung 6,0 và 5,0 ms lúc mở trang gồm lần quét cây cảnh đầu tiên (khoảng 3 ms) cộng phần chép.
Lần chép 4,6 ms vượt ngân sách 1,5 ms: đó là lần cấp mảng cho lưới của nhà (60 252 đỉnh) cộng 2 048 đỉnh đầu; mỗi lưới một lần.
Chi phí lúc yên (`tools/foldstep.js`, 900 lần gọi liên tiếp, xen kẽ hai trang): 30–36 → 29–31 µs mỗi lần gọi; không đổi.
Bộ nhớ: lưới dùng 228 nghìn đỉnh (B10: 243 nghìn) nhưng giữ chỗ cho 377 nghìn. Tôi không đo byte; theo cỡ attribute thì khoảng 12 MB mỗi phía CPU và GPU, B10 ước 10 MB.
Hình: cặp ảnh bật/tắt `Fold` trên trang đứng yên chỉ khác ở vật đang động (`compare-fold-on-off-low.jpg`).

## Mục 2. Khung 157 lượt vẽ: là lúc dựng lại ánh trời

`tools/spike.js` đếm lượt vẽ của từng khung và ghi ai vẽ. Save thật, Thấp, góc mặc định, 30×, 150 giây (khoảng 4 600 khung, 4–5 ngày đảo):

| loại khung | trước: số khung, nhỏ nhất–lớn nhất | sau |
|---|---|---|
| không vẽ bóng | 3 664, 112–129 | 3 417, 110–142 |
| có vẽ bóng | 856, 131–149 | 855, 129–146 |
| dựng lại ánh trời, không bóng | 85, 138–154 | 333, 117–136 |
| dựng lại ánh trời **và** vẽ bóng | 27, **158–173** | không còn |
| **khung > 150** | **57** | **0** |
| khung nhiều nhất | 173 | 146 |

Nguyên nhân: `refreshEnv` dựng lại bản đồ môi trường (PMREM) từ bầu trời mỗi khi màu trời đổi quá ngưỡng. Một lần dựng là 26 lượt vẽ trong một khung (6 mặt trời + 20 lượt làm mờ);
trùng khung vẽ bóng thì thành 158–173. Con số 157 của B10 là đúng trường hợp này ở trạng thái xem trước. Ở 1× nó cũng xảy ra: theo chú thích sẵn có trong mã là khoảng 67 lần mỗi ngày đảo trời quang (tôi không đếm lại ở 1×).

Sửa (`EnvJob`): một lần dựng trải ra ba khung, 6 + 10 + 10 lượt, và ba khung đó không vẽ lại bóng (bóng lùi lại tối đa ba khung; ở mức Tối đa, nơi bóng vẽ mỗi khung, thì không lùi).
Ánh sáng giữ bản cũ cho tới khi bản mới xong. Lúc khởi động và khi đặt giờ (`setHour`) vẫn dựng một lần như cũ.
Kết quả giống nhau: ảnh 18:06 dựng một lần và dựng ba khung khác nhau ít hơn hai ảnh dựng một lần chụp liên tiếp (6 553 so với 9 588 điểm ảnh lệch quá 12/255; `compare-env-whole-sliced-high.jpg`).

Khung 142 không vẽ bóng ở cột "sau" là lúc vừa mở trang, khi `Fold` còn chờ file (mục 1): vài giây đầu mọi thứ vẽ rời.
Khung có bóng nhiều nhất còn 146: Tomori ở ngoài trời (đồ mặc và chổi 10–13 lượt), bốn đàn sinh vật, sương sớm.

## Mục 3. Đảo xa ban đêm

Shader thẻ đảo xa: thay một lần lấy mẫu alpha lệch (ra nét cứng ở chóp nhọn và mép cỏ) bằng bốn lần lấy mẫu dọc theo hướng tới mặt trăng, xa dần tới 9 % bề rộng thẻ.
"Độ hở về phía trăng" giảm dần từ mép vào trong, nên ánh sáng trải trên tán và mặt cỏ thay vì vẽ viền. Nó nhân với màu của chính bức ảnh (đã bớt 60 % sắc độ, vì ánh trăng lạnh)
và với kênh "nhận nắng" sẵn có của mặt nạ. Hướng trăng là hướng thật (`U.moonD`) chiếu lên mặt thẻ, nghiêng thêm lên trên. Tốn thêm 8 lần đọc texture cho mỗi điểm ảnh của thẻ, chỉ ban đêm.
Ảnh: `compare-far-isles-22h-zoom-high.jpg`, `compare-far-isles-22h-high.jpg`, `compare-far-isles-winter-dusk-zoom-high.jpg`, `compare-max-default-22h-*.jpg`.

## Mục 4. Tuyết trên nón tháp (làm lại sau khi người điều phối xem ảnh)

Lần đầu tôi cho tuyết trượt thành vệt dọc theo sườn nón. Người điều phối chấm là **P1, tệ hơn B10**: mảng xám đen lớn ở phía trước và trái, vệt đen như vết bẩn ở phía phải và sau. Cách đó đã bỏ hẳn.

Cách hiện tại, vẫn là shader (`addSnow`, chỉ trong vùng nón, không cần Blender):
- **Tuyết phủ gần hết**, như B10.
- **Chỉ lộ mép dưới của viên ngói, ở vài hàng lẻ:** hàng 1, 4, 8, 11, 15 trong 17 hàng tính từ diềm. Mép dưới của viên ngói đọc từ chính trim sheet (dải ngói đá có một hàng mỗi 0,041 của v),
  nên dải lộ bám đúng hàng ngói. Hàng nào thì đọc từ độ cao, và số hàng đổi ở nửa trên viên ngói (chỗ không lộ gì) nên đảo nhấp nhô không làm nó lệch.
- **Nhỏ và đều quanh nón:** dải lộ cao tối đa khoảng một phần tư viên ngói, hiện rồi tắt dần theo từng cụm vài viên quanh cả vòng, không dồn về phía nào.
- **Màu ngói thật:** không còn làm tối; trên dải lộ còn 38 % tuyết, nên nó là màu đá xanh phủ sương chứ không phải nét đen.
- **Tuyết dồn ở diềm** giữ nguyên: từ 80–88 % đường từ đỉnh xuống diềm tuyết phủ kín, mép trên nhấp nhô.

Ở mức Thấp nhà dùng lưới thô hơn (8 hàng ngói thay vì 17): dải lộ vẫn bám mép dưới hàng ngói, nhưng rơi vào hàng khác với mức Cao.
Ảnh: `compare-tower-snow-winter-high.jpg` (bốn phía, B10 so với bản làm lại), `compare-tower-snow-winter-zoom-high.jpg` (phóng 2×), `compare-max-default-winter-high.jpg`, `compare-max-default-winter-low.jpg`.

## Mục 5. Đổi LOD có chuyển mờ: làm được, chi phí nhỏ, trừ mức Thấp

`LodFade`: trong 0,32 giây cả hai mức cùng được vẽ, mỗi mức qua một mẫu chấm trên màn hình bù nhau (điểm ảnh nào mức này bỏ thì mức kia vẽ), nên không điểm nào vẽ hai lần hay bị hở.
Mẫu chấm và chương trình shader là của bản sao vật liệu mà mái cầu vốn dùng để mờ đi (`house-fade`): **không thêm chương trình nào**.
Áp dụng cho nhà và mọi vật vẽ bằng vật liệu trim sheet mà không instanced (công trình nhỏ, phần lớn đạo cụ). Vật đang chuyển rời lưới gập trong lúc đó.

Zoom từ 20 ra 90 đơn vị rồi quay lại (`tools/fadesweep.js`, dựng hết):

| mức, tốc độ zoom | số lần đổi mức | được chuyển mờ | cùng lúc nhiều nhất | khung nhiều lượt vẽ nhất trước → sau |
|---|---|---|---|---|
| Cao, 7,5 đơn vị/giây | 116 | 66 | 6 | 174 → 187 |
| Cao, 30 đơn vị/giây | 116 | 34 | 6 | 174 → 188 |
| Vừa, 7,5 đơn vị/giây | 116 | 66 | 6 | 173 → 180 |
| Thấp, 7,5 đơn vị/giây | 58 | 0 | 0 | 123 → 120 |

Giới hạn, cố ý:
- **Không chạy ở Thấp**: mỗi vật đang chuyển thêm 2–3 lượt vẽ, tới 13 lượt khi sáu vật cùng chuyển; ngân sách ≤ 150 của Thấp không có chỗ cho nó.
- Tối đa sáu vật cùng lúc; vật thứ bảy đổi một phát như cũ.
- Đá, đạo cụ màu đỉnh, vật instanced và cây cầu (vật liệu mảng) vẫn đổi một phát: mỗi loại cần thêm một bản sao vật liệu, tức thêm chương trình shader.
Ảnh: `compare-lod-fade-house-high.jpg` (nhà ở khung 5, 10, 15 của lần chuyển).

## Mục 6. Sáu mesh nhỏ của nhà: 6 → 4

| mesh | kết quả |
|---|---|
| mèo chỉ gió bằng sắt trên nóc (36 tam giác) | vào lưới gập sắt: nhận bóng như các thanh sắt khác và mang attribute màu mà vật liệu không đọc. Bớt 1 lượt cảnh, 1 lượt bóng |
| than hồng trong lò (210 tam giác) | vào nhóm đồ trong nhà: chỉ vẽ khi nhấc mái, mở cửa hay máy quay ở trong. Bớt 1 lượt |
| kính cửa tháp (36) | giữ: cùng vật liệu chỉ còn một nguồn đang hiện |
| dây đèn tinh thể ở hiên (112) | giữ: màu phát sáng và độ kim loại riêng |
| biển gỗ có chữ (12) | giữ: texture riêng |
| chụp đèn hiên trong suốt (12) | giữ: trong suốt |

Kiểm "không đổi hình": than hồng tô màu cánh sen rồi đếm điểm ảnh từ 48 góc quanh nhà, mái hạ: 0 điểm (nhấc mái thì đếm được 79 và 207, tức phép thử có nhìn thấy nó; `tools/seen.js`).
Mèo chỉ gió: `compare-house-vane-high.jpg`; lò sưởi lúc nhấc mái: `compare-house-hearth-high.jpg`.
Bốn mesh còn lại chỉ gộp được bằng một vật liệu mới mang thông số theo đỉnh (thêm một chương trình shader) và nhiều nhất bớt thêm 1 lượt; không làm.

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `ok script 1 (831596 bytes)`, `0 failed` (chạy lại sau khi làm lại mục 4).
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối (sau khi làm lại mục 4), đảo mới: `pass: true`, `fail: []`, 0 lỗi console (`smoke.json`).
- `window.__log` rỗng sau mọi phiên chụp và đo, ở Thấp, Vừa và Cao.
- Một lỗi tôi tự gây ra và đã sửa trong vòng: biến cục bộ đặt tên `sky` trong `frame()` che mesh bầu trời, mọi khung đều ném lỗi. `check-page` không thấy (chỉ kiểm cú pháp); thấy nhờ phép đo ra 0 khung.

## Chưa kiểm được
- **Chuyển động.** Vẫn chỉ có ảnh tĩnh và số. Chưa xem video: chuyển mờ LOD lúc zoom thật, vật gập dần trong giây đầu, bóng lùi ba khung lúc dựng ánh trời.
- **Máy yếu thật (Iris Xe).** Mọi số ms ở đây là của GTX 1660 SUPER với CPU máy bàn. `benchMs` giữa hai trang lệch theo tải máy nhiều hơn mọi khác biệt, nên tôi không báo.
- Mục 3 chỉ xem ở mùa thu và mùa đông, 22h và 19:18. Mục 4 chỉ xem ở 12h trời quang, tuyết đã phủ 0,86–0,91; chưa xem lúc tuyết đang rơi hay đang tan, ban đêm, màn hình dọc.
- Chuyển mờ ở mức Vừa (không MSAA): mới đếm bằng số, chưa nhìn ảnh; mẫu chấm ở đó sẽ lộ hơn ở Cao.
- `EnvJob` gọi các bước riêng của `PMREMGenerator` (three r170, đang ghim trong import map). Đổi phiên bản three mà các bước đó mất thì trang tự quay về cách dựng một lần; tôi chưa thử đường lùi đó.
- Model VRM người chơi tự nạp, hình nhân dự phòng, và trường hợp file asset không về (vật thế chỗ ở lại): `Fold.after` có hẹn giờ 8 giây cho trường hợp này nhưng chưa thử.
