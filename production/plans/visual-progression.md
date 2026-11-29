# Kế hoạch v3: Sửa đảo — mỗi nâng cấp vừa đổi hình vừa có tác dụng (2026-11-29)

Yêu cầu của người dùng (các lượt trước và lượt này):
- Đảo phải thay đổi rõ theo thời gian chơi: **mọi thứ trên đảo**, kể cả **căn nhà**.
- **Mọi nâng cấp phải có chức năng**, không chỉ đổi hình.
- **Giữ đơn giản** để người chơi không rối.
- **Mở rộng được** cho các bản cập nhật sau.
- Ảnh concept đã tạo, trừ hiệu ứng mở khóa (bổ sung sau).

---

## 1. Ý tưởng trong một câu

Ngày 1, đảo Cối Nước là một trang trại cũ ngủ quên. Người chơi kiếm xu và củi rồi **"Sửa đảo"**: mỗi
lần sửa là một **dự án** ở một góc đảo. Dự án làm góc đó đẹp lên ngay trước mắt, và mang lại **đúng một
tác dụng** dễ hiểu, ví dụ "Kho củi chứa 24 khúc" hoặc "Cá cắn câu nhanh hơn 20%".

## 2. Luật giữ cho đơn giản

1. **Một dự án, một tác dụng, một dòng chữ.** Tác dụng luôn thuộc một trong **5 loại**, mỗi loại có
   một biểu tượng:

   | Loại | Biểu tượng | Ví dụ |
   |---|---|---|
   | Sản lượng | lá | "Cá cắn câu nhanh hơn 20%", "+1 trứng mỗi sáng" |
   | Kho và chỗ | rương | "Kho củi chứa 24 khúc", "+1 chỗ đơn hạc giấy" |
   | Giá và khách | đồng xu | "Đơn hạc giấy trả thêm 10%", "Cá bán thêm 1 xu" |
   | Phòng thủ | khiên | "Vòm dày thêm 10%", "Tháp bắn mạnh thêm 10%" |
   | Bếp | nồi | "Nấu nhanh hơn 20%", "+1 chỗ trong hàng nấu" |

2. **Ít lựa chọn cùng lúc.**
   - Mỗi **cấp đảo** chỉ mở **4–5 dự án mới**.
   - Mỗi góc đảo chỉ hiện **dự án kế tiếp** của nó, không hiện cả chuỗi.
   - Dự án chưa mở chỉ hiện một dòng: "Lên cấp 4 sẽ mở: …".
3. **Tác dụng cộng dồn thẳng**, không nhân chéo. Sổ có một mục **"Đảo đang giúp"** cộng sẵn tổng theo
   từng thứ, ví dụ "Cá +50% · Bí +80% · Vòm +25%".
4. **Chi phí chỉ dùng thứ đã có:** xu, củi, đôi khi tinh thể. Không có nguyên liệu mới.
5. **Làm ngay, không chờ.**
   - Bấm "Sửa" là hình mới mọc lên ở chỗ đó (khoảng 1,2 giây) và tác dụng có hiệu lực ngay.
   - Máy quay lướt tới chỗ đó nếu người chơi không đang xoay tay.
6. **5 nâng cấp cũ nhập vào hệ mới**, giữ nguyên giá và tác dụng:
   - Giá củi → Kho củi bậc 2.
   - Ổ rơm → Chuồng gà bậc 2.
   - Phân bón phép → Vườn bậc 2.
   - Cần câu bạc → Bến câu bậc 2.
   - Vạc đồng → Nhà bậc 3.

   Tab "Nâng cấp" đổi tên thành **"Sửa đảo"**.

## 3. Cấp đảo

```
Điểm đảo = 4 × dự án đã sửa + 2 × đơn đã gửi + 3 × đêm giữ được + 4 × số món từng nấu (tối đa 4)
         + 5 × tháp đã dựng + 3 × mục tiêu đã nhận + 1 × ngày đã sống
```

| Cấp | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Điểm | 0 | 8 | 22 | 40 | 62 | 90 | 122 | 160 | 205 | 255 |
| Ngày đảo ước lượng | 1 | 1 | 2 | 3–4 | 5 | 7 | 9–10 | 12–13 | 16–17 | 22–25 |

- Mỗi cấp mới:
  - Mở 4–5 dự án.
  - Mang tới **một người bạn đảo** (mục 5), mỗi bạn có một tác dụng nhỏ.
  - Có một thẻ thông báo "Đảo lên cấp 4".
