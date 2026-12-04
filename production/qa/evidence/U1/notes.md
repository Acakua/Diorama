# U1 — giao diện và bộ icon nông trại: bằng chứng đợt 2 và đợt 3 (2026-12-05)

Brief: `production/briefs/C1-U1-farm-look.md`, mục U1. Mốc "trước": `production/art/baseline-astra.md` (U1-01 … U1-07).
Bản chấm đợt 1: `production/qa/evidence/U1/review-astra-1.md` (5,1 → 7,9; ba P1 cũ đã đóng; còn một P1 mới và ba P2). Chủ dự án
giao sửa P1 mới và các P2 đó; xem bảng thứ hai bên dưới.
Người làm: Vector (Fable 5.2). Trình duyệt thử `PT_PORT=9384`, server riêng 8784. Chrome không giao diện, GTX 1660 SUPER.

**Đây vẫn là trang thử, chưa phải trang game.** Tôi không sửa `dao-coi-nuoc.html` và không commit. Mọi ảnh "SAU" chụp từ
`prototypes/u1-farm-ui/index.html`: HTML và CSS thật của bản đề xuất, đặt trên **ảnh tĩnh** của đảo, với dữ liệu mẫu.

## Đợt 3 (2026-12-05) — sửa theo `review-astra-2.md`, chờ chấm

Bản chấm đợt 2: `production/qa/evidence/U1/review-astra-2.md` (8,3, FAIL; một P1 ở tab Buôn bán, một P3 về chữ «đầy»).
Đợt này chỉ sửa hai điểm đó trong trang thử và chụp lại; phiếu thu, bố cục 412 và bộ icon không đổi thiết kế. Tôi không tự chấm,
không sửa `dao-coi-nuoc.html`, không commit. Trình duyệt thử `PT_PORT=9384`, server 8784, cả hai đã tắt sau khi chụp.
Các mục từ «Kết quả ngắn» trở xuống là của đợt 2; con số của ba phép kiểm ở đó (108/108, 72/72) đã được thay bằng bảng dưới đây.

### P1 · Sổ đã đủ 3 đơn mà «Nhận đơn» vẫn là nút mực

Nguyên nhân trong trang thử: hai lời đặt mới được dựng với `shut: ''`; chuỗi rỗng bị coi là «không khóa» nên `order()` vẽ nút mực.

Đã sửa (`prototypes/u1-farm-ui/farm-ui.js`, hàm `order()` và `orderLists()`):

- Nút «Nhận đơn» giờ lấy trạng thái từ số đơn Sổ đang giữ (`LEDGER_HOLDS = 3`), không ghi tay từng hàng.
- **3/3** (màn `ledger-trade`, 11:15): hai hàng Đài thiên văn đảo Đá và Ông lái đò Mù Sương vẫn hiện món cần và tiền thưởng; cả hai
  nút «Nhận đơn» là `disabled`, cùng kiểu với nút «Gửi hàng» đang thiếu thuốc ngay phía trên. Lý do vẫn là một câu có khóa ở đầu
  danh sách, không thêm câu thứ hai.
- **2/3** (màn mới `ledger-trade-sent`, 11:16, sau khi bấm «Gửi hàng» của Bà Sáu): hai nút trở lại kiểu mực; dòng đầu danh sách đổi
  thành «Sổ còn chỗ cho 1 đơn nữa.» và mất khóa. HUD: 462 → 477 xu «+15», trứng 7 → 4.
- Trong trang thử bấm được: «Gửi hàng» hổ phách ở 3/3 chuyển sang màn 2/3 (`tools/plans/click-through.json`).

Hai thứ tôi thêm ngoài phần sửa tối thiểu, người chấm và người điều phối có thể bảo bỏ:

1. Số «3/3» / «2/3» ở đầu mục «Đơn đang nhận» (cùng kiểu với «Kệ đồ lạ 2/20»). Màn ngày 5 vì thế cũng hiện «1/3».
2. Đơn vừa gửi để lại biên nhận tại chỗ: «+15 xu · đã gửi 3 quả trứng cho Bà Sáu» (theo luật biên nhận tại chỗ của đợt 2). Ở 2/3 nút
   hổ phách duy nhất chuyển sang «Gửi hàng» của Cô thợ rèn.

Ảnh (mở tờ này trước): **`compare-18-orders-full-pair.jpg`**

