# L4d P2b — đánh bóng B4 / B6 / B7 (chỉ Blender)

Ngày: 2026-12-04. Người làm: Vector (phiên 4, chạy song song với B9). Không sửa `dao-coi-nuoc.html`, không commit.
Máy: GTX 1660 SUPER (ANGLE D3D11), Chrome không đầu của `tools/orchestra/playtest.mjs` với `PT_PORT=9390`, khung 1584×805. Chưa đo trên Iris Xe.
Trong lúc đo, phiên 3 cũng dùng GPU này, nên số mili-giây dao động; số tam giác và lượt vẽ thì chính xác.

## Đã đổi gì

Sáu file: `blender/small.py`, `blender/critters.py`, `blender/props.py` (nguồn) và `dao-small.js`, `dao-critters.js`, `dao-props.js`
(đóng gói bằng `blender/pack_small.py`, `blender/pack_critters.py`, `blender/pack_props.py`, không sửa).
Định dạng giữ nguyên: cùng khóa ngoài, cùng `posScale / uvScale / colScale / paintBase`, cùng tên mesh (10 và 24) và cùng khóa từng mesh,
chỉ số vẫn Uint16 (mesh nhiều đỉnh nhất 22 044), cùng danh sách loài và khóa từng loài. Trang nạp được mà không sửa dòng nào.

### B4 — `blender/small.py`
- **Trụ rune:** ba mặt (0, 2, 4) của trụ mang ba bộ rune khác nhau, mỗi bộ 3 dấu lấy từ 9 dấu vẽ bằng nét thẳng (không còn dấu nào là tam giác đặc).
  LOD1 giữ 2 dấu trên, LOD2 giữ 1 dấu, cùng hình với LOD0. Dây thường xuân dời sang mặt trơn, có thân và lá gập.
- **Chân cột nhà thuyền:** hai cột trước đứng trên trụ đá thô xếp hai lớp trong ao, có đá chèn, rêu và rong ở mép nước; hai cột sau kê đá trên bờ.
- **Bao thóc:** gối vải vuông xệ đáy, cổ thắt dây, diềm miệng lệch, đường may dọc, dấu thoi đỏ gạch; chuồng gà có một bao đứng và một bao nằm.
- **Lều:** vải là lưới (18×7 / 12×4 / 6×2 theo LOD) có nếp căng từ bốn cọc, võng giữa các cọc và nếp chéo; sáng tối tô theo độ dốc nếp;
  miếng vá là các ô lưới nhấc lên. Màu đo trên trang, mặt nắng 12h: (207,196,154) → (201,183,136); đích `#c9b48a` = (201,180,138).
- **Mái cầu:** nóc võng 0,10 (trước 0,05), đuôi mái hếch 0,04; đòn nóc chia đoạn; LOD2 giữ 4 đoạn để độ võng còn thấy ở xa.
- **Dây leo cột cầu:** thân uốn và thon dần, lá hình tim gập gân, lá non nhỏ và nhạt gần ngọn, hai cột có đoạn dây buông; bốn cột bốn dáng.

### B6 — `blender/critters.py`
- **Mossling:** ~30 ụ rêu mềm (LOD1: 15) mọc theo pháp tuyến thân, chân ụ chìm vào thân và cùng màu rêu thân, chừa mặt và cằm.
- **Cú:** đốm ngực, lưng và cánh là hình giọt nước 6 tam giác nằm trên mặt thân (trước là lục giác).
- **Mèo:** ria có ở cả LOD1 (2 sợi mỗi bên, dày 0,0045).

### B7 — `blender/props.py`
- **Đá đổ vòng đá (bậc 0–1):** khối đá dài có mặt đẽo, thon về đầu, đầu vát hai mặt như đá dựng; chân lún, đầu kê lên đá chèn, nghiêng 0,13–0,20 rad;
  2/5 viên gãy đôi; rêu chỉ ở mặt trên; đá vụn bên cạnh.
- **Kho củi:** mái dừng ở x = 1,14 (đống củi động của trang bắt đầu x = 1,16), cột phải dời vào 1,02; giá củi thứ hai còn 2 cột × 3 hàng.
- **Đài sao:** ván sàn `#6a4a33 / #725038 / #7b573c`, cùng tông lan can; ghế sẫm theo.
- **Cỡ file:** gộp đỉnh trùng sau lượng tử hóa (`weld`, dùng chung cho `small.py`). Mesh đá (`circle`, `boulder0–3`, `pebble`) không gộp vì `faceUV` của trang cần đỉnh riêng từng mặt.

