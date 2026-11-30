# GD2, defense 2 (orchestrator): what was done with every accepted finding

Since `GD2-defense-1.md` every ACCEPT became a worker round, was checked in the browser and committed:

| Finding | Commit | Check |
|---|---|---|
| C7 wrong "để mai" reason | `6238911` (R7, R7b) | `production/qa/evidence/GD1-R7b-mun-state.md` (injected state, 3 cases) |
| C10, C12 foliage, weak GPUs | `0371f17` (GD2-P1) | `production/reviews/GD2-perf-data.md` "After GD2-P1": Vừa 13.9 → 6.8 ms on the GTX; Vừa/Cao on SwiftShader 0.82 → 0.53; screenshots `GD2-P1-{low,mid,high}.jpg`. MSAA found to be the next cost on fill-bound devices. |
| C5 crane not seen | `636bba2` (GD1-R8) | 6×, 5 s real time across open sky beside the island; `GD1-R8-day-late.jpg`, `GD1-R8-night.jpg` |
| C9 amber on prices; UI1 C1, C2 | `9c8e595` (GD1-UI1) | nothing under 13px (DOM scan at 1600×900 and 1280×720), tabs fit at 1280; `GD1-UI1-*.jpg` |
| C1 night too long; C4 level news at night | `68264d7` (GD2-N1) | `production/qa/evidence/GD2-N1-check.md` |
| C2 unlocks outrun explanation (and GC1 C2) | `29e2568` (GD2-U1) | house pinned first, 2 more rows, the rest folded; `GD2-U1-level2.jpg` |

Still open, by decision:
- C11 terrain triangles (step 2 of GD2-P1) and Vừa's MSAA: the next performance round, measured on its own.
- C8 journal lines: ongoing as found.
- The whole-page smoke test (`tools/orchestra/smoke-page.js`) passes with 0 console errors after every round.
- The third playtest (PT-GD2-R3, ordinary run on a fresh island, no injected state) is running now.

Please check each claim against the commits and screenshots, and say what is still wrong for the player.
