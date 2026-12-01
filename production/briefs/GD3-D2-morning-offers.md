# GD3-D2: the morning crane brings offers; Nao chooses which orders to take

## Objective
The user chose "depth in what exists" over a new system (`production/reviews/GD3-spells-claude.md` and
`GD3-spells-codex.md`). The problem is GD3-codex-1 C1: a day has two decision clusters and the rest is waiting.

Today the paper-crane orders simply appear: 1–2 a day at random (`Orders.newDay`). Afterwards the only choice is to
send or drop them.

When this is done, each morning the crane brings up to **3 offers**. Nao reads them and **accepts** the ones the
island can fill, up to the free order places. Accepting turns an offer into an ordinary order, so everything after
that is unchanged. Offers nobody accepts simply leave the next morning, with no penalty.

That is one real decision each morning: which buyers to serve with the stock Nao has, and which to save wood for. It
needs no new currency or system.

## Read first
- `AGENTS.md`, and its taste section.
- In `dao-coi-nuoc.html`:
  - `Orders` (grep `const Orders={`): `ORDER_T`, `create`, `arrive`, `newDay`, `build`, `render`, `drop`;
  - `loadW` (grep `W.orders=Array.isArray(q.orders)`) and `W_FRESH` (grep `const W_FRESH`);
  - the away simulation (grep `for(let i=0;i<mid;i++){W.day++;Orders.newDay()`) and its summary line (grep
    `đơn hàng mới bằng hạc giấy`);
  - `simStart` (grep `function simStart`);
  - the ledger markup around `<h3>Đơn hạc giấy</h3><ul id="lOrders"`.

## Files you may change
`dao-coi-nuoc.html`, only in:
- `Orders`;
- `W_FRESH` (add `offers:[]`);
- `loadW` (validate `offers`);
- the away simulation's summary line;
- `simStart` (accept the offers);
- the ledger markup next to `#lOrders` (one heading and one `<ul>`).

## Spec
1. **State.** `W.offers` is an array of `{t, pay}`:
   - `t` is an `ORDER_T` index;
   - `pay` is computed as `create` computes it.

   In `loadW`, keep an entry only if `t` is an integer in range, is not a duplicate, and `pay` is an integer from 1
   to 1000. Anything else becomes `[]`.
2. **`Orders.offer()`** replaces `arrive()` as what the morning calls.
   - The pool is built exactly as in `arrive`: same filters, and it excludes types already in `W.orders`.
   - Draw up to 3 different types from the pool at random into `W.offers`, replacing yesterday's offers.
   - If any offer was drawn, `logJ` "Hạc giấy sáng nay mang tới N lời đặt hàng." and `note` "Hạc giấy mang tới lời
     đặt hàng. Mở Sổ của Nao để chọn.", 5 seconds.
3. **`Orders.newDay()`.** Keep the expiry filter on `W.orders`. Replace the arrive loop with `this.offer()`.
4. **`Orders.accept(j)`.**
   - If `W.orders.length` is already at the limit (`2+Grow.fx('order.slots')`), do nothing.
   - Otherwise remove offer j and call `this.create(t)` with that type, using the offer's pay.
   - Then `saveW()` and re-render.
   - `create` already logs and notes. Give it an optional `pay` argument so the offer's pay is kept.
5. **Day one.** `Orders.build()` creates the first order directly when there is none (the tutorial). Keep that. Day 1
   has no offers until the second morning.
6. **The ledger.**
   - Above the "Đơn hạc giấy" list, add a heading "Hạc giấy mang tới" and a list `#lOffers`. Use the same `li.row`
     layout as the orders.
   - Each row shows:
     - `name`: who it is from;
     - `meta`: `+pay xu`;
     - `info`: what they need, with the stock Nao has now (`have/need ...`), as the order rows do.
   - Each row has one button "Nhận đơn" (`.cta` only if it is the only CTA in view; otherwise a plain button).
     - It is disabled with the reason "Sổ đã đủ N đơn đang nhận." when the order places are full.
   - When there are no offers, show one `li.empty`: "Sáng mai hạc giấy lại mang lời đặt hàng tới."
   - Render the offers inside `Orders.render`, so they share its `sig` (add the offers to `sig`).
7. **Away from the page.** The away simulation calls `Orders.newDay()` once per night, so offers are simply the last
   morning's set. Change the summary line to "Hạc giấy mang tới N lời đặt hàng mới." where N is `W.offers.length`
   after the loop. Show it only when N > 0.
8. **`simStart`.** Right after `Orders.newDay()`, accept every offer while there is room, so the economy simulation
   keeps sending orders as before.
9. **Nothing else changes:** order types, pays, expiry, the send flow and the crane flight.

## Constraints
- At most one `.cta` in the Buôn bán view. If a "Gửi hàng" button is already `.cta`, the "Nhận đơn" buttons are
  plain.
- No text under 13px. Use the words "lời đặt hàng" (offer) and "đơn" (order) consistently.
- The save must load old saves that have no `offers`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `node tools/orchestra/smoke-page.js` passes, if you can run it. Otherwise say so.
- Paste `git diff --stat`.

## Return
The AGENTS.md report block.
