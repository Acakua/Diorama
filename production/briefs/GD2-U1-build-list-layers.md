# GD2-U1: after a level-up the build list shows two choices, not seven

## Objective
Codex GC1 C2 (`production/reviews/GC1-codex-1.md`, accepted in `GC1-defense-1.md`) and GD2 C2: after level 2 the
"Xây đảo" tab lists every zone whose next project is unlocked (the playtest counted 7), sorted by cost, while a new
friend and new orders arrive. Lens: `design/game-craft.md` §2, at most 4 new things at once; fix at the signifier
level, not the rules.

When this is done:
- the build list shows at most **2 rows** by default: first projects whose `opens` text names a new activity, then the
  cheapest; the rest fold under one line "Còn N công trình khác" that opens the full list on click (and stays open for
  the session once opened);
- a project unlocked by the latest level-up carries a small "mới" mark until the player opens its card once;
- unlock rules, costs, levels and the order of projects inside each zone do not change.

## Read first
- AGENTS.md ("Gu thiết kế" and "Game craft (game-kit)"); `design/ui-taste.md` §1–3.
- In `dao-coi-nuoc.html`: `Grow.open`, `Grow.opensAt`, `Grow.cost`, `Grow.can` (~3040–3050); the build tab renderer
  (`Upg.render`, ~3845–3875, the `open` list and the `li.row` it builds); `GROW.zones[...].tiers[...]` and their
  `opens` field; `W.grow`.

## Files you may change
`dao-coi-nuoc.html`: the build tab renderer, the `act:1` field on `GROW.zones` tiers, `W.grow` (one new field `seen`, an array of `zone:tier` keys, saved with
the rest), and CSS for the fold line and the "mới" mark (existing tokens only: `--ink-dim` for the fold line, the
existing small-tag look if there is one; no amber, it does not mean "act").

## Spec
1. Add `act:1` to each tier in `GROW.zones` whose `opens` gives Linh a new task, dish or place to use (for example
   the garden: "việc Hái bí … món Súp bí"), not to tiers that only make something faster or bigger. List them in the
   report. Sort `open`: `act` tiers first, then by total cost as today.
2. Render the first 2 as today. If more remain, add one `li` "Còn N công trình khác ▾" (a button inside it). Clicking
   it renders the rest and sets a session flag so it stays open on re-render.
3. "mới": a project is new when its tier's level equals the current island level and its `zone:tier` key is not in
   `W.grow.seen`. Opening its card (the existing view button or a click on the row) adds the key and saves.
4. If the player has built nothing yet at level 1, the list is as today (it is short).

## Constraints
- No change to what can be built, when, or at what price.
- The ledger keeps its width; text at 13px or more.
- No per-frame work; render only on the existing `Upg.render` calls.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The report says how many rows the list shows at level 2 with nothing built, and with the fold opened.
- The five taste checks and the five game-craft checks in AGENTS.md pass (say how).

## Return
The AGENTS.md report block.
