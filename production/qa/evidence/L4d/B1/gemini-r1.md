Đánh giá vòng **B1** (dựng lại nhà + tháp trong Blender) dựa trên [perf.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/perf.md), đối chiếu với [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) (§1, §2, §4, §8) và 16 ảnh chụp kiểm tra:

### Điểm số (trên 10)
- **Nhà cũ:** **6.5 / 10**
- **Nhà mới (B1):** **7.8 / 10** — Bước nhảy vọt rất rõ về phom dáng thủ công, độ sạch hình học và hiệu năng (bậc 5 dựng hết từ ~177k tam giác / 58 draw call xuống còn ~11k–26,7k tam giác / 18 draw call, riêng vỏ nhà chỉ 2 draw call; mesh đổ bóng giảm từ 42 xuống 8 ở mức Cao). Tuy nhiên vẫn còn vài lỗi **P1** dễ thấy ngay ở ảnh cự ly gần và mặc định nên chưa thể duyệt ngay.

---

### Đánh giá theo tiêu chí [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) §8
- **(a) Đọc rõ tiêu điểm dưới 1 giây:** Đạt một phần (tách nền tốt ở [compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-default-max-high.jpg), nhưng đường nóc bị khuyết bậc giữa chừng làm gãy silhouette).
- **(b) Đồng bộ màu giờ và mùa:** Đạt ở thu 12h, 18h ([compare-close-t5-18h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-18h.jpg)) và 22h ([compare-close-t5-22h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-22h.jpg)); mùa đông (tuyết `addSnow` trên mái mới) và mưa chưa có ảnh nên chưa chấm.
- **(c) Nhất quán phong cách thủ công cổ tích:** Chưa đạt hoàn toàn do khuyết nóc, mảng vá vàng `t1` tràn sang `t2`, dây cờ xuyên mái hiên và độ tương phản sọc đen-trắng quá gắt trên ống khói.
- **(d), (e), (f), (g):** Không thuộc phạm vi sửa của B1 (chỉ ghi nhận cành cỏ/chân Linh ở hiên thuộc vòng sau theo [perf.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/perf.md)).

---

### Danh sách lỗi & cách sửa cụ thể

#### P0 (Chặn hoàn toàn)
- Không có.

#### P1 (Bắt buộc sửa trước khi PASS)
1. **Thanh nóc mái chính bị đứt/tụt bậc đột ngột ở ~1/3 chiều dài phía ống khói**
   - *Vị trí:* [compare-close-t1-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t1-high.jpg) đến [compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-high.jpg), [compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-default-max-high.jpg), [after-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/after-gable-t5-high.jpg), [blender-house-previews.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/blender-house-previews.jpg).
   - *Hiện trạng:* Ở khoảng ~35% phía bên trái (phía ống khói), thanh úp nóc gỗ sẫm biến mất/tụt xuống rồi bất ngờ nhô cao thành một bậc vuông 90° chạy tới đầu hồi bên phải, làm gãy đường cong nóc võng trên đường chân trời của nhà chính.
   - *Cách sửa:* Trong `blender/house.py`, kéo dài thanh úp nóc (`ridge cap`) chạy liên tục trọn vẹn từ đầu hồi trái (sát ống khói) tới đầu hồi phải theo đúng đường cong võng `0.16`, không cắt đoạn hay tụt bậc giữa mái.

2. **Miếng vá vàng chói ở bậc 1 (`t1`) trông như nhựa và bị lòi thừa sang bậc 2 (`t2`)**
   - *Vị trí:* [compare-close-t1-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t1-high.jpg), [compare-close-t2-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t2-high.jpg), [blender-house-previews.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/blender-house-previews.jpg).
   - *Hiện trạng:* Ở `t1`, miếng vá gỗ 4 thanh trên mái có màu vàng tươi quá chói, lệch bảng màu gỗ mộc. Sang `t2` khi 2 cửa sổ mái đã dựng, một nửa miếng vá vàng này vẫn lòi ra ngay bên trái cửa sổ mái phải.
   - *Cách sửa:* Trong `blender/house.py`, giới hạn miếng vá mái tạm chỉ nằm ở dải chỉ số bậc `1-1` (tắt hẳn khi lên `t2`), đồng thời hạ độ bão hòa về tông gỗ ván dịu `#a0704c` với khe ván tối nhẹ để hòa vào mái.

3. **Dây cờ tam giác tím dưới hiên đâm xuyên qua mép dưới mái hiên**
   - *Vị trí:* [after-porch-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/after-porch-t5-high.jpg), [compare-roof-open-t5.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-roof-open-t5.jpg), [compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-high.jpg).
   - *Hiện trạng:* Hàng tam giác tím của dây cờ hiện xuyên thẳng từ mặt trên lớp ngói cuối của mái hiên, trông như gai nhọn mọc trên ngói (trong khi dải đèn tròn 18h/22h treo dưới mép lại bình thường).
   - *Cách sửa:* Chỉnh nhẹ mép trước mái hiên trong `blender/house.py` lùi lại / nâng nhẹ mũi hiên khớp độ hở cũ, **hoặc** dịch tọa độ dây cờ trong `dao-coi-nuoc.html` ra trước (`+Z` ~0.08–0.12) và xuống dưới (`-Y` ~0.05) để dây cờ treo lọt hẳn bên dưới diềm mái.

