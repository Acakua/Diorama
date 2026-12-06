# U1i · Astra chấm giao diện đã nhập game — lần 1

**8,0/10 · Chưa duyệt tích hợp.** Phần khó nhất của Sổ đã đạt: bỏ đơn thì có chỗ, nhận đủ thì khóa, gửi hàng thì số kho và tiền khớp biên nhận. Phiếu của Nao cũng chỉ hứa số hàng cất được. Hai việc chặn duyệt nằm **trên đảo**, không nằm trong phép tính giao dịch: ở 412 px một số biển chỉ sai chỗ; ở một khung Cao 1600 px gần như cả đảo bị một hình chữ nhật đen phủ kín. Điểm thứ hai là lỗi **của bằng chứng nộp**, chưa đủ để quy cho game.

**Căn cứ:** bản thiết kế U1 đợt 3 được duyệt **8,7/10** trên trang thử, nhất là mục «Khi nhập game»; brief C1/U1, thiết kế giao diện nông trại và art bible §8. Đã mở riêng **11 tờ so sánh, 24 ảnh TRƯỚC và 103 ảnh SAU**. TRƯỚC là trang game cũ, không phải prototype U1. Đối chiếu thêm kết quả bấm và đo tọa độ đã nộp; Astra không chạy trang, không bấm thử và không đo FPS.

| Hạng mục | U1 duyệt → U1i (/10) | Nhận xét trên cảnh thật |
|---|---:|---|
| HUD, giờ, lời kể, bản tin | 8,8 → **8,2** | Tờ 04: lúc 08:00, phiếu ngắn thay cho Sổ tự mở, bản tin và nhiều thông báo. Tuy nhiên, tin ngoài giao dịch vẫn xuất hiện cạnh phiếu/thẻ trong một số khung. |
| Sổ, tab, đơn hàng và thẻ khách | 8,9 → **8,8** | Tờ 02/09: gáy vải, mực trên giấy, tab chọn và lý do khóa giữ được phân cấp. Tờ 06: ở 10:40, «8 củi → 336 xu» là việc nên làm; «Còn thiếu 32 xu» nằm ngay ở La bàn mây. Không cần giữ giá mẫu của trang thử. |
| Bộ icon | 8,6 → **8,6** | Tờ 01/03/06: thấy đầu cắt của khúc củi, cổ chai, dáng trứng và buồm ngay trên kính/giấy/gỗ. Có thể nối cùng món từ HUD sang biển rồi vào thẻ. Không trừ điểm icon vì mũi biển đặt sai. |
| Dấu trên đảo và phản hồi | 8,6 → **7,2** | Biên nhận gửi/thu đặt đúng chỗ. Huy hiệu khách ở biên rồi thành biển tên khi thuyền vào khung (tờ 11). Trên điện thoại, thấy trọn biển không đồng nghĩa với biết biển đang chỉ vật nào. |
| Màn hẹp | 8,5 → **7,4** | Tờ 07: giữ nút «Sổ của Nao» có tên, thẻ khách từ đáy, nút đóng và đồng hồ nằm ngoài vùng nội dung cuộn. Nhưng lệch neo ở mép phải xuất hiện cả lúc vừa mở đảo, không chỉ khi kéo máy. |
| **Tổng thể** | **8,7 → 8,0** | Giữ thiết kế đã duyệt; sửa lớp đặt biển, xếp bảng và chứng minh lại khung mất cảnh. |

## Điều kiện «Khi nhập game» — giao dịch đạt ở đảo có ba chỗ nhận đơn

