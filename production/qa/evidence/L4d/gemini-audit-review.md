### 1. Beauty Score Disagreements (vs. [asset-audit.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/asset-audit.md))

- **House + Tower (Vector: 7.5 → Mine: 6.5):** Four white triangular wedges poke awkwardly out of the main roof in [audit-house-t5.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-house-t5.jpg), the stone chimney is an overly uniform brick grid, and porch props (smooth barrel, stiff glass frames) read flat.
- **Waterwheel + Flume (Vector: 7.5 → Mine: 6.5):** Good wheel silhouette in [audit-wheel-t4.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-wheel-t4.jpg), but tall grass blades clip straight through the wheel base and stiff support blocks/bare square lantern posts sit beside it.
- **Bridge (Vector: 6.0 → Mine: 4.5):** In [audit-bridge-t3.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-bridge-t3.jpg), it reads as a stretched flat brown roof on toothpick posts with tall grass stabbing through the roof and cobblestones/grass choking the span underneath.
- **Cobblestone Paths (Vector: 6.5 → Mine: 5.0):** In [audit-yard-paths-t4.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-yard-paths-t4.jpg) and [audit-coop-hens-t2.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-coop-hens-t2.jpg), 2,715 uniform grey spheres look like spilled gravel bordering a bland beige dirt slab, with grass poking through.
- **Boulders & Stream Rocks (Vector: 6.0 → Mine: 4.5):** The foreground boulder in [audit-dock-t4.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-dock-t4.jpg) and cliff rock behind the pines in [audit-trees-pines.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-trees-pines.jpg) are smooth foam-like ellipsoids with zero stone facets.
- **Stone Circle (Vector: 6.0 → Mine: 4.5):** In [audit-stones-t3.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-stones-t3.jpg), the standing stones look like vertical wood-grained pillars rather than weathered rock, and the center slabs are flat cutout pancakes.
- **Island Underside & Depths (Vector: 5.0 / 6.0 → Mine: 3.5 / 4.0):** [audit-underside-low.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-underside-low.jpg) shows a smooth dome with upside-down cone pegs, floating green beads on roots, and glowing cyan tubes that border on the sci-fi energy look banned in [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) §1 & §4.
- **Camp Tier 0 (Vector: 6.0 → Mine: 5.0; tent 4.0):** In [audit-camp-t0.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-camp-t0.jpg), the cauldron is cute, but the tent is a completely rigid beige prism with zero cloth drape, and sparse triangular grass spikes clip around the dirt edge.
- **Garden (Vector: 6.5 → Mine: 5.5) & Ward Pillar (Vector: 4.0 → Mine: 3.0):** In [audit-garden-t3.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-garden-t3.jpg), cabbages are smooth balls with white dots, corn stalks are rigid sticks, and the pillar is an untextured grey cylinder placeholder.
- **Leaf Cards (Vector: 7.5 → Mine: 6.5):** Charming from afar ([audit-wide-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-wide-max-high.jpg)), but up close ([audit-meadow-t4.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-meadow-t4.jpg)) the flat starburst cutouts look slightly papery over boxy base spheres. *(Note: also fix hen overlap in [audit-coop-hens-t2.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-coop-hens-t2.jpg) and Tomori clipping into the camp log in [audit-camp-t0.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-camp-t0.jpg).)*

---

### 2. Blender Art Direction per Rebuild Group (Palette from [art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) §2)

- **Cobblestone Paths:**
  - *Shape:* Replace individual pebble spheres with sculpted undulating flagstone/cobble ribbon strips embedded flush into an earth border, keeping only 4–6 hero protruding stones per meter.
  - *Palette & Material:* Warm grey stones `#8f8880` / `#7d766e` set into `#4d3221` soil crevices with `#5f6c34` moss edges; matte `roughness ~0.90`, baked normal + AO atlas.
  - *Detail:* Varied stone sizes, soft beveled edges, and natural path-margin feathering so courtyard dirt blends smoothly into stone.

- **House + Tower (Tiers 1–5):**
  - *Shape:* Gently plump storybook silhouette with softly bowed ridges, chamfered timber beams, clean slanted gables (eliminate the 4 protruding roof wedges), and an irregular tapered stone chimney.
  - *Palette & Material:* Timber `#4d3221` / `#432c1d`, planks `#a0704c`, cream plaster `#e4d8bf`, mossy shingles `#5a3a2a` + `#5f6c34`, tower slate `#3d4250` / `#454a59`, warm window glow `#ffb35c`; high-roughness (`0.85–0.92`) shared atlas.
  - *Detail:* Subtle shingle tilt variation, carved eave brackets, recessed window frames/planters, and baked under-eave crevice AO (plus a clean merged shadow proxy).

