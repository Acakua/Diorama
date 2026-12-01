# PT-GD3-R5b: chơi 30 phút thật, đảo mới, như người lần đầu (bản 038f6e1, sau GD2)

Bạn là tester. Đọc `tools/orchestra/TESTER.md` trước và làm đúng theo nó. Không mở các báo cáo cũ trong
`production/qa/playtests/` và không đọc code hay tài liệu thiết kế: lượt này phải là cảm nhận mới của một người chơi.

**Cổng trình duyệt riêng của bạn là 9342.** Mọi lệnh `playtest.mjs` phải có `PT_PORT=9342` ở đầu, ví dụ
`PT_PORT=9342 node tools/orchestra/playtest.mjs look dau-tien`. Hai tester khác đang chơi song song ở cổng khác;
không đụng tới cổng của họ. Máy chủ web ở cổng 8765 do người điều phối mở sẵn.

## Kịch bản: một buổi chơi 30 phút
- Ghi giờ thật lúc bắt đầu (`date +%H:%M`). Chạy `PT_PORT=9342 node tools/orchestra/playtest.mjs start PT-GD3-R5b --fresh`.
- **30 giây đầu:** `look` ngay, chưa bấm gì; ghi mắt bạn nhìn vào đâu, muốn bấm gì đầu tiên và vì sao.
- Sau đó **chơi như một người thật có 30 phút rảnh**: tự đặt mục tiêu, tự chọn tốc độ trong game, nhờ Linh việc, gửi
  đơn, xây, xem Linh sống. Dùng `wait` (xem ở tốc độ đang chọn) nhiều hơn `skip`: người chơi thật không tua được
  bằng lệnh, họ chỉ đổi tốc độ trong game. Chỉ dùng `skip` cho đêm hoặc khi bạn đã thật sự chán chờ, và ghi lại
  lúc đó bạn chán vì sao.
- Dừng khi đủ **30 phút giờ thật** (`date +%H:%M`), dù đang ở đâu trong game. Ghi giờ đảo lúc dừng.
- Cứ khoảng 5 phút giờ thật, ghi một dòng "đồng hồ cảm xúc": mình đang muốn chơi tiếp, đang chờ, hay đang chán.

## Câu hỏi cần trả lời trong báo cáo
1. Sau 30 phút bạn đi được tới đâu (ngày đảo, cấp đảo, đã xây gì, bao nhiêu đơn)? Bạn có thấy mình tiến bộ không?
2. Lúc nào trong 30 phút bạn thích nhất, lúc nào chán nhất? Mỗi lúc kéo dài bao nhiêu phút thật?
3. Tổng thời gian bạn chỉ ngồi chờ mà không có gì để làm hay để xem (ước lượng phút thật)?
4. Linh: cô có giống một người sống không? Một hành động của cô làm bạn để ý (ảnh)?
5. Nhìn hòn đảo: cây, cỏ, nước, nhà, Linh. Cái gì đẹp nhất, cái gì trông lạc hay xấu (ảnh + vị trí)? Khung hình có
   giật hay chậm lúc nào không?
6. Có quyết định nào khó chọn thật sự không (vì cả hai đều hay)? Hay lúc nào cũng có một lựa chọn hiển nhiên?
7. Coin (xu) và tài nguyên: bạn tiêu vào đâu, có lúc nào có nhiều mà không biết tiêu gì không?
8. Chấm 10 mục kiểm toán trực giác (`design/game-craft.md` §2) theo những gì bạn thấy, 0/1/2 kèm lý do.
9. Ngày mai bạn có mở lại đảo không? Vì sao?

## Xong khi
- Có `production/qa/playtests/PT-GD3-R5b.md` đủ các mục của `TESTER.md` cộng các câu trên, có giờ thật bắt đầu và kết thúc.
- Đã chạy `PT_PORT=9342 node tools/orchestra/playtest.mjs stop`.
- Đã in khối STATUS.
