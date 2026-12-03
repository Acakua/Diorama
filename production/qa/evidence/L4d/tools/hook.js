
(() => { if (!window.__log) { window.__log = []; const push = (k, a) => window.__log.push(k + ': ' + [...a].map(x => (x && x.stack) || String(x)).join(' ').slice(0, 300));
  for (const k of ['error', 'warn']) { const f = console[k]; console[k] = function () { push(k, arguments); return f.apply(console, arguments); }; }
  window.addEventListener('error', e => push('onerror', [e.message])); window.addEventListener('unhandledrejection', e => push('rejection', [e.reason])); } return 1; })()
