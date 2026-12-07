# M1 — máy quay, Tomori trong khung hình, hiệu năng

Trang: `dao-coi-nuoc.html`, nền là commit `6d577af` (sha256 `669322b0…5acfb8cd1`). **Chưa commit.**
sha256 của trang sau M1: `32460ab1805e2d44ad6ebe05c4e191a68004a04de0135e8575ab0f9ec04c8902`
Dựng lại đúng từng byte: `python production/qa/evidence/M1/tools/apply_m1.py --write` (16 chỗ sửa, +162 / −24 dòng).
Việc được giao: `production/plans/Fable-camera-hieu-nang.md` (tôi thấy file này giữa chừng và làm theo nó vì nó nói rõ hơn đúng yêu cầu của chủ dự án).

Đây là ghi nhận và số đo, không phải điểm mỹ thuật.

## Kết luận ngắn

| Việc | Kết quả |
|---|---|
| Bỏ khóa góc nhìn đảo | Xong. Xoay 360° bằng chuột và bằng ngón tay ngay từ lúc mở, nhìn được từ đỉnh (góc 0) tới đáy đảo (góc π). |
| Làm lại các góc máy | Xong: «Góc phim», «Đi theo Tomori», lời chào lúc mở, «Về toàn đảo». Mọi khung trong các đoạn thử đều thấy Tomori. |
| Tomori nổi bật hơn | Bằng máy quay và cách chọn nền, không thêm hào quang, không đổi ánh sáng. Còn chỗ yếu, ghi ở cuối. |
| Nhanh gấp 10 lần | **Không đạt.** Toàn khung nhanh hơn ×1,13 đến ×1,28 ban ngày, ×1,00 ban đêm (máy bàn, không phải Iris Xe). Hình giống hệt theo phép so điểm ảnh. |

## 1. Máy quay

**Bỏ khóa.** Xóa `applyAnchor` và giới hạn ±0,5 rad quanh góc mở. «Về toàn đảo» (`bAnchor`, `mAnchor`) đưa máy về bố cục mở đầu **một lần** rồi để tự do. Thoát «Đi theo Tomori» hoặc tắt «Góc phim» thì máy lùi ra toàn đảo **từ đúng phía người chơi đang nhìn** (`Cam.out()`), không kéo về hướng cũ.

Số đo (`numbers.json` → `free_view`):

| Phép thử | 1600 chuột | 412 ngón tay |
|---|---|---|
| Sáu lần kéo ngang liên tiếp từ lúc mở | 1,27–1,38 rad mỗi lần, tổng 8,1 rad (hơn một vòng) | 1,20–1,29 rad mỗi lần khi ngón tay đặt lên nền trống |
| Kéo dọc | góc cực 0,000 (từ đỉnh) tới 3,142 (từ đáy, máy ở y = −55) | 0,000 tới 3,142 (y = −117) |
| Thoát «Đi theo» sau khi tự xoay | hướng giữ nguyên (−2,132 → −2,132), về cách đảo 57 m | giữ nguyên (+0,187 → +0,187) |
| Tắt «Góc phim» sau khi tự xoay | giữ nguyên (+0,570 → +0,570) | — |
| «Về toàn đảo» rồi kéo, chờ 6 giây | về −0,732 một lần; sau khi kéo đứng yên ở góc mới (−2,093) | như vậy (−2,014) |

Hai điều thấy khi thử trên màn hẹp:
- Một cú vuốt **bắt đầu trên một tấm biển** không xoay đảo: đó là cử chỉ quét việc của U1i, tôi giữ nguyên. Ở 412 px biển khá dày nên phải đặt ngón tay lên nền trống.
- Vuốt ngang trên thanh công cụ làm Chrome (giả lập chạm) quay lại trang trước, tức là nạp lại game. Đã thêm `overscroll-behavior:none` cho `html,body`; thử lại ba lần, trang không nạp lại nữa.

