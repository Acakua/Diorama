#!/usr/bin/env node
// Playtest driver: lets a worker (or the orchestrator) play dao-coi-nuoc.html in a headless Chrome,
// one shell command per action, like a player with a mouse. No npm packages: Chrome DevTools
// Protocol over Node's built-in WebSocket.
//
//   node tools/orchestra/playtest.mjs start <run-name> [--fresh] [--keep-save]
//   node tools/orchestra/playtest.mjs look [label]        screenshot + visible text + numbered buttons
//   node tools/orchestra/playtest.mjs click <n | text>    click button n from the last look, or by its text/label
//   node tools/orchestra/playtest.mjs click-at <x> <y>    click a point of the screenshot (the 3D scene)
//   node tools/orchestra/playtest.mjs drag <x1> <y1> <x2> <y2>   drag (orbit the camera)
//   node tools/orchestra/playtest.mjs wheel <x> <y> <dy>  mouse wheel (zoom, or scroll a panel)
//   node tools/orchestra/playtest.mjs type <text>         type into the focused field
//   node tools/orchestra/playtest.mjs key <Key>           press a key (Escape, Enter, Tab, ...)
//   node tools/orchestra/playtest.mjs wait <seconds>      let real time pass at the current speed (max 120)
//   node tools/orchestra/playtest.mjs skip <island-minutes>  fast-forward at 30x, then restore the speed
//   node tools/orchestra/playtest.mjs state               numbers behind the HUD (for bug reports only)
//   node tools/orchestra/playtest.mjs eval <js>           ORCHESTRATOR ONLY (testers never use it)
//   node tools/orchestra/playtest.mjs eval-file <path>    ORCHESTRATOR ONLY: the same, with the script read from a file (no shell quoting)
//   node tools/orchestra/playtest.mjs reload              ORCHESTRATOR ONLY: load the page again with the same save
//   node tools/orchestra/playtest.mjs away <hours>        ORCHESTRATOR ONLY: close the page, let that many real hours pass for the save, open it again
//   node tools/orchestra/playtest.mjs with-save <path>    ORCHESTRATOR ONLY: close the page, run a script file that edits localStorage, open it again
//   node tools/orchestra/playtest.mjs stop              close Chrome (and the server if start began it)
//
// Screenshots go to .orchestra/playtest/<run-name>/NN-<label>.jpg (1600x900).
// PT_WEB sets the web server port (default 8765). From a git worktree, PT_WEB=8766 makes start serve that worktree.
// Helpers in tools/orchestra emit observations, never verdicts.
import { spawn, execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const BASE = join(ROOT, '.orchestra', 'playtest');
const PORT = +(process.env.PT_PORT || 9334), WEB = +(process.env.PT_WEB || 8765), W = +(process.env.PT_W || 1600), H = +(process.env.PT_H || 900); // PT_W/PT_H set the viewport; PT_PORT lets the orchestrator run a second browser beside a tester's
const CUR = join(BASE, PORT === 9334 ? 'current.json' : `current-${PORT}.json`);
const PAGE = `http://localhost:${WEB}/dao-coi-nuoc.html`;
const CHROMES = [
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
];
const sleep = ms => new Promise(r => setTimeout(r, ms));
const die = m => { console.error('playtest: ' + m); process.exit(1); };

const readCur = () => (existsSync(CUR) ? JSON.parse(readFileSync(CUR, 'utf8')) : null);
const writeCur = c => writeFileSync(CUR, JSON.stringify(c, null, 2));

async function up(url) { try { const r = await fetch(url, { signal: AbortSignal.timeout(1500) }); return r.ok; } catch { return false; } }

/** One CDP session to the game tab; closed after each command. */
async function connect() {
  let list;
  try { list = await (await fetch(`http://127.0.0.1:${PORT}/json`)).json(); }
  catch { die('no browser running; run "start <run-name>" first'); }
  const tab = list.find(t => t.type === 'page');
  if (!tab) die('the browser has no page');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise((ok, bad) => { ws.onopen = ok; ws.onerror = () => bad(new Error('cdp connect failed')); });
  let id = 0; const wait = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && wait.has(m.id)) { const w = wait.get(m.id); wait.delete(m.id); m.error ? w.bad(new Error(m.error.message)) : w.ok(m.result); } };
  const send = (method, params = {}) => new Promise((ok, bad) => { const i = ++id; wait.set(i, { ok, bad }); ws.send(JSON.stringify({ id: i, method, params })); });
  const evaluate = async (expr) => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text);
    return r.result.value;
  };
  return { send, evaluate, close: () => ws.close() };
}

