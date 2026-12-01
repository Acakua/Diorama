# AD4-fix-a3b: widen the distance at which leaf cards shrink

AD4-fix-a3 made leaf cards shrink near the camera, but only between 2.5 and 9 units. The orchestrator measured the
close views: at the house view every card is 9.1 to 10.6 units away, so none shrank; at the dock view they are 3.2 to
5.6 units away. The default view is about 45 or more units away and must not change.

Edit only `dao-coi-nuoc.html` in this folder, only in `function foliageMaterial(){`. Never read the file whole (its
lines are huge): grep for the text below and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file):

    lt.xy*=mix(.45,1.,smoothstep(2.5,9.,cd));

Replace it with:

    lt.xy*=mix(.5,1.,smoothstep(4.,18.,cd));

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