- Sửa đảo cũng cho điểm. Vì vậy chăm sửa thì cấp lên nhanh hơn, nhưng gửi đơn, giữ đêm và nấu ăn vẫn
  là nguồn chính.
- Ngưỡng nằm trong bảng dữ liệu `GROW.levels`, sẽ cân lại ở V6.

## 4. Mười ba góc đảo và 45 dự án

Cách đọc bảng:
- "Cấp" là cấp đảo cần đạt để mở dự án.
- "Hình hôm nay" là bậc khớp với cảnh hiện tại. Save cũ được bắt đầu ở bậc này, miễn phí (mục 7).
- Ảnh concept tương ứng ghi ở đầu mỗi bảng. Bậc 0 là lúc bắt đầu.

### 4.1 Nhà (5 dự án, hình hôm nay = bậc 3) — ảnh 01a, 01b, 01c, 02a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào (ngoài / trong) |
|---|---|---|---|---|---|
| 0 | — | Nhà cũ | — | — | Vữa bong, mái thủng vá ván, cửa sổ trái bít ván chéo, cửa xám, ống khói nứt, không mái hiên (2 bậc đá và ghế đẩu), tháp 1 tầng phủ bạt. Trong nhà: nệm rơm, một ghế, bàn trơn, nồi trên bếp lò, rương hành lý, rổ của Mun. |
| 1 | 1 | Vá mái | 15 xu, 6 củi | Kho và chỗ: **+1 chỗ đơn hạc giấy** (2 → 3) | Ngói mới màu mật ong xen ngói cũ, gỡ ván cửa sổ, rèm kem, chậu phong lữ, biển gỗ hình guồng nước. Trong nhà: giường chăn chắp vải, góc bếp có giá nồi đồng, thùng nước, khăn bàn kẻ ô, nến. |
| 2 | 3 | Mái hiên | 45 xu, 12 củi | Giá và khách: **đơn hạc giấy trả thêm 10%** | Mái hiên sâu 1,8 m, cột tiện, lan can, ghế dài, đèn lồng; vữa sạch; 2 cửa sổ mái; ống khói xây lại có mũ đồng. Trong nhà: tủ thuốc 4 tầng chai sáng, rương nguyên liệu, thảo mộc phơi trên xà, bàn viết, kệ sách. |
| 3 | 5 | Tháp tầng hai (Vạc đồng cũ) | 140 xu, 15 củi | Sản lượng: **mỗi mẻ thuốc được 2 chai** | Tháp cao 10 m, cửa sổ vòm, mái nón đá phiến cong, trăng đồng, chỗ cú đậu. Trong nhà: phòng pha chế trong tháp (vạc đồng trên vòng đá, vòng phấn, bàn, kệ sách cong, chổi), góc đọc sách. |
| 4 | 7 | Chái thảo dược | 180 xu, 20 củi | Bếp: **+1 chỗ trong hàng nấu** (3 → 4) | Chái kính phía đông có thảo mộc treo, ban công quanh tầng hai tháp, hộp hoa dưới mọi cửa sổ. Trong nhà: ghế thứ hai cho khách, thảm tròn, thêm sách. |
| 5 | 10 | Nhà phù thủy | 260 xu, 25 củi, 30 tinh thể | Phòng thủ: **vòm dày thêm 15%** | Cửa tròn xanh rêu có vòng đồng và kính màu hình trăng, dây đèn tinh thể dọc hiên, cờ vải, chong chóng gió hình mèo, hoa trên mái rêu. |

### 4.2 Cối nước và suối (4, hình hôm nay = bậc 1) — ảnh 03a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Guồng kẹt | — | — | Guồng đứng im, lá khô kẹt trong nan, suối mỏng, thác chỉ một dòng nhỏ. |
| 1 | 2 | **Guồng quay lại** | 20 xu, 5 củi | Bếp: **nấu nhanh hơn 20%** | Guồng quay, nước bắn lấp lánh, suối đầy, tiếng nước. Khoảnh khắc lớn: nhật ký có một câu kỷ niệm. |
| 2 | 5 | Máng dẫn nước | 70 xu, 12 củi | Sản lượng: **bí lớn nhanh hơn 20%** | Máng gỗ trên chân chữ X từ guồng sang vườn, vòi nhỏ giọt vào luống. |
| 3 | 8 | Kè đá, đèn suối | 150 xu, 10 củi | Sản lượng: **cá cắn câu nhanh hơn 15%** | Bờ suối kè đá tròn, đèn lồng giấy trên cọc tre (sáng ban đêm), hoa súng. |
| 4 | 10 | Guồng thứ hai | 220 xu, 25 củi | Phòng thủ: **+10% tinh thể mỗi đêm** | Guồng nhỏ thứ hai ở hạ nguồn, đèn lồng ở trục hai guồng, hai thác mảnh dưới gầm đảo. |