async function navigate(c, url) {
  await c.send('Page.enable');
  await c.send('Page.navigate', { url });
  for (let i = 0; i < 100; i++) { await sleep(200); try { if (await c.evaluate('document.readyState') === 'complete') return; } catch {} }
}

async function waitGame(c) {
  for (let i = 0; i < 180; i++) {
    await sleep(500);
    try { if (await c.evaluate('!!(window.__dao && window.__dao.V && window.__dao.V.vrm)')) { await sleep(2500); return true; } } catch {}
  }
  return false;
}

const LOOK_JS = `(() => {
  const vis = el => { const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false;
    for (let e = el; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity === 0) return false; }
    return true; };
  const els = [...document.querySelectorAll('button,[role=button],a[href],input,select,summary,[role=tab]')].filter(vis);
  const label = el => (el.getAttribute('aria-label') || el.innerText || el.value || el.title || el.placeholder || el.tagName).replace(/\\s+/g, ' ').trim().slice(0, 70);
  window.__pt = els; window.__ptL = els.map(label); // labels too: the ledger re-renders and replaces the elements
  const btns = els.map((el, i) => { const r = el.getBoundingClientRect(); const st = [];
    if (el.disabled) st.push('disabled'); if (el.getAttribute('aria-pressed') === 'true' || el.getAttribute('aria-selected') === 'true') st.push('on');
    if (el.tagName === 'INPUT') st.push('field ' + (el.type || 'text'));
    if (r.bottom < 0 || r.top > innerHeight) st.push('scrolled out of view; click scrolls to it');
    return '[' + (i + 1) + '] ' + label(el) + (st.length ? ' (' + st.join(', ') + ')' : '') + ' @' + Math.round(r.x + r.width / 2) + ',' + Math.round(r.y + r.height / 2); });
  const text = document.body.innerText.replace(/[ \\t]+/g, ' ').replace(/\\n\\s*\\n+/g, '\\n').trim();
  return { text: text.length > 6000 ? text.slice(0, 6000) + '\\n…(cut)' : text, btns };
})()`;

async function shot(c, label) {
  const cur = readCur();
  cur.n = (cur.n || 0) + 1; writeCur(cur);
  const name = String(cur.n).padStart(2, '0') + '-' + (label || 'look').replace(/[^\w-]+/g, '-').slice(0, 40) + '.jpg';
  const r = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 80 });
  const p = join(cur.dir, name); writeFileSync(p, Buffer.from(r.data, 'base64'));
  return p;
}

async function look(c, label) {
  const p = await shot(c, label);
  const l = await c.evaluate(LOOK_JS);
  console.log('SCREENSHOT: ' + p.replace(ROOT + '\\', '').replace(/\\/g, '/'));
  console.log('--- visible text ---\n' + l.text);
  console.log('--- buttons (click <n>) ---\n' + l.btns.join('\n'));
}

async function mouse(c, x, y, type = 'click') {
  await c.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y });
  await c.send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
  await sleep(60);
  await c.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
}

const CLOCK_JS = `(() => { const t = (document.getElementById('clock')?.textContent || '0:0').split(':'); const d = window.__dao?.W?.day || 1;
  return d * 1440 + (+t[0]) * 60 + (+t[1]); })()`;
