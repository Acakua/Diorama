# AD4-fix-a6: a slightly narrower ledger

The art review `production/art/AD4-review.md`, item 12 (P3): Nao's ledger covers a large part of the scene, most of
all at the close camera views. At a 1600-pixel-wide window it is 440 px wide. Make it about 7% narrower there
(410 px). Small screens keep their own layout (another rule below 768 px sets `width:auto`; do not touch it).

Edit only `dao-coi-nuoc.html` in this folder, only in the CSS. Never read the file whole (its lines are huge): grep
for the text below and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file):

    width:clamp(380px,28vw,440px);max-width:calc(100vw - 32px);background:#14201fd9;

Replace it with:

    width:clamp(360px,26vw,410px);max-width:calc(100vw - 32px);background:#14201fd9;

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
