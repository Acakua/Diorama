
(() => { const D = window.__dao, A = D.anim.pineArt, L = D.anim.leaves;
  return JSON.stringify({ pineArt: !!A, lod: A && A.l, meshes: A && A.meshes.map(m => ({ name: m.name, count: m.count, run: m.userData.run, ranges: m.geometry.userData.ranges })),
    pineSrc: D.anim.pineSrc, all: L.all.map(B => ({ count: B.inst.count, v: B.v, share: B.share, card: !!B.card, parent: B.inst.parent && B.inst.parent.type, tris: B.inst.geometry.index ? B.inst.geometry.index.count / 3 : 0 })),
    cards: [D.anim.leafShell.count, D.anim.cardAll, D.anim.treeCards] }); })()
