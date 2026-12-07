// D1: the cursor the scene shows under the real mouse: over Nimbus, the windmill, a workplace (the wood pile) and empty sky. One session, 1600 x 900.
//   node hover.mjs   (needs the test browser on port 9387 with the grown test island loaded)
const PORT = 9387, sleep = ms => new Promise(r => setTimeout(r, ms));
const list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json();
const ws = new WebSocket(list.find(t => t.type === 'page').webSocketDebuggerUrl);
await new Promise(ok => { ws.onopen = ok; });
let id = 0; const wait = new Map();
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); } };
const send = (method, params = {}) => new Promise(ok => { const i = ++id; wait.set(i, ok); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async x => { const m = await send('Runtime.evaluate', { expression: x, returnByValue: true, awaitPromise: true }); return m.result && m.result.result ? m.result.result.value : JSON.stringify(m); };
await send('Emulation.setDeviceMetricsOverride', { width: 1600, height: 900, deviceScaleFactor: 1, mobile: false }); await sleep(600);
const where = JSON.parse(await ev(`(()=>{const D=__dao,cam=D.underCamera,pr=(x,y,z)=>{const v=cam.position.clone().set(x,y,z).project(cam);return [Math.round((v.x*.5+.5)*innerWidth),Math.round((-v.y*.5+.5)*innerHeight)]};
  let top=D.P.root;while(top.parent)top=top.parent;let island=null;top.traverse(o=>{if(o.name==='path ribbon')island=o.parent});const S=D.crit2.sheep,hub=D.place.mill.hub.getWorldPosition(cam.position.clone()),w=D.spots.find(q=>q.k==='wood');
  return JSON.stringify({sheep:pr(S.x,S.y+island.position.y,S.z),mill:pr(hub.x,hub.y,hub.z),wood:pr(w.p0.x,w.p0.y+island.position.y,w.p0.z),sky:[1500,860]})})()`));
const out = {};
for (const [name, p] of Object.entries(where)) { await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: p[0] - 3, y: p[1] - 3 }); await sleep(60); await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: p[0], y: p[1] }); await sleep(200);
  out[name] = { at: p, cursor: await ev("document.getElementById('w').style.cursor"), top: await ev(`(()=>{const e=document.elementFromPoint(${p[0]},${p[1]});return e&&(e.id||e.className||e.tagName)})()`), pet: await ev(`__dao.pet.at(${p[0]},${p[1]},10)`), spot: await ev(`(__dao.spotAt(${p[0]},${p[1]},false,10)||{k:''}).k`) }; }
console.log(JSON.stringify(out)); ws.close(); process.exit(0);
