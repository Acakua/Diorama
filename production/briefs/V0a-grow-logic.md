# V0a — "Sửa đảo": the Grow data table, island level, effect keys wired into the economy

## Objective
Replace the five fixed upgrades with island "projects" (13 zones × 2–5 tiers, 45 projects). Each
project costs coins/wood/crystals and gives exactly ONE effect, read through one function
`Grow.fx(key)`. Island level (1–10) comes from what the player has done and gates which projects
are open; each new level brings an island pal with a small effect. This task is **logic only**: no
3D art (later tasks swap visuals per tier through `Grow.onBuild`). Plan:
`production/plans/visual-progression.md` §2, §3, §7, §9 (read by heading).

## Read first
- `AGENTS.md`.
- `production/briefs/V0-grow-data.js`: the `GROW` table. Paste it **verbatim**.
- `dao-coi-nuoc.html`: `const W={`, `function has(`, `function woodMax(`, `saveW` and the load
  sanitiser (search `W.upg=Array.isArray(q.upg)`, `cookQ=Array.isArray(q.cookQ)`), `const Orders=`
  (`ORDER_T`, `create`, `arrive`, `newDay`), `const UPG=`, `const Upg=`, `const Away=` (`init`),
  `const Def=` (`begin`, `sim`, `towerTarget`, `resolve`), `const Kitchen=` (`can`, `step`),
  `const Market=` (`P`, `room`, `sell`, `render`), `const Goals=` (`first-upg`, `upg-5`), `function newDay(`,
  and the production lines: the brew (search `has('kettle')?2:1,P=AG.pots`), the egg nest
  (search `has('coop')?5:3;W.eggs`), chopping (search `AG.cn%3==0`), watering (search
  `q.g+dt*.0085`), fishing (search `has('rod')?13:20`). The ledger panel `lPanel-upg` and tab `lTab-upg`.

## Files you may change
`dao-coi-nuoc.html` only: the places listed above, plus a **new** `const GROW=` and `const Grow=`
placed right after `function woodMax(){…}`.

## Spec
1. **Data.** Paste `GROW` from the data file. Effect text for a tier = `GROW.keys[key].t(value)`.
2. **State.** `W.grow={v:1,t:{},lv:1,pal:0,acc:{w:0,p:0}}` (`t`: zone id → built tier, 0 when
   absent). Save it in `saveW`; on load accept only known zone ids with integer tiers clamped to
   `0..tiers.length`, `lv` 1..10, `pal` 0..10, numbers in `acc`.
   **Old saves** (a save exists but has no `grow`): set every zone to `max(zone.today, mapped)` where
   the old `W.upg` maps rack→wood 2, coop→coop 2, patch→garden 2, rod→dock 2, kettle→house 3; then
   `lv=Grow.level()` and `pal=lv` silently (no toasts). A **fresh** game (no save) starts at tier 0
   everywhere, `lv=1`.
3. **`const Grow`** (doc comment on each method):
   - `tier(z)`, `built()` (sum of tiers), `fx(key)` (sum of `fx[key]` over every built tier of every
     zone plus every pal with `lv<=W.grow.pal`; unknown key → 0). Cache the sums; rebuild the cache
     only when a tier or `pal` changes.
   - `points()` per plan §3: `4*built() + 2*W.sent + 3*W.def.nights + 4*min(4,dishes ever) +
     5*towers built + 3*goals claimed + 1*(W.day-1)`. `level()` = highest level whose threshold ≤ points.
   - `next(z)` → the next tier object of zone z or null; `open()` → list of `{z,i,t}` whose next tier
     has `lv<=level()`; `cost(t)` text like `45 xu · 12 củi · 10 tinh thể` (omit zeros);
     `can(z)` → '' or a Vietnamese reason ("Cần đảo cấp 5.", "Còn thiếu 20 xu.", "Còn thiếu 4 củi.").
   - `build(z)`: if `can(z)===''`, spend (coins `W.coins`, wood `W.wood`, cry `W.def.cry`), raise the
     tier, `logJ('Mun ghi: sửa xong '+name+' ở '+zone+'. '+effect line+'.')`,
     `Toast.show('Đảo vừa đổi khác: '+name+' · '+effect line,'gold',6)`, `updStore()`, `saveW()`, call
     `Grow.onBuild(z,tier)` (a no-op hook other code overrides), re-render the tab.
   - `check()`: called from the existing 0.2 s HUD branch (next to `Status.tick()`). When
     `level()>W.grow.lv`, raise `lv` one step at a time; for each new level: `Toast.show('Đảo lên cấp
     '+n+': mở '+k+' chỗ sửa mới','gold',8)`, set `pal` to `n` and if a pal has that level
     `logJ(pal.name+' dọn về đảo. '+effect line+'.')` and a violet toast; call `Grow.onLevel(n)`
     (no-op hook); `saveW()`; re-render.
