# L4d / B10: cả khung ở mức Thấp về dưới 150 lượt vẽ, và mười P2 phải sửa code

Chỉ sửa `dao-coi-nuoc.html`: 838 720 → 869 423 byte (gzip 289 035 → 300 846). Không sửa file asset nào, không dùng Blender, không commit.
Số đo thô: `numbers-before.json`, `numbers-after.json`, `bench-interleaved.json`, `measures.json`, `lod-sweep.json`, `smoke.json`. Công cụ: `tools/` (xem `tools/README.md`).

Máy đo: máy phát triển (GTX 1660 SUPER, Blender đang mở ở nền trước), Chromium headless qua playtest (`PT_PORT=9380`, `PT_WEB=8766`), khung vẽ 1584×805.
Trang "trước" là bản ở HEAD (3ea25ea, đúng từng byte bản làm việc lúc bắt đầu vòng), mở trên cùng server, cùng bộ asset; bản sao tạm đã xoá.
Save bị xoá trước **mỗi** phiên đo. "save mới" = đảo vừa tạo; "dựng hết" = `tools/tiers.js`; "đủ bạn đảo" = dựng hết + `pals10.js` + `pals.js`; "góc mặc định" = máy quay lúc mở trang, 12h, trời quang.

## Kết quả chính: `perfReport(['low']).calls`, khung có vẽ lại bóng

| trạng thái | Thấp trước → sau | Cao trước → sau | tam giác cả khung ở Thấp |
|---|---|---|---|
| save mới | 125 → **77** | 183 → 122 | 365 512 → 333 836 |
| dựng hết | 197 → **122** | 270 → 174 | 401 345 → 369 856 |
| đủ bạn đảo | 199 → **126** | 273 → 182 | 409 162 → 377 449 |

Đích của brief (dựng hết, Thấp, góc mặc định, ≤ 150): **122**, dư 28.

Tách theo lệnh vẽ GL thật của một khung (`tools/calls.js`, đếm từng `drawElements/drawArrays`), dựng hết, Thấp:

\[ \underbrace{156}_{\text{cảnh}} + \underbrace{3}_{\text{cảnh, rỗng}} + \underbrace{35}_{\text{bóng}} + \underbrace{3}_{\text{bóng, rỗng}} + 1 = 198 \quad\longrightarrow\quad \underbrace{99}_{\text{cảnh}} + \underbrace{23}_{\text{bóng}} + 1 = 123 \]

"Rỗng" là lệnh vẽ 0 chỉ số: three vẫn phát lệnh GL và vẫn đếm vào `renderer.info`. Trước B10 có sáu lệnh như vậy mỗi khung (ba vật thế chỗ đổ bóng của mặt đất và nhà trong lượt cảnh, ba lớp viền của Tomori trong lượt bóng); nay không còn.
Khung không vẽ lại bóng (5 trong 6 khung ở 30 khung/giây): 160 → 100.

Các giờ và thời tiết khác (đủ bạn đảo, Thấp, góc mặc định, `tools/perfhour.js`):

| | 6h | 19h | 22h | mưa 6h | mưa 19h | mưa 22h |
|---|---|---|---|---|---|---|
| trước | 204 | 206 | 189 | 207 | 209 | 192 |
| sau | 129 | 133 | 124 | 129 | 134 | 126 |

Chạy 45 giây ở tốc độ 30× (một ngày rưỡi của đảo, đủ bạn đảo, Thấp, máy quay mặc định): trung bình 111 lượt vẽ mỗi khung, **khung cao nhất 157**. Tôi không bắt được khung đó là lúc nào
(vòng chạy có hạc thư, đêm phòng thủ, đổi giờ); ngoài nó mọi phép đo ở trên đều dưới 135.

## 20 owner, dựng hết, Thấp (lượt vẽ cảnh theo `drawReport`; bóng theo `tools/calls.js`)

