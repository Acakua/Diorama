# Shared rules for the "Sửa đảo" art tasks (V2–V5)

Every art task gives one or more zones of `GROW.zones` a look per tier. Read this file and the task
brief; the task brief wins where they differ.

## The layer
- `GrowArt.add(zone,from,to,obj)` shows `obj` while the zone's tier t is `from <= t < to`
  (`to` = Infinity when omitted). `GrowArt.hooks[zone]=t=>{…}` handles anything that is not just
  visibility (a count of creatures, a spin flag, a moved prop). `GrowArt.preview(zone,t)` /
  `GrowArt.apply(zone)` are the test hooks (`window.__dao.growArt`).
- Build bands with the shared helper `growBand(zone,from,to,parent)` (it returns a group plus its own
  `Batch`es on the shared materials); build its batches into its group at the end of the builder.
- Today's parts that only appear from some tier on are **moved** into a band; never draw one part in
  two bands that show at the same tier.
- All bands stay visible until the boot `compileAsync` is done; `GrowArt.applyAll()` runs right after.

## The look
- At each zone's `today` tier the scene must look **exactly** like it does now (old saves start
  there). Lower tiers are worn, overgrown, broken or missing; higher tiers add new things.
- Palette and style: the art bible `design/art-bible.md` (read by heading: palette, materials).
  Warm, hand-made, mossy; no pure white or black; small parts 0.02–0.1 units.
- Only existing materials (`woodMat`, `stoneMat`, `plasterMat`, `plainMat`, `ironMat`, `metalMat`,
  `clothMat`, the zone's own materials) plus, where the brief says so, **one** new material for night
  lanterns. Lanterns glow by `emissiveIntensity` from the same night value as `anim.lamp`; no lights.
- Counts of things (koi, hens, lit lamps, flowers) change in the zone's hook by `visible` or an
  `InstancedMesh.count`, never by building at runtime.

## Draw-call budget (V1b lesson: 8 bands × 7 batches doubled the interior's calls)
- Every mesh is drawn in several passes (main, prepass, shadow cascades), so one extra mesh costs
  5–8 calls. Measure `__dao.bench(20).calls` before your change and report it with yours.
- At each zone's **today** tier the calls must stay within **+10** of before; at the highest tiers of
  the task's zones, within **+40** of before in total.
- Ways to stay inside it: put a band's parts in as few batches as possible (one per material it
  really uses); when a zone's bands are visible in a contiguous order at every tier, merge them per
  material into one geometry and switch tiers with `geometry.setDrawRange` in the zone's hook (see
  the interior in `buildInterior`); small band parts that do not need a shadow get
  `castShadow=false`.

## Must not break
- **Linh's paths and activities**: nothing new may cross an `E` edge between `N` nodes, a `PATHS`
  line or a `buildSpots` spot, and every place Linh stands, sits or works stays usable at every tier.
  Write a one-off console check (sample each edge every 0.05 against each new piece's footprint) and
  report its result.
- `foldRigid`: `GrowArt` is in its scan list, so registered objects are never folded away; keep it so.
- No per-frame work and no allocation in the frame loop, unless the brief names it.
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- `__dao.growArt.preview(z,t)` for every tier of every zone in the task runs without console errors,
  and `__dao.growArt.apply(z)` restores the saved tier.

## Return
The AGENTS.md report block, the path check result, and `__dao.bench(30)` draw calls with the task's
zones all at tier 0 and all at their highest tier.

## Testing
Do not start your own Chrome, CDP script or http server. The orchestrator tests in its own browser,
and a worker that tried this ran out of time and left servers running. Use `check-page` and static
reading, and write "not seen" for anything you could not look at.
