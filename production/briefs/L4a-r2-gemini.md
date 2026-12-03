# L4a vòng 2 — Gemini chấm tán mới: FAIL (cũ 7/10, mới 4/10)

Ảnh: `production/qa/evidence/L4a/` (A-old-*, B-new-*, C-new-high-*). Đo ở 1080p mức Thấp: 334 lượt vẽ,
721k tam giác (trước 594k: tán 560 tam giác × ~194 bản, cả trong pass bóng). Console sạch, check-page 0 failed.

Gemini (art director), tóm tắt:
- Góc rộng tạm ổn; góc iso trông như **đất nặn/sáp mịn/bông cải**: mỗi múi một màu phẳng, không chuyển
  sắc, không bóng kẽ; 18h các múi bệt lại. Múi quá to so với cỏ và lá rụng; vài mảnh tán lơ lửng tách rời.

Sửa:
1. **AO đỉnh mạnh hơn**: rãnh giữa các múi và nửa dưới/lõi 0.45–0.60, chóp múi hướng lên 1.0 (trang
   cho phép >1 qua màu xám nếu cần, nhưng giữ ≤1 trong file).
2. **Biến thiên theo từng múi nhỏ** nướng vào màu đỉnh (nhân với màu mùa): múi rìa ngoài/trên sáng hơn,
   xen múi lùi vào trong tối hơn (~0.8). Cân nhắc chút nhiễu đốm theo đỉnh để bề mặt có chất nỉ/xốp.
3. **Hình**: múi bớt tròn kiểu gối; thành lớp chùm lá hơi dẹt, viền ngoài có khía/góc gãy nhỏ. Auto
   Smooth ~35–45° để ánh sáng bắt từng mảng.
4. **Kích thước**: múi nhỏ đi 30–40%, 14–20 chùm nhỏ thay vì 7–9 múi to, trong ngân sách ≤800 tam giác
   mỗi biến thể; không có mảnh tách rời. Giữ bán kính tổng như cũ (đã chuẩn hóa trong `loadCrowns`).
5. Ngân sách: ưu tiên ~500–700 tam giác (mức Thấp đang 721k tam giác; tán chiếm ~110k/pass).

Done when: ảnh xem trước mới cạnh tán cũ + ảnh trong trang (low, iso 12h và 18h) lưu vào
`production/qa/evidence/L4a/r2-*`, check-page 0 failed. Claude sẽ đưa lại Gemini chấm.
