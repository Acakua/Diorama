# L4d / A1c: ghi chú gửi giám khảo (không tự chấm điểm)

Người làm: Vector. Nền: bản làm việc A1b (chưa commit, trên `main` 5b568cd). Không commit.
**Vòng này chưa xong hết.** Đã làm: P1 mèo chỉ gió; chín P2 của bài chấm A1b; ảnh ghế trống và giỏ trống theo mục "Đính chính nhận dạng".
**Chưa làm: lòng đảo theo bậc, rèm, chăn** (hết ngữ cảnh làm việc trước khi tới ba việc này; điều đã tìm ra ghi ở cuối file).

File đã sửa trong vòng này: `dao-coi-nuoc.html`, `blender/critters.py`, và `dao-critters.js` đóng gói lại từ Blender.
"BEFORE" trong mọi tờ là **trạng thái A1b** (bản Astra đã chấm), không phải 5b568cd; "AFTER" là bản làm việc hiện tại. Trái = BEFORE, phải = AFTER, cùng camera, cùng giờ, cùng mức; mỗi hàng một góc, tên góc ghi trên ảnh.
Mặc định: 12h, mùa thu, trời quang, dựng hết ở trạng thái xem trước. Chỗ nào khác thì ghi ở từng mục.

## P1. Mèo chỉ gió: `compare-vane-9h-*.jpg`, `compare-vane-12h-*.jpg`, `compare-vane-16h-*.jpg`
Điều kiện của Astra: hai chân chạm một thanh đỡ liên tục, thanh có moay-ơ nối vào trục đứng; giữ tai và đuôi; chụp hai mặt trên nền trời/lá và cùng góc cả mái, Cao/Thấp.
**Nguyên nhân tìm ra:** thanh mũi tên A1b thêm vào chưa bao giờ được vẽ. Nó nằm trong lô sắt của vỏ nhà dựng bằng mã, mà vỏ đó bị gỡ khi nhà Blender (`dao-house.js`) nạp xong.
Cột và chữ thập phương hướng thấy trong ảnh là của nhà Blender, thấp hơn chỗ trang đặt con mèo khoảng 0,11 vì nóc mái võng. Vì vậy mèo đứng trên không.
- Mèo, thanh mũi tên, đầu mũi tên và đuôi tên (xẻ chữ V) nay là **một tấm sắt cắt liền**: hai chân mọc thẳng từ thanh, khoảng trống dưới bụng là một lỗ khoét.
- Dưới thanh có moay-ơ; trục xoay chạy từ moay-ơ xuống, xuyên qua một ụ giữ chữ thập phương hướng, vào một vòng đai chụp trên đầu cột của nhà Blender. Trục to bằng cột (đường kính 0,028 so với 0,03).
- Dáng mèo (tai, đuôi) giữ nguyên toạ độ A1b; cả con hạ xuống 0,016.
- Tất cả là một lưới của trang (không đụng `dao-house.js`); vỏ nhà dựng bằng mã (dùng khi không nạp được nhà Blender) được chỉnh cột và chữ thập về cùng độ cao.
Góc: hai mặt cận và góc cả mái của A1b, ở 9h, 12h, 16h. Ảnh tĩnh: không cho biết gì về việc xoay (mèo không xoay trong game).

## P2. Đá tảng: `compare-boulders-*.jpg`
Điều kiện: giữ trống phía mặt vát, cho cỏ lấn lại khoảng nửa viền phía sau; kiểm thêm một bờ có nhiều tảng đứng sát nhau.
- Vòng đất trống chỉ còn ở phía mặt vát của từng tảng (rộng như A1b: 1,15 lần cỡ đá + 0,32). Vòng ra sau, bán kính co dần về 0,78 lần cỡ đá, tức cỏ mọc tới chân đá.
- Mép khoảng trống lượn (±13 %, ba múi quanh mỗi tảng) nên không còn là hình tròn.
- Hướng mặt vát lấy từ góc `face=` của bốn dáng đá trong `blender/props.py` (0,6; 2,5; 4,3; 5,4), nhân với phép quay của từng tảng.
Góc: hai cụm của A1b, cộng `bờ suối gần ao` nơi ba tảng đứng dọc một bờ (cách nhau 1,8 đến 2,0); trong khung đó thấy rõ hai tảng. Tờ bờ suối (mục dưới) cho thấy tảng gần máy mà Astra nêu.
Chưa chụp cụm bốn tảng sát nhau ở góc tây bắc: từ góc đã thử, cỏ cao và cột đèn che mất.

