Đánh giá **vòng B1 — Lượt 2** (nhà + tháp dựng lại trong Blender), đối chiếu [perf.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/perf.md) (mục *Vòng 2*), [gemini-r1.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/gemini-r1.md), [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) (§2, §4, §8) và toàn bộ 15 ảnh kiểm tra vòng 2.

---

### Điểm số: **8.8 / 10**
*(So với nhà cũ 6.5/10 và vòng 1 7.8/10)* — Toàn bộ 4 lỗi P1 và các góp ý P2 chính ở vòng 1 đều đã được xử lý gọn gàng; hình khối mái, chất liệu đá–gỗ–ngói, nội thất mở mái, ánh sáng 18h/22h, lớp tuyết mùa đông trên mái chính và độ ổn định giữa LOD0/LOD1/LOD2 đều đạt chuẩn mỹ thuật của dự án.

---

### Tình trạng 4 lỗi P1 của vòng 1

1. **Thanh nóc mái chính bị đứt/tụt bậc ở ~1/3 phía ống khói — ĐÃ SỬA (FIXED)**
   - Trong [r2-compare-close-t1-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t1-high.jpg)–[t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t5-high.jpg), [r2-compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-default-max-high.jpg), [r2-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-gable-t5-high.jpg) và [r2-tower-top-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-tower-top-t5-high.jpg), thanh úp nóc gỗ sẫm giờ chạy liền mạch từ đầu hồi trái (sát ống khói) tới đầu hồi phải theo đúng đường cong võng 0,16, không còn khuyết hay tụt bậc.

2. **Miếng vá vàng chói ở bậc 1 (`t1`) lòi sang bậc 2 (`t2`) — ĐÃ SỬA (FIXED)**
   - Ở [r2-compare-close-t1-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t1-high.jpg), miếng vá tạm chuyển thành dải ván gỗ ấm `#a0704c` có khe ván tự nhiên, hòa với ngói nâu.
   - Sang [r2-compare-close-t2-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t2-high.jpg) và bảng bậc 2 trong [r2-blender-house-previews.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-blender-house-previews.jpg), miếng vá đã tắt hoàn toàn, không còn lòi sang `t2`.

3. **Dây cờ / dây pha lê đâm xuyên qua mái hiên — ĐÃ SỬA (FIXED)**
   - Trong [r2-porch-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-porch-t5-high.jpg), [r2-compare-roof-open-t5.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-roof-open-t5.jpg) và [r2-compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t5-high.jpg), dải cờ tam giác và chuỗi pha lê tím (`CR`) đều treo gọn bên dưới diềm/xà hiên; mặt trên ngói mái hiên sạch hoàn toàn, không còn chi tiết nào đâm xuyên.

4. **Ống khói đá hộc sọc đen-trắng quá gắt ("vằn ngựa") — ĐÃ SỬA (FIXED)**
   - Trong [r2-compare-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t5-high.jpg), [r2-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-gable-t5-high.jpg) và [r2-compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-default-max-high.jpg), đá ống khói đã dịu về tông xám ấm `#8f8880` / `#7d766e` với mạch vữa `#6e6156`, độ nổi và AO vừa phải, hòa hợp với tường gỗ và tán lá thu xung quanh.

*(Ghi nhận thêm các P2 vòng 1 đã làm tốt: hoa bồn cửa sổ 5 cánh + lá rủ trong [r2-porch-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-porch-t5-high.jpg), đá móng/chân tháp pha ấm và ngả rêu ẩm sát đất ở [r2-compare-back-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-back-t5-high.jpg), rêu mềm quanh chân ống khói/cửa mái, trăng lưỡi liềm `#d8a63c` rõ nét trong [r2-tower-top-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-tower-top-t5-high.jpg), và lớp tuyết `addSnow` giữ nguyên rãnh ngói trong [r2-winter-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-winter-close-t5-high.jpg).)*

---

### Lỗi mới phát hiện (P0 / P1 / P2)

#### P0 (Chặn hoàn toàn)
- Không có.

#### P1 (Bắt buộc sửa trước khi PASS)
- Không có.

#### P2 (Nhỏ — ghi nhận để tinh chỉnh ở các vòng sau)
1. **Đám mây nền che sau chóp trăng lưỡi liềm ở góc mặc định:** Trong [r2-compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-default-max-high.jpg) và [r2-compare-default-max-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-default-max-low.jpg), một cụm mây nền nằm ngay sau chóp tháp nên trăng vàng `#d8a63c` (vốn đọc rất rõ khi ẩn mây ở [r2-tower-top-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-tower-top-t5-high.jpg)) bị chìm vào nền mây trắng. Có thể nhích vị trí đám mây đó lệch nhẹ khi chỉnh bố cục tổng thể.
2. **Nón tháp mùa đông không bám tuyết:** Trong [r2-winter-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-winter-default-max-high.jpg), nón đá phiến dốc hơn ngưỡng `addSnow` nên giữ nguyên màu xanh xám sẫm giữa khung cảnh phủ tuyết. Về vật lý mái nhọn trút tuyết vẫn hợp lý và tạo tương phản tốt, nhưng nếu muốn đồng bộ hơn có thể thêm chút viền tuyết nhẹ ở diềm nón hoặc giữ nguyên tùy ý đồ mùa đông.
3. **Ngân sách tam giác LOD0 bậc 5 hơi vượt mốc 20k & chưa đo Iris Xe:** `LOD0` bậc 5 đạt 27.554 tam giác (cao hơn mốc 20.000 của skill khoảng 38% do hoa có cánh, lá và đệm rêu ở tầm gần; `LOD1` 9.480 và `LOD2` 2.703 đã rất gọn). Ngoài ra còn 2 mục chưa kiểm ở vòng 2 là Iris Xe và thời tiết mưa/giông.
4. **Chi tiết nền có sẵn ngoài phạm vi B1 (giữ ghi chú cho các vòng sau):** Ngọn cỏ mọc xuyên cát sân/thềm hiên trong [r2-porch-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-porch-t5-high.jpg) và [r2-winter-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-winter-close-t5-high.jpg), cũng như vài ngọn cỏ nhô qua mái chuồng gà ở [r2-gable-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-gable-t5-high.jpg).

---

### Kiểm tra theo tiêu chí [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) §8
- **(a) Đọc rõ tiêu điểm dưới 1 giây:** Đạt (đường nóc liền lạc, tháp + ống khói + mái nhà tách bạch ở cả góc gần, góc mặc định, 18h và 22h).
- **(b) Đồng bộ màu giờ và mùa:** Đạt ở thu 12h, 18h ([r2-compare-close-t5-18h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t5-18h.jpg)), 22h ([r2-compare-close-t5-22h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-close-t5-22h.jpg)) và mùa đông ([r2-winter-close-t5-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-winter-close-t5-high.jpg), [r2-winter-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-winter-default-max-high.jpg)); mưa/giông và xuân/hạ chưa chụp.
- **(c) Nhất quán phong cách thủ công cổ tích:** Đạt (mái võng, ngói nổi bậc, đá ấm có rêu chân tường, đầu hồi mở mái vát chéo sạch sẽ ở [r2-compare-roof-open-t5.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B1/r2-compare-roof-open-t5.jpg), hoa 5 cánh thủ công).
- **(d), (e), (f), (g):** Ngoài phạm vi chỉnh sửa của B1 (giữ nguyên ổn định).

VERDICT: PASS
