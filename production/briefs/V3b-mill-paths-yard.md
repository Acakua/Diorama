# V3b — the windmill, the paths and crystal lamps, and the front yard change with their tiers

Read `production/briefs/V-art-common.md` first (draw-call budget; tier ranges in tables are single tiers). Plan: `production/plans/visual-progression.md` §4.8,
§4.9, §4.12 (read by heading). Concept: `design/concept/ref/07a*`, `07b*`, `09a*` (described below).

## Read first
`dao-coi-nuoc.html`: `const GrowArt`, `growBand`, `buildPlaces` (the windmill, the crystal lamps and
their wake/sleep code, the wind chimes, the clutter at the door, the little sun), `buildYard` (the
well-worn and cobbled paths), the laundry line and basket (`laund`, `buildCreatures`), the windmill
sail spin line, `PATHS`, the ground paint for paths (search `PATHS` in the terrain colour code).

## Files you may change
`dao-coi-nuoc.html` only: those builders, the mill spin line, the lamp wake code (only to light n
lamps), and `GrowArt.hooks.mill/paths/yard`.

## Windmill (`mill`, today = 1)
| Tier | Look |
|---|---|
| 0 "Cánh rách" | Two of the four sails broken short, the sail cloth in tatters (thin P strips hanging), the sails still (spin speed 0), tall grass (P tufts) against the door. |
| 1 "Vá cánh" | Today, but the sails turn slowly (0.5 of today's speed) and two cloth panels have patches in other colours (`#c46a4a`, `#d9b25a`). If today's sails have no cloth panels, just the slower spin. |
| 2 "Xay bột" | Steady spin (today's speed), 3 flour sacks (P `#e8dcc0`) and a hand cart at the door, the windows glowing at night (lantern material on small window planes). |
| 3 "Cờ và hoa" | Pennant flags on a line from the cap to the ground (P triangles, 4 colours), a flower garland round the tower, one wind sparrow sits on a sail (only if the sparrows' code has a perch list: add the sail; else skip). |
- The spin speed comes from the hook (0, .5, 1, 1 × today).

## Paths and crystal lamps (`paths`, today = 3)
| Tier | Look |
|---|---|
| 0 "Vệt đất" | Only worn dirt tracks (today's ground paint stays), tall grass tufts along them, no cobbles; ivy (P, small green leaves) twisted up the lamp posts; only 3 of the lamps ever light at dusk. |
| 1 "Đá kê bước" | Stepping stones in front of the porch steps (5 flat stones), the grass along the tracks cut, 6 lamps light, violet. |
| 2 "Đường đá cuội" | The cobbled paths to the garden, the coop and the dock (today's cobbles there), 10 lamps light, violet and teal alternating. |
| 3 "Lối khắp đảo" | Today: every cobbled path, all 14 lamps. |
| 4 "Viền hoa, giỏ hoa" | Small flowers (P, 3 colours) and glowing mushrooms (lantern material caps) along the cobbled paths every 0.6, a hanging flower basket on every lamp post. |
- **Lamps**: the hook sets how many lamps may wake (3, 6, 10, 14, 14), the lamps closest to the house
  first. The wake/sleep code skips the rest (they stay dark, like by day). Lamp colours: keep today's
  colours at tier 3; at tier 1 make the lit ones violet only if that is a uniform/colour change, not a
  new material.
- Split today's cobbles into "near" (porch to garden, coop, dock) and "far" (the rest) so tier 2 shows
  only the near ones.

## Front yard and laundry (`yard`, today = 2)
| Tier | Look |
|---|---|
| 0 "Sân trống" | A sagging empty laundry line (no clothes, the basket hidden), muddy boots by the door. |
| 1 "Dây phơi, chậu thảo mộc" | The line with a patchwork quilt, a dress, socks and a towel, the laundry basket, pots of rosemary, basil and thyme by the porch. |
| 2 "Ấm trà, chuông gió" | Today: the teapot by the porch seat, the wind chimes, plus a honey tray and a string of paper cranes under the porch roof. |
- The wind chimes and the crane string hang from the porch roof: hide them while the house tier is
  below 2 (the porch roof only exists from house tier 2): `hooks.yard` and `hooks.house` both call
  one small function that sets them from both tiers.
- Linh's `laundry` activity still works at tier 0: the clothes she hangs fly to the line as today
  (if that animation needs the clothes meshes, keep them but hide them only while she is not hanging
  laundry; if that is complex, leave the clothes visible at tier 0 and report it).
