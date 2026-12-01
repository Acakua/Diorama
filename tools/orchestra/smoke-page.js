// Whole-page function smoke test for Đảo Cối Nước. ORCHESTRATOR ONLY: it injects state through __dao.
// Run in a fresh island (it changes the save):
//   PT_PORT=9336 node tools/orchestra/playtest.mjs start smoke --fresh
//   PT_PORT=9336 node tools/orchestra/playtest.mjs eval "$(cat tools/orchestra/smoke-page.js)"
// Returns JSON: {pass, fail:[...], notes:{...}}. It reports observations; the orchestrator judges them.
// Shortcuts it uses (say so in any report): hour jumps, task simulation off-screen (taskTest), tier jumps (auditAt,
// revealTest), and a 30x run. None of them proves the ordinary journey; the playtest does that.
(async () => {
  const d = window.__dao, fail = [], notes = {}, errs = [];
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const oe = console.error; console.error = (...a) => { errs.push(a.map(String).join(' ').slice(0, 200)); oe.apply(console, a) };
  addEventListener('error', e => errs.push('onerror: ' + (e.message || e).toString().slice(0, 200)));
  addEventListener('unhandledrejection', e => errs.push('rejection: ' + String(e.reason).slice(0, 200)));
  const step = async (name, fn) => { try { const r = await fn(); notes[name] = r; return r } catch (e) { fail.push(name + ': threw ' + String(e && e.message || e).slice(0, 200)); return null } };
  const nums = () => { const bad = []; for (const k of Object.keys(d.W)) { const v = d.W[k]; if (typeof v === 'number' && !Number.isFinite(v)) bad.push(k) } return bad };
  if (!d) return JSON.stringify({ pass: false, fail: ['no __dao'] });

  // Task checks run under pinned clear weather: rain in a work slot sends Tomori to shelter and the check would depend on the day's roll.
  const wx0 = d.W.wxWant; d.W.wxWant = 'clear';
  // 1. Tasks Nao can ask for, simulated off-screen for 3 island hours each.
  for (const a of ['chop', 'brew', 'fish', 'eggs', 'harvest']) {
    const r = await step('task.' + a, () => d.taskTest(a, 3));
    if (r && !(r.after > r.before) && !r.done) notes['task.' + a + '.why'] = 'no gain (needs a building or full store?)';
  }
  // 1b. The same tasks at 30x, before and after the house (GD2-B1: a task must finish at the same island hour at every speed).
  for (const a of ['chop', 'brew', 'fish']) {
    const r = await step('task30.' + a, () => d.taskTest(a, 3, 30)), one = notes['task.' + a];
    if (r && one && one.after > one.before && !(r.after - r.before >= (one.after - one.before) * 0.6))
      fail.push('task30.' + a + ': 30x got ' + (r.after - r.before) + ', 1x got ' + (one.after - one.before));
  }
  // With the buildings each task needs (injected tier 1, restored after): every task gains at 1x, and 30x gets at least 60% of 1x.
  await step('taskBuilt', () => {
    const Z = ['house', 'dock', 'coop', 'garden'], t0 = {}; for (const z of Z) { t0[z] = d.W.grow.t[z] || 0; d.W.grow.t[z] = Math.max(1, t0[z]); d.growArt.apply(z) }
    const out = {};
    try {
      for (const a of ['brew', 'fish', 'eggs', 'harvest', 'chop']) {
        const r1 = d.taskTest(a, 3, 1), r30 = d.taskTest(a, 3, 30), g1 = r1.after - r1.before, g30 = r30.after - r30.before;
        out[a] = { g1, g30, cur1: r1.cur, cur30: r30.cur };
        if (!(g1 > 0) && r1.done) out[a].note = 'closed with nothing to gain (a new garden has nothing ripe)';
        else if (!(g1 > 0)) fail.push('taskBuilt.' + a + ': nothing gained at 1x ' + JSON.stringify(r1));
        else if (a === 'harvest' && g1 <= 1 && !(g30 > 0)) out[a].note = 'inconclusive: the 1x run picked the only ripe pumpkin, the 30x run that follows found none';
        else if (!(g30 >= g1 * 0.6)) fail.push('taskBuilt.' + a + ': 30x got ' + g30 + ', 1x got ' + g1);
      }
    } finally { for (const z of Z) { d.W.grow.t[z] = t0[z]; d.growArt.apply(z) } }
    return out;
  });
  d.W.wxWant = wx0;
  // 2. Tomori's day: the schedule audit at the bare island and at every tier built.
  await step('audit.t0', () => { const r = d.auditAt(0); return typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r });
  await step('audit.tmax', () => { const r = d.auditAt(9); return typeof r === 'object' ? JSON.parse(JSON.stringify(r)) : r });
  // 3. Layout: nothing out of reach, in water or through a wall.
  const lay = await step('layout', () => d.layoutCheck());
  if (lay) for (const k of ['far', 'nodesWater', 'edgeWater', 'edgeHouse', 'edgeGarden', 'edgeTrees', 'unreach']) if (lay[k] && lay[k].length) fail.push('layout.' + k + ': ' + JSON.stringify(lay[k]).slice(0, 200));
  // 4. Every zone: camera view, reveal and the admire visit run without throwing.
  const zones = ['house', 'wheel', 'garden', 'wood', 'coop', 'dock', 'mill', 'bridge', 'yard', 'paths'];
  for (const z of zones) { await step('view.' + z, () => (d.viewTest(z), true)); await wait(50) }
  for (const z of zones) await step('admire.' + z, () => (d.admireTest(z), true));
  // 5. The crane and the ledger stepping aside.
  await step('crane', () => { const r = d.craneTest(); return r === undefined ? 'undefined' : JSON.parse(JSON.stringify(r)) });
  await wait(400); notes.ledgerAsideDuringCrane = d.ledgerAside();
  // 6. Quality levels.
  for (const q of ['low', 'mid', 'high', 'max']) await step('quality.' + q, async () => { d.perf.setQ(q); await wait(300); return { leaves: d.anim.leaves.inst.count, shadow: d.anim.leaves.inst.castShadow } });
  d.perf.setQ('mid');
  // 7. A day and a night at 30x: time moves, the day turns, no number goes bad.
  await step('run30', async () => {
    const day0 = d.W.day, sp = document.querySelector('.speed button[data-s="30"]'); if (sp) sp.click();
    let badAt = null;
    for (let i = 0; i < 70; i++) { await wait(500); const b = nums(); if (b.length && !badAt) badAt = b;
      if (d.W.coins < 0 || d.W.wood < 0) { badAt = badAt || ['negative coins or wood'] } }
    const one = document.querySelector('.speed button[data-s="1"]'); if (one) one.click();
    if (badAt) fail.push('run30: bad numbers ' + badAt.join(','));
    return { day0, day1: d.W.day, coins: d.W.coins, wood: d.W.wood };
  });
  notes.taskWhy = d.taskWhy();
  notes.badNumbers = nums();
  if (notes.badNumbers.length) fail.push('W has non-finite numbers: ' + notes.badNumbers.join(','));
  if (notes.run30 && !(notes.run30.day1 > notes.run30.day0)) fail.push('run30: the day did not turn in 35 s at 30x');
  if (errs.length) fail.push('console errors: ' + errs.slice(0, 5).join(' | '));
  console.error = oe;
  return JSON.stringify({ pass: fail.length === 0, fail, notes, errors: errs.length });
})()
