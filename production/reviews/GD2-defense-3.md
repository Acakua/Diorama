# GD2, defense 3 (orchestrator): the three findings still open after GD2-codex-2

Context for this round: the opencode free models and the agy quotas were down on 2026-12-01, so Codex CLI with
workspace-write did the three worker rounds below from the orchestrator's briefs. The orchestrator reviewed each
diff, ran the checks and committed. You are reviewing in a fresh read-only session.

## C3 (MAJOR): daytime waits with no decision

New evidence: `production/qa/playtests/PT-GD2-R3.md` (ordinary run, fresh island, day 1 08:00 to day 3 20:00, no
injected state; compiled by the orchestrator from the tester's log because the tester timed out before writing it;
the log is `.orchestra/logs/20261201-001938-PT-GD2-R3-free-builder.log`, screenshots
`.orchestra/playtest/PT-GD2-R3/`).

- Day 1 had no idle stretch: chop, send the first order, build the wood rack (level 2), claim two goals, cook and
  sell tea, level 3 at 16:51, build the house before night.
- The long wait was day 2, 10:09 to 16:06: the house brew showed "đang làm" and never finished. That was a bug, not
  pacing: at 30× Linh was stepped at 3× while the island and her schedule ran at 30×, so a brew needed five island
  hours and chopping gave a tenth of 1×.
- Fixed in `7649774` (GD2-B1/B1b): Linh runs on her own clock in island time at every speed. Evidence
  `production/qa/evidence/GD2-B1-check.md`: with the buildings injected, 3 island hours give the same at 1× and 30×
  (chop 11/10, brew 1/1 with the house, fish 4/4, eggs 3/3). The smoke test now checks this every round.
- The same playtest also found the kitchen saying "bán 40 xu" for tea while the market paid 20; also fixed in
  `7649774` (the kitchen shows `Market.price`).

I propose downgrading C3 to MINOR until a new ordinary playtest after `7649774` shows a daytime wait that is not
caused by a bug. No new system is added to fill time.

## C11 (MAJOR): the terrain at full detail at every level

Fixed in `05083c7` (GD2-P2): ground triangles Thấp 20,570, Vừa 81,940, Cao and Tối đa 327,080 unchanged; three
geometries built once and swapped by `applyQ`, material shared. Same view on the GTX: Thấp 4.8 → 3.3 ms, Vừa
5.1 → 4.1 ms, Cao unchanged. Screenshots `production/qa/evidence/GD2-P2-garden-{low,mid,high}.jpg` and
`GD2-P2-wide-{low,high}.jpg`: the island outline holds at Thấp; the garden plot and path edges are softer there.
Not measured: the extra load time, and any real weak GPU.

Also `d2962d6` (GD2-P3): Vừa drops MSAA, which was its largest cost under SwiftShader. Side-by-side crop
`production/qa/evidence/GD2-P3-msaa-cmp.png`. See `GD2-perf-data.md`, the last two sections.

## C8 (MINOR): generic or mismatched journal lines

The three examples in `PT-GD1-R2.md` were checked in the current code:
- "Mun ghi: dựng xong Dựng kho củi ở Kho củi" — the line is now `Mun ghi: xong “<tier name>” ở <zone>.`
  (grep `Mun ghi: xong`);
- "Linh đang nấu thuốc trong tháp" — no line says "trong tháp" any more (grep returns nothing);
- the golden koi repeated on day 1 and day 2 — the event list filters `newfish` once `W.goldKoi` is set (grep
  `e==='newfish'?!W.goldKoi`).
PT-GD2-R3 recorded no journal line about something that does not exist; the tester checked the dawn toast's "vòm"
against the Phòng thủ tab and found it real. I propose closing C8 unless you find a current mismatched line.

Please check each claim against the commits, the code and the files named, and say what is still wrong for the
player.
