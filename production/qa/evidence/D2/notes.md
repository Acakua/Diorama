# D2 · luống bí ở 412 px, dấu neo của khối chọn giống, guồng nước trả lời cú chạm

Phiên Vector (Fable). Chỉ sửa `dao-coi-nuoc.html` (nền: commit `9c8329a`, sha256 `19ec668c…62ca28`). Không commit, không tự chấm mỹ thuật, không mở Blender, không mở cửa sổ nào:
mọi ảnh chụp bằng Chrome headless (`tools/orchestra/playtest.mjs`, `PT_PORT=9389`, `PT_WEB=8789`, GTX 1660 SUPER qua ANGLE D3D11).
Trình duyệt và server thử đã dừng bằng `playtest.mjs stop`; không còn gì nghe ở cổng 9389 và 8789. Không sửa `dao-*.js`, giấy phép VRM nguyên.

**Trang sau khi sửa: sha256 `669322b04a5e826501eaa319df7be7e588ac33a25a57f34d723985c5acfb8cd1`** (+112 / −46 dòng so với `9c8329a`).
`python production/qa/evidence/D2/tools/apply_d2.py` áp 28 chỗ sửa trong `tools/d2-edits.json` lên trang của `9c8329a` và in đúng mã băm này. Mọi số đo nằm trong `numbers.json` và `pets.json`.

