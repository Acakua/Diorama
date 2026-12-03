
(() => { const D = window.__dao, L = D.anim.leaves; return JSON.stringify({ pineArt: !!D.anim.pineArt, pineSrc: !!D.anim.pineSrc, trunks: D.anim.pineSrc && !!D.anim.pineSrc.trunks.parent,
  cones: D.anim.pineSrc && D.anim.pineSrc.cones.inst.count, all: L.all.length, log: window.__log }); })()