| Điều kiện của U1 | Điều đọc được trên ảnh U1i | Quyết định |
|---|---|---|
| **Sổ đầy → bỏ một đơn** | Tờ 09, chuỗi 1 → 2: khi 3/3, Đài thiên văn (+53 xu) và Ông lái đò (+32 xu) đều có nút «Nhận đơn» nhạt và **một** lý do chung. Bỏ đơn Hội phù thủy đang thiếu thuốc: đơn ấy biến mất, Sổ còn 2/3, dòng mới báo còn một chỗ và cả hai nút trở về viền mực. Ở 412, khi cuộn không còn thấy số đầu trang nhưng lý do vẫn ở đầu hai lời đặt. Bước xác nhận «Bỏ thật?» do phép thử ghi lại, không phải một khung trong tờ 09. | **Đạt.** Bỏ đơn giải phóng chỗ thật; không biến hai lựa chọn thành hai nút vàng. |
| **2/3 → nhận một đơn → 3/3** | Chuỗi 2 → 3: Đài thiên văn chuyển từ «Nhận đơn» sang hàng đang nhận, có nút «Gửi hàng». Ông lái đò vẫn hiện món và thưởng nhưng «Nhận đơn» nhạt trở lại, lý do đủ ba đơn xuất hiện. Thấy nút còn lại và lý do cùng khung ở 412. | **Đạt.** Không mở lại P1 «Sổ đầy vẫn mời nhận». |
| **Gửi đơn, dùng số giao dịch thật** | Chuỗi 3 → 4a → 4: Sổ tạm nhường cảnh cho hạc. Khi Sổ trở lại, biên nhận ở đầu danh sách ghi **+16 xu, đã gửi 3 quả trứng cho Bà Sáu đảo Mây Thấp**. HUD từ 462 lên 478 xu, trứng từ 7 còn 4; ở 412 đọc trứng ngay trên đầu Sổ. Sổ 2/3, nút hổ phách chuyển sang Cô thợ rèn. | **Đạt.** +16 là tiền thật trong bộ ảnh này, không phải +15 của prototype. Khoảng Sổ lùi 5 giây/biên nhận sống 14 giây là theo ghi chú, không đo từ ảnh. |
| **Thu một phần** | Tờ 04/10, ngày 16, 08:00: kho 19/24, có 13 khúc chờ, phiếu chỉ mời **«Thu 5 khúc củi»**. Sau đó HUD 24/24, biên nhận «Đã cất 5 · Còn 8 ở đống củi», biển «8 · kho đầy». Thẻ Đống củi lúc 10:31 nói phải bán hoặc dùng bớt, nút «Thu củi» nhạt. | **Đạt.** «Giỏ đầy» là có hàng chờ, «kho đầy» mới là không cất được. Giữ lối bấm biển kho đầy để xem lý do, không giả làm lệnh thu. |
| **Nhiều giỏ chờ, chỉ một số kho nhận được** | Tờ 05/10: củi 24/24, còn 8 khúc; 2 thuốc, 4 trứng và 3 cá có thể cất. **«Thu cả 3 chỗ»** không tính đống củi hay 6 mảnh tinh thể phải nhặt riêng. Biên nhận liệt kê đúng ba món, củi không đổi và nút thu còn lại khóa. Ở 1280, HUD sau thu hiện cá 7, trứng 11, thuốc 5; ở 412, biên nhận đủ để hiểu kết quả mà không cần mở Sổ. | **Đạt về dữ liệu và lời hứa.** Đánh giá bố cục dùng khung 412, 1280 và Thấp 1600 còn thấy đảo; không lấy khung đen làm bằng chứng bố cục đạt. |

Hai bộ thử đã nộp ghi **22/22** ở mỗi cỡ 1600 và 412, gồm từ chối nhận khi đầy và đối chiếu số nhập/xu với trạng thái game. Sức chứa Sổ phụ thuộc cấp đảo; chỉ kho củi có trần trong phiên bản này. Ảnh chứng minh trường hợp **3 chỗ**, chưa chứng minh cách hiện chữ ở đảo mới chỉ có **2 chỗ**. Chưa thấy bằng chứng nào buộc sửa lại luật giao dịch.

## Hai P1 cần xử lý trước lần chấm lại

**P1 · U1i-01 — Biển gỗ ở 412 px chỉ sai vật.** Tờ 11, ô «Xoay phải · 412», 10:49: biển cá «3» ở sát mép phải, mũi chúc xuống thay vì nối rõ tới chỗ câu; biển trứng «4 · đầy» ngay phía trên. Ở ảnh HUD 10:31, biển trứng cũng còn nguyên chữ nhưng không cho biết chắc chuồng ở đâu. Với vòng chơi «thấy dấu → bấm để thu», lệch hơn cả một đích chạm 44 px là sai chỉ dẫn, không chỉ xấu. Không có bằng chứng nút chuyển **nhầm hàng**.

- Số đo chi tiết phân biệt **5 biển lỗi trong 4 trạng thái máy ở 412**, không phải 5 trạng thái khác nhau: vừa mở – trứng 75 px; kéo phải – cá 62,7 px; kéo trái/lên – củi 78,5 px **và** trứng 80 px; lăn xa – cá 64,3 px. Lăn gần không có lỗi đo này. Trong 76 biển chỗ làm được đo, 71 biển còn lại lệch tối đa 0,6 px; 102 dấu khác chỉ được kiểm nằm trong khung/không đè nhau. Không dùng con số 0,6 px để duyệt neo khách hay tinh thể.
- **Sửa:** cố định **đầu mũi** tại hình chiếu của vật, dịch **thân biển** về phía còn trống. Nếu cần tránh biển khác, nối thân tới đúng điểm đó bằng một nét gỗ mảnh 1–2 px; nếu vật ngoài khung, dùng huy hiệu chỉ hướng ở biên, không dùng mũi chúc xuống một vật trong khung. Giữ lề 12 px và đích chạm 44 px. **Duyệt lại:** ở 412 × 860, chụp cả năm tư thế, nhất là kéo trái/lên có **hai** biển lỗi; đối chiếu điểm chiếu và đầu nét, nhắm ≤2 px cho vật trong khung, không cắt chữ/đè biển. Giữ một cặp 1280 hoặc 1600 để chắc không làm hỏng góc rộng.

