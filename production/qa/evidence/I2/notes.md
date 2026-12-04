# I2 — bằng chứng: bản tin sáng, mảnh tinh thể ở mép đảo, tháp sứt (2026-12-04)

Brief: `production/briefs/I2-I3-gameplay.md`. Người làm và người kiểm: Vector, trong worktree `diorama-gameplay` (nhánh `gameplay-i2`),
server cổng 8790, trình duyệt thử cổng 9395. Máy thử: Chrome không giao diện 1600×900, ANGLE D3D11 trên GTX 1660 SUPER.

## Luật mới (bốn điều tới tay người chơi)

1. **Đêm theo giờ thật.** Sau một đêm có ma sương, sương cần **2 giờ thật** mới tụ lại. Các đêm trên đảo trong lúc đó đều yên
   (không có ma sương, không có thưởng). Dòng trạng thái nói "đêm yên thêm 1 giờ 20 phút" thay cho "ma sương tới lúc 21:00".
2. **Mảnh tinh thể ở mép đảo.** Tiền thưởng của đêm không còn cộng thẳng vào kho. Nó rơi thành mảnh ở mép đảo, bấm dấu là nhặt:
   vòm còn ≥67% lúc bình minh rơi 4 mảnh, ≥34% rơi 3, thấp hơn rơi 2, vòm vỡ rơi 1. Mỗi mảnh bằng một phần tư tiền thưởng cũ,
   nên 4 mảnh đúng bằng tiền thưởng cũ. Mép đảo chứa nhiều nhất 6 mảnh; để lâu không mất, đầy thì đêm sau không rơi thêm.
   Tinh thể do ma sương tan (mỗi con 1) vẫn vào kho ngay như trước.
3. **Chỗ sứt.** Đêm nặng (vòm vỡ, vòm xuống dưới 50%, hoặc Tomori phải ném thuốc) có 50% làm sứt một chỗ, kể từ đêm thứ ba, và
   không bao giờ có chỗ thứ hai khi chỗ đầu chưa sửa. Vòm vỡ thì vòm nứt (mỏng đi 10%, sửa 1 chai thuốc); còn lại thì một tháp
   sứt (bắn yếu đi 20%, sửa 4 khúc củi). Không sửa thì chỉ yếu đi chừng đó.
4. **Bản tin sáng.** Sau mỗi đêm có ma sương (đánh trên màn hình hay lúc vắng) hiện một thẻ 4 dòng ở góc trái: vòm, thứ rơi,
   chỗ sứt, Tomori đã làm gì. Bấm "Đã đọc" (hoặc Escape) là tắt. Thẻ không chặn đảo; chưa đọc thì lần mở trang sau vẫn còn.

## Câu hỏi mở "đêm theo ngày đảo hay giờ thật"

**Đề xuất và đã làm: đêm vẫn diễn ra theo ngày đảo, nhưng ma sương chỉ lên khi sương đã tụ đủ 2 giờ thật.**

- Lý do: luật I1 là "trang mở hay tắt như nhau". Trước I2, trang mở ở 30× có một đêm mỗi 32 giây và mỗi đêm cho tinh thể; người
  ghé 3–4 lần mỗi ngày chỉ có 3–4 đêm. Với cổng 2 giờ, người để trang mở cả ngày được nhiều nhất 12 đêm, người ghé cách nhau
  từ 2 giờ trở lên vẫn có một đêm mỗi lần ghé như I1.
- Vì sao 2 giờ: bằng giỏ đầy nhanh nhất (đống củi). Ghé lại sớm hơn 2 giờ thì ngày đảo vẫn sang ngày mới, có đơn mới, chỉ là
  đêm đó yên; tóm tắt nói "Đêm qua yên: sương chưa kịp tụ lại sau đêm trước."
- Bản đơn giản nhất: một dấu thời gian (`dawn.at`) và số ngày của đêm đang đánh (`dawn.id`). Đêm chỉ bắt đầu trong nửa giờ đầu
  (21:00–21:30) để không có đêm ngắn chen vào giữa chừng. Không đổi gì ở lịch đảo, giỏ, đơn hàng của I1.
- Cách khác đã cân nhắc và bỏ: đêm đánh theo đồng hồ thật (ví dụ 21:00 giờ máy). Người chỉ ghé ban ngày sẽ không bao giờ thấy
  trận đêm, và phải viết lại lịch ngày đêm của I1.

## Đã kiểm gì, bằng cách nào

