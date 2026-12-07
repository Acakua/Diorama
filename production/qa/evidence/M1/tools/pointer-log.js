// M1: which pointer events the page gets, and on what. A shoot.mjs step: {file: 'pointer-log.js', args: 'start' | 'read'}. Listens only.
(() => { if (ARGS === 'start') { window.__plog = []; if (!window.__plogOn) { window.__plogOn = true;
      for (const t of ['pointerdown', 'pointerup', 'pointercancel', 'lostpointercapture', 'click'])
        addEventListener(t, e => { const el = e.target; window.__plog.push(t.replace('pointer', '') + ':' + (e.pointerId ?? '') + ':' + (el.id || String(el.className || el.tagName).slice(0, 18)) + ':' + Math.round(e.clientX) + ',' + Math.round(e.clientY) + (e.defaultPrevented ? ':pd' : '')); }, true); }
    return 'on'; }
  const out = window.__plog || []; window.__plog = []; return JSON.stringify(out); })()
