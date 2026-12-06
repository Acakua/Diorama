# C1i · đưa Tomori C1 vào trang, ba P2/P3 còn lại, và màn bạc ngược nắng

Phiên Vector (Fable). Chỉ sửa `dao-coi-nuoc.html`. Không commit, không tự chấm mỹ thuật. Không mở Blender, không mở cửa sổ nào:
mọi ảnh chụp bằng Chrome headless (`--headless=new`, `PT_PORT=9383`, `PT_WEB=8783`, 1600 × 900, GTX 1660 SUPER qua ANGLE D3D11).
Trình duyệt và server thử do phiên này mở đã được dừng bằng `playtest.mjs stop`.

Trang sau khi sửa: sha256 `b98eaad954c6fec5619fb1db0f81071c89fec3c1cc9433b34ec6ef5904de671f` (+89 / −23 dòng so với `dd34c83`).
Mọi số đo nằm trong `numbers.json`.

## Kết quả kiểm bắt buộc (trên đúng trang có mã băm trên)

| Phép kiểm | Kết quả | File |
|---|---|---|
| `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` | `0 failed` | — |
| `tools/orchestra/smoke-page.js`, bản lưu mới | `pass: true`, 0 lỗi console | `smoke-after.json` |
| `flow-test-r3.js` của U1i | 18/18 ở 1600, 18/18 ở 412 | `u1i-regression/flow-test-*.json` |
| `hands_test.py` của U1i (chuột và ngón tay thật qua CDP) | 21/21 ở 1600 chuột, 21/21 ở 412 ngón tay | `u1i-regression/hands-test-*.json`, 28 khung trong `u1i-regression/shots/` |

Công cụ của U1i dùng nguyên, không sửa: `tools/c1i.py` chỉ trỏ `run()`/`pt()`/`BASE_URL` của chúng sang cổng 9383/8783.

## Việc 1 · Tomori C1 trong trang

### Nhập theo `prototypes/c1-tomori/code-notes.md`

- Cả **11 chuỗi cũ** trong `PATCHES` của `make_page.py` vẫn khớp **đúng một lần** trên trang sau U1i; đã áp nguyên văn cả 11.
  Đã đọc lại ngữ cảnh từng chỗ: `stepAgent` nay có thêm bước chạy nhanh 1,9× khi được gọi, `over` và `air` vẫn còn đúng nghĩa.
- **Ba chỗ mã mới của U1i phải chuyển ý** (chúng đọc `AG.y`, viết khi Tomori còn đứng yên trong cảnh; nay gốc cô nổi theo đảo và theo đế ủng):
  `Job.hello` (tờ giấy trên đầu và chùm sáng) và `Job.tomAt` (vùng bấm/kéo Tomori, đầu dây khi kéo) nay đọc `P_.root.position.y`.
- `ASSET_V`: `'u1i-a1e'` → `'c1i'`.
- **Giấy phép VRM nguyên vẹn.** Không đụng `dao-tomori-*.js` hay `dao-model-*.js` (git không báo thay đổi). Đã giải mã cả hai model và so khối
  `VRMC_vrm.meta`: giống nhau từng trường (pixiv Inc., `licenseUrl` vrm.dev/licenses/1.0, `otherLicenseUrl` của VRoid AvatarSample). Không có chữ CC0 ở đâu.
  Trang không còn nạp `dao-model-*.js`; ba file đó để nguyên trong repo.
- Thêm một móc QA nhỏ: `__dao.dbg.post` = `{final, shafts}` (lượt hậu kỳ cuối và lượt tia nắng), để lần sau đo lóe không cần bản sao trang.

### Kiểm trong game

