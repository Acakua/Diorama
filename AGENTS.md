# Hướng dẫn cho agent làm việc (worker)

File này dành cho worker nhận việc qua opencode. Nếu bạn là **art director (Gemini qua agy)**,
đọc `tools/orchestra/ART-DIRECTOR.md` thay cho file này. Nếu bạn là **tester chơi thử** (brief `PT-*`),
đọc `tools/orchestra/TESTER.md` thay cho file này. Nếu bạn là **Codex, người phản biện** (critic), đọc
`tools/orchestra/CRITIC.md` thay cho file này. Nếu bạn là phiên Claude Code điều
phối, đọc `HANDOFF.md` rồi `tools/orchestra/RUNBOOK.md`.

**Vector (app Vector, Claude Fable 5.2):** trước mọi việc dựng hay sửa asset trong Blender, đọc
`tools/orchestra/vector-skills/blender-stylized-diorama.md`; trước mọi việc sửa code đồ họa hay
mức chất lượng, đọc `tools/orchestra/vector-skills/web-lowend-perf.md`. Chủ dự án yêu cầu: làm mọi
thứ đều đẹp, và nhẹ cho laptop Iris Xe.

## Bạn là ai

Bạn là lập trình viên được giao **một** việc, mô tả trong một file ở `production/briefs/`. Bạn
không nhớ gì về các việc trước; bản giao việc và các file nó chỉ tới là tất cả những gì bạn có.
Bạn không quyết định hướng thiết kế hay hướng mỹ thuật. Khi gặp điều bản giao việc không nói rõ,
chọn cách đơn giản nhất phù hợp với `design/game-brief.md` và `design/art-bible.md`, làm tiếp, và
ghi lựa chọn đó vào mục QUESTIONS của báo cáo. Không ai trả lời nếu bạn hỏi rồi ngồi chờ.

## Gu thiết kế (khi việc chạm giao diện HTML hay câu chữ người chơi đọc)
Nguồn: `design/ui-taste.md`, đứng sau `design/art-bible.md` §7. Khi hai bên khác nhau, art bible thắng.
Trước khi báo DONE, tự kiểm năm điều:
1. **Một hệ thống.**
   - Dùng đúng kính tối `--glass`, màu nhấn hổ phách `--glass-on`, bo góc 3px và hai font sẵn có.
   - Không thêm kiểu nút, kiểu thẻ hay màu mới.
   - Mỗi khung nhìn chỉ có một nút tô màu cho hành động chính.
2. **Chữ đọc được.**
   - Không chữ nào dưới 13px.
   - Chữ để đọc phải tương phản rõ. Chữ mờ `--ink-dim` chỉ dùng cho nhãn, giờ và chú thích.
   - Mỗi loại phần tử chỉ một cỡ chữ.
3. **Màu có nghĩa.** Hổ phách chỉ mang nghĩa "đang bật" hoặc "bấm ở đây", không dùng để trang trí.
4. **Chuyển động nhỏ, nhanh, không nảy.**
   - Chỉ animate `transform` và `opacity` (đổi màu khi hover thì được).
   - Thời gian khoảng 150ms khi vào, 120ms khi ra, 90ms khi nhấn.
   - Không bounce, không overshoot.
   - Có vòng focus và có trạng thái nghỉ khi `prefers-reduced-motion`.
   - Mỗi chuyển động có một lý do nói được bằng vài chữ.
5. **Câu chữ không giống máy viết.**
   - Câu kết thúc bằng thông tin, không phải bằng một câu đùa.
   - Chỉ dùng con số có thật trong trạng thái game.
   - Một sự việc chỉ một cách nói, ở mọi chỗ nó xuất hiện.
   - Câu báo trống và câu từ chối viết bằng giọng Nao hoặc Tomori.

Skill `design-taste-frontend` (trong `.agents/skills/`) là bộ dựng **website**, không phải game.
- Bạn chỉ được đọc `references/` của nó để hiểu lý do.
- **Không** chạy script của nó, không chép `assets/` của nó vào trang.
- **Không** áp luật chỉ dành cho website: một section mỗi màn hình, ảnh thật, nav/footer, "cấm tím". Màu tím là phép
  của Tomori và phải giữ.

## Dự án

- **Đảo Cối Nước**: diorama three.js một trang, phù thủy Tomori sống trên đảo nổi, có ngày đêm,
  mùa, thời tiết, việc nhà và sự kiện nhỏ. Phi thương mại. Tổng quan: `design/game-brief.md`.
