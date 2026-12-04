# L4d / B11: tự chấm (khắt khe)

Người chấm: Vector (phiên B11; không có Gemini). Chấm trên 20 tờ `compare-*.jpg` và các số trong `perf.md`, `numbers.json`, `fold-*.json`, `spike-*.json`, `lod-fade-sweep.json`.
Lăng kính: art bible mục 8 (tiểu cảnh thủ công ấm áp, Thấp không xấu đi, đúng bảng màu) và game-kit mục 5 "bằng chứng trung thực".
Điểm "cũ" là điểm B10 tự chấm cho đúng mục đó. Mọi bằng chứng hình là ảnh tĩnh; **chưa xem video nào**.

## Sáu mục

| mục | trạng thái | cũ | mới | vì sao |
|---|---|---|---|---|
| 1. `Fold` chép nối thêm | xong | 5,0 | 8,0 | Khung chậm nhất của `Fold.step`: mở trang 55,6 → 6,0 ms (save mới), 279 → 5,0 ms (save đã dựng); mua bậc 36,4 → 3,2 ms. Trừ: vẫn có lần chép 4,6 ms (cấp mảng, mỗi lưới một lần) dù ngân sách là 1,5 ms; vài giây đầu sau khi mở trang mọi thứ vẽ rời (một khung 142 lượt ở Thấp); giữ chỗ nhiều hơn dùng (377 so với 228 nghìn đỉnh); chưa đo trên Iris Xe. |
| 2. khung 157 lượt vẽ | xong | chưa rõ nguồn | 8,0 | Tìm ra: dựng lại ánh trời (26 lượt trong một khung). Trải ra ba khung và lùi bóng: khung > 150 trong 150 giây chạy 30× là 57 → 0, khung nhiều nhất 173 → 146. Trừ: dựa vào các bước riêng của `PMREMGenerator` (three r170 đang ghim; có đường lùi nhưng chưa thử); save thật chỉ còn dư 4 lượt so với đích. |
| 3. đảo xa ban đêm | xong | 6,5 | 7,5 | Hết vạch chéo trên chóp nhọn và nét đứt ở mép cỏ; tán, ngọn thông và mặt cỏ nhận ánh sáng lạnh giảm dần từ phía trăng. Trừ: khá mờ, ở góc mở trang đảo xa ban đêm nay kín đáo hơn bản B10 (bản B10 dễ thấy hơn vì có viền); cường độ và màu do tôi chọn trên ảnh chụp, chưa ai duyệt. |
| 4. tuyết nón tháp | xong, **làm lại một lần** (lần đầu bị chấm P1) | 7,5 | 7,7 | Tuyết phủ gần hết như B10; thêm dải tuyết kín ở diềm và vài dải ngói đá phủ sương ở mép dưới viên ngói, tại 5 trong 17 hàng, đều quanh nón. Không còn mảng tối hay vệt đen. Trừ: mức thêm vào so với B10 là nhỏ, ở góc mở trang gần như chỉ thấy dải ở diềm; dải ở diềm chỉ là màu, không có bề dày; ở phía khuất nắng dải lộ đọc ra như đường hàng ngói đậm hơn chứ chưa hẳn là ngói; hoa văn cố định; ở Thấp (lưới thô) dải lộ rơi vào hàng khác với Cao. Xem mục "Bổ sung" ở cuối. |
| 5. chuyển mờ LOD | xong ở Vừa/Cao/Tối đa; Thấp cố ý không | 6,5 | 7,3 | Nhà, công trình nhỏ và đạo cụ trên trim sheet chuyển mờ trong 0,32 giây, không thêm chương trình shader. Trừ: chỉ 66 trong 116 lần đổi mức được chuyển mờ khi zoom vừa phải (34 khi zoom nhanh); đá, đạo cụ màu đỉnh, vật instanced, cây cầu vẫn nhảy; Thấp vẫn nhảy hết; thêm tới 13 lượt vẽ trong lúc chuyển; ở Vừa (không MSAA) chưa nhìn ảnh; nhìn gần, giữa chừng lần chuyển hai mức ngói chồng lên nhau thành hoa văn lấm tấm (tôi thấy khi một ảnh chụp nón tháp bị giữ đứng đúng lúc đang chuyển). |
| 6. gộp 6 mesh nhỏ của nhà | **một phần: 6 → 4** | – | 6,5 | Mèo chỉ gió vào lưới sắt, than hồng chỉ vẽ cùng đồ trong nhà; hình không đổi (than hồng: 0 điểm ảnh từ 48 góc). Trừ: bốn mesh còn lại (kính cửa tháp, dây đèn tinh thể, biển gỗ, chụp đèn) không gộp được nếu không thêm vật liệu mới; tôi dừng ở đó. |

