# PT-GD3-R8: chơi 30 phút thật, chia 3 chặng 10 phút, đảo mới (bản 302a808)

Bạn là tester. Đọc `tools/orchestra/TESTER.md` trước và làm theo nó, **trừ** những điểm brief này nói khác. Không mở
các báo cáo cũ khác trong `production/qa/playtests/`, không đọc code hay tài liệu thiết kế (trừ
`design/game-craft.md` §2 cho câu 8).

## Cách chia chặng (khác TESTER.md)
- Buổi chơi 30 phút được chia thành **3 chặng, mỗi chặng 10 phút giờ thật**. Mỗi chặng là một phiên làm việc mới
  của bạn. Lời nhắn mở đầu phiên cho biết bạn đang ở chặng mấy.
- **Người điều phối đã mở sẵn đảo mới ở cổng 9342.** **Không chạy `start`, không chạy `stop`.** Mọi lệnh
  `playtest.mjs` phải có `PT_PORT=9342` ở đầu.
- **Mỗi lệnh shell phải xong trong 90 giây**, nếu không công cụ sẽ cắt ngang:
  - `wait` tối đa 60 giây;
  - không nối `wait` dài với lệnh khác bằng `&&`;
  - mỗi lần gọi chỉ một lệnh `playtest.mjs`, hoặc `click` rồi `look`.
- **Sổ ghi chép chung:** `production/qa/playtests/PT-GD3-R8-notes.md`.
  - Chặng 1 tạo file này; chặng 2 và 3 đọc nó trước tiên, rồi ghi tiếp vào cuối.
  - Ghi ngay trong lúc chơi, cứ vài hành động một lần, không đợi cuối chặng: phiên có thể bị cắt bất ngờ.
  - Mỗi dòng theo mẫu bảng "Nhật ký chơi" của TESTER.md, có giờ thật và giờ đảo.
  - Thêm "đồng hồ cảm xúc" mỗi 5 phút.
- **Bắt đầu chặng:** chạy `date +%H:%M:%S`, ghi giờ bắt đầu vào sổ, rồi `look`. Chơi tiếp từ màn hình đang có.
- **Kết thúc chặng:** sau đúng 10 phút thật, ghi 2–3 câu tóm tắt chặng vào sổ (đang muốn chơi tiếp, đang chờ hay đang
  chán, vì sao), in khối STATUS rồi dừng.
- **Chặng 3** viết thêm báo cáo cuối `production/qa/playtests/PT-GD3-R8.md`.
  - Báo cáo theo đủ mẫu của TESTER.md, dựa trên sổ và những gì bạn thấy trong chặng 3.
  - Kèm câu trả lời các câu hỏi bên dưới.
  - Ghi rõ những gì chặng 1–2 kể lại trong sổ, phân biệt với những gì chính bạn thấy.

## Cách chơi
- Chơi như một người thật có 30 phút rảnh:
  - tự đặt mục tiêu;
  - tự chọn tốc độ trong game;
  - nhờ Tomori làm việc, gửi đơn, xây, và xem Tomori sống.
- Dùng `wait` nhiều hơn `skip`. Chỉ dùng `skip` cho đêm, hoặc khi đã thật sự chán chờ; khi đó ghi lại vì sao chán.
- Chặng 1, 30 giây đầu: `look` ngay, chưa bấm gì. Ghi lại mắt bạn nhìn vào đâu trước, và muốn bấm gì đầu tiên.
- Trước khi bấm một nút có thể mất đồ (dấu ×, Bỏ, Bán), đọc kỹ nhãn của nó. Ghi lại nếu nhãn không nói rõ.

## Câu hỏi cho báo cáo cuối
1. Sau 30 phút bạn đi tới đâu: ngày đảo, cấp đảo, đã xây gì, bao nhiêu đơn? Có thấy mình tiến bộ không?
2. Lúc nào thích nhất, lúc nào chán nhất? Mỗi lúc kéo dài bao nhiêu phút thật?
3. Tổng thời gian chỉ ngồi chờ, không có gì để làm hay để xem (ước lượng phút thật)?
4. Tomori có giống một người sống không? Nêu một hành động của cô làm bạn để ý, kèm ảnh.
5. Nhìn hòn đảo (cây, cỏ, nước, nhà, Tomori): cái gì đẹp nhất, cái gì trông lạc hoặc xấu? Kèm ảnh.
6. Có quyết định nào khó chọn thật sự không, hay lúc nào cũng có một lựa chọn hiển nhiên?
7. Xu, tinh thể và tài nguyên: bạn tiêu vào đâu? Có lúc nào có nhiều mà không biết tiêu gì không?
8. Chấm 10 mục kiểm toán trực giác (`design/game-craft.md` §2): mỗi mục 0/1/2, kèm lý do.
9. Ngày mai bạn có mở lại đảo không? Vì sao?
10. Mỗi lần bạn quay lại màn hình sau một lúc chờ (hoặc giữa ngày đảo), có việc gì đáng để quyết định ngay không?
    Kể từng lần: giờ đảo, bạn thấy gì, bạn quyết định gì (hoặc không có gì để quyết định).
11. Buổi chiều, thuyền chợ có lúc mong một món hàng giá cao. Nếu bạn gặp: bạn thấy nó lúc nào, bạn đã chọn gì (bán,
    giữ cho đơn hạc giấy, nhờ Tomori làm thêm, hay bỏ qua) và vì sao? Nó có làm buổi chiều thú vị hơn không, hay
    chỉ là thêm một dòng chữ?
