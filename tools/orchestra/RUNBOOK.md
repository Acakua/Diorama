# Điều hành worker — sổ tay cho phiên Claude Code (Đảo Cối Nước)

*Chép từ `D:\Game3\godot-open-rts\tools\orchestra\RUNBOOK.md` (Game3) ngày 2026-11-26, viết lại
cho diorama three.js và thêm art director Gemini. Phiên điều phối nào cũng đọc hết file này một
lần trước khi giao việc, rồi **chỉ làm theo nó**.*

Bạn (Claude Code) là **người điều hành** (trưởng phòng). Worker là các model chạy qua
`opencode`; **art director là Gemini 4 Hydrogen chạy qua `agy`**. Bạn viết brief, chạy worker ở
chế độ nền, soát kết quả bằng chính tay mình (chạy kiểm, đọc diff, chụp ảnh), rồi mới báo người
dùng và commit. Báo cáo của worker là lời khai, không phải bằng chứng.

## 00. Vector thay worker (người dùng chốt, 2026-12-03)

> "thay vì dùng các worker thì hãy dùng vector cho việc xây dựng dự án diorama"

Từ 2026-12-03 việc dựng dự án giao cho **Vector** thay cho các worker opencode/Codex. Các mục
dưới đây về worker (2, 3, run-worker.sh) chỉ còn là đường lui khi Vector không dùng được.
Luật 2026-12-01 vẫn giữ: Claude Code được tự sửa mã trang khi nhanh hơn.

- **Vector là gì:** app desktop `C:\Users\Admin\AppData\Local\Vector\Vector.exe` (Vector Copilot
  LLC, Electron, bản 0.1.3), một trợ lý chat CAD/3D. Ô chọn model để **Claude Fable 5.2 High**.
  Không có CLI hay API: Claude Code điều khiển nó bằng computer use (gõ yêu cầu, chờ, chụp màn hình
  đọc kết quả).
- **Quyền computer use:** xin cả `Vector` và `vector.exe` (cửa sổ thuộc tiến trình con). Cửa sổ có
  thể nằm ở màn hình VX2758A-2K hoặc S22D300: chụp cả hai nếu không thấy. Game toàn màn hình (TFT,
  LoL) giữ tiêu điểm thì Windows chặn chuột/phím (UIPI): nhờ người dùng thu nhỏ game.
