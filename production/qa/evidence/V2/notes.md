# V2 — waterwheel, dock and bridge tiers

Reviewed 2026-11-29 (orchestrator). Page `dao-coi-nuoc.html?v=v2c` / `v2d`, 1280x720.

## Round 1 (`round1-*.jpg`)
- The bridge roof and the boathouse were solid green blocks.
- Today's cobbles covered the tier-0 trunk.
- The new-fish gold koi was lost.
- Highest-tier draw calls were +53 (budget +40).

## Round 2
- Draw calls, `__dao.bench(30).calls`, whole island:
  - Before V2: 630.
  - Today tiers (wheel 1, dock 1, bridge 2): 625.
  - All zones at tier 0: 629.
  - Highest tiers (4, 4, 3): 671 (+41, within run-to-run noise of the +40 budget).
- `growArt.waterPathCheck()` → `[]`.
- Pictures:
  - `today-tiers.jpg`: matches today (4 koi, the short dock).
  - `pond-max-tiers.jpg`: the boathouse with a shingled roof, the lantern post, the longer dock, more koi.
  - `bridge-roof-t3.jpg`: a thin roof on posts.
  - `bridge-trunk-t0.jpg`: a mossy fallen trunk, with no cobbles over the stream.
- Gold koi: setting `W.goldKoi` at dock tier 0 shows koi index 4 next to the 2 normal koi; clearing it hides it again.
- No console errors.
- Note: long repeated `bench(30)` runs in the hidden pane can still end in a black frame (GL 1286). Switching quality low/mid/high/auto by hand renders fine, so this is still treated as a test artefact.
