# GD1-R5: the build camera shows the new structure, then gives the island back

Read `AGENTS.md` first. Do not start a browser or a server.

## Why (from the worker playtest `production/qa/playtests/PT-GD1-R1.md`, confirmed by the orchestrator in its shots)
Five idle seconds after the player builds something, `Grow.view(z)` glides the camera to the structure.
- **The bug.** The camera keeps the current view direction and sits 9 units from the target. When the player's view
  is low or close, that lands:
  - inside the tree canopy next to the meadow (`PT-GD1-R1/14-14-meadow-built.jpg`: only leaves on screen);
  - inside the new house walls (`23-23-house-built.jpg`).
- **Stuck afterwards.** The player then had to scroll for about 2 island hours to get back to the island.
- **"Góc neo" does not help.** It is ON at start. Pressing it turns it OFF, with no glide, so the player concluded
  that it does nothing.

Building is the reward moment of the whole game. The player must **see** the structure appear, then get the island back.

## Read first
In `dao-coi-nuoc.html`:
- `Grow.view(z)` (around line 3064);
- `Grow.reveal`, `finishReveal`, `lastInput` and `REVEAL_OFF`;
- `camGoal` and how the frame loop eases toward it;
- `HERO_DIR`, `HOME_T` and `startDist`;
- the `#bAnchor` click handler (around line 4633);
- `follow` and `#bFollow`;
- `controls` (OrbitControls, with min/max polar limits while anchored).

## Spec
1. **A framed view per zone.** `Grow.view(z)` no longer reuses the player's direction:
   - **Direction:** the horizontal part of `HERO_DIR`, from the island's home view, with the camera **pitched 38–45°
     down** at the target. Rotate it by at most ±35° toward the player's current azimuth, so the glide feels
     continuous, never through the island.
   - **Distance:** about 11 for small zones (wood, coop, dock, wheel, yard, paths, bridge, stones), 13 for the
     garden, mill and meadow, and 16 for the house.
   - **Target height:** the ground height + .8 (house +1.6).
   - **Never inside something.** Do not place the camera inside a tree crown or a building. Use the existing tree and
     pine lists in `__dao.world` (TREES, PINES) or a simple check: if the camera point is within 2.2 of a tree trunk
     column, or under 3 above the ground, raise the pitch by 8° and repeat, at most 3 times.
   - Deep stays as it is.
2. **Give the island back.**
   - Remember the camera position and target before the glide.
   - When the reveal ends (`finishReveal`), wait 1.5 s, then glide back to the remembered view, unless the player
     touched the camera after the glide began.
   - "Touched" means pointer drag, wheel or touch: anything that already updates `lastInput`.
   - If the remembered view was itself inside a canopy (the player was lost), glide home instead (the anchor home view).
3. **Góc neo.** Pressing `#bAnchor` while it is ON now also glides home and **stays ON**. Pressing it while it is OFF
   turns it ON and glides home, as today. Turning it OFF is done in settings or by double click. Simplest: the
   button always means "back to the whole island", and anchoring only turns off when the player drags the camera
   (if that is not already how it works, keep anchor as is and only add the glide when ON).
   - Its `aria-label` and title: "Về toàn đảo".
4. **No new allocations per frame.** Pre-allocate the vectors.

## Test hook
`__dao.viewTest(z)` runs `Grow.view(z)` and returns the planned `{pos, target}` as arrays. Also return `inside:true` if
the planned camera point is within 2.2 of a tree trunk, or under 3 above the ground.

## Must not break
- The V7 reveal itself.
- The GD1-R3 ledger step-aside.
- Follow-Linh mode.
- Cinema mode (`Cine`).
- `check-page`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- In the report:
  - the planned view for each zone from `viewTest`, worked out by reading the code (house, meadow, garden, wood,
    coop, dock, mill);
  - how the tree check works.
