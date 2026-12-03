# L4a round 2: how the r2-* pictures were taken (Vector, 2026-12-03)

Page pictures: `tools/orchestra/playtest.mjs` on its own port (PT_PORT=9371, 1920x1080, headless Chrome, GTX 1660 SUPER),
page served by the server already running on 8765. Set through `eval` (not by playing): autumn (`W.seaWant=2`),
clear weather (`W.wxWant='clear'`), `setHour`, `settle(60)`, `perf.setQ(level)`, and the HUD hidden with a style rule.

| File | Level | Hour | View (`setView` position, target) |
|---|---|---|---|
| r2-low-iso-12.jpg | low | 12 | [-3,13,21] -> [1,1,0] |
| r2-low-iso-18.jpg | low | 18 | [-3,13,21] -> [1,1,0] |
| r2-high-iso-12.jpg | high | 12 | [-3,13,21] -> [1,1,0] |
| r2-low-wide-12.jpg | low | 12 | [-41.5,37.5,46.2] -> [0,1.5,0] |

The iso view was matched by eye to B-new-low-iso-12.jpg; it is close to it, not identical. The 18 h picture uses the
same view as the 12 h one, not the view of B-new-low-iso-18.jpg.

Blender pictures (`blender/crowns.py -- --preview ... --check ...`): r2-crowns-preview.png (old crown left, three new),
r2-crowns-tree-close/far/flat.png (the same 18 crown places with the old ball, left, and the new crowns, right).
They use a plain Blender material (object colour times baked grey), not the page's foliage shader.
