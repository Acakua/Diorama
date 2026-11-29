# E1 — Structures appear only from tier 1; tier 0 is an empty building site

Read `AGENTS.md`, `production/plans/E-dao-trong.md` and `production/briefs/V-art-common.md` first. This brief wins
where they differ. Do not start a browser or a server.

## Why
A new game must start from an empty island. Today, tier 0 of every zone is a run-down but complete structure (a house
with a holey roof, a broken wheel, a stump of a mill tower, and so on). After this round:
- **Tier 0** of each structure zone shows **nothing of the structure**. It shows only an empty building site.
- **Tier 1 and up** look exactly as they do today.

## Zones
- **Structure zones (change these):** `house`, `wheel`, `garden`, `wood`, `coop`, `dock`, `mill`, `bridge`, `yard`,
  `paths`.
- **Nature zones (do not change):** `stones`, `deep`, `meadow`, `pals`, `marks`.

## What to do in each structure zone
1. **Inventory.** Find every part of the zone that shows at tier 0. That includes parts built outside any band, which
   are always visible. Places to look:
   - `buildPlaces`, `buildHouse`, `buildInterior`, the soft furnishings (`dao-soft.js` loader), `buildYard` (bridge,
     dock, wood, garden, coop, yard, paths), `buildWater` (wheel, flume), `buildHens` and `buildLife`.
   - Shadow proxies (PERF3), lantern lists (`anim.lamp` users), chimney smoke and window glow.
2. **Structure parts** (built things: walls, roofs, posts, planks, fences, beds, lamp posts, crates, wheels, pipes):
   - Move each part into a band that shows from tier 1: `GrowArt.add(z,1,Infinity,obj)`, or `growBand(z,1,…)`.
   - A part already in a band `from 0` keeps its `to`, but its `from` becomes 1, so that it shows at the same tiers as
     today except tier 0.
   - **Bands that show only at tier 0** (`from 0, to 1`: the ruin, holes, broken pieces, tarps) are **deleted**. Delete
     their geometry code too.
3. **Things that move or glow** must also stop at tier 0. Do this in the zone's `GrowArt.hooks[z]`, or add a hook:
   - the house chimney smoke and the house window and door glow;
   - the wheel spin (already `t>=1`);
   - the pumpkins (`furn.pumpkins`) and garden crops;
   - the hens (hidden at coop tier 0);
   - the lamp posts' light (only lamps that are visible may glow);
   - the dock's koi stay as they are, since they are wild fish.
4. **The house** at tier 0 hides its outside, its tower, its porch, its interior and the soft furnishings.
   - Keep `HOUSE`, `H`, the walk-graph nodes and the spot positions exactly as they are, because other code reads them.
   - E2 moves Linh to a camp, so at tier 0 she may walk through the empty site this round. That is expected.
5. **Keep the stream, the terrain, trees, grass, rocks, the fallen log over the stream (bridge tier 0), and the
   chopping block.** These are nature or the camp.
   - If the dirt footpaths are painted into the terrain texture, keep them: they read as worn trails.
   - If they are meshes in the `paths` zone, they show from tier 1.

## The building site (tier 0 only)
Add one shared helper next to `growBand`: `siteMarker(zone, cx, cz, w, d, yaw, opts)`. It builds one
`growBand(zone,0,1)` with:
- **Stakes:** four corner stakes (`woodMat`, about 0.05 × 0.45 × 0.05, slightly tilted at random) at the corners of
  a `w × d` rectangle centred on `(cx,cz)` and turned by `yaw`. Set them on the ground with `hAt`.
- **String:** a string between the stakes at height 0.32 (thin boxes, 0.012 thick, in a hemp colour like `#b9a27a`).
  Use `plainMat` with vertex colour if that is how other parts colour plain material. Set `castShadow=false`.
- **Planks:** a small stack of 3–4 planks (`woodMat`, 0.9 × 0.04 × 0.14) next to one corner, outside the rectangle.
- **Stones (optional):** `opts.stones` adds a pile of 5–7 small stones (`stoneMat`) instead of one plank.
- **Batches:** at most 2 (wood and plain, or stone).

Footprints. Use the real footprint of each structure, read from its own builder: house front wall and depth, coop
crate, mill base, woodshed, wheel housing, garden bed area, dock start at the bank (`N.dbank`), the yard props. A
footprint is not just `GROW.zones[z].at`.
- `bridge`: no site; the fallen log is its tier 0.
- `paths`: no site. Tier 0 simply has no stepping stones, cobbles or lamp posts.
- `yard`: one small site only if its tier-1 props stand on their own spot; otherwise none.
- `house`: the biggest site, with `opts.stones`.

## Must not break
- At tier ≥ 1, every zone looks **exactly** as it does today. `GrowArt.preview(z,t)` for t ≥ 1 shows the same objects
  as before this change.
- Old saves: their tiers do not change, and they render as before for tiers ≥ 1.
- Nothing in a site crosses an `E` edge, a `PATHS` line or a `buildSpots` spot. Run the one-off console check from
  V-art-common against the site footprints and report it.
- `foldRigid` and static freezing must not merge a moved part into a mesh that is always visible. If a part is folded
  into a shared batch today, split it out into its band.
- No per-frame work and no allocations in the frame loop.
- **Draw calls:** with **all** structure zones at tier 0, `__dao.bench(30).calls` must be **lower** than with all of
  them at their `today` tier. At the `today` tiers, the calls stay within +5 of before.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Add `__dao.growArt.allTo(t)`, a test hook. It previews every **structure** zone at tier t, or at
  `min(t, tiers.length)`. `allTo(-1)` applies the saved tiers again.

## Report
- The AGENTS.md report block.
- The inventory, per zone: what moved to a `from 1` band, which tier-0 bands you deleted, and which site marker you
  added with its footprint.
- The path check result.
- Anything you were unsure was "structure" or "nature".