### 4.3 Vườn bí và vườn trăng (4, hình hôm nay = bậc 3) — ảnh 04a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Vườn hoang | — | — | Một luống, 3 bí nhỏ nhạt màu, rào cọc xiêu và gãy, bồ công anh, bù nhìn là cây gậy đội nón rách, 2 khóm hoa trăng. |
| 1 | 1 | Dựng lại vườn | 20 xu, 5 củi | Sản lượng: **bí lớn nhanh hơn 20%** | Hai luống viền ván, rào thẳng có cổng nhỏ, bù nhìn mặc áo xanh vá. |
| 2 | 3 | Phân bón phép (cũ) | 120 xu | Sản lượng: **bí lớn nhanh hơn 40%** | Luống thứ ba đất sẫm, đốm sáng vàng lục bay trên luống, bí to và cam đậm. |
| 3 | 5 | Vườn trăng | 90 xu, 6 củi | Sản lượng: **+1 chai thuốc mỗi sáng** | Rào đan liễu, vườn trăng đầy hoa trăng trắng và chuông xanh, 3 nhân sâm cáu kỉnh, bình tưới bay. |
| 4 | 8 | Cổng vòm hoa | 160 xu, 10 củi | Giá và khách: **bí và súp bí bán thêm 2 xu** | Cổng vòm hồng leo cao 2,4 m, bù nhìn quàng khăn có chim đậu, cây bẫy ruồi trong chậu. |

### 4.4 Kho củi (3, hình hôm nay = bậc 1, hoặc bậc 2 nếu đã mua Giá củi) — ảnh 05a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Gốc cây | — | Kho 18 | Gốc cây làm thớt, 5 khúc củi nằm trên cỏ. |
| 1 | 1 | Xếp đống củi | 10 xu | Kho và chỗ: **kho củi chứa 24 khúc** | Rìu cắm trên thớt, đống củi xếp gọn, vụn gỗ. |
| 2 | 3 | Giá củi thứ hai (cũ) | 50 xu | Kho và chỗ: **kho củi chứa 30 khúc** | Hai giá củi dưới mái ván dốc một phía. |
| 3 | 6 | Xe cút kít, rìu phép | 110 xu, 10 tinh thể | Sản lượng: **chẻ củi nhanh hơn 30%** | Mái kho phủ rêu, xe cút kít đầy củi, rìu treo có rune tím, giỏ củi mồi, đèn lồng. |

### 4.5 Chuồng gà (3, hình hôm nay = bậc 1, hoặc bậc 2 nếu đã mua Ổ rơm) — ảnh 05b

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Thùng gỗ úp | — | 3 trứng mỗi sáng | Thùng gỗ khoét cửa, 2 gà. |
| 1 | 1 | Chuồng gỗ | 25 xu, 8 củi | Sản lượng: **4 trứng mỗi sáng** | Chuồng gỗ chân cao mái ngói rêu, 4 gà. |
| 2 | 4 | Ổ rơm êm (cũ) | 80 xu | Sản lượng: **5 trứng mỗi sáng** | Chuồng nới thêm cánh, rơm tràn ra cửa, cầu thang gà, 6 gà, hộp 3 trứng lửa. |
| 3 | 7 | Sân gà | 130 xu, 15 củi | Sản lượng: **6 trứng mỗi sáng** | Rào đan quanh sân, máng nước đá, bao thóc, chong chóng gà trống trên nóc. |

### 4.6 Bến câu và hồ (4, hình hôm nay = bậc 1, hoặc bậc 2 nếu đã mua Cần câu) — ảnh 06a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Ba tấm ván | — | — | Ba tấm ván trên hai cọc ở mép nước, 2 koi. |
| 1 | 2 | Cầu tàu ngắn | 20 xu, 8 củi | Sản lượng: **cá cắn câu nhanh hơn 20%** | Cầu tàu ván 3 m, giỏ cá, 4 koi. |
| 2 | 4 | Cần câu bạc (cũ) | 100 xu | Sản lượng: **cá cắn câu nhanh hơn 30%** | Cầu tàu nối dài 4,5 m, đèn lồng cuối cầu, giá cần bạc. |
| 3 | 7 | Ghế câu, koi vàng | 120 xu | Giá và khách: **cá bán thêm 1 xu** | Ghế ba chân, ếch đá trên cọc, 6 koi có koi vàng. |
| 4 | 9 | Nhà thuyền | 200 xu, 25 củi | Kho và chỗ: **+1 chỗ đơn hạc giấy** | Nhà thuyền gỗ vữa mái ngói rêu, thuyền chèo buộc dây, 8 koi. |

