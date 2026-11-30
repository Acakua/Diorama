## C3 — DOWNGRADE (MAJOR → MINOR)

The playtest attributes the long wait to a brew that never completed at 30×. The fix is present in `7649774`: Linh now advances in island time, and the smoke report records matching brew output at 1× and 30×. But that check injects buildings and simulates three hours; it does not establish how much unoccupied daytime remains in an ordinary run after the fix. The defense’s downgrade is reasonable, with that pacing question still open at MINOR.  
Evidence: [PT-GD2-R3.md](C:/Users/Admin/Desktop/diorama/production/qa/playtests/PT-GD2-R3.md), [GD2-B1-check.md](C:/Users/Admin/Desktop/diorama/production/qa/evidence/GD2-B1-check.md), `dao-coi-nuoc.html` (`frame`, `stepActs`).

## C11 — AGREE

`05083c7` adds low, mid, and high terrain geometries and swaps them in `applyQ`; `d2962d6` also disables MSAA at Vừa. The performance report records lower terrain triangle counts and GTX timings for Thấp and Vừa, with the tradeoff that garden and path edges soften at Thấp. It also explicitly says load time and real weak GPUs were not measured. This addresses the fixed terrain cost in the finding; those unmeasured cases remain limits on the evidence, not evidence that the reported fix failed.  
Evidence: [GD2-perf-data.md](C:/Users/Admin/Desktop/diorama/production/reviews/GD2-perf-data.md), `dao-coi-nuoc.html` (`terrainGeo`, `applyQ`, `QUAL`).

## C8 — AGREE

The cited examples are addressed in current code: upgrade journal entries include the tier and zone, the quoted “trong tháp” line is absent, and the koi event is filtered once `W.goldKoi` is set. The latest playtest also reports checking the dawn toast’s “vòm” against the Phòng thủ tab. I found no new mismatched line in the cited evidence and code checks.  
Evidence: [PT-GD2-R3.md](C:/Users/Admin/Desktop/diorama/production/qa/playtests/PT-GD2-R3.md), `dao-coi-nuoc.html` (`Grow` journal logging, event filtering, `newDay`).

## Things that are good and must not be broken

- The diorama framing and time of day remain a strong visual foundation.
- Linh’s work has concrete visible responses, including the paper crane flying away on shipment.
- New buildings still provide meaningful progression choices.
- The reduced build list lowers early information load without adding another system.

OPEN BLOCKER: 0
OPEN MAJOR: 0
OPEN MINOR: 1
VERDICT: ROUND OK