Đích chung: Thấp, dựng hết, góc mặc định 121 → **118** lượt vẽ (đích ≤ 150); save thật 137 → 133; khung nhiều nhất trong lúc chạy 30× 173 → 146. Smoke `pass: true`, 0 lỗi console; `check-page` `0 failed`.

## Phần hình phải giữ nguyên

| nhóm | cũ | mới | vì sao |
|---|---|---|---|
| góc mặc định, Thấp và Cao, save mới / dựng hết / đủ bạn đảo | 8,3 | 8,3 | Không phân biệt được trên `compare-*-default-*.jpg`. |
| góc mặc định 22h | 8,0 | 8,0 | Đảo chính không đổi; hai đảo xa trong khung dịu hơn. |
| góc mặc định mùa đông | 7,5 | 7,6 | Chỉ nón tháp đổi (mục 4, bản làm lại): thêm dải tuyết ở diềm. |
| nhà nhìn gần (mèo chỉ gió, lò sưởi lúc nhấc mái) | 7,8 | 7,8 | Không đổi. Nền sau mèo chỉ gió ở hai tờ "b" nhoè khác nhau là do độ sâu trường ảnh chưa đứng lúc chụp, không phải do thay đổi. |

## Còn lại, theo mức ảnh hưởng tới người chơi

**P1:** không thấy.

**P2**
1. Save thật vẽ nhiều hơn trạng thái xem trước mà B9/B10 đo: 133 lúc trưa, tới 146 ở khung có bóng. Dư 4 lượt là mỏng; thêm một thứ theo cấp đảo là vượt. Ứng viên rẻ: chuông gió (5 ống, 5 lượt),
   ba tấm đồ phơi (3 lượt), bàn ăn lúc Tomori ăn, các mesh đứng một mình trong lưới gập (`tools/foldwhy.js` liệt kê khoảng mười cái ở trạng thái dựng hết, không kể mặt đất).
2. Vài giây đầu sau khi mở trang (tới khi file asset về, tối đa 8 giây) không có gì được gập. Trên mạng chậm khoảng đó dài hơn bản B10.
3. Chuyển mờ LOD không có ở Thấp và không cho đá, đạo cụ màu đỉnh, vật instanced, cầu.
4. Tuyết ở diềm nón không có bề dày; dải ngói lộ nhỏ tới mức ở góc mở trang gần như không thấy.
5. Đảo xa ban đêm hơi chìm ở góc mở trang.
6. Bốn mesh nhỏ của nhà còn riêng.
7. Từ B10, chưa đụng: `Magic.pts` là một lượt vẽ gần như thường trực; tinh thể lục lam mất hoạt cảnh co giãn riêng; nhịp lượn của koi chưa ai xem bằng mắt.

## Đang tốt, đừng đụng
- `Fold` dựa vào việc mọi đạo cụ dùng **đúng một** instance vật liệu trim sheet, và nay còn dựa vào `userData.fading`: mesh đang chuyển mờ mang tạm một bản sao vật liệu, `Fold.scan` không được loại nó.
- Vật liệu trim sheet được nhận ra bằng `userData.sheet` (đặt trong `trim`). `customProgramCacheKey` không dùng để nhận ra được: `addSnow` ghi đè nó.
- Mẫu chấm `FADE_CUT` dùng chung cho mái cầu và `LodFade`; hai nơi phải ra cùng một mã shader vì cùng khoá `house-fade`.
- `refreshEnv(true)` (khởi động, `setHour`) vẫn dựng ánh trời ngay trong một khung; ảnh chụp sau `setHour` dựa vào điều đó.

## Thay đổi nằm ở đâu (để gộp với nhánh gameplay)
Khối mới: `EnvJob` (trước `refreshEnv`), `FADE_CUT` + `LodFade` (sau `LOD_NEAR`), `houseBits` (sau `Inner`), và trong `Fold`: `after`, `entry`, `room`, `bake` (viết lại).
Sửa trong dòng có sẵn: shader của `loadFar` (5 dòng), `trim` (1), `houseLod` (2), mẫu chấm của mái cầu (1), `smallLod` (1), `propLod` (1), `refreshEnv` (2), `addSnow` (2 dòng + khối nón),
`perf.foldStatic` (1), `Fold.scan`/`step`/`drop`/`fill` (khoảng 10 dòng), dòng chọn khung vẽ bóng trong `frame()` (1), `__dao.dbg` (1), chín dòng gọi loader ở cuối file thành hai.
Hook thử thêm vào `__dao.dbg`: `EnvJob`, `refreshEnv`, `LodFade`; `perf.foldStatic()` trả thêm `grows`, `copyMs`, `copyPeakMs`, `budgetMs`, `hold`, và `points`/`room`/`waste` của từng lưới.

