# L4c: underside drawn only when it can be seen; far isles as pictures (Vector, 2026-12-03)

Machine: GTX 1660 SUPER, headless Chrome, canvas 1904x985, page served on 8765. Test save without a house, autumn, 12 h,
clear. Figures are `await __dao.perfReport([level])` (frame that redraws the shadow map), best of two runs.
Views: wide `[-41.5,37.5,46.2] -> [0,1.5,0]`, iso `[-3,13,21] -> [1,1,0]`. Nothing was measured on Iris Xe.

## perfReport before and after

| Level | View | | Draw calls | Triangles | Bench ms |
|---|---|---|---|---|---|
| Low | wide | before | 262 to 263 | 439 392 | 3.71 |
| | | after | 257 to 258 | 436 693 | 3.82 |
| Low | iso | before | 198 to 201 | 429 252 | 3.57 |
| | | after | 187 to 194 | 419 662 | 3.47 |
| High | wide | before | 332 to 334 | 1 216 248 | 4.45 |
| | | after | 324 to 325 | 1 214 159 | 5.77 |
| High | iso | before | 274 to 281 | 1 207 236 | 7.57 |
| | | after | 252 to 260 | 1 173 569 | 7.78 |

How far these can be trusted:
- **Triangles** repeat to within about 3 000 between runs and loads.
- **Draw calls** move by about +-10 between page loads, because animals, birds and particles come and go. A second
  before/after pair measured in the same minute gave Low iso 184 to 191 before and 202 to 209 after, so the table's
  difference in calls is inside that spread. The steadier figure is the one below, taken in one session.
- **Bench ms** is not usable for this change on this machine: at High the same page gave 4.5 to 5.8 ms (wide) and 7.6 to
  10 ms (iso) from one run to the next while other programs were in use.

Same session, iso view, underside as the page decides against all of it forced on (three rounds each):

| Level | Underside | Draw calls | Triangles |
|---|---|---|---|
| Low | hidden where unseen | 195, 196, 192 | 420 081, 421 432, 418 717 |
| | forced on | 207, 197, 197 | 431 190, 428 839, 428 445 |
| High | hidden where unseen | 266, 267, 262 | 1 174 019, 1 175 370, 1 172 653 |
| | forced on | 276, 276, 267 | 1 202 218, 1 202 218, 1 198 135 |

So in the iso view the underside rule takes 7 000 to 11 000 triangles off at Low and 25 000 to 28 000 at High, and ten
meshes (ten draw calls when nothing else changes). In the wide, default and low-angle views the underside is in sight and
nothing is hidden.

## 1. Underside

13 things hung under the island by `buildBowl` and `buildDepths` are handled (bowl, stuck rocks, roots, moss, stone drips,
crystals, heart stone, veins, glowing moss). In the iso view 10 of them are not drawn; the bowl, the hanging roots and the
glowing moss stay because their rim-level parts can show beside the island's edge. This is less than the brief's estimate
(about 48 000 triangles, 35 draw calls): the bowl's lip shows over the far rim from inside, and at Low most of what is
hidden was already light (lighter rocks, no shadows).

The rule and its proof are in the comment above `underCull` in the page. Check made from outside the page: for random
camera places, every thing the page had hidden was sampled (up to 120 points each) and a ray was cast from the camera to
each sample that lay inside the screen; a sample that neither the ground nor the bowl covers would be a mistake.

