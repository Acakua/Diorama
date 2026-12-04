#!/usr/bin/env node
// U1 capture driver (after B11's): talks to the headless browser that "playtest.mjs start" opened on PT_PORT (9384).
//   node shoot.mjs <plan.json>
// plan steps: {go: url, ready?, settle?} | {size: [w, h, dpr?]} | {eval: js} | {file: path, args?} | {click: css}
//           | {shot: path, quality?, clip?: [x, y, w, h], scale?} | {wait: ms}; every result is one JSON line.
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
ws.onmessage = e => {
  const m = JSON.parse(e.data);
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
ws.close();
process.exit(0);