- **Small Structures (Bridge, Windmill, Boathouse, Coop, Waterwheel, Garden):**
  - *Bridge:* Gently arched timber deck (`#a0704c` / `#4d3221`) with chamfered posts and a shingle-baked roof (`#5a3a2a` + `#5f6c34`) over a clear water/path channel—zero grass clipping.
  - *Windmill:* Tapered tower of staggered, irregular warm stones (`#8f8880` / `#7d766e`, mortar `#4d3221`), conical shingled/slate cap (`#5a3a2a` / `#3d4250`), and chunky wooden sails (`#4d3221`) with cream canvas (`#e4d8bf`), `roughness ~0.88–0.92`.
  - *Boathouse & Coop:* Framed timber-and-plaster sheds (`#4d3221` frame, `#a0704c` planks, `#e4d8bf` boathouse walls) with mossy shingled roofs (`#5a3a2a` + `#5f6c34`), adding a boathouse mooring beam/oar prop and coop ramp/perch.
  - *Waterwheel & Garden:* Bake waterwheel embankment stones (`#8f8880` / `#7d766e`) with wet waterline moss `#5f6c34` and timber flume `#4d3221` / `#a0704c`; rebuild garden cabbages/corn as layered leaf clusters (`#566f2c` → `#8d8439`) with a hat-wearing wooden scarecrow.

- **Pines & Saplings:**
  - *Shape:* Pines need 3–5 asymmetrical drooping bough skirts with gaps revealing the trunk and a slightly organic bent tip—never stacked geometric cones; saplings should scale down L4a broadleaf clusters onto slender curved twigs.
  - *Palette & Material:* Deep pine `#2c4f33` (winter snow top `#eef2f7`) on `#54392a` bark; matte vertex-colored foliage (`roughness ~0.85`) with darkened inner-tier AO.
  - *Detail:* Scalloped, soft bough tips and tucked base footprints so trees never overhang the island rim ([audit-wide-max-high.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-wide-max-high.jpg)).

- **Island Underside & Depths:**
  - *Shape:* Sculpt a craggy, stratified cliff-and-earth underside with stepped rock facets, irregular hanging rock-shard stalactites, and thick gnarled roots gripping the rock—no smooth dome, cone pegs, or floating beads.
  - *Palette & Material:* Deep earth `#432c1d` / `#4d3221` blending into `#7d766e` / `#8f8880` rock (`roughness >= 0.90`); recessed fissure clusters of `#c9a8ff`/`#7a3dff` and `#a8fff0`/`#1fc8b0` crystals.
  - *Detail:* Replace bright cyan vein tubes with recessed rocky crevices softly lit from inner crystals so the magic stays subtle and earthy.

- **Ward Pillars, Stone Circle & Camp Tent:**
  - *Ward Pillar:* Carved mossy stone monolith (`#7d766e` / `#8f8880` + `#5f6c34`) with engraved amber/violet runes (`#ffb066` / `#c9a8ff`), a stone cradle top, and a floating faceted crystal (`#7a3dff` / `#c9a8ff`).
  - *Stone Circle:* Chiseled slate/granite menhirs (`#7d766e` / `#3d4250`) with horizontal strata cracks and mossy bases (`#5f6c34`)—no vertical wood grain—around recessed flagstones.
  - *Camp Tent:* Sagging A-frame woven canvas (`#e4d8bf`, `roughness ~0.90`) with fabric folds, rolled entrance flaps, timber ridge pole (`#a0704c` / `#4d3221`), stakes, and guy-ropes.

- **Boulders, Stream Rocks & Mushrooms (+ Mun if rebuilt in Blender):**
  - *Boulders & Mushrooms:* 3 sculpted, faceted boulder variants (`#8f8880` / `#7d766e`, `#5f6c34` top moss, `roughness ~0.92`, baked crevice cracks) plus clustered organic tilted mushrooms (`#e4d8bf` stems), instanced with LOD.
  - *Creatures (Mun/koi/hens/cranes/birds):* Merge sub-meshes per creature; if Mun is rebuilt in Blender, sculpt a unified seated/walking cat silhouette (`#17141f`, `#ffd76a` eyes, matte fur `roughness ~0.85`) instead of 14 overlapping spheres.

---

### 3. Rebuild Order (Revised)

