# L4d / B8: tự chấm (khắt khe như Gemini)

Người chấm: worker (Gemini hết hạn mức). Chấm trên ảnh `compare-*.jpg` trong thư mục này (49 cặp trước/sau + 4 ảnh cắt phóng to):
góc mặc định 6h/12h/18h/22h, sương, mưa, bão, tuyết ở Cao và Thấp; góc rộng; cận mây; cận ống khói; thác; đom đóm; lá rơi; cận mưa, cận tuyết;
cận đồ vải ở Cao và Vừa; cận có DOF ở Vừa và Cao.
Thang 10. Không có điểm Gemini riêng cho từng nhóm khí quyển, nên điểm "cũ" là tôi chấm lại bản ở commit 1ae1078.
Mọi ảnh là ảnh tĩnh: chuyển động (khói cuộn, lá xoay, mưa rơi, đom đóm lấp lánh) tôi chỉ xét qua vài khung chụp ở các thời điểm khác nhau, chưa xem video.

## Điểm

| nhóm | cũ | mới | vì sao |
|---|---|---|---|
| mây | 6,5 | 7,5 | Cũ: các cầu thấp đa giác xếp chồng, đọc được mặt phẳng ở mép, bóng tím là cả khối dưới. Mới: đụn bông tròn mép mềm, chân cắt phẳng ngả màu lạnh của trời, đỉnh sáng; không thấy viền thẻ vuông ở ảnh nào đã chụp, kể cả nhìn từ gầm lên. Trừ: ở 18h dải bóng tím dưới chân mỏng hơn bản cũ nên bớt kịch tính; trong một đám các đụn hơi đều cỡ. |
| khói ống khói | 5,0 | 7,5 | Cũ: 18 cụm thưa, ra ở thân ống thấp hơn miệng 1,1 m (lỗi biến trỏ chung), có lúc vắng tới 99 s. Mới: làn mảnh liền từ miệng ống, cuộn và tan dần, màu theo giờ, thấy cả ban đêm. Trừ: lúc 12h (bếp tắt, nhịp thưa) vẫn đọc thành vài cụm rời chứ chưa thành làn. |
| sương sáng sớm | chưa có | 7,0 | Mới: một lớp mỏng dưới gầm đảo và trên ao lúc 4h24–8h36, nhẹ khi sương/mưa/tuyết. Đúng hướng brief ("mỏng sát mặt nước và gầm đảo"). Trừ: vành dưới gầm đảo còn đọc được thành các vệt cong đều theo vòng ở góc mặc định lúc trời sương (xem `compare-default-fog-low.jpg`, mép trái đảo). |
| sương chân thác | 6,5 | 6,5 | Cùng dáng, cùng chỗ; nay là thẻ trong lượt vẽ chung. Không hơn, không kém. |
| mưa | 6,0 | 7,0 | Cũ: đoạn thẳng 0,5 m một màu, lẫn khoảng 40 vệt dài 30 m cắt ngang khung do lỗi quấn vòng. Mới: vệt 1,2–2,8 m đầu sáng đuôi mờ, hết vệt lỗi. Trừ: lúc bão ở Thấp vệt dày và đều, hơi che đảo hơn bản cũ. |
| tuyết | 7,0 | 7,0 | Giữ dáng và mật độ; bông tròn mềm thay điểm vuông, khác biệt gần như không thấy ở góc mặc định. |
| lá/cánh hoa rơi | 5,5 | 6,5 | Cũ: tấm tứ giác xoay. Mới: lá nhọn có gân, xoay và lật. Trừ: không còn nhận bóng và đèn của cảnh (xem P2-1). |
| đom đóm | 6,5 | 6,8 | Cùng vị trí và đường bay; thêm lấp lánh nhẹ, cỡ tối thiểu 2,4 px nên không mất ở xa. |
| mây tưới vườn | 6,5 | 6,5 | Dáng bông giống mây trời, ngang bản cũ; cả hai bản đều bị lốm đốm do AO của cảnh sau đè lên (có sẵn). |
| ánh lửa lò | 6,5 | 6,5 | Không tách được trên ảnh (hai ảnh khác nhịp bập bùng); đã đọc bộ đệm thấy thẻ đúng chỗ, đúng màu. Giữ điểm. |
| đồ vải Tomori (sheen → Standard) | 8,0 | 8,0 | Ở cận cảnh Cao và Vừa hai bản gần như không phân biệt được: vân dệt, độ nhám và viền sáng mềm ở mép mũ/vai áo còn nguyên (`compare-cloth-high-crop.jpg`). |
| DOF khi lại gần (Vừa) | 6,0 | 7,5 | Cũ: lại gần thì tiền cảnh và cả ống khói sau nhân vật nhoè mạnh, mất chi tiết vừa dựng ở B1–B7. Mới: tiền cảnh và trung cảnh rõ, xa vẫn mềm. Góc mặc định không đổi (`compare-dof-default-mid.jpg`). |
| góc mặc định 12h/18h/22h (Cao và Thấp) | 8,1 | 8,2 | Gần như nhau; khác biệt thấy được là mây mềm hơn và có khói. |
| góc mặc định 6h, sương | 7,5 | 8,0 | Thêm lớp sương dưới gầm đảo, khói bếp sáng sớm. |

## Đối chiếu yêu cầu của brief

