# V1b — the inside of the house changes with its "Sửa đảo" tier

## Objective
V1a made the outside of the house follow zone `house` tiers 0–5 through `GrowArt` bands. Do the
same for the **inside** (seen when the roof lifts or the door is open): from a bare, just-moved-in
room (tier 0) to a full witch's home (tier 4–5). **Tier 3 must look exactly like today's interior**
(old saves start at tier 3). Linh must be able to do every indoor activity at every tier.

Plan: `production/plans/visual-progression.md` §4.1 (the "trong nhà" half of each row), §10.
Concept `design/concept/ref/02a*.jpg` (described below; you do not need to open it): five rooms side by
side — tier 0 a straw mattress on a plain frame, one chair, a bare table, one pot on the hearth, a
travel trunk, crates; tier 1 the patchwork quilt, curtains, copper pots on a rail, a checked cloth
and candles; tier 2 the glowing potion shelves, herbs drying on the beams, the writing desk, books;
tier 3 the brewing room in the tower and the reading nook; tier 4 a guest seat, a second rug, more
books and plants.

## Read first
- `AGENTS.md`.
- `dao-coi-nuoc.html`: `const GrowArt` and the local `band(from,to,roof)` helper in `buildHouse`
  (from V1a), `function buildInterior` (all of it), `async function loadSoft`, `const Inner=`,
  `window.__dao.interiorCheck`, `const ACT=` (every activity with `inside:1` and its `node` /
  `spots`), `anim.flames`, `anim.tucked` and the code that flips `anim.quiltDay` / `anim.quiltNight`.

