# PT-GD2-R3: chơi thử lần 3, đảo mới, như người lần đầu (sau R7, R8, P1, UI1, N1, U1)

Bạn là tester. Đọc `tools/orchestra/TESTER.md` trước và làm đúng theo nó. Không mở hay đọc các báo cáo cũ trong
`production/qa/playtests/`: lượt chơi này phải là cảm nhận mới. Lượt này đo **sự dễ hiểu** (`design/game-craft.md`
§2, §10): khi bí, không đọc code hay brief để tìm đáp án; ghi lại chỗ bí, bao lâu, bạn đã thử gì.

## Kịch bản
- Chạy `node tools/orchestra/playtest.mjs start PT-GD2-R3 --fresh`. Đảo mới, ngày 1, 08:00. Để mức đồ họa mặc định.
- **30 giây đầu**: chưa bấm gì trong 10 giây đầu; `look` ngay khi vào, rồi ghi mắt bạn nhìn vào đâu, bạn muốn bấm gì
  đầu tiên và vì sao. Sau đó bấm thứ bạn muốn bấm.
- Chơi tới hết **ngày 3, 20:00**. Mục tiêu tự đặt: gửi đơn đầu tiên; dựng công trình đầu tiên; dựng nhà cho Linh.
  - Dùng `skip` cho đoạn chờ; sau mỗi quyết định quan trọng (gửi đơn, xây, nhờ việc) xem ở 1×: `wait 3`, `look`,
    `wait 3`, `look`.
- **Mỗi đêm**: nếu thấy nút "Ngủ tới sáng" thì thử nó ít nhất một đêm; một đêm khác để tự chạy. So sánh.
- Ít nhất hai lần nhờ Linh việc lúc cô bận hoặc chiều muộn; chép nguyên văn thẻ việc nói gì.
- Sau mỗi lần lên cấp, mở tab "Xây đảo" và đếm số dòng bạn thấy.

## Câu hỏi cần trả lời trong báo cáo
1. 30 giây đầu: điều gì cho bạn biết mình là ai và việc đầu tiên nên làm? Có gì trông như bấm được mà không bấm được?
2. Gửi đơn: bạn có thấy con hạc giấy bay đi không, bay về phía nào, ở 1× có rõ không (cả ngày và đêm nếu có)?
3. Mỗi lần lên cấp: lúc mấy giờ, ngày nào; thông báo hiện lúc nào (ngay hay đợi sáng); tab "Xây đảo" có bao nhiêu
   dòng, có dòng "Còn N công trình khác" không, dấu "mới" có giúp bạn chọn không?
4. Đêm: "Ngủ tới sáng" có làm đêm bớt chán không? Sáng ra tốc độ có trở lại như cũ không?
5. Chữ trên sổ và HUD có dễ đọc ở 1600×900 không? Chỗ nào còn khó đọc (ảnh + chữ nguyên văn)?
6. Có lời nào nói tới thứ **chưa có** trên đảo không (chép nguyên văn + giờ đảo)?
7. Có lúc nào bạn không biết nên làm gì tiếp không? Bao lâu? Điều gì cuối cùng chỉ cho bạn?
8. Chấm 10 mục kiểm toán trực giác (`design/game-craft.md` §2) theo những gì bạn **thấy trong lượt này**, 0/1/2 kèm một
   câu lý do mỗi mục; mục không quan sát được thì ghi "không thấy".
9. Sau 3 ngày, bạn có muốn chơi ngày thứ 4 không? Vì sao?

## Xong khi
- Có file `production/qa/playtests/PT-GD2-R3.md`, đủ các mục trong `TESTER.md`, có mục "30 giây đầu" và "Điều đang
  chạy tốt, đừng sửa".
- Đã chạy `node tools/orchestra/playtest.mjs stop`.
- Đã in khối STATUS.
