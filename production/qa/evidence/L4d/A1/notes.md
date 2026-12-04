# L4d / A1: ghi chú gửi giám khảo (không tự chấm điểm)

Người làm: Vector. Nền: `main` ở 7223edd (B11 + nhánh gameplay). Không commit.
**Vòng này chưa xong.** Phần 1 làm mục 1 và mục 2 của "Sửa theo thứ tự này". Phần 2 (cuối file) làm hai trong năm việc của mục 3; mục 4 và 5 chưa đụng tới.

File đã sửa: `dao-coi-nuoc.html` (shader gầm đảo, shader tuyết nón tháp), `blender/pines.py`, `dao-pines.js` (đóng gói lại từ Blender).
Ảnh: mười một tờ `compare-*.jpg` trong thư mục này, mỗi tờ BEFORE = bản 7223edd, AFTER = bản làm việc, cùng camera, cùng giờ, cùng mức.

## Mục 1. P1: vách đáy đảo chính lúc 22h

**Chụp lại trước khi sửa** (B11 không có cặp tương đương): lỗi còn nguyên. Ở 22h nửa dưới là một mảng tối, tinh thể tím là thứ đọc trước.

**Đã sửa gì.** Trong shader của lưới gầm đảo, ban đêm cộng thêm ánh trăng theo hướng của từng mặt đá, không nâng phơi sáng:
- nhiều nhất cho mặt hướng lên (gờ của từng lớp đá);
- một phần cho mặt quay về phía trăng;
- một phần cho mặt hướng xuống ở phía khuất trăng (ánh trăng dội lên từ biển mây), để phía không có trăng vẫn tách được mặt;
- không gì trong khe: nhân với độ khuất nướng sẵn trong màu đỉnh, bình phương;
- luôn là màu của chính đá, ngả lam.

Không đụng tinh thể, không thêm bloom, không khôi phục ống xanh, không đổi ánh sáng của mặt đảo. Lúc 18h không đổi gì (ánh trăng chỉ bật theo `U.night`).

**Ảnh theo điều kiện đóng** (hai góc của P2a, cùng camera và cách chụp, 18h và 22h, Cao và Thấp):
- `compare-under-side-high-18h-22h.jpg`, `compare-under-side-low-18h-22h.jpg`: góc ngang, camera (-27; 1,5; 31) nhìn về (0; -3,5; 0).
- `compare-under-below-far-high-18h-22h.jpg`, `compare-under-below-far-low-18h-22h.jpg`: góc dưới–xa, camera (-22; -24; 30) nhìn về (0,5; -6; 0).

**Số đo trên ảnh góc ngang, Cao, 22h** (độ sáng 0–255 trong vùng đá):

| | trước | sau |
|---|---|---|
| trung vị vùng đá | 13 | 22 |
| 10 % sáng nhất của vùng đá | 24 | 51, màu trung bình (64, 61, 89) |
| 10 % tối nhất (khe) | 3 | 7 |
| nền trời cạnh đảo | 25 | 25 |
| cửa sổ nhà (1 % sáng nhất) | 204 | 204 |

Góc dưới–xa, Cao, 22h: trung vị vùng đá 7 → 17, 10 % sáng nhất 19 → 42.

**Điều giám khảo nên tự xem** (tôi không kết luận thay):
- ba lớp đá, một rễ tách nền và đường thuôn của chóp có đọc được ở cả bốn tờ không;
- phần chóp sát tim đá vẫn là chỗ tối nhất;
- ở Thấp lưới gầm đảo thô hơn Cao.

**Ngoài điều kiện đóng, tôi có chụp thêm rồi xoá ảnh lẻ:** góc ngang từ phía có trăng (camera (27; 1,5; -31)). Ở bản thử đầu phía đó sáng gần như ban ngày; tôi đã hạ phần "mặt quay về trăng" cho tới khi hai phía ngang nhau. Không có tờ so sánh cho góc này trong thư mục.

