# Bộ icon nông trại (U1)

88 hình cho giao diện Đảo Cối Nước. Luật vẽ và cách dùng: `design/ux/farm-ui.md` mục 5. Xem cả bộ: `prototypes/u1-farm-ui/icons.html`.

| File | Là gì |
|---|---|
| `build_icons.py` | **nguồn của cả bộ**; sửa hình ở đây rồi chạy `python assets/ui/icons/build_icons.py` |
| `svg/<tên>.svg` | bản màu, viền mực `#392d24` |
| `line/<tên>.svg` | bản một màu, chỉ có nét, `stroke="currentColor"` |
| `icons.js` | `FARM_ICON` (tên → nội dung svg) và `farmIcon(tên, lớp)` trả về `<svg class="ic">` nội tuyến; trang game dùng file này |
| `sprite.svg` | mọi hình bản màu dạng `<symbol id="i-<tên>">`, cho trang tĩnh |
| `icons.json` | tên, nhãn tiếng Việt, nhóm, chế độ mặc định (màu hay một màu) |

Mọi file trừ `build_icons.py` và file này đều do script sinh ra; đừng sửa tay.

## Luật có máy kiểm

Sau khi sửa hình, chạy lại phép kiểm (`production/qa/evidence/U1/tools/icon-audit.js`, cách chạy trong README cùng thư mục):

- mọi nét nằm trong vùng vẽ 2..22 của lưới 24;
- ở 16 px mỗi hình còn nhiều nhất **một** nét trong. Nét trong thứ hai trở đi mang lớp `d2` và tự ẩn ở 16 px.

Kết quả đợt 2 (`production/qa/evidence/U1/icon-audit.json`): 88/88 trong vùng vẽ, 88/88 đạt luật nét trong. Ba hình có thêm
chấm đặc và được ghi rõ: ma sương và Nao (hai chấm mắt), sổ (gáy và một dấu chân).

## Lớp trong svg

| Lớp | Nghĩa |
|---|---|
| `k` | mảng màu phẳng, nằm dưới nét |
| `ln` | nét viền, `currentColor` |
| `so` | mảng đặc cùng màu nét (chấm mắt, lỗ) |
| `in` | nét nằm trên mảng màu; trên kính và gỗ lấy màu `--ic-in` để không lẫn vào mảng sáng |
| `d2` | chi tiết thứ hai, ẩn ở 16 px |
| `.mono` (trên `<svg>`) | ẩn mảng màu, chỉ còn nét |