| owner | cảnh trước → sau | bóng trước → sau | việc |
|---|---|---|---|
| `loadVRM` | 29 → 18 | 3 (+3 rỗng) → 3 | A |
| `loadProps` | 24 → 12 | 7 → 1 | F |
| `buildPerson` | 16 → 6 | 1 → 1 | B |
| `buildHouse` | 14 → 6 | 4 → 1 | C (qua F) |
| `buildTrees` | 11 → 6 | 5 → 5 | D (qua F) |
| `loadSmall` | 10 → 5 | 7 → 2 | F |
| `buildPlaces` | 7 → 5 | 0 | E, F |
| `buildMagic` | 6 → 4 | 0 | E |
| `loadUnder` | 4 → 3 | 1 → 1 | J |
| `loadPines` | 3 → 1 | 3 → 1 | I |
| `loadHouse` | 2 → 0 | 2 → 2 | F (thân + mái vào một lưới gập) |
| `buildZones`, `buildCreatures` | 2 → 1, 2 → 1 | 0 | E (rune ban ngày), F |
| `fold` (mới) | 0 → 7 | 0 → 4 | F |
| còn lại (13 owner) | 23 → 23 | 2 → 2 | |
| **cộng** | **153 → 98** | **35 → 23** | |

## Phần 1: đã làm gì

### F (và phần lớn của C, D): `Fold`, gập các vật đứng yên dùng chung vật liệu
Thay vì gộp tay từng khu, trang có một cơ chế chung (đối tượng `Fold`, gọi mỗi khung trước khi vẽ):
- **Nguồn** là mọi mesh trên đảo có một vật liệu, không instanced, không skinned, không có hook riêng (hoặc có `userData.fold` nói nó vẽ đoạn chỉ số nào), không nằm trong nhóm đồ trong nhà (`inner`) hay dưới gầm đảo (`userData.under`, vì `underCull` cũng dùng layer).
- Các nguồn **cùng một vật liệu**, cùng cờ nhận bóng và cùng bố cục attribute được chép, đã đặt vào hệ toạ độ của đảo, vào một lưới. Bộ đệm chỉ số của lưới đó ghi lại đúng đoạn mỗi nguồn đang vẽ
  (bậc và mức LOD của đạo cụ Blender là một đoạn chỉ số), rồi tới đoạn mỗi nguồn sẽ vẽ vào bản đồ bóng. Nguồn đã gập rời khỏi layer của máy quay (`layers.mask = 0`) nên không được vẽ, không bị xét;
  nó vẫn ở nguyên trong cây cảnh, nên mọi thứ bật/tắt, đổi bậc, đổi LOD, `casterSweep` vẫn chạy như cũ và `Fold` thấy thay đổi ở khung kế tiếp.
- Nguồn **đang chuyển động** (nhóm bậc đang co giãn trong hoạt cảnh reveal, mái nhà đang nhấc, bánh xe, cánh quạt, xích đu, bẫy ruồi) được vẽ riêng như cũ cho tới khi nó nằm yên lại đúng chỗ đã chép
  (sai dưới \(10^{-5}\) đơn vị); đứng yên ở chỗ mới 45 khung thì chỗ mới được chép lại. Lưới có điểm thay đổi mỗi khung (vải bay) bị loại sau 4 lần.
- Không tạo vật liệu hay chương trình shader nào: lưới gập dùng chính vật liệu của nguồn, nên tuyết, đèn, màu theo giờ đi theo.
- Cầu: thân cầu gập cùng các vật trên trim sheet; mái cầu cũng gập khi nó đặc (máy quay xa hơn 6,5), và mesh cầu chỉ tự vẽ phần mái lúc mái đang mờ dần.

