# G1 — cân bằng lại nhịp kiếm và xây

Trang: `dao-coi-nuoc.html`, đặt lên trên trang M1 (sha256 `32460ab1…`). **Chưa commit.**
sha256 của trang sau G1: `dd23ee523677369bc0c0ae526bf3e636b622cb6a82548ecbf68f29e192df0747`
Dựng lại đúng từng byte: `python production/qa/evidence/G1/tools/apply_g1.py --write` (15 chỗ sửa trên trang M1).

Yêu cầu của chủ dự án: kiếm tài nguyên và xây mọi thứ đang quá dễ và quá nhanh, không có cảm giác tiến trình, «bùm một cái tôi đã có căn nhà to đùng».

## Đã đo gì trước khi sửa

Hàng hóa chỉ đến từ các giỏ chạy theo đồng hồ thật (củi 2 giờ, trứng 3 giờ, cá 4 giờ, thuốc 6 giờ, bí 1–8 giờ). Tôi không đụng vào đó: nó định ra nhịp «ghé 3–4 lần mỗi ngày» của `design/game-brief.md`. Cái sai nằm ở phía tiêu:

- **Phút đầu của một đảo mới** (`first-session.js`, bản lưu mới thật: thu hết giỏ, gửi đơn đầu, nhận quà, bán thuốc): có 54 xu và 9 củi. 5 trong 7 công trình đang mở nằm trong tầm tiền (Dựng cối nước, Dựng vườn, Dựng kho củi, Dựng chuồng gà, Cắt cỏ, trồng cây non), và số xu đó **dựng liền được ba cái** (kho củi 15 + đồng cỏ 10 + vườn 22 = 47 xu). Đảo lên cấp 2 chỉ nhờ một đơn hàng. Nếu để dành thì nhà gỗ (40 xu, 12 củi) chỉ còn thiếu 3 khúc củi, tức là có ở lần ghé sau.
- **Giá gần như phẳng.** Công trình đắt nhất 260 xu, trong khi cuối game mỗi lần ghé kiếm khoảng 220–310 xu (mô phỏng, lần ghé 31–35): tới cuối vẫn mỗi lần ghé một công trình.
- **Cấp đảo lên quá sớm**: cấp 10 (cấp cuối) ở lần ghé 15, khi mới qua nửa đường.

## Đã sửa gì

1. **Giá xu của cả 45 công trình** nhân theo cấp mở của nó: ×2 ở cấp 1–2, tăng dần tới ×4 ở cấp 10 (làm tròn số đẹp). Riêng «Dựng nhà gỗ» là mốc lớn đầu tiên nên đặt 120 xu và 16 củi (trước 40 và 12). Tổng: 3,954 → 12,415 xu.
2. **Giá củi** ×1,3, trần 16 khúc cho công trình cấp 1–2 (kho lúc đầu chứa 18) và 26 cho phần còn lại (kho đầy đủ chứa 30). Tổng: 276 → 341 khúc. Giá tinh thể giữ nguyên.
3. **Mốc điểm lên cấp**: `[0, 8, 22, 40, 62, 90, 122, 160, 205, 255]` → `[0, 14, 32, 58, 92, 137, 200, 285, 385, 500]`. Cấp 2 giờ cần công trình đầu tiên, không còn tự tới sau một đơn hàng.
4. **Đảo cũ không bị tụt cấp**: `Grow.level()` không bao giờ thấp hơn cấp đảo đã được ghi (`W.grow.lv`). Công trình đã dựng giữ nguyên; chỉ những gì chưa dựng mới theo giá mới.
5. Thêm `__dao.rules` (bảng luật `GROW`) cho công cụ thử giá.

Không đổi: sản lượng và thời gian đầy giỏ, giá đơn hạc giấy, giá thuyền chợ, quà mục tiêu, tháp và vòm, chữ trên giao diện (sổ đọc giá từ bảng nên tự hiện số mới: `ledger-build-fresh-1600.jpg`).

## Kết quả

**Phút đầu của đảo mới, sau khi sửa:** 46 xu, 9 củi, cấp 1 (lượt «trước» có hơn 8 xu vì hôm đó thuyền chợ mua thuốc giá cao, không phải do sửa). Dựng được **một** trong hai: Dựng vườn hoặc Dựng kho củi. Nhà gỗ còn thiếu 74 xu: thành thứ để dành dụm, không phải thứ bấm là có.

**Nhịp của cả chặng** (`pace.js` chạy `simStart` của chính trang: đảo mới, mỗi lần ghé gặp mọi giỏ đầy một lần, gửi đơn được thì gửi, bán phần thừa, nhận quà, dựng mọi thứ trả nổi, cấp thấp trước, rẻ trước). «Ngày» tính theo 3,5 lần ghé mỗi ngày.

