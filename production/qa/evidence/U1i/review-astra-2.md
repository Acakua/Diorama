# U1i · Astra chấm lại đợt 2

**8,2/10 · Chưa duyệt.** Đóng **U1i-01** cho lỗi đã tái hiện ở năm tư thế máy 412 px khi không mở phiếu, và đóng **U1i-02** cho khung đen ở mức Cao 1600. Mở **U1i-03** cho một trạng thái khác: khi phiếu Nao mở trên điện thoại, biển vẫn hiện như đích chạm trên đảo dù vật bị che; ở một góc xoay, chính biển lại khuất sau nút điều khiển. Nút «Thu cả 3 chỗ» và số hàng cất được **không sai**.

**Phạm vi:** đã mở từng ảnh trong bộ đợt 2: 5 tờ so sánh, 6 khung nguồn thu nhiều chỗ, 1 khung đen trước sửa, 23 ảnh biển và 21 ảnh HUD/thu hoạch/thẻ chỗ làm. Chấm theo brief U1, vòng chơi «thấy dấu → bấm để thu», art bible §8, bản chấm lần 1 và số đo lưu cùng ảnh. Không chạy trang, không dùng bản đang sửa cho đợt 3. Các số thử động dưới đây là kết quả QA đã nộp, không phải thao tác của Astra.

| Hạng mục | Lần 1 → lần 2 (/10) | Căn cứ |
|---|---:|---|
| HUD, giờ, lời kể, bản tin | 8,2 → **8,0** | Giờ và lời kể giữ được chỗ. Ở 768 px, hàng nút máy quay che phần cuối hàng kho. |
| Sổ, đơn hàng, thẻ và phiếu | 8,8 → **8,8** | Tờ 10: kho 19/24 thì chỉ mời thu 5 trong 13 khúc; khi kho 24/24, biên nhận nhiều chỗ ghi đúng 2 thuốc, 4 trứng, 3 cá, còn 8 củi. Giữ điểm Sổ/thẻ khách lần 1, không coi đây là bộ ảnh duyệt lại toàn bộ tab. |
| Bộ icon | 8,6 → **8,6** | Ở tờ 05/10, cùng dáng chai, quả trứng và con cá nối được từ biển sang dòng trên phiếu. Icon bị nút khác che là lỗi bố cục, không phải lỗi hình vẽ. |
| Dấu trên đảo và phản hồi | 7,2 → **8,2** | Khi nhìn được vật, mũi hoặc đầu đinh bám neo; khi vật ra ngoài, mũi tên thay cho mũi chúc xuống. Khi xoay, thân biển chưa ổn định. |
| Màn hẹp | 7,4 → **7,5** | Năm tư thế chỉ có HUD cải thiện rõ. Điểm chưa tăng tương ứng vì màn quay lại đảo với phiếu mở vẫn không cho biết chắc từng biển chỉ đâu. |
| **Tổng thể** | **8,0 → 8,2** | Cảnh Cao trở lại và neo tĩnh đạt; còn một P1 ở màn ghé đảo. |

## Hai P1 của lần 1

**U1i-01 — Đóng lỗi neo cũ.** Tờ 11, 412 px: lúc vừa mở (10:38), biển trứng «4 · đầy» chỉ sang phải, không còn chúc xuống tán cây; kéo phải (10:49), biển cá «3 →» nói rõ bến ở ngoài khung. Kéo trái/lên (11:00), củi và trứng cùng chỉ ra mép, còn cá có nét nối tới đầu đinh. Lăn gần (11:10) và lăn xa (11:21) đều giữ đủ chữ. Ở 768 và 1600 khi có chỗ, biển vẫn đứng cạnh vật, không bị dồn ra mép như trên điện thoại.

- Đúng năm tư thế từng có 5 biển lệch 62,7–80 px: **22 đầu mũi đo được** (12 của chỗ làm) lệch tối đa **0,4 px**; **8 huy hiệu ngoài khung** lệch dọc biên tối đa 9,9 px, sai hướng tối đa 0,4°. Lề nhỏ nhất 12 px, không có hai thân biển đè nhau. Đo đầu mũi so với **điểm neo thiết kế phía trên vật**, không phải so với bề mặt vật.
- Trên 291 góc nhìn ở bốn cỡ, **2.212 đầu mũi** (979 của chỗ làm) lệch tối đa 0,7 px, không đầu nào vượt 2 px. Con số này **không đo** khoảng cách từ huy hiệu ngoài biên tới vị trí lý tưởng, mức che của nút HUD hay độ nhảy của thân biển; không dùng nó để miễn ba phép kiểm đó.

