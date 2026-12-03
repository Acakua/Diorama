# L4b: how the pictures were taken (Vector, 2026-12-03)

Same method and views as `production/qa/evidence/L4a/r4-shots.md`: `tools/orchestra/playtest.mjs` on its own port
(PT_PORT=9371, PT_W=1920, PT_H=1080, headless Chrome, GTX 1660 SUPER; pictures are 1904x985), page served by the server
already running on 8765. Set through `eval`, not by playing: season (`W.seaWant`), clear weather (`W.wxWant='clear'`),
`setHour`, `settle(60)`, `perf.setQ(level)`, and the HUD hidden with a style rule. Test save without a house.

| File | Level | Season | Hour | View (`setView` position, target) |
|---|---|---|---|---|
| low-iso-12.jpg | low | autumn | 12 | [-3,13,21] -> [1,1,0] |
| low-iso-18.jpg | low | autumn | 18 | [-3,13,21] -> [1,1,0] |
| low-wide-12.jpg | low | autumn | 12 | [-41.5,37.5,46.2] -> [0,1.5,0] |
| low-iso-12-summer.jpg | low | summer | 12 | [-3,13,21] -> [1,1,0] |
| low-iso-12-spring.jpg | low | spring | 12 | [-3,13,21] -> [1,1,0] |
| high-iso-12.jpg | high | autumn | 12 | [-3,13,21] -> [1,1,0] |

Compare with the r4-* files of the same name in `production/qa/evidence/L4a/`. Animals, the crane and Tomori move between
runs, so they are not in the same place. Numbers for these views: `production/qa/evidence/L4b/perf.md`.

## Round 2 (r2-*)

Same method, machine and views, after the round 2 changes (2026-12-03). Compare with the r4-* files in
`production/qa/evidence/L4a/` and with the round 1 files of the same name here.

| File | Level | Season | Hour | View |
|---|---|---|---|---|
| r2-low-iso-12.jpg | low | autumn | 12 | [-3,13,21] -> [1,1,0] |
| r2-low-iso-18.jpg | low | autumn | 18 | [-3,13,21] -> [1,1,0] |
| r2-low-wide-12.jpg | low | autumn | 12 | [-41.5,37.5,46.2] -> [0,1.5,0] |
| r2-low-iso-12-summer.jpg | low | summer | 12 | [-3,13,21] -> [1,1,0] |
| r2-low-iso-12-spring.jpg | low | spring | 12 | [-3,13,21] -> [1,1,0] |
| r2-high-iso-12.jpg | high | autumn | 12 | [-3,13,21] -> [1,1,0] |
