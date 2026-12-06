// U1i: does every sign stand on its 3D point? For the camera as it is now: project each place with the game's own screenOf() (workplaces) or
// the sign's point (others) and compare with where the sign's tip is in the page (from getBoundingClientRect).
(() => { const D = __dao, cam = D.underCamera, out = { size: [innerWidth, innerHeight], cam: cam.position.toArray().map(v => +v.toFixed(2)), signs: [], worst: 0, slid: 0 };
  for (const m of D.signs.list) { if (m.b.hidden || m.b.style.visibility === 'hidden') continue;
    const r = m.b.getBoundingClientRect(), side = m.b.dataset.side || '', k = m.b.dataset.k || m.kind || 'mark';
    const v = m.p.clone(); v.y += D.world.island ? D.world.island.position.y : 0;
    const want = m.b.dataset.k ? D.screenOf(m.b.dataset.k) : null;
    const tip = m.away ? null : side === 'right' ? [r.left - 11, r.top + r.height / 2] : side === 'left' ? [r.right + 11, r.top + r.height / 2] : [r.left + r.width / 2, r.bottom + 9];
    const inside = r.left >= 0 && r.top >= 0 && r.right <= innerWidth && r.bottom <= innerHeight;
    const e = want && tip ? Math.hypot(tip[0] - want[0], tip[1] - want[1]) : null;
    if (e !== null && e > 2.5) out.slid++;   // a sign with no free side slides off its point; it is counted, not hidden
    if (e !== null) out.worst = Math.max(out.worst, +e.toFixed(1));
    out.signs.push({ k, side, away: m.away || '', err: e === null ? null : +e.toFixed(1), inside, rect: [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)] }); }
  // no two signs cover one another
  out.overlap = 0; for (let i = 0; i < out.signs.length; i++) for (let j = 0; j < i; j++) { const a = out.signs[i].rect, b = out.signs[j].rect; if (a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1]) out.overlap++; }
  out.outside = out.signs.filter(s => !s.inside).length;
  return JSON.stringify(out); })()