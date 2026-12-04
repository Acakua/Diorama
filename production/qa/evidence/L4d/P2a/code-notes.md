# L4d P2a — ghi chú về code trang

**Không có việc nào trong P2a bắt buộc phải sửa `dao-coi-nuoc.html`.** Hai file asset giữ nguyên định dạng và trang hiện tại nạp được chúng (xem `perf.md`, mục "Đã kiểm"). Vì vậy không có patch bắt buộc.

Dưới đây là các patch **tùy chọn**, chưa áp dụng, để người điều phối quyết.

## 1. Asset cũ nằm trong cache trình duyệt (gặp thật khi kiểm)

Lần mở trang thật đầu tiên sau khi ghi asset, Chrome vẫn dùng `dao-pines.js` cũ (2 007 đỉnh thay vì 3 906) dù `dao-under.js` đã mới: `python -m http.server` không gửi `Cache-Control`, nên file ghi từ nhiều giờ trước được coi là còn tươi. Tắt cache thì trang nạp đúng. Ai đang mở sẵn trang cần tải lại cứng (Ctrl+F5).

Nếu muốn trang tự tránh, thêm số phiên bản vào hai lời gọi (trong `loadUnder` và `loadPines`):

```diff
-async function loadUnder(){try{window.__daoUnder=null;await loadScript('dao-under.js');
+async function loadUnder(){try{window.__daoUnder=null;await loadScript('dao-under.js?v=p2a');
```

```diff
-async function loadPines(){try{window.__daoPines=null;await loadScript('dao-pines.js');
+async function loadPines(){try{window.__daoPines=null;await loadScript('dao-pines.js?v=p2a');
```

## 2. Lá dây leo chỉ có một mặt

Vật liệu `underside` là `MeshStandardMaterial` mặc định (`FrontSide`), nên lá nhìn từ phía sau (máy quay nằm giữa vách và đoạn dây treo tự do) sẽ biến mất. Ở các góc đã chụp không thấy. Không đề xuất bật `DoubleSide` cho cả mesh (tốn điểm ảnh trên toàn bộ vách); nếu cần thì làm lá hai mặt bằng hình học trong `blender/under.py` (thêm khoảng 2 000 tam giác ở L0).

## 3. Các P2 của B5 và B3 không thuộc P2a và cần code trang

Không làm, chỉ ghi lại để khỏi sót:
- B5 P2 4: tia nắng (god rays) phủ bạc đáy đảo ở góc dưới lên; ban đêm đá gần đen. Ảnh `after-below-far-high.jpg` và `after-side-high-22h.jpg` vẫn vậy.
- B5 P2 5, 8: tim đá nhỏ, quầng tim đá là đĩa phẳng.
- B3 P2 5: hai cây thông sau tháp đứng trong bóng (`after-pines-right-high.jpg`); asset mới không sáng hơn ở đó.
