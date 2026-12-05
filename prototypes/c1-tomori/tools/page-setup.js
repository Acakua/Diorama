
// C1: put the island page in a known state for pictures. ARGS: {q: 'high'|'low', hour, sea: 0..3 | -1, wx: 'clear', ui: false}
(() => {
  const D = window.__dao, a = ARGS;
  if (!window.__log) {
    window.__log = [];
    const push = (kind, args) => window.__log.push(kind + ': ' + [...args].map(x => (x && x.stack) || String(x)).join(' ').slice(0, 300));
    for (const kind of ['error', 'warn']) {
      const original = console[kind];
      console[kind] = function () { push(kind, arguments); return original.apply(console, arguments); };
    }
    window.addEventListener('error', e => push('onerror', [e.message]));
    window.addEventListener('unhandledrejection', e => push('rejection', [e.reason]));
  }
  if (!a.ui && !document.getElementById('pt-hide')) {
    const style = document.createElement('style');
    style.id = 'pt-hide';
    style.textContent = 'body>*:not(canvas){visibility:hidden!important}';
    document.head.appendChild(style);
  }
  if (a.q) D.perf.setQ(a.q);
  D.W.wxWant = a.wx || 'clear';
  if (a.plan) { D.W.plan = a.plan; D.W.focus = a.focus || 'wood'; } // the day's chosen activities and Nao's request, so that an hour always means the same activity
  if (a.sea !== undefined) D.W.seaWant = a.sea;
  D.setHour(a.hour === undefined ? 12 : a.hour);
  D.settle(60);
  D.anchor = false;
  return JSON.stringify({ level: D.perf.stats.level, season: D.W.seaWant, day: D.W.day, cur: D.agent.cur, fit: !!D.V.fit, log: window.__log.slice(-6) });
})()
