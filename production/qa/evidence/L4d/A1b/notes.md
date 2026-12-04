# L4d / A1b: ghi chú gửi giám khảo (không tự chấm điểm)

Người làm: Vector. Nền: `main` ở 5b568cd (A1 phần 1 và 2). Không commit.
**Vòng này chưa xong hết.** Mục 3 làm đủ ba việc còn lại. Mục 4 làm bảy trên chín asset; đệm tròn không sửa (xem dưới, có một điều cần người điều phối quyết), lòng đảo theo bậc chưa làm.
Mục 5 làm năm trên bảy: rèm và chăn chưa làm. Phần "Chưa làm" ở cuối file ghi lý do và điều đã tìm ra.

File đã sửa: `dao-coi-nuoc.html`, `blender/small.py`, `blender/props.py`, `blender/critters.py`, và ba file đóng gói lại từ Blender: `dao-small.js`, `dao-props.js`, `dao-critters.js`.
Ảnh: mỗi asset hai tờ `compare-<tên>-high.jpg` và `compare-<tên>-low.jpg`. Trong mỗi tờ, trái = BEFORE (5b568cd), phải = AFTER (bản làm việc), cùng camera, cùng giờ, cùng mức; mỗi hàng là một góc, tên góc ghi trên ảnh.
Mặc định: 12h, mùa thu, trời quang, dựng hết ở trạng thái xem trước. Chỗ nào khác thì ghi ở từng mục.

## Mục 3. Chuồng gà: `compare-coop-door-*.jpg`
Yêu cầu (B4, B10, bảng chấm): mép gỗ sáng quanh cửa, giữ một khe sáng ở cửa, cho cửa vượt khỏi bóng.
- Khung lỗ cửa đổi từ gỗ tối sang gỗ mới xẻ màu sáng, dày hơn một chút (0,03 thành 0,038).
- Trong lỗ cửa có một mảng nắng vàng rơm ở sát ngưỡng, nhạt dần lên trên.
- Thêm một cánh cửa ván sáng, bản lề ở phía xa hai cầu thang, mở ra ngoài khoảng 0,2: nó thò ra khỏi mái hiên chuồng.
- Ở mức xa nhất (bóng đổ và nhìn xa) khung là ba thanh sáng, cánh cửa là một tấm.
Góc: cận cửa và nhìn từ trên phía cửa. Lưu ý: từ góc mặc định của game, cửa chuồng quay về phía nhà, nên tờ đối chứng `B10/compare-max-z-coop-high.jpg` không thấy cửa; tôi không dựng lại góc đó.

## Mục 3. Bao thóc: `compare-sacks-*.jpg`
Yêu cầu (P2b): một bao tựa nghiêng, một miệng buộc nhô khỏi thanh ngang, chụp ngang tầm máng.
- Bao đứng cạnh rào nay cao 0,5 (trước 0,26): miệng buộc cao hơn thanh ngang trên và đầu nan rào.
- Thêm một bao tựa nghiêng khoảng 29° vào thành dài của máng, ở giữa sân, cách rào.
- Bao nằm dời 0,04 để không chạm bao lớn. Hàm `sack` có thêm tham số `tip` (hướng, góc).
Góc: góc `sacks` của P2b; ngang tầm máng từ phía cổng sân; và nhìn từ phía bến qua hàng rào (phía người chơi thấy ở góc mặc định).

## Mục 3. Sân và thềm: `compare-porch-*.jpg`
Yêu cầu (B7): cột hiên che phần mới thêm; dời chậu lớn nửa bề ngang khỏi trục cột.
Ba chậu trước đây đứng sát hai cột góc và sau hàng con tiện. Nay:
- chậu xạ hương thành chậu lớn (bán kính 0,105, trước 0,07), đặt trên đầu bậc thềm trên, ngoài nắng;
- chậu xô thơm ra mép sàn ở nhịp trống, cách trục cột giữa 0,15 (bán kính chậu 0,07);
- chậu oải hương vào giữa nhịp trái.
Việc này đi xa hơn "nửa bề ngang": chậu lớn rời hẳn hiên. Nếu giám khảo muốn nó ở lại trên sàn hiên thì toạ độ nằm ở `build_porch`, `props.py`.

