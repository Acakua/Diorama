
// U1i rounds 2-3: do signs hop while the island turns? One full turn in 1-degree steps at the opening distance, one frame of the game per step.
// For every sign that stays up from one step to the next: how far its plank moved against how far its place moved on screen. A "jump" is a plank
// that moved more than 60 px in a step in which its place moved less than 15 px. The page counts why a sign changed places (Signs.stat): by choice
// (a better side had stayed free for 0.6 s), because it had to (its side was taken, or it would leave the view), or because its place crossed the
// edge of the view. Observations only.
(() => { const D = __dao, A = ARGS || {}; D.anchor = false; const o = [-32.61, 28.46, 36.3], last = new Map(), T = D.signs.stat, t0 = Object.assign({}, T);
  let jumps = 0, biggest = 0, biggestStep = 0, steps = 0, moved = 0; const modes = {};
  if (A.notice) D.toast.show('Tin thử: một phiếu báo đang hiện trong lúc xoay.', 'info', 120);
  const turn = a => { const r = a * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); D.setView([o[0] * c + o[2] * s, 1 + o[1], -o[0] * s + o[2] * c], [0, 1, 0]); D.bench(1); };
  for (let a = -40; a < 0; a++) turn(a);   // run in, so the first counted step starts from signs at rest
  Object.assign(t0, T);
  for (let a = 0; a <= 360; a++) { turn(a); steps++;
    for (const m of D.signs.list) { if (m.b.hidden || m.b.style.visibility === 'hidden') { last.delete(m); continue; }
      const now = { x: m.x, y: m.y, ax: m.ax, ay: m.ay }, was = last.get(m); modes[m.show || 'top'] = (modes[m.show || 'top'] || 0) + 1;
      if (was) { const dp = Math.hypot(now.ax - was.ax, now.ay - was.ay), db = Math.hypot(now.x - was.x, now.y - was.y); moved++; if (db > biggestStep && dp < 15) biggestStep = Math.round(db); if (dp < 15 && db > 60) { jumps++; biggest = Math.max(biggest, Math.round(db)); } }
      last.set(m, now); } }
  const out = { size: [innerWidth, innerHeight], notice: !!A.notice && !document.getElementById('notice').hidden, steps, signSteps: moved, jumpsOver60: jumps, biggestJump: biggest, biggestPlankStepWhilePlaceMovedUnder15: biggestStep,
    changes: { byChoice: T.free - t0.free, forced: T.forced - t0.forced, acrossTheEdge: T.rim - t0.rim, appeared: T.shown - t0.shown, hidden: T.hidden - t0.hidden }, signFrames: modes };
  D.setView([o[0], 1 + o[1], o[2]], [0, 1, 0]); D.bench(1); if (A.notice) { const n = document.getElementById('notice'); D.toast.q.length = 0; if (D.toast.cur) { clearTimeout(D.toast.tm); D.toast.cur = null; n.hidden = true; } }
  return JSON.stringify(out); })()
