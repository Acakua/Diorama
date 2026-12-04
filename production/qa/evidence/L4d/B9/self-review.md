# L4d / B9: tự chấm (khắt khe như Gemini)

Người chấm: Vector, phiên 3 (Gemini hết hạn mức). Chấm trên 39 cặp `compare-*.jpg`, 11 ảnh cắt `compare-*-crop.jpg`, 10 tờ `lod-*.jpg` và sơ đồ `ground-lod-map.png` trong thư mục này.
Thang 10; điểm "cũ" là tôi chấm lại bản trước B9 trên chính các ảnh `before-*`, không phải điểm của Gemini. Lăng kính: art bible mục 8 (diorama thủ công ấm áp, không xấu đi ở Thấp, đúng bảng màu) và game-kit mục 5 "bằng chứng trung thực".
Vòng này là vòng LOD: đích là **hình không đổi** với ít tam giác hơn, nên điểm "mới" tốt nhất chỉ có thể bằng điểm "cũ".
Mọi ảnh là ảnh tĩnh; chưa xem video.

## Điểm

| nhóm | cũ | mới | vì sao |
|---|---|---|---|
| mặt đất, góc mặc định và góc rộng (Cao) | 7,5 | 7,5 | Không phân biệt được trong ảnh nào, kể cả khi ẩn cỏ và so bước dày với bước thưa ở 25–57 đơn vị. Đường mòn, bờ suối, chỗ suối đổ khỏi đảo giữ nguyên. |
| mép đảo, cận cảnh (Cao) | 7,5 | 7,5 | Ba cận cảnh mép đảo trùng nhau; không có khe hở giữa các ô khác bước (kiểm bằng cấu trúc lưới ở 600 tư thế máy quay, không chỉ bằng mắt). |
| cỏ, góc mặc định (Cao) | 8,0 | 7,8 | Ở tỉ lệ 1:1 gần như không phân biệt được. Phóng to 1,6 lần (khung 1584×805) thì bãi cỏ tiền cảnh hơi "sợi" hơn và hở đất hơn một chút: mỗi túm còn hai lá, rộng hơn. Trừ 0,2. |
| cỏ, cận cảnh (Cao) | 8,0 | 8,0 | Dưới 30 đơn vị (quy về ảnh cao 1080) cỏ y như cũ. |
| mặt đất và cỏ ở Vừa, Thấp | 7,0 / 6,5 | 7,0 / 6,5 | Thấp dùng đúng lưới cũ; Vừa đúng lưới cũ ở gần, thưa hơn một bậc ở xa (không thấy trong ảnh góc mặc định). Cỏ không đổi. |
| mùa hạ, mùa đông, 18h (Cao) | 8,2 | 8,1 | Hạ là lúc cỏ cao nhất nên là chỗ dễ lộ nhất: ảnh cắt phóng to cho thấy cùng mức khác biệt như mùa thu. Đông và 18h trùng nhau. |
| đồ vải, cận cảnh ở Cao (L0) | 8,0 | 8,0 | Giường, gối, chăn gấp, khăn bàn, đệm, rèm, hai ghế bành: dáng, nếp và hoa văn trùng bản cũ ở tầm mắt và nhìn từ trên. Lệch mặt lớn nhất 0,1–2,2 mm (không kể chăn lúc ngủ, chưa chụp trong trang). |
| đồ vải, cận cảnh ở Thấp (L1) | 7,5 | 7,5 | Trùng bản cũ ở mọi ảnh đã chụp; chăn ngày và khăn bàn còn một lớp, mép dưới của chăn mỏng hơn một chút nếu soi kỹ. |
| đồ vải, góc nhấc mái (Cao L1, Thấp L2) | 7,5 | 7,5 | Mỗi món chỉ rộng 30–70 điểm ảnh ở góc này; không phân biệt được, kể cả ảnh cắt phóng to 1,4 lần ở Thấp. |
| góc mặc định cả cảnh (Cao, Thấp) | 8,2 | 8,2 | Như nhau. |

