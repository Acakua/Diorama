# GD2-P3: Vừa drops MSAA

## Objective
`production/reviews/GD2-perf-data.md` (After GD2-P1): under SwiftShader, Vừa costs 7.0–7.6 s per frame as is and
4.1 s with MSAA off; nothing else at Vừa comes close. The orchestrator's side-by-side at 1600×900
(`production/qa/evidence/GD2-P3-msaa-cmp.png`, left ×2, right off, fence and grass crop scaled 3×): grass blades
are sharper without MSAA, the fence ropes show a faint stair step. Decision: Vừa runs without MSAA. Cao and Tối đa
keep theirs.

## Files you may change
`dao-coi-nuoc.html`: the `mid` entry of `QUAL` only.

## Spec
In `QUAL.mid`, `msaa:2` becomes `msaa:0`. Nothing else.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- `git diff` shows one changed line.

## Return
The AGENTS.md report block.
