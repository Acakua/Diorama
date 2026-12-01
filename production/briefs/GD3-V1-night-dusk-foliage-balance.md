# GD3-V1: the island stays readable at dusk and night; the foliage sits closer to the grass

## Objective
The user asked for visual consistency across the whole project. Codex's visual review
(`production/reviews/GD3-visual-codex-1.md`) ranks three code fixes first:
1. **Night.** At 22:00, in all four seasons, the island collapses into a near-black mass, and the house, paths and
   creatures do not read (`.orchestra/playtest/vis/04-s0-h22.jpg`, `07-`, `10-`, `13-`).
2. **Dusk.** Around 18:30 the seasonal colours turn to brown-purple mud (`09-s2-h18-6.jpg`, `12-s3-h18-6.jpg`).
3. **Foliage.** The new leaf-card shell reads as a repeated, slightly sharp pattern next to the soft, varied grass,
   and the pines are near-black cones by day (`02-s0-h10.jpg` … `11-s3-h10.jpg`).

The art bible (§1 and §3) wants a deep-blue night that still holds detail, and a warm dusk. The fix is tuning,
not new features. The art director (Gemini) re-judges it when its quota returns.

## Read first
- `AGENTS.md`.
- `design/art-bible.md`: §2 (palette, time-of-day `STOPS`), §3 (light) and §8 (review criteria). Grep the headings
  and read those ranges only.
- `production/reviews/GD3-visual-codex-1.md`: items 1, 3 and 4.
- In `dao-coi-nuoc.html`:
  - `applyTime` and its `STOPS` table;
  - `foliageMaterial()` and the leaf-card shell in `buildTrees`;
  - the pine tiers in `buildTrees`.

## Files you may change
`dao-coi-nuoc.html` only, and only in:
- `applyTime` and `STOPS`;
- `foliageMaterial()`;
- the crown, shell and pine part of `buildTrees`.

## Spec
1. **Night (about 21:00–05:00).** Raise ambient fill so that the island's mass, paths, house, trees and water edge
   are separable in a 22:00 screenshot.
   - Keep the deep blue hue and the warm lamps and windows as the brightest points; do not brighten the lamps.
   - Rough target: the island's mid-tones at night sit around 20–30% luminance instead of almost black.
   - Check all four seasons.
2. **Dusk (about 17:30–19:30).** Keep the warm sunset, but keep more environment light, so that autumn oranges,
   spring greens and winter whites stay recognisable rather than going brown-purple.
3. **Foliage.**
   - Lower the contrast and sharpness of the leaf-card shell a little.
   - Add per-clump hue and value variation, so neighbouring clumps differ (some lighter and yellower, some deeper).
   - Break the visible repeat: vary card size, rotation and texture offset per card.
   - Pines: lift their daytime colour from near-black to a deep blue-green with a lighter tip ramp, still darker
     than the deciduous trees.
   - Keep the silhouettes, the shell density, the wind, the snow, the winter hiding and the spring petals.
4. **Budget.** No new lights and no new render passes. At high quality, `__dao.bench(60)` must not get slower by
   more than 0.2 ms.

## How to see your work
The orchestrator starts a browser on `PT_PORT=9354` (run `v1`). Never run `start` or `stop`.
- Reload: `node tools/orchestra/playtest.mjs eval "location.href='http://localhost:8765/dao-coi-nuoc.html?v='+Date.now()"`,
  then wait about 25 s.
- Set the season: `document.querySelector('#wSea [data-s="N"]').click()` (0 spring, 1 summer, 2 autumn, 3 winter).
- Set the hour: `__dao.setHour(h)`, then `__dao.settle(3)`.
- Close the ledger before you take a shot.
- Take screenshots with `node tools/orchestra/playtest.mjs look <label>`.

Before and after your change, at the default view, take these shots: spring 22:00, autumn 22:00, winter 22:00,
autumn 18:36, winter 18:36, spring 10:00, autumn 10:00. Open them and compare.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The before and after screenshot paths are listed in pairs, with one line each on what changed.
- The bench numbers before and after are pasted.
- `git diff --stat` is pasted.

## Return
The AGENTS.md report block.
