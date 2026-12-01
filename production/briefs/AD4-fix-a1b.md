# AD4-fix-a1b: the rain parasol, smaller and lighter

Follow-up to AD4-fix-a1 (already applied, uncommitted). In the browser, the parasol above Tomori is too large and
too solid violet. Edit only `dao-coi-nuoc.html` in this folder. Make exactly these changes:
1. Find `sm.position.set(AG.x,AG.y+1.55,AG.z);sm.scale.set(.8,.32,.8);` and change it to
   `sm.position.set(AG.x,AG.y+1.42,AG.z);sm.scale.set(.6,.24,.6);`
2. In the shield fragmentShader, change `(f*1.25+.015+.05*h*f)` to `(f*.95+.008+.05*h*f)`.
3. Run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html` (must print "0 failed"), paste `git diff --stat`.
Do not commit. End with the AGENTS.md report block.
