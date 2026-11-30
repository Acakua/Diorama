# GD2-B1b: Linh lives in island time at every speed (replaces the stepActs factor from GD2-B1)

## Objective
GD2-B1 (uncommitted, in the working tree) made `stepActs` count island time. The orchestrator's smoke test then
showed the cause is wider than `stepActs`:

| `taskTest(a,3,spd)` on a fresh island | 1× | 30× |
|---|---|---|
| chop (wood) | 6 → 17, done | 6 → 7, not done |
| brew with the house built | 0 → 1 | 0 → 0, she ends at "lunch" |

`frame()` gives Linh `sdt = dt*Math.min(speed,3)`. So at 6× and 30× she walks, chops, fishes and dwells at 3× while
the island clock and her schedule run at 6× or 30×. Walks eat whole slots, and the chop and fish counters
(`Math.floor(t/2.5)`, `Math.floor(t/p)` with `t` = `simT`) tick at 3×. The player who speeds up gets less done in
the same island hours. That breaks "true to the save" (AGENTS.md, Game craft §5).

When this is done, Linh's logic and motion run in island time at every speed, by sub-stepping her at the 3× step
size the game already handles well, and the B1 factor in `stepActs` is gone.

## Read first
- AGENTS.md, "Game craft (game-kit)".
- In `dao-coi-nuoc.html`: `function frame` (grep `const sdt=`), `function stepAgent`, `function stepLife`,
  `function stepActs`, the `taskTest:` hook in `window.__dao`.

## Files you may change
`dao-coi-nuoc.html` only: `frame()` (only the Linh call), `stepActs` (one line), the `taskTest` hook, and any line
inside `stepAgent`/`stepLife`/`stepActs` that the step 4 grep finds. Nothing else.

## Spec
1. In `frame()`, replace `if(speed>0)stepAgent(sdt,simT);` with Linh's own clock, sub-stepped:
   ```js
   if(speed>0){const n=Math.ceil(speed/3),h=dt*speed/n;for(let i=0;i<n;i++){AG.t=(AG.t||0)+h;stepAgent(h,AG.t)}}
   ```
   At 1× and 3× this is one step of exactly what she gets today; at 6× two steps of the 3× size; at 30× ten.
   `simT`, `sdt` and every other system stay as they are.
2. In `stepActs`, revert the GD2-B1 factor: `if(on)AG.lt+=dt*(speed>3?speed/3:1);` becomes `if(on)AG.lt+=dt;`
   (dt is island time now). Keep the plain `k>20` and `(AG.lt||0)>20` that B1 set.
3. `taskTest` must step Linh the same way as `frame()`: inside its loop, replace
   `simT+=.05*Math.min(spd,3); … stepAgent(.05*Math.min(spd,3),simT)` with `simT+=.05*Math.min(spd,3)` (unchanged)
   and `{const n=Math.ceil(spd/3),h=.05*spd/n;for(let j=0;j<n;j++){AG.t=(AG.t||0)+h;stepAgent(h,AG.t)}}`.
   `AG` is restored in `finally` already, so `AG.t` is too.
4. Linh's `t` is now `AG.t`, not `simT`. Grep inside `stepAgent`, `stepLife` and `stepActs` (and the pose
   functions they call) for any comparison between `t` and a value read from `simT` or another system's clock
   (`simT`, `Ev.`, `Def.`, `hour`-based times stored in `AG`). Report each hit; change only those that compare
   Linh's `t` with `simT`. Pose maths on `t` (`Math.sin(t*…)`, `(t%20)/20`) stays.
5. The fish catch in `stepLife` counts a fish only when `u>.97` inside a cycle. With 3× steps (at most `.15` s of
   `t` per sub-step) the window of `.6` s is never skipped, so leave it. Same for the chop chips (`u>.59`).

## Constraints
- No change to thresholds, rates, texts, the schedule, other systems' `dt`, or any look at 1×–3×.
- No new globals; `AG.t` lives on `AG`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- Grep `stepAgent(` shows only the `frame()` loop, the `taskTest` loop, and the audit hooks (paste the output).
- The five game-craft checks in AGENTS.md pass (say how for each).
- The orchestrator runs the smoke test, which calls `taskTest` at 1× and 30× (with and without the house), and
  watches 30× in a browser. You do not start a browser.

## Return
The AGENTS.md report block.
