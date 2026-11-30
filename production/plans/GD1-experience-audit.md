# GD1: experience audit and improvement plan (Game Director initiative)

*2026-11-30. The orchestrator played a fresh empty island in the browser (build after E4). Evidence:
`production/qa/evidence/GD1/`.*

## Stage A: what the game actually is today

### Facts from the implementation
- **Clock:** one island day lasts 16 real minutes at 1× (`DAY_S=960`). The first 30 minutes are day 1 and day 2.
- **The player's verbs:**
  - assign up to 3 tasks a day ("Nhờ Linh");
  - send paper-crane orders;
  - sell at the market boat;
  - build projects ("Xây đảo");
  - cook;
  - prepare for night defence;
  - claim goal rewards.
  
  Linh lives her schedule by herself (`schedule()` plus `fitAct`).
- **On an empty island, before E1–E4 builds:**
  - Only two task kinds exist: "Chặt củi" and "Pha thuốc".
  - Eggs, fish and pumpkins are gated by the coop, the dock and the garden.
- **Island level** = points from builds ×4, orders sent ×2, nights ×3, dishes, towers, goals ×3 and days. Levels are
  `[0,8,22,40,…]`.
- **Build effects** (`GROW.fx`): almost all are numbers, such as "Bí lớn nhanh hơn 20%", "Kho củi +6 khúc",
  "+1 chỗ đơn hạc giấy" and "Tháp bắn mạnh thêm 10%" (for stepping stones). Since E3, a structure that does not exist
  blocks a whole activity, but the ledger never says so.
- **Goals (10):** first order, first build, first dish, 3 nights, tower 2, 15 orders, 4 dishes, 5 builds, tower 3,
  14 nights. Half are about defence.

### The first 30 minutes, as played (fresh island, 1×, then 30×)

| Time | What the player does | Decision | What the game communicates | Feedback and reward |
|---|---|---|---|---|
| 0:00 | Sees the island far left, with the ledger and "Cách chơi" covering the right half. | none | 5 lines of rules; 3 goals | none yet. The island is mostly a big bare-dirt rectangle; Linh is off screen in the grove. |
| 0:30 | Dismisses the guide. "Nhờ Linh" offers only Chặt củi and Pha thuốc. | which of 2 tasks to queue | "khoảng 09:45 / 12:45" | queued. The third slot has nothing worth adding. |
| 1:00 | Trade tab: one order, 5 wood for 12 xu, with 6 wood in stock. | send wood now, or keep it for building | price only | Click "Gửi hàng": the ledger keeps showing the order until the next refresh. No visible crane leaves. |
| 1:30 | Claims "Nhận quà" (+10 xu). Three toasts stack over the HUD. | none | "Đảo lên cấp 2: mở 4 chỗ làm mới", "Bạn mới: Sẻ gió" | **Level 2 at 08:50 on day 1**, from a single order. The build list jumps to 7 projects. Most read "Còn thiếu … củi". |
| 2:00 | Builds the wood store (15 xu). | which project; the real trade-off is meadow (+2 wood/morning) against wood store (+6 capacity, useless with 1 wood) | "Kho củi +6 khúc" | The camera glides to the site, but the **ledger covers the reveal**. Closing it shows the end of the swirl. Linh does not notice the new building. |
| 2–16 | Waits. Linh gathers, eats and reads; her task cards say 09:45 and 12:45. | none | journal lines "Linh đang …" | **Bug: "Pha thuốc" at the camp never yields a potion.** The cauldron sparkles, `W.potions` stays 0, and the task never starts (`AG.cur` is `campBrew`, `t.a` is `brew`). The only potion order (36 xu) cannot be met. |
| 16–32 | Day 2. The same two task kinds. A new wood order comes. Night 1 was won offscreen (+7 crystals). | the same as day 1 | the same | Coins stall around 17–22. The house (40 xu + 12 wood) stays out of reach in the first 30 minutes. |

### What works and should be kept
- Linh "tự sống": she has a believable day at the camp (E2), the reveal effect (V7), and the paper-crane orders.
- The trade-off between wood for orders and wood for building is a real decision. So is which structure to open
  first, once it is communicated.
- The cozy look of a developed island (`06-benchmark-developed-island.jpg`) is the visual benchmark to aim for.

## The five most important problems (ordered by player impact)