| # | Điều cần đúng | Cách kiểm | Kết quả |
|---|---|---|---|
| 1 | Luật mới, mỗi mục có kết cục sai mà nó bắt được | `tools/orchestra/smoke-page.js`, mục `dawn` (mới) | qua, `smoke-final.json` |
| 2 | Cả trang còn chạy (giỏ I1, lịch Tomori, bố cục, 10 góc xem, 4 mức hình, một ngày đêm ở 30×) | cùng file | `pass: true`, `fail: []`, `errors: 0` |
| 3 | Đường thường: ván mới → thu → vắng 9 giờ → đọc bản tin → nhặt mảnh | chuột thật qua `playtest.mjs` | ảnh 01–03 |
| 4 | Trở ngại và gỡ: đêm thứ tư vòm vỡ, vòm nứt, mép đảo đã đầy 6 mảnh; sửa bằng 1 chai thuốc | `away 3` ba lần liền (không tiêm trạng thái), rồi bấm dấu Sửa | ảnh 04, 05 |
| 5 | Từ chối khi thiếu củi | tiêm tháp 1 sứt, kho 2 củi, bấm dấu | "Sửa tháp 1 cần 4 khúc củi, kho mới có 2." ảnh 11 |
| 6 | Đêm xem trên màn hình: đêm yên khi sương chưa tụ, đêm đánh khi đã tụ, bình minh hiện bản tin | `skip` ở 30× qua một đêm yên (số đêm giữ nguyên 2), `box.skip(2.1)`, rồi một đêm đánh và "Ngủ tới sáng" | ảnh 12, 10 |
| 7 | Vắng 1 giờ, 8 giờ, 2 ngày | `playtest.mjs away 1`, `away 8`, `away 48` nối nhau | `away-1h-8h-2d.json`, bảng dưới |
| 8 | Save cũ | `with-save`: save không có `dawn`, `box`, có `tasks`, `pump` | tải được, sương coi như đã tụ, không lỗi |
| 9 | Save bị sửa tay | `with-save`: `dawn` toàn giá trị sai kiểu | tải được, chỉ giữ giá trị hợp lệ (mục `dawn.clean` trong smoke) |
| 10 | Mức Thấp và Cao | `perf.setQ('low')`, `('high')` | ảnh 06, 07: dấu, mảnh tinh thể và tháp sứt đều hiện |
| 11 | Màn hình hẹp 412×860 | `PT_W=412 PT_H=860` | ảnh 09 (thẻ hiện), 09b (sổ mở thì thẻ chờ) |

### Vắng 1 giờ, 8 giờ, 2 ngày (nối nhau trên cùng một save, không nhặt mảnh nào)

| Vắng | Ngày đảo | Đêm đã giữ | Đêm đó | Mảnh nằm ở mép | Bản tin |
|---|---|---|---|---|---|
| 1 giờ (sau một đêm vừa đánh) | 2 → 3 | 1 | yên, sương còn 59 phút | 4 | giữ bản tin cũ chưa đọc; tóm tắt có dòng "Đêm qua yên…" |
| 8 giờ | 3 → 4 | 2 | đánh, vòm còn 100% | 6 (rơi 2 trong 4, mép đầy) | "2 mảnh … Mép đảo chỉ chứa 6 mảnh nên phần còn lại không rơi." |
| 48 giờ | 4 → 5 | 3 | đánh một đêm, vòm còn 100% | 6 | "Mép đảo đã đủ 6 mảnh tinh thể nằm chờ, đêm qua không rơi thêm." |

### Số đo từ bộ thử luật (`smoke-final.json`, mục `dawn`)

- Sương: ngay sau một đêm đánh, đêm kế bị từ chối, còn 7.200.000 ms; sau 2,01 giờ thì đêm kế được nhận lúc 21:12 và bị từ chối lúc 23:00.
- Mảnh rơi: vòm 100% → 4, 50% → 3, 20% → 2, vỡ → 1; kho tinh thể không đổi cho tới khi nhặt (bản cũ cộng thẳng tiền thưởng).
- Mép đầy: ba đêm liền rơi 4, 2, 0; sáu ô đều có đúng một mảnh.
- Nhặt: mảnh 5 tinh thể vào kho đúng một lần, nhặt lại ô đó được 0.
- Chỗ sứt, 40 lần thử mỗi ca: hai đêm đầu 0 lần; đêm vòm 100% 0 lần; đêm vòm 30% 24 lần (kỳ vọng 50%); đang có chỗ sứt thì 0 lần đổi.
- Tháp sứt giữ 0,8 sức bắn, tháp khác giữ 1. Thiếu củi thì không trừ gì và chỗ sứt còn nguyên; đủ củi thì trừ 4.

### Đêm mô phỏng (`sim-nights.json`, 8 đêm mỗi ca, nhặt hết mảnh sau mỗi đêm)

