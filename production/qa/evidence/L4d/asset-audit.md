# L4d giai đoạn A: kiểm kê và chấm asset (Vector, 2026-12-03)

Máy: GTX 1660 SUPER, Chrome không đầu, canvas 1904×985. Trang: `dao-coi-nuoc.html` sau khi gộp I1, thêm `drawReport`.
Save mới (`playtest start --fresh`), mùa thu, 12h, trời quang, góc rộng `[-41.5,37.5,46.2] -> [0,1.5,0]`.

## Điều quan trọng nhất: save mới che mất gần hết chi phí

Save mới chỉ có trại và cọc công trường. Khi mọi khu lên bậc cao nhất (xem trước bằng `GrowArt.apply(zone, bậc cao nhất)`,
không ghi vào save) thì cảnh nặng gấp đôi đến gấp ba:

| Trạng thái đảo | Mức | Lượt vẽ pass cảnh (`drawReport`) | Tam giác pass cảnh | Vật đổ bóng / tam giác bóng | `perfReport`: lượt vẽ / tam giác cả khung |
|---|---|---|---|---|---|
| Save mới | Thấp | 225 | 341 700 | 24 / 149 542 | 250 / 434 231 |
| Save mới | Cao | 222 | 917 136 | 76 / 246 132 | 321 / 1 210 837 |
| Dựng hết | Thấp | 432 | 1 005 229 | 54 / 345 810 | 488 / 1 294 416 |
| Dựng hết | Cao | 426 | 1 580 659 | 138 / 474 468 | 589 / 2 102 704 |

Đích của brief (Thấp: ≤ 150 lượt vẽ, ≤ 250k tam giác) vì vậy phải đo ở **đảo dựng hết**, không phải ở save mới.
"Dựng hết" ở đây là bản xem trước mọi dải `GrowArt`; một save chơi thật tới cấp đó chưa được thử.

## Cách đo

- Lượt vẽ và tam giác: `__dao.drawReport()` (mới) cho tổng theo hàm dựng; bảng dưới chia nhỏ hơn bằng một bản sao trang
  chỉ dùng để kiểm kê (cách làm ghi trong `production/qa/evidence/L4d/tools/README.md`, kết quả ở
  `production/qa/evidence/L4d/tools/provenance-max-high.txt`), ghi lại dòng code đã thêm từng vật vào cảnh.
- Tam giác ghi ba số: **save mới Thấp / dựng hết Thấp / dựng hết Cao** (chỉ tính vật đang hiện, roof đóng).
- Lượt vẽ ghi hai số: **save mới / dựng hết** (mức Thấp, chưa trừ phần ngoài khung hình).
- Điểm đẹp là của Vector, chấm theo art bible mục 8 (chủ yếu (a) đọc rõ, (c) chất thủ công, (d) sinh vật nổi, (e) mép và
  đáy đảo) trên ảnh mức Cao ở cự ly gần. "chưa chấm" nghĩa là chưa có ảnh đủ rõ, không phải là đạt.
- Ảnh nằm trong `production/qa/evidence/L4d/`. Mức Cao có DOF nên vật sát máy quay bị mờ trong vài ảnh.

## Bảng asset

