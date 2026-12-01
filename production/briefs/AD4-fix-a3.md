# AD4-fix-a3: leaf cards shrink when the camera is close

The art review `production/art/AD4-review.md` (items 5 and 8): seen from a close camera (house, dock), the leaf
cards of the tree crowns are huge flat stars. Make the cards shrink smoothly as the camera gets close. Far views must
not change.

Edit only `dao-coi-nuoc.html` in this folder, only in `function foliageMaterial(){`. Never read the file whole (its
lines are huge): grep for the text below and use your edit tool with these exact strings.

Find this exact text (it occurs once in the file; the `\n` are the two characters backslash and n, exactly as in the
file, because this is inside a JavaScript template string):

    vec4 wp=vec4(transformed,1.);\n        #ifdef USE_INSTANCING\n        wp=instanceMatrix*wp;

Replace it with:

    vec3 lt=transformed;\n        #ifdef USE_INSTANCING\n        if(leafCard>.5){float cd=distance((modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz,cameraPosition);lt.xy*=mix(.45,1.,smoothstep(2.5,9.,cd));}\n        #endif\n        vec4 wp=vec4(lt,1.);\n        #ifdef USE_INSTANCING\n        wp=instanceMatrix*wp;

Then run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (it must print "0 failed") and `git diff --stat`.
Do not commit. End with a short report: STATUS, FILES CHANGED, VERIFIED.
