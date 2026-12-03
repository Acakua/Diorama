# L4a — tán cây mới dựng bằng Blender, để mức Thấp bỏ được 15 520 tấm lá

Kế hoạch: `production/plans/P-lowend.md`. Người làm: Vector (Blender + code). Người soát: Claude Code.
Art director (Gemini) đã xem ảnh `production/qa/evidence/L3x/` và kết luận: chỉ ẩn tấm lá thì tán
cây thành "khối cầu đa giác trơn như đất nặn" → không đạt. Cách rẻ nhất: khối tán **đục** (không
alpha-test) có **viền lởm chởm thành từng chùm lá** và mảng sáng-tối như chùm lá.

## Objective
Thay 3 hình tán (`crownGeometry(771/1771/2771)`, một khối icosahedron 80 tam giác bị nắn) bằng 3
hình tán dựng trong Blender, nhìn rõ là chùm lá kể cả khi không có tấm lá. Ở mức Thấp ẩn tấm lá
(`shell`, 15 520 instance); mức Vừa/Cao/Tối đa vẫn giữ tấm lá như cũ.

## Read first (grep, đừng đọc cả file)
- `function foliageMaterial(){` (~1053): vật liệu chung cho tán + tấm lá; cần thuộc tính
  `color` (xám, độ tối trong tán), `crownHeight` (0 đáy → 1 đỉnh), `leafCard` (0 với tán), `uv`.
- `function crownGeometry(seed=771){` (~1062): hình tán hiện tại, bán kính ~1, cách nó gán
  `color`, `crownHeight`, `leafCard`, nắn pháp tuyến.
- Trong `buildTrees` (~1088–1135): `m0g=[crownGeometry(771),...]`, `makeMesh`, và
  `const shell=new THREE.InstancedMesh(sg,m,cardItems.length)` (tấm lá); `anim.leaves`.
- `async function loadSoft(){` (~1894): mẫu nạp một GLB base64 từ file `.js` bằng `loadScript`.
- `blender/soft_furnishings.py`: mẫu script Blender xuất GLB (chạy nền được: `-b --factory-startup -P`).
- `const QUAL=` / `function applyQ(o)` (~4843).

## Phần Blender (Blender đang mở, dùng tích hợp Blender của Vector)
1. Viết `blender/crowns.py` (để dựng lại được) tạo 3 object `Crown0`, `Crown1`, `Crown2`:
   - Mỗi cái là một chùm tán gồm nhiều cụm lá nhỏ (ví dụ 20–40 khối cầu nhỏ méo, rải trên mặt
     một khối cầu bán kính 1, hơi dẹt theo chiều cao ×0.8, gộp và remesh/decimate), **viền lởm
     chởm**, mặt dưới hơi phẳng. 300–500 tam giác mỗi cái. Không lỗ, không mặt thừa bên trong.
   - Thuộc tính màu đỉnh (Color Attribute, xám): AO nướng sẵn kiểu đơn giản, trong hốc và mặt
     dưới tối (~0.5), đỉnh và mép ngoài sáng (~1.0). Giá trị giống khoảng `.55+.4*(y+1)/2` của
     `crownGeometry`.
   - UV đơn giản (ví dụ chiếu cầu), không cần texture.
   - Ba biến thể khác nhau về bố cục cụm.
2. Xuất GLB (chỉ 3 mesh, không vật liệu phức tạp, không camera/đèn), nén base64 vào file mới
   `dao-crowns.js` dạng `window.__daoCrowns="<base64>";` giống `dao-soft.js`. Mục tiêu < 60 KB.
3. Render một ảnh xem trước 3 tán cạnh nhau (nền xám, ánh sáng đơn giản) lưu
   `production/qa/evidence/L4a/crowns-preview.png`.

## Phần code (`dao-coi-nuoc.html`)
1. Hàm `loadCrowns()` theo mẫu `loadSoft` (gọi ở cùng chỗ `loadSoft` được gọi): nạp
   `dao-crowns.js`, parse GLB, lấy 3 geometry; với mỗi cái: `toNonIndexed()` nếu cần, chuẩn hóa
   bán kính ~1 như `crownGeometry`, đảm bảo có `color` (nếu GLB đặt tên `COLOR_0` thì three gọi
   `color`), thêm `crownHeight` = clamp((y+1)/2) và `leafCard` = 0, giữ `uv`, `computeVertexNormals()`.
   Rồi gán `anim.leaves.all[v].inst.geometry = <geo v>` cho v = 0,1,2 (mảng `all` giữ 3 biến thể
   tán trước, rồi thông; kiểm lại thứ tự trong code). Lỗi nạp thì giữ hình cũ, không vỡ trang.
2. `QUAL`: thêm `cards:0` ở `low`, `cards:1` ở mức khác. `applyQ`: `shell.visible=!!Q.cards`
   (lưu `shell` vào `anim.leafShell` khi tạo để gọi được).
3. Không đổi `foliageMaterial`, gió, màu mùa, hoa mùa xuân.

## Constraints
- Không commit. File được sửa/tạo: `dao-coi-nuoc.html`, `dao-crowns.js`, `blender/crowns.py`,
  `production/qa/evidence/L4a/*`.
- `dao-crowns.js` sẽ được đăng kèm artifact: không chứa gì ngoài dữ liệu GLB.

## Done when
1. `node tools/orchestra/check-page.mjs` → `0 failed`.
2. Báo lại: số tam giác mỗi tán, kích thước `dao-crowns.js`, diff code, đường dẫn ảnh xem trước.