| Asset | Tam giác (mới T / hết T / hết C) | Lượt vẽ (mới / hết) | Vật liệu (số mesh) | Texture | Đổ bóng (số mesh, Cao) | Tạo bằng | Điểm đẹp | Lý do | Đề xuất | Ảnh |
|---|---|---|---|---|---|---|---|---|---|---|
| Mặt đất (terrain) | 20 570 / 20 570 / 327 080 | 2 / 2 | Standard×1, Basic×1 | màu + bump (512 px, sinh bằng code) | 1 | code | **7** | Đồi thoải, màu vẽ theo vùng, lối mòn đọc rõ; lưới mức Cao 327k là thừa so với hình. | Giữ hình. Thay lưới Cao bằng lưới vừa + AO/normal nướng (đích ≤ 40k). | audit-wide-fresh-high.jpg |
| Cỏ (lá cỏ instancing) | 45 600 / 45 600 / 228 000 | 1 / 1 | Standard×1 | không (màu đỉnh / màu phẳng) | 0 | code | **7.5** | Rậm, mềm, là thứ tạo nên vẻ ấm của đảo; không có vẽ chồng alpha. | Giữ. Thêm mật độ theo khoảng cách và vật liệu rẻ ở Thấp. | audit-grass-flowers-rocks.jpg |
| Hoa dại trên cỏ | 1 120 / 1 120 / 4 480 | 1 / 1 | Standard×1 | không (màu đỉnh / màu phẳng) | 0 | code | **6.5** | Chấm màu nhỏ, đúng bảng màu, không nổi bật. | Giữ. | audit-grass-flowers-rocks.jpg |
| Đá tảng, đá suối | 11 700 / 11 700 / 20 800 | 1 / 1 | Standard×1 | màu + bump (512 px, sinh bằng code) | 1 | code | **6** | Đá bờ suối có rêu ổn; đá tảng lớn hơi trơn, ít mặt vỡ. | Làm lại trong Blender: 3 biến thể + LOD, dùng instancing. | audit-grass-flowers-rocks.jpg |
| Nấm dưới gốc cây | 10 672 / 10 672 / 10 672 | 1 / 1 | Standard×1 | không (màu đỉnh / màu phẳng) | 1 | code | **6** | Dễ thương nhưng 46 cây nấm tốn 10,7k tam giác, không có bản nhẹ. | Gộp thành instancing + LOD (đích ≤ 2k). | audit-grass-flowers-rocks.jpg |
| Thân và cành cây | 7 550 / 7 550 / 17 170 | 1 / 1 | Standard×1 | màu + bump (512 px, sinh bằng code) | 1 | code | **6.5** | Thân uốn cong tự nhiên, vỏ có vân; đã có bản nhẹ từ L4b. | Giữ. | audit-trees-broadleaf.jpg |
| Tán cây + thông (4 InstancedMesh) | 103 384 / 103 384 / 129 838 | 4 / 4 | Standard×4 | không (màu đỉnh / màu phẳng) | 4 | tán lá rộng: Blender (L4a); thông: code | **tán 7 / thông 4.5** | Tán lá rộng đạt ở L4a. Thông là các tầng nón xếp chồng, mép răng cưa phẳng, đọc như low-poly rẻ. | Tán: giữ. Thông: làm lại trong Blender (tầng lá rủ, mép mềm, AO nướng) + LOD. | audit-trees-pines.jpg, audit-meadow-t4.jpg |
| Tấm lá (leaf cards) | 0 / 0 / 31 040 | 0 / 0 | Standard×1 | không (màu đỉnh / màu phẳng) | 0 | code | **7.5** | Lá hình sao tạo độ xào xạc ở Cao; 15 520 tấm alpha-test, tắt ở Thấp. | Giữ ở Vừa/Cao. | audit-meadow-t4.jpg |
| Đồng cỏ: gốc cây, cây non, hoa, bụi | 1 992 / 14 952 / 14 952 | 4 / 13 | Standard×19 | màu + bump (512 px, sinh bằng code) | 2 | code | **cây non 3 / còn lại 6** | Cây non là hai đĩa xanh dẹt trên que, trông như kẹo mút; hoa và gốc cây ổn. | Làm lại cây non trong Blender (dùng chung tán L4a thu nhỏ); gộp hoa. | audit-meadow-t4.jpg |
| Suối, ao, thác (nước) | 11 560 / 11 560 / 11 560 | 2 / 2 | Shader×2 | không (màu đỉnh / màu phẳng) | 0 | code (shader) | **7.5** | Sóng, bọt ở ghềnh, màu sâu; cá koi tách nền tốt. | Giữ. Thêm biến thể shader rẻ cho Thấp (ít tầng nhiễu hơn). | audit-dock-t4.jpg, audit-waterfall-edge.jpg |
| Đáy đảo (bát đá, rễ, đá trôi, bóng) | 12 302 / 12 302 / 19 502 | 9 / 9 | Standard×7, Basic×2 | màu + bump (512 px, sinh bằng code) | 7 | code | **5** | Bát nâu trơn tròn như gáo dừa, trái với art bible mục 4; rễ và măng đá thưa. | Làm lại trong Blender: khối đá nứt gồ ghề, AO nướng, LOD; giữ underCull. | audit-underside-low.jpg |
| Lòng đảo: tim đảo, thạch nhũ, tinh thể, mạch sáng, rêu | 11 780 / 28 214 / 28 214 | 5 / 10 | Standard×11, Sprite×1, Shader×2 | màu + bump (512 px, sinh bằng code) | 3 | code | **6** | Tinh thể và mạch sáng gợi phép thuật ẩn; hình tinh thể đơn giản. | Giữ, gộp lượt vẽ; làm lại cùng đáy đảo. | audit-deep-t3.jpg, audit-underside-low.jpg |
| Nhà + tháp, vỏ ngoài (bậc 1-5) | 2 004 / 177 594 / 177 594 | 2 / 60 | Standard×74, Sprite×1 | màu + bump (512 px, sinh bằng code) | 44 | code | **7.5** | Ngói xếp từng viên có rêu, khung gỗ, cửa mái: đẹp và đúng chất thủ công. Nhưng 178k tam giác, 60 lượt vẽ, 44 vật đổ bóng. | Làm lại trong Blender theo từng bậc: chi tiết hơn ở LOD0, atlas chung, 1-3 lượt vẽ mỗi bậc, LOD1/LOD2, bản bóng nhẹ. | audit-house-t5.jpg, audit-house-t5-back.jpg, audit-tower-t5.jpg |
| Nội thất nhà (ẩn khi đóng mái) | 0 / 210 / 210 | 0 / 1 | Standard×30, Shader×2, Sprite×12, Basic×5, Points×1 | màu + bump (512 px, sinh bằng code) | 0 | code | **7.5** | Ấm cúng, nhiều đồ nhỏ đọc được khi mở mái. | Giữ; chỉ vẽ khi mở mái (đang đúng). Gộp vật liệu sau. | audit-interior-t5.jpg, audit-interior-t5-close.jpg |
| Đồ vải (dao-soft.js) | 0 / 4 172 / 4 172 | 0 / 2 | Standard×13 | màu (512 px, sinh bằng code) | 2 | Blender | **7** | Chăn, gối, ghế mềm thật; lưới 60k tam giác cho 9 món là dày. | Giữ hình; giảm lưới (decimate) + LOD. | audit-interior-t5-close.jpg |
| Cối nước + máng (wheel) | 144 / 39 020 / 39 020 | 2 / 10 | Standard×12 | màu + bump (512 px, sinh bằng code) | 0 | code | **7.5** | Bánh xe có nan, gàu, trục: điểm nhấn tốt. 39k tam giác, 10 lượt vẽ. | Gộp + LOD; phần bờ kè 23,6k tam giác nướng thành atlas. | audit-wheel-t4.jpg |
| Trại bậc 0 (lều, vạc, khúc gỗ) | 6 063 / 0 / 0 | 4 / 0 | Standard×4 | màu + bump (512 px, sinh bằng code) | 0 | code | **6** | Vạc và lửa dễ thương; lều là lăng trụ kem phẳng, không có nếp vải. | Làm lại lều trong Blender (nếp vải, dây, cọc). | audit-camp-t0.jpg |
| Cầu (bridge) | 1 836 / 48 800 / 48 800 | 2 / 4 | Standard×7 | màu + bump (512 px, sinh bằng code) | 0 | code | **6** | Đọc được là cầu gỗ; bậc 2+ tốn 44k tam giác cho một cây cầu nhỏ. | Làm lại trong Blender + LOD (đích ≤ 4k). | audit-bridge-t3.jpg |
| Bến + nhà thuyền (dock) | 144 / 3 196 / 3 196 | 2 / 5 | Standard×7 | màu + bump (512 px, sinh bằng code) | 0 | code | **bến 6.5 / nhà thuyền 4** | Ván bến ổn. Nhà thuyền là hộp trắng phẳng, mái vân gỗ kéo giãn, cỏ đâm xuyên mái. | Làm lại nhà thuyền trong Blender; sửa cỏ xuyên mái. | audit-dock-t4.jpg |
| Chuồng gà (coop) | 144 / 704 / 704 | 2 / 5 | Standard×10 | màu + bump (512 px, sinh bằng code) | 2 | code | **5** | Hộp nhỏ mái dốc, vân gỗ to lộ rõ là texture lặp. | Làm lại trong Blender. | audit-coop-hens-t2.jpg, audit-hens.jpg |
| Vườn rau + hàng rào (garden) | 132 / 29 872 / 29 872 | 3 / 3 | Standard×6 | màu + bump (512 px, sinh bằng code) | 1 | code | **6.5** | Luống, bắp cải, ngô, hàng rào đọc rõ; rau tốn 25,7k tam giác. | Rau thành instancing + LOD; giữ bố cục. | audit-garden-t3.jpg |
| Vườn trăng / cây ăn thịt | 144 / 17 652 / 17 652 | 2 / 19 | Standard×24 | màu + bump (512 px, sinh bằng code) | 0 | code | **chưa chấm** | Chưa chụp được cận cảnh rõ. | Chụp và chấm ở giai đoạn B; 19 lượt vẽ cần gộp. | chưa chụp |
| Kho gỗ, đống củi (wood) | 408 / 5 572 / 5 572 | 4 / 3 | Standard×5 | màu + bump (512 px, sinh bằng code) | 1 | code | **6.5** | Mái che và củi xếp gọn, đúng chất mộc. | Giữ; gộp vào atlas công trình nhỏ. | audit-wood-t3.jpg |
| Sân: dây phơi, đồ hiên (yard) | 0 / 5 956 / 5 956 | 0 / 6 | Standard×10 | màu + bump (512 px, sinh bằng code) | 1 | code | **6.5** | Hiên, thùng gỗ, dây đèn màu tạo sinh khí. | Giữ; gộp. | audit-yard-paths-t4.jpg |
| Lối đi: sỏi cuội (paths 2-3, 3+) | 0 / 217 200 / 217 200 | 0 / 1 | Standard×2 | màu (512 px, sinh bằng code) | 0 | code | **6.5** | Sỏi tròn xếp tay trông ổn, nhưng 2 715 viên × 80 tam giác = 217k: thứ đắt nhất trên đảo dựng hết. | Thay: dải lát nướng (màu + normal/AO từ bản chi tiết) + vài trăm viên nổi có LOD (đích ≤ 12k). | audit-yard-paths-t4.jpg |
| Lối đi: lối mòn, đá bước, hoa ven lối | 2 390 / 33 788 / 33 788 | 1 / 2 | Standard×4 | màu + bump (512 px, sinh bằng code) | 0 | code | **6** | Hoa ven lối đẹp ở gần; 34k tam giác. | Instancing + LOD. | audit-sites-t0.jpg, audit-yard-paths-t4.jpg |
| Đèn đường + giỏ hoa (paths) | 9 216 / 11 532 / 11 532 | 1 / 6 | Standard×6, Points×1 | màu + bump (512 px, sinh bằng code) | 0 | code | **ngày 6.5 / đêm 7** | Cột đèn mảnh, ban đêm ánh vàng ấm rất đúng art bible. | Giữ; gộp cột + giỏ thành instancing. | audit-lamps-night.jpg |
| Cối xay gió (mill) | 264 / 18 982 / 18 982 | 3 / 9 | Standard×12 | màu + bump (512 px, sinh bằng code) | 1 | code | **5.5** | Tháp đá là lưới khối vuông đều tăm tắp, mái nón vân gỗ bị kéo nhòe; cánh quạt mảnh. | Làm lại trong Blender (đá cuội lệch, mái ngói, cánh vải). | audit-mill-t3.jpg |
| Vòng đá, đài ngắm sao (stones) | 4 908 / 17 194 / 17 194 | 5 / 11 | Standard×13, Basic×2 | màu + bump (512 px, sinh bằng code) | 2 | code | **6** | Cột đá bầu bĩnh, màu lam xám hợp; bề mặt trơn, ít dấu vết cổ. | Làm lại nhẹ trong Blender (nứt, rêu, cổ ngữ nướng). | audit-stones-t3.jpg |
| Nấm phát sáng (instancing) | 750 / 4 500 / 4 500 | 2 / 2 | Standard×2 | không (màu đỉnh / màu phẳng) | 2 | code | **6.5** | Chấm màu nhỏ vui mắt. | Giữ. | audit-stones-t3.jpg |
| Chuông gió, hạc giấy treo, bình tưới, biển | 12 / 12 / 12 | 1 / 1 | Standard×14, Shader×1 | màu (512 px, sinh bằng code) | 0 | code | **chưa chấm** | Ẩn ở save thử. | Chấm ở giai đoạn B. | chưa chụp |
| Vòm bảo vệ (ward) + trụ phòng thủ | 1 032 / 1 032 / 1 032 | 7 / 7 | Shader×1, Standard×5, Basic×2 | không (màu đỉnh / màu phẳng) | 1 | code | **trụ 4 / vòm chưa chấm** | Trụ là hình trụ xám trơn với khối tám mặt tím: giống vật giữ chỗ. | Làm lại trụ trong Blender (đá khắc cổ ngữ, tinh thể có đế). | audit-garden-t3.jpg |
| Bầu trời (vòm) | 2 976 / 2 976 / 2 976 | 1 / 1 | Shader×1 | không (màu đỉnh / màu phẳng) | 0 | code (shader) | **7.5** | Chuyển sắc mềm theo giờ. | Giữ. | audit-sky-clouds-far.jpg |
| Mây | 744 / 744 / 744 | 12 / 12 | Shader×12 | không (màu đỉnh / màu phẳng) | 0 | code (shader) | **7** | Bồng, có bóng tím lúc chiều; 12 lượt vẽ cho 6 đám. | Giữ hình; gộp còn 1-2 lượt vẽ. | audit-sky-clouds-far.jpg |
| Khói, sương, lửa (sprite) | 26 / 24 / 26 | 13 / 12 | Sprite×41 | màu (512 px, sinh bằng code) | 0 | code | **6** | Sương chân thác ổn; mỗi sprite một lượt vẽ. | Thay bằng một hệ hạt instancing (1 lượt vẽ). | audit-waterfall-edge.jpg |
| Lá rơi, đom đóm, hạt bay, mưa, tuyết, sét | 1 380 / 1 380 / 1 380 | 3 / 3 | Standard×2, Points×1, Shader×2, Basic×1 | màu (512 px, sinh bằng code) | 0 | code | **chưa chấm** | Mưa, tuyết, đom đóm không hiện ở 12h trời quang. | Chấm ở giai đoạn B theo thời tiết. | chưa chụp |
| Đảo xa (thẻ) | 10 / 10 / 10 | 1 / 1 | Shader×1 | atlas 1280×512 + mặt nạ | 0 | Blender (L4c) | **7.5** | Gemini PASS vòng 2. | Giữ. | audit-sky-clouds-far.jpg |
| Tomori (VRM) | 35 696 / 35 696 / 35 696 | 18 / 18 | Shader×7, Shader+Shader×11 | texture của VRM | 18 | VRoid (không sửa) | **8** | Nhân vật đọc rõ, viền mềm. | Giữ nguyên model; 29 lượt vẽ do viền MToon. | audit-tomori-front.jpg, audit-tomori.jpg |
| Mũ, áo choàng, tạp dề, đạo cụ cầm tay | 11 944 / 11 944 / 11 944 | 16 / 16 | Physical×17, Standard×59, LineBasic×1 | màu + bump + phát sáng (512 px, sinh bằng code) | 8 | code | **7** | Mũ phù thủy vành lượn là dấu nhận diện tốt. | Giữ hình; đổi MeshPhysical (sheen) sang Standard, gộp. | audit-tomori-front.jpg |
| Phép thuật (hạt, quầng, đạo cụ bay) | 702 / 702 / 702 | 2 / 2 | Shader×2, Basic×1, Sprite×17, Standard×12 | màu (512 px, sinh bằng code) | 0 | code | **6.5** | Đốm tinh linh mềm; phần lớn ẩn ở save thử. | Giữ. | audit-tomori-front.jpg |
| Mèo Mun + bí ngô + khúc gỗ | 3 112 / 5 192 / 5 192 | 15 / 17 | Standard×18 | màu (512 px, sinh bằng code) | 9 | code | **6.5** | Bóng dáng mèo và mắt vàng đọc tốt; thân ghép từ ~14 khối cầu rời. | Gộp thân thành ít lượt vẽ hơn; hoặc làm lại trong Blender. | audit-camp-t0.jpg |
| Gà lửa (6 con) | 0 / 18 504 / 18 504 | 2 / 26 | Basic×8, Standard×18 | không (màu đỉnh / màu phẳng) | 14 | code | **7** | Mào và đuôi lửa là điểm dẫn mắt tốt. 26 lượt vẽ, 18,5k tam giác (riêng mắt 4,6k). | Gộp mỗi con còn 1 lượt vẽ + LOD. | audit-hens.jpg |
| Cá koi (8 con) | 603 / 1 608 / 1 608 | 15 / 40 | Standard×40 | màu + phát sáng (512 px, sinh bằng code) | 0 | code | **7.5** | Tương phản đẹp trên nước sẫm. 40 lượt vẽ cho 8 con. | Instancing hoặc gộp (đích 1-2 lượt vẽ). | audit-koi.jpg |
| Hạc giấy bay (7 con) | 105 / 105 / 105 | 21 / 21 | Standard×24 | không (màu đỉnh / màu phẳng) | 0 | code | **6** | Nhỏ, đúng chất giấy gấp; 21 lượt vẽ cho 105 tam giác. | Một InstancedMesh. | chưa chụp |
| Bé rêu (48 mesh) | 0 / 0 / 0 | 0 / 0 | Standard×48 | màu + bump (512 px, sinh bằng code) | 0 | code | **chưa chấm** | Ẩn ở save thử. | Chấm ở giai đoạn B; gộp. | chưa chụp |
| Bướm, kỳ nhông, cú, giỏ thư, vòng cổ Mun | 384 / 612 / 612 | 2 / 4 | Standard×46 | màu + bump + phát sáng (512 px, sinh bằng code) | 2 | code | **chưa chấm** | Phần lớn ẩn ở save thử. | Chấm ở giai đoạn B. | chưa chụp |
| Cừu mây, chim, bướm đêm, rồng nhỏ, bạn mới | 0 / 4 692 / 4 692 | 0 / 15 | Standard×67, Sprite×1 | màu + phát sáng (512 px, sinh bằng code) | 0 | code | **chưa chấm** | Không chụp được cận cảnh (cừu ẩn, chim bay). | Chấm ở giai đoạn B; chim 24 lượt vẽ khi hiện, cần gộp. | chưa chụp |
| Đồ theo mùa (người tuyết, đống lá, mầm, lọ đom đóm) | 9 023 / 9 023 / 9 023 | 2 / 2 | Standard×9, Basic×1 | không (màu đỉnh / màu phẳng) | 1 | code | **chưa chấm** | Chỉ hiện ở mùa khác. | Chấm ở giai đoạn B theo mùa. | chưa chụp |

