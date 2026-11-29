# E3: gating, "build" tiers and a start that earns

Brief: `production/briefs/E3-gating-economy.md`. One worker round. The coder role was out of BytePlus monthly quota
until 2026-12-17, so a free builder did it.

## As built
- **`Grow.has(z)`** gates:
  - the eggs, fish and harvest tasks, spots and yields;
  - the orders drawn;
  - the recipes ("Cần vườn bí.", "Cần cầu tàu.", "Cần chuồng gà.");
  - the market items, the goals and the away summary.
- **Brew spot:** at the camp cauldron while the house is at tier 0 (`moveBrewSpot`).
- **Tier 1 renamed and repriced:**

| Zone | New name | Level | Cost |
|---|---|---|---|
| house | Dựng nhà gỗ | 1 | 40 xu + 12 củi |
| wood | Dựng kho củi | 1 | 15 xu |
| garden | Dựng vườn | 1 | 22 xu + 6 củi |
| coop | Dựng chuồng gà | 2 | 30 xu + 8 củi |
| dock | Dựng cầu tàu | 2 | 32 xu + 10 củi |
| wheel | Dựng cối nước | 2 | 28 xu + 8 củi |
| bridge | Bắc cầu ván | 3 | 26 xu + 10 củi |
| paths | Kê đá lối đi | 3 | 24 xu |
| yard | (kept) | 3 | 32 xu |
| mill | Dựng cối xay gió | 4 | 75 xu + 14 củi |

- **New game:** 10 xu, 6 củi, 0 bí.
- **`__dao.simStart(10)`** (worker, Node harness):
  - Wood store on day 1.
  - Garden on day 2.
  - House on day 4.
  - Wheel, coop, bridge and dock by day 8.
  - Income every day.

## Checks (orchestrator, browser)
- `check-page`: 0 failed.
- **Fresh game** (no save): day 1, 10 xu, 6 củi, level 1, all tiers 0. One order, 2 potions for 36 xu. In the ledger
  only the wood store, the garden and the house can be built ("Còn thiếu …"). Fish and eggs are refused with a reason.
  The kitchen shows reasons. The market sells wood.
- **Old save without `grow`** (legacy): it gets today's tiers and level 5. The island looks as before
  (`old-save-today-tiers.jpg`).
- **Open finding, carried to E4:** `Mun.cant('harvest')` is empty at garden tier 0, so "Hái bí" is still offered.

## E5 playtest (orchestrator, `__dao.simStart(10)` in the page after E4)

| Day | Built |
|---|---|
| 1 | Wood store |
| 2 | Garden, meadow, paths |
| 4 | House |
| 5 | Wheel |
| 6 | Coop, yard |
| 7 | Bridge |
| 8 | Dock |
| 10 | Second wood rack |

Level 2 on day 1, level 3 on day 2, level 5 on day 7. Coins never stall. Levels come fast; money is what paces the
builds.
