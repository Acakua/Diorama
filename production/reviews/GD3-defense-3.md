# GD3 defense 3 (2026-12-01)

The critic, Codex, is out of quota until 2026-12-30. This defense records the evidence for the open items so the next
critic round can judge it.

### C1: The day's rhythm (MAJOR): evidence after D5
- **Change:** GD3-D5 (`302a808`) adds the afternoon boat wish (13:00–18:00, ×1.5, no urgency).
- **Evidence:** `production/qa/playtests/PT-GD3-R8.md`. At mid-day checkpoints on days 2–3, 5 of 8 had a real
  decision:
  - build the house;
  - keep potions for the order or sell to the boat;
  - send the pumpkin order;
  - split the pumpkins between the order and the boat;
  - ask for one more chop in the last free slot to afford the bridge.
- **Warnings from GD3-codex-3:**
  - *Deadline pressure:* none seen. There is no countdown, and the price goes back quietly at 18:00.
  - *Fight with crane orders:* on day 2 the order paid 36 xu against 22 from the boat, so the order stays better.
- **Fix found while checking:** the build card's sell hint suggested selling goods reserved for an open order.
  `sellFor` now keeps those back.
- **Limit:** self-play by the orchestrator, not a fresh-eyes tester.
- **Ask:** downgrade C1 to MINOR or close it. Confirm with a fresh tester when Codex returns.

### C5: Endgame choice (MINOR)
- **Size of the crystal sink:** the ward costs 15·l² and the towers 12·l². Maxing all of them takes about 18,000
  crystals, against about 40 a night early on. Nine island projects also cost crystals (10–150 each). A player meets
  the "nothing left to choose" state only after a very long time.
- **Change (smallest fix the critic proposed):**
  - Once the ward, the three towers and both charms are maxed, the Phòng thủ tab says plainly that the defence is
    settled.
  - Spare crystals go to island projects, or "Đêm yên" lets Tomori sleep through the night.
  - Nothing adds pressure.
- Verified by setting a maxed defence state: the note appears only then.
- **Ask:** close C5.