| Điều kiểm | Thấy gì | Bằng chứng |
|---|---|---|
| Bấm vào Tomori | Chuột thật: tờ «Tomori · Đang ở lại đống củi…» đứng trên mũ; không đổi gì khác | `tomori-hands-near.jpg`, hands-test E1 |
| Kéo Tomori thả vào chỗ làm | Cô ở lại bến câu, cờ cắm đúng chỗ, góc nhìn không xoay | hands-test E2–E4 (cả chuột lẫn ngón tay), `u1i-regression/shots/*-e2-carried.jpg` |
| Đi làm theo lệnh gọi | Bấm biển chuồng gà: cô chạy tới (1,9×), trứng vào kho «+4 trứng» | `tomori-hands-near.jpg`, hands-test A1–A7, B1–B3 |
| Đế ủng khi chạy theo lệnh | Đo 60 bước liên tiếp từ đống củi ra bến: đế thấp nhất −0,017 … +0,009 so với mặt được vẽ | `numbers.json` → `solesWalk…` |
| Ngủ | 23:30: `anim.tucked` bật, váy (cả hai bản) ẩn, mũ cất, hai chỏm tóc tai hiện lại | `tomori-day.jpg` ô cuối, `numbers.json` → `sleepState` |
| Bốn mùa | Atlas đổi đúng góc phần tư; mùa đông có thêm lớp `C1_Winter` | `tomori-seasons.jpg` |
| Cao / Thấp | Cùng tư thế ở hai mức; ở góc mở đầu mức Thấp trang vẽ 141 lượt (trần 150) | `tomori-seasons.jpg`, `tomori-near-far.jpg`, `after/tomori-opening-*.jpg` |
| Gần / xa | 3, 8, 16, 30 đơn vị và góc mở đầu 57, 67 | `tomori-near-far.jpg` |
| Một ngày | Quỳ nhặt trứng, bổ củi, tập phép, câu cá, cưỡi chổi (không cộng nhịp nổi khi bay), ngồi ghế, ăn tối trong nhà (mũ cất), ngủ | `tomori-day.jpg` |
| Bản lưu mới hoàn toàn | Cấp 1: mũ vá, chưa có dải và lông; chưa có nhà nên ngủ trong lều | `tomori-fresh-save.jpg` |

**Sửa thêm một chỗ của `treadPlant` (C1):** nó so mỗi điểm đế với mặt đất *dưới giữa người*. Trên lối dốc từ đống củi ra bến, chân trụ vì thế chìm tới 0,037–0,042
(đo cả khi chạy theo lệnh lẫn khi tự đi, nên không phải do bước nhanh của U1i). Nay mỗi điểm đế so với `hAt` dưới chính nó: khi chạy −0,017 … +0,009;
khi tự đi 99/114 bước đúng 0,000, và một bước −0,057 là mũi ủng lướt qua một món đồ ở sân (`buildYard`), không phải đất.
Đứng yên (tập phép, bổ củi, tưới, cho gà ăn): −0,002 … +0,004.

## P2 · vải xuyên bến khi ngồi

**Nguyên nhân, đo được chứ không đoán:**

1. Sáu chuỗi lò xo của váy treo vào **đùi**. Khi đùi nằm ngang, gốc chuỗi quay theo: gốc trước dựng cao 17 cm trên đùi (yếm phồng), gốc sau nằm 13 cm dưới đùi, tức trong lòng tấm ván.
2. Mã lò xo của three-vrm đọc bán kính va chạm theo **đơn vị thế giới**, trong khi cô được vẽ ở 0,74 cỡ model: các cầu ở chân to hơn chân thật 35 %.
3. **Từ bến bậc 2 mặt bến dài thêm 0,9 đơn vị qua chỗ cô ngồi**, nhưng tư thế câu vẫn là «buông chân qua mép»: hai ống chân và ủng đâm xuyên ván (ở bản thử C1: 594 đỉnh ủng/thân dưới ván, 172 trong ván). Áo choàng cũ che mất chuyện này.
   Ở bến bậc 1 cô ngồi lùi sau mép 9 cm nên bắp chân cũng cắt tấm ván cuối.

**Đã sửa trong trang (không nâng cả người):**

- `fitSeat` / `fitSit`: đặt một «móc treo» giữa đùi và gốc bốn chuỗi trước, sau. Khi ngồi (trọng số lấy từ góc đùi) gốc trước hạ xuống mặt đùi, gốc sau ở lại sau hông và chuỗi sau thôi va chân;
  các cầu ở chân về đúng cỡ; và chỗ ngồi thành một khối vải không vào được: mọi thứ thấp hơn mặt dưới đùi (không thấp hơn sàn cô đang ở) và ở sau khoeo chân. Trước mép đó gấu được rủ.
  **Đứng và đi: trọng số bằng 0, không khác gì model đã được chấm.**
