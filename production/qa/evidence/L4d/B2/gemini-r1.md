### Đánh giá vòng B2 — Lối sỏi cuội (Art Director)

Dựa trên [perf.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/perf.md), [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md#L28-L149), [paths.py](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py), [dao-coi-nuoc.html](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2048-L2093) và toàn bộ 14 ảnh đối chiếu:

#### Điểm số
- **Bản cũ (trước):** **5 / 10** — 2.715 viên sỏi tròn đều màu kem nhạt trông như sỏi đổ tràn quanh tấm đất sân, cỏ đâm xuyên ngay ngã ba trước nhà, không nhận tuyết mùa đông và tốn 250.988 tam giác.
- **Bản mới (sau):** **6,5 / 10** — Tiến bộ rõ rệt về tông màu đá (`#8f8880` / `#7d766e` trong khe đất `#4d3221`), độ ăn nhập ở góc nhìn rộng ([compare-default-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-default-max-high.jpg)), ánh sáng chiều 18h ([compare-yard-max-18h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-max-18h.jpg)), sạch cỏ đâm xuyên ở sân và giảm ~96% tam giác (250.988 → 10.285). Tuy nhiên **chưa đạt** do còn 1 lỗi P0 (đường kẻ đen cắt ngang lối) và 2 lỗi P1 (viền cắt cứng kiểu decal thay vì feather, và lưới mạch tuyết trắng ngược ở mùa đông).

---

#### Danh sách lỗi và cách sửa cụ thể

##### P0 (Chặn duyệt)
1. **Các đường kẻ đen mảnh cắt thẳng ngang qua lối đi ở mọi bậc chất lượng và mọi bậc `paths`**
   - **Vị trí:** [compare-path-close-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-path-close-max-high.jpg) (3 đường dọc/chéo cắt ngang ngã ba trước chuồng gà và nhánh rẽ), [compare-path-close-max-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-path-close-max-low.jpg), [compare-yard-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-max-high.jpg), [compare-yard-max-18h.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-max-18h.jpg), [compare-yard-paths2-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-paths2-high.jpg), [compare-yard-paths3-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-paths3-high.jpg), [compare-yard-paths4-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-paths4-high.jpg), [compare-bridge-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-bridge-max-high.jpg).
   - **Nguyên nhân:** Trong [build_scene](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L169-L199), lưới `PathGrid` đặt đỉnh tại tâm điểm ảnh từ `0.5 * step` đến `(WIDTH - 0.5) * step` (`step = UNITS / WIDTH`). Vì `camera.ortho_scale = UNITS` (`0 .. UNITS`), nửa điểm ảnh ngoài cùng bên trái và bên phải của Cycles rơi ra ngoài lưới và render nền thế giới đen `0.0` vào cột `0` và `WIDTH - 1` của `cobble_albedo_rgb.png` (và `(0,0,0)` vào `cobble_normal_rgb.png`). Khi `loadPaths` dùng `wrapS = THREE.RepeatWrapping` với `u0 = rand()`, mọi điểm `U` nguyên đều vẽ một vệt đen sắc cắt ngang lối.
   - **Cách sửa:** Trong [build_scene](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L167-L173), mở rộng lưới `PathGrid` thêm ít nhất 2 cột lặp tuần hoàn ở hai mép `X` (lấy `x % WIDTH` cho màu, chiều cao và AO) và 2 hàng đệm ở `Y` để toàn bộ khung `0 .. UNITS` của camera trực giao được phủ kín bằng hình học liền mạch, không còn viền nền đen `0.0` ở cột `0` và `WIDTH - 1`.

##### P1 (Phải sửa)
2. **Mép lối cắt cứng kiểu "dán sticker" (binary alpha), thiếu viền đất feather và một số viên sát mép bị cắt phẳng**
   - **Vị trí:** [blender-cobble-sheet.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/blender-cobble-sheet.jpg) (dải trên: viền nâu sẫm `#4d3221` cắt sắc cạnh quanh đa giác Voronoi và 3 viên ở hàng trên cùng bị xén ngang phẳng lì), [compare-path-close-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-path-close-max-high.jpg), [compare-yard-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-max-high.jpg).
   - **Nguyên nhân:** [author](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L139-L141) dùng mặt nạ nhị phân `alpha[:PATH_ROWS] = np.where(kept, 1.0, 0.0)` kết hợp cắt phẳng `margin > 2.5`; phía trang [loadPaths](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2051) dùng `alphaTest: .5` cứng.
   - **Cách sửa:**
     - Trong [author](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L75-L141): giữ hạt `seeds` cách mép `0` và `PATH_ROWS` ít nhất `radius + 4` px để không viên nào bị `margin` cắt phẳng; thay `np.where(kept, 1.0, 0.0)` bằng vùng đất `#4d3221` + rêu `#5f6c34` đệm ngoài các viên `kept` rồi làm mềm `alpha` bằng `smoothstep` trên ~8–12 px (trộn nhiễu `fbm` nhẹ).
     - Trong [loadPaths](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2051-L2074): dùng vật liệu `transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1` riêng cho `ribbon` để mép đất feather mượt xuống cỏ/đất sân; giữ vật liệu opaque (`alphaTest: .5` hoặc `plainMat`) cho `stones`, hoa và thân nấm để không mất `depthWrite`.

3. **Mùa đông biến khe đất thành lưới mạch vữa trắng gắt trên nền đá xám**
   - **Vị trí:** [compare-yard-max-winter.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-max-winter.jpg) (phải), [after-default-max-winter.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/after-default-max-winter.jpg).
   - **Nguyên nhân:** Đoạn shader mùa đông trong [loadPaths](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2053-L2054) đẩy độ phủ tuyết `vec3(.84,.88,.93)` lên `0.92` ở khe đất tối (`dot <= .045`) nhưng chỉ `0.26` trên mặt đá (`dot >= .13`), làm toàn bộ đường mạch Voronoi phát trắng sáng hơn đá như lưới mạch gạch.
   - **Cách sửa:** Trong [loadPaths](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2053-L2054), thay đổi mặt nạ `uSnow` để phủ tuyết nhẹ đều có nhiễu loang (theo tọa độ thế giới / `vUv`) lên **bề mặt đá và mép rìa lối**, tránh tô mạch khe thành đường trắng `0.92` sắc nét bao quanh từng ô Voronoi.

##### P2 (Nên cải thiện)
4. **Cạnh đá Voronoi hơi thẳng kiểu mosaic và viên nổi `far` 4 cạnh trông như mảnh sỏi nhọn rơi trên mạch**
   - **Vị trí:** [compare-path-close-max-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-path-close-max-low.jpg) (phải: rõ các chóp 4 cạnh nằm vắt ngang mạch đất), [compare-path-close-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-path-close-max-high.jpg).
   - **Cách sửa:**
     - Trong [author](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L104-L132): thêm nhiễu domain-warp nhẹ vào `(xs, ys)` trước khi tính khoảng cách Voronoi và làm mềm `profile` (`(edge - joint) / 8.0`) để phiến đá bầu tự nhiên hơn; đồng thời tăng nhẹ độ phủ rêu `#5f6c34` dọc mép ngoài (`off_px > 0.35`).
     - Trong [loose_stone](file:///C:/Users/Admin/Desktop/diorama/blender/paths.py#L246-L260) & [loadPaths](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html#L2081): nâng chiều cao `shoulder` lên `0.78..0.9` (giảm đỉnh nhọn dạng chóp), dùng ít nhất 5–6 cạnh dẹt cho `far`, hạ độ cao `scale.y` của viên nổi từ `.034..055` xuống `.025..04`, và dùng màu cùng dải `#8f8880` / `#7d766e` để viên nổi hòa vào mặt lát.

5. **Còn sót 1 cụm cỏ nhỏ đâm xuyên ở mép phải mặt cầu**
   - **Vị trí:** [compare-bridge-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-bridge-max-high.jpg) (phải, ngay dưới mái cầu bên phải mặt lát).
   - **Cách sửa:** Trong `buildGrass` của [dao-coi-nuoc.html](file:///C:/Users/Admin/Desktop/diorama/dao-coi-nuoc.html), bổ sung điều kiện loại bỏ lá cỏ trong vùng mặt cầu (`Math.abs(x - BRX) < 1.15 && Math.abs(z - BRZ) < 0.45`).

---

#### Những phần làm tốt cần giữ nguyên
- **Bảng màu đá ấm (`#8f8880`, `#7d766e`, `#9b8f80`) và đất `#4d3221`:** Khớp [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md#L40) và hòa hợp rất tốt ở cả 12h, 18h (bắt sáng đèn lồng trên normal map đẹp) lẫn góc nhìn toàn đảo.
- **Hiệu năng và ngân sách lưới:** Giảm từ 250.988 xuống 10.285 tam giác (giữ nguyên 3 lượt vẽ theo [perf.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/perf.md#L30-L34)), giảm ~240k tam giác toàn cảnh.
- **Dọn cỏ đâm xuyên trên các lối sân chính:** Ngã ba trước nhà và các lối sân đã sạch hoàn toàn.
- **Hoa 5 cánh và nấm bậc 4:** Tạo hình thủ công gọn, đọc rõ hơn hẳn các khối cầu cũ ([compare-yard-paths4-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/B2/compare-yard-paths4-high.jpg)).

VERDICT: FAIL
