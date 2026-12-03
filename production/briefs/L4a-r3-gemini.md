# L4a vòng 3 — Gemini chấm vòng 2: FAIL nhưng tiến bộ (cũ 6/10, v1 4/10, v2 5/10)

Ảnh: `production/qa/evidence/L4a/r2-*`. Vòng 2 đọc như **sao origami / quả cầu gai cạnh sắc**, ở
góc iso; góc rộng thì viền tán đã gãy nhịp tốt.

Sửa (giữ ~700 tam giác đục, không alpha):
1. **Lá nhỏ, nhiều, mềm**: thay ~20 sao 5 cánh to (sống gồ nhọn) bằng **100–140 mảnh lá nhỏ** dạng
   giọt nước / thoi cong / 3 thùy, 4–6 tam giác mỗi mảnh, cỡ ngẫu nhiên 0,6–1,3×, xếp lợp như ngói, bỏ
   sống gồ giữa lá.
2. **Pháp tuyến mềm**: smooth shading + Data Transfer normal từ ellipsoid trơn bao tán (pha ~70% hướng
   tâm + 30% mặt) để ánh sáng trượt êm như len nỉ/rêu, không mảng sáng-tối cắt gắt.
3. **Biến thiên màu trong một tán**: trang nhân màu đỉnh (xám) với màu mùa của từng instance, nên mỗi tán
   một màu. Thêm vào trang một **biến thiên sắc độ theo đỉnh** cho tán (ví dụ thuộc tính `tint` hay
   dùng kênh đỏ/xanh của COLOR_0 làm hệ số ấm-lạnh, shader foliage pha màu mùa về đỏ/vàng theo hệ số
   đó) để trong một tán đốm vàng/cam/đỏ đan xen như ở mức Cao. Chỉ đổi uniform/thuộc tính, không thêm
   chương trình shader mới cho mức khác; giữ nguyên mùa xuân/hạ/đông đúng màu. AO lõi/khe tối thêm 20–30%.
   Không để mảnh lá cụm này đâm xuyên cụm kia.
4. **Lõi bất đối xứng**: bóp lõi thành khối gồ lệch, thấp hơn lớp lá; lá viền ngoài nghiêng nhiều góc
   để phá đường tròn đều khi nhìn iso.

Done when: ảnh `r3-*` như vòng 2 (low iso 12h, 18h, wide 12h, high iso 12h, cả mùa hạ low iso 12h),
check-page 0 failed, perfReport low ghi lại. Tự chấm skill mục 8 rồi báo.
