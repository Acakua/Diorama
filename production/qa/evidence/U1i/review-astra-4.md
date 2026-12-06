# U1i · Astra chấm đợt 4 — chơi trực tiếp trên đảo

**8,9/10 · Duyệt, tăng từ 8,4. U1i-04 đóng; không phát hiện P1 mới.** Ở 412 px, người chơi không còn được bảo bấm vào một khay vắng mặt. Khi thấy luống, có đủ ba hàng để chọn; khi luống khuất, lời đáp chỉ đường; chọn «Bí non» có biên nhận đúng. Điểm yếu còn lại nằm **trước** bước ấy: ở góc mở đầu, phần luống lộ ra để chạm nhỏ hơn nhiều so với ba hàng hạt.

**Phạm vi:** chấm việc thực hiện §0.13–0.16 của thiết kế, theo vòng ghé đảo và art bible §8; không chấm lại quyết định chơi trên đảo. Đã mở 235 ảnh đợt 4: 7 tờ so sánh 19–24, 55 ảnh của bốn nhóm sửa, 29 khung thao tác/sau smoke và 144 khung bố cục. Chữ chú thích ngoài ảnh không tính là lời trò chơi. Số đo dưới đây là số QA đã nộp; Astra không chạy trang.

| Hạng mục | /10 | Căn cứ |
|---|---:|---|
| HUD, giờ, bản tin và Sổ | 9,0 | Kho và giờ đọc được cả khi mở thẻ; trạng thái sau smoke còn hai tờ giấy tranh chỗ. |
| Icon, giấy, kính và gỗ | 9,1 | Ở vườn, giấy trả lời **khi nào chín**; ba hàng gỗ ngay dưới trả lời **chọn giống nào**. Không cần học thêm một loại nút. |
| Neo biển và vật khuất | 8,7 | Huy hiệu ngoài biên giữ đúng hướng khi vuốt. Một số biển vẫn lộ nửa thân sau bảng phụ. |
| Nhận ra thao tác lần đầu | 9,1 | Ngày 1, tên chỗ và động từ «Chạm» nằm trên chính biển cần bấm. Học vuốt sau khi đã gọi được một lần. |
| Gọi, vuốt và đọc kết quả | 9,2 | Nhìn ra số hàng, thứ tự gọi và kết quả cất kho; không cần đợi nhả tay để thấy mũi tên cá. |
| Dặn Tomori và đổi giống | 8,9 | Chỗ ở lại có cờ kể cả sau khi thu xong; chọn giống có tên, thời gian và xác nhận. Khay đôi lúc đứng xa luống. |
| Chơi ở 412 px | 8,4 | Đích chọn giống đủ 44 px; đích **mở** khay ở góc đầu chưa dễ tìm bằng ngón tay. |
| **Tổng thể** | **8,9** | Đủ bằng chứng cho vòng ghé đảo; không đồng nghĩa đã nghiệm thu trên điện thoại thật. |

## P1 U1i-04 — đóng theo điều kiện của lần 3

| Tờ 19 · 412 × 860 | Điều nhìn thấy và kiểm được |
|---|---|
| **A — góc mở đầu** | 10:33: chạm phần luống sát mép phải tại (390, 338). Dưới câu «Bấm một hàng bên dưới để đổi giống» là **Bí non · 1 giờ / Bí vườn · 3 giờ · đang trồng / Bí khổng lồ · 8 giờ**. 10:35: khay nhường chỗ cho «Gieo bí non · Chín sau 1 giờ. Thu xong luống tự gieo lại.» |
| **B — 90° thật** | Chạm luống tại (370, 555), vẫn thấy đủ ba hàng; chạm hàng đầu có cùng biên nhận và dòng «Nao gọi: Tomori đang ra vườn gieo hạt». Số đo ghi giống đổi từ `normal` sang `quick`, không chỉ đổi chữ trên phiếu. |
| **C — 28,6°, đúng góc ảnh lỗi cũ** | Màn vườn bí từng mang nhãn «yaw90» ở lần 3 thực ra ở **28,6°**, không phải 90°. Ở góc này luống ngoài mép phải. Ô C2 chỉ «Luống ở bên phải. Xoay đảo để chọn giống» kèm mũi tên phải, không mời bấm hàng. Lời đáp đầu do QA gọi; động tác xoay, chọn và nhận biên nhận sau đó là chạm giả lập. |
| **D — người chơi tự tới được** | Chạm luống → xoay ra ngoài, khay đổi thành chỉ hướng → xoay về, cả ba hàng trở lại → chọn «Bí non» và nhận đúng lời đáp lúc 10:38. Chuỗi này dùng sự kiện chạm từ đầu đến cuối, không gọi hộ vườn, không vào Sổ. |

