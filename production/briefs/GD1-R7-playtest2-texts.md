# GD1-R7: what the second playtest found in texts and task reasons

## Objective
The second playtest (`production/qa/playtests/PT-GD1-R2.md`) found small text and reason faults. Each one breaks the
feeling that Linh lives on *this* island, or that the ledger tells the truth. Fix exactly these and nothing else. When
this is done:
- every line below reads right at every tier;
- a task that waits says the true reason.

## Read first
- AGENTS.md, including "Gu thiết kế": rules 5 and 1 apply.
- `design/ui-taste.md` §5 (words).
- `production/qa/playtests/PT-GD1-R2.md`: sections "Lúc bối rối", "Lỗi" 1–3, and brief answers 3 and 5.
- In `dao-coi-nuoc.html`:
  - `Grow.build` (the `logJ('Mun ghi: '…` line, ~3058);
  - `ACT.tea` and `ACT.brew` (~2577–2583);
  - the cook branch in `stepActs` (~4336, "trong nhà hết bí");
  - `makePlan`'s `_evs` filter (~3419);
  - `stepEvents` 'newfish' (~984);
  - `Mun.state` and `Mun.fits` (~3713–3760);
  - `Orders.render` (find it with grep).

## Files you may change
`dao-coi-nuoc.html` only, and inside it only the functions and objects named above.

## Spec
1. **Build journal line.** Tier names already start with a verb ("Dựng kho củi", "Cắt cỏ, trồng cây non"), so today the
   line reads "Mun ghi: dựng xong Dựng kho củi ở Kho củi."
   - Write: `'Mun ghi: xong “'+t.name+'” ở '+zz.name+'. '+line+'.'`.
   - Keep 'sửa xong' only if a later tier's name does not start with a verb. Check all `GROW.zones[*].tiers[*].name` and
     pick the one wording that reads right for all of them.
2. **Tea without a garden.** `ACT.tea.txt` ends with "ngắm vườn". When `!Grow.has('garden')`, end it with "ngắm mây
   trôi" instead. Use a function the way `lunch.txt` already does. Both readers of `.txt` handle functions.
3. **Dinner without a garden.** The cook line "trong nhà hết bí nên ăn cháo" names pumpkins. When `!Grow.has('garden')`,
   write 'Nhóm lửa nấu bữa tối: cháo nấm hái trong rừng.'. Keep both garden lines as they are.
4. **"tháp" in brew.** The player reads "tháp" as the defence tower. In `ACT.brew`:
   - change `txt` to 'đang nấu thuốc trên gác, vạc sôi lục bục ánh xanh.';
   - change `go` to 'lên gác nấu thuốc'.
5. **The gold koi arrives twice.** The 'newfish' event says a koi "just arrived" on day 1 and again on day 2.
   - In `makePlan`, drop 'newfish' from `_evs` when `W.goldKoi` is already true.
6. **The true reason a task waits.** In `Mun.state`, after the KEEP check and the rain check (keep their order), split
   the last fallback into two cases:
   - every slot still ahead today is taken by another task in the book → 'để mai · hôm nay Linh đã kín việc';
   - otherwise (the slots have passed or are too short) → keep 'để mai · hôm nay hết giờ rảnh'.
   Use the same slot test `fits()` uses. The playtest case: at 09:24 on day 3, three tasks held the slots, and the book
   said "hết giờ rảnh".
7. **Where an order's goods come from.** On an order card that the player cannot send yet, add one short muted line
   that names the task that makes each missing good.
   - Example: "Thiếu 2 thuốc · nhờ Linh Pha thuốc".
   - Map each good to its task through the existing `TASK` table: the good a task yields is in its `unit` or in
     `taskTest`'s map `{chop:'wood',brew:'potions',fish:'fish',eggs:'eggs',harvest:'stock'}`.
   - If that task is not open yet (`needWhy`), use its `needWhy` text instead.
   - Use the existing muted text style of the card. Add no new CSS class unless none exists, and then 13px or larger in
     `--ink-dim`.

## Constraints
- No other text, system or style changes. Do not touch the crane, the camera, nights or level pacing. Those are later
  rounds.
- Keep every `once` and save field as it is.
- Rule 5 of "Gu thiết kế": one wording per fact. If the same reason appears in `when()`, it must read the same.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The five taste checks in AGENTS.md pass for every line you wrote.
- The report lists each of the 7 items with the line number you changed.

## Return
The AGENTS.md report block.
