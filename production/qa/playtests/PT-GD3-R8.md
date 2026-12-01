# PT-GD3-R8: orchestrator self-play, days 1–3, fresh island (2026-12-01)

**Who played:** the orchestrator (Claude), not a fresh-eyes tester. Codex, the usual tester, is out of quota until
2026-12-30. The orchestrator knows the code, so this run measures **how often a mid-day return has a decision**
(GD3-codex-3 §C1). It does not measure how easy the game is to understand.

**How:** run `r8` on port 9356, fresh save. Day 1 at 6× (an island day takes about 2.7 real minutes). Days 2 and 3
at 1× (one real minute is about 1.5 island hours). The ledger and HUD were read through `eval` at each checkpoint. The
build was `b546aae`, plus the sell-hint fix found below.

## Mid-day checkpoints (Q10)

| Day · island time | What was on screen | Decision available? |
|---|---|---|
| 2 · 08:56 | Wood task queued, order for 2 potions accepted | No, waiting |
| 2 · 10:50 | Wood 18/18, 56 xu: the house (40 xu, 12 wood) became affordable | **Yes:** build the house now, or keep the coins |
| 2 · 12:43 | Lunch; brew queued for 12:45 | No |
| 2 · 14:37 | Boat wishes 2 potions at 11 xu (normal 7); the open order pays 36 xu for the same 2 | **Yes, but clear-cut:** keep for the order (36 > 22) |
| 3 · 11:59 | 3 pumpkins harvested; pumpkin order (2) can be sent | **Yes:** send it |
| 3 · 13:46 | Boat wishes 3 pumpkins at 6 xu; 3 in stock, the order needs 2 | **Yes:** send the order and sell the spare pumpkin at the wish price |
| 3 · 15:32 | All 3 tasks done; 30 xu, 9 wood; the bridge needs 10 wood | **Yes:** ask for one more chop in the last free slot (15:51–16:45), then build the bridge |
| 3 · 17:18 | Nothing new | No |

5 of 8 checkpoints between 09:00 and 17:30 had a real decision. R7 Q10 reported that a mid-day return rarely had one.
The afternoon wish adds a decision on days when its good is also the good of an open order. On day 1 the wish was
3 wood at 2 xu (normal 1). That is a small but real help with 10 xu in hand: the wood shed costs 15.

## Q11, the boat's wish
- **Day 1, 13:00, wood:** 3 at 2 xu. It mattered little.
- **Day 2, potions:** the order was the better deal, as the rule requires.
- **Day 3, pumpkins:** the best play combined both: 2 pumpkins to the order, the third to the boat.
- **The wish never pushed:** no countdown and no urgency. After 18:00 the price went back quietly. Seen at 18:20, a
  pumpkin sold at 4 xu.

## Bugs found and fixed in this run
- **The build card's sell hint undermined open orders.** At 15:13 on day 2, "Dựng vườn" said "Bán 1 chai thuốc ở chợ
  được 11 xu" and offered a "Bán 1 thuốc" button. Those were the 2 potions reserved for the 36-xu order. Fix:
  `sellFor` now keeps back whatever open orders need. Verified: the card now points to orders instead.
- **"Đã tối đa" was shown twice** on maxed defence cards, once on the button and once as the reason. The reason is
  now dropped.

## Other observations
- **Level pace:** the island reached level 3 on day 2 (already noted in HANDOFF §6). Each level brings new projects,
  so the early pace reads as generous rather than broken.
- **Crystals:** 92 by day 3. Defence upgrades cost 15·l² (ward) and 12·l² (towers), and 9 island projects also cost
  crystals. There was always something to spend them on.
- **Building the house in a storm:** the reveal was clear and lit. Tomori then read indoors by the rain
  (`r8/02`, `03`).

## Limits
- Not a fresh pair of eyes.
- Only 3 island days were played.
- The 10 intuition-audit items (Q8) were not scored, because the scorer knows the code.
