# PT-GD1-R2: chơi thử 3 ngày đầu trên đảo trống (sau GD1-R2…R6)

Bạn là tester. Đọc `tools/orchestra/TESTER.md` trước và làm đúng theo nó. Không mở hay đọc
`production/qa/playtests/PT-GD1-R1.md`: lượt chơi này phải là cảm nhận mới.

## Kịch bản
- Chạy `node tools/orchestra/playtest.mjs start PT-GD1-R2 --fresh`. Bạn có một đảo mới tinh, ngày 1, 08:00.
- Chơi như một người mới tới hết **ngày 3, 20:00** trên đảo.
- Mục tiêu tự đặt cho bạn:
  - dựng công trình đầu tiên;
  - dựng nhà cho Linh;
  - nếu còn thời gian, dựng thêm một công trình nữa.
- Ở tốc độ 1×, một ngày đảo dài 16 phút thật.
  - Dùng `skip` để qua những đoạn giữa các khoảnh khắc.
  - Mỗi khi vừa ra một quyết định quan trọng (xây, gửi đơn, nhờ việc), xem ở 1× bằng `wait 5` rồi `look`.
- **Sau mỗi lần bấm "Dựng"**, không chạm vào màn hình 3D. Gọi `wait 5`, `look`, rồi `wait 5`, `look` thêm lần nữa. Bạn cần
  biết camera có tự lùi về toàn đảo không.
- Ít nhất một lần, xoay hoặc phóng camera (`drag`, `wheel`) để tìm Linh. Sau đó thử nút "Về toàn đảo".
- Ít nhất hai lần, nhờ Linh một việc lúc cô đang bận hoặc lúc chiều muộn. Ghi lại thẻ việc hiện chữ gì.

## Câu hỏi cần trả lời trong báo cáo
1. Lúc bấm "Dựng":
   - Bạn có thấy trọn công trình hiện lên không?
   - Sau đó camera có tự về toàn đảo không? Nếu có thì sau bao lâu.
   - Có lần nào camera chui vào cây, vào nhà hay xuống đất không?
2. Lúc gửi đơn:
   - Bạn có thấy con hạc giấy bay đi không?
   - Thông báo xu và cấp có rõ không, hay chồng lên nhau?
3. Khi một việc phải "để mai":
   - Thẻ việc có nói **vì sao** không? Chép nguyên văn ít nhất hai lý do bạn gặp.
   - Lý do đó có khớp với điều bạn thấy (Linh đang làm gì, trời thế nào) không?
4. Khi sổ việc đầy hoặc không nhận thêm việc:
   - Bạn có vẫn nhìn thấy và bỏ được những việc đã ghi không?
5. Có lời nào trong nhật ký, thông báo hay thẻ việc nói tới thứ **chưa có** trên đảo không? Ví dụ: nhà, hiên, tháp, vườn,
   cối xay trước khi dựng chúng. Chép nguyên văn và ghi giờ đảo.
6. Sau khi một công trình xong, Linh có đi tới xem và nói gì về nó không? Kể một chi tiết.
7. Nhịp lên cấp (đây là câu quan trọng nhất của lượt này):
   - Mỗi lần lên cấp xảy ra lúc mấy giờ, ngày nào?
   - Mỗi lần lên cấp mở ra điều gì?
   - Có đoạn nào bạn chờ quá lâu, không có gì để quyết định không? Đoạn đó kéo dài bao nhiêu giờ đảo?
   - Có đoạn nào quá nhiều thứ dồn cùng lúc không?
8. Sau 3 ngày, bạn có muốn chơi ngày thứ 4 không? Vì sao?

## Xong khi
- Đã có file `production/qa/playtests/PT-GD1-R2.md`, đủ các mục trong `TESTER.md`. Phần "Nhật ký chơi" ghi giờ đảo của
  từng lần lên cấp.
- Đã chạy `node tools/orchestra/playtest.mjs stop`.
- Đã in khối STATUS.
