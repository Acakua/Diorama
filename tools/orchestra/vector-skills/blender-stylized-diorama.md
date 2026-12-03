---
name: blender-stylized-diorama
description: Cách dựng asset Blender cho Đảo Cối Nước — đẹp kiểu tiểu cảnh thủ công cổ tích, nhẹ cho laptop Iris Xe, xuất GLB cho three.js. Đọc trước mọi việc dựng hay sửa asset trong Blender.
---

# Dựng asset Blender đẹp và nhẹ cho Đảo Cối Nước

Tổng hợp cho dự án này từ: art bible (`design/art-bible.md`), skill công khai
`stylized-style` và `lowpoly-style` của arjun988/blender-skills (MIT), và
`tinyworld-lowpoly-stylized-3d` (jasonkneen/tiny-world-builder, phần nạp GLB vào three.js).
Chủ dự án yêu cầu: **"làm mọi thứ đều đẹp"**. Nhẹ là điều kiện, đẹp là mục tiêu.

## 1. Trước khi dựng

- Đọc art bible mục 1 (ý tưởng), 2 (bảng màu), 4 (hình khối và vật liệu), 8 (tiêu chí duyệt).
- Nhìn asset cũ trong trang ở mức Cao (ảnh `.orchestra/shots/L0-base/` hoặc
  `production/qa/evidence/`): asset mới phải **đẹp hơn hoặc bằng** nó ở cùng góc máy.
- Ghi ra 3 chữ mô tả cảm giác asset phải gợi (ví dụ tán thu: "bồng, ấm, xào xạc").

## 2. Ngôn ngữ hình khối

- Tiểu cảnh làm bằng tay: **bầu bĩnh, bo nhẹ, bất đối xứng tự nhiên**. Hình tròn = thân thiện
  (chủ đạo ở đảo này); tam giác chỉ cho thông và mái tháp.
- Phóng đại có chủ ý: cửa, cửa sổ, nấm, đèn lồng to hơn thật một chút; tán cây là **những đám
  mây lá bồng** chứ không phải cây thực vật học.
- **Bóng hình trước, chi tiết sau.** Thử bóng hình: gán vật liệu một màu phẳng, nhìn ở khoảng cách
  camera mặc định (~67 đơn vị, fov 26°) và ở góc cận (~20 đơn vị). Không nhận ra vật → sửa khối,
  đừng thêm chi tiết.
- Không vi chi tiết hình học: không vát mép nhiều đoạn (0 hoặc 1 đoạn), không subdivision khi xuất.
  Chi tiết đi vào màu đỉnh hoặc texture.
- Cấm: mép cắt vuông như bậc thang trên đường chéo, bề mặt trơn bóng như nhựa hay đất nặn, lưới
  lục giác hay mọi thứ sci-fi.

## 3. Ngân sách: chi tiết được, miễn có LOD (cách game AAA)

Chủ dự án (2026-12-03): "không nhất thiết phải low poly mà có thể làm chi tiết cũng được, quan trọng là giảm bớt
các công nghệ không sử dụng và tối ưu như các game AAA". Asset gốc được chi tiết; cái phải giữ là **chi phí mỗi
khung**, nhờ LOD, instancing, gộp, nướng sẵn và culling.

Bảng dưới là ngân sách cho **LOD0 (gần nhất)**. Mỗi asset cũng phải có LOD1 khoảng 40% và LOD2 khoảng 15% (hoặc
impostor) để đổi theo khoảng cách. Mức Thấp dùng LOD thấp hơn một bậc.

| Loại | Tam giác LOD0 |
|---|---|
| Đạo cụ nhỏ (xô, ghế, đèn lồng) | 200–1 500 |
| Tán cây (một biến thể, dùng instancing) | 800–3 000 |
| Cây đầy đủ (thân + cành, không kể tán) | 500–2 500 |
| Công trình (nhà, cối xay, tháp) mỗi bậc | 4 000–20 000 |
| Đảo xa | 0 hình học, 1 thẻ (impostor) |

Ngân sách khung ở mức Thấp, góc mặc định: ≤ 150 lượt vẽ, ≤ 250k tam giác nhìn thấy sau LOD. Một asset vượt bảng
cần ghi lý do và số đo khung trong báo cáo.

## 4. Màu và vật liệu

- Bảng màu: chỉ dùng màu trong art bible mục 2 (gỗ `#4d3221`/`#a0704c`, vữa `#e4d8bf`, đá
  `#8f8880`, ngói `#5a3a2a` + rêu `#5f6c34`, ...). 3–5 màu chính mỗi asset + màu trung tính.
