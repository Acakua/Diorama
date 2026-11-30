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