Ở trạng thái dựng hết có 115 nguồn, 7–8 lưới gập: trim sheet của đạo cụ và công trình nhỏ (14 nguồn, 5 522 tam giác), thân + mái nhà (2), vật liệu màu đỉnh `plainMat` (3), đá (2), gỗ `woodMat` (6), sắt (3), kính (3) và hai tấm trong suốt bậc 2.
Hình không đổi theo cách dựng: cùng đỉnh, cùng vật liệu. Đã kiểm bằng cặp ảnh bật/tắt `Fold` trong cùng một trang, trang đứng yên (`tools/still.js`): chỗ khác nhau chỉ là vật đang động (cánh quạt, cá, gà, Tomori).

Chi phí của chính nó (dựng hết, `measures.json`): `Fold.step` 0,07 ms mỗi khung; quét cây cảnh 0,22 ms mỗi 90 khung; ghi lại chỉ số của cả 8 lưới 0,21 ms (chỉ khi có nguồn đổi);
**chép lại đỉnh của cả 8 lưới 27,5 ms** (243 440 đỉnh, vì mỗi nguồn mang đủ ba mức LOD). Việc chép xảy ra khi một nguồn hay một hình mới xuất hiện lần đầu: 22 lần trong vài giây đầu lúc các file asset về lần lượt,
rồi mỗi lần mua một bậc mới hoặc nhà đổi LOD lần đầu (riêng lưới trim sheet khoảng 13 ms). Bộ nhớ: thêm một bản chép 243 nghìn đỉnh và 750 nghìn chỉ số (khoảng 10 MB cả CPU lẫn GPU).

### A. Viền của Tomori (`loadVRM`, `vrmLod`, `OUTLINE_PX`)
- Viền MToon là lớp vỏ rộng 0,00095 đơn vị (đo: `outlineWidthFactor` × tỉ lệ model). `vrmLod` tắt 11 vật liệu viền khi bề rộng trên màn hình dưới 0,07 điểm ảnh và bật lại khi trên 0,085
  (khung 805: tắt từ 17,6 đơn vị ở Thấp, 23,6 ở Cao; khung 1080: 24 và 32). Model người chơi tự nạp có viền đo theo màn hình thì không bao giờ tắt.
- Chọn ngưỡng bằng đo, không bằng mắt: ở 14, 18, 22, 26, 30 đơn vị, số điểm ảnh khác nhau giữa viền bật và viền tắt (199, 174, 100, 99, 70 ở Thấp) ngang với số khác nhau giữa hai khung liên tiếp cùng trạng thái
  (201, 141, 93, 104, 64). Bảng đủ trong `measures.json`; ảnh `outline-on-off-14-22-30.png`.
- Lượt bóng không còn phát lệnh rỗng cho viền: vật liệu viền bị tắt ngay khi phần thân của mesh đi vào bản đồ bóng (danh sách vẽ của cảnh đã lập trước đó nên cảnh vẫn vẽ viền), `vrmLod` bật lại ở khung sau.
- Việc H (lông mày, mi, viền mắt ở xa) **không làm**: không cần để đạt đích, và brief cho bỏ.

### B. Đồ Tomori mặc (`buildPerson`: `wearM`, `wearFold`; `Seas.season`; hook `marks`)
- Mũ: vành + chóp nỉ, đai, nhánh oải hương (3 cuống, 15 bông) và miếng vá thành **một** mesh; miếng vá nằm cuối bộ đệm nên cấp 5 trở lên chỉ rút ngắn `drawRange`. 5 → 1.
- Thân áo: hai mảnh vải, dây, khoá bạc, túi da, nhánh thảo mộc thành một mesh; tạp dề giữ riêng (có texture). 8 → 2. Hai váy (hình động) giữ nguyên.
- Một vật liệu mới `wearM` (một chương trình, biên dịch lúc mở trang): mỗi đỉnh mang màu, màu tuyết vải + độ mạnh, độ nhám và độ kim loại, nên nỉ, vải, da, dây và bạc chung một lượt vẽ mà vẫn giữ vân dệt (chỉ vải có uv) và ánh kim của khoá.
- Màu áo theo mùa: `Seas.season` gọi `P_.dress()` tô lại đoạn đỉnh của mảnh áo (đã kiểm: thu `(0,102; 0,136; 0,249)`, đông `(0,19; 0,058; 0,096)`, trùng `robeMat`).
- Lượt bóng chỉ vẽ phần nỉ/vải ở đầu bộ đệm như trước (1 008 tam giác cho mũ).

