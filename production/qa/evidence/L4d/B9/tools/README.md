# B9 tools (Vector, session 3)

Scripts for `PT_PORT=9380 PT_WEB=8766 node tools/orchestra/playtest.mjs eval-file <file>`. Nothing here is loaded by the game.
Each file holds the last arguments it was run with.

- `setup.js`: hide the HUD, hook console errors into `window.__log`, set a quality level, noon, clear sky.
- `tiers.js`: every structure at its top tier (the "max" state).
- `draw.js`, `perf.js`: `drawReport()` and `perfReport(['low','high'])`.
- `ground.js`: triangles of the ground now, tiles per step, tiles in view. `g2.js`: tufts, third blades and the grass uniforms.
- `softstate.js`: every soft piece with its three triangle counts, the shape in use, whether it is drawn and whether it casts.
- `crack.js`: walk camera poses and quality levels and read the ground's index buffer back: open edges that are not the lip's outer ring, doubled edges, degenerate triangles.
- `sweep.js`: a zoom and orbit over real frames with `Ground.step` and `Ground.fill` timed.
- `bench.js`, `highbench.js`, `experiment.js`: the interleaved benches and the same-page LOD on/off test behind `../bench-interleaved.json`.
- `meshdump.js`: tiles and triangles for `../ground-lod-map.png`.
- `refresh.js`: fetch the page and `dao-soft.js` again past the HTTP cache (the playtest browser otherwise keeps an old `dao-soft.js`).

The page "before B9" was `git show HEAD:dao-coi-nuoc.html` with `<base href="/">` after the first `<meta>` and `dao-soft.js` pointed at
`git show HEAD:dao-soft.js`, both served from this folder; the two copies were deleted after the measurements.
