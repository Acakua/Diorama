# GD3-F1: tree crowns, grass and flowers become low poly

## Objective
The user's decision (2026-12-01): the trees, grass and flowers have no interaction, so they should be low poly to save
performance. The saved budget may later go to other parts of the island.

Today the foliage costs the most fill time on weak GPUs:
- **Leaves:** 23,504 alpha-tested, double-sided quads (`anim.leaves`, `alphaTest .3`). They are drawn twice, once in the
  scene and once in the shadow map.
- **Grass:** 41,800 instanced blades of 9 triangles each.
- **Flowers:** 224 icosahedra of 80 triangles each.

Numbers: `production/reviews/GD2-perf-data.md`.

When this is done:
- every tree crown is a handful of opaque, flat-shaded low-poly clumps;
- the pines are stacked low-poly cone tiers;
- the grass blades are single triangles;
- the flowers are 20-triangle gems.

The island must still read as the same warm handmade miniature from the default camera: the same tree shapes and
sizes, the same seasonal colours, the wind, snow in winter, and bare boughs in winter.

The art bible §4 still describes flat leaf patches. The user's decision overrides it. The art director (Gemini) will
update the bible and judge the look when its quota returns. Do not edit `design/art-bible.md`.

## Read first
- `AGENTS.md`.
- In `dao-coi-nuoc.html`:
  - `foliageMaterial`, `leafTex`, `buildTrees` (all of it, including the young meadow tree, tier 4);
  - `buildGrass` (the blade geometry and the wildflowers);
  - `Sea.apply` (the leaves branch);
  - `QUAL` and `applyQ` (the `leaf` and `leafShadow` keys);
  - `addSnow` (how snow whitens the faces that point at the sky).
- `design/art-bible.md` §2 "Theo mùa" for the seasonal palettes, which stay as they are.

## Files you may change
`dao-coi-nuoc.html`, and only in:
- `foliageMaterial`, `leafTex`, `buildTrees`;
- `buildGrass`, the blade geometry and the flower geometry only (placement loops unchanged);
- `Sea.apply`, the leaves branch only;
- `QUAL` and `applyQ`, the `leaf` and `leafShadow` handling only;
- the `addSnow` list line (see Spec 1, Snow).

## Spec

1. **Deciduous crowns.** In `buildTrees`, each entry of `blobs` (the branch tips) becomes **one clump**, instead of
   `round(36*t.c)` leaf quads.
   - **Geometry.** Build 3 clump variants from `new THREE.IcosahedronGeometry(1,1)`, non-indexed so that the faces are
     flat.
     - Move each vertex outward or inward by a deterministic ±15%. Use `mulberry`, with the same displacement for
       vertices at the same position, so the clump stays closed.
     - Squash the clump to 80% of its height.
     - Add a per-vertex colour attribute that runs from 0.72 at the bottom to 1.1 at the top, multiplied by
       0.9–1.05 noise per face. This gives the clump light and shade inside.
   - **Instances.** Draw the clumps with one `InstancedMesh` per variant, or a single `InstancedMesh` if you merge the
     variants by index.
   - **Placement and size.**
     - Place each clump at the blob position.
     - Scale it by `br*1.15` (`br` is the radius the leaves used), with ±10% per axis.
     - Give it a random rotation about y.
   - **Colour.** Use the per-instance colour from the existing palette logic (`PAL[t.p]`, the `shade` factor). Keep
     the arrays that `Sea.apply` needs: the base colour, a "pine" flag, the normal's y, the shade.
   - **Material.** A `MeshStandardMaterial`:
     - `flatShading:true`, `vertexColors:true`, `roughness:.8`;
     - no `map`, no `alphaTest`, `side:FrontSide`;
     - `castShadow` and `receiveShadow` on, with no `customDepthMaterial`.
   - **Wind.** Keep the sway from `foliageMaterial` (the same `uTime`/`uWind` formula and the same amplitude), applied
     to the world position. Also apply a slight extra sway that grows with the vertex's height inside the clump.
   - **Glow.** Keep the `uTrans` emissive glow.
   - **Snow.** The tops of the clumps must whiten when `U.snow` rises.
     - Store the material as `anim.crownMat`.
     - Add it to the existing `addSnow` list: grep `for(const m of[woodMat,stoneMat,plainMat`, the line that already
       lists `anim.barkMat`. This is the one line outside the functions below that you may change.
     - `addSnow` wraps any `onBeforeCompile` the material already has, so set the wind `onBeforeCompile` first.