| Mốc | Trước: lần ghé | Sau: lần ghé |
|---|---|---|
| Công trình đầu tiên | 2 (ngày 1) | 2 (ngày 1) |
| Dựng nhà gỗ (nhà bậc 1) | 3 (ngày 1) | 8 (ngày 3) |
| Mái hiên (bậc 2) | 6 (ngày 2) | 10 (ngày 3) |
| Tháp tầng hai (bậc 3) | 12 (ngày 4) | 32 (ngày 10) |
| Chái thảo dược (bậc 4) | 18 (ngày 6) | 55 (ngày 16) |
| Nhà phù thủy (bậc 5) | 29 (ngày 9) | 91 (ngày 26) |
| Mọi chỗ có công trình đầu | 8 (ngày 3) | 17 (ngày 5) |
| Đảo cấp 5 | 4 (ngày 2) | 7 (ngày 2) |
| Đảo cấp 10 | 15 (ngày 5) | 45 (ngày 13) |
| Xong cả 45 công trình | 29 (ngày 9) | 91 (ngày 26) |

| Số công trình đã dựng sau | 2 lần ghé | 4 lần | 7 lần | 14 lần | 28 lần | 56 lần | 84 lần |
|---|---|---|---|---|---|---|---|
| Trước | 4 | 10 | 17 | 29 | 44 | 45 | 45 |
| Sau | 2 | 6 | 9 | 17 | 27 | 36 | 43 |

Số công trình dựng mỗi lần ghé, 20 lần đầu — trước: `04243222222121211121`, sau: `02131111231001101010`.

## Bảng giá

| Chỗ | Công trình | Cấp mở | Trước | Sau |
|---|---|---|---|---|
| Nhà | Dựng nhà gỗ | 1 | 40 xu · 12 củi | 120 xu · 16 củi |
| Nhà | Mái hiên | 3 | 45 xu · 12 củi | 100 xu · 16 củi |
| Nhà | Tháp tầng hai | 5 | 140 xu · 15 củi | 360 xu · 20 củi |
| Nhà | Chái thảo dược | 7 | 180 xu · 20 củi | 550 xu · 26 củi |
| Nhà | Nhà phù thủy | 10 | 260 xu · 25 củi · 30 tinh thể | 1050 xu · 26 củi · 30 tinh thể |
| Cối nước | Dựng cối nước | 2 | 28 xu · 8 củi | 55 xu · 10 củi |
| Cối nước | Máng dẫn nước | 5 | 70 xu · 12 củi | 180 xu · 16 củi |
| Cối nước | Kè đá, đèn suối | 8 | 150 xu · 10 củi | 500 xu · 13 củi |
| Cối nước | Guồng thứ hai | 10 | 220 xu · 25 củi | 875 xu · 26 củi |
| Vườn | Dựng vườn | 1 | 22 xu · 6 củi | 45 xu · 8 củi |
| Vườn | Phân bón phép | 3 | 120 xu | 260 xu |
| Vườn | Vườn trăng | 5 | 90 xu · 6 củi | 230 xu · 8 củi |
| Vườn | Cổng vòm hoa | 8 | 160 xu · 10 củi | 525 xu · 13 củi |
| Kho củi | Dựng kho củi | 1 | 15 xu | 30 xu |
| Kho củi | Giá củi thứ hai | 3 | 50 xu | 110 xu |
| Kho củi | Xe cút kít, rìu phép | 6 | 110 xu · 10 tinh thể | 310 xu · 10 tinh thể |
| Chuồng gà | Dựng chuồng gà | 2 | 30 xu · 8 củi | 60 xu · 10 củi |
| Chuồng gà | Ổ rơm êm | 4 | 80 xu | 190 xu |
| Chuồng gà | Sân gà | 7 | 130 xu · 15 củi | 390 xu · 20 củi |
| Bến câu | Dựng cầu tàu | 2 | 32 xu · 10 củi | 65 xu · 13 củi |
| Bến câu | Cần câu bạc | 4 | 100 xu | 240 xu |
| Bến câu | Ghế câu, koi vàng | 7 | 120 xu | 360 xu |
| Bến câu | Nhà thuyền | 9 | 200 xu · 25 củi | 725 xu · 26 củi |
| Cầu | Bắc cầu ván | 3 | 26 xu · 10 củi | 55 xu · 13 củi |
| Cầu | Tay vịn sơn đỏ | 6 | 60 xu · 8 củi | 170 xu · 10 củi |
| Cầu | Cầu có mái | 9 | 150 xu · 15 củi | 550 xu · 20 củi |
| Lối đi và đèn | Kê đá lối đi | 3 | 24 xu | 55 xu |
| Lối đi và đèn | Đường đá cuội | 5 | 70 xu · 10 tinh thể | 180 xu · 10 tinh thể |
| Lối đi và đèn | Lối khắp đảo | 8 | 140 xu · 20 tinh thể | 450 xu · 20 tinh thể |
| Lối đi và đèn | Viền hoa, giỏ hoa | 10 | 180 xu | 725 xu |
| Cối xay gió | Dựng cối xay gió | 4 | 75 xu · 14 củi | 180 xu · 18 củi |
| Cối xay gió | Xay bột | 7 | 110 xu | 330 xu |
| Cối xay gió | Cờ và hoa | 10 | 170 xu | 675 xu |
| Đồng cỏ | Cắt cỏ, trồng cây non | 2 | 10 xu | 20 xu |
| Đồng cỏ | Xích đu | 5 | 45 xu · 4 củi | 120 xu · 5 củi |
| Đồng cỏ | Bàn trà | 7 | 70 xu · 6 củi | 210 xu · 8 củi |
| Đồng cỏ | Cây lớn, picnic | 9 | 100 xu | 360 xu |
| Vòng đá | Dựng đá | 4 | 30 xu · 10 tinh thể | 70 xu · 10 tinh thể |
| Vòng đá | Đủ bảy đá, sàn đài | 6 | 80 xu · 20 tinh thể | 220 xu · 20 tinh thể |
| Vòng đá | Kính viễn vọng | 9 | 130 xu | 475 xu |
| Sân trước cửa | Dây phơi, chậu thảo mộc | 3 | 32 xu | 70 xu |
| Sân trước cửa | Ấm trà, chuông gió | 6 | 60 xu | 170 xu |
| Gầm đảo | Đánh thức tinh thể | 4 | 40 tinh thể | 40 tinh thể |
| Gầm đảo | Tim đá | 6 | 80 tinh thể | 80 tinh thể |
| Gầm đảo | Gầm đảo nở | 8 | 150 tinh thể | 150 tinh thể |

