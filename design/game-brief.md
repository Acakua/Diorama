# Game Brief: Đảo Cối Nước — Nao quản gia

*2026-11-05 · bản nháp đã được người dùng duyệt · 2026-11-27: mở rộng thành game hoàn chỉnh (xem mục "Phạm vi v2")*

**One-sentence pitch:** Tomori là phù thủy giỏi phép nhưng chẳng biết lo toan cuộc sống; bạn là Nao, con mèo bạn thân của cô, người giữ kho, lên kế hoạch và nhắc việc. Tomori làm, Nao lo, và hòn đảo lớn dần qua từng mùa.

## Core loop
- **Xem:** mở Sổ của Nao để xem kho chung (củi, bí, cá, trứng, thuốc, xu), mùa sắp tới cần gì, và những gì Tomori đã làm. Nếu bạn vừa vắng mặt, sổ có bản tóm tắt.
- **Giao việc:** chọn vài việc cho Tomori trong ngày: chặt củi, câu cá, nhặt trứng, thu hoạch, pha thuốc, gửi hàng.
  - Chọn trong sổ, hoặc bấm vào chỗ làm việc trên đảo: vạc, bến câu, chuồng gà, đống củi.
  - Tomori tự xếp việc vào lịch và làm theo kiểu của cô, đôi khi lơ đễnh.
- **Đổi chác:** đơn hàng từ đảo khác tới bằng hạc giấy. Nhận đơn thì Tomori giao hàng từ kho; đảo nhận xu và đồ hiếm.
- **Nâng cấp:** dùng xu và vật liệu để nâng cấp nhà và đảo (những thay đổi nhìn thấy được), và để những mong ước nhỏ của Tomori thành thật.

## Player goal & fail state — what "working" looks like
- **Mục tiêu:** giữ cuộc sống của Tomori đủ đầy, chuẩn bị cho từng mùa (nhất là mùa đông), và làm đảo lớn dần.
- **Không có thua:** việc không có hạn chót, không có chỉ số tụt. Kho cạn thì Tomori tự xoay xở như hiện nay. Sự hậu đậu của cô (bỏ dở việc, khét nồi) chỉ để vui.
- **Một phiên chơi trọn vẹn khi** trong vài phút, bạn xem sổ, giao vài việc hoặc chốt một đơn hàng, rồi thấy Tomori làm hoặc đảo thay đổi.

## MVP — what must exist to be the game
1. **Sổ của Nao:** kho chung lấy từ dữ liệu đã có (`W.wood`, `W.stock`, `W.fish`, `W.eggs`, `W.potions`) cộng thêm xu; dự báo mùa; bản tóm tắt khi quay lại.
2. **Giao việc:** tối đa 3 việc mỗi ngày, chọn trong sổ hoặc bấm vào chỗ làm việc. Tomori làm khi rảnh và theo cách của cô; hết việc thì cô sống như cũ.
3. **Đơn hàng hạc giấy:** 1–2 đơn mỗi ngày, khoảng 8 mẫu. Nhận hay bỏ qua đều không bị phạt.
4. **Nâng cấp:** 3 nâng cấp có hình trên đảo, ví dụ kho củi lớn, luống bí mới, kệ thuốc.
5. **Tomori hậu đậu:** thỉnh thoảng cô mải mê, bỏ dở việc rồi làm tiếp; Nhật ký kể lại theo giọng của Tomori.
6. **Tóm tắt khi quay lại:** có giới hạn trên, ví dụ tối đa 1 ngày đảo, để không cộng dồn vô hạn.
7. **Lưu và kiểm tra dữ liệu** như `loadW` đang làm; giữ nguyên ngân sách hiệu năng (60 khung/giây khi đang dùng, 20–30 khi để yên).

## Out of scope — not building this
- Không điều khiển Nao hay Tomori đi lại trực tiếp.
- Không có mini-game, không có giá dao động hay chợ, không có trang trí tự do.
- Không có phạt, không có hạn chót, không có cốt truyện dài (giữ quyết định chỉ có sự kiện lẻ).

## Build order
1. Sổ của Nao và giao việc, nối vào lịch tự động của Tomori. Đây là rủi ro chính: việc được giao phải hòa vào lịch mà Tomori vẫn còn "tự sống".
2. Đơn hàng hạc giấy và xu.
3. Một nâng cấp có hình trên đảo.
4. Bản tóm tắt khi quay lại.
5. Mô phỏng một năm đảo (28 ngày) để cân bằng, đo hiệu năng, chơi thử với người dùng, rồi quyết có làm tiếp không.