### C. Phần nhà còn lẻ (`buildHouse`)
Qua `Fold`: ba tấm kính thành một, hai tấm trong suốt bậc 2 thành một, các thanh sắt thành một, phần gỗ và màu đỉnh nhập vào lưới gập chung với đồng cỏ. 14 → 6 (bóng 4 → 1).
**Chưa làm** phần "đưa phần còn lại vào atlas": còn 6 mesh nhỏ, mỗi cái một vật liệu riêng (ô cửa tháp, khung tối, mái tím, một tấm có texture, một thanh sắt không nhận bóng, một thanh sắt bậc 2).

### D. Cây non của đồng cỏ (`buildTrees`)
Qua `Fold`: gốc cây, thân cây non, thân cây trẻ vào lưới gỗ; hai dải hoa vào lưới màu đỉnh. Còn 2 lượt là hai cụm tán instanced (vật liệu lá). 7 → 2, đúng con số đề xuất.
Hoạt cảnh mọc lên **không phải viết lại**: nhóm bậc đang co giãn tự được vẽ riêng (`compare-reveal-meadow-high.jpg`, `compare-reveal-garden-high.jpg`).

### E. Phép và ánh đèn
- Sáu quầng sáng của `buildMagic` (đầu đũa, đốm sáng đi theo Tomori, rìu, ba nến) và quầng của reveal thành **thẻ của lượt `air`** (loại 5,25: đúng độ rơi sáng của sprite cũ); sprite vẫn là vật trang điều khiển, chỉ không tự vẽ nữa.
- Điểm sáng đèn lối đi và rune vòng đá không được vẽ khi độ mờ gần 0 (ban ngày): `material.visible`.
- `Magic.pts` (hạt phép) **giữ nguyên một lượt**: đốm sáng đi theo Tomori rắc hạt liên tục nên gần như lúc nào cũng có hạt sống.
- Khác trước: quầng sáng nay không bị pha màu sương (sprite cũ cộng thêm màu sương vào quầng); thứ tự vẽ là của `air` (3) thay cho 6.

### I. Thông (`loadPines`): ba hình instanced thành một mesh
Sáu cây được đặt sẵn vào một lưới theo từng mức LOD. Shader lấy toạ độ trong thân cây (`aOwn`, cho vệt kim chạy dọc cành) và hướng đung đưa của từng cây (`aSway`) từ attribute thay cho ma trận instance. 3 → 1, bóng 3 → 1.

### J. Tinh thể đáy đảo (`loadUnder`, `stepDepths`, hook `deep`)
Hai nhóm (tím, lục lam) thành một instanced mesh: màu và màu phát sáng theo instance, hai nhịp đập vẫn riêng (`uGemK`). Loại thứ hai nằm cuối nên bậc 2 chỉ nối dài `count`. 2 → 1.
Mất: hoạt cảnh co giãn 0,9 → 1 của riêng nhóm tinh thể lục lam khi mở bậc 2 của lòng đảo (nó từng là một dải GrowArt).

### Ngoài danh sách (nhỏ, cùng mục đích)
- **Layer 1 chỉ dành cho bản đồ bóng** (`buildTerrain`, chỗ tạo `sun`, `frame`): máy quay nhận layer 1 đúng lúc lượt bóng bắt đầu (`sun.shadow.updateMatrices`) và bỏ lại sau khi vẽ, nên ba vật thế chỗ đổ bóng không còn phát lệnh rỗng trong lượt cảnh.
- Dải lát lối đi ẩn hẳn khi chưa có đoạn nào (save mới): bớt một lệnh rỗng.

