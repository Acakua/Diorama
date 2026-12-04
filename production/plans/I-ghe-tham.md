# Kế hoạch I: game "ghé thăm" — đảo tự chạy, thỉnh thoảng vào thu và dặn việc (2026-12-02)

Chỉ thị người dùng (2026-12-02):
- "gameplay mới chỉ có duy nhất là bấm các nút ở UI và nó thật sự đang không đưa ra trải nghiệm tốt";
- "tôi không muốn chơi một game phải liên tục điều khiển, kiểu là một game nên là tự động còn tôi thi thoảng mới vào
  xem thôi, nó sẽ giống như những tựa game nông trại";
- chốt nhịp: khoảng 3–4 lần ghé mỗi ngày, mỗi lần 1–3 phút, chỗ chậm nhất đầy sau khoảng 8 tiếng.

Người làm: Vector (sửa thẳng `dao-coi-nuoc.html`, tự kiểm, tự commit theo lời người dùng).

## 1. Vì sao bản cũ không chơi được kiểu này (đo trong mã, commit `3438a7d`)

| Chỗ lệch | Bằng chứng |
|---|---|
| Lúc vắng, đảo chỉ chạy tối đa 16 phút thật | `Away.init`: `ih=Math.min(24,real*24/DAY_S)`, `DAY_S=960` |
| Việc người chơi dặn không ảnh hưởng lúc vắng | `Away.init` cộng hàng theo công thức cố định, không đọc `W.tasks` |
| Phần thưởng lúc quay lại là chữ trong sổ | hàng cộng thẳng vào `W.wood`…; trên đảo không có gì để chạm |
| Mở trang càng lâu càng lợi, 30× lợi gấp 30 | hàng sinh ra theo giờ đảo (`stepLife`, `stepActs`) |
| Kho tự hao theo ngày đảo | `cook`: −1 bí, −2 củi mỗi tối; `Away.eat` |

## 2. Luật mới

1. **Mọi thứ chờ theo giờ thật.** Hàng sinh ra theo đồng hồ thật, trang mở hay tắt như nhau. Nút tốc độ 1×/6×/30×
   chỉ còn làm trời và Tomori chạy nhanh, không làm ra thêm hàng.
2. **Đầy thì dừng.** Mỗi chỗ làm có một giỏ. Giỏ đầy thì Tomori nghỉ tay ở chỗ đó tới khi Nao thu.
3. **Thu ngay trên đảo.** Chỗ nào có hàng thì hiện một dấu trên đảo; bấm là hàng về kho. Sổ chỉ để xem và dặn.
4. **Dặn việc dài hạn, không còn "3 việc mỗi ngày".** Hai lời dặn giữ nguyên tới khi đổi:
   - *Tomori ưu tiên một chỗ*: chỗ đó làm ra thêm một nửa, và cô dành hai khoảng rảnh trong ngày cho nó.
   - *Vườn gieo giống nào*: giống ngắn ra ít, giống dài ra nhiều. Chọn theo lúc mình quay lại.
5. **Một lần ghé là một ngày đảo.** Vắng từ 16 phút thật trở lên: đảo sang sáng hôm sau (08:00), có lời đặt hàng
   mới, một đêm giữ đảo đã xong. Mở trang liên tục thì ngày đảo vẫn dài 16 phút như cũ.
6. **Không mất gì khi vắng.** Bỏ việc bếp tự trừ củi và bí. Đơn đã nhận không còn hết hạn.
7. Vẫn giữ: không thua, không hạn chót, Tomori tự sống theo lịch, đêm tự đánh.

## 3. Số liệu (bản đầu, sẽ cân lại sau khi chơi thử)

| Chỗ | Cần công trình | Một đợt (gốc) | Đầy sau | Hiệu ứng đảo cộng vào |
|---|---|---|---|---|
| Đống củi | không | 10 khúc | 2 giờ | `wood.rate` (%), `wood.batch` (+khúc); kho `wood.cap` giữ nguyên |
| Vạc thuốc / tháp | không | 2 chai | 6 giờ | `potion.batch` (+chai), `potion.rate` (%) |
| Chuồng gà | chuồng gà | 3 quả | 3 giờ | `eggs.batch` (+quả) |
| Bến câu | cầu tàu | 4 con | 4 giờ | `fish.rate` (%) |
| Vườn bí | vườn | theo giống | theo giống | `stock.rate` (%) |

| Giống | Chín sau | Một lứa (gốc) | Mỗi giờ | Hợp khi |
|---|---|---|---|---|
| Bí non | 1 giờ | 2 quả | 2,0 | quay lại trong 1–2 giờ |
| Bí vườn | 3 giờ | 4 quả | 1,33 | quay lại sau 3–6 giờ |
| Bí khổng lồ | 8 giờ | 7 quả | 0,88 | qua đêm |

