# Bàn giao: Đảo Cối Nước

*Phiên mới: đọc file này trước (mục 9 là trạng thái mới nhất), rồi `tools/orchestra/RUNBOOK.md` (cách điều hành; luật
"trưởng phòng không tự viết code" đã được người dùng nới từ 2026-12-01, xem `CLAUDE.md`), `design/game-brief.md` và
`design/art-bible.md`.*

## 1. Dựng lại

1. `git clone https://github.com/Acakua/Diorama.git` (riêng tư, nhánh `main`).
2. `python -m http.server 8765`, mở `http://localhost:8765/dao-coi-nuoc.html`
   (`.claude/launch.json`, cấu hình `dao`).
3. Kiểm cú pháp: `node tools/orchestra/check-page.mjs` → `0 failed`.
4. Bản xuất bản: artifact riêng tư trên claude.ai; xuất bản lại vào cùng URL (bộ nhớ dự án).

## 2. Cách điều hành (từ Game3, 2026-11-26)

- Claude Code = trưởng phòng: viết brief trong `production/briefs/`, chạy worker bằng
  `bash tools/orchestra/run-worker.sh <chức vụ> <brief>` ở chế độ nền, tự soát (kiểm cú pháp,
  đọc diff, chụp ảnh) rồi mới commit.
- Worker opencode đọc `AGENTS.md`. **Art director = Gemini 4 Hydrogen qua `agy`**, đọc
  `tools/orchestra/ART-DIRECTOR.md`; giữ `design/art-bible.md`, chấm ảnh, được sửa phần mỹ thuật.
- Model của từng chức vụ: `tools/orchestra/roles.conf`. Log: `.orchestra/logs/`, nhật ký
  `.orchestra/runs.tsv` (không lên git).

## 3. Đang ở đâu (26/11/2026)

- Commit cuối trước khi lập đội: `43db1d7` (sổ của Mun, việc Linh xếp vào giờ rảnh).
- Xong: AD1 (art bible, Gemini), AD2 (hoàng hôn, đêm, đáy đảo, vòm cổ ngữ; Gemini), AD3 (bầu trời
  dưới, giông, viền Linh, DOF, đảo xa; **Claude Opus 4.6 qua agy làm thay**), PERF1 (đóng băng ma
  trận vật tĩnh, CPU 7,4–9,2 → 5,4–5,9 ms/khung). Bằng chứng: `production/qa/evidence/art-AD1-AD3/`.
- **Hạn mức:** mọi model Gemini trong agy hết tới khoảng **2026-12-03**; Claude/GPT trong agy
  ("third-party") cũng hết tới khoảng 2026-12-03; BytePlus mở lại 2026-11-30. Hiện chỉ còn đội
  opencode `free-*`.
- Việc kế tiếp:
  1. Khi Gemini có hạn mức: chạy lại bộ chụp chuẩn, cho `art-director` phán AD2+AD3 (bản AD3 do
     người thay làm), rồi sửa tiếp: vòm còn viền sáng như bong bóng thủy tinh và dấu "+" trông
     như bia mộ; trời hoàng hôn hơi đục nâu-tím; tuyết mặt đất mùa đông mỏng (`U.snow` thấp).
  2. PERF2 xong (`0e062de`): lửa đuôi/mào gà thành 2 InstancedMesh, lượt vẽ 743 → 656 (trưa).
     Còn: đo thời gian khung PERF1 + PERF2 khi máy rảnh (không chạy game); ứng viên gộp tiếp:
     31 sprite đèn, 12 cầu `#0c0a08`, 11 cầu len Nimbus `#e8ecf2`.
     PERF3 xong (`cf6d0bf`): mặt đất và đáy đảo đổ bóng qua proxy ở layer 1 (14.800 + 1.104 tam
     giác), tam giác pass bóng ~980k → ~632k. Bằng chứng `production/qa/evidence/perf3-shadow-proxies/`.
     Đo khi máy rảnh (`frame-time-2026-11-26.md` trong thư mục đó): CPU −7–9 %, lượt vẽ −14 %,
     GPU không đổi. Ở mức Cao trang bị giới hạn bởi GPU (~115 W ở 60 khung/giây) → việc hiệu
     năng kế tiếp là hậu kỳ/độ phân giải mức Cao, không phải gộp lượt vẽ.
  3. Một lần chụp 17:30 ra khung gần như đen (vật tối bay sát camera?); chưa tái hiện được.
