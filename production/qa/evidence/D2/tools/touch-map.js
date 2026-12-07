// D2: what a finger's tap would be taken as at every point of the view (2 px grid), and what stands in the view at that moment.
// A shoot.mjs step: {file: 'touch-map.js', label}. Reads only; nothing in the game changes. "A tap on the growing bed": the point is on the canvas
// (no sign, paper or glass over it) and the page's own rule gives it to the garden. On the page after D2 that rule is Job.tapAt(x, y, 24), the function
// the click handler calls. On the page before D2 it is D1's TMAP rule, which is what that page's click handler did: spotAt(x, y, true, 24), or, where
// no place answers, the bed's window. Letters: b bed (by place), w bed (by its window only), e coop, f dock, o wood pile, p potions, - canvas and no place,
// S a sign, N an answer paper, . glass, paper or a button.
(() => {
  const D = __dao, cv = document.getElementById('w'), W_ = innerWidth, H_ = innerHeight, B = D.job.bedW, s = D.spots.find(q => q.k === 'stock');
  const L = { stock: 'b', eggs: 'e', fish: 'f', wood: 'o', potions: 'p' }, rows = [];
  let n = 0;
  for (let y = 0; y < H_; y += 2) {
    let row = '';
    for (let x = 0; x < W_; x += 2) {
      const el = document.elementFromPoint(x, y);
      let c = '.';
      if (el === cv) {
        const q0 = D.spotAt(x, y, true, 24), q = D.job.tapAt ? D.job.tapAt(x, y, 24) : q0;
        c = q ? (q.k === 'stock' && !(q0 && q0.k === 'stock') ? 'w' : L[q.k]) : (B && B.on && D.job.inBed(x, y) ? 'w' : '-');
        if (c === 'b' || c === 'w') n++;
      } else if (el && el.closest && el.closest('#pins .sign')) c = 'S';
      else if (el && el.closest && el.closest('#pins .notice')) c = 'N';
      row += c;
    }
    rows.push(row);
  }
  const cam = D.underCamera, pr = v => { const p = v.clone(); p.project(cam); return [Math.round((p.x * .5 + .5) * W_), Math.round((-p.y * .5 + .5) * H_), p.z > 1 ? 1 : 0]; };
  const vis = b => !b.hidden && b.style.visibility !== 'hidden' && b.getBoundingClientRect().width > 0;
  const signs = [...document.querySelectorAll('#pins .sign')].filter(vis).map(b => { const r = b.getBoundingClientRect(), d = b.querySelector('.dir'); return { k: b.dataset.k || 'mark', text: b.innerText.replace(/\n+/g, ' '), side: b.dataset.side || '', box: [+r.left.toFixed(1), +r.top.toFixed(1), +r.right.toFixed(1), +r.bottom.toFixed(1)], arrow: !!(d && !d.hidden) }; });
  const over = [];
  for (let i = 0; i < signs.length; i++) for (let j = i + 1; j < signs.length; j++) { const a = signs[i].box, b = signs[j].box, ox = Math.min(a[2], b[2]) - Math.max(a[0], b[0]), oy = Math.min(a[3], b[3]) - Math.max(a[1], b[1]); if (ox > 0 && oy > 0) over.push([signs[i].k, signs[j].k, +ox.toFixed(1), +oy.toFixed(1)]); }
  const waiting = ['wood', 'eggs', 'fish', 'potions', 'stock'].filter(k => { const m = D.pins.els[k]; return m && !m.b.hidden; });
  const yaw = (() => { const c = cam.position; let a = (Math.atan2(c.x, c.z) - Math.atan2(-32.61, 36.3)) * 57.29578; if (a > 180) a -= 360; if (a < -180) a += 360; return +a.toFixed(1); })();
  return JSON.stringify({ n, rows, yaw, win: B && B.on ? B.box.map(v => +v.toFixed(1)) : null, pool: !!(B && B.pool), bedAxis: [0, .5, 1].map(t => pr(s.p0.clone().lerp(s.p1, t))),
    signs, overlaps: over, waiting, missing: waiting.filter(k => !signs.some(q => q.k === k)),
    leastMargin: signs.length ? Math.min(...signs.map(q => Math.min(q.box[0], q.box[1], W_ - q.box[2], H_ - q.box[3]))) : null });
})()