## P2. Bờ suối và sen: `compare-stream-bank-*.jpg`
Điều kiện: vệt trắng giữa dòng còn hút mắt, nhất là ở Thấp; không dập sáng cả dòng; kiểm một khung bậc chưa mọc sen.
- Ánh nắng trên mặt suối bị cắt thành vảy lấp lánh nhỏ đến rồi đi (một lớp nhiễu mịn trôi theo dòng), không còn thành mảng trắng; vệt hẹp hơn (số mũ 260 thành 420) và bớt gắt (6 thành 3,8). Giữa dòng vẫn lấp lánh.
- Vùng nước lặng quanh lá sen chỉ bật khi sen đã mọc (bậc 3 của khu cối nước). Hàng `chưa mọc sen` là cùng góc với khu cối nước ở bậc 2: không còn đốm lặng tròn ở chỗ sen sẽ mọc.
Không đụng đèn lồng suối.

## P2. Bọt và sương chân thác: `compare-waterfall-*.jpg`, `seq-waterfall-*.jpg`
Điều kiện: chụp vài nhịp liên tiếp cùng góc để xem phần xoè có nối liền đuôi thác hay chỉ là một hạt sương đi ngang.
**Không sửa gì ở thác trong vòng này.** `seq-waterfall-*.jpg` là bốn khung liên tiếp, cách nhau khoảng 0,45 giây, trang đang chạy, cùng góc với A1b. Tờ `compare-waterfall` là một khung đứng yên.
Ánh lấp lánh của mặt nước (mục bờ suối) dùng chung shader với tấm thác, nên vế AFTER có thể khác nhẹ ở phần nước trên mép đảo.

## P2. Bướm đêm: `compare-moth-*.jpg`
Điều kiện: thu hẹp gốc cánh, mở rộng vai cánh trước, chụp trên nền có cỏ và ở hai pha mở/khép; không tăng phát sáng.
- Vẽ lại hoạ tiết cánh: gốc cánh hẹp (0,05 bề ngang ô vẽ, trước 0,12), cánh trước nở thành vai rộng với mép ngoài thẳng; cánh sau là thuỳ nhỏ có đuôi ngắn.
- Mảng tối ở gốc nay bị cắt theo đường bao cánh. Trước đây nó là một hình bầu dục tô đè ra ngoài cánh: đó là cái "chốt" trong ảnh A1b.
- Độ phát sáng không đổi.
22h, **cỏ hiện**. Con bướm được đặt tại một chỗ cỏ trống ở mặt trước đảo (toạ độ đảo −6; 8, cao 1,3) và nhìn từ trên xuống, trang giữ yên; hai hàng là hai pha vỗ cánh cách nhau 0,2 giây. Ảnh là phần giữa khung cắt ra.

## P2. Mây trời: `compare-cloud-*.jpg`
Điều kiện: trước khi sửa tiếp, chụp đúng cụm này ở 18h/22h để kiểm khối râm dưới đáy.
**Không sửa gì ở mây trong vòng này.** Tờ có ba hàng: 12h, 18h, 22h, cùng cụm và cùng góc với A1b. Hai vế phải giống nhau trừ vị trí mây trôi.

## P2. Mưa và giông: `compare-rain-*.jpg`, `compare-storm-*.jpg`, `seq-rain-storm-*.jpg`
Điều kiện: một vài vệt sát máy còn đi gần trọn chiều cao hiên; kiểm chuỗi có mưa và giông ở Thấp trước khi hạ độ đục thêm.
- Vệt mưa gần ống kính ngắn lại: còn 42 % ở cách máy 2,5 trở xuống, dài dần về đủ ở cách máy 9. **Độ đục không đổi** so với A1b.
- `seq-rain-storm-*.jpg`: ba khung mưa rồi ba khung giông liên tiếp (cách nhau khoảng 0,3 giây, trang đang chạy), góc trước nhà. Có cả Thấp và Cao.
Giông chưa từng được chụp ở A1b; ở đây BEFORE của giông là trạng thái A1b.

## P2. Sương mù: `compare-fog-*.jpg`
Điều kiện: lớp thấp đọc thành vòng đều ở mép trái; cho vành dày mỏng lệch theo bờ nước; cần một khung nhìn dọc suối.
- Ngày sương mù, vành sương quanh đảo không còn đều: dày ở dưới miệng thác và ở phía ao, mỏng còn một phần tư ở phía xa nước.
- Thêm một dải sương nằm trong lòng suối (chỉ ngày sương mù; dừng trước ao, nơi đã có mảng sương riêng). Nó nằm chung lưới với sương sớm nên không thêm lượt vẽ.
- Sương bình minh (5 đến 8 giờ) vẫn là vành đều như cũ và không có dải suối.
9h. Ba hàng: góc mặc định; nhìn chéo dọc suối từ phía ao lên; nhìn xuống chỗ lá sen (góc bờ suối).