2. **Pines.** Each layer of a pine (the loop over `layers` in `buildTrees`) becomes **one cone tier** instead of 22–92
   quads.
   - **Geometry.** A `ConeGeometry(1,1,7,1,false)`, non-indexed and flat shaded, with the same vertex-colour ramp.
   - **Size and position.**
     - Radius `rr*1.1`.
     - Height `rr*0.9+0.12`.
     - Centred a little below `yy`, so that the tiers overlap like a fir.
     - Random rotation about y.
   - **Colour.** Dark green, from the colour the pine leaves use now.
   - **Instances and snow.** Use the same material as the crowns (instanced the same way), so wind, glow and snow match.
3. **The young meadow tree** (tier 4, `growBand('meadow',4,…)`): its 4 leaf clusters become 4 clumps, built the same
   way as in step 1 and with the same material.
4. **Seasons (`Sea.apply`).** Keep the behaviour, per clump instead of per leaf.
   - **Pines (k==1):** they keep their green. Do not whiten them by colour: `addSnow` does it.
   - **Deciduous clumps:**
     - Spring: 16% of the clumps take a blossom colour from `SEAP.bloom`; the rest take `SEAP.leaf[0]`.
     - Summer: `SEAP.leaf[1]`.
     - Autumn: the base `PAL` colour.
     - Winter: **hide every deciduous clump** (scale 0 in the instance matrix, as today). The bare branches stay, and
       snow lands on them only if `barkMat` already has `addSnow`. Do not add new snow code.
   - Restore the original matrices (`m0`) before each apply, as the code does today.
5. **Quality (`QUAL`, `applyQ`).** The clumps are cheap.
   - They are always all drawn and always cast shadows: drop the `count` and `castShadow` changes for the clumps.
   - Remove the `leafShadow` keys.
   - Keep `leaf` only as the flower fraction it already scales (`anim.flowers.count`).
   - Keep `anim.leaves` as an object with an `inst` field, since other code and the smoke test read
     `anim.leaves.inst.count` and `.castShadow`. If there are several meshes, `inst` is the main crown mesh, and add
     `all:[…]` for the rest.
6. **Grass (`buildGrass`).** Change only the blade geometry.
   - Each of the 3 blades in a tuft becomes **one triangle**: two base vertices at `±w*1.25` and the tip at the lean
     offset. Keep the `uv.y` 0 at the base and 1 at the tip, because the shader uses it for colour, wind and snow.
   - That is 3 triangles per tuft instead of 9. The placement loop, instance count, material and shader stay unchanged.
7. **Flowers.** `IcosahedronGeometry(.026,0)` with `flatShading:true` on their material (20 triangles instead of 80).
   Nothing else changes.
8. **Clean-up.** Remove `leafTex`, and `foliageMaterial` if it is no longer used. Remove `anim.leafTex` if nothing else
   reads it (grep first).

## Constraints
- No change outside the functions listed. No change to colours or palettes, tree placement (`TREES`, `PINES`), bark,
  `anim.fallLeaves`, the meadow tufts, saplings or stumps.
- three.js r170 only. `flatShading` is a material flag, and non-indexed geometry gives the flat normals.
- Do not touch `dao-model-*.js`.

## Look at it
The orchestrator's web server is on port 8765. When your code passes the parse check:
1. Run `PT_PORT=9350 node tools/orchestra/playtest.mjs start f1 --fresh`.
2. Run `PT_PORT=9350 node tools/orchestra/playtest.mjs look whole`, then open the screenshot.
3. Compare it with `production/qa/evidence/GD2-P1-high.jpg`, the old look. The trees should have the same size and
   silhouette, read as soft faceted clumps, and show no holes or floating pieces.
4. Run `PT_PORT=9350 node tools/orchestra/playtest.mjs stop`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- You looked at the screenshot and describe in the report what the trees look like.
- Paste `git diff --stat`.

## Return
The AGENTS.md report block, plus:
- the number of crown clumps and pine tiers;
- the triangle count of one clump.
