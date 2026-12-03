# L4a round 4: how the r4-* pictures were taken (Vector, 2026-12-03)

Page pictures: `tools/orchestra/playtest.mjs` on its own port (PT_PORT=9371, 1920x1080, headless Chrome, GTX 1660 SUPER),
page served by the server already running on 8765. Set through `eval` (not by playing): season (`W.seaWant`),
clear weather (`W.wxWant='clear'`), `setHour`, `settle(60)`, `perf.setQ(level)`, and the HUD hidden with a style rule.

| File | Level | Season | Hour | View (`setView` position, target) |
|---|---|---|---|---|
| r4-low-iso-12.jpg | low | autumn | 12 | [-3,13,21] -> [1,1,0] |
| r4-low-iso-18.jpg | low | autumn | 18 | [-3,13,21] -> [1,1,0] |
| r4-high-iso-12.jpg | high | autumn | 12 | [-3,13,21] -> [1,1,0] |
| r4-low-wide-12.jpg | low | autumn | 12 | [-41.5,37.5,46.2] -> [0,1.5,0] |
| r4-low-iso-12-summer.jpg | low | summer | 12 | [-3,13,21] -> [1,1,0] |
| r4-low-iso-12-spring.jpg | low | spring | 12 | [-3,13,21] -> [1,1,0] |

Same views as r2-* and r3-*. `perfReport(['low'])` on this machine after the pictures (autumn, 12 h): 272 draw calls, 752973 triangles, bench 4.53 ms; the three crown meshes 47334 triangles in 69 copies, 45560 triangles in 68 copies, 34998 triangles in 57 copies per pass.

Blender pictures (`blender/crowns.py -- --preview ... --check ...`): r4-crowns-preview.png (old crown left, three new),
r4-crowns-tree-close/far/flat.png (the same 18 crown places with the old ball, left, and the new crowns, right).
They use a Blender stand-in material (object colour times baked grey, autumn lean from the colour's alpha), not the page's foliage shader.
