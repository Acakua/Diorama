# V5 — defences on the island, marks of time, accessories

Reviewed 2026-11-29 (orchestrator). The review was kept short because the user's PC was busy.

- `GrowArt.apply('marks')` runs without errors on load and with maxed values (towers 10, ward level 10, 30 nights, 60 orders).
- Draw calls, `__dao.bench(20)`: 509 with this save's values, 508 maxed. The marks use instance counts, not new meshes.
- `marksPathCheck()` → `[]`.
- No console errors.
- Not yet looked at in pictures: towers, ward colour, mist lantern, tally, cranes, isle windows, books, Linh's hat, Mun's collar. Planned for the V6 screenshot pass.
- Test note: raising `W.def.nights` by hand also raises island points, so the test save levelled up. Restore `W.grow.lv`/`pal` after such tests.
