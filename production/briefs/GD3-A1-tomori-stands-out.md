# GD3-A1: Tomori stands out from the island; everyday clothes, not modern ones

## Objective
The user, 2026-12-01: the character is too faint next to the island, and her clothes must be redone to feel more
everyday, without too many modern touches. (The witch was renamed Linh → Tomori the same day; the code identifiers such
as `styleLinh` and `P_` keep their names.)

What the orchestrator sees (`production/qa/evidence/GD3-A1/`):
- `before-default.jpg`: at the default view she is a dark speck of about 20 px near the camp. You cannot find her
  without knowing where to look.
- `before-mid.jpg`: at mid range she is a dark lump under a maple. The black hat, the near-black autumn robe, the dark
  skirt and the black cat all merge with the tree's shadow.
- `before-close.jpg`: up close she reads, but the outfit is mostly dark and brownish, close to the bark and the soil.

The goal is that a player finds her in about two seconds at the default view, in every season, by day and at dusk.
She should still look like she belongs to the island: a warm, soft, painterly countryside, not a bright game avatar.

## Read first
- `AGENTS.md`, including its taste section. The art bible wins over the taste file.
- `design/art-bible.md` §2 (palette), §3 (light) and §5 (characters). Grep the headings and read those ranges only.
- In `dao-coi-nuoc.html`:
  - `function styleLinh(vrm)`: the MToon tints on the VRM materials (HAIR, EyeIris, Tops, Bottoms, Shoes) and the rim
    settings;
  - the code-built outfit: grep `const robeG=piv(spine` (robe body, apron `apMat`, cord, belt pouch, herbs) and the
    materials it uses: grep `robe=fabric(` and `apMat=new THREE.MeshPhysicalMaterial`;
  - the hat: grep `const hat=piv(head` and the hat's materials (`hatRibbon`, `hatPatch`, `hatFeather`);
  - the season dress: grep `P_.robeMat.color.set([` (robe and sheen colour per season; scarf and cape in winter);
  - the winter wear: grep `winter wear, shown by the season code`.

## Files you may change
`dao-coi-nuoc.html` only, and only in:
- `styleLinh`;
- the materials and colours of the code-built outfit and hat (`robe`, `blouse`, `stock`, `apMat` and its
  `apronTex`, `cord`, `leatherL`, the hat materials, `knit`, `wool`, `fur`);
- the season dress colours (`P_.robeMat.color.set([...])`, `sheenColor`);
- small geometry tweaks to the code-built outfit only if a colour change alone cannot carry the look (for example,
  the apron's size). Report each one.

**Never** touch `dao-model-1.js`, `dao-model-2.js`, `dao-model-3.js`, the VRM meta or its licence. Do not add scene
lights. Do not change the camera.

## Spec

### 1. The outfit: a country herbalist, not a schoolgirl and not a costume
Think of a young woman who keeps a garden and a still-room in the countryside, about a hundred years ago:
- an undyed **linen blouse** (warm cream, light value);
- a **knitted vest or short cardigan** in a warm mid value (oat, honey, or moss, depending on the season);
- a **long gathered skirt** in a mid-value **violet-indigo** family. Violet is Tomori's magic colour and must stay
  (`AGENTS.md`);
- a **natural linen apron** (light value) with the herb pouch;
- **brown leather boots**;
- the **pointed witch hat**: keep the silhouette, but not near-black. Use a deep plum or aubergine, with a lighter warm
  band (ochre or rust). The hat is her signature at a distance.

Not modern means:
- no hoodie, zip, logo or print;
- no sneakers, denim or neon;
- no glossy synthetic sheen;
- no pure white and no pure black anywhere on her.

If a VRM part keeps a modern shape (a sailor collar or a pleated school skirt, for example), tint it so it reads as
the garment above and hide nothing. Report what you see.

### 2. Readability by value first, hue second
- **Value.** At the default view her upper body (blouse and apron) must be clearly lighter than the grass and soil
  around her, and her skirt clearly a different value from the ground. Light top over a mid skirt is the main lever.
- **Hue.** Her accent must be a hue the island does not use much in that season: violet in spring and summer
  (green island), blue-violet in autumn (orange island), and a deep berry red scarf or capelet in winter (white
  island). Today's spring robe `#3f5a52` is green on a green island, and the autumn robe `#2e2838` is almost black.
  Both must change.
- **Saturation.** Moderate. She must look painted, not lit by a spotlight.

### 3. Edge and rim
- Keep the MToon rim, and tune it for separation at mid range. The rim colour is warm cream; raise
  `parametricRimLiftFactor` a little if it helps; no glow.
- If the VRM materials have an outline (`outlineWidthFactor`, `outlineColorFactor`), a thin deep plum outline is
  allowed, and only if it reads as part of the toon style at close range. Otherwise leave outlines off.

### 4. Seasons and time of day
Each season has its own outfit colours (the existing per-season arrays). Check all four seasons at 10:00 and at
17:30 (dusk). At dusk she must still be findable at the default view.

## How to see your work
The orchestrator starts a browser on port 9352 for you. Use these commands, from `C:\Users\Admin\Desktop\diorama`, with
`PT_PORT=9352`:
- `node tools/orchestra/playtest.mjs eval "location.reload()"` after each edit, then wait about 25 s for the model to
  load.
- `node tools/orchestra/playtest.mjs eval "..."`, with these hooks:
  - `__dao.setHour(10)` sets the hour;
  - `document.querySelector('#wSea [data-s="2"]').click()` sets the season (0 spring, 1 summer, 2 autumn, 3 winter);
  - `__dao.P.root.position` is her position;
  - `__dao.setView([cx,cy,cz],[tx,ty,tz])` moves the camera (first click the ⚓ button off).
- `node tools/orchestra/playtest.mjs look <label>` takes a screenshot into `.orchestra/playtest/<run>/`. Open the
  JPG and look at it.

Never run `start` or `stop`.

## Done when
- `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` prints "0 failed".
- You have taken screenshots at the default view in all four seasons at 10:00, at 17:30 in autumn, and one close view
  (about 1.5 m, facing her). List their paths.
- For each season, write the final colours in a small table: blouse, vest, skirt/robe, apron, hat, hat band, boots,
  and accent.
- Paste `git diff --stat`.

## Return
The AGENTS.md report block. In QUESTIONS, list any choice the art director should confirm later. The art director
(Gemini) reviews this after its quota returns, and updates the art bible §5.