| # | Problem | Evidence | Why it matters | Fix (smallest) | Risk |
|---|---|---|---|---|---|
| 1 | **Day-1 economy is broken: camp brewing yields nothing.** | Two days of brew tasks gave `W.potions` 0. In `Mun.step`, `AG.cur!==t.a` because `fitAct` maps brew to campBrew. | The empty-island start, which is the whole new first impression, cannot reach its first real order. The player stalls. | The brew task registers at the camp and yields a potion like the tower brew. Audit every `fitAct` mapping against `Mun.step`. | low |
| 2 | **Builds are described as percentages, not as what they open.** | "Dựng cầu tàu: Cá cắn câu nhanh hơn 20%", yet without the dock there is no fishing at all. "Dựng vườn: Bí lớn nhanh hơn 20%", yet there are no pumpkins without it. "Kê đá lối đi: Tháp bắn mạnh thêm 10%". | The core decision, what to build next, is invisible. The player cannot tell that the coop opens eggs, egg orders and omelettes. | Each tier-1 build gets a one-line **"Mở ra:"** in the ledger, naming the new activity, orders and recipes, above the number. | low |
| 3 | **The reward moment is hidden.** | The ledger covers the right half while the reveal plays. Sending an order shows no crane. Three toasts stack over the HUD. | Growth is the pillar, and the moment the island changes is the payoff. Today the player misses it. | While a reveal plays, the ledger steps aside: it fades and collapses for about 3 s, then returns. Sending an order launches a paper crane from Linh toward the sky. | low–med |
| 4 | **Linh does not notice her island changing.** | After a build she continues her schedule. Moving into the house is silent. Journal lines are generic "Linh đang …". | Companionship: the bond comes from her caring about what you built for her. | After each build, Linh walks to the new structure, admires or tries it (an existing pose) and writes one line in her own voice for that structure. Moving into the house gets its own small moment. | med |
| 5 | **Island level is a points meter, not a milestone.** | Level 2 from one order on day 1, 08:50. The list floods to 7 projects. Pals arrive on level-up but go unremarked. | Overwhelm early, and levels feel unearned. Progression should change the experience. | Deferred to the next round: first see whether problems 2 and 3 already make the list readable. If not, count only builds and orders toward early levels. | med (balance) |

## Linh: the three highest-value behaviours
1. **Reacts to each new build:** a visit, a gesture and a one-line journal entry per zone. This round.
2. **Moves into the house as a moment:** the first evening inside, with a line and the hat on the peg. This round,
   together with 1.
3. **Uses what was built:** later. Some exists (the eggs and fish routines); the bench and the swing in the meadow
   exist. Check that each tier-1 build puts a new spot in her routine.

## Progression audit (major elements)

| Element | Verdict | Note |
|---|---|---|
| House (tier 1) | KEEP, IMPROVE | It changes visibly and changes her behaviour (moves in). The ledger does not say so. |
| Coop, dock, garden (tier 1) | KEEP, IMPROVE | Each opens a verb, which is the best progression in the game. Communicate it. |
| Wood store tier 1 (+6 capacity) | IMPROVE | Useless as a first build. The meadow (+2 wood a day) is the real early choice. |
| Wheel, mill, bridge, paths, yard (tier 1) | IMPROVE later | Mostly numbers and disconnected effects ("đá kê bước → tháp bắn mạnh"). |
| Later tiers (2–5) | KEEP | They change visibly. Their numbers are fine as secondary. |
| Island level and pals | IMPROVE (problem 5) | |
| Goals (10) | IMPROVE later | Half are about defence. Add build-flavoured goals when the level rework is done. |
| Night defence | KEEP as is | AFK, no loss, cozy enough. Do not grow it. |
| Market boat | KEEP | It is the release valve for extra wood. |
| Crystal bag (40 xu) | DEFER | Not relevant in the first hour. |

## Visual benchmark
- **Benchmark scene:** the developed island at today's tiers (`06-benchmark-developed-island.jpg`): the house as hero,
  the wheel and garden as functional, trees as ambient. It reads well.
- **Weakest scene:** the empty island (`05-day2-empty-island.jpg`).
  - The largest element is the bare house plot, a flat brown rectangle, so the focal point is mud.
  - The camp, which is the real hero of day 1, is small and sits on its edge.
  - The defence pillar stands mid-island and competes with it.
- **Fix later (round 4):** the house plot at tier 0 shows grass and a few tufts (only the staked outline marks it), so
  the camp becomes the focal point.

## Stage C plan (rounds; one worker per round)

| Round | Scope | Acceptance |
|---|---|---|
| GD1-R1 | Problems 1 and 2, plus the empty-island text slips ("đậu xuống bậu cửa" with no house) | On a fresh island, a brew task gives +1 potion the same day. Every tier-1 build shows a "Mở ra: …" line naming the activity it opens. A browser playthrough of days 1–2 reaches the potion order. |
| GD1-R2 | Problem 4: Linh reacts to builds and moving in | After any build, she visits the structure within the next free hour, plays a gesture and writes a zone-specific journal line. The house gets the move-in moment. Schedules and audit are unchanged otherwise. |
| GD1-R3 | Problem 3: ledger steps aside, order crane | The reveal is fully visible when building from the ledger. A crane flies off when an order is sent. Toasts do not cover the HUD row. |
| GD1-R4 | Visual: grass on the empty house plot | At house tier 0 the plot is grass with stakes. The camp reads as the focal point in the overview shot. |

Problem 5 (levels) is re-evaluated after R1–R3 with a second playthrough.
