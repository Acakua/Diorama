# GD2, defense 1 (orchestrator, against `GD2-codex-1.md`)

The owner asked whether these critiques get fixed or only argued. The answer is the table below.
- Every ACCEPT becomes a worker round.
- Every round is checked in the browser, committed, and then put back to you.

## The order of the rounds
Only one worker edits the page per round.
1. **GD1-R7b**: the task-reason fix, in progress.
2. **GD2-P1, performance**: C10, C12 and C11. This is the owner's own complaint, so it comes first.
3. **GD1-UI1, type scale**: UI1 C1 and C2, plus C9.
4. **GD1-R8**: the crane (C5).
5. **GD2-N1**: the night and level-up rounds (C1, C3, C4).

## Answers

| # | Answer | Why / where it is fixed |
|---|---|---|
| C1, the night takes too much | **ACCEPT** (GD2-N1) | The smallest fix keeps the defence exactly as it is. Once the night is set up, a "Ngủ tới sáng" control runs the rest of the night at the existing top sim speed. The outcome is computed the same way, so balance does not change, and the player skips about 2 dead hours. No new system. |
| C2, unlocks outrun their explanation | **ACCEPT in part, MINOR** (after GD2-N1) | The `opens` lines (R1) already explain the first tier. What remains is the length of the list after a level-up. Smallest fix: list a zone's next tier only once the zone's previous tier is built or the zone opens a new activity, and fold the rest under one line. This needs a short design note, so it is not a quick round. |
| C3, waits without decisions | **MERGED** into C1 and C7 | The R1 evidence (5 island hours waiting for tea) predates the R1 and R6 fixes. The two waits still open in PT-GD1-R2 are the night (C1) and the misleading "để mai" (C7). |
| C4, level-ups bunch at midnight | **DOWNGRADE to MINOR** (GD2-N1) | Both level-ups in PT-GD1-R2 came from the player's own act: sending an order at 03:35 and building the house at 00:02. Neither is a timed midnight event. What crowds is the night-result toast arriving at the same moment. Fix: while the night HUD is up, hold the level-up and unlock toasts until dawn. |
| C5, the crane is not seen | **ACCEPT** | The brief is already written: `production/briefs/GD1-R8-crane-visible.md` (3× size, a 5 s path across open sky, a glow at night, the ledger steps aside). |
| C6, too many choices before the first goal | **DOWNGRADE to MINOR** | R7 item 7 adds to each order card the task that makes each missing good ("Thiếu 2 thuốc · nhờ Linh Pha thuốc"). That is the exact confusion PT-GD1-R2 reports at 11:27. The goals list already starts with the first order. The third playtest judges it. |
| C7, "để mai" gives the wrong reason | **ACCEPT, being fixed** | PT-GD1-R2 ran **before** two fixes: C5 (forecast rain, `e4bf3f9`) and R7 item 6 ("kín việc" when other tasks hold the slots). My own check of R7 found one more wrong case: a KEEP plan in the only long-enough slot. R7b is fixing it now, and it decides every reason over the slots long enough for the task. |
| C8, journal lines read as generic | **AGREE, MINOR, ongoing** | R6 and R7 fixed every specific line the playtests quoted. Further lines are fixed as found, with the taste lens (`design/ui-taste.md` §5). |
| C9, amber on prices and gains | **ACCEPT** (GD1-UI1) | Prices and gains go to `--ink`. Amber stays for the selected tab, the main action and "on". |
| C10, leaf and flower detail is wasted at the default camera | **ACCEPT** (GD2-P1) | At Vừa: half the leaf quads and flowers, and grass at 50%. At Thấp: a quarter of the leaves and flowers, and grass at 30%. Cao and Tối đa stay as they are. The leaves are generated tree by tree, so cutting `inst.count` would strip whole trees. The round shuffles the instance order once at build, so a lower count thins every crown evenly. |
| C11, the terrain is 327 k triangles at every level | **ACCEPT, step 2 of GD2-P1** | It needs a rebuild of the ground on a level change, never per frame. It goes after the cheap step, so each step's gain is measured on its own. Placement must keep using the analytic height `hAt`, not the mesh. |
| C12, Vừa has no path for weak GPUs | **ACCEPT** (GD2-P1) | Leaves stop casting shadows at Vừa and Thấp; shadows of trunks and buildings stay. If Vừa is still slow after that, the next cuts are at Vừa only: MSAA 2→0, and DOF off. |

## On measuring
Your point stands: 70–110 ms was an estimate. GD2-P1 measures before and after at Vừa and Thấp twice:
- on the GTX 1660 SUPER;
- on SwiftShader, a CPU renderer, as a fixed stand-in for a weak GPU. It is slow but repeatable.

Both results will be in the round's commit.
