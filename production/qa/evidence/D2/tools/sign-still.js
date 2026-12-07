// D2: does anything hop while the view stands still? At each of 24 views (15 degrees apart from ARGS.from, the opening distance): 90 frames to settle, then 360 frames
// of the game with the camera held. Counted over those 360 frames: why signs changed places (the page's own Signs.stat), how often any plank's goal
// moved by more than 6 px between two frames, how far the bed's window travelled in all and its largest step, and how often it switched on or off.
(() => { const D = __dao, A = ARGS; D.anchor = false; const o = [-32.61, 28.46, 36.3], T = D.signs.stat, out = {};
  const turn = a => { const r = a * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); D.setView([o[0] * c + o[2] * s, 1 + o[1], -o[0] * s + o[2] * c], [0, 1, 0]); };
  for (let a = A.from || 0; a < 360; a += 15) { turn(a); D.bench(1); turn(a); for (let i = 0; i < 90; i++) D.bench(1);
    const t0 = Object.assign({}, T), last = new Map(); let plankSteps = 0, winPath = 0, winMax = 0, winFlips = 0, lw = null, on0 = D.job.bedW.on, onFrames = 0, minSigns = 99, maxSigns = 0;
    for (let i = 0; i < 360; i++) { D.bench(1); const B = D.job.bedW; let n = 0;
      if (B.on) { onFrames++; if (lw) { const d = Math.hypot(B.box[0] - lw[0], B.box[1] - lw[1]); winPath += d; winMax = Math.max(winMax, d); } lw = [B.box[0], B.box[1]]; } else lw = null;
      if (B.on !== on0) { winFlips++; on0 = B.on; }
      for (const m of D.signs.list) { if (m.b.hidden || m.b.style.visibility === 'hidden') { last.delete(m); continue; } n++;
        const was = last.get(m); if (was && Math.hypot(m.x - m.ax - was[0], m.y - m.ay - was[1]) > 6 && m.show !== 'edge' && was[2] !== 'edge') plankSteps++; last.set(m, [m.x - m.ax, m.y - m.ay, m.show]); }
      minSigns = Math.min(minSigns, n); maxSigns = Math.max(maxSigns, n); }
    out[a] = { byChoice: T.free - t0.free, forced: T.forced - t0.forced, acrossTheEdge: T.rim - t0.rim, appeared: T.shown - t0.shown, hidden: T.hidden - t0.hidden, plankStepsOver6: plankSteps,
      windowFrames: onFrames, windowPath: Math.round(winPath), windowLargestStep: +winMax.toFixed(1), windowFlips: winFlips, signs: [minSigns, maxSigns] }; }
  D.setView([o[0], 1 + o[1], o[2]], [0, 1, 0]); D.bench(1);
  return JSON.stringify(out); })()