Luật "mới ≥ cũ + 1,5 điểm" của các vòng dựng lại asset không áp được cho vòng LOD (xem QUESTIONS trong báo cáo). Điều tôi kiểm thay vào đó: không nhóm nào tụt quá 0,2 điểm.

## Đối chiếu brief

1. **Mặt đất ở mức Cao có LOD theo khoảng cách, mép không nứt:** có. Chia 170 ô, ba bước, chọn theo sai số trên màn hình; khâu mép bằng chính đỉnh của ô dày hơn.
   Tam giác cả khung ở Cao, góc mặc định, dựng hết: 1 216 087 → 878 978 (−27,7 %; khung 1904×985: −23,5 %). Mặt đất 327 080 → 76 402; cỏ 228 000 → 150 266.
2. **Cỏ ở xa giảm mật độ:** có, nhưng dè dặt hơn dự tính ban đầu: tôi bỏ lá thứ ba trước, chỉ bớt 7 % số túm, vì thử bớt 15–45 % số túm thì bãi cỏ tiền cảnh thưa thấy rõ.
3. **Đồ vải LOD0/LOD1, Thấp lùi một bậc, không mất dáng mềm:** có, thêm LOD2. Cả file 63 924 → 16 654 / 5 638 / 2 352 tam giác; `dao-soft.js` nhẹ đi 60 %.
4. **Vật nhỏ không đổ bóng ở Thấp:** đã đúng từ trước (`casterSweep`); đo lại thấy ở Thấp chỉ nệm hai ghế bành và rèm đổ bóng. Không sửa gì.
5. **Đề xuất ngân sách ≤ 150 lượt vẽ:** `budget.md`, chưa làm.
6. Ngoài brief nhưng nằm trong `loadSoft`: ghế bành thứ nhất không còn được vẽ dưới mái đóng (bớt 4 172 tam giác và 2–4 lượt vẽ ở mọi mức).

## Giữ nguyên, không đụng
Màu và pháp tuyến của mặt đất (cùng bộ đỉnh), lưới đổ bóng của mặt đất, vật liệu cỏ và mọi mặt nạ cỏ (đường, sân, trại, chỗ có công trình), thứ tự số ngẫu nhiên lúc dựng,
các nếp vải đã mô phỏng (`blender/soft.glb`), chất liệu vải, `casterSweep`, mọi LOD của các vòng trước, đèn, hậu kỳ. Mức Thấp nhìn y như trước.

## P0
Không có.

## P1
Không có. Gặp và đã sửa trong lúc làm:
- `applyQ` chỉ ghi đè khoá mà một mức có tên, nên `grassFar` của Cao dính sang Vừa/Thấp (cỏ Thấp mất kiểu lá rộng và thưa đi 15 %): mọi mức nay đều khai `grassFar` và `lod`.
- Chăn ngày thu cạnh bị loang bóng và răng cưa ở mép gập: đổi sang bỏ nguyên hàng/cột của lưới mô phỏng.
- Chăn lúc ngủ có mảng tối do mặt bị lật khi so pháp tuyến từng mặt: quay cả tấm theo pháp tuyến gốc.
- Ghế bành: khối nệm này lấy pháp tuyến của khối bên cạnh (vệt tối ở L1/L2), và UV trượt: thu từng khối riêng, lấy pháp tuyến và UV từ chính nó.
- Cỏ bản đầu vẽ đủ ba lá cho tới đúng điểm cuối rồi mới bỏ lá thứ ba, nên ở ảnh cao 1080 góc mặc định vẫn 3 lá mà nhìn như 2: tách lá thứ ba thành lượt vẽ riêng, bớt dần theo khoảng cách.
- Vòng lặp chọn bước chạy mỗi khung kể cả ở Thấp (0,18 ms): Thấp nay thoát ngay, các mức khác chỉ tính khi máy quay đổi.