**U1i-02 — Đóng lỗi khung đen Cao 1600.** Hàng cuối tờ 05, lúc 08:13: khung nguồn trước sửa còn giấy và biển nhưng mất nhà, cối, bờ ao trong mảng đen. Khung nguồn sau sửa, cùng lúc Tomori chạy về nhà dựng khiên, thấy lại cả mái, bánh xe nước, vườn, biển và nút «Thu cả 3 chỗ». Tờ 10 và **hai chuỗi nguồn ba ảnh** (mưa bắt đầu / không mưa) xác nhận cả trước khi mở phiếu, khi mời thu và sau bấm; ở khung sau bấm, biển thuốc, trứng, cá mất đi nhưng đảo còn nguyên, biển củi «8 · kho đầy» vẫn ở chỗ cũ. Chuỗi không mưa có HUD «sương mù» ở hai khung cuối; bằng chứng quyết định là chuỗi **đúng lúc mưa bắt đầu**, không phải đổi thời tiết cho dễ chụp.

Số đo tái hiện Cao 1600 × 900: trước sửa có 184, 187 và 194 khung đen trong ba lượt, mỗi lượt 360 khung; sau sửa cả ba lượt đều **0 khung đen, 0 khung có NaN**. Điều này sửa lại kết luận còn dè dặt ở lần 1: **lỗi dựng hình có thật, không chỉ là ảnh chụp hỏng**. Theo ghi chú kỹ thuật, giá trị không hợp lệ ở vòm khiên mưa bị bước phát sáng làm loang; không có căn cứ quy cho lớp phiếu Nao. Đóng trong điều kiện đã tái hiện, không suy rộng ra mọi GPU.

## Việc còn phải sửa

**P1 mới · U1i-03 — Phiếu Nao mở ở 412 px: biển của vật khuất vẫn chiếm chỗ như vật nhìn thấy.** Tờ 10, «412 · Thu cả 3 chỗ», 08:00; tờ 11, hàng dưới: trên giấy đã có bốn dòng chỗ làm, ngay dưới giấy lại có bốn biển thuốc, trứng, củi, cá, phần lớn chỉ lên hoặc chéo lên. Nhìn thấy «8 · kho đầy» trên tán cây nhưng không thấy đống củi để nối hai thứ. Ở ảnh góc 0° lúc 08:01, biển củi xuống cùng hàng với «Sổ của Nao / Thêm»; nút «Thêm» che một phần icon củi, giữa hai nút còn hở một mẩu mũi tên của biển khác. **Đây là mất chỉ dẫn ngay trong màn quay lại đảo**, không phải chỉ là giấy to. Không có bằng chứng bấm nhầm hoặc mất hàng.

- Với phiếu mở ở 412, 21 góc đo: **34/35** lượt huy hiệu của vật **ngoài khung** lệch hơn 44 px khỏi vị trí kẹp biên lý tưởng; lớn nhất **250,1 px** (thuốc, góc gần 90°). Với vật **bị UI che**, củi cách vật **288,7 px** khi nằm dưới phiếu; cực đại **378,1 px** là thuốc với neo dưới **nút Sổ**, không phải sai số đầu mũi. Mũi tên vẫn sai hướng không quá 0,6°. Ở 768 có thêm 2 lượt ngoài khung vượt 44 px, tới 90,3 px. Không có hai *thân biển* đè nhau không có nghĩa là không biển nào bị *nút* che. Nét nối cũng cắt thân biển khác 4 lần trong 79 góc có phiếu, so với 1 lần trong 212 góc không phiếu.
- **Sửa và điều kiện đóng:** khi phiếu mở, dùng chính dòng trên giấy cho vật bị che; ẩn **cả hình lẫn vùng bấm** của biển trùng dòng ấy. Chỉ giữ biển của vật nhìn được và huy hiệu ngoài khung còn đặt được đúng biên; loại trừ cả hình chữ nhật của «Sổ / Thêm». Với tinh thể phải nhặt riêng, cho đóng phiếu để thấy và chạm đúng mảnh, không cộng chúng vào nút thu chung. Nộp cặp mở/đóng cùng góc ở 412, gồm vừa mở, trái/lên, 0° và gần 90°, thêm cặp 768. Khi mở: không có biển lấp ló sau nút, không nét nối cắt nhãn, huy hiệu còn hiện lệch dọc biên ≤44 px. Khi đóng: biển trở lại đúng vật, đầu mũi ≤2 px, lề 12 px và vùng chạm 44 px ở 412. Giữ nguyên lời mời và biên nhận.

