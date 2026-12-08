# L1 — ánh sáng và không khí, theo chỉ đạo của Astra

Chỉ đạo: `production/plans/Astra-anh-sang-khong-khi.md`. Trang: `dao-coi-nuoc.html`, nền là commit `79ad054` (M1 + G1). **Chưa commit.**
sha256 của trang sau L1: `b604f9b8336cacca07b6af7e994ea104a73ecdf4c7434b90473b2fc80c51ed60`
Dựng lại đúng từng byte: `python production/qa/evidence/L1/tools/apply_l1.py --write` (19 chỗ sửa, +68 / −17 dòng).

Tôi triển khai và đo; **Astra nghiệm thu mỹ thuật**. Mọi điều dưới đây là ghi nhận và số đo, không phải điểm.

## Tóm tắt

- Không thêm pass hậu kỳ, không thêm đèn, không thêm lượt vẽ. Chi phí khung hình bằng trước trong mức nhiễu (bảng ở mục 5).
- Mọi nguồn sáng thuộc về đảo: mặt trời, bầu trời, ánh hắt từ đất và nước, trăng, đèn hiên, lửa lò. Không đèn nào gắn vào máy quay; Tomori không tự phát sáng.
- Mọi con số của đợt này nằm trong một bảng `Look` ở đầu trang và mở ra ở `__dao.look`: Astra có thể đổi từng số trong console khi đảo đang chạy.
- Trưa nắng không đổi: độ sáng trung bình của đảo ở 12:00 là 0.1499 trước và 0.1508 sau.

## 1. Đã sửa gì, và vì sao

**(a) Tomori nhận ánh trời và ánh hắt như mọi vật trên đảo.** Chất liệu toon của cô (MToon) chỉ nhận đèn trực tiếp; nhà, cây, đất còn nhận ánh trời bốn phía (IBL), cô thì không. Hệ quả đo được trước khi sửa: chỗ nắng không tới (dưới vành mũ, phía râm) được tô bằng «màu bóng» nhân với **nguyên màu mặt trời**, nên lúc 17:30 mặt và tay cô thành nâu cam sẫm. Đã sửa hai chỗ trong shader của cô, một lần khi nạp model:
- thêm ánh trời (từ trên) và ánh hắt của mặt đất (từ dưới) vào phần ánh sáng gián tiếp. Ánh hắt lấy từ nắng và trời của đúng giờ đó; trong vòng vài bước quanh cầu câu, nó ngả sang xanh xám của mặt nước;
- phần «màu bóng nhân màu mặt trời» chỉ giữ 55%.
Xoay máy sang phía râm thì hướng nắng không đổi; mặt cô đọc được là nhờ ánh trời và ánh hắt. Trong nhà, hai ánh này còn 35%.

**(b) Đêm: nơi trú giữ cảnh, phần xa lùi vào lam.** Ánh phụ từ phía trước (một đèn hướng không đổ bóng, ban đêm mang màu trăng và làm phẳng mặt trước của mọi vật) giảm 60%; ánh trời bốn phía giảm 25%; trăng (đứng phía sau đảo, có đổ bóng) mạnh thêm 30%. Đèn hiên mạnh gấp đôi (3,2 → 6,4), vẫn đặt đúng chỗ chiếc đèn dưới mái hiên. Kính cửa sổ đậm màu mật ong hơn (`#ffb35c` → `#ffa64e`, cường độ 2,4 → 2,3). Ánh hắt từ dưới ban đêm đổi từ màu đất sang màu trăng trên biển mây, để gầm đảo có ánh lam.

**(c) Mưa và trời u ám: mái nhà chắn ánh trời thật.** Trước đây khi mưa, gần hết ánh sáng là ánh trời bốn phía, không có bóng, nên dưới mái hiên sáng y như ngoài sân. Nay khi trời u ám, đèn có đổ bóng (vốn là mặt trời) quay 85% về phía đỉnh đầu, mang màu xanh xám của tầng mây: bầu trời là ngọn đèn, mái nhà che nó. Ánh trời bốn phía giảm 40%; ánh hắt từ đất và vách tăng và ngả màu gỗ, đất. Ban ngày không bật đèn đêm nào.

