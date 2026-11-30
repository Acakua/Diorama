# GD2-T2: the "để mai" reason names the earlier lines when they hold the free hours

## Objective
Codex GD2 C12 (`production/reviews/GD2-codex-5.md`, MINOR, wording only). PT-GD2-R4 day 2: two "Chặt củi" lines took
the two usable slots; the third line, "Pha thuốc", was told "để mai · chiều nay Linh có hẹn cào lá". The appointment
is true but it is not what the player can change; the earlier lines are (each has a "×").

When this is done, `Mun.state(t)` says "để mai · giờ rảnh đã có việc ghi trước" when at least one usable slot is
held by another open task and every usable slot still free is one of Linh's appointments. The appointment wording
stays for the case where no usable slot is held by another task.

## Read first
- AGENTS.md.
- In `dao-coi-nuoc.html`: `Mun.state` (grep `state(t){const k=TASK`), `Mun.when`, `Mun.fits` and its doc comment.

## Files you may change
`dao-coi-nuoc.html`: `Mun.state` (the reason branch only) and the doc comment above `Mun.fits`.

## Spec
1. In `Mun.state`, where it computes `freeUsable` and returns the appointment reason, return
   `'để mai · giờ rảnh đã có việc ghi trước'` instead when `usable.some(s=>taken.has(s[0]))`; otherwise keep the
   appointment reason as it is. Leave every other branch and its order unchanged.
2. The doc comment on `Mun.fits` says "her own plan for it is neither special nor the same thing"; the code only
   checks `KEEP`. Change the comment to "her own plan for it is not one of her appointments (KEEP)". No code change.

## Constraints
- No change to binding, slots, or any other text.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `git diff --stat` shows 2 changed lines or close to it (paste it).

## Return
The AGENTS.md report block.