## Tam giác trong file (L0 / L1 / L2)

| Mesh | Trước | Sau |
|---|---:|---:|
| small · bridge | 6 363 / 2 526 / 580 | 7 671 / 2 718 / 640 |
| small · dock | 4 587 / 2 278 / 775 | 5 221 / 2 454 / 853 |
| small · coop | 3 601 / 1 895 / 395 | 3 805 / 1 931 / 395 |
| small · mill | 5 442 / 2 468 / 738 | 5 918 / 2 538 / 738 |
| small · camp | 2 603 / 1 411 / 528 | 3 311 / 1 665 / 608 |
| small · pillar (×3 instance) | 606 / 346 / 108 | 822 / 394 / 128 |
| small · sails, crystal, rune, cap | không đổi | không đổi |
| props · circle | 2 815 / 1 240 / 360 | 3 675 / 1 530 / 410 |
| props · garden | 7 771 / 3 079 / 728 | 8 247 / 3 117 / 728 |
| props · wood | 2 764 / 1 806 / 580 | 2 408 / 1 546 / 532 |
| props · deck và 20 mesh còn lại | không đổi | không đổi |
| critters · mossling (L0 / L1, ×6) | 1 903 / 921 | 2 485 / 1 062 |
| critters · owl | 2 779 / 1 049 | 2 257 / 977 |
| critters · cat (không tính bùa) | 1 973 / 1 159 | 1 973 / 1 167 |

`garden`, `mill`, `camp` tăng vì `sack()` và `vine()` là hàm dùng chung (bao ở cối xay, trại, vườn và cổng hoa cũng đổi).

## Cỡ file

| File | Trước (byte) | Sau (byte) | Đổi |
|---|---:|---:|---:|
| `C:\Users\Admin\Desktop\diorama\dao-small.js` | 842 295 | 797 211 | −5,4 % |
| `C:\Users\Admin\Desktop\diorama\dao-critters.js` | 259 018 | 272 938 | +5,4 % |
| `C:\Users\Admin\Desktop\diorama\dao-props.js` | 1 268 372 | 1 178 481 | −7,1 % |
| Cộng | 2 369 685 | 2 248 630 | −5,1 % |

Đỉnh: small 81 404 → 63 918 (−21 %), props 125 204 → 100 786 (−20 %). Dữ liệu chưa nén: small 1 566 496 → 1 308 252, props 2 354 540 → 1 968 332 byte.
File chỉ nhỏ đi 5–7 % vì gzip vốn đã nén tốt đỉnh lặp, và phần tiết kiệm bị ăn lại bởi hình học mới. Giảm thêm cần đổi định dạng (ngoài phạm vi).

## `__dao.drawReport()` — đảo dựng hết bằng `GrowArt`, thu, 12h, trời quang, góc rộng `[-41.5,37.5,46.2] → [0,1.5,0]`

Hai lần mỗi bên, xen kẽ trước/sau (`numbers.json`). Ở góc này mức Cao vẽ LOD1 cho cấu trúc và đồ vật, mức Thấp vẽ LOD2.

| Mức | Lượt vẽ | Tam giác trước | Tam giác sau | `loadSmall` | `loadProps` | `loadCritters` | Tam giác bóng |
|---|---:|---:|---:|---:|---:|---:|---:|
| Thấp | 181–182 → 181 | 324 596 / 324 678 | 325 675 / 325 444 | 3 810 → 4 008 | 11 807 → 11 759 | 23 868 → 24 650 | 149 522 → 149 672 |
| Cao | 183 → 183–184 | 681 332 / 681 389 | 682 831 / 682 640 | 11 165 → 11 783 | 28 267 → 28 219 | 26 460 → 27 242 | 293 844 → 295 196 |

Lượt vẽ của ba file không đổi (10 / 24 / 11). Chênh ±1 lượt và vài chục tam giác giữa hai lần đo là chim và bướm ra vào khung.

## `__dao.perfReport(['low','high'])` — cùng góc, cả khung gồm bóng và hậu kỳ

| Mức | calls | tris trước | tris sau | benchMs trước (12 mẫu) | benchMs sau (12 mẫu) |
|---|---:|---:|---:|---:|---:|
| Thấp | 232 → 232 | 424 087 / 424 129 | 425 316 / 425 085 (+0,27 %) | trung vị 6,30 (5,89–6,74) | trung vị 7,06 (5,49–14,82) |
| Cao | 322–323 → 322 | 956 014 / 956 111 | 958 445 / 958 214 (+0,25 %) | trung vị 7,92 (6,76–10,56) | trung vị 8,04 (6,66–10,14) |

