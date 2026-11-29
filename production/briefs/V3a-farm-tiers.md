# V3a — the garden, the woodpile and the hen coop change with their tiers

Read `production/briefs/V-art-common.md` first (draw-call budget; tier ranges in tables are single tiers). Plan: `production/plans/visual-progression.md` §4.3,
§4.4, §4.5 (read by heading). Concept: `design/concept/ref/04a*`, `05a*`, `05b*` (described below).

## Read first
`dao-coi-nuoc.html`: `const GrowArt`, `growBand`, `function buildYard` (chop block and wood pile,
garden, coop, scarecrow), the moon garden, flytrap, mandrakes and flying watering cans in
`buildPlaces` / `buildCreatures2`, `buildHens` and the hens' state, the ember egg nest in
`buildCreatures`, `furn.pumpkins` and the pumpkin growth code, `furn.chop`, `N.wood`, `N.g1..g3`,
`N.coop`.

## Files you may change
`dao-coi-nuoc.html` only: those builders and `GrowArt.hooks.garden/wood/coop`.

## Garden (`garden`, today = 3)
| Tier | Look |
|---|---|
| 0 "Vườn hoang" | One bed only (the bed nearest the house; the others are flat ground with weeds: P tufts and 6 dandelions, yellow and white puffs). Pumpkins on that bed only, smaller (scale 0.6) and pale (`#d9b070`). The fence leaning and broken: every third picket missing, the rails tilted 6–10°. The scarecrow is just a stick and a torn hat. The moon garden shows 2 moonflower clumps only. |
| 1 "Dựng lại vườn" | Two beds with plank edging, a straight fence with a small gate, the scarecrow in a patched blue coat. |
| 2 "Phân bón phép" | The third bed with dark soil (`#3b2a1e`), 12 tiny yellow-green motes (P, small spheres, `#d8e86a`) floating over the beds, bobbing on the existing frame loop (one shared sine on a group, no per-mote work). |
| 3 "Vườn trăng" | Today: woven willow fence, the full moon garden with moonflowers and bellflowers, the mandrakes, the flying watering cans. |
| 4 "Cổng vòm hoa" | A rose arch 2.4 high over the garden gate (DK frame, P leaves `#4f7433`, pink roses `#e88aa8`), a scarf on the scarecrow with a small bird on its arm, the flytrap in a clay pot. |
- **Pumpkins** stay where `furn.pumpkins` and the growth code expect them; hide or scale only the
  meshes. The pumpkin count and harvest logic do not change.
- The mandrakes walk only at tier ≥ 3 (hook sets a flag their code reads); hidden below.

## Woodpile (`wood`, today = 1; old saves with the rack start at 2)
| Tier | Look |
|---|---|
| 0 "Gốc cây" | The chop stump, 5 logs lying loose on the grass. No stacked pile. |
| 1 "Xếp đống củi" | Today: the axe in the block, the neat pile, wood chips. |
| 2 "Giá củi thứ hai" | Two log racks under a lean-to plank roof sloping one way. |
| 3 "Xe cút kít, rìu phép" | Moss on the lean-to roof, a wheelbarrow full of logs, an axe hanging on a peg with violet runes (one small emissive strip using the lantern material), a basket of kindling, a lantern. |
- The pile height already follows `W.wood` if code does that today; keep it working.
- Linh chops at `N.wood`: keep the stump and the space around it free.

## Hen coop (`coop`, today = 1; old saves with the coop upgrade start at 2)
| Tier | Look |
|---|---|
| 0 "Thùng gỗ úp" | An upturned wooden crate with a door hole instead of the coop; 2 hens. |
| 1 "Chuồng gỗ" | Today: the raised coop with a mossy tiled roof; 4 hens. |
| 2 "Ổ rơm êm" | A side wing, straw spilling out of the door, a hen ramp, a box of 3 ember eggs; 6 hens. |
| 3 "Sân gà" | A woven fence round a small yard, a stone water trough, a grain sack, a rooster weathervane on the roof; 6 hens. |
- **Hens**: build up to 6 at boot (today's look is 4, or as many as exist now if that differs: then
  tier 1 shows today's number); `hooks.coop(t)` shows 2/4/6/6. Hidden hens must not run their
  update (skip them in the hens' loop when `!visible`).
- The ember egg nest and Linh's `eggs` activity spot stay usable at every tier.
