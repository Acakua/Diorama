# GD2-P2: Thấp and Vừa draw a lighter ground mesh

## Objective
Codex GD2 C11 (`production/reviews/GD2-codex-1.md`, maintained MAJOR in `GD2-codex-2.md`): the island's ground mesh in
`buildTerrain` is 240 rings × 680 segments, about 326,000 triangles, at every quality level. After GD2-P1 it is the
largest fixed cost: Thấp still draws about 1M triangles (`production/reviews/GD2-perf-data.md`).

When this is done:
- **Cao** and **Tối đa** use today's mesh, unchanged;
- **Vừa** uses a mesh with half the rings and half the segments (about 82,000 triangles);
- **Thấp** uses a quarter of each (about 20,000 triangles);
- switching level swaps the geometry; nothing is rebuilt per frame.

## Read first
- AGENTS.md ("Game craft (game-kit)" check 5: say what your check could not prove).
- `design/game-craft.md` §9.
- In `dao-coi-nuoc.html`:
  - `buildTerrain` (~574–590), and the second grid built right after it (N=96) — leave that one alone;
  - `QUAL`, `applyQ` (~4786);
  - `addSnow(terrain.material, …)` (~4986): the material must stay the same object so the snow keeps working;
  - the double-click raycast (~4701): find out whether it hits `terrain`; it must keep working at every level.

## Files you may change
`dao-coi-nuoc.html`: `buildTerrain`, `QUAL` (one key), `applyQ`.

## Spec
1. Turn the body that builds the geometry into `terrainGeo(rings,segs)` returning a BufferGeometry, same vertex
   placement rule (including the `(i%2)*.0056` offset and the lip ring), colours, uv, normals.
2. In `buildTerrain`, build three: `(240,680)`, `(120,340)`, `(60,170)`; keep them on `anim.terrainGeo={high,mid,low}`.
   The mesh starts with `high`. The material is shared and unchanged.
3. QUAL gains `ground`: low 'low', mid 'mid', high 'high', max 'high'. `applyQ` sets `terrain.geometry` to the matching
   geometry when it differs. No dispose (all three are kept).
4. If the double-click raycast tests `terrain`, it keeps working because it uses the current geometry; say in the report
   what you found.
5. The load time grows by two smaller builds. Report how long `buildTerrain` takes before and after
   (`performance.now()` around the call, printed once with `console.info`, then remove the print or keep it behind the
   existing perf flag if there is one).

## Constraints
- No change at Cao or Tối đa.
- Placement keeps using `hAt`; do not read heights from the mesh.
- No new material, texture or per-frame allocation.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The report gives the triangle count of each geometry (`index.count/3`).
- The report says what you could not check (the look of grass and paths on the coarser ground is checked by the
  orchestrator with screenshots).

## Return
The AGENTS.md report block.