const SPEED_JS = `(document.querySelector('.speed button[aria-pressed="true"]')?.dataset.s) || '1'`;
const speedBtn = s => `(() => { const b = document.querySelector('.speed button[data-s="${s}"]'); if (!b) return null; b.scrollIntoView({block:'nearest'}); const r = b.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; })()`;

async function start(name, flags) {
  if (!name) die('start needs a run name, e.g. start GD1-R1-p1');
  if (await up(`http://127.0.0.1:${PORT}/json/version`)) die('a playtest browser is already running; run "stop" first');
  const dir = join(BASE, name.replace(/[^\w.-]+/g, '-'));
  mkdirSync(dir, { recursive: true });
  let serverPid = 0;
  if (!(await up(`http://localhost:${WEB}/`))) {
    const s = spawn('python', ['-m', 'http.server', String(WEB)], { cwd: ROOT, detached: true, stdio: 'ignore', windowsHide: true });
    s.unref(); serverPid = s.pid;
    for (let i = 0; i < 40 && !(await up(`http://localhost:${WEB}/`)); i++) await sleep(250);
  }
  const exe = CHROMES.find(existsSync) || die('no Chrome or Edge found');
  const profile = join(BASE, PORT === 9334 ? 'profile' : `profile-${PORT}`);
  if (flags.includes('--fresh') && !flags.includes('--keep-save')) rmSync(profile, { recursive: true, force: true });
  const ch = spawn(exe, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, `--window-size=${W},${H}`,
    // PT_ANGLE=swiftshader draws on the CPU: a stand-in for a weak GPU when judging cost (orchestrator only)
    '--ignore-gpu-blocklist', '--enable-gpu', `--use-angle=${process.env.PT_ANGLE || 'd3d11'}`,
    ...(process.env.PT_ANGLE === 'swiftshader' ? ['--enable-unsafe-swiftshader'] : []), '--mute-audio', '--no-first-run', '--no-default-browser-check',
    '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', 'about:blank'],
    { detached: true, stdio: 'ignore', windowsHide: true });
  ch.unref();
  writeCur({ name, dir, chromePid: ch.pid, serverPid, n: 0, started: new Date().toISOString() });
  for (let i = 0; i < 60 && !(await up(`http://127.0.0.1:${PORT}/json/version`)); i++) await sleep(250);
  const c = await connect();
  await c.send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
  if (flags.includes('--fresh')) { // a brand-new player: no save on this origin
    await navigate(c, `http://localhost:${WEB}/`);
    await c.evaluate(`(() => { for (const k of Object.keys(localStorage)) if (k.startsWith('dao-world')) localStorage.removeItem(k); return true })()`);
  }
  await navigate(c, PAGE + '?pt=' + Date.now());
  const ok = await waitGame(c);
  const gl = await c.evaluate(`(() => { try { const g = document.createElement('canvas').getContext('webgl2'); const e = g.getExtension('WEBGL_debug_renderer_info'); return g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER); } catch (e) { return 'no webgl2: ' + e.message } })()`);
  console.log(`started run "${name}" (${flags.includes('--fresh') ? 'fresh island' : 'existing save'}); renderer: ${gl}; Tomori loaded: ${ok}`);
  await look(c, 'start');
  c.close();
}

async function stop() {
  const cur = readCur();
  // Chrome may close before it answers Browser.close: never wait for that reply for long
  if (await up(`http://127.0.0.1:${PORT}/json/version`)) try { const c = await connect(); await Promise.race([c.send('Browser.close').catch(() => {}), sleep(1500)]); c.close(); } catch {}
  await sleep(800);
  if (cur?.chromePid) { try { execFileSync('taskkill', ['/PID', String(cur.chromePid), '/T', '/F'], { stdio: 'ignore' }); } catch {} }
  if (cur?.serverPid) { try { execFileSync('taskkill', ['/PID', String(cur.serverPid), '/T', '/F'], { stdio: 'ignore' }); } catch {} }
  if (existsSync(CUR)) rmSync(CUR);
  console.log('stopped' + (cur ? ` run "${cur.name}"; screenshots in ${cur.dir.replace(ROOT + '\\', '').replace(/\\/g, '/')}` : ''));
}