**Phép phân xử:** trong bốn chuỗi, **800/800 khung có câu mời** đều có đủ ba hàng trong màn, cao 44 px ở 412 và nhận chạm ở tâm. Trong vòng xoay riêng, lần 3 có **469/722** khung mời mà thiếu hàng; lần 4 là **0/722**: 468 khung mời kèm đủ hàng, 254 khung chỉ hướng, không khung nào thiếu cả hai. Có **12/722** khung khay còn đó ngay sau khi luống ra ngoài trong phép xoay bằng mã. Đó là trễ đổi trạng thái, **không** phải lời mời thiếu đích bấm; chưa đo độ trễ khi xoay tay. Phiếu chỉ hướng vẫn hết hạn sau 8 giây. Không kết luận nó sẽ chờ một người xoay chậm vô thời hạn.

## Hai P2 và hai P3 của lần 3

| Điểm cũ | Phán quyết đợt 4 |
|---|---|
| **P2 · Không biết gọi lần đầu thế nào** | **Đóng.** Tờ 20, bản lưu ngày 1, góc mặc định ở cả 412 và 1600: sau «Đã hiểu», 08:12 có đúng một câu «Chạm đống củi để gọi Tomori» trên biển 8. Sau 60 ms câu tắt, viền sáng và «Tomori đang tới» xuất hiện, kho vẫn 6; sau 1,3 giây mới gợi vuốt, sau khoảng 10 giây kho lên 14. Tờ 24 xác nhận vòng đầu đã ở đống củi, không ở giữa đảo. Trường hợp **huy hiệu biên** là đảo cài sẵn, không phải bản lưu mới thứ ba: câu «Chạm chuồng gà…» neo ngay trên trứng ở mép phải. Chữ «đầy» vẫn có thể lẫn với «kho đầy»; chưa có thử người mới để kết luận họ luôn phân biệt được. |
| **P2 · Biển cá bị cắt khi còn giữ tay** | **Đóng cho lúc giữ.** Tờ 21, −28,6°, 10:34: củi lượt 1, trứng lượt 2, cá lượt 3; mũi tên cá nguyên ở mép phải. Quét 24 góc ở 412: từ 3 góc đè biển xuống 0; lề xấu nhất từ −23,1 lên 12 px; 36/36 mũi tên nguyên thay vì 20/36. Có 9/93 biển đã gọi bỏ chữ khi chật, giữ số hàng và viền; chữ đầy đủ trở lại khi nhả. Mép ngoài đứng yên, **không phải tâm đứng yên**: tâm dời tối đa 21,6 px. Phép này không đo va chạm thoáng qua của biển cạnh vật *sau* khi nhả. |
| **P3 · Mất dấu nơi Tomori ở lại khi lời đáp tắt** | **Đóng.** Tờ 22: lúc 10:40, lời đáp đã tắt nhưng cờ 16 px vẫn nằm trước mũi tên cá; lúc 12:03, hết cá chờ thu thì còn hình cá–cờ–mũi tên, **không còn số 3**. Xoay bến vào khung lúc 12:06 thì huy hiệu tắt. Tờ này đặt lệnh ở lại bằng công cụ QA; bằng chứng kéo–thả riêng là nhóm E, đạt 4/4 ở mỗi cỡ, vị trí cờ cách đích 0,14 m. |
| **P3 · Lặp dự báo khi thẻ khách khóa** | **Đóng bằng cặp ảnh đúng điều kiện, không phải nhờ sửa mã mới.** Tờ 23, cùng lái buôn, 3 xu, kho không có bí, vườn lớn 93%: thẻ đóng lúc 10:40 thì kính báo 12 phút; mở lúc 10:41 thì chỉ thẻ báo 12 phút, kính chuyển sang «Chưa có đơn nào»; đóng lúc 10:43 thì dự báo về kính. Ba nút đều khóa, lý do gắn với từng hàng; lý do thiếu 87 xu của rương có trong số đo, nằm dưới phần ảnh đang cuộn. |

## Điểm còn lại — không mở P1 mới

