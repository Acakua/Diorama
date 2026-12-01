# AD4-fix-a1: closer default camera; the rain shield becomes a small parasol of light

The art review `production/art/AD4-review.md` (items 1 and 2). Edit only `dao-coi-nuoc.html` in this folder. Make
exactly these changes, nothing else. You cannot see the page; the orchestrator checks it in a browser afterwards.

1. **Default camera distance.** Find `startDist=aspect0<1?118:67` and change 67 to 57. Leave 118.
2. **Rain shield shape.** Today it is a large violet sphere (radius 1.05) around Tomori's whole body. Make it a flat
   dome of light above her head, like a small parasol, so her body stays fully visible.
   a. Find where it is built: `const sh=new THREE.Mesh(new THREE.SphereGeometry(1.05,32,20),new THREE.ShaderMaterial(`.
      In its fragmentShader, at the start of `main(){`, add `if(vP.y<0.)discard;` so only the upper half (the cap)
      is drawn. Change the material option `transparent:true,depthWrite:false,` to also include `side:THREE.DoubleSide,`
      so the cap is seen from below too.
   b. In the same fragmentShader, change `(f*1.6+.03+.05*h*f)` to `(f*1.25+.015+.05*h*f)`, a lighter centre.
   c. Find the per-frame update `sm.position.set(AG.x,AG.y+.75,AG.z);` and replace it with
      `sm.position.set(AG.x,AG.y+1.55,AG.z);sm.scale.set(.8,.32,.8);`, so the cap floats above her hat.
3. Run `node tools/orchestra/check-page.mjs dao-coi-nuoc.html`; it must print "0 failed".
4. Run `git diff` and paste it in your report. Do not commit.

End with the AGENTS.md report block.