- **Nối Blender:** Blender 5.2.3 nằm ở `D:\Blender\blender.exe`. Registry vẫn ghi chỗ cài cũ `D:\`
  nên Vector chỉ thấy Blender khi nó **đang chạy**: mở Blender trước
  (`Start-Process D:\Blender\blender.exe -WorkingDirectory D:\Blender`), rồi Settings → Integrations
  của Vector báo Blender "Connected". Vector cài add-on `vector_blender` và chạy script `bpy` trong
  Blender qua một cổng cục bộ. Thử đầu tiên (đọc scene mặc định) đúng:
  `production/qa/evidence/vector-blender-connected-2026-12-03.jpg`.
- **Giao việc:** mỗi yêu cầu cho Vector là một brief ngắn (mục 4) dán vào ô chat: mục tiêu, file
  được sửa, giá trị cụ thể, điều kiện xong. Hợp nhất với việc dựng/sửa mô hình trong Blender
  (`blender/`, xuất glTF cho `dao-soft.js`). Việc sửa `dao-coi-nuoc.html` qua Vector chưa thử:
  Vector chưa gắn thư mục dự án ("No project"), nên thử trên một việc nhỏ trước.
- **Gemini chấm ảnh (chỉ đọc), 2026-12-03:** `--dangerously-skip-permissions` bị bộ lọc an toàn
  của Claude Code chặn. Cách chạy được: chép ảnh vào `production/qa/evidence/<vòng>/` (agy không
  thấy `.orchestra/`), đưa **đường dẫn tuyệt đối** trong lời nhắc, dặn "mở ảnh bằng công cụ xem
  file, không chạy lệnh, không sửa file", và cho quyền đọc thôi:
  `agy -p "<lời nhắc>" --model gemini-4-hydrogen-high --settings '{"permissions":{"allow":["read(*)","read_file(*)","view_file(*)","view(*)"],"deny":["command(*)","write(*)","edit(*)"]}}'`.
  Gemini hết hạn mức thì đưa việc chấm cho Vector.
- **Soát như cũ:** lời báo của Vector là lời khai. Claude Code tự đọc `git diff`, chạy check-page,
  mở trang, chụp ảnh (mục 5, 7) rồi mới báo người dùng và commit.

## 0. Luật gốc (người dùng chốt, 2026-11-26)

1. **Trưởng phòng chỉ điều hành.** Không tự viết hay sửa code trang, shader, CSS, asset, kể cả
   một dòng. Mọi việc đó đi qua brief cho worker hoặc art director.
2. **Art director (Gemini) có quyền mỹ thuật:** viết `design/art-bible.md`, chấm ảnh chụp, và
   **được sửa phần mỹ thuật** trong `dao-coi-nuoc.html` (màu, ánh sáng, vật liệu, shader nhìn,
   texture vẽ canvas, hình khối cảnh, hạt/thời tiết, màu chữ UI). Ranh giới: `ART-DIRECTOR.md`.
   Mọi việc phải *nhìn* đều theo art bible; lời phán của art director thắng worker về mỹ thuật.
   Bất đồng giữa art director và yêu cầu kỹ thuật (hiệu năng, logic) thì hỏi người dùng.
3. Trưởng phòng được tự làm: `design/*` trừ art bible, `production/*` (brief, kế hoạch, báo cáo
   QA, ảnh bằng chứng), `HANDOFF.md`, `CLAUDE.md`, file trong `tools/orchestra/`, ảnh chụp trong
   `.orchestra/` (không commit), mọi lệnh git, chạy server/trình duyệt để kiểm.
4. Worker sửa hỏng **hai lần** thì đổi model khác (mạnh hơn hoặc khác họ) với brief rõ hơn.
   Không tự làm thay.
5. Mỗi vòng chỉ **một** worker được sửa `dao-coi-nuoc.html` (file duy nhất, mọi việc đều đụng nó).

## 1. Mỗi phiên, theo thứ tự

1. Đọc `HANDOFF.md`, rồi `design/game-brief.md` và `design/art-bible.md`.
2. Việc mới: viết brief trong `production/briefs/<mã>.md` (mục 4), kế hoạch vòng trong
   `production/plans/<mốc>.md` nếu nhiều việc.
3. Giao việc theo vòng (mục 5). Cuối phiên: cập nhật `HANDOFF.md` và mục 10 file này.

## 2. Đội

| Chức vụ | Model | Chạy bằng | Nhìn ảnh | Dùng cho |
|---|---|---|---|---|
| **`vector`** (chính, từ 2026-12-03) | Claude Fable 5.2 High | app Vector, computer use | có | Dựng dự án; Blender qua tích hợp của Vector (mục 00). |
| `art-director` | `gemini-4-hydrogen-high` | agy | có | Art bible, chấm ảnh, sửa mỹ thuật. |
| `art-director-max` | `gemini-4-hydrogen-xhigh` | agy | có | Art bible lần đầu, ca khó. Chậm hơn. |
| `art-gemini-fast` | `gemini-4-hydrogen-low` | agy | có | Vòng chỉnh nhanh đã có lời chê cụ thể (flash-high đã rời agy, 2026-12-01). |
| `coder` / `builder` | BytePlus deepseek-v4-pro / ark-code | opencode | không | Logic, hệ thống, ghép nối. |
| `art` / `ui` / `qa` | BytePlus seed-2-0 / deepseek-flash | opencode | có | Đồ họa theo lời art director, UI, soát. |
| `free-*`, `reserve` | opencode Zen miễn phí | opencode | tùy | Khi BytePlus hết hạn mức. |

Bảng model đầy đủ: `tools/orchestra/roles.conf`. Số đo các model opencode: RUNBOOK của Game3 §2.

- **Kiểm lại 2026-12-01:** BytePlus hết hạn mức tháng tới 2026-12-17; agy (mọi mức Gemini) hết tới khoảng 2026-12-03 14:00.
  Tới lúc đó dùng `free-*`. Đội free mới và số đo ngắn: chú thích trong `roles.conf`.
  Gọi thẳng vai `free-*`: một lần thử, BytePlus treo 300 s không in gì nên cơ chế tự chuyển của `run-worker.sh` không chạy.
- Model free hay treo khi chạy 2–3 việc cùng lúc: chạy lần lượt. Không chạy hai worker BytePlus cùng lúc.
- Người soát phải khác họ với người viết: Gemini sửa mỹ thuật thì worker `qa` (opencode) hoặc
  trưởng phòng soát; worker opencode làm đồ họa thì art director phán.
- `agy` dùng tài khoản Google của người dùng (hạn mức Antigravity), không cần khóa API.

## 3. Lệnh chạy

Luôn từ gốc repo, **ở chế độ nền** (`run_in_background: true`), mỗi worker một lệnh Bash:

```bash
bash tools/orchestra/run-worker.sh <chức vụ | provider/model | agy/model> <brief.md> [thư mục] [-- cờ thêm]
```

- Với `agy/*`: script chạy `agy -p <lời nhắc> --model <m> --dangerously-skip-permissions` từ gốc
  repo; lời nhắc mặc định bảo Gemini đọc `tools/orchestra/ART-DIRECTOR.md` rồi brief. `agy` không
  in gì tới khi xong lượt, nên log trống lúc đang chạy là bình thường; log nội bộ ở `<log>.agy`.
- Với opencode: như Game3 (`opencode run --auto`, nạp `ARK_API_KEY` từ biến môi trường User).
- Biến: `WORKER_TIMEOUT` (giây, mặc định 1500; art bible nên 2400), `WORKER_PROMPT`, `WORKER_FALLBACK`.
- Trả việc về: chạy lại từ đầu với lời nhắc ngắn chỉ tới file `.orchestra/fb_<mã>.txt` (lời chê
  đánh số) và đường dẫn ảnh; không nối phiên cũ.
- Worker opencode treo (log < 200 byte sau 10 phút): `run-retry.sh` hoặc dừng đúng PID theo dòng
  lệnh chứa tên brief. Không bao giờ dừng theo tên tiến trình.

## 4. Viết brief

Brief bằng **tiếng Anh**, 50–100 dòng, trong `production/briefs/`:

```markdown
# <mã> — <tên việc>
## Objective        khi xong thì điều gì phải đúng, và vì sao
## Read first       file và mục cần đọc (với dao-coi-nuoc.html: tên hàm/hằng số, số dòng neo)
## Files you may change   đường dẫn chính xác; với dao-coi-nuoc.html: những hàm/hằng số nào
## Spec             giá trị, hex, chữ ký hàm, ví dụ
## Steps            từng bước
## Constraints      không được đổi gì; bẫy đã biết (mục 9)
## Done when        lệnh chạy được + đầu ra mong đợi
## Return           khối báo cáo (AGENTS.md hoặc ART-DIRECTOR.md)
```

Brief mỹ thuật luôn dẫn tới `design/art-bible.md` và nêu ảnh nào trong `.orchestra/shots/<vòng>/`.

**Brief chạm giao diện HTML hay câu chữ người chơi đọc** phải làm hai việc:
- ghi trong `Done when`: "the five taste checks in AGENTS.md pass";
- nêu trong `Read first` mục nào của `design/ui-taste.md` liên quan.

Khi soát vòng đó, orchestrator đối chiếu ảnh chụp với danh sách kiểm cuối `design/ui-taste.md`. Không bao giờ chạy
script của taste-skill trên trang game. Khôi phục bộ tham chiếu trên máy mới bằng
`bash tools/orchestra/fetch-design-refs.sh`.

Brief về thiết kế, cảm giác hay thế giới (không chỉ giao diện) thì:
- nêu trong `Read first` mục của `design/game-craft.md` liên quan (ví dụ §2 trực giác, §5 thế giới, §9 hiệu năng);
- ghi trong `Done when`: "the five game-craft checks in AGENTS.md pass".

Bộ kỹ năng và bài học dùng chung cho mọi dự án game nằm ở `~/.game-kit` (repo git cục bộ, xem README của nó). Máy mới:
`bash ~/.game-kit/install.sh --project <thư mục dự án>`. Bài học sai hay skill dẫn lệch thì ghi một dòng vào
`~/.game-kit/FEEDBACK.md`; bài học hay hơn thì sửa `~/.game-kit/lessons/GAME-CRAFT.md` rồi chép tay sang
`design/game-craft.md`.

## 5. Quy trình một vòng

1. Chia việc theo file/đoạn code; một người sửa `dao-coi-nuoc.html` mỗi vòng.
2. Viết brief, commit nó.
3. **Đặt mốc:** worktree sạch (commit trước) để `git diff` chỉ hiện phần worker vừa làm.
   (`agy` chạy với mọi quyền tự duyệt: mốc git là hàng rào.)
4. Chạy worker ở chế độ nền. Trong lúc chờ: viết brief sau. Đừng dò log.
5. **Soát:** đọc `STATUS` → `git status --short` (file ngoài danh sách thì khôi phục) →
   `node tools/orchestra/check-page.mjs` → đọc diff (đổi logic ngoài ranh giới thì trả về) →
   mở trang, xem console, **chụp ảnh** (mục 7) cùng các góc của vòng trước để so.
6. **Vòng mỹ thuật có mắt:** sau khi worker/Gemini sửa, chụp ảnh mới vào `.orchestra/shots/<vòng>-r2/`
   rồi chạy art director lần nữa để phán (pass/fail từng tiêu chí). Duyệt tối thiểu 2 vòng cho
   thay đổi lớn. Chưa qua tiêu chí thì không commit.
7. Hiệu năng: thay đổi ánh sáng/shader/hạt thì đo lại (bộ nhớ `reference-gpu-measurement`).
8. **Commit** (Conventional Commits, kèm mã brief), push `main` khi người dùng cho phép.
   Ảnh bằng chứng cuối vào `production/qa/evidence/<mã>/` (CLAUDE.md: bằng chứng phải giữ lại).

## 6. Chơi thử và phản biện (người dùng chốt, 2026-11-30)

- **Tester (worker):** brief `PT-*.md` → `run-retry.sh` (vai có thị giác, ví dụ `free-builder`). Tester chơi qua
  `tools/orchestra/playtest.mjs` (Chrome ẩn, bấm/nhìn/tua) theo `TESTER.md` và viết báo cáo cảm giác vào
  `production/qa/playtests/`. Trưởng phòng soát ảnh trước khi tin báo cáo. Chạy trình duyệt thứ hai bằng
  `PT_PORT=9335`.
- **Codex (người phản biện):** `bash tools/orchestra/codex-review.sh <mã> <commit-gốc> "[trọng tâm]"`. Codex chạy chỉ
  đọc theo `CRITIC.md` và ghi `production/reviews/<mã>-codex-<n>.md`.
  1. Trưởng phòng viết `production/reviews/<mã>-defense-<n>.md`. Mỗi phát hiện trả lời ACCEPT, REJECT hoặc PARTIAL,
     kèm bằng chứng. Cái được nhận thì thành brief cho worker.
  2. Chạy `codex-review.sh <mã> --rebut`.
  3. Lặp tới khi Codex ghi `VERDICT: ROUND OK`. Bất đồng còn lại sau 3 lượt thì hỏi người dùng.
- **Một vòng đầy đủ:** worker sửa → trưởng phòng kiểm → commit → Codex soi → bảo vệ → sửa những gì đã nhận → tester
  chơi lại ở mốc lớn.

## 7. Chụp ảnh

- Server: `preview_start` cấu hình `dao` (cổng 8765), mở `/dao-coi-nuoc.html`, chờ Tomori tải.
- Điều khiển cảnh qua `window.__dao`: `setHour(h)`, `setView([x,y,z],[tx,ty,tz])`,
  `toggleRoof(true)`, `W.seaWant` (mùa 0–3, `-1` = tự), `W.wxWant` (thời tiết), `settle(n)`.
- Bộ chụp chuẩn mỗi vòng (cùng góc để so trước/sau): sáng 7h, trưa 12h, hoàng hôn 18h, đêm 22h,
  mùa đông, mưa/giông, nhấc mái, cận Tomori. Ghi `shots.md` liệt kê giờ/mùa/thời tiết/góc từng ảnh.
- Ảnh toàn một màu nghĩa là camera hay cảnh sai, không phải "hiệu ứng".

## 9. Bẫy đã biết

- `dao-coi-nuoc.html` có dòng rất dài: sửa bằng thay chuỗi chính xác; worker định dạng lại cả
  file sẽ làm diff vô dụng → trả về.
- Shader biên dịch lúc khởi động (`compileAsync`): vật liệu mới phải có mặt lúc boot, không thì
  giật lần đầu xuất hiện (bằng chứng `production/qa/evidence/perf-shader-warmup/`).
- Chạy bench/drive tay có thể làm đồng hồ đảo nhảy (bộ nhớ `reference-bench-negative-dt`); khung
  Browser bị ẩn thì rAF dừng.
- `agy` ở chế độ print không hỏi quyền được: thiếu `--dangerously-skip-permissions` thì nó tự từ
  chối mọi lệnh và không in gì.
- Bash của Claude Code đổi `>nul` thành `>/dev/null` trong `.bat`: viết `.bat` bằng Write.

## 10. Dự án đang ở đâu

*2026-11-26.* Lập bộ điều hành theo Game3; thêm Gemini 4 Hydrogen (agy) làm art director.
AD1–AD3 và PERF1 xong (xem `HANDOFF.md` mục 3).

- Hạn mức agy tính **riêng từng model** nhưng hết rất nhanh: Hydrogen xhigh (AD1, 8 phút) +
  high (AD2) đã làm cạn high/xhigh/Flash; medium trả lời được một câu rồi cũng hết. Model
  không phải Gemini trong agy có hạn mức "third-party" riêng (Opus 4.6 làm một vòng AD3 là hết).
  Mỗi lần hết thì chờ khoảng 7 ngày. Dành Gemini cho việc phán và art bible, đừng dùng cho việc
  sửa vặt.
- Khi agy hết giữa chừng, việc sửa vẫn nằm trên đĩa (chỉ thiếu khối báo cáo): soát diff như thường.
- Worker free `hy4-flash-free` làm PERF1 ổn ở vòng 2 khi lời chê ghi rõ từng điểm kèm số đo.
