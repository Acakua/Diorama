# GD2-B1: what Linh does finishes at the same island hour at every speed; the kitchen shows the real price

## Objective
Playtest PT-GD2-R3 (day 2, house built, mostly at 30×): the "Pha thuốc" task said "đang làm" from 10:09 to 13:40,
Linh was "đang nấu thuốc trên gác", then at 16:06 it said "để mai · hôm nay hết giờ rảnh". No potion was made.
At 1× (`__dao.taskTest('brew',3)`) the same task makes a potion. That is a broken promise: the player chose the fast
speed and lost the task.

Root cause (orchestrator, read from the code):
- `frame()` passes Linh's activity time `sdt = dt*Math.min(speed,3)` to `stepAgent`, and `stepActs` adds it to
  `AG.lt`. So at 30× her activity clock runs at 3× while the island clock runs at 30×.
- The house brew finishes at `k>20`: 6.7 real seconds at 30×, which is 5 island hours. The slot is shorter.
- `campBrew` and `admire` already use `20*Math.min(speed,3)/Math.max(1,speed)`, which is exactly "20 seconds of
  1× island time". The other thresholds in `stepActs` (gather 18, knit 22, study 22, letter 4.6, reply 16, stars
  24, laundry 14, play 15, the eggs timing) do not, so at 30× they fire late or never.

Second bug from the same playtest: the Bếp tab says "bán 40 xu" for Trà sương, the market pays 20. `RECIPE[k].sell`
(26/34/22/40) is used only in that text; the real price is `Market.price(k)` (13/17/11/20 plus bonuses).

When this is done:
- every timed step in `stepActs` happens after the same amount of island time at 1×, 6× and 30×;
- `__dao.taskTest` can run at a given speed and shows the brew finishing at 30×;
- the Bếp tab shows the price the market really pays.

## Read first
- AGENTS.md, including "Game craft (game-kit)" (§5: true to the save).
- In `dao-coi-nuoc.html`: `function stepActs` (grep it, ~line 2793), `function frame` (grep `sdt=`), the
  `taskTest:` hook in `window.__dao` (grep `taskTest:`), `const RECIPE`/the kitchen list (grep `bán '+RECIPE`),
  `const Market` and `price(k)`.

## Files you may change
`dao-coi-nuoc.html` only: `stepActs`, the `taskTest` hook, the kitchen row text, and the `RECIPE` entries' `sell`
field. Nothing else.

## Spec
1. In `stepActs`, make the activity clock island time: replace `if(on)AG.lt+=dt;` with
   `if(on)AG.lt+=dt*(speed>3?speed/3:1);`
   (`dt` here is already `real*min(speed,3)`, so `AG.lt` becomes real seconds × speed = seconds of 1× time.)
2. Because of 1, the two formulas that already compensated must go back to the plain number, or they would
   compensate twice:
   - admire: `(AG.lt||0)>20*Math.min(speed,3)/Math.max(1,speed)` becomes `(AG.lt||0)>20`;
   - brew: `k>(id=='campBrew'?20*Math.min(speed,3)/Math.max(1,speed):20)` becomes `k>20`.
   Grep `Math.min(speed,3)` inside `stepActs` afterwards: it must find nothing there.
3. Leave `AG.mt` (the reply crane's flight, real seconds, visual only) and `AG.cT` (star tracing) as they are.
4. `taskTest:(a,hours=2)` becomes `taskTest:(a,hours=2,spd=1)`:
   - set `speed=spd` instead of `speed=1` (it is restored in `finally` already);
   - each step advances the island by the same rule as `frame()`: `hour=(hour+.05*spd*24/DAY_S)%24`;
   - Linh's step gets the same `sdt` as in `frame()`: `stepAgent(.05*Math.min(spd,3),simT)` and `simT+=.05*Math.min(spd,3)`;
   - the number of steps covers `hours` island hours: `Math.ceil(hours*DAY_S/24/(.05*spd))`;
   - `Mun.step` gets the real `.05` as today.
   Keep the return value; add `spd` to it.
5. The kitchen row: replace `'bán '+RECIPE[k].sell+' xu'` with `'chợ trả '+Market.price(k)+' xu'`, then delete
   the `sell:` field from the four `RECIPE` entries. Grep `\.sell\b` afterwards: only `Market.sell` and
   `this.sell` may remain.

## Constraints
- No change to any threshold number, text other than item 5, the schedule, or any 3D look.
- No new globals.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The two greps in items 2 and 5 give the results asked (paste the commands and output).
- The five game-craft checks in AGENTS.md pass (say how for each).
- The orchestrator runs `taskTest('brew',3,30)` with the house built, and the smoke test, in a browser. You do
  not start a browser.

## Return
The AGENTS.md report block.
