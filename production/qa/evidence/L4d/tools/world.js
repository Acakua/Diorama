
(() => { const D = window.__dao, W = D.world; return JSON.stringify({pines: W.PINES, trees: W.TREES.length, R: W.R,
  pineY: W.PINES.map(p => +W.hAt(p.x, p.z).toFixed(2)), sapY: [[-6.25, 4.5], [-4.0, 6.7]].map(p => +W.hAt(p[0], p[1]).toFixed(2)),
  cam: D.underCamera.position.toArray().map(v => +v.toFixed(1)), bands: Object.fromEntries(Object.entries(D.growArt.bands).map(([k, v]) => [k, v.length])) }); })()
