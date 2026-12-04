# I3 — bằng chứng: khách và đồ lạ ghé mép đảo, chỗ tiêu xu cuối game (2026-12-04)

Brief: `production/briefs/I2-I3-gameplay.md`. Người làm và người kiểm: Vector, worktree `diorama-gameplay` (nhánh `gameplay-i2`), server 8790,
trình duyệt thử 9395. Máy thử: Chrome không giao diện 1600×900, ANGLE D3D11 trên GTX 1660 SUPER. I2 ở `production/qa/evidence/I2/`.

## Luật mới

1. **Khách ghé theo giờ thật.** Ở mép đảo bên trái (góc 186°, "bến khách") thỉnh thoảng có một vị khách. Khách ở lại 2,5–3,5 giờ thật rồi
   đi; khách kế tới sau 1,5–3 giờ. Trang mở hay tắt như nhau. Tính ra một lần ghé gặp khách khoảng 57% số lần.
2. **Ba loại khách**, ba lần đầu theo thứ tự rương → lái buôn → hạc, sau đó ngẫu nhiên (50% / 30% / 20%):
   - **Rương lạ trôi tới:** bấm dấu là mở. Bên trong có xu (15 + 5 × cấp đảo), tinh thể (8 + 2 × số đêm, tối đa 48), hoặc 15% là một món lạ.
   - **Lái buôn thuyền mây:** mua món đảo đang dư nhiều nhất (tính theo giá trị, đã trừ phần giữ cho đơn) với **giá gấp đôi** thuyền chợ,
     tối đa 8 món (thuốc 4, món nấu 3); bán **một món lạ** bằng xu; bán 2 rương tinh thể (90 xu / 25 tinh thể; 4 rương khi kệ đã đủ món của ông).
   - **Hạc đưa thư đường xa:** thư của một bạn hàng xin một ít hàng, hạc để lại **một món lạ**; nhận hàng xong hạc bay trong 90 giây.
     Khi hết món lạ của hạc thì hạc đổi 6 củi hoặc 2 thuốc lấy 20 tinh thể.
3. **Kệ đồ lạ (20 món).** Mỗi món giữ mãi và cho đảo một hiệu ứng nhỏ thuộc đúng các loại hiệu ứng công trình đang cho
   (ví dụ "Thuyền chợ nhận thêm 3 món mỗi ngày", "+5% tinh thể mỗi đêm"). 12 món mua của lái buôn (150 → 1.200 xu, tổng 7.580 xu,
   rẻ trước đắt sau), 5 món đổi với hạc, 3 món tìm trong rương. Không có tiền tệ mới.
4. **Khách bắt đầu sau khi đảo gửi ba đơn hạc giấy**, và vị đầu tiên tới sau đó 20–40 phút. Lần ghé thứ hai của người mới chỉ có bản
   tin sáng và mảnh tinh thể; khách tới sau.

## Chỗ tiêu xu cuối game

Câu hỏi mở của I1: sau khoảng 28 lần ghé xu dồn lại vì hết thứ để mua (3.036 xu ở lần 40 khi chưa có khách, mỗi lần ghé thêm khoảng 220).
`__dao.simStart(80)` giờ có khách ở 57% số lần ghé; người chơi mô phỏng bán cho lái buôn, mua món lạ khi đủ xu, mua hết rương, đổi với hạc.

| Lần ghé | Xu còn | Công trình | Kệ đồ lạ |
|---|---|---|---|
| 28 | 462 | 45 | 5 |
| 40 | 1492 | 45 | 9 |
| 60 | 1935 | 45 | 14 |
| 80 | 2204 | 45 | 16 |

- Trong 80 lần ghé: 21 lần gặp lái buôn, 17 lần hạc, 6 lần rương, 36 lần vắng khách.
  Mua đủ 12 món của lái buôn ở lần ghé 66, mua 49 rương tinh thể, bán cho lái buôn được 1608 xu.
- Xu giữ quanh 500–2.300 suốt 80 lần ghé thay vì tăng đều. **Đây là chỗ tiêu có điểm dừng:** khi kệ đã đủ món của lái buôn thì chỉ còn
  rương tinh thể (360 xu mỗi lần ông ghé), xu sẽ lại dồn chậm. Tinh thể mua về đi vào vòm và tháp (còn rất sâu: nâng hết cần khoảng 17.800 tinh thể).
