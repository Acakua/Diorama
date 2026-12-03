# L4d audit tools (Vector)

Scratch helpers for the stage A inventory. Nothing here is loaded by the game.

- `collect.js`, `tiers.js`, `setup.js`, `inventory.js`, `tech.js`, `views.js`: scripts for `playtest.mjs eval-file`.
- `baseline-drawReport.json`, `baseline-perfReport.json`: raw numbers behind `../perf.md`.
- `provenance-max-high.txt`: every drawable of the fully built island at High, by builder, GrowArt band and the builder line that added it.

The provenance listing came from a throwaway copy of `dao-coi-nuoc.html` (deleted afterwards) with two changes: `<base href="/">` after the
first `<meta>`, and after `import * as THREE from 'three';` a patch of `THREE.Object3D.prototype.add` that stores the call stack
(function:line) of the first `add` in `userData.src`; in `foldRigid` the merged mesh also kept the `src` and triangle count of each piece.
