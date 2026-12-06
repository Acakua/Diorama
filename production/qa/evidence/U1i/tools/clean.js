(() => { const $ = id => document.getElementById(id), D = __dao;
  const g = $('lGuideOk'); if (g && $('lGuide') && !$('lGuide').hidden) g.click();
  for (const [panel, button] of [['ledger', 'bLedger'], ['journal', 'bJournal'], ['perf', 'bPerf'], ['wxp', 'bWx']]) { const p = $(panel), b = $(button); if (p && b && !p.hidden) b.click(); }
  for (const [pop, button] of [['menu', 'bMenu'], ['help', 'bHelp']]) { const p = $(pop), b = $(button); if (p && b && !p.hidden) b.click(); }
  if (D.card) D.card.hide(); if (D.job) { D.job.trayHide(); D.job.q.length = 0; D.pins.sync(); } if (D.signs && D.signs.clear) D.signs.clear(); if (D.guest.open) D.guest.hide();
  if (D.slip && D.slip.hide) D.slip.hide();
  const dn = $('dawn'); if (dn && !dn.hidden && $('dawnOk')) $('dawnOk').click();
  const la = $('lAway'); if (la) la.hidden = true;
  $('hud').classList.remove('off'); document.body.classList.remove('idle');
  window.dispatchEvent(new PointerEvent('pointermove', { clientX: 500, clientY: 500 }));
  return true; })()