- Số liệu đầy đủ: `simStart-80.json`. Đây là người chơi tối ưu với giỏ luôn đầy; người thật chậm hơn.

## Đã kiểm gì, bằng cách nào

| # | Điều cần đúng | Cách kiểm | Kết quả |
|---|---|---|---|
| 1 | Luật khách, mỗi mục có kết cục sai mà nó bắt được | `tools/orchestra/smoke-page.js`, mục `guest` (mới) | qua, `smoke-final.json` |
| 2 | Cả trang còn chạy, kể cả mục `box` (I1) và `dawn` (I2) | cùng file, đảo mới | `pass: true`, `fail: []`, `errors: 0` |
| 3 | Đường thường: gửi đủ ba đơn → vắng 1 giờ → thấy rương → mở | chuột thật qua `playtest.mjs` cho dấu và thẻ; thu hàng và gửi đơn gọi thẳng hàm (đường I1 đã chứng minh) | ảnh 01, 02 |
| 4 | Trở ngại và gỡ: lái buôn tới khi còn thiếu 32 xu | bán 8 củi cho ông (+16), `away 2` còn thiếu 4 xu, bán 5 củi cho thuyền chợ, rồi mua La bàn mây | ảnh 03–06; thuyền chợ hôm đó nhận 18 món thay cho 15 |
| 5 | Khách đi | lùi đồng hồ cho còn 12 giây, xem trên màn hình | ảnh 07a, 07c; nhật ký "Lái buôn nhổ neo…" |
| 6 | Khách đến lúc đang xem | lùi đồng hồ cho còn 3 giây | ảnh 08a–08c: thẻ báo, hạc bay vào, hạc đậu |
| 7 | Đổi với hạc | bấm dấu, bấm Đổi (8 củi) | ảnh 09, 10; kệ có Lông vũ xanh, bùa bắn nhanh hơn 5%, hạc bay sau 89 giây |
| 8 | Sổ: dòng khách và kệ đồ lạ | tab Buôn bán | ảnh 05, 11 |
| 9 | Vắng 1 giờ, 8 giờ, 2 ngày | `playtest.mjs away 1`, `away 8`, `away 48` nối nhau | `away-1h-8h-2d.json`, bảng dưới |
| 10 | Save I1 (không có `dawn`, `guest`) và save có `guest` sai kiểu | `with-save` | đều tải được; khách hỏng bị cho đi, kệ chỉ giữ món có thật |
| 11 | Mức Thấp và Cao | `perf.setQ` | ảnh 12, 13 |
| 12 | Màn hình hẹp 412×860 | `PT_W=412 PT_H=860` | ảnh 17, 17b |

### Vắng 1 giờ, 8 giờ, 2 ngày (nối nhau)

| Vắng | Khách lúc quay lại | Tóm tắt nói |
|---|---|---|
| 1 giờ | lái buôn vẫn còn, ở thêm 1 giờ 36 phút | "Lái buôn thuyền mây đang neo ở mép đảo, ở lại thêm 1 giờ 36 phút." |
| 8 giờ | lái buôn đã đi, hạc đang đợi | "Hạc đưa thư đang đợi ở mép đảo thêm 2 giờ 49 phút."; nhật ký: "Lúc Nao vắng, một chiếc thuyền mây đã ghé mép đảo rồi đi." |
| 48 giờ | 9 vị khách đã qua (lượt 3 → 12), lái buôn đang neo | "Lái buôn thuyền mây đang neo ở mép đảo, ở lại thêm 2 giờ 31 phút." |

### Số đo từ bộ thử luật (`smoke-final.json`, mục `guest`)

- Chưa đủ ba đơn: không có khách, không hẹn giờ. Đủ ba đơn: vị đầu hẹn sau 36.7 phút; ba vị đầu đúng thứ tự rương, lái buôn, hạc.
- 30 lượt liền: ở lại 2.52–3.5 giờ, cách nhau 1.54–2.96 giờ.
- Vắng 30 ngày: 138 lượt khách đã qua, trạng thái nằm ở hiện tại (nếu kẹt lại 30 ngày trước thì số lượt chỉ là 1).
- Lái buôn: xin 8 khúc củi giá 2 xu; bán 9 bị từ chối, bán 8 được 16 xu, bán thêm bị từ chối.
- Món lạ: thiếu 1 xu thì không mua được và không đổi gì; đủ thì trừ đúng 150 xu, kệ có La bàn mây, `market.room` 0 → 3; mua lần hai bị từ chối.
  Lái buôn kế tiếp mang Chuông gió bạc, không mang lại món đã có.
