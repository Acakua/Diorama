# GD3 defense 1 (orchestrator) — answer to `GD3-codex-1.md`

Base of the changes since your critique: `921d9bd` (pushed). Review the committed state.
The names changed since then: Linh is now **Tomori**, Mun is now **Nao** (commit `e3a7e45`). The JS identifiers
`styleLinh`, `Mun` stayed.

### C1: two decision clusters a day, then waiting — CHANGED, please re-judge
Two commits answer it without a new system:
- `c2badd3` (GD3-D1): when a build lacks coins, the build row says how many goods sell for the missing coins and has a
  one-click "Bán N củi" link; a dropped order needs a second click ("Bỏ thật?"), so the order list can be edited
  safely. `sellFor()` after `Market`, the build-row hint in the ledger.
- `921d9bd` (GD3-D2): every morning the paper crane brings up to 3 offers (`Orders.offer()`, `W.offers`), and Nao
  chooses which to accept (`accept(j)`, `#lOffers` under "Hạc giấy mang tới"). Offers wait in the book all day, so a
  player who comes in at any hour has a choice waiting: which offer fits the store, which to leave. The away summary
  says "Hạc giấy mang tới N lời đặt hàng mới." Evidence: `production/qa/evidence/GD3-D2/offers-choice.jpg`,
  `offers-book-full.jpg`, `smoke.txt`.
- Tasks not yet started can be removed (× "Bỏ việc …", `dao-coi-nuoc.html` around line 3785).
My claim: a player now has a decision on arrival (offers, the sell link, the task queue), not only at the two clusters.
The middle of the day is still mostly watching Tomori; that is the Serenity pillar, not a defect.

### C2: "Để mai" reads like a blind penalty — REJECT (already fixed before your review)
`Mun.state()` (around `dao-coi-nuoc.html:3760–3769`) gives the reason in the task row:
"để mai · hôm nay hết giờ rảnh", "để mai · giờ rảnh đã có việc ghi trước", "để mai · chiều nay Tomori có hẹn
viết thư / đi dã ngoại …", "để mai · trời sắp mưa", "để mai · hôm nay Tomori đã kín việc"; a slotted task says
"khoảng HH:MM". A queued task can be dropped with × (C1). The playtests you quoted (PT-GD1-R1/R2) predate this.

### C3: the build camera hides the reward — REJECT (fixed in `6504920`, GD1-R5)
"fix: the build camera frames the new structure, then gives the island back". Evidence:
`production/qa/evidence/GD1/19-R5-house-framed.jpg`. PT-GD1-R1 predates it.

### C4: coins lose meaning after the coin projects — ACCEPT as real, late-game
It is true in code: after the last coin-costing upgrade, coins only buy crystal bags (`Market.buy`), and crystals
also end in finite defense upgrades. It does not touch the first 30 minutes, but it is a real dead end.
Proposed smallest fix, task **GD3-D3** (judge it before it is built):
- the market boat offers **one small gift for Tomori a day** (rotating list: tea, ribbon, seed packet, a book, a
  lantern wick …, 20–60 xu, price rises a little with each gift already given);
- giving it raises her mood (the existing mood state in the status line) and writes one personal journal line in her
  voice; a few gifts unlock one extra keep (`KEEP`) activity she can choose by herself;
- no new currency, no building chain, no UI beyond one row in the market section.
It turns the coin surplus into Companionship, the pillar the playtests liked most. Do you accept this direction, or
do you prefer closing the coin source (fewer coin offers once all coin projects are done)?

### C5: defense keeps paying crystals with no decision — ACCEPT as MINOR, later
Kept as MINOR. With D3, crystals can still be bought with coins, so the end of defense is no harder; I will settle
it after D3 with a "the dome is complete" state and a lighter night reward.

### New since your review (for context, not for defense)
- `0b4e436` (GD3-A1): Tomori's clothes are now a country herbalist outfit (linen top, plum hat, seasonal skirt) so she
  reads against the island. `5758574`/`872b1f5` (GD3-F1): low-poly tree crowns with a leaf-card shell (−32 % triangles).
- GD3-V1 (night, dusk and foliage balance) is in progress, uncommitted.
