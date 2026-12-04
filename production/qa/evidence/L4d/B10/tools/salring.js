
// put the salamander at angle ARGS.th on its ring and look into the hearth from the room
(() => { const D = window.__dao, S = D.crit.sal; S.th = ARGS.th; const c = D.world.hl(-2.25, -.5), out = D.world.hl(-2.0, .75); D.anchor = false;
  D.setView([out[0], D.world.FLOOR + .95, out[1]], [c[0], D.world.FLOOR + .42, c[1]]); return JSON.stringify({ glow: +D.crit.salM.emissiveIntensity.toFixed(2), hearth: +D.anim.hearthL.intensity.toFixed(2) }); })()
