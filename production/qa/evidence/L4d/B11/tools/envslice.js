// the lighting's sky built in three frames (EnvJob) against the same sky built in one go (fromScene): ARGS.mode 'whole' or 'sliced', then hand-driven frames from the same clock
(() => { const D = window.__dao, a = ARGS, G = D.dbg, before = D.anim.envN;
  if (a.mode === 'whole') G.refreshEnv(true); else { G.refreshEnv(false); }
  const draws = []; for (let i = 0; i < 4; i++) { G.U.time.value = window.__t0; D.bench(1); draws.push(D.perf.stats.calls); }
  return JSON.stringify({ mode: a.mode, rebuilt: D.anim.envN - before, pending: !!G.EnvJob.rt, ok: G.EnvJob.ok, draws }); })()
