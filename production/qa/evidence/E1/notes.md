# E1: structures from tier 1, empty building sites at tier 0

Brief: `production/briefs/E1-empty-sites.md`. Two worker rounds; the feedback is in `.orchestra/fb_E1.txt`.

## As built
- **New helper `siteMarker(zone,cx,cz,w,d,yaw,opts)`:** four stakes, a hemp string and a plank stack, in a
  `growBand(zone,0,1)`.
- **Sites:**
  - house (with a stone pile), wheel, garden, the moon garden, wood, coop, dock and mill;
  - no site for bridge (the fallen log is tier 0), paths or yard.
- **Structure parts move to bands from tier 1:**
  - the whole `anim.houseG` (outside, tower, porch, interior, soft furnishings);
  - the wheel body, the mill body, the dock planks, the lamp posts, the clothesline posts and the woodpile logs.
- **Tier-0-only ruin bands deleted:** the house wreck and bare interior, the stuck wheel, the broken sails, the coop
  crate, the loose dock planks and the slack clothesline.
- **The house hook drives:**
  - the porch pumpkin pile;
  - the window, hearth, lamp and candle glow;
  - the chimney smoke;
  - the snow exclusion (`uHouseOn`).
- **The garden hook:** pumpkins and the garden produce mesh appear from tier 1.
- **Test hook:** `__dao.growArt.allTo(t)` previews every structure zone at tier t; `allTo(-1)` restores the saved
  tiers.

## Checks (orchestrator)
- `check-page`: 0 failed.
- Path check (worker, static): OK.
- Draw calls, `bench(30)`:

| Tiers | Calls |
|---|---|
| All tier 0 | 294 |
| Today's tiers | 451 |
| Highest | 534 |

- Hens visible at coop tier 0: 0.

## Review findings fixed (round 2)
1. The porch pumpkin pile stood on the empty house plot.
2. Pumpkins and crop cones showed inside the garden site.
3. The house plot stayed bare in winter: the snow exclusion under the roof ignored the tier.

## Pictures
- `all-tier0-winter.jpg`: the island at tier 0 after the fixes.
- `coop-dock-sites.jpg`: the coop and dock sites.
- `today-tiers-unchanged.jpg`: today's tiers look as before.
- `round1-*.jpg`: the round-1 problems.

## Note for E2
The house hook multiplies the lamp and `lanternMat` glow by `houseOn`. The camp's embers must not depend on it.