| Khung | File rời | Đo lúc chụp |
|---|---|---|
| 1600 · 3/3 | `after/ledger-trade-scrolled-1600.jpg` | hai nút «Nhận đơn» khóa, y = 529–565 và 617–653 |
| 1600 · 2/3 | `after/ledger-trade-sent-scrolled-1600.jpg` | hai nút mực, y = 519–555 và 608–644 |
| 412 · 3/3 | `after/ledger-trade-scrolled-412.jpg` | hai nút khóa, cao 44 px, y = 606–650 và 735–779 |
| 412 · 2/3 | `after/ledger-trade-sent-scrolled-412.jpg` | hai nút mực, cao 44 px, y = 596–640 và 724–768 |
| 412 · 2/3, đầu sổ | `after/ledger-trade-sent-412.jpg` | «Đơn đang nhận 2/3», biên nhận, nút hổ phách của Cô thợ rèn |

- Cả bốn ảnh cuộn dùng một lệnh: đặt khối «Hạc giấy mang tới» + hai đơn mới vào giữa thân Sổ (`tools/plans/proto-orders-pair.json`).
  Hai đơn lệch nhau 9–11 px giữa 3/3 và 2/3 vì dòng lý do dài hai dòng còn dòng «còn chỗ» dài một dòng.
- Ở 412, khi cuộn tới hai đơn mới thì đầu mục «2/3» và biên nhận nằm ngoài khung; khung thứ ba của tờ 18 chụp đầu sổ để thấy chúng.
- Khung «ĐỢT 2» trong tờ 18 cắt lại từ tờ `compare-07` cũ (lưu ở `before/r2-ledger-trade-right-1600.jpg`), vì ảnh rời của đợt 2 đã
  bị lượt chụp lại ghi đè. Nó là ảnh JPEG nén hai lần.
- Ảnh không cuộn: `after/ledger-trade-{1600,1280,412}.jpg`, `after/ledger-trade-sent-{1600,1280,412}.jpg`. Tờ `compare-07` (năm tab)
  đã dựng lại với trạng thái 3/3 mới.

### P3 · «Giỏ đã đầy» và «Kho đã đầy»

Quy ước: «giỏ» là chỗ hàng dồn lại ở từng chỗ làm (đầy thì chỗ làm dừng, mời thu); «kho» là nơi cất (đầy thì chưa cất được).
Trong thẻ, phiếu và Sổ không còn chữ «đầy» đứng một mình. Ảnh: **`compare-19-basket-or-store-full.jpg`**

| Nơi | Đợt 2 | Đợt 3 |
|---|---|---|
| Thẻ chỗ làm, giỏ đầy (`spot`) | «19 khúc củi đang chờ, giỏ đã đầy. Tomori nghỉ tay tới khi Nao thu.» | dòng tình trạng **«Giỏ đã đầy · 19 khúc củi chờ thu»** ngay trên nút hổ phách «Thu 19 khúc củi» |
| Thẻ chỗ làm, kho đầy (màn mới `spot-held`, ngày 3, 08:31) | chưa có màn này | «8 khúc củi chưa cất được. Bán hoặc dùng bớt củi thì thu tiếp được.», lý do có khóa **«Kho củi đã đầy 18/18»** ngay trên nút «Thu củi» khóa; không có nút hổ phách, «Dặn Tomori ưu tiên chỗ này» là nút mực |
| Sổ, tab Hôm nay, mục Chờ thu | «Đã đầy, dừng tới khi Nao thu.» / «Đầy sau 3 giờ 35 phút.» | «Giỏ đã đầy, dừng tới khi Nao thu.» / «Giỏ đầy sau 3 giờ 35 phút.» |
| Thẻ lái buôn khi không đổi được gì; dòng «sắp tới» của HUD ngày 5 | «Đống củi đầy sau 1 giờ 39 phút» | «Giỏ củi đầy sau 1 giờ 39 phút» |
| «Cách tính» của tab Hôm nay | «Chỗ nào đầy thì dừng…» | «Chỗ nào giỏ đầy thì dừng, chờ Nao tới thu. Kho đầy thì hàng nằm lại trong giỏ.» |
| Ghi chú cuối thẻ chỗ làm | «Mỗi đợt khoảng 20 khúc củi, đầy trong 2 giờ.» | «Mỗi giỏ khoảng 20 khúc củi, đầy trong 2 giờ.» |
| `aria-label` của biển | «…, đã đầy» / «…, kho đầy» | «…, giỏ đã đầy» / «…, kho đầy, chưa cất được» |

Giữ nguyên: huy hiệu «đầy» và chữ nhỏ «kho đầy» trên bốn biển (bản chấm dặn không kéo dài biển); phiếu của Nao ở 08:14 và 08:31
(«Kho củi đã đầy 18/18», đã được chấm ở đợt 2), thẻ `spot-held` dùng đúng câu lý do ấy. Luật một nút hổ phách: cao nhất 1 nút ở cả
114 lượt; `spot-held` và `collect-full` có 0.

