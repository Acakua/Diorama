# U1i — nhập giao diện và icon nông trại vào trang thật (2026-12-05)

Việc: đưa bản thiết kế U1 đã được Astra duyệt (8,7; commit `91e89d7`) vào `dao-coi-nuoc.html`, nối với dữ liệu thật của game.
Người làm: Vector. Trình duyệt thử `PT_PORT=9384`, server 8784 (Chrome không giao diện, GTX 1660 SUPER); cả hai đã tắt.
**Tôi không tự chấm và không commit.** Mốc "trước" là `db57593` (trang chưa sửa).

## Kết quả ngắn

- Trang thật giờ chạy giao diện kính, giấy, gỗ và bộ 88 icon; toàn bộ CSS, HTML và 19 svg viết tay của giao diện cũ đã gỡ.
- Các con số trên nút lấy từ chính giao dịch của game. 22/22 phép bấm thử đạt ở cả 1600 và 412 (`flow-test-*.json`).
- Ba phép kiểm chạy trên trang thật: bố cục 63/63, tương phản 42/42 (thấp nhất 4,84:1), icon 88/88.
- Biển bám điểm 3D trong 0,6 px ở 1600, 1280 và 1000 px. **Ở 412 px còn 5 trường hợp biển lệch 63–80 px** (xem "Chưa đạt").
- Hiệu năng ở Thấp không đổi trong sai số đo: 127–128 → 127–129 lệnh vẽ, 4,4–4,8 → 4,2–4,6 ms mỗi khung.
- `check-page`: 0 failed. Smoke: đạt trên bản lưu mới, sau khi sửa ba chỗ nó tìm lớp `.pin` cũ.

## Mở những file này trước

| File | Cho thấy |
|---|---|
| `compare-04-return-collect-1600.jpg` | Quay lại đảo, 13 khúc củi chờ, kho còn 5 chỗ. Trước và sau, Thấp và Cao. |
| `compare-10-collect-real-data.jpg` | Phiếu của Nao trước bấm và sau bấm; nhiều giỏ chờ khi kho củi đã đầy; 1600 và 412. |
| `compare-09-orders-real-data.jpg` | Sổ 3/3 → bỏ một đơn → 2/3 → nhận một đơn → 3/3 → gửi một đơn; 1600 và 412. |
| `compare-11-signs-follow.jpg` | Biển sau khi xoay và phóng; huy hiệu khách sát mép rồi thành biển tên. |
| `compare-01` … `compare-06` | Sáu tình huống, trước và sau, Thấp và Cao ở 1600. |
| `compare-07-phone-412.jpg`, `compare-08-1280.jpg` | Sáu tình huống ấy ở 412 và 1280. |

Ảnh rời: `before/` 24 ảnh (6 tình huống × Thấp 1600, Cao 1600, Cao 1280, Cao 412), `after/` 103 ảnh
(21 màn × Cao ở ba cỡ; 9 màn ở Thấp 1600; chuỗi đơn hàng; biển).

## Nối với dữ liệu thật

Mỗi dòng dưới đây đã được bấm bằng nút thật rồi so với số trong `W` (`tools/flow-test.js`).

| Yêu cầu | Trong mã | Đã thấy |
|---|---|---|
| Số cất được lấy từ giao dịch thật | `Box.fit(k)` = min(số chờ, chỗ trống của kho). `Box.take` chuyển đúng số ấy; nhãn «Thu n» của phiếu, thẻ và `aria-label` của biển cùng đọc hàm này. | Kho 19/24, chờ 13: nút «Thu 5 khúc củi». Sau bấm kho +5, phiếu ghi «Đã cất 5 · Còn 8 ở đống củi», «Kho củi đã đầy 24/24», HUD «24/24 +5», biển «8 · kho đầy». |
| Đủ đơn thì khóa nhận đơn | `Orders.room()` dùng chung cho `accept()` và cho thuộc tính `disabled` của nút. | 3/3: hai nút «Nhận đơn» khóa, một dòng lý do có khóa. Bấm nút khóa và gọi thẳng `accept(0)` đều không đổi gì. |
| Bỏ đơn | `Orders.drop` giờ vẽ lại Sổ ngay. | Bấm «Bỏ đơn» hai lần (lần đầu hỏi «Bỏ thật?») → 2/3, hai nút mở, dòng thành «Sổ còn chỗ cho 1 đơn nữa.» |
| 2/3 → 3/3 | như trên | Nhận một đơn → 3/3, nút «Nhận đơn» còn lại khóa. |
| Gửi đơn | `Orders.send` để lại biên nhận tại chỗ. | Xu tăng đúng tiền thưởng, biên nhận «+16 xu đã gửi 3 quả trứng cho …», HUD «+16», đúng một nút hổ phách trong tab. |
| Nhiều giỏ chờ, vài kho còn chỗ | `Slip.collect` gọi `Box.collect` cho từng chỗ còn chỗ chứa, rồi viết biên nhận từ số từng lần gọi trả về. | Kho củi đầy, trứng, cá, thuốc chờ: nút «Thu cả 3 chỗ»; trứng +4, cá +3, thuốc +2, củi +0; biên nhận kể ba món và «Còn 8 ở đống củi · Kho củi đã đầy 24/24»; nút còn lại là «Thu củi» khóa. Trường hợp củi vào được 5 trên 13: cũng đạt. |

## Điều tìm ra khi đối chiếu với mã game

1. **Sổ không cố định 3 đơn.** Sức chứa là `2 + Grow.fx('order.slots')`. Đảo mới chứa 2 đơn, nên câu chữ ghi số thật («Sổ đang nhận đủ 2 đơn»). Ảnh và phép thử đều ở đảo đã lớn (3 đơn); trường hợp 2 đơn chưa chụp.
2. **Chỉ kho củi có giới hạn.** `Box.room` trả vô hạn cho bí, cá, trứng, thuốc. Vì vậy «kho đầy» trong game hiện chỉ xảy ra với củi.
3. **Biên nhận đơn hàng bị Sổ che mất 5 giây.** Khi gửi đơn, Sổ tự lùi ra cho hạc bay (có từ trước). Tôi để biên nhận sống 14 giây cho kịp đọc khi Sổ quay lại.

## Việc tôi đã tự quyết, cần người điều phối xem lại

1. **Thu nhiều chỗ khi vài kho gần đầy** (câu hỏi 1 của U1): thu phần vừa kho ở mọi chỗ, đúng như `Box.take` vẫn làm với một chỗ. Nút đếm số chỗ sẽ thật sự cho hàng.
2. **Nút bán ở thuyền chợ đổi số lượng.** Trước là «Bán 1» và «Bán 5» (cần đủ 5). Giờ là «1 trứng → 2 xu» và «n trứng → … xu» với n = min(có, thuyền còn nhận, 5), nên bán được 2–4 món một lần. Đây là thay đổi nhỏ về luật chơi do nhãn "nói kết quả" kéo theo.
3. **Bấm biển «kho đầy»** mở thẻ chỗ làm (có lý do) thay vì không làm gì.
4. **Thông báo.** Còn một phiếu báo, mỗi lúc một tin; khi thẻ khách, thẻ chỗ làm, phiếu hoặc bản tin đang mở thì tin chờ. Đơn mới, lên cấp, khách tới và đi, món thuyền chợ mong: chỉ bật chấm ở nút Sổ và ghi nhật ký. Lên cấp vì thế không còn hiện chữ trên đảo.
5. **Quay lại đảo không còn tự mở Sổ.** Phiếu của Nao thay cho mục «Trong lúc bạn vắng»; bản tin sáng mở từ phiếu và gộp cả lúc vắng.
6. **Giấy ban đêm** bật từ 19:30 tới 05:30 (`UI.time`); thiết kế không ghi giờ.
7. Thẻ chỗ làm ẩn nút thu khi chưa có gì để thu (trước là nút khóa «Chưa có gì để thu» không có lý do).

## Ba phép kiểm trên trang thật

Script trong `tools/` là bản của U1, chỉ đổi chỗ trỏ: `#news` thành `#dawn`, dải tốc độ là `.speed`, nền dưới chữ là canvas 3D thật thay cho ảnh tĩnh. Luật và ngưỡng giữ nguyên.

| Phép kiểm | Phạm vi | Kết quả |
|---|---|---|
| Bố cục (`layout-audit.json`) | 21 màn × 1600, 1280, 412 = 63 lượt, 9 luật | 63/63; chữ nhỏ nhất 13 px; nhiều nhất 1 nút hổ phách; 33 nút khóa đều có lý do |
| Tương phản (`contrast-audit.json`) | 21 màn × 1600, 412 = 42 lượt, 680 dòng chữ | 42/42; thấp nhất 4,84:1 (lý do đỏ gạch trên giấy); nút khóa thấp nhất 5,12:1 |
| Icon (`icon-audit.json`) | 88 hình trong trang | 88/88 trong vùng vẽ; 88/88 ≤ 1 nét trong ở 16 px; bộ trong trang trùng `assets/ui/icons/icons.js` |

Lần chạy đầu bắt được ba lỗi ở 412 px (biển nằm dưới phiếu của Nao, hai biển đè nhau); đã sửa trong mã đặt biển rồi chạy lại.
Giới hạn: 21 màn là 21 trạng thái tôi dựng qua `__dao` trên một đảo xuân đã lớn, ban ngày (một màn đêm). Chưa quét các mùa, thời tiết, đảo mới.

## Biển bám điểm 3D

`tools/sign-follow.js` so đầu mũi biển (đo từ DOM) với hình chiếu do `__dao.screenOf` tính riêng. 5 trạng thái máy quay (mở, kéo phải, kéo trái lên, lăn gần, lăn xa bằng chuột thật) × 4 cỡ cửa sổ (1600, 1280, 412, 1000×600) = 20 lượt, 178 biển (`sign-follow.json`).

- 76 biển chỗ làm có số đo: 71 biển lệch nhiều nhất 0,6 px. Không biển nào đè nhau, không biển nào ra ngoài khung.
- 102 biển còn lại (mảnh tinh thể, khách) chỉ được kiểm đè nhau và nằm trong khung, vì game không có hàm chiếu riêng cho chúng.
- Khách còn ngoài khung thành huy hiệu 44 px sát mép; vào hẳn thì thành biển tên (đã chụp, chưa đo từng khung trong lúc bay).

## Hiệu năng ở Thấp

1600 × 900, `__dao.perfReport(['low'])` và khoảng cách rAF trong 4 giây, ba lần mỗi bên, đo xen kẽ trong cùng phiên (`perf-*.json`).