- Ưu tiên của Tomori: ×1,5 cho chỗ được chọn, tính theo thời gian được ưu tiên (đổi ưu tiên ngay trước khi thu
  không được lợi).
- Hiệu ứng phần trăm làm **đợt to hơn** chứ không làm đầy nhanh hơn, để người vắng lâu cũng được lợi. Phần lẻ
  được cộng dồn sang đợt sau, nên trung bình đúng bằng con số ghi.
- Vườn là giỏ "theo lứa": chưa chín thì chưa thu được gì; thu xong tự gieo lại cùng giống.
- Công trình vừa dựng lần đầu (chuồng gà, cầu tàu, vườn) có sẵn một đợt đầy để thu ngay.
- Ván mới: 10 xu, 6 củi trong kho; đống củi có sẵn 8 khúc, vạc có sẵn 2 chai; đơn đầu tiên là đơn củi.
- Bếp: món nấu theo phút thật (trứng chiên 10, súp 15, trà 20, bánh cá 25), hàng nấu 3 món như cũ.
- Thước cân bằng: **một lần ghé sau vài giờ ≈ một ngày đảo của bản cũ**, nên giá công trình và ngưỡng cấp giữ
  nguyên ở vòng này.

## 4. Thay đổi trong mã (`dao-coi-nuoc.html`)

| Phần | Việc |
|---|---|
| `BOX`, `CROP`, `Box` (mới) | giỏ theo dấu thời gian: `step`, `cap`, `avail`, `take`, `focus`, `sow`, `skip` (thử) |
| `W`, `saveW`, `loadW` | thêm `box`, `focus`, `crop`, `cookAt`; bỏ `tasks`, `pump`; save cũ được chuyển sang |
| `stepLife`, `stepActs`, `newDay` | việc của Tomori chỉ còn là hình: không cộng hàng, không trừ kho |
| `schedule`, `Mun` | bỏ hệ 3 việc/ngày; khoảng `morning` và `b` theo ưu tiên |
| `Away` | bỏ công thức sản xuất; vắng dài thì sang sáng hôm sau; tóm tắt nói có gì chờ thu |
| `SPOTS`, `Card`, `Pins` (mới) | dấu chờ thu trên đảo (HTML bám điểm 3D), thẻ chỗ làm có thu, ưu tiên, chọn giống |
| Sổ, tab Hôm nay | "Chờ thu", "Tomori ưu tiên", "Vườn gieo" thay cho "Việc hôm nay" |
| `Kitchen` | nấu theo phút thật |
| `GROW.keys`, vài `fx` | đổi câu chữ cho đúng luật mới; `order.days` bỏ (đơn không hết hạn) |
| `Status` | dòng trạng thái: số chỗ chờ thu; "đêm lúc 21:00" thay cho đếm giờ đảo |
| `tools/orchestra/smoke-page.js` | thay phần thử việc bằng thử giỏ, thu, ưu tiên, giống, lúc vắng |

## 5. Kiểm thử (thang bằng chứng trong `design/game-craft.md` §10)

1. Luật giỏ thử trực tiếp, có phản ví dụ biết trước là sai (giỏ không vượt một đợt; tốc độ 30× không làm ra thêm).
2. Đường thường: ván mới, bấm dấu trên đảo bằng chuột thật qua `tools/orchestra/playtest.mjs`.
3. Trở ngại và gỡ: kho củi đầy thì thu được một phần và nói rõ vì sao.
4. Nhìn ảnh chụp thật: dấu trên đảo, thẻ chỗ làm, sổ.
5. Lúc vắng: đẩy dấu thời gian lùi 3 giờ và 9 giờ rồi tải lại trang.

Lối tắt sẽ dùng và phải khai trong báo cáo: `__dao.box.skip(giờ)` (lùi dấu thời gian), tải lại trang thay cho chờ thật.

## 6. Các mốc

| Mốc | Nội dung | Trạng thái |
|---|---|---|
| I1 | Giỏ theo giờ thật, thu trên đảo, ưu tiên và giống, bếp theo phút thật | xong; bằng chứng `production/qa/evidence/I1/` |
| I2 | Bản tin sáng sau đêm: tinh thể rơi ở mép đảo để nhặt, tháp sứt để sửa | xong (nhánh `gameplay-i2`, chờ gộp); bằng chứng `production/qa/evidence/I2/` |
| I3 | Khách và đồ lạ chỉ ở lại vài giờ | xong (nhánh `gameplay-i2`, chờ gộp); bằng chứng `production/qa/evidence/I3/` |
| I4 | Xây có thời gian chờ (ngược luật cũ "bấm là xong", chỉ làm khi người dùng muốn) | chờ quyết |

## 7. Câu hỏi còn mở

- Đêm giữ đảo vẫn theo ngày đảo: mở trang liên tục thì 16 phút có một đêm và có tinh thể. Có cần gắn đêm vào giờ
  thật không (I2).