## Mục 2a. Nón tháp mùa đông

Tờ B11 mà bảng chấm dẫn (`B11/compare-tower-snow-winter-high.jpg`, "mảng tam giác đều") là bản đầu của B11. Bản B11 đã commit (96d274d) đã bỏ mảng đó: tuyết phủ gần hết, chỉ lộ mép dưới viên ngói ở 5 trong 17 hàng.
Vòng này sửa nốt phần còn lại của yêu cầu: **vòng tuyết kín ở diềm nay vỡ theo từng viên**. Tuyết dồn nằm trên phần trên của mỗi viên ngói ở diềm; mép dưới của viên lộ ra chỗ có chỗ không.
- `compare-tower-snow-winter-high.jpg`: bốn mặt nón, hàng trên B11 đã commit, hàng dưới A1.
- `compare-tower-snow-eave-zoom-high.jpg`: diềm phóng 2×.
- `compare-max-default-winter-high.jpg`: khung rộng mùa đông, cùng mái nhà.
Chưa chụp ở Thấp cho lần sửa này.

## Mục 2b. Thông ở Thấp

`blender/pines.py`: ở mức giữa (mức mà Thấp dùng), hai tầng cành của mỗi cây nay **hở một phía**, rộng khoảng 92°, ở đúng chỗ mức đầy đủ vốn bỏ trống cành, hai khe ở hai phía khác nhau của cây.
Hai lớp cành của tầng đó cùng dừng ở khe, nên thân cây lộ ra. Mức đầy đủ (Cao) và mức xa không đổi.

| biến thể | tầng hở, hướng (độ) | tam giác mức giữa trước → sau | trần của mức |
|---|---|---|---|
| A | tầng 0 ở 234°, tầng 2 ở 85° | 316 → 276 | 317 |
| B | tầng 0 ở 97°, tầng 3 ở 347° | 272 → 236 | 275 |
| C | tầng 0 ở 356°, tầng 2 ở 206° | 272 → 240 | 275 |

