# B10 tools (Vector)

Scripts for the playtest browser (`PT_PORT=9380 PT_WEB=8766 node tools/orchestra/playtest.mjs start B10 --fresh`). Nothing here is loaded by the game.

- `shoot.mjs <plan.json>`: the capture driver. A plan is a list of `{go: url}`, `{eval: js}`, `{file: path, args}` (the text `ARGS` in the file is replaced by the JSON of args),
  `{shot: path}` and `{wait: ms}`; every result is one JSON line. It turns the HTTP cache off.
- `setup.js`, `tiers.js`: as in B9 (hide the HUD and hook the console into `window.__log`; every structure at its top tier). "đủ bạn đảo" adds `../../tools/pals10.js` and `pals.js`.
  A preview set by `tiers.js` is not sticky (the dock and the pals fell back to the saved tier during two sessions), so it is run again before every picture and before every measurement.
- `calls.js`: every GL draw of one hand-driven frame with the shadow map redrawn: pass (scene, shadow, other), owner, part, indices, instances. A draw with nothing in it is listed too
  (three counts those in `renderer.info`). `draw.js`, `perflow.js` (`perfReport` of the levels in ARGS, at noon), `perfhour.js` (`perfReport(['low'])` at the hour the page is in), `bench.js`.
- `objects.js`: every object the scene pass draws. `ghost.js`: things drawn that show nothing (opacity 0, count 0, empty range). `foldscan2.js`: what a static fold could take (written before `Fold`).
- `still.js`: hold the page still (`perf.drive(1e-6)`) and draw hand-driven frames from the same clock, with the fold on or off (`perf.foldStatic(v)`): the pairs behind the "fold on/off" check.
- `tomori.js`, `tomofreeze.js`: look at Tomori from a distance or round her head bone, outline forced on, off or left to `vrmLod` (`V.outForce`).
- `lodsweep.js`: zoom from 20 to 90 units and back in half-unit steps and list which props and structures changed level at each step (`../lod-sweep.json`).
- `koisim.js`, `koizig.js`: how close any two koi come, and how often a koi's turning changes side.
- `salring.js`, `leafshade.js`, `shademap.js`, `lanterns.js`, `glassverts.js`, `tower.js`, `towertier.js`: the probes behind items 3, 7, 8 and 9 of part 2.

The page "before B10" was `git show HEAD:dao-coi-nuoc.html` (commit 3ea25ea, the same bytes as the working copy when this round began) with `<base href="/">` after the first `<meta>`, served from
`production/qa/evidence/L4d/B10/stage/before.html` on the same server, with the same asset files; the copy was deleted after the measurements. The save was wiped before every session.