---
**Who it's for / what they feel:** người chủ đảo mở trang vài phút để ngắm và chơi; cảm giác là người bạn mèo chu đáo của một cô phù thủy hậu đậu, tinh nghịch và ấm áp.

**Art & audio direction:** giữ phong cách diorama hiện tại; Sổ của Nao như cuốn sổ tay có dấu chân mèo; tiếng mèo kêu khẽ, tiếng giở giấy.

**Reference game:** The Sims khi nhân vật bật "ý chí tự do". Giữ lại khoảng 10% của nó: xếp việc cho một nhân vật vẫn tự sống, quỹ chung, mua nâng cấp. Không xây nhà tự do, không có nhu cầu tụt dần.

---
## Phạm vi v2 (người dùng chốt 2026-11-27)

Người dùng muốn đảo thành một game quản lý kiểu nông trại chơi thư giãn, **làm liên tục tới khi
chơi được trọn vẹn**, và **thay phần trang trí bằng chiến đấu kiểu AFK: giữ đảo ban đêm** (trận
hiện ngay trên đảo 3D). Vẫn không có thua, không có hạn chót.

| Mốc | Nội dung | Ghi chú |
|---|---|---|
| G1 | Đơn hàng hạc giấy: 1–2 đơn/ngày, gửi hàng từ kho lấy xu | khép vòng làm → bán |
| G2 | Nâng cấp có hình trên đảo, mua bằng xu | kho củi lớn, luống bí mới, kệ thuốc, chuồng gà rộng, cần câu |
| G3 | Tóm tắt khi quay lại (tối đa 1 ngày đảo) | |
| G4 | Luống trồng theo mùa và pha chế ở vạc | hạt giống mua bằng xu; món nấu bán giá cao hơn |
| G5 | **Giữ đảo ban đêm** | xem dưới |
| G6 | Chơi thử một năm đảo, cân bằng, xuất bản | |

### Giữ đảo ban đêm (G5)
- Đêm xuống (khoảng 21h–4h), **ma sương** bò lên từ mép đảo theo từng sóng, đi về phía nhà.
- **Vòm cổ ngữ** (đã có) là thanh máu của đảo; **tháp phép** (mua và nâng bằng xu, tinh thể) và
  **Tomori** tự bắn. Người chơi không điều khiển trận: chỉ chuẩn bị (nâng tháp, nâng vòm, chọn
  phép cho Tomori, mang thuốc) — kiểu AFK.
- Thắng đêm: sáng ra nhận **tinh thể** và đôi khi **lõi sương** (đồ hiếm) để nâng cấp phòng thủ.
- Vòm vỡ: không mất gì trong kho; Tomori đuổi ma đi lúc bình minh, chỉ mất phần thưởng đêm đó.
  Độ khó tăng chậm theo số đêm đã giữ; người chơi có thể chọn "đêm yên" để tắt trận.
- Khi vắng mặt: các đêm được mô phỏng bằng công thức (không vẽ), tính chung với tóm tắt G3.
- Hiệu năng: ma sương vẽ bằng InstancedMesh, tối đa khoảng 40 con cùng lúc; giữ 60 khung/giây.

Phần "Out of scope" ở trên thay đổi: **có** chiến đấu (giữ đảo ban đêm, tự động); vẫn không có
trang trí tự do, không có chợ giá dao động, không điều khiển nhân vật trực tiếp.

---
## Phạm vi v3: game "ghé thăm" (người dùng chốt 2026-12-02)

Lời người dùng: "tôi không muốn chơi một game phải liên tục điều khiển, kiểu là một game nên là tự động còn tôi thi thoảng
mới vào xem thôi, nó sẽ giống như những tựa game nông trại". Nhịp đã chốt: 3–4 lần ghé mỗi ngày, mỗi lần 1–3 phút.

- **Vòng chơi một lần ghé:** thấy dấu chờ thu trên đảo → bấm để thu → gửi đơn, bán, nấu, dựng → dặn Tomori ưu tiên chỗ nào và
  vườn gieo giống gì cho tới lần ghé sau → đi.
- **Thay cho mục 2 của MVP ("tối đa 3 việc mỗi ngày"):** hai lời dặn dài hạn. Không còn giao việc theo ngày.
- **Thay cho mục 6 ("tóm tắt tối đa 1 ngày đảo"):** hàng dồn theo giờ thật tới khi giỏ đầy; lịch đảo mỗi lần ghé tiến một ngày.
- Vẫn giữ: không thua, không hạn chót, không điều khiển nhân vật, không mini-game, đêm tự đánh.
- Kế hoạch, số liệu và các mốc: `production/plans/I-ghe-tham.md`.

## Hướng chính (người dùng chốt 2026-12-04)
Gameplay định hướng theo kiểu game nông trại.