**«Góc phim»** (`Cam.film`): cắt cảnh giữa các góc soạn sẵn theo việc cô đang làm (đứng làm: trung, cận, thấp, nghiêng, qua vai, rộng, cao; đang đi: dẫn trước, bên hông, theo sau, rộng; bay; trong nhà), mỗi góc trôi rất chậm. Chỗ đặt máy lấy theo **xương đầu của model** nên đúng cả khi cô ngồi câu. Một góc chỉ được chọn khi từ đó thấy đầu và ngực cô:
- bản đồ vật cản 128×128 ô (điểm thấp nhất và cao nhất của mọi vật đặc trên mỗi ô) và bản đồ ngọn cỏ, lau;
- đường nhìn tới đầu và ngực không bị vật, mặt đất, cỏ hay lau chắn (`see`, `veil`); ống kính không nằm trong vật;
- cộng điểm khi **phía sau đầu cô trống** trong 9 m (trời, biển, đất) để vành mũ không chìm vào tán cây hay tường (`open`);
- góc nhìn từ phía trước hoặc bên bị chắn thì thử **nâng máy** 0,6 / 1,2 / 1,8 m và lùi ra tương ứng trước khi bỏ (`fit`); góc qua vai bị trừ điểm vì không thấy mặt;
- màn dọc: góc gần lùi ra tới ×1,7 để vành mũ và tay còn trong khung; nếu không có chỗ lùi thì dùng khoảng cách gốc; bỏ góc qua vai;
- cắt sớm khi cô khuất 1 giây (góc đi cùng) hoặc 1,5 giây (góc đứng), khi ống kính lọt vào tán cây hay tường, và khi cô đổi giữa đi và đứng.

**«Đi theo Tomori»** (`Cam.beside`, `Cam.keep`): lướt tới góc ba phần tư từ phía thấy mặt cô (6 m; gần hơn, 4,4 rồi 3,2 m, khi không chỗ nào ở 6 m thấy cô, ví dụ giữa đám lau quanh ao). Điểm nhìn là ngực cô theo xương đầu, nên khi cô ngồi trên cầu gỗ khung hình vẫn đặt vào cô. Khi có vật đứng chắn 0,8 giây, hoặc cô dừng ở chỗ mới, máy vòng sang phía khác (đi vòng quanh cô, không xuyên qua cô). Người chơi tự xoay thì máy để yên 8 giây, và sau đó chỉ đổi phía khi cô thật sự khuất.

**Lời chào.** Khi model nạp xong và chưa ai chạm gì: máy lướt vào Tomori, giữ 1,6 giây, rồi lùi về toàn đảo. Chạm bất kỳ thì dừng ngay; nếu cú chạm là một cú xoay nhanh thì giữ hướng vừa xoay. Bỏ qua khi cô ở trong nhà, khi đang ở góc nhìn khác, và khi máy đặt `prefers-reduced-motion`.

Ảnh (đều 1600×900 hoặc 412×860, HUD bật, đảo đã xây hết):

![Trước và sau](cameras-before-after.jpg)

- `garden-1600.jpg`, `dock-1600.jpg`: tưới vườn và câu cá, 8 khung «Góc phim» cách nhau 2,4 giây rồi 2 khung «Đi theo».
- `garden-dock-412.jpg`: hai cảnh đó trên màn hẹp, ngón tay.
- `walk-garden-to-dock-1600.jpg`, `walk-garden-to-dock-film.webp`, `walk-garden-to-dock-follow.webp`, `walk-follow-412.jpg`: đoạn đi từ vườn ra bến, 14 khung cách nhau 1,5 giây.
- `greeting-1600.jpg`: những giây đầu của một lần mở.
- `from-below-412.jpg`: nhìn từ đáy đảo.

Trong các tờ ảnh trên, khung nào cũng thấy Tomori (đầu và thân). Ở vườn có góc thấy mặt, hai tay, bình tưới và vòng phép; ở bến thấy mặt, tay, cần câu và giỏ.

## 2. Hiệu năng

Hai thay đổi, cả hai giữ nguyên hình:

