# V0a evidence: old save migration and one build (2026-11-29)

Old save crafted from a fresh save: no `grow`, `upg:['rack','coop','rod']`, day 12, 6 orders sent, 3 nights, 200 coins.

After reload (`__dao.grow`):
- tiers: house 3, wheel 1, garden 3, wood 2, coop 2, dock 2, bridge 2, paths 3, mill 1, meadow 4, stones 3, yard 2, deep 3
- `wood.cap` 12 (cap 30, same as rack), `eggs.morning` 2 (5 eggs, same as coop), `fish.rate` .5 (period 13.3 s, old 13 s), `potion.batch` 1, `stock.rate` .8
- bought 3, level 8 (points 161) — too high: free tiers count 4 points each. Fixed in V0b: points use `bought`.
- `Grow.build('garden')`: 200 → 40 coins, garden 4, `price.stock` 3, journal "Mun ghi: sửa xong Cổng vòm hoa ở Vườn. Bí bán thêm 3 xu."
- Console: no errors. Screenshot: `ledger-sua-dao-oldsave-day12.jpg`.