const [cmd, ...a] = process.argv.slice(2);
try {
  if (cmd === 'start') await start(a.find(x => !x.startsWith('--')), a);
  else if (cmd === 'stop') await stop();
  else {
    if (!readCur()) die('no run in progress; run "start <run-name>" first');
    const c = await connect();
    if (cmd === 'look') await look(c, a.join(' '));
    else if (cmd === 'click') {
      const q = a.join(' ');
      const pos = await c.evaluate(`(() => { const q = ${JSON.stringify(q)}; let el = null;
        if (/^\\d+$/.test(q)) { const i = +q - 1; el = (window.__pt || [])[i];
          if (el && !el.isConnected) { const want = (window.__ptL || [])[i]; const same = (window.__ptL || []).slice(0, i).filter(l => l === want).length;
            const lab = e => (e.getAttribute('aria-label') || e.innerText || e.value || e.title || e.placeholder || e.tagName).replace(/\\s+/g, ' ').trim().slice(0, 70);
            el = [...document.querySelectorAll('button,[role=button],a[href],input,select,summary,[role=tab]')].filter(e => lab(e) === want)[same] || null; } }
        else { const L = q.toLowerCase(); const all = [...document.querySelectorAll('button,[role=button],a[href],input,select,summary,[role=tab]')];
          const lab = e => (e.getAttribute('aria-label') || e.innerText || e.value || e.title || '').replace(/\\s+/g, ' ').trim().toLowerCase();
          const ok = e => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && getComputedStyle(e).visibility !== 'hidden'; };
          el = all.find(e => ok(e) && lab(e) === L) || all.find(e => ok(e) && lab(e).includes(L)); }
        if (!el || !el.isConnected) return null; el.scrollIntoView({ block: 'nearest' }); const r = el.getBoundingClientRect();
        return [r.x + r.width / 2, r.y + r.height / 2, (el.getAttribute('aria-label') || el.innerText || '').trim().slice(0, 60), !!el.disabled]; })()`);
      if (!pos) die(`no visible button matches "${q}"; run "look" to see the list`);
      await mouse(c, pos[0], pos[1]); await sleep(700);
      console.log(`clicked "${pos[2]}"${pos[3] ? ' (it was disabled)' : ''}; run "look" to see the result`);
    } else if (cmd === 'click-at') { await mouse(c, +a[0], +a[1]); await sleep(700); console.log(`clicked ${a[0]},${a[1]}`); }
    else if (cmd === 'drag') {
      const [x1, y1, x2, y2] = a.map(Number);
      await c.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: x1, y: y1, button: 'left', clickCount: 1 });
      for (let i = 1; i <= 12; i++) { await c.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: x1 + (x2 - x1) * i / 12, y: y1 + (y2 - y1) * i / 12, button: 'left', buttons: 1 }); await sleep(16); }
      await c.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: x2, y: y2, button: 'left', clickCount: 1 });
      console.log('dragged');
    } else if (cmd === 'wheel') { await c.send('Input.dispatchMouseEvent', { type: 'mouseWheel', x: +a[0], y: +a[1], deltaX: 0, deltaY: +a[2] }); await sleep(400); console.log('wheeled'); }
    else if (cmd === 'type') { await c.send('Input.insertText', { text: a.join(' ') }); console.log('typed'); }
    else if (cmd === 'key') {
      const k = a[0] || 'Escape';
      await c.send('Input.dispatchKeyEvent', { type: 'keyDown', key: k, code: k, windowsVirtualKeyCode: { Escape: 27, Enter: 13, Tab: 9, ' ': 32 }[k] || 0 });
      await c.send('Input.dispatchKeyEvent', { type: 'keyUp', key: k, code: k });
      console.log('pressed ' + k);
    } else if (cmd === 'wait') { const s = Math.min(120, Math.max(0, +a[0] || 5)); await sleep(s * 1000); console.log(`waited ${s} s; clock ${await c.evaluate("document.getElementById('clock')?.textContent")}`); }
    else if (cmd === 'skip') {
      const want = Math.max(1, +a[0] || 60), was = await c.evaluate(SPEED_JS), t0 = await c.evaluate(CLOCK_JS);
      const p30 = await c.evaluate(speedBtn(30)); if (p30) await mouse(c, p30[0], p30[1]);
      const end = Date.now() + 180000; let t = t0;
      while (Date.now() < end) { await sleep(250); t = await c.evaluate(CLOCK_JS); if (t - t0 >= want) break; }
      const pb = await c.evaluate(speedBtn(was)); if (pb) await mouse(c, pb[0], pb[1]);
      console.log(`skipped ${t - t0} island minutes at 30x; back to ${was}x; now day ${await c.evaluate('window.__dao?.W?.day')} ${await c.evaluate("document.getElementById('clock')?.textContent")}`);
    } else if (cmd === 'state') {
      console.log(JSON.stringify(await c.evaluate(`(() => { const W = window.__dao.W, g = window.__dao.grow; return { day: W.day, clock: document.getElementById('clock')?.textContent,
        coins: W.coins, wood: W.wood, potions: W.potions, eggs: W.eggs, fish: W.fish, pumpkins: W.stock, sent: W.sent,
        waiting: window.__dao.box?.state(),
        level: W.grow?.lv, tiers: W.grow?.t, linh: window.__dao.agent?.cur, journal: (W.journal || []).slice(0, 5) } })()`), null, 1));
    } else if (cmd === 'eval') { // orchestrator only: testers play through the UI
      console.log(JSON.stringify(await c.evaluate(a.join(' ')), null, 1));
    } else if (cmd === 'eval-file') { // orchestrator only
      console.log(JSON.stringify(await c.evaluate(readFileSync(resolve(a[0]), 'utf8')), null, 1));
    } else if (cmd === 'away') { // orchestrator only: the page closes (it saves as it goes); on a blank page of the same origin the save and its
      // basket, kitchen, night-mist and guest clocks are moved back h hours; then the game loads again and finds that much time gone
      const h = Math.max(0, +a[0] || 1);
      await navigate(c, `http://localhost:${WEB}/`);
      const moved = await c.evaluate(`(() => { try { const q = JSON.parse(localStorage.getItem('dao-world')), d = ${h} * 36e5; q.at -= d; for (const k in q.box || {}) q.box[k].at -= d; if (q.cookAt) q.cookAt -= d;
        if (q.dawn && q.dawn.at) q.dawn.at -= d; // I2: the mist gathers by the wall clock too
        if (q.guest) for (const f of ['from', 'till', 'next']) if (q.guest[f]) q.guest[f] -= d; // I3: guests come and go by it as well
        localStorage.setItem('dao-world', JSON.stringify(q)); return true } catch (e) { return String(e) } })()`);
      await navigate(c, PAGE + '?pt=' + Date.now());
      console.log(`came back after ${h} h away (save moved: ${moved}); Tomori loaded: ${await waitGame(c)}`);
    } else if (cmd === 'with-save') { // orchestrator only: the script runs on a blank page of the same origin, where only localStorage is at hand
      await navigate(c, `http://localhost:${WEB}/`);
      const r = await c.evaluate(readFileSync(resolve(a[0]), 'utf8'));
      await navigate(c, PAGE + '?pt=' + Date.now());
      console.log(`save script returned ${JSON.stringify(r)}; Tomori loaded: ${await waitGame(c)}`);
    } else if (cmd === 'reload') { // orchestrator only: the page closes and opens again on the same save
      await navigate(c, PAGE + '?pt=' + Date.now());
      console.log(`reloaded; Tomori loaded: ${await waitGame(c)}`);
    } else die('unknown command "' + cmd + '"; see the top of tools/orchestra/playtest.mjs');
    c.close();
  }
} catch (e) { die(e.message); }
process.exit(0);