**P2 mới · Thân biển đổi bên quá nhiều khi xoay.** Tờ 11 cho thấy vị trí ở các tư thế dừng; số đo xoay mới cho thấy đường đi giữa chúng. Trên cả nhóm biển 412, hai vòng xoay theo bước 1° ghi **81/92 lần đổi bên hoặc kiểu đặt**, **32/47 lần nhảy quá 60 px khi neo đi dưới 15 px**, bước lớn nhất tương ứng **147/208 px**. Ở 768 là 53 lần đổi, 10 bước nhảy; ở 1600 là 32 và 6. Không phải mỗi biển nhảy 92 lần, cũng không phải đã quay được video rung khi đứng yên. Xếp **P2**, vì mất dấu bằng mắt lúc kéo nhưng biển ở tư thế dừng vẫn đúng; chưa chứng minh nhảy dưới ngón tay khi bấm. Giữ bên hiện tại khi còn chỗ; chỉ đổi nếu bị va chạm hoặc phương án mới tốt hơn liên tục qua vài bước. Khi buộc đổi, giữ đầu đinh cố định, dịch **thân và vùng chạm cùng nhau**. Duyệt lại hai vòng 1° có/không có tin nổi; tách bước bắt buộc khi vật qua biên khỏi bước đổi tự do, nhắm 0 bước đổi tự do >60 px với neo đi <15 px.

**P2 mới ghi nhận · HUD 768 × 1024 che số kho.** Tờ 11 cỡ 768, «vừa mở» lúc 10:40: còn thấy cá 4 và hình trứng, nhưng nhóm nút góc máy nằm ngay lên phần số trứng và thuốc. Chừa một hàng riêng cho điều khiển hoặc gộp chúng vào «Thêm» trước khi hai cụm chạm nhau; kiểm đủ năm số kho hoặc chủ động rút gọn như ở 412, cách cụm nút ít nhất 8 px. **P3 · «Cấp 10» gãy đôi** ở ảnh phiếu 412 vừa mở 08:00, nhưng cùng nhãn trong ảnh thu nhiều chỗ 412 lại nằm một dòng. Giữ chữ và số liền nhau, không giảm cỡ chữ; kiểm lại sau khi font ổn định. Chưa quy được nguyên nhân cho font.

**Điểm cũ không tự đóng:** P2 tin ngoài giao dịch còn thấy rõ ở chuỗi mưa 08:13: tin koi nằm trên mái khi phiếu đang mời thu và cả sau bấm. Hoãn cả tin đã hiện tới khi đóng phiếu. P3 lý do «Kho củi đã đầy 24/24» vẫn lặp ở biên nhận, dòng củi và nút khóa: giữ một lý do cạnh nút, giữ số cất/còn ở biên nhận. P2 băng đêm chạm Sổ 1280 và P3 dự báo giỏ lặp khi thẻ khách khóa: không có cặp ảnh mới đúng tình huống để đóng.

**Art bible §8:** (a) PASS cho tiêu điểm nhà và hành động thu ở cảnh Cao đã sửa; (c) PASS cho giấy, kính, gỗ; (f) PASS trong tình huống vòm mưa đã tái hiện, không chấm toàn bộ hiệu ứng; (g) FAIL vì biển và điều khiển không tách được ở màn hẹp. (b), (d), (e) NOT JUDGED trong vòng UI này. QA đợt 2 ghi bố cục 63/63, tương phản 42/42 và giao dịch 22/22 ở mỗi cỡ 412, 1600; các phép đó không phủ hết góc xoay, và bộ kiểm bố cục không có cỡ 768. Chưa nghiệm thu chạm tay hay hiệu năng trên Iris Xe.

P1 còn mở: U1i-03 — biển của vật khuất bị dồn sai chỗ hoặc che sau nút điều khiển khi phiếu Nao mở ở 412 px.
VERDICT: FAIL
