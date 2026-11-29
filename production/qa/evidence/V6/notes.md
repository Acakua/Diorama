# V6 — balance, performance, overview pictures

2026-11-29, orchestrator.

## 30-day balance run
Method: a fresh game in the browser pane, then 30 rounds of the game's own `Away.init()` (24 h each) plus an auto-player.
- The auto-player sends every order it can fill, then builds the cheapest affordable open project until none is left.
- It does not cook, buy towers or play actively, so this is the slowest kind of player.
- The original save was backed up and restored.

| Day | Level | Points | Coins after buying | Orders sent | Nights | Built that day | Open projects |
|---|---|---|---|---|---|---|---|
| 2 | 2 | 15 | 2 | 1 | 1 | wood 1 | 7 |
| 3 | 3 | 29 | 1 | 2 | 2 | meadow 1, house 1 | 9 |
| 5 | 4 | 44 | 10 | 3 | 3 | bridge 1, deep 1 | 10 |
| 9 | 5 | 70 | 3 | 5 | 5 | wheel 1, garden 1 | 11 |
| 13 | 6 | 96 | 21 | 7 | 7 | yard 1, deep 2 | 12 |
| 18 | 7 | 122 | 2 | 9 | 10 | — | 12 |
| 20 | 7 | 135 | 10 | 11 | 11 | house 2 | 12 |
| 26 | 8 | 172 | 44 | 16 | 14 | deep 3, wood 2 | 12 |
| 31 | 8 | 202 | 12 | 20 | 17 | bridge 2 | 11 |

Reading:
- After 30 days this player is at level 8 with 21 of 45 projects built. Level 10 (255 points) comes around day 38.
- Levels open projects faster than coins pay for them: from day 13 on, 11–12 projects are always open. Coins, not levels, set the pace, so the "Làm được ngay" list always has a goal on it.
- An active player who cooks, builds towers and sends more orders moves faster.
- No threshold changes for now. If players find it slow, the first knob is order pay, not `GROW.levels`.

## GPU (GTX 1660 SUPER, quality "Cao", 60 fps, browser pane; no game running, Wallpaper Engine on)
Figures are whole-card GPU % / card power.

| Scene | GPU | Power |
|---|---|---|
| All zones tier 0, day | 44% | ~85 W |
| All zones tier 0, night | 45% | ~86 W |
| All zones highest tier, pals 10, day | 47% | ~89 W |
| All zones highest tier, pals 10, night | 48% | ~89 W |

The highest tiers cost about +3–4% GPU. This matches the 2026-11-05 baseline ("Cao" at 60 fps: 44%).

## Pictures
- `tier0-day.jpg`: the run-down island (boarded windows, broken mill sails, dirt tracks).
- `max-day.jpg`, `max-night.jpg`: the island at the highest tiers, plus marks.
- Found: meadow tier 4 (today's look) gained a ball-canopy tree in front of the porch. Fixed in V6a.

## V6a fix
- The porch sapling and the young tree moved to the west meadow by the picnic spot, about 9 world units from the porch.
- The canopy now uses the maples' leaf cards.
- `meadowPathCheck()` → `[]`. No console errors.
- See `max-day-after-V6a.jpg`.