### 4.7 Cầu qua suối (3, hình hôm nay = bậc 2) — ảnh 06b

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Thân cây đổ | — | — | Thân cây phủ rêu bắc ngang suối, dương xỉ. |
| 1 | 3 | Cầu ván | 15 xu, 8 củi | Giá và khách: **mở 2 bạn hàng mới** (2 loại đơn mới) | Cầu ván phẳng 2,5 m. |
| 2 | 6 | Tay vịn sơn đỏ | 60 xu, 8 củi | Giá và khách: **đơn hạc giấy trả thêm 10%** | Cầu vồng nhẹ, tay vịn đỏ gạch. |
| 3 | 9 | Cầu có mái | 150 xu, 15 củi | Phòng thủ: **ma sương leo chậm hơn 10%** | Mái ngói rêu trên 4 cột, 2 đèn lồng, dây leo hoa. |

### 4.8 Lối đi và đèn tinh thể (4, hình hôm nay = bậc 3) — ảnh 07a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Vệt đất | — | — | Vệt đất mòn trong cỏ cao, cột đèn quấn thường xuân, chỉ 3/14 đèn sáng. |
| 1 | 2 | Đá kê bước | 15 xu | Phòng thủ: **tháp bắn mạnh thêm 10%** | Đá kê trước hiên, dọn cỏ, 6 đèn sáng tím. |
| 2 | 5 | Đường đá cuội | 70 xu, 10 tinh thể | Phòng thủ: **vòm dày thêm 10%** | Đường cuội có viền tới vườn, chuồng gà và bến, 10 đèn tím và xanh ngọc. |
| 3 | 8 | Lối khắp đảo | 140 xu, 20 tinh thể | Phòng thủ: **tháp bắn mạnh thêm 10%** | Lối rẽ tới cối xay, vòng đá, đài sao; đủ 14 đèn. |
| 4 | 10 | Viền hoa, giỏ hoa | 180 xu | Phòng thủ: **+10% tinh thể mỗi đêm** | Viền hoa và nấm sáng dọc lối, giỏ hoa treo ở mỗi đèn. |

### 4.9 Cối xay gió (3, hình hôm nay = bậc 1) — ảnh 07b

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Cánh rách | — | — | Hai cánh gãy, vải rách tua tủa, đứng im, cỏ mọc sát cửa. |
| 1 | 4 | Vá cánh | 50 xu, 10 củi | Giá và khách: **thuyền chợ nhận thêm 5 món mỗi ngày** | Cánh gỗ mới, vải vá nhiều màu, quay chậm. |
| 2 | 7 | Xay bột | 110 xu | Giá và khách: **món ăn bán thêm 2 xu** | Quay đều, bao bột và xe đẩy trước cửa, cửa sổ sáng. |
| 3 | 10 | Cờ và hoa | 170 xu | Giá và khách: **thuyền chợ nhận thêm 5 món nữa** | Cờ đuôi nheo, vòng hoa quấn thân, sẻ đậu trên cánh. |

### 4.10 Đồng cỏ và cây (4, hình hôm nay = bậc 4) — ảnh 08a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Cỏ cao | — | — | Cỏ lởm chởm, ít hoa, 2 gốc cây cụt, không xích đu, không bàn trà. |
| 1 | 2 | Cắt cỏ, trồng cây non | 10 xu | Sản lượng: **+2 củi mỗi sáng** (cành khô) | Cỏ quanh nhà được cắt, thêm hoa dại, cây non buộc ruy băng đỏ cạnh hiên. |
| 2 | 5 | Xích đu | 45 xu, 4 củi | Sản lượng: **bí lớn nhanh hơn 10%** (ong bướm về) | Cây non mọc cạnh gốc cụt, xích đu dây thừng trên cây phong. |
| 3 | 7 | Bàn trà | 70 xu, 6 củi | Giá và khách: **trà sương bán thêm 5 xu** | Bàn trà tròn và 2 ghế đôn, hoa gấp đôi, nấm sáng xanh. |
| 4 | 9 | Cây lớn, picnic | 100 xu | Sản lượng: **+3 củi mỗi sáng** | Cây non thành cây cao 4 m, thảm picnic kẻ ô, giỏ và ấm trà. |

