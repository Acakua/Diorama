(async () => { const D = __dao; const out = {};
  const rep = await D.perfReport(['low']); const L = rep.levels.low;
  out.report = { benchMs: L.benchMs, calls: L.calls, tris: L.tris, gpuFrame: L.gpuFrame, cpuFrame: L.cpuFrame, canvas: rep.canvas };
  D.perf.setQ('low');
  const raf = (ms) => new Promise(done => { const t = []; let t0 = 0; const f = (now) => { if (!t0) t0 = now; t.push(now); if (now - t0 < ms) requestAnimationFrame(f); else { const d = []; for (let i = 1; i < t.length; i++) d.push(t[i] - t[i - 1]); d.sort((a, b) => a - b); done({ frames: d.length, mean: +(d.reduce((a, b) => a + b, 0) / d.length).toFixed(2), p50: +d[d.length >> 1].toFixed(2), p95: +d[Math.floor(d.length * .95)].toFixed(2) }); } }; requestAnimationFrame(f); });
  const ledger = document.getElementById('ledger');
  if (!ledger.hidden) document.getElementById('bLedger').click();
  await new Promise(r => setTimeout(r, 400));
  out.rafClosed = await raf(4000);
  document.getElementById('bLedger').click();
  await new Promise(r => setTimeout(r, 400));
  out.rafLedgerOpen = await raf(4000);
  out.drawsLive = D.perf.Perf ? D.perf.Perf.calls : null;
  document.getElementById('bLedger').click();
  out.dom = document.querySelectorAll('body *').length;
  return JSON.stringify(out); })()