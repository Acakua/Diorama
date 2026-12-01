# GD3-D3: the market boat sells one small gift for Tomori a day

## Objective
GD3-codex-1 C4 (MAJOR): once the coin-costing upgrades are bought, coins have nowhere meaningful to go. The only sink
left is a crystal bag (`Market.buy`), which also runs out of purpose. The critic accepted the direction in
`production/reviews/GD3-codex-2.md` §C4: spend surplus coins on Companionship. Its conditions:
- the gift's effect stays **personal and bounded**;
- it must not become a repeatable stat purchase;
- it must not become a reward track that unlocks Tomori's behaviour. Her routine stays her own.

When this is done, the market section of Nao's ledger has one extra row each island day: **one small, everyday,
old-fashioned gift** that Nao can buy for Tomori. Giving it writes one line in Tomori's own voice in her journal. The
next time she rests, the line under the clock shows her using it once. That is all. Nothing unlocks and no number
grows, apart from a small mood lift that is already capped and fades.

## Read first
- `AGENTS.md`, and its taste section.
- `design/ui-taste.md` (one system, words that do not read as machine-made).
- In `dao-coi-nuoc.html`:
  - `Market` (grep `const Market={`): `buy`, `render`, and the crystal-bag row it renders;
  - `moodAdd` and `moodLabel` (grep `function moodAdd`);
  - `logJ` and `note` (grep `function logJ`, `function note`);
  - the activity table (grep `sunset:{node:'bench'`) and the code that writes `'Tomori '+…txt` under the clock (grep
    `.txt` near where the caption element is set);
  - `W_FRESH` (grep `const W_FRESH`) and `loadW` (grep `W.offers=`, and add the new check next to it).

## Files you may change
`dao-coi-nuoc.html` only, in:
- `Market`;
- `W_FRESH` and `loadW`;
- the caption code, for the one-time gift line.

## Spec
1. **The gift list.** A constant `GIFTS` of 10 entries `{id, name, line, use}`. All are everyday and pre-modern: no
   plastic, electronics or brand names. Write natural Vietnamese and read it aloud:
   - `name`: what Nao buys, e.g. "ấm trà gốm men lam";
   - `line`: one journal sentence in Tomori's voice, first person, warm and specific, e.g. "Nao để trên bậc cửa một
     cái ấm gốm men lam. Mình pha thử trà bạc hà, nước trong như suối sau mưa.";
   - `use`: the caption continuation, e.g. "đang pha trà trong cái ấm gốm Nao tặng.".

   Suggested items, which you may refine: a blue-glazed clay teapot, a wool scarf, a packet of flower seeds, an old
   herbal book, a beeswax candle, a wind chime, a wooden comb, a porcelain cup, a box of watercolours, a linen ribbon
   for the hat.
2. **Daily offer.**
   - The gift on offer today is the first gift not yet given, in list order.
   - After all 10 are given, offer a seasonal treat instead. It uses the current season: spring "bánh hoa anh đào",
     summer "giỏ dâu rừng", autumn "túi hạt dẻ rang", winter "hũ mật ong gừng".
   - Each treat has 2 journal lines, alternating.
   - The price is `25 + 5 × given`, capped at 60. Seasonal treats cost 30.
3. **State.** `W.gift = {day, given}`.
   - `day` is the island day of the last purchase, or `-1`.
   - `given` counts gifts given, 0 and up.
   - In `loadW`, keep them only if they are integers in range. Otherwise use `{day:-1, given:0}`.
   - Old saves have no `gift`.
4. **`Market.gift()`.**
   - It does nothing if `W.gift.day === W.day` (one a day) or if coins are short.
   - Otherwise: spend the coins, set `day`, increment `given`, and `logJ` the gift's `line`.
   - Show a `note` of 5 s: "Nao mua <name> tặng Tomori.".
   - Call `moodAdd(.12)` once.
   - Set a pending one-shot caption (`W.gift.use = <use text>`, saved).
   - Then `updStore()`, `saveW()` and `this.render(true)`.
5. **The caption.**
   - Find the next time Tomori starts a leisure activity: sunset, the bench, tea, reading, or whichever of her rest
     activities exist. Pick the ones that make sense.
   - Show `'Tomori ' + W.gift.use` instead of the activity's `txt`, once, then clear `W.gift.use`.
   - Never interrupt or change her schedule or pose.
6. **The ledger row.** In the market section, next to the crystal-bag row, add one `li.row` with the same layout:
   - `name`: "Quà cho Tomori";
   - `info`: the gift name;
   - `meta`: the price in xu;
   - one button "Mua tặng". It is plain, not `.cta`.
   - When it cannot be bought, the button is disabled and shows a visible `.why` reason: "Hôm nay Nao đã tặng quà
     rồi." or "Còn thiếu N xu.".

   Include the gift state in `Market.render`'s `sig`.
7. **Nothing else changes:** prices of goods, the market room, crystal bags, orders, mood rules and the schedule.

## Constraints
- At most one `.cta` in the Buôn bán view; this row never adds one.
- No text under 13px.
- The words follow the ledger's existing tone. No exclamation marks and no emoji.
- Use your apply_patch tool for every edit. Never use PowerShell string replacement, because it mangles Vietnamese.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `git diff --stat` is pasted.
- The 10 gift entries and the 8 seasonal lines are pasted in the report, so the orchestrator can review the wording.

## Return
The AGENTS.md report block.