- Rương tinh thể: hai rương 180 xu cho 50 tinh thể, rương thứ ba bị từ chối.
- Hạc: thiếu củi thì không lấy gì; đủ thì lấy 8 củi, để lại Lông vũ xanh, 90 giây sau bay; đổi lần hai bị từ chối.
- Rương trôi: mở một lần được 25 xu, mở lần hai không có gì, rương đi ngay.
- Khách hết giờ: bán cho lái buôn bị từ chối "Lái buôn đã đi.", kho không đổi.

### Chi phí thêm (20.000 lần gọi mỗi hàm, lái buôn đang neo)

- Mỗi khung: `Guest.frame` 0,72 µs; `Marks.place` 1,7 µs với một dấu. Mỗi nhịp 0,2 giây: `Guest.sync` 1,5 µs, `Guest.step` 0,19 µs.
- `Grow.sum` có thêm kệ đồ lạ: 0,9 µs mỗi lần tính lại (chỉ tính lại khi có công trình hoặc món mới).
- Lượt vẽ, tính theo cách dựng chứ chưa đếm bằng `drawReport`: thuyền và rương mỗi thứ là một lưới với một vật liệu màu theo đỉnh, không đổ bóng
  (thuyền 1.318 tam giác); hạc là ba lưới (thân và hai cánh của hạc giấy có sẵn). Không có khách thì không vẽ gì thêm. Hình chỉ được tạo lần đầu
  loại khách đó tới, nên lúc tải trang không tốn gì.
- Chưa đo cả khung trên Iris Xe.

## Trong mã (`dao-coi-nuoc.html`)

Khối mới, ngay sau khối `Dawn`: `GUEST_STAY`, `GUEST_GAP`, `CURIO`, `CHEST`, `KIND`, `Guest` (`clean`, `s`, `begun`, `here`, `fx`, `step`, `arrive`,
`leave`, luật `sell`, `buy`, `chest`, `trade`, `unpack`; màn hình `doSell`, `doBuy`, `doChest`, `doTrade`, `doOpen`, `build`, `make`, `show`, `fill`,
`sync`, `frame`; `simVisit`, `skip`, `call`, `state`). CSS `#guest`, thẻ `<div id="guest">`, mục "Khách ghé đảo" và "Kệ đồ lạ" trong tab Buôn bán.

Dòng cũ có sửa thêm so với I2: `Grow.sum` (một dòng chèn `Guest.fx(s)`), `Box.skip` (lùi cả đồng hồ khách), `Away.show` (một dòng về khách),
`simStart` (gọi `Guest.simVisit`, thêm cột `guest`, `shelf`).

**Sau I3 đã gom lại cho dễ gộp với B10:** vòng khung chỉ có **một dòng chèn** (`Marks.frame(dt)` sau `Pins.place()`), danh sách dựng chỉ có
**một dòng chèn** (`own('Dawn.build')…own('Guest.build')…` trước `Cloud.boot()`); dòng HUD, dòng `own(...)` dài và dòng `Object.assign(window.__dao…)`
cũ không còn bị sửa. Tổng cộng 17 dòng cũ đổi, đều là luật chơi (`Def`, `Away`, `Status`, `Box.skip`, `simStart`, một câu hướng dẫn).

Trạng thái lưu dưới khóa `guest` qua `W._extra`; `saveW`, `loadW` không đổi. Ngoài trang: `smoke-page.js` (mục `guest`), `playtest.mjs`
(`away` lùi cả `guest.from/till/next`).

## Hình dựng bằng code, để vòng đồ họa sau làm đẹp

