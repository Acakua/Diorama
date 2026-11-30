# GD1-R6: tasks say why they wait, and texts match the island

Read `AGENTS.md` first. Do not start a browser or a server.

## Why (from the worker playtest `production/qa/playtests/PT-GD1-R1.md`, confirmed in its shots)
1. **Tasks wait without a reason.**
   - On day 2 at 12:33 the player had a 36-xu potion order and asked Linh twice for "Pha thuốc". Both cards said
     "để mai", while slots `a` (12:45) and `b` (14:30) were still ahead (`PT-GD1-R1/28-28-day2-medicine.jpg`).
   - The player missed the order and could not tell why.
   - **Likely cause:** `Mun.fits` refuses a slot when `own===a`, that is, when Linh already planned that same activity
     herself in that slot. The tester did see her brewing on her own. It also refuses `KEEP` plans (letter, picnic,
     bake, sow, rake, snowman) and forecast rain, and the card says only "để mai".
   - **Also:** `cant()` counts tasks that are already done, so with one task done and two waiting, "Nhờ Linh" says
     "Sổ hôm nay đã đủ 3 việc."
2. **Texts mention things that are not built.**
   - "đang ngồi hiên uống trà hoa cúc, ngắm vườn" shows at house tier 0. `tea` is not remapped by `fitAct`.
   - "Mun gõ chân vào dòng “Pha thuốc”…, thế là Linh lên tháp nấu thuốc" shows at the camp. `Mun.step` uses
     `ACT[t.a].go`, not the fitted activity's `go`.
   - "Bát canh bí mới nấu" (lunch) shows without a garden.
   - The `runaway` event ("Một củ Mandrake quyết định bỏ nhà đi…") fires on an island without a garden.

## Spec
1. **Merge with her own plan.** In `Mun.fits`, `own===a` is no longer a refusal. The task takes the slot and counts
   what she brews (or chops) there; her own plan for that slot simply becomes the task. Check that `schedule()`,
   `Mun.step`, `got` and `doing()` still credit correctly.
2. **Say why.** When `state(t)` would say "để mai", give the reason for today, checked in this order:
   - "để mai · chiều nay Linh có hẹn <what>", when the free slots are all `KEEP`, naming the KEEP activity in
     Vietnamese:
     - letter = "viết thư"
     - picnic = "đi dã ngoại"
     - bake = "nướng bánh"
     - sow = "gieo hạt"
     - rake = "cào lá"
     - snowman = "đắp người tuyết"
   - "để mai · trời sắp mưa", for rain.
   - "để mai · hôm nay hết giờ rảnh", when no slot is left after the current hour.
   
   Update `when(t)` to match. Keep the strings short: the card has little room.
3. **The 3-a-day cap counts only open tasks.** In `cant()`, count tasks that are not done.
   - The day's book still shows at most 6 lines. Above that, say "Sổ hôm nay kín rồi.".
   - Done lines still clear at midnight as today.
4. **Texts follow the island.**
   - **Tea at the camp.** Add `campTea` at the camp seat with the cup prop. Text: "đang ngồi bên lửa trại nhâm nhi trà
     hoa cúc, ngắm khói bay.". Map `tea→campTea` in `fitAct` at house tier 0. Pick a pose from the existing ones
     (`teaPose`).
   - **Task start line.** In `Mun.step`, the line uses `ACT[fitAct(t.a)].go || ACT[t.a].go`. Check that every camp
     activity has a `go` text: campBrew "pha thuốc trong vạc trại", campTidy already has one, and so on.
   - **Lunch.** When the garden is tier 0, lunch says "đang ăn trưa. Bát canh nấm mới nấu.".
   - **Events.** In the daily event pick (around the `'runaway','shrooms',…` list), leave out events whose place does
     not exist:
     - `runaway` needs the garden;
     - `nest` needs the mill;
     - `rainroof` needs the house;
     - check the rest of the list the same way and report it.
   - **Search.** Search the `ACT` texts for the remaining words "hiên", "vườn", "tháp", "bếp", "trong nhà". For each
     activity that can run while that structure is tier 0, fix it the same way, or report it.

## Test hook
`__dao.taskWhy()` returns every open task's `{a, slot, state}` without changing anything.

## Must not break
- `__dao.taskTest('brew',3)`, which must still give +1 potion on a fresh island.
- `auditAt(0)` and `auditAt(9)`: no NaN.
- `check-page`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- In the report:
  - the cause you confirmed for the 12:33 case;
  - the reason strings;
  - the event table;
  - the texts changed.