4. **Ống khói đá hộc tương phản sọc đen-trắng quá gắt ("vằn ngựa")**
   - *Vị trí:* [compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-high.jpg), [after-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/after-gable-t5-high.jpg), [compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-default-max-high.jpg).
   - *Hiện trạng:* Các lớp đá mỏng xếp ngang trên ống khói có khe vữa/AO gần như đen kịt kẹp cạnh viền đá quá sáng, tạo thành nhiễu sọc ngang tương phản mạnh ở cả tầm gần lẫn tầm mặc định, tách rời khỏi chất vẽ màu nước ấm dịu của cỏ cây và gỗ xung quanh.
   - *Cách sửa:* Trong `blender/trim_sheet.py` và `blender/house.py`, nâng độ sáng đáy khe vữa / giảm độ sâu AO nướng ở ống khói để khe không sập đen, kéo tông đá về xám ấm `#8f8880` / `#7d766e` đúng bảng màu §2, và giảm nhẹ độ gắt của normal bevel trên dải đá hộc.

---

#### P2 (Nên cải thiện để đạt chất lượng 8.5–9/10)
1. **Hoa trong bồn cửa sổ còn giống bi màu trơn:** Trong [after-porch-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/after-porch-t5-high.jpg), hoa ở bồn cửa sổ là các hình cầu trơn nhiều màu xếp hàng (kế thừa từ bản cũ). *Cách sửa:* Thay bằng cụm cánh hoa nhỏ/lá low-poly dẹt xếp lệch để nhìn gần giống khóm hoa thật hơn.
2. **Đá móng nhà và thân tháp hơi lạnh và sáng đều:** Trong [compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-high.jpg), [compare-back-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-back-t5-high.jpg) và [blender-trim-sheet.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/blender-trim-sheet.jpg), đá xây hàng hơi ngả xám trắng lạnh và viền vát đều tăm tắp. *Cách sửa:* Pha ấm nhẹ về `#8f8880` / `#7d766e` và thêm chút rêu/đất ẩm chân tường sát mặt đất.
3. **Rêu trên mái ngói nhà chính hơi mảnh:** Ngói mới sạch và có chiều sâu, nhưng mảng rêu `#5f6c34` hơi nhạt so với "ngói nâu rêu" (§2). *Cách sửa:* Tăng nhẹ cụm rêu mềm quanh chân ống khói, hốc cửa sổ mái và rìa mái.
4. **Điểm chưa kiểm chứng trong ảnh B1:** Chưa có ảnh mùa đông (kiểm tra lớp tuyết `addSnow` trên ngói mới), thời tiết mưa/giông, chuyển động zoom đổi LOD và phần chóp trăng lưỡi liềm đỉnh tháp (bị mây che/cắt mép trong [compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-default-max-high.jpg) và [blender-house-previews.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/blender-house-previews.jpg)).

---

### Những điểm làm tốt và cần giữ nguyên
- **Sạch bóng hoàn toàn 4 khối nêm trắng trên mái & tường bậc thang khi mở mái:** Trong [compare-close-t2-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t2-high.jpg)–[t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-high.jpg) và [compare-roof-open-t5.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-roof-open-t5.jpg), má cửa sổ mái áp khít mái, tường đầu hồi khi mở mái đã vát chéo phẳng phiu khung gỗ rất gọn.
- **Mặt sau tháp và chóp ngói đá phiến:** Trong [compare-back-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-back-t5-high.jpg), lỗi tam giác đen/z-fighting ở chóp tháp cũ biến mất hoàn toàn; ngói đá phiến xếp tầng, con sơn dưới mái, ban công gỗ và cửa sổ có bệ/lanh tô trông rất chắc chắn.
- **Hình khối mái võng, đuôi kèo & kết cấu gỗ vát cạnh:** Mép mái hất nhẹ, các hàng ngói nổi bậc thật, khung gỗ xà/kèo vát cạnh và AO nướng khe kẽ tạo cảm giác mô hình thủ công vượt trội bản cũ.
- **Tỷ lệ thọn và dáng bất đối xứng của ống khói:** Hình khối thuôn dần từ chân lên miệng và ống khói đất nung đôi trên đỉnh ở [after-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/after-gable-t5-high.jpg) rất có hồn (chỉ cần dịu tương phản vật liệu lại).
- **Ánh sáng cửa sổ 18h & 22h + độ ổn định LOD:** Đèn cửa sổ phát sáng ấm rõ khung song gỗ ở [compare-close-t5-18h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-18h.jpg) và [compare-close-t5-22h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-22h.jpg); ở mức Thấp ([compare-close-t5-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-close-t5-low.jpg), [compare-default-max-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/compare-default-max-low.jpg)), LOD1/LOD2 giữ phom cực kỳ tốt trong khi giảm mạnh tam giác và draw call.

VERDICT: FAIL
