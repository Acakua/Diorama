# L4d · A1d — bàn giao Astra

**Đã thay hai gói sản xuất sau kiểm kỹ thuật.** Đã đọc log bake nền của điều phối (Blender 5.2.3; exit 0; 34 giây theo điều phối), đóng gói vào `stage/after/`, kiểm gói và chụp trên bản sao trang trước khi đưa ra thư mục gốc. SHA-256 của mỗi file sản xuất bằng bản đã thử. Không cần bake lại. Không sửa trang U1i, không commit. Mỹ thuật do Astra chấm.

## Xem đối chứng

- `comparison.jpg`: ba cặp tiêu biểu. Trái luôn là **TRƯỚC**, phải là **SAU**; không chỉnh độ sáng, màu hoặc che đối tượng sau khi chụp.
- `compare-low-12h.jpg`, `compare-low-22h.jpg`, `compare-high-12h.jpg`, `compare-high-22h.jpg`: mỗi tờ 11 cặp, gồm giường gần, rèm gần, toàn phòng xa, gầm đảo gần bậc 0–3, gầm đảo xa bậc 0–3. Hai ZIP `before-frames.zip` và `after-frames.zip` chứa 44 khung nguyên cỡ mỗi bên, tên khớp theo từng cặp. `before-sheet.jpg` là chỉ mục cũ, chỉ có BEFORE.
- Chromium headless, CDP 9372, cửa sổ 1280 × 800. Bản HTML QA là **cùng một file** cho hai lượt; lúc chụp SAU máy chủ thử chỉ đổi phản hồi của hai asset sang `stage/after/`. Các gói khác dùng tài nguyên chung của dự án. Không mở trình xem ảnh, không dùng Blender tương tác. Thời gian 12h / 22h, mùa thu, trời quang, save thử dựng hết, lượt vẽ có yêu cầu cập nhật bóng. HUD ẩn. Hai bên cùng giữ thanh chắn và ghế; mặt cắt gần ở giường là 0,95, ở rèm là 0,18. Góc xa toàn phòng nhấc và ẩn riêng nhóm mái để máy phía trên thấy nội thất, **ở cả hai vế**.
- Đối chiếu theo khóa: 44/44 cùng hướng và khoảng cách máy–đích, vị trí đích ngang, giờ, bậc, kích thước buffer, preset, trạng thái chăn ngủ; LOD gầm và LOD vải ở các khung nội thất đều khớp. Một khung giường Thấp 12h có máy khởi động chưa về đúng hướng đã bị loại và chụp lại, không nằm trong ZIP cuối. Toàn đảo nhấp nhô theo thời gian: cao độ thế giới của máy/đích lệch tối đa 0,023 nhưng cùng dịch chuyển với đảo. Đám mây, hạt, vật nuôi và bóng động không ở đúng cùng pha. Có cảnh báo Three.js về hình học đã non-indexed và gradient trong shader ở cả hai lượt; không có lỗi JS trong log khung nộp.

## Thay đổi và số đo asset thật

| Hạng mục | Trước L0 / L1 / L2 (tam giác) | Sau L0 / L1 / L2 (tam giác) |
|---|---:|---:|
| Gầm đảo, đủ bậc | 30 102 / 10 388 / 2 612 | 30 011 / 10 362 / 2 608 |
| Sáu tấm rèm | 3 584 / 896 / 448 | 2 304 / 864 / 432 |
| Chăn gấp | 960 / 380 / 150 | 960 / 380 / 150 |
| Mỗi gối (2 chiếc) | 1 400 / 560 / 208 | 1 400 / 560 / 208 |

