# E — Đảo trống: a new game starts from an empty island

User decision, 2026-11-29: a new game starts from nothing, and the player builds each structure one by one.
Until now, tier 0 was a run-down but complete island.

## Design
- **Day 1 (every zone at tier 0):**
  - Ground, grass, trees, the stream and the fallen log over it.
  - Nature zones keep their tier-0 look: `stones` (the old stone circle), `deep` (the island's underside) and `meadow`.
  - Linh lives in a small **camp**: a tent, a campfire and a cauldron. She sleeps in the tent, brews and cooks at the
    cauldron, and chops on the tree stump.
- **Building sites:** every structure zone at tier 0 shows an empty site: stakes, string and a small stack of planks.
  Structure zones: `house`, `wheel`, `garden`, `wood`, `coop`, `dock`, `mill`, `bridge`, `yard`, `paths`.
- **Tier 1 is "build":**
  - It uses today's tier-1 art and is renamed from "repair" to "build" (for example "Vá mái" becomes "Dựng nhà gỗ").
  - Its cost rises a little.
  - Later tiers are unchanged, so the project count and the V7 reveal stay as they are.
  - Today's run-down tier-0 art is removed.
- **Opening order:**
  - Level 1: house, wood, garden.
  - Level 2: coop, dock, wheel.
  - Level 3: bridge, yard, paths.
  - Level 4: mill.
- **Activities hidden until their structure is built:**
  - The coop gives eggs, the dock gives fish, and the garden gives the harvest.
  - The inside view needs the house.
  - The brewing spot moves from the house tower to the camp cauldron until the house is built.
- **Moving in:** when the house is built, Linh moves in and the camp packs away.
- **Reset:** the settings get a "Chơi lại từ đầu" button. It needs two confirmations and clears the local save and the
  cloud save.
- **Old saves:** they keep their tiers. A zone an old save left at tier 0 now shows an empty site.

## Rounds
One worker edits `dao-coi-nuoc.html` per round.

| Round | Brief | Scope |
|---|---|---|
| E1 | `production/briefs/E1-empty-sites.md` | Structures show only from tier 1. Building sites at tier 0. Ruin art removed. |
| E2 | `production/briefs/E2-camp.md` | Camp art, plus Linh's walk graph and day at the camp while `house` is at tier 0. Moving in. |
| E3 | `production/briefs/E3-gating-economy.md` | Activity gating, tier renames, costs and levels, a start that still earns on day 1. |
| E4 | `production/briefs/E4-reset.md` | "Chơi lại từ đầu", local and cloud. |
| E5 | — | The orchestrator plays a fresh game for a few days, then commits and republishes. |
