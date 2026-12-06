// U1i: the flows the review asked to prove on the real page, pressed through the real buttons and compared with the game's own numbers.
// Each check is {name, ok, seen}; nothing here calls a rule function to make a result: it clicks, then reads W and the page.
(async () => {
  const D = __dao, W = D.W, $ = id => document.getElementById(id), out = [], sleep = ms => new Promise(r => setTimeout(r, ms));
  const check = (name, ok, seen) => out.push({ name, ok: !!ok, seen });
  const text = el => el ? el.innerText.replace(/\s+/g, ' ').trim() : null;
  const woodMax = () => D.box.room('wood') + Math.floor(W.wood);
  const setup = SETUP;
  const clean = CLEAN_FN;
  const stores = () => { const o = { wood: Math.floor(W.wood), eggs: Math.floor(W.eggs), fish: Math.floor(W.fish), potions: Math.floor(W.potions), stock: Math.floor(W.stock), coins: Math.floor(W.coins) }; for (const k in W.dish) o[k] = Math.floor(W.dish[k] || 0); return o; };
  const same = (a, b) => JSON.stringify(Object.entries(a).sort()) === JSON.stringify(Object.entries(b).sort());
  const delta = (a, b) => { const d = {}; for (const k in a) if (b[k] !== a[k]) d[k] = b[k] - a[k]; return d; };

  // 1. one place, the store takes a part
  clean(); setup('collect'); clean(); D.away.back(4000); await sleep(300);
  { const go = $('slipGo'), fit = D.box.fit('wood'), avail = D.box.avail('wood'), before = stores(), max = woodMax();
    check('slip: button names what fits (min of waiting and room)', go && text(go) === 'Thu ' + fit + ' khúc củi' && fit === 5 && avail === 13, { button: text(go), fit, avail, wood: before.wood + '/' + max, row: text($('slip').querySelector('li')) });
    go.click(); await sleep(300);
    const after = stores(), d = delta(before, after), rc = text($('slip').querySelector('.receipt')), chip = text(document.querySelector('.chip[data-k="wood"]')), sign = D.pins.els.wood.b;
    check('slip: the store really got that many', d.wood === fit && Object.keys(d).length === 1, d);
    check('slip: receipt says what went in and what stayed', rc && rc.includes('Đã cất ' + fit) && rc.includes('Còn ' + (avail - fit) + ' ở đống củi') && rc.includes('Kho củi đã đầy ' + max + '/' + max), rc);
    check('HUD: wood shows the full store and +n', chip.includes(max + '/' + max) && chip.includes('+' + fit), chip);
    check('sign: what is left, «kho đầy», not inviting', sign.classList.contains('held') && text(sign).includes(String(avail - fit)) && text(sign).includes('kho đầy'), { sign: text(sign), aria: sign.getAttribute('aria-label') });
    const shut = $('slip').querySelector('.acts button'); check('slip: nothing fits now, the button is shut with the reason, no amber', shut.disabled && !$('slip').querySelector('.go') && text($('slip').querySelector('.acts .why')).includes('Kho củi đã đầy'), text($('slip').querySelector('.acts')));
    const b2 = stores(); sign.click(); await sleep(200); check('held sign: a press moves nothing and opens the place card with the reason', JSON.stringify(delta(b2, stores())) === '{}' && !$('spot').hidden && $('sGo').disabled && text($('sState')).includes('Kho củi đã đầy') && !$('spot').querySelector('.go'), { card: text($('spot')) }); }

  // 2. several baskets wait, only some stores have room (the wood store is full)
  clean(); setup('multi'); clean(); D.away.back(4000); await sleep(300);
  { const fits = Object.keys(D.BASKETS).filter(k => D.box.fit(k) > 0), want = {}; for (const k of fits) want[k] = D.box.fit(k);
    const go = $('slipGo'), before = stores(), rows = [...$('slip').querySelectorAll('li')].map(text);
    check('slip (many): the button counts the places that will give something', go && text(go) === 'Thu cả ' + fits.length + ' chỗ' && fits.length === 3 && !fits.includes('wood'), { button: text(go), fits: want, rows });
    check('slip (many): the place whose store is full says so in its own row', rows.some(r => r.includes('khúc củi chờ thu') && r.includes('Kho củi đã đầy')), rows[0]);
    go.click(); await sleep(300);
    const d = delta(before, stores()), rc = text($('slip').querySelector('.receipt'));
    check('slip (many): each store got exactly what its place could give; wood got none', same(d, want), { got: d, want });
    check('slip (many): receipt lists what went in and the logs that stayed', rc && fits.every(k => rc.includes(String(want[k]))) && rc.includes('Còn 8 ở đống củi') && rc.includes('Kho củi đã đầy'), rc);
    check('slip (many): afterwards only the wood row is left and the button is shut', $('slip').querySelectorAll('li.held').length === 1 && $('slip').querySelector('.acts button').disabled && !$('slip').querySelector('.go'), text($('slip'))); }

  // 3. several baskets, the wood store takes a part
  clean(); setup('multiPart'); clean(); D.away.back(4000); await sleep(300);
  { const fits = Object.keys(D.BASKETS).filter(k => D.box.fit(k) > 0), want = {}; for (const k of fits) want[k] = D.box.fit(k);
    const go = $('slipGo'), before = stores(); go.click(); await sleep(300);
    const d = delta(before, stores()), rc = text($('slip').querySelector('.receipt'));
    check('slip (many, part): wood got 5 of 13, the others all', same(d, want) && want.wood === 5, { got: d, want, receipt: rc }); }

  // 4. the ledger holds as many orders as it can
  clean(); setup('ordersFull'); clean(); $('bLedger').click(); $('lTab-trade').click(); await sleep(200);
  { const cap = D.orders.cap(), takes = () => [...$('lOffers').querySelectorAll('button.take')], note = () => text($('lOfferNote')), count = () => text($('lOrderCount'));
    check('orders: full, every «Nhận đơn» is shut, one reason with a lock at the head', count() === cap + '/' + cap && takes().length === 2 && takes().every(b => b.disabled) && note().includes('Sổ đang nhận đủ ' + cap + ' đơn') && !!$('lOfferNote').querySelector('svg'), { count: count(), note: note(), disabled: takes().map(b => b.disabled) });
    const n0 = W.orders.length; takes()[0].click(); const refused = D.orders.accept(0);
    check('orders: the game refuses on the same condition (press and direct call change nothing)', W.orders.length === n0 && refused === false && W.offers.length === 2, { orders: W.orders.length, offers: W.offers.length, refused });
    // drop one: two presses on «Bỏ đơn»
    const drop = $('lOrders').querySelectorAll('button.drop'); const last = drop[drop.length - 1]; last.click(); await sleep(50); const asked = text(last); last.click(); await sleep(200);
    check('orders: drop one (asked «Bỏ thật?») → room for one, both buttons open, the note loses its lock', asked === 'Bỏ thật?' && W.orders.length === cap - 1 && count() === (cap - 1) + '/' + cap && takes().every(b => !b.disabled && b.classList.contains('ink')) && note() === 'Sổ còn chỗ cho 1 đơn nữa.' && !$('lOfferNote').querySelector('svg'), { count: count(), note: note(), classes: takes().map(b => b.className) });
    // take one: full again, the other shuts
    takes()[0].click(); await sleep(200);
    check('orders: ' + (cap - 1) + '/' + cap + ' → take one → ' + cap + '/' + cap + ', the remaining «Nhận đơn» shuts', W.orders.length === cap && count() === cap + '/' + cap && takes().length === 1 && takes()[0].disabled && note().includes('Sổ đang nhận đủ'), { count: count(), note: note(), disabled: takes().map(b => b.disabled), offers: W.offers.length });
    // send one: the amber button, the purse, the receipt in place
    const go = $('lOrders').querySelector('button.go'), o = W.orders.find(q => D.orders.can(q) === ''), before = stores();
    check('orders: exactly one amber button in the tab, on an order that can be sent', $('lPanel-trade').querySelectorAll('.go').length === 1 && !!go && !!o, { amber: $('lPanel-trade').querySelectorAll('.go').length });
    go.click(); await sleep(250);
    const d = delta(before, stores()), rc = text($('lOrders').querySelector('.order.sent')), chip = text(document.querySelector('.chip[data-k="coins"]'));
    check('orders: send → coins rise by the order\'s pay, goods leave, receipt stands in its place, HUD shows +n', d.coins === o.pay && rc && rc.includes('+' + o.pay + ' xu') && chip.includes('+' + o.pay) && count() === (cap - 1) + '/' + cap && takes().every(b => !b.disabled), { delta: d, pay: o.pay, receipt: rc, chip, count: count() }); }

  // 5. a sign on the island: one press collects, the answer stands on the sign
  clean(); setup('hud'); clean(); await sleep(250);
  { const sign = D.pins.els.eggs.b, n = D.box.fit('eggs'), before = stores(); sign.click(); await sleep(200);
    const d = delta(before, stores()), said = [...document.querySelectorAll('#pins .notice.at')].filter(e => !e.hidden).map(text);
    check('sign: a press puts the eggs in the store and answers on the sign', d.eggs === n && n > 0 && said.some(t => t.includes('+' + n)), { delta: d, said });
    check('no notice at the top about the collection', $('notice').hidden || !/trứng|kho|thu/i.test(text($('notice'))), text($('notice'))); }

  // 6. the market's button says what the press brings
  clean(); setup('hud'); clean(); $('bLedger').click(); $('lTab-trade').click(); await sleep(200);
  { const all = [...$('lMkt').querySelectorAll('button')].filter(q => /^Bán \d/.test(q.getAttribute('aria-label') || '') && !q.disabled), b = all[all.length - 1], m = text(b).match(/^(\d+) (.*?) (\d+) xu$/), before = stores(); b.click(); await sleep(200);
    const d = delta(before, stores()); check('market: «' + text(b) + '» pays what it says and takes that many', m && d.coins === +m[3] && Object.values(d).includes(-m[1]), { label: text(b), aria: b.getAttribute('aria-label'), delta: d, receipt: text($('lMkt').querySelector('.receipt')) }); }
  clean();
  return JSON.stringify(out);
})()
