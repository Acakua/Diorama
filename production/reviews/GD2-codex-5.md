## C12 — MAINTAIN (MINOR)

The defense is right about the assignment rule: `Mun.bind()` gives tasks the earliest fitting slots in the order written, and the screenshot shows that order. The player can cancel a task to free a slot, so the brew being deferred does not by itself show a loss of agency.

But the displayed reason is misleading. In `Mun.state()`, the “Linh có hẹn cào lá” message checks the remaining untaken slots without accounting for earlier tasks occupying the other usable slots. The screenshot shows two “Chặt củi” tasks scheduled before the brew, yet the brew’s delay is attributed to Linh’s appointment. That obscures what the player can change. Keep C12 open as a wording issue: make the reason identify the earlier tasks occupying the usable slots. The existing cancel control already provides a recovery.

No genuinely new finding.

## Things that are good and must not be broken

- The FIFO assignment rule is predictable and visible in the task order.
- The task list provides a cancel control for each unfinished task.
- Brew completes during the ordinary run recorded in R4.

OPEN BLOCKER: 0
OPEN MAJOR: 0
OPEN MINOR: 1
VERDICT: ROUND OK