- Mẹo chụp: mùa/thời tiết ép bằng `__dao.W.seaWant/wxWant` được **lưu** vào `localStorage['dao-world']`;
  trả về `-1`/`null` sau khi chụp. Khung Browser phải đang hiện, không thì rAF dừng.
- Còn mở: Linh (VRM) giật khi hiện lần đầu (bộ nhớ `reference-shader-compile-measurement`).

## 4. Thành game quản lý chill (27/11/2026)

Người dùng: "làm liên tục cho tới khi thành một game hoàn chỉnh có thể chơi", chiến đấu = **giữ đảo
ban đêm** (AFK). Kế hoạch và trạng thái: `production/plans/game-v1.md`; phạm vi:
`design/game-brief.md` mục "Phạm vi v2". Mọi mốc do worker `free-*` viết, Claude soát.

- Vòng chơi: nhờ Linh làm việc (củi, cá, trứng, bí, thuốc) → gửi đơn hạc giấy lấy xu (G1) → mua
  nâng cấp (G2) → nấu món ở bếp để bán hoặc ăn trước đêm (G4) → đêm 21:00–04:30 ma sương leo mép
  đảo, tháp và bùa của Linh tự bắn, thắng được tinh thể nâng tháp/vòm (G5a, G5b) → thuyền chợ bán
  hàng dư, đổi xu lấy tinh thể; 10 mục tiêu đảo, xong hết thì khép "Chương một" (G7). Vắng nhà tối
  đa một ngày đảo vẫn chạy và Mun kể lại (G3). Sổ chia 4 tab, chấm báo, hướng dẫn lần đầu (G6).
- Thử nhanh: `__dao.def.startNight()`, `__dao.def.simNight()`, `__dao.kitchen`, `__dao.market`,
  `__dao.goals`, `__dao.orders`, `__dao.upg`, `__dao.away`. Khung Browser hay bị hãm ~1 rAF/giây:
  đẩy logic bằng lời gọi trực tiếp (`Kitchen.step(1)`, `Def.step`), không chờ khung.
- Hiệu năng trận đêm: 38 ma sương cùng lúc không đổi CPU (~4,9 ms) hay GPU (~118 W ở Cao)
  (`production/qa/evidence/G8-night-perf/`).
- Còn mở: Gemini duyệt mỹ thuật trận đêm (≈03/12); vắng nhà ngắn qua 19:00 vẫn có thể trừ 1 củi;
  luống trồng theo mùa hoãn.

## 5. Sửa đảo, kế hoạch v3 (29/11/2026): đã xong V0–V8
- Kế hoạch: `production/plans/visual-progression.md`. Brief: `production/briefs/V*.md`; luật chung cho thợ vẽ, ngân sách lượt vẽ và luật "không tự mở trình duyệt" nằm trong `V-art-common.md`.
- Trong code:
  - `GROW`, `Grow`, `GrowArt` (`bands`, `hooks`, `preview(z,t)`, `apply(z)`).
  - Bạn đảo theo `W.grow.pal`; `apply('pals')` dùng giá trị này, không dùng `Grow.tier`.
  - Dấu vết thời gian ở `GrowArt.hooks.marks`.
- Bằng chứng: `production/qa/evidence/V0a…V6`. Số cân bằng 30 ngày và số đo GPU ở `V6/notes.md`.
- V7: hiệu ứng vật mới theo ảnh 14a (`Grow.reveal/step/finishReveal`, `REVEAL_OFF`, `__dao.revealTest(z)`), bằng chứng `V7/`.
- V8: lưu chung nhiều máy qua kho `db` riêng của artifact (`const Cloud`, tài liệu `data/users/<id>/world`), bằng chứng `V8/`. Trên localhost chỉ lưu tại máy.
- Artifact đã đăng lại, version 3 (1795962935-1898), khai báo `capabilities: {db:{}, user:{}}`. Lần đăng sau bỏ qua `capabilities` để giữ nguyên.
- Còn treo:
  - Đã xem sơ bằng ảnh chuồng gà bậc 3 và đèn hiên (`V8/coop-tier3.jpg`, `V8/porch-night-marks.jpg`); vạch đếm, mũ Linh, vòng cổ Mun mới kiểm bằng số.
  - Lưu chung chưa thử trên artifact thật: mở artifact một lần rồi xem `ArtifactData list data/users/me`.
  - Gemini art director hết quota tới khoảng 03/12: khi có lại, nhờ duyệt ảnh `V6/max-day*.jpg`.
