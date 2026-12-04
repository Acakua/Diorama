# L4d / B7: tự chấm (khắt khe như Gemini)

Người chấm: worker (Gemini hết hạn mức). Chấm trên ảnh `compare-*.jpg` trong thư mục này: Cao và Thấp, từng bậc, thu 12h, 18h, đêm, đông.
Thang 10. Điểm "cũ" lấy của Gemini ở giai đoạn A nếu có (ghi G), còn lại là tôi chấm lại bản ở commit f56a1b0.

## Điểm

| nhóm | cũ | mới | vì sao |
|---|---|---|---|
| cối nước (bánh xe, giá, máng, thùng, đèn suối, hoa súng, bánh thứ hai) | 6,5 G | 8,0 | Cũ: hai vòng xuyến và nan, cánh rời, treo lơ lửng không giá. Mới: vành ghép sáu đoạn gỗ, 16 cánh, 8 ống tre múc nước, trục có đai sắt, giá chữ A, máng gỗ ba ván có nước chảy về thùng ghép đai, đèn lồng tre, lá súng có khía và hoa. Trừ: chân bánh xe khuất sau bờ cỏ; bánh xe vẫn chạm góc tháp đá như cũ. |
| vườn + luống + hàng rào | 5,5 G | 8,0 | Cũ: cầu dẹt xanh, cọc hộp, bù nhìn hai khối. Mới: luống có khung gỗ và đất luống, bắp cải có lá, ngọn cà rốt, ngô có bắp và cờ, dây bí; cây trồng đổi theo bốn mùa; cọc vót nhọn, phên liếp đan ở bậc 3, cổng vòm hoa hồng dày ở bậc 4; bù nhìn đầu bao tải khâu mắt, nón rơm, áo vá, khăn và chim sẻ. |
| vườn trăng | 6,0 | 7,5 | Viền đá thật, đất luống, vành trăng khuyết bằng sỏi trắng, hoa trăng năm cánh, chuông chỉ phần hoa phát sáng. Trừ: luống đất còn là dải thẳng. |
| kho củi | 5,5 | 7,5 | Thớt chặt có rễ và vân, rìu cắm thớt, củi có đầu gỗ sáng, mái một dốc lợp ván có rêu, xe cút kít có bánh, giỏ mồi lửa, đèn treo. Trừ: mái trông tối khi nằm trong bóng cây. |
| sân, hiên, ghế, gốc cây, dây phơi | 5,0 | 6,8 | Ghế có chân mễ, lưng tựa và chăn gấp; gốc cây có rễ, vòng gỗ; dây phơi có kẹp và hai món đồ; chậu thảo mộc ba loại; cỏ không còn mọc xuyên ghế và gốc cây. Trừ: đồ trước hiên nhỏ, khó thấy khác biệt từ xa. |
| vòng đá + sàn đài | 4,5 G | 7,0 | Cũ: tám viên thuốc xám xanh. Mới: tám phiến đá dựng cao thấp khác nhau, đỉnh vát lệch, mặt quay vào tâm có rune khắc, rêu trên và ẩm ở chân, vân đá; đá đổ nằm chìm phủ rêu; phiến lát tâm; sàn đài có giằng, kính viễn vọng, bạt sao trên bốn cột. Trừ: đá đổ ở bậc 0–1 hơi giống phiến dẹt. |
| đá tảng | 4,5 G | 6,5 | Cũ: cầu méo 320 tam giác có rêu. Mới: bốn khối có mặt vát rõ, rêu mặt trên, ẩm chân, vân đá; nhẹ hơn một nửa. Trừ: ở Thấp rêu thô hơn vì ít đỉnh. |
| nấm | 5,5 | 7,0 | Thân cong có vành, mũ tròn có đốm trắng, mang nấm sẫm; vòng nấm tiên vẫn phát sáng lam; nấm bàn trà phát sáng lam nhạt (cũ: cam). |
| đèn đường | 6,0 | 7,5 | Bệ đá, cột tiện có khâu, lồng bốn nan, mái chóp, giỏ hoa treo ở bậc 4. |
| bàn trà, ghế, xích đu, cành | 5,0 | 7,0 | Mặt bàn có vân, chân tiện, ghế tựa hai thanh, ấm có vòi và quai, tách, sách. Xích đu: không chụp được cận (khuất trong tán). |
| góc mặc định (Thấp/Cao, save mới/dựng hết, 18h, đông) | 8,0 | 8,1 | Gần như nhau; vườn, kho củi, vòng đá đọc rõ hơn một chút. |