### Ba phép kiểm tự động, chạy lại sau khi sửa

| Phép kiểm | Phạm vi | Kết quả |
|---|---|---|
| Bố cục (`layout-audit.json`) | 38 màn × 1600, 1280, 412 = 114 lượt, 9 luật | 114/114 đạt; chữ nhỏ nhất 13 px; nhiều nhất 1 nút hổ phách mỗi lượt |
| Tương phản (`contrast-audit.json`) | 38 màn × 1600, 412 = 76 lượt, 1160 dòng chữ | 76/76 đạt; thấp nhất 4,84:1 (chữ lý do màu đỏ gạch trên giấy, như đợt 2) |
| Icon (`icon-audit.json`) | 88 hình | 88/88 trong vùng vẽ 2..22; 88/88 ≤ 1 nét trong ở 16 px |

Điều cần biết về lần chạy này:

- 38 màn = 36 màn của đợt 2 + `ledger-trade-sent` + `spot-held`.
- **Tôi đã sửa chính bộ kiểm bố cục, hai chỗ** (`tools/layout-audit.js`, mô tả trong `tools/README.md`):
  1. Thêm luật thứ 9 `locked`: thứ đã đóng không có nút mở, nút khóa nào cũng có lý do. Trên 114 lượt nó xét 66 nút khóa: 0 nút mở
     sai chỗ, 0 nút khóa thiếu lý do. Đối chứng: dựng lại lỗi của đợt 2 ngay trong trang (bật lại hai nút, không sửa file) thì luật
     báo trượt, nêu đúng hai nút «Nhận đơn» (`locked-rule-control.json`). Luật này đọc cấu trúc trang; nó không biết Sổ chứa được
     mấy đơn, nên không thay được việc đối chiếu với luật chơi.
  2. Luật `signs`: lần chạy đầu của đợt 3 trượt 1/114 (`ledger-trade-sent@412`: biên nhận «+15 xu» trong Sổ bị tính là đè lên biển
     cá đang nằm dưới Sổ). Tôi coi biên nhận trong Sổ là một phần của Sổ, như biên nhận trong thẻ và trong phiếu đã được coi từ đợt
     2, rồi chạy lại: 114/114. Bốn biển dưới Sổ vẫn được liệt kê ở `underOpenPanel`. Đây là đổi luật kiểm, không phải đổi trang.
- Tương phản: phép kiểm này đo nhưng không đánh trượt chữ trên nút khóa (từ đợt 2 đã vậy). Số đo: «Nhận đơn» khóa và «Gửi hàng»
  khóa cùng 5,12:1 trên giấy; nút khóa thấp nhất trong các lượt là 4,97:1 («Mở», Sổ ban đêm).
- Icon: không file nào trong `assets/ui/icons/` đổi ở đợt 3 (giờ sửa cuối vẫn là 02:23 của đợt 2); con số giống đợt 2. Số đo có
  **sáu** hình mang chấm đặc bên trong (cá, gà, ổ khóa: 1; sổ: 1; ma sương, Nao: 2), trong khi ghi chú đợt 2 chỉ kể ba hình. Tôi
  chưa sửa hình nào và chưa sửa câu đó; ghi lại để người chấm biết.
- Cả ba vẫn đo **trang thử với dữ liệu mẫu**; các giới hạn ghi ở mục «Ba phép kiểm tự động» của đợt 2 còn nguyên.

### Ảnh và file đã đổi

- Chụp lại toàn bộ `after/` sau khi sửa: 41 ảnh 1600 (38 màn + 3 ảnh cuộn), 36 ảnh 412 (33 màn + 3 ảnh cuộn), 14 ảnh 1280 (11 màn
  của đợt 2 + `ledger-trade-sent`, `spot`, `spot-held`). Dựng lại 17 tờ so sánh cũ, thêm tờ 18 và 19.
- Ngoài hai điểm được giao, các màn sau có chữ đổi theo bảng P3 hoặc có thêm số ở đầu mục «Đơn đang nhận»: `spot`, `ledger-today`,
  `ledger-trade`, `ledger-shelf` (1/3), `phone-merchant`, `phone-merchant-open`; chúng nằm trong tờ 05, 06, 07, 14. Tôi không còn ảnh
  rời của đợt 2 để so từng điểm ảnh cho các màn còn lại; mã của các màn ấy không đổi.
