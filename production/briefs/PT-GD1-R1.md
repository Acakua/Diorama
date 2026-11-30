# PT-GD1-R1: chơi thử 2 ngày đầu trên đảo trống (sau GD1-R1)

Bạn là tester. Đọc `tools/orchestra/TESTER.md` trước và làm đúng theo nó.

## Kịch bản
- `node tools/orchestra/playtest.mjs start PT-GD1-R1 --fresh`: một đảo mới tinh, ngày 1, 08:00.
- Chơi như người mới tới hết **ngày 2, 20:00** trên đảo.
- Mục tiêu tự đặt của bạn: dựng được công trình đầu tiên, và nếu được thì tiến tới dựng nhà cho Linh.
- Ở 1×, một ngày đảo dài 16 phút thật. Hãy dùng `skip` giữa các khoảnh khắc. Mỗi khi vừa ra một quyết định quan trọng,
  xem ở 1× bằng `wait 5`, rồi `look`.
- Ít nhất một lần, xoay hoặc phóng camera (`drag`, `wheel`) để nhìn đảo và tìm Linh.

## Câu hỏi cần trả lời trong báo cáo
1. Trong 2 phút đầu, bạn có hiểu mình là ai và nên làm gì không? Điều gì giúp, điều gì cản?
2. Khi chọn công trình đầu tiên, bạn có biết mỗi công trình **mở ra** điều gì không? Bạn chọn cái nào, vì sao?
3. Lúc bấm "Dựng", bạn có **thấy** công trình hiện lên không, hay có gì che mất?
4. Gửi đơn hạc giấy có cảm giác gì? Bạn có thấy con hạc nào bay đi không?
5. Linh có vẻ để ý đến việc bạn làm không (lúc nhờ việc, lúc xây)? Kể một chi tiết bạn nhớ về cô.
6. Lên cấp đảo có ý nghĩa gì với bạn? Danh sách việc xây sau khi lên cấp có dễ đọc không?
7. Có lúc nào bạn chỉ ngồi chờ mà không có gì để quyết định không? Kéo dài bao lâu (giờ đảo)?
8. Có lời nào trong nhật ký hay thông báo nói tới thứ chưa có trên đảo (ví dụ "nhà", "cửa sổ" khi chưa có nhà) không?

## Xong khi
- Đã có file `production/qa/playtests/PT-GD1-R1.md` đủ các mục trong `TESTER.md`.
- Đã chạy `node tools/orchestra/playtest.mjs stop`.
- Đã in khối STATUS.
