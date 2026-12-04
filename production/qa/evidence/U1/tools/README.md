# Công cụ chụp và kiểm của U1

Mọi thứ ở đây chỉ đọc trang và chụp ảnh; không file nào của game bị sửa.

## Mở trình duyệt thử

```
PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs start U1 --fresh
…
PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs stop
```

## File

| File | Việc |
|---|---|
| `shoot.mjs <plan.json>` | điều khiển Chrome không giao diện ở cổng 9384: đặt cỡ, mở trang, chạy script, bấm, chụp. Mỗi bước in một dòng JSON |
| `u1_helpers.py` | phía Python: `shoot_scenes`, `audit_layout`, `audit_contrast`, `audit_icons`, `shoot_icons`, ghép ảnh |
| `build_compare.py` | dựng lại 19 tờ `compare-*.jpg/png` từ `before/` và `after/` |
| `layout-audit.js` | chạy trong trang thử, trả về số đo bố cục của màn đang mở (luật bên dưới) |
| `contrast-audit.js` | chạy trong trang thử, đo tương phản từng dòng chữ đang hiện |
| `icon-audit.js` | chạy trong `icons.html`, đo vùng vẽ và đếm nét trong của 88 icon |
| `played.js` | dựng một đảo giữa game trên trang thật cho ảnh "trước" và ảnh nền (gọi `__dao`, không sửa file nào) |
| `closeup.js` | chụp cận cảnh thuyền và hạc ở worktree gameplay cho ảnh nền `sign-*` |
| `plans/*.json` | các lượt đã chạy: `before-*` (trang thật), `gameplay-*` và `plates-412` (ảnh nền), `proto*` (trang thử), `*-audit` |
| `plans/proto-orders-pair.json` | đợt 3: mở `ledger-trade` (3/3) và `ledger-trade-sent` (2/3) ở 1600 và 412, cuộn Sổ tới khối «Hạc giấy mang tới» + hai đơn mới, chụp `after/ledger-trade*-scrolled-*.jpg` |
| `plans/locked-rule-control.json` | đợt 3: luật `locked` trên hai trạng thái đơn, và một lượt đối chứng dựng lại lỗi của đợt 2 ngay trong trang (không sửa file) → `locked-rule-control.json` |
| `plans/click-through.json` | đợt 3: bấm «Gửi hàng» ở 3/3 → màn 2/3; bấm biển củi → thẻ chỗ làm |
| `round2-src/` | bản sao `farm-ui.js` và `farm-ui.css` của đợt 2, để so với bản đợt 3 |

## Chạy lại ảnh "sau" và ba phép kiểm

```python
import sys; sys.path.insert(0, "production/qa/evidence/U1/tools")
from u1_helpers import *
shoot_scenes(scene_names(), (1600, 900), "1600")
shoot_scenes([n for n in scene_names() if not n.startswith("sign-") and n != "crane-arriving"], (412, 860), "412")
layout = audit_layout()      # → layout-audit.json, 38 màn × 3 cỡ (đợt 3 thêm ledger-trade-sent và spot-held)
contrast = audit_contrast()  # → contrast-audit.json, 38 màn × 2 cỡ
shoot_icons()                # → after/icons-sheet.png
```

rồi `python production/qa/evidence/U1/tools/build_compare.py`.

## Luật mà `layout-audit.js` kiểm trên từng màn

1. `primary`: nhiều nhất một nút hổ phách (`.go`) đang thấy.
2. `strip`: không thẻ, phiếu, biển, bảng nào nằm đè lên đồng hồ, lời kể, dải tốc độ.
3. `signs`: biển và biên nhận cách mép ít nhất 12 px ở màn hẹp (8 px ở máy bàn), không bị cắt, không đè nhau, không nằm dưới
   phiếu của Nao hay băng đêm. Biển nằm dưới một bảng người chơi tự mở (sổ, nhật ký, bản tin, «Thêm») được liệt kê ở
   `underOpenPanel`, không tính là lỗi.
4. `inside`: mọi thẻ, phiếu, bảng nằm trọn trong khung.
5. `targets`: mọi nút cao và rộng ít nhất 44 px ở màn hẹp, 28 px ở máy bàn.
6. `type`: không chữ nào dưới 12 px (trang hiện không có chữ nào dưới 13 px).
7. `clip`: không chữ nào bị cắt bởi hộp của nó; trang không cuộn ngang.
8. `sheet`, `book` (màn hẹp): phiếu mở cao nhiều nhất 45% (70% khi đã kéo), nút đóng trong khung, lời kể đã gập; sổ cao 70%.
9. `locked` **(đợt 3)**: thứ đã đóng không có nút mở, nút khóa nào cũng có lý do. Cụ thể: hàng `li.shut` và danh sách
   `[data-closed]` không chứa nút hành động nào còn bấm được; danh sách đứng ngay dưới một dòng ghi chú có icon khóa cũng
   vậy, dù có đánh dấu hay không; lý do có icon khóa (`.why`) thì nút cạnh nó hoặc ngay dưới nó phải khóa; mỗi nút khóa
   phải có lý do cạnh nó, ngay trên nó, ở đầu danh sách của nó, hoặc tự mang icon khóa. Luật này xét cả phần Sổ đang
   cuộn khuất. Nó đọc cấu trúc trang, không biết luật chơi: nó không tự biết Sổ chứa được mấy đơn.

Đợt 3 cũng sửa luật `signs`: biên nhận nằm trong Sổ được coi là một phần của Sổ (như biên nhận trong thẻ và trong phiếu),
không còn bị tính là «đè lên biển» khi biển nằm dưới Sổ đang mở.

`contrast-audit.js`: màu chữ và chồng nền lấy từ `getComputedStyle`; nền không đặc thì ghép lên điểm ảnh sáng nhất (với chữ
sáng) hoặc tối nhất (với chữ sẫm) của ảnh đảo ngay dưới dòng chữ. Đích 4,5:1 cho chữ thường, 3:1 cho chữ từ 24 px. Nó không
tính bóng chữ và `backdrop-filter` (cả hai chỉ làm chữ dễ đọc hơn). Nó cũng không tính `filter: brightness(.86)` của biển gỗ
ban đêm; tính tay cho trường hợp đó: chữ chính 8,2 → 6,9:1, chữ phụ 5,7 → 4,9:1.
