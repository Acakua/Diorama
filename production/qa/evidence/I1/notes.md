# I1 — bằng chứng: giỏ theo giờ thật, thu trên đảo, dặn việc dài hạn (2026-12-02)

Kế hoạch: `production/plans/I-ghe-tham.md`. Người làm và người kiểm: Vector (sửa thẳng trang, không qua worker).
Máy thử: Chrome không giao diện, 1600×900, ANGLE D3D11 trên Intel Iris Xe (không phải GTX 1660 SUPER của chủ đảo).

## Đã kiểm gì, bằng cách nào

| # | Điều cần đúng | Cách kiểm | Kết quả |
|---|---|---|---|
| 1 | Luật giỏ (12 mục, mỗi mục có kết cục sai mà nó bắt được) | `tools/orchestra/smoke-page.js`, mục `box` | qua, `smoke-final.json` |
| 2 | Cả trang còn chạy: lịch Tomori, bố cục, 10 góc xem, hạc giấy, 4 mức hình, một ngày đêm ở 30× | cùng file, các mục còn lại | `pass: true`, 0 lỗi console |
| 3 | Đường thường của người chơi mới | chuột thật qua `playtest.mjs`: Đã hiểu → bấm dấu củi → bấm dấu thuốc → gửi đơn → nhận quà → dựng vườn → thu bí → chọn giống → đổi ưu tiên | ảnh 01–05 |
| 4 | Vắng 3 giờ rồi quay lại | `playtest.mjs away 3` (đường tải trang thật) | ảnh 06 |
| 5 | Vắng 9 giờ rồi quay lại | `playtest.mjs away 9` | ảnh 07, 08 |
| 6 | Trở ngại và gỡ: kho củi đầy | bấm dấu củi khi kho còn 12 chỗ, giỏ có 15 | thu 12, báo "Kho củi chỉ còn chỗ cho 12 khúc (18/18). Phần còn lại vẫn nằm ở đống củi." |
| 7 | Bếp theo phút thật | dặn súp và trứng chiên, `away 0.3` (18 phút) | súp xong, trứng chiên còn 6 phút |
| 8 | Tab bị ẩn 2 giờ rồi hiện lại | đặt `away.hidAt` lùi 2 giờ, phát `visibilitychange` | sang ngày mới 08:00, có tóm tắt |
| 8b | Máy ngủ 7 giờ khi trang vẫn mở | đặt `away.seen` và dấu thời gian các giỏ lùi 7 giờ | nhịp HUD kế tiếp sang ngày mới, có tóm tắt |
| 9 | Save của bản trước | `playtest.mjs with-save` với save không có `box`, có `tasks`, `pump`, `cookQ` tính bằng giờ đảo | tải được, mỗi chỗ có sẵn một đợt, hướng dẫn mới hiện lại, không lỗi |
| 10 | "Chơi lại từ đầu" | bấm thật trong Cài đặt, gõ CHƠI LẠI | đảo mới: 8 củi và 2 thuốc chờ thu, đơn đầu là đơn củi |
| 11 | Đêm đánh trên màn hình | `def.startNight()`, 6× rồi 30× | xong đêm, 0 lỗi console |
| 12 | Màn hình hẹp 412×860 | `PT_W=412 PT_H=860` | dấu xếp chồng không đè nhau, ảnh 10 |

## Số đo từ bộ thử luật (`smoke-final.json`, mục `box`)

- Nửa thời gian đầy cho nửa đợt: 1 giờ → 7,5 khúc củi của đợt 15 khúc (đang được ưu tiên).
- Đầy thì dừng: sau 100 giờ, củi 15, thuốc 2, trứng 4, cá 4,8, bí 4,8. Nếu không dừng sẽ là khoảng 50 đợt.
- Nút 30× trong 3 giây: củi +0,006, cá +0,001. Bản cũ ở 30× ra một khúc củi mỗi 0,25 giây.
- "+20%" đúng theo trung bình: mười đợt cá 4,8 con cho đúng 48 con (làm tròn xuống từng đợt sẽ chỉ được 40).
- Ưu tiên: cả đợt được ưu tiên cho 7,2 thay vì 4,8; đổi ưu tiên khi giỏ đã đầy không thêm gì.
- Bí khổng lồ: 7,9 giờ chưa thu được gì, sau 8 giờ được 8 quả; không gieo giống khác được khi luống đang chín.

## Mô phỏng 40 lần ghé (`__dao.simStart(40)`)

Mỗi lần ghé coi như mọi giỏ đã đầy đúng một đợt, người chơi nhận và gửi mọi đơn làm được, bán phần dư, dựng công trình rẻ
nhất đang mở. Đây là trần trên: người thật ghé lúc giỏ chưa đầy và không chơi tối ưu.

