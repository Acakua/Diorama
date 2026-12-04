# A1b tools (Vector)

Scripts for the playtest browser (`PT_PORT=9372 PT_WEB=8772 node tools/orchestra/playtest.mjs start A1b --fresh`). Nothing here is loaded by the game.

- `shoot.mjs`, `setup.js`, `tiers.js`, `calls.js`, `perflow.js`, `closeview.js`: A1's, unchanged apart from the port.
- `a1b.py`: A1's Python side with this round's folder and ports (`run_plan`, `fresh_session`, `built_session`, `edit_page`, `check_page`, `HOLD`/`THAW`).
- `views.js`: `__local(object, camera, target)` sets a camera given in an object's own frame (the coop, the house, the island); `__grass(show)` hides or shows the grass.
- `plans/`: every plan as it was run. The last full ones are `after-high-coop-door.json`, `after-low-coop-door.json`, `before-high-coop-door.json`, `before-low-coop-door.json`
  (26 views each), the four `*-mandrake-near.json` (re-shot with the cloud sheep hidden) and `budget-*.json`.

"Before" was `git show HEAD:dao-coi-nuoc.html` (5b568cd) with `<base href="/">` and its six `loadScript('dao-*.js')` of the rebuilt assets pointed at HEAD's copies,
served from `stage/before/`. `stage/` and the single shots in `raw/` were deleted when the sheets were made; the plans still name them.

Things the plans rely on:
- every session sets `W.grow.pal = 10`, `W.grow.t.house = 3`, `W.grow.t.garden = 4` on the new save (moths out, Tomori not camping on the porch steps, watering possible), then previews every zone at its last tier;
- Tomori waters at 7:45-8:30 of her day: the wand pictures are `setHour(8)` and 3.8 s of the page running;
- `setView` cannot bring the camera nearer than the orbit control's least distance, so the close pictures of the moth, the mossling and the mandrake are crops of the middle of the frame;
- a moth, a mossling or a mandrake is where its own walk has taken it: the two halves of a sheet aim at the same creature, not at the same spot.