### 4.11 Vòng đá, vòng nấm và đài sao (3, hình hôm nay = bậc 3) — ảnh 08b

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Đá đổ | — | — | 3/7 đá đứng phủ rêu, 4 đá nằm, 3 nấm, đồi trống. |
| 1 | 4 | Dựng đá | 30 xu, 10 tinh thể | Phòng thủ: **bùa bắn nhanh hơn 10%** | 5 đá đứng có rune mờ, vòng 8 nấm, lối mòn lên đồi. |
| 2 | 6 | Đủ bảy đá, sàn đài | 80 xu, 20 tinh thể | Phòng thủ: **+10% tinh thể mỗi đêm** | 7 đá rune tím, sàn ván 3 × 2 m trên đồi, lối cuội. |
| 3 | 9 | Kính viễn vọng | 130 xu | Phòng thủ: **tháp bắn xa thêm 2** | Kính đồng trên giá, ghế, mái vải in bản đồ sao, chòm sao vẽ bằng sáng. |

### 4.12 Sân trước cửa và dây phơi (2, hình hôm nay = bậc 2) — ảnh 09a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Sân trống | — | — | Dây phơi chùng, không đồ, đôi ủng bùn. |
| 1 | 3 | Dây phơi, chậu thảo mộc | 20 xu | Sản lượng: **nấu thuốc được thêm 20%** | Chăn chắp vải, váy, tất, khăn trên dây, giỏ đồ, chậu hương thảo, húng, xạ hương. |
| 2 | 6 | Ấm trà, chuông gió | 60 xu | Giá và khách: **sáng nào cũng có đơn mới** | Ấm trà bên ghế hiên, chuông gió, khay mật ong, dây hạc giấy dưới hiên. |

### 4.13 Gầm đảo (3, trả bằng tinh thể, hình hôm nay = bậc 3) — ảnh 10a

| Bậc | Cấp | Dự án | Chi phí | Tác dụng | Trông thế nào |
|---|---|---|---|---|---|
| 0 | — | Đá trần | — | — | Đá nâu xám, vài tinh thể tím nhỏ mờ, tim đá tối. |
| 1 | 4 | Đánh thức tinh thể | 40 tinh thể | Phòng thủ: **vòm dày thêm 10%** | Cụm tinh thể tím và xanh ngọc dài khoảng 1 m, mạch sáng chạy xuống tim đá. |
| 2 | 6 | Tim đá | 80 tinh thể | Phòng thủ: **tháp bắn mạnh thêm 15%** | Tim đá sáng nhịp chậm, rễ có rêu phát sáng. |
| 3 | 8 | Gầm đảo nở | 150 tinh thể | Phòng thủ: **vòm dày thêm 15%** | Chùm tinh thể lớn tới 3 m, hai thác mảnh, đảo xa sáng nhiều ô cửa. |

**Tổng:** 45 dự án, mỗi cấp đảo mở 4–5 dự án:

| Cấp | Dự án mở |
|---|---|
| 1 | Nhà 1, Vườn 1, Kho củi 1, Chuồng gà 1 |
| 2 | Cối nước 1, Bến 1, Lối đi 1, Đồng cỏ 1 |
| 3 | Nhà 2, Vườn 2, Kho củi 2, Cầu 1, Sân 1 |
| 4 | Chuồng gà 2, Bến 2, Cối xay 1, Vòng đá 1, Gầm đảo 1 |
| 5 | Nhà 3, Cối nước 2, Vườn 3, Lối đi 2, Đồng cỏ 2 |
| 6 | Kho củi 3, Cầu 2, Vòng đá 2, Sân 2, Gầm đảo 2 |
| 7 | Nhà 4, Chuồng gà 3, Bến 3, Cối xay 2, Đồng cỏ 3 |
| 8 | Cối nước 3, Vườn 4, Lối đi 3, Gầm đảo 3 |
| 9 | Bến 4, Cầu 3, Đồng cỏ 4, Vòng đá 3 |
| 10 | Nhà 5, Cối nước 4, Lối đi 4, Cối xay 3 |

## 5. Bạn đảo: mỗi cấp mới có một người bạn tới

Những con vật này **đều đã có trong cảnh**; nay chúng tới dần. Mỗi bạn giúp một việc nhỏ, ghi cùng
kiểu chữ với dự án. Ảnh 12a là kiểu dáng tham khảo; hình trong game giữ như hiện tại.