- Trang thử: `prototypes/u1-farm-ui/farm-ui.js`, `prototypes/u1-farm-ui/farm-ui.css` (bản đợt 2 lưu ở `tools/round2-src/`).
- Thiết kế: `design/ux/farm-ui.md` (các đoạn ghi **(đợt 3)**: nút theo trạng thái của Sổ; giỏ và kho; ghi chú nhập trang).
- Công cụ: `tools/layout-audit.js`, `tools/build_compare.py`, `tools/README.md`, ba kế hoạch mới trong `tools/plans/`.
- `dao-coi-nuoc.html`: tôi không ghi vào file này. Trong lúc tôi làm nó vẫn đang được phiên khác sửa (giờ sửa đổi liên tục); lệnh
  `playtest.mjs start` chỉ mở nó một lần trong Chrome không giao diện để khởi động trình duyệt.

### Chưa chứng minh ở đợt 3

- **Vẫn là trang thử.** 3/3 và 2/3 là hai màn dựng sẵn. 477 xu, 4 trứng, «+15» là số tôi ghi theo 462 + 15 và 7 − 3; không có
  hàm gửi đơn hay nhận đơn nào của game chạy phía sau. Sức chứa 3 đơn lấy từ câu «Sổ đang nhận đủ 3 đơn» của bản đợt 2, chưa đối
  chiếu với mã game.
- Chỉ chụp đường **gửi** một đơn. Đường **bỏ** một đơn (cũng về 2/3) dùng chung `orderLists()` nhưng chưa có ảnh.
- Chưa có ảnh cho: Sổ 2/3 → nhận một đơn → nút còn lại khóa lại; giỏ đầy mà kho chỉ còn vài chỗ; nhiều giỏ đầy với vài kho đầy
  (câu hỏi 1 của đợt 2 vẫn mở).
- Nút khóa dùng thuộc tính `disabled`; chưa thử bàn phím, trình đọc màn hình, thao tác chạm. Chỉ thử Chrome không giao diện.
- Chưa chạy trong trang game, chưa đo hiệu năng: như mục «Chưa chứng minh» của đợt 2.

### Câu hỏi cho người điều phối (đã tạm chọn)

1. Giữ số «3/3» ở đầu mục «Đơn đang nhận» và biên nhận của đơn vừa gửi, hay chỉ giữ phần sửa tối thiểu (nút khóa / nút mực)?
2. Câu hỏi 2 của đợt 2 (một nút hổ phách mỗi khung nhìn): bản chấm đợt 2 đã viết «tối đa một nút hổ phách… không dùng nút vàng khi
   mọi lựa chọn đều khóa». Tôi giữ đúng như vậy; `redesign-v2.md` §5 vẫn cần chủ dự án hoặc art director sửa cho khớp.
3. Chữ «giỏ» cho mọi chỗ làm (giỏ củi, giỏ trứng, giỏ cá, vạc thuốc cũng gọi «giỏ đầy»): tôi dùng một từ cho dễ nhớ. Nếu muốn
   tên riêng cho từng chỗ (đống củi, ổ trứng, vạc) thì cần quyết trước khi nhập trang.

## Kết quả ngắn (đợt 2)

- Sáu điểm được giao (P1: U1-01, 02, 03; P2: U1-04, 05, 06) đều đã sửa trong bản thiết kế và có ảnh.
- P1 mới của bản chấm đợt 1 đã sửa: kho 13/18, chờ 13 → nút ghi **«Thu 5 khúc củi»**; sau bấm phiếu ghi **«Đã cất 5 · Còn 8 ở
  đống củi»**. Cặp ảnh trước bấm / sau bấm ở 1600 và 412: `compare-17-collect-pair.jpg`.
- Ba P2 của bản chấm đợt 1 (biển chờ thu ở màn hẹp, hai cặp icon 16 px, «Thêm» quá dài) đã sửa và có ảnh.
- Ba phép kiểm tự động đều đạt: bố cục 108/108 (36 màn × 3 cỡ), tương phản 72/72 (36 màn × 2 cỡ, 1082 dòng chữ, thấp nhất
  4,84:1), icon 88/88.
- Chưa có gì chạy trong trang game; xem mục "Chưa chứng minh".

## Ảnh so sánh (mở những file này trước)

