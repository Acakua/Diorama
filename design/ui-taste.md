# UI taste: what Đảo Cối Nước takes from taste-skill and awesome-design-md

This is a lens for reviewing and briefing the **HTML layer**: the HUD, the ledger (Sổ của Mun), toasts, buttons, the
status line and the journal. It is not the 3D art.

**Order of authority:**
1. `design/art-bible.md` §7 (owned by the art director);
2. then this file;
3. then the sources.

When this file and the art bible disagree, the art bible wins, and the disagreement is a question for the art director,
not a change.

## Sources (installed 2026-11-30, not in git)

| Source | Pinned commit | Where | Who reads it |
|---|---|---|---|
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) 2.5.1, MIT | `952435f` | `tools/vendor/taste-skill/` | Claude via `.claude/skills/design-taste-frontend`; Codex via `.agents/skills/design-taste-frontend` |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), MIT | `fcc7028` | `tools/vendor/awesome-design-md/design-md/<site>/DESIGN.md` | reference for the DESIGN.md format |

- **Restoring them on another machine:** run `bash tools/orchestra/fetch-design-refs.sh`.
- **The skill is a website kit.** Never run its deal, start or gate scripts on `dao-coi-nuoc.html`, and never copy its
  `assets/` into the page. We read its references for the reasons behind its rules.

## What applies to this game

### 1. One system
The art bible already sets one:
- dark glass;
- one amber accent;
- radius 3px;
- the Literata/Be Vietnam Pro pair.

taste-skill's rule is that every view keeps to it:
- one button family, with exactly one filled (amber) button for the main action in a view;
- one card or panel style, one link look, one radius;
- at most two boxes deep.

When a round adds UI, the review asks: is this a new style, or the existing one?

### 2. Readable text (`system.md`, Type)
- Text people read (ledger lines, journal, notes) has line height 1.5–1.8 and high contrast. Dim ink is only for labels,
  times and meta.
- Nothing under 13px.
- Lines are at most about 62 characters.
- One size per kind of element: every task name the same, every price the same.
- Words are live text, never baked into a canvas picture.
- **For the art director to judge, not a rule here:** taste-skill bans tracked capital labels. The ledger's section
  heads ("CÁCH CHƠI", "VIỆC HÔM NAY") use them.

### 3. Colour means something (`system.md`, Colour)
- The interface stays mostly neutral glass, and the scene carries the colour.
- Amber `--glass-on` means **on or act here**, and nothing else. Never use it as decoration.
- A new state colour needs the art director.

### 4. Motion: small, quick, no bounce (`motion.md`)
- Hover-in about 150ms, hover-out about 120ms, press about 90ms.
- One UI ease-out curve, `cubic-bezier(.2,.8,.2,1)`. Entrances settle with `cubic-bezier(.22,1,.36,1)`. No overshoot or
  bounce.
- Animate only `transform` and `opacity` (and colour on hover). Never width, height, top, left, margin or padding.
- Hover answers a fine pointer only. Every control also works by tap and keyboard and shows a 2px focus ring.
- Under `prefers-reduced-motion`, UI motion rests and nothing stays hidden.
- Every motion has a purpose you can say in a few words: "the ledger steps aside: the player sees the build". A motion
  with no purpose is cut.

### 5. Words that do not read as machine-made (`copy-tells.md`, adapted to Vietnamese)
These apply to Linh's journal, notes, task reasons and `opens` lines.
- **End on information, not a quip.** taste-skill calls the joke at the end of most lines "the dry closer". In our
  journal it looks like "…cô vỗ tay." on line after line. A few are charming, a habit is a tell.
- **No invented specifics as decoration.** A number or a name appears only when the game state backs it ("+2 chai
  thuốc", the real coin count).
- **No virtue words about the game itself** ("thật sự", "nhẹ nhàng", "chân thành") in UI copy. Show it.
- **Uneven on purpose.** Not every line has the same length or the same arc.
- **No process talk.** The UI never says "Dưới đây là…" or "Chúng tôi đã thêm…".
- **The same fact, worded the same way** wherever it repeats: a reason, a price, a place name.
- **Write the microcopy.** Empty states, refusals ("Sổ hôm nay kín rồi.") and errors are written in Mun's and Linh's
  voice, never left generic.

### 6. Performance (`perf.md`)
Covered by the art bible §9 and the project budget. UI motion must not add layout work every frame.

## What does not apply, and why
- **Website structure:** one section per screen, hero, nav, footer, photographs, real logos, the deal, the gate. This
  is a game, not a company page.
- **"Never violet or lavender."** Linh's magic is violet (`C.violet`, the brew glow). Identity wins. This is the
  clearest case where a website rule is wrong for us.
- **Shader and scene rules** for web pages. The 3D scene is the art bible's domain.

## awesome-design-md: the DESIGN.md format
Each file is one design system in plain Markdown that agents read. It has these parts:
1. YAML front matter with tokens (colours, type, radius);
2. Overview;
3. Colours;
4. Typography;
5. Layout;
6. Elevation;
7. Shapes;
8. Components;
9. Do's and Don'ts.

Its strength is the **Do/Don't pairs with reasons**: "Reserve warm colour for wayfinding only".

- **For us:** the art bible §7 could someday be restated in this shape for the HTML layer, as tokens plus do/don't. That
  is the art director's call. Gemini is back around 2026-12-03.
- **Rule:** the brand files (Nintendo, PlayStation, Airbnb…) are references for **format and depth only**. Never borrow
  a real brand's look, colours or type.

## Checklist for a UI round (briefs and reviews)
1. Does it use the existing glass, amber, radius and fonts, or does it add a new style?
2. Is there one filled main action per view? Does amber mean "act/on" and nothing else?
3. Is every text 13px or larger? Is reading text clearly contrasted? Are lines short?
4. Is motion only transform and opacity, about 150/120/90ms, with no bounce, a purpose, a reduced-motion rest and a
   focus ring?
5. Do the words end on information, use only real numbers, keep one wording per fact, and give empty states and
   refusals a voice?