### Không làm
G (`BatchedMesh`) theo brief. H như trên.

## Phần 2: mười P2

| # | việc | làm gì | bằng chứng |
|---|---|---|---|
| 1 | ba trụ rune | trụ thứ \(i\) quay \(i \times 120^\circ\) (`Def.draw`) | `compare-pillars-trio.jpg` |
| 2 | phiên bản asset | `ASSET_V = 'b10'`, `loadScript` gắn `?v=` cho mọi `dao-*.js` (13 file, kể cả ba file model, không sửa nội dung) | danh sách `script.src` đọc từ trang: cả 13 có `?v=b10` |
| 3 | tuyết trên nón tháp | `addSnow`: trong bán kính nón và trên chân nón, ngưỡng độ dốc hạ từ 0,5–0,85 xuống 0,2–0,5 (`U.tower.w` = chân nón) | `compare-max-tower-top-winter-high.jpg`, `compare-max-default-winter-high.jpg` |
| 4 | mây sau chóp tháp | `Spire`: mây trôi ngang đường ngắm từ góc mở trang tới chóp thì nâng lên cho chân mây nằm trên trăng lưỡi liềm 0,9 đơn vị; chỉ khi có tháp (nhà bậc 3 trở lên) | `compare-spire-cloud-high.jpg`, mọi `compare-*-default-*` |
| 5 | đảo xa ban đêm | shader thẻ đảo xa: ban đêm thân đảo sáng hơn trời một nấc, mép hướng lên có viền lạnh mảnh | `compare-far-isles-22h-high.jpg`, `compare-max-wide-22h-high.jpg` |
| 6 | koi | hai con lại gần dưới 0,42 thì đẩy nhau ra (giữ trong ao), hướng bơi xoay từ từ | `compare-koi-high.jpg`; số ở dưới |
| 7 | salamander | lửa càng to, da càng nhận ít ánh đèn lò (`Crit.salSkin.mat.color`), độ phát sáng 1,6 → 1,15 | `compare-salamander-high.jpg` |
| 8 | đèn lồng suối | giấy đèn được tô màu giấy ấm lúc nạp (`loadProps`); vật liệu trim sheet coi kính có màu đỉnh ấm là giấy: ban ngày màu giấy, nhám; ban đêm vẫn sáng | `compare-stream-lanterns-high.jpg` |
| 9 | lá, vụn gỗ trong bóng nhà | `Air.shaded`: tia từ thẻ về phía mặt trời cắt hộp nhà hoặc trụ tháp thì thẻ chỉ còn ánh trời (`Air.dark`); 130 phép thử mỗi khung tốn 0,025 ms | `compare-leaf-shade-high.jpg` |
| 10 | LOD nhảy cấp | trễ ±1,5 → ±3 (`LOD_SLACK`); mỗi đạo cụ/công trình có ngưỡng riêng (xa thêm tới 5 và 9 đơn vị); nhà, lối đi, thông cũng nới trễ | `lod-sweep.json` |

Số của mục 4: mô hình tính trước (Python) cho thấy trên cả vòng trôi, mây số 2 (đám nằm ngay trên tháp lúc mở trang) cần nâng nhiều nhất 2,7 đơn vị, các đám khác dưới 0,85; lúc mở trang chỉ đám số 2 bị nâng (2,0).
Số của mục 6 (`measures.json`, 8 con, 30 giây): khoảng cách gần nhất giữa hai con 0,006 → 0,185; số khung có hai con cách nhau dưới 0,18 (thân cá dài 0,35): 82,7 % → 0 %.
Đổi lại cá đổi bên rẽ 0,57 lần mỗi con mỗi giây (trước 0,01): chúng lượn quanh nhau thay vì bơi đường cong đều.
Số của mục 10: khi zoom từ 20 ra 90 đơn vị theo bước 0,5, số vật đổi LOD trong cùng một bước nhiều nhất là 16 → 5 (zoom vào: 15 → 5). Ngưỡng chỉ dời ra xa, nên không chỗ nào thô hơn trước; ở góc mặc định (57) không vật nào đổi mức.
**Không** làm chuyển mờ (dither) giữa hai mức: với đạo cụ đã gập thì phải vẽ cả hai mức và thêm một biến thể shader có `discard` cho mọi vật trên trim sheet.