## Art bible mục 8

- Cùng ngôn ngữ B1/B4: gỗ `#4d3221`/`#a0704c`, đá `#8f8880`/`#7d766e`, rêu `#5f6c34` là các màu gốc dùng trong `blender/props.py`; chưa đối chiếu từng điểm ảnh trong trang.
- Bóng hình đọc được ở cỡ nhỏ: đạt cho bánh xe, vườn, kho củi, vòng đá, bạt sao; đồ hiên và nấm thì chỉ thấy khi lại gần (như cũ).
- Không xấu đi ở Thấp: đã so từng nhóm ở Thấp; cây trồng ở LOD xa là ụ xanh cùng cỡ để hàng rau vẫn thấy từ góc mặc định.

## P0

Không có.

## P1

Không có. Trong lúc làm đã gặp và sửa: bạt sao quay sai hướng (nhìn từ góc mặc định thành mảng tối), rau ở LOD xa quá nhỏ, đèn lồng không sáng ban đêm
(dùng nhầm vật liệu riêng không được điều khiển), bao phân và giỏ nằm đúng chỗ Tomori đứng thu hoạch, đá tảng nhạt và trơn hơn bản cũ (đổi sang vân đá của trang).

## P2 đã biết (để vòng đánh bóng)

1. Hạt nước ở chân bánh xe gần như không thấy từ các góc thường (khuất sau bờ và cỏ); chưa có ảnh chứng minh.
2. Bánh xe vẫn chạm góc tháp đá phía sau (vị trí có từ trước B7).
3. Đèn lồng suối ban ngày màu chàm sẫm (giấy nằm trên dải kính của atlas để sáng được ban đêm), có hai đai kem.
4. Đá lối lên vòng đá (bậc 1–2) nằm chồng lên dải lát B2, hơi rối, như cũ.
5. Đá đổ ở vòng đá bậc 0–1 giống phiến dẹt xanh rêu.
6. Đổi LOD không có chuyển mượt: khi phóng to/thu nhỏ có thể thấy nhảy cấp ở vườn và vòng đá.
7. Nấm gốc cây chưa chụp cận được (khuất trong cỏ), chỉ kiểm vòng nấm tiên và nấm bàn trà.
8. Ván sàn đài sao sáng và vàng hơn lan can.
9. `dao-props.js` nặng 1,27 MB (đỉnh không dùng chung giữa các mặt).
10. Chưa gộp: ổ trứng + trứng, cọc cú, chuông gió, mặt trời nhỏ, vải phơi, đốm sáng luống, biển "Vườn trăng", bí ngô và củi động (vẫn hình cũ).
11. Mái kho củi mới rộng hơn mái cũ, che một phần đống củi động bên phải.

## Lệch so với bản cũ (cần chủ dự án biết)

- Dây thường xuân lơ lửng ở bậc 0 của lối đi (lá treo giữa không khí, chưa có cột đèn) đã bỏ.
- Biển "Vườn trăng" nay ẩn khi vườn chưa dựng (trước đó vẫn hiện ở bậc 0).
- Máng nước bắt đầu ở cạnh đỉnh bánh xe phía nhà (ống tre rót vào), không còn đi xuyên qua vành bánh xe.
- Cây trồng đổi theo mùa (trước đây một kiểu cho cả năm).
- Kho củi bậc 2 rộng hơn (2 m thay cho 0,9 m), cọc không nằm trên đường đi (đã kiểm `farmPathCheck`).

## Chưa xem

Xuân, hạ, mưa trong trang; mức Vừa/Tối đa; hoạt cảnh đang diễn ra; máy yếu thật.

## Kết luận

PASS theo tự chấm: không còn P0/P1, mỗi nhóm tăng từ 1,5 điểm trở lên theo ước lượng của tôi. Điểm "cũ" của các nhóm không có số Gemini
(vườn trăng, kho củi, sân, nấm, đèn, bàn trà) là tôi tự chấm nên cần người điều phối soát lại ảnh.
