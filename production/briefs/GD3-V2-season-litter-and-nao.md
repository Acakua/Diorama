# GD3-V2: autumn leaf litter only in autumn; Nao reads on dark grass

## Objective
Two visual consistency faults from `production/reviews/GD3-visual-notes.md` ("Open"):
1. **Leaf litter in every season.** The ground's vertex colours bake orange leaf litter under every deciduous tree:
   `C.litter`/`C.litter2` in the ground colour function (grep `out.lerp(n2>.5?C.litter:C.litter2,.75)`, near
   `const C={moss:`). So spring, summer and winter meadows show orange blotches. Autumn already has its own leaf
   litter: an InstancedMesh that is visible only in autumn (grep `this.litter.visible=si==2`).
2. **Nao, the cat, is a black hole.** Its fur is `#17141f` (grep `const fur=std('#17141f'`). On dark grass and at
   night it reads as a hole in the picture. The art bible §5 suggests charcoal around `#231f2e`.

## Where to work
You work in the git worktree `C:\Users\Admin\Desktop\diorama-f1` (branch `gd3-v2`), **not** in
`C:\Users\Admin\Desktop\diorama`: a tester is playing the main copy. Edit only
`C:\Users\Admin\Desktop\diorama-f1\dao-coi-nuoc.html`. Use your apply_patch tool for every edit. Never use PowerShell
string replacement: it mangles Vietnamese.

## Read first
- `AGENTS.md`.
- `design/art-bible.md`: §2 (palette) and §5 (characters). Grep the headings and read those ranges only.

## Spec
1. **Ground under trees.**
   - Replace the baked orange litter with a subtle, season-neutral forest floor: a darker, slightly warmer
     moss/humus tone, in the same noisy pattern under the same trees.
   - It must not read as orange or as leaves in spring, summer or winter.
   - The autumn InstancedMesh litter stays exactly as it is, so autumn still has its orange leaves.
   - Do not change grass, paths or any other ground colour.
2. **Nao's fur.**
   - Lift the fur to a charcoal close to `#231f2e`, with a hint of violet.
   - Optionally give it a very faint warm rim or sheen, so the silhouette separates from dark grass at night.
   - It must still read as a black cat by day. Leave the eyes and the pink nose as they are.

## How to see your work
Start your own browser (this run is yours):
- `PT_WEB=8766 PT_PORT=9356 node tools/orchestra/playtest.mjs start v2 --fresh`, run from `C:\Users\Admin\Desktop\diorama-f1`.
  Port 8766 already serves that worktree.
- Set the season by clicking `#wSea [data-s="N"]` (0 spring, 1 summer, 2 autumn, 3 winter). Set the hour with
  `__dao.setHour(h)`, then `__dao.settle(3)`. Close the ledger before each shot.
- To see the ground under trees, use `__dao.viewTest('house')` or `__dao.viewTest('wood')`.
- To find Nao, use `__dao.viewTest('yard')`.
- Take screenshots with `node tools/orchestra/playtest.mjs look <label>` (always with `PT_PORT=9356`), and open them.
- Stop your browser at the end: `PT_PORT=9356 node tools/orchestra/playtest.mjs stop`.

Take these shots, before and after the change:
- the ground under the trees in spring and in autumn at 10:00;
- Nao by day (10:00);
- Nao at night (22:00).

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`, run in the worktree, prints "0 failed".
- The before and after shot paths are listed, one line each.
- `git diff --stat` is pasted. Do not commit.

## Return
The AGENTS.md report block.
