# GD1-R8: the player sees the paper crane leave

## Objective
GD1-R3 added a paper crane that flies off when an order is sent. In the second playtest
(`production/qa/playtests/PT-GD1-R2.md`, brief answer 2), the tester sent three orders, at night, in the evening and at
11:13, and took shots straight after and at 5 s. All they saw was "a small white dot near the campfire". The send
moment, a Growth reward, is lost.

When this is done, a player at the default overview camera, at 1600×900, clearly sees a crane rise from Linh and fly
off over the rim of the island, by day and by night.

## Read first
- AGENTS.md, including "Gu thiết kế", rule 4 (motion with a purpose: "the crane carries the order away").
- `design/ui-taste.md` §4.
- In `dao-coi-nuoc.html`:
  - `Orders.launchCrane` and `Orders.stepCrane` (~3810–3811);
  - `Orders.send` (~3809);
  - `Crit.mail` (the crane model the flight clones; find it with grep);
  - `LedgerUI` and `body.revealing` (GD1-R3: how the ledger steps aside during a build reveal);
  - the hook `__dao.craneTest`.

## Files you may change
`dao-coi-nuoc.html` only: `Orders.launchCrane`, `Orders.stepCrane`, `Orders.send`, and `__dao.craneTest` if its
return value needs the new fields. You may reuse the `body.revealing` class. Do not change its CSS.

## Spec
1. **Size.** Scale the clone about 3× (today 1.5×). Keep a clear shape: a white paper crane.
2. **Path.** The flight takes about 5 s at 1×, measured in real time, not island time. Speed does not shorten it,
   because it is a UI reward. It moves in three stages:
   1. it rises above Linh;
   2. it swings out over the island;
   3. it leaves past the rim toward the sky on the side facing the camera's view direction, so it crosses open sky
      rather than going behind the island.
   - Use the camera position, `camera` or the controls target, to pick a direction that stays in view.
   - Ease out: `fade`, or the cubic ease already used. No bounce.
   - The wings keep flapping.
   - It shrinks to nothing only in the last 0.6 s.
3. **Night.** At night, give the crane a faint glow so it reads against a dark sky. A small emissive tint or the
   existing sparkle `burst` at launch only is enough. Do not add a new light.
4. **The ledger steps aside.** While the crane flies, add `body.revealing` exactly the way the build reveal does, so the
   ledger slides away. Remove it when the flight ends or when the player touches the canvas. If the ledger was open, it
   comes back.
5. **Reduced motion and hidden tab.** Keep today's behaviour: no flight, and the toast and the journal still say it.

## Constraints
- No new model, no new light, no new CSS class.
- Keep the send logic, the coins and the toasts as they are.
- The flight must not move the camera.
- Allocate nothing per frame. Reuse the vectors on `Orders`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `__dao.craneTest()` still runs and returns the flight state.
- The five taste checks in AGENTS.md pass (motion: purpose, ease, no bounce, reduced-motion rest).

## Return
The AGENTS.md report block.
