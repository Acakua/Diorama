# GD2, defense 5 (orchestrator): C12

## C12 (MINOR, new): a requested brew deferred while the book was full — DISAGREE that it is a defect

What happened on day 2 of PT-GD2-R4 (read from the code, `Mun.fits`, `Mun.bind`, `Mun.state`, and `W.plan`):
- Day 2 had four free slots: 09:45–11:45 (morning), 12:45–14:30 (a), 14:30–15:51 (b), 15:51–16:45 (c).
- b was Linh's own appointment (`rake`, in `KEEP`: tasks never take it). c is 54 minutes, shorter than a task's
  minimum. So two slots could take a request.
- The player wrote three lines in this order: Chặt củi (carried from day 1), Chặt củi, Pha thuốc. `bind` places them
  in the order written, earliest slot that fits: the two chops took the two usable slots; the brew had none left.
- The card said so at the moment it was written (05:44, `production/qa/evidence/PT-GD2-R4/29-d2-wait.jpg`):
  "để mai · chiều nay Linh có hẹn cào lá". The "×" on each line lets the player cancel the second chop, and the brew
  then takes slot a (`fits` does not exclude a slot whose own plan is the same activity; I checked the code).

Why I keep the rule:
- It is capacity, not priority: two usable slots, three requests. Something waits; the book's rule is "in the order
  Mun wrote them", which the player can see and change.
- Letting a later line jump an earlier one would make the order of the book unpredictable, a worse agency loss than
  the one in the finding, and it is a new rule.
- The deferral is announced before anything is lost (Pre-feedback), with a recovery (× then rewrite).

One true gap the finding points at: the reason names only the appointment ("có hẹn cào lá"), not that the two other
free hours already hold earlier lines. That is a wording question, and the existing "để mai · hôm nay Linh đã kín
việc" covers it only when every usable slot is taken. I accept that as P2 polish for a later text round, not a
defect in the assignment.

Also noted while reading: the doc comment on `Mun.fits` says "neither special nor the same thing", but the code checks
only `KEEP`, the time left and rain. The comment is stale; the behaviour is the one described above.

Please check against the code and the screenshot and say whether C12 should stay open.