**(d) Mưa không rơi trong nhà.** Giọt mưa nằm trong mặt bằng ngôi nhà (kể cả hiên), dưới đường mái, không được vẽ. Khi mái nhấc lên để nhìn vào phòng, không còn vệt trắng rơi lên Tomori. Cũng trong cảnh đó, bóng của mái vẫn được vẽ ở chỗ mái vốn nằm (chỉ khi trời u ám), nên phòng giữ màu lửa lò chứ không bị ánh trời lạnh tràn vào.

**(e) «Đi theo Tomori» khi cô vào nhà.** Đây là sửa máy quay, không phải ánh sáng, nhưng chỉ đạo yêu cầu đoạn «theo Tomori vào chỗ trú» và đoạn đó hỏng: máy đứng yên sau vách hoặc ống khói (xem hàng «trước» trong `S2-rain-follow.jpg`). Nay khi cô bước vào, máy lướt lên phía trước, trên chỗ mái vừa nhấc, nhìn xuống phòng.

## 2. Bốn khung chủ đạo

Mọi khung: 1600×900, HUD bật, mùa hạ, đảo đã xây hết, cùng vị trí máy bằng số (`tools/frames.json`), mức Cao và Thấp, trước (`79ad054`) và sau.

**Dàn cảnh, cần nói rõ:** theo lịch của cô, 07:15 Tomori đang ăn sáng trong nhà (cô ra vườn lúc 07:36 hoặc 08:03) và 17:30 cô đang bay hoặc ngồi ghế ngắm hoàng hôn, không ở bến. Trong game thật cô chỉ ở vườn hay bến vào giờ đó khi người chơi nhờ (lúc ấy có thêm vòng hổ phách trên đất). Tôi đặt cô vào đúng hoạt động thật của cô (`water`, `fish`) ở đúng giờ Astra chỉ định bằng cách giữ thanh thời gian; ánh sáng là của giờ đó.

### K1 · Vườn 07:15
![K1m](K1m-garden-0715-medium-b.jpg)
- Nguồn sáng: nắng sớm từ bên trái máy (cao khoảng 27°, tính từ công thức hướng nắng), ánh trời, ánh hắt của luống và cỏ.
- Sau khi sửa: da mặt và cánh tay hết nâu sẫm; thấy mắt dưới vành mũ, bàn tay cầm quả cầu phép, bình tưới và hàng ngô. Váy và mũ sáng hơn trước.
- Góc «Đi theo Tomori» (`K1-garden-0715-follow.jpg`): cô chiếm khoảng một phần năm chiều cao khung; ở cỡ đó mặt chỉ còn hơn chục điểm ảnh ở cả trước lẫn sau.
- Chưa làm: đất dưới lá giữ nguyên như trước. Cụm trắng sau đầu cô trong vài khung là Nimbus (đám mây nuôi) hoặc đám mây cô gọi để tưới, không phải sương; tôi không đụng vào.
- Khung này được chụp ở ba nhịp (`stage/before/` và `stage/after/`: `K1m-garden-0715-medium`, `…-b`, `…-c`): bình tưới bay quanh cô, có nhịp nó che mặt. Tờ ảnh ở trên dùng nhịp `-b`.

### K2 · Bến 17:30
![K2m](K2m-dock-1730-medium.jpg)
- Nguồn sáng: nắng cuối ngày từ bên phải, ánh trời, ánh hắt xanh xám của mặt ao.
- Sau khi sửa: tay, cổ tay và má hết nâu cam; tay áo và mũ vẫn giữ sắc nắng. Mặt nước, vệt phản chiếu và đàn koi **không đổi**: tôi không thấy lóe nào kéo mắt khỏi cô trong hai góc này nên chưa chỉnh; cần Astra xem.
- Góc «Đi theo» ở bến (`K2-dock-1730-follow.jpg`) nhìn từ xa qua đám lau, cô nhỏ; đó là vấn đề máy quay còn lại từ M1.