| Ca | Vòm lúc bình minh | Mảnh rơi | Một mảnh | Ghi chú |
|---|---|---|---|---|
| Đảo mới, tháp 1 cấp 1, vòm cấp 1 | 100% hoặc vỡ (đêm 4, 6, 8 vỡ) | 4 hoặc 1 | 2 → 4 tinh thể | 33 ma sương mỗi đêm giữ được |
| Giữa game, tháp 3/2/1, vòm cấp 3 | 90–100% | 4 | 5 → 8 | không có chỗ sứt |
| Cuối game, tháp 6/6/6, vòm cấp 7 | 41–89%, đêm 8 vỡ | 3–4, vỡ thì 1 | 11 | có tháp sứt ở đêm vòm 45% |

Mảnh tinh thể vào khoảng một phần ba số tinh thể của một đêm; phần còn lại vẫn đến từ ma sương tan.

### 40 lần ghé (`simStart-40.json`)

`__dao.simStart(40)` giờ nhặt hết mảnh và sửa chỗ sứt ở mỗi lần ghé. Cấp 10 ở lần ghé 15, đủ 45 công trình ở lần 27 (I1: lần 15 và
lần 32). Xu vẫn dồn sau lần 28 (3036 xu ở lần 40): đó là việc của I3.

### Chi phí thêm (20.000 lần gọi mỗi hàm, 6 mảnh và 1 chỗ sứt đang hiện)

- Mỗi khung: `Marks.place` 18,3 µs, `Dawn.frame` 0,74 µs (khoảng 0,11% của khung 16,7 ms). `Pins.place` của I1 trên cùng máy: 5,0 µs.
- Mỗi nhịp HUD (5 lần/giây): `Dawn.sync` 3,9 µs, `Dawn.quiet` 0,16 µs.
- Lượt vẽ: +1 khi có mảnh nằm ở mép đảo (một `InstancedMesh` 12 thể hiện, không đổ bóng), 0 khi không có. Hạt lấp lánh dùng chung bể hạt `Magic`.
- Chưa đo cả khung trên Iris Xe.

## Trong mã (`dao-coi-nuoc.html`)

Khối mới, đặt ngay sau `Def`: `Marks` (dấu ngoài chỗ làm: `add`, `show`, `place`, `pop`), `NIGHT_GAP`, `SHARD_MAX`, `SHARD_DEG`, `CHIP`,
`Dawn` (`clean`, `s`, `left`, `due`, `quiet`, `tw`, `dome`, `worth`, `night`, `lines`, `take`, `fix`, `pick`, `mend`, `build`, `sync`,
`frame`, `skip`, `state`). CSS `#dawn`, thẻ `<section id="dawn">`, `#lDawnNote` và "Cách tính" trong tab Phòng thủ.

Dòng cũ có sửa (mỗi chỗ một lời gọi hoặc một vế):

| Chỗ | Sửa gì |
|---|---|
| `Def.begin` | sức vòm nhân `Dawn.dome()` |
| `Def.sim` | sát thương tháp nhân `Dawn.tw(i)` |
| `Def.resolve` | bỏ cộng thẳng tiền thưởng và bỏ thẻ "Bình minh…"; gọi `Dawn.night` |
| `Def.step` | thêm `&&Dawn.due(...)` |
| `Def.startNight` (móc thử) | ép đêm này có ma sương |
| `Away.apply`, `Away.show` | đêm lúc vắng qua `Dawn.due`; dòng về đêm chuyển sang bản tin; thêm dòng "Đêm qua yên…" |
| `Status.tick` | "đêm yên thêm …" khi sương chưa tụ |
| `Box.skip` (móc thử) | lùi cả đồng hồ sương |
| `frame`, nhịp HUD, danh sách `own(...)`, `__dao` | gọi `Dawn.frame`, `Marks.place`, `Dawn.sync`, `Dawn.build`; lộ `__dao.dawn`, `__dao.marks` |
| `simStart` | mỗi lần ghé nhặt mảnh và sửa chỗ sứt |
| Hướng dẫn `#lGuide` | thêm câu "Sáng ra tinh thể rơi ở mép đảo, bấm để nhặt." |

Trạng thái lưu trong save dưới khóa `dawn`, đi qua `W._extra` (đường "giữ khóa lạ" có sẵn), nên `saveW` và `loadW` không đổi một
dòng nào; `Dawn.clean` kiểm kiểu và khoảng giá trị. Lưu đám mây dùng cùng chuỗi save nên đi theo.

Ngoài trang: `tools/orchestra/smoke-page.js` (mục `dawn`), `tools/orchestra/smoke-summary.mjs` (in thêm mục `dawn`, `guest`),
`tools/orchestra/playtest.mjs` (`away` lùi cả `dawn.at`).

