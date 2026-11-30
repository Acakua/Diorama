# GD2-U2: say before the request that Linh has no free time left today

## Objective
Playtest `production/qa/playtests/PT-GD2-R4.md`, finding R4-4: from about 14:30 on some days and from 16:45 on every
day, nothing the player asks can be done today. The player only learns it after asking, when the card says
"để mai · …". That is post-feedback where pre-feedback is cheap (`design/game-craft.md` §2, Pre).

When this is done, under "Nhờ Linh" in the Hôm nay tab one line says so while it is true:
"Hôm nay Linh hết giờ rảnh; việc nhờ bây giờ để sáng mai." It disappears at midnight (new day) and never shows while
any request button could still get a slot today.

## Read first
- AGENTS.md ("Gu thiết kế", "Game craft").
- In `dao-coi-nuoc.html`: `const SLOTS`, `const Mun` (`slotAt`, `fits`, `bind`, `cant`, `render` and its `sig`), the
  `lAdd` markup (grep `id="lAdd"`), and the `.pNote` CSS rule.

## Files you may change
`dao-coi-nuoc.html`: the `lAdd` markup (one new element right after it), `Mun` (one helper, `render`, `sig`).

## Spec
1. Add `Mun.freeLeft()`: true when at least one slot `s` of `SLOTS` with `s[2]>hour` would fit at least one activity
   the request buttons offer (`$('lAdd')` buttons' `data-a`), using the existing `this.fits(s,a,hour)` and skipping
   slots already taken by an open task (`W.tasks.some(t=>!t.done&&t.slot===s[0])`). No new rule: only these.
2. Markup: `<p class="pNote" id="lAddNote" hidden>Hôm nay Linh hết giờ rảnh; việc nhờ bây giờ để sáng mai.</p>` right
   after the `lAdd` div.
3. In `Mun.render`, set `$('lAddNote').hidden=this.freeLeft()`. Add the boolean to the string that `sig` compares, so
   the line appears without waiting for another change.
4. Use the existing `.pNote` style; no new CSS unless the line is under 13px (it must not be).

## Constraints
- No change to how tasks are bound or to any reason text.
- Nothing allocated per frame beyond what `render` already does.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The five taste and five game-craft checks in AGENTS.md pass (say how).
- The orchestrator checks in a browser: the line is hidden at 08:00 on a fresh island and shown at 17:00.

## Return
The AGENTS.md report block.
