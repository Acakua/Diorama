// M1: what one frame asks of WebGL, counted (the same on any machine), and the frame's JS time as a low percentile (so that other load on the machine matters little).
// A shoot.mjs step: {file: 'gl-count.js', args: {level, frames}}. Every function of the GL context is wrapped for `frames` hand-driven frames (the page's own shadow
// rhythm); calls are summed by name and given per frame. Then 400 more frames without the wrappers: the 10th percentile and the median of the page's own figure for
// the JS of a frame (logic + building the draw commands; the wait for the GPU is not in it). Reads only.
(async () => { const D = __dao, A = ARGS || {}, R = D.dbg.renderer, gl = R.getContext(), P = D.perf.Perf, n = A.frames || 60, sleep = ms => new Promise(r => setTimeout(r, ms));
  if (A.level) D.perf.setQ(A.level); D.perf.drive(1e-6); for (let i = 0; i < 20; i++) D.bench(1);
  const counts = {}, orig = {}, proto = Object.getPrototypeOf(gl);
  for (const k of Object.getOwnPropertyNames(proto)) { let f; try { f = gl[k]; } catch (e) { continue; } if (typeof f !== 'function' || k === 'constructor') continue; orig[k] = f; gl[k] = function () { counts[k] = (counts[k] || 0) + 1; return f.apply(gl, arguments); }; }
  for (let i = 0; i < n; i++) D.bench(1);
  for (const k in orig) delete gl[k];
  const per = {}; let total = 0, uni = 0; for (const k in counts) { if (k === 'readPixels' || k === 'getError') continue; per[k] = +(counts[k] / n).toFixed(1); total += counts[k] / n; if (/^uniform/.test(k)) uni += counts[k] / n; }
  P.reset(); const N = A.timed || 400; for (let i = 0; i < N; i++) { D.bench(1); if (i % 20 === 19) await sleep(4); }
  const c = P.cframes.slice().sort((a, b) => a - b), q = f => +c[Math.floor(c.length * f)].toFixed(3), s = D.perf.stats; D.perf.drive(0);
  const top = Object.entries(per).sort((a, b) => b[1] - a[1]).slice(0, 22);
  return JSON.stringify({ level: s.level, calls: s.calls, tris: s.tris, glCallsPerFrame: Math.round(total), uniformCallsPerFrame: Math.round(uni), draws: +((per.drawElements || 0) + (per.drawArrays || 0) + (per.drawElementsInstanced || 0) + (per.drawArraysInstanced || 0)).toFixed(1), useProgram: per.useProgram || 0, bindTexture: per.bindTexture || 0,
    bufferSubData: per.bufferSubData || 0, texSubImage2D: per.texSubImage2D || 0, jsFrameMs: { p10: q(.1), p50: q(.5), p90: q(.9), n: c.length }, top }); })()