## Mục 4. Mèo chỉ gió: `compare-vane-*.jpg`
Yêu cầu (B11): vát một mép bắt sáng, đầu và đuôi khác chiều dài rõ, ở xa đọc được hướng.
- Đường bao vẽ lại: thân dài, đầu có hai tai ở một đầu, đuôi dài cong lên ở đầu kia; rộng 0,40, cao 0,36 (trước 0,26 x 0,30).
- Mép vát 0,007 quanh đường bao.
- Mèo đứng trên một thanh mũi tên dài 0,56 có đầu nhọn phía đầu mèo; chữ thập phương hướng hạ xuống dưới thanh đó (trước đây xuyên qua thân).
Góc: hai mặt ở cận (cắt giữa khung) và một góc thấy cả mái nhà. Chỉ chụp 12h, chưa chụp 9h và 16h như B11.

## Mục 4. Đá tảng: `compare-boulders-*.jpg`
Yêu cầu (B7): cỏ che gần hết đường bao; hở một mặt vát và chân tiếp đất ở mỗi cụm, không thêm nhiễu bề mặt.
- Bốn dáng đá có thêm một mặt tách rộng, dốc đứng nên không bám rêu (`boulder(..., face=)` trong `props.py`).
- Trang: cỏ co lại trong một vòng quanh mỗi tảng đá có cỡ trên 0,3 (bán kính vòng = 1,15 lần cỡ đá + 0,32; trụi hẳn ở 70 % trong).
**Phạm vi rộng hơn hai cụm trong ảnh:** vòng đất trống áp dụng cho mọi tảng đá cỡ đó trên đảo, kể cả đá bờ suối (thấy trong tờ bờ suối). Tôi chỉ chụp hai cụm.

## Mục 4. Bờ suối và sen: `compare-stream-bank-*.jpg`
Yêu cầu (B7): bờ cuội và vật nhỏ chìm dưới vệt phản chiếu trắng; giảm tương phản một dải nước quanh vật.
- Trong shader mặt suối, ánh lấp lánh của nắng và trăng còn 14 % ở một dải dọc hai bờ và trong bán kính khoảng 0,6 quanh mỗi lá sen; giữa dòng giữ nguyên.
- Bọt trắng sát bờ giảm từ 0,5 xuống 0,34.
Không đụng đèn lồng suối (B10 đã chấm riêng). Vùng nước lặng quanh năm chỗ sen có cả khi sen chưa mọc (bậc suối dưới 3).
Tờ này cũng cho thấy vòng đất trống quanh hai tảng đá bờ suối (mục đá tảng).

## Mục 4. Bọt và sương chân thác: `compare-waterfall-*.jpg`
Yêu cầu (B8): dải thác thẳng dài, chân thác tan thành đốm; xoè hướng rơi ở 1/4 cuối, làm mềm mép trước khi tan.
- Tấm thác rộng dần nhanh hơn từ khoảng 68 % chiều rơi; các sợi nước giữ nguyên số và toả ra theo bề rộng.
- Mép tấm thác mờ rộng dần theo độ rơi.
- Sương chân thác: rải rộng hơn (0,8 thay cho 0,32), hạt to hơn, nhạt hơn (0,14 thay cho 0,2), trôi tản ra.
Trang đang chạy khi chụp (không đóng băng), nên hạt sương ở hai vế khác nhau. Góc chính diện từ ngoài đảo, không phải góc của B8.

## Mục 4. Mây phép đầu đũa: `compare-wand-cloud-*.jpg`
Yêu cầu (B8): mây trùm đầu và vành mũ; đẩy tâm mây khỏi mặt ít nhất một bề rộng đầu, giữ lõi phép nhỏ.
- Mây tưới cách Tomori 1,8 về phía trước (trước 1,15), thấp hơn (1,85 trên mặt đất, trước 2,1), nhỏ còn 85 %.
- Quầng đầu đũa lúc tưới nhỏ còn 0,10 (trước 0,15); các phép khác giữ 0,15.
Chụp lúc 8h (giờ cô tưới), sau 3,8 giây trang chạy.

## Mục 4. Dây phơi: `compare-laundry-*.jpg`
Yêu cầu (B7): làm võng dây nhẹ và chụp chính diện cùng góc.
- Dây võng 0,16 ở giữa (trước 0,08); dây có 8 đoạn ở gần (trước 6), 4 ở mức giữa (trước 3), 2 ở mức xa (trước 1, thẳng).
- Kẹp, hai mảnh vải nhỏ, ba tấm vải Tomori phơi và chỗ chim sẻ đậu đều theo độ võng mới.
Góc chính diện từ phía trong đảo; mái kho củi lọt vào mép phải khung.

## Mục 4. Bướm đêm: `compare-moth-*.jpg`
Yêu cầu (B6): cánh đọc như hai vệt sáng; cánh trước rộng hơn cánh sau, một đầu tối neo thân.
- Vẽ lại hoạ tiết cánh: cánh trước rộng, cánh sau nhỏ có đuôi ngắn; một mảng tối ở gốc cánh.
- Bướm đêm có thêm thân tối (trước chỉ có hai cánh).
22h. **Cỏ bị ẩn khi chụp** để thấy được con bướm; ảnh là phần giữa khung cắt ra.