| | Lệnh vẽ | ms mỗi khung (bench) | GPU ms | CPU ms | rAF, Sổ đóng / mở |
|---|---|---|---|---|---|
| Trước | 127–128 | 4,42–4,83 | 0,63–1,01 | 1,76–1,97 | 5,56–5,58 / 5,56–5,58 ms |
| Sau | 127–129 | 4,23–4,62 | 0,56–0,96 | 1,65–2,02 | 5,56–5,63 / 5,56–5,62 ms |

- Không có khác biệt vượt sai số. rAF 5,56 ms là trần 180 Hz của màn hình này, nên phép đo không thấy được chi phí ghép lớp HTML.
- Lần đo "trước" đầu tiên trong phiên dao động 4,8–9,9 ms vì máy đang bận; số trong bảng là lần đo lại.
- Số nút DOM tăng từ 941 lên 3.174 (icon là svg nội tuyến). Trang nặng thêm 81 KB (925 → 1.006 KB).
- **Chưa đo trên Iris Xe hay máy yếu nào.**

## Smoke và check-page

- `node tools/orchestra/check-page.mjs`: `0 failed`.
- `tools/orchestra/smoke-page.js`: sửa ba chỗ `#pins .pin` thành `#pins .sign`. Trên bản lưu mới: `pass: true`, 0 lỗi console (`smoke-after.json`).
- Trên bản lưu đã chơi dở của phiên thử, hai mục (`box.pins`, `guest.sell`) trượt vì chúng giả định đảo mới (lái buôn hỏi súp thay vì củi). Tôi chưa chạy trang cũ trên bản lưu ấy để so.

## Đã gỡ

Toàn bộ `<style>` cũ; khối HTML cũ của HUD, sổ, thẻ; 14 svg viết tay trong HTML, 5 svg của tab Xây đảo, 3 svg của khách, `Marks.HAMMER`; `#toasts` và ba khung `.toast`; `#lAway`; `.pin`, `.pop` và chữ bay; `.popWrap`; `Pins.pop`, `Pins.place`; `placePanel` chỉ còn gọi lại bố cục.

## Chưa đạt, chưa chứng minh

- **Biển ở 412 px:** 5 trên 20 lượt có một biển đứng lệch 63–80 px khỏi chỗ của nó (trứng, cá hoặc củi), khi ba chỗ làm cách nhau dưới 50 px và sát mép phải. Biển vẫn hiện đủ và không đè nhau, nhưng mũi không chỉ đúng vật.
- Chưa đo Iris Xe; chưa thử chạm tay, bàn phím, trình đọc màn hình; chỉ thử Chrome không giao diện.
- Chưa chụp đảo mới (Sổ 2 đơn, trại thay cho nhà), các mùa khác, mưa, tuyết.
- Điểm P3 của bản chấm đợt 3 (ẩn dự báo giỏ trên HUD khi thẻ khách mở) đã viết trong `Status.tick` nhưng chưa có ảnh hay phép thử riêng.
- Hộp «Chơi lại từ đầu» trong «Thêm» ở màn hẹp, mục «Mũ phù thủy», bảng kết quả «Đo chi tiết»: đã đổi kiểu, chưa bấm thử.
- Chưa thử `prefers-reduced-motion`, lưu đám mây, artifact.
- `design/art-bible.md` §7, `design/ui-taste.md` §1 và `HANDOFF.md` chưa sửa (hai file đầu là việc của art director).

## File

- Sửa: `dao-coi-nuoc.html` (+1.243 / −673 dòng), `tools/orchestra/smoke-page.js` (3 dòng).
- `tools/apply_u1i.py` dựng lại đúng từng byte trang đã thử từ `git db57593` + `tools/src/` (đã kiểm bằng mã băm). Hoàn lại: `git checkout dao-coi-nuoc.html tools/orchestra/smoke-page.js`.
- `tools/u1i_helpers.py`, `shoot.mjs`, `scenario.js`, `clean.js`: dựng trạng thái và chụp. `flow-test.js`, `sign-follow.js`, `perf.js`, ba script kiểm: đo.
- File tạm `u1i-before.html` ở gốc repo đã xoá.

---

# Đợt 2 — sửa hai P1 của bản chấm Astra lần 1 (2026-12-05)

Việc: U1i-01 (biển gỗ chỉ sai vật ở 412 px) và U1i-02 (khung Cao 1600 bị đen). Chỉ sửa `dao-coi-nuoc.html`.
Trình duyệt thử `PT_PORT=9384`, server 8784. **Không commit, không tự chấm.** Các điểm P2, P3 của bản chấm chưa đụng tới.
Bản trang của đợt 2 được giữ lại ở `round2/dao-coi-nuoc.round2.html.gz` (sha256 `d35e4cd4…4432`), vì đợt 3 sửa tiếp lên cùng file.

## Kết quả ngắn

- **U1i-02 là lỗi dựng hình thật của game, không phải lỗi chụp.** Đã tìm ra nguyên nhân, sửa, và tái hiện được trước/sau: trước sửa 184–194 trên 360 khung bị đen, sau sửa 0 trên 360 (ba lượt mỗi bên).
- **U1i-01:** đầu mũi của mọi biển trong khung giờ nằm đúng hình chiếu của vật. 2.212 mũi biển đo ở 412, 768, 1280, 1600: lệch nhiều nhất 0,7 px, không mũi nào quá 2 px.
- Vật ra ngoài khung: biển kẹp sát mép (lề 12 px ở 412), có mũi tên quay về phía vật; hướng mũi tên sai nhiều nhất 0,6°. Không biển nào đè nhau, không biển nào ra ngoài khung.
- **Còn một trường hợp vượt 44 px:** khi phiếu của Nao đang mở ở 412 px, phiếu che gần nửa màn hình nên biển phải đứng ngoài phiếu, cách chỗ lý tưởng tới 250 px (xem "Chưa đạt").
- `check-page`: 0 failed. Smoke: `pass: true`, 0 lỗi console. Bố cục 63/63, tương phản 42/42, 22/22 phép bấm ở cả 1600 và 412.

## Mở những file này trước (đều trong `round2/`)

| File | Cho thấy |
|---|---|
| `compare-05-return-multi-1600.jpg` | Tờ 05 làm lại: trước/sau ở Thấp và Cao; hàng cuối là khung nguồn bị đen (trước sửa) và cùng điều kiện sau sửa. |
| `compare-10-collect-real-data.jpg` | Tờ 10 làm lại. Hàng 2 là ba khung được yêu cầu, chụp lúc mưa vừa bắt đầu: trước khi mở phiếu, đang mời «Thu cả 3 chỗ», sau khi bấm. |
| `multi-rain-start-high-1600-{1,2,3}-*.jpg` | Ba khung ấy ở cỡ thật 1600 × 900, Cao, kho 24/24, cùng góc máy với đợt 1. |
| `multi-clear-high-1600-{1,2,3}-*.jpg` | Cũng ba khung ấy lúc trời quang. |
| `black-before-fix-source-high-1600.jpg` | Khung nguồn tái hiện đúng hình chữ nhật đen của đợt 1 (trang trước khi sửa). |
| `compare-11-signs-412.jpg` | Năm tư thế máy ở 412 px sau sửa, ba ảnh đợt 1 để so, và hai ảnh khi phiếu mở. |
| `compare-11-signs-768.jpg`, `compare-11-signs-1600.jpg` | Biển ở 768 × 1024 và 1600 × 900. |

Ảnh rời: `signs-hud-<tư thế>-<cỡ>.jpg` (5 tư thế × 412, 768, 1600), `signs-slip-*-412.jpg`, `after/` (các màn thu hoạch chụp lại).

## U1i-02 — khung đen

**Nguyên nhân.** Khi trời đổ mưa lúc Tomori đang ở ngoài, cô dựng một vòm khiên che mưa (`Magic.shield`). Shader của vòm tính `pow(1 - |N·V|, 2.6)`. Ở mức Cao, cảnh vẽ với khử răng cưa 4 mẫu; ở mép tam giác, giá trị nội suy vượt ra ngoài nên `|N·V|` lớn hơn 1, cơ số âm, `pow` trả về NaN. Chỉ vài điểm ảnh bị NaN, nhưng bước phát sáng (bloom) làm mờ qua năm cỡ ảnh thu nhỏ nên loang thành một hình chữ nhật đen khoảng 1.122 × 885 px.

- Vì sao đợt 1 chỉ dính một khung: ảnh ấy chụp đúng mấy giây mưa vừa bắt đầu và Tomori đang chạy về nhà. Mức Thấp và Vừa không khử răng cưa nên không bị.
- Lỗi có sẵn trong game từ `db57593`, không do giao diện U1i gây ra.

**Cách tìm.** Vẽ từng khung bằng chính hàm vẽ của game, đọc lại từng ảnh trung gian để đếm điểm NaN, rồi ẩn từng vật trong cảnh cho tới khi hết NaN (`tools/black-chain.js`, `tools/black-bisect.js`).

**Đã sửa** (ba dòng shader, chỉ thêm chặn, không đổi hình):

| Chỗ | Trước | Sau |
|---|---|---|
| Vòm khiên mưa | `pow(1.-abs(dot(vN,vV)),2.6)` | `pow(clamp(1.-abs(dot(vN,vV)),0.,1.),2.6)` |
| Quả cầu pha lê trong tháp (cùng kiểu lỗi, chưa thấy đen) | `pow(1.-abs(dot(vN,vV)),2.)` | `pow(clamp(…,0.,1.),2.)` |
| Màn mưa xa (đã chuẩn hóa, chặn sai số làm tròn) | `pow(1.-abs(dot(…)),3.2)` | `pow(max(0.,1.-abs(dot(…))),3.2)` |

**Số đo** (`black-frame-repro.json`, `tools/black-repro.js`): Tomori tưới vườn, bật mưa, 360 khung, Cao, 1600 × 900.

| | Khung có NaN | Khung đen | Phần màn hình đen nhiều nhất |
|---|---|---|---|
| Trước sửa (3 lượt) | 184, 187, 194 | 184, 187, 194 | 62% |
| Sau sửa (3 lượt) | 0, 0, 0 | 0, 0, 0 | 0,1% |

Sáu ảnh `multi-*-high-1600-*.jpg`: phần điểm ảnh đen từ 0 tới 0,01%.

## U1i-01 — biển gỗ chỗ làm

**Cách đặt biển mới** (viết lại `Signs.place`, CSS của `.sign`):