| File | Cho thấy |
|---|---|
| `compare-17-collect-pair.jpg` | **Cặp ảnh phiếu bản chấm đợt 1 yêu cầu:** trước bấm / sau bấm ở 1600 và 412, cùng tình huống kho 13/18, đống chờ 13; thêm trường hợp kho đã đầy. |
| `compare-16-four-icons-16px.png` | Vòm, hiệu năng, xu, lõi sương ở 16 px thật trên giấy và kính, không nhãn, không phóng. |
| `compare-01-return-1600.jpg` | I3-01, quay lại đảo. Trước · sau · sau khi bấm «Thu 5 khúc củi». |
| `compare-02-merchant-1600.jpg` | I3-03, lái buôn, thiếu 32 xu, bán được 8 củi. Trước · sau · sau khi bán. |
| `compare-06-phone-412.jpg` | I3-17 và 17b ở 412 × 860: đóng, mở; thêm lúc bán được, quay lại đảo trước và sau khi bấm, hạc, chỗ làm, Sổ. |
| `after/icons-sheet.png` (bản sao: `icons-sheet.png`) | Trang icon: 16/20/24 px một màu không nhãn trên giấy và kính, có màu trên giấy, kính, gỗ, các cặp dễ lẫn, bảng tên. |
| `compare-11-curio-shelf.jpg` | I3-11, Sổ với kệ đồ lạ 2/20. |
| `compare-08-panels.jpg` | Cài đặt, điều khiển, mùa và thời tiết, **hiệu năng (bảng mở)**, nhật ký. |
| `compare-07-ledger-tabs.jpg` | Năm tab của Sổ, trước và sau. |
| `compare-09-icons-in-hud.png` | Icon cũ và mới trong dải kho và hàng nút, cỡ thật và phóng 3 lần không làm mịn. |
| `compare-10-crane-trade.jpg` | I3-09 và 10, đổi với hạc. |
| `compare-12-guest-signs.jpg` | Ba giai đoạn của biển khách; biển trên nền trời sáng và lá dày, ở Thấp và Cao, cỡ thật và phóng 2 lần. |
| `compare-13-receipts.jpg` | Biên nhận tại chỗ: thu củi, mở rương, bán củi, đổi với hạc; so với tin trên đầu + chữ bay của I3-10. |
| `compare-14-phone-more-412.jpg` | 412 px: đủ bốn biển chờ thu, «Thêm» năm hàng, «Cài đặt», hiệu năng, đêm, kệ đồ lạ. |
| `compare-15-journal-instead-of-toasts.jpg` | Ba thông báo của I3-03 thành ba dòng nhật ký ngày 4. |
| `compare-03`, `-04`, `-05` | HUD và biển trên đảo đã lớn; đêm; thẻ chỗ làm. |

Ảnh rời: `after/<màn>-1600.jpg` (36 màn và một ảnh cuộn), `after/<màn>-412.jpg` (31 màn và một ảnh cuộn), `after/<màn>-1280.jpg`
(11 màn), `before/` (không đổi so với đợt 1). Cặp phiếu: `after/return-*`, `after/collect-*`, `after/collect-full-*`.

## Từng điểm của bản chấm mốc

