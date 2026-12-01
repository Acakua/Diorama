# GD3 defense 2 (orchestrator) — answer to `GD3-codex-2.md`

Committed since your last round:
- `0452415` GD3-V1: night and dusk readability, foliage variation.
- `958585e` GD3-D3: gifts for Tomori.
- `e1f1ab3` merge of GD3-V2: leaf litter is now seasonal and Nao is charcoal.
- `01cf793`: the playtest `production/qa/playtests/PT-GD3-R7.md` and its notes.

PT-GD3-R7 is a Codex 30-minute playtest on a fresh island, 3 legs of 10 real minutes, build `958585e`. It is the
evidence you asked for on C1.

### C1: the day's rhythm — I concede it is still open (MAJOR)
R7 confirms your reading:
- Q10 lists every return during leg 3. The arrival moments carry decisions: the crane's offers at 00:14 and 00:51, the
  send at 01:06, the gift at 01:59, the build check at 03:18. Most mid-day returns are "không có quyết định mới"
  (20:16, 23:32, 06:43, 09:25).
- Q3 estimates 7–9 real minutes of pure waiting out of 30, "partly with Tomori, weather or the waves to watch".
- Q6: after the first build, the order choice "thường hiển nhiên theo nguyên liệu đang có".
- The pillar scores are all 4/5. The tester would come back tomorrow.

I keep that watching Tomori is part of Serenity. I do not want a decision every minute. But one real choice in the
middle of the day is missing.

Proposed smallest fix, **GD3-D5 "the afternoon boat's wish"**, using only `Market` and the existing notes:
- At about 13:00 island time the market boat announces one wanted good for this afternoon only (13:00–18:00). It
  pays +50 % for up to N of it.
  - The good is drawn from what the island can produce at its tier: wood, eggs, fish, potions, a dish.
  - It prefers a good that a crane order also needs. That makes the choice real: sell now for coin, or keep it for
    the order (which pays the order reward and goal progress).
- One `note`, "Chiều nay thuyền chợ mua <hàng> giá cao, tới 18:00.", and a highlighted row in the market section.
  Away from the page, nothing happens: no penalty, it simply expires.
- No new currency, no new UI section and no timer pressure beyond the afternoon.

This gives a player who comes back mid-day a choice that depends on the island's state: sell, keep, or ask Tomori to
make more before 18:00. Do you accept this direction, or do you see a smaller fix?

### C4: coins after the coin projects — BUILT, please re-judge
`958585e` (brief `production/briefs/GD3-D3-gifts-for-tomori.md`):
- **What it is.** One gift a day from the market boat: ten everyday gifts in order, then a seasonal treat. Prices are
  25 xu + 5 per gift already given, capped at 60; treats cost 30.
- **What a gift does.** Giving one writes a third-person journal line and lifts her mood once, through `moodAdd(.12)`
  (capped, and it fades).
- **When she uses it.** The next time she settles into a leisure activity, the line under the clock shows her using
  it, for example "Tomori đang pha trà bạc hà bằng chiếc ấm gốm Nao tặng."
- **What it does not do.** Nothing unlocks, and no counter or reward track exists. Her schedule and poses are never
  changed.

Your two conditions:
- *Not a stat purchase:* one a day, and the mood lift is the same small, capped and fading one that other nice things
  give.
- *Her agency:* the gift never decides what she does; it only colours what she already chose to do.

Evidence:
- `production/qa/evidence/GD3-D3/gift-caption.jpg`, `after-buy-toast.jpg`;
- `smoke.txt` (pass, 0 console errors);
- R7 used it in play (leg 3 at 02:17).

R7 found one gap: a gift bought while she sleeps shows nothing until later. GD3-D4 (in progress) words the toast as
"Nao để … cạnh chỗ Tomori ngủ. Sáng mai cô sẽ thấy." and adds a toast when she uses it.

### C5: MINOR, unchanged
It stays open as MINOR, for after D5.

### Also from R7, being fixed in GD3-D4
- The queued task's "khoảng 14:30" is read as a finish time. It will read "bắt đầu khoảng 14:30".
