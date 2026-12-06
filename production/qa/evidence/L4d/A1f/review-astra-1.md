# Đảo Cối Nước · A1f — Rèm trái và dây hạc ngoài hiên

**Điểm mỹ thuật: 8/10.** P2 của A1e đã hết trên bản hiện tại. Cả ban ngày lẫn ban đêm, đường viền rèm trái không còn bị một mũi kem cắt ngang. Nhìn ngược từ dưới hiên vẫn thấy ba con hạc: bản sửa đặt chúng về đúng chỗ, không giấu chúng khỏi cảnh.

**Căn cứ chấm.** Đã đối chiếu ảnh so sánh, năm cặp khung trước/sau và số đo bàn giao. Điểm dựa trên **năm ảnh chụp mới** từ trang sản xuất trên nền C1i (`38472d4`, có thay đổi điểm treo), không dùng ảnh SAU trước C1i thay thế. Chrome headless, cổng 9386, khung 1264 × 705, mùa thu trời quang, gầm bậc 3. Bốn ảnh phòng: mái nhấc, mặt phẳng cắt gần 0,18; Tomori thức lúc 12h, ngủ lúc 22h. Ảnh hiên: mái hạ, mặt phẳng cắt gần 0,05. Nhóm hạc bật, có ba con ở cả năm khung. Tọa độ pixel dưới đây tính từ góc trên trái.

| Ảnh chụp mới | Quan sát tại vị trí lỗi cũ và dưới hiên |
|---|---|
| `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/curtains-low-12h-near-t3.jpg` | Mép trong của vạt trái liền trên nền xà tối. Ngay phía trên cờ đỏ không còn cánh kem hay nét dây sáng. |
| `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/curtains-low-22h-near-t3.jpg` | Ánh đèn làm rèm ngả cam. Tam giác đỏ vẫn ở phía sau; không có tam giác kem chĩa sang phải như A1e. |
| `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/curtains-high-12h-near-t3.jpg` | Tại điểm đối chứng (466, 260), nền tối thay cho mũi cánh. Bóng nếp vải nằm trên rèm, không nối qua khoảng trống. |
| `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/curtains-high-22h-near-t3.jpg` | Ở cùng mép, phần gỗ tối tách vải sáng khỏi cờ đỏ. Không thấy vạch ngang phía trên cờ như ảnh trước. |
| `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/porch-high-12h-control-t3.jpg` | Dây mảnh đi dọc mép dưới nẹp gỗ. Ba cặp cánh nằm phía dưới, trên nền trời; không cặp nào bị cột bên phải cắt đôi. Ba cờ xanh–vàng–đỏ phía trên là một dải trang trí khác. |

**P1 — Không phát hiện.** Trong năm góc đã chụp, không thấy hạc hay dây xuyên mái, cột hoặc rèm. Đây là kết luận thị giác, không phải kiểm va chạm từ mọi góc tự do.

**P2 — Không còn.** Ở bốn ảnh rèm nêu trên, vùng cánh cũ (x: 453–486, y: 250–277) và vùng dây cũ (x: 458–478, y: 240–241) đều sạch. Cờ đỏ vẫn hiện đúng chỗ là mốc đối chiếu: không phải do đổi hướng nhìn hay che cả cửa sổ. Số đo 0 pixel hạc / 0 pixel dây là của lượt QA bàn giao; lượt này xác nhận bằng mắt trên ảnh mới.

**P3 — Hình gấp chưa đọc ngay thành hạc.** Trong `~/Desktop/diorama/production/qa/evidence/L4d/A1f/judge/current/porch-high-12h-control-t3.jpg`, ở dải dưới nẹp (x: 140–935, y: 575–685), ba đôi cánh tạo nhịp treo dễ thương, hợp với căn nhà. Riêng con giữa, quanh (540, 640), có hai mặt giấy nhạt gần màu trời; thoạt nhìn giống hai lá cờ nhỏ hơn là một con chim gấp. Dây chính lại sát màu mép gỗ nên mắt nhận ra cánh trước khi nhận ra chúng được treo thế nào. Đây là điểm trừ về độ dễ nhận hình, không phải lỗi xuyên hình.

VERDICT: PASS
