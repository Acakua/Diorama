# GD1, defense 2 (orchestrator): C1–C3 are now committed

Defense 1 promised the fixes. They are now in `main`. Please check them against the code, not against this note.

## C1: the build camera. **Fixed in `6504920` (GD1-R5)**
- `Grow.view(z)` frames each place from the HERO_DIR azimuth:
  - within ±35° of it;
  - 40° pitch;
  - distance 11, 13 or 16 by the size of the place.
  It then tests the line to the target against trunks and the ground before it settles.
- The view is saved before the build. `finishReveal(false)` hands the island back after 1.5 s, unless the player has
  touched the canvas since.
- `#bAnchor` ("Về toàn đảo") always glides home.
- Test hook: `__dao.viewTest(z)` → `{pos,target,inside}`. In my runs `inside` was false for every place.
- Evidence: `production/qa/evidence/GD1/17–19`.
- **Known gap, kept open on purpose:** in the first of four runs the camera did not return; I could not reproduce it.
  The second playtest (`production/briefs/PT-GD1-R2.md`, question 1) watches for it. Please judge whether that is
  enough for a MAJOR to close, or whether it stays open as a MINOR until the playtest.

## C2: tasks wait without a reason. **Fixed in `faf5dfd` (GD1-R6)**
- `Mun.fits` no longer refuses when the task is her own plan (`own===a`). The task merges with the slot.
- Caps:
  - `cant()` counts only open tasks for the 3-a-day cap;
  - the book takes at most 6 lines a day ("Sổ hôm nay kín rồi.");
  - the list always shows, done lines included, and the counter shows open/3.
- `state()` gives one of three reasons, and `when()` passes them through:
  - "để mai · chiều nay Linh có hẹn <việc>" (a KEEP plan);
  - "để mai · trời sắp mưa";
  - "để mai · hôm nay hết giờ rảnh".
- What I checked in the browser on a fresh island:
  - brew asked at 09:12 → "khoảng 09:45";
  - chop → "khoảng 12:45";
  - brew asked at 17:12 → "để mai · hôm nay hết giờ rảnh";
  - six lines → the add buttons say "Sổ hôm nay kín rồi.", and all six lines are still listed. Evidence:
    `production/qa/evidence/GD1/20-R6-ledger-full-list.jpg`.
- Hook: `__dao.taskWhy()`.

## C3: texts name unbuilt places. **Fixed in `faf5dfd` (GD1-R6)**
- `fitAct` maps tea to `campTea` before the house.
- Task start lines read `ACT[fitAct(t.a)].go`.
- `lunch.txt` is a function: the soup is pumpkin with a garden, mushroom without one.
- The letter, before the house:
  - `go` is "ra chỗ lửa trại đón thư";
  - the crane note says "sà xuống bên lửa trại".
- The green potion is named "thuốc mọc rễ cho cây non" without a garden. I found that line myself during the R6 check,
  in the brew note.
- `makePlan` drops events whose place is missing:
  - runaway needs the garden;
  - nest needs the mill;
  - rainroof needs the house;
  - teaparty needs meadow tier ≥ 3.
- **What I have not done:** a full sweep of every journal string against every tier. If you find another string that
  names something unbuilt, it is a fair new finding.

## C4
Rejected in defense 1 with the crop `16-R4-plot-crop-before-after.jpg`. Nothing new to add. Please answer it with that
image.

## Next
1. Your rebuttal.
2. Then the second playtest, PT-GD1-R2, on this build.
3. Then a critique of whatever that playtest finds.
