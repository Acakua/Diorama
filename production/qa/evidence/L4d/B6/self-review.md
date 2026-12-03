# L4d / B6: tự chấm (khắt khe như Gemini)

Người chấm: worker (Gemini hết hạn mức). Chấm trên ảnh `compare-*.jpg` trong thư mục này, mức Cao và Thấp, thu 12h,
18h, đêm, đông. Thang 10; "cũ" là trang ở commit 491e065.

## Điểm

| loài | cũ | mới | vì sao |
|---|---|---|---|
| gà lửa (hen) | 5,0 | 7,5 | Cũ: 6 con dính thành một cục, không đọc ra từng con. Mới: thân có ngực/cánh/đuôi lửa, mào, yếm, mắt; không còn chồng nhau ngày/đêm/đông. Trừ: đuôi lửa hơi to so với thân. |
| koi | 4,5 | 7,5 | Cũ: thoi một màu. Mới: 8 kiểu áo đọc được từ góc mặc định, vây ngực, đuôi xòe, rõ cả ở Thấp. Trừ: hai con vẫn bơi xuyên nhau khi đường cắt nhau. |
| hạc giấy (crane) | 5,5 | 7,0 | Mới là hạc origami thật (cổ, mỏ, cánh gấp, đuôi nhọn), 24 tam giác. Từ góc mặc định khác biệt nhỏ. |
| sẻ (sparrow) | 5,5 | 7,0 | Có má, mỏ, bụng sáng, đuôi; nhẹ hơn 4 lần. |
| bướm / bướm đêm | 6,5 | 6,5 | Hình giữ nguyên, chỉ gộp 3 → 1 và 2 → 1 lượt vẽ. |
| mèo (cat) | 6,0 | 8,0 | Cũ: các khối trụ rời, chân que. Mới: thân liền, tai có lòng tai, mắt có con ngươi, vòng cổ tím + mặt trăng + charm, ria ở L0. |
| mossling | 6,0 | 7,0 | Có đệm rêu, má hồng, chân; đốm rêu theo pixel. Trừ: đệm rêu hơi khối khi cận. |
| mandrake | 5,5 | 7,0 | Có mặt, tay rễ, chồi lá; mặt cau có khác mặt chấm tròn cũ (cần chủ dự án duyệt hướng). |
| cừu mây (sheep) | 6,0 | 7,0 | Có mặt, tai, chân; khối bông tròn hơn. |
| cú (owl) | 6,0 | 7,5 | Đĩa mặt, mắt tròn sạch, lông ngực, tai lông. Trừ: đốm ngực hơi lục giác. |
| rồng (dragon) | 5,5 | 7,5 | Cũ: chuỗi cầu. Mới: thân liền, cánh, gai lưng, sừng, chân có móng. |
| salamander | 5,0 | 6,5 | Có chân, đốm, đuôi; vẫn cháy trắng khi lửa to (như cũ). |
| ảnh rộng mặc định (Thấp/Cao/18h/đông) | 8,0 | 8,0 | Không đổi nhận thấy được; sinh vật nhỏ ở cỡ này, gà tách nhau đọc tốt hơn một chút. |

Tổng sinh vật: cũ 5,6 → mới 7,2.

## Art bible mục 8

- Bóng hình đọc được ở cỡ nhỏ: đạt cho gà, koi, mèo, rồng, cú; hạc và sẻ ngang cũ ở góc mặc định.
- Bảng màu: so bằng mắt với ảnh cũ thì hợp tông (chưa đối chiếu từng mã màu với bảng mục 2); màu mới rõ nhất là 8 áo koi (đỏ, cam, trắng, đen, vàng).
- Không sắc kiểu low-poly rẻ tiền, không tròn kiểu đất nặn: đạt; riêng đệm rêu mossling còn khối.
- Hình không xấu đi ở Thấp: đạt (koi dùng lưới mịn ở mọi mức; mất bóng sinh vật ở Thấp là chủ ý của brief).

## P0

Không có.

## P1

Không có. Hai lỗi P1 lúc bắt đầu vòng đã sửa: gà chồng nhau (số đo trong `perf.md`), koi không đọc ra hoa văn ở Thấp.

## P2 đã biết (để vòng đánh bóng)

1. Koi bơi chồng/xuyên nhau khi hai đường bơi cắt nhau; có từ trước, nay cá rõ hơn nên dễ thấy hơn.
2. Đuôi koi một mặt tối khi nhìn từ dưới ánh sáng xiên.
3. Đệm rêu mossling hơi khối ở cận cảnh.
4. Salamander cháy sáng trắng khi lửa lò to (như cũ).
5. Mèo ở L1 không có ria.
6. Đốm ngực cú hơi lục giác.
7. Gà lúc cho ăn: 5 % thời điểm còn một cặp chạm nhẹ (gần nhất 0,324).
8. Mandrake mặt cau có khác mặt chấm tròn cũ: cần chủ dự án duyệt.
9. Hạc thư (sự kiện thư) vẫn là 3 mảnh rời khi có sự kiện; chưa gộp.
10. Còn 16–17 lượt vẽ khi đủ bạn đảo (đích ~12): 6 lượt là đạo cụ không gộp (ổ trứng, giỏ đồ, cọc cú, đèn trời).

## Giữ nguyên

Tomori; logic I1 của mọi sinh vật (vị trí, trạng thái, giờ xuất hiện); ổ trứng, giỏ đồ, cọc cú, đèn trời; chuỗi `rng()`;
bướm/bướm đêm về hình.

## Chưa xem

Xuân, hạ, mưa; mức Vừa/Tối đa; hoạt cảnh đang diễn ra (thư hạc, tiệc đèn trời, cú bay, sẻ về tổ); máy yếu thật.

## Kết luận

PASS theo tự chấm: không còn P0/P1, mọi loài bằng hoặc hơn cũ. Cần người điều phối soát ảnh, nhất là mandrake và koi.