4. **Wire the effects** (replace the old `has()` maths; keep every other behaviour):
   - `woodMax()` → `18+Grow.fx('wood.cap')`.
   - chopping: instead of `+1 wood every 3rd swing`, add `(1+fx('wood.rate'))/3` to `W.grow.acc.w`
     each swing and add whole logs from it (still capped by `woodMax()`).
   - watering growth `*(1+fx('stock.rate'))`; fishing period `20/(1+fx('fish.rate'))`.
   - eggs per nest `3+fx('eggs.morning')`; its note says the number in digits.
   - brew bottles `1+fx('potion.batch')`, plus `fx('potion.rate')` added to `W.grow.acc.p`, one
     extra bottle per whole unit.
   - `newDay()`: add `fx('wood.morning')` wood (capped) and `fx('potion.morning')` potions.
   - `Orders`: open-order limit `2+fx('order.slots')`; daily arrivals `n+fx('order.daily')`; expiry
     `W.day-o.d<2+fx('order.days')`; `create` stores `pay=Math.round(pay*(1+fx('order.pay')))`.
     Append two `ORDER_T` rows (never reorder old ones) that `arrive` only offers when
     `fx('order.kinds')>=1`: `{from:'Tiệm bánh đảo Cối',need:{stock:2,eggs:2},pay:40,kinds:1}`,
     `{from:'Nhà kho đảo Gió',need:{wood:6,potions:1},pay:38,kinds:1}`.
   - `Market`: `room()` uses `15+fx('market.room')`; a new `price(k)` = `P[k]+fx('price.'+k)` plus
     `fx('price.dish')` for the four dishes; `sell` and `render` use `price(k)`.
   - `Kitchen`: queue limit `3+fx('cook.slots')`; `step` multiplies by `1+fx('cook.speed')`; the save
     sanitiser keeps up to 6 queued dishes.
   - `Def`: `ward.max*(1+fx('ward.hp'))`; tower damage `*(1+fx('tower.dmg'))`; tower reach
     `11+fx('tower.range')`; charm intervals divided by `1+fx('charm.rate')`; wraith climb
     `*(1-fx('wraith.slow'))`; the held-night bonus `Math.round(bonus*(1+fx('night.cry')))`.
   - `Away.init`: same keys (wood `*(1+wood.rate)`, fish, eggs per morning, pumpkins, potions
     `*(1+potion.batch)*(1+potion.rate)`, cooking `*(1+cook.speed)`, morning wood/potions per
     morning crossed).
   - `has(k)` stays as a shim: rack→`tier('wood')>=2`, coop→`tier('coop')>=2`,
     patch→`tier('garden')>=2`, rod→`tier('dock')>=2`, kettle→`tier('house')>=3`.
   - `Goals`: `first-upg` text 'Sửa một chỗ trên đảo', need `[Grow.built() minus the free start,1]`
     — simpler: count projects bought with `W.grow.bought` (a new counter incremented in `build`,
     saved; old saves start at `Object.keys(W.upg).length`); `upg-5` text 'Sửa 10 chỗ trên đảo',
     need `[W.grow.bought,10]`. Keep both ids.
5. **Ledger tab (temporary, V0b redesigns it).** Rename the tab to "Sửa đảo" and the panel heading.
   `Upg.render` lists: a line `Đảo cấp N · còn X điểm lên cấp N+1` (or `Đảo cấp 10`), then one `.row`
   per `Grow.open()` sorted by total cost: name `zone · tier name`, meta = cost text, info = effect
   line, `.why` = `can()` reason, button `Sửa · <cost>` (`.cta` when buildable) → `Grow.build(z)`.
   Then a `p.pNote`: `Lên cấp N+1 sẽ mở: …` (tier names, comma-joined). Use a signature so it redraws
   only when something changes.
6. Test hook: `window.__dao.grow=Grow` (next to the other `__dao` hooks).

## Constraints
- No 3D changes. No per-frame allocation; `Grow.fx` must be O(1) after the cache.
- An old save must load with the same wood cap, egg count, fish speed, potion batch and pumpkin
  speed it had before (the free "today" tiers + mapped upgrades give exactly that or more).
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.

## Return
The AGENTS.md report block, listing every `has(` and effect read site you changed.