- Mẹo thử:
  - Sửa `W.def.nights` hoặc `W.sent` bằng tay sẽ làm save thử lên cấp; nhớ trả `W.grow.lv`/`pal` về như cũ.
  - Bench dài trong khung ẩn đôi khi ra khung đen (GL 1286); tải lại trang.
  - Đóng tab 3D sau mỗi lần duyệt, vì nó ngốn RAM.
  - Khung ẩn không chạy rAF: đẩy khung bằng `__dao.bench(n)` (n khung, mỗi khung 1/60 s), rồi vẽ `canvas.toDataURL` đè lên trang để chụp đúng thời điểm.

## 6. Đảo trống (30/11/2026): đã xong E1–E4

Người dùng muốn ván mới bắt đầu từ đảo trống và tự xây từng thứ. Kế hoạch: `production/plans/E-dao-trong.md`.
Ảnh và ghi chú: `production/qa/evidence/E1`–`E4`.

- **E1:**
  - Bậc 0 của mười vùng công trình là nền trống (`siteMarker`: cọc, dây, đống ván).
  - Công trình chỉ hiện từ bậc 1. Hình đổ nát cũ đã xoá.
  - Hook thử: `__dao.growArt.allTo(t)`.
- **E2:**
  - Trại của Linh (lều chữ A, bếp lửa có vạc, khúc gỗ ngồi, thùng thuốc) là band `house` 0–1.
  - `fitAct` đổi lịch ngày của Linh theo những gì đã xây.
  - Dựng nhà xong thì Linh dọn vào ở. Hook thử: `__dao.auditAt(t)`.
- **E3:**
  - `Grow.has(z)` chặn trứng, cá, bí, đơn hàng, món, chợ và mục tiêu.
  - Bậc 1 đổi thành "Dựng …" với cấp và giá mới.
  - Ván mới có 10 xu, 6 củi. Hook thử: `__dao.simStart(10)`.
- **E4:**
  - Cài đặt có nút "Chơi lại từ đầu…", xác nhận hai bước và gõ "CHƠI LẠI".
  - Bản lưu cũ được sao lưu vào `dao-world-before-reset`.
  - Bản lưu đám mây bị ghi đè bằng đảo mới, đánh dấu `{"reset":1}`.
  - Tab sổ đổi tên thành "Xây đảo".
- **Artifact:** bản 4 (1795974629-f6f4), capability db+user được giữ.
- **Còn mở:**
  - Đường lưu đám mây thật của nút reset mới chỉ thử bằng harness giả, chưa thử trên artifact.
  - maxWalk ở bậc 0 đôi khi khoảng 47 s.
  - Cấp đảo lên nhanh (cấp 3 vào ngày 2).
- **Worker:** BytePlus hết hạn mức tháng đến 2026-12-17. Dùng `free-builder free-coder reserve`.

## 7. Vòng phản biện GD1/GD2 (30/11–01/12/2026): Codex ROUND OK, không còn phàn nàn

Chỉ thị người dùng: làm liên tục, test toàn bộ, phản biện với Codex tới khi Claude, Codex và worker hết phàn nàn,
rồi mới tới lượt người dùng test.

- **Game-kit** (`~/.game-kit`, `design/game-craft.md`, mục "Game craft" trong `AGENTS.md`): 22 skill thiết kế game
  dùng chung cho mọi dự án sau; `bash ~/.game-kit/install.sh --project <dir>`.
- **Đã sửa** (mỗi mục có brief trong `production/briefs/`, bằng chứng trong `production/qa/evidence/`):
  - R7: chữ chỉ nhắc chỗ đã dựng; thẻ "để mai" nói đúng lý do.
  - R8: hạc giấy bay rõ khi gửi đơn.
  - UI1: một thang chữ, không chữ nào dưới 13px.
  - N1: nút "Ngủ tới sáng" (đêm chạy 30×); tin lên cấp chờ tới sáng.
  - U1: danh sách Xây đảo chỉ hiện nhà và hai lựa chọn.
  - P1, P2, P3: lá và hoa theo mức; địa hình nhẹ hơn ở Thấp và Vừa; Vừa bỏ MSAA. Số đo trong
    `production/reviews/GD2-perf-data.md`.
  - B1: ở 6× và 30× Linh làm đúng như ở 1× (trước đó cô bị giới hạn 3×, pha thuốc trong nhà ở 30× không bao giờ
    xong). Bếp ghi đúng giá chợ.
  - U2: sổ báo trước khi hôm nay Linh hết giờ rảnh.
  - T2: lý do "để mai" nêu đúng việc ghi trước.