## Mục 5. Mây: `compare-cloud-*.jpg`
Yêu cầu (B8): gom thành ba khối lớn lệch cỡ, chừa một khe trời, bóng tím chỉ ở đáy.
- Mỗi đám mây nay là ba đống: một vừa và một lớn liền nhau, một nhỏ đứng tách qua một khe trời.
- Các hạt bóng (màu râm) thấp hơn và nhỏ hơn 20 %, nằm ở đáy từng đống.
Áp dụng cho cả sáu đám mây. Chỉ chụp 12h; chưa chụp 18h và 22h như B8.

## Mục 5. Mưa: `compare-rain-*.jpg`
Yêu cầu (B8): giảm độ đục lớp gần khoảng 1/3, trộn hai độ dài vệt.
- Hạt mưa nằm giữa máy quay và đảo mờ hơn 34 %.
- Một phần ba số vệt ngắn còn 48 %; độ nghiêng của vệt lệch nhau một chút.
Chỉ chụp mưa thường, chưa chụp giông.

## Mục 5. Sương: `compare-fog-*.jpg`
Yêu cầu (B8): mái và cây xa cùng chìm một mức; tập trung sương ở suối và dưới vành, giữ nóc nhà khỏi vùng dày.
- Ngày sương mù: sương theo khoảng cách bắt đầu xa hơn và dày chậm hơn (0,6 đến 2,0 lần khoảng cách máy quay, trước 0,45 đến 1,7).
- Lớp sương thấp trên ao và quanh vành đảo đậm hơn (0,92, trước 0,6).
Không thêm sương dọc luồng suối: lớp sương thấp hiện chỉ có ở ao và vành. 9h, góc mặc định. Sương bình minh (5 đến 8 giờ) không đổi.

## Mục 5. Tinh linh rêu: `compare-mossling-*.jpg`
Yêu cầu (B6, P2b): đốm sáng trải đều như quả cầu sơn; lưng nhiều u bằng nhau; gom sáng thành vài cụm, để vùng má sạch, hạ độ sáng đốm.
- Các đệm rêu gom thành năm cụm (một đệm lớn ở tim mỗi cụm, đệm nhỏ quây quanh); 22 đệm ở gần (trước 30), 12 ở xa (trước 15). Chỉ đệm ở tim cụm màu nhạt.
- Vùng quanh mặt, cả hai má và cằm, không còn đệm; rêu thân ở mặt trước mịn, không lốm đốm; đốm nhạt ở phần còn lại giảm một nửa.
Cỏ bị ẩn khi chụp; ảnh là phần giữa khung cắt ra. Hai vế không cùng chỗ đứng (tinh linh tự đi).

## Mục 5. Mandrake: `compare-mandrake-*.jpg`
Yêu cầu (B6): lúc vùi chỉ còn chùm lá lẫn cây trồng; uốn một lá ra ngoài đường bao và nhấn đất vồng tại gốc.
- **Đã làm:** một lá dài 0,2 (lá thường 0,11) vươn lên rồi toả ngang ra xa khoảng ba lần bán kính chùm lá.
- **Chưa làm: đất vồng tại gốc.** Tôi đã thử gắn các cục đất quanh cổ rễ; lúc vùi chúng nằm khuất dưới lá, không đọc được trong ảnh, nên đã bỏ.
  Muốn có ụ đất thì phải vẽ ở phía trang, tại chỗ con mandrake vùi (nó không nên đi theo khi con vật bước).
Cừu mây bị ẩn khi chụp (nó đi vào khung). Hàng trên là phần giữa khung cắt ra. Chỉ chụp lúc vùi.

