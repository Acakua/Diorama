
(() => {
  const D = window.__dao;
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
  if (!document.getElementById('pt-hide')) {
    const style = document.createElement('style');
    style.id = 'pt-hide';
    style.textContent = 'body>*:not(canvas){visibility:hidden!important}';
    document.head.appendChild(style);
  }
  D.perf.setQ('low');
  D.W.wxWant = 'clear';
  D.setHour(12);
  D.settle(60);
  D.anchor = false;
  return JSON.stringify({ level: D.perf.stats.level, season: D.W.season, day: D.W.day });
})()
