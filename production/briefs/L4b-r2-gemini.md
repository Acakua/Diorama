# L4b vòng 2 — Gemini: FAIL nhẹ (trước 8/10, sau 7/10). Góc rộng gần như không mất; góc iso mất.

Ảnh: `production/qa/evidence/L4b/` so với `production/qa/evidence/L4a/r4-*`. Số đo vòng 1 tốt
(760k → 470k tam giác, bóng 294k → 86k, vật đổ bóng 81 → 22): giữ các bước 1 và 3.

Sửa:
1. **[P1] Tán nhẹ ở Thấp thô và hoa xuân loang mảng**: lá phóng to thành phiến đa giác to; hoa hồng
   xuân to theo thành mảng. Giữ ~75% lá, phóng to chỉ +8–10% (hoặc 60% lá nhưng phóng ≤ +15%). Lá hoa
   xuân giữ cỡ 1,0× (hoặc 0,9×), không phóng. Claude còn thấy: tán thu ở Thấp gần như chỉ còn cam —
   mất lá đỏ thẫm và vàng xen kẽ của r4; giữ đúng kênh lean (đỏ/vàng) khi chọn lá cho bản nhẹ.
2. **[P2] Cỏ 2 lá thưa, lộ đất**: tăng bề rộng gốc lá cỏ +15–20% ở Thấp (không thêm tam giác), hoặc 3 lá
   ở vùng giữa (sân, ao, nhà) và 2 lá ở rìa đảo.
3. **[P3, tùy]** bóng tán: 2–3 cầu dẹt lệch tâm thay 1 cầu nếu rẻ.
4. **Ngân sách còn thiếu** (250k / 200): làm thêm các mục không làm xấu hình trong bảng "What is still
   needed": đá — mesh nhẹ cho Thấp và cho bóng; thân cây — ít cạnh hơn ở Thấp và trong bóng. Mesh
   nhẹ dựng bằng Blender (decimate có kiểm soát, giữ dáng) hoặc trong trang nếu đơn giản. **Không** tắt
   viền mực của Tomori (giữ nét nhân vật). Gộp thêm lượt vẽ ở góc rộng nếu có đồ tĩnh cùng vật liệu.

Done when: ảnh `production/qa/evidence/L4b/r2-*` cùng bộ góc, `perf.md` thêm mục vòng 2, check-page
0 failed. Không commit.
