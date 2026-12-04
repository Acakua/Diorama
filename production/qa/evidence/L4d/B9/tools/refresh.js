
(async () => { const names = ['dao-soft.js', 'dao-coi-nuoc.html'], out = {};
  for (const n of names) { const r = await fetch('/' + n, { cache: 'reload' }); out[n] = (await r.text()).length; }
  return JSON.stringify(out); })()
