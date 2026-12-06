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


  // đợt 3: collecting is an errand. The sign is pressed (a real click event on the button), then the game's own frames run until Tomori has been.
  const errands = async (max = 900) => { document.querySelector('.speed button[data-s="6"]').click(); let n = 0; while (D.job.q.length && n < max) { D.bench(10); n += 10; await sleep(0); } document.querySelector('.speed button[data-s="1"]').click(); return n; };
  const said = () => [...document.querySelectorAll('#pins .notice.at')].filter(e => !e.hidden).map(text);

  // 1. one place, the store takes a part
  clean(); setup('collect'); clean(); await sleep(250);
  { const sign = D.pins.els.wood.b, fit = D.box.fit('wood'), avail = D.box.avail('wood'), before = stores(), max = woodMax();
    check('errand: the sign promises what fits (min of waiting and room)', sign.getAttribute('aria-label').startsWith('Thu ' + fit + ' khúc củi') && fit === 5 && avail === 13, { aria: sign.getAttribute('aria-label'), fit, avail, wood: before.wood + '/' + max });
    sign.click(); await sleep(60);
    check('errand: a press sends Tomori; nothing is in the store yet', D.job.q.length === 1 && D.job.q[0].k === 'wood' && same(before, stores()) && sign.classList.contains('asked'), { q: D.job.q.map(j => j.k), sign: text(sign) });
    const frames = await errands(); await sleep(60);
    const after = stores(), d = delta(before, after), rc = said().join(' / '), chip = text(document.querySelector('.chip[data-k="wood"]'));
    check('errand: when she has been, the store got exactly that many', d.wood === fit && Object.keys(d).length === 1, { delta: d, frames });
    check('errand: the answer on the place says what went in and what stayed', rc.includes('+' + fit) && rc.includes('còn ' + (avail - fit) + ' ở đống củi'), rc);
    check('HUD: wood shows the full store', chip.includes(max + '/' + max), chip);
    check('sign: what is left, «kho đầy», not inviting', sign.classList.contains('held') && text(sign).includes(String(avail - fit)) && text(sign).includes('kho đầy'), { sign: text(sign), aria: sign.getAttribute('aria-label') });
    const b2 = stores(); sign.click(); await sleep(120);
    check('held sign: a press moves nothing, starts no errand, and the place says why', same(b2, stores()) && D.job.q.length === 0 && said().some(t => t.includes('Kho củi đã đầy ' + max + '/' + max)), said()); }

  // 2. several baskets wait, only some stores have room (the wood store is full)
  clean(); setup('multi'); clean(); await sleep(250);
  { const fits = Object.keys(D.BASKETS).filter(k => D.box.fit(k) > 0), want = {}; for (const k of fits) want[k] = D.box.fit(k);
    const before = stores(); for (const k of ['wood', 'potions', 'eggs', 'fish']) D.pins.els[k].b.click(); await sleep(60);
    check('errands (many): the three places that can give are listed in the order pressed; the full store is not', JSON.stringify(D.job.q.map(j => j.k)) === JSON.stringify(['potions', 'eggs', 'fish']) && fits.length === 3, { q: D.job.q.map(j => j.k), fits: want });
    const frames = await errands(); await sleep(60); const d = delta(before, stores());
    check('errands (many): each store got exactly what its place could give; wood got none', same(d, want), { got: d, want, frames });
    check('errands (many): afterwards only the wood sign is left, «kho đầy»', [...document.querySelectorAll('#pins .sign[data-k]')].filter(b => !b.hidden).map(b => b.dataset.k).join() === 'wood' && D.pins.els.wood.b.classList.contains('held'), [...document.querySelectorAll('#pins .sign[data-k]')].filter(b => !b.hidden).map(text)); }

  // 3. several baskets, the wood store takes a part
  clean(); setup('multiPart'); clean(); await sleep(250);
  { const fits = Object.keys(D.BASKETS).filter(k => D.box.fit(k) > 0), want = {}; for (const k of fits) want[k] = D.box.fit(k);
    const before = stores(); for (const k of fits) D.pins.els[k].b.click(); const frames = await errands(); await sleep(60);
    const d = delta(before, stores());
    check('errands (many, part): wood got 5 of 13, the others all', same(d, want) && want.wood === 5, { got: d, want, frames }); }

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


  // 6. the market's button says what the press brings
  clean(); setup('hud'); clean(); $('bLedger').click(); $('lTab-trade').click(); await sleep(200);
  { const all = [...$('lMkt').querySelectorAll('button')].filter(q => /^Bán \d/.test(q.getAttribute('aria-label') || '') && !q.disabled), b = all[all.length - 1], m = text(b).match(/^(\d+) (.*?) (\d+) xu$/), before = stores(); b.click(); await sleep(200);
    const d = delta(before, stores()); check('market: «' + text(b) + '» pays what it says and takes that many', m && d.coins === +m[3] && Object.values(d).includes(-m[1]), { label: text(b), aria: b.getAttribute('aria-label'), delta: d, receipt: text($('lMkt').querySelector('.receipt')) }); }
  clean();
  return JSON.stringify(out);
})()
