# Game craft: the lessons every agent works by

Distilled from the game-kit skills (`~/.game-kit/repos.lock`). These are lessons, not rules of a
particular game: a project's own pillars, art bible and decisions come first. Every section names the
skill that holds the full method, so a reviewer can load it when the question is worth it.

## 0. Which lens answers which question

| Question | Skill (full method) |
|---|---|
| Is the game understandable without explanation? Where do players get stuck? | `intuitive-game-design` (intuition audit, CARD/ORID playtest) |
| Is it fun, and the right kind of fun for this game? | `fun-review`, `appeal-engagement-review` |
| Why does this mechanic work or fail? | `game-design-analysis` (MDA, core loop, flow, at least 2 cross-domain theories) |
| Is the core loop sound? Do the parts interact? | `mechanics-review`, `feedback-loop-review` |
| Resources, prices, sinks | `economy-review`, `balance-review` |
| Chance and luck | `randomness-review` |
| Teaching, first minutes, hints | `tutorial-review` |
| Two promises that cannot both hold | `cursed-problems` |
| Too much to build? What to cut? | `scope-review`, `idea-validation` |
| Look, sound and type as one identity | `polish-review`, `design-taste-frontend` (web UI only), `awesome-design-md` (DESIGN.md format) |
| Places, routes, discovery | `level-design-review`, `open-world-game-development` |
| How to test, and what counts as proof | `evidence-led-game-development`, `playtest-plan`, `playtesting-strategy` |
| Finding the fun in a new idea | `design-discovery` |
| A demo video or trailer | `automated-game-demo-video` |

A review names its lens. "It feels off" is not a finding; "Pre-feedback missing: the rain arrives with
no forecast the player can see" is.

## 1. Start from the player, not the feature

- The user writes the game description. Keep their words verbatim; label your own recommendations as yours.
  A new game or a change of direction gets a written plan the user approves before any build.
- Pillars are feelings ("calm belonging", "predatory tension"), not forms ("3D", "farming sim").
  A pillar must be able to say no to a feature.
- Name the hardest uncertain mechanism and a counterexample that would make a weak demo look good.
  Prove that mechanism in the smallest playable slice before adding content around it.
- "One more go": add content only once players resist stopping. Content feels like progress; it is not
  proof the loop works.
- Cut past comfort. If nothing you cut had to come back, you did not cut enough. A constraint is a
  blueprint: ask what game it wants you to make.

## 2. Intuition: the player should not need the manual

- **First 30 seconds**: something moves, one action is obviously possible, the first result arrives fast.
- **Affordance gap**: when something looks possible but is not (or the reverse), fix it in this order:
  change the real thing; add a signifier (shape, light, motion, sound); add text last. Text is the
  admission that the first two failed.
- **At most 4 new things at once.** Split anything larger across time.
- **Three-layer feedback** for every action and every event:
  - **Pre** warns before it happens (a forecast, a wind-up, a shadow);
  - **Immediate** answers the input within 100 ms, whether or not it succeeded;
  - **Post** shows the result and the growth.
- **Failure must be readable**: the player sees the cause and knows the next move.
- **Intuition audit** (`intuitive-game-design/workflows/intuition-audit.md`): score 10 items 0/1/2:
  1. first 30 s; 2. false affordances; 3. new things at once; 4. natural mapping; 5. Pre; 6. Immediate;
  7. Post; 8. tight coupling and depth of choice; 9. dependence on explanation; 10. failure readability.
  - Give a reason for every point. Score only what you could observe; when items cannot be assessed,
    write "n of m assessed, x/20 scaled" and what would assess the rest.
  - Find the one or two root causes behind the low items (1+9 low usually means 4 is the cause;
    5+10 means 5; 2+6 together destroy trust, so fix them first).
  - **Priority by consequence, not frequency**: P0 breaks trust or makes players quit (false affordance,
    dead input, unannounced loss, no first move); P1 hurts but stays playable; P2 is polish.
  - Every audit ends with **what already works and must not be touched**.

## 3. Calm games still need tension

A game without failure keeps players through other tensions: anticipation (something is growing, someone
is coming), an understanding gap that closes in 20 to 60 seconds, small surprises, and a collection or a
place that visibly fills in. **Peak-End**: players remember the best moment and the last one; give each
session a peak and a soft ending, not a fade into nothing.

## 4. Systems

