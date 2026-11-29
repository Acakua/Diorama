# V1a — the house changes with its "Sửa đảo" tier (outside), and the shared tier-art layer

## Objective
V0 made house projects work (tiers 0–5 of zone `house`, effects through `Grow.fx`), but the house
still looks the same at every tier. Make the **outside** of the house show its tier, from a run-down
cottage (tier 0) to the witch's house (tier 5), while tier 3 looks **exactly like today's house**
(old saves start at tier 3). Build a small shared layer, `GrowArt`, that later tasks (waterwheel,
dock, garden…) reuse. The inside of the house is a separate task (V1b): do not touch `buildInterior`.

Plan: `production/plans/visual-progression.md` §4.1 (the house table), §9 (last bullets), §10
(read by heading). Concept art: `design/concept/ref/01a*.jpg`, `01b*.jpg`, `01c*.jpg` (described
below; you do not need to open them).

## Read first
- `AGENTS.md`.
- `dao-coi-nuoc.html`: `class Batch`, `function buildHouse` (all of it), `const Grow=` (`tier`,
  `build`), `const Inner=` (`scan`), `function foldRigid` (the roots line), the boot line that calls
  `buildHouse();…` and the `compileAsync` line after it, every use of `anim.chimneyTop`, `anim.lamp`,
  `anim.glass`, `anim.roofMeshes`, `N`, `E`, `PATHS`, `buildSpots`, `insideHouse`, `hl(`.

## Files you may change
`dao-coi-nuoc.html` only: `buildHouse` (not `buildInterior`), a new `const GrowArt` placed right
after `const Grow`, one call in `Grow.build`, one call after the boot `compileAsync`, the code that
reads `anim.chimneyTop` (only if it caches it), and the `window.__dao` hooks.

## Spec

### 1. `GrowArt` (doc comment on each method)
```js
const GrowArt={bands:{},hooks:{},
  /** show obj only while the zone's tier t is from <= t < to (to defaults to Infinity); returns obj */
  add(z,from,to,obj){…},
  /** set every band of zone z for tier t (default Grow.tier(z)), then call hooks[z](t) if any */
  apply(z,t){…},
  applyAll(){…},
  /** test hook: show tier t of zone z without saving (screenshots); apply(z) puts it back */
  preview(z,t){…}};
```
- `Grow.build(z)`: call `GrowArt.apply(z)` right after the tier is raised, before `Grow.onBuild`.
- Boot: every band stays **visible** until the boot `compileAsync` has finished (so its shaders are
  compiled and nothing hitches later); right after `await warm` call `GrowArt.applyAll()`.
- `window.__dao.growArt=GrowArt`.

### 2. How to build a band inside `buildHouse`
Write a small local helper `band(from,to,roof)`: it makes a `THREE.Group` (child of `g`, or of `lift`
when `roof` is true, so it lifts with the roof), registers it with `GrowArt.add('house',from,to,grp)`,
and returns an object with **its own** `Batch`es on the same materials (`woodMat`, `stoneMat`,
`plasterMat`, `plainMat`, `ironMat`) plus `glass(w,h,m)` (same `glassM`). Build every band's batches
into its group just before the existing `W.build(g);…` line, so all band meshes are in
`anim.roofMeshes` when they are in `lift`. Single meshes that move into a band (`anim.lamp`, the sign)
are added to the band group instead of `g`; keep `anim.lamp` pointing at the same mesh.

Today's parts that only appear at a higher tier are **moved** from the shared batches into a band
batch (same geometry, same colours, same random calls order is not required). Never duplicate a part
in two bands that show at the same tier.