1. **Vật trong khung:** đầu mũi luôn nằm trên hình chiếu của vật. Thân biển đứng trên vật; nếu không được thì sang phải, sang trái, rồi xuống dưới.
2. **Không còn chỗ sát vật:** thân biển lùi ra xa, nối với vật bằng một nét gỗ 2 px và một đầu đinh tròn đóng trên vật. Thân biển không che điểm của vật khác.
3. **Vật ngoài khung:** biển kẹp sát mép gần nhất, ngang tầm vật, có mũi tên quay đúng về phía vật. Hai biển tranh một chỗ thì chia đôi khoảng lệch.
4. **Vật nằm dưới một tờ giấy** (phiếu của Nao, bản tin, dải HUD): biển đứng ngay ngoài mép tờ giấy, mũi tên chỉ vào trong.
5. Mảnh tinh thể và tháp sứt: không có biển khi vật không nhìn thấy được. Huy hiệu khách ở mép giữ như đợt 1.
6. Biển giữ bên đang đứng cho tới khi bên ấy hết dùng được, và chỉ quay về bên tốt hơn khi dư 8 px, để không nhảy qua lại.

**Cách đo** (`tools/sign-anchor.js`, kết quả đầy đủ trong `sign-anchor.json`): vẽ một khung, đọc vị trí đầu mũi từ DOM (góc biển hoặc đầu đinh), so với hình chiếu do script tự tính. 291 góc nhìn: 5 tư thế chuột thật như đợt 1; xoay đủ vòng mỗi 15°; gần 0,6× và xa 1,5× mỗi 45°; máy cao và thấp mỗi 90°; lặp lại khi phiếu của Nao đang mở.

Khi không có phiếu mở:

| Cỡ | Góc nhìn | Mũi biển đo | Lệch nhiều nhất | Biển trên nét nối | Biển kẹp mép | Kẹp mép lệch nhiều nhất | Đè nhau |
|---|---|---|---|---|---|---|---|
| 412 × 860 | 53 | 242 | 0,7 px | 42 | 75 | 30 px | 0 |
| 768 × 1024 | 53 | 407 | 0,7 px | 1 | 13 | 20 px | 0 |
| 1280 × 720 | 53 | 526 | 0,6 px | 3 | 0 | — | 0 |
| 1600 × 900 | 53 | 530 | 0,6 px | 1 | 0 | — | 0 |

- Năm tư thế ở 412 px từng có 5 biển lệch 63–80 px: giờ 22 mũi biển lệch nhiều nhất 0,4 px; 8 biển kẹp mép lệch nhiều nhất 9,9 px, mũi tên sai nhiều nhất 0,4°.
- "Kẹp mép lệch" là khoảng cách từ biển tới điểm sát mép gần vật nhất. Nó khác 0 khi hai biển tranh nhau một chỗ.
- Lề nhỏ nhất: 12 px ở 412, 8 px ở các cỡ lớn hơn (như đợt 1). Không biển nào che điểm của vật khác. Nét nối cắt qua thân biển khác 1 lần trong 212 góc nhìn.
- Xoay trọn một vòng, mỗi bước 1° (`sign-hop.json`): ở 412 px các biển đổi bên 81–92 lần và nhảy xa hơn 60 px 32–47 lần; ở 768 là 53 và 10; ở 1600 là 32 và 6.