- **P2 · Khó chạm luống lần đầu.** Tờ 19 A1, 412 px, 10:33: huy hiệu trứng nằm ngay dưới phần đầu luống sát mép phải. Phần luống còn chạm được chỉ khoảng **50 × 25 px** theo QA; bấm trúng một tọa độ không chứng minh người mới tìm thấy nó. Giữ nguyên góc máy; chừa một vùng chạm **44 × 44 px** trên đầu luống mà không lấy mất vùng bấm của trứng. Chỉ nới vùng vô hình ra phía không có biển; nếu hai đích vẫn tranh chỗ, dời huy hiệu dọc biên trong giới hạn neo. Kiểm cả hai lệnh ở cùng góc: bấm luống phải mở hạt, bấm trứng phải gọi thu. Khi khay đứng xa luống khoảng 100 px, ưu tiên một đầu chỉ ngắn ở cạnh phiếu nếu còn đường trống; không kéo nét xuyên qua biển khác.
- **P2 · Bảng phụ cắt ngang biển gỗ.** Ở bảng **Điều khiển**, 412 px/28,6°, mép kính bên phải che biểu tượng và số củi, chỉ chừa «đầy ⚑ →»; ở thẻ **Lái buôn**, 412 px/90°, 10:41, mép giấy cắt ngang huy hiệu củi có cờ. Phép bố cục vẫn tính hai màn đạt nhưng danh sách `underOpenPanel` ghi chính các biển này. Khi mở bảng, nếu thân biển giao với bảng, ẩn **cả thân lẫn vùng chạm** rồi khôi phục khi đóng; chỉ giữ biển nằm trọn bên ngoài. Đây là lỗi đọc ở bảng phụ, chưa phải bằng chứng tái phát đích thu giả của U1i-03 ở bản tin sáng. Nút của thẻ khách vẫn đọc được.
- **P2 · Cần kiểm tranh đích giữa Tomori và biển.** Nhóm E ở hai lượt cuối đạt, nhưng ghi chú có một lượt 1600 trên đảo thử chưa tải lại chỉ đạt **1/4** khi biển thuốc phủ lên cô. Không có ảnh chứng minh người chơi bị kẹt liên tục; cũng không thể lấy hai lượt đạt để xóa lượt hỏng. Nộp cặp cùng góc «cô dưới biển / cô vừa ra khỏi biển»; nếu tái hiện, ưu tiên đặt thân biển ngoài vùng bắt cô 48 px, không đổi lệnh bấm của cả biển thành lệnh kéo cô.
- **P3 · Dùng một cách nói cho một mốc thu.** Tờ 23 không còn lặp đồng thời, nhưng «Giỏ bí đầy» và «Vườn bí có thêm» không hứa cùng một trạng thái. Nếu cùng báo lúc luống chín, dùng «Bí chín sau 12 phút» ở cả hai vị trí. Ở tờ 20, dành «kho đầy» cho hàng không cất được; thử «giỏ đầy» thay «đầy» trên biển còn thu được, giữ mũi tên và lề 12 px.
- **P3 · Hai tờ giấy ở trạng thái sau smoke.** Ảnh 412 px ngày 2 cho thấy Sổ «Cách chơi» cắt ngang bản tin sáng; vẫn thấy × và «Đã hiểu». Đây là trạng thái do smoke cài, chưa chứng minh người chơi bình thường tới được. Kiểm lần ghé thứ hai khi chưa xác nhận hướng dẫn; nếu tái hiện, giữ bản tin ở dải thu gọn cho tới khi đóng Sổ. Không xếp P1 từ riêng ảnh này.

**Hồi quy và giới hạn.** U1i-01/02/03 giữ đóng. Hai cỡ 412/1600 đạt 21/21 phép thao tác và 18/18 giao dịch mỗi cỡ. Quét neo 88 góc mỗi cỡ ở 412/768: không đè biển, không dưới UI **trong bốn trạng thái đã quét**, lệch đầu mũi tối đa 0,6 px. Quét bước 1° ở 412/768/1600 không có bước nhảy trên 60 px khi neo dời dưới 15 px. Bố cục và tương phản tĩnh đạt 144/144 mỗi bộ; thấp nhất 4,84:1 trên 2.104 đoạn chữ. Các số đó không thay cho thử ngón tay trên máy thật: biển 768 vẫn chỉ cao 36 px. Chưa nghiệm thu bàn phím, trình đọc màn hình, giảm chuyển động hay Iris Xe; không có phép chạy lại lỗi khung đen trong đợt này.

**Art bible §8:** (a) **PASS** — nhà ở toàn cảnh, lời đáp ở cận cảnh có tiêu điểm rõ; (c) **PASS** — giấy, kính, gỗ phân vai nhất quán; (f) **PASS** trong các khung phản hồi đã nộp, không chấm mọi thời tiết; (g) **PASS** cho HUD và các bước chơi chính, còn P2 cắt biển khi mở bảng phụ. (b), (d), (e) **NOT JUDGED**: không dùng vòng UI này để duyệt lại mùa, nhân vật hay đáy đảo.

P1 còn mở: Không có.
VERDICT: PASS
