# GD1-R3: let the player see the reward

Read `AGENTS.md` and `production/plans/GD1-experience-audit.md` (problem 3) first. Do not start a browser or a server.

## Why
Growth is the pillar of the game, and the moment the island changes is the payoff. Today the player misses that
moment in three places:
- **Builds.** The build button sits in the ledger, and the ledger covers the right third of the screen while the
  reveal plays.
- **Orders.** Sending an order changes only a number. No crane leaves, although the whole fiction is paper cranes.
- **Toasts.** Up to three toasts sit at `top:16px` on desktop, over the toolbar row.

Keep every fix small. Do not add new systems, new meshes or new materials.

## Read first
In `dao-coi-nuoc.html`:
- `Grow.reveal`, `finishReveal` and the per-frame reveal step (`this.rv`, `rvCrane`);
- the ledger: `#ledger`, how it opens and closes, and the close button `[aria-label="Đóng sổ của Mun"]`;
- `Orders.send`, `Crit.mail` and its flight in the `letter` activity (around `id=='letter'`);
- the toast object (`init()` with 3 nodes) and the `#toasts` CSS;
- `--toolbar-h`, which is set from the toolbar's bottom edge.

## 1. The ledger steps aside during a reveal
When a reveal starts **while the ledger is open**:
- Add a body class (for example `body.revealing`) that slides the ledger out to the right and fades it:
  `transform:translateX(calc(100% + 24px))`, `opacity:0`, a transition of about .35 s, and `pointer-events:none`.
- When the reveal finishes (`finishReveal`), or after 6 s at most, remove the class so the ledger slides back with
  the same content. Its scroll position must be kept.
- Any click on the ledger toggle, or Escape, cancels the step-aside right away.
- With `prefers-reduced-motion`, fade only, with no slide.
- On narrow screens (≤700 px), where the ledger is a bottom sheet, slide it down instead.
- Focus: if focus was inside the ledger, do not move it. It is fine for focus to stay on the build button while the
  ledger is hidden.
- When the reveal returns `false` (nobody is watching), do nothing.

## 2. A paper crane leaves when an order is sent
In `Orders.send`, after the order is paid:
- Launch one crane from Linh. Its start position is her hands, about `AG.y+1.3`.
- It rises and drifts away over about 3 s: up about 6 units and out about 10 units, away from the island centre in
  her facing direction. Use `fade()`, flap the wings like the reveal crane, then hide it.
- Create the mesh once, lazily, as a clone of `Crit.mail.g` (the reveal does the same with `rvCrane`).
- At most one crane flies at a time. A new send restarts it.
- Drive it from the existing frame step, with no allocations per frame.
- If the tab is hidden, or the user prefers reduced motion, skip the flight. The log line already exists.
- The ledger order row must refresh at once after the send: no stale row until the next refresh. Check that
  `updStore`, or the ledger render, is called.

## 3. Toasts do not cover the toolbar
- On desktop, place `#toasts` at `top:var(--toolbar-h,110px)` as the narrow layout already does. Check that this
  does not cover the night HUD (`#nightHud` lives inside `#toasts`).
- When the island levels up and a new pal arrives at the same moment, merge them into one toast:
  "Đảo lên cấp N — Bạn mới: X".
- Never show the same text twice at once.

## Must not break
- The V7 reveal, its glide, and `__dao` hooks that call `Grow.reveal`.
- `check-page`.
- Keyboard use of the ledger.
- The E4 reset box, which lives in `#menu`, not in the ledger.

## Test hooks
- `__dao.craneTest()` launches the order crane from Linh without paying anything. It returns `true` when the crane
  starts.
- `__dao.ledgerAside()` returns `document.body.classList.contains('revealing')`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report:
  - what you changed for each part;
  - the CSS used for the step-aside;
  - how the crane path is computed.
