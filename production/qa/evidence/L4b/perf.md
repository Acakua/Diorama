# L4b: Low level budget, before and after (Vector, 2026-12-03)

Machine: GTX 1660 SUPER, headless Chrome, canvas 1904x985 (playtest.mjs with PT_W=1920 PT_H=1080), page served on 8765.
Scene: test save without a house yet, autumn, 12 h, clear weather. Every figure is `await __dao.perfReport(['low'])`
(draw calls and triangles of the frame that redraws the shadow map, so both passes are counted), best of two runs per view.
"Before" is the page as accepted after L4a round 4. Nothing here was measured on Iris Xe.

## Result against the budget

| View | | Draw calls | Triangles (frame) | Shadow-pass triangles | Bench ms |
|---|---|---|---|---|---|
| wide `[-41.5,37.5,46.2] -> [0,1.5,0]` | before | 328 | 760 654 | 294 164 | 4.04 |
| | after | 262 to 267 | 470 033 | 86 496 | 3.86 to 4.07 |
| iso `[-3,13,21] -> [1,1,0]` | before | 264 | 750 139 | 294 164 | 3.72 |
| | after | 192 to 196 | 459 086 | 86 496 | 3.40 to 3.71 |
| budget | | <= 200 | <= 250 000 | | |

- **Triangles: not met** (459k to 470k against 250k). **Draw calls: met in the iso view only** (192 to 196), not in the wide view (262 to 267).
- Shadow casters: 81 before, 22 to 23 after (26 draws in the shadow pass).
- Bench ms did not move outside its run-to-run spread (about 0.3 ms) on this card; it is not triangle-bound here.
- Shadow-pass triangles are not printed by perfReport. "Before" is its inventory figure (262 516) plus 31 648 for her outline
  groups, which the shadow pass drew a second time; "after" is counted in the page with each caster's shadow-pass draw range.
  Check: 354 790 (scene) + 31 648 (outline pass) + 86 496 (shadow) = 472 934, measured 470 033 in the wide view.

## Steps, each measured (wide / iso)

| Step | Draw calls | Triangles |
|---|---|---|
| before | 328 / 264 | 760 654 / 750 139 |
| 1. crown shadows drawn with the old 80-triangle ball; ground and bowl shadow stand-ins drawn only in the shadow pass (thinner ground stand-in at Low); small, flat and under-rim things stop casting at Low; grass 2 blades per tuft instead of 3 | 261 / 196 | 520 234 / 510 436 |
| 2. lighter crowns at Low (core + 60 % of the leaves, each leaf enlarged, built in the page from the same mesh) | 264 / 192 | 475 780 / 466 255 |
| 3. her outline hull no longer drawn into the shadow map (all levels); at Low she casts with body, robe and main hair only; size limit for casters set to half a unit so her hat keeps its shadow | 262 to 267 / 192 to 196 | 470 033 / 459 086 |

## Where the triangles are now (Low, one frame, about 473k)

| Part | Scene pass | Shadow pass |
|---|---|---|
| Crowns (3 meshes, 194 copies, about 430 each) | 83 670 | 15 520 |
| Under the island (bowl, rocks, roots; 41 meshes) | 48 600 | 0 |
| Grass (22 800 tufts x 2 blades) | 45 600 | 0 |
| Merged vertex-colour props on the island (40 meshes) | 41 400 | about 1 500 |
| Tomori (VRM) | 35 700 + 31 648 outline pass | 24 106 |
| Merged rocks and timber (21 meshes; one mesh is 20 800) | 32 400 | 20 800 |
| Ground | 20 570 | 3 768 (stand-in) |
| Trunks and branches (one mesh) | 17 170 | 17 170 |
| Water, sky, clouds (own shaders) | 14 600 | 0 |
| Pines | 1 946 | 1 946 |
| Everything else (about 80 meshes) | 13 200 | about 1 700 |

Largest meshes after (triangles, copies, casts): grass 45 600 (22 800, no); crowns 31 119 (69, yes), 29 580 (68, yes),
22 971 (57, yes); rocks 20 800 (1, yes); ground 20 570 (1, no); trunks 17 170 (1, yes); ground props 10 672 (1, no).

## What is still needed for 250k / 200 (not done: each changes the picture or needs new assets)

