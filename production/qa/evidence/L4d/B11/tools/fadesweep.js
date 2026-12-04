// zoom out along the opening direction from 20 to 90 units and back in half-unit steps, ARGS.frames hand-driven frames (16.7 ms each) a step:
// how many things changed level, how many of those changes were faded, how many fades ran at once, and the draws of the busiest frame against the quietest
(() => { const D = window.__dao, a = ARGS, L = D.dbg.LodFade; D.perf.setQ(a.level); D.anchor = false; D.perf.drive(1e-6); const h = [-.62, .56, .69], hl = Math.hypot(...h);
  const arts = [...D.anim.propArt.all, ...D.anim.smallArt.all], state = () => arts.map(A => A.l).concat([D.anim.houseArt.l]);
  const view = d => D.setView(h.map(v => v / hl * d + (v === h[1] ? 1 : 0)), [0, 1, 0]);
  view(20); D.bench(40); const n0 = L ? L.n : 0; let prev = state(), changes = 0, maxLive = 0, maxCalls = 0, minCalls = 1e9, sameFrame = 0; const dists = [];
  for (let d = 20; d <= 90; d += .5) dists.push(d); for (let d = 90; d >= 20; d -= .5) dists.push(d);
  for (const d of dists) { view(d); for (let f = 0; f < a.frames; f++) { D.bench(1); const s = state(); let c = 0; s.forEach((v, i) => { if (v !== prev[i]) c++; }); changes += c; sameFrame = Math.max(sameFrame, c); prev = s;
      const calls = D.perf.stats.calls; maxCalls = Math.max(maxCalls, calls); minCalls = Math.min(minCalls, calls); if (L) maxLive = Math.max(maxLive, L.live.length); } }
  D.bench(40); const r = { level: a.level, frames: a.frames, unitsPerSecond: +(0.5 / (a.frames * .0167)).toFixed(1), changes, mostInOneFrame: sameFrame, faded: L ? L.n - n0 : 0, mostFadesAtOnce: maxLive, maxCalls, minCalls, left: L ? L.live.length : 0 };
  D.perf.drive(0); view(57); return JSON.stringify(r); })()