- Tomori vẫn tự ném 1 chai thuốc khi vòm yếu. Thuốc giờ quý hơn, có nên để người chơi bật tắt.
- Dấu chờ thu là viền hổ phách, không tô đặc, để giữ luật "một nút tô màu mỗi khung nhìn". Chờ art director duyệt.
- Sau khoảng 28 lần ghé (mô phỏng tối ưu) xu dồn lại vì hết thứ để mua. Cuối game cần chỗ tiêu xu.
- Cấp đảo vẫn lên theo ngày đảo và đêm giữ được, nên lên nhanh hơn túi tiền: danh sách công trình mở ra sớm hơn khả năng mua.

## 8. Những điều đã quyết thêm trong lúc làm I1

- **Dấu chỉ hiện khi đáng thu:** chỗ đã đầy, hoặc đã có ít nhất 30% một đợt. Một hai khúc củi không gọi người chơi; thẻ chỗ
  làm vẫn cho thu bất cứ lúc nào.
- **Biết lúc nào nên quay lại:** dòng trạng thái và sổ nói chỗ nào đầy sớm nhất và bao giờ mọi chỗ đầy.
- **Trả lời ngay tại chỗ bấm:** "+8 củi" bay lên từ dấu vừa bấm, ô kho trên HUD nháy, có tiếng chuông.
- **Thuyền chợ mong món từ 08:00** (trước là 13:00) để lần ghé ngắn buổi sáng cũng gặp.
- **Hướng dẫn hiện lại một lần** cho save cũ (`W.guide` lên 2); save cũ có sẵn một đợt đầy ở mỗi chỗ.
- **Vị trí chỗ pha thuốc lúc tải trang:** `moveBrewSpot()` trước đây nằm ngoài `buildSpots()` nên không chạy lúc khởi động; đảo chưa
  có nhà vẫn đặt chỗ pha thuốc ở tháp. Đã sửa.
- **Lời đặt hàng được lưu:** `saveW` trước đây không ghi `offers`, tải lại trang là mất. Đã sửa.
- **Đơn đã nhận được tải đủ:** `loadW` trước đây chỉ giữ 2 đơn dù sổ có 3–4 chỗ. Đã nâng lên 6.

## 9. I2 và I3 (2026-12-04, nhánh `gameplay-i2`): những điều đã quyết

Chi tiết, số đo và ảnh: `production/qa/evidence/I2/notes.md`, `production/qa/evidence/I3/notes.md`.

- **Đêm theo ngày đảo hay giờ thật (mục 7, câu 1): đã trả lời.** Đêm vẫn diễn ra theo ngày đảo, nhưng ma sương chỉ lên khi sương đã tụ đủ
  2 giờ thật kể từ đêm đánh trước; các đêm ở giữa đều yên. Trang mở liên tục, kể cả ở 30×, không còn kiếm được nhiều đêm hơn người ghé thăm.
- **Tiền thưởng của đêm nằm ở mép đảo.** Vòm còn càng nguyên lúc bình minh càng nhiều mảnh (4, 3, 2; vòm vỡ 1), mỗi mảnh bằng một phần tư
  tiền thưởng cũ. Mép đảo chứa 6 mảnh, đầy thì dừng như giỏ. Tinh thể do ma sương tan vẫn vào kho ngay.
- **Chỗ sứt:** đêm nặng có 50% làm sứt một tháp (−20% sức bắn, sửa 4 củi) hoặc nứt vòm (−10%, sửa 1 thuốc), từ đêm thứ ba, mỗi lúc chỉ một chỗ.
- **Bản tin sáng:** thẻ 4 dòng ở góc trái, đọc xong bấm tắt, không chặn. Dòng về đêm trong "Trong lúc bạn vắng…" chuyển sang thẻ này.
- **Khách:** rương lạ, lái buôn thuyền mây, hạc đưa thư; ở 2,5–3,5 giờ thật, cách nhau 1,5–3 giờ; bắt đầu sau ba đơn hạc giấy.
- **Xu cuối game (mục 7, câu 4): đã có chỗ tiêu, có điểm dừng.** Kệ đồ lạ 20 món, 12 món mua bằng xu (tổng 7.580 xu) và rương tinh thể của lái buôn.
  Mô phỏng 80 lần ghé: xu giữ quanh 500–2.300. Khi kệ đủ món thì xu lại dồn chậm; muốn tiêu mãi cần thêm nội dung ở vòng sau.
- **Còn mở:** hình tháp sứt, vòm nứt, thuyền mây, rương và hạc dựng tạm bằng code, chờ vòng đồ họa; chưa có người chơi mắt mới;
  Tomori vẫn tự ném thuốc khi vòm yếu (mục 7, câu 2) chưa đụng tới; cấp đảo lên nhanh hơn túi tiền (mục 7, câu 5) chưa đụng tới.
