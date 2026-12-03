# L4d B5 — tự chấm (thay Gemini)

Chấm theo art bible mục 8, nhìn ảnh `compare-*.jpg` trong thư mục này ở cỡ đầy đủ. Tôi là người dựng nên cố ý chấm chặt tay; người điều phối nên soát lại ảnh.

## Điểm

| Hạng mục | Cũ | Mới | Chênh |
|---|---:|---:|---:|
| Đáy đảo (nhìn từ mặc định, ngang, dưới lên) | 3.5 | 7.0 | +3.5 |
| Lòng đảo / zone Gầm đảo (bậc 0–3, ngày + đêm) | 4.0 | 6.5 | +2.5 |

## Vì sao

**Đáy đảo 7.0.** Khối đất nâu trơn đã thành vách đá có cấu trúc đọc được từ xa: dải đất sẫm có rễ và đá lẫn, rồi đá ấm nhô ra xen đá phiến lùi vào, chóp nhọn lệch tâm có móng vuốt (`compare-side-high.jpg`, `compare-below-far-high.jpg`). Ống xanh lơ sci-fi không còn; ánh sáng phép giờ đến từ mạch tinh thể tím nhạt trong 6 khe nứt, đúng bảng màu. Rễ bám vách rồi thõng, có nhánh; dây leo có lá. Từ góc mặc định (`compare-default-max-high.jpg`) đảo đọc là "tảng đá trôi" thay vì "bát đất". Mức Thấp (L1) giữ được hình (`compare-side-low.jpg`, `compare-below-far-low.jpg`). Không lên 8 vì các lỗi P2 bên dưới: ở cự ly gần mặt đá còn phẳng và các vòng lớp quá đều.

**Gầm đảo 6.5.** Tim đá giờ nằm trong móng vuốt đá thay vì lơ lửng giữa các ống (`compare-heart-high.jpg`, `compare-heart-22h.jpg`); ban đêm khe nứt sáng tím và tim đá có quầng (`compare-below-far-22h.jpg`, `compare-zone-t3-22h.jpg`). Bậc 0 → 3 có khác (tinh thể lớn dần, lục lam từ bậc 2, hoa dây leo ở bậc 3, khe sáng hơn) nhưng bước 1 → 2 khó nhận ra ban ngày. Tim đá nhỏ hơn và kém "rực" hơn bản cũ; đó là chủ ý (bỏ vẻ sci-fi) nhưng mất một phần điểm nhấn.

## P0

Không có.

## P1

Không có trong ảnh đã chụp. Hai điểm tôi cân nhắc là P1 rồi hạ xuống P2 sau khi xem lại ảnh:
- Tuyết mùa đông: bản đầu có đốm trắng trên dải đất; đã sửa (chỉ mặt hướng lên gần mép), `compare-rim-winter.jpg` và `compare-side-winter.jpg` sạch.
- Biên dạng đầu quá thon làm đảo trông như cái đĩa mỏng từ góc mặc định; đã làm vách đứng lâu hơn ở 5 đơn vị trên rồi mới thon.

## P2 (chưa sửa)

1. Mặt khối đá ấm phẳng như tấm lát khi nhìn gần (`after-heart-high.jpg`, `after-rim-high.jpg`); vân nứt là nét vẽ trong atlas, không có khối.
2. Các lớp vẫn là vòng gần đều quanh đảo ("bánh tầng") dù đã nghiêng, lượn và đứt gãy ở khe nứt; nhìn từ dưới lên thấy rõ nhất (`after-below-far-high.jpg`).
3. Mảnh đá treo dưới gờ cùng cỡ, cùng màu nhạt, rải đều.
4. Ban ngày tia nắng có sẵn (god rays) phủ bạc đáy đảo ở góc dưới lên, làm mất tương phản lớp đá; ban đêm đá gần như đen, chỉ còn tinh thể.
5. Bước bậc 1 → 2 của Gầm đảo khó thấy ban ngày; tim đá nhỏ hơn bản cũ.
6. Lá dây leo là hình thoi phẳng; ở `after-rim-high.jpg` thấy rõ là thẻ.
7. Từ góc mặc định chỉ thấy đất + khoảng 3 lớp đá trên; phần chóp, móng vuốt, tim đá chỉ thấy khi hạ máy quay.
8. Quầng tim đá ban đêm là đĩa tròn phẳng (vật cũ, chỉ đổi màu).
9. `dao-under.js` nặng 1,15 MB (hình học Int16 đã gzip 602 KB); chưa đo thời gian nạp.
10. Cầu bậc 3 thành 2 lượt vẽ; dither mái ở khoảng cách 4–6,5 chưa xem khi máy quay chuyển động.
11. Ba trụ rune giống hệt nhau (P2 của B4, ngoài phạm vi B5).

## 3 P2 của B4

- Mái cầu che tiền cảnh khi cận trại: hết (`compare-p2-camp-close-high.jpg`); cầu nhìn bình thường vẫn nguyên mái (`compare-p2-bridge-high.jpg`).
- Mặt nạ cỏ sân gà: bậc 1 và 2 cỏ mọc lại ở chỗ sân chưa dựng, bậc 3 sân trống như cũ (`compare-p2-coop-t1-high.jpg`, `compare-p2-coop-t2-high.jpg`, `compare-p2-coop-t3-high.jpg`).
- Túm cỏ dẹt sẫm quanh trại: hết (`compare-p2-camp-close-high.jpg`, `compare-p2-camp-seat-high.jpg`).

## Giữ nguyên

Thác chính, hai thác mảnh, đá trôi (chỉ đổi màu sang xám ấm), bóng đất, đảo xa, `underCull/underCollect`, vị trí vật treo, chuỗi `rng()` của trang, cối xay 4 cánh và giá cần của B4.

## Art bible mục 8

- Bóng hình đọc được từ xa: đạt (chóp lệch, gờ nhô, rễ thõng phá viền tròn).
- Bảng màu: đạt (đất `#4d3221`, đá phiến `#3d4250/#454a59`, đá ấm `#8f8880`, tinh thể tím nhạt); không còn xanh lơ bão hòa trừ cụm lục lam nhỏ từ bậc 2.
- Vật liệu vẽ tay, không nhựa: đạt ở cự ly xa và vừa; cận cảnh còn phẳng (P2 1).
- Không lặp máy móc: đạt một phần (P2 2, 3).
- Bốn mùa/giờ: chỉ kiểm thu, đông, 12h, 18h30, 22h.

## Kết luận

Không còn P0/P1; cả hai hạng mục vượt ngưỡng cũ + 1,5 (cần ≥ 5.0 và ≥ 5.5). Tôi coi B5 đạt, chờ người điều phối soát ảnh.