## Kiểm tra
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`: `ok script 1 (872731 bytes)`, `0 failed`.
- Smoke (`tools/orchestra/smoke-page.js`) trên bản cuối, đảo mới: `pass: true`, `fail` rỗng, 0 lỗi console (`smoke.json`).
- Ngân sách Thấp, dựng hết (xem trước), góc mặc định, khung có vẽ bóng: 117 lượt vẽ trước và sau (19 bóng, 97 cảnh, 1 khác). Tam giác 367 758 thành 368 292 (`numbers.json`).
- Console sạch (không lỗi, không cảnh báo) ở bốn phiên chụp chính (trước và sau, Cao và Thấp) và hai phiên đo ngân sách. Các phiên chụp lại riêng mandrake tôi không đọc console.
- Ba file đóng gói: so từng lưới với bản 5b568cd, chỉ các lưới sau đổi: `coop`; `porch`, `yard`, `boulder0` đến `boulder3`; `mossling`, `mandrake`. Mọi lưới khác giống hệt.
- `ASSET_V` trong trang đổi từ `b10` sang `a1b` (dòng chú thích cạnh nó yêu cầu đổi mỗi khi một file `dao-*.js` đổi). A1 đã đổi hai file asset mà không đổi số này.

## Chưa làm, và điều đã tìm ra

**Đệm tròn (5,5): không sửa, cần người điều phối quyết.** Vật tròn vàng trong tờ `B9/compare-cloth-cushions-eye-high.jpg` là **ổ bánh mì trên thớt ở bàn ăn**, không phải đệm
(trang ghi bàn ăn có "bread, fruit, candles"; xem `ident-round-cushion-high.jpg`). Đệm ghế thật (`ChairCushion`) là tấm kẻ ca-rô xanh trên ghế, còn `CatCushion` nằm trong giỏ của Nao.
Lời sửa trong phiếu ("hạ tâm, để viền dày ở phía ít chịu lực") áp vào ổ bánh thì sai, nên tôi không đụng tới bánh lẫn đệm. Cần quyết: chấm lại đúng hai tấm đệm, hay sửa ổ bánh cho dễ nhận ra là bánh.

**Lòng đảo theo bậc (5,5): chưa đụng.** Nằm ở `blender/under.py` và shader gầm đảo; cần dựng lại `dao-under.js`.

**Rèm và chăn: chưa làm.** `blender/soft_furnishings.py` và `blender/soft_lod.py` đều mở đầu bằng `read_factory_settings` và đọc tham số dòng lệnh, tức là phải chạy Blender không cửa sổ từ dòng lệnh.
Tôi không chạy được kiểu đó qua Blender đang nối với Vector (lệnh xoá cảnh bị chặn), và không tự mở một Blender khác bằng dòng lệnh.
Điều đã đọc được: rèm ở mức giữa và xa được dựng lại bằng công thức trong `soft_lod.py` (`curtain_panel`, `CURTAIN_GRID`), 5 nếp sâu 0,022: sửa ở đó, và phải bỏ bước lấy pháp tuyến từ rèm dày nếu đổi dáng.
Tấm vàng cuối giường là `Blanket`, một hộp mềm 0,22 x 0,05 x 0,66 trong `soft_furnishings.py`.

**Mandrake, đất vồng tại gốc:** xem mục mandrake.
**"Xác minh riêng" của bảng chấm** (koi, salamander ở Thấp 20h, chuỗi zoom LOD, đom đóm, Iris Xe): chưa làm.

## Lối tắt đã dùng và điều ảnh không chứng minh
- Mọi trạng thái "dựng hết" là `GrowArt.apply` xem trước trên save mới. Mỗi phiên chụp còn đặt `W.grow.pal = 10`, `W.grow.t.house = 3`, `W.grow.t.garden = 4` trên save thử
  (để bướm đêm ra, để Tomori không ngồi ăn kiểu cắm trại ngay trên bậc thềm, và để cô tưới vườn được).
- Chỉ có ảnh tĩnh. Chưa xem chuyển động của thác, mưa, mây, bướm; chưa xem mùa đông và ban đêm cho các asset sửa trong vòng này, trừ bướm đêm.
- `setView` không đưa máy quay lại gần hơn khoảng cách tối thiểu của điều khiển xoay, nên ảnh cận bướm, tinh linh rêu và mandrake là ảnh cắt; chi tiết nhỏ ở đó thấp hơn độ nét thật.
- Con vật ở hai vế đứng ở chỗ khác nhau (gà, tinh linh rêu, mandrake, bướm, koi); khói, hạt sương và hạt mưa cũng khác.
- Các tờ không cùng góc với tờ đối chứng của B6, B7, B8 (các vòng đó không để lại toạ độ máy quay); riêng `sacks-p2b` là đúng góc P2b. Trong mỗi tờ, hai vế cùng góc với nhau.
- Máy chụp: GTX 1660 SUPER, Chromium headless, khung vẽ 1584 x 805.
- Blender: ba script chạy trong tiến trình Blender thứ hai (`A1/stage/pines-scratch.blend`), file đó đang ở trạng thái đã đổi và chưa lưu; không cần lưu. `blender/out/` được ghi lại (không nằm trong git).
- Ảnh lẻ và trang "trước" dùng để chụp (`raw/`, `stage/`) đã xoá sau khi ghép tờ; cách dựng lại ghi trong `tools/README.md`.
