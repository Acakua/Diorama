---
name: web-lowend-perf
description: Luật hiệu năng cho dao-coi-nuoc.html trên laptop Iris Xe — cái gì đắt, cái gì rẻ, cách đo. Đọc trước mọi việc sửa code đồ họa hay mức chất lượng.
---

# Hiệu năng cho laptop yếu (Dell Precision 3560, Intel Iris Xe, 1080p)

Kế hoạch và số đo: `production/plans/P-lowend.md`. Đo bằng `await __dao.perfReport()` trong
console (mỗi mức: ms/khung, lượt vẽ, tam giác, GPU từng bước, top mesh).

## Cái gì đắt trên Iris Xe

1. **Điểm ảnh × độ phức tạp shader.** MeshStandardMaterial (PBR + IBL + bóng PCF) trên cả màn
   hình là đắt nhất. Lambert/Basic hoặc màu nướng sẵn rẻ hơn nhiều.
2. **Vẽ chồng (overdraw)**, nhất là alpha-test/transparent: tấm lá, cỏ, mây, khói. 15 520 tấm lá
   alpha-test là một khoản lớn.
3. **Pass toàn màn hình**: mỗi pass ~0,5–1 ms ở 1080p trên Iris Xe (băng thông chung RAM).
   Mức Thấp hiện chỉ còn: cảnh → màu cuối (L3a).
4. **Bóng đổ**: số vật đổ bóng × tam giác của chúng, cộng số mẫu lọc mỗi điểm ảnh
   (PCFSoft > PCF). Vẽ lại bản đồ bóng càng thưa càng rẻ.
5. **Lượt vẽ (draw call)** tốn CPU (~10 µs mỗi lượt trên laptop). Gộp hình tĩnh, dùng
   `InstancedMesh`, gộp vật liệu.
6. **Tam giác** ít quan trọng hơn 1–2 ở mức vài trăm nghìn, nhưng instancing cỏ/lá hàng chục nghìn
   bản vẫn tốn.

## Luật

- Mọi thay đổi đồ họa phải đo trước/sau bằng `perfReport` và chụp ảnh cùng góc.
- Mức Thấp được đơn giản hóa nhưng **phải đẹp**: Gemini/Vector chấm theo art bible mục 8.
- Không tạo vật liệu/shader mới giữa phiên (biên dịch shader gây khựng ~0,35 s); đổi uniform.
- Ưu tiên nướng sẵn (AO, ánh sáng mềm) vào màu đỉnh trong Blender hơn là tính mỗi khung.
- Vật ở xa, không tương tác (đảo xa, núi nền): ảnh tĩnh hoặc thẻ billboard.
- Không thêm pass hậu kỳ hay vật đổ bóng mà không ghi chi phí đo được.
