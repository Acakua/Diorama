# GD1-R2: Linh notices what was built for her

Read `AGENTS.md` and `production/plans/GD1-experience-audit.md` (problem 4, and Linh's behaviours 1 and 2) first. Do
not start a browser or a server.

## Why
Today a new structure appears in its reveal and Linh carries on with her schedule as if nothing happened. The bond
with her comes from seeing her care about what the player built. We want **one small, convincing reaction per build**,
reusable for every zone. We do not want a new AI system.

## Read first
In `dao-coi-nuoc.html`:
- `Grow.build` and `Grow.onBuild`, `Grow.reveal`/`finishReveal`, and `REVEAL_OFF`.
- `schedule()`, `fitAct`, `ACT`, `plan()`, `stepAgent`, `stepActs`, `DRY` and `KEEP`.
- `Mun.step` and tasks (a task in its slot must win over the visit).
- `nearestNode`, `route`, `N`, `groundAt`, `GROW.zones[z].at`.
- The poses (`cast`, `playPose`, `reachPose`, `kneelPose`, …), `moodAdd`, `logJ` and `note`.
- The save (`saveW`/`loadW`: unknown fields must survive).

## 1. The visit
- **Recording a build.** On any build (any zone, any tier), record `W.visit={z, t, d:W.day}`. A later build replaces an
  earlier one that is not yet visited.
- **When she goes.** At the next moment when all of these hold, `schedule()` returns `'admire'` instead of the planned
  activity:
  - island hour 6.5–20.5;
  - no task is in its slot;
  - not raining;
  - she is not eating, sleeping or in `KEEP`.
  
  She goes at most once per build.
- **Expiry.** If the visit cannot happen by the end of the next day, drop it silently.
- **`ACT.admire`:**
  - **Where:** the node nearest to the structure's front, which is the zone `at` moved by `REVEAL_OFF` toward the
    usual camera side, or the site point. She stands about 1.2 from that point and faces it. Use a node or an `at()`
    on a reachable spot, so she walks there along the graph.
  - **Dwell:** about 40 island seconds. Reuse the `dwell` mechanism the other spot activities use.
  - **Pose:** first a short look-up with her hands together or a small cast toward the structure (reuse `cast(t,…)`),
    then `playPose`, or a pleased small bounce if one exists.
  - **Magic:** spend at most 12 sparkles from `Magic.emit` toward the structure. No new meshes or materials.
  - **At the end:**
    - one journal line in her voice, specific to the zone and tier (see the table below);
    - `moodAdd(.3)`;
    - clear `W.visit`;
    - `saveW()`.
- **Texts:**
  - Write them per zone for tier 1, plus one generic line per zone for higher tiers.
  - The voice is a clumsy, warm witch, first-person feelings described in the third person, like the existing journal.
  - Each line is one sentence and must be specific to the structure. Examples:
    - house 1: "Linh chạm tay vào khung cửa mới, rồi chạy vào chạy ra ba lần chỉ để nghe tiếng bản lề kêu."
    - coop 1: "Linh ngồi xổm trước chuồng gà mới, đặt tên cho từng con — con nào cũng tên là Trứng."
    - dock 1: "Linh nhảy thử lên cầu tàu, ván kêu cót két; cô reo lên rồi suýt rơi tõm xuống ao."
    - garden 1: "Linh vùi tay xuống luống đất mới, hít một hơi thật sâu: mùi đất ẩm, mùi bí sắp mọc."
  - Write the rest in the same spirit: wheel, wood, bridge, paths, mill, yard, meadow, stones and deep.
  - The higher-tier line per zone can be generic for that zone, for example "Linh đi một vòng quanh cối nước, gật gù
    như thể chính cô đã dựng nó.".

## 2. Moving into the house (house tier 1 only)
When she first sleeps in the house after it is built (`sleep` at house tier ≥ 1, while `W.movedIn` is not set):
- Log "Đêm đầu tiên trong nhà mới: Linh treo mũ lên cái đinh cạnh cửa, kéo chăn tới tận mũi và cười một mình trong bóng
  tối.".
- `moodAdd(.4)`, then set `W.movedIn=1`.
- An old save that already has house tier ≥ 1 must get `W.movedIn=1` on load, so it never logs this line.

## Must not break
- Tasks keep their slots and their yields, as `Mun.step` does today.
- `__dao.audit()` and `auditAt(0)`/`auditAt(9)`: no NaN, and maxWalk does not grow by more than 10 s.
- `fitAct` still applies. `admire` itself needs no mapping, but make sure its node is reachable at house tier 0 too.
- No allocations in the frame loop.
- Unknown save fields survive `loadW`. Clamp `W.visit` on load: the zone must be known, `t` an int, `d` an int.

## Test hook
`__dao.admireTest(z)` sets `W.visit` for zone z at its current tier and returns the planned activity id that
`schedule(hour,false)` gives now (it should be `admire` when allowed).

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints `0 failed`.
- `git diff --stat` shows only `dao-coi-nuoc.html`.
- Report:
  - the texts per zone;
  - how the spot is chosen;
  - the audit results.
