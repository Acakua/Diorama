# GD3 visual consistency notes (orchestrator, 2026-12-01)

Things seen in screenshots while reviewing F1 and A1. They feed the Codex visual-consistency review and the art
director (Gemini) when its quota returns.

## Open
- ~~**Autumn leaf litter in spring.**~~ Fixed in GD3-V2 (`17d115f`). The fenced meadow plot near the camp shows orange fallen-leaf blotches in spring
  as well (`.orchestra/playtest/f1-soft/08-house-spring.jpg`, `.orchestra/playtest/a1-tomori/18-mid-spring.jpg`).
  Check whether it is season-gated.
- **Frost left after a season jump.** After pinning winter and then autumn, the ground stays frosted for a while
  (`.orchestra/playtest/f1-seasons/06-house-autumn.jpg`). It is probably the snow melting gradually; confirm that it
  is intended and how long it lasts.
- **Tomori at the default view** is about 20 px tall. A1 makes her a light spot instead of a dark one, but the default
  camera distance is the real limit. The "Đi theo Tomori" button exists. Decide later whether the default view should
  frame closer.
- ~~**The cat Nao** is black~~ Fixed in GD3-V2: charcoal `#231f2e`. Was black (`#17141f`). The art bible §5 already suggests charcoal `#231f2e` on dark grass. It is not
  in A1's scope.

## Resolved
- GD3-V1 (`0452415`): night env fill .78 → .96, dusk keeps more environment light, so seasonal colours survive
  sunset and the island reads at 22:00. Leaf clumps vary in HSL, leaf cards flip/swap UV per instance, pines are a
  deep blue-green with a lighter tip. Evidence `production/qa/evidence/GD3-V1/` (before/after pairs, bench.txt).
  Still for the art director: default framing, Tomori's VRoid surface vs the textured island (codex visual item 2).
- F1 crowns read as faceted plastic polyhedra (first version). They are now round clumps, and a leaf-card shell is in
  progress.
- F1 autumn crowns were covered in pink and white petal dots. The fix (a spring-only uBloom gate) is in progress.
