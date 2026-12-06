#!/usr/bin/env node
// U1i capture driver (U1's, plus page errors): talks to the headless browser that "playtest.mjs start" opened on PT_PORT (9384).
//   node shoot.mjs <plan.json>
// plan steps: {go: url, ready?, settle?} | {size: [w, h, dpr?]} | {eval: js} | {file: path, args?} | {click: css}
//           | {shot: path, quality?, clip?: [x, y, w, h], scale?} | {wait: ms}; every result is one JSON line.
// đợt 3 adds real input: {tap: [x, y]} | {drag: [[x, y], ...], steps?, hold?, shot?} | {touchMode: bool} | {touch: [[x, y], ...]} (one point: a tap).
// đợt 4: {sweepEls: [...], holdEval: js, holdLabel?} evaluates js while the finger (or the button) is still down, after the picture.
// A .png path is written as PNG (icon sheets), anything else as JPEG.
import { readFileSync, writeFileSync } from 'node:fs';
const PORT = +(process.env.PT_PORT || 9384);
const sleep = ms => new Promise(r => setTimeout(r, ms));
const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const tab = list.find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((ok, bad) => { ws.onopen = ok; ws.onerror = () => bad(new Error('cdp connect failed')); });
let id = 0;
const waiting = new Map();
const pageErrors = [];
ws.onmessage = e => {
  const m = JSON.parse(e.data);
  // U1i: page errors are kept and printed as the last line, so a broken page cannot pass for a slow one
  if (m.method === 'Runtime.exceptionThrown') pageErrors.push(String(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text).slice(0, 400));
  if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') pageErrors.push('console.error: ' + m.params.args.map(a => a.value ?? a.description ?? '').join(' ').slice(0, 300));
  if (m.id && waiting.has(m.id)) {
    const w = waiting.get(m.id);
    waiting.delete(m.id);
    m.error ? w.bad(new Error(m.error.message)) : w.ok(m.result);
  }
};
const send = (method, params = {}) => new Promise((ok, bad) => {
  const i = ++id;
  waiting.set(i, { ok, bad });
  ws.send(JSON.stringify({ id: i, method, params }));
});
const evaluate = async expr => {
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
  return r.result.value;
};
const GAME_READY = '!!(window.__dao&&window.__dao.V&&window.__dao.V.vrm)';
const plan = JSON.parse(readFileSync(process.argv[2], 'utf8'));
await send('Runtime.enable');
for (const step of plan) {
  try {
    if (step.go) {
      await send('Page.enable');
      await send('Network.enable');
      await send('Network.setCacheDisabled', { cacheDisabled: true }); // python's http.server sends no Cache-Control
      await send('Page.navigate', { url: step.go });
      let ok = false;
      const ready = step.ready === 'game' ? GAME_READY : (step.ready || 'document.readyState==="complete"');
      for (let i = 0; i < 240 && !ok; i++) {
        await sleep(250);
        try { ok = await evaluate(ready); } catch {}
      }
      await sleep(step.settle ?? 600);
      console.log(JSON.stringify({ go: step.go, ready: ok }));
    } else if (step.size) {
      const [width, height, dpr = 1] = step.size;
      await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: dpr, mobile: false });
      await sleep(350);
      console.log(JSON.stringify({ size: step.size }));
    } else if (step.eval || step.file) {
      let code = step.eval || readFileSync(step.file, 'utf8');
      if (step.args !== undefined) code = code.replaceAll('ARGS', JSON.stringify(step.args));
      const value = await evaluate(code);
      if (!step.quiet) console.log(JSON.stringify({ eval: step.label || (step.file || step.eval).slice(0, 60), value }));
    } else if (step.click) {
      const value = await evaluate(`(() => { const el = document.querySelector(${JSON.stringify(step.click)}); if (!el) return false; el.click(); return true })()`);
      await sleep(step.settle ?? 350);
      console.log(JSON.stringify({ click: step.click, value }));
    } else if (step.tap) {   // đợt 3: a real mouse press and release at a point of the page
      const [x, y] = step.tap;
      await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y });
      await send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
      await sleep(50);
      await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
      await sleep(step.settle ?? 120);
      console.log(JSON.stringify({ tap: step.tap }));
    } else if (step.drag) {   // a real mouse drag through the given points: [[x, y], ...]; hold: ms to stay on the last point before release
      const pts = step.drag, n = step.steps || 10;
      await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: pts[0][0], y: pts[0][1] });
      await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: pts[0][0], y: pts[0][1], button: 'left', clickCount: 1 });
      for (let i = 1; i < pts.length; i++) for (let k = 1; k <= n; k++) {
        await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k / n, y: pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k / n, button: 'left', buttons: 1 });
        await sleep(16);
      }
      if (step.shot) { await sleep(step.hold ?? 150); const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 90 }); writeFileSync(step.shot, Buffer.from(r.data, 'base64')); }
      else if (step.hold) await sleep(step.hold);
      const last = pts[pts.length - 1];
      await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: last[0], y: last[1], button: 'left', clickCount: 1 });
      await sleep(step.settle ?? 120);
      console.log(JSON.stringify({ drag: pts.length }));
    } else if (step.touch) {   // a finger: one point is a tap, several are a drag ([[x, y], ...]); needs {touchMode: true} first
      const pts = step.touch, n = step.steps || 8, P = (x, y) => [{ x, y, id: 1, radiusX: 11, radiusY: 11, force: 1 }];
      await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: P(pts[0][0], pts[0][1]) });
      await sleep(40);
      for (let i = 1; i < pts.length; i++) for (let k = 1; k <= n; k++) {
        await send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: P(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k / n, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k / n) });
        await sleep(16);
      }
      if (step.shot) { await sleep(step.hold ?? 150); const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 90 }); writeFileSync(step.shot, Buffer.from(r.data, 'base64')); }
      else if (step.hold) await sleep(step.hold);
      await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      await sleep(step.settle ?? 120);
      console.log(JSON.stringify({ touch: pts.length }));
    } else if (step.pressEl) {   // a real press (mouse, or a finger with finger: true) on the middle of the first visible element matching css whose text has `has`
      const p = await evaluate(`(() => { const q = [...document.querySelectorAll(${JSON.stringify(step.pressEl)})].filter(b => !b.hidden && b.style.visibility !== 'hidden' && b.getBoundingClientRect().width > 0).find(b => b.innerText.includes(${JSON.stringify(step.has || '')})); if (!q) return null; const r = q.getBoundingClientRect(), at = ${JSON.stringify(step.at || [0.5, 0.5])}; return [Math.round(r.left + r.width * at[0]), Math.round(r.top + r.height * at[1])] })()`);
      if (p && step.finger) { await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: p[0], y: p[1], id: 1, radiusX: 11, radiusY: 11, force: 1 }] }); await sleep(40); await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); }
      else if (p) { await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: p[0], y: p[1] }); await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: p[0], y: p[1], button: 'left', clickCount: 1 }); await sleep(50); await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: p[0], y: p[1], button: 'left', clickCount: 1 }); }
      await sleep(step.settle ?? 120);
      console.log(JSON.stringify({ pressEl: step.pressEl, at: p }));
    } else if (step.sweepEls) {   // a real drag (mouse, or a finger with finger: true) through the middles of the elements matched now, in the order given
      const pts = await evaluate(`(${JSON.stringify(step.sweepEls)}).map(q => { const b = [...document.querySelectorAll(q)].find(b => !b.hidden && b.style.visibility !== 'hidden' && b.getBoundingClientRect().width > 0); if (!b) return null; const r = b.getBoundingClientRect(); return [Math.round(r.left + r.width / 2), Math.round(r.top + r.height / 2)] })`);
      const n = step.steps || 10, ok = pts.every(Boolean), P = (x, y) => [{ x, y, id: 1, radiusX: 11, radiusY: 11, force: 1 }];
      const at = (i, k) => [pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * k / n, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * k / n];
      if (ok && step.finger) { await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: P(pts[0][0], pts[0][1]) }); await sleep(40);
        for (let i = 1; i < pts.length; i++) for (let k = 1; k <= n; k++) { const q = at(i, k); await send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: P(q[0], q[1]) }); await sleep(16); } }
      else if (ok) { await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: pts[0][0], y: pts[0][1] }); await send('Input.dispatchMouseEvent', { type: 'mousePressed', x: pts[0][0], y: pts[0][1], button: 'left', clickCount: 1 });
        for (let i = 1; i < pts.length; i++) for (let k = 1; k <= n; k++) { const q = at(i, k); await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: q[0], y: q[1], button: 'left', buttons: 1 }); await sleep(16); } }
      if (ok && step.shot) { await sleep(step.hold ?? 150); const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 90 }); writeFileSync(step.shot, Buffer.from(r.data, 'base64')); } else if (step.hold) await sleep(step.hold);
      if (ok && step.holdEval) console.log(JSON.stringify({ eval: step.holdLabel || 'held', value: await evaluate(step.holdEval) }));   // đợt 4: what the page shows while the finger is still down
      if (ok && step.finger) await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
      else if (ok) { const l = pts[pts.length - 1]; await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: l[0], y: l[1], button: 'left', clickCount: 1 }); }
      await sleep(step.settle ?? 120);
      console.log(JSON.stringify({ sweepEls: step.sweepEls, at: pts }));
    } else if (step.touchMode !== undefined) {
      await send('Emulation.setTouchEmulationEnabled', { enabled: !!step.touchMode, maxTouchPoints: 5 });
      await send('Emulation.setEmitTouchEventsForMouse', { enabled: false });
      console.log(JSON.stringify({ touchMode: !!step.touchMode }));
    } else if (step.wait) {
      await sleep(step.wait);
    } else if (step.shot) {
      const png = step.shot.endsWith('.png');
      const params = png ? { format: 'png' } : { format: 'jpeg', quality: step.quality || 90 };
      if (step.clip) params.clip = { x: step.clip[0], y: step.clip[1], width: step.clip[2], height: step.clip[3], scale: step.scale || 1 };
      if (step.full) params.captureBeyondViewport = true;
      const r = await send('Page.captureScreenshot', params);
      writeFileSync(step.shot, Buffer.from(r.data, 'base64'));
      console.log(JSON.stringify({ shot: step.shot }));
    }
  } catch (e) {
    console.log(JSON.stringify({ error: String(e.message).slice(0, 600), step: JSON.stringify(step).slice(0, 160) }));
  }
}
if (pageErrors.length) console.log(JSON.stringify({ pageErrors: [...new Set(pageErrors)].slice(0, 12) }));
ws.close();
process.exit(0);
