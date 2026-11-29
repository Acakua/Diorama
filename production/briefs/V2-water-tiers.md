# V2 — the waterwheel, the dock and the bridge change with their "Sửa đảo" tiers

## Objective
Use the `GrowArt` layer from V1a (`GrowArt.add(zone,from,to,group)`, `hooks[zone](t)`, `preview`)
for three water zones: `wheel` (tiers 0–4, today = 1), `dock` (0–4, today = 1) and `bridge`
(0–3, today = 2). At each zone's **today** tier the scene must look exactly like it does now. Linh
must still fish, cross the bridge and walk every path at every tier.

Plan: `production/plans/visual-progression.md` §4.2, §4.6, §4.7, §10 (read by heading). Concept
images `design/concept/ref/03a*.jpg`, `06a*.jpg`, `06b*.jpg` are described in the tables below.

## Read first
- `AGENTS.md`, then `production/briefs/V-art-common.md` (shared rules, the draw-call budget; tier
  ranges are end-exclusive: "0–2" means tiers 0 and 1).
- `dao-coi-nuoc.html`: `const GrowArt`, the `band()` helper in `buildHouse` (copy its idea, not its
  code: write one small shared helper `growBand(zone,from,to,parent)` that returns a group plus its
  own `Batch`es and use it here), the waterwheel block at the end of `buildHouse`, the line that
  spins `anim.wheel`, `function buildYard` (the bridge and the dock), `BRX`, `BRZ`, `BRY`,
  `furn.dockY`, `furn.basket`, `N.dbank`, `N.dockEnd`, `STREAM`, `function buildWater`, the spirit
  koi in `buildCreatures`, the line that sets `anim.lamp.material.emissiveIntensity` (night glow),
  `groundAt` (how Linh's height is found on the bridge and the dock), `E`, `PATHS`, `buildSpots`.

## Files you may change
`dao-coi-nuoc.html` only: the waterwheel block, `buildYard` (bridge and dock parts), the wheel spin
line, the koi block (only to let a hook show n koi), the night-glow line (to drive the new lanterns),
a new `growBand` helper next to `GrowArt`, and `GrowArt.hooks.wheel/dock/bridge`.

## Spec

### Waterwheel and stream (`wheel`)
| Tier | Look (keep today's parts for tier 1) |
|---|---|
| 0 "Guồng kẹt" | The wheel stands still (`hooks.wheel` sets a flag the spin line reads; spin speed 0, ease back in over 2 s when it starts). Dry brown leaves (P, 10 small flat boxes `#8a6a3a`, `#a07a40`) stuck between the paddles, inside `anim.wheel` so they turn with it later; a broken paddle (one paddle tilted 25°). |
| 1 "Guồng quay lại" | Today. |
| 2 "Máng dẫn nước" | A short wooden flume on X-shaped trestles from the top of the wheel back along the west wall to a round wooden cistern tub (P `#7a5232` with IR hoops) by the house's west corner, a thin trickle into the tub (a narrow flat strip with the water material if simple, else a pale blue P strip). |
| 3 "Kè đá, đèn suối" | Rounded stones (stone batch, `ROCKS`) lining both banks of the stream from the wheel to the rim (sample `STREAM` every 0.35, offset by `s.w`+0.08 to each side, skip where a path or the bridge crosses); 4 paper lanterns (P body `#f2d9a6`, glowing like `anim.lamp` at night) on bamboo poles along the stream; 5 water lilies (flat green discs `#4f7433` with a small pink flower) on calm stretches. |
| 4 "Guồng thứ hai" | A second, smaller wheel (scale 0.6 of the first, same build) on the stream near the rim, turning with the first; a lantern on each wheel's axle post. |

### Dock and pond (`dock`)
| Tier | Look |
|---|---|
| 0 "Ba tấm ván" | Instead of today's deck: three long rough planks side by side (grey-brown `#7a6a55`), one shorter, lying from the bank to `N.dockEnd` at `furn.dockY` on two pairs of posts. No basket (`furn.basket` stays where it is for code that reads it). 2 koi. |
| 1 "Cầu tàu ngắn" | Today (the basket included). 4 koi. |
| 2 "Cần câu bạc" | The deck goes 0.9 further past the end (Linh still stands at `N.dockEnd`), a lantern post at the new end (glows at night), a rack with two silver rods (MT/IR, `#c8ccd2`) near the bank. 4 koi. |
| 3 "Ghế câu, koi vàng" | A three-legged stool beside (not on) Linh's fishing spot, a stone frog (stone batch, small) on a post, 6 koi, one of them gold (`#e8b23a`). |
| 4 "Nhà thuyền" | A small boathouse by the bank in the house style: timber posts, plaster panels, a mossy shingled roof, open towards the water, a rowing boat tied inside, 8 koi. Place it where it blocks no path and no spot (check below). |
- **Koi**: `hooks.dock(t)` shows the first n koi (2, 4, 4, 6, 8) by `visible`; build up to 8 at boot and
  hide the extras, so the golden one is index 4 or 5.

### Bridge (`bridge`)
| Tier | Look |
|---|---|
| 0 "Thân cây đổ" | A mossy fallen trunk across the stream (a `TubeGeometry` along the same curve `by(x)` so its top is where Linh walks, radius 0.17, bark `#5a4330` with moss `#5f6c34` patches), a broken stump at one end, ferns (P cones `#4f7433`) at both ends. |
| 1 "Cầu ván" | Flat wooden planks laid across along the same curve `by(x)` (0.72 wide), two log stringers under them, no parapet. |
| 2 "Tay vịn sơn đỏ" | Today's stone arch with its stone parapets. |
| 3 "Cầu có mái" | Today's bridge plus 4 posts at the corners, a small mossy shingled roof over it, a lantern under each roof end (glows at night), a flowering vine (P, green with pink dots) up two posts. |

The walking surface must be the same at every tier (Linh's height on the bridge comes from code,
not from the mesh): build tiers 0 and 1 to sit on `by(x)`.

### Lanterns
All new lanterns share **one** new `MeshStandardMaterial` (warm emissive), merged into as few meshes
as possible, its `emissiveIntensity` set from the same night value as `anim.lamp` in the existing
line. No lights.

## What today must look like
Wheel tier 1, dock tier 1 and bridge tier 2 are exactly today's scene. Old saves with the silver rod
start at dock tier 2: that is fine.

## Constraints
- Only existing materials plus the one lantern material. No new lights, no per-frame work except the
  second wheel's spin on the existing spin line.
- **Paths**: nothing new may cross an `E` edge, a `PATHS` line or a `buildSpots` spot. Write a
  one-off console check (sample edges every 0.05, test against each new piece's footprint) and report
  it. Move or shrink pieces that hit.
- `foldRigid` folds static meshes per parent: the band groups are held by `GrowArt`, add `GrowArt`
  to the list of objects `foldRigid` scans so the groups stay where they are.
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- `__dao.growArt.preview(z,t)` for every tier of `wheel`, `dock` and `bridge` runs without errors and
  `__dao.growArt.apply(z)` restores the saved tier.

## Return
The AGENTS.md report block, plus the path check result and `__dao.bench(30)` draw calls with all three
zones at their highest tier and at tier 0.