| Cấp | Bạn | Tác dụng |
|---|---|---|
| 1 | Mun, 2 gà, 2 koi | (có từ đầu) |
| 2 | Sẻ gió | Đơn hạc giấy chờ thêm 1 ngày mới bay đi |
| 3 | Bướm hình thái trăng | Nấu thuốc được thêm 10% |
| 4 | Kỳ nhông lò sưởi | Nấu nhanh hơn 10% |
| 5 | Nimbus (mây cừu) | Bí lớn nhanh hơn 10% |
| 6 | Rêu tinh | +1 củi mỗi sáng |
| 7 | Cú tháp | Tháp bắn xa thêm 1 |
| 8 | Bướm đêm trăng | Ma sương leo chậm hơn 5% |
| 9 | Rồng con | Vòm dày thêm 10% |
| 10 | Lễ hội đảo (đèn trời) | Thuyền chợ nhận thêm 5 món mỗi ngày |

## 6. Những thứ chỉ đổi hình (không phải nâng cấp, nên không có tác dụng)

- **Phòng thủ có sẵn** (tháp, vòm, bùa đã có tác dụng riêng); nay chúng hiện ra trên đảo (ảnh 11a):
  - Tháp cấp 1–3: trụ đá.
  - Cấp 4–6: thêm vòng rune.
  - Cấp 7–10: thêm mái nhọn đồng.
  - Màu rune của vòm theo cấp: bạc → xanh ngọc → vàng.
  - Đèn lồng lõi sương dưới hiên.
  - Vạch khắc đếm đêm trên cột hiên.
- **Dấu vết thời gian:**
  - Dây hạc giấy, cứ 3 đơn thêm một con.
  - Sách trên kệ.
  - Cây non của Mun cao dần.
  - Rêu và lối mòn.
  - Hạc bay quanh đảo.
  - Đảo xa sáng thêm ô cửa, cứ 5 đơn một ô.
- **Phụ kiện** (ảnh 13a), là phần thưởng cấp đảo:
  - Mũ Linh: miếng vá → ruy băng tím ở cấp 5 → lông vũ sáng ở cấp 9.
  - Vòng cổ Mun: thêm một bùa mỗi 3 cấp.
  - Không động tới `dao-model-*.js`.

## 7. Save cũ

- Save đang chơi được nâng mỗi góc lên **"hình hôm nay"** (cột tiêu đề ở mục 4), **miễn phí**, cùng
  tác dụng của các bậc đó. Nhờ vậy đảo không bị kéo lùi.
- Nâng cấp cũ đã mua thì bậc tương ứng cũng được tính.
- Cấp đảo tính lại từ dữ liệu. Các bậc cao hơn "hình hôm nay" là nội dung mới để sửa tiếp.
- Save mới bắt đầu từ bậc 0 ở mọi góc.

## 8. Sổ của Mun: tab "Sửa đảo"

Từ trên xuống:
1. **Dòng cấp đảo:** "Đảo cấp 3 · còn 9 điểm lên cấp 4", một thanh mảnh, và một dòng "Lên cấp 4 sẽ
   mở: Chuồng gà rộng, Cần câu bạc, … · bạn mới: Kỳ nhông lò sưởi".
2. **Làm được ngay:** thẻ dự án đã mở, sắp theo giá.
   - Mỗi thẻ có: tên góc · tên dự án; một dòng tác dụng kèm biểu tượng loại; chi phí; nút
     **"Sửa · 45 xu 12 củi"** (vàng khi đủ) và nút **"Xem chỗ"** (máy quay lướt tới).
   - Thiếu gì thì ghi lý do ngay dưới nút, như các tab khác.
3. **Đảo đang giúp** (gập sẵn): tổng tác dụng theo thứ, ví dụ "Cá +50%", "Trứng 5 mỗi sáng", "Vòm +25%".
4. **Album đảo** (gập sẵn): 13 góc, mỗi góc có chấm bậc ●●○○ và tên bậc. Bấm một góc thì máy quay lướt
   tới.

Ngoài sổ:
- Thẻ trạng thái HUD có chip "Đảo cấp 3".
- Chấm báo trên tab khi có dự án làm được.
- Màn "Trong lúc bạn vắng…" ghi "Đảo lên cấp 4: mở 5 dự án mới".

## 9. Mở rộng cho bản cập nhật sau

Mọi thứ nằm trong **một bảng dữ liệu**. Thêm nội dung chủ yếu là thêm dòng.

