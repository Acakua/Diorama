# GD2-P1: the Vừa and Thấp levels thin the foliage and drop leaf shadows

## Objective
The owner reports that the leaves and flowers are more detailed than they need to be, and that weak devices cannot
play at Vừa. Codex GD2 C10 and C12 confirm it (`production/reviews/GD2-codex-1.md`), and so does the census in
`production/reviews/GD2-perf-data.md`:
- the quality levels scale only the grass;
- 23,504 alpha-tested leaf quads are drawn and also cast shadows at every level.

When this is done:
- **Vừa** draws about half the leaves and flowers and less grass, and its leaves cast no shadow;
- **Thấp** draws about a quarter of them;
- **Cao** and **Tối đa** look exactly as today;
- every crown is thinned evenly. No tree may lose its crown.

This is step 1. The terrain mesh (C11) is step 2, a separate round, so each gain is measured alone.

## Read first
- AGENTS.md.
- `production/reviews/GD2-perf-data.md`.
- In `dao-coi-nuoc.html`:
  - `QUAL`, `applyQ` and `setLevel` (~4774–4785);
  - `buildTrees` (~1059–1090): the `leaves` array, the `InstancedMesh`, `anim.leaves = {inst,k,f,ny,m0,c0}`;
  - `buildGrass` (~1149–1176): `anim.grass`, `anim.grassMax`, `anim.flowers`, `anim.flowersMax`;
  - the season apply that rewrites leaf matrices and colours from `m0`/`c0` (~4923);
  - the season line that sets `anim.flowers.count` from `SEAP.flowers` (~4930).

## Files you may change
`dao-coi-nuoc.html` only, in the functions named above.

## Spec
1. **QUAL gets one key, `leaf`**, the fraction of leaf and flower instances drawn:
   - low .25, mid .5, high 1, max 1.
   - Change `grass` to: low .3, mid .5, high 1, max 1.
   - Add `leafShadow`: low 0, mid 0, high 1, max 1.
2. **Even thinning.**
   - In `buildTrees`, shuffle the `leaves` array once before the `InstancedMesh` is filled, with the page's seeded
     `rand` so it stays deterministic.
   - Every per-leaf array (`k`, `f`, `ny`, `m0`, `c0`, `aN`) is built from the shuffled order, so the indices stay in
     step.
   - Then a lower `inst.count` removes leaves spread over all trees.
   - Do the same for the flowers if their instances are laid out zone by zone. Check how `buildGrass` places them.
3. **applyQ**:
   - `anim.leaves.inst.count = Math.max(1, Math.floor(N*Q.leaf))`, where N is the full leaf count;
   - `anim.leaves.inst.castShadow = !!Q.leafShadow`. Force one shadow redraw after it changes, the way `shadowN=99`
     already does.
   - Flowers: the season sets their count from `SEAP.flowers[si]`. Make both places use
     `Math.round(anim.flowersMax*SEAP.flowers[si]*Q.leaf)`, so neither overwrites the other. Keep the current season
     index where `applyQ` can read it.
4. **The season apply** rewrites matrices for all `n` leaves. Keep it writing all of them, so that raising the level
   later shows correct leaves without a rebuild.
5. **Auto level.** `Auto` steps between levels. Leave its logic alone. It now gets a cheaper Vừa and Thấp for free.

## Constraints
- No change to Cao or Tối đa visuals: same counts, same shadows.
- No new geometry, material or texture. No per-frame allocation.
- Do not touch the terrain, the camera, the UI or any text.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `__dao.perf.setQ('mid')` gives `anim.leaves.inst.count` about N/2 and leaf `castShadow` false. `setQ('high')` gives N
  and true. Write the numbers you expect in the report.
- The report says how the flowers were found to be laid out, and whether they needed the shuffle.

## Return
The AGENTS.md report block.
