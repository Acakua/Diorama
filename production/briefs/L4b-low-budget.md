# L4b — mức Thấp xuống ngân sách: ≤ 250k tam giác, ≤ 200 lượt vẽ, không xấu đi

Kế hoạch: `production/plans/P-lowend.md` (mục tiêu cuối: ≤120k tam giác, ≤120 lượt vẽ, cảnh ≤1 ms trên
1080p Thấp). Người làm: Vector. Đọc trước: `tools/orchestra/vector-skills/web-lowend-perf.md` và
`tools/orchestra/vector-skills/blender-stylized-diorama.md`.

Hiện tại (sau L4a, 1080p Thấp, trưa): 272 lượt vẽ, ~753k tam giác (cả pass bóng), 77 vật đổ bóng.

## Việc
1. Chạy `await __dao.perfReport(['low'])`, lấy top mesh và số tam giác trong pass bóng. Ghi bảng vào
   báo cáo.
2. Cắt theo thứ tự lời nhiều nhất trước, mỗi bước đo lại. Gợi ý (tự kiểm bằng số đo, đừng tin mù):
   - **Pass bóng**: ở Thấp chỉ vật lớn đổ bóng (nhà, cối, cây, đá lớn); cỏ, tấm lá, vật nhỏ < 0,5 đơn
     vị, hàng rào, đồ lặt vặt không đổ bóng. Tán cây có thể đổ bóng bằng một hình rẻ (quả cầu 80 tam
     giác cũ, `customDepthMaterial` không cần) — ví dụ một InstancedMesh ẩn chỉ dùng cho bóng
     (`colorWrite=false`, hoặc layer riêng cho camera bóng) để bóng giữ dáng tròn mà rẻ.
   - **Tán cây**: biến thể LOD ~250 tam giác cho mức Thấp (xuất thêm từ `blender/crowns.py`, cùng màu
     đỉnh/kênh lean), nếu Gemini chấm vẫn đẹp.
   - **Cỏ**: ở Thấp ít instance hơn nhưng cụm dày ở gần lối đi/nhà; hoặc ít lá mỗi cụm.
   - **Gộp lượt vẽ**: đồ tĩnh cùng vật liệu (hàng rào, cọc, ván, đá nhỏ) gộp bằng
     `BufferGeometryUtils.mergeGeometries` hoặc InstancedMesh.
   - **Địa hình** mức Thấp đã nhẹ (20k), đừng đụng trừ khi số đo chỉ ra.
3. Không đổi mức Vừa/Cao/Tối đa, trừ khi sửa đó chung và không làm chúng xấu đi.
4. Không tạo chương trình shader mới khi đổi mức chất lượng giữa phiên (tránh khựng).

## Constraints
- Không commit. Giữ console sạch. `dao-coi-nuoc.html`, `blender/*`, `dao-crowns.js` nếu cần LOD.
- Mức Thấp phải đẹp ngang hiện tại: chụp bộ ảnh như `production/qa/evidence/L4a/r4-shots.md` (low iso
  12/18, wide 12, hạ, xuân) vào `production/qa/evidence/L4b/` cùng góc, để Claude đưa Gemini so với r4.

## Done when
1. `node tools/orchestra/check-page.mjs` → `0 failed`.
2. perfReport Thấp trước/sau (lượt vẽ, tam giác, tam giác bóng, bench ms) trong báo cáo và trong
   `production/qa/evidence/L4b/perf.md`.
3. Ảnh L4b đủ bộ.