## Kiểm bắt buộc (trên trang sha `dd23ee52…`, gồm cả M1)

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới (`start M1 --fresh`) | `pass: true`, 0 lỗi | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json` |

## Quyết định tự chọn (chủ dự án có thể đổi bằng vài con số)

- **Đích nhịp là của tôi**, brief không ghi: nhà gỗ ngày 2–3, mọi chỗ có công trình đầu trong tuần đầu, tòa nhà tháp khoảng ngày 10, xong hết trong tuần thứ tư. Muốn nhanh hay chậm hơn: đổi hệ số trong bảng giá rồi chạy `tools/pace.js` (nhận `levels` và `costs` đè lên luật để thử mà không sửa trang).
- Tăng giá thay vì giảm sản lượng: mỗi lần ghé vẫn thu được chừng ấy, nên lần ghé không nghèo đi; chỉ là một lần ghé đưa một thứ tới gần hơn thay vì dựng xong cả dãy.
- Giữ «Dựng nhà gỗ» mở từ cấp 1: người chơi thấy cái đích ngay từ phút đầu.

## Giới hạn, điều chưa làm

- **Đây là mô phỏng, chưa phải người chơi thật.** Con bot tiêu ngay khi đủ tiền và bán củi thừa; người biết để dành sẽ có nhà sớm hơn một hai lần ghé. Bot không mua tháp phòng thủ, người chơi thì có, nên thực tế chậm hơn một chút.
- **Đảo đang chơi của chủ dự án đã có nhà to** nên sẽ không thấy đoạn đầu mới; cần mở một đảo mới để cảm nhận.
- **Xây vẫn là tức thì**: trả tiền là công trình hiện ra. Nếu «bùm một cái» còn khó chịu sau khi giá đã cao, bước tiếp theo là cho công trình **thời gian dựng** (giàn giáo, Tomori ra làm, xong sau vài giờ thật). Đó là cơ chế mới và cần hình giàn giáo, nên tôi chưa tự làm.
- **Tua 30× vẫn lên cấp được**: mỗi ngày đảo cho 4 điểm (một đêm giữ được và một ngày sống) dù không làm gì. Tính ra ở 30× (một ngày đảo dài 32 giây) thì 500 điểm mất khoảng một giờ; tôi chưa chạy thử điều này. Giá xu vẫn chặn việc xây, nhưng cấp đảo thì không còn nói lên công sức. Chưa sửa vì đổi cách tính điểm là quyết định thiết kế.
- Khách ghé (thuyền, hạc) cũng hút xu trong mô phỏng; tôi không đổi giá của họ.
- Chưa cân lại bếp, tháp, vòm và giá tinh thể.
