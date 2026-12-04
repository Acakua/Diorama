// U1 contrast audit, run inside the prototype page. For every visible run of text it composites the stack of
// backgrounds under it; where the stack is not opaque it uses the picture behind (the brightest pixels under light
// text, the darkest under dark text), so the number is the worst case for that scene, not an average.
(async () => {
  const vw = innerWidth, vh = innerHeight;
  const parse = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return [0, 0, 0, 0]; const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p[3] === undefined ? 1 : p[3]]; };
  const over = (top, under) => { const a = top[3]; return [0, 1, 2].map(i => top[i] * a + under[i] * (1 - a)).concat(1); };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const hex = c => '#' + [0, 1, 2].map(i => Math.round(c[i]).toString(16).padStart(2, '0')).join('');

  // the picture, drawn as the page draws it (background-size: cover, centred)
  const plate = document.getElementById('plate');
  const url = (getComputedStyle(plate).backgroundImage.match(/url\("?([^")]+)"?\)/) || [])[1];
  const canvas = document.createElement('canvas');
  canvas.width = vw; canvas.height = vh;
  const g = canvas.getContext('2d', { willReadFrequently: true });
  if (url) {
    const img = new Image();
    img.src = url;
    await img.decode();
    const pr = plate.getBoundingClientRect(), k = Math.max(pr.width / img.naturalWidth, pr.height / img.naturalHeight);
    const w = img.naturalWidth * k, h = img.naturalHeight * k;
    g.drawImage(img, pr.left + (pr.width - w) / 2, pr.top + (pr.height - h) / 2, w, h);
  }
  const night = document.body.dataset.time === 'night';
  const scene = (r, wantBright) => {
    const x = Math.max(0, Math.floor(r.left)), y = Math.max(0, Math.floor(r.top));
    const w = Math.max(1, Math.min(vw - x, Math.ceil(r.width))), h = Math.max(1, Math.min(vh - y, Math.ceil(r.height)));
    const d = g.getImageData(x, y, w, h).data, px = [];
    for (let i = 0; i < d.length; i += 4 * Math.max(1, Math.floor(d.length / 4 / 1500))) px.push([d[i], d[i + 1], d[i + 2]]);
    px.sort((a, b) => lum(a) - lum(b));
    return px[Math.min(px.length - 1, Math.floor(px.length * (wantBright ? 0.95 : 0.05)))].concat(1);
  };
  const seen = el => {
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (cs.visibility === 'hidden' || r.width < 1 || r.height < 1 || r.right <= 0 || r.bottom <= 0 || r.left >= vw || r.top >= vh) return false;
    for (let p = el; p; p = p.parentElement) {
      const pc = getComputedStyle(p);
      if (pc.display === 'none' || +pc.opacity < 0.05) return false;
      if (p !== el && /(auto|scroll|hidden)/.test(pc.overflowY)) { const pr = p.getBoundingClientRect(); if (r.bottom <= pr.top + 1 || r.top >= pr.bottom - 1) return false; }
    }
    return true;
  };
  const rows = new Map();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    if (!n.nodeValue.trim()) continue;
    const el = n.parentElement;
    if (el.closest('#dev, script, style, .sr') || !seen(el)) continue;
    const cs = getComputedStyle(el);
    let fg = parse(cs.color), opacity = 1;
    const stack = [];
    let surface = 'cảnh', solid = false;
    for (let p = el; p; p = p.parentElement) {
      const pc = getComputedStyle(p);
      opacity *= +pc.opacity;
      let bg = parse(pc.backgroundColor);
      // a painted plank or button is a gradient: its last stop is the body the words sit on
      const stops = pc.backgroundImage.includes('gradient') ? pc.backgroundImage.match(/rgba?\([^)]+\)/g) : null;
      if (stops) bg = over(parse(stops[stops.length - 1]), bg[3] > 0 ? bg : [0, 0, 0, 0]).slice(0, 3).concat(Math.max(bg[3], parse(stops[stops.length - 1])[3]));
      if (bg[3] > 0 && !solid) stack.push(bg);
      if (bg[3] >= 0.999) solid = true;
      if (surface === 'cảnh') surface = p.classList.contains('paper') ? 'giấy' : p.classList.contains('glass') ? 'kính' : p.classList.contains('sign') ? 'biển gỗ' : surface;
    }
    const range = document.createRange();
    range.selectNodeContents(n);
    const r = range.getBoundingClientRect();
    const opaque = stack.length && stack[stack.length - 1][3] >= 0.999;
    const light = lum(fg) > 0.4;
    let under = opaque ? stack.pop() : scene(r, light);
    for (let i = stack.length - 1; i >= 0; i--) under = over(stack[i], under);
    fg = over([fg[0], fg[1], fg[2], fg[3] * opacity], under);
    const px = parseFloat(cs.fontSize), bold = +cs.fontWeight >= 600;
    const big = px >= 24 || (px >= 18.66 && bold);
    const disabled = !!el.closest('button:disabled, [aria-disabled="true"]');
    const onScene = surface === 'cảnh';
    const c = +ratio(fg, under).toFixed(2);
    const key = [surface, hex(fg), hex(under), px, disabled, big].join('|');
    const had = rows.get(key);
    if (!had || c < had.ratio) rows.set(key, { surface, text: n.nodeValue.trim().slice(0, 26), fg: hex(fg), bg: hex(under), px, ratio: c, need: big ? 3 : 4.5, disabled, shadow: onScene && cs.textShadow !== 'none' });
  }
  const list = [...rows.values()].sort((a, b) => a.ratio - b.ratio);
  const failing = list.filter(x => !x.disabled && x.ratio < x.need);
  return { scene: new URLSearchParams(location.search).get('s'), view: [vw, vh], night, runs: list.length, least: list.find(x => !x.disabled), lowest: list.slice(0, 6), failing, pass: failing.length === 0 };
})()