## P2. Tinh linh rêu: `compare-mossling-*.jpg`
Điều kiện: chụp cùng con quay lưng, nền rõ, cỏ hiện; giữ các cụm lớn ở đỉnh, làm dịu chuyển sáng ở hai bên má.
- Vùng rêu mịn quanh mặt chuyển sang rêu lốm đốm trên cả sườn (trước là một đường ngay cạnh má).
- Đệm rêu nằm ở sườn cạnh má giữ màu xanh của thân: đỉnh nhạt của chúng giảm tới 60 %. Các cụm trên đỉnh đầu và lưng không đổi.
- Số đệm và số tam giác không đổi (2 125 / 957).
**Cỏ hiện.** Con số 4 (gần cửa suối), trước mặt và sau lưng nhìn từ trên xuống; trang giữ yên rồi mới ngắm, nên bốn ô là cùng một con.
Mặt cắt gần của máy quay được đẩy ra cách con vật 0,3 khi chụp: cỏ và vật đứng giữa máy quay và con vật không được vẽ; cỏ quanh và sau nó vẫn hiện. Hai vế không cùng chỗ đứng (tinh linh tự đi).

## P2. Mandrake lúc vùi: `compare-mandrake-*.jpg`
Điều kiện: giữ lá lệch; thử một mép đất nứt hoặc ụ thấp tại điểm vùi, không gắn ụ vào con khi bước.
- Tại chỗ mandrake vùi có một **vành đất nứt**: sáu cục đất dẹt, hất mép trong lên, quây quanh cổ rễ, màu nhạt hơn đất luống.
- Vành thuộc về chỗ đất, không thuộc về con vật: khi mandrake chui lên và bước đi, vành ở lại rồi lún mất; chỗ nó vùi xuống lần sau có vành mới trồi lên. Ba vành là một lượt vẽ.
- Lá dài lệch của A1b giữ nguyên.
Cỏ hiện. Cừu mây bị ẩn và mandrake bị giữ ở trạng thái vùi (`anim.mandWalk = false`) ngay đầu phiên chụp, vì ở lần chụp trước cừu đi vào khung và con mandrake đã bước đi.
Chỉ chụp lúc vùi; **chưa xem lúc vành lún và trồi** (đoạn mã đó mới chỉ qua check-page và smoke, chưa có ảnh). Chỗ vùi ngoài luống dùng cao độ mặt đất, cũng chưa chụp.

## Đệm ghế và đệm giỏ mèo (theo "Đính chính nhận dạng"): `ident-cushions-*.jpg`
Astra quyết: giữ bánh, chụp riêng ghế trống và giỏ trống ở ngang mép đệm, Cao/Thấp, rồi chấm đúng đối tượng.
**Không sửa gì ở bánh lẫn đệm.** Tờ có hai ô: `ChairCushion` trên ghế trống, nhìn ngang mép đệm; `CatCushion` trong giỏ của Nao.
10h, nhấc mái, Tomori bị ẩn khi chụp. Ô giỏ mèo nhìn chếch từ trên xuống (cao hơn mép đệm 0,5): ở ngang mép đệm, chân bàn và chân ghế che mất giỏ từ các hướng đã thử.
Chưa thêm vết rạch trên vỏ bánh (Astra xếp là tinh chỉnh P3).

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `ok script 1 (878042 bytes)`, `0 failed` (chạy trên bản cuối).
- Smoke (`tools/orchestra/smoke-page.js`, PT_PORT 9372) trên bản cuối, đảo mới: `pass: true`, `fail` rỗng, 0 lỗi console (`smoke.json`).
- Console sạch (không lỗi, không cảnh báo) ở mọi phiên chụp của vòng này: bốn phiên chính (trước và sau, Cao và Thấp), bốn phiên mèo chỉ gió, tám phiên chụp lại sinh vật, hai phiên đo.
- Ngân sách Thấp, dựng hết (xem trước), góc mặc định, khung có vẽ bóng, mỗi bản một lần đo (`numbers.json`): **118 lượt vẽ ở cả bản A1b lẫn bản này** (19 bóng, 98 cảnh, 1 khác); tam giác 368 699 thành 369 380.
  A1b tự ghi 117 cho chính bản A1b. Vành đất của mandrake là một lưới mới, nên tôi chờ thấy thêm một lượt vẽ; hai lần đo ra cùng một số, tôi không giải thích được và không đo lặp lại để loại trừ dao động giữa các lần chạy.