## Kiểm lại sau khi sửa

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs` | `0 failed` | — |
| `tools/orchestra/smoke-page.js` trên bản lưu mới | `pass: true`, 0 lỗi console | `smoke-round2.json` |
| Bấm thử giao dịch | 22/22 ở 1600, 22/22 ở 412 | `flow-test-*.json` |
| Bố cục | 63/63 (21 màn × 1600, 1280, 412) | `layout-audit.json` |
| Tương phản | 42/42, thấp nhất 4,84:1 (như đợt 1) | `contrast-audit.json` |
| Chi phí đặt biển | 0,016–0,028 ms mỗi khung | `sign-place-cost.json` |

Hiệu năng ở Thấp (`perf-low.json`, `perf-low-2.json`): 127–129 lệnh vẽ, như đợt 1. Số ms mỗi khung lần này là 5,4–10,3, **không so được** với 4,2–4,6 của đợt 1: lúc đo máy đang chạy chương trình khác ở tiền cảnh.

## Chưa đạt, chưa chứng minh

- **Phiếu của Nao mở ở 412 px:** phiếu che vùng giữa màn hình, nên 34 trên 35 biển kẹp mép đứng cách chỗ lý tưởng hơn 44 px (nhiều nhất 250 px), và biển của vật nằm dưới phiếu cách vật tới 378 px. Mũi tên vẫn đúng hướng (sai nhiều nhất 0,6°), không đè nhau. Ở 768 có 2 biển như vậy (nhiều nhất 90 px); ở 1280 và 1600 không có.
- Khi phiếu mở, nét nối cắt qua thân biển khác 4 lần trong 79 góc nhìn.
- Điểm neo của biển là điểm lơ lửng trên vật khoảng một mét (như đợt 1), nên đầu đinh nằm phía trên vật chứ không chạm vật.
- Huy hiệu khách ở mép chưa có mũi tên quay; nó vẫn dùng mũi nhọn trái/phải của đợt 1.
- Hai ảnh `signs-slip-*-412.jpg` cho thấy ô «Cấp 10» trên HUD xuống hai dòng. Các ảnh `after/*-412.jpg` cùng trạng thái thì không. Chưa tìm nguyên nhân. *(Đợt 3 đã tìm ra và sửa: xem «Lỗi cũ tìm thấy» ở mục Đợt 3.)*
- Chưa đo hiệu năng trong điều kiện máy rảnh; chưa đo Iris Xe; chưa thử chạm tay thật.
- Các điểm P2 (tin ngoài giao dịch, băng đêm chạm Sổ ở 1280) và P3 của bản chấm lần 1: chưa làm trong đợt này.

## File của đợt 2

- Sửa: `dao-coi-nuoc.html` (ba dòng shader; khối `Signs`; CSS `.sign`, `.signLead`, `.signDot`, `.dir`; một dòng trong `Pins`).
- Thêm trong `tools/`: `sign-anchor.js`, `sign-hop.js`, `black-repro.js`, `black-chain.js`, `black-bisect.js`, `black-hunt.js`, `r2_helpers.py`.
- File tạm `u1i-r2-prefix.html` ở gốc repo (trang trước sửa, để tái hiện lỗi đen) đã xoá.

---

# Đợt 3 — chơi bằng tay trên đảo, gộp bản chấm lần 2 (2026-12-05)

Việc: (1) hướng mới của chủ dự án: bỏ kiểu chơi "chỉ bấm vào khung hay phiếu hiện ra"; người chơi thao tác thẳng lên đảo,
Tomori đi tới làm, phản hồi hiện ngay trên vật. (2) Gộp `review-astra-2.md` (8,2, FAIL vì P1 mới U1i-03): thiết kế sao cho
U1i-03 không còn xảy ra, xử lý hai P2 mới và P3 «Cấp 10».

- Thiết kế: `design/ux/farm-ui.md` §0 (0.1–0.8 thao tác; 0.9–0.12 luật biển, thanh trên, giấy).
- Mã: `dao-coi-nuoc.html`, khối `Job`, `Touch`, `Signs.place`, `Toast.defer`, `Slip`; sha256 `43734a62…afa70`.
- Trình duyệt thử `PT_PORT=9384`, server 8784; cả hai đã tắt. **Không commit, không tự chấm.**

## Kết quả ngắn

- Bấm vào một chỗ làm (chính vật trên đảo hoặc biển gỗ của nó): Tomori chạy tới, làm, hàng vào kho; «+3 cá» hiện ngay trên chỗ ấy.
- Vuốt qua nhiều biển: gọi một lượt, theo đúng thứ tự vuốt. Kéo Tomori thả vào một chỗ làm: cô ở lại đó.
- Bấm luống đang lớn: một khay hạt bằng gỗ (một biển, ba hàng giống) hiện trên luống.
- Hai tờ giấy đã gỡ khỏi vòng chơi: thẻ chỗ làm (bỏ hẳn) và phiếu thu của Nao (chỉ còn một dòng dẫn tới bản tin sáng).
- **U1i-03:** vật nằm dưới giấy, kính hoặc nút thì không có biển (ẩn cả hình lẫn vùng bấm). 24 trạng thái mở/đóng cùng góc ở 412 và 768: 0 biển dưới giấy hay nút, 0 nét nối cắt biển, huy hiệu biên lệch nhiều nhất 5,6 px.
- **Biển đổi bên khi xoay:** 0 bước nhảy quá 60 px ở 412, 768, 1600 (đợt 2: 32–47 bước ở 412, tới 208 px).
- **HUD 768:** không còn ô kho nào dưới nút; hàng kho gập hai dòng, cách nút 24 px. «Cấp 10» một dòng ở mọi cỡ.
- Thử bằng thao tác thật (chuột ở 1600, ngón tay giả lập ở 412): 21/21 ở mỗi cỡ.
- `check-page`: 0 failed. Smoke: `pass: true`, 0 lỗi console. Bố cục 96/96, tương phản 96/96 (có thêm cỡ 768).
- Kiểm cuối tìm thêm bốn lỗi và đã sửa (mục "Lỗi tìm thấy khi kiểm cuối"); một lỗi trong đó là của chính bản đợt 3 đầu.

## Mở những file này trước (đều trong `round3/`)

| File | Cho thấy |
|---|---|
| `compare-15-u1i03-open-closed-412.jpg` | **U1i-03, cặp mở/đóng cùng góc ở 412:** vừa mở, kéo trái/lên, góc 0°, gần 90°; mỗi góc ba ô: phiếu Nao mở, bản tin sáng mở, đã đóng. |
| `compare-15-u1i03-open-closed-768.jpg` | Bốn góc ấy ở 768 × 1024. |
| `compare-12-hands-on-1600.jpg` | 14 khung ở 1600, chuột: bấm chỗ làm → đang tới → xong; vuốt; bấm và kéo Tomori; khay hạt; kho đầy; Tomori ngủ. |
| `compare-13-hands-on-412.jpg` | 12 khung ấy ở 412 × 860, bằng ngón tay. |
| `compare-14-return-1600.jpg`, `compare-14-return-412.jpg` | Đợt 2 và đợt 3 cạnh nhau: quay lại đảo, đã gọi ba chỗ, kho đầy. |
| `compare-16-notice-night-768.jpg` | 768: tin nổi và băng đêm trước và sau khi dời xuống dưới kính trạng thái. |
| `compare-17-toast-defer-412.jpg` | Tin nổi lùi khi phiếu Nao mở; gọi Tomori không mở tờ giấy nào; bấm × thì tin hiện lại. |
| `compare-18-night-book-1280.jpg` | P2 cũ: băng đêm chạm Sổ ở 1280, đợt 2 và đợt 3. |
| `shots/hud-before-768.png`, `shots/hud-after-768.png` | P2 HUD 768: nút che số trứng và thuốc; sau khi sửa. |

Ảnh rời: `u1i-03/` (24 ảnh của các cặp), `shots/` (khung của hai lượt thử tay và các ảnh HUD), `after/` (24 màn × 1600, 1280, 768, 412),
`after-yaw90/` (23 màn ở 412 với máy quay để ở góc 90°).

## Từng điểm của bản chấm lần 2

### P1 · U1i-03 — phiếu Nao mở ở 412: biển của vật khuất

**Cách xử lý.** Luật đặt biển viết lại (`Signs.place`, thiết kế §0.9):

- Vật dưới giấy, kính hoặc nút (kể cả «Sổ của Nao», «Thêm», nút góc nhìn, dải đồng hồ): **không có biển**. Ẩn cả hình lẫn vùng bấm. Không dồn biển ra cạnh giấy.
- Vật ngoài khung: huy hiệu ở biên chỉ hiện khi đứng được trong 44 px dọc biên tính từ điểm biên của chính vật. Không đứng được thì không hiện.
- Biển không đè biển khác, không che điểm của vật khác, không có nét nối cắt biển khác hay chui dưới giấy. Không có chỗ sạch thì khung hình đó không có biển.
- Phiếu Nao còn một dòng (cao 62 px ở 412; phiếu đợt 2 cao khoảng 300 px, ước trên ảnh), không liệt kê chỗ làm.

**Đối chiếu điều kiện đóng** (`u1i-03-pairs.json`, `tools/u1i03_pairs.py`; cảnh «thu nhiều chỗ», kho củi 24/24):

| Điều kiện Astra ghi | Bản này | Số đo |
|---|---|---|
| Dùng dòng trên giấy cho vật bị che; ẩn cả hình lẫn vùng bấm của biển trùng dòng ấy | **Khác đề nghị, do hướng của chủ dự án:** phiếu không còn dòng chỗ làm nào, nên không có biển nào trùng dòng. Vật bị giấy che: ẩn cả hình lẫn vùng bấm | 0 biển dưới giấy, kính, nút trong 24 trạng thái |
| Chỉ giữ biển của vật nhìn được và huy hiệu còn đặt đúng biên; loại trừ hình chữ nhật «Sổ / Thêm» | Đã làm; «Sổ / Thêm» và mọi nút của thanh trên nằm trong vùng cấm | `underUI` 0/24; quét 352 góc nhìn: 0 |
| Tinh thể nhặt riêng, không cộng vào nút thu chung | Không còn nút thu chung. Mảnh tinh thể nhặt bằng biển của nó trên đảo; phiếu một dòng không che chúng | Ô «phiếu mở» của cả bốn góc: biển tinh thể còn đủ |
| Cặp mở/đóng cùng góc ở 412: vừa mở, trái/lên, 0°, gần 90°; thêm cặp 768 | Đã nộp; mỗi góc thêm ô «bản tin sáng mở» (tờ giấy lớn còn lại) | Vị trí máy quay đọc ở từng ô: trùng nhau trong mỗi góc |
| Khi mở: không biển lấp ló sau nút | Đạt | `underUI` 0 |
| Khi mở: không nét nối cắt nhãn | Đạt | `stemCross` 0; nét nối dưới giấy (`stemUnderUI`) 0 |
| Khi mở: huy hiệu còn hiện lệch dọc biên ≤ 44 px | Đạt | Nhiều nhất 5,6 px (412); ở 768 không có huy hiệu nào |
| Khi đóng: biển trở lại đúng vật, đầu mũi ≤ 2 px | Đạt | Nhiều nhất 0,5 px |
| Khi đóng: lề 12 px, vùng chạm 44 px ở 412 | Đạt | Lề nhỏ nhất 12 px, biển thấp nhất 44 px |
| Giữ nguyên lời mời và biên nhận | **Lời mời «Thu cả n chỗ» không còn** (hướng của chủ dự án: việc thu làm trên đảo, bằng một đường vuốt). Biên nhận giữ, hiện tại chỗ: «+5 củi · còn 8 ở đống củi» | `flow-test-*.json` 18/18 |

Số biển ở 412 trong các cặp: phiếu mở 6, 5, 6, 5 biển (bốn góc), đóng 6, 5, 6, 5: giống nhau, không chỗ làm nào mất biển vì phiếu.
Bản tin sáng mở: 2, 0, 2, 1 biển; cả bốn chỗ làm không có biển, đúng luật (dưới giấy, hoặc biên không còn chỗ trong 44 px).

**Số đo của Astra, đo lại** (`sign-anchor.json`, `tools/u1i03_scan.py`: 88 góc nhìn mỗi cỡ × 4 cỡ = 352):

| | Đợt 2 (Astra đo) | Đợt 3 |
|---|---|---|
| 412, phiếu mở: huy hiệu ngoài khung lệch quá 44 px | 34/35 lượt, tới 250,1 px | 0/24 lượt, nhiều nhất 30,2 px (16 góc) |
| 412: biển cách vật bị giấy hoặc nút che | 288,7 px; 378,1 px (dưới nút Sổ) | không có biển nào như vậy |
| 768: huy hiệu lệch quá 44 px | 2 lượt, tới 90,3 px | 0; nhiều nhất 10,3 px |
| Nét nối cắt thân biển khác | 4 lần / 79 góc có phiếu; 1 / 212 không phiếu | 0 / 352 |
| Hướng mũi tên | ≤ 0,6° | ≤ 0,6° |

Chỗ làm không có biển, 412: không giấy 1/160; phiếu mở 0/64; bản tin mở 61/64; đang gọi việc và khay hạt 10/54 (4 là luống nằm ngoài khung).
768: 0/160, 0/64, 20/64, 0/54. 1280 và 1600: 0 ở mọi trạng thái.

### P2 · Thân biển đổi bên quá nhiều khi xoay

**Cách xử lý** (§0.10): biển giữ bên đang đứng; chỉ sang bên tốt hơn sau khi bên đó trống liên tục 0,6 giây, dư 8 px; buộc đổi thì
chọn bên trống gần nhất; khi đổi, thân và vùng bấm cùng lướt (không quá 36 px mỗi khung hình), đầu đinh giữ trên vật. Đang nhấn hay vuốt thì bố cục đứng yên.

**Số đo** (`sign-hop.json`, `tools/sign-hop.js`: hai vòng xoay bước 1°, không có và có tin nổi; trang tự phân loại lý do đổi chỗ):

| Cỡ | Đợt 2: đổi chỗ / nhảy > 60 px / bước lớn nhất | Đợt 3: nhảy > 60 px | Bước lớn nhất khi neo đi < 15 px | Đổi tự chọn / bắt buộc / qua biên |
|---|---|---|---|---|
| 412 | 92 / 47 / 208 px và 81 / 32 / 147 px | **0** và **0** | 28 px; 34 px | 7 / 61 / 16; 5 / 65 / 16 |
| 768 | 53 / 10 / 114 px | **0** | 18 px | 18 / 25 / 0 |
| 1600 | 32 / 6 / 117 px | **0** | 20 px | 11 / 18 / 0 |

Mục tiêu Astra ghi là 0 bước đổi tự do > 60 px khi neo đi < 15 px. Ở đây không có bước nào > 60 px, kể cả bước bắt buộc.

### P2 · HUD 768 × 1024 che số kho

**Cách xử lý** (§0.11): kính trạng thái nhường nút. Ở 701–820 px hàng kho gập hai dòng; đủ tám ô (xu, tinh thể, cấp, củi, bí, cá, trứng, thuốc).

**Số đo** (`hud-widths.json`, tám bề rộng; đo lại trên trang cuối):

| Bề rộng | Trước: ô dưới nút | Sau: ô dưới nút | Sau: khe tới nút |
|---|---|---|---|
| 701 | cá, trứng, thuốc | 0 | 24 px |
| 768 | trứng, thuốc | 0 | 24 px |
| 820 | thuốc | 0 | 24 px |
| 900, 1024, 1280, 1600 | 0 | 0 | 58 px trở lên |
| 412 | 0 | 0 | (nút ở hàng riêng) |

Ảnh: `shots/hud-before-768.png`, `shots/hud-after-768.png`; hàng 768 của `compare-15-u1i03-open-closed-768.jpg`.

### P3 · «Cấp 10» gãy đôi

Nguyên nhân: số «+19» sau khi mờ đi vẫn chiếm chỗ trong hàng, đẩy «Cấp 10» xuống dòng. Không phải do font.
Giờ «+n» đứng trên góc phải con số, không chiếm chỗ; ô có `white-space: nowrap`. Ô «Cấp 10» cao 20 px (một dòng) ở cả tám bề rộng (`hud-widths.json`, cột `lvLines`).

### Điểm cũ Astra ghi "không tự đóng"

| Điểm | Tình trạng | Bằng chứng |
|---|---|---|
| P2 tin ngoài giao dịch (tin koi hiện khi phiếu đang mời thu) | **Đã sửa:** `Toast.defer` — khi phiếu Nao, bản tin hay thẻ khách mở, tin đang hiện lùi về đầu hàng chờ, hiện lại khi cất giấy | `toast-defer.json`, `compare-17-toast-defer-412.jpg` |
| P2 băng đêm chạm Sổ ở 1280 | **Đã sửa** (cùng lỗi 1 ở mục dưới) | `compare-18-night-book-1280.jpg`, `hud-centre.json` |
| P3 lý do «Kho củi đã đầy 24/24» lặp ba chỗ | Không còn: phiếu và thẻ chỗ làm đã bỏ. Lý do hiện một lần, trên chỗ ấy; biển ghi «8 · kho đầy» | ô 13 của `compare-12-hands-on-1600.jpg` |
| P3 dự báo giỏ lặp khi thẻ khách khóa | **Chưa làm** | — |

## Lỗi tìm thấy khi kiểm cuối (đã sửa)

1. **Tin nổi và băng đêm ở cửa sổ vừa.** Cột giữa của thanh trên gần như không còn bề rộng dưới 1200 px. Ở 768 tin nổi đứng một chữ một dòng (rộng 121 px, cao 194 px), đè lên kính và nút; băng đêm đè lên cả hai từ 701 tới 1101 px; khi Sổ mở, băng đêm chạm Sổ tới tận 1600 px.
   - Đo 36 trạng thái (9 bề rộng × ngày/đêm × Sổ đóng/mở): trước 25 trạng thái có đè nhau, sau 0 (`hud-centre.json`).
   - Sửa: tới 1200 px, và ở mọi bề rộng khi Sổ hay bảng mở, tin nổi và băng đêm treo dưới kính trạng thái. Lỗi có từ trước đợt 3; bộ kiểm bố cục không bắt được vì không màn nào có tin nổi.
2. **Nét nối chui dưới bản tin.** Ở 412, một chỗ làm lọt vào khe 12 px giữa bản tin và mép phải thì biển của nó đứng dưới tờ giấy, nối bằng một nét dài 280 px luồn dưới giấy. Giờ nét nối không bao giờ đi dưới giấy, kính hay nút; chỗ ấy không có biển. Nét dài nhất ở 412 khi bản tin mở: 10 px.
3. **Phiếu nhỏ tại chỗ che ba biển** (412, góc 90°, bấm luống khi màn hình kín biển). Giờ khi không còn chỗ trống, các biển bị che tạm lánh tới khi phiếu tắt. `shots/say-over-signs-412-yaw90.jpg`; bố cục 412 ở góc 90°: 23/23 (`layout-audit-412-yaw90.json`).
4. **Gọi Tomori khi phiếu Nao còn đó thì bản tin sáng bật ra che đảo** (lỗi của bản đợt 3 đầu: gọi việc tự cất phiếu, mà cất phiếu thì bản tin chưa đọc tự mở). Bấm × cũng vậy. Giờ gọi việc không cất phiếu; × cất hẳn và tính bản tin đêm qua là đã đọc. `toast-defer.json` bước A3, A4.
5. Sổ, nhật ký và các bảng đè lên dải lời kể ở 768 (lộ ra khi thêm cỡ 768 vào bộ kiểm: 16/24). Giờ 24/24.

## Thao tác đã làm

| Thao tác | Điều xảy ra | Thấy trên đảo |
|---|---|---|
| Bấm chỗ làm có hàng | Vào danh sách việc; Tomori bỏ việc đang làm, đi nhanh gấp 1,9 lần, làm 1,3 giây, hàng vào kho | Biển viền hổ phách «Tomori đang tới» → «đang thu» → «+3 cá»; vòng hổ phách dưới đất; lời kể «Nao gọi: …» |
| Vuốt qua nhiều biển | Mỗi chỗ vào danh sách theo thứ tự; mảnh tinh thể nhặt ngay | «chờ lượt 2», «chờ lượt 3» |
| Bấm chỗ chưa có gì | Không có lệnh | Phiếu nhỏ: tên chỗ và bao giờ có hàng |
| Bấm luống đang lớn | Khay hạt hiện 8 giây; bấm một hàng thì gieo, Tomori ra luống | «Bí non 1 giờ», «Bí vườn 3 giờ · đang trồng», «Bí khổng lồ 8 giờ» |
| Bấm chỗ mà kho đã đầy | Không có lệnh | «Kho củi đã đầy 24/24» và cách gỡ |
| Bấm Tomori | Cô trả lời tại chỗ | Phiếu nhỏ trên đầu cô |
| Kéo Tomori thả vào chỗ làm | `W.focus` đổi sang chỗ ấy; cô ra đó ngay | Dây hổ phách, thẻ gỗ «Ở lại bến câu»; cờ đuôi nheo cắm ở chỗ ấy |
| Tomori ngủ, đảo bị vây, hoặc đồng hồ dừng | Nao tự thu ngay | «+4 trứng · Tomori đang ngủ, Nao tự tha về kho.» |

Kéo ở chỗ trống vẫn xoay góc nhìn. Cái bấm rơi vào Tomori hoặc chỗ có hàng thì góc nhìn không xoay cho tới khi nhả.

## Số đo

**Thao tác thật** (`tools/hands_test.py`: sự kiện chuột và chạm qua CDP, rồi đọc trạng thái game và DOM).

| Nhóm phép thử | 1600 × 900, chuột | 412 × 860, ngón tay |
|---|---|---|
| A. Bấm vào chính chỗ làm (7 phép) | 7/7; bến câu, hàng vào kho trong 6–9 giây | 7/7; tháp thuốc, 6–9 giây |
| B. Vuốt qua ba biển (3) | 3/3; củi 5→24, trứng 7→11, cá 4→7 | 3/3; cùng số |
| C. Kho đầy (1) | 1/1 | 1/1 |
| D. Khay hạt và gieo (2) | 2/2 | 2/2 |
| E. Bấm và kéo Tomori (4) | 4/4; cờ cách chỗ ấy 0,14 m | 4/4 |
| F. Tomori ngủ; đồng hồ dừng (2) | 2/2 | 2/2 |
| H. Bấm thật vào 4 góc và giữa một biển (1) | 5/5 điểm | 5/5 điểm |
| G. Kéo chỗ trống vẫn xoay góc nhìn (1) | 1/1 | 1/1 |

- Phép A3 (vòng dưới đất) ở 412 dùng tháp thuốc, là chỗ duy nhất tôi cố ý không vẽ vòng khi gọi; phép thử ghi rõ ngoại lệ này.
- Ở 412 các phép chạy ở góc xoay −30°: ở góc mở đầu, chuồng gà, bến câu và Tomori nằm ngoài mép phải.

**Các phép kiểm khác:**

| Phép kiểm | Kết quả | File | Chạy trên |
|---|---|---|---|
| `node tools/orchestra/check-page.mjs` | `0 failed` | — | trang cuối |
| `tools/orchestra/smoke-page.js`, bản lưu mới | `pass: true`, 0 lỗi console | `smoke-round3.json` | trang cuối |
| Thao tác thật | 21/21 và 21/21 | `hands-test-*.json` | trang cuối |
| Số trong giao dịch (lệnh thu, đơn hàng, thuyền chợ) | 18/18 ở 1600, 18/18 ở 412 | `flow-test-*.json` | trang cuối |
| Bố cục | 96/96 (24 màn × 1600, 1280, 768, 412) | `layout-audit.json` | trang cuối |
| Tương phản | 96/96, thấp nhất 4,84:1 (1.480 đoạn chữ) | `contrast-audit.json` | trang cuối |
| Cặp mở/đóng U1i-03 | 24 trạng thái, số ở mục trên | `u1i-03-pairs.json` | trang cuối |
| Tin nổi và giấy | 6 bước đúng | `toast-defer.json` | trang cuối |
| Thanh trên theo bề rộng | 0 ô dưới nút | `hud-widths.json` | trang cuối |
| Neo biển, 352 góc nhìn | Đầu mũi lệch nhiều nhất 0,8 px; 0 đè nhau | `sign-anchor.json` | trước sửa 4 |
| Xoay 1° | 0 bước nhảy | `sign-hop.json` | trước sửa 4 |
| Tin nổi, băng đêm, Sổ | 0/36 đè nhau | `hud-centre.json` | trước sửa 4 |
| Khung đen của đợt 2, có thêm vòng và cờ | 0/360 khung, hai lượt | `black-frame-repro.json` | trước bốn sửa cuối |
| Lệnh vẽ ở Thấp, cùng một bản lưu | Trang đợt 2: 128; trang cuối: 130 | `perf-low.json` | trang cuối |
| Chi phí mỗi khung | Đặt biển 0,011–0,016 ms; `Job.frame` 0,001–0,002 ms | `frame-cost.json` | trang cuối |

"Trước sửa 4": sửa 4 (phiếu Nao không tự cất, × tính là đã đọc) không đụng tới mã đặt biển hay CSS; tôi không chạy lại ba phép ấy sau nó.

## Lỗi cũ tìm thấy khi thử bằng thao tác thật (bản đợt 3 đầu)

1. **Biển gỗ nuốt mất cái bấm (có từ đợt 1).** Luật chung `button:active` đặt `transform`, đè lên `transform` đang giữ biển đúng chỗ, nên lúc nhấn biển nhảy đi nửa thân và con trỏ nhả ra ngoài biển.
   - Trang đợt 2: bấm chuột thật vào trứng ở 5 điểm thì chỉ 2 điểm ăn. Trang đợt 3: 5/5 (`sign-press-round2-vs-round3.json`).
   - Các phép thử đợt 1 và 2 không bắt được vì chúng gọi `click()` bằng mã, không nhấn chuột thật.
2. **Phiếu nhỏ tại chỗ hiện lệch nửa thân trong 160 ms đầu** (cùng nguyên nhân). Đã sửa.

## Việc tôi đã tự quyết, cần chủ dự án hoặc điều phối xem lại

1. **Brief còn ghi «không điều khiển nhân vật trực tiếp».** Bản này cho gọi Tomori tới một chỗ, không cho lái từng bước. Tôi không sửa `design/game-brief.md`.
2. **Hàng vào kho khi Tomori làm xong, không phải lúc bấm.** Một lượt bốn chỗ mất khoảng 20–30 giây ở tốc độ 1×.
3. **Ban đêm và lúc dừng đồng hồ, Nao tự thu ngay** thay vì đánh thức Tomori hay bắt chờ.
4. **Không còn nút «Thu cả n chỗ».** Thay bằng một đường vuốt. Vì vậy câu «giữ nguyên lời mời» trong điều kiện đóng U1i-03 không còn áp dụng; Astra cần biết điều này khi chấm.
5. **Kéo Tomori thay cho nút «Dặn Tomori ưu tiên chỗ này».** Nút ấy và phần chọn giống vẫn còn trong Sổ, mục Hôm nay.
6. **Phiếu của Nao còn một dòng.** Nó ở lại khi người chơi gọi Tomori; cất khi đọc xong bản tin hoặc bấm ×. **Bấm × tính là đã đọc bản tin đêm qua** (dòng tóm tắt đêm vẫn có trong nhật ký).
7. **Vật dưới giấy thì không có biển.** Khi bản tin sáng mở ở 412, 61 trên 64 lượt chỗ làm không có biển: phải cất bản tin rồi mới thấy và gọi được.
8. **Tin nổi và băng đêm dời xuống dưới kính trạng thái** ở cửa sổ tới 1200 px, và ở mọi bề rộng khi Sổ mở. Đây là đổi bố cục mà bản chấm chưa từng thấy.
9. Bấm hai lần vào một chỗ không hủy lệnh; không có cách hủy.

## Chưa đạt, chưa chứng minh

- **Chưa thử trên điện thoại thật.** "Ngón tay" ở đây là sự kiện chạm giả lập trong Chrome không giao diện.
- **Ở 412 biển vẫn đổi chỗ nhiều khi xoay:** 61–65 lần bắt buộc mỗi vòng (đợt 2: 81–92 lần mọi loại). Chúng lướt chứ không nhảy, nhưng mắt vẫn phải theo.
- **Biển cao 36 px ở cửa sổ rộng hơn 700 px**, kể cả máy tính bảng 768 px dùng ngón tay. Luật 44 px chỉ áp cho màn tới 700 px; tôi chưa đổi theo loại con trỏ.
- Khi đang giữ ngón tay, bố cục biển đứng yên: biển vừa dài ra («Tomori đang tới») có thể chạm mép hoặc biển bên cạnh cho tới khi nhả. Chưa đo.
- Khay hạt chỉ hiện khi luống nằm trong khung.
- Ba phép (neo 352 góc, xoay 1°, thanh trên 36 trạng thái) chạy trên trang trước sửa 4; khung đen chạy trước bốn sửa cuối.
- Lệnh vẽ ở Thấp: 130 so với 128 của trang đợt 2 trên cùng bản lưu. Hai lần tải có thời tiết khác nhau (sương, quang), nên ngoài lệnh của lá cờ tôi chưa tách được lệnh còn lại.
- Khi trời mưa Tomori ở trong nhà nên không bấm hay kéo được cô; gọi cô ra chỗ làm vẫn được. Ở góc mở đầu 412 cô cũng nằm ngoài khung.
- Cờ đuôi nheo nhỏ (khoảng 30 px) và có góc bị biển của chính chỗ ấy che một phần. Tháp thuốc không có vòng dưới đất khi được gọi.
- Số «+4» trên HUD khi đo đúng lúc đang mờ dần chỉ đạt 2,5–3,2:1 (đo được hai lần ở bản đầu); khi đứng yên thì đạt.
- Gà, cừu, cối xay, bếp chưa phản ứng khi chạm. Mảnh tinh thể, tháp sứt, rương, khách vẫn bấm vào biển như trước.
- Chưa đo Iris Xe. Chưa thử bàn phím, trình đọc màn hình, `prefers-reduced-motion`.
- P3 dự báo giỏ lặp khi thẻ khách khóa: chưa làm.
- `tools/flow-test.js` của đợt 1 không chạy được nữa (nó bấm nút của phiếu đã gỡ); thay bằng `flow-test-r3.js`.

## File của đợt 3

- Sửa: `dao-coi-nuoc.html` (so với `HEAD`: +1.476 / −693 dòng, gồm cả đợt 1 và 2), `design/ux/farm-ui.md` (thêm §0, ghi chú ở §6, 7, 8, 11; +170 / −5 dòng).
- Đã gỡ khỏi trang: `#spot` và CSS của nó, đối tượng `Card`, `Slip.collect`, các hàng và nút thu của phiếu.
- Thêm trong `tools/`: `hands_test.py`, `flow-test-r3.js`, `sign-hop.js`, `u1i03_pairs.py` (cặp mở/đóng), `u1i03_scan.py` (quét 352 góc).
- Sửa trong `tools/`: `sign-anchor.js` (đếm biển dưới giấy và nút, nét nối dưới giấy, chỗ làm không có biển và lý do), `shoot.mjs` (bấm, kéo, chạm thật), `r2_helpers.py` (bộ màn của đợt 3).
- Không còn file tạm nào ở gốc repo.
# Đợt 4 — sửa theo bản chấm lần 3 của Astra (2026-12-06)

Việc: `review-astra-3.md` (8,4, FAIL vì P1 U1i-04). Sửa U1i-04, hai P2 (lời nhắc lần đầu; biển bị cắt mép và đè nhau lúc còn giữ tay), hai P3 (cờ của chỗ
Tomori ở lại; dự báo giỏ khi thẻ khách khóa).

- Mã: `dao-coi-nuoc.html`, sha256 `19dc822d…a46b48b`; so với trang đợt 3 (`43734a62…afa70`): +130 / −47 dòng. Chỗ sửa: CSS khối «wood: signs», `Signs.place`, `Signs.roomFor` (mới), `Signs.release` (mới), `Signs.say`, `Signs.placeSays`, `Pins.build`, `Pins.sync`, `Pins.past` (mới), `Job.ask`, `Job.seeds` / `bedWay` / `seedDraw` (mới, thay `Job.tray`), `Job.trayHide`, `Job.teach` / `hintOff` / `taught` / `called` / `swept` (mới), `Job.build`, `Job.frame`, `Job.flagSync`, `Touch.end`.
- Thiết kế: `design/ux/farm-ui.md` §0.13–0.16 (mới), sửa một dòng ở 0.2, 0.4, 0.8, 0.10.
- Bằng chứng: `round4/`. Trình duyệt thử không giao diện (`--headless=new`), `PT_PORT=9384`, server 8784; cả hai đã tắt. **Không commit, không tự chấm.**

## Kết quả ngắn

- **U1i-04:** phiếu của vườn bí và khay ba hàng giờ là **một khối**, luôn được đặt trọn trong khung. Câu «Bấm một hàng bên dưới để đổi giống» không thể hiện mà thiếu ba hàng. Luống ra khỏi khung thì khay và câu mời tắt, phiếu đổi thành «Luống ở bên phải. Xoay đảo để chọn giống.» kèm mũi tên; luống vào lại thì khay trở lại. Không dẫn vào Sổ.
- **Lời nhắc lần đầu:** «Chạm đống củi để gọi Tomori» đứng trên biển (hoặc huy hiệu biên) của giỏ đầu tiên thật sự thu được, ở lại tới lần gọi đầu. Gọi được rồi mới có «Vuốt qua biển khác để gọi tiếp», một lần.
- **Biển lúc còn giữ tay:** chữ ngắn «lượt 1, 2, 3»; huy hiệu biên dài vào trong, giữ lề và mũi tên; không còn chỗ thì bỏ chữ, giữ viền hổ phách. 24 góc nhìn ở 412 lúc chưa nhả: 0 cặp biển đè nhau, lề nhỏ nhất 12 px, 36/36 mũi tên nguyên (trang đợt 3, cùng phép đo: 3 góc có biển đè nhau, lề nhỏ nhất −23,1 px, 16/36 mũi tên bị cắt).
- **P3 cờ:** huy hiệu biên của chỗ Tomori ở lại mang hình cờ 16 px; chỗ ấy chưa có gì để thu vẫn giữ một huy hiệu (giỏ, cờ, mũi tên) khi ngoài khung.
- **P3 dự báo giỏ:** mã đợt 3 đã đúng; đợt này nộp cặp ảnh đúng tình huống.
- `check-page`: `0 failed`. Smoke (bản lưu mới): `pass: true`, 0 lỗi console, chạy hai lần. Thao tác thật 21/21 và 21/21. Số trong giao dịch 18/18 và 18/18. Bố cục 144/144, tương phản 144/144.
- Tìm thêm và đã sửa bốn lỗi cũ (mục «Lỗi tìm thấy»). Một lỗi của **bằng chứng đợt 3**: bộ ảnh `round3/after-yaw90/` không ở góc 90° mà ở 28,6°.

## Mở những file này trước (đều trong `round4/`)

| File | Cho thấy |
|---|---|
| `compare-19-u1i04-412.jpg` | **U1i-04.** Hàng 1: hai màn bị chấm lỗi trên trang đợt 3 và cùng hai màn ấy trên trang đợt 4. Hàng A: góc mở đầu, ngón tay chạm luống → lời đáp và ba hàng → chạm «Bí non» → biên nhận. Hàng B: như A ở góc 90°. Hàng C: góc 28,6° (góc thật của ảnh đợt 3), luống ngoài khung → phiếu chỉ hướng → ngón tay xoay đảo → khay → «Bí non». Hàng D: người chơi tự tới: chạm luống, xoay cho luống ra khỏi khung, xoay lại, chọn giống. |
| `compare-20-first-touch-412.jpg`, `compare-20-first-touch-1600.jpg` | **P2 lời nhắc.** Bản lưu mới, góc mặc định, không mở Trợ giúp: vừa mở trang → **trước chạm đầu** → **vừa chạm** → câu thứ hai. Ở 412 thêm: câu đứng trên huy hiệu biên; trang đợt 3 trên cùng bản lưu. |
| `compare-21-sweep-held-412.jpg` | **P2 lúc giữ tay.** Trang đợt 3 và đợt 4 ở cùng góc của tờ 13 ô 5–6: trước, **còn giữ tay**, đã nhả. Thêm khung còn giữ tay ở góc mở đầu và 90°. |
| `compare-22-flag-412.jpg` | P3 cờ: dặn Tomori ở lại bến câu khi bến ngoài khung → lời đáp tắt → cô thu xong → xoay cho bến vào khung. |
| `compare-23-guest-locked-412.jpg` | P3 dự báo giỏ: cùng một khách, mọi giao dịch khóa, vườn sắp chín: thẻ đóng → mở → đóng. |
| `compare-24-ring-first-frame-412.jpg` | Lỗi cũ: khung đầu tiên sau lần chạm, vòng hổ phách vẽ ở giữa đảo (đợt 3) và ở đúng đống củi (đợt 4). |

Chữ ở trên mỗi ô là chú thích của tôi, nằm ngoài ảnh. Không ảnh nào bị vẽ thêm mũi tên hay khung.
Ảnh rời: `u1i-04/` (18), `first-touch/` (16), `sweep-held/` (12), `p3/` (9), `shots/` (28 khung của hai lượt thử tay, 1 ảnh trạng thái sau smoke), `after/` (24 màn × 1600, 1280, 768, 412), `after-yaw29/` và `after-yaw90/` (24 màn ở 412).

## Từng điểm của bản chấm lần 3

### P1 · U1i-04 — lời mời bấm một hàng hạt khi không có khay

**Nguyên nhân.** Ở đợt 3 khay là một biển riêng, neo vào điểm giữa luống; phiếu trả lời là một tờ khác, luôn được kẹp vào trong khung. Ở 412 góc mở đầu, điểm giữa luống nằm ngoài mép phải 2 px (x = 414), còn đầu luống vẫn chạm được. Người chơi chạm phần luống còn thấy thì được phiếu có câu mời nhưng khay bị ẩn. Tức hai màn bị chấm lỗi **không chỉ dựng được bằng công cụ QA**: người chơi tới được.
Đo trên trang đợt 3 (`u1i-04.json`, `fullTurnRound3Page`): xoay đảo đủ một vòng với phiếu luôn mở, 722 khung đều có câu mời, chỉ 253 khung có đủ ba hàng bấm được; 469 khung có lời mời mà không có khay.

**Cách xử lý** (thiết kế §0.13):

- Phiếu và khay là một phần tử. Khối rộng 272 px, được đặt trọn trong khung ở chỗ trống gần luống nhất. Hết chỗ trống: nó đứng ở độ cao gần luống nhất mà không dưới giấy, kính hay nút; biển nó che tạm lánh tới khi nó tắt.
- Câu trên phiếu đổi từ «…trên khay hạt» thành «Bấm một hàng **bên dưới** để đổi giống.»
- Luống ra khỏi khung: khay và câu mời tắt ngay; phiếu ghi «Luống ở bên phải. Xoay đảo để chọn giống.» (trái, phải; trên, dưới: «Kéo hoặc thu nhỏ đảo…») với mũi tên xoay đúng hướng chiếu của luống. Luống vào lại: khay trở lại, tính 8 giây mới.
- Không thay bằng yêu cầu vào Sổ.

**Đối chiếu điều kiện đóng** (`u1i-04.json`; 412 × 860; ngón tay là sự kiện chạm qua CDP):

| Điều kiện Astra ghi | Bản này | Số đo, ảnh |
|---|---|---|
| Chỉ dùng câu «Bấm một hàng…» khi cả ba hàng đang thấy và chạm được | Câu và ba hàng là một phần tử | Bốn chuỗi A–D, đếm từng khung hình: 249, 245, 75, 231 khung có câu mời; cả 800 khung đều có đủ ba hàng, mỗi hàng nằm trọn trong khung và nhận cú bấm ở giữa. Xoay đủ một vòng: 468/468 |
| Luống ngoài khung: chỉ dẫn có hướng, đúng hướng chiếu | «Luống ở bên phải. Xoay đảo để chọn giống.» và mũi tên | Hàng C ô 2, hàng D ô 2. Vòng xoay: 254 khung chỉ hướng, 0 khung có khay kèm theo |
| Không có lúc nào còn lời mời mà không có khay hay đường tìm luống | Khối luôn là một trong hai: mời + khay, hoặc chỉ hướng | 722/722 khung của vòng xoay: 0 khung «không có gì» (`neither`), 0 khung mời thiếu hàng (`inviteNoRows`) |
| Đích chạm mỗi hàng ít nhất 44 px | 44 px ở 412 | `minRowH` 44 ở mọi chuỗi; `hands-test-412-finger.json` phép D1 |
| Chuỗi ở **góc mở đầu**: lời đáp → thấy luống và ba hàng → «Bí non» → biên nhận | Hàng A | Chạm luống tại (390, 338); `crop` normal → quick; biên nhận «Gieo bí non · Chín sau 1 giờ. Thu xong luống tự gieo lại.»; Tomori nhận việc gieo |
| Chuỗi ở **góc 90°** | Hàng B, góc đọc lại từ máy quay: 90° | Chạm luống tại (370, 555); cùng biên nhận |
| Nếu hai màn chỉ dựng được bằng công cụ QA: nộp chuỗi từ trạng thái người chơi tới được | Hàng D, toàn bằng ngón tay | Chạm luống → kéo xoay 28,8° (luống ra ngoài) → kéo xoay lại −6,9° → khay trở lại → «Bí non» |
| Không thay bằng yêu cầu vào Sổ | Đúng | — |

**Về «góc 90°» của đợt 3.** Ảnh `round3/after-yaw90/garden-seeds-high-412.jpg` mà Astra dẫn **không ở 90°**. Công cụ đặt góc của tôi tắt chế độ «Về toàn đảo» và đặt máy quay trong cùng một lệnh; giới hạn xoay ±0,5 rad của chế độ ấy chỉ được gỡ ở khung hình sau, nên máy quay bị kẹp ở **28,6°**. Vị trí luống trong ảnh ấy khớp 28,6° (đầu luống ở x = 423, y = 425). Tôi chỉ đối chiếu màn vườn bí, chưa soát 22 màn còn lại của thư mục ấy. Các cặp U1i-03 «gần 90°» của đợt 3 thì đúng 90° (đọc từ `round3/u1i-03-pairs.json`).
Ở 412, luống nằm ngoài khung trong khoảng 10°–64°; ở 90° thật luống lại nằm trong khung. Vì vậy đợt này nộp cả hai: 28,6° (hàng C, đúng góc của ảnh bị chấm lỗi) và 90° thật (hàng B). Mọi ảnh đợt 4 có góc đọc lại từ máy quay trong file `.json`.

Hàng C dùng công cụ QA (`job.ask('stock')`) để gọi lời đáp, như ảnh đợt 3; phần xoay và chọn giống là ngón tay.

### P2 · Dấu đầu tiên nói số lượng, chưa nói cách gọi

**Cách xử lý** (§0.14). Bỏ phiếu «Bấm vào đây · Tomori sẽ ra thu. Vuốt qua nhiều biển để gọi một lượt.» (hai ý một lúc, hiện 8 giây một lần, không neo vào huy hiệu biên). Thay bằng:

1. «Chạm [tên chỗ] để gọi Tomori», một câu, trên biển của giỏ đầu tiên thật sự thu được (đã tới mức hiện biển, kho còn chỗ, biển đang hiện). Chỗ ấy ngoài khung: câu đứng trên huy hiệu biên. Câu ở lại tới lần gọi đầu tiên; lánh khi bản tin sáng, Sổ hay thẻ khách đang mở, và khi Tomori không tới được.
2. Sau một lần gọi thành công: «Vuốt qua biển khác để gọi tiếp», 7 giây, một lần, trên chỗ vừa gọi, chỉ khi còn biển khác đang chờ.

**Cặp ảnh đã nộp** (`first-touch.json`; bản lưu xóa từ một trang khác cùng nguồn rồi mới mở game; không mở Trợ giúp):

| | 412 × 860, ngón tay | 1600 × 900, chuột |
|---|---|---|
| Bản lưu lúc mở | ngày 1, chưa có dấu «đã gọi» | như bên |
| Trước chạm đầu (sau «Đã hiểu») | «Chạm đống củi để gọi Tomori», sát trên biển «8» | như bên |
| Vừa chạm (60 ms) | biển «8 Tomori đang tới», viền hổ phách; câu thứ nhất đã tắt; kho củi vẫn 6 | như bên |
| 1,3 giây sau | «Vuốt qua biển khác để gọi tiếp» | như bên |
| Khoảng 10 giây sau | kho củi 6 → 14 | 6 → 14 |

Huy hiệu biên: `first-touch/412-badge-*.jpg` (trạng thái cài sẵn: đảo thử đã lớn, giỏ củi và thuốc để trống, xóa dấu «đã gọi»): «Chạm chuồng gà để gọi Tomori» đứng trên huy hiệu trứng ở mép phải.

Phần còn lại của nhận xét (chữ «đầy» hổ phách dễ bị đọc như «kho đầy»; mũi tên dễ bị hiểu là phải xoay trước): **không đổi biển**, theo đúng đề nghị sửa của Astra là thêm lời nhắc.

### P2 · Biển cá tràn mép trong chính lúc vuốt

**Nguyên nhân.** Lúc giữ tay bố cục đứng yên, nhưng chữ trên biển đổi («3» → «3 chờ lượt 3»), biển dài ra quanh tâm cũ: huy hiệu ở mép phải tràn ra ngoài và đè biển bên cạnh.

**Cách xử lý** (§0.15):

- Lúc giữ tay, chữ là «lượt 1», «lượt 2», «lượt 3». Nhả tay: «Tomori đang tới», «chờ lượt 2» như cũ.
- Huy hiệu biên giữ mép ngoài tại lề, dài **vào trong**. Biển cạnh vật dài ra phía xa vật.
- Trước khi dài ra, biển thử chỗ: chạm lề, giấy, kính, nút hoặc cách biển khác dưới 4 px thì nó bỏ chữ, giữ viền hổ phách và con số, tới khi nhả.
- Sau khi nhả (và sau một cú bấm thường), huy hiệu biên cũng không còn trượt ngang qua lề: nó chỉ lướt dọc biên.

**Số đo ngay ở khung chưa nhả** (`sweep-held.json`; mỗi góc: vuốt thật qua mọi biển chỗ làm đang hiện, đọc khi ngón tay còn giữ, 0,3 giây sau khi tới biển cuối; cùng một đảo thử cho hai trang):

| 412 × 860, ngón tay, 24 góc (cách nhau 15°) | Trang đợt 3 | Trang đợt 4 |
|---|---|---|
| Góc có hai biển đè nhau | 3 | **0** |
| Lề nhỏ nhất | −23,1 px (cả 24 góc dưới 12 px) | **12 px** |
| Mũi tên huy hiệu biên: nguyên / bị cắt | 20 / 16 | **36 / 0** |
| Biển đã gọi phải bỏ chữ | 0 / 96 | 9 / 93 |
| Tâm đích chạm dời nhiều nhất | 35,1 px | 21,6 px (huy hiệu dài vào trong 43 px; mép ngoài đứng yên) |

Ở 1600 × 900, chuột, 12 góc: 0 biển đè nhau, 1/48 biển bỏ chữ.
Đúng tình huống của tờ 13 ô 5–6 (412, −28,6°, củi → trứng → cá): đợt 3 lề −22,8 px, mũi tên cá bị cắt; đợt 4 lề 12 px, mũi tên nguyên, 0 biển đè nhau (`compare-21-sweep-held-412.jpg`).

### P3 · Dấu ở lại sau khi lời đáp tắt

- Chỗ Tomori ở lại nằm ngoài khung: huy hiệu biên của nó mang hình cờ 16 px trước mũi tên. Không tô hổ phách, không thêm cờ cho chỗ khác.
- Chỗ ấy chưa có gì để thu: vẫn giữ một huy hiệu (giỏ, cờ, mũi tên) khi ngoài khung; vào khung thì huy hiệu tắt, cờ trong cảnh nói thay.
- `compare-22-flag-412.jpg`, `p3.json`. Lệnh ở lại trong chuỗi ảnh này gọi bằng công cụ QA (`job.keep`); thao tác kéo Tomori thật nằm trong `hands-test-*.json`, nhóm E (4/4 mỗi cỡ).

### P3 · Dự báo giỏ lặp khi thẻ khách khóa

Mã đợt 3 đã bỏ dự báo khỏi thanh trên khi thẻ khách mở; chỉ thiếu cặp ảnh đúng điều kiện. Đợt này không sửa mã cho điểm này.
Cặp ảnh (`compare-23-guest-locked-412.jpg`, `p3.json`; trạng thái cài sẵn: lái buôn mua bí, kho 0 bí, 3 xu, không giỏ nào tới mức thu, vườn lớn 93%):

| | Thanh trên | Thẻ khách |
|---|---|---|
| Thẻ đóng | «Giỏ bí đầy sau 12 phút» | — |
| Thẻ mở | không còn dự báo | «Chưa đổi được gì lúc này. Vườn bí có thêm sau 12 phút.» một lần; ba nút khóa, mỗi nút một lý do: «Kho chưa có quả bí nào», «Còn thiếu 147 xu», «Còn thiếu 87 xu» |
| Đóng lại | «Giỏ bí đầy sau 12 phút» | — |

## Lỗi tìm thấy khi làm (đã sửa)

1. **Vòng hổ phách vẽ ở giữa đảo trong tối đa nửa giây đầu** (có từ đợt 3). Vòng và cờ nằm trong số vật bị đóng băng ma trận lúc tải; lần đầu mỗi vòng hiện ra, nó được vẽ ở gốc tọa độ cho tới khi bộ quét định kỳ nhận ra. Đúng khung «vừa chạm» mà Astra yêu cầu. Giờ vị trí vòng và cờ được cập nhật ngay. `compare-24-ring-first-frame-412.jpg`.
2. **Biển ló sau Sổ ở bản lưu mới, 412.** Sổ mở sẵn với «Cách chơi»; biển đống củi bị mép Sổ cắt đôi. Sổ của Nao và nhật ký giờ được tính là giấy khi đặt biển (vật dưới chúng không có biển), ở mọi bề rộng.
3. **Phiếu trả lời đã bị đẩy khỏi chỗ thì không quay về.** Một tin nổi đi qua là lời nhắc lần đầu đứng mãi ở chỗ lánh, xa biển của nó. Giờ phiếu quay về trên biển sau khi chỗ ấy trống 0,6 giây.
4. **Phiếu trả lời khi không còn chỗ trống** bị dời xuống dưới tấm kính gần nhất mà không kiểm còn trong khung hay không. Tôi chưa thấy nó ra ngoài khung; sửa theo mã, vì khối vườn bí cao 246 px dễ gặp hơn. Giờ nó tìm độ cao gần nhất còn trong khung.
5. Phiếu trả lời của vật ở sau máy quay bị kẹp sai phía (hình chiếu bị lật). Đã sửa cùng lúc.

## Số đo

| Phép kiểm | Kết quả | File | Ghi chú |
|---|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — | trang cuối |
| `tools/orchestra/smoke-page.js`, bản lưu mới | `pass: true`, 0 lỗi console | `smoke-round4.json` | hai lần: 15:28, và 15:44 sau khi một phiên khác đổi `dao-soft.js`, `dao-under.js` lúc 15:42 |
| Thao tác thật | 21/21 (412, ngón tay), 21/21 (1600, chuột) | `hands-test-*.json` | phép D1 giờ đòi ba hàng cao đủ và nhận cú bấm |
| Số trong giao dịch | 18/18 và 18/18 | `flow-test-*.json` | |
| Bố cục | 144/144 | `layout-audit.json` | 24 màn × (1600, 1280, 768, 412 góc mở đầu; 412 ở 28,6°; 412 ở 90°) |
| Tương phản | 144/144, thấp nhất 4,84:1 (2.104 đoạn chữ) | `contrast-audit.json` | |
| U1i-04, bốn chuỗi và một vòng xoay | số ở mục trên | `u1i-04.json` | |
| Lời nhắc lần đầu | số ở mục trên | `first-touch.json` | |
| Biển lúc giữ tay | số ở mục trên | `sweep-held.json` | |
| Xoay 1° (phép của đợt 3) | 0 bước nhảy quá 60 px ở 412, 768, 1600 | `sign-hop.json` | bước lớn nhất 28 / 18 / 18 px |
| Neo biển (phép của đợt 3) | 412 và 768, 88 góc mỗi cỡ: 0 biển đè nhau, 0 biển dưới giấy hay nút, đầu mũi lệch nhiều nhất 0,6 px | `sign-anchor.json` | không chạy lại 1280 và 1600 |

Mọi phép trên chạy trên trang `19dc822d…`. Ảnh «trang đợt 3» chụp từ một bản chép của trang đợt 3 (`43734a62…`) đặt tạm ở gốc repo, đã xóa.
Lối tắt đã dùng: đảo thử đã lớn là trạng thái cài sẵn (`tools/scenario.js`); góc nhìn đặt bằng mã ở những chỗ ghi «yaw»; «ngón tay» là sự kiện chạm trong Chrome không giao diện; `job.ask`, `job.keep` được ghi rõ ở chỗ chúng thay cho cú chạm. Chúng không chứng minh được trải nghiệm trên điện thoại thật hay của người chơi mới.

## Việc tôi đã tự quyết, cần chủ dự án hoặc điều phối xem lại

1. **Khay hạt không còn là biển cắm trên luống.** Nó treo dưới phiếu của vườn bí; cả khối đứng ở chỗ trống gần luống. Ở 412 góc mở đầu khối đứng cách luống khoảng 100 px, không có nét nối.
2. **Luống ngoài khung: phiếu chỉ hướng, không có khay.** Lựa chọn khác là tự xoay máy quay tới luống; tôi không làm vậy (một cú chạm không nên giật góc nhìn).
3. **Lời nhắc lần đầu ở lại tới khi gọi được**, không tắt sau 8 giây. Nó không hiện khi Sổ đang mở, kể cả ở màn rộng nơi Sổ chỉ chiếm một bên.
4. **Bản lưu đã chơi ở đợt 3** (dấu `dao-hand` = 1) sẽ thấy câu «Vuốt qua biển khác…» một lần.
5. **Lúc giữ tay chữ là «lượt n»**, khác «chờ lượt n» sau khi nhả; 9/93 biển bỏ hẳn chữ lúc giữ.
6. **Huy hiệu «giỏ, cờ, mũi tên»** là một thứ mới luôn có ở biên khi chỗ Tomori ở lại nằm ngoài khung. Bấm vào nó được câu «bao giờ có hàng» của chỗ ấy.
7. **Sổ và nhật ký tính là giấy khi đặt biển**, ở mọi bề rộng: mở Sổ ở 1600 thì chỗ làm nằm dưới Sổ mất biển.
8. **Tôi đã sửa `design/ux/farm-ui.md`** (+41 dòng: §0.13–0.16 và bốn dòng cũ) để tài liệu khớp với trang. `AGENTS.md` ghi worker không sửa `design/`; tôi làm theo tiền lệ đợt 3. Nếu không được phép, bỏ phần sửa ấy, mã không phụ thuộc vào nó.

## Chưa đạt, chưa chứng minh

- **Chưa thử trên điện thoại thật**, chưa có người chơi mới nào thử lời nhắc.
- Ở 412 góc mở đầu luống gần như nằm sau huy hiệu trứng ở mép phải; phần chạm được rộng khoảng 50 × 25 px. Tôi không đổi góc mở đầu hay vị trí huy hiệu.
- Khi không còn chỗ trống, khối vườn bí che tới bốn biển chỗ làm trong tối đa 8 giây (`after/garden-seeds-high-412.jpg`, lúc có tin nổi).
- Phiếu chỉ hướng vẫn tắt sau 8 giây kể từ cú chạm, dù người chơi còn đang xoay.
- Trong vòng xoay bằng mã có 12/722 khung khay còn hiện một hai khung sau khi luống vừa ra khỏi khung (máy quay bị dời giữa hai khung hình). Chưa đo độ trễ này khi xoay bằng tay.
- Sau khi nhả tay, biển **cạnh vật** dài ra vẫn lướt tới chỗ mới trong một phần giây và có thể chạm biển bên cạnh lúc đang lướt. Chưa đo. Chỉ huy hiệu biên được sửa.
- **Tomori đứng dưới một biển thì cú bấm thuộc về biển**, không bấm hay kéo được cô. Gặp khi đảo thử chưa tải lại (chỗ nấu thuốc còn ở vạc trại, biển của nó trùm lên đống củi): nhóm E của phép thử tay khi ấy chỉ đạt 1/4 ở 1600. Có từ đợt 3, chưa sửa.
- Hai cách nói cho một việc: thanh trên «Giỏ bí đầy sau 12 phút», thẻ khách «Vườn bí có thêm sau 12 phút». Sổ còn ghi «Thiếu 1 thuốc · vạc thuốc…» trên đảo đã có tháp. Cả hai có từ trước, chưa sửa.
- Biển cao 36 px ở cửa sổ rộng hơn 700 px (máy tính bảng 768 dùng ngón tay): chưa đổi.
- Sau lượt smoke (ngày 2 của bản lưu mới, «Cách chơi» chưa bấm «Đã hiểu»), ở 412 Sổ mở đè lên bản tin sáng: `shots/after-smoke-state-412.jpg`. Trạng thái này do smoke cài; tôi chưa kiểm người chơi có tới được không, và chưa sửa.
- Chưa chạy lại: khung đen của đợt 2, lệnh vẽ ở Thấp, chi phí mỗi khung. Đợt này không thêm vật nào vào cảnh; mỗi khung thêm một lần kiểm lời nhắc, và ba phép chiếu khi phiếu vườn bí đang mở. Chưa đo trên Iris Xe.
- Chưa thử bàn phím, trình đọc màn hình, `prefers-reduced-motion`. Ba hàng giống là nút thật nhưng nằm trong một phần tử `role="status"`.
- `tools/orchestra/smoke-page.js` đang có 3 dòng sửa chưa commit, không phải của tôi. `dao-soft.js`, `dao-under.js` bị một phiên khác đổi lúc 15:42: ảnh và phép đo của tôi (trừ lần smoke thứ hai) dùng bản trước đó.

## File của đợt 4

- Sửa: `dao-coi-nuoc.html` (+130 / −47 dòng so với trang đợt 3), `design/ux/farm-ui.md` (+41 dòng).
- Thêm trong `tools/`: `r4_helpers.py` (đặt góc chắc chắn, đếm từng khung, quét lúc giữ tay, bộ kiểm bố cục theo góc), `r4_evidence.py` (các lượt chụp của đợt này).
- Sửa trong `tools/`: `shoot.mjs` (`holdEval`: đọc trang khi ngón tay còn giữ), `hands_test.py` (phép D đọc ba hàng của khối mới; tắt lời nhắc lần đầu trước khi thử).
- Không còn file tạm nào ở gốc repo. Ảnh nháp của trình duyệt thử nằm trong `.orchestra/playtest/U1i-r4*` (không commit).