Change Vector's order so hero quality, shared atlases, and worst eyesores come first, while pure draw-merges don't stall visual fixes:
1. **House + Tower** *(was #2)* — Hero focal point; establishes the architectural atlas and shadow-proxy pattern that Small Structures will share, while cutting 60 draws / 44 casters.
2. **Cobblestone Paths** *(was #1)* — Eliminates the 217k-tri bottleneck and fixes the messy front yard/path look.
3. **Pines + Saplings** *(was #5)* — Fixes the worst wide-shot silhouette flaw ([audit-trees-pines.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-trees-pines.jpg)) with zero tri increase.
4. **Worst Small Structures + Placeholders** *(merges worst of #4 + #8)* — **Boathouse, Bridge, Coop, Windmill, Ward Pillar, Camp Tent** on one shared atlas (fixes all 3.0–5.0 eyesores, including the fresh-save camp, plus grass-clipping exclusion masks).
5. **Island Underside + Depths** *(was #6)* — Removes the sci-fi cyan tubes and smooth dome visible in wide shots.
6. **Creatures Draw-Call Merge** *(was #3)* — Koi, hens, paper cranes, birds, Mun (125 → ~12 draws; can run in parallel as a code pass).
7. **Remaining Small Structures & Rock/Prop Polish** *(rest of #4 + #9 boulders/mushrooms/stone circle)* — Waterwheel, Garden, Woodpile/Yard, Stone Circle, Boulders, Mushrooms.
8. **Clouds, Smoke, Mist Sprites** *(was #7)* — Instanced particle/cloud draw reduction (24 → 2–3 draws).
9. **High Terrain LOD & Soft Goods Decimate** *(stays #9)*.

---

### 4. Tech Removals/Replacements in [tech-audit.md](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/tech-audit.md) That Would Harm the Look (DO NOT DO)

1. **DO NOT cut `PointLight`s to 1–2 and fake the rest with emissive + glow sprites:** Dusk/night cozy warmth ([art-bible.md](file:///C:/Users/Admin/Desktop/diorama/design/art-bible.md) §2–3) relies on warm amber pools lighting nearby timber, stone, grass, and Tomori. Keep at least **3–4 key `PointLight`s** (interior, porch, active path/hearth zones) and verify `18:00` and `22:00` screenshots before touching any light.
2. **DO NOT switch `rtScene` to `RGBA8` at Low without HDR verification:** Window glass (`emissiveIntensity: 2.4`), fireflies, sun highlights, and fire-hen crests exceed `1.0`; `RGBA8` clips them before `finalQ` tone-mapping into harsh flat whites/yellows. Keep `HalfFloat`.
3. **DO NOT remove `aoQ` at Mid until baked vertex/texture AO is live on ALL assets—and keep soft contact grounding for grass/dynamic props:** Deleting `aoQ` prematurely leaves roofs, fences, and grass floating without miniature contact shadows. Use half-res AO at Mid rather than flat removal.
4. **DO NOT drop `bumpMap` at Low on old procedural assets:** Only retire `bumpMap` *per-asset after* its Blender baked normal/AO atlas replaces it; turning it off globally turns existing timber and stone into flat plastic.
5. **DO NOT swap outdoor props/structures to `MeshLambertMaterial`:** `Lambert` ignores PMREM sky `scene.environment` tinting, causing dawn/dusk/overcast mood mismatches against adjacent `MeshStandard` terrain and trees. Reduce draw calls via merged atlases instead.
6. **DO NOT shrink `UnrealBloomPass` to 3 half-res mips blindly:** Halving resolution + dropping 2 mip levels collapses soft lantern/crystal/firefly halos into tight harsh dots; require a night (`22:00`) A/B pass proving soft wide falloff remains intact.
7. **DO NOT disable `dofQ` completely at Mid:** Scaling DOF down when zoomed close (to fix [audit-deep-t3.jpg](file:///C:/Users/Admin/Desktop/diorama/production/qa/evidence/L4d/audit-deep-t3.jpg)) is great, but deleting it outright at Mid removes the tabletop miniature depth cue. Keep a subtle far-blur clamp at Mid.
8. **DO NOT step `refreshEnv` on coarse fixed intervals (e.g. `0.25` game hours):** Rapid sunset/sunrise transitions (`17:30–19:12`) and time-slider scrubbing will visibly pop; trigger `refreshEnv` on sky-color delta threshold instead.
*(Safe to proceed with: `MeshPhysical` sheen → `MeshStandard`, sprite → instanced particles, cloud batching, and house shadow proxy.)*

VERDICT: REVISE
