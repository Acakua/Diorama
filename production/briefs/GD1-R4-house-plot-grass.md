# GD1-R4: the empty house plot is grass, so the camp is the focal point

Read `AGENTS.md` and `production/plans/GD1-experience-audit.md` (the "Visual benchmark" section) first. Do not start
a browser or a server.

## Why
On an empty island (house tier 0), the largest thing in the overview shot is the bare house plot: a flat brown
rectangle of `C.dirt`. That makes the focal point mud. The camp beside it, which is the hero of day 1, reads as a
detail on the plot's edge.

On a real island, a plot nobody has built on yet is grass, and only the staked outline (`siteMarker('house',…)`)
says "a house goes here".

## Where the dirt comes from
In the ground colour function (around line 530), the yard dirt around the house footprint is painted with:

```
const yd=Math.max(Math.abs(lx)-(HOUSE.hx+.15),lz-(HOUSE.steps+.6),-(HOUSE.hz+.3)-lz);
out.lerp(C.dirt,sstep(.5,.0,yd+(n2-.5)*.4)*.75);
```

This colour is baked at load. The house tier, however, changes during play (0 → 1). The ground material already has
`onBeforeCompile` (around line 4799) with `uHouseOn`, `uHouse` and `uHouseE`. It uses them for the snow exclusion under
the house.

## Fix
- **Shader.** Make the house-yard dirt follow `uHouseOn`, without rebaking the ground when the tier changes.
  - **Preferred:** bake the grass colour as usual, and paint the yard dirt in the fragment shader, masked by the
    same footprint test as the baked version, times `uHouseOn`. Keep the baked noise feel by using a cheap hash of
    `vSnW.xz` for the edge.
  - **Alternative:** store a second vertex colour, or the dirt weight as an attribute, and mix in the shader. Choose
    whichever is smaller and clearer, and say which you chose.
- **Result at tier 0:** grass inside the outline, at the same tone as the meadow around it.
  - Keep a faint worn patch (weight ≤ 0.2) only at the camp's fire ring and seat, if that already exists from
    another term.
  - Do not add new decals.
- **Result at tier ≥ 1 or today's tiers:** the yard looks exactly as before. Compare by eye in the code: the same
  colour, the same edge.
- **Snow and seasons:** the snow exclusion under the house still uses `uHouseOn` as it does now.
- **Grass blades:** if the instanced grass is excluded from the yard, it should also grow on the empty plot at tier 0
  and be removed again at tier ≥ 1, using the same `uHouseOn` if the grass shader can read it. Otherwise leave the
  grass blades alone and report it.
- **Paths:** the paths that lead to the door (`GP` samples) also go to an empty plot. If they are painted when
  `paths` is tier 0, leave them; report what you see.

## Must not break
- `check-page`.
- No change in draw calls at tier 0 or at today's tiers.
- No new textures.
- The shader compiles in WebGL2. Keep it GLSL ES 3.0 compatible with three r170's chunk names.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report:
  - the approach;
  - the shader lines added;
  - what happens to the grass blades and paths.