1. **Trời vẽ sau cùng** trong các vật đục, ở mặt xa (`skyLate`, `renderOrder` 1000). Trước đây trời được tô lên cả khung rồi bị đảo vẽ đè.
2. **`Lean`**: (a) material dùng chung giữa lưới thường và lưới nhân bản được tách thành «bí danh» (một `Proxy` đọc và ghi vào material gốc, id riêng), nên three.js thôi tra lại chương trình mỗi lần đổi vật; (b) năm đèn điểm bị bỏ khỏi phép chiếu sáng khi cả năm đang tắt (ban ngày). Bộ chương trình «không đèn điểm» được biên dịch dần sau khi tải, rồi mới chuyển.

**Hình có đổi không** (`identity.js`: vẽ cùng một trạng thái hai cách vào bộ đệm số thực, so từng giá trị): trưa, mức Thấp và Cao, 1.555.200 giá trị mỗi lần — đèn điểm có/không: lệch lớn nhất 0,000002, **0 giá trị vượt 1/255**; trời trước/sau: lệch lớn nhất 0, 0 giá trị vượt 1/255. Chạy lại trên trang cuối (`numbers.json` → `identity_noon`).

**Số đếm** (đảo đã xây hết, trưa, 1080p; đếm nên không phụ thuộc máy):

| | Thấp trước | Thấp sau | Cao trước | Cao sau |
|---|---|---|---|---|
| Lời gọi WebGL mỗi khung | 1.739 | 1.561 (−10%) | 1.868 | 1.829 (−2%) |
| Trong đó gửi uniform | 867 | 678 (−22%) | 777 | 726 (−7%) |
| Lần tra lại chương trình | 16 | 2 | 18 | 2 |
| Điểm ảnh được tô mỗi pixel | 1,629 | 1,236 (−24%) | 1,762 | 1,353 (−23%) |
| Đèn điểm trong phép chiếu sáng | 5 | 0 | 5 | 0 |
| Lượt vẽ cảnh / material / chương trình | 116 / 90 / 59 | 117 / 96 / 59 | 120 / 90 / 60 | 120 / 97 / 60 |
| Tam giác | 298.747 | 298.747 | 689.782 | 689.782 |

**Chi phí mỗi khung** (`perf-scene.js`, 1080p, ba lượt xen kẽ thứ tự, mỗi lượt 150 khung sau 40 khung làm nóng; khung vẽ liên tiếp, **không chờ VSync**; GPU là tổng các truy vấn thời gian của trang, JS là số của chính trang cho logic và lệnh vẽ). Ba trang: `trước` = 6d577af; `đối chứng` = trang cuối với đúng máy quay mới nhưng gỡ hai tối ưu (`stage/page-control.html`); `sau` = trang cuối. Máy quay đặt bằng số, giống nhau ở cả ba trang. Số là trung vị của ba lượt; ms.

