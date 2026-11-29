# V6a — the meadow's young tree: no lollipop in front of the porch

Read `AGENTS.md` and `production/briefs/V-art-common.md` first. Do not start a browser or a server.

## Problem (orchestrator review, 2026-11-29)
Meadow tier 4 is today's look for every player. Its band `tree=growBand('meadow',4,Infinity,island)` in the meadow
block of `buildTrees` puts a young tree at `hl(2.1,2.9)`, right in front of the porch roof.
- Its canopy is 12 plain orange/yellow spheres, so it reads as a cluster of balloons.
- From the default camera it hides the porch and the lean-to.
- Pictures: `production/qa/evidence/V6/max-day.jpg` and `max-night.jpg`.

## Do
1. Move the porch sapling (tiers 1–3) and the young tree (tier 4) away from the house front.
   - Put them in open meadow at least 3.0 from the porch (house point `HOUSE.porch`) and outside the band between the default camera and the house.
   - Good places: the west meadow near the picnic spot, or the south lawn left of the stream.
   - Keep 0.35 clear of every `E` edge, `PATHS` line and `buildSpots` spot. Update `anim.meadowPieces` and make `GrowArt.meadowPathCheck()` return [].
2. Rebuild the young tree's canopy in the same style as the island's existing maples in `buildTrees`: the same leaf-card material and look, smaller, about 3 m tall.
   - Reuse that code's helper or material; no plain spheres, no new material.
   - Keep the trunk.
3. Keep the second sapling (tier 2) where it is unless the path check says otherwise.

## Files
`dao-coi-nuoc.html` only: the meadow block in `buildTrees` and the meadow hook if needed.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report the new positions and their distance to the porch.