## Kết quả kiểm bắt buộc (trên đúng trang có mã băm trên)

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới (`start D2 --fresh`) | `pass: true`, 0 lỗi console | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i (chuột và ngón tay thật qua CDP) | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json`, 28 khung trong `u1i-regression/shots/` |
| Bảng vùng chạm 24 góc, 412 × 860 | 17 góc có cửa sổ: ô nhỏ nhất **44 px** (trước: 10 px). 7 góc còn lại luống không nằm trong khung (xem «Chưa đạt») | `numbers.json` → `bed412` |
| Bảng biển 24 góc, 412 × 860 | cùng bộ biển như trước ở cả 24 góc, 0 cặp đè nhau, 0 biển mất, lề nhỏ nhất 12 px | `numbers.json` → `bed412` |

Một điều phải nói về `hands_test`: lượt chạy đầu của phiên cuối cho **18/21** (trượt E1, E2, E4: ba mục bấm vào Tomori). Lượt đó chạy trên đảo thử đặt chồng lên bản lưu vừa tạo, **chưa nạp lại trang**, nên chỗ nấu thuốc còn là vạc trại và Tomori không đứng ở chỗ phép thử đọc được. Trang của `9c8329a` trong đúng trạng thái ấy cũng cho 18/21, trượt đúng ba mục ấy. U1i chuẩn bị phép thử bằng một lần nạp lại (`grown_island()`); sau khi nạp lại cả hai trang đều 21/21. Con số 18/21 của trang D2 được đo trên bản ngay trước sửa cuối cùng (`4b447875…`), không đo lại trên trang cuối. Chi tiết: `numbers.json` → `checks.handsStateNote`.

## Mở những file này trước

| File | Cho thấy |
|---|---|
| `compare-judge-C-D-E.jpg` | Hai P2 của bản chấm D1, dựng lại đúng điều kiện của giám khảo: trái là trang cũ, phải là sau D2 |
| `compare-angles-412.jpg` | Việc 2: sáu góc (345°, 60°, 270°, 285°, 240°, 0°), trước và sau |
| `anchor-412.jpg` | Việc 1b: tám khung, đủ bốn kiểu dấu nối giữa khối chọn giống và luống |
| `touch-waterwheel.jpg` | Việc 3: guồng nước, trước khi bấm, 0,12 giây sau, khoảng 1 giây sau; guồng thứ hai; cận cảnh giọt nước |
| `bed-not-in-view-412.jpg` | Bảy góc không có cửa sổ, chụp khi ẩn biển: luống nằm ngoài khung |
| `signs-24-angles-412-after.jpg` | Cả 24 góc sau D2 |

Chữ trên mỗi ô là chú thích của tôi, nằm ngoài ảnh. Không ảnh nào bị vẽ thêm. Ở `bed-not-in-view-412.jpg` các biển bị ẩn bằng mã lúc chụp để thấy mặt đất.
Hai tờ ảnh giám khảo (C, D, E) được rút từ `production/qa/evidence/D1/review-astra-1.md` vào `stage/judge-anh-luong.jpg`; thư mục `D1/judge/` trong đề bài không có trong repo.

## Việc 1a · ở −15°, biển trứng nhận cú chạm dành cho luống

Dựng lại được trên trang cũ, đúng điều kiện của giám khảo (bản lưu mới, đảo thử, chưa nạp lại): chạm ngón tay tại (348, 340) → hàng chờ = `eggs`, không có phiếu vườn. Biển trứng lúc ấy đứng ở (278–400, 290–334), và mỗi biển còn nhận bấm thêm 12 px bên dưới thân (`.sign::before`), nên điểm 340 thuộc về nó.

Đã sửa:

1. **Biển của chỗ đang trong khung tránh cửa sổ của luống** (`Signs.place`, `Job.bedClaim`). Cửa sổ 44 × 44 px được đặt trước, sau khi các huy hiệu ở biên đã đứng yên; thân biển giữ khoảng cách bằng đúng vùng nó nhận bấm (12 px bên dưới, 9 px các phía còn lại). Biển sang bên khác của vật, hoặc lùi ra trên một nét gỗ.
2. **Không biển nào mất vì cửa sổ.** Biển không còn chỗ nào khác thì được đặt như thể không có cửa sổ, và cửa sổ tự tìm chỗ gần nhất còn trống. Huy hiệu ở biên: cả nhóm được xếp thử trước; nếu có huy hiệu không còn chỗ trong 44 px của nó thì cửa sổ rời nhóm.
3. **Trong cửa sổ, chỗ làm khác chỉ nhận cú chạm ở đúng hình của nó** (`Job.tapAt`, dùng cho cả `pointerdown` và `click`). 24 px «dư cho ngón tay» quanh chuồng gà không còn lấn vào cửa sổ của luống.

Đo lại, cùng điều kiện: chạm (348, 340) → phiếu «Vườn bí» với đủ ba hàng, hàng chờ rỗng. Bấm biển trứng ở cùng góc → hàng chờ = `eggs` (`numbers.json` → `judgeCases`).

## Việc 1b · khối chọn giống mất cả đầu chỉ lẫn đinh khi biển thuốc đứng cạnh luống

Dựng lại được trên trang cũ (ảnh E): biển thuốc ở (246–304, 294–338), khối đứng ở (136–400, 486–732), cách luống 138 px, không đinh, không nét.

Đã sửa (`Signs.placeSays`, `Job.seedTip`, `Job.tipFrom`, `Job.tipClear`):

1. **Khối ưu tiên chỗ đứng mà dấu nối hiện được**: sát luống (dưới 30 px), hoặc đường thẳng từ khối tới đinh trên đầu luống không qua biển, giấy hay kính nào. Chỗ đứng «cạnh luống» của D1 được thử cao hơn và thấp hơn tới 40 px quá đầu luống.
2. **Không còn lúc nào bỏ dấu.** Khung hình nào không có chỗ như vậy thì đinh vẫn đứng trên đầu luống và **nét gỗ chạy suốt từ khối tới đinh, nằm dưới các biển nó đi qua**, như nét nối của một biển đứng xa. Đây là thay đổi so với D1 («không kéo nét dài ngang cảnh»), chỉ dùng khi không còn cách nào khác.
3. Đầu chỉ và nét bắt đầu cách góc khối 8 px, không mọc ra từ góc.

Cùng điều kiện ảnh E, sau D2: khối ở (8–272, 353–599), cạnh luống; đầu chỉ 26 px ở mép phải, đinh trên đầu luống, cách 110 px (cùng khoảng cách và cùng kiểu với ô cuối `compare-bed-412.jpg` mà bản chấm D1 đã xem).

Chạm giữa cửa sổ ở mọi góc có cửa sổ, rồi đọc khối đứng đâu và nối bằng gì (`numbers.json` → `ties`):

| Đảo thử | Trước D2 | Sau D2 |
|---|---|---|
| chỗ thuốc là tháp (17 góc có cửa sổ; trước D2 là 18, kể cả 240°) | sát luống 3, đầu chỉ + đinh 6, hướng 2, **không dấu 3**, cú chạm bị thứ khác nhận 4 | sát luống 7, đầu chỉ + đinh 5, nét suốt + đinh 3, hướng 2, không dấu **0** |
| chỗ thuốc là vạc trại (18 góc có cửa sổ) | sát luống 6, đầu chỉ + đinh 3, hướng 2, **không dấu 5**, bị nhận 2 | sát luống 7, đầu chỉ + đinh 6, nét suốt + đinh 2, hướng 2, không dấu **0**, Tomori nhận 1 |

- «Hướng»: ở 60° và 180° hàng luống cách mép dưới 12 px, nên theo luật 0.13 phiếu nói «Luống ở bên phải. Xoay đảo để chọn giống.» kèm mũi tên, không có khay. Giữ nguyên.
- «Tomori nhận»: ở 270° (đảo vạc trại) Tomori đang đứng trong cửa sổ; cô nhận cú bấm lên chính mình như luật cũ.
- Trước D2, bốn cú «bị nhận» ở đảo tháp là: tháp thuốc (240°), huy hiệu củi (270°), Tomori (285°, 300°).

## Việc 2 · vùng chạm luống ở 24 góc, 412 × 860

Ngoài ba điều ở việc 1a:

4. **Cửa sổ tìm chỗ theo hai chiều** (`Job.bedOk`, `Job.bedNear`): tại chỗ nó muốn, hoặc lệch tới 44 px ngang và 76 px dọc, miễn là tâm còn nằm trên luống như được vẽ, không dưới giấy, kính, không trên vùng nhận bấm của biển nào, không trên hình của chỗ làm khác. D1 chỉ dời dọc.
5. **Gộp với huy hiệu ở biên theo bề rộng thật của huy hiệu.** D1 tính cứng 80 px; huy hiệu củi có cờ rộng 155 px. Cửa sổ giữ 50 px của đoạn biên và đứng ở chân đoạn ấy, vì huy hiệu phía trên nhận bấm 12 px dưới thân.
6. **Đầu luống khuất sau hình của chỗ làm khác thì không có cửa sổ** (240°: đầu luống nằm sau tháp). Đinh của khối vẫn đứng ở đó được.
7. **Con gà đi vào cửa sổ không lấy cú chạm của luống**: nó giật mình nhảy đi, vườn trả lời. Ngoài cửa sổ gà vẫn trả lời như D1.
8. Hai sửa nhỏ trong luật huy hiệu của U1i, cần để không biển nào mất hay nhảy: huy hiệu được thử cả chỗ nằm đúng giới hạn 44 px (trước chỉ thử từng bước 10 px từ chỗ được chia); biển đang lướt từ vật ra biên thì lướt hết đường (trước bị đặt thẳng vào biên ở khung hình thứ hai, một bước 78 px khi nó vừa đứng trên nét nối).
9. Đầu luống mà cửa sổ chọn được giữ ổn định: một đầu chỉ bị coi là «khuất» sau nửa giây liên tục, và đầu đang dùng được ưu tiên 16 px. Không có điều này, ở 1600 góc 240° cửa sổ nhảy qua lại 46 px theo nhịp đảo nhấp nhô (đo được trên bản trước sửa cuối: 5 lần đổi chỗ trong 360 khung hình).

Vùng mà một cú chạm ngón tay là chạm luống, quét từng điểm 2 px (`tools/touch-map.js`; sau D2 nó gọi đúng hàm `Job.tapAt` mà trang dùng, trước D2 nó dùng luật của trình xử lý cũ):

| Góc | Trước: diện tích, ô vuông lớn nhất | Sau | Luống | Biển sau D2 |
|---|---|---|---|---|
| 0° | 2.916 px², 44 px | 3.040 px², **46 px** | có cửa sổ | củi, thuốc, trứng (biên), cá (biên) |
| 15° | 924 px², 14 px | 924 px², 14 px | trục luống ngoài khung | củi, thuốc, trứng (biên), cá (biên) |
| 30° | 784 px², 16 px | 784 px², 16 px | trục luống ngoài khung | củi (biên), thuốc, trứng (biên), cá (nét nối) |
| 45° | 852 px², 18 px | 852 px², 18 px | trục luống ngoài khung | củi (biên), thuốc, trứng (biên), cá |
| 60° | 1.708 px², 24 px | 3.304 px², **46 px** | có cửa sổ | củi (biên), thuốc, trứng (nét nối), cá |
| 75° | 4.972 px², 42 px | 6.588 px², **62 px** | có cửa sổ | củi (biên), thuốc, trứng (nét nối), cá |
| 90° | 7.280 px², 48 px | 11.508 px², **70 px** | có cửa sổ | củi (biên), thuốc (biên), trứng (nét nối), cá |
| 105° | 12.300 px², 72 px | 13.180 px², **72 px** | có cửa sổ | củi (biên), thuốc (biên), trứng (nét nối), cá |
| 120° | 11.560 px², 78 px | 13.788 px², **78 px** | có cửa sổ | củi, thuốc (biên), trứng, cá |
| 135° | 11.928 px², 86 px | 13.240 px², **78 px** | có cửa sổ | củi, thuốc (biên), trứng, cá (nét nối) |
| 150° | 10.348 px², 72 px | 14.036 px², **72 px** | có cửa sổ | củi, thuốc, trứng (nét nối), cá (biên) |
| 165° | 7.072 px², 62 px | 7.072 px², **62 px** | có cửa sổ | củi, thuốc, trứng (biên), cá (biên) |
| 180° | 3.884 px², 48 px | 3.884 px², **48 px** | có cửa sổ | củi, thuốc, trứng (biên), cá (biên) |
| 195° | 2.020 px², 34 px | 2.020 px², 34 px | trục luống ngoài khung | củi (biên), thuốc, trứng (biên), cá (biên) |
| 210° | 1.536 px², 30 px | 1.536 px², 30 px | trục luống ngoài khung | củi (biên), thuốc, trứng (biên), cá (nét nối) |
| 225° | 1.552 px², 28 px | 1.552 px², 28 px | trục luống ngoài khung | củi (biên), thuốc (nét nối), trứng (nét nối), cá |
| 240° | 224 px², 8 px | 224 px², 8 px | đầu luống khuất sau tháp | củi (biên), thuốc (nét nối), trứng (nét nối), cá |
| 255° | 3.352 px², 42 px | 3.452 px², **44 px** | có cửa sổ | củi (biên), thuốc (biên), trứng (nét nối), cá |
| 270° | 2.556 px², 26 px | 3.832 px², **44 px** | có cửa sổ | củi (biên), thuốc (biên), trứng, cá |
| 285° | 3.552 px², 34 px | 4.964 px², **52 px** | có cửa sổ | củi (biên), thuốc (biên), trứng, cá |
| 300° | 7.716 px², 58 px | 7.716 px², **58 px** | có cửa sổ | củi (nét nối), thuốc (biên), trứng, cá |
| 315° | 6.648 px², 54 px | 6.868 px², **56 px** | có cửa sổ | củi, thuốc (nét nối), trứng (nét nối), cá (nét nối) |
| 330° | 4.220 px², 44 px | 5.984 px², **56 px** | có cửa sổ | củi, thuốc, trứng (nét nối), cá (biên) |
| 345° | 1.816 px², 10 px | 6.936 px², **56 px** | có cửa sổ | củi, thuốc, trứng (nét nối), cá (biên) |

- **17 góc có cửa sổ: ô nhỏ nhất 44 px** (trước: 10 px ở 345°, 24 px ở 60°, 26 px ở 270°, 34 px ở 285°).
- Một góc nhỏ đi: 135°, 86 → 78 px.
- Chín cú chạm ngón tay thật trên lưới 3 × 3 phủ cửa sổ, ở cả 17 góc: **150/153** mở phiếu vườn. Ba cú còn lại (300°) rơi lên Tomori đang đứng trong cửa sổ; cô trả lời. Ở 60° và 180° phiếu là phiếu chỉ hướng, không có khay (`numbers.json` → `gridTaps`).
- Ở 1600 × 900, góc mở đầu, chuột: 6/9 trước (hai cú rơi lên biển trứng, một cú vào chuồng) → **9/9** sau. Bảng 12 góc ở 1600: ô nhỏ nhất 34 → 58 px; một góc nhỏ đi (30°: 66 → 64); 0 cặp đè, 0 biển mất.
- Con gà được đặt vào cửa sổ rồi bấm đúng hình: trước, gà trả lời («Đàn gà…»); sau, vườn trả lời với ba hàng và gà vẫn nhảy (`pets.json`).

Biển khi xoay và khi đứng yên (công cụ của U1i và hai công cụ mới, `numbers.json` → `motion`, `sweepsWhileHeld412`):

| | Trước | Sau |
|---|---|---|
| Xoay một vòng 361 bước, 412: thân biển nhảy quá 60 px | 0 | 0 |
| — số lần biển buộc phải đổi chỗ / tự chọn chỗ tốt hơn | 41 / 3 | 36 / 3 |
| — số bước cửa sổ dời quá 20 px | 14 | 4 |
| Xoay một vòng, 1600: nhảy quá 60 px | 0 | 0 |
| — buộc đổi chỗ / tự chọn | 6 / 4 | **18** / 2 |
| — số khung hình biển đứng xa trên nét nối (trong 1.440) | 120 | **425** |
| Đứng yên 360 khung hình ở mỗi góc, 24 góc, 412 | 0 lần đổi chỗ (chỉ đo bộ góc chẵn) | 0 lần đổi chỗ (bộ góc chẵn và bộ lệch 7°) |
| Đứng yên, 1600, 24 góc chẵn / 24 góc lệch 7° | 0 / 0 | 0 / **1** (247°, một lần tự chọn chỗ tốt hơn rồi yên suốt 1.400 khung hình) |
| Vuốt qua các biển lúc còn giữ tay, 12 góc, 412: cặp đè / lề nhỏ nhất / mũi tên bị cắt | 0 / 12 px / 0 | 0 / 12 px / 0 |

## Việc 3 · guồng nước cạnh nhà trả lời cú chạm (`Pet.wheel`, cùng lối với D1)

| Chạm | Trên vật, ngay lúc chạm | Phiếu nhỏ |
|---|---|---|
| Guồng nước ở vách tây (và guồng thứ hai dọc suối khi đã dựng bậc 4) | quay vụt lên gấp sáu rồi chậm dần trong khoảng 2,4 giây; một nắm giọt nước bắn lên ở chân guồng, phía ngoài nhà; tia nước xanh ở vành | «Cối nước · Nấu nhanh hơn 20%. Vườn cho nhiều bí hơn 20%.» Cộng đúng các bậc đã dựng, bằng chính câu của Sổ. Bậc 4: thêm «Câu được nhiều cá hơn 15%. +10% tinh thể mỗi đêm.» |

- Phiếu đứng trên vành guồng, không che nan guồng. Nó tìm chỗ trống như mọi phiếu: ở guồng thứ hai trong ảnh nó đứng dưới guồng.
- Ba lớp phản hồi: trước (con trỏ bàn tay, chỉ với chuột), ngay (quay vụt, giọt nước, tiếng chuông trong cùng khung hình), sau (phiếu 4 giây).
- Không gọi Tomori, không mở tờ giấy nào, kho không đổi. Đo ở 1600 chuột, 412 ngón tay và guồng thứ hai: hàng chờ rỗng, 0 tờ giấy, kho y nguyên, 0 lỗi trang. Góc quay 0,3 giây sau cú bấm: 0,51 rad (bình thường 0,17); giây cuối của 4 giây trở lại 0,55 rad/giây (`pets.json`).
- Chuột đi qua thì con trỏ thành bàn tay (đọc được `pointer` sau cú bấm chuột).
- Bản lưu mới (ngày 1, chưa có nhà): quét 3.412 điểm, không điểm nào có vật nhỏ để chạm; bấm vào chỗ guồng sẽ đứng thì không có gì trả lời.
- Tên trên phiếu là «Cối nước», tên của khu trong Sổ, để một vật chỉ có một tên.

## Các quyết định tôi tự chọn, chủ dự án nên biết

1. **«Mọi góc ≥ 40 px» tôi hiểu là mọi góc mà đầu luống còn trong khung.** Ở bảy góc còn lại tôi không dựng vùng chạm cho thứ không nhìn thấy (xem «Chưa đạt»).
2. **Cửa sổ có thể đứng lệch tới 76 px khỏi chỗ nó muốn**, miễn là tâm còn trên luống như trang vẽ nó (trong bán kính 1,3 đơn vị quanh trục luống). D1 cho lệch tới khoảng 74 px mà không kiểm điều kiện này. Ở 270° cửa sổ đứng trên phần xa của luống, phía trên huy hiệu củi.
3. **Nét gỗ chạy suốt dưới các biển** khi không có chỗ đứng nào cho khối với đường nối trống: 3 trong 17 góc ở đảo tháp (150°, 255°, 270°), 2 trong 18 ở đảo vạc trại (240°, 255°). `design/ux/farm-ui.md` 0.9 nói nét nối của **biển** không cắt qua biển khác; đây là nét của tờ trả lời, nằm dưới biển.
4. **Gà trong cửa sổ nhường luống** (và vẫn giật mình). Đây là câu hỏi số 3 mà D1 để lại; ngoài cửa sổ tôi giữ lựa chọn của D1. Nimbus, cối xay, guồng nước nếu nằm trên cửa sổ thì vẫn tự trả lời, vì chúng là vật lớn nhìn rõ.
5. **Tomori đứng trong cửa sổ vẫn nhận cú bấm lên mình** (luật cũ, không đổi).
6. **Ở 1600 biển cũng tránh cửa sổ.** Tôi đo trước khi quyết: luống ở 1600 chỉ dài 45–109 px trên màn hình, và góc mở đầu chỉ có ô 36 px. Cái giá: biển đứng xa trên nét nối nhiều hơn hẳn (425 so với 120 khung hình trong một vòng xoay) và đổi chỗ nhiều hơn khi xoay (18 so với 6).
7. **Giọt nước của guồng to dần theo khoảng cách** (điểm rộng khoảng 7 px ở góc toàn đảo). Tia sáng của các vật nhỏ khác (D1) chưa tới 1 px ở góc ấy; tôi không đổi chúng.
8. **Hai sửa trong luật huy hiệu của U1i** (mục 8 ở việc 2) có tác dụng với mọi huy hiệu ở biên, không riêng lúc có luống.
9. Thêm ba móc đọc qua `__dao.job`: `tapAt`, `bedW.seen`, `bedW.claim`. Không thêm khóa nào vào `window.__dao`.

## Đường tắt đã dùng và điều chúng không chứng minh

- Đảo «đã lớn» là trạng thái cài sẵn (`scenario.js` của U1i, tên `hud`: mùa xuân, 10:30, bốn chỗ có hàng, luống đang lớn). Góc nhìn đặt bằng mã. Bản lưu không phải của người chơi thật.
- «Ngón tay» là sự kiện chạm của CDP trong Chrome headless, không phải tay trên điện thoại.
- Hai đảo thử khác nhau ở chỗ nấu thuốc: sau khi nạp lại trang là tháp; đặt chồng lên bản lưu mới mà chưa nạp lại là vạc trại (trạng thái của giám khảo D1). Người chơi thật chỉ gặp «nhà đã dựng mà chỗ thuốc còn là vạc trại» nếu trang có lỗi khác; tôi dùng nó vì bản chấm dùng nó.
- Con gà trong cửa sổ là do phép thử đặt vào. Bậc 4 của cối nước là do phép thử đặt.
- Bảng 24 góc đi lần lượt 0° → 345° trong một phiên, nên chỗ đứng của biển ở mỗi góc phụ thuộc góc trước đó (biển giữ bên đang đứng). Lưới chín cú chạm tới từng góc theo đúng thứ tự riêng của nó và cho cùng kết luận, nhưng cửa sổ ở 345° đứng thấp hơn khoảng 16 px so với trong bảng.
- Phép «đứng yên» và «xoay» chạy bằng khung hình do mã điều khiển (`__dao.bench`), mỗi khung 16,7 ms; không phải thời gian thật.
- Ảnh tĩnh không cho thấy guồng quay hay giọt nước bay. Số đo góc quay thì có.
- Chi phí: `Signs.place` từ 9–22 µs lên 19–28 µs mỗi khung hình; lúc khối chọn giống đang mở và không có chỗ nối trống, tới 94 µs (trước: 25 µs). Đo trên CPU máy bàn. `perf-low.json` (mức Thấp, hai lượt mỗi bên): 5,1–6,3 ms trước, 4,9–5,8 ms sau, 120–122 lượt vẽ. Không thêm vật liệu, lưới hay pass nào.

## Chưa đạt, chưa chứng minh

- **Bảy góc ở 412 vẫn dưới 40 px, và tôi không đổi gì ở đó:** 15°, 30°, 45° (14–18 px), 195°, 210°, 225° (28–34 px), 240° (8 px). Ở sáu góc đầu cả ba điểm trên trục luống nằm ngoài khung 412 px (xem cột x trong `numbers.json` → `bed412.summary.viewsWithoutWindow` và `bed-not-in-view-412.jpg`); phần lọt vào khung là rìa vùng chạm, không phải luống. Ở 240° đầu luống cách mép 23 px nhưng nằm sau tháp. Đề bài nêu 195–225° và 240° trong danh sách cần đạt; tôi không đạt, vì cách duy nhất là dựng vùng chạm trên chỗ không có luống.
- **Ở 255° và 270° (và 240° trên đảo vạc trại) luống bị tán cây che hết**, nhìn trong ảnh ẩn biển. Cửa sổ vẫn có (44 px) và đứng trên tán lá. Trang không biết cây che gì, từ trước; tôi không thêm phép thử ấy.
- Ở 60° và 180° cửa sổ có đủ 44–48 px nhưng chạm vào chỉ được phiếu chỉ hướng, vì luống sát mép (luật 0.13). Ngưỡng của cửa sổ (4 px) và ngưỡng của khay (12 px, trở lại ở 40 px) khác nhau từ D1; tôi không gộp.
- Một lần quét dấu nối ở bản trước sửa cuối cho «không có phiếu vườn» ở 270° (đảo vạc trại) mà không ghi lại ai trả lời. Từ đó phép quét ghi lại câu trả lời; mọi lần sau ở góc ấy là Tomori đứng trong cửa sổ. Tôi cho rằng lần đầu cũng vậy nhưng không chứng minh được.
- Chưa xem guồng nước lúc mái đang nhấc, ban đêm, mùa đông, hay ở mức Thấp. Chưa thử guồng thứ hai ở 412.
- Trên cảm ứng vẫn không có dấu báo trước rằng guồng chạm được (chuột có con trỏ bàn tay). Thiếu sót này D1 đã ghi cho bốn vật kia.
- Ba P3 của bản chấm D1 (nếp váy, phiếu che đầu gà và hạt mưa của Nimbus, cối xay gió sau mây) không thuộc việc này; tôi không đụng.
- Chưa đo Iris Xe. Chưa thử bàn phím, trình đọc màn hình, `prefers-reduced-motion`, điện thoại thật.

## Ghi chú vận hành

- Giữa phiên, một lệnh Python chạy quá 120 giây làm phiên Python khởi động lại và mất danh sách chỗ sửa đang giữ trong bộ nhớ. Trang trên đĩa không hỏng. Từ đó `d2-edits.json` được sinh bằng cách so trang cuối với trang của `9c8329a` theo dòng, và `apply_d2.py` kiểm lại mã băm.
- Hai lần một tiến trình `shoot.mjs` do phiên này mở còn chạy sau khi lệnh gọi nó hết giờ; tôi chờ nó tự xong, không dừng tiến trình nào theo tên.
- `stage/` (khoảng 440 file, 63 MB: khung gốc của mọi lần quét, `page-before.html`, ảnh giám khảo rút ra): dựng lại được, **đừng commit**.
- Chạy công cụ của U1i và D1 có thể đã ghi `__pycache__` trong thư mục `tools/` của chúng; `git status` không báo file mới nào ở đó.

## File

- Sửa: `dao-coi-nuoc.html`.
- Mới (bằng chứng): `notes.md`, `numbers.json`, `pets.json`, `perf-low.json`, `smoke-after.json`, sáu tờ JPG, `u1i-regression/`.
- Mới (công cụ, `tools/`): `d2.py`, `d2_checks.py`, `touch-map.js`, `sign-hop-log.js`, `sign-still.js`, `apply_d2.py`, `d2-edits.json`. Cuối `d2_checks.py` có danh sách lệnh đã tạo ra từng mục bằng chứng.
- Không đụng: `dao-*.js`, `design/`, `tools/orchestra/`, công cụ của D1, C1i và U1i (dùng nguyên, chỉ trỏ sang cổng của phiên này).

```
STATUS: PARTIAL
SUMMARY: Ở 412 px biển trứng không còn nhận cú chạm của luống (−15°: chạm (348, 340) mở phiếu vườn), khối chọn giống luôn có dấu nối với luống (đứng sát, đầu chỉ + đinh, hoặc nét gỗ suốt + đinh), và guồng nước trả lời cú chạm. 17 góc có đầu luống trong khung đều có ô chạm từ 44 px trở lên, không biển nào đè nhau hay mất. PARTIAL vì bảy góc còn lại vẫn dưới 40 px: ở đó luống nằm ngoài khung hoặc sau tháp, và tôi không dựng vùng chạm trên chỗ không có luống.
FILES CHANGED: dao-coi-nuoc.html - Signs.place (gộp cửa sổ theo bề rộng huy hiệu, seat, thử nhóm, biển lướt hết đường ra biên, bed/avoid trong ok(), vòng thử hai lượt cho mỗi biển); Signs.placeSays (tie/good, chỗ đứng cạnh luống, hai lượt vòng); Job (bedW; bedWin; bedOk, bedNear, bedClaim, tapAt, tipFrom, tipClear - mới; bedFit viết lại; seedTip); Pet (pt, at, hen thêm quiet, wheel - mới); canvas pointerdown và click; dòng quay guồng trong frame (anim.wheelWhirl)
VERIFIED: check-page "0 failed"; smoke pass:true, 0 lỗi console (bản lưu mới); flow-test-r3 18/18 (1600) và 18/18 (412); hands_test 21/21 (1600 chuột) và 21/21 (412 ngón tay) sau một lần nạp lại; bảng vùng chạm và bảng biển 24 góc chạy lại trên trang cuối; tất cả trên trang sha256 669322b0…fb8cd1
REQUESTS: design/ux/farm-ui.md §0.8 (guồng nước đã có phản ứng), §0.9 (biển trong khung tránh cửa sổ của luống đang lớn; huy hiệu thử cả chỗ ở đúng giới hạn 44 px), §0.13 (khối luôn có dấu nối: đứng sát, đầu chỉ + đinh, hoặc nét suốt dưới biển; gà trong cửa sổ nhường luống) - tôi không được sửa design/
QUESTIONS: (1) Bảy góc luống ngoài khung: tôi để nguyên. Nếu muốn có đích chạm ở đó thì cần một thiết kế khác, ví dụ huy hiệu ở biên cho luống đang lớn. (2) Nét gỗ chạy suốt dưới các biển khi không còn chỗ đứng nào có đường nối trống: giữ, hay chỉ để đinh và đầu chỉ ngắn? (3) Ở 1600 biển cũng tránh cửa sổ, đổi lại nhiều biển đứng xa hơn: giữ, hay chỉ áp cho màn hẹp?
RISKS: biển ở 1600 đứng trên nét nối nhiều hơn và đổi chỗ nhiều hơn khi xoay, chưa qua người chấm; hai sửa trong luật huy hiệu của U1i áp cho mọi huy hiệu; cửa sổ ở 255° và 270° đứng trên tán cây che luống; phản ứng của guồng mới chỉ xem ở mức Cao, ban ngày; chưa đo Iris Xe; chưa thử điện thoại thật.
```
