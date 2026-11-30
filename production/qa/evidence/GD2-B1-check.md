# GD2-B1 / B1b: Linh gets the same work done at every speed

Bug (PT-GD2-R3, day 2): at 30× the house "Pha thuốc" task said "đang làm" from 10:09 to 16:06 and made nothing.
Cause: `frame()` stepped Linh with `dt*min(speed,3)`, so at 6× and 30× she walked, worked and counted at 3× while
the island and her schedule ran at full speed.

Fix (worker: Codex CLI with workspace-write, because the opencode free models and the agy quotas were all down on
2026-12-01; the orchestrator reviewed the diff and ran the checks below):
- `frame()` steps Linh in island time on her own clock `AG.t`, in sub-steps of the 3× size (`ceil(speed/3)` steps);
- `stepActs` counts plain `dt` again; the two hand-scaled thresholds (admire, campBrew) are plain `20`;
- `__dao.taskTest(a, hours, spd)` steps her the same way;
- the Bếp tab shows the market price (`chợ trả N xu`) instead of the stale `RECIPE.sell`.

## Smoke test (`tools/orchestra/smoke-page.js`, fresh island, GTX 1660 SUPER)

Shortcuts: `taskTest` simulates 3 island hours off-screen; buildings injected at tier 1 (house, dock, coop,
garden) and restored after. This isolates the mechanism; it does not replay the ordinary journey.

| task, 3 island hours | 1× gain | 30× gain before | 30× gain after |
|---|---|---|---|
| chop, no buildings | 11 | 1 | 10 |
| brew, camp cauldron | 1 | 1 | 1 |
| brew, house built | 1 | 0 | 1 |
| fish, dock built | 4 | not measured | 4 |
| eggs, coop built | 3 | not measured | 3 |
| harvest, new garden | 0 (closed: nothing ripe) | — | 0 |

Everything else in the smoke test unchanged: layout clean, every zone's view and admire visit run, crane flies,
quality levels, a day at 30× turns, no bad numbers, 0 console errors.

## Cost
rAF rate over 3 s, same machine (180 Hz screen): committed page 180 fps at 1× and at 30×; fixed page 180 fps at
1×, 146 fps at 30× (about 1.3 ms more per frame, only while at 30×). Target is 60 fps when active.