| Candidate | Triangles | Draw calls | Cost to the picture |
|---|---|---|---|
| Tomori's outline pass off at Low | -31 600 | about -10 | no ink line on her at Low |
| Rocks: lighter mesh for Low and for its shadow | up to -30 000 | 0 | needs a second rock mesh (page code or Blender) |
| Trunks: fewer sides at Low and in its shadow | up to -17 000 | 0 | needs a second trunk mesh |
| Tomori's shadow from a simple stand-in | -22 000 | -2 | rougher shadow in close views |
| Grass 1 blade per tuft | -22 800 | 0 | visibly thinner grass |
| Crowns at 45 % of the leaves (`LEAVES` in `loadCrowns`) | -17 000 | 0 | coarser crowns than now |
| Underside hidden when the camera cannot see it | up to -40 000 | up to -35 | none if the test is right; no saving in the wide view |
| Merge static props that share a material | 0 | -30 to -50 | none; several build functions to rework |

All of the first six together give about 330k. 250k needs lighter assets for the underside, props and character as well.

## Not measured

Iris Xe or any integrated GPU; a save with the house, mill and animals; winter, rain; Mid and Max levels (only High was
looked at: `high-iso-12.jpg`).

## Round 2 (after Gemini's review of round 1; brief `production/briefs/L4b-r2-gemini.md`)

Same machine, scene and method as above. Three runs per view.

| View | | Draw calls | Triangles (frame) | Shadow-pass triangles | Bench ms |
|---|---|---|---|---|---|
| wide | before L4b | 328 | 760 654 | 294 164 | 4.04 |
| | round 1 | 262 to 267 | 470 033 | 86 496 | 3.86 to 4.07 |
| | round 2 | 255 to 257 | 438 402 | 60 892 | 3.78 to 3.81 |
| iso | before L4b | 264 | 750 139 | 294 164 | 3.72 |
| | round 1 | 192 to 196 | 459 086 | 86 496 | 3.40 to 3.71 |
| | round 2 | 190 to 203 | 427 816 to 431 203 | 60 892 | 3.50 to 3.52 |
| budget | | <= 200 | <= 250 000 | | |

Still **not met**: triangles 428k to 438k against 250k; draw calls about 200 in the iso view (190, 201, 203 in three runs;
animals and the crane come and go), 255 to 257 in the wide view. Shadow casters 22, 25 draws in the shadow pass.

What changed in round 2, with its cost or saving at Low:

| Change | Scene pass | Shadow pass |
|---|---|---|
| Crowns: 75 % of the leaves at +9 % size (was 60 % at +24 %); the share is taken separately from the dark red, amber and yellow leaves and from the spring blossom leaves; blossom leaves are not enlarged | +17 800 (83 670 -> 101 438) | 0 |
| Crown shadow: the 80-triangle ball is pushed out or in to where the leaves reach, so the shadow is lumpy instead of round | 0 | 0 |
| Grass: the two blades of the low level are 20 % wider at the foot (`GRASS_WIDE`) | 0 | 0 |
| Island rocks: 180 triangles each at Low, 80 in its shadow (320 at the other levels) | -9 100 (20 800 -> 11 700) | -15 600 (20 800 -> 5 200) |
| Trunks and branches: fewer sides, twigs with fewer rings, at Low and in its shadow | -9 620 (17 170 -> 7 550) | -9 620 |
| Rocks stuck under the island: 80 triangles each at Low | -3 840 | 0 |
| Rocks drifting under the island: 14 meshes with 14 materials became 4 instanced meshes (all levels, same look); 80 triangles each at Low | -3 360, 10 draw calls fewer in the wide view | 0 |

Scene pass 354 790 -> 348 523, shadow pass 86 496 -> 60 892. The lighter rocks and trunks are built in the page from the
same noise and the same branch paths (no Blender asset): rocks from a coarser ball, branches from the same points.

Draw calls in the wide view were not merged further: what is left is spread over many small groups that the game shows and
hides one by one as the island grows (one group per upgrade step, two or three materials each), so they cannot be merged
as static meshes without changing how those steps are shown.

Not looked at in round 2: Mid and Max in pictures (their draw ranges were read: full meshes at Mid, High and Max), rain,
a save with the house. Winter at Low was looked at once (bare branches read well).
