# V0b — "Sửa đảo" tab, island album, HUD chip, the reveal moment and camera glide

## Objective
V0a added `GROW`, `Grow` (tiers, effects, island level, pals) and a plain "Sửa đảo" list. Make it
clear and calm to use, show the player what the island is doing for them, and make every project
**felt**: a sparkle burst where it happened and an optional camera glide to it. Plan:
`production/plans/visual-progression.md` §2 (rules 1–5) and §8 "Sổ của Mun: tab Sửa đảo" (read by
heading). UI rules: `design/ux/redesign-v2.md` §5 and §6 (amber only for actions, badges, the selected
tab; 12 px minimum; reasons shown as `.why`).

## Read first
- `AGENTS.md`.
- `dao-coi-nuoc.html`: `const GROW=`, `const Grow=` (all of it), `const Upg=` (`render`), the
  ledger markup `lPanel-upg`, `LedgerUI` (`badge`, tabs), `const Status=` (`tick`, the chips in
  `#stRes`), `const Toast=`, `const Away=` (`show`), the settings menu `#menu` and the `bView`
  handler (copy its localStorage pattern), the `dblclick` camera handler (`camGoal`), `Magic.emit`,
  `hAt(x,z)`.

## Files you may change
`dao-coi-nuoc.html` only: `Upg.render`, the `lPanel-upg` markup, CSS for the new classes,
`LedgerUI.badge` (one new rule), `Status` (one chip), `Away.show` (one line), `#menu` (one item and
its handler), and `Grow` (add `view(z)`, `reveal(z)`, `lastInput`; set `Grow.onBuild` /
`Grow.onLevel` to call them), plus the four small fixes in Spec 9–12 (`Grow.points`, one number in
`GROW`, `Market.render`, the how-to card). No other rule, price or effect change.

## Spec
1. **Tab layout** (`#lPanel-upg`, heading "Sửa đảo"), top to bottom:
   - **Level line**: `Đảo cấp 3` in Literata 16 px + `còn 9 điểm lên cấp 4` 12 px dim, a 4 px bar
     (amber fill = progress inside the current level), then one 12 px line `Lên cấp 4 sẽ mở: …` and
     `· bạn mới: <pal name>` when a pal comes with it. At level 10: `Đảo đã lên cấp cao nhất`.
   - **"Làm được ngay"** (h3): the `.row` cards from V0a. Each card: name = `tier name`, meta = zone
     name (12 px dim), info = a 14 px icon for the effect kind + the effect line, acts = button
     `Sửa · <cost>` (`.cta` only when buildable) and a small text button `Xem chỗ` (→ `Grow.view(z)`),
     `.why` under it. Empty state: `Chưa có chỗ nào sửa được. Lên cấp đảo để mở thêm.`
   - **"Đảo đang giúp"**: a closed `<details class="how">` with summary `Đảo đang giúp`; inside, one
     line per effect key with a non-zero `Grow.fx`, grouped by `GROW.kinds` order, text from
     `GROW.keys[k].t(v)`, each line prefixed by its kind icon.
   - **"Album đảo"**: a closed `<details class="how">`; one row per zone: zone name, pips `●` (amber)
     for built tiers and `○` (dim) for the rest, the current tier name (or `Chưa sửa`), and a `Xem`
     text button → `Grow.view(z)`.
   - Kind icons: five inline SVGs, 14 px, stroke 1.6, `currentColor`, `aria-hidden`: yield = leaf,
     room = chest, trade = coin, kitchen = pot, guard = shield. Same line style as the UX1 chips.
2. **Badge**: the "Sửa đảo" tab gets the existing badge dot when at least one project is buildable
   right now (`Grow.open().some(o=>Grow.can(o.z)==='')`); include it in `LedgerUI.badge`.
3. **HUD chip**: in `#stRes`, before the divider, a chip `Cấp 3` (title `Cấp đảo · còn 9 điểm lên
   cấp 4`), same chip style; update only on change.
4. **`Grow.view(z)`**: glide the camera (set `camGoal` like the `dblclick` handler, `t:1.4`) to the
   zone `at` (y from `hAt`), keeping the current view direction at distance 9; for `deep` look up at
   the underside from `(0,-14,22)` toward `(0,-6,0)`. Turn `follow` off like the dblclick handler.
5. **`Grow.reveal(z)`** (called by `onBuild`): emit about 40 gold/violet sparkles over 1.2 s around
   the zone point with `Magic.emit` (spread over frames from the existing frame loop, no per-frame
   allocation), and **auto-glide** with `Grow.view(z)` only if the player has not touched the canvas
   (pointerdown/wheel/touchstart; set `Grow.lastInput=performance.now()`) for 5 s **and** the setting
   below is on.
6. **Setting**: in `#menu`, after `bView`, a `menuitemcheckbox` `#bGlide` "Tự xem chỗ vừa sửa"
   (default on), remembered in `localStorage['dao-glide']` with try/catch like `bView`.
7. **Level up** (`onLevel`): one gentle violet toast is already shown by V0a; add nothing else.
8. **Away**: when the island levelled while away, `Away.show` adds `Đảo lên cấp N: mở K chỗ sửa mới.`
   (compare the level stored before `Away.init` ran; keep it in `Away`).

### Fixes found in the V0a review (do these too)
9. **Points count bought projects, not free tiers.** In `Grow.points()` replace `4*this.built()` with
   `4*W.grow.bought`. Today an old save gets ~31 free tiers and jumps to level 8 on day 12. For the old
   save migration keep `lv=Grow.level()` and `pal=lv` (now computed with the new points). A fresh game
   is unchanged (bought equals built there).
10. **Silver rod**: in `GROW.zones.dock.tiers[1].fx` set `'fish.rate':.35` (was .3) so an old save
    with the rod keeps its 13 s bite period (20/1.55). Change only that number.
11. **Market room text**: `Market.render` still writes the fixed `15` in its "đã nhận đủ … món" line;
    use `Market.room()` (or the value `room()` returns) instead.
12. **How-to card**: in the ledger's "Cách chơi" box the line `Dùng xu mua nâng cấp; …` becomes
    `Dùng xu và củi sửa đảo; …` (keep the rest of that sentence).

## Constraints
- No per-frame work when no reveal is running. Text Vietnamese, 12 px minimum. Keyboard reachable.
- Exact string replacement only; do not reformat lines you do not change.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.

## Return
The AGENTS.md report block. The orchestrator screenshots 1600×900 and 375×812.
