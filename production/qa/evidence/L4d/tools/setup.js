
(() => { const D = window.__dao; D.perf.setQ('high'); D.W.wxWant = 'clear'; D.setHour(12); D.settle(60); D.setView([-41.5, 37.5, 46.2], [0, 1.5, 0]); return JSON.stringify({ level: D.perf.stats.level, season: D.W.season, sea: D.W.seaWant }); })()