| Mức · cảnh | Trang | GPU trung vị | GPU p95 | JS trung vị | JS p95 | GPU + JS | Lượt vẽ · tam giác |
|---|---|---|---|---|---|---|---|
| Thấp · toàn đảo 12h | trước | 4.01 | 8.97 | 4.40 | 5.60 | 8.41 | 119 · 307.247 |
| Thấp · toàn đảo 12h | đối chứng | 4.20 | 9.39 | 5.30 | 7.80 | 9.50 | 119 · 307.247 |
| Thấp · toàn đảo 12h | sau | 3.04 | 6.72 | 4.40 | 5.40 | 7.44 | 119 · 307.247 |
| Thấp · theo Tomori ở vườn | trước | 3.77 | 8.26 | 4.20 | 5.40 | 7.97 | 105 · 371.685 |
| Thấp · theo Tomori ở vườn | đối chứng | 3.93 | 8.91 | 4.90 | 6.20 | 8.83 | 105 · 371.685 |
| Thấp · theo Tomori ở vườn | sau | 2.85 | 6.21 | 4.40 | 5.20 | 7.25 | 105 · 372.048 |
| Thấp · toàn đảo 22h | trước | 4.27 | 9.44 | 4.30 | 5.70 | 8.57 | 116 · 303.311 |
| Thấp · toàn đảo 22h | đối chứng | 4.09 | 9.85 | 5.00 | 6.90 | 9.09 | 116 · 303.311 |
| Thấp · toàn đảo 22h | sau | 4.02 | 9.95 | 4.70 | 6.20 | 8.72 | 116 · 303.311 |
| Cao · toàn đảo 12h | trước | 8.09 | 15.80 | 5.10 | 7.20 | 13.19 | 197 · 927.026 |
| Cao · toàn đảo 12h | đối chứng | 8.00 | 15.90 | 5.50 | 7.60 | 13.50 | 197 · 927.026 |
| Cao · toàn đảo 12h | sau | 6.54 | 14.27 | 5.10 | 7.20 | 11.64 | 197 · 927.041 |
| Cao · theo Tomori ở vườn | trước | 7.18 | 14.54 | 4.80 | 6.70 | 11.98 | 182 · 1.087.716 |
| Cao · theo Tomori ở vườn | đối chứng | 7.24 | 14.72 | 5.20 | 7.10 | 12.44 | 182 · 1.087.716 |
| Cao · theo Tomori ở vườn | sau | 5.80 | 12.61 | 4.80 | 6.40 | 10.60 | 172 · 1.079.264 |
| Cao · toàn đảo 22h | trước | 8.14 | 14.89 | 4.70 | 7.00 | 12.84 | 190 · 921.246 |
| Cao · toàn đảo 22h | đối chứng | 8.15 | 16.86 | 5.20 | 7.40 | 13.35 | 135 · 693.804 |
| Cao · toàn đảo 22h | sau | 8.10 | 15.94 | 5.20 | 7.00 | 13.30 | 135 · 693.804 |

Hệ số toàn khung (GPU + JS), đối chứng ÷ sau:

| Cảnh | Thấp | Cao |
|---|---|---|
| toàn đảo 12h | ×1,28 | ×1,16 |
| theo Tomori ở vườn | ×1,22 | ×1,17 |
| toàn đảo 22h | ×1,04 | ×1,00 |

Đọc bảng này thế nào:
- Máy thử là **máy bàn đang chạy chương trình khác**, không phải Dell Precision 3560 / Iris Xe. Tôi không suy ra số của Iris Xe từ đây. p95 cao gấp đôi trung vị là do máy bận, có ở cả ba trang.
- Ban ngày GPU giảm 18–28%; JS không đổi trong mức nhiễu. Ban đêm không lợi gì: đèn điểm đang sáng nên vẫn phải tính, và phần trời bị che vốn rẻ.
- Số «lượt vẽ» dao động giữa các lượt (137 ↔ 197 ở mức Cao) vì bóng đổ được vẽ lại theo nhịp riêng của trang; ba trang cùng dao động như nhau.
- Trong khoảng 10 giây sau khi tải hoặc đổi mức chất lượng, trang `sau` biên dịch bộ chương trình thứ hai (đo được 11,4–11,7 giây chờ trước khi đo); trong lúc đó JS mỗi khung cao hơn 5–40%.

**Vì sao không có 10 lần.** Một khung của đảo đã xây gồm khoảng 116 lượt vẽ, 96 material, 59 chương trình; không lượt nào chiếm phần lớn. Phía JS, ba phần tư là three.js dựng lệnh vẽ (đặt chương trình, gửi uniform, cập nhật ma trận cho 833 vật), logic game chỉ khoảng 1,5 ms. Phía GPU, mỗi pixel đã chỉ được tô 1,24–1,35 lần sau M1, nên phần còn lại là giá của chính shader PBR có bóng đổ. Muốn nhanh thêm vài lần phải đổi thứ tạo ra hình: gộp material về vài shader chung, nướng ánh sáng tĩnh, giảm số đèn động. Việc đó thuộc đợt ánh sáng và không khí; làm ở đây thì hình sẽ đổi.

## 3. Kiểm bắt buộc