## benchMs: không đo được khác biệt trên máy này
Ba vòng xen kẽ, dựng hết, góc mặc định, trung vị của bảy lần `bench(40)` (`bench-interleaved.json`):

| vòng | Thấp trước | Thấp sau | Cao trước | Cao sau |
|---|---|---|---|---|
| 1 | 6,09 ms | 6,14 ms | 7,03 ms | 7,58 ms |
| 2 | 7,50 ms | 5,59 ms | 9,08 ms | 7,70 ms |
| 3 | 8,36 ms | 7,22 ms | 10,54 ms | 10,76 ms |

Độ lệch giữa các vòng (máy đang chạy Blender) lớn hơn mọi khác biệt trước/sau. Lợi ích của vòng này là số lệnh vẽ phía CPU, thứ skill `web-lowend-perf` ước khoảng 10 µs mỗi lượt trên laptop:
\( 75 \times 10\ \mu\text{s} \approx 0{,}75\ \text{ms} \) mỗi khung có vẽ bóng nếu ước lượng đó đúng. **Tôi không có số đo trên Iris Xe.**

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `ok script 1 (817961 bytes)`, `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối, đảo mới: `pass: true`, `fail: []`; console không lỗi.
- `window.__log` (lỗi và cảnh báo console) rỗng sau mọi phiên chụp và đo, ở cả Thấp và Cao.
- Đổi động: reveal vườn và đồng cỏ, nhấc mái rồi hạ mái, đổi Thấp ↔ Cao, sang đông, 22h, chạy 30× một ngày rưỡi: không lỗi; `Fold` không chép lại liên tục (1 lần chép trong 45 giây chạy 30×).
- Miếng vá mũ: cấp 5 thì `drawRange` dừng trước miếng vá và ruy băng hiện; cấp 9 thêm lông vũ; trả về cấp 1 thì đủ lại.
- Ảnh: 51 tờ `compare-*.jpg` (trước | sau): góc mặc định và góc rộng ở Thấp và Cao cho ba trạng thái; 22h Thấp và Cao; mùa đông; 12 cận cảnh khu ở Cao, 6 ở Thấp; thông, đáy đảo, mái cầu đang mờ; Tomori cận cảnh
  sáu góc ở Cao và Thấp; hai hoạt cảnh reveal; và từng mục của phần 2.

## Chưa kiểm được
- **Chuyển động.** Mọi bằng chứng là ảnh tĩnh và số. Chưa xem video: koi lượn, mây nâng lên khi trôi ngang tháp, LOD đổi lúc zoom, viền Tomori bật/tắt quanh ngưỡng, lá đổi sáng ở mép bóng.
- Máy yếu thật (Iris Xe). Mức Vừa và Tối đa (chỉ đo Thấp và Cao). Xuân, hạ; ảnh lúc đang mưa hay tuyết rơi (chỉ đo số lượt vẽ lúc mưa).
- Trong nhà: chỉ xem lò sưởi lúc nhấc mái. Đồ trong nhà không được gập (cố ý), nên số lượt vẽ khi nhấc mái gần như không đổi; tôi không đo.
- Model VRM người chơi tự nạp, và hình nhân dựng sẵn khi không nạp được VRM: `wearFold` chạy cho cả hai nhưng tôi chỉ xem Tomori gốc.
- Màn hình dọc (`startDist = 118`): `Spire` dùng đúng hằng đó nhưng chưa chụp.
- Khung 157 lượt vẽ trong vòng chạy 30×: chưa biết là sự kiện nào.
