// D2: U1i's sign-hop.js with a log: the same full turn in 1-degree steps (one frame of the game per step); every step in which a plank moved more
// than 50 px while its place moved less than 15 px is listed with the sign, both positions, its side before and after, and the bed's window.
(() => { const D = __dao; D.anchor = false; const o = [-32.61, 28.46, 36.3], last = new Map(), log = [];
  const turn = a => { const r = a * Math.PI / 180, c = Math.cos(r), s = Math.sin(r); D.setView([o[0] * c + o[2] * s, 1 + o[1], -o[0] * s + o[2] * c], [0, 1, 0]); D.bench(1); };
  for (let a = -40; a < 0; a++) turn(a);
  let wins = 0, winMoves = [], lw = null;
  for (let a = 0; a <= 360; a++) { turn(a);
    const B = D.job.bedW;
    if (B.on) { wins++; if (lw) { const d = Math.hypot(B.box[0] - lw[0], B.box[1] - lw[1]); if (d > 20) winMoves.push([a, Math.round(d), lw.map(Math.round), B.box.slice(0, 2).map(Math.round)]); } lw = [B.box[0], B.box[1]]; } else lw = null;
    for (const m of D.signs.list) { if (m.b.hidden || m.b.style.visibility === 'hidden') { last.delete(m); continue; }
      const now = { x: m.x, y: m.y, ax: m.ax, ay: m.ay, side: m.show || 'top' }, was = last.get(m);
      if (was) { const dp = Math.hypot(now.ax - was.ax, now.ay - was.ay), db = Math.hypot(now.x - was.x, now.y - was.y);
        if (dp < 15 && db > 50) log.push({ step: a, k: m.b.dataset.k || 'mark', plank: [Math.round(was.x), Math.round(was.y), Math.round(now.x), Math.round(now.y)], place: [Math.round(was.ax), Math.round(was.ay), Math.round(now.ax), Math.round(now.ay)], side: was.side + '>' + now.side, moved: Math.round(db), win: B.on ? B.box.map(Math.round) : null }); }
      last.set(m, now); } }
  D.setView([o[0], 1 + o[1], o[2]], [0, 1, 0]); D.bench(1);
  return JSON.stringify({ size: [innerWidth, innerHeight], log, stepsWithWindow: wins, windowMovedOver20: winMoves }); })()