Số "trước" đọc từ `dao-pines.js` ở 7223edd, số "sau" từ lần đóng gói này.
- `compare-pines-lowangle-low.jpg`, `compare-pines-close-low.jpg`: hai góc của P2a ở Thấp.
- `compare-pines-lowangle-high.jpg`, `compare-pines-close-high.jpg`: cùng góc ở Cao, để thấy mức Cao không đổi.
Chưa chụp thông mùa đông sau lần sửa này.

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `ok script 1 (870081 bytes)`, `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối, đảo mới: `pass: true`, `fail: []`, 0 lỗi console (`smoke.json`).
- Ngân sách Thấp, dựng hết (xem trước), góc mặc định, khung có vẽ bóng: 117 lượt vẽ trước và sau; 22h: 116 trước và sau. Tam giác 368 254 → 367 842 (`numbers.json`).
- Console: các phiên chụp gầm đảo, nón tháp và đo ngân sách sạch. Hai phiên chụp thông (cả trang trước lẫn trang sau) có một cảnh báo biên dịch shader của ANGLE:
  `warning X3595: gradient instruction used in a loop with varying iteration`. Nó có ở bản 7223edd, không do vòng này; tôi chưa tìm shader nào gây ra.

## Chưa làm trong vòng này
- **Mục 3** (đồ nông trại chạm mỗi lần ghé): cửa chuồng gà, bao thóc, hàng rau, đầu củi, sân và thềm. Chưa đụng.
- **Mục 4** (các asset dưới 6): mèo chỉ gió, đá tảng, bờ suối và sen, bọt chân thác, mây phép đầu đũa, đệm tròn, lòng đảo theo bậc, dây phơi, bướm đêm. Chưa đụng.
- **Mục 5** (P2 còn lại): rèm, chăn, mây, mưa, sương, tinh linh rêu, mandrake. Chưa đụng.
- Mục "Xác minh riêng" của bảng chấm (koi, salamander ở Thấp 20h, chuỗi zoom LOD, đom đóm, Iris Xe): chưa làm.

## Lối tắt đã dùng và điều ảnh không chứng minh
- Mọi trạng thái "dựng hết" là `GrowArt.apply` xem trước trên save mới, không phải đảo chơi tới đó.
- Giờ và mùa đặt bằng `setHour` và `seaWant`; trời quang; mùa thu cho gầm đảo và thông, mùa đông cho nón tháp.
- Ảnh gầm đảo chụp lúc trang đang chạy (như P2a), nên sinh vật, khói và sao khác nhau giữa hai vế.
- Chỉ có ảnh tĩnh. Chưa xem gầm đảo lúc trời chuyển từ 18h sang 22h, lúc có mây che hay sương mù, hay mùa đông ban đêm.
- Máy chụp: GTX 1660 SUPER, Chromium headless, khung vẽ 1584×805.
- Blender: `blender/pines.py` chạy trong một tiến trình Blender thứ hai (tiến trình đầu đang mở file của phiên khác), trong `stage/pines-scratch.blend`. File đó là bản sao của `prototypes/c1-tomori/build/tomori-outfit.blend` đã xoá hết đối tượng; xoá được sau khi đóng Blender.

# A1 phần 2 (2026-12-04, sau khi mục 1–2 đã gửi chấm)

**Phần này cũng chưa xong.** Trong mục 3 tôi làm được vườn rau và kho củi. Chuồng gà, bao thóc, sân và thềm chưa làm; mục 4 và mục 5 chưa đụng tới. Không tự chấm điểm.

File sửa thêm: `blender/props.py`, `dao-props.js` (đóng gói lại từ Blender, cả 24 đạo cụ dựng lại trong 43 giây). `dao-coi-nuoc.html` không đổi thêm so với phần 1.
BEFORE = 7223edd với `dao-props.js` cũ; AFTER = bản làm việc. Cùng camera, 12h, mùa thu, trời quang, dựng hết (xem trước).

## Mục 3. Vườn rau: độ lệch lá theo cụm

Yêu cầu trong phiếu B7 và bảng chấm: hai hàng cây cùng chiều cao, cùng nhịp; đổi cỡ lá khoảng 15 % theo cụm, không phá hàng.
- Dọc tám chỗ trồng của một hàng, cây nay to nhỏ theo cụm hai ba cây: hệ số 1,13 · 1,10 · 0,90 · 0,86 · 1,02 · 1,15 · 0,93 · 0,88.
- Mỗi hàng bắt đầu dãy hệ số ở một chỗ khác (lệch 0, 3 và 5 chỗ), nên hai hàng không cùng lên xuống.
- Chỗ trồng không dời: vẫn đếm được từng cây. Áp dụng cho bắp cải, hàng giữa và hàng thân cao, ở xuân, hạ, thu. Luống mùa đông (rơm, cải xoăn, bó ngô) chưa đổi.
- Ảnh: `compare-garden-close-high.jpg`, `compare-garden-close-low.jpg`.

## Mục 3. Kho củi: đầu củi nhìn được từ trên

Yêu cầu trong phiếu B7 và P2b: mái lớn cắt mất hàng củi; rút mép mái trước khoảng một đầu củi; đầu cắt sáng hơn vỏ.
- Mép mái trước lùi 0,14 đơn vị (từ 0,66 về 0,52 trong khung của kho), vẫn che đủ hai cột trước.
- Đầu cắt của mọi khúc củi sáng hơn 22 %.
- Ảnh: `compare-wood-close-high.jpg`, `compare-wood-close-low.jpg`.

Lưu ý cho giám khảo: "đầu cắt sáng hơn" áp dụng cho mọi khúc củi dựng bằng `log()` trong `props.py`, kể cả khúc trên thớt và xe củi bậc 3, không riêng hai hàng trước. Đống củi Tomori tự chặt (do trang vẽ) không đổi.

## Góc chụp và ảnh đối chứng
Ảnh đối chứng trong bảng (`B10/compare-max-z-garden-high.jpg`, `B10/compare-max-z-wood-high.jpg`) chụp bằng `Grow.view` của trang, góc đó phụ thuộc vào chỗ máy quay đang đứng nên tôi không dựng lại đúng được.
Tôi dùng góc cận của riêng mình, ghi trong `tools/closeview.js`: lấy điểm ngắm của vùng từ `Grow.view`, rồi đặt máy quay cách 6 đơn vị (vườn) và 5 đơn vị (kho củi) theo một hướng cố định.
Vì vậy các tờ này so sánh trước/sau **cùng góc với nhau**, nhưng **không cùng góc với tờ đối chứng của B10**.

## Kiểm tra
- `check-page`: `ok script 1 (870081 bytes)`, `0 failed`.
- Smoke trên bản cuối, đảo mới: `pass: true`, `fail: []`, 0 lỗi console (`smoke.json` là của lần chạy này).
- Ngân sách Thấp, dựng hết, góc mặc định, khung có vẽ bóng: 117 lượt vẽ, như trước. Tam giác 367 884.
- Console sạch ở các phiên chụp vườn, kho củi và đo ngân sách.

## Chưa làm, và điều tôi đã tìm ra cho người làm tiếp
**Mục 3 còn lại**
- **Chuồng gà** (6,5; "giữ một khe sáng ở cửa chuồng", "cho cửa chuồng vượt ra khỏi bóng rào"): `build_coop` trong `blender/small.py`, từ dòng 1089. Chưa đọc phần cửa.
- **Bao thóc** (6; "một bao tựa nghiêng, một miệng buộc nhô khỏi thanh ngang; chụp ở ngang tầm máng"): hai lời gọi `sack(...)` ở `small.py` dòng 1213–1215, cạnh máng đá.
  Hàm `sack` (dòng 369) chỉ có ngả ngẫu nhiên ±0,1 và tham số `lying`; cần thêm tham số tựa nghiêng. Sau đó chạy `small.py` rồi `pack_small.py`.
- **Sân và thềm** (6; "dời chậu lớn nửa bề ngang ra khỏi trục cột"): ba chậu ở `build_porch`, `props.py` dòng 1461, tại (1,28; 2,55), (1,42; 2,38), (-1,42; 2,52) trong khung của nhà.
  Tôi không dời vì chưa xác định được cột hiên nào che chậu nào từ góc của tờ `B7/compare-yard-t0-high.jpg`; dời mù thì không kiểm được.

**Mục 4** (chưa đụng): mèo chỉ gió, đá tảng, bờ suối và sen, bọt chân thác, mây phép đầu đũa, đệm tròn, lòng đảo theo bậc, dây phơi, bướm đêm.
**Mục 5** (chưa đụng): rèm, chăn, mây, mưa, sương, tinh linh rêu, mandrake.

Hai điều về công cụ, để phiên sau khỏi mất công như tôi:
- `__dao.viewTest(z)` đặt một chuyển động máy quay kéo dài vài giây; `setView` gọi ngay sau đó bị nó ghi đè. Phải chờ khoảng 5 giây rồi mới đặt góc riêng.
- `blender/props.py` và `blender/small.py` chạy được trong tiến trình Blender thứ hai (`stage/pines-scratch.blend`, nay có thêm scene `Props`); chúng đọc trim sheet từ `blender/out/house/`.

## Lối tắt đã dùng
Như phần 1: xem trước bậc bằng `GrowArt.apply` trên save mới; giờ đặt bằng `setHour`; chỉ có ảnh tĩnh; GTX 1660 SUPER, Chromium headless, 1584×805. Chưa chụp vườn ở xuân và hạ, chưa chụp kho củi mùa đông.