- Tam giác cả khung tăng khoảng 0,25 %, lượt vẽ không đổi.
- benchMs: trung vị ở Thấp cao hơn 0,8 ms nhưng khoảng dao động của bên "sau" bao trùm bên "trước" (ba mẫu cuối 5,49–5,50 ms, một mẫu 14,82 ms khi máy bận).
  Tôi không coi đây là bằng chứng chậm đi, cũng không chứng minh được là không chậm đi ở mức 1 ms. Cả hai mức đều dưới 16,7 ms.
- Ở gần (LOD0, chỉ mức Cao trở lên): cầu +1 308, bến +634, trại +708, vòng đá +860, mỗi trụ +216, mỗi mossling +582 (khi máy quay cách dưới 15); cú −522, kho củi −356.

## Ảnh

Trang chụp là bản sao của trang (tên ba asset lấy từ query), cùng một trang cho "trước" và "sau"; `compare-*.jpg` = trái trước | phải sau.
Mỗi mục có `before-<tên>-high.jpg`, `after-<tên>-high.jpg`, `compare-<tên>-high.jpg` và bộ `-low`:
`pillar`, `boathouse-feet`, `sacks`, `tent`, `bridge-roof`, `bridge-vine`, `mossling`, `mossling-b`, `mossling-back`, `owl`, `cat`,
`stones-t0`, `stones-t1`, `wood`, `deck`, `garden`, `mill-sacks`, `default`; thêm `pillar-high-21h`, `tent-high-18h`, `owl-high-22h`,
`default-high-18h`, và mùa đông cho `default`, `stones-t0`, `tent`.
`blender-*.jpg` là cùng góc trong Blender (trước | sau) — đáng tin hơn cho sinh vật, vì trên trang chúng tự đi lại giữa hai lần chụp.
`pillars-trio.jpg` là ba trụ ở ba hàng: trước, sau, và sau khi áp bản vá tùy chọn trong `code-notes.md`.
`real-*.jpg` chụp từ trang thật với asset mới.

![Ba trụ: trước, sau, sau + bản vá tùy chọn](pillars-trio.jpg)
![Trụ rune, Cao](compare-pillar-high.jpg)
![Trụ rune, Thấp](compare-pillar-low.jpg)
![Chân cột nhà thuyền](compare-boathouse-feet-high.jpg)
![Bao thóc chuồng gà](compare-sacks-high.jpg)
![Lều, 18h](compare-tent-high-18h.jpg)
![Mái cầu](compare-bridge-roof-high.jpg)
![Dây leo cột cầu](compare-bridge-vine-high.jpg)
![Vòng đá bậc 0](compare-stones-t0-high.jpg)
![Kho củi](compare-wood-high.jpg)
![Đài sao](compare-deck-high.jpg)
![Mossling trong Blender](blender-mossling-L0-front.jpg)
![Cú trong Blender](blender-owl-L0-front.jpg)
![Mèo LOD1 trong Blender](blender-cat-L1-front.jpg)

## Đã kiểm

- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (chỉ đọc, trang hiện tại của phiên 3): `ok script 1 (786117 bytes)`, `0 failed`.
- Smoke `tools/orchestra/smoke-page.js` trên trang thật với asset mới, save của profile 9390 xóa sạch trước khi chạy: `pass true`, `fail []`, `errors 0` (`smoke.json`).
- Trang thật nạp đúng ba file mới (797 211 / 272 938 / 1 178 481 byte, băm trùng bản đã chụp), console trống; console trống ở mọi lần chụp.
- Giải mã lại ba file và so khóa với bản cũ (xem "Đã đổi gì").
- Đã nhìn: thu và đông; 12h, 18h, 21h, 22h; Cao và Thấp; LOD0, LOD1, LOD2 (LOD2 qua góc mặc định ở Thấp).

## Chưa kiểm

- Iris Xe hay máy nào khác; mức Vừa và Tối đa bằng ảnh (smoke có chuyển qua bốn mức, không lỗi).
- Xuân, hạ, mưa, bão, sương.
- Chuyển LOD khi máy quay chạy; ria mèo có nhấp nháy ở xa không.
- Hai đá kê phía sau nhà thuyền: trong trang bị cỏ và đá tảng che, tôi chỉ thấy rõ trong Blender.
- Bậc 1 và 2 của kho củi ngoài ảnh bậc 3; bậc trung gian của các khu khác.
