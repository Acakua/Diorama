# L4d P2b — tự chấm (Vector, phiên 4)

Chấm theo art bible mục 8 trên ảnh `compare-*.jpg` và `blender-*.jpg` trong thư mục này, xem ở cỡ đầy đủ. Tôi là người dựng nên chấm chặt tay; người điều phối nên soát lại ảnh.
Điểm "trước" là điểm tôi cho ảnh "trước" của chính vòng này (cùng thang), không phải điểm chép từ B4 / B6 / B7. Cách chụp và các đường tắt: xem cuối file và `perf.md`.

## Điểm từng mục

| # | Mục (P2 gốc) | Trước | Sau | Kết quả | Bằng chứng |
|---|---|---:|---:|---|---|
| B4-1 | Ba trụ rune giống hệt | 5.5 | 6.5 (7.5 nếu áp bản vá) | **Mới đạt một nửa.** Mỗi trụ giờ có ba mặt ba bộ rune, nhưng trang vẽ ba trụ bằng một `InstancedMesh` không xoay, nên nhìn cùng hướng ba trụ vẫn giống nhau. Cần một dòng code trang (`code-notes.md` mục 1) | `pillars-trio.jpg` |
| B4-2 | Rune ở Thấp thành tam giác | 5.0 | 7.5 | Hết: Thấp giữ 2 dấu nét thẳng cùng hình với Cao, xa nữa còn 1 dấu | `compare-pillar-low.jpg`, `compare-pillar-high-21h.jpg` |
| B4-3 | Chân cột nhà thuyền | 5.5 | 7.0 | Hai cột trước có trụ đá + đá chèn + rêu trong ao. Hai đá kê sau: có trong file, trong trang bị cỏ che | `compare-boathouse-feet-high.jpg`, `compare-boathouse-feet-low.jpg`, `blender-boathouse-feet.jpg` |
| B4-4 | Bao thóc như củ hành | 5.0 | 7.5 | Hết: đọc là bao vải (xệ đáy, cổ thắt, diềm miệng, dấu thoi), một đứng một nằm | `compare-sacks-high.jpg`, `compare-sacks-low.jpg`, `blender-sack.jpg` |
| B4-5 | Vải lều phẳng, lệch màu | 6.0 | 7.0 | Đúng tông (đo (201,183,136) so với đích (201,180,138)); nếp thấy rõ lúc 18h, lúc 12h chỉ còn mép võng và bóng nhẹ | `compare-tent-high.jpg`, `compare-tent-high-18h.jpg`, `compare-tent-low.jpg` |
| B4-6 | Mái cầu nóc thẳng | 6.5 | 7.5 | Nóc võng và đuôi mái hếch thấy được ở cả Cao và Thấp | `compare-bridge-roof-high.jpg`, `compare-bridge-roof-low.jpg` |
| B4-7 | Dây leo cột cầu cứng | 6.0 | 7.0 | Thân uốn, lá tim gập gân, có đoạn buông; bốn cột bốn dáng | `compare-bridge-vine-high.jpg`, `compare-bridge-vine-low.jpg` |
| B6-1 | Đệm rêu mossling khối | 6.0 | 7.0 (Thấp 6.5) | Ụ rêu tròn, chìm vào thân, không còn mảnh lục giác dán ngoài. Ở LOD1 ụ to và còn thấy mặt phẳng | `blender-mossling-L0-front.jpg`, `blender-mossling-L1-front.jpg`, `compare-mossling-high.jpg` |
| B6-2 | Đốm ngực cú lục giác | 6.5 | 7.5 | Đốm giọt nước, to nhỏ khác nhau, nằm theo mặt thân | `blender-owl-L0-front.jpg`, `compare-owl-high.jpg`, `compare-owl-low.jpg` |
| B6-3 | Ria mèo ở L1 | thiếu | có | Thấp có 2 sợi mỗi bên | `blender-cat-L1-front.jpg`, `compare-cat-low.jpg`, `after-cat-front-low.jpg` |
| B7-1 | Đá đổ là phiến dẹt | 5.0 | 7.5 | Khối đá có mặt đẽo, đầu vát như đá dựng, kê lệch, hai viên gãy đôi, rêu mặt trên | `compare-stones-t0-high.jpg`, `compare-stones-t0-low.jpg`, `compare-stones-t1-high.jpg`, `blender-stones-fallen.jpg` |
| B7-2 | Mái kho củi che đống củi động | lỗi | hết | Đống củi động nằm ngoài mái; đổi lại kho hẹp đi 0,35 và giá thứ hai còn 2 cột | `compare-wood-high.jpg`, `compare-wood-low.jpg`, `blender-wood-top.jpg` |
| B7-3 | Ván sàn đài sao lệch tông | 6.0 | 7.5 | Sàn nâu sẫm cùng họ với lan can, vẫn còn khác nhau từng tấm | `compare-deck-high.jpg`, `compare-deck-low.jpg` |
| B7-4 | `dao-props.js` 1,27 MB | — | −7,1 % | 1 268 372 → 1 178 481 byte; đỉnh −20 %. Ít hơn tôi mong (gzip vốn đã nén đỉnh lặp) | `perf.md` |

