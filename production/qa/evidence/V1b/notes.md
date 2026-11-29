# V1b — inside of the house follows its tier

Reviewed 2026-11-29 (orchestrator), page `dao-coi-nuoc.html?v=v1b5`, 1280x720.

- `__dao.interiorCheck()` → `{acts:[],edges:[],nodes:[]}`: every activity spot and path inside is still reachable.
- Interior bands merged per material (7 meshes) and shown by draw range; contiguous at every tier.
- Draw calls, `__dao.bench(30)`:
  - Roof lifted, tiers 0–5: 366 / 391 / 404 / 405 / 432 / 442.
  - Roof down, tiers 0 / 3 / 5: 342 / 343 / 375.
  - Budget: today +10, max tiers +40.
- `inside-t0.jpg`, `inside-t3.jpg`, `inside-t5.jpg`: the roof lifted. Tier 3 matches today's interior (rugs, tablecloth, books, plants).
- `leanto-glass-t4.jpg`: the lean-to glass is see-through; the pots inside show.
- `tower-tarp-t1.jpg`: the tarp is a draped cone held by ropes to the stones.
- No console errors.
- Black frames seen earlier came from long `bench()` runs right after `toggleRoof` in a hidden pane. The pre-V1 page (82a45fe) did the same, so they are a test artefact, not a V1b bug.