### 3. The bands (tier ranges are `from`–`to`, "→" means no upper end)
| Band | Tiers | Where | What |
|---|---|---|---|
| wreck | 0–1 | g / lift | **Left front window boarded**: two grey planks crossed over the window at u −1.95…−1.15 on the front run (colour `#8a8378`, `#7d766e`, 0.1 wide, proud of the shutters), 4 nail heads (IR). **Roof patches** (lift): 3 patches of 3–4 grey weathered planks (`#8f8880`, `#7d766e`) lying on the shingles, at slightly different angles, one on the back slope. **Bare plaster**: 6–8 irregular patches where plaster fell off (thin boxes 0.01 proud of the plaster face; half show stone `#9b8f80`, half show lath strips `#b8a27a`), on the front and both gable walls, never over a window. |
| roofHoles | 1–3 | lift | The shingles of two small roof areas (front slope about x 0.4…1.2, rows 3–5; back slope about x −1.6…−0.8, rows 6–8) are **taken out of the main roof** and built here in honey colours (`#c8923f`, `#b98a30`, `#d4a24e`, jitter .08): freshly mended tiles. At tier 0 those areas show the dark roof boards underneath, which reads as holes. |
| roofOld | 3→ | lift | The same shingles as `roofHoles`, in the normal roof colours (exactly today's look at tier 3). |
| tired | 0–2 | g | **Damp stains**: 5 large faint patches a little darker than plaster (`#cbbd9f`), proud by 0.008, low on the walls. **Ragged chimney top**: 5–6 loose stones (cS) at uneven heights on top of the 3.9 course, 2 stones fallen on the ground at the chimney foot. **A three-legged stool** (W/DK) standing exactly where the bench seat is (centre x −1.0, z 2.12, seat top at the bench seat height `FLO+.295`, seat about 0.34 across): Linh's `tea` and `letter` activities sit at `porchS` = `hlH(-1.0,2.14,0)` and must still sit on something. A tin bucket (IR) next to it at x −0.5. |
| signPost | 1–2 | g | The hanging sign sits on a single post (DK, 0.09 wide, from the ground to 1.6) beside the steps at x 1.05 with a short arm; the sign mesh is the same one (see `porch`). Simplest: give the sign a second position for tier 1 in `hooks.house`. |
| boxes | 1→ | g | The two **front flower boxes** (today's `run.flowers` boxes and flowers in `windowAt`). |
| porch | 2→ | g | Everything of today's porch **except** the deck planks, the deck fascia, the stone piers and the two stone steps (those stay always, so Linh's path still stands on wood): posts, brackets, railings, balusters, the shingled porch roof and its fascia, the bench, the lantern arm and `anim.lamp`, the hanging sign and its chains (the sign mesh moves to the `signPost` place at tier 1 via the hook), the water butt and the broom stay always. |
| dormers | 2→ | lift | The two front dormers: walls, glass, frames, cheeks, roofs, shingles, ridges. |
| dormerFill | 0–2 | lift | The shingles the main roof loop skips for the dormers (`sd>0&&dormers.some(…)`), built here so the slope is whole when there are no dormers. |
| chimneyTop | 2→ | g | The chimney courses above y 3.9, the top slab and the two pots. The courses below 3.9 and the solid core below stay always (split the second `course()` call at 3.9 and the `BX(.28,2.2,.4)` core so nothing pokes out). |
| tarp | 0–3 | lift | **The tower stops at y 2.9** under a canvas tarp: a low draped cone (radius TR+.12, height .45, 14 segments, `#8a8f7a` with a few darker `#6f7563` patches as a second cone slightly offset), 4 ropes (thin IR cylinders) down to 4 stones (cS) sitting on the top course. |
| towerTop | 3→ | lift | The tower masonry courses with centre y above 2.9, every window whose opening is above 2.9 (glass, sills, lintels, mullions), the slate cone and all its parts, the moon and finial. (The owl and its perch under the cone come from `buildCreatures`; leave them alone, a later task ties them to the tier.) |
| lean | 4→ | g | **Glass herb lean-to on the east gable**: a frame of DK posts and rails from the wall at x = hx out to x = hx+0.95, z 0.0…1.8, roof sloping from y 2.0 at the wall to 1.35 at the outer edge, glass panes (`glassM`) on the roof, the front and the outer side, a low plastered knee wall (PS, 0.35 high) under the glass, two shelves inside with clay pots (`#b0603a`) and green herbs (P spheres and cones `#4f7433`, `#5d8a3c`), three bunches hanging from the roof frame. It must not cover Linh's paths: see Constraints. |
| balcony | 4→ | lift | A wooden balcony round the tower at y 3.0 (just under the upper windows): a ring deck (radius TR+0.05 to TR+0.45, 32 planks), 16 small brackets under it, a railing (posts every 0.35 and a top rail) — only on the arc that is outside the hall (skip angles where `inHall`). |
| boxesAll | 4→ | g | Flower boxes like the front ones under every other window (back and both gables). |
| witch | 5→ | g / lift | **Door**: a moss-green painted face (`#4f6b3a`) laid 0.005 in front of today's door shape inside `anim.door` (so it swings), a brass ring knocker (`#c09a52`) and a small crescent of `glassM` in place of the round pane. **Crystal string lights** along the porch roof's front edge: 14 small octahedrons (radius .035) on a sagging line between the outer posts, one merged mesh with one material that glows like the lantern at night (drive its `emissiveIntensity` from the same value as `anim.lamp`). **Bunting**: 12 small cloth triangles (P, `#d84a33`, `#e9c23f`, `#5d8a3c`, `#7a5ea8`) on a line under the porch roof. **Cat weathervane** (lift): a flat cat silhouette (ExtrudeGeometry depth .02, IR `#1e1c1b`) on a thin pole on the ridge at x −1.5, with a small N-S cross. **Roof flowers** (lift): 5 small clusters of tiny flowers (P spheres radius .02–.035, pinks, whites, yellows) among the moss on the front slope. |

### 4. `GrowArt.hooks.house(t)`
- Smoke: `anim.chimneyTop` (world point) is at the pot top for `t>=2` and at the ragged top (about
  y 4.0 house units) for `t<2`. Compute both at build time; set the vector in place (`copy`), never
  replace the object if other code keeps a reference.
- The sign: the `signPost` position for `t===1`, today's position for `t>=2` (hidden at 0 because its
  band is hidden; put the sign mesh in its own tiny group if that is simpler).

## What tier 3 must look like
Exactly today's house: same parts, same colours, same positions. The only allowed difference is
that today's shingles are split between the main roof and `roofOld`.

## Constraints
- Use only the house's existing materials, `glassM`, and at most **one** new material (the crystal
  lights). No new lights, no new shadow casters bigger than today's parts, no per-frame work.
- **Linh's paths**: the lean-to footprint (and every band at any tier) must not cross any edge of
  `E` between nodes of `N`, any `PATHS` line or any `buildSpots` spot. Write a one-off check in the
  console (sample each edge every 0.05 and test against the lean-to rectangle transformed to world
  with the house matrix), shrink the lean-to depth (down to 0.7) if anything hits, and report the
  result.
- `foldRigid` merges static meshes that no state object holds: add `GrowArt` to the list of objects
  it scans (next to `Place`), so anything registered as a band is never folded away.
- `Inner.scan` moves children of `anim.houseG` that sit fully inside the hall into the hidden
  interior group; outside bands do not sit inside, keep it that way.
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- In the page console, `__dao.growArt.preview('house',t)` for t = 0…5 shows each tier without
  errors, and `__dao.growArt.apply('house')` puts the saved tier back.

## Return
The AGENTS.md report block, plus: the path check result, and the draw calls from
`__dao.bench(30)` at tier 0, 3 and 5 (preview each, then bench).
