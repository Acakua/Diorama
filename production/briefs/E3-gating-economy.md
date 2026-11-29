# E3 — What can be done before a structure exists, the "build" tiers, and a start that earns

Read `AGENTS.md` and `production/plans/E-dao-trong.md` first. Do not start a browser or a server.

## Background
After E1 and E2:
- Each structure zone at tier 0 is an empty site.
- Linh lives at a camp until the house is built. `fitAct` maps her day onto what exists.

The rules of play still assume every structure exists. A new game (`W` defaults, every tier 0) must make sense and be
able to earn from day 1.

## Read first
In `dao-coi-nuoc.html`:
- `const GROW`: `zones`, `levels`, `fx`, `pals`.
- `const Grow`: `tier`, `fx`, `points`, `level`, `can`/`buy` (whatever checks the level and the cost), and
  `opensAt`.
- `const TASK`, `const Mun` (`cant`, `add`, `stock`), `buildSpots`, `Card`.
- `const Orders` (`ORDER_T`, `arrive`, `newDay`, `build`).
- `Market`, `Kitchen`/`RECIPE`, `Goals`, `Away`.
- The morning yields (`eggs.morning`, `wood.morning`, `potion.morning`) and `newDay`.
- `fitAct` (from E2).

## 1. Gating: nothing asks for a structure that is not there
Add one helper, `Grow.has(z)` = `Grow.tier(z) >= 1`, and use it everywhere below.

| Source | Needs | Gating |
|---|---|---|
| Eggs: the `eggs` task, the morning eggs, hens laying | `coop` | Spot card, task and yield are absent until the coop exists. |
| Fish: the `fish` task, fishing yields | `dock` | Same. |
| Pumpkins (`stock`): the `harvest` task, garden growth, `stock.rate` | `garden` | Same. |
| `chop` | nothing | Always possible: the chopping block stays. The wood cap must allow at least 6 at wood tier 0. |
| `brew` | nothing | Always possible: the spot is the camp cauldron at house tier 0 and the tower from tier 1. Move the `brew` spot of `buildSpots` the same way. |

- **Spots.** `buildSpots` and `spotAt` ignore spots whose structure is missing. Do not delete them, so the spots
  return when the structure is built.
- **Orders.** `Orders.arrive` only draws orders whose every need can be produced now (for example eggs only with the
  coop, fish only with the dock, stock only with the garden). Dish orders also need their ingredients' structures.
  Orders already in an old save stay.
- **Kitchen.** Recipes that need eggs, fish or stock are hidden or disabled in the ledger with a short reason, such as
  "Cần chuồng gà". Do the same for any market item.
- **Goals.** Goals that cannot be reached yet are not offered.
- **Away summary.** The away summary does not count yields from structures that do not exist.
- **Day-1 income.** Make sure day 1 has at least one way to earn: wood and potion orders, and selling at the market.
  If the pool would be empty, add 1–2 new camp-friendly orders, in the same voice as `ORDER_T`. For example "Hội phù
  thủy tập sự" already wants potions. Use wood and potions only.

## 2. Tier 1 is "build" now
- **Rename** the first tier of each structure zone so that it reads as building from nothing. Proposed names:

| Zone | Old name | New name |
|---|---|---|
| house | Vá mái | Dựng nhà gỗ |
| wheel | Guồng quay lại | Dựng cối nước |
| garden | Dựng lại vườn | Dựng vườn |
| wood | Xếp đống củi | Dựng kho củi |
| coop | Chuồng gỗ | Dựng chuồng gà |
| dock | Cầu tàu ngắn | Dựng cầu tàu |
| bridge | Cầu ván | Bắc cầu ván |
| paths | Đá kê bước | Kê đá lối đi |
| mill | Vá cánh | Dựng cối xay gió |
| yard | Dây phơi, chậu thảo mộc | (keep) |

  Fix any ledger or journal text that says "sửa" or "vá" about a tier-1 build. One example is the line logged when a
  project is built.
- **Levels needed** for tier 1:
  - house 1, wood 1, garden 1;
  - coop 2, dock 2, wheel 2;
  - bridge 3, yard 3, paths 3;
  - mill 4.
  
  Later tiers keep their level, but none may need a lower level than its zone's tier 1.
- **Costs of tier 1:** raise them for building from nothing, roughly ×1.5–2. The house is the dearest; wood and garden
  are the cheapest, so the first build comes within 2 days. Keep the later tiers' costs.

## 3. A start that works
- **New game defaults.** Check what `W` holds before any save (coins 0, wood 5, stock 1, …). A new player has no
  garden, so set `stock` to 0. Keep a little wood. If needed, give a few starting coins so that the first build is
  1–2 days away.
- **Simulation.** Write a one-off console simulation, `__dao.simStart(days)`. It plays a fresh `W`, using the normal
  daily logic with the cheapest affordable build each day, and returns per day: coins, wood, potions, the builds made
  and the level. Report its output for 10 days.
- **Targets:**
  - The first build is on day 1 or 2.
  - The house is built by day 3–4.
  - All level-1 and level-2 tier-1 builds are done by about day 8–10.
  - Never a day with no possible income.
  
  Tune costs and starting values until the simulation meets these. Report what you changed.

## Must not break
- An old save with tiers ≥ 1 everywhere plays exactly as before. Its costs for tiers it already has do not matter;
  later tiers are unchanged.
- `Grow.points()` and `GROW.levels` keep their meaning. Change `levels` only if the simulation needs it, and say why.
- No allocations in the frame loop.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.

## Report
- The AGENTS.md report block.
- The gating table as built.
- The renamed tiers.
- The new costs and levels.
- The new orders, if any.
- `simStart(10)`.
