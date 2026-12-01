# AD4-fix-a5: a calmer tent cloth with a hem

The art review `production/art/AD4-review.md`, item 7: the camp tent is large, flat and evenly bright cream, so it
reads like a placeholder prop. Make the two cloth panels a little darker and give each a thin brown hem along its
bottom edge (`#a0704c`, the tone the review asks for). Two more boxes in the existing cloth batch; nothing else
changes.

Edit only `dao-coi-nuoc.html` in this folder, only in `function buildCamp(){`. Never read the file whole (its lines
are huge): grep for the text below and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file; it is two lines):

    cloth.add(BX(1.4,.02,1.1),'#c9b48a',M(tx,ty+.475,tz-.275,-tentAngle,0,0));
      cloth.add(BX(1.4,.02,1.1),'#b9a27a',M(tx,ty+.475,tz+.275,tentAngle,0,0));

Replace it with (four lines, same indentation):

    cloth.add(BX(1.4,.02,1.1),'#bba57e',M(tx,ty+.475,tz-.275,-tentAngle,0,0));
      cloth.add(BX(1.4,.02,1.1),'#ab9470',M(tx,ty+.475,tz+.275,tentAngle,0,0));
      cloth.add(BX(1.42,.035,.08),'#a0704c',M(tx,ty+.034,tz-.53,-tentAngle,0,0));
      cloth.add(BX(1.42,.035,.08),'#a0704c',M(tx,ty+.034,tz+.53,tentAngle,0,0));

If the indentation of the second line in the file differs, keep the file's indentation; the code text must match.

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
