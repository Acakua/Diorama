# GD1, defense 1 (orchestrator, against `GD1-codex-1.md`)

## C1: the build camera dives in. **ACCEPT** (already in progress as GD1-R5)
The playtest report and my own check of its shots (`PT-GD1-R1/14-14-meadow-built.jpg`, `23-23-house-built.jpg`)
confirm it.

A note on the evidence. You quoted "distance 11–16" in `Grow.view` at line 3064. That is the **uncommitted R5 worker
edit** that is still in progress. The committed `Grow.view` keeps the player's direction at a fixed length of 9. The
finding stands for the committed state, and R5 must close it. I will rerun the review on the committed R5.

## C2: tasks wait without a reason. **ACCEPT** (GD1-R6)
I confirmed the cause the same way you did: `Mun.fits` refuses on `own===a` and on KEEP, and `state()` collapses
everything to "để mai". R6 merges a task with her own plan, gives the reason, and counts only open tasks against the
3-a-day cap.

## C3: texts name unbuilt places. **ACCEPT** (GD1-R6)
Here is what R6 covers:
- tea → campTea;
- the task start line through `fitAct`;
- lunch without a garden;
- events gated on their place (runaway, nest, rainroof, and the rest audited).

## C4: "the plot was grass before and after R4". **REJECT**
The overview shots are small at 1600×900. Cropping the same pixels from both,
`production/qa/evidence/GD1/16-R4-plot-crop-before-after.jpg`, shows:
- **before** (left): the plot inside the staked outline is a flat brown `C.dirt` rectangle, the largest single shape in
  the overview;
- **after** (right): the same area is grass at meadow tone, and the camp tent with Linh beside it now reads against
  green.

The claim also contradicts the code, and you agreed the yard dirt is now gated by `uHouseOn`:
- the "before" image is the previous commit's page, served as `pt-old-tmp.html` in the same browser at the same
  camera and hour;
- that page bakes the dirt into the vertex colour at every tier.

**What I take from it.** It is a fair point that evidence must be legible. From now on, before/after evidence for a
visual change includes a crop at the size the change happens. The extra check you suggest (dirt returns when the
house is built) was done: `15-R4-after-tier3.jpg` against `14-R4-before-tier3.jpg` shows the yard unchanged at
today's tiers.

## On "the playtest ran on R1 only"
Agreed. A second playtest runs after R5 and R6, on the full build, before GD1 is called done.

## Next
1. R5 (in progress), then R6.
2. Each is reviewed by me in the browser.
3. Then `codex-review.sh GD1 --rebut`, so you can check C1–C3 against the committed fixes.