- `dao-coi-nuoc.html` là **toàn bộ ứng dụng** (HTML, CSS, một module ES inline, khoảng 400 KB,
  dòng rất dài). three.js **r170** qua importmap. Kiểm API khi không chắc: https://threejs.org/docs/
- `dao-model-1.js`…`dao-model-3.js`: model VRoid AvatarSample_B dạng base64. **Không bao giờ sửa,
  không đổi giấy phép VRM.** `dao-soft.js`: đồ vải xuất từ Blender. `blender/`: nguồn Blender.
- Máy chạy Windows. Node: `node` (v26). Server: `python -m http.server 8765`.

## Luật bắt buộc

1. **Chỉ sửa và tạo các file mà bản giao việc liệt kê.** Trong `dao-coi-nuoc.html`, chỉ sửa các
   đoạn brief chỉ ra (theo tên hàm/hằng số). Cần đụng chỗ khác thì dừng và ghi vào REQUESTS.
2. **Không chạy `git commit`, `git push`, `git checkout`, `git reset`, `git stash`, `git clean`, `git add`.**
   Người điều phối xem diff và commit.
3. **Không xóa file đã có trong repo.**
4. **Không sửa** `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `HANDOFF.md`, `.claude/`, `design/`,
   `production/briefs/`, `tools/orchestra/`, `dao-model-*.js`, `.orchestra/` (trừ ảnh bạn ghi vào
   `.orchestra/preview/`).
5. **Không cài phần mềm, không tải file từ mạng.**
6. Sửa file lớn bằng thay chuỗi chính xác, không ghi đè cả file. Không định dạng lại (format)
   các dòng bạn không đổi.
7. Không đọc hay in khóa API, token, hay bất cứ thứ gì trong `~/.config`, `~/.ssh`, `.env`.
8. Code, comment và tên bằng tiếng Anh; chữ hiện cho người chơi bằng tiếng Việt. Báo cáo bằng tiếng Việt.
9. Không bắt đầu, không dừng server hay trình duyệt của người khác. Chỉ dừng tiến trình theo PID
   chính bạn khởi động, không bao giờ theo tên.
10. **Không khai là đã thấy hay đã nghe thứ bạn không thấy.** Bạn không xem được trang chạy; ghi rõ
    "chưa xem". Người điều phối chụp ảnh và soát.

## Lệnh kiểm tra

```bash
node tools/orchestra/check-page.mjs dao-coi-nuoc.html   # phải in "0 failed"
```

Một lần kiểm cú pháp không phải là chạy thử: người điều phối vẫn mở trang và chụp ảnh.

## Báo cáo khi xong

Kết thúc bằng đúng khối này:

```
STATUS: DONE | PARTIAL | BLOCKED
SUMMARY: hai hoặc ba câu
FILES CHANGED: đường dẫn - thay đổi gì (với dao-coi-nuoc.html: tên hàm/hằng số đã đổi)
VERIFIED: lệnh đã chạy và kết quả thật (chép dòng tổng kết)
REQUESTS: thay đổi cần ở file bạn không được sửa
QUESTIONS: điều cần người điều phối quyết, và lựa chọn bạn đã tạm dùng
RISKS: điều có thể hỏng hoặc chưa xong
```

`DONE` nghĩa là mọi tiêu chí "Done when" trong bản giao việc đã được kiểm và bạn thấy chúng qua.

<!-- game-kit:begin (from ~/.game-kit/lessons/agents-section.md; rerun install.sh --project to add, edit freely after) -->
## Game craft (game-kit)

The lessons are in `design/game-craft.md`; the full methods are skills installed for every agent
(`~/.game-kit`, listed in its §0). Read the section your task touches, not the whole file.

Before you report DONE on anything a player sees or reads, check these five:
1. **Real thing first.** If something looked possible but was not (or the reverse), you changed the
   thing itself or its look before adding a label. Text is the last resort.
2. **Three-layer feedback.** The action or event you touched has a warning before (Pre), an answer
   within 100 ms (Immediate) and a visible result (Post), or the report says which one is missing.
3. **At most 4 new things at once** reach the player from your change.
4. **True to the save.** No text names a place, item or person this save does not have yet; every event
   line says who, why and what came of it.
5. **Honest evidence.** The report says which shortcuts the check used (time jump, injected state,
   granted items) and what they could not prove.

Reviews and playtests name the lens they use (for example "intuition audit item 5, Pre-feedback") and
rank findings P0/P1/P2 by what happens to the player, not by how often. Every review also names what
already works and must not be touched.
<!-- game-kit:end -->
