// M1: what lies under a row of the page. A shoot.mjs step: {file: 'row-elements.js', args: {ys: [..], step}}. Reads only.
(() => { const out = {}; for (const y of ARGS.ys) { const row = []; let last = '';
    for (let x = 4; x < innerWidth; x += ARGS.step || 12) { const el = document.elementFromPoint(x, y), n = el ? (el.id || String(el.className || el.tagName).slice(0, 22)) : '-';
      if (n !== last) { row.push(x + ':' + n + ':' + (el ? getComputedStyle(el).touchAction : '')); last = n; } }
    out[y] = row; }
  return JSON.stringify(out); })()