| Điểm | Đợt 2 đã sửa gì | Ảnh | Máy kiểm |
|---|---|---|---|
| **P1 U1-01** bốn nơi cùng đòi đọc; việc có ích nằm gần đáy; thẻ đè lời kể | Thẻ khách xếp **hàng làm được lên đầu**: «Bán khúc củi» với nút «8 củi → 16 xu» đứng trên hai món chưa mua được. Hàng khóa gọn lại, lý do một lần cạnh nút. Trong lúc giao dịch không có thông báo nào khác: lên cấp, đơn mới, lái buôn neo thành chấm ở nút Sổ và ba dòng nhật ký. Màn quay lại vẫn là một phiếu, một nút, một lối xem bản tin. Thẻ không chạm dải đồng hồ và lời kể. | 01, 02, 15 | `primary` (≤ 1 nút hổ phách), `strip` (không gì đè dải lời kể): đạt ở cả 108 lượt |
| **P1 U1-02** 412 px | Biển khách sát mép trái đứng sang phải vật: đủ hình thuyền, «Lái buôn», «còn 2 giờ», mép trái cách biên 12 px trở lên. Mở giao dịch là phiếu từ đáy cao đúng 45% (387/860 px), cuộn trong phiếu, nút đóng 44 px luôn thấy; kéo tay nắm lên 70%. Lời kể và dải tốc độ gập, đồng hồ thành nhãn nhỏ bám trên phiếu; Tomori và tâm đảo ở nửa trên. Ba hàng đều khóa (đúng số liệu I3-17b): một dòng đầu phiếu nói vì sao và bao giờ, hàng khóa bỏ mô tả. Mọi nút ở màn hẹp ≥ 44 px (đợt 1 còn nút 34–40 px). | 06, 14 | `sheet` 0,45; `targets` 44 px; `signs` cách mép 12 px; `inside`: đạt ở 36 màn 412 px |
| **P1 U1-03** icon | Giữ bộ 88 hình đã vẽ lại ở đợt 1 và sửa theo luật có máy đếm: gà, chuông, búa vào trong vùng vẽ; đơn, bản tin, nhật ký, hôm nay, sổ, Nao, trợ giúp, thông tin, cảnh báo còn ≤ 1 nét trong ở 16 px. Vẽ lại hình: hạt (nhọn, nứt, có mầm), món nấu (bát hai quai), thùng kho, lông vũ, tinh thể, **hiệu năng** (mặt đồng hồ hở, kim chéo), **lõi sương** (vòng xoáy hở). | `after/icons-sheet.png`, 09 | `icon-audit.json`: 88/88 trong vùng vẽ, 88/88 ≤ 1 nét trong; ba hình có thêm chấm đặc được ghi rõ (ma sương, Nao: hai mắt; sổ: gáy + dấu chân) |
| **P2 U1-04** Sổ như bảng danh mục | Mỗi đơn đúng ba phần: hình món + số có/cần, thưởng, nút; «Thiếu 1 thuốc · vạc có thêm sau 35 phút» một lần cạnh nút. Kệ đồ lạ: hai ô có hình trên một tấm ván, 2/20, món mới có thẻ «mới». Đầu mục Literata 17 px, nhãn tab 14 px, dòng cao 1,35. Tab chọn: mép hổ phách 3 px và chữ đậm hơn hai bậc. Sổ rộng 400–440 px. Chấm cấp bằng mực, không bằng hổ phách. | 07, 11 | `type` (không chữ < 13 px), `clip` (không chữ bị cắt): đạt |
| **P2 U1-05** kết quả giao dịch | Kết quả hiện **một lần, tại nơi vừa bấm**, trên giấy nền đặc, có hình món: «+16 xu · đã bán 8 khúc củi», «Đã nhận Lông vũ xanh · kệ đồ lạ 2/20», «Đã cất 5 · Còn 8 ở đống củi», «+10 tinh thể trong rương». Không tin trên đầu màn hình, không chữ bay. «8 củi → 16 xu» nằm trên nút; lý do khóa ở ngay hàng mua. Hổ phách chỉ cho hành động chính và chấm báo; tím chỉ cho tinh thể; thiếu/đủ luôn kèm chữ và icon khóa. | 13, 02, 10 | `contrast-audit.json`: thấp nhất 4,84:1; chữ trên nút khóa thấp nhất 4,97:1 |
| **P2 U1-06** nhãn khách | Ba giai đoạn: huy hiệu 44 px sát mép khi khách còn ngoài khung → biển trải tên khi vào hẳn → «còn 1 phút» vẫn cùng biển, không đỏ. Icon 24, tên 14, giờ 13. Mũi biển chỉ vào đỉnh buồm và đầu hạc. Đã chụp trên trời sáng và lá dày ở Thấp và Cao. | 12 | `signs` (không cắt, không đè nhau, không dưới phiếu): đạt |
| **P3 U1-07** (không được giao ở đợt này) | Đã làm vì bản chấm đợt 1 nâng lên P2: «Thêm» ở màn hẹp còn năm hàng, cài đặt lùi vào một bước. Bảng hiệu năng mở có trong 08 và 14. | 08, 14 | `targets`, `inside` |

## Các điểm còn mở trong `review-astra-1.md`

| Điểm | Đã làm | Ảnh |
|---|---|---|
| **P1 mới**: nút «Thu 13 khúc củi» khi kho 13/18 | Dòng vẫn ghi «13 khúc củi chờ thu», thêm «Kho củi còn 5 chỗ»; nút **«Thu 5 khúc củi»**. Sau bấm, ngay tại phiếu: **«Đã cất 5 · Còn 8 ở đống củi»**, dòng nhỏ «Kho củi đã đầy 18/18»; HUD 18/18 «+5»; biển đổi thành «8 · kho đầy»; không có thông báo nào khác trên màn. Khi kho đã đầy (màn `collect-full`): nút «Thu củi» khóa, lý do «Kho củi đã đầy 18/18» ngay cạnh nút, không còn nút hổ phách. Không đổi màu, không thêm toast. | **17**, 01, 06 (hàng dưới) |
| P2: biển chờ thu ở màn hẹp, nền thu mà HUD ghi xuân | Chụp ảnh nền mới của đúng đảo xuân đã lớn ở 412 × 860 (ngày và đêm). Cả bốn biển hiện, vị trí lấy từ dấu thật của game lúc chụp. | 14 |
| P2: hai cặp icon yếu ở 16 px | Chỉ sửa bốn hình này, 84 hình kia giữ nguyên. Lõi sương là vòng xoáy hở từ mép vào (xu giữ vòng kín lỗ vuông); phần xoáy bên trong là nét trong nên trên kính vẫn thấy. Hiệu năng là mặt đồng hồ hở đáy có kim chéo; vòm giữ nửa vòm rộng có một rune. Chụp bốn hình ở 16 px thật trên giấy và kính, không nhãn, không phóng. | **16**, `after/icons-sheet.png` |
| P2: «Thêm» quá dài | Năm hàng + «Cài đặt» một bước vào. | 14 |
| P3: tab chọn dễ lẫn với chấm báo | Tab thường 400, tab chọn 600, mép 3 px giữ nguyên. | 07 |
| P3: «Kho có 13» lặp hai lần | Còn một lần: «Ông mua tới 8, kho có 13.» | 02 |