- **Feedback loops**: a positive loop is fine when each cycle asks a new decision; identical cycles are
  grind. A dampener that closes a door feels like punishment, one that opens another door feels like
  opportunity. Make catch-up visible. Two loops rewarding opposite behaviour confuse players.
- **Economy**: taps, inventories, converters, drains, traders. Fewer currencies spent on more things make
  harder, more interesting choices. Flow rate shapes behaviour more than the resource does. Pacing check:
  `tap output × actions per session / converter cost = sessions to the next milestone`.
- **Randomness**: luck before the decision (input randomness) creates choices; luck after it (output
  randomness) creates "that was unfair" unless the odds were shown first.
- **Cursed problems**: when two promises conflict at the core, stop searching for a solution. Choose a
  workaround (barrier, gate, carrot, or a s'more that makes the clash itself enjoyable) and name what it
  sacrifices.

## 5. A world that holds together

- Near and far simulation may differ in detail but keep the same facts. Leaving and returning must not
  duplicate rewards, reset stock, resurrect what was removed or erase a consequence in progress.
- **Causally legible events**: each event names its subject, its cause and its committed outcome.
  Quests and achievements observe results; they do not mint them.
- Every consequential state has a recovery path (reroute, repair, retry, replace), unless permanent loss
  is the intent. No objective may stay open after its only subject is gone.
- Text never names a place, item or person that does not exist yet in this save.
- A discovery changes what the player can infer or choose, not only a counter.

## 6. Teaching

- Teach by criticality, not complexity: a simple, invisible, critical rule needs teaching; a complex,
  optional, discoverable one does not. Only deviations from the genre contract need teaching.
- Teach just before the rule matters. Under-explaining is the default failure: the designer's sense of
  "obvious" is the least reliable data in the room.
- Explicit systems (fixed inputs, fixed outputs) are taught; implicit ones (rules that combine) are discovered.

## 7. Analysis that holds up

For a design analysis use `game-design-analysis`: pick 2 or 3 frameworks and say why (MDA and its 8
aesthetics, core loop, flow, SDT, game feel, clockwork); apply at least 2 cross-domain theories (Gestalt,
cognitive load, Peak-End, risk-reward, visual hierarchy); run the checklist and mark items N/A with a
reason rather than skipping them; end with strengths, risks and improvements, and the failure modes.
Explain why a design works, not only what it does.

## 8. Look and feel

- Consistency beats quality: rules applied everywhere read as higher quality than mixed fidelity.
- Visual and audio direction are one job with two tools; derive both from the same theme.
- A scene has three layers: a foreground frame, the play space, and a background that can be cheap
  (baked, flat, low-detail). Detail goes where the player looks and acts.
- 4 to 6 main colours. A colour carries meaning (on, act, danger), not decoration.
- UI: one type system, readable sizes, motion only on transform and opacity, no bounce. Web-page kits
  (taste-skill) teach discipline, not layout: a game is not a landing page.

## 9. Performance on the player's device

- Set a budget for the weakest supported device before adding detail (as a reference point, a mobile
  web scene runs at about 30k to 100k triangles and 50 to 150 draw calls, with no real-time shadows).
- Each quality level must cut the real cost; a "medium" level that only trims grass is a label, not a level.
- Degrade in this order: translucent and alpha-tested planes (leaves, grass, particles) and their shadows,
  then ambient occlusion and screen effects, then resolution, then particle counts; polygons of the main
  silhouette last. Thin evenly (shuffle instances) so nothing loses its shape.
- Measure: warm up first, average 5 s windows, run 3 minutes or more, and test on the weakest device or
  a stand-in (a software renderer for a weak GPU). One number from a fast machine proves nothing for a slow one.

## 10. Evidence

- Use the smallest proof that settles the claim:
  1. rules tested directly (with a known-wrong counterexample);
  2. the ordinary path through real input and the real runtime;
  3. a setback and the recovery from it;
  4. the actual rendered output, looked at;
  5. budgets measured on representative loads.
- **Disclose shortcuts**: a time jump, injected state, a teleport or granted items isolate a mechanism
  but do not prove the journey they skipped. Say which you used.
- Counters, labels, a clean parse and a valid schema are observations, not the consequence the player
  sees. Require the consequence.
- A surprising result, good or bad, gets a rerun that could tell the difference. One bounded experiment
  and one evidence-led revision, then reassess.
- Playtests measure one thing at a time: understanding (no help given, silence is the method) or enjoyment,
  never both in one run. Record the player's first look, first action, where they stopped and why.
