
(() => {
  const D = window.__dao, B = D.crit.bf, M = D.crit2.moths;
  return JSON.stringify({
    butterflyFlock: B.F ? B.F.im.visible : null, butterflyOld: B.R.visible, morphoOn: D.crit.morphoOn,
    mothFlock: M && M.F ? M.F.im.visible : null, mothOld: M ? M.R.visible : null, mothOn: D.crit2.mothOn,
  });
})()
