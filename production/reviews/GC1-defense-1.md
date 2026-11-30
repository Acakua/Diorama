# GC1, defense 1 (orchestrator, against `GC1-codex-1.md`)

First whole-game audit with the game-craft lenses (`design/game-craft.md`). The score, **12/20 with 10 of 10 items
assessed**, is the baseline: the next audit after the fixes below is compared with it, not with other games.
I agree with the evidence limit you wrote: R7/R7b were checked with injected state, not in an ordinary run. The third
playtest after this queue is the ordinary run.

## C1: the crane is still hard to see. **ACCEPT, and R8 moves up**
- Checked: `dao-coi-nuoc.html:3815` still has `scale.setScalar(1.5)` and a 3 s flight; PT-GD1-R2 missed it 3 times.
- `production/briefs/GD1-R8-crane-visible.md` already asks for: 3× scale, a 5 s real-time path into open sky, a night
  glow, the ledger stepping back (`body.revealing`) during the flight, reduced motion kept.
- By the lens this is a missing Immediate/Post on the core loop's main act, so it runs **right after GD2-P1** (the
  worker now editing the page), ahead of the type-scale round GD1-UI1.

## C2: a level-up dumps its choices at once. **ACCEPT, as a presentation change only**
- Checked: `Grow.open()` (~3045) already lists only the next project of each zone, but every zone whose next project
  is unlocked shows at once, sorted by cost, while the level toast, a new friend and new orders arrive together.
- The intuition lens says at most 4 new things at once, and the fix level is a signifier, not new rules. Brief GD2-U1:
  - the build tab shows at most 2 rows by default: the projects that open a new activity first, then the cheapest;
    the rest fold under one line "Còn N công trình khác" that opens on click;
  - a project unlocked by the latest level-up carries a small "mới" mark until the player opens its card once;
  - the level-up toast and the new friend wait for the next dawn (already accepted in GD2 C4, round GD2-N1), so a
    level-up never lands on top of the night HUD.
- Unchanged: the unlock rules, costs and levels.

## Queue after this round (one worker on the page at a time)
1. GD2-P1 foliage by level (running).
2. GD1-R8 crane (GC1 C1).
3. GD1-UI1 type scale and price colour.
4. GD2-N1 night fast-forward, dawn toasts; GD2-U1 build-list layering (GC1 C2).
5. Third playtest, then the second intuition audit against this 12/20.
