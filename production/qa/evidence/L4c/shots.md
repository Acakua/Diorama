# L4c: how the pictures were taken (Vector, 2026-12-03)

`tools/orchestra/playtest.mjs` on its own port (PT_PORT=9371, PT_W=1920, PT_H=1080, headless Chrome, GTX 1660 SUPER;
pictures are 1904x985), page served by the server already running on 8765. Set through `eval`: level `low`, autumn,
clear weather, hour, `settle(60)`, HUD hidden with a style rule, view with `setView`. The camera is in the page's
anchored mode (the default), which keeps `setView` within its limits.

| Files (before-, after-) | Hour | View (`setView` position, target) |
|---|---|---|
| under-low-angle | 12 | [-30,-14,34] -> [0,-4,0] (about the lowest the anchored view goes) |
| under-default | 12 | [-32.6,29.5,36.3] -> [0,1,0] (the opening view, 57 out) |
| under-wide | 12 | [-41.5,37.5,46.2] -> [0,1.5,0] |
| under-iso | 12 | [-3,13,21] -> [1,1,0] |
| far-wide-12, far-wide-18, far-wide-22 | 12, 18.2, 22 | [-41.5,37.5,46.2] -> [0,1.5,0] |

`after-far-wide-12-spring/summer/winter.jpg`: the same view with `W.seaWant` 0, 1, 3. `after-all-iso-12.jpg` and
`after-all-default-12.jpg`: both changes together. `blender-far-isles.jpg`: the five 512 px Blender renders over the
noon horizon colour; `blender-far-isles-masks.jpg`: their masks (red snow, green season leaves, blue water).
Numbers: `production/qa/evidence/L4c/perf.md`.

## Round 2

Same driver and settings. `r2-far-wide-*`: the wide view above; seasons through `W.seaWant` (0 spring, 1 summer,
3 winter) with a page reload before going back to autumn, because snow melts slowly. `r2-far-turn-left-12.jpg` and
`r2-far-turn-right-12.jpg`: the wide view turned about the island's axis. `r2-far-low-angle-12.jpg`:
`[-34,-9,40] -> [0,-2,0]`. The two `-windows` pictures set `count=4` on the pane meshes from outside the page, since the
test save has earned none. `r2-blender-far-isles.jpg`: the 512 px renders, in leaf above and winter below.
