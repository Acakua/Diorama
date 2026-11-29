# V7 — reveal effect for a newly built project (concept 14a)

Brief: `production/briefs/V7-reveal-effect.md`. Five worker rounds (feedback in `.orchestra/fb_V7*.txt`).

## Timeline as built (`Grow.reveal` / `Grow.step` / `Grow.finishReveal`)
| Time | What happens |
|---|---|
| 0–0.7 s | A helix emitter turns inward twice and leaves a gold/violet sparkle trail. 8 dry leaves lift and blow away. |
| 0.6–1.0 s | A soft violet glow sprite fades in at the spot (it uses Magic's glow texture). |
| 0.7–1.4 s | An S-shaped violet stream falls from 3.5 m. A ring of 16 particles bursts outward where it lands. |
| 1.0 s | `GrowArt.apply(z)` runs: the new tier appears. New band groups scale 0.9→1 about the effect centre, so nothing slides. |
| 1.5–2.6 s | Gold motes rise. A clone of the mail crane flies up and out toward the camera's right. The glow fades warm gold. |

Other behaviour:
- **Effect centre:** `at`, moved toward the camera by `REVEAL_OFF` for zones whose `at` sits inside a building: house 2.9, coop 1.0, mill 1.0, wood 0.9.
- **Skips:**
  - Hidden page: the tier is applied at once, with no effect.
  - Reduced motion: the tier is applied at once, with only the motes and the glow.
- **Two builds in a row:** the first one finishes at once.
- **Test hook:** `__dao.revealTest(z)`.

## Review findings fixed
1. The effect was blocked while the away summary had not been dismissed (`#lAway` check). Removed.
2. Sparkles were 3–7 px and invisible by day. Sizes ×3, and trails now come from moving heads, so the spiral and the stream have shape.
3. The scale-in slid parts toward the island centre, because band groups sit at the origin. It now pivots about the effect centre.
4. Over the house, the walls hid the whole effect. Fixed with the per-zone offset.
5. The crane flew into the roof. It now flies toward the viewer's right.

## Pictures
The hidden pane was driven with `bench`. Frames were frozen by drawing `canvas.toDataURL` over the page.
- `garden-t0.4-spiral.jpg`: the spiral arc over the garden.
- `garden-t1.5-stream.jpg`: the violet stream and glow, with the new beds shown.
- `house-t0.8-glow.jpg`: the glow at the porch and the stream starting above the roof.
- `house-t1.46-new-porch.jpg`: the porch roof and dormers appear under the glow.
- `house-t1.97-crane.jpg`: the crane flying out above the porch roof.
- `mill-t1.17-stream.jpg`: the stream pours down the mill tower.

Draw calls while running: leaves + glow + crane (3 meshes). 0 after the effect.
