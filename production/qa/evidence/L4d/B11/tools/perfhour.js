
// perfReport at the hour and weather the page is in (perflow.js goes to noon first)
(async () => { const D = window.__dao; const r = await D.perfReport(['low']); return JSON.stringify({ calls: r.levels.low.calls, tris: r.levels.low.tris, ms: r.levels.low.benchMs }); })()
