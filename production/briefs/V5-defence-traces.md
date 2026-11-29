# V5 — the defences show on the island, marks of time, and Linh's and Mun's accessories

Read `production/briefs/V-art-common.md` first (draw-call budget; tier ranges in tables are single tiers). Plan: `production/plans/visual-progression.md` §6
(read by heading). Concept: `design/concept/ref/11a*` (the defence towers: the concept has 4
pillars; the game has 3 tower slots, so use the concept's pillars 1, 2 and 4 for tower levels
1–3, 4–6 and 7–10) and `13a*` (accessories). These are **not** projects: they have no effect of
their own and no tier in `GROW`; they follow values the game already keeps.

## Read first
`dao-coi-nuoc.html`: `buildDefence` and `Place.def`, `const Def=` (`W.def.tw`, `W.def.lvl`,
`W.def.nights`, the ward and its rune colour), `Orders` (`W.sent`), the crane string from V3b,
the far isles' windows in `buildDepths`, the bookcase books in `buildInterior`, Linh's hat in
`buildPerson` (the procedural hat only), Mun's collar in `buildCreatures`, `const GrowArt`.

## Files you may change
`dao-coi-nuoc.html` only: those builders and a new `GrowArt.hooks.marks` called from
`GrowArt.applyAll`, after a tower build, after a night ends, after an order is sent, and on level up.
**Never** touch `dao-model-*.js` or the VRM.

## Spec
1. **Towers on the island** (`Place.def` tower slots): a tower of level 1–3 is a stone pillar; 4–6 adds
   a ring of runes round it (a thin torus, violet, lantern-like glow at night); 7–10 adds a pointed
   copper cap (`#b8734a`, metalMat). One group per look per slot, visibility from `W.def.tw[i]`.
2. **Ward rune colour** by `W.def.lvl` (or the ward level the code keeps): silver → teal → gold, as a
   colour/uniform change on the existing ward material.
3. **Mist-core lantern** under the porch roof (house tier ≥ 2), lit at night once the first night is held.
4. **Night tally**: small carved notches on the right porch post, one per held night up to 30
   (`W.def.nights`), as one `InstancedMesh` with `count`.
5. **Paper crane string** under the porch (from V3b): one more crane for every 3 orders sent
   (`W.sent`), up to 12, via `InstancedMesh.count` or visibility.
6. **Far isles' windows**: one more lit window for every 5 orders sent, up to the number of windows
   that exist; the rest stay dark.
7. **Books** on the bookcase: one more book for every 2 dishes cooked ever (sum of `W.dishEver`), up to
   the slots that exist, via the book `InstancedMesh.count` of the band that holds the bookcase books.
8. **Linh's hat** (the procedural hat in `buildPerson`, and the VRM's hat only if it is a separate
   object we built, not part of the model file): a patch at island level 1–4, a violet ribbon from
   level 5, a glowing feather from level 9. If Linh wears the VRM and its hat is part of the model,
   skip the hat for the VRM and report it.
9. **Mun's collar**: one more small charm for every 3 island levels (levels 3, 6, 9), as hidden
   charms shown by the hook.

## Constraints
- Counts change only on the events listed, never per frame.
- Old saves: the marks show what the save already earned (nights, orders, dishes) on load.
