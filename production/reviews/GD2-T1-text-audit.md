# GD2-T1 text audit

**Lens:** game-craft check 4, truth to the save. Findings below are limited to lines whose code guard does not ensure that the named place or thing exists.

| line no. | the text (verbatim, Vietnamese) | what it names or claims | the condition that guards it today | when it is wrong (which save state) | suggested guard or wording |
|---:|---|---|---|---|---|
| 2568 | `đang ăn sáng với cháo nóng.` / `vào nhà ăn sáng` | Breakfast in the house | `breakfast` activity; no build check in this entry | Before the house is built | Route to a camp activity while there is no house, or use camp wording. |
| 2571 | `về nhà ăn trưa` | The house | The lunch text switches on `Grow.has('garden')`, but the `go` text does not | A garden exists but the house does not | Choose `go` based on `Grow.has('house')`, or route to camp. |
| 2577 | `về nhà nấu cơm` | The house | `cook` activity; no house check in this entry | Before the house is built | Use the camp cooking activity or camp wording until the house exists. |
| 2578 | `dọn cơm ra bàn` | A dining table | `dinner` activity; no house check in this entry | Before the house is built | Route to camp eating or use wording that matches the camp setup. |
| 2579 | `lấy sách ra bàn` | A table | `night` activity; no house check in this entry | Before the house is built | Route to the camp reading activity or change the wording. |
| 2584 | `đang nấu thuốc trên gác, vạc sôi lục bục ánh xanh.` / `lên gác nấu thuốc` | The house’s upper floor | `brew` activity; no house check in this entry | Before the house is built | Route to `campBrew` or use camp wording until the house exists. |
| 2590 | `đang ngồi hiên uống trà hoa cúc, ngắm mây trôi.` / `pha trà ra hiên` | The porch | The text switches based on garden ownership; the activity and `go` text do not check for a house | Before the house is built, including a save with a garden but no house | Route to `campTea` or use camp wording until the house exists. |
| 2591 | `đang đọc lá thư hạc giấy vừa bay tới.` / `ra hiên đón thư` | The porch | The `go` text switches on `Grow.has('house')`, but the activity itself has no house check | Before the house is built, if this activity is selected | Route to a camp letter activity or suppress this activity until the house exists. |
| 2594 | `đang búng tay cho chổi tự quét nhà, bụi bay lấp lánh.` / `dọn dẹp nhà cửa` | The house | `sweep` activity; no house check in this entry | Before the house is built | Route to a camp tidy activity or use camp wording. |
| 2596 | `vào bếp làm bánh` | The kitchen | `bake` activity; no house check in this entry | Before the house is built | Route to a camp baking activity or suppress this activity until the house exists. |
| 2604 | `ở trong nhà tránh mưa, đọc sách nghe tiếng mưa rơi.` / `chạy về nhà, dựng khiên che mưa` | The house | `shelter` activity; no house check in this entry | Before the house is built | Use the existing tent shelter activity while there is no house. |
| 3743 | `Đàn gà than hồng vừa đẻ lứa trứng mới, ổ rơm còn ấm.` | Chickens and their nest | The egg-producing `Mun` path; no coop check appears on this line | Before the coop is built, if the egg-producing path runs | Guard the line with `Grow.has('coop')` or use a version appropriate to the current save. |
| 3747 | `Vườn chưa có quả bí nào chín. Linh nhổ cỏ cho luống bí rồi gạch dòng “'+k.name+'” trong sổ của Mun.` | A garden and pumpkin bed | `why=='none'` in `Mun.got`; no garden check in this branch | Before the garden is built, if this branch runs | Guard the garden wording with `Grow.has('garden')` or write a garden-free line. |
| 3963 | `Linh ăn '+RECIPE[this.buff].name+' trước khi lên vòm.` | The ward dome | An available meal buff and `fxOn`; no ward readiness check is shown here | A save with a meal buff before the ward exists, if this path runs | Guard the ward reference on ward availability or use a generic departure line. |
| 3983 | `Linh ném một chai thuốc vào vòm, vòm sáng rực trở lại.` | The ward dome | Low ward HP and a potion in stock; no built/active ward check in this condition | Before the ward is built, if ward HP is low and a potion is held | Ensure the ward exists before this recovery path, or use wording for the actual target. |
| 3984 | `Vòm cổ ngữ vỡ, ma sương tràn qua mép đảo rồi tan khi trời sáng. Kho vẫn nguyên.` | The ward dome and its failure | `this.ward.hp<=0`; this condition does not establish that the ward was built | Before the ward is built, if ward HP reaches zero | Guard the event on ward availability or avoid describing a dome that the save does not have. |
| 3990 | `Đêm '+d.nights+': vòm cổ ngữ giữ vững, Mun nhặt được '+bonus+' tinh thể.` / `Đêm qua vòm cổ ngữ vỡ, ma sương tan dần trước bình minh. Mun vẫn nhặt được '+this.kills+' tinh thể.` | The ward dome | `this.fxOn`; the lines do not additionally check that the ward was built | A save where defence reporting is enabled before the dome exists | Gate these journal lines on ward availability or describe the actual defence state. |
| 3991 | `Bình minh: vòm giữ vững · ...` / `Bình minh: vòm vỡ, kho vẫn nguyên · ...` | The ward dome | `this.fxOn`; no built-ward check is visible in the toast condition | A save where defence reporting is enabled before the dome exists | Gate the dome-specific toast on ward availability. |

### Generic lines

These lines are generic because they do not identify who acted, why, and what resulted:

- Line 3706: `Một ngày mới trên đảo.`
- Line 4958: `Mùa đông đến, cây trút sạch lá. Linh lấy thêm chăn ra phơi.` (the first sentence is generic; the second supplies an action, but no cause)

### Count

I checked 122 listed source matches across the requested categories and activity text fields. The search output also includes definitions and non-player-facing matches; the table includes only verified save-truth problems. No runtime playtest was performed. The read-only constraint prevented creating the requested review file, so this response is its Markdown content.
## Orchestrator verification (2026-12-01)

Each row was checked against the routing code before any fix round:
- Rows 2568–2604 (breakfast, lunch, cook, dinner, night, brew, tea, sweep, bake, shelter): **not reachable before the
  house.** `fitAct` (~2652) maps every one of them to its camp version when `!Grow.has('house')` (campEat, campCook,
  campBrew, campTea, campRead, campTidy, campShelter), and both readers of `.go` (~3736 Mun's line, ~5158 the status
  line) read `ACT[fitAct(..)]` or `ACT[AG.cur]`. The fresh-island schedule audit in `tools/orchestra/smoke-page.js`
  shows only camp activities. False positive.
- Row 2591 `letter`: placed at the camp seat before the house (~2712), and its `go` and crane note switch on the house.
  False positive.
- Rows 3743, 3747 (eggs, harvest lines): those tasks cannot be written before the coop or garden: `needWhy` hides them
  from the task buttons (~3776) and `cant` refuses them (~3750). False positive.
- Rows 3963–3991 (the ward dome): the dome exists from the first night; the new save has `def.ward:1` (~2915) and the
  rune ring is drawn on night 1. False positive.
- Generic lines: "Một ngày mới trên đảo." stays as a day marker in the journal; it is a heading, not an event.

Result: no line found that names something the save does not have. C8 stays open only for lines a playtest quotes.
