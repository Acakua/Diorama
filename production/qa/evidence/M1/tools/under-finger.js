// M1: what a press at a point of the page would land on. A shoot.mjs step: {file: 'under-finger.js', args: [x, y]}. Reads only.
(() => { const [x, y] = ARGS, el = document.elementFromPoint(x, y), D = __dao; let job = null;
  try { job = D.job && D.job.at ? D.job.at(x, y) : null; } catch (e) { job = String(e).slice(0, 80); }
  return JSON.stringify({ el: el ? (el.id || el.className || el.tagName) : null, tag: el && el.tagName, job }); })()
