
(() => {
  const D = window.__dao, a = D.anim, cam = D.dbg.renderer ? null : null;
  const out = { clouds: a.clouds.map(c => c.g.position.toArray().map(v => +v.toFixed(2))), vis: a.clouds.map(c => [c.g.visible, c.top.visible, c.top.count, c.top.material.uniforms.opacity.value]) };
  out.keys = Object.keys(D.dbg);
  return JSON.stringify(out);
})()
