# L4d · A1e — bàn giao asset và ảnh đối chứng

**Đã thay `~/Desktop/diorama/dao-under.js` và `~/Desktop/diorama/dao-soft.js` sau kiểm kỹ thuật.** SHA-256 của hai file sản xuất trùng từng byte với gói thử tại `~/Desktop/diorama/production/qa/evidence/L4d/A1e/stage/after/dao-under.js` và `~/Desktop/diorama/production/qa/evidence/L4d/A1e/stage/after/dao-soft.js`. Không sửa trang sản xuất, không commit, không tự chấm mỹ thuật. Không cần chạy Blender lần nữa.

## Xem ảnh và số đo

- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/comparison.jpg` — ba cặp: cận hốc bậc 0 ban đêm, rèm Cao trưa, giường Thấp trưa. Trái là **A1d**, phải là **A1e** trên tất cả các tờ.
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/before-frames.zip` — 44 ảnh gốc A1d, nguyên byte từ bộ SAU của `818ab25`.
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/after-frames.zip` — 44 ảnh A1e, tên khớp từng ảnh TRƯỚC. Hai ZIP dùng để xem đúng cỡ; các tờ chỉ thu ảnh và thêm nhãn ngoài khung.
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/compare-low-12h.jpg`
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/compare-low-22h.jpg`
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/compare-high-12h.jpg`
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/compare-high-22h.jpg`
- `~/Desktop/diorama/production/qa/evidence/L4d/A1e/numbers.json` — số đo từng khung, hash, kết quả bake, phạm vi chỉ số, kiểm AO, phép thử đổi riêng đá và phép đo chi phí trên cảnh cố định.

## Cặp ảnh được kiểm thế nào

Chromium headless, CDP 9372, buffer 1264 × 705. Bản QA dựa trên snapshot A1d, tải trực tiếp hai bundle ở `stage/after`, không dùng trang U1i. **44/44 cặp** khớp preset, giờ, góc gần/xa, bậc, vector máy–đích, tọa độ ngang của đích, near clip, kích thước buffer, LOD gầm và trạng thái ngủ. Các khung nội thất còn khớp LOD và cờ visible của các món vải. Mùa thu, trời quang, save dựng hết, HUD ẩn. Khung toàn phòng nhấc và ẩn nhóm mái như A1d; khung giường và rèm giữ đồ che phía trước. Khung SAU giữ nguyên hậu kỳ và lóe nắng. Không có lỗi JS trong log; hai cảnh báo Three.js/shader cũng có ở A1d.

Đảo nhấp nhô: cao độ thế giới của máy/đích lệch tối đa 0,0572 giữa hai lượt nhưng vector máy–đích lệch dưới 0,000001. Mây, sinh vật, hạt và một số bóng động không khóa cùng pha. Đây không phải phép trừ hai ảnh toàn khung để quy mọi khác biệt cho asset.

## Kiểm bản bake và gói dùng trong game

Điều phối chạy `~/Desktop/diorama/blender/a1e_bake.py` bằng Blender 5.2.3 LTS nền, báo exit 0. `~/Desktop/diorama/production/qa/evidence/L4d/A1e/stage/bake-log.txt` có dấu hoàn tất và xuất patch vải 181 988 byte. Gói gầm khớp bảng bake ở cả 12 range, nối tiếp và không vượt chỉ số. Có 59 210 đỉnh, chỉ số Uint16; độ dài normal lượng tử ở đỉnh có dùng nằm trong khoảng 0,9938–1,0060. Đã so vị trí với nguồn trước bake trong sai số lượng tử; từng dải L0/L1/L2 đều có màu đỉnh sẫm hơn nguồn chưa AO. Albedo, normal atlas, đủ 21 neo tinh thể và neo lõi giữ nguyên.

| Tam giác | A1d L0 / L1 / L2 | A1e L0 / L1 / L2 |
|---|---:|---:|
| Gầm, đủ bậc | 30 011 / 10 362 / 2 608 | 30 181 / 10 568 / 2 864 |
| 6 tấm rèm | 2 304 / 864 / 432 | 2 304 / 864 / 432 |
| Chăn gấp | 960 / 380 / 150 | 960 / 380 / 150 |
| Gối nằm | 1 400 / 560 / 208 | 1 400 / 560 / 208 |

Gói vải: 30 node, chỉ 9 node của Curtains, Blanket và Pillow1 ở ba LOD thay hình; **21 node còn lại trùng hash primitive**, kể cả gối dựng Pillow2, Quilt và QuiltSleep. Pivot và material không đổi. Đã đọc index, position, normal, UV của từng primitive, kiểm kích thước, chỉ số, bounds, giá trị hữu hạn và độ dài normal. Rèm hạ một eo 1/12 chiều dài, không thêm nếp hay thay khoảng mở ở thanh. Chăn gấp giữ đầu rủ, mép gần dịch 0,048 đơn vị nhà; góc gối nằm phía chân giường ép tối đa 0,018. Lúc 22h chăn gấp ẩn, QuiltSleep hiện.

| File sản xuất | A1d (byte) | A1e (byte) |
|---|---:|---:|
| `~/Desktop/diorama/dao-under.js` | 1 287 245 | 1 298 157 |
| `~/Desktop/diorama/dao-soft.js` | 751 869 | 751 861 |

## Gầm xa Thấp: tách đá khỏi tinh thể

Trong một cảnh đứng yên tại mỗi giờ, giữ tinh thể, vòm, thác và mọi vật khác ở bậc 0; chỉ đổi dải vẽ gầm và dải bóng của gầm, theo thứ tự 0 → 1 → 2 → 3 → 0. Giữ nguyên lóe trưa, vẽ lại bóng, so PNG trước khi nén JPEG. Cả trưa và đêm, lần trở lại bậc 0 trùng từng pixel với lần đầu. Bảng ghi **vùng liên thông lớn nhất** có ít nhất một kênh RGB đổi từ 5/255 trở lên, tọa độ pixel tính từ góc trên–trái. Đây là dấu định vị vật lý của thay đổi, không phải kết luận người chơi đọc được bậc.

| Bước | Dấu đá | 12h: vùng x/y; diện tích | 22h: vùng x/y; diện tích |
|---|---|---|---|
| 0 → 1 | Hốc giữa–trái, miệng cao một lớp đá | x 461–599, y 327–413; 5 497 px | x 461–599, y 327–413; 5 889 px |
| 1 → 2 | Thềm trượt dưới–phải | x 675–863, y 379–444; 6 721 px | x 674–862, y 379–444; 6 533 px |
| 2 → 3 | Hốc cao lệch trái, không nằm trong dải bậc 2 | x 317–415, y 264–350; 4 346 px | x 317–412, y 264–350; 4 314 px |

## Chi phí: không lấy phiên động làm chuẩn

Ở khung thật gầm xa bậc 3, toàn khung gồm hậu kỳ ghi 124 → 137 calls (Thấp 12h), 121 → 134 (Thấp 22h), 180 → 200 (Cao 12h), 171 → 189 (Cao 22h). Hai phiên khác pha; không quy các chênh này cho asset.

Kiểm riêng: đọc lại dữ liệu A1d, giữ cùng cảnh/camera/material/LOD và số instance; chỉ đổi hình gầm + dải bóng và ba món vải giữa A1d/A1e. Render cảnh với bóng, không chạy mô phỏng hoặc hậu kỳ. Bỏ một cặp khởi động; hai cặp đo tiếp theo trùng nhau ở cả tám mẫu. **Không tăng draw call trong phép thử cố định.** Không suy ra FPS hoặc hiệu năng trên GPU khác.

| Khóa mẫu | Calls A1d → A1e | Tam giác A1d → A1e |
|---|---:|---:|
| bed-low-12h-near-t3 | 137 → 137 | 613 114 → 613 114 |
| under-low-12h-far-t3 | 143 → 143 | 380 468 → 380 674 |
| room-low-22h-far-t3 | 172 → 172 | 614 617 → 614 617 |
| under-low-22h-far-t3 | 138 → 138 | 377 304 → 377 510 |
| bed-high-12h-near-t3 | 188 → 188 | 1 131 931 → 1 131 931 |
| under-high-12h-far-t3 | 201 → 201 | 888 376 → 888 802 |
| room-high-22h-far-t3 | 214 → 214 | 1 171 596 → 1 171 596 |
| under-high-22h-far-t3 | 191 → 191 | 882 964 → 883 390 |

## Phần còn ở trang

Màn bạc Thấp 12h đã tách được khỏi asset: tắt riêng lóe ở pass cuối làm màn bạc biến mất, bật lại cho ảnh trùng pixel. `~/Desktop/diorama/production/qa/evidence/L4d/A1e/flare-isolation.jpg` là phép thử trên A1d, không phải ảnh SAU. U1i xử lý lóe và đổi khóa cache khi phát hành; xem `~/Desktop/diorama/production/qa/evidence/L4d/A1e/code-notes.md`. Ảnh chỉ đại diện mùa thu quang, trưa và đêm; phần mỹ thuật bàn giao cho Astra.
