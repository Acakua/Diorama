# AD4-fix-a4: a slightly greyer snow on the ground

The art review `production/art/AD4-review.md`, item 11: in winter, the snow on the ground and the snowy grass are both
near white, so the terrain loses its detail (`17-winter-10-house.jpg`). Lower the ground snow tone a little. The
grass keeps its own, brighter snow (it is in another shader; do not touch it).

Edit only `dao-coi-nuoc.html` in this folder. Never read the file whole (its lines are huge): grep for the text below
and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file):

    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.9,.93,.97),sn);

Replace it with:

    diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.84,.88,.93),sn);

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