## Hình dựng bằng code, để vòng đồ họa sau làm đẹp

- **Mảnh tinh thể ở mép đảo:** hai thể hiện của chính hình tinh thể tháp (`Place.def.crystal`) cho mỗi ô, nghiêng, nổi trên cỏ 0,34.
- **Tháp sứt:** tinh thể của tháp đó rơi xuống vành, nằm nghiêng, tối màu, đứng yên, thỉnh thoảng tóe hạt màu than hồng.
  Thân tháp không đổi; chưa có hình "sứt một góc" thật.
- **Vòm nứt:** ban ngày chỉ có hạt tóe ra ở giữa trời trên đảo và dấu "Sửa"; ban đêm vòm chưa vẽ vết nứt.
- **Biểu tượng búa** trên dấu Sửa: một SVG nét 1,6 cùng kiểu các biểu tượng kho.

## Lối tắt đã dùng và điều chúng chưa chứng minh

- `playtest.mjs away <giờ>` lùi dấu thời gian trong save rồi tải lại trang: chứng minh đường tải trang, không chứng minh trang mở liên tục nhiều giờ.
- `box.skip(2.1)` để sương tụ ngay; `skip` chạy 30× để qua đêm; "Ngủ tới sáng".
- Tháp sứt ở ảnh 06, 07, 08, 11 là trạng thái tiêm (`dawn.s.chip`). Vòm nứt ở ảnh 04, 05 đến từ một đêm thật do `away 3`.
- Ảnh 03 và 05 kéo dài hoạt cảnh chữ bay (8 giây thay cho 0,9 giây) để chụp kịp.
- Ảnh 04 và 05 chụp trước hai sửa chữ cuối: dòng vòm vỡ giờ kết bằng "Trời sáng là ma sương tan hết, đảo không mất gì." (ảnh 09 là
  câu mới), và sau khi sửa thì dòng thứ ba đổi thành "Vòm nứt một đường; Nao đã sửa xong."
- Ảnh 10 chụp khi ô mép đảo thứ ba còn ở 97° (mảnh bị cỏ che); sau đó ô này dời sang 86° và mảnh nâng cao hơn (ảnh 02, 04).
- Chưa có người chơi mắt mới. Người kiểm biết mã.
- Chưa thử lưu đám mây trên artifact thật.

## Ảnh

| Ảnh | Nội dung |
|---|---|
| `01-…` | Quay lại sau 9 giờ: bản tin sáng bên trái, tóm tắt trong sổ, dấu mảnh tinh thể ở mép đảo |
| `02-…` | Sổ đã lùi ra: bốn mảnh và bốn dấu ở mép đảo |
| `03-…` | Vừa nhặt một mảnh: "+2 tinh thể" bay lên, kho 33 → 35 |
| `04-…` | Đêm thứ tư vòm vỡ lúc 03:49: vòm nứt, dấu "Sửa · 1 thuốc" trên đảo, mép đảo đủ 6 mảnh |
| `05-…` | Vừa sửa vòm: "−1 thuốc", thuốc 1 → 0 |
| `06-…`, `07-…` | Mức Thấp và mức Cao: dấu, mảnh, tháp 1 sứt |
| `08-…` | Tháp sứt nhìn gần: tinh thể nằm nghiêng trên vành tháp |
| `09-…`, `09b-…` | Màn hình hẹp: thẻ bản tin; khi mở sổ thì thẻ chờ |
| `10-…` | Bình minh sau một đêm xem trên màn hình: bản tin hiện, sáu mảnh sáng ở mép đảo |
| `11-…` | Thiếu củi: lời từ chối, dấu Sửa vẫn còn |
| `12-…` | Đêm đang đánh trên màn hình |
| `13-…` | Tab Phòng thủ: dòng trạng thái sương và "Cách tính" |

## Cập nhật sau I3 (cùng ngày)

- Hai ô mảnh tinh thể cuối dời từ 160° và 190° sang 148° và 163° để nhường mép trái cho bến khách của I3. Ảnh `14-final-shard-slots-after-I3.jpg`
  là vị trí cuối; các ảnh 01–13 chụp trước khi dời.
- Vòng khung giờ gọi một hàm duy nhất, `Marks.frame(dt)` (chèn một dòng sau `Pins.place()`), thay cho ba chỗ sửa nêu ở bảng trên; dòng HUD và
  danh sách `own(...)` cũ không còn bị sửa. `Dawn.build` nằm ở một dòng chèn riêng trước `Cloud.boot()`.
- Bộ thử cả trang chạy lại sau I3: `production/qa/evidence/I3/smoke-final.json`, `pass: true`, `fail: []`, `errors: 0`.