| Camera places | Places with something hidden | Things hidden | Rays cast | Samples in sight while hidden |
|---|---|---|---|---|
| 480, anchored orbit (the player's default limits) | 338 | 2 212 | 78 473 | 0 |
| 400, free rotation, 6 to 116 units out, 8 to 90 degrees from straight above | 284 | 1 871 | 67 996 | 0 |

A first run of this check found the one case the rule had missed: a camera inside a hill looks out through the ground.
The rule now shows everything when the camera is within .35 of the ground or lower.

Pictures (same view; clouds, birds, drifting rocks and Tomori move between them):
`before-under-low-angle.jpg` / `after-under-low-angle.jpg`, `before-under-default.jpg` / `after-under-default.jpg`,
`before-under-wide.jpg` / `after-under-wide.jpg`, `before-under-iso.jpg` / `after-under-iso.jpg` (the last is the view
in which things are hidden). The after-under pictures were taken before the far isles were changed.

## 2. Far isles

Five isles, one instanced mesh of five cards, one draw call (they were five meshes of about 3 900 triangles together,
with a material each). `dao-far.js` is 64 302 bytes: a 768x512 colour atlas (256 px tiles) and a 384x256 mask atlas
(snow, season leaves, water) as WebP. Built by `blender/far_isles.py` (Blender 5.2.3, EEVEE, 512 px renders, isles of
4 400 to 8 500 triangles that exist only in Blender) and `blender/pack_far_isles.py`.

Kept: orbit, bobbing, haze by distance from the main island (same formula), window lights (same panes and counts, now
placed on the cards). New: the hour's light through a uniform set in `applyTime`, snow from `U.snow`, crown colour by
season, blossom in spring, a shimmer on the falls.

Pictures: `before-far-wide-12.jpg` / `after-far-wide-12.jpg`, `...-18.jpg` (18:12), `...-22.jpg`;
`after-far-wide-12-spring.jpg`, `-summer.jpg`, `-winter.jpg`; Blender renders `blender-far-isles.jpg` and the masks
`blender-far-isles-masks.jpg`. The isles drift, so they are not at the same place in the before and after pictures.

## Not checked

Iris Xe; a save with the house and mill; rain and storm on the cards; the fallback when `dao-far.js` fails to load (the
old cones stay by construction, not tried); Mid and Max in pictures.

## Round 2 (Vòng 2): far isles after Gemini's review

The underside rule (section 1) was not touched. Only the far isles changed.

What changed:
- **Falls.** In Blender they are now a ribbon that bends over the edge, a little wider, with alpha falling off towards
  the foot and three very faint puffs of spray (alpha .07) in place of a solid white band. In the page the water is
  multiplied by the hour's light (`uShade.a`, .08 at night) and its glints by the square of it.
- **Winter.** Every isle is rendered twice from the same camera with the same random numbers: in leaf, and in winter
  (round crowns bare with a little snow on the twig ends, snow on grass, roofs and pines, frozen falls, rock left earth
  brown). The colour atlas holds both rows and the card blends them by `U.snow`; the snow mask of round 1, which whitened
  everything including the rock, is gone.
- **18 h.** The fourth render (`isle<N>_lit.png`, direct sun on white) says what the sun reaches. When the sun is low
  what it does not reach is multiplied by `uShade.rgb` (down to .36, .40, .62) and what it reaches by up to 1.35, before
  the haze. The haze itself keeps half of that shade (the clouds keep dark undersides at dusk in the same way); at noon
  `uShade` is 1 and the haze is the old formula unchanged.
- **Spring.** Blossom mask in the alpha channel of the mask atlas; dots of `#f4a6c2` scaled by `U.bloom`; spring crown
  colour is a lighter yellow green, so spring and summer differ.
- **Window lights.** Panes are 1.3 times larger, sit on the windows of the pictures, and use their own copy of the
  lantern material (`Deep.paneMat`, emissive `#ffb35c`, dim base colour) lit by the hour alone: on from 17.3 to 18.1 h,
  off from 5.4 to 6.2 h. They are not drawn while unlit (the pictures have their own windows by day). The shared lantern
  material follows Tomori's house and bedtime, so on a save without a house the far windows never glowed. **How many
  panes show is still the old rule** (deliveries sent and the `deep` tier); the test save shows none, so the two
  `-windows` pictures force four panes on each isle that has a house or tower.

Files: `dao-far.js` is 137,480 bytes (round 1: 64 302; limit 150 000): colour atlas 1280x512 (five 256 px tiles in
two rows, WebP q80), mask atlas 640x128 RGBA (R direct sun, G season leaves, B water, A blossom). The page script is
661 460 bytes (`check-page`: `ok script 1`, `0 failed`). Still one instanced mesh and one draw call for the five isles;
the fragment shader takes three texture samples where it took two.

`perfReport` at Low with the final page (one session, same machine and save, 12 h, one run each):

| Far isles | Wide: draw calls, triangles | Iso: draw calls, triangles |
|---|---|---|
| drawn | 273, 441 515 | 211, 425 858 |
| hidden from outside (`cards.im.visible=false`) | 274, 441 509 | 215, 426 896 |
| drawn again | 276, 441 201 | 222, 426 936 |

So the isles cannot be told apart from the run-to-run spread (they are one draw call and ten triangles). The wide
view's draw calls are about 15 above round 1's table; hiding the isles does not bring them down, and what else differs
between that session and this one (the save is a few days older) was not looked into. Bench ms was 3.9 to 4.7 and is
no more usable than before.

Pictures (all `r2-`, wide view unless named, autumn unless named, Low):
`r2-far-wide-12.jpg`, `r2-far-wide-18.jpg` (18:12), `r2-far-wide-22.jpg`; `r2-far-wide-12-spring.jpg`,
`r2-far-wide-12-summer.jpg`, `r2-far-wide-12-winter.jpg`; `r2-far-wide-22-windows.jpg`, `r2-far-wide-18-windows.jpg`
(panes forced on); `r2-far-turn-left-12.jpg`, `r2-far-turn-right-12.jpg` (the wide view turned about the island's axis),
`r2-far-low-angle-12.jpg` (`[-34,-9,40] -> [0,-2,0]`); `r2-far-overview.jpg` (the six wide pictures, upper right part,
side by side); `r2-blender-far-isles.jpg` (in leaf above, winter below), `r2-blender-far-isles-masks.jpg` (R sun,
G leaves, B water above; blossom below).

Self check against art bible section 8 (my own reading, not a review):
- (b) hour and season reach the far isles: yes at 12, 18 and 22 h and in the four seasons, in the pictures above. At
  18 h the rock is darker than the sky and the crowns catch the sun; inside the rock the light and dark are still soft
  because the haze is up to .72 at that distance.
- (c) handmade look: the isles are the same kind of blocky crowns, pines and rock as round 1 (which was praised); the
  falls are soft ribbons.
- (e) no hard straight fall: bent at the lip, fading to the foot, dim at dusk and nearly gone at night.
- (a), (d), (f), (g): nothing in this round touches them.

Not checked in round 2:
- Iris Xe or any other machine; Mid and Max in pictures (the cards do not depend on the level).
- Rain, storm and fog on the cards.
- A save that has earned window panes by play (the pictures force them on); the moment the panes appear at 17.3 h.
- The fallback when `dao-far.js` fails to load.
- Views from below: the pictures were rendered from 14 degrees above, so from below the grass top still shows
  (`r2-far-low-angle-12.jpg`).
- An isle drifting close to the camera: the tiles are 256 px and will look soft there.
- `perfReport` at Mid, High and Max.