- **Thuyền mây:** thân nửa cầu dẹt, sàn, cột, buồm tam giác, cờ, hai thùng hàng, đèn, năm cụm mây; gộp một lưới, màu theo đỉnh (ảnh 14).
- **Rương lạ:** hộp, nắp nửa trụ, hai đai, khóa, ba cụm mây; gộp một lưới (ảnh 16).
- **Hạc đưa thư:** bản sao hạc giấy có sẵn (`Crit.mail`), phóng 3,4 lần, nhuộm xanh nhạt; chưa có lá thư trong mỏ (ảnh 15).
- **Ba biểu tượng** trên dấu (thuyền, thư, rương): SVG nét 1,6 cùng kiểu biểu tượng kho.
- Khách lướt vào và ra trong khoảng 5 giây theo đường thẳng; chưa có hoạt cảnh riêng. Lái buôn chưa có hình người trên thuyền.

## Đổi so với I2

- Hai ô mảnh tinh thể dời từ 160° và 190° sang 148° và 163° để nhường mép trái cho bến khách (ảnh `I2/14-final-shard-slots-after-I3.jpg`).
- Dấu ở sát mép màn hình được giữ trọn trong khung (`Marks.place` kẹp ngang 84 px).

## Việc thấy thêm, không phải của I2/I3

- **Ô đen trong khung hình khi trời mưa và camera sát mép trái đảo.** Tái hiện: `__dao.W.wxWant='rain'`, tải lại trang,
  `__dao.setView([-24,6,6],[-15.2,1.6,-1.6])`: khoảng 29% khung hình (góc trên phải) đen. Có ở đúng commit gốc `3ea25ea` (đã mở bản gốc
  qua cùng server để so), không có khi trời nắng. Báo cho vòng đồ họa.

## Lối tắt đã dùng và điều chúng chưa chứng minh

- `playtest.mjs away <giờ>` lùi dấu thời gian rồi tải lại trang; `guest.skip` lùi đồng hồ khách để xem lúc đến và lúc đi.
- Trong chuỗi ảnh 01–11, thu hàng, nhặt mảnh và nhận, gửi đơn làm bằng lời gọi hàm (`box.collect`, `dawn.pick`, `orders.accept/send`);
  mọi thao tác với khách (bấm dấu, mở thẻ, Bán, Mua, Đổi, Bán 5 ở thuyền chợ) là chuột thật.
- Ảnh 12–17 gọi khách bằng `guest.call(...)`. Ảnh 02, 04, 06, 10 kéo dài hoạt cảnh chữ bay để chụp kịp.
- Ảnh 09 chụp trước khi lọc người gửi thư theo bạn hàng đảo đã có ("Tiệm bánh đảo Cối" là bạn hàng mở sau); giờ thư chỉ đến từ bạn hàng đã mở.
- Ảnh 05 chụp trước khi sửa câu mời bấm dấu của hạc sau khi hạc đã nhận hàng.
- Chưa có người chơi mắt mới; người kiểm biết mã. Chưa thử lưu đám mây trên artifact thật. Chưa chơi thật nhiều ngày: nhịp 57% là số tính và số mô phỏng.

## Ảnh

| Ảnh | Nội dung |
|---|---|
| `01-…` | Quay lại sau 1 giờ: tóm tắt có dòng về rương lạ, rương cưỡi mây ở mép trái |
| `02-…` | Vừa mở rương: "+10 tinh thể", rương trôi đi |
| `03-…` | Thẻ lái buôn: La bàn mây 150 xu, còn thiếu 32 xu; bán củi giá gấp đôi; rương tinh thể |
| `04-…` | Bán 8 khúc củi cho lái buôn |
| `05-…` | Sổ, tab Buôn bán: dòng "Khách ghé đảo" |
| `06-…` | Mua La bàn mây: thẻ báo "Kệ đồ lạ có thêm La bàn mây…" |
| `07a-…`, `07c-…` | Lái buôn còn 1 phút; lái buôn đã đi, thẻ báo |
| `08a-…` – `08c-…` | Hạc đưa thư tới lúc đang xem: thẻ báo, hạc bay vào, hạc đậu |
| `09-…`, `10-…` | Thẻ của hạc; đổi 8 củi lấy Lông vũ xanh |
| `11-…` | Kệ đồ lạ 2/20 trong sổ |
| `12-…`, `13-…` | Mức Thấp và mức Cao, lái buôn đang neo |
| `14-…` – `16-…` | Thuyền mây, hạc, rương nhìn gần |
| `17-…`, `17b-…` | Màn hình hẹp: dấu và thẻ lái buôn |