![Mặt và tay](faces.jpg)

### K3 · Hiên 22:00
![K3](K3-porch-2200.jpg)
- Trạng thái thật: 22:00 Tomori đã về giường; theo mã, đèn hiên tắt lúc 22:06 và lửa lò tàn lúc 22:12. Tôi không gọi cô ra hiên.
- Số đo (mức Cao, Thấp trong ngoặc): sàn hiên và bậc thềm sáng 0.0104 → 0.0135 (0.0158 → 0.0199); màu kính RGB [219, 172, 90] → [218, 160, 72] ([237, 203, 135] → [238, 194, 114]: ở mức Thấp kính hết ngả màu kem).
- Toàn đảo 22:00 (`K0-home.jpg`): độ sáng trung bình của đảo 0.0312 → 0.0306; mặt trước của cây và cỏ tối hơn, ngọn cây có viền trăng.
- **Chưa đạt theo chỉ đạo:** «một ô cửa mật ong». Cả bốn cửa sổ (hai cửa dưới, hai cửa mái) sáng như nhau vì cả ngôi nhà dùng một vật liệu với một độ phát sáng; muốn một ô làm tâm phải tách kính theo từng cửa. Dây đèn mái hiên và đèn lồng bên trái vẫn như cũ. Mép mái so với nền trời: tôi không thấy khác rõ so với trước.

### K4 · Trú mưa 15:00
![K4a](K4a-rain-yard-1500.jpg)
![K4b](K4b-rain-inside-1500.jpg)
- Ngoài sân (K4a), mức Cao: mái ngói sáng 0.0136 → 0.0186 và lạnh hơn (tỉ lệ đỏ/lam 2.61 → 2.14); vùng dưới mái hiên 0.0139 → 0.0125, đỏ/lam 2.44 → 2.28. Tức là: trước, dưới hiên và ngoài mái sáng ngang nhau và cùng tông; sau, ngoài mái sáng và lạnh hơn, dưới hiên ấm hơn bên ngoài một chút nhưng **tối đi khoảng 10%** chứ không sáng lên.
- Trong nhà (K4b, mái nhấc): phòng giữ màu lửa, không còn vệt mưa trong phòng.
- Toàn đảo khi mưa: sáng hơn trước (0.0412 → 0.0563, +37%) vì cỏ ngoài trời nhận ánh từ trên; gầm tán cây và hiên thì tối hơn. Đây là điều Astra cần quyết: mưa có nên sáng như vậy không (số `overSky`, `overEnv`).
- Chưa làm: vệt mưa giữ nguyên độ đậm và màu; ban ngày cửa sổ không sáng dù lò có lửa (theo chỉ đạo «không bật đèn đêm giả»).

### K5 · Gầm đảo 22:00
`K5-under-2200.jpg`. Đá gầm đảo sáng 0.0124 → 0.0158 và lam hơn; nhìn bằng mắt thì khác biệt nhỏ. Nền trời ở góc khung đo được 0.0191 và 0.0180 (thay đổi theo lượt chụp), tức là đá vẫn tối hơn trời một chút ở cả hai.

### Kiểm thêm
`K6m-chop-1030-medium.jpg` (nắng gắt 10:30): váy và da sáng hơn trước, không cháy trắng. `K7m-wards-2100-medium.jpg` (dưới trăng 21:00): cô sáng rõ hơn cảnh xung quanh ở cả trước lẫn sau, do trăng chiếu thẳng.

## 3. Hai đoạn chuyển động