Không mục nào tới 8. Không thấy P0/P1 mới trong ảnh đã chụp; console trống ở mọi lần chụp.

## Vì sao chưa tới 8 (P2 còn lại)

1. **Ba trụ vẫn giống nhau khi chưa sửa trang.** Đây là mục duy nhất của vòng này không đóng được chỉ bằng asset. Hàng giữa của `pillars-trio.jpg` là thứ người chơi thấy hôm nay.
2. **Trụ:** dấu rune là nét thẳng đều tay, sạch như in chứ chưa như đục; dây thường xuân mới ở một mặt và mảnh.
3. **Nhà thuyền:** khối đá dưới mặt nước hiện thành khối nhạt màu ngọc có cạnh rõ (`after-boathouse-feet-high.jpg`), hơi "hộp". Hai đá kê sau tôi chưa thấy rõ trong trang.
4. **Bao thóc:** ở Thấp bao mất nếp và dấu thoi chỉ còn mảng màu; bao nằm sát máng nước, hơi chật.
5. **Lều:** giữa trưa mặt vải vẫn đọc là một tấm gần phẳng; nếp là hình học thấp (18×7) nên ở rất gần thấy gãy khúc. Miếng vá vẫn là hình chữ nhật.
   Ảnh Blender của lều có vệt chữ nhật tối do bóng Eevee trên mặt đôi; trong trang không có, nên tôi không đưa ảnh Blender của lều vào bằng chứng.
6. **Mái cầu:** võng đều như cung tròn, chưa có chỗ lún lệch; ngói không đổi.
7. **Dây leo:** lá nhỏ, ở góc mặc định gần như không đọc được; lá vẫn một mặt.
8. **Mossling:** LOD1 còn góc cạnh ở ụ lớn; màu ụ sáng hơn thân một bậc, vài ụ trông như dán thêm ở `after-mossling-low.jpg`.
9. **Cú:** đốm xếp hơi đều hàng; LOD1 còn khoảng một nửa số đốm.
10. **Mèo:** ria dày 0,0045 chưa kiểm khi máy quay chuyển động (có thể nhấp nháy ở xa).
11. **Vòng đá:** các khối đổ cùng một kiểu đẽo, cùng tông xám; mùa đông chỏm tuyết phủ phẳng mặt trên (`compare-stones-t0-high-winter.jpg`).
12. **Kho củi:** mặt nạ cỏ dưới kho vẫn theo bề rộng cũ (vô hại, xem `code-notes.md`); bố cục kho hẹp hơn là thay đổi nhìn thấy được, cần người điều phối duyệt.
13. **Đài sao:** ghế sẫm theo sàn, hơi chìm vào nền.

## Thay đổi ngoài danh sách (cần biết khi duyệt)

- `sack()` và `vine()` là hàm dùng chung: bao ở cối xay, trại, vườn và dây ở cổng hoa vườn cũng đổi (`compare-mill-sacks-high.jpg`, `compare-garden-high.jpg`). Tôi thấy hợp, nhưng đó là thay đổi không ai yêu cầu.
- Chuỗi số ngẫu nhiên sau các hàm đã đổi lệch đi, nên màu ngẫu nhiên của vài chi tiết lân cận khác bản cũ một chút (không đổi hình).
- `dao-critters.js` nặng thêm 13 920 byte (+5,4 %) vì ụ rêu mossling.

## Giữ nguyên

Tên mesh, băng bậc (`bands`, `ranges`, `pieces`), điểm neo, đèn, pha lê, mũ trụ, cánh quạt cối xay, mọi loài khác ngoài mossling / cú / mèo, 20 mesh đồ vật còn lại, số lượt vẽ.

## Cách chụp và đường tắt

- Đảo dựng hết bằng `GrowArt` (bậc cao nhất), `W.grow.pal = 10`, ba trụ cấp 10, 30 khúc củi động; lều chụp ở bậc nhà 0, vòng đá ở bậc 0 và 1, kho củi ở bậc 3.
- Cỏ ẩn khi chụp mossling và mèo. Mèo được ghim tại chỗ trống cạnh mossling để chụp; dáng đầu và đuôi vẫn do trang điều khiển, nên hai ảnh trước/sau không cùng tư thế.
- Sinh vật tự đi lại giữa hai lần chụp: ảnh trang của mossling không cùng con, cùng góc. So cùng góc thì xem `blender-*.jpg`.
- Mùa đông chụp sau 7 giây chuyển mùa (tuyết phủ khoảng 70 %).

## Chưa kiểm

Iris Xe; mức Vừa và Tối đa bằng ảnh; xuân, hạ, mưa, bão; chuyển LOD khi máy quay chạy; ria mèo khi chuyển động; hai đá kê sau nhà thuyền trong trang; bậc 1–2 của kho củi trong trang (bậc 2 chỉ xem trong Blender).