**P1 · U1i-02 — Khung duyệt bị đen ở cảnh thu nhiều chỗ, Cao 1600.** Trong ảnh rời SAU «return-multi-high-1600», ngày 16 lúc 08:00, hình chữ nhật đen che nhà và gần hết đảo; trên vùng đen vẫn có biển gỗ, trong khi phiếu giấy bên trái đọc được. Ô SAU/Cao tờ 05 và ô tương ứng tờ 10 lặp lại **cùng khung**, không phải ba lần lỗi độc lập. TRƯỚC/Cao, SAU/Thấp và khung SAU khi đã thu vẫn có cảnh. **Không kết luận canvas luôn mất hay UI gây lỗi dựng hình.** Chụp lại Cao 1600 cùng kho 24/24 và cùng góc, giữ khung trước mở phiếu, khi mời «Thu cả 3 chỗ» và sau bấm. Nếu các khung nguồn sạch, thay đúng ảnh lỗi và hai ô tổng hợp; nếu đen tái xuất ở khung nguồn, xử lý lỗi hiển thị trước khi thay ảnh. Đóng P1 khi nhìn được đồng thời cảnh, biển và phiếu ở trạng thái đang mời thu.

## Các điểm còn lại

- **P2 · Tin ngoài giao dịch vẫn chen vào.** Ảnh 412 lúc 10:31: thẻ Đống củi mở ở đáy nhưng phía trên vẫn có phiếu «Hồ Ánh Trăng có thêm một chú koi vàng óng». Ở bản tin sáng 08:00, câu này lại nằm ngay dưới bản tin; ở 1280 sau thu nhiều chỗ, chuyện củ Mandrake đứng cạnh biên nhận. Đây không phải thông báo thu trùng, nhưng trái với ghi chú «tin chờ» và lại buộc đọc hai việc. Khi mở phiếu/thẻ/bản tin, **thu cả tin đang hiện** chứ không chỉ chặn tin mới; trả tin về nhật ký hoặc phát sau khi đóng. Chụp lúc tin có trước, mở thẻ rồi đóng; trong khung mở chỉ giữ phản hồi của việc đang làm.
- **P2 · Băng đêm chạm Sổ ở 1280.** Ảnh Phòng thủ ban đêm 21:27: góc trái trên của Sổ che đoạn phải nút «Ngủ tới sáng» và cắt câu trên phiếu chuyện đảo. Ở 1600 chúng tách được. Khi mở Sổ ở 1280, dành trọn khoảng cho băng giữa HUD và gáy Sổ; nếu không đủ rộng thì rút băng còn một hàng + nút, cách gáy ít nhất 8 px. Không thu cỡ chữ để nhét. Kiểm lại khung 1280 × 720, phải thấy toàn nút; hoãn phiếu tin như điểm trên.
- **P3 · Một lý do bị in ba lần trên phiếu.** Ảnh sau thu củi và sau thu nhiều chỗ (08:00, rõ ở 412): «Kho củi đã đầy 24/24» hiện trong biên nhận, hàng củi còn chờ và cạnh nút khóa. Giữ kết quả «Đã cất 5 · Còn 8», giữ **một** lý do cạnh nút; bỏ hai câu lặp. Không bỏ số khỏi HUD hay biển. P3 cũ «dự báo giỏ lặp trên HUD và thẻ khách» **chưa đủ bằng chứng để đóng**: thẻ lái buôn 10:40 có giao dịch được, không tái tạo lúc mọi hàng khóa. Cần cặp đóng/mở cùng một khách ở 412 khi giỏ sắp đầy.

**Art bible §8:** (a) **PASS** cho tiêu điểm thu/gửi trong các khung có cảnh; **FAIL** ở khung Cao bị đen. (c) **PASS** cho kính rừng, giấy, mực và biển gỗ. (g) **FAIL** cho tích hợp tổng thể vì biển sai neo và bảng chồng ở 1280, dù chữ giao dịch rõ. (b), (d), (e), (f) **NOT JUDGED**: không chấm màu bốn mùa, nhân vật, mép đảo hay hiệu ứng 3D từ bộ ảnh UI.

**Giới hạn kỹ thuật:** QA báo bố cục 63/63, tương phản 42/42 (thấp nhất 4,84:1), icon 88/88; các phép này không kiểm cảnh bị đen hay từng mũi biển. Số đo Thấp sau nhập 127–129 lượt vẽ, 4,23–4,62 ms/khung trên GTX 1660 SUPER, **không** chứng minh chi phí ghép lớp trên Iris Xe. Chưa nghiệm thu chạm thật, bàn phím, trình đọc màn hình, đảo mới hay mưa/tuyết. Việc cho bán lô 2–4 món ở thuyền chợ là quyết định luật chơi của điều phối, không phải điều kiện mỹ thuật.

**P1 còn mở: U1i-01 — neo biển chỗ làm ở 412 px; U1i-02 — khung thu nhiều chỗ Cao 1600 px không còn thấy đảo.**

VERDICT: FAIL
