# GD2-T1: audit every player-facing line for truth to the save (read only)

## Objective
Codex GD2 C8 (still open, MINOR): some journal lines are generic or name things the island does not have yet. Game-craft
check 4 (AGENTS.md): no text names a place, item or person this save does not have yet; every event line says who, why
and what came of it. This round only **finds** them; a later round fixes them.

## Read first
- AGENTS.md, "Gu thiết kế" and "Game craft (game-kit)"; `design/ui-taste.md` §5 (words).
- In `dao-coi-nuoc.html`: every string passed to `logJ(`, `note(`, `Toast.show(`, `Toast.hold(`, and the `txt:` / `go:`
  fields of `ACT` and `TASK`, the event texts in `Ev` / `_evs`, the pal lines (`GROW.pals`), and Mun's card texts.
  Use grep to list them; read the code around each to see what condition guards it.
- What exists depends on `Grow.has(zone)` / `Grow.tier(zone)` and `W` fields. The bare island at level 1 has: the
  campfire, the tent, the stream and pond, trees, the meadow; no house, porch, garden, coop, dock, mill, wheel, bridge,
  yard or paths until built.

## Files you may change
Only `production/reviews/GD2-T1-text-audit.md` (create it). Do not edit `dao-coi-nuoc.html`.

## Output
A table, one row per problem line:
| line no. | the text (verbatim, Vietnamese) | what it names or claims | the condition that guards it today | when it is wrong (which save state) | suggested guard or wording |

Then a short list of lines that are generic (could be said anywhere, no who/why/what). Then the count of lines you checked.
Order rows by how likely a new player meets them in the first 3 days.

## Done when
The file exists with the table and the count. Return the AGENTS.md report block.
