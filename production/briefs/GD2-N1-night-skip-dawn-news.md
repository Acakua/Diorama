# GD2-N1: "Ngủ tới sáng" ends a prepared night quickly; level news waits for dawn

## Objective
Codex GD2 C1 and C4 (`production/reviews/GD2-codex-1.md`, accepted in `GD2-defense-1.md`) and the second playtest
(`production/qa/playtests/PT-GD1-R2.md`): each night (21:00–4:30, 7.5 island hours) is about 2 hours of the player
watching a bar with nothing to decide, and level-ups that happen at night land on top of the night HUD, so the player
misses them. Lens: `design/game-craft.md` §3 (a calm game still needs a soft ending, Peak-End) and §2 (at most 4 new
things at once).

When this is done:
- during the night the night HUD offers one button, **"Ngủ tới sáng"**; it runs the rest of the night at the existing
  top speed (30×) and, at 4:30, puts the speed back to what it was before the press;
- the defence outcome is computed exactly as today (same sim, same steps), so the balance does not change;
- a level-up or a new friend that happens while the night HUD is up is written to the journal at once, but its toast
  waits and shows at dawn, one after another, after the night-result toast.

## Read first
- AGENTS.md ("Gu thiết kế" and "Game craft (game-kit)").
- `design/game-craft.md` §2 and §3; `design/ui-taste.md` §3 and §4.
- In `dao-coi-nuoc.html`:
  - `Def` (~3934): `nightAt`, `step`, `begin`, `resolve`, `build`, `hud`, `startNight`; the `#nightHud` markup and CSS
    (~116–121, ~226);
  - the speed buttons and `speed` (~4617–4621); `setPressed`;
  - `Grow.check` (~3063), which shows the level-up and new-friend toasts;
  - `Toast.show` (~4160).

## Files you may change
`dao-coi-nuoc.html`: `Def.build`, `Def.hud`, `Def.step`/`resolve` (only to restore speed and release held toasts),
`Grow.check`, `Toast` (a small hold queue), the `#nightHud` CSS (one button rule, using the existing button styles and
`--fs-label` if it exists, else 13px).

## Spec
1. **The button.** `Def.build` adds a `<button>` "Ngủ tới sáng" under the bar. It shows only while `Def.on` and the
   speed is below 30×. On click: remember the current `speed` in `Def.sleepFrom`, set `speed=30` and mark the 30×
   speed button pressed with `setPressed` (the same way the speed buttons do it).
2. **Dawn.** When the night ends (`Def.step` sees the fight end, or `resolve` runs) and `Def.sleepFrom` is set, restore
   `speed=Def.sleepFrom`, mark that speed button pressed, clear `sleepFrom`. If the player changed the speed by hand
   during the night, keep their choice and clear `sleepFrom`.
3. **Held news.** Add `Toast.hold(t,kind,sec)`: while `Def.on`, push to an in-memory queue (max 4; drop the oldest);
   otherwise show at once. In `Grow.check`, use `Toast.hold` for the level-up and new-friend toasts; the `logJ` lines
   stay immediate. At dawn, after the night-result toast, show the queue one by one about 2.5 s apart.
4. **Words.** The button text is "Ngủ tới sáng". Its `title`: "Chạy nhanh phần còn lại của đêm, sáng ra trả lại tốc độ cũ."
5. **Reduced motion, hidden tab, save/load.** Nothing new is saved. If the page reloads at night, the queue is simply
   empty (the journal has the lines).

## Constraints
- Do not change the defence sim, waves, rewards, or `nightAt` hours.
- No new speed value; 30× is the top today.
- No new colours; the button uses the existing button look.
- Allocate nothing per frame.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- Describe in the report how you checked, by reading the code path, that: the button appears only at night; speed
  returns at 4:30; a hand change wins; held toasts show after dawn.
- The five taste checks and the five game-craft checks in AGENTS.md pass (say how).

## Return
The AGENTS.md report block.
