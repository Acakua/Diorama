# GD3-D4: two small clarity fixes from playtest PT-GD3-R7

## Objective
The Codex 30-minute playtest `production/qa/playtests/PT-GD3-R7.md` (§"Lúc bối rối" and §"Ba đề xuất") found two
places where the player cannot tell what is happening.

1. **The task time reads as a finish time.**
   - A queued task row says "khoảng 14:30". That is when Tomori's free slot *starts* (`Mun.state`, grep
     `if(t.slot)return'khoảng '`).
   - The tester read it as the time the task would be *done*. When 14:30 passed with no wood, they thought the task
     was stuck.
2. **A gift given at night gets no visible response.**
   - The tester bought the teapot at 02:17 while Tomori slept, and saw nothing more.
   - The use-caption only fires when she later settles into a leisure activity, and nothing points the player to it.

## Read first
- `AGENTS.md`.
- In `dao-coi-nuoc.html`:
  - `Mun.state` and the sentence version right after it (grep `The same as a sentence`);
  - `Market.gift` (grep `gift(){const g=W.gift`);
  - the gift caption code in the HUD tick (grep `W.gift.use`);
  - the activity table keys (sleep, night, nap, campSleep and so on);
  - `note` (grep `function note`).

## Files you may change
`dao-coi-nuoc.html` only, in:
- `Mun.state` and its sentence version;
- `Market.gift`;
- the gift caption code.

## Spec
1. **Task time.**
   - A slotted task that has not started reads "bắt đầu khoảng HH:MM" instead of "khoảng HH:MM".
   - Once the slot's start time has passed and Tomori is still finishing something else before she gets to it, it
     reads "sắp làm" (the existing wording for that case), not a time in the past.
   - Check the sentence version too, so the wording matches.
2. **A gift at night.**
   - In `Market.gift`, if Tomori is asleep (her current activity is one of the sleep activities: sleep, night,
     campSleep, nap, or whatever the table has), the note reads "Nao để <name> cạnh chỗ Tomori ngủ. Sáng mai cô sẽ
     thấy." instead of "Nao mua <name> tặng Tomori.".
   - The journal line stays as it is.
3. **The moment she uses it.**
   - When the gift caption fires (Tomori has arrived at a leisure activity), also show a short toast. Use `note(text,
     6, false)`, so it is not logged twice. The text is the same "Tomori …" sentence as the caption.
   - This way a player who is not reading the line under the clock still sees it.
4. **Nothing else changes.**

## Constraints
- Use your apply_patch tool for every edit. Never use PowerShell string replacement: it mangles Vietnamese.
- No exclamation marks.

## How to see your work
The orchestrator starts a browser on `PT_PORT=9354` (run `d4`). Never run `start` or `stop`.
- Reload: `node tools/orchestra/playtest.mjs eval "location.href='http://localhost:8765/dao-coi-nuoc.html?v='+Date.now()"`,
  then wait 30 s.
- Ask Tomori for a task in the ledger ("Nhờ Tomori"), and read the row text.
- For the night gift:
  1. `__dao.setHour(23)`, then `__dao.settle(3)`;
  2. set coins with `__dao.W.coins=200` and reset the gift with `__dao.W.gift={day:-1,given:0,use:''}`;
  3. buy the gift in "Buôn bán";
  4. read the toast;
  5. close the ledger, run at 30× and poll `document.body.innerText` for the gift caption, for up to 90 s;
  6. look `d4-gift-morning`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The task row text and both gift toasts were seen in the browser, and are quoted in the report.
- `git diff --stat` is pasted.

## Return
The AGENTS.md report block.
