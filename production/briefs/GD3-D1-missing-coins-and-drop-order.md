# GD3-D1: the build card shows how to get the missing coins; dropping an order asks once

## Objective
Two problems found in PT-GD3-R5c (`production/qa/playtests/PT-GD3-R5c.md`).

**1. The tester built nothing in 30 real minutes.**
- At 18:21 on day 1 it had 10 coins and a full wood store (18/18), and the wood store cost 15 coins. Selling 5 wood
  at the market (1 coin each) was enough.
- The build card only said "Còn thiếu 5 xu." and never pointed at the market.
- This is the user's chosen direction: "depth in what exists". It turns a dead end into a decision made where the
  need is: sell now, or keep.

**2. The tester dropped its only order by mistake.**
- It clicked the "×" on an order card, thinking it closed the card. The order was gone, with no question asked and
  no undo.
- The label "Bỏ đơn" exists only as an `aria-label`, so the player never sees it.

## Read first
- `AGENTS.md`, especially the section "Gu thiết kế" (taste).
- In `dao-coi-nuoc.html`:
  - `Market` (grep `const Market={`): `P`, `room`, `price`, `sell`;
  - `Grow.can` (grep `can(z){const t=this.next(z)`);
  - the build list render (grep `for(const {z,i,t} of rows)`);
  - `Orders.render` (grep `x.setAttribute('aria-label','Bỏ đơn của '`);
  - `Orders.have` and `Orders.UNIT`;
  - CSS `.x` and `button.link`.

## Files you may change
`dao-coi-nuoc.html`, only in:
- the build list row loop;
- `Orders.render` (the × button only);
- one new helper function placed just after `const Market={…}`;
- CSS, only if you need one rule for the confirm state.

## Spec

### 1. The missing-coins hint on the build card
- **When it shows.** `Grow.can(z)` returns a "Còn thiếu N xu." reason for a row.
- **What goes in the row's `.why` cell.** After the reason, a second line with one suggestion from a new helper,
  `sellFor(need, keep)`.
- **The helper `sellFor(need, keep)`.**
  - `need` is the number of missing coins.
  - `keep` is the goods this build itself needs, e.g. `{wood:12}` for the house. Never suggest selling those.
  - It looks at the goods in `Orders.K` that the market would buy: the ones the market list shows, using the same
    `needWhy` skip.
  - For each good it computes how many units the player can sell: `have - keep[k]`, capped by `Market.room()`.
  - It picks **one** good: the one that covers `need` with the fewest units. If none covers it, it picks the one
    that pays the most.
  - It returns `{k, n, pay}`, where `n` is the smallest count that covers `need` (or all sellable units if none
    covers it). It returns `null` when nothing can be sold.
- **Text when `sellFor` covers the need.** "Bán `n` `UNIT` ở chợ được `pay` xu." with a small `button.link`
  "Bán `n` `ING`" that calls `Market.sell(k,n)` and then re-renders the build list.
  - `ING` is the short noun table that already exists (`ING`, e.g. 'củi').
  - The button belongs in the `.why` cell, after the text. It is not a second CTA.
- **Text when it does not cover the need.** "Bán hết hàng trong kho được `pay` xu; phần còn lại có thể đến từ đơn
  hạc giấy." with the same sell button.
- **When `sellFor` returns `null`.** "Xu đến từ đơn hạc giấy và thuyền chợ (Buôn bán)." with no button.
- **Price.** Use `Market.price(k)` for the price, so the number shown is what the player gets.
- **Coins only.** Wood and crystal shortfalls keep their current text.

### 2. Dropping an order asks once
- **The button.** The order card's "×" becomes a visible `button.link` with the text "Bỏ đơn". Keep the
  `aria-label`.
- **First click.** The text changes to "Bỏ thật?" for 4 seconds, and nothing is dropped. Use a timer stored on the
  button. Clicking anywhere else does nothing special.
- **Second click within the 4 seconds.** It drops the order, as today.
- **After 4 seconds.** The text goes back to "Bỏ đơn".
- **The re-render trap.** `Orders.render` rebuilds the list when its `sig` changes. If a re-render happens during the
  4 seconds, it is fine to lose the confirm state: the next click asks again.
- **Task rows.** Leave the task "×" in the "Việc hôm nay" list as it is. Dropping a task loses nothing.

## Constraints
- **One CTA per view.** The sell button is a `button.link`, never `.cta`.
- **Text size.** Nothing under 13px.
- **Wording.** Use the words that already exist: "xu", "củi", "thuyền chợ", "đơn hạc giấy".
- **Scope.** No change to prices, room, or any other text.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- Paste `git diff --stat`.
- Report what the build card says in each of these situations:
  - a fresh island at day 1 (10 coins, 6 wood): the wood store row costs 15 coins;
  - the same island with 18 wood;
  - 0 goods.

## Return
The AGENTS.md report block.
