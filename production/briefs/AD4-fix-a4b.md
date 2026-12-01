# AD4-fix-a4b: let dark ground show a little through the snow

AD4-fix-a4 lowered the ground snow tone to `vec3(.84,.88,.93)`. Measured on matched shots, the garden plot only went
from 230 to 228 (8-bit): in sunlight the tone mapping compresses it back to white. The real loss of detail is that
the snow covers everything at 100%. Make the snow cover dark ground (soil, furrows, paths) a little less, so the
shape of the ground reads through it. Light ground stays fully white.

Edit only `dao-coi-nuoc.html` in this folder. Never read the file whole (its lines are huge): grep for the text below
and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file):

    float sn=uSnow*smoothstep(.5,.85,wn.y)*(1.-under);

Replace it with:

    float sn=uSnow*smoothstep(.5,.85,wn.y)*(1.-under)*(.8+.2*smoothstep(.12,.4,dot(diffuseColor.rgb,vec3(.3333))));

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
