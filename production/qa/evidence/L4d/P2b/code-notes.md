# L4d P2b — ghi chú về code trang

**Không có việc nào trong P2b bắt buộc phải sửa `dao-coi-nuoc.html` để trang chạy.** Ba file asset giữ nguyên định dạng và trang hiện tại nạp được (xem `perf.md`, mục "Đã kiểm").
Có **một mục của phạm vi không đóng được chỉ bằng asset** (mục 1). Các patch dưới đây chưa áp dụng, để người điều phối quyết.

## 1. Ba trụ rune vẫn giống nhau: cần một dòng (đề nghị áp)

Trang vẽ ba trụ bằng một `InstancedMesh` (`D.pillar`) dùng chung một geometry và đặt cả ba với góc quay 0, nên định dạng không cho mỗi trụ một hình riêng, và "đổi mặt quay" cũng nằm ở code trang.
Asset mới đã khắc sẵn ba bộ rune khác nhau trên ba mặt cách nhau 120° (mặt 0, 2, 4 của trụ sáu cạnh). Xoay trụ thứ `i` đi `i × 120°` là mỗi trụ quay một bộ khác về cùng hướng:

```diff
     for(let i=0;i<3;i++){const q=Def.TW[i],lvl=W.def.tw[i]||0,gy=hAt(q[0],q[1]);
-      o.position.set(q[0],gy+.8,q[1]);o.rotation.set(0,0,0);o.scale.setScalar(lvl?1:0);o.updateMatrix();D.pillar.setMatrixAt(i,o.matrix);
+      o.position.set(q[0],gy+.8,q[1]);o.rotation.set(0,i*2.0944,0);o.scale.setScalar(lvl?1:0);o.updateMatrix();D.pillar.setMatrixAt(i,o.matrix);
```

Đã thử trên bản sao của trang (không phải trang thật): hàng dưới của `pillars-trio.jpg`. Rune phát sáng (mesh `rune` đi theo ma trận của trụ) và dây thường xuân (nằm trong mesh trụ) quay theo đúng; pha lê, vòng và mũ có ma trận riêng nên không đổi. Console trống.
Chưa thử: va chạm / điểm bấm của trụ (trụ sáu cạnh đối xứng nên tôi không nghĩ có ảnh hưởng), và bóng đổ sau khi xoay.

## 2. Asset cũ trong cache trình duyệt

`python -m http.server` không gửi `Cache-Control`, nên ai đang mở sẵn trang có thể vẫn thấy ba file cũ. Tải lại cứng (Ctrl+F5) là đủ; trình duyệt chụp của tôi chạy với cache tắt.
Nếu muốn trang tự tránh, thêm số phiên bản vào ba lời gọi:

```diff
-await loadScript('dao-small.js');
+await loadScript('dao-small.js?v=p2b');
-await loadScript('dao-critters.js');
+await loadScript('dao-critters.js?v=p2b');
-await loadScript('dao-props.js');
+await loadScript('dao-props.js?v=p2b');
```

## 3. Mặt nạ cỏ dưới kho củi vẫn theo bề rộng cũ

Kho củi hẹp lại 0,35 về bên phải để mái không che đống củi động. Vùng trụi cỏ `bald()` của trang vẫn là đĩa r = 1,25 tại `pile.x + 0.35`, tức rộng hơn chân kho mới một chút ở bên phải; chỗ đó lại chính là nơi đống củi động nằm, nên không thấy gì sai trong ảnh (`after-wood-high.jpg`). Không đề xuất đổi.

## 4. Giảm cỡ file thêm nữa thì phải đổi định dạng

- Vòng này chỉ gộp đỉnh trùng (`weld` trong `blender/small.py`, `blender/props.py` dùng lại): đỉnh −20 %, file −5 đến −7 %.
- Sáu mesh đá (`circle`, `boulder0–3`, `pebble`) không gộp được: `faceUV` của trang tính uv theo từng mặt nên cần đỉnh riêng từng tam giác. Sáu mesh này chiếm 19 434 đỉnh; nếu trang chuyển phép chiếu đó vào shader thì phần lớn số đó gộp được.
- Các hướng khác đều cần code trang: pháp tuyến tính lại lúc nạp cho mesh phẳng, hoặc instancing cho khúc củi / cọc rào.

## 5. Việc không làm vì ngoài phạm vi

- Các P2 khác của B4 / B6 / B7 không có trong danh sách vòng P2b.
- Không đụng `dao-model-*.js`, `design/`, `production/briefs/`, `tools/orchestra/`.

## Ghi chú cho người chạy lại

- Nguồn: `blender/small.py`, `blender/critters.py`, `blender/props.py` chạy trong Blender (ghi `blender/out/{small,critters,props}/`), rồi `python blender/pack_small.py`, `python blender/pack_critters.py`, `python blender/pack_props.py`.
- Cửa sổ Blender dùng chung: tôi đã dựng lại ba scene `Small`, `Critters`, `Props` và để lại vật xem thử của `blender/small_preview.py` (mặt đất, mặt trời, máy quay `Preview*`). File vẫn chưa lưu, tôi không lưu và không đổi scene khác.
- Công cụ chụp: `tools/shoot.mjs` và `tools/harness.py` trong thư mục này. Trang chụp (`stage/page.html`) và bản asset tạm đã xóa; đầu `tools/harness.py` ghi bốn chỗ sửa để dựng lại bản sao đó, và asset "trước" lấy bằng `git show HEAD:dao-small.js` (tương tự cho hai file kia).