- Nhóm khí quyển ≤ 3 lượt vẽ: **1** lúc quang (12h, 21h, bão), **2** lúc 6h/sương/mưa/tuyết (`air` + `morning mist`); tia sét thêm 1 chỉ trong lúc chớp. Trước: 27–37.
- "Chuyển động trong vertex shader theo `uTime` + pha instance": chỉ mưa và tuyết (2 600 thẻ) làm đúng như vậy. Mây, khói, lá, tia lửa, đom đóm (≤ 616 thẻ)
  vẫn tính trên CPU rồi ghi vào bộ đệm instance, vì chúng phụ thuộc trạng thái trò chơi (gió, nhịp bếp, vị trí Tomori); giá: khoảng 0,07 ms `logic` mỗi khung.
- "Sương: một mặt/khối với shader, không chồng nhiều thẻ trong suốt": sương sáng sớm đúng như vậy (một mesh); sương chân thác vẫn là 22 thẻ nhưng nằm trong lượt vẽ chung.
- Sheen → Standard: không còn `MeshPhysicalMaterial` trong trang.
- DOF: giảm khi lại gần, Vừa vẫn bật, mờ xa giữ.
- `refreshEnv`: theo ngưỡng màu trời; một ngày quang 1x: 131 → 70 lần.
- Không làm: không giảm đèn điểm, không đổi `rtScene`, không bỏ AO ở Vừa, không thu bloom.
- Giữ: thời tiết, giờ, mùa, sự kiện I1; hạt Magic và tia sét không đụng.

## Art bible mục 8

- Diorama vẽ tay ấm áp: mây bông mép mềm và khói mảnh hợp hơn với nhà và cây đã dựng lại; không có thẻ cứng hay viền vuông trong ảnh đã chụp.
- Không xấu đi ở Thấp: đã so từng cảnh mặc định ở Thấp (6h, 12h, 18h, 22h, sương, mưa, bão, tuyết); mây ở Thấp ít đụn hơn nhưng đụn to hơn nên bóng hình đám mây giữ.
- Bảng màu: mây, khói, sương lấy màu từ màu trời và ánh sáng hiện hành (`Air.light`, `sky0`), không thêm màu mới ngoài bảng.

## P0

Không có.

## P1

Không có. Trong lúc làm đã gặp và sửa: mây lần đầu là đĩa nhoè không có khối (thêm chân phẳng và bóng theo độ cao); mây che lẫn nhau sai thứ tự khi nhìn từ gầm (sắp theo hướng nhìn);
khói ra ở thân ống (lỗi biến trỏ chung có sẵn); nhịp khói kẹt 99 s (có sẵn); ngưỡng `refreshEnv` 6 % cho số lần nhiều hơn bản cũ (nới lên 12 %);
đom đóm dưới 1 px biến mất ở xa (đặt cỡ tối thiểu).

## P2 đã biết (để vòng đánh bóng)

1. Lá rơi và tia lửa không còn nhận bóng đổ và đèn điểm của cảnh; màu nhân với ánh sáng chung của giờ (`Air.light`). Lá bay qua vùng bóng nhà sẽ không tối đi.
2. Mây lúc hoàng hôn: dải bóng tím dưới chân mỏng hơn bản cũ.
3. Mây tưới vườn lốm đốm do AO của cảnh phía sau đè lên vật trong suốt (có từ trước B8).
4. Chưa có ảnh trước/sau cho tia lửa/vụn gỗ/giọt nước, sương buồn trên ao, khói chú hỏng, khói mèo; ánh lửa lò không tách được trên ảnh.
5. Khói lúc 12h (bếp tắt) là các cụm rời.
6. Vành sương dưới gầm đảo còn hơi đều theo vòng.
7. `drawReport` đếm `air` là 2 tam giác (thực 1 232 lúc quang, 6 432 lúc mưa/tuyết), nên cột tam giác của B8 thấp hơn thực khoảng 1–6 nghìn.
8. Thấp vẫn dùng đủ 2 600 thẻ mưa/tuyết (5 200 tam giác) như Cao.
9. Hạt Magic (1 `Points`) chưa gộp vào `air`.
10. Ghi thẻ trên CPU tốn thêm khoảng 0,07 ms mỗi khung; benchMs tổng không đổi trong mức nhiễu của máy đo.
11. Bão ở Thấp: vệt mưa dày, che đảo hơn bản cũ một chút.

## Lệch so với bản cũ (cần chủ dự án biết)

- Khói phun từ miệng ống khói (trước: từ thân ống) và dày nhịp hơn; ban đêm nay thấy khói.
- Có sương sáng sớm mới (4h24–8h36), và một lớp nhẹ khi trời sương, mưa, tuyết.
- Vệt mưa dài hơn, đầu sáng đuôi mờ; hết các vệt dài 30 m.
- Đom đóm lấp lánh nhẹ.
- DOF dịu khi máy quay lại gần dưới 24 đơn vị (còn 40 % ở dưới 6 đơn vị).
- Môi trường phản chiếu dựng lại thưa hơn vào trưa và đêm, dày hơn một chút lúc bình minh và hoàng hôn.

## Chưa xem

Xuân và hạ; mức Tối đa; video chuyển động; hoạt cảnh I1 đang diễn ra (đèn trời, phép) ngoài ảnh mây phép `compare-wand-cloud-high.jpg`; máy yếu thật.

## Kết luận

PASS theo tự chấm: không còn P0/P1, nhóm khí quyển 1–2 lượt vẽ (đích ≤ 3), hình không xấu đi ở ảnh nào đã chụp; mây, khói, mưa, DOF cận tốt hơn rõ,
tuyết, sương thác, mây tưới, đồ vải ngang bản cũ. Điểm "cũ" đều do tôi tự chấm nên cần người điều phối soát lại ảnh,
nhất là `compare-cloud-18h-high.jpg` (P2-2) và `compare-default-fog-low.jpg` (P2-6).
