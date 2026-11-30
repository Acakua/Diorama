# GD1-UI1: one type scale for the HTML layer, nothing under 13px; prices stop using the "act" colour

## Objective
Codex UI1 C1 and C2 (`production/reviews/UI1-codex-1.md`, accepted in `UI1-defense-1.md`) found about 35 CSS rules
that set text between 10.5 and 12.5px, including the reason the player most needs to read (`#lTasks .wh`, "để mai ·
…"). The taste lens (`design/ui-taste.md` §2) sets readable text at 13px or more.

When this is done:
- no text and no button in the HTML layer is set under 13px;
- reading text is 13–14px and labels are 13px, from a few CSS variables instead of 35 separate numbers;
- prices and gains (`#ledger .row .meta`, `#nightHud .nhGain`) are `--ink`, because amber `--glass-on` means "on, or
  act here" and a price is neither;
- the ledger is no wider than today and no tab label wraps.

## Read first
- AGENTS.md, including "Gu thiết kế" and "Game craft (game-kit)".
- `design/ui-taste.md` §2 (readable text) and §3 (colour means something); find the headings with grep.
- In `dao-coi-nuoc.html`: the `<style>` block (lines ~7–222) and `:root` with `--ui`, `--ink`, `--ink-dim`,
  `--glass-on`. Also grep the script for text sizes set from JS (`fontSize`, `font-size:`, `font:` inside strings).

## Files you may change
`dao-coi-nuoc.html`: the `<style>` block, `:root`, and any JS string that sets a font size. Nothing else.

## Spec
1. Add to `:root`:
   - `--fs-read: 13.5px` for reading text (notes, reasons, help, journal lines, album rows, tables);
   - `--fs-label: 13px` for labels, buttons, tabs, ticks, heads, the HUD lines.
2. Every rule now under 13px moves to one of the two variables. The list below is from the committed file (line
   numbers inside the `<style>` block); grep again, it may not be complete:
   - `.hint`, `#dayLbl`, `.ticks`, `#journal h3, #perf h3, #wxp h3, #ledger h3`, `#journal b`, `p.pNote` (all),
     `#lStore span`, `#lTasks .wh`, `#ledger .row .meta`, `.info`, `.acts button`, `.why`, `li.empty`,
     `#ledger h3`, `details.how summary`, `details.how p`, `.gLv span`, `.gNext`, `.gAlbum .alRow`, `#spot p.pNote`,
     `#pLive`, `#pRes table`, `.lTab`, `.nhGain`, `#lDef .dTop .lv`, `#lDef button`, `#lDish div`, `#lCook .wh`,
     `#stDay`, `#stDay #dayLbl`, `#stNext`, `.gain`, `#cloudStatus`, `#bReset`, `#resetBox`, `#resetBox .acts button`,
     `#help li`, `#cloudBanner button`, `.viewHint`;
   - the base `button` rule (12.5px today).
3. The amber section heads (`h3`, tracked capitals) keep their colour and case: that is the art director's call.
   Only their size moves to `--fs-label`; reduce their `letter-spacing` to `.05em` so they do not grow wider.
4. `#ledger .row .meta` and `#nightHud .nhGain`: `color:var(--ink)`.
5. Where a bigger size would make a row wrap (the ledger tabs, the action buttons row, `.ticks`), first reduce
   padding or letter-spacing. If it still wraps, leave that size at 13px and say so in RISKS. Never go back under 13px.

## Constraints
- No change to layout widths: `#ledger` keeps its width; panels may grow taller.
- No change to text content, colours other than item 4, or any 3D code.
- No `font-size` under 13px anywhere after the change, CSS or JS.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `grep -nE "([0-9]|1[0-2]|12\.5)px" ` over the font sizes in the `<style>` block finds no font size under 13px
  (paste the command you used and its output).
- The five taste checks and the five game-craft checks in AGENTS.md pass (say how for each).
- The orchestrator takes the before and after screenshots at 1600×900 and 1280×720; you do not start a browser.

## Return
The AGENTS.md report block.
