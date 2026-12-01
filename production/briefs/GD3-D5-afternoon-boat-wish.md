# GD3-D5: the afternoon boat's wish, one real choice in the middle of the day

## Objective
GD3-codex-1 C1 is still open (MAJOR) after `production/reviews/GD3-codex-3.md`. Playtest
`production/qa/playtests/PT-GD3-R7.md` Q10 shows that a player who returns mid-day usually finds no new decision. The
morning offers and the evening crane carry the decisions; the middle of the day is mostly watching.

When this is done, at 13:00 island time the market boat announces **one good it wants this afternoon**, at a better
price, until 18:00. A player who looks in mid-day has a choice that depends on the island's state:
- sell now for coin;
- keep the goods for a paper-crane order, which also pays goal progress;
- ask Tomori to make more before 18:00.

The critic's warnings (`GD3-codex-3.md` §C1):
- **No deadline pressure.** Missing it costs nothing, and the wording never urges.
- **No fight with crane orders.** Where the wish and an order need the same good, the order must still be the better
  deal in total. The wish is the quicker coin; the order also pays its goal and reputation progress.

## Read first
- `AGENTS.md`, and its taste section.
- In `dao-coi-nuoc.html`:
  - `Market` (grep `const Market={`): `P`, `room`, `price`, `sell`, `render`, and the gift row from GD3-D3;
  - `Orders` (grep `const Orders={`): `K`, `UNIT`, `have`, `ORDER_T`, how `pay` is computed in `create`;
  - `Grow.fx` and the tier gating that decides which goods the island can make (eggs need the coop, fish the dock,
    stock the garden, dishes the kitchen …). Find how `Orders.offer()` filters `ORDER_T` by what is built, and reuse
    it;
  - `W_FRESH` and `loadW` (grep `W.gift=`, and add next to it);
  - the hour/day tick where other once-a-day things happen (grep `Orders.newDay()` and the HUD tick);
  - `note`.

## Files you may change
`dao-coi-nuoc.html` only, in:
- `Market`;
- `W_FRESH` and `loadW`;
- the one place in the clock tick that triggers the wish at 13:00.

## Spec
1. **State.** `W.wish = {day, k, n, left}`:
   - `day` is the island day it was drawn for;
   - `k` is a good key from `Orders.K`;
   - `n` is how many the boat takes at the wish price;
   - `left` is how many are still wanted.

   Validate it in `loadW`; anything invalid becomes `null`. Old saves have none.
2. **Drawing it.** The first time the island clock is at or past 13:00 on a day with no wish for that day, draw one.
   - Only draw while the page is open. The away simulation draws none.
   - **Candidates:** goods the island can produce now. Use the same gating the crane offers use; wood is always
     possible.
   - **Preference:** if an open crane order (in `W.orders`) needs a good that is a candidate, pick one of those with
     probability 0.6; otherwise pick at random.
   - **Size:** `n` is 3 for raw goods (wood, eggs, fish, stock), 2 for potions, and 1 for dishes.
   - Then show `note('Chiều nay thuyền chợ mua ' + n + ' ' + UNIT + ' giá cao, tới 18:00.', 6)`. It is logged.
3. **The price.**
   - While `13 ≤ hour < 18` on that day and `left > 0`, `Market.price(k)` for the wished good is `round(base × 1.5)`
     for those units.
   - `Market.sell` must charge the wish price only for up to `left` units and the normal price for the rest. Decrement
     `left`.
   - Check the "No fight with crane orders" rule: compare the wish's total pay for `n` units with a typical crane order
     for the same good (its `pay` plus any goal reward). If the wish would beat the order, lower the bonus to +30% for
     that good, and say in the report what you found.
4. **The ledger.**
   - In the market section, the wished good's row gets:
     - a short tag next to the name, "thuyền chợ đang mong · còn N";
     - its price shown as the wish price.
   - Before 13:00, and after 18:00 or once `left` is 0, the row is normal. A quiet line under the section heading says
     "Chiều nay thuyền chợ sẽ mong một món." before 13:00, and nothing after 18:00.
   - Include the wish state and the hour bucket in `Market.render`'s `sig`, so the row updates at 13:00 and 18:00.
   - **Tone:** no "nhanh lên", no countdown, no exclamation marks. Missing the wish costs nothing.
5. **One CTA (an existing fault, fix it here).** In the Buôn bán view, the crystal-bag button "Mua · 40 xu" is styled
   `.cta` (amber) at the same time as the order's "Gửi hàng" button. You can see it in
   `production/qa/evidence/GD3-D4/night-gift-toast.jpg`. The crystal bag is a convenience, not the next step, so its
   button is always plain. The wish row never adds a `.cta` either.
6. **Nothing else changes:** base prices, the market room, crane orders, offers, gifts and the schedule.

## Constraints
- Use your apply_patch tool for every edit. Never use PowerShell string replacement: it mangles Vietnamese.
- At most one `.cta` in the Buôn bán view. The wish never adds one.
- No text under 13px.

## How to see your work
The orchestrator keeps a browser on `PT_PORT=9354` (run `d4`). Never run `start` or `stop`.
- Reload: `node tools/orchestra/playtest.mjs eval "location.href='http://localhost:8765/dao-coi-nuoc.html?v='+Date.now()"`,
  then wait 30 s.
- Set the time with `__dao.setHour(12.9)` and `__dao.settle(3)`, then let the clock run past 13:00 at 6× until the
  note shows.
- Open "Sổ của Nao" → "Buôn bán", look `d5-wish-row`, sell some of the wished good, and look `d5-after-sell`.
- Then `__dao.setHour(18.2)` and look `d5-after-18`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- The note text and the row text at 13:00 and after 18:00 were seen in the browser, and are quoted in the report.
- The wish-versus-order comparison is reported.
- `git diff --stat` is pasted.

## Return
The AGENTS.md report block.