## Ba phép kiểm tự động

Script và luật: `tools/README.md`. Kết quả: `layout-audit.json`, `contrast-audit.json`, `icon-audit.json`.

| Phép kiểm | Phạm vi | Kết quả |
|---|---|---|
| Bố cục | 36 màn × 1600, 1280, 412 = 108 lượt, 8 luật | 108/108 đạt |
| Tương phản | 36 màn × 1600, 412 = 72 lượt, 1082 dòng chữ | 72/72 đạt; thấp nhất 4,84:1 |
| Icon | 88 hình | 88/88 trong vùng vẽ; 88/88 ≤ 1 nét trong ở 16 px |

Những lỗi các phép kiểm này đã bắt được trong đợt 2 và đã sửa: nút dưới 44 px ở gần như mọi màn 412 px (34–40 px); «Thêm» và bảng hiệu năng đè
đồng hồ ở 412 px; thẻ chỗ làm tràn mép trái ở 412 px; biên nhận tràn mép phải; biển nằm dưới phiếu của Nao; món kho bằng 0 chỉ
còn 3,1:1 và ô chạn trống 2,7:1 vì làm mờ cả khối.

Giới hạn của chính các phép kiểm:
- Chúng đo **trang thử với dữ liệu mẫu**, không đo trang game. Mỗi màn là một trạng thái dựng sẵn.
- Luật `signs` không tính là lỗi khi biển nằm dưới một bảng người chơi tự mở (Sổ, nhật ký, bản tin, «Thêm»); các trường hợp đó
  được liệt kê trong `underOpenPanel`.
- Tương phản lấy điểm ảnh sáng/tối nhất của **ảnh nền tĩnh** dưới dòng chữ; không tính `filter: brightness(.86)` của biển gỗ
  ban đêm (tính tay: 6,9:1 và 4,9:1).
- Luật icon đếm nét theo lớp trong svg; "phân biệt được từng cặp" vẫn là việc của mắt người chấm.

## Cách chụp và lối tắt đã dùng

- **Ảnh nền** (`prototypes/u1-farm-ui/img/plate-*.jpg`) chụp từ trang thật với giao diện ẩn.
  - Đảo xuân đã lớn, ngày và đêm, 1600 và **412 (mới)**: `dao-coi-nuoc.html` của thư mục này, trạng thái dựng bằng `__dao`
    (`tools/played.js`), `setHour`, `settle`. Lúc chụp ảnh 412, file này đang có thay đổi chưa commit của phiên khác; tôi chỉ mở để chụp.
  - Đảo thu có rương, thuyền, hạc, và **bốn ảnh cận cảnh mới** (đỉnh buồm trên trời, hạc trên cỏ, Thấp và Cao): trang của worktree
    `diorama-gameplay` (chỉ đọc, server riêng cổng 8785 đã tắt), khách gọi bằng `__dao.guest.call()`, góc máy đặt bằng `setView`
    (`tools/closeup.js`).
- **Ảnh "trước"** không đổi: `before/i3-*.jpg` là bảy khung I3 chép nguyên từ `diorama-gameplay`; `before/b*.jpg` chụp trang thật ở
  đợt 1. Trong `b13`, ba dòng thông báo là chữ tôi chèn vào ba khung `.toast` có sẵn.
- **Vị trí biển** lấy từ vị trí dấu thật của game lúc chụp ảnh nền, rồi chỉnh bằng mắt cho mũi biển chạm vật. Ở bốn ảnh cận cảnh,
  vị trí đỉnh buồm và đầu hạc đo trên ảnh.
