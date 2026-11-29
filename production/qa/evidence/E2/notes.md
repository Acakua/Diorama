# E2: Linh's camp while the house is not built

Brief: `production/briefs/E2-camp.md`. Two worker rounds; the feedback is in `.orchestra/fb_E2.txt`.

## As built
- **Camp:** a `house` band at tier 0 (`buildCamp`). It has:
  - an A-frame tent at (4.4,-0.35), with a bedroll and a rolled flap;
  - a campfire at (3.2,-0.35): a stone ring, logs, embers and small flames on a clone of `lanternMat`, and a cauldron
    on an iron tripod;
  - a log seat and a crate of potions.
- **Grass:** kept out of the camp clearing at build time.
- **Walk graph:** new nodes `camp`, `campSeat` and `tent`. At house tier 0, the house nodes are skipped. At dock tier
  0, `dockEnd` is skipped. `insideHouse` and `groundAt` follow the tiers.
- **`fitAct`, at house tier 0:**

| Activities | Become |
|---|---|
| sleep, shelter | campSleep, campShelter |
| meals | campEat |
| cook, bake | campCook |
| brew | campBrew |
| night, study, reply, knit, stars | campRead |
| sweep, wash | campTidy |
| tea, letter | at the camp seat |

- **`fitAct`, other structures at tier 0:**
  - garden: water, harvest and sow become gather;
  - coop: feed and eggs become chop in the morning, read in the afternoon;
  - dock: fish becomes read;
  - yard: laundry and snowman become gather, play becomes read, rake becomes campTidy;
  - stones: scope becomes stars.
- **Test hook:** `__dao.auditAt(t)`.

## Checks (orchestrator)
- `check-page`: 0 failed. No console errors.
- **`auditAt` maxWalk:**
  - Round 1: 40.7 s at tier 0 and 36 s at the highest tiers.
  - Round 2: 47.1 s and 26.6 s.
  - The walks vary between runs because of the random picks, and the tier-0 number is above the 40 s target. It is
    accepted for now and noted for E5.
- At 22:45 she sleeps in the tent at ground level. The embers' emissive is 4.4.
- **Moving in:** setting the house to tier 1 sends her to the house bed at night (`inside: true`). Setting it back to
  tier 0 returns her to the camp.

## Review findings fixed (round 2)
1. The tent panels formed an upturned trough, and the ridge pole lay crosswise.
2. Grass grew through the camp.
3. The campfire was invisible: stones and embers were too small, and there was no glow.
4. She slept floating on top of the tent at bed height.

## Pictures
- `camp-day.jpg`: the camp at midday.
- `camp-night-tent.jpg`: her asleep in the tent, with the fire glowing.
- `round1-*.jpg`: the round-1 problems.
