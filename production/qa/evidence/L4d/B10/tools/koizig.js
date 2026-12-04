
// zig-zags: how often a koi's turning changes side, per fish and second (turns under a thousandth of a radian a frame are not counted)
(async () => { const D = window.__dao, K = D.crit.koi, secs = ARGS; let flips = 0, n = 0; const t0 = performance.now(), last = K.map(k => k.g.rotation.y), sgn = K.map(() => 0);
  while (performance.now() - t0 < secs * 1000) { await new Promise(r => requestAnimationFrame(r)); n++;
    K.forEach((k, i) => { let d = k.g.rotation.y - last[i]; d = Math.atan2(Math.sin(d), Math.cos(d)); last[i] = k.g.rotation.y; if (Math.abs(d) < 1e-3) return; const s = d > 0 ? 1 : -1; if (sgn[i] && s !== sgn[i]) flips++; sgn[i] = s; }); }
  return JSON.stringify({ frames: n, flipsPerFishSecond: +(flips / K.length / secs).toFixed(2) }); })()
