
(() => {
  const D = window.__dao;
  window.__emitCount = 0; window.__emitPos = null;
  const A = D.anim, old = A.wheelSplash;
  if (!A.__wrapped) { A.__wrapped = true; }
  return JSON.stringify({ has: typeof old, wheelTier: D.growArt.shown.wheel, cam: D.dbg ? 1 : 0 });
})()
