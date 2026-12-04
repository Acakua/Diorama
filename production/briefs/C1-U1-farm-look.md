# C1 + U1: nhân vật và giao diện kiểu game nông trại (2026-12-05)

Chủ dự án: "cải thiện cả model, quần áo nhân vật và thiết kế lại UI mới cho phù hợp với game nông trại, các icon cũng
cần phải thiết kế lại hết". Gameplay đã định hướng kiểu game nông trại (`design/game-brief.md`).
Mỗi phần do một phiên Vector Fable 5.2 làm; một phiên Vector Astra 6.2 chấm ảnh (`tools/orchestra/ART-JUDGE.md`).

## Luật chung
- Thư mục `C:\Users\Admin\Desktop\diorama`. **Không sửa `dao-coi-nuoc.html`** cho tới khi người điều phối báo
  "được nhập vào trang" (một phiên khác đang sửa file đó). Trước đó làm ở file và thư mục riêng ghi dưới đây.
- Không commit, không git thay đổi gì. Mỗi phiên một `PT_PORT` riêng (C1: 9383, U1: 9384) và thư mục bằng chứng riêng.
- Đẹp là mục tiêu (`tools/orchestra/vector-skills/blender-stylized-diorama.md`, `design/art-bible.md`); nhẹ là điều kiện:
  LOD, atlas, gộp lượt vẽ; ngân sách khung ở mức Thấp ≤150 lượt vẽ. Laptop Iris Xe của chủ dự án đang ở 16,8 ms/khung ở Thấp.
- Xong mỗi đợt: ảnh so sánh trước/sau vào thư mục bằng chứng, `notes.md`, rồi báo người điều phối để phiên Astra chấm.
  Sửa theo nhận xét P1/P2 của giám khảo tới khi không còn P1.

## C1: Tomori (model và quần áo) — bằng chứng `production/qa/evidence/C1/`
- Model là VRoid AvatarSample_B (`dao-model-1/2/3.js`, nạp bằng `loadVRM`, tô màu bằng `styleLinh` và trang phục theo mùa).
  Giấy phép: được sửa, phi thương mại; **không bao giờ đổi licence VRM sang CC0**, không bán lại, không ngụ ý pixiv bảo trợ.
- Hướng: phù thủy nông trại ấm áp, dễ thương, đọc rõ ở góc xa (khoảng 67 đơn vị) và đẹp ở góc cận. Ví dụ: mũ rộng vành
  bằng rơm hoặc nỉ có dải vải, áo và tạp dề làm vườn có túi, ống tay xắn, ủng hoặc giày vải, khăn; đổi theo mùa như hiện nay.
  Tự quyết chi tiết, miễn hợp art bible.
- Cách làm do bạn chọn và ghi lý do: sửa VRM trong Blender thành bản dẫn xuất (file mới, ví dụ `dao-tomori.js`, giữ nguyên
  meta và licence), hoặc giữ thân VRM và gắn trang phục glTF làm trong Blender vào xương. File gốc `dao-model-*.js` giữ nguyên.
- Giữ các hoạt cảnh, viền (outline), mặt và tóc đang chạy. Đo tam giác và lượt vẽ trước/sau.
- Làm trong Blender và trang thử riêng (`prototypes/c1-tomori/`), sau đó viết `code-notes.md` mô tả cách nhập vào trang.

## U1: giao diện và bộ icon nông trại — bằng chứng `production/qa/evidence/U1/`
- Thiết kế lại toàn bộ UI cho hợp game nông trại: thanh tài nguyên trên cùng, Sổ của Nao và các tab, thẻ (bản tin sáng,
  khách, đơn hàng), dấu trên đảo, nút tốc độ, bảng hiệu năng, thông báo. Đọc `design/ux/redesign-v2.md` và UI hiện tại.
- Vẽ lại **toàn bộ icon** thành một bộ thống nhất (SVG, cùng nét, cùng lưới, đọc được ở 16–24 px): xu, tinh thể, củi, trứng,
  cá, thuốc, món nấu, hạt giống, cấp đảo, vòm, tháp, khách, rương, hạc, sổ, nhật ký, máy quay, cài đặt, trợ giúp...
- Giữ chữ tiếng Việt đọc rõ, chạy được ở màn hẹp 412 px, không chặn đảo.
- Làm trước ở `prototypes/u1-farm-ui/` (trang HTML riêng dựng lại các màn chính với dữ liệu mẫu) và `assets/ui/icons/`.
  Viết `design/ux/farm-ui.md` (bảng màu UI, chữ, khoảng cách, thành phần). Sau khi được duyệt mới nhập vào trang.

## Mốc "trước" của giám khảo (2026-12-05)
Đọc `production/art/baseline-astra.md` (Astra: U1 5,1/10, C1 6,0/10, VERDICT FAIL). Sửa hết P1 của phần mình
(U1-01, U1-02, U1-03 / C1-01) và theo P2 nếu được; chụp đúng các tình huống mục "Bằng chứng cần cho lần chấm sau".