```js
const GROW={
  levels:[0,8,22,40,62,90,122,160,205,255],          // thêm cấp 11, 12… chỉ là nối mảng
  zones:{
    wheel:{name:'Cối nước', at:[-3.9,.3], today:1, tiers:[
      {lv:2, name:'Guồng quay lại', cost:{coins:20,wood:5}, fx:{'cook.speed':.2}, line:'…'},
      …]},
    …},
  pals:[{lv:2, id:'sparrow', name:'Sẻ gió', fx:{'order.days':1}}, …]
};
```

- **Một chỗ đọc tác dụng:** `Grow.fx('fish.rate')` trả tổng từ mọi bậc đã sửa và mọi bạn đảo đã tới.
  - Code game chỉ đọc qua hàm này. Ví dụ, `has('rod')?1.5:1` đổi thành `1+Grow.fx('fish.rate')`.
  - Khóa chưa ai dùng thì trả 0.
- **Danh sách khóa tác dụng** (cố định, có chú thích, mỗi khóa đọc ở đúng một chỗ trong code):

  | Nhóm | Khóa |
  |---|---|
  | Sản lượng | `wood.rate`, `wood.morning`, `stock.rate`, `fish.rate`, `eggs.morning`, `potion.batch`, `potion.rate`, `potion.morning` |
  | Kho và chỗ | `wood.cap`, `order.slots`, `order.days`, `order.daily`, `order.kinds` |
  | Giá và khách | `order.pay`, `market.room`, `price.<món>` |
  | Bếp | `cook.speed`, `cook.slots` |
  | Phòng thủ | `ward.hp`, `tower.dmg`, `tower.range`, `charm.rate`, `night.cry`, `wraith.slow` |

- **Hình của mỗi bậc** do một hàm dựng `GrowArt[zone][tier](g)` tạo lúc khởi động, gắn vào nhóm
  `Place.grow[zone]`. Thêm bậc mới nghĩa là thêm một dòng dữ liệu và một hàm dựng.
- **Save** chỉ ghi `W.grow={v:1,t:{zone:bậc},seen:{…}}`. Góc lạ hoặc bậc lạ thì bỏ qua, nên bản cũ đọc
  được save mới và ngược lại.
- **Quy ước để không rối khi thêm:** mỗi bậc chỉ một khóa tác dụng; mỗi cấp mở tối đa 5 dự án; tên
  dự án tối đa 3 từ; dòng tác dụng tối đa 8 từ.

## 10. Cách dựng hình (kỹ thuật)

- **Bậc 0 và bậc thấp** là bản "cũ" của vật đang có:
  - Lớp phủ cũ đặt lên hình hiện có: ván bít cửa, bạt, lá kẹt, cỏ cao, đá đổ.
  - Hoặc ẩn bớt phần đang có: mái hiên, cửa sổ mái, mái nón tháp, đèn.
- **Bậc cao hơn hôm nay** là chi tiết mới: chái kính, ban công, nhà thuyền, cổng vòm, guồng thứ hai…
- Các hàm `buildHouse`, `buildYard`, `buildPlaces`… chuyển từng phần vào **nhóm theo bậc**. Mỗi góc chỉ
  hiện nhóm của bậc đang có.
- **Theo art bible §9:**
  - Dựng sẵn và biên dịch shader lúc khởi động; ẩn bằng `count=0` hoặc tắt nhóm.
  - Không đèn đổ bóng mới, đèn lồng chỉ phát sáng bằng emissive.
  - Bậc 0 vẽ ít hơn hôm nay; bậc tối đa thêm tối đa khoảng 40 lượt vẽ.
  - Đo GPU mỗi mốc.
- **Lối đi của Linh:** vật mới không chắn `N`/`PATHS`/`buildSpots`. Cầu bậc 0 (thân cây) vẫn cho Linh
  đi qua.

## 11. Ảnh concept: đã xem, dùng thế nào

