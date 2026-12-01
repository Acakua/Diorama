# GD3: "two decisions a day", spells or depth? (orchestrator's view, written before reading Codex's)

## The problem in numbers
- An island day is `DAY_S` = 960 s: 16 real minutes at 1×, 2.7 minutes at 6×.
- The decisions come in two clusters a day (GD3-codex-1 C1, PT-GD2-R4):
  - the morning: orders, tasks and sales;
  - the moment a task finishes.
- At 1× that is one cluster about every 8 real minutes. The owner plays a few minutes at a time, so a session often
  meets zero or one cluster.
- Early, the clusters are thin as well: PT-GD3-R5c had 10 coins, a full wood store and nothing affordable. The
  missing step (sell 5 wood) was invisible.
- Late, the clusters are empty for the opposite reason: coins have nothing left to buy (C4).

## Spells that automate work
**For:**
- It fits the fantasy: Linh is a gifted witch.
- It is a natural late coin sink (C4).
- Check-in games do well when you come back to results.

**Against:**
- **It removes decisions instead of adding them.** C1 is about too few choices per minute. Automating the tasks the
  player assigns takes away the main verb Mun has. The game is "Mun manages, Linh works": automate the managing and
  Mun has less to do, not more.
- **The game already has it.** Several upgrades already work while nobody watches: `wood.morning`, `eggs.morning`,
  `potion.morning`, `stock.rate` (GROW.zones). They are shown as "Đảo đang giúp". A spell that automates would be a
  second name for the same thing.
- **It does nothing for the early game,** where the real gap is now (no build in 30 minutes): spells cost coins the
  player does not have.
- **It is a new system** in a game that already has orders, a market, a kitchen, building tiers, defense, goals,
  weather and seasons ("a better game, not a bigger game").

**The version that would be good:** spells as **active verbs**. A few spells Mun asks Linh to cast at the right
moment, once a day, each with a visible effect and a trade-off. For example:
- rain on the garden: the pumpkins grow faster, but there is no picnic today;
- a tail wind for the crane: the order arrives now instead of tomorrow;
- warm the hearth: Linh's mood rises, but it costs wood.

That adds a decision at a moment of the player's choosing, which is what a few-minute session needs. It is still a new
system, so it comes after the cheaper fixes below, and only if a playtest still shows empty sessions.

## Depth in what exists (cheapest first)
1. **Show the way to the missing coins.**
   - Decision it creates: sell or keep, right where the need is.
   - The change: a build card that says "Còn thiếu 5 xu" also says how to get them now (sell 5 wood: 5 xu), with
     the button there.
   - Cost: small.
   - It fixes the early drought without changing a single price.
2. **Offer orders as a choice.**
   - Decision it creates: which buyer to serve with limited stock, every morning.
   - The change: each morning the crane brings 2–3 offers, and Mun accepts some, instead of 1–2 orders that simply
     appear.
   - Cost: small to medium (`Orders.newDay`, the order card).
   - Risk: more text in the ledger.
3. **Something for Mun to do while Linh works.**
   - Decision it creates: a small choice with a small reward, now.
   - The change: short one-tap moments, for example a visitor at the dock, a lost hen, or a letter that needs an
     answer. Each one is a choice between two small rewards or a mood gain.
   - Cost: medium (the event system exists).
   - Risk: it becomes a chore if too frequent. Cap it at one or two a day.
4. **A late-game goal that uses the surplus.** C4 needs an end the player can see, for example an "island album" or a
   festival that takes many coins and changes the island visibly. That is content, so it comes later, after 1–3.

## Recommendation
- Do 1 now (it is a fix, not a feature). Then 2, then playtest a few-minute session again.
- Consider 3 next.
- Keep "học phép" as a **late-game active-verb** idea, not automation, and decide after that playtest.

## What would prove me wrong
- In the next playtest, sessions that meet no decision are rare after 1 and 2, while players still ask for less
  clicking: then automation is what they want.
- Or players love the passive "Đảo đang giúp" income more than the choices: then automation is the right lever.
