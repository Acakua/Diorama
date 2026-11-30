# GD2: performance data for the foliage question (orchestrator, 2026-11-30)

The owner's concern, in their words: the flowers and leaves look **more detailed than they need to be**, and they make
weak devices unplayable at the **Vừa** (medium) setting.

## Setup
- Measured by the orchestrator in the headless harness (`tools/orchestra/playtest.mjs`):
  - 1600×900;
  - a fresh island (all tiers 0);
  - morning;
  - the default camera.
- The visible-mesh census is a walk over the scene graph.
- Frame times come from `__dao.bench(n)`: CPU time of n frames ending in a `readPixels` sync, so roughly GPU-bound time.

## What the quality levels change (`QUAL`, dao-coi-nuoc.html ~4774)
| Level | scale | mp | msaa | ao | dof | shafts | shadow | shadowHz | grass |
|---|---|---|---|---|---|---|---|---|---|
| Thấp (low) | .75 | 1.0 | 0 | 0 | 0 | 0 | 2048 | 10 | .55 |
| Vừa (mid) | .9 | 1.6 | 2 | 1 | 1 | 12 | 2048 | 15 | .85 |
| Cao (high) | 1 | 2.4 | 4 | 1 | 1 | 18 | 2048 | 24 | 1 |
| Tối đa | 1 | – | 4 | 1 | 1 | 18 | 4096 | every frame | 1 |

**No level reduces the tree leaves, the flowers or the terrain mesh.** Only the grass count scales.

## Visible geometry on a fresh island (Cao)
About **1.02 M visible triangles, 188 meshes**. At Vừa, `bench` reports 1.46 M triangles and 306 draw calls per frame,
counting the shadow and depth passes.

| Group | Triangles | Notes |
|---|---|---|
| Grass, `anim.grass` | 376,200 | 41,800 instanced blades × 9 tris. Scaled by `Q.grass`: 85% at Vừa. No shadow. `frustumCulled=false` |
| Island top terrain | **327,080** | one mesh with vertex colours, a 26×26 m footprint. The snow shader is patched in |
| Tree leaves, `anim.leaves.inst` | 47,008 | **23,504 alpha-tested quads** (`alphaTest .3` depth material). `castShadow` and `receiveShadow` are on; `frustumCulled=false`. Drawn again into the shadow map at `shadowHz` |
| Island underside | 45,840 | |
| Flowers, `anim.flowers` | 17,920 | 224 icosahedra × 80 tris |
| Linh (VRM) | about 35,000 | must not be edited |
| Buildings and props | the rest | several of 15–60 k each |

## Frame time on the owner's GPU (GTX 1660 SUPER, ANGLE D3D11, Vừa)
Medians of 3×40 frames:
- 13.9 ms for everything;
- 9.8 ms with grass, leaves and flowers all hidden;
- 9.9 ms at Thấp.

These single runs are noisy (±1–3 ms). The orchestrator is repeating the measurement on **SwiftShader**, a CPU
renderer, as a stand-in for a weak GPU. The results will be added to the defense.

## Rough reading
- On a strong GPU the foliage costs about 3–4 ms of a 14 ms frame at Vừa.
- On a weak integrated GPU, roughly 5–8× slower in fill rate, the same scene is about 70–110 ms, under 15 fps.
- At that scale the fill-heavy parts dominate:
  - alpha-tested leaf quads drawn twice (scene and shadow);
  - 35 k grass blades;
  - a 327 k-triangle ground.
- Nothing at Vừa or Thấp touches the leaves or the terrain.

## After GD2-P1 (2026-11-30): leaves and flowers by level

Fresh island, 10:00, `__dao.bench`, same machine. GTX 1660 SUPER: 3 runs of 60 frames, ms per frame.
SwiftShader (`PT_ANGLE=swiftshader`, a stand-in for a weak GPU, CPU-bound and noisy with machine load): 3 frames.

| Level | leaves drawn | tris | calls | GTX ms (before → after) | SwiftShader ms (before → after) | SwiftShader / Cao (before → after) |
|---|---|---|---|---|---|---|
| Thấp | 5,876 | 0.99M | 287 | – → 6.1 | 3027 → 3353 | 0.34 → 0.21 |
| Vừa | 11,752 | 1.14M | 291 | 13.9 → 6.8 | 7331 → 8334 | 0.82 → 0.53 |
| Cao | 23,504 | 1.56M | 291 | – → 11.5 | 8936 → 15636 | 1 |
| Tối đa | 23,504 | 1.56M | 288 | – → 14.9 | – | – |

- The absolute SwiftShader numbers moved with machine load between sessions (Cao 8.9 s then 15.6 s per frame with no
  change at Cao), so compare the ratios: Vừa now costs about half of Cao, Thấp a fifth.
- Screenshots: `production/qa/evidence/GD2-P1-{low,mid,high}.jpg`. Every crown keeps its shape; Vừa reads slightly
  sparser, Thấp visibly thinner but still full trees.
- Vừa under SwiftShader, one setting removed at a time (ms per frame): as is 7010–7589; no depth of field 6888;
  also no light shafts 6889; also no AO 6843; **also no MSAA 4133**. On a software or fill-bound GPU, Vừa's MSAA ×2 is
  the next big cost, far above AO, DOF and shafts. The lesson order (translucent planes, then screen effects, then
  resolution) holds for the GTX; for a fill-bound device the anti-aliasing comes first. Next round GD2-P2 decides it
  with a side-by-side screenshot.
- Triangles stay at 1M even at Thấp: the terrain (GD2 C11, step 2) is now the largest fixed cost.

## After GD2-P2 (2026-12-01): the ground mesh by level

Ground triangles (`index.count/3`): Thấp 20,570 · Vừa 81,940 · Cao and Tối đa 327,080 (unchanged). The three
geometries are built at load and swapped by `applyQ`; the material is shared, so the snow still works.

Fresh island, 10:00, the house view (`viewTest('house')`), `__dao.bench(60)` ×3, GTX 1660 SUPER. Before = HEAD
`7649774` measured in the same session and view. Not comparable with the table above (different view).

| Level | tris before → after | ms before → after |
|---|---|---|
| Thấp | 974k → 667k | 4.8 → 3.3 |
| Vừa | 1.13M → 0.88M | 5.1 → 4.1 |
| Cao | 1.55M → 1.55M | 7.4 → 7.3 |

Screenshots: `production/qa/evidence/GD2-P2-garden-{low,mid,high}.jpg` (close view) and
`GD2-P2-wide-{low,high}.jpg` (whole island). Vừa reads like Cao. Thấp keeps the island outline; the edge of the
garden plot and the paths are softer because the vertex colours blend over larger triangles. Not measured: the
extra load time of the two smaller builds (about 31% more terrain vertices built once), and any weak-GPU device.
Smoke test passes after the change (0 console errors).

## GD2-P3 (2026-12-01): Vừa without MSAA

Side-by-side at Vừa, 1600×900, fence and grass crop scaled 3× (`production/qa/evidence/GD2-P3-msaa-cmp.png`, left
MSAA ×2, right off): without MSAA the grass blades are sharper, the fence ropes show a faint stair step. Under
SwiftShader MSAA was the largest Vừa cost (7.0–7.6 s → 4.1 s per frame, After GD2-P1). On the GTX the difference is
inside the noise (bench 4.7 ms with MSAA off vs 3.9–4.2 ms with it on in an earlier run of the same view): the GTX is
not fill-bound at Vừa. `QUAL.mid.msaa` is now 0; Cao keeps ×4. After view: `GD2-P3-mid.jpg`.