## Bằng chứng: lối tắt đã dùng và điều nó không chứng minh
- "dựng hết" và "đủ bạn đảo" là `GrowArt.apply` xem trước trên save mới; "save thật" là `buildsave.js` ghi thẳng bậc và túi tiền vào save rồi mở lại trang. Cả hai không phải đảo chơi tới đó.
- "Mua bậc" là gọi `Grow.build` mười tới mười ba lần, cách nhau 4 giây, với túi tiền bơm sẵn.
- Khung chậm lúc mở trang đo bằng thời gian của riêng `Fold.step`, không phải cả khung: trong Chromium headless với bộ đệm shader lạnh, một lần vẽ cảnh lúc mở trang mất 0,1–0,3 giây ở cả hai bản,
  che hết mọi thứ khác. Tôi không chứng minh được người chơi thấy trang mở mượt hơn; chỉ chứng minh `Fold` không còn là phần gây khựng.
- Chạy 30× 150 giây một lần cho mỗi bản; thời tiết của hai lần chạy khác nhau.
- Ảnh đảo xa chụp từ giữa đảo nhìn ra (máy quay không rời đảo được), gần hơn góc người chơi thường thấy.
- Ảnh chuyển mờ chụp lúc tuyết đang tan (mùa vừa đổi lại), bằng khung đẩy tay 16,7 ms.
- Tất cả đo trên GTX 1660 SUPER. Không có gì ở đây nói về khung hình trên Iris Xe; đó là việc của B12.

## Bổ sung 2026-12-04: mục 4 bị chấm P1 và được làm lại

**Người điều phối chấm:** vệt lộ ngói của lần đầu tệ hơn B10. Mảng xám đen lớn ở phía trước và trái, vệt đen như vết bẩn ở phía phải và sau. P1.

**Tôi đã chấm sai.** Ở bản tự chấm đầu tôi cho mục này 7,8 và chỉ ghi "vệt hẹp trông như vết bẩn" thành một điểm trừ P2. Tôi đã coi việc "điểm tối trở lại" là tiến bộ
trong khi chính ảnh bốn phía cho thấy một mảng tối chiếm gần một phần ba mặt nón và các vệt nhoè. Một thứ làm cảnh đông xấu đi ở góc mở trang là P1, không phải P2.

**Đã làm lại theo đúng chỉ dẫn** (chi tiết trong `perf.md` mục 4):
- tuyết phủ gần hết;
- chỉ lộ mép dưới của viên ngói, ở 5 trong 17 hàng, bám theo hàng ngói của trim sheet chứ không theo mảng;
- độ lộ nhỏ (cao tối đa khoảng một phần tư viên ngói) và rải đều quanh nón;
- màu là màu ngói đá phủ sương (còn 38 % tuyết trên dải lộ), không làm tối thêm;
- dải tuyết kín ở diềm giữ lại.

Trên đường làm lại có hai bản tôi tự bỏ: dải lộ liền cả vòng (đọc ra như đai thùng màu đen), và dải lộ không còn tuyết (ở phía khuất nắng gần như đen).

**So với B10:** tôi giữ bản làm lại, không trả về cách B10. Lý do: nó không có gì tệ hơn B10 trên bốn phía và ở góc mở trang (không mảng tối, không vệt), và có thêm dải tuyết dồn ở diềm,
thứ B10 thiếu. Phần hơn B10 là nhỏ: 7,5 → 7,7. Nếu người điều phối thấy dải lộ ngói vẫn chưa đáng, bỏ nó chỉ là xoá ba dòng trong khối `#ifdef USE_MAP` của `addSnow`; dải ở diềm đứng riêng.

**Kiểm lại sau khi sửa:** `check-page` `0 failed`; smoke `pass: true`, 0 lỗi console (`smoke.json` là của lần chạy này); `window.__log` rỗng ở các phiên chụp Cao và Thấp.
Các số lượt vẽ và `Fold` trong `perf.md` đo trước lần sửa này; lần sửa chỉ đổi vài dòng shader tuyết nên tôi không đo lại.

**Ảnh chụp lại:** `compare-tower-snow-winter-high.jpg` (hàng trên B10, hàng dưới bản làm lại), `compare-tower-snow-winter-zoom-high.jpg`, `compare-max-default-winter-high.jpg`, `compare-max-default-winter-low.jpg`.
Một lỗi chụp tôi gặp và đã sửa trong công cụ: ảnh phía trước đầu tiên bị giữ đứng đúng lúc nhà đang chuyển mờ LOD nên hai mức ngói chồng lên nhau; nay công cụ chờ lần chuyển xong rồi mới giữ trang.
