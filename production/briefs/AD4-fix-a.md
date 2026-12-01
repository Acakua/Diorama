# AD4-fix-a: the art review's first fixes (camera, rain shield, close-range foliage, grass at the work areas)

## Objective
The owner made Codex the art director while Gemini is out. Its review `production/art/AD4-review.md` ranks these
fixes. The orchestrator checked them against the screenshots:
- **#1 (P1) The default camera is too far.** Tomori is about 20 px tall at the default view.
- **#2 (P1) Tomori's rain shield is too heavy.** When it rains she casts a shield (`Magic.shield`). It is a large
  violet translucent sphere that covers her and the tent, and reads as science fiction rather than everyday magic
  (`.orchestra/shots/AD4/15-autumn-10-ledger-open.jpg`).
- **#5 and #8 (P2) Leaf cards are huge up close.** At close cameras (house, dock), the leaf cards of the crown shell
  are huge flat stars (`03-spring-10-house.jpg`, `07-summer-10-dock.jpg`).
- **#5, #9, #10 (P2) Grass crowds the work areas.** Tall, high-contrast grass crowds the camp, garden, dock and coop.

Not in scope:
- #3 and #4, dusk and night: shot 05 was mislabelled (it is the garden view, not the default view), and GD3-V1
  already raised dusk and night.
- The vertical lines in shot 07: they are rain streaks.

## Where to work
Work in the git worktree `C:\Users\Admin\Desktop\diorama-f1` (branch `gd3-ad4`), **not** in
`C:\Users\Admin\Desktop\diorama`: a tester plays the main copy. Edit only
`C:\Users\Admin\Desktop\diorama-f1\dao-coi-nuoc.html`. Use your apply_patch tool for every edit.

## Read first
- `AGENTS.md`.
- `tools/orchestra/ART-DIRECTOR.md`, "Hard constraints for any art edit".
- `design/art-bible.md` §4 (shapes) and §5 (characters). Grep the headings.
- `production/art/AD4-review.md`.

## Spec
1. **Default camera.** `startDist` (grep `startDist=aspect0<1?118:67`).
   - Try 54–58 for the landscape value. Keep the fov and the angle.
   - The whole island top, including the far trees and the waterfall, must still fit in a 1600×900 frame with the HUD.
   - Pick the closest value that fits. Leave the portrait value as it is.
2. **Rain shield** (grep `Magic.shield` and where `sh` is built, near `shield=sh`). Make it everyday magic, not a
   force field:
   - much lower opacity over her body: the silhouette must stay fully readable;
   - the violet concentrated in a thin rim, or in a soft disc above her head like a small umbrella of light;
   - rain should visibly stop on it.

   Your choice, but keep it cheap: the same material and mesh count, uniforms and shape only.
3. **Leaf cards up close.** In the foliage, cards seen from close range must not read as giant flat stars.
   - Options:
     - shrink the cards by 20–30% and keep the shell density, by slightly more overlap rather than more cards;
     - and/or fade the card alpha or size by camera distance in the shader, so a card closer than about 6 units
       shrinks or fades.
   - Keep the far look of GD3-V1 (`production/qa/evidence/GD3-V1/after-autumn-10.jpg`).
   - Bench budget at high: no slower than +0.2 ms.
4. **Grass at the work areas** (`buildGrass`).
   - Lower the grass height by about 40% and soften its contrast inside a radius around the camp/house spot, the
     garden plot, the dock and the coop.
   - Use the existing spot or node positions; grep how other code avoids paths.
   - Keep full grass elsewhere, especially at the island rim.

## How to see your work
The orchestrator started a browser for you: `PT_WEB=8766 PT_PORT=9356` (run `ad4fix`), served from the worktree.
Never run `start` or `stop`.
- Reload: `node tools/orchestra/playtest.mjs eval "location.href='http://localhost:8766/dao-coi-nuoc.html?v='+Date.now()"`,
  then wait 30 s.
- **Weather.** Click the buttons in `#wWx`: "Nắng" is clear, "Mưa" is rain.
- **Season.** Click `#wSea [data-s="N"]`.
- **Time.** `__dao.setHour(h)`, then `__dao.settle(3)`.
- **Views.** `__dao.viewTest('house'|'dock'|'garden'|'coop')`. For the default view, reload the page.
- **Tomori close.** Click `[aria-label="Đi theo Tomori"]`.
- **Shots.** Close the ledger (`[aria-label^="Đóng sổ"]`) before each shot, then `look <label>`. Always use
  `PT_PORT=9356 PT_WEB=8766`.
- **Bench.** `__dao.perf.setQ('high')`, wait 2 s, then `__dao.bench(60)`, three times, before and after. Take the
  median.

Shots to take after the change:
- the default view, autumn 10:00, clear;
- Tomori in rain (follow camera);
- house 10:00, spring;
- dock 10:00, summer, clear;
- garden 10:00;
- coop 10:00.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`, run in the worktree, prints "0 failed".
- The page boots: after a reload, `document.body.innerText.includes('Đang dựng')` is false after 30 s.
- The shots are listed with one line each, and you opened them.
- The bench before/after is pasted.
- `git diff --stat` is pasted. Do not commit.

## Return
The AGENTS.md report block.