- Câu cá: ở bến bậc 1 chỗ ngồi dịch ra 0,15 (`FISH_SEAT`) để đầu gối qua mép. Từ bậc 2, `fishPose` cho cô **ngồi duỗi chân dọc ván** (hông 0,07, gối gần thẳng), phao và giỏ giữ nguyên chỗ.
  Bàn chân không còn gập ngược quá 0,35 rad khi chân duỗi thẳng (`applyVRM`).

**Số đo đỉnh vải so với mặt bến được vẽ** (`tools/page-cloth.js`; mặt ván được vẽ ở 0,68, đo bằng `tools/page-deck.js`):

| | Váy dưới ván / trong ván | Ủng và thân dưới ván / trong ván |
|---|---|---|
| Trước, bến bậc 4 (bản thử C1 đợt 4) | 214 / 47 | 594 / 172 |
| Sau, bến bậc 4 | **0 / 0** | **0 / 0** |
| Trước, bến bậc 1 | 214 / 47 | 380 / 177 |
| Sau, bến bậc 1 | **0 / 2** (sâu nhất 1,5 cm) | **0 / 0** |

Ảnh: `compare-sit-dock.jpg` (bên hông, chính diện, từ trên; hai bậc bến), `compare-sit-bench.jpg` (ghế 18:30: yếm nằm trên đùi, váy rủ trước mép ghế).
«Trước» là `prototypes/c1-tomori/page.html`, tức đúng bản Astra đã xem.

## P2 · bàn tay giao vành mũ khi giật mình

Tư thế giật mình của `practice` đưa hai tay thẳng lên (`lsx −2,5`). Đo trên mũ được vẽ (`tools/page-brim.js`: mặt phẳng và bán kính mép vành, đường khuỷu–cổ tay–đầu ngón):
ở đỉnh động tác hai cẳng tay cắt mặt vành cách trục mũ 0,26 và 0,28, trong khi mép vành ở 0,34 — xuyên vành 6 đến 8,5 cm.

Sửa: `lsx −2,0`, `lsz ±0,6`, `le −0,15` — hai tay hất lên và sang hai bên, cổ tay ở **ngoài mép vành** (đầu ngón cách trục 0,49), thấp hơn mặt vành 10–14 cm.
Lúc nâng, ở đỉnh và lúc hạ đều «không xuyên». Độ ngả mũ, vành mũ và tay xắn không đổi.
Ảnh ba pha × hai góc (30° và 115° từ sau–phải): `compare-startle.jpg`.

## P3 · ngưỡng đổi bản gần/xa — đã đo, **chưa sửa**

Một lượt tiến rồi lùi từ sau–phải, mức Cao 1600 × 900: tiến vào thì đổi sang bản gần giữa **22 và 21** đơn vị, lùi ra thì đổi sang bản xa giữa **25 và 26**
(đúng hai ngưỡng viền 0,085 / 0,07 px). Ở mức Thấp buffer nhỏ hơn nên cùng ngưỡng rơi vào khoảng 16 và 19 đơn vị.
Tại 22 đơn vị cô cao 76 px; đổi bản trong cùng một khung giữ yên làm đổi khoảng 800 px (> 24/255), trong đó chừng 500 px là nhiễu của chính cảnh (khói, lá) khi vẽ lại cùng một bản.
Phần thấy được bằng mắt: váy từ kẻ ô sáng gấu thành tím trơn sẫm hơn, cánh yếm phải hiện ra. `tomori-lod-switch.jpg`.

Không đổi ngưỡng: chỗ lệch là ở hình và màu của hai bản (atlas `FAR_SKIRT_DEEP`, đáy vạt), tức việc của asset C1 — cần `paint_atlas.py`/Blender, ngoài phạm vi phiên này, và bản xa vừa được chấm đạt ở 57/67.