- **Phản biện:** `production/reviews/GD2-codex-1..6.md` và `GD2-defense-1..6.md`. Vòng 6: 0 BLOCKER, 0 MAJOR,
  0 MINOR, ROUND OK.
- **Chơi thử:**
  - `PT-GD2-R3`: tester hết giờ trước khi viết, orchestrator tổng hợp từ log.
  - `PT-GD2-R4`: orchestrator tự chơi, chỉ đo khoảng chờ.
- **Smoke test:** `tools/orchestra/smoke-page.js` (đọc kết quả bằng `smoke-summary.mjs`). Kiểm mọi việc ở 1× và
  30×, có và không có công trình.
- **Còn mở:**
  - Chưa có tester "mắt mới" chơi sau B1 để đo sự dễ hiểu: R4 do orchestrator chơi, đã biết mã.
  - Chưa đo trên GPU yếu thật.
  - Thời gian tải thêm do dựng ba lưới địa hình chưa đo.
  - Hai repo trong game-kit không ghi giấy phép: không chép `vendor/` hay `build/` vào repo công khai.
- **Worker:**
  - Ngày 01/12 opencode miễn phí không trả lời; agy hết hạn mức tới khoảng 03/12; BytePlus hết tới 17/12.
  - Codex CLI (`codex exec -s workspace-write`) làm worker cho B1, P2, P3, U2, T2. Lần đầu của U2 lưu thiếu và sai
    một dòng, đã hoàn lại và làm lại. Luôn xem `git diff` trước khi tin báo cáo.
  - Codex không mở được trình duyệt trong sandbox, nên không làm tester được.

## 8. GD3: chiều sâu và hình ảnh (01/12/2026)

Chỉ thị người dùng: làm sâu cái đang có, giữ hình ảnh nhất quán, làm Tomori nổi bật hơn (quần áo đời thường, không
quá hiện đại), đổi tên Linh→Tomori, Mun→Nao.