- `dao-critters.js`: so từng loài với bản A1b, chỉ `mossling` đổi; mười loài còn lại giống hệt từng byte. Không file đóng gói nào khác bị dựng lại.
- `ASSET_V` đổi từ `a1b` sang `a1c` (một file `dao-*.js` đã đổi).
- Sau lần smoke đầu tôi gỡ một biến gỡ lỗi khỏi trang (`anim.rockSpots`), rồi chạy lại check-page và smoke (kết quả ở trên là của lần sau), và chụp lại một khung bờ suối ở Thấp để xem khoảng đất quanh đá vẫn như trong tờ.

## Chưa làm, và điều đã tìm ra

**Lòng đảo theo bậc (giữ mốc 5,5): chưa đụng.** Lời sửa của B5: tách một hốc lớn có gờ đá ở từng bậc; giảm lớp sáng tiền cảnh ở góc dưới ngược nắng.
Lưới gầm đảo (`blender/under.py`) hiện chỉ có hai dải: `0+` (mọi thứ) và `3+` (hoa trên dây leo). Các bậc 0 đến 2 chỉ khác nhau ở tinh thể và độ sáng do trang đặt (`GrowArt.hooks.deep`).
Muốn mỗi bậc có một hốc riêng thì phải thêm dải `1+` và `2+` vào `BANDS` của `under.py`, dựng hốc và gờ ở đó, rồi đóng gói lại `dao-under.js`; phía trang `A.show(t, lod)` đã vẽ theo dải.

**Rèm và chăn: chưa làm.** Như A1b ghi: `blender/soft_furnishings.py` và `blender/soft_lod.py` mở đầu bằng `read_factory_settings` (bị chặn trong Blender đang nối với Vector) và đọc tham số dòng lệnh.
Cách làm khả thi mà tôi chưa thử: chạy nội dung hai file trong Blender nháp với dòng xoá cảnh thay bằng việc xoá các vật trong cảnh, và đặt `sys.argv` trước khi chạy.
`soft_furnishings.py` còn chạy mô phỏng vải 90 khung cho chăn, nên dựng lại sẽ đổi mọi tấm vải, không riêng `Blanket` và `Curtains`: phải so từng lưới sau khi đóng gói.

**"Xác minh riêng" của bảng chấm** (koi, salamander ở Thấp 20h, chuỗi zoom LOD, đom đóm, Iris Xe): chưa làm.

## Lối tắt đã dùng và điều ảnh không chứng minh
- Mọi trạng thái "dựng hết" là `GrowArt.apply` xem trước trên save mới; mỗi phiên chụp còn đặt `W.grow.pal = 10`, `W.grow.t.house = 3`, `W.grow.t.garden = 4` trên save thử, như A1b.
- Trang BEFORE là bản sao trang A1b, dựng lại bằng cách gỡ các sửa đổi mèo chỉ gió của vòng này khỏi trang ngay sau khi sửa xong P1 (trước mọi P2), cùng bản sao các file `dao-*.js` lúc đó.
- Chỉ có ảnh tĩnh và ba chuỗi ngắn (thác, mưa, giông). Chưa xem mùa đông; chưa xem ban đêm trừ bướm đêm và mây 22h.
- `setView` không đưa máy quay lại gần hơn khoảng cách tối thiểu của điều khiển xoay, nên ảnh cận (bướm, tinh linh rêu, mandrake, đệm) là ảnh cắt; chi tiết nhỏ thấp hơn độ nét thật.
- Con vật, khói, hạt sương, hạt mưa và mây ở hai vế không ở cùng chỗ.
- Bướm đêm được đặt bằng tay vào chỗ chụp (xem mục bướm đêm); đường bay thật của nó không được chụp.
- Máy chụp: GTX 1660 SUPER, Chromium headless, khung vẽ 1584 x 805.
- Blender: `critters.py` chạy trong tiến trình Blender thứ hai (`A1/stage/pines-scratch.blend`, đang ở trạng thái đã đổi và chưa lưu; không cần lưu). `blender/out/` được ghi lại (không nằm trong git).
- Ảnh lẻ (`raw/`) đã xoá sau khi ghép tờ; các kế hoạch chụp trong `tools/plans/` vẫn nhắc tới chúng.
- **`stage/` được giữ lại** (không nằm trong git): `stage/before.html` và `stage/before/` là bản duy nhất còn lại của trang và các file asset đúng như A1b nộp, vì A1b chưa commit. Xoá khi không cần so nữa.