## Việc 2 · màn sáng bạc ngược nắng

**Nguyên nhân** (đúng như ghi chú A1e): `finalQ.fragmentShader` cộng quầng lóe theo khoảng cách tới `sunUv` lên **mọi** điểm ảnh, kể cả đá ngay trước máy.

**Sửa:** quầng lóe là ánh sáng tán trong không khí giữa mắt và vật. Lượt cuối nay đọc độ sâu của cảnh (`dTex`, một lần lấy mẫu) và dựng lại vị trí điểm ảnh từ tia nhìn;
điểm nằm trong «bầu không khí của đảo» (cầu bán kính 20 quanh một điểm 4 đơn vị dưới bãi cỏ, tan hết ở 36) chỉ nhận `flareFg = 0,25` quầng lóe; trời, mây và đảo xa nhận đủ như cũ.
**Không hạ mặt trời, không đụng AO, đá, tinh thể hay atlas.** Tia nắng (shafts) giữ nguyên. Khi không có lóe (đêm, mặt trời sau lưng) cả khối tính lóe được bỏ qua.

**Luma hiển thị trung bình (0–255), mùa thu, trời quang, góc gầm xa của A1e:**

| | Sườn trái (vùng A1e) trước → sau | Ô trời trước → sau | Tắt hẳn lóe (đối chứng) |
|---|---|---|---|
| Thấp 12h | 106,1 → **60,2** | 190,6 → 190,6 | 39,6 |
| Cao 12h | 106,6 → **61,1** | 190,8 → 190,8 | 39,2 |

- Cùng buffer của trang mới, đặt `flareFg = 1` cho lại 106,08 / 106,65: công thức cũ được giữ nguyên, chỉ thêm hệ số.
- **Tia nắng ở Cao, tách riêng** (`shN = 0` trên cùng buffer): sườn trái 61,12 → 59,91, trời 190,84 → 190,63. Tia nắng đóng góp khoảng 1/255 ở góc này; màn bạc là do quầng lóe.
- Mép cây và mép cỏ ở cỡ điểm ảnh gốc không có viền lạ: `compare-flare-under-*-crop.jpg`.

Ảnh: `compare-flare-under-low-12h.jpg`, `compare-flare-under-high-12h.jpg`, khung gốc trong `before/` và `after/`.

**Hệ quả ở giờ khác (cần Astra xem, tôi không chấm):** mọi góc nhìn về phía mặt trời đều bớt lớp sương sáng trên đảo. Bình minh 06:36 ở góc mở đầu: giữa đảo 72,8 → 56,0;
hoàng hôn 17:36 nhìn từ sau đảo: 85,2 → 73,6 (Thấp), 84,0 → 72,0 (Cao); trời giữ nguyên. `compare-flare-dawn-dusk.jpg`.
Muốn giữ nhiều sương ấm hơn trên đảo thì tăng một con số: `flareFg` (0,25; đã thử 0,15 / 0,2 / 0,3 và một biến thể theo độ sáng, biến thể ấy làm tán cây bạc màu nên bỏ).

**Chi phí:** không thêm lượt vẽ, render target hay vật liệu; thêm một lần lấy mẫu độ sâu ở lượt cuối. Trên GTX 1660 lượt cuối đo 0,13 → 0,13–0,17 ms (Thấp), 0,09–0,12 → 0,10–0,12 ms (Cao) — trong nhiễu của phép đo.
Số lượt vẽ ở góc này: Thấp 142 → 138, Cao 199 → 191 (model mới ít lượt hơn). **Chưa đo trên Iris Xe.**

## Đường tắt đã dùng và điều chúng không chứng minh

