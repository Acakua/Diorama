# D1 · gấu váy khi ngồi duỗi chân ở bến dài, và phần còn lại của U1i

Phiên Vector (Fable). Chỉ sửa `dao-coi-nuoc.html` (nền: commit `4d1d3c8`). Không commit, không tự chấm mỹ thuật, không mở Blender, không mở cửa sổ nào:
mọi ảnh chụp bằng Chrome headless (`--headless=new`, `PT_PORT=9387`, `PT_WEB=8787`, GTX 1660 SUPER qua ANGLE D3D11).
Trình duyệt và server thử đã dừng bằng `playtest.mjs stop`; không còn gì nghe ở cổng 9387 và 8787.

**Trang sau khi sửa: sha256 `19ec668c95d9cffa786ab55fc19c622c6c94df034f79525878b743deec62ca28`** (+105 / −18 dòng so với `4d1d3c8`, sha256 nền `54c95310…14e7b4`).
`tools/apply_d1.py` áp lại 23 chỗ thay trong `tools/d1-edits.json` lên bản nền và cho đúng mã băm này. Mọi số đo nằm trong `numbers.json`.

## Kết quả kiểm bắt buộc (trên đúng trang có mã băm trên)

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới (`start --fresh`) | `pass: true`, 0 lỗi console | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i (chuột và ngón tay thật qua CDP) | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json`, 28 khung trong `u1i-regression/shots/` |

Công cụ của U1i và C1i dùng nguyên, không sửa; `tools/d1.py` chỉ trỏ chúng sang cổng của phiên này.

## Mở những file này trước

| File | Cho thấy |
|---|---|
| `compare-sit-dock-t4.jpg` | Việc 1, bến bậc 4: sáu góc, trái là trước, phải là sau |
| `compare-sit-dock-t2.jpg` | Việc 1, bến bậc 2: ba góc |
| `touch-small-things-1600.jpg` | Việc 2: gà, Nimbus, cối xay gió, bếp lò: trước khi bấm, 0,12 giây sau, khoảng 1 giây sau |
| `touch-small-things-412.jpg` | Việc 2: Nimbus và cối xay gió bằng ngón tay ở 412 |
| `compare-bed-412.jpg` | Việc 2: vườn bí ở 412, góc mở đầu: huy hiệu trước/sau, khối chọn giống trước/sau |

Chữ trên mỗi ô là chú thích của tôi, nằm ngoài ảnh. Không ảnh nào bị vẽ thêm.

## Việc 1 · P2 của C1i: hốc tối tam giác cạnh đôi ủng

### Nguyên nhân, đo được

Đo vị trí từng khớp của sáu chuỗi lò xo váy (`tools/page-chains.js`; [dọc theo hướng cô ngồi, sang trái, cao trên mặt ván], đơn vị của đảo):

- Hai chuỗi **trước** xòe ra ngoài khoảng 12°. Khi đùi nằm ngang, chúng trượt khỏi mặt ngoài của đùi **trước khi tới gối**:
  khớp thứ tư ở 0,243 (gối ở 0,254) đã rơi xuống 0,071, khớp cuối nằm trên ván (0,058) và xòe ra 0,131.
- Hệ quả nhìn thấy: hai đầu gối chọc xuyên vải, gấu trước nằm bẹp trên ván rồi gập ngược với tấm bên hông, để lộ mặt trong tối của váy. Đó là hốc tam giác Astra thấy. Không phải lỗ lưới.

### Đã sửa (giữ cách duỗi chân, không nâng cả người)

1. **Lòng váy** (`SEAT`, `fitSeat`, `fitSit`): khi cô ngồi mà gối gần thẳng (`lap` = độ ngồi × gối thẳng), hai chuỗi trước không đi xuống dưới «mặt lòng»: mặt phủ trên cả hai đùi, từ hông tới gối, cao hơn chân một lớp vải, thấp dần ra ngoài mép đùi và thấp dần sau gối.
   Vải phủ qua gối, gấu hạ xuống ống chân, hai bên dốc xuống ván.
   - Ngồi ghế, ngồi buông chân ở bến bậc 1, đứng và đi: `lap` = 0, không khác gì trước.
2. **Hai chân bớt đối xứng** (`fishPose`, chỉ từ bến bậc 2): chân trái duỗi thẳng; gối phải co nhẹ, cao hơn gối trái 6 cm, gót vẫn trên ván. Hai bàn chân ngả ra ngoài khác nhau (trái 0,30 rad, phải 0,12 rad) nên hai đế ủng không còn song song.
   - Để làm được việc này `REST` có thêm hai số `lf`, `rf` (bàn chân xoay quanh ống chân) và `applyVRM` đọc chúng. Mọi tư thế khác để mặc định 0.
3. Không đổi: chỗ ngồi, phao, giỏ, tay cầm cần, lưng, độ cao hông (0,07).

### Đo lại bằng công cụ của C1i (`production/qa/evidence/C1i/tools/page-cloth.js`, mặt ván vẽ ở 0,68)

Đỉnh lưới nằm trong đường bao mặt bến: «dưới ván» là thấp hơn mặt ván trên 4 cm, «trong ván» là 0,4–4 cm.

| Mùa thu, 15:12, mức Cao | Váy (1.485 đỉnh): dưới ván / trong ván | Ủng và thân (2.121 đỉnh): dưới ván / trong ván | Sâu nhất |
|---|---|---|---|
| Bến bậc 4, trước | 0 / 0 | 0 / 0 | 0 |
| Bến bậc 4, **sau** | **0 / 0** | **0 / 0** | 1 mm (ủng) |
| Bến bậc 2, trước | 0 / 0 | 0 / 0 | 0 |
| Bến bậc 2, **sau** | **0 / 0** | **0 / 0** | 1 mm (ủng) |

Theo dõi 24 giây liền (60 lần đo, đủ một vòng câu 20 giây kể cả lúc giật cần; `tools/page-watch.js`):

| | Váy tệ nhất | Ủng và thân tệ nhất | Đầu chuỗi váy xê dịch giữa hai lần đo |
|---|---|---|---|
| Bậc 4, sau | 0 / 0 | 0 / 0, sâu nhất 1,7 mm | nhiều nhất 0,4 mm (không rung) |
| Bậc 2, sau | 0 / 0 | 0 / 0, sâu nhất 1,7 mm | nhiều nhất 0,4 mm |
| Bậc 1, trước và sau | 0 / 5, sâu nhất 2,1 cm | 0 / 0 | 0,1 mm |

- Gót phải là chỗ sát nhất: `rk` trên 0,44 thì gót lún vào ván (ở 0,48 đo được 3 đỉnh, sâu 7 mm), nên tư thế dùng 0,40–0,44. Có ghi trong mã.
- **Bến bậc 1 giống hệt trước và sau** (tôi không đụng). Số 5 đỉnh / 2,1 cm là số tệ nhất trong 24 giây; C1i ghi 2 đỉnh / 1,5 cm ở một khung hình.
- Ghế ngắm hoàng hôn: vị trí các khớp chuỗi trước trùng nhau tới 3 chữ số trước và sau (`numbers.json` → `benchUnchanged`).

Sau khi sửa, chuỗi trước bên trái đi: 0,146 → 0,157 → 0,138 → 0,123 (qua gối) → 0,080 (đầu gấu, trên ống chân). Trước: … → 0,071 → 0,058.

## Việc 2 · phần còn lại của U1i

### 2a. Gà, cừu, cối xay, bếp trả lời cú chạm (`Pet`, mới)

Không thứ nào là chỗ làm: chạm vào không có hàng, không gọi Tomori, không mở tờ giấy nào. Mỗi thứ đáp ngay trên chính nó và bằng một phiếu nhỏ tại chỗ (đúng loại phiếu các chỗ làm đang dùng), nói một điều có thật của bản lưu.

| Chạm | Trên vật, ngay lúc chạm | Phiếu nhỏ (lời thấy trong ảnh và số đo) |
|---|---|---|
| Một con gà | giật mình nhảy lên, chạy mấy bước ra xa người nhìn; gà đứng cạnh cũng giật theo; tia than hồng | «Đàn gà · 4 quả trứng đang chờ. Chạm chuồng gà để gọi Tomori.» Chưa có trứng: câu của giỏ trứng («Giỏ đầy sau…»). Ban đêm: «Đang ngủ. … Chạm chuồng gà để thu.», gà chỉ xù lên tại chỗ |
| Nimbus (cừu mây) | bật lên 22 cm rồi hạ xuống, rắc mưa phùn 1,3 giây | «Nimbus · Đang gặm cỏ. Vườn cho nhiều bí hơn 10%.» (hoặc «Đang lơ lửng trên đồng cỏ», «Đang ngủ trên mái nhà») |
| Cối xay gió | cánh quạt quay vụt lên rồi chậm dần trong khoảng 2,5 giây | «Cối xay gió · Thuyền chợ nhận thêm 5 món mỗi ngày.» Cộng đúng các bậc đã dựng; có bậc «Xay bột» thì thêm «Món ăn bán thêm 2 xu.» |
| Bếp lò (khi mái đang nhấc) | lửa bùng: đèn lò 0 → 2,2 rồi tắt dần, tàn lửa | «Bếp lò · Bếp đang rảnh. Dặn món ở mục Bếp trong Sổ của Nao.» Đang nấu: «Đang nấu [món], còn n phút.» |

Số đo (`pets.json`, chuột thật ở 1600, ngón tay ở 412): cả 8 lượt, hàng chờ việc không đổi, không tờ giấy nào mở, kho không đổi, 0 lỗi trang.
Bản lưu mới (ngày 1, chưa có chuồng, cối, nhà, Nimbus): quét 2.010 điểm, không điểm nào có thứ để chạm; 0 lỗi.

Luật nhường nhau, theo thứ tự:

1. Tomori, rồi chỗ làm **đang có hàng**: luôn nhận cú chạm. Gà đứng trước chuồng lúc có trứng: chạm vào là gọi thu trứng (đo: hàng chờ = `eggs`, không có phiếu gà).
2. Chỗ làm chưa có gì để thu: cú chạm trúng **đúng hình con vật** thì con vật trả lời; chạm chỗ khác của chỗ làm thì chỗ làm trả lời như cũ.
3. Chỗ trống: vùng chạm của con vật không nhỏ hơn 24 px (ngón tay) hay 10 px (chuột).

Chuột đi qua bốn thứ này thì con trỏ thành bàn tay, như ở chỗ làm (đo với chuột thật ở 1600: trên Nimbus và cối xay là `pointer`, trên trời là rỗng; `tools/hover.mjs`, `numbers.json` → `hover1600`).

### 2b. Tờ giấy nằm xa chỗ của nó ở 412 px (khối chọn giống của vườn bí)

- Trước: chạm luống ở góc mở đầu, khối đứng ở (16–288, 401–647), dưới-trái, cách luống hơn 100 px, không có gì nối.
- Sau: khối đứng **ngay cạnh luống, ngang tầm luống**: (8–272, 283–529). Mép phải của khối có một **đầu chỉ gỗ dài 26 px** hướng vào luống, và một **đầu đinh** nằm trên đầu luống (382, 350). Đúng chất «nét gỗ, đầu đinh» các biển đã dùng.
- Đầu chỉ chỉ hiện khi đường từ khối tới luống không qua biển, giấy hay kính nào; không kéo nét dài ngang cảnh. Khối đứng sát luống (dưới 30 px) thì không cần.
- Ở 1600 chỗ đứng trên luống còn trống thì khối đứng như cũ; hết chỗ thì cũng thử đứng cạnh luống trước.

### 2c. Vùng chạm lần đầu vào luống quá nhỏ (P2 của bản chấm lần 4)

Tôi hiểu «giường» trong đề bài là **luống** vườn bí (bản chấm lần 4: «Khó chạm luống lần đầu», khoảng 50 × 25 px).

- Luống đang lớn không có biển riêng. Giờ nó giữ một **cửa sổ chạm 44 × 44 px** trên đầu luống: huy hiệu ở biên chia đoạn biên với nó, và chạm trong cửa sổ là chạm luống.
- Ở 412, góc mở đầu: huy hiệu trứng và cá lùi xuống 26 px (trứng 350 → 376, cá 400 → 426; giới hạn neo là 44 px), mũi tên vẫn chỉ đúng hướng. Cửa sổ nằm ở (360–404, 326–370), đúng phần luống nhìn thấy.
- Chín cú chạm ngón tay trên lưới 3 × 3 phủ cửa sổ (cách mép 3 px): **9/9 mở khối chọn giống với đủ ba hàng**. Bấm huy hiệu trứng ở cùng góc: gọi thu trứng (hàng chờ = `eggs`).

Vùng mà một cú chạm ngón tay được tính là chạm luống, quét từng điểm 2 px, 412 × 860, 24 góc nhìn (`numbers.json` → `touchableByYaw`):

| Góc | Trước: diện tích, ô vuông lớn nhất | Sau |
|---|---|---|
| 0° (mở đầu) | 1.220 px², 18 px | **2.916 px², 44 px** |
| 255° | 928 px², 14 px | 3.184 px², 40 px |
| 330° | 3.552 px², 42 px | 4.140 px², 42 px |
| 21 góc còn lại | — | không góc nào nhỏ đi; 16 góc y nguyên |

Biển ở 24 góc ấy, trước và sau: cùng bộ biển ở từng góc (không biển nào mất), 0 cặp đè nhau, lề nhỏ nhất 12 px.

## Các quyết định tôi tự chọn, chủ dự án nên biết

1. **Dáng ngồi câu ở bến dài đổi rõ:** gối phải co nhẹ, hai bàn chân ngả ra ngoài. Đề bài cho phép («bớt đối xứng»), nhưng đây là dáng mới chưa ai chấm.
2. **Gấu váy không rơi sát ván ở phía trước:** nó nằm trên ống chân, nên nhìn thẳng từ thấp vẫn thấy một khe dưới gấu, trong đó là chân cô. Tôi đã thử cho gấu rơi hẳn xuống ván: khe kín nhưng vải gập thành một nếp sắc ở hông. Số chọn là `SEAT.fall = 0,5`; tăng lên thì gấu rơi sâu hơn.
3. **«Lòng váy» áp cho mọi dáng ngồi gối thẳng**, tức cả lúc dã ngoại trên đồng cỏ. Tôi không chụp được cảnh dã ngoại (xem «Chưa đạt»).
4. **«Cối xay» tôi hiểu là cối xay gió.** Cối nước (guồng nước cạnh nhà) chưa có phản ứng riêng.
5. **Bếp lò chỉ trả lời khi mái đang nhấc.** Đảo chưa có nhà thì không có bếp để chạm; vạc trại vẫn là chỗ làm thuốc như cũ.
6. **Phiếu của bếp nhắc tới Sổ** («Dặn món ở mục Bếp trong Sổ của Nao») nhưng không mở Sổ. Nếu muốn dặn món ngay trên bếp thì đó là việc thiết kế mới.
7. **Gà trên phần đất của vườn bí:** chạm trúng hình con gà thì gà trả lời thay cho luống (khi luống chưa có gì để thu). Ở góc toàn đảo con gà chỉ rộng khoảng 11 px nên khó chạm nhầm; tôi đo điểm mà bộ thử tay bấm vào luống: trong 200 giây gà đi lại, con gần nhất cách 8,5 px.
8. **Khối chọn giống hẹp đi 8 px trên màn tới 440 px** (272 → 264) để đứng vừa cạnh huy hiệu biên. `design/ux/farm-ui.md` §0.13 còn ghi 272; tôi không được sửa thư mục `design/`.
9. **Cửa sổ của luống đẩy huy hiệu biên** nhiều hơn là tự lùi (nó tính gấp đôi một huy hiệu), và không rời trục luống quá 30 px.
10. Thêm một móc QA: `__dao.pet`.

## Đường tắt đã dùng và điều chúng không chứng minh

- Đảo «đã lớn» là trạng thái cài sẵn (`page-save.js` của C1, `scenario.js` của U1i); giờ, mùa, thời tiết, góc nhìn đặt bằng mã. Bản lưu không phải của người chơi thật.
- Ảnh tư thế chụp khi trang bị giữ yên. «Ngón tay» là sự kiện chạm của CDP trong Chrome headless, không phải tay trên điện thoại.
- Con gà «đứng trước chuồng lúc có trứng» là do phép thử đặt vào chỗ đó. Gà ban đêm: đặt giờ 22:12 bằng mã.
- Việc 1 chỉ xem mùa thu, trời quang, mức Cao, bến bậc 2 và 4.
- Ba phép sau chạy trên bản trang ngay trước hai sửa cuối, không chạy lại trên trang cuối: bảng 24 góc về biển (trước khi cửa sổ thôi đẩy huy hiệu lúc đã có biển nằm trên đầu luống); bảng vùng chạm 24 góc và lưới chạm ở 1600 (trước khi sửa câu của gà ban đêm). Bốn phép kiểm bắt buộc, lưới 9 cú chạm ở 412 và 8 lượt chạm vật nhỏ đều chạy trên trang cuối.

## Chưa đạt, chưa chứng minh

- **Vùng chạm luống ở các góc khác vẫn nhỏ.** Ở 412: 345° (tức −15°, trong tầm xoay của góc mặc định) còn 12 px; 240° còn 8 px; 60° 24 px; 195–225° 28–34 px; 270° 26 px. Ở các góc ấy một biển của chỗ làm trong khung đứng trên đầu luống, hoặc vùng của chuồng gà trùm lên; tôi chưa cho biển trong khung tránh cửa sổ của luống.
- Ở 1600 góc mở đầu, cửa sổ của luống trùng một phần với vùng của chuồng gà và chỗ đàn gà đứng: 5/9 cú chạm trên lưới mở khối chọn giống, 4 cú còn lại thuộc về chuồng hoặc gà. Vùng chạm của luống ở 1600 vốn rộng (5.808 px²) nên tôi không đổi gì thêm.
- **Chưa xem dáng dã ngoại** với «lòng váy»: công cụ không giữ được cô ở chỗ dã ngoại.
- Cối xay gió lúc chim sẻ làm tổ (cối đứng im) và bếp lúc đang nấu: câu chữ đã viết, chưa dựng tình huống để chụp.
- Tán cây che gà ở góc toàn đảo: chạm vào tán cây đúng chỗ gà đứng phía sau thì gà vẫn trả lời. Chỗ làm cũng không xét cây che, từ trước.
- Trên cảm ứng không có dấu báo trước rằng bốn thứ này chạm được (chuột thì có con trỏ bàn tay).
- Chưa đo Iris Xe. Trên GTX 1660, mức Thấp: 120–121 lượt vẽ cả trước lẫn sau; 4,0–4,2 ms mỗi khung trước, 4,2–4,5 ms sau, hai lần đo mỗi bên (`perf-low.json`). Không thêm vật liệu, lượt vẽ hay pass nào.
- Chưa thử bàn phím, trình đọc màn hình, `prefers-reduced-motion`, model VRoid tự nạp, điện thoại thật.

## Ghi chú vận hành

- Giữa phiên trình duyệt headless của tôi mất một lần (cổng 9387 từ chối kết nối); tôi mở lại với bản lưu cũ. Sau lần ngắt thứ hai, tiến trình cũ hóa ra còn sống; tôi kiểm đúng PID do phiên này mở rồi mới dừng và mở lại theo yêu cầu.
- `stage/` (120 file, 39 MB: khung gốc, `page-before.html`, `page-work.html`): dựng lại được, **đừng commit**.
- `tools/sit-lab.js` là bản thử lúc chọn hình và số, giữ làm hồ sơ; nó cần `stage/page-work.html`.

## File

- Sửa: `dao-coi-nuoc.html`.
- Mới (bằng chứng): `notes.md`, `numbers.json`, `pets.json`, `perf-low.json`, `smoke-after.json`, 5 tờ JPG, `u1i-regression/`.
- Mới (công cụ, `tools/`): `d1.py`, `d1_checks.py`, `page-chains.js`, `page-watch.js`, `hover.mjs`, `sit-lab.js`, `apply_d1.py`, `d1-edits.json`.
- Không đụng: `dao-tomori-*.js`, `dao-model-*.js` (giấy phép VRM nguyên), `design/`, `tools/orchestra/`, công cụ của C1i và U1i.

```
STATUS: PARTIAL
SUMMARY: Gấu váy khi ngồi duỗi chân ở bến bậc 2 trở lên nay phủ qua gối và nằm trên ống chân, hai chân hết đối xứng; vải và ủng không xuyên ván (0 đỉnh, theo dõi 24 giây). Gà, Nimbus, cối xay gió và bếp lò trả lời cú chạm; ở 412 khối chọn giống đứng cạnh luống có đầu chỉ, và vùng chạm luống ở góc mở đầu từ ô 18 px lên 44 px. PARTIAL vì vùng chạm luống ở vài góc khác vẫn nhỏ và dáng dã ngoại chưa xem được.
FILES CHANGED: dao-coi-nuoc.html - CSS .notice.at.seeds (thêm @media 440px); REST; fishPose (và chú thích trước FISH_SEAT); applyVRM; SEAT, fitSeat, fitSit; Signs.place, Signs.placeSays; Job (bedW, tipL, tipD, bedWin, bedFit, inBed, seedTip - mới; frame); Pet (mới); canvas click và pointermove; stepHens; stepPlaces; window.__dao (pet)
VERIFIED: check-page "0 failed"; smoke pass:true, 0 lỗi console (bản lưu mới); flow-test-r3 18/18 (1600) và 18/18 (412); hands_test 21/21 (1600 chuột) và 21/21 (412 ngón tay); tất cả trên trang sha256 19ec668c…62ca28
REQUESTS: design/ux/farm-ui.md §0.8 (bốn thứ đã có phản ứng), §0.13 (khối 264 px trên màn tới 440 px, đứng cạnh luống, đầu chỉ), thêm luật cửa sổ chạm của luống - tôi không được sửa design/
QUESTIONS: (1) «giường» = luống vườn bí, «cối xay» = cối xay gió: tôi đã làm theo cách hiểu này. (2) Có cho biển trong khung tránh cửa sổ của luống không (sẽ có khung hình một biển phải lánh)? (3) Gà đứng trên đất vườn bí trả lời thay luống khi chạm trúng gà: giữ hay để luống luôn thắng?
RISKS: dáng ngồi mới và gấu váy mới chưa qua người chấm mỹ thuật; fitSeat dựa vào tên khớp C1_Skirt_[LR]_Front_* và three-vrm 3.5.5; lòng váy cũng chạy ở dáng dã ngoại chưa xem; chưa đo Iris Xe; chưa thử điện thoại thật.
```