Tổng các dòng: 334 526 / 997 824 / 1 573 510 tam giác.

Ghi chú cho bảng:
- Tháp nằm chung lô hình với nhà (cùng các `Batch` gỗ/đá/vữa) nên không tách được số riêng.
- Thông nằm chung bốn `InstancedMesh` với tán lá rộng.
- Đạo cụ I1 (dấu trên đảo): vạch đếm ở hiên, hạc giấy treo, sách trong tháp, đèn sương, cổ ngữ và chóp trên trụ phòng
  thủ là các `InstancedMesh` có `count` theo save (`GrowArt.hooks.marks`); ở save mới chúng có 0 bản nên chưa chấm được.
  Thẻ khu vực và ghim là HTML, không phải lượt vẽ.
- Mèo Mun chỉ thấy nhỏ trong `audit-camp-t0.jpg` và `audit-tomori-front.jpg`; ảnh cận riêng chụp hỏng (mèo bám theo Tomori,
  máy quay bị che) nên điểm 6.5 là tạm.

## Thứ tự làm lại ở giai đoạn B (xấu nhất và đắt nhất trước)

| # | Nhóm | Vì sao trước | Chi phí hiện tại (dựng hết, Thấp) | Đích |
|---|---|---|---|---|
| 1 | Lối sỏi cuội | Đắt nhất: một mình nó bằng khoảng hai phần ba số tam giác của cả save mới ở Thấp | 217 200 tam giác | ≤ 12k, đẹp bằng hoặc hơn |
| 2 | Nhà + tháp (vỏ ngoài, từng bậc) | Tiêu điểm của đảo; 60 lượt vẽ, 44 vật đổ bóng | 177 594 tam giác, 60 lượt vẽ | 1-3 lượt vẽ mỗi bậc, LOD, bản bóng nhẹ |
| 3 | Sinh vật nhiều lượt vẽ: koi, gà lửa, hạc giấy, chim, Mun | Rẻ để sửa, lợi lớn về lượt vẽ | khoảng 125 lượt vẽ | khoảng 12 lượt vẽ |
| 4 | Công trình nhỏ: cầu, cối nước, cối xay gió, nhà thuyền, chuồng gà, vườn, hoa ven lối | Cối xay gió, nhà thuyền, chuồng gà xấu (4-5.5); cầu và cối nước đắt | khoảng 175k tam giác, khoảng 40 lượt vẽ | một atlas chung, ≤ 40k tam giác sau LOD |
| 5 | Thông và cây non | Xấu (4.5 và 3) | nằm trong 103k của tán | đẹp ≥ 7, không thêm tam giác |
| 6 | Đáy đảo + lòng đảo | Xấu (5), trái art bible mục 4 | 40k tam giác, 19 lượt vẽ | khối đá nứt, AO nướng, LOD |
| 7 | Mây, khói, sương (sprite) | Lượt vẽ | 24 lượt vẽ | 2-3 lượt vẽ |
| 8 | Trụ phòng thủ, lều trại | Xấu (4 và 6), rẻ | nhỏ | đẹp ≥ 7 |
| 9 | Mặt đất mức Cao, nấm, đá, đồ vải | Chỉ là tam giác thừa ở Cao | 327k + 10,7k + 60k | LOD |

Các mục công nghệ đánh dấu "bỏ" hoặc "thay" trong `production/qa/evidence/L4d/tech-audit.md` làm xen vào các vòng trên.
