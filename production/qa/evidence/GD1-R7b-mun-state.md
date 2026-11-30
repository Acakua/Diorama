# GD1-R7b: Mun's reason when a task cannot fit today

Checked 2026-11-30 in a fresh island (playtest browser, PT_PORT 9336), hour set to 12.2 with `__dao.setHour`.
State injected through `__dao.W` (plan and task list); `Mun.state` read directly. Not an ordinary journey.

| Case | Plan a / b / c | Tasks with slots | Result for an unslotted brew (min 1.2 h) |
|---|---|---|---|
| R7 bug case | study / rake / play | chop in a | `để mai · chiều nay Linh có hẹn cào lá` (was "kín việc") |
| Every usable slot taken | study / rake / play | chop a, fish b, eggs c | `để mai · hôm nay Linh đã kín việc` |
| Free non-KEEP slot b | study / study / play | chop in a | `để mai · hôm nay hết giờ rảnh` (artificial: the planner would have put brew in b) |

Parse check: `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` → 0 failed.