Chạy trên trang sha `5068a118…1446a4` (trước hai sửa nhỏ cuối, đều chỉ ở máy quay: bỏ góc qua vai trên màn dọc, và `Cam.keep` coi ống kính nằm trong vật là khuất):

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` (cả trên trang cuối) | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới (`start M1 --fresh`) | `pass: true`, 0 lỗi | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json` |

Chưa chạy lại bảng vùng chạm và bảng biển 24 góc của D2 (mã biển không đổi). Bộ kiểm đầy đủ được chạy lại lần nữa sau đợt cân bằng lối chơi, trên trang cuối cùng (xem `production/qa/evidence/G1/notes.md`).

## 4. Quyết định tự chọn

- Lời chào lúc mở (không ai yêu cầu đúng như vậy): cách rẻ nhất để lần mở nào cũng bắt đầu bằng Tomori mà vẫn giữ toàn cảnh.
- «Góc phim» cắt cảnh thay vì lướt giữa các góc: lướt qua vườn và nhà thì ống kính xuyên vật.
- Thoát «Đi theo» và «Góc phim» giữ hướng đang nhìn; chỉ «Về toàn đảo» mới về bố cục mở đầu.
- Người chơi tự xoay khi đang «Đi theo» thì máy nhường (8 giây, và sau đó chỉ can thiệp khi cô khuất).
- `overscroll-behavior:none`: ngoài đề bài, một dòng CSS, vì cú vuốt xoay đảo có thể nạp lại trang.
- `Cam.view()` thêm cho công cụ đọc góc nhìn (`__dao.cam.view()`).

## 5. Chỗ còn yếu, đường tắt

- **Chưa đo trên Iris Xe.** Cần chủ dự án mở bảng Hiệu năng trên laptop, bấm «Đo», gửi lại các dòng số, ở trang trước và trang sau.
- Mọi số ms ở trên lấy lúc máy bận; chỉ số đếm và phép so điểm ảnh là không phụ thuộc máy.
- Góc «cao» và «rộng» vẫn cho Tomori nhỏ trong khung (xem `garden-1600.jpg` khung 00–03). Chúng bị trừ điểm nên ít khi được chọn, nhưng vẫn có.
- Ở bến, chỉ góc «cận» từ phía trước qua được đám lau, nên «Góc phim» ở đó lặp một kiểu góc (đổi bên trái, phải).
- Màn dọc ở bến: không có chỗ lùi, góc cận cắt mất vành mũ hai bên (`garden-dock-412.jpg`, hàng trên).
- Bản đồ vật cản không biết các bụi lá nhân bản trên 400 bản và vật trong suốt: trong `greeting-1600.jpg` khung 1–2 có lá sát ống kính ở góc dưới trái.
- Chưa xem kỹ «Góc phim» khi cô bay, trong nhà và ban đêm; chưa thử trên điện thoại thật.
- Hiệu ứng phép (vòng phép, đám mây tưới) có lúc nằm giữa máy và cô; bản đồ vật cản không tính chúng.
- **Chỗ Tomori chìm vì ánh sáng (đầu vào cho Astra, tôi không sửa và không đo):** trong các tờ ảnh, những khung cô đứng dưới tán cây hoặc trong bóng nhà buổi sáng là những khung mặt cô tối gần bằng nền (ví dụ `garden-1600.jpg` khung 07); nhìn từ trên xuống, mũ rơm cùng tông vàng nâu với hàng rào và mái chuồng. Đây là điều tôi thấy bằng mắt trên ảnh, chưa có số.

## 6. File

- Sửa: `dao-coi-nuoc.html`.
- Công cụ trong `tools/`: `m1.py`, `m1x.py`, `apply_m1.py`, `m1-edits.json`, `perf-scene.js`, `perf-probe.js`, `gl-count.js`, `overdraw.js`, `draw-list.js`, `identity.js`, `cpu-profile.mjs`, `cine-shot.js`, `view.js`, `pointer-log.js`, `row-elements.js`, `under-finger.js`.
- Số: `numbers.json`; dữ liệu thô trong `stage/` (`perf-protocol.json` 54 dòng đo, `counts-final.json`, `identity-*.json`, `free-view*.json`).
