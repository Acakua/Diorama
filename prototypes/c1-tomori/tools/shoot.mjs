#!/usr/bin/env node
// C1 capture driver (after B11's): talks to the playtest browser that "playtest.mjs start" opened on PT_PORT (9383).
//   node prototypes/c1-tomori/tools/shoot.mjs <plan.json>
// plan: [{go: url, ready?, settle?} | {eval: js, label?} | {file: path, args?} | {shot: path, quality?, clip?} | {wait: ms} | {size: [w, h]}]
// Every result is one JSON line. {file, args}: the file's text is evaluated with `ARGS` replaced by the JSON of args.
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname } from 'node:path';
const PORT = +(process.env.PT_PORT || 9383);
const sleep = ms => new Promise(r => setTimeout(r, ms));
const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const tab = list.find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((ok, bad) => { ws.onopen = ok; ws.onerror = () => bad(new Error('cdp connect failed')); });
let id = 0; const wait = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && wait.has(m.id)) { const w = wait.get(m.id); wait.delete(m.id); m.error ? w.bad(new Error(m.error.message)) : w.ok(m.result); } };
const send = (method, params = {}) => new Promise((ok, bad) => { const i = ++id; wait.set(i, { ok, bad }); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = async expr => {
  const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
  return r.result.value;
};
const GAME_READY = '!!(window.__dao&&window.__dao.V&&window.__dao.V.vrm&&window.__dao.anim&&window.__dao.anim.smallArt&&window.__dao.anim.propArt)';
const plan = JSON.parse(readFileSync(process.argv[2], 'utf8'));
for (const step of plan) {
  try {
    if (step.go) {
      await send('Page.enable');
      await send('Network.enable');
      await send('Network.setCacheDisabled', { cacheDisabled: true }); // python's http.server sends no Cache-Control
      await send('Page.navigate', { url: step.go });
      let ok = false;
      for (let i = 0; i < 240 && !ok; i++) { await sleep(500); try { ok = await evaluate(step.ready || GAME_READY); } catch {} }
      await sleep(step.settle ?? 2500);
      console.log(JSON.stringify({ go: step.go, ready: ok }));
    } else if (step.size) {
      await send('Emulation.setDeviceMetricsOverride', { width: step.size[0], height: step.size[1], deviceScaleFactor: 1, mobile: false });
      console.log(JSON.stringify({ size: step.size }));
    } else if (step.eval || step.file) {
      let code = step.eval || readFileSync(step.file, 'utf8');
      if (step.args !== undefined) code = code.replaceAll('ARGS', JSON.stringify(step.args));
      const value = await evaluate(code);
      if (!step.quiet) console.log(JSON.stringify({ eval: step.label || (step.file || step.eval).slice(0, 60), value }));
    } else if (step.wait) {
      await sleep(step.wait);
    } else if (step.shot) {
      mkdirSync(dirname(step.shot), { recursive: true });
      const png = /\.png$/i.test(step.shot);
      const r = await send('Page.captureScreenshot', { format: png ? 'png' : 'jpeg', ...(png ? {} : { quality: step.quality || 90 }), ...(step.clip ? { clip: { ...step.clip, scale: 1 } } : {}) });
      writeFileSync(step.shot, Buffer.from(r.data, 'base64'));
      console.log(JSON.stringify({ shot: step.shot }));
    }
  } catch (e) { console.log(JSON.stringify({ error: String(e.message).slice(0, 900), step: JSON.stringify(step).slice(0, 200) })); }
}
ws.close();
process.exit(0);