- Giờ, mùa, thời tiết, mức chất lượng và bậc công trình đặt qua `__dao` (`page-setup.js`, `page-save.js` của C1; kịch bản «hud» của U1i). Bản lưu là bản bơm, không phải của người chơi thật.
- Các ảnh tư thế chụp khi trang bị giữ yên (`perf.drive`). Trang coi một phút không vẽ là «đi vắng» và tự dời đồng hồ; các lượt chạy báo cho trang là vừa được nhìn (`away.seen`) trước mỗi bước.
- Lóe: so trước/sau bằng hai trang ở cùng góc và giờ, cộng một đối chứng vẽ lại riêng lượt cuối trên cùng buffer. Chỉ mùa thu, trời quang; chưa xem mưa, sương, tuyết, đêm trăng.
- «Ngón tay» là sự kiện chạm của CDP trong trình duyệt headless, không phải tay trên điện thoại.
- Chưa thử: model VRoid người chơi tự nạp (đường này `fitOutfit` trả `null`, mã ghế không chạy); ghế trong nhà chỉ xem ở bữa tối; bàn trà ngoài hiên bị cột che ở mọi góc đã chụp.
- Không đo thời gian khung trên Iris Xe cho cả `fitSit` (24 khớp × một phép so) lẫn lượt cuối.

## File

- Sửa: `dao-coi-nuoc.html`.
- Mới (bằng chứng): `notes.md`, `numbers.json`, `smoke-after.json`, 14 tờ JPG, `before/` (5), `after/` (9), `u1i-regression/`.
- Mới (công cụ, `tools/`): `c1i.py`, `flare-view.js`, `flare-probe.js`, `flare-restore.js`, `page-cloth.js`, `page-deck.js`, `page-brim.js`, `page-lod.js`;
  `flare-variant.js` và `sit-variant.js` là bản thử lúc chọn số, giữ làm hồ sơ.
- `stage/` (khoảng 120 MB khung PNG và `page-before.html`): dựng lại được, **đừng commit**.

```
STATUS: PARTIAL
SUMMARY: Tomori C1 đã vào trang (11 chỗ thay khớp nguyên văn, ba chỗ mã U1i chuyển sang gốc được vẽ, ASSET_V mới, khối giấy phép VRM giữ nguyên). Hai P2 đã sửa và đo: vải/chân không còn xuyên bến khi ngồi, tay không còn xuyên vành mũ khi giật mình. Màn bạc ngược nắng giảm từ 106 xuống 60/255 ở sườn trái (Thấp và Cao) mà trời giữ nguyên. P3 ngưỡng LOD mới đo, chưa sửa.
FILES CHANGED: dao-coi-nuoc.html - loadBundled, ASSET_V, fitOutfit/fitShow (mới), SEAT/fitSeat/fitSit (mới), loadVRM, unloadVRM, vrmLod, Tread/treadAt/treadPlant (mới), applyVRM, stepAgent, GrowArt.hooks.marks (V.lv), ACT.fish, ACT.practice, FISH_SEAT/fishPose, Job.hello, Job.tomAt, finalQ (uniform, vertexShader, fragmentShader), frame (uniform của lóe), buildWeather (dbg.post)
VERIFIED: check-page "0 failed"; smoke pass:true, 0 lỗi console; flow-test-r3 18/18 (1600) và 18/18 (412); hands_test 21/21 (1600 chuột) và 21/21 (412 ngón tay); tất cả trên trang sha256 b98eaad9…e671f
REQUESTS: không
QUESTIONS: (1) Từ bến bậc 2 Tomori ngồi duỗi chân dọc ván thay vì buông chân xuyên ván - tôi đã chọn vậy vì phao và giỏ giữ nguyên chỗ; phương án khác là dời chỗ ngồi ra đầu bến dài, cần nới groundAt. (2) flareFg = 0,25: bình minh/hoàng hôn trên đảo bớt sương ấm; cần người chấm quyết giữ hay nâng. (3) Bước đổi bản gần/xa ở 21-26 đơn vị cần sửa ở asset C1 (màu váy xa, đáy vạt), không ở trang.
RISKS: chưa đo trên Iris Xe; fitSeat dựa vào tên nhóm va chạm C1_Leg_* và khớp C1_Skirt_* của model và vào three-vrm 3.5.5 (importmap đã ghim); chưa thử model VRoid tự nạp và thời tiết khác trời quang; dáng ngồi mới ở bến và tư thế giật mình mới chưa qua người chấm mỹ thuật.
```
