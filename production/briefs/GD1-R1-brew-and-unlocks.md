# GD1-R1: camp brewing works, and each build says what it opens

Read `AGENTS.md` and `production/plans/GD1-experience-audit.md` (problems 1 and 2) first. Do not start a browser or a
server.

## 1. Bug: brewing at the camp never yields a potion (problem 1)

### What happens
On a fresh island (house tier 0):
1. The player adds "Pha thuốc" in "Nhờ Linh".
2. She goes to the camp cauldron at the slot (`campBrew`) and stirs; the journal says "Linh đang pha thuốc trong vạc
   trại…".
3. `W.potions` stays 0 for days, and the task card never progresses.

### What is known
- `Mun.step` only starts a task while `AG.cur===t.a`, but `fitAct('brew')` makes `AG.cur` `'campBrew'`. The same
  check appears in the slot carry-over (`t.on&&AG.cur===t.a`).
- In `stepActs`, the bottling event `k>20&&!AG.ev` also never fired in the orchestrator's run, although she stood at
  the cauldron for two island hours. Find out why: whether `here`, `air` or `AG.lt` is involved, what the `campBrew`
  `at()` position is, whether `AG.ev` is reset, and anything else.

### Fix
- A task counts as being done when `AG.cur===t.a` **or** `AG.cur===fitAct(t.a)`. Add one helper,
  `isTaskAct(t)`, and use it everywhere tasks compare with `AG.cur`.
- `campBrew` bottles the same way as the tower brew: after about 20 s on the spot, +`1+potion.batch` potions, the note,
  `Mun.got('brew',n)` and `saveW()`, once per visit.
- **Audit every `fitAct` mapping** against `Mun.step`/`arrive`/`finish`/`got`, the away summary and anything that
  credits goods by activity id. Report any other activity whose yield is lost when it is remapped. Chop is not
  remapped; check anyway.

### Test hook
Add `__dao.taskTest(a, hours)`. It adds task `a` (if allowed), jumps the hour to the start of its slot and drives
`stepAgent`/`Mun.step`/`stepActs` in 0.05 s steps for the given island hours. It returns
`{before, after, done, cur}` for that good. It must not save: back up and restore `W` fields, or simply do not call
`saveW` inside.

## 2. Each build says what it opens (problem 2)

Today the "Xây đảo" cards show only a number (`GROW.fx` text), for example:
- "Dựng cầu tàu: Cá cắn câu nhanh hơn 20%", although without the dock there is no fishing at all;
- "Dựng vườn: Bí lớn nhanh hơn 20%";
- "Kê đá lối đi: Tháp bắn mạnh thêm 10%".

### Data
Add an optional `opens` string to a tier in `GROW.zones`.

### Ledger card
Above the existing effect line, show one line starting "Mở ra:" in the card's accent colour, and keep the number
below it. Set `textContent` only.

### Texts
Vietnamese, short, about what the player and Linh can now do.

| Tier | `opens` |
|---|---|
| house 1 | "Mở ra: Linh dọn vào nhà, có giường, bếp lò và tháp pha thuốc." |
| wood 1 | "Mở ra: chỗ chất củi gọn gàng, kho chứa được nhiều củi hơn." |
| garden 1 | "Mở ra: luống bí — việc Hái bí, đơn hàng bí và món Súp bí." |
| coop 1 | "Mở ra: đàn gà — trứng mỗi sáng, việc Nhặt trứng, đơn hàng trứng và món Trứng chiên." |
| dock 1 | "Mở ra: câu cá — việc Câu cá, đơn hàng cá và món Bánh cá." |
| wheel 1 | "Mở ra: guồng nước quay — bếp nấu nhanh hơn." |
| bridge 1 | "Mở ra: cầu ván qua suối — thêm bạn hàng mới gửi đơn." |
| paths 1 | "Mở ra: lối đá — Linh đi lại nhanh, ban đêm đèn lối soi đường cho tháp." |
| mill 1 | "Mở ra: cối xay quay — thuyền chợ nhận thêm hàng." |
| yard 1 | "Mở ra: dây phơi và chậu thảo mộc trước sân — Linh nấu thuốc khéo hơn." |

Check each line against what the code really does. If a line promises something the code does not do, say so in the
report and weaken the text. Do not add mechanics, with one exception: if `paths` tier 1 really only raises tower
damage, write "Mở ra: lối đá lát quanh đảo; đèn lối giúp tháp canh đêm.".

## 3. Text slips on an empty island
- `Orders.create` logs "Một con hạc giấy đậu xuống bậu cửa: …". While the house is at tier 0, it should say "đậu
  xuống cạnh lửa trại".
- Search the other journal and notes texts for the house, "bậu cửa", "trong nhà", "hiên" or "cửa sổ" being used as
  if the house existed. List each one; fix it the same way where the house tier is 0.

## Must not break
- At house tier ≥ 1, brewing in the tower behaves as before.
- `__dao.audit()`, `auditAt(0)` and `auditAt(9)` have no NaN.
- `check-page`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report:
  - the cause of the bottling failure;
  - the `fitAct` audit table;
  - the `opens` lines as built, with any you weakened;
  - the text slips fixed.