- **Số liệu mẫu** lấy từ các khung I3 (I3-01: 70 xu, củi 13/18; I3-03: 118 xu, thiếu 32; I3-17b: 1 xu, 137 tinh thể, củi 0/18)
  và từ trạng thái đã dựng. Vài con số trong sổ (mục tiêu 10/10, giá công trình, số liệu bảng hiệu năng) là ví dụ, không phải số đo.
- Trang thử chỉ có đủ hành vi để bấm qua các màn; không có luật chơi phía sau. «Thu 5», «Đã cất 5», «Còn 8» là số tôi ghi vào dữ
  liệu mẫu theo phép tính 18 − 13 = 5 và 13 − 5 = 8, không phải kết quả của `Box.collect`. Khi nhập vào trang, nhãn nút phải lấy
  `min(số chờ, chỗ trống của kho)` từ chính hàm thu hàng.

## Chưa chứng minh

- **Chưa chạy trong trang game.** Chưa có bằng chứng về: biển bám điểm 3D khi xoay hoặc đổi cỡ cửa sổ; biển tự đổi hướng khi hai
  chỗ gần nhau (trong trang thử hướng được chọn sẵn cho từng ảnh, trừ luật né phiếu của Nao là tính lúc chạy); huy hiệu sát mép
  chuyển thành biển khi khách bay vào; phiếu của Nao và nút «Thu n» với dữ liệu thật.
- **Chưa đo hiệu năng.** Giấy và gỗ bỏ `backdrop-filter` của tấm sổ nên dự kiến nhẹ hơn; phải đo trên Iris Xe sau khi nhập.
- Chưa thử trên điện thoại thật; 412 × 860 là cửa sổ Chrome thu hẹp, không có thao tác chạm. Kéo tay nắm phiếu là một lần bấm.
- Chưa thử bàn phím và trình đọc màn hình ngoài việc đặt `aria-label`, `aria-pressed`, vòng focus trong CSS.
- Chỉ thử Chrome. Firefox và Safari chưa xem. Font tải từ Google Fonts; ảnh chụp khi font đã tải.
- Ảnh nền 412 px ban đêm tối và nhiều sương hơn ảnh 1600; đó là hình game vẽ lúc chụp, tôi không chỉnh.

## Điều phát hiện trong lúc làm

- Chrome không truyền biến CSS vào nội dung `<use href="#…">` tạo sau lần vẽ đầu tiên, nên trang dùng svg nội tuyến (`farmIcon()`).
- Làm mờ cả khối (`opacity`) để nói "chưa có" kéo chữ xuống dưới 4,5:1. Luật mới: làm mờ hình, giữ chữ ở màu chữ phụ.
- `.paper button{min-height:44px}` thua các luật riêng của từng hàng; ở màn hẹp cần một luật sàn cho mọi nút (`body button`).

## Câu hỏi cho người điều phối (đã tạm chọn)

1. **Nút của phiếu Nao khi nhiều chỗ cùng chờ.** Tạm chọn: một chỗ thì «Thu n <món>» với n là số **cất được**; nhiều chỗ thì «Thu cả
   n chỗ». Trường hợp nhiều chỗ mà vài kho gần đầy chưa có ảnh và cần quyết định gameplay (thu phần vừa kho hay bỏ qua chỗ đó).
   Bản chấm đợt 1 cũng ghi đây là quyết định gameplay riêng.
2. **Một nút hổ phách mỗi khung nhìn** (không có nút hổ phách khi không làm được gì). `redesign-v2.md` §5 cho mọi «Gửi hàng» màu
   vàng; tôi theo `ui-taste.md` §1 và ý của bản chấm đợt 1. Cần chủ dự án hoặc art director chốt.
3. **Art bible §7 chỉ có kính.** Bản này thêm giấy và gỗ, icon có màu. Nếu duyệt, §7 và `ui-taste.md` §1 cần sửa (tôi không sửa).
4. **Font:** cần thêm Be Vietnam Pro 600 (trang game hiện nạp 400 và 500). Không cần 700.
5. **«Chế độ ngắm»** ở màn hẹp: tôi để ở tầng đầu của «Thêm» cạnh nhóm góc nhìn. Nếu coi nó là cài đặt thì dời vào trong.

## Việc còn lại sau khi được duyệt

Nhập vào `dao-coi-nuoc.html` theo `design/ux/farm-ui.md` mục 10, rồi chụp lại ba tình huống trên trang thật ở Thấp và Cao, chạy
lại ba phép kiểm trên trang thật, đo số khung hình trước và sau.
