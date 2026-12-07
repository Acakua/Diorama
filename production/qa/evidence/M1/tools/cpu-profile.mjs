#!/usr/bin/env node
// M1: a CPU profile of hand-driven frames of the page in the headless test browser (PT_PORT), summed by function.
//   node cpu-profile.mjs <frames> <level> [out.json]
// The page's own shadow rhythm is kept (perf.drive(1e-6) makes the frames "bench" frames). Self time per function, in ms per frame; the functions of the
// inline module carry the line of dao-coi-nuoc.html they start on. Observations only.
import { writeFileSync } from 'node:fs';
const PORT = +(process.env.PT_PORT || 9390), frames = +(process.argv[2] || 300), level = process.argv[3] || 'low', outFile = process.argv[4];
const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const tab = list.find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((ok, bad) => { ws.onopen = ok; ws.onerror = () => bad(new Error('cdp connect failed')); });
let id = 0; const waiting = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && waiting.has(m.id)) { const w = waiting.get(m.id); waiting.delete(m.id); m.error ? w.bad(new Error(m.error.message)) : w.ok(m.result); } };
const send = (method, params = {}) => new Promise((ok, bad) => { const i = ++id; waiting.set(i, { ok, bad }); ws.send(JSON.stringify({ id: i, method, params })); });
const evaluate = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
await send('Profiler.enable'); await send('Profiler.setSamplingInterval', { interval: 100 });
await evaluate(`__dao.perf.setQ(${JSON.stringify(level)});__dao.perf.drive(1e-6);__dao.bench(30);1`);
await send('Profiler.start');
const wall = await evaluate(`(()=>{const t=performance.now();let last=0;for(let i=0;i<${frames};i++){last=__dao.bench(1)}return JSON.stringify({ms:(performance.now()-t)/${frames},calls:last.calls,tris:last.tris})})()`);
const { profile } = await send('Profiler.stop');
await evaluate('__dao.perf.drive(0);1');
const byId = new Map(profile.nodes.map(n => [n.id, n])), self = new Map(), parent = new Map();
for (const n of profile.nodes) for (const c of n.children || []) parent.set(c, n.id);
const dt = profile.timeDeltas, total = dt.reduce((a, b) => a + b, 0);
profile.samples.forEach((s, i) => self.set(s, (self.get(s) || 0) + dt[i]));
const name = n => { const c = n.callFrame, file = (c.url || '').split('/').pop().split('?')[0] || '(native)'; return `${c.functionName || '(anonymous)'} @ ${file}:${c.lineNumber + 1}`; };
const fn = new Map();
for (const [nid, us] of self) { const n = byId.get(nid), k = name(n); fn.set(k, (fn.get(k) || 0) + us); }
// inclusive time of the few functions the frame is made of: walk every sample's stack once
const incl = new Map();
for (const [nid, us] of self) { const seen = new Set(); for (let p = nid; p !== undefined; p = parent.get(p)) { const k = name(byId.get(p)); if (!seen.has(k)) { seen.add(k); incl.set(k, (incl.get(k) || 0) + us); } } }
const perFrame = us => +(us / 1000 / frames).toFixed(4);
const top = [...fn].sort((a, b) => b[1] - a[1]).slice(0, 70).map(([k, us]) => [k, perFrame(us)]);
const inc = [...incl].sort((a, b) => b[1] - a[1]).slice(0, 90).map(([k, us]) => [k, perFrame(us)]);
const out = { frames, level, wall: JSON.parse(wall), sampledMsPerFrame: perFrame(total), self: top, inclusive: inc };
if (outFile) writeFileSync(outFile, JSON.stringify(out, null, 1));
console.log(JSON.stringify(out));
ws.close();
