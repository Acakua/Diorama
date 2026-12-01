# AD4-fix-a7: the garden soil varies in small patches

The art review `production/art/AD4-review.md`, item 6: the garden plot is one flat, even brown and reads like a
placeholder. Its colour comes from the ground colour function: `C.soil` with furrow stripes, and no noise. Add small
patch variation with the noise values `n2` and `n3` that the same function already uses, and blend part of the way
to the lighter `C.dirt2`. No new geometry, no new colours.

Edit only `dao-coi-nuoc.html` in this folder. Never read the file whole (its lines are huge): grep for the text below
and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file):

    const s=.82+.3*Math.abs(Math.sin((x-GARDEN.x)*5.2))*.8;out.lerp(tmpC.copy(C.soil).multiplyScalar(s),sstep(0,-.08,gd))

Replace it with:

    const s=(.82+.3*Math.abs(Math.sin((x-GARDEN.x)*5.2))*.8)*(.86+.28*n3);out.lerp(tmpC.copy(C.soil).lerp(C.dirt2,.35*n2).multiplyScalar(s),sstep(0,-.08,gd))

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
