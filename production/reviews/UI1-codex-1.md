## LEARN

- **Một hệ thống:** giữ kính tối, màu hổ phách, bo 3px và cặp Literata/Be Vietnam Pro. Skill củng cố việc dùng một kiểu nút, nhưng luật một nút tô màu cho mỗi khung nhìn của game mới là chuẩn áp dụng.
- **Chữ đọc được:** chữ người chơi cần đọc phải rõ và đủ lớn; màu mờ dành cho nhãn, giờ và chú thích. Không áp nguyên mức 16px của website, nhưng chữ dưới 13px vẫn là vấn đề theo checklist của game.
- **Màu có nghĩa:** hổ phách báo trạng thái bật hoặc chỗ có thể bấm. Không áp quy tắc website “90–95% trung tính” như luật cứng; art bible cho phép màu phép thuật tím.
- **Chuyển động:** tương tác nên có phản hồi ngắn, có lý do và có trạng thái giảm chuyển động. Không yêu cầu hero entrance, dealt moment hay chuyển động ảnh của website.
- **Câu chữ:** tìm cụm lặp, câu chung chung hoặc thông tin không giúp người chơi hiểu việc gì xảy ra; không kết luận chỉ từ một câu có vẻ khuôn mẫu.
- **Tài liệu ví dụ:** Airbnb và 1win cho thấy DESIGN.md mô tả token, thành phần, rồi nêu các lựa chọn nên và không nên; chúng là ví dụ về cách lập luận, không phải mẫu để áp phong cách vào game.
- **Skill design-taste-frontend được cung cấp trong phiên này.** Tôi đã đọc `system.md`, `motion.md`, `copy-tells.md` và dùng các lý do phía sau quy tắc theo lens của game; art bible §7 được ưu tiên khi hai bên khác nhau.

## FINDINGS

### C1: Chữ phụ trong Sổ nhỏ hơn ngưỡng đọc của game

- Severity: MAJOR
- Pillar / priority: Serenity / core loop
- Evidence: `dao-coi-nuoc.html`, selectors `#ledger .row .meta`, `#ledger .row .info`, `#ledger .why`, `#ledger .gNext`, `#ledger .gAlbum .alRow` đặt chữ ở 12px; `#lStore span` là 10.5px. Ảnh `production/qa/evidence/GD1/20-R6-ledger-full-list.jpg` cho thấy nhiều dòng thông tin phụ và nhãn kho cùng xuất hiện trong một bảng cuộn dài.
- Why it matters for the player: Giá, nguyên liệu cần có, lý do chưa thể làm và số lượng trong kho giúp người chơi quyết định bước tiếp theo. Khi các dòng đó nhỏ và mờ hơn tên mục, người chơi phải rà kỹ từng hàng trong bảng vốn đã dày.
- Smallest fix: Nâng chữ thông tin cần đọc lên ít nhất 13px, ưu tiên `--ink` cho điều kiện hoặc số lượng quyết định hành động; giữ cỡ nhỏ chỉ cho nhãn thực sự phụ.

### C2: Nút và nhãn trạng thái cũng dưới 13px

- Severity: MINOR
- Pillar / priority: Serenity / core loop
- Evidence: `dao-coi-nuoc.html`, selector `button` đặt chữ 12.5px; các nút con ở `#ledger .row .acts button` và `#ledger #lDef button` là 12px. `.hint` là 12px, `#stDay` 12px. Ảnh `production/qa/evidence/GD1/07-R1-opens-lines.jpg` cho thấy nhiều nút hành động trong bảng cùng lúc.
- Why it matters for the player: Các nút như “Dựng”, “Xem chỗ” và “Gửi hàng” là lựa chọn thao tác trực tiếp. Chữ nhỏ làm chúng khó quét nhanh, nhất là khi nhiều nút cạnh nhau.
- Smallest fix: Đưa chữ nút và trạng thái quan trọng lên 13px trở lên; giữ kích thước nút và họ nút hiện có.

## ĐIỀU TỐT CẦN GIỮ

- Nền kính tối và viền mảnh giữ chữ HUD tách khỏi cảnh; bảng Sổ dùng cùng chất liệu khi mở.
- Hổ phách có vai trò trạng thái dễ hiểu: tab đang chọn, nút hành động có thể thực hiện và dấu báo mục mới.
- Serif dùng cho câu trạng thái và nhật ký tạo giọng kể riêng; sans dành cho điều khiển và thông tin hệ thống.
- Nhật ký ghi sự kiện cùng giờ, còn bảng Sổ chia nội dung theo tab, giúp tra lại diễn biến và tìm nhóm việc.
- Vòng focus nhìn thấy được qua `button:focus-visible,input:focus-visible`.

## CLOSING

OPEN BLOCKER: 0
OPEN MAJOR: 1
OPEN MINOR: 1
VERDICT: CONTINUE