- **Ấm ở mép sáng, lạnh ở vùng râm.** Tiền cảnh bão hòa hơn hậu cảnh.
- Ưu tiên **màu đỉnh (Color Attribute)** cho biến thiên màu và AO. Texture chỉ khi cần, atlas
  256–512 px, dùng chung nhiều asset.
- **Nướng AO vào màu đỉnh**: trong hốc, mặt dưới, chỗ tiếp đất tối (~0.5–0.65); đỉnh và mép ngoài
  sáng (~1.0). Có thể dùng Cycles bake AO vào Color Attribute (Bake Type: Ambient Occlusion,
  Target: Active Color Attribute), hoặc tính bằng bpy theo độ cao và độ lõm. Giữ độ tương phản AO
  vừa phải: cảnh đã có ánh sáng thật và bóng đổ.
- Vật liệu khi xuất: Principled BSDF đơn giản, Roughness cao (0.85–0.95), Metallic 0. Trang sẽ
  thay bằng vật liệu của nó (MeshStandard/Lambert/foliage).
- Chi tiết cao → bản nhẹ: dựng bản chi tiết rồi **nướng** (Cycles bake) chi tiết đó sang bản nhẹ dưới dạng
  màu/AO trong atlas dùng chung (512–1024 px), hoặc normal map tangent-space khi đo được là đáng. Không xuất
  AO map đen kịt (phá ánh sáng gián tiếp trong three.js); AO nhẹ, nhân vào màu.
- Một atlas cho nhiều asset cùng vật liệu, để gộp được lượt vẽ.

## 5. Thứ tự làm một asset

1. Khối thô (blockout) bằng primitive, kiểm bóng hình.
2. Tạo dáng: nắn bất đối xứng, bo, lệch nhẹ (Proportional Edit, Displace với noise thấp).
3. Giảm lưới về ngân sách (Decimate Collapse/Planar, Merge by Distance), kiểm không lỗ, không mặt
   trong thừa, pháp tuyến hướng ra ngoài (Recalculate Outside).
4. Shade: Shade Auto Smooth ~40–60° (mềm như đất nặn thủ công nhưng giữ cạnh chính).
5. Màu đỉnh: màu nền theo vùng, rồi AO, rồi một lớp sáng ở mép trên.
6. Render ảnh xem trước (Eevee, nền xám trung tính, một nắng xiên ấm + trời lạnh) và **tự chấm
   theo art bible mục 8**; chỉnh tới khi thật sự đẹp. Lưu ảnh vào `production/qa/evidence/<vòng>/`.
7. Xuất.

## 6. Xuất GLB cho trang

- Tọa độ: three.js y-lên. Blender z-lên → dùng mặc định "+Y Up" của exporter glTF.
- Đơn vị: 1 đơn vị Blender = 1 đơn vị trang. Ghi rõ gốc tọa độ và kích thước trong báo cáo.
- `bpy.ops.export_scene.gltf(filepath=..., export_format='GLB', use_selection=True,
  export_apply=True, export_vertex_color='ACTIVE', export_normals=True, export_texcoords=True,
  export_materials='EXPORT', export_cameras=False, export_lights=False, export_animations=False)`.
  Kiểm lại tên tham số theo phiên bản Blender 5.2 (`help(bpy.ops.export_scene.gltf)`).
- Nhúng vào trang như `dao-soft.js`: `window.__daoX="<base64 của GLB>";`, nạp bằng `loadScript`
  + `GLTFLoader().parse` (xem `loadSoft` trong `dao-coi-nuoc.html`).
- Giữ script dựng trong `blender/<tên>.py` để dựng lại được (chạy nền:
  `D:\Blender\blender.exe -b --factory-startup -P blender/<tên>.py -- <out.glb>`).

## 7. Nạp vào three.js (phần code)

- Màu đỉnh GLB tên `COLOR_0` → three gọi `color`; bật `vertexColors:true`.
- Texture màu: `colorSpace = SRGBColorSpace`, `flipY = false`.
- Không đổi vật liệu dùng chung cho riêng một bản sao. Nhiều bản cùng hình → `InstancedMesh`.
- Đặt `castShadow` có chủ ý: vật nhỏ (< 0,5 đơn vị) không đổ bóng ở mức Thấp.

## 8. Tự duyệt trước khi báo xong

- [ ] Bóng hình đọc được ở góc mặc định và góc cận.
- [ ] Đúng bảng màu, ấm-lạnh đúng chỗ, không bóng như nhựa.
- [ ] Trong ngân sách tam giác; số tam giác ghi trong báo cáo.
- [ ] Ảnh xem trước đẹp hơn hoặc bằng asset cũ (đặt cạnh nhau trong một ảnh).
- [ ] Trang nạp được, `node tools/orchestra/check-page.mjs` → `0 failed`.
