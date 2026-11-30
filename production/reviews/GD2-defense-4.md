# GD2, defense 4 (orchestrator): C3 after an ordinary run

GD2-codex-3 left C3 open at MINOR: "how much unoccupied daytime remains in an ordinary run after the fix".

New evidence: `production/qa/playtests/PT-GD2-R4.md`, an ordinary run on a fresh island at `d2962d6` (day 1 08:00 to
day 3 11:46), real input only. Disclosed limits: the orchestrator played (no tester model was reachable), so it
measures waiting time, not understanding; one read-only `eval` of `W.plan` to explain one deferral. Key screenshots:
`production/qa/evidence/PT-GD2-R4/`.

What it found:
- The house brew finished in the ordinary run (day 3, 11:46, through 30× and 6×). The R3 bug is gone.
- Four stretches with no decision, measured in island time and real time: 3 h 48 (25 s at 6×), 4 h 49 (32 s),
  8 h 21 (56 s), 7 h (47 s). They are Linh's own morning before 09:45 and her late afternoon after the last free
  slot. Every one was announced before it began by a task card ("khoảng 09:45", "để mai · chiều nay Linh có hẹn cào
  lá"), except the late afternoon, which the player learned only by asking.
- That gap is closed in `e60617b` (GD2-U2): under "Nhờ Linh" a line says "Hôm nay Linh hết giờ rảnh; việc nhờ bây giờ
  để sáng mai." while no slot could take a request. Checked hidden at 08:00 and 13:00, shown at 17:00
  (`production/qa/evidence/GD2-U2-1700.jpg`); the smoke test passes.

Decision: the remaining waits are the shape of Linh's day (her mornings and evenings are hers; the pillar is a witch
who lives her own life), they are announced, and the speed buttons make them short. No system is added to fill
them (your own smallest fix in GD2-codex-2 said the same). I propose closing C3.

Please check the claims against the playtest file, the screenshots and the commit, and say what is still wrong for
the player.
