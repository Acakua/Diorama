# E2 — Linh's camp while the house is not built, and her day without the structures

Read `AGENTS.md`, `production/plans/E-dao-trong.md` and `production/briefs/V-art-common.md` first. This brief wins
where they differ. Do not start a browser or a server.

## Background
After E1, each structure zone at tier 0 shows only a building site. Linh's day still sends her into a house that is
not there:
- `insideHouse` and `groundAt` lift her onto the floor, the porch or the dock.
- `schedule()` picks activities at structures that do not exist.

This round gives her a camp and a day that fits the island's current tiers.

## Read first
In `dao-coi-nuoc.html`:
- `const N`, `const E`, `PATHS`, `G`, `route`, `nearestNode`, `insideHouse` and `groundAt`.
- `schedule()`, `const ACT`, `plan()`, `stepAgent`, `AG.inside`, `DRY` and the `shelter` activity.
- `buildSpots`, the E1 site markers (`siteMarker`) and `GrowArt`.
- `anim.lamp`, the night value, and how the house hearth fire and chimney smoke are driven.
- `Magic.candles`, `Magic.book` and the props (`bowl`, `paddle`, `cup`, `quill`, `needles`, `letter`).

## 1. The camp (art)
- **Band.** The camp is a `GrowArt` band of the `house` zone that shows only at tier 0: `growBand('house',0,1)` plus any
  `GrowArt.add('house',0,1,…)`. When the house is built, the camp packs away. The V7 reveal already plays at the house.
- **Place.** Choose an open spot near the yard, about 2–3 units from `N.yard`, that does not touch:
  - the house site;
  - any other E1 site;
  - an `E` edge, a `PATHS` line or a `buildSpots` spot;
  - the stream (`samp(GW,x,z)` must stay ≥ .1 over the whole footprint).
  
  Report the point you chose.
- **Parts.** Warm, hand-made, a witch's camp. Use only existing materials (`woodMat`, `clothMat`, `stoneMat`,
  `plainMat`, `ironMat`, `lanternMat`).
  - A small A-frame **tent**: canvas in `clothMat`, about 1.4 long, 1.1 wide and 0.95 high, with two poles and a
    rolled-up flap on the front. Inside it, a bedroll; it may be seen through the flap.
  - A **campfire**: a ring of 7–8 stones and 3 crossed logs. The embers use `lanternMat`, so they glow at night from
    the same night value as the lamps.
  - Over the fire, a small **cauldron** on an iron tripod.
  - A **log seat** beside the fire.
  - A crate with 2–3 potion bottles. Bottles may reuse the house shelf bottle geometry, if it can be shared.
- **Ember glow.** E1 multiplies `anim.lamp` and `lanternMat.emissiveIntensity` by `houseOn` in the frame loop, so
  anything on `lanternMat` is dark while the house is at tier 0. Pick one fix:
  - Give the camp embers their own glow, driven from the night value at house tier 0. Use a clone of `lanternMat`;
    this is the one allowed new material.
  - Or change E1's multiplier so that `lanternMat` stays lit while the camp shows.
  
  The path lamps are already hidden at paths tier 0.
- **Smoke and glow.** At house tier 0, move the chimney smoke source to the campfire, with a lower and thinner column.
  The house window glow stays off. Use the house zone's hook; do no per-frame work beyond what the smoke already does.
- **Budget.** At most 4 batches for the camp. The draw-call rule is the same as in E1: all structure zones at tier 0
  must still draw fewer calls than at the `today` tiers.

## 2. Walk graph and ground
- **Camp nodes.** Add `camp` (the fire stand), `campSeat` (the log), `tent` (in front of the flap) and a link to
  `yard`. The new edges must not cross the house site or the other E1 sites. Give them flag 0, so no painted path is
  drawn; or flag 1 if a path is painted at runtime only for tiers ≥ 1.
- **House at tier 0:**
  - `insideHouse()` returns false.
  - `groundAt()` skips the floor, the porch and the porch steps, so Linh stands on the terrain.
  - `route()` never uses the house nodes (`bedS` … `deskS`, `doorIn`, `porchS`, `doorOut`). Do this by skipping those
    nodes when the house is at tier 0; do not rebuild `G`.
- **Dock at tier 0:** `groundAt()` skips the dock plank height, and `route()` does not use `dockEnd`.
- **Bridge at tier 0:** Linh still crosses the stream on the fallen log over `bE`–`bW`. Check that her height follows
  the log, not the missing arch. Adjust that part of `groundAt` for tier 0 only.

## 3. Her day at the island's tiers
Add one function, `fitAct(id)`. `schedule()` returns `fitAct(id)`; `plan()` calls it too, so that `__dao.goto` and the
ledger tasks also follow it. It maps each activity to one that is possible now.

| When | Activity | Becomes |
|---|---|---|
| house tier 0 | `sleep`, `shelter` | `campSleep`: lies in the tent on the bedroll |
| house tier 0 | `breakfast`, `lunch`, `dinner` | `campEat`: on the log seat with the bowl |
| house tier 0 | `cook`, `bake` | `campCook`: stirs the cauldron |
| house tier 0 | `brew` | `campBrew`: at the cauldron with the paddle; violet sparks rise from it as in the tower brew |
| house tier 0 | `night`, `study`, `reply`, `knit` | `campRead`: on the log, with the book, quill or needles prop as the original had |
| house tier 0 | `sweep` | `campTidy`: casts at the camp ground |
| house tier 0 | `tea`, `letter` | the same activity at `campSeat` |
| garden tier 0 | `water`, `harvest`, `sow` | `gather` |
| coop tier 0 | `feed`, `eggs` | `chop` in the morning, `read` in the afternoon |
| dock tier 0 | `fish` | `read` |

- **Other structures.** Find every other activity whose node or prop belongs to a structure zone that can be at tier 0
  (for example `laundry`, `play` and `rake` in the yard, or `scope` at the stones). Map each one to a sensible camp or
  nature activity, and list them in the report.
- **Texts.** Write each new activity's Vietnamese `txt` and `go` in the same voice as the others, one sentence each.
  Examples:
  - `campSleep`: "đang ngủ trong lều, đống lửa trại còn đỏ than."
  - `campCook`: "đang khuấy nồi cháo trên lửa trại, chiếc muôi tự gõ vào thành vạc."
- **Rain.** In rain at house tier 0, she shelters in the tent (`campSleep` pose, sitting up if a sitting pose is easy).
  `shelter` becomes that.
- **Candles.** At night at the camp, `Magic.candles` float over the log seat instead of using the `AG.inside` rule.
- **Moving in.** When the house is built while she is at the camp, her current activity re-plans on the next frame. If
  that is awkward, at the next schedule slot. She then walks into the house.

## Must not break
- At house tier ≥ 1 and all other tiers ≥ 1, her day, her routes, `insideHouse`, `groundAt`, the roof lift and the
  candles behave **exactly** as before.
- `__dao.audit()` runs with no NaN at both the all-tier-0 island and the today-tier island; `maxWalk` stays under
  40 s. Add `__dao.auditAt(t)`. It sets `W.grow.t[z]` of every structure zone to `min(t, tiers)` for the duration, applies
  the art, runs `audit`, then puts the saved tiers back and applies them. It does not save.
- The path check from V-art-common, for the camp footprint.
- No allocations in the frame loop.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.

## Report
- The AGENTS.md report block.
- The camp point and footprint.
- The `fitAct` table as built.
- The `audit` results at tier 0 and at the today tiers.
- The draw calls at all tier 0 and at the today tiers.
