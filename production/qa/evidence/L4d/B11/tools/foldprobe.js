// injected at document start: times every Fold.bake, every Fold.step and every scene render of the page as it boots and runs.
// bakes: [ms since load, ms, mesh, points in the mesh]; steps: [ms since load, ms of Fold.step, of which copying]; renders: [ms since load, ms].
(() => {
  const P = window.__fp = { t0: performance.now(), hooked: 0, bakes: [], steps: [], renders: [], gaps: [] };
  let lastRaf = 0;
  const raf = t => { if (lastRaf && t - lastRaf > 25) P.gaps.push([+(performance.now() - P.t0).toFixed(1), +(t - lastRaf).toFixed(1)]); lastRaf = t; requestAnimationFrame(raf); };
  requestAnimationFrame(raf);
  const timer = setInterval(() => {
    const dbg = window.__dao && window.__dao.dbg;
    if (!dbg || !dbg.Fold) return;
    clearInterval(timer);
    const F = dbg.Fold, R = dbg.renderer;
    P.hooked = +(performance.now() - P.t0).toFixed(1);
    let copying = 0;
    const bake = F.bake;
    F.bake = function (B) {
      const t = performance.now(), r = bake.apply(this, arguments), ms = performance.now() - t;
      copying += ms;
      const g = B.mesh && B.mesh.geometry, p = g && g.attributes.position;
      P.bakes.push([+(t - P.t0).toFixed(1), +ms.toFixed(3), B.mesh ? B.mesh.name : '', B.nV !== undefined ? B.nV : p ? p.count : 0]);
      return r;
    };
    const step = F.step;
    F.step = function () {
      copying = 0;
      const t = performance.now(), r = step.apply(this, arguments), ms = performance.now() - t;
      P.steps.push([+(t - P.t0).toFixed(1), +ms.toFixed(3), +copying.toFixed(3)]);
      return r;
    };
    const render = R.render;
    R.render = function (scene, camera) {
      const t = performance.now(), r = render.apply(this, arguments);
      if (scene && scene.isScene && camera && camera.isPerspectiveCamera) P.renders.push([+(t - P.t0).toFixed(1), +(performance.now() - t).toFixed(3)]);
      return r;
    };
  }, 1);
})();