| Ảnh | Đánh giá | Ghi chú cho worker |
|---|---|---|
| 00a (đổi tên từ `Gemini_Generated_Image_…`) | Tốt | Khớp bậc 0. Lấy không khí: cũ mà vẫn ấm, nhiều hoa dại. |
| 00b | Tốt | Khớp bậc tối đa. **Lỗi:** cửa sổ trái vẫn bít ván ở ngày 30, bỏ qua chi tiết này. |
| 00c | Tốt | Bản đồ đặt vật khớp code. Dùng để kiểm tra vị trí. |
| 01a | Tốt | Ô 2: mái vẫn còn lỗ; theo bảng thì bậc 1 vá hết. Ngói mới màu mật ong. |
| 01b | Rất tốt | Mẫu chính cho bậc 3–5. |
| 01c | Rất tốt | Mẫu chi tiết (ván chéo, bạt tháp, cửa tròn, ống khói mèo, cửa sổ mái, chái kính). |
| 02a | Rất tốt | Mẫu trong nhà bậc 0–4. |
| 03a | Tốt | Ô 5: vách đá và thác lớn phía sau là nền, bỏ qua. |
| 04a | Tốt | Nhân sâm ở ô 4 là củ cải có mặt, hợp với nhân sâm hiện có. |
| 05a, 05b | Rất tốt | |
| 06a, 06b | Rất tốt | Nhà thuyền kiểu gỗ vữa giống nhà chính: giữ. |
| 07a | Tốt | Đèn tím và xanh ngọc xen nhau. Tháp trong ảnh còn phủ bạt, bỏ qua. |
| 07b | Rất tốt | |
| 08a | Tốt | Xích đu đặt trên cây phong; trong game cây phong ở nam tây nam. |
| 08b | Rất tốt | |
| 09a | Tốt | Ô 3 có hiên và cửa xanh: thuộc bậc nhà cao. Dây phơi lấy theo ảnh. |
| 10a | Tốt | Gầm đảo trong game là vòm tròn, không phải chóp nhọn; tim đá trong game tròn, không hình trái tim. Chỉ lấy tinh thể, mạch sáng, rêu rễ. |
| 11a | Tốt | Có 4 trụ (mẫu có 3). Dùng trụ 1, 2, 4 cho 3 nhóm cấp tháp. |
| 12a | Tham khảo | Sinh vật trong game giữ hình hiện tại. |
| 13a | Rất tốt | |
| 14a | Chưa có | Người dùng bổ sung sau. Tạm làm hiệu ứng theo mô tả trong prompt. |

## 12. Mốc làm việc

| Mốc | Nội dung | Kiểm |
|---|---|---|
| **V0** | Module `Grow` (bảng dữ liệu, `fx()`, cấp đảo, bạn đảo, save, chuyển save cũ). Thay mọi `has()` và hằng số kinh tế bằng `Grow.fx`. Tab "Sửa đảo", Album, "Đảo đang giúp", chip HUD. Khoảnh khắc mở khóa (máy quay lướt, bụi phép, thẻ thông báo). **Chưa có hình mới**: dự án đổi tác dụng và ghi nhật ký. | `check-page`; giả lập 30 ngày bằng `__dao`; save cũ giữ đủ; ảnh tab |
| **V1** | Hình Nhà, bậc 0–5, ngoài và trong | Ảnh mỗi bậc cùng góc máy, đặt cạnh concept |
| **V2** | Hình nước: cối nước, suối, bến và hồ, cầu | Như trên |
| **V3** | Hình trang trại: vườn, kho củi, chuồng gà, cối xay, lối đi và đèn, sân | Như trên |
| **V4** | Hình thiên nhiên: đồng cỏ, vòng đá và đài sao, gầm đảo; bạn đảo tới dần | Như trên |
| **V5** | Phòng thủ hiện trên đảo, dấu vết thời gian, phụ kiện | Như trên |
| **V6** | Cân bằng (giả lập 30 ngày, xem ngày nào mở gì, xu đủ không); đo hiệu năng ở bậc 0 và bậc tối đa, ngày và đêm; cập nhật artifact | Bảng số, ảnh, đo GPU |

Mỗi mốc đi theo quy trình cũ:
1. Brief, rồi worker làm.
2. Claude soát: diff, `check-page` 0 failed, chạy thử trong trình duyệt, ảnh trước và sau, đếm lượt vẽ.
3. Lưu bằng chứng ở `production/qa/evidence/V*/`.
4. Commit, push.

Hết V6 thì cập nhật artifact.

## 13. Quyết định đã chốt (người dùng nói "làm liên tục tới khi xong")

- Ngày 1 bắt đầu bằng trang trại cũ; save cũ giữ "hình hôm nay".
- Máy quay tự lướt tới chỗ vừa sửa chỉ khi người chơi không chạm chuột 5 giây; tắt được trong ⚙.
- Phân vai như cũ: worker viết code, Claude duyệt, chụp, commit. Gemini duyệt mỹ thuật khi có hạn mức
  (khoảng 03/12).
- Làm Nhà (V1) ngay sau V0.
