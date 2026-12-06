# L4d · A1f — điểm treo dây hạc ngoài hiên

**Mũi kem là cánh hạc giấy, không phải mặt vải xuyên rèm.** Vạch mảnh phía trên là đầu dây treo cùng cụm. Bản QA đã sửa ở điểm treo, không nắn vạt rèm. **Chưa tích hợp vào trang sản xuất.**

## Bàn giao cho điều phối

Cụm `anim.craneString` được dựng trực tiếp trong `buildPlaces`, không nằm trong gói vải hay nhà Blender. Patch `~/Desktop/diorama/production/qa/evidence/L4d/A1f/porch-cranes.patch` chỉ đổi transform lúc khởi tạo nhóm hạc và dây. Bản chụp SAU đã tải lại trang QA với đúng thay đổi này. Đã kiểm patch bằng `git apply --check` trên cây làm việc hiện tại; **chỉ kiểm, không áp**. Điều phối/U1i tích hợp khi sửa trang. Không cần Blender.

Trong tọa độ nhà, điểm treo chuyển từ **(0; 1,600; 2,620)** sang **(0,080; 1,485; 2,980)**, góc quay quanh trục đứng từ **0** sang **0,22 rad** theo nhà. Dây chạy dọc dưới nẹp ngoài mái hiên, thay vì chéo theo trục đảo; đầu phải thẳng hàng với xà tại x = 1,48. Giữ nguyên kích thước, màu, vật liệu, số hạc theo tiến độ và điều kiện hiện của cả nhóm. Không đổi camera để giấu lỗi. Hai eo rèm giữ nguyên độ lệch của A1e.

## Ảnh và phép đo

- `~/Desktop/diorama/production/qa/evidence/L4d/A1f/comparison.png`: bốn cặp crop tại cùng tọa độ, phóng 2 lần. Trái là A1e, phải là A1f.
- `~/Desktop/diorama/production/qa/evidence/L4d/A1f/before-frames.zip` và `~/Desktop/diorama/production/qa/evidence/L4d/A1f/after-frames.zip`: mỗi ZIP có bốn ảnh cận rèm 1264 × 705 và một ảnh đối chứng dưới hiên. Bốn ảnh rèm TRƯỚC lấy nguyên byte từ bộ SAU của A1e; **riêng cặp dưới hiên là ảnh mới chụp lại cả hai bản**, giữ mái hạ.
- `~/Desktop/diorama/production/qa/evidence/L4d/A1f/numbers.json`: hash ảnh, thông số máy, LOD, tia dò và diện tích thấy được theo từng vật.

Chromium headless, `PT_PORT=9372`, snapshot và gói SAU của A1e, mùa thu quang, bậc gầm 3. Bốn cặp ảnh rèm khớp preset, giờ, kích thước, near clip 0,18, trạng thái mái/ngủ, LOD gầm và vải. Vector máy–đích và tọa độ ngang của đích khớp trong 0,000001 đơn vị. Cao độ đích giữa hai lượt chênh tối đa 0,036 do đảo nhấp nhô. Mây, bóng và vật chuyển động khác không khóa pha.

Ở Cao 12h A1e, tia tại (466, 260) chạm **hạc số 0, mặt số 0** ở khoảng cách 3,779 đơn vị thế giới; tại (450, 260) chạm **Curtains** ở 2,967. Để phân biệt cả sợi dây mảnh với gỗ phía sau, vẽ hai lần cùng một cảnh đứng yên, hoán đổi hai màu nhận dạng riêng trên mesh hạc và dây, giữ kiểm tra độ sâu. Chỉ đếm pixel đổi đúng hai mã màu. Phép đo riêng này không có hậu kỳ, tắt gộp mesh tĩnh để sợi dây được đo độc lập; ảnh giao giữ gộp và hậu kỳ như A1e.

Vùng đo rộng hơn lỗi, **x = 375–575, y = 120–465**, tính từ góc trên trái. Mỗi ô là **pixel hạc / pixel dây**:

| Ảnh cận | A1e dựng lại | A1f |
|---|---:|---:|
| Thấp 12h | 408 / 42 | 0 / 0 |
| Thấp 22h | 408 / 42 | 0 / 0 |
| Cao 12h | 414 / 41 | 0 / 0 |
| Cao 22h | 413 / 41 | 0 / 0 |

Trong A1e, các pixel cánh nằm trong x = 453–486, y = 250–277; dây ở x = 458–478, y = 240–241. Trong A1f, nhóm vẫn `visible`, cùng 3 hạc, nhưng bị che theo đúng đường nhìn từ phòng. Khi nhìn lên từ dưới hiên, bản SAU ghi **14 071 pixel hạc và 6 533 pixel dây** trên toàn khung. Kiểm thêm ở Cao 12h với 12 hạc được mở qua tiến độ gửi hàng: mép rèm vẫn **0 / 0**. Không kiểm mọi góc tự do.

## Phạm vi còn lại

Không sửa trang sản xuất, không đổi gói mesh, không commit, không tự chấm. P3 môi đá/thềm và gối để lại; A1f chỉ sửa giao tuyến nhìn giữa rèm và dây hạc. Màn bạc thuộc U1i, không đổi trong bộ ảnh này.