- **Gầm đảo:** các gờ nghiêng tạo miệng hốc quanh bốn chỗ lõm ở 113°, 141°, 99° và 166°; mỗi bậc mở thêm một cặp gờ. Tường trong lùi sâu, dùng phiến đá tối trên atlas cũ. Tận dụng đá trụ thay vì thêm mesh. AO của mỗi dải được bake cùng các dải đã xuất hiện ở bậc đó. `<L0; L1; L2>` đều có bốn drawRange tích lũy liên tục; bóng dùng L2. Số đỉnh 58 151 → 57 950, chỉ số vẫn Uint16; ảnh albedo, normal, **21 neo tinh thể và neo lõi** giữ nguyên. Mảng sáng ngược nắng vẫn thấy ở góc gần ban ngày; không sửa shader hoặc ánh sáng toàn cảnh để giấu nó.
- **Rèm:** giữ sáu tấm trên ba cửa và giữ khoảng mở. Eo kéo về phía ngoài; ba nếp lớn mở xuống gấu thay vì các rãnh nhỏ đều. Chung công thức ở cả ba LOD, không thêm chất liệu/texture hay draw call. Tờ cửa sổ cho thấy được đường bao gấu ở cả Cao và Thấp.
- **Giường:** một nếp lớn chạy lệch trên chăn gấp, đầu tự do qua cạnh nệm; gối thu góc và ép mép, gối dưới đặt thấp hơn. Giữ mô phỏng và UV của chăn vá ngày / chăn phủ người ngủ. Khung 12h có chăn gấp, khung 22h dùng QuiltSleep và chăn gấp ẩn đúng logic. Xà ở góc xa và thanh ghế ở góc gần còn che một phần góc giường; không suy từ ảnh tĩnh ra mọi góc hoặc mọi tư thế.
- **Đối chiếu GLB:** 30 node ở cả hai bản. Chỉ `Blanket`, `Curtains`, `Pillow1`, `Pillow2` và hai LOD mỗi món đổi dữ liệu. 18 node còn lại, trong đó có Quilt và QuiltSleep, giữ nguyên hash primitive (index, position, normal, UV, material). Pivot và tên material của cả 12 node thay giữ nguyên. Đã kiểm chỉ số, số phần tử, giá trị hữu hạn, độ dài pháp tuyến và bounds vị trí của mọi primitive; không có vật liệu/lượt vẽ phụ cho nếp vải.

| Dung lượng thực trên đĩa (byte) | Trước | Sau |
|---|---:|---:|
| dao-under.js | 1 290 036 | 1 287 245 |
| dao-soft.js | 794 221 | 751 869 |

## Draw calls: phân biệt khung chụp với phép đo cố định

**Toàn khung thật, gầm xa bậc 3, gồm hậu kỳ** (calls / tam giác):

| Preset, giờ | Trước | Sau |
|---|---:|---:|
| Thấp, 12h | 125 / 385 751 | 124 / 380 693 |
| Thấp, 22h | 122 / 379 379 | 121 / 377 545 |
| Cao, 12h | 179 / 845 588 | 180 / 850 704 |
| Cao, 22h | 171 / 840 631 | 171 / 840 635 |

Không quy chênh của hai phiên động cho riêng asset. **Kiểm riêng chi phí hình học:** giữ nguyên một cảnh, camera, tier, cây, sinh vật, số instance, trạng thái che khuất và LOD; chỉ đổi bốn lưới vải và lưới/dải gầm giữa dữ liệu thật TRƯỚC và SAU. Render cảnh và vẽ lại bóng, không chạy mô phỏng và không tính hậu kỳ trong phép đo này. Thứ tự trước → sau → trước → sau; hai lần mỗi bản trùng nhau trong cả tám mẫu.

| Góc, giờ, preset | Draw calls trước → sau | Tam giác trước → sau |
|---|---:|---:|
| Gầm xa, 12h, Thấp | 128 → 128 | 380 706 → 380 676 |
| Gầm xa, 22h, Thấp | 123 → 123 | 377 574 → 377 544 |
| Giường gần, 12h, Thấp | 133 → 133 | 611 952 → 611 888 |
| Toàn phòng, 22h, Thấp | 160 → 160 | 615 865 → 615 801 |
| Gầm xa, 12h, Cao | 165 → 165 | 835 569 → 835 474 |
| Gầm xa, 22h, Cao | 157 → 157 | 830 597 → 830 502 |
| Giường gần, 12h, Cao | 180 → 180 | 1 166 900 → 1 164 340 |
| Toàn phòng, 22h, Cao | 200 → 200 | 1 192 502 → 1 189 942 |

`numbers.json` giữ số đo của cả 88 khung, lượt lặp cố định, dải theo bậc, số đo LOD của bake, hash từng mesh và hash gói đóng. Không dùng các mẫu này làm số đo FPS, Iris Xe, mọi góc hoạt hình hoặc kết luận không nhảy hình khi zoom.

## Bàn giao trang

Việc còn lại cho U1i là đổi khóa cache khi phát hành chung hai bundle (xem `code-notes.md`). Không cần chỉnh bộ chọn dải theo bậc, instancing tinh thể hay bộ chuyển LOD. Giữ bản sao BEFORE và `stage/after/` để tái đối chứng.
