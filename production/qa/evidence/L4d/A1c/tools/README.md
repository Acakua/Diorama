# A1c tools (Vector)

Scripts for the playtest browser (`PT_PORT=9372 PT_WEB=8772 node tools/orchestra/playtest.mjs start A1c --fresh`). Nothing here is loaded by the game.

- `shoot.mjs`, `setup.js`, `tiers.js`, `calls.js`, `perflow.js`, `closeview.js`, `views.js`: A1b's, unchanged apart from the folder name.
- `a1c.py`: A1b's Python side plus this round's helpers: `launch_chain` (plans run one after another in the background, one log each in `raw/logs/`), `compare_sheet`, `set_steps`, `view_steps`.
- `a1c_views.py`: the cameras by name (A1b's, kept). `a1c_shots.py`: the main plan of a session (`plan(tag, url, level)`): day views, the moth, the weather.
- `plans/`: every plan as it was run. The ones the sheets come from: `after-*-vane`, `before`: the vane sets were run from Python before `launch_chain` existed and have no plan file of their own
  (they are `after-*-vane` with the BEFORE page); `{after,before}-{high,low}-all`; `creatures-*` (mandrake, with the cloud sheep hidden and the mandrakes held planted);
  `mossling-*` (page held first, then aimed; near plane 0.3 short of the creature); `budget-*`; `smoke-open`.
- `vane-probe*.js`, `probe-mound.js`: read-outs used while finding where the Blender house's post ends and where the bed's soil lies.

BEFORE is `../stage/before.html`: the page as A1b left it (this round's vane edits taken out again, before any P2 edit was made), with `<base href="/">` and its `loadScript` of
`dao-under.js`, `dao-soft.js`, `dao-critters.js`, `dao-props.js`, `dao-small.js` pointed at the copies in `../stage/before/`. `../stage/before/*.py` are the Blender sources of that moment.
