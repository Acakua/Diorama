// G1: the most a player can have in the first minutes of a new island, and what that pays for. A shoot.mjs step on a save that is really new: {file: 'first-session.js'}.
// Takes every basket, sends every order that can be sent, claims every goal that is met, sells the potions and the wood no order asked for to the boat (keeping `keepWood`),
// then lists every open project with the reason it cannot be built ('' = it can). Changes the test profile's save.
(() => { const D = __dao, W = D.W, G = D.grow, A = ARGS || {}, log = [];
  const at0 = { coins: Math.floor(W.coins), wood: Math.floor(W.wood), potions: Math.floor(W.potions), orders: W.orders.map(o => ({ need: o.need, pay: o.pay })), offers: W.offers.length, level: G.level() };
  for (const k of ['wood', 'potions', 'eggs', 'fish', 'stock']) { const n = D.box ? D.box.take(k) : 0; if (n) log.push('took ' + n + ' ' + k); }
  while (W.offers.length && D.orders.accept(0)) log.push('accepted an offer');
  for (let i = W.orders.length - 1; i >= 0; i--) if (!D.orders.can(W.orders[i])) { const o = W.orders[i]; D.orders.send(i); log.push('sent ' + JSON.stringify(o.need) + ' for ' + o.pay); }
  for (const id of D.goals.shown()) { const [have, want] = D.goals.defs[id].need(); if (have >= want) { D.goals.claim(id); log.push('goal ' + id); } }
  const sellable = k => Math.max(0, Math.floor(W[k] || 0) - (k === 'wood' ? (A.keepWood ?? 16) : 0));
  for (const k of ['potions', 'wood']) { const n = Math.min(sellable(k), D.market.room()); if (n > 0) { D.market.sell(k, n); log.push('sold ' + n + ' ' + k); } }
  const open = G.open().map(q => ({ z: q.z, name: q.t.name, cost: q.t.cost, why: G.can(q.z) }));
  return JSON.stringify({ at0, log, now: { coins: Math.floor(W.coins), wood: Math.floor(W.wood), cry: Math.floor(W.def.cry), level: G.level(), points: G.points() }, open }); })()
