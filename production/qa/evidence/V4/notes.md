# V4 — meadow, stone circle and star deck, underside, island pals

Reviewed 2026-11-29 (orchestrator).

## Round 1
- Blocking bug: `GrowArt.apply('pals')` passed `Grow.tier('pals')`, which is always 0, so every pal was hidden for every player.
- Draw calls at today's tiers with pal 10: 505, against 631 before V4.
- The stone circle lost some of today's standing stones: compare `before-stones-today.jpg` with `round1-stones-t3.jpg`.

## Round 2
- `apply('pals')` now uses `W.grow.pal`.
- At pal 10 the sparrows, morphos, salamander, Nimbus, mosslings, dragon and festival lanterns all show. Pal levels 0–10 all apply without errors.
- Draw calls at today's tiers with pal 10: 617 (631 before).
- `stones-t3.jpg`: all of today's standing stones are back.
- `deep-t0.jpg`: bare dark rock with the veins off. `deep-t3.jpg`: the veins, crystals and falls, as today.
- Meadow tiers were checked only through preview without errors: the old maple hides them from the test camera. To look at again in V6.
- No console errors.
