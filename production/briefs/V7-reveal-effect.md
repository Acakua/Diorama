# V7 — the "something new" reveal effect when a Sửa đảo project is built

Read `AGENTS.md` and `production/briefs/V-art-common.md` first. Do not start a browser or a server.
Concept: `design/concept/ref/14a_reveal_effect.jpg`. It has three frames of the house's porch roof being built:
1. A gold and violet spiral of sparkles gathers in front of the spot, and dry leaves blow away from it.
2. A violet ribbon of sparkles pours down from above onto the spot. The new part appears inside the ribbon, while the
   old pieces (a torn cloth, dead leaves) tumble away and fade.
3. The new part stands finished. A few motes drift up and fade, a paper crane flies off, and the new lantern glows warm.

## Read first
`dao-coi-nuoc.html`:
- `const Grow`: `build`, `onBuild`, `reveal`, `step`, `view`, `rv`, `lastInput`.
- `const GrowArt`: `add`, `apply`, `bands`.
- `const Magic` and `Magic.emit(pos,vel,color,life,size,..)`: the shared sparkle particles.
- `GROW.zones[z].at`, and `.deep` for the underside.
- The `#bGlide` setting (`localStorage['dao-glide']`).
- The paper crane mesh from V3b/V5 (search `crane`).

## Files you may change
`dao-coi-nuoc.html` only: `Grow.reveal`, `Grow.step`, `Grow.onBuild`, `Grow.build` (only the order of
`GrowArt.apply(z)` and the reveal), and one small helper next to them. No new material except, if needed, one shared
`PointsMaterial` or sprite material for the leaves/scraps. No lights.

## Spec — one timeline, about 2.6 s, driven from `Grow.step(dt)`
Centre: the zone point `at`, at ground height (or the `deep` height). Radius about 1.2, or 2.0 for `house` and `deep`.

| Time | What happens |
|---|---|
| 0–0.7 s "Gom" | A spiral of about 50 sparkles, gold and violet alternating, turns inward round the centre at 0.6–1.4 above ground. Use `Magic.emit` with tangential velocity plus a small pull to the centre. 8 dry-leaf flakes (small brown/amber quads, `#8a6a3a`, `#b0743a`) lift off the ground around the centre and blow outward and up, spinning, fading by 1.2 s. |
| 0.7–1.5 s "Đổ xuống" | A falling ribbon of violet sparkles from 3.5 above the centre down to the ground: about 60 particles over 0.8 s, with a gentle S-curve. **At 1.0 s, call `GrowArt.apply(z)`** so the new tier shows inside the ribbon. Every object that just became visible scales from 0.9 to 1.0 with an ease-out over 0.5 s. Use its own `scale`; restore it exactly. |
| 1.5–2.6 s "Xong" | 15 slow gold motes drift up 1.5 and fade. If the zone has a paper-crane mesh you can reuse (or a tiny folded quad pair in white `#f2ece0`), one crane flies up and away from the centre over 1.2 s and fades. This is optional; skip it if it needs a new mesh with its own material. |

- The old tier stays visible until 1.0 s. `Grow.build` must not call `GrowArt.apply(z)` itself any more when the effect
  runs. It still calls it at once when the effect is skipped (see below), so the save and the look never disagree.
- The camera glide (`Grow.view`) keeps its current rule, and the effect plays whether or not the glide runs.
- **Reduced motion:** if `matchMedia('(prefers-reduced-motion: reduce)').matches`, skip the spiral and the ribbon. Apply
  at once and show only the 15 motes.
- **Skipped when not seen:** if the page is hidden (`document.hidden`) or the build happened during the away summary,
  apply at once with no effect.
- Two builds in a row: the second build first finishes the first one at once (apply, restore scales, clear particles),
  then starts its own.
- Cost: no per-frame work when no reveal is running. Leaves and the crane use at most 2 extra draw calls while the effect
  runs and 0 after it.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Add `__dao.revealTest(z)` (test hook): it plays the effect for zone z at its current tier without paying, applying
  the tier at 1.0 s as above. The orchestrator uses it for screenshots.
- Report the timeline as built, and how the scale-in finds the newly visible objects.
