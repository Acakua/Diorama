# L4a vòng 4 — Gemini chấm vòng 3: 6/10, ngang tán cũ (6/10). Còn thiếu để PASS:

Ảnh: `production/qa/evidence/L4a/r3-*`. Góc rộng ~7/10, hạ ~6.5, thu cận ~5.5, **xuân cận ~4.5**.
Lưu ý: `dao-crowns.js` vòng 3 là 152 KB (brief cũ nhắm < 60 KB): cố giảm lại (ít đỉnh trùng, chỉ
POSITION/NORMAL/COLOR_0, không TEXCOORD nếu không cần, lượng tử hóa nếu exporter hỗ trợ).

1. **Màu theo từng lá, không theo mảng (thu)**: hiện 15–20 lá cạnh nhau cùng đỏ hoặc cùng vàng thành
   "mũ màu". Băm (hash) độc lập theo chỉ số từng lá trong Blender → kênh alpha/lean: ~20% đỏ thẫm,
   ~45% cam hổ phách, ~35% vàng ấm, rải đều trong một tán như ở mức Cao.
2. **Xuân không được giống tuyết**: mảng trắng/xám trên đỉnh tán xanh (cây sát ao, cây tiền cảnh) đọc
   như tuyết. Tìm xem màu trắng đó từ đâu (hoa xuân trên tán? `crownTint`? màu mùa?). Hoa xuân phải là
   hồng đào ấm rõ sắc (#f29cb8–#f7bfd0) điểm xuyết từng lá, không phủ mảng; tán xanh có biến thiên
   sáng-tối ~10–15% giữa các lá.
3. **Lá mềm hơn**: biên lá bầu dục bo đầu hoặc 2–3 thùy tròn, khum nhẹ, xoay/cỡ ngẫu nhiên 0,75–1,35;
   bỏ đầu nhọn kiểu vảy thông.
4. **Pháp tuyến cầu**: 75–85% hướng từ tâm cụm + 15–25% mặt lá (Data Transfer hoặc tính bằng bpy).
5. **18h không tối bùn mặt dưới**: AO lõi chỉ ~0.7, không sập; nếu cần, nâng nhẹ sáng tối thiểu của tán
   ở shader foliage qua uniform có sẵn (không thêm chương trình mới).

Done when: ảnh r4-* (cùng bộ như r3: low iso 12/18, wide 12, summer, spring, high iso 12), kích thước
dao-crowns.js, perfReport low, check-page 0 failed. Tự chấm skill mục 8 rồi báo. Không commit.
