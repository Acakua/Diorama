// C1i: put back the uniforms of the last pass that flare-probe.js changed with keep, and draw the pass again.
(() => {
  const D = window.__dao, post = D.dbg.post, u = post.final.material.uniforms, R = D.dbg.renderer, saved = window.__flareSaved || {};
  for (const k in saved) { if (saved[k] && saved[k].isColor) u[k].value.copy(saved[k]); else u[k].value = saved[k]; }
  window.__flareSaved = null;
  R.setRenderTarget(null); post.final.render(R);
  return Object.keys(saved).length;
})()