- **Đã sửa** (brief trong `production/briefs/`, bằng chứng trong `production/qa/evidence/`):
  - V1: tán lá ít tương phản hơn; hoàng hôn và đêm sáng hơn (AD4 #3, #4 giờ đọc rõ: `AD4/now-*.jpg`).
  - D3: quà cho Tomori (một món mỗi ngày); D4: lời ETA rõ hơn, quà tặng lúc cô ngủ có phản hồi.
  - D5: thuyền chợ mong một món lúc 13:00–18:00, giá ×1,5; một nút CTA trong Buôn bán.
  - V2: lớp mùn dưới tán cây; màu lông Nao.
  - AD4 (Codex làm art director, `production/art/AD4-review.md`):
    - a1/a1b: camera mặc định gần hơn; khiên mưa thành ô ánh sáng nhỏ;
    - a2: cỏ thấp và dịu quanh camp, vườn, chuồng, bến;
    - a3/a3b: lá-card co lại khi camera ở gần (4–18 đơn vị);
    - a4/a4b: tuyết mặt đất để lộ đất tối;
    - a5: lều dịu hơn, có nẹp nâu;
    - a6: sổ hẹp hơn khoảng 6%;
    - a7: đất vườn lốm đốm.
- **Phản biện:** `production/reviews/GD3-codex-3.md`, trả lời ở `GD3-defense-3.md`.
  - C1 (nhịp giữa ngày): orchestrator tự chơi `PT-GD3-R8`; 5/8 mốc giữa ngày có quyết định. Đề nghị hạ xuống MINOR;
    cần một người chơi mắt mới khi Codex trở lại (30/12).
  - C5 (cuối game): Phòng thủ nói rõ khi mọi thứ đã tối đa. Đề nghị đóng.
  - Lỗi tìm ra khi chơi: gợi ý bán của thẻ xây đảo từng đề nghị bán hàng đang giữ cho đơn; đã sửa (`sellFor`).
- **AD4:**
  - #8 góc bến nước: `Grow.view` thử 5 hướng × 4 độ nghiêng, chọn góc không tán nào chắn hay sát ống kính
    (`AD4/a8-*.jpg`).
  - #9 chuồng gà, #10 góc sân: là trạng thái bãi đất chưa xây, cố ý. Khi đã xây, chúng đọc rõ.
- **Smoke:** phần test task ghim trời nắng; trước đây mưa trùng khung việc làm smoke trượt tuỳ ngày.
- **Worker:**
  - Codex CLI hết hạn mức tới 2026-12-30. Gemini/agy tới khoảng 03/12. BytePlus tới 17/12.
  - Worker miễn phí chạy được:
    `timeout 600 opencode run --print-logs -m opencode/iceman-free "<prompt>"` từ worktree.
    - Brief nhỏ, cho chuỗi cũ→mới chính xác.
    - Cấm đọc file ngoài thư mục và cấm đọc cả trang.
    - `run-worker.sh` và lệnh chạy thiếu `--print-logs` bị treo.
  - Worker miễn phí không lái được trình duyệt: orchestrator tự chụp ảnh và chấm.
  - Đo trước khi viết brief: khoảng cách camera, độ sáng pixel trên ảnh cùng khung.

## 9. Game "ghé thăm": đảo tự chạy theo giờ thật (02/12/2026): xong I1

Chỉ thị người dùng: gameplay chỉ bấm nút trong sổ là chưa đạt; game phải **tự động, thỉnh thoảng mới vào xem, giống game nông
trại**. Nhịp đã chốt: 3–4 lần ghé mỗi ngày, mỗi lần 1–3 phút, chỗ chậm nhất đầy sau khoảng 8 giờ. Phiên này do **Vector** làm:
sửa thẳng `dao-coi-nuoc.html`, tự kiểm, tự commit (người dùng cho phép), không qua worker.

- Kế hoạch và số liệu: `production/plans/I-ghe-tham.md`. Bằng chứng: `production/qa/evidence/I1/` (`notes.md` trước).
- **Luật mới:**
  - Hàng sinh ra theo đồng hồ thật, trang mở hay tắt như nhau; nút tốc độ chỉ làm trời và Tomori chạy nhanh.
  - Mỗi chỗ làm có một giỏ, đầy thì dừng. Bấm **dấu trên đảo** để thu về kho.
  - Hai lời dặn dài hạn thay cho "3 việc mỗi ngày": chỗ Tomori ưu tiên (×1,5) và giống gieo trong vườn (1, 3 hoặc 8 giờ).
  - Vắng từ 16 phút thật: đảo sang 08:00 sáng hôm sau, một đêm đã xong, có lời đặt hàng mới.
  - Bếp nấu theo phút thật. Bữa tối của Tomori không còn trừ củi và bí. Đơn đã nhận không hết hạn.
- **Trong mã:**
  - `BASKETS`, `CROP`, `Box` (`step`, `cap`, `avail`, `ready`, `take`, `collect`, `focus`, `sow`, `built`, `horizon`).
  - `Pins` (dấu HTML bám điểm 3D), `Card` (thẻ chỗ làm), `Mun` (chỉ còn vẽ sổ), `Away.apply`.
  - `W.box`, `W.focus`, `W.crop`, `W.cookAt`. Hệ `W.tasks`, `TASK`, `Mun.bind/step` đã bỏ.
- **Thử nhanh:**
  - `__dao.box.state()`, `__dao.box.skip(giờ)`, `__dao.screenOf('wood')`, `__dao.simStart(40)`.
  - `node tools/orchestra/playtest.mjs away <giờ>`: đóng trang, lùi dấu thời gian trong save, mở lại.
  - `node tools/orchestra/playtest.mjs eval-file tools/orchestra/smoke-page.js`: bộ thử cả trang, mục `box` là luật giỏ.
  - PowerShell: đặt cổng bằng `$env:PT_PORT=9360` trước lệnh.
- **Còn mở:**
  - Chưa có người chơi mắt mới thử; chưa thử lưu đám mây trên artifact thật; artifact chưa đăng lại.
  - Đêm vẫn theo ngày đảo (mở trang liên tục thì 16 phút một đêm). Mốc I2 sẽ xem lại.
  - Cuối game xu dồn lại; cấp đảo lên nhanh hơn túi tiền (xem kế hoạch, mục 7).
  - Sau 45 giây không chạm, HUD mờ đi và các dấu mờ theo (chế độ tranh sống có từ trước).
- **Việc kế tiếp:** I2 (bản tin sáng sau đêm, nhặt tinh thể ở mép đảo), I3 (khách và đồ lạ), I4 (xây có thời gian chờ, chờ người dùng quyết).