## Files you may change
`dao-coi-nuoc.html` only: `buildInterior` (give it the `band` helper as a second argument from
`buildHouse`), `loadSoft` (only to move loaded pieces into bands), `GrowArt.hooks.house` (add
to it, keep V1a's lines), and in `buildHouse` only the `lean` and `tarp` bands (see "Also" below).
Note: the browser caches the page; nothing to do for you, the orchestrator reloads with `?v=`.

## Spec
Bands use `GrowArt.add('house',from,to,group)` through `band()`. Tiers are `from`–`to`; "→" means
no upper end. Move today's parts from the shared interior batches into the band batches; never draw
a part twice at the same tier.

| Band | Tiers | What |
|---|---|---|
| always | 0→ | The room shell, the hearth with crane and stew pot, the kitchen cupboard and water barrel, the ingredients chest, the potion cabinet **body**, the cauldron, its fire ring and the tower work table, the bed **frame**, the dining table and **one** chair (`chair1`), the writing desk and its chair, the Blender armchair, coat pegs, the travel trunk, the broom by the door. Everything Linh walks to, sits on or works at. |
| bare | 0 | On the bed frame: a lumpy straw mattress (P, `#c9b27a`, two boxes with slight tilt) and a folded grey wool blanket (`#7d7a72`). One tin plate and a mug on the bare table. |
| storeroom | 0–3 | The tower room is still a storeroom: 3 wooden crates (W) and 3 sacks (P, `#b8a27a`, squashed spheres) stacked against the tower wall on the north and east arcs, a coil of rope. |
| dusty | 0–2 | Five plain bottles (P, dull `#7f8c86`, no glow) on the potion shelves instead of the glowing ones; one cobweb (a thin white `P` triangle) in the corner above the trunk. |
| homely | 1→ | Blender `Quilt`, `QuiltSleep`, `Blanket`, pillows, the cushion and the curtains (move them from `anim.soft` into this band after `loadSoft` has loaded them; keep `anim.quiltDay/quiltNight/blanket` pointing at the same meshes so the sleep toggle still works), curtain rods, the second dining chair, the table dressing (cloth, tea for one and a guest cup, bread, fruit, candles, lavender), the pots on the iron rail and the plate rack, the garlic braid, the sheepskin at the foot of the bed. |
| witchy | 2→ | The glowing bottles, hourglass and firefly jar on the potion cabinet; the mushroom basket on the chest; the herbs drying on the tie beams; the desk dressing (ink, quill, letters with the wax seal, journal, armillary sphere); the tall bookshelf and its books; the clock and the dried wreath; the star chart above the mantel. |
| tower | 3→ | The brewing room dressing: the chalk circle, the lectern with the spell book and the tall iron candle stand, the curved bookcase and its books, the broom rack and the herb peg rail. The reading nook dressing: the pedestal table with the crystal ball, the knitting basket, the round rug (Blender `Runner` if that is the rug, else today's rug), the hanging ivy. |
| guest | 4→ | A seat for a guest: a second armchair made by cloning the Blender `Armchair` (share its geometry and materials) or, if no spot passes the walkway check, a round upholstered stool (Upholstery material) with a cushion; a second small rug (P, warm red and cream stripes, flat box) by the bed; 2 stacks of 4–6 books on the floor by the bookshelf and on a windowsill; a potted fern on the floor by the desk; one more hanging plant. |

Rules for the details:
- **Books**: today every book is one `InstancedMesh` over `BKS`. Keep one list per band (always,
  witchy, tower, guest) and build one `InstancedMesh` per non-empty list, sharing the geometry and
  the material, each in its band group.
- **Candle flames** are sprites in `anim.flames` added to `g`. A flame whose candle is in a band is
  added to that band's group instead (still pushed into `anim.flames`).
- **Lights**: `anim.hearthL` and `anim.brewL` stay as they are (the hearth and the cauldron are in
  `always`). No new lights.
- **Footprints**: every band piece that stands on the floor (crates, sacks, guest seat, fern, book
  stacks on the floor) gets a footprint in `anim.blk` (the `rect`/`circ` helpers) with a tag, even
  though it is hidden at some tiers, so the walkway check covers every tier at once.
- `loadSoft` runs asynchronously: register the `homely` / `tower` / `guest` groups at build time
  (empty is fine) and move the soft pieces into them when they arrive (`group.attach(obj)` keeps the
  world transform). Clone the armchair for `guest` there too. Call `GrowArt.apply('house')` at the
  end of `loadSoft` if the boot compile has already run (keep a flag), otherwise leave it to the boot.

## Also: two outside fixes from the V1a review (in `buildHouse`)
1. **The lean-to must read as a glasshouse.** Today its panes use `glassM` (dark, opaque) and its
   roof reads as a brown slab. Give the lean-to its own glass: one new `MeshStandardMaterial`
   (`color '#cfe3dc'`, `transparent:true`, `opacity:.32`, `roughness:.08`, `metalness:0`,
   `depthWrite:false`, `side:DoubleSide`) for its roof, front and side panes; thin light frame bars
   (DK `#6b4a30`, 0.035 wide) on every pane edge and one mid bar; the herbs and pots inside must be
   visible through the glass. Keep the knee wall.
2. **The tower tarp** is a flat disc. Make it a draped cover: a cone of radius TR+.14 and height .55
   whose lower edge hangs .25 below the top course (open-ended cone, 14 segments, the bottom ring
   vertices jittered ±.04 in y so it sags between the 4 ropes), canvas `#8a8f7a` with the darker
   patch cone; ropes from the apex over the edge down to the 4 stones.

## What tier 3 must look like
Exactly today's interior: same parts, same colours, same positions, same number of books.

## Constraints
- `__dao.interiorCheck()` must return `{edges:[],nodes:[],acts:[]}` (all empty) with every band's
  footprint in `anim.blk`. Report its output.
- Only existing materials (the interior batches' materials, the book material, the Blender
  materials, `anim.candleM`), plus the one lean-to glass material in "Also". No new lights, no per-frame work, no new `ShaderMaterial`.
- `Inner.scan` puts fully-inside children of `anim.houseG` into the hidden interior group: interior
  band groups must be direct children of `g` (or of a group that `Inner.scan` moves) so they are
  still hidden while the roof is down.
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- In the page console, `__dao.growArt.preview('house',t)` for t = 0…5 with the roof lifted shows each
  interior without errors; `__dao.growArt.apply('house')` restores the saved tier.

## Return
The AGENTS.md report block, plus the `interiorCheck()` output and `__dao.bench(30)` draw calls at
tiers 0, 3 and 5 with the roof lifted.
