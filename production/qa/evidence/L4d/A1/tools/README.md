# A1 tools (Vector)

Scripts for the playtest browser (`PT_PORT=9394 PT_WEB=8771 node tools/orchestra/playtest.mjs start A1 --fresh`; 9383 and 9384 were taken by other sessions). Nothing here is loaded by the game.

- `shoot.mjs`, `setup.js`, `tiers.js`, `calls.js`, `perflow.js`, `perfhour.js`, `towerview.js`: B11's, unchanged apart from the port.
- `a1.py`: the Python side (`run_plan`, `fresh_session`, `built_session`, `edit_page`, `check_page`, `make_before_page`, `HOLD`/`THAW`). `plans/` holds every plan as it was run.
- The underside views are P2a's: `side` = camera (-27, 1.5, 31) looking at (0, -3.5, 0); `below-far` = (-22, -24, 30) looking at (0.5, -6, 0). As in P2a the page is left running:
  set level, season (autumn), hour and view, wait 1.3 s, set hour and view again, wait 0.5 s, shoot.
- The pine views are P2a's `pines-lowangle` and `pines-close`.

"Before" is `git show HEAD:dao-coi-nuoc.html` (7223edd) with `<base href="/">`, served as `stage/before.html`; for the pine pictures `dao-pines.js` was put back to HEAD while the "before" plan ran.
`stage/` now holds only `pines-scratch.blend`, the Blender file `blender/pines.py` was run in (a second Blender process: the first one had another session's file open).
- Part 2: `closeview.js`: a zone from a chosen side. The plan first asks `__dao.viewTest` for every zone's target, waits five seconds for that camera move to end, and only then sets its own views.
  For the "before" pictures of part 2 `dao-props.js` was put back to HEAD while the plan ran.
