# B11 tools (Vector)

Scripts for the playtest browser (`PT_PORT=9381 PT_WEB=8767 node tools/orchestra/playtest.mjs start B11 --fresh`). Nothing here is loaded by the game.

- `shoot.mjs <plan.json>`: B10's capture driver plus `{inject: path}`, which runs a file at the start of every document the plan opens (so a probe can hook the page while it boots).
  A plan is a list of `{inject}`, `{go: url}`, `{eval: js}`, `{file: path, args}` (the text `ARGS` in the file becomes the JSON of args), `{shot: path}` and `{wait: ms}`.
- `b11.py`: the Python side used from the orchestrator's session: `run_plan(name, steps)` writes `plans/<name>.json` and runs it, `fresh_session(url, level)` wipes the save and pins the level,
  `measure_fold`, `edit_page` (exact-string edits that keep the page's BOM and CRLF), `check_page`. `plans/` holds every plan that was run, as it was run.
- `setup.js`, `tiers.js`, `calls.js`, `still.js`, `perflow.js`, `perfhour.js`, `tower.js`: B10's, unchanged. "đủ bạn đảo" adds `../../tools/pals10.js` and `pals.js`.
- `buildsave.js`: a played-up island in the save itself (every zone at its last tier, less the tiers named in ARGS, with the purse to buy the rest), so the page can be opened on a built island
  and tiers can be bought with `__dao.grow.build`. This is not `tiers.js`: that one previews tiers on a new save and nothing of it is saved.
- Item 1: `foldprobe.js` (injected: times every `Fold.bake`, every `Fold.step` and every scene render from the first frame), `foldread.js` (what it saw), `foldstep.js` (the steady cost of `Fold.step`),
  `foldwhy.js` (which sources are not folded, and what their bucket lacks).
- Item 2: `spike.js`: the draws of every frame of a run, by kind of frame (shadow map redrawn or not, sky re-read for the lighting or not), and who drew in the busiest frames.
  `envslice.js`: the lighting's sky built in three frames against the same sky built in one go.
- Item 3: `farview.js`: look at one far isle from the middle of the island (the view's target cannot leave the island).
- Item 4: `towerview.js`: the tower's cone from four sides, in winter. `b11.py` has `tower_shots` (the opening view and the four sides; it lets a level change finish fading before it holds the page) and `make_before_page`.
- Item 5: `fadeview.js` (stop in the middle of a fade), `fadesweep.js` (zoom from 20 to 90 units and back: changes of level, how many faded, draws of the busiest frame).
- Item 6: `housemeshes.js` (what the house still draws by itself), `seen.js` (is the hearth's ember visible from outside: it is drawn flat magenta and the magenta pixels are counted),
  `bitview.js` (close views of the cat vane and the hearth).

The page "before B11" was `git show HEAD:dao-coi-nuoc.html` (commit 60b1c22, the same bytes as the working copy when the round began) with `<base href="/">` after the first `<meta>`,
served as `production/qa/evidence/L4d/B11/stage/before.html` on the same server with the same asset files. `stage/` (that copy and some 25 MB of single pictures the `compare-*.jpg` sheets were
cut from) was deleted when the round ended; `b11.py` still names the URL, so make the copy again before running a "before" plan. The save was wiped before every session.