- `S1-porch-dusk-to-night.jpg`, `S1-home-dusk-to-night.jpg`, `S1-porch-after.webp`: 17:00 → 22:00, tám mốc giờ rời nhau (mỗi mốc dàn cảnh lại); chuyển tiếp liên tục giữa hai mốc thì tôi chưa xem. Đèn hiên đã sáng ở mốc 18:00 (như trước), lúc trời còn cam.
- `S2-rain-follow.jpg`, `S2-rain-follow-after.webp`: «Đi theo Tomori» lúc 10:00 khi mưa đổ, 14 khung cách nhau 1,4 giây. Cô che ô phép chạy về, vào nhà ở khung 04–05; từ khung 06 thấy cô đọc sách ở bàn, lò sưởi bên trái. Khung 04 là lúc máy lướt qua mái: mái che gần hết khung trong chừng một giây.
- Đây là chuỗi ảnh, không phải video; nhấp nháy giữa hai khung liên tiếp thì tôi chưa kiểm được.

## 4. Kiểm bắt buộc (trên trang sha `b604f9b8…`)

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới (`start L1 --fresh`) | `pass: true`, 0 lỗi | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json` |

## 5. Chi phí

`tools/perf-scene.js`, 1080p, ba lượt xen kẽ thứ tự, 150 khung mỗi lượt, không chờ VSync; trung vị của ba lượt, ms, trước → sau. Máy bàn, không phải Iris Xe.

| Mức · cảnh | GPU trung vị | GPU p95 | JS trung vị | JS p95 | GPU + JS | Lượt vẽ |
|---|---|---|---|---|---|---|
| Thấp · toàn đảo 12h | 2,01 → 2,03 | 4,56 → 4,68 | 4,10 → 4,20 | 5,10 → 5,70 | 6,11 → 6,23 | 114 → 114 |
| Thấp · theo Tomori ở vườn 07:15 | 2,04 → 2,12 | 4,67 → 4,84 | 4,20 → 4,40 | 5,00 → 5,50 | 6,24 → 6,52 | 93 → 93 |
| Thấp · toàn đảo 22h | 2,32 → 2,32 | 4,89 → 4,98 | 4,60 → 4,60 | 5,70 → 5,50 | 6,92 → 6,92 | 114 → 114 |
| Thấp · toàn đảo 15h, mưa | 2,32 → 2,37 | 4,80 → 4,82 | 4,50 → 4,60 | 5,70 → 6,10 | 6,82 → 6,96 | 112 → 112 |
| Cao · toàn đảo 12h | 6,12 → 6,22 | 12,72 → 13,01 | 4,70 → 4,80 | 6,60 → 6,20 | 10,82 → 11,02 | 133 → 133 |
| Cao · theo Tomori ở vườn 07:15 | 6,36 → 6,36 | 13,36 → 11,92 | 4,60 → 4,50 | 6,20 → 6,00 | 10,96 → 10,86 | 167 → 168 |
| Cao · toàn đảo 22h | 7,62 → 7,74 | 15,25 → 15,52 | 5,10 → 5,10 | 7,00 → 6,90 | 12,72 → 12,84 | 133 → 133 |
| Cao · toàn đảo 15h, mưa | 7,47 → 7,57 | 15,39 → 14,91 | 4,80 → 5,20 | 6,70 → 7,10 | 12,27 → 12,77 | 131 → 187 |

Tổng GPU + JS chênh từ −0,10 đến +0,50 ms (−1% đến +4%), dương ở bảy trong tám dòng. Mức đó không tách được khỏi nhiễu của máy, nhưng tôi không loại trừ một chi phí thêm cỡ 1–2%. Cái thêm vào shader: vài phép cộng trong chất liệu của Tomori và vài phép so trong đỉnh của giọt mưa. Số lượt vẽ ở «Cao · mưa» (131 → 187) dao động theo nhịp vẽ lại bóng, như đã ghi ở M1.

## 6. Quyết định tự chọn

- Cho Tomori nhận ánh trời bằng cách sửa shader của cô thay vì tăng đèn bán cầu cho cả đảo: tăng đèn chung thì mọi vật cùng phẳng đi.
- Khi trời u ám, xoay đèn có bóng lên đỉnh đầu thay vì thêm một đèn: không tốn thêm gì, và bóng dưới mái là thứ làm nên «chỗ trú».
- Không bật ánh lửa qua cửa sổ ban ngày khi mưa, dù lò có lửa thật: chỉ đạo ghi «không bật đèn đêm giả».
- Sửa «Đi theo Tomori» trong nhà dù là việc máy quay.
- Giữ `Look.window` gần mức cũ ở mức Cao; chỉ đổi màu để mức Thấp không cháy thành kem.

## 7. Câu hỏi để chủ dự án và Astra quyết

1. **Một ô cửa làm tâm (K3).** Có tách kính từng cửa sổ để lúc 22:00 chỉ còn một ô sáng (ví dụ cửa cạnh bếp) không? Việc này đụng vào model ngôi nhà trong Blender hoặc cần thêm một thuộc tính đỉnh.
2. **Mưa sáng hơn trước 37% ở toàn đảo.** Giữ (hình khối rõ hơn) hay hạ `overSky` để mưa u tối như cũ và chỉ giữ tương phản dưới mái?
3. **Dưới hiên khi mưa tối đi 10%.** Chỉ đạo viết «vùng khô dưới mái giữ màu gỗ». Tôi giữ được màu (ấm hơn ngoài mái) nhưng không giữ được độ sáng. Muốn sáng hơn thì tăng `overBounce`, đổi lại tương phản với ngoài sân giảm.
4. **Ánh lửa qua cửa sổ ban ngày khi mưa:** có cho hiện mờ không? Lò đang cháy thật trong trạng thái game.
5. **Tomori dưới trăng** sáng hơn hẳn cảnh xung quanh (có từ trước L1). Có hạ không?
6. **Vệt nước và phản chiếu ở bến, lượng sương sáng sớm, độ đậm vệt mưa:** tôi chưa đổi gì (chỉ đạo xếp chúng sau cùng). Cần Astra chỉ ra chỗ cụ thể.
7. **Phép thử hai giây với người chưa biết mục tiêu** («Bạn thấy gì trước?») cần một người thật; tôi không làm được.
8. **Iris Xe:** vẫn chưa có số đo trên laptop.

## 8. Giới hạn, đường tắt

- Tôi xem ảnh tĩnh và chuỗi ảnh; không xem game chạy liên tục.
- Chỉ thử mùa hạ, đảo đã xây hết. Chưa thử đảo chưa có nhà (mái lều), tuyết, sương mù, giông, bình minh, và model VRM do người chơi tự nạp (đoạn sửa shader áp cho mọi model MToon; model khác loại thì bỏ qua).
- Khi mái đang nhấc mà trời chuyển từ quang sang u ám (hoặc ngược lại), bóng mái trong phòng bật hoặc tắt một lần, không chuyển dần.
- Vùng «không mưa» là hình hộp theo mặt bằng nhà, cao tới đường mái: giọt mưa biến mất ở độ cao đó chứ không chạm mái rồi bắn ra.
- Hai bộ ảnh «trước» và «sau» chụp ở hai lượt chạy khác nhau: nhịp hoạt ảnh (bình tưới, Nimbus, đàn gà) không trùng nhau từng khung.
- Chưa chạy lại bảng biển 24 góc của D2 (mã biển không đổi).

## 9. File

- Sửa: `dao-coi-nuoc.html`.
- Ảnh trong thư mục này: `K1…K7m*.jpg` (mỗi ảnh bốn ô: trước/sau × Cao/Thấp), `K0-home.jpg`, `K0-home-low.jpg`, `faces.jpg`, `S1-*.jpg`, `S2-rain-follow.jpg`, hai `.webp`.
- Công cụ trong `tools/`: `l1.py`, `stage.js`, `release.js`, `frames.json`, `perf-scene.js`, `tomori-materials.js`, `apply_l1.py`, `l1-edits.json`.
- Số: `numbers.json`; ảnh gốc từng khung trong `stage/before/`, `stage/after/`, `stage/seq/`.
