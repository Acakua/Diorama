
// U1i round 2: is the tip of every sign on the projected point of its own place? Run in the page for the camera as it is now.
// One frame is drawn first (so the page's signs and this script see the same camera), then for every visible sign:
//   place in view  -> the drawn tip (the plank's corner, or the nail at the end of its stem; both read from the DOM) against the projection made here
//   place outside  -> the badge at the edge: how far its arrow is off the true bearing, and how far the badge stands from the nearest allowed point (slide)
//   place under a paper -> the badge beside that paper: the same bearing check, and how far the badge is from the place (away)
// Also: planks that overlap, planks outside the view or inside the edge margin, planks over another place's point, stems through another plank,
// tips that lie under a paper or the glass; signs that stand under any paper, glass or button of the HUD; workplaces left without a sign, and why.
// Observations only; no verdict.
(() => { const D = __dao, A = ARGS || {}; D.bench(1);
  const W_ = innerWidth, H_ = innerHeight, edge = W_ <= 700 ? 12 : 8, cam = D.underCamera, V3 = D.spots[0].pin.constructor;
  const proj = (p, dy) => { const v = new V3(p.x, p.y + dy, p.z).project(cam); return { x: (v.x * .5 + .5) * W_, y: (-v.y * .5 + .5) * H_, behind: v.z > 1 }; };
  // the island bobs: its height now is the one for which this projection gives the game's own screenOf() for all five workplaces
  let dy = 0, best = 1e9; for (let t = -3; t <= 3; t += .002) { let e = 0; for (const s of D.spots) { const w = D.screenOf(s.k), q = proj(s.pin, t); e += Math.abs(q.x - w[0]) + Math.abs(q.y - w[1]); } if (e < best) { best = e; dy = t; } }
  const out = { size: [W_, H_], cam: cam.position.toArray().map(v => +v.toFixed(2)), islandY: +dy.toFixed(3), fit: +best.toFixed(2), signs: [] };
  const R = e => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
  // every paper, glass and button of the HUD that is showing: a sign must not stand under any of them
  const UI = [...document.querySelectorAll('#status,#slip,#dawn,#nightHud,#notice,#clock,#line,.speed,#guest,#ledger,#journal,#menu,#help,#perf,#wxp,.tools button')].filter(e => !e.hidden && e.getBoundingClientRect().width > 0 && getComputedStyle(e).visibility !== 'hidden').map(e => ({ id: e.id || e.className, r: R(e) }));
  const corner = b => { const c = getComputedStyle(b, '::after'), n = parseFloat(c.width) + (c.boxSizing === 'border-box' ? 0 : parseFloat(c.borderLeftWidth) + parseFloat(c.borderRightWidth)); return n / Math.SQRT2; };   // how far the rotated square's corner reaches past the plank's edge (about)
  for (const m of D.signs.list) { if (m.b.hidden) continue;
    const k = m.b.dataset.k || m.kind || 'mark', P = proj(m.p, dy), inView = !P.behind && P.x >= 0 && P.x <= W_ && P.y >= 0 && P.y <= H_;
    if (m.b.style.visibility === 'hidden') { const ins = !P.behind && P.x > 4 && P.x < W_ - 4 && P.y > 4 && P.y < H_ - 4, top = ins && document.elementsFromPoint(P.x, P.y).find(e => !e.closest('#pins') && e.id !== 'hud' && e !== document.body && e !== document.documentElement);
      out.signs.push({ k, mode: 'none', inView, P: [Math.round(P.x), Math.round(P.y)], why: !ins ? (m.edge ? 'outside the view, and no room within 44 px of its point of the edge' : 'outside the view') : top && top.tagName !== 'CANVAS' ? 'under ' + ((top.closest('[id]') || top).id || top.className) : (m.cov >= 0 ? 'under the margin of a paper or the glass' : 'in view, no clean place') }); continue; }
    const r = R(m.b), side = m.b.dataset.side || '', cx = (r[0] + r[2]) / 2, cy = (r[1] + r[3]) / 2, o = { k, mode: m.away ? 'guest-edge' : side || 'top', inView, P: [+P.x.toFixed(1), +P.y.toFixed(1)], rect: r.map(v => +v.toFixed(1)) };
    if (m.away) { }
    else if (side === 'edge') { const want = Math.atan2(P.y - cy, P.x - cx) * 180 / Math.PI, got = parseFloat(getComputedStyle(m.d).rotate) || 0; let d = Math.abs(want - got) % 360; if (d > 180) d = 360 - d;
      const w = r[2] - r[0], h = r[3] - r[1], x0 = Math.min(Math.max(P.x, edge + w / 2), W_ - edge - w / 2), y0 = Math.min(Math.max(P.y, edge + h / 2), H_ - edge - h / 2);
      o.bearingErr = +d.toFixed(1); o.arrowShown = !m.d.hidden && getComputedStyle(m.d).display !== 'none';
      const ins = !P.behind && P.x > 4 && P.x < W_ - 4 && P.y > 4 && P.y < H_ - 4, top = ins && document.elementsFromPoint(P.x, P.y).find(e => !e.closest('#pins') && e.id !== 'hud' && e !== document.body && e !== document.documentElement);
      o.why = !ins ? 'outside' : top && top.tagName !== 'CANVAS' ? 'under ' + ((top.closest('[id]') || top).id || top.className) : 'in view';   // why this sign is a badge and not a plank on its place
      o.slide = +Math.hypot(cx - x0, cy - y0).toFixed(1); o.away = +Math.hypot(Math.max(r[0] - P.x, 0, P.x - r[2]), Math.max(r[1] - P.y, 0, P.y - r[3])).toFixed(1); }
    else { let tip;
      if (side === 'far') { const q = R(m.de); tip = [(q[0] + q[2]) / 2, (q[1] + q[3]) / 2];
        const tr = m.le.style.translate.split(' ').map(parseFloat), a = parseFloat(m.le.style.rotate), len = parseFloat(m.le.style.scale) * 100, ex = tr[0] + Math.cos(a) * len, ey = tr[1] + Math.sin(a) * len;
        o.stem = +len.toFixed(1); o.stemToPlank = +Math.hypot(Math.max(r[0] - ex, 0, ex - r[2]), Math.max(r[1] - ey, 0, ey - r[3])).toFixed(1); o.stemStart = +Math.hypot(tr[0] - P.x, tr[1] - P.y).toFixed(1); o.seg = [tr[0], tr[1], ex, ey];
        o.stemShown = !m.le.hidden && getComputedStyle(m.le).display !== 'none' && !m.de.hidden; }
      else { const c = corner(m.b); tip = side === 'right' ? [r[0] - c, cy] : side === 'left' ? [r[2] + c, cy] : side === 'below' ? [cx, r[1] - c] : [cx, r[3] + c]; }
      o.tip = tip.map(v => +v.toFixed(1)); o.err = +Math.hypot(tip[0] - P.x, tip[1] - P.y).toFixed(1);
      const top = document.elementsFromPoint(Math.min(W_ - 1, Math.max(0, P.x)), Math.min(H_ - 1, Math.max(0, P.y))).find(e => !e.closest('#pins') && e.id !== 'hud' && e !== document.body && e !== document.documentElement);
      o.under = top && top.tagName !== 'CANVAS' ? (top.closest('[id]') || top).id || top.className : ''; }
    o.inside = r[0] >= 0 && r[1] >= 0 && r[2] <= W_ && r[3] <= H_; o.margin = +Math.min(r[0], r[1], W_ - r[2], H_ - r[3]).toFixed(1);
    o.h = +(r[3] - r[1]).toFixed(1); o.underUI = UI.filter(u => r[0] < u.r[2] && r[2] > u.r[0] && r[1] < u.r[3] && r[3] > u.r[1]).map(u => u.id);
    out.signs.push(o); }
  const S = out.signs.filter(s => s.rect), hit = (a, b) => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  const cross = (s, q) => { let t0 = 0, t1 = 1; const dx = s[2] - s[0], dy = s[3] - s[1]; for (let e = 0; e < 4; e++) { const p = e == 0 ? -dx : e == 1 ? dx : e == 2 ? -dy : dy, r = e == 0 ? s[0] - q[0] : e == 1 ? q[2] - s[0] : e == 2 ? s[1] - q[1] : q[3] - s[1]; if (p === 0) { if (r < 0) return false; } else { const t = r / p; if (p < 0) { if (t > t1) return false; if (t > t0) t0 = t; } else { if (t < t0) return false; if (t < t1) t1 = t; } } } return true; };
  out.overlap = 0; out.onPoint = 0; out.stemCross = 0; out.stemUnderUI = S.filter(s => s.seg && UI.some(u => cross(s.seg, u.r))).length;
  for (let i = 0; i < S.length; i++) for (let j = 0; j < S.length; j++) { if (i === j) continue; const a = S[i], b = S[j];
    if (j < i && hit(a.rect, b.rect)) out.overlap++;
    if (b.err !== undefined && b.P[0] > a.rect[0] && b.P[0] < a.rect[2] && b.P[1] > a.rect[1] && b.P[1] < a.rect[3]) out.onPoint++;
    if (b.seg && cross(b.seg, a.rect)) out.stemCross++; }
  const T = S.filter(s => s.err !== undefined), Eg = S.filter(s => s.mode === 'edge'), work = out.signs.filter(s => !['mark', 'guest'].includes(s.k));
  Object.assign(out, { tips: T.length, worstTip: T.reduce((a, s) => Math.max(a, s.err), 0), tipsOver2: T.filter(s => s.err > 2).length, tipsOver44: T.filter(s => s.err > 44).length,
    onStem: T.filter(s => s.mode === 'far').length, longestStem: T.reduce((a, s) => Math.max(a, s.stem || 0), 0), stemLoose: T.filter(s => s.mode === 'far' && (s.stemToPlank > 1.5 || s.stemStart > 1.5 || !s.stemShown)).length,
    tipsUnder: T.filter(s => s.under).length,
    edges: Eg.length, worstBearing: Eg.reduce((a, s) => Math.max(a, s.bearingErr), 0), worstSlide: Eg.reduce((a, s) => Math.max(a, s.slide), 0), edgeNoArrow: Eg.filter(s => !s.arrowShown).length, edgeOutside: Eg.filter(s => s.why === 'outside').length, edgeUnder: Eg.filter(s => /^under/.test(s.why)).length, edgeButInView: Eg.filter(s => s.why === 'in view' && s.P[0] > 12 && s.P[0] < W_ - 12 && s.P[1] > 12 && s.P[1] < H_ - 12).length,
    worstSlideOutside: Eg.filter(s => s.why === 'outside').reduce((a, s) => Math.max(a, s.slide), 0),
    underUI: S.filter(s => s.underUI && s.underUI.length).length, leastHeight: S.reduce((a, s) => Math.min(a, s.h), 1e9), noSign: out.signs.filter(s => s.mode === 'none' && !['mark', 'guest'].includes(s.k)).map(s => s.k + ': ' + s.why),
    outside: S.filter(s => !s.inside).length, leastMargin: S.reduce((a, s) => Math.min(a, s.margin), 1e9), workOn: work.length, workNoSign: work.filter(s => s.mode === 'none').length, workTip: work.filter(s => s.err !== undefined).length, workEdge: work.filter(s => s.mode === 'edge').length });
  if (A.brief) delete out.signs; else out.ui = UI.map(u => u.id);
  return JSON.stringify(out); })()