| Lần ghé | Xu còn | Cấp đảo | Công trình | Đơn đã gửi | Thu được |
|---|---|---|---|---|---|
| 1 | 26 | 1 | 0 | 0 | 8 wood, 2 potions |
| 2 | 13 | 3 | 4 | 2 | 6 wood, 2 potions |
| 3 | 37 | 4 | 6 | 4 | 16 wood, 2 potions, 4 stock |
| 4 | 21 | 5 | 10 | 7 | 18 wood, 2 potions, 5 stock |
| 5 | 67 | 6 | 12 | 10 | 18 wood, 2 potions, 4 eggs, 5 stock |
| 6 | 42 | 6 | 15 | 12 | 18 wood, 3 potions, 4 eggs, 4 fish, 5 stock |
| 8 | 35 | 7 | 18 | 17 | 19 wood, 2 potions, 4 eggs, 5 fish, 6 stock |
| 10 | 88 | 8 | 22 | 23 | 18 wood, 2 potions, 5 eggs, 6 fish, 7 stock |
| 12 | 99 | 9 | 26 | 29 | 18 wood, 3 potions, 5 eggs, 6 fish, 8 stock |
| 16 | 89 | 10 | 32 | 41 | 18 wood, 5 potions, 5 eggs, 6 fish, 8 stock |
| 20 | 128 | 10 | 37 | 53 | 28 wood, 5 potions, 6 eggs, 7 fish, 8 stock |
| 24 | 182 | 10 | 42 | 65 | 18 wood, 5 potions, 6 eggs, 7 fish, 8 stock |
| 28 | 944 | 10 | 43 | 81 | 18 wood, 6 potions, 6 eggs, 6 fish, 8 stock |
| 32 | 1336 | 10 | 45 | 97 | 18 wood, 5 potions, 6 eggs, 7 fish, 8 stock |
| 36 | 2254 | 10 | 45 | 112 | 18 wood, 5 potions, 6 eggs, 7 fish, 8 stock |
| 40 | 3141 | 10 | 45 | 127 | 18 wood, 5 potions, 6 eggs, 7 fish, 8 stock |

Cấp 10 ở lần ghé 15, đủ 45 công trình ở lần ghé 32. Với 3–4 lần ghé mỗi ngày đó là khoảng 8–11 ngày nếu chơi
tối ưu. Sau lần 28 xu dồn lại vì hết thứ để mua: cuối game cần thêm chỗ tiêu xu (để vòng sau).

## Lối tắt đã dùng và điều chúng chưa chứng minh

- `playtest.mjs away <giờ>` lùi dấu thời gian trong save rồi tải lại trang. Nó chứng minh đường tải trang, không chứng minh
  việc trang mở liên tục nhiều giờ.
- `box.skip(giờ)`, đặt thẳng `W.box`, `W.wood`, bậc công trình: chỉ dùng trong bộ thử luật.
- Chưa có người chơi "mắt mới" nào thử. Người kiểm biết mã.
- Chưa thử lưu đám mây trên artifact thật (trên localhost chỉ lưu tại máy).
- Chi phí thêm, đo trực tiếp trên máy thử (20.000 lần gọi mỗi hàm, đủ 5 dấu đang hiện):
  - mỗi khung: `Pins.place` 23.21 µs (khoảng 0,14% của khung 16,7 ms);
  - mỗi nhịp HUD (5 lần/giây): `Box.step` 0.46 µs, `Kitchen.step` 0.21 µs, `Box.draw` 0.34 µs, `Pins.sync` 5.59 µs, `Away.tick` 0.16 µs.
- So cả khung với bản trước (`3438a7d`), mức Vừa, `__dao.bench(60)` × 7, lấy trung vị: lúc 10:00 mới 30.44 ms / cũ 29.64 ms; lúc 07:18 mới 29.99 ms / cũ 31.91 ms. Chênh lệch nằm trong độ dao động giữa các lần đo
  (máy thử đang chạy việc khác và bị giới hạn bởi GPU tích hợp). Chưa đo trên GTX 1660 SUPER của chủ đảo.

## Ảnh

| Ảnh | Nội dung |
|---|---|
| `01-new-island-marks-and-guide.jpg` | Ván mới: hai dấu trên đảo (8 củi, 2 thuốc đầy), hướng dẫn mới trong sổ |
| `02-after-first-collect.jpg` | Sau khi bấm dấu củi: kho 14/18, còn một dấu |
| `03-wood-card.jpg` | Thẻ Đống củi: chờ bao lâu, nút thu, Tomori đang ưu tiên |
| `04-garden-built-first-batch-ripe.jpg` | Vừa dựng vườn: có sẵn một lứa chín, dấu "4 chín" |
| `05-garden-card-crops.jpg` | Thẻ Vườn bí: ba giống kèm thời gian và sản lượng |
| `06-back-after-3-hours.jpg` | Quay lại sau 3 giờ: sáng ngày 2, tóm tắt, dấu chờ thu |
| `07-back-after-9-hours.jpg` | Quay lại sau 9 giờ: tóm tắt |
| `08-marks-on-the-island-after-9-hours.jpg` | Sổ đã lùi ra: ba dấu, bí khổng lồ đã chín |
| `09-five-places-full-default-view.jpg` | Đủ năm chỗ đều đầy ở góc mặc định |
| `10-phone-width-412.jpg` | Màn hình hẹp |