## P2 đã biết
1. Cỏ tiền cảnh ở góc mặc định, khi phóng to ảnh, hơi sợi và hở đất hơn bản cũ (xem `compare-max-default-high-crop.jpg`, `compare-max-default-summer-high-crop.jpg`,
   `compare-max-default-high-1080p-crop.jpg`). Núm chỉnh: `QUAL.high.grassFar` (0,93), `GRASS_FAR` ([30, 70]), `GRASS_FAR_WIDE` (1,25).
2. Chưa xem chuyển động: ô mặt đất đổi bước, lá cỏ thứ ba thụt xuống, đồ vải đổi lưới khi zoom đều mới kiểm bằng ảnh tĩnh ở hai phía của ngưỡng.
3. Cận cảnh ở Cao vẫn 750–900 nghìn tam giác cảnh: phần lớn đảo nằm trong khung và trong tầm bước dày, và cỏ không cắt được theo vùng (một `InstancedMesh`, thứ tự ngẫu nhiên).
4. Số tam giác mặt đất ở cùng một góc phụ thuộc máy quay vừa từ gần ra hay từ xa lại (trễ ±6 %): 76–95 nghìn ở góc mặc định.
5. Trên máy phát triển benchMs không cải thiện đo được (trong nhiễu ±0,3 ms); lợi ích trên Iris Xe chưa đo.
6. Sọc nhung trên mặt ngồi ghế bành đổi dáng nhẹ: UV của nệm là phép chiếu đứng nên sọc đi theo đường đồng mức của mặt nệm, lưới khác thì sọc khác. Không đẹp hơn, không xấu hơn.
7. Chăn lúc ngủ L0 còn 2 972 tam giác (vượt mốc 1 500); vùng nhàu ở mép buông vốn lởm chởm từ bản mô phỏng gốc, tôi không sửa hình.
8. Mặt đất ở Vừa nay xuống bước thưa nhất ở xa (trước là một lưới đều); chưa so cận cảnh ở Vừa.
9. Bật `wireframe` trên vật liệu mặt đất (chỉ để gỡ lỗi, trò chơi không dùng) cho khung đen; chưa tìm nguyên nhân, chưa thử trên trang trước B9.
10. `dao-soft.js` giữ định dạng cũ (một GLB base64, chưa nén lưới): 794 KB cho 24 644 tam giác là còn nặng; meshopt hoặc lượng tử hoá sẽ bớt thêm nhưng cần bộ giải mã trong trang.

## Lệch so với bản cũ (chủ dự án nên biết)
- Ở Cao, nhìn từ xa, mỗi túm cỏ còn hai lá và rộng hơn tới 1,25 lần; số túm bớt tối đa 7 %.
- Ghế bành cạnh lò sưởi không còn hiện khi mái đóng (trước đây nó được vẽ sau tường, không ai thấy).
- Nhấp đúp lên mặt đất vẫn chạy (đã thử: máy quay bay tới điểm nhấp, tia dò 18 ms).

## Chưa xem
Video chuyển động; máy yếu thật; mức Tối đa; mùa xuân; mưa, tuyết, sương; ban đêm trong nhà; chăn lúc ngủ trong trang (chỉ xem render Blender);
cận cảnh ở Vừa; cửa sổ dọc (điện thoại).

## Kết luận
PASS theo tự chấm: không còn P0/P1; hình giữ nguyên ở mọi ảnh đã chụp trừ bãi cỏ xa ở Cao (−0,2 điểm, P2-1); tam giác cả khung ở Cao giảm 24–29 % tuỳ cỡ khung và trạng thái đảo.
Người điều phối nên soát trước hết ba ảnh cắt cỏ nêu ở P2-1 và `compare-cloth-bed-eye-low.jpg`, `compare-cloth-armchair-eye-high.jpg`.
