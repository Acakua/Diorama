# V4 — the meadow, the stone circle and star deck, the underside, and island pals arriving

Read `production/briefs/V-art-common.md` first (draw-call budget; tier ranges in tables are single tiers). Plan: `production/plans/visual-progression.md` §4.10,
§4.11, §4.13, §5 (read by heading). Concept: `design/concept/ref/08a*`, `08b*`, `10a*`, `12a*`
(described below; 10a's cone-shaped underside and heart-shaped stone are wrong: the game's underside
is a dome and the heart stone is round. Take only the crystals, light veins, moss and roots).

## Read first
`dao-coi-nuoc.html`: `const GrowArt`, `growBand`, `const Grow` (`onLevel`, `W.grow.pal`), `GROW.pals`,
`buildPlaces` (swing, tea table), `buildTrees` (the old maple, stumps), `buildZones` (stone circle,
fairy ring, star deck, telescope if any), `buildDepths` (crystal clusters, heart stone, roots,
veins, the two thin falls, far isles), `buildCreatures` (koi, mosslings, salamander, morphos, owl),
`buildCreatures2` (Nimbus, mandrakes, moon moths, sparrows, baby dragon), the picnic (`pic`) and
`party` activities, `CIRCLE`, the `scope` activity at the star deck.

## Files you may change
`dao-coi-nuoc.html` only: those builders, the creatures' update code (only to skip hidden ones),
`GrowArt.hooks.meadow/stones/deep`, and a new `GrowArt.hooks.pals`.

## Meadow (`meadow`, today = 4)
| Tier | Look |
|---|---|
| 0 "Cỏ cao" | Ragged tall grass tufts over the meadow, few flowers, 2 broken tree stumps, no swing, no tea table, no picnic rug. |
| 1 "Cắt cỏ, trồng cây non" | The grass round the house cut (tufts hidden), more wild flowers, a sapling with a red ribbon by the porch. |
| 2 "Xích đu" | A second sapling beside one stump, the rope swing on the old maple. |
| 3 "Bàn trà" | The round tea table and two stools, twice the flowers, glowing blue mushrooms (lantern material). |
| 4 "Cây lớn, picnic" | Today. The sapling by the porch is a 4 m tree (if today has no such tree, add a young tree there), the checked picnic rug with a basket and a teapot. |
- Linh's `read`/`nap` at the maple, `picnic`, `party` and `tea` keep working at every tier: where an
  activity uses a prop that is hidden at a tier (the swing, the rug), the activity still plays; it is
  fine that the prop is missing.

## Stone circle, mushroom ring, star deck (`stones`, today = 3)
| Tier | Look |
|---|---|
| 0 "Đá đổ" | 3 of 7 standing stones upright and mossy, 4 lying on their side, 3 mushrooms, a bare hilltop (the deck hidden). |
| 1 "Dựng đá" | 5 stones standing with faint runes, a ring of 8 mushrooms, a worn track up the hill. |
| 2 "Đủ bảy đá, sàn đài" | 7 stones with violet runes, the 3 × 2 plank deck on the hill, a cobbled track. |
| 3 "Kính viễn vọng" | Today: the brass telescope on its stand, a chair, a cloth awning printed with a star map, a constellation drawn in light (if today has none of these, add them here). |
- Linh's `practice`/`wards` at `CIRCLE` and `scope` at the deck keep working at every tier.

## Underside (`deep`, today = 3)
| Tier | Look |
|---|---|
| 0 "Đá trần" | Brown-grey rock, a few small dim violet crystals (hide the large clusters, dim the small ones by a uniform or by showing a separate dim set), the heart stone dark, veins off. |
| 1 "Đánh thức tinh thể" | Violet and teal crystal clusters about 1 m long, light veins running down into the heart stone. |
| 2 "Tim đá" | The heart stone glows with a slow pulse, glowing moss on the roots. |
| 3 "Gầm đảo nở" | Today: the large clusters up to 3 m, the two thin falls, the far isles with lit windows. |
- Use visibility and existing uniforms only (the veins and heart stone already have glow values:
  scale them from the hook). No new shader.

## Island pals (`GrowArt.hooks.pals`, driven by `W.grow.pal`)
Every creature below already exists. A pal shows only once its level has arrived
(`W.grow.pal >= lv`); call the hook from `Grow.check` (after `pal` changes), from `GrowArt.applyAll`
and on load. When hidden, a creature's update code must skip it (no work for hidden pals).

| lv | Pal | Creature in code |
|---|---|---|
| 1 | Mun, 2 hens, 2 koi | always (hens and koi counts follow their zones) |
| 2 | Sẻ gió | wind sparrows |
| 3 | Bướm hình thái trăng | moon-morpho butterflies |
| 4 | Kỳ nhông lò sưởi | the hearth salamander |
| 5 | Nimbus | Nimbus the cloud sheep (and its drizzle) |
| 6 | Rêu tinh | mosslings |
| 7 | Cú tháp | the tower owl and its perch, **and only while the house tier is ≥ 3** (the cone it sits under) |
| 8 | Bướm đêm trăng | moon moths |
| 9 | Rồng con | the baby dragon on the roof |
| 10 | Lễ hội đảo | sky lanterns: 12 small paper lanterns (lantern material) drifting slowly up around the island at night, recycled at the top (one shared update on a group; this is the one allowed per-frame addition) |

- An old save that migrated gets `pal = lv`, so its pals appear at once; a fresh game starts with
  none of them and meets them as the island grows.
- Events or activities that use a pal (the `party`, Mun's shadow places, the dragon's yawn) must not
  break when the pal is hidden: skip the pal's part.
