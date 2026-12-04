// Farm UI prototype (U1): the proposed HUD, ledger, cards and signs over still pictures of the island, with sample data.
// Nothing here is game logic. Each scene below is one state of the real game; the numbers of the "day 3", "day 4" and
// "day 5" states are read off the I3 screenshots the art judge reviewed (01, 03, 09-11, 17, 17b).
//   index.html?s=<scene>          pick a scene (the bar at the bottom lists them)
//   index.html?s=<scene>&shot=1   no scene bar and no entrance motion, for screenshots
'use strict';

const $ = id => document.getElementById(id);
const ic = (name, cls = '') => farmIcon(name, cls);   // inline <svg> from assets/ui/icons/icons.js
const query = new URLSearchParams(location.search);
const narrow = () => innerWidth <= 700;

/* ---------- sample data ---------- */

const GOODS = { wood: 'củi', stock: 'bí', fish: 'cá', eggs: 'trứng', potions: 'thuốc' };
const GOOD_ICON = { wood: 'wood', stock: 'pumpkin', fish: 'fish', eggs: 'egg', potions: 'potion' };
const UNIT = { wood: 'khúc củi', potions: 'chai thuốc', eggs: 'quả trứng', fish: 'con cá', stock: 'quả bí' };

const DAY3 = {   // I3-01: back after an hour, 13 logs waiting, a chest adrift
  day: 'Thứ Tư · ngày 3', season: ['autumn', 'mùa thu'], weather: ['sun', 'nắng'], mood: 'vui vẻ',
  res: { coins: 70, cry: 41, lv: 2, wood: [13, 18], stock: 0, fish: 0, eggs: 0, potions: 1 },
  clock: '08:13', line: 'Tomori đang hái nấm và thảo dược trong lùm cây; mấy bé rêu tò mò kéo đến xem.',
};
const DAY4 = {   // I3-03: the merchant, 32 coins short of the compass, 8 logs to sell
  ...DAY3, day: 'Thứ Năm · ngày 4', weather: ['cloud', 'nhiều mây'], clock: '08:12',
  res: { coins: 118, cry: 92, lv: 3, wood: [13, 18], stock: 0, fish: 0, eggs: 0, potions: 0 },
};
const DAY5 = {   // I3-09 to 11 and 17, 17b: one coin left, the wood store empty
  ...DAY3, day: 'Thứ Sáu · ngày 5', clock: '13:38', line: 'Tomori đang khuấy nồi cháo trên lửa trại, chiếc muôi tự gõ vào thành vạc.',
  res: { coins: 1, cry: 137, lv: 3, wood: [0, 18], stock: 0, fish: 0, eggs: 0, potions: 0 },
};
const GROWN = {  // a grown island in spring: the ledger's five tabs
  day: 'Thứ Hai · ngày 15', season: ['spring', 'mùa xuân'], weather: ['sun', 'nắng'], mood: 'vui vẻ',
  res: { coins: 462, cry: 227, lv: 10, wood: [5, 24], stock: 9, fish: 4, eggs: 7, potions: 3 },
  clock: '11:15', line: 'Việc Nao nhờ: Tomori đang phù phép cho chiếc rìu tự bổ củi.',
  next: [['basket', '4 chỗ chờ thu'], ['order', '2 đơn gửi được'], ['moon', 'ma sương tới lúc 21:00']],
};
const NIGHT = {
  ...GROWN, time: 'night', weather: ['moon', 'trời quang'], mood: 'buồn ngủ', clock: '22:28',
  line: 'Tomori đang ngủ. Đốm sáng nhỏ canh bên gối, lửa trong lò đã tàn.', next: [['moon', 'đang đêm · sáng lúc 04:30']],
};

// Where each sign points, in pixels of its picture: 1600 x 900, and 412 x 860 (phone) for the signs that picture can show.
const WOOD13 = { k: 'wood', n: 13, at: [921, 304], phone: { at: [265, 362] } };
const MARKS_GROWN = [
  // phone: the four places as the game's own markers stand on the 412 px picture of this island (plates-412 plan);
  // the cauldron, coop and dock lie within 50 px of each other there, so two signs stand beside their place.
  { k: 'wood', n: 19, full: true, at: [921, 304], phone: { at: [265, 375], side: 'left' } },
  { k: 'potions', n: 2, at: [877, 372], phone: { at: [180, 337] } },
  { k: 'eggs', n: 4, full: true, at: [1037, 403], phone: { at: [313, 413] } },
  { k: 'fish', n: 3, at: [1066, 456], side: 'right', phone: { at: [316, 451], side: 'right' } },   // too close under the hens' sign: it stands beside the dock instead
];
// On the phone picture the guest sits half outside the left edge: the sign stands to the right of it, clear of the edge.
const AT_EDGE = { at: [26, 506], side: 'right' };
const CHEST = { guest: 'chest', name: 'Rương lạ', left: 'còn 2 giờ', at: [305, 600], phone: AT_EDGE };
const BOAT = { guest: 'boat', name: 'Lái buôn', left: 'còn 3 giờ', at: [262, 530], phone: AT_EDGE };
const CRANE = { guest: 'crane', name: 'Hạc thư', left: 'còn 3 giờ', at: [415, 556], phone: AT_EDGE };

/** The merchant's card. Rows are ordered by what Nao can do: the open action first, closed ones after it. */
function merchantCard(v) {
  if (v === 'broke') return {   // I3-17b: nothing can be traded
    icon: 'boat', title: 'Lái buôn thuyền mây', sub: 'Neo ở bến khách thêm 2 giờ 38 phút.',
    hint: 'Chưa đổi được gì lúc này. Giỏ củi đầy sau 1 giờ 39 phút.',
    rows: [
      { pic: 'chime', name: 'Chuông gió bạc', small: '+5% tinh thể mỗi đêm. Giữ mãi trên kệ đồ lạ.', gain: price(200), shut: 'Còn thiếu 199 xu', label: 'Mua' },
      { pic: 'wood', name: 'Bán khúc củi', small: 'Giá gấp đôi thuyền chợ. Ông mua tới 8 khúc.', gain: each(2, 'khúc'), shut: 'Kho chưa có khúc củi nào', label: 'Bán' },
      { pic: 'crystal', name: 'Rương tinh thể', small: '25 tinh thể mỗi rương. Còn 2 rương.', gain: price(90), shut: 'Còn thiếu 89 xu', label: 'Mua' },
    ],
  };
  const sold = v === 'sold';
  return {
    icon: 'boat', title: 'Lái buôn thuyền mây', sub: 'Neo ở bến khách thêm 3 giờ 3 phút.',
    rows: [
      sold
        ? { pic: 'wood', name: 'Bán khúc củi', small: 'Ông đã mua đủ 8 khúc. Kho còn 5.', receipt: `${ic('coin', 's22')}<b class="num">+16 xu</b> đã bán 8 khúc củi` }
        : { pic: 'wood', name: 'Bán khúc củi', small: 'Giá gấp đôi thuyền chợ. Ông mua tới 8, kho có 13.', gain: each(2, 'khúc'),
            acts: [btn(`1 củi ${arrow()} 2 xu`, 'ink'), btn(`8 củi ${arrow()} 16 xu`, 'go')] },
      { pic: 'compass', name: 'La bàn mây', small: 'Thuyền chợ nhận thêm 3 món mỗi ngày. Giữ mãi trên kệ đồ lạ.', gain: price(150), shut: sold ? 'Còn thiếu 16 xu' : 'Còn thiếu 32 xu', label: 'Mua' },
      { pic: 'crystal', name: 'Rương tinh thể', small: '25 tinh thể mỗi rương. Còn 2 rương.', gain: price(90), acts: [btn('Mua', 'ink')] },
    ],
  };
}
function craneCard(done) {
  return {
    icon: 'crane', title: 'Hạc đưa thư đường xa',
    sub: done ? 'Hạc đã nhận hàng, 89 giây nữa bay.' : 'Thư của Tiệm bánh đảo Cối. Hạc đợi thêm 3 giờ 25 phút.',
    rows: [done
      ? { pic: 'feather', name: 'Lông vũ xanh', small: 'Bùa bắn nhanh hơn 5%. Giữ mãi trên kệ đồ lạ.', receipt: `${ic('feather', 's22')}<b>Đã nhận Lông vũ xanh</b> kệ đồ lạ 2/20` }
      : { pic: 'feather', name: 'Lông vũ xanh', small: 'Bùa bắn nhanh hơn 5%. Giữ mãi trên kệ đồ lạ.', gain: item('wood', 8, 8), acts: [btn(`Đổi 8 củi`, 'go')] }],
  };
}

const SLIP_RETURN = {
  // the store holds 18 and has 13: the button promises the five that fit, never the thirteen that wait
  rows: [['wood', '<b>13</b> khúc củi chờ thu', 'Kho củi còn 5 chỗ.'], ['chest', 'Rương lạ ở bến khách', 'Trôi đi sau 2 giờ 37 phút.']],
  go: 'Thu 5 khúc củi', to: 'collect',
};
// after the press the slip itself answers, once: what went in, what stayed, and why
const SLIP_AFTER = {
  done: `${ic('wood', 's22')}<span><b>Đã cất 5</b> · Còn 8 ở đống củi<small>Kho củi đã đầy 18/18.</small></span>`,
  rows: [['chest', 'Rương lạ ở bến khách', 'Trôi đi sau 2 giờ 37 phút.']], go: 'Mở rương lạ', to: 'chest',
};

const JOURNAL_GROWN = [
  ['Ngày 15 · mùa xuân', [['12:05', 'Tomori đang ăn trưa. Bát canh bí mới nấu.'], ['10:30', 'Mùa xuân về trên đảo, cây trổ lộc non, hoa nở hồng cả tán.'], ['10:30', 'Hôm nay thuyền chợ mua 3 khúc củi giá cao, tới 18:00.'],
    ['09:44', 'Nao dặn Tomori nấu Súp bí.'], ['09:44', 'Hạc giấy sáng nay mang tới 4 lời đặt hàng.'], ['08:02', 'Một ngày mới trên đảo.']]],
  ['Ngày 14 · mùa đông', [['21:00', 'Đêm 11: vòm giữ vững, 23 ma sương tan.'], ['17:20', 'Tomori xếp lại mấy khúc củi mới trong kho, gõ gõ cho ngay hàng rồi đếm lại ba lần.']]],
];
// On day 4 two things happened while the merchant's card was open. They do not interrupt the trade: they are written here
// and the ledger's button gets its dot.
const JOURNAL_DAY4 = [
  ['Ngày 4 · mùa thu', [['08:12', 'Đảo lên cấp 3. Bạn mới: Bướm hình thái trăng. Nấu thuốc được thêm 10%.', 'level'], ['08:10', 'Có đơn hàng mới bằng hạc giấy.', 'crane'],
    ['08:03', 'Lái buôn thuyền mây neo ở bến khách, ở lại 3 giờ.', 'boat'], ['08:02', 'Trời nhiều mây.'], ['04:30', 'Đêm 3: vòm giữ trọn đêm, 33 ma sương tan.', 'ward']]],
  ['Ngày 3 · mùa thu', [['08:18', 'Nao mở chiếc rương cưỡi mây: 10 tinh thể.', 'chest'], ['08:14', 'Nao thu 5 khúc củi. Kho đã đầy, 8 khúc còn ở đống củi.', 'wood']]],
];

const SCENES = {
  // 1. coming back after an hour (I3-01): one slip from Nao, one action, one way to the morning news
  'return': { ...DAY3, plate: 'return', marks: [WOOD13, CHEST], slip: SLIP_RETURN, badge: true },
  'news': { ...DAY3, plate: 'return', marks: [WOOD13, CHEST], news: true, badge: true },
  'collect': {   // "Thu 5 khúc củi" pressed on the slip: the slip answers; the sign only changes its number and says why it waits.
    ...DAY3, plate: 'return', clock: '08:14', res: { ...DAY3.res, wood: [18, 18] }, gain: { wood: '+5' }, badge: true,
    marks: [{ ...WOOD13, n: 8, wait: 'kho đầy' }, CHEST], slip: SLIP_AFTER,
  },
  'collect-full': {   // later that morning: the chest is opened, the store is still full, eight logs still wait at the pile
    ...DAY3, plate: 'return', clock: '08:31', res: { ...DAY3.res, cry: 51, wood: [18, 18] }, badge: true,
    marks: [{ ...WOOD13, n: 8, wait: 'kho đầy' }],
    slip: { rows: [['wood', '<b>8</b> khúc củi còn ở đống củi', 'Bán hoặc dùng bớt củi thì thu tiếp được.']], go: 'Thu củi', shut: 'Kho củi đã đầy 18/18' },
  },
  'chest': {
    ...DAY3, plate: 'return', clock: '08:18', res: { ...DAY3.res, cry: 51, wood: [18, 18] }, gain: { cry: '+10' }, badge: true,
    marks: [{ ...WOOD13, n: 8, wait: 'kho đầy' }, { ...CHEST, left: 'đã mở', receipt: `${ic('crystal', 's22')}<b class="num">+10</b> tinh thể trong rương` }],
    next: [['basket', '8 khúc củi còn ở đống củi'], ['moon', 'ma sương tới lúc 21:00']],
  },
  // 2. the merchant (I3-03): nothing else speaks while the card is open; the two events of that minute went to the ledger's dot and the journal
  'merchant-closed': { ...DAY4, plate: 'merchant', marks: [WOOD13, BOAT], badge: true, next: [['basket', '1 chỗ chờ thu'], ['boat', 'lái buôn còn 3 giờ'], ['moon', 'ma sương tới lúc 21:00']] },
  'merchant': { ...DAY4, plate: 'merchant', marks: [WOOD13, BOAT], card: merchantCard('short'), badge: true, next: [['basket', '1 chỗ chờ thu'], ['moon', 'ma sương tới lúc 21:00']] },
  'merchant-sold': {
    ...DAY4, plate: 'merchant', clock: '08:13', res: { ...DAY4.res, coins: 134, wood: [5, 18] }, gain: { coins: '+16' },
    marks: [WOOD13, BOAT], card: merchantCard('sold'), badge: true, next: [['basket', '1 chỗ chờ thu'], ['moon', 'ma sương tới lúc 21:00']],
  },
  'merchant-leaving': { ...DAY4, plate: 'merchant', clock: '08:57', marks: [WOOD13, { ...BOAT, left: 'còn 1 phút' }], next: [['basket', '1 chỗ chờ thu'], ['moon', 'ma sương tới lúc 21:00']] },
  'journal-day4': { ...DAY4, plate: 'merchant', marks: [WOOD13, BOAT], journal: JOURNAL_DAY4 },
  // 3. the letter crane (I3-08 to 10): a badge at the edge while it is still outside the view, the full sign once it has landed
  'crane-arriving': { ...DAY5, plate: 'return', clock: '10:12', res: { ...DAY5.res, wood: [8, 18] }, marks: [{ ...CRANE, away: 620 }], next: [['crane', 'hạc đưa thư đang tới'], ['moon', 'ma sương tới lúc 21:00']] },
  'crane': { ...DAY5, plate: 'crane', clock: '10:15', res: { ...DAY5.res, wood: [8, 18] }, line: 'Việc Nao nhờ: Tomori đang phù phép cho chiếc rìu tự bổ củi.', marks: [CRANE], card: craneCard(false) },
  'crane-done': {
    ...DAY5, plate: 'crane', clock: '10:18', line: 'Việc Nao nhờ: Tomori đang phù phép cho chiếc rìu tự bổ củi.',
    marks: [{ ...CRANE, left: 'sắp bay' }], card: craneCard(true), badge: true,
  },
  'ledger-shelf': { ...DAY5, plate: 'crane', clock: '10:40', line: 'Việc Nao nhờ: Tomori đang phù phép cho chiếc rìu tự bổ củi.', marks: [{ ...CRANE, left: 'sắp bay' }], ledger: 'trade', trade: 'day5' },
  // 4. the same guest on a phone, closed then open (I3-17, 17b)
  'phone-merchant': { ...DAY5, plate: 'merchant', marks: [{ ...BOAT, left: 'còn 2 giờ' }], badge: true, next: [['basket', 'giỏ củi đầy sau 1 giờ 39 phút'], ['moon', 'đêm yên thêm 1 giờ 55 phút']] },
  'phone-merchant-open': { ...DAY5, plate: 'merchant', clock: '13:41', marks: [{ ...BOAT, left: 'còn 2 giờ' }], card: merchantCard('broke'), badge: true, next: [['basket', 'giỏ củi đầy sau 1 giờ 39 phút'], ['moon', 'đêm yên thêm 1 giờ 55 phút']] },
  // 5. a grown island: the plain HUD, a workplace card, the ledger's five tabs, the journal
  'hud': { ...GROWN, plate: 'day', marks: MARKS_GROWN, badge: true },
  'spot': { ...GROWN, plate: 'day', marks: MARKS_GROWN, spot: 0, badge: true },   // the basket is full, the store has room: «Giỏ đã đầy · Thu 19»
  'spot-held': {   // the store is full (day 3, after «Thu 5»): the same card says «Kho củi đã đầy», shut, with no amber button
    ...DAY3, plate: 'return', clock: '08:31', res: { ...DAY3.res, cry: 51, wood: [18, 18] }, badge: true,
    marks: [{ ...WOOD13, n: 8, wait: 'kho đầy' }], spot: 'held', next: [['basket', '8 khúc củi còn ở đống củi'], ['moon', 'ma sương tới lúc 21:00']],
  },
  'ledger-today': { ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'today' },
  'ledger-trade': { ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'trade' },   // the ledger holds 3/3: «Nhận đơn» is closed
  'ledger-trade-sent': {   // «Gửi hàng» pressed on Bà Sáu's order: 2/3, both «Nhận đơn» are open again
    ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'trade', trade: 'sent', clock: '11:16',
    res: { ...GROWN.res, coins: 477, eggs: 4 }, gain: { coins: '+15' }, next: [['basket', '4 chỗ chờ thu'], ['order', '1 đơn gửi được'], ['moon', 'ma sương tới lúc 21:00']],
  },
  'ledger-kitchen': { ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'kitchen' },
  'ledger-build': { ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'build' },
  'ledger-defence': { ...GROWN, plate: 'day', marks: MARKS_GROWN, ledger: 'defence' },
  'journal': { ...GROWN, plate: 'day', marks: MARKS_GROWN, journal: JOURNAL_GROWN },
  // 6. night and dawn
  'night': { ...NIGHT, plate: 'night', marks: MARKS_GROWN, night: true },
  'night-ledger': { ...NIGHT, plate: 'night', marks: MARKS_GROWN, night: true, ledger: 'defence' },
  'dawn': {
    ...GROWN, plate: 'day', clock: '04:31', line: 'Tomori vươn vai trước hiên, sương còn đọng trên vành mũ.', marks: MARKS_GROWN,
    res: { ...GROWN.res, cry: 278 }, gain: { cry: '+51' },
    notice: ['violet', `${ic('ward', 's22')}<span>Bình minh: vòm giữ vững · 23 ma sương tan ·</span>${ic('crystal', 's18')}<span><b>+51</b> tinh thể</span>`],
  },
  // 7. the glass panels
  'menu': { ...GROWN, plate: 'day', marks: MARKS_GROWN, menu: true },
  'menu-settings': { ...GROWN, plate: 'day', marks: MARKS_GROWN, menu: 'settings' },   // phone: one step in from «Thêm»
  'help': { ...GROWN, plate: 'day', marks: MARKS_GROWN, help: true },
  'weather': { ...GROWN, plate: 'day', marks: MARKS_GROWN, wxp: true },
  'perf': { ...GROWN, plate: 'day', marks: MARKS_GROWN, perf: true },
  // 8. the wooden sign against the two hardest backgrounds, at High and at Low quality (close views of the real guests)
  'sign-sky-high': { ...DAY4, plate: 'boat-sky-high', file: 'plate-boat-sky-high.jpg', marks: [{ ...BOAT, at: [428, 566] }] },
  'sign-sky-low': { ...DAY4, plate: 'boat-sky-low', file: 'plate-boat-sky-low.jpg', marks: [{ ...BOAT, at: [428, 549] }] },
  'sign-leaves-high': { ...DAY5, plate: 'crane-leaves-high', file: 'plate-crane-leaves-high.jpg', marks: [{ ...CRANE, at: [745, 650] }] },
  'sign-leaves-low': { ...DAY5, plate: 'crane-leaves-low', file: 'plate-crane-leaves-low.jpg', marks: [{ ...CRANE, at: [745, 630] }] },
};

/* ---------- small builders ---------- */

function arrow() { return ic('arrow', 's16 mono'); }
function price(n, kind = 'coin') { return `<span class="price${kind === 'crystal' ? ' cry' : ''}">${ic(kind, 's18')}${n}</span>`; }
function each(n, unit) { return `<span class="price">${ic('coin', 's18')}${n}<small>/${unit}</small></span>`; }
/** One thing an order or a recipe needs: its picture and have/need. Short is said by the reason beside the button, once. */
function item(k, have, want) {
  const short = have < want;
  return `<span class="it${short ? ' short' : ''}" title="có ${have}, cần ${want}">${ic(GOOD_ICON[k] || k, 's24')}<b>${have}/${want}</b></span>`;
}
function why(text) { return `<span class="why">${ic('lock', 's16 mono')}${text}</span>`; }
function btn(label, kind = 'ink') {
  if (kind === 'off') return `<button disabled>${label}</button>`;
  return `<button class="${kind}">${label}</button>`;
}
/** The one row of the ledger and the cards: picture, name, price or reward; under it what it needs and the action.
 *  r.shut is the reason a row is closed: it is written once, beside its (disabled) button. */
function row(r) {
  const acts = r.shut ? [why(r.shut), btn(r.label || 'Mua', 'off')] : (r.acts || []);
  return `<li class="row${r.pic ? '' : ' plain'}${r.shut ? ' shut' : ''}">
    ${r.pic ? `<span class="pic">${ic(r.pic, 's28')}</span>` : ''}
    <span class="name">${r.name}${r.small ? `<small>${r.small}</small>` : ''}</span>
    ${r.gain ? `<span class="gain">${r.gain}</span>` : ''}
    ${r.info || acts.length ? `<span class="foot">${r.info ? `<span class="info">${r.info}</span>` : ''}${acts.length ? `<span class="acts">${acts.join('')}</span>` : ''}</span>` : ''}
    ${r.receipt ? `<span class="receipt">${r.receipt}</span>` : ''}
  </li>`;
}
/** An order in three parts: the goods with have/need, the reward, the button. */
/** An order in three parts: the goods with have/need, the reward, the button.
 *  o.shut: this order cannot be sent, the reason stands beside its button.
 *  o.closed: the whole list is closed (the ledger holds its three orders); the reason is said once at the list's head,
 *  the row stays so the goods and the reward can be read, and its button is the same closed button as any other. */
function order(o) {
  if (o.receipt) return `<li class="order sent"><span class="receipt">${o.receipt}</span></li>`;
  const off = !!(o.shut || o.closed);
  return `<li class="order${off ? ' shut' : ''}">
    <span class="from">${o.from}</span>${o.drop ? '<button class="link drop">Bỏ đơn</button>' : ''}
    <span class="items">${o.needs.map(n => item(...n)).join('')}</span>
    <span class="pay">${ic('arrow', 's16 mono')}<span class="price">${ic('coin', 's18')}+${o.pay}</span></span>
    ${off ? btn(o.label, 'off') : btn(o.label, o.kind || 'ink')}
    ${o.shut ? why(o.shut) : ''}
  </li>`;
}
const LEDGER_HOLDS = 3;   // orders the ledger can hold at once
/** The orders Nao holds and the ones the paper cranes offer. «Nhận đơn» is open only while the ledger has room. */
function orderLists(held, offers) {
  const taken = held.filter(o => !o.receipt).length, room = LEDGER_HOLDS - taken;
  return `
    <h3>${ic('order')}Đơn đang nhận <span class="count">${taken}/${LEDGER_HOLDS}</span></h3>
    <ul>${held.map(order).join('')}</ul>
    ${offers.length ? `<h3>${ic('crane')}Hạc giấy mang tới</h3>
    <p class="note">${room > 0
      ? `Sổ còn chỗ cho ${room} đơn nữa.`
      : `${ic('lock', 's16 mono')} Sổ đang nhận đủ ${LEDGER_HOLDS} đơn. Gửi hoặc bỏ một đơn thì nhận thêm được.`}</p>
    <ul${room > 0 ? '' : ' data-closed="ledger-full"'}>${offers.map(o => order({ ...o, label: 'Nhận đơn', closed: room <= 0 })).join('')}</ul>` : ''}`;
}
const OFFERS = [
  { from: 'Đài thiên văn đảo Đá', needs: [['tea', 3, 1]], pay: 53 },
  { from: 'Ông lái đò Mù Sương', needs: [['fish', 4, 4]], pay: 32 },
];
function pips(on, of) { return `<span class="pips" role="img" aria-label="cấp ${on} trên ${of}">${Array.from({ length: of }, (_, i) => `<i${i < on ? ' class="on"' : ''}></i>`).join('')}</span>`; }
function seg(items, label) {
  return `<div class="seg" role="group" aria-label="${label}">${items.map(([text, icon, on, locked]) =>
    `<button aria-pressed="${!!on}"${locked ? ' disabled' : ''}>${icon ? ic(icon, 's18') : ''}${text}${locked ? ic('lock', 's16 mono') : ''}</button>`).join('')}</div>`;
}
function wait(icon, name, n, unit, when, fill) {
  return `<li class="wait">${ic(icon, 's24')}<span class="nm">${name}${n ? `<b>${n}</b><small>${unit}</small>` : ''}</span><button class="link">Xem chỗ</button>
    <span class="bar${fill >= 100 ? ' full' : ''}"><i style="width:${fill}%"></i></span><span class="tm">${when}</span></li>`;
}
function dishTile(icon, name, n) {
  return `<div class="tile${n ? '' : ' none'}"><span class="pic">${ic(icon, 's32')}</span><span><span class="n">${n}</span><small>${name}</small></span></div>`;
}
function curio(icon, name, effect, isNew) {
  return `<div class="tile"><span class="pic">${ic(icon, 's32')}</span><span><b>${name}${isNew ? '<span class="tag">mới</span>' : ''}</b><small>${effect}</small></span></div>`;
}
function how(title, text) { return `<details class="how"><summary>${ic('chevron', 's16 mono')}${title}</summary><p>${text}</p></details>`; }

/* ---------- HUD ---------- */

function drawStatus(s) {
  $('stDay').innerHTML = `${ic(s.season[0], 's18')}<span>${s.day} · ${s.season[1]}</span><span class="sep"></span>${ic(s.weather[0], 's18')}<span>${s.weather[1]}</span><span class="sep mood"></span>${ic('heart', 's16 mood')}<span class="mood">${s.mood}</span>`;
  const r = s.res, g = s.gain || {};
  const chip = (k, icon, text, label, cls = '') => `<span class="chip ${cls}" data-k="${k}" title="${label}">${ic(icon, cls.includes('lead') ? 's22' : '')}<b>${text}</b><span class="sr">${label}</span>${g[k] ? `<span class="gain">${g[k]}</span>` : ''}</span>`;
  const good = k => chip(k, GOOD_ICON[k], Array.isArray(r[k]) ? `${r[k][0]}<small>/${r[k][1]}</small>` : r[k], GOODS[k], 'goods' + ((Array.isArray(r[k]) ? r[k][0] : r[k]) ? '' : ' none'));
  $('stRes').innerHTML = chip('coins', 'coin', r.coins, 'xu', 'lead') + chip('cry', 'crystal', r.cry, 'tinh thể', 'lead') + chip('lv', 'level', `Cấp ${r.lv}`, 'cấp đảo')
    + '<span class="stDivider" aria-hidden="true"></span>' + ['wood', 'stock', 'fish', 'eggs', 'potions'].map(good).join('');
  // while Nao's slip or the news is open they say what waits; the line below the stores would say it twice
  let next = s.slip || s.news ? null : s.next;
  if (next && narrow() && next.length > 2) next = [next[0], next[next.length - 1]];   // a phone keeps the first thing to do and when night comes
  $('stNext').hidden = !next;
  if (next) $('stNext').innerHTML = next.map(([icon, text]) => `<span>${ic(icon, 's16')}${text}</span>`).join('');
}

function drawTools(s) {
  $('bLedger').innerHTML = `${ic('ledger', 's22')}Sổ của Nao${s.badge ? '<span class="dot" title="Có việc mới trong sổ"></span>' : ''}`;
  $('bLedger').setAttribute('aria-pressed', !!s.ledger);
  $('bJournal').innerHTML = `${ic('journal', 's22')}Nhật ký`;
  $('bJournal').setAttribute('aria-pressed', !!s.journal);
  $('bMore').innerHTML = `${ic('more', 'mono')}Thêm`;
  const sq = (id, icon, label, pressed, pop) => `<button id="${id}" class="gbtn sq" aria-label="${label}" title="${label}"${pop ? ` aria-haspopup="${pop}" aria-expanded="${!!pressed}"` : ` aria-pressed="${!!pressed}"`}>${ic(icon, 'mono')}</button>`;
  $('toolRow').innerHTML = sq('bAnchor', 'overview', 'Về toàn đảo', true) + sq('bCine', 'camera', 'Góc phim', false) + sq('bFollow', 'tomori', 'Đi theo Tomori', false)
    + '<span class="gapx" aria-hidden="true"></span>' + sq('bHelp', 'help', 'Điều khiển', s.help, 'dialog') + sq('bMenu', 'settings', 'Cài đặt', s.menu, 'menu');
  $('speed').innerHTML = [['0', ic('pause', 's18 mono'), 'Dừng'], ['1', '1×', 'Tốc độ 1'], ['6', '6×', 'Tốc độ 6'], ['30', '30×', 'Tốc độ 30']]
    .map(([v, text, label]) => `<button data-s="${v}" aria-label="${label}" aria-pressed="${v === '1'}">${text}</button>`).join('');
  $('clock').textContent = s.clock;
  $('line').textContent = s.line;
}

function drawSlip(s) {
  const el = $('slip');
  el.hidden = !s.slip;
  if (!s.slip) return;
  el.innerHTML = `<button class="x" aria-label="Cất phiếu">${ic('close', 's18 mono')}</button>
    ${s.slip.done ? `<p class="receipt">${s.slip.done}</p>` : ''}
    <ul>${s.slip.rows.map(([icon, text, small]) => `<li>${ic(icon, 's24')}<span>${text}<small>${small}</small></span></li>`).join('')}</ul>
    <div class="acts">${s.slip.shut
          // nothing fits: the button stays where the hand expects it, shut, with the reason beside it; no amber
          ? `<button disabled>${s.slip.go}</button>${why(s.slip.shut)}`
          : `<button class="go" data-go="${s.slip.to}">${s.slip.go}</button>`}<button class="link" data-go="news">Xem bản tin sáng</button></div>`;
}

function drawNews(s) {
  const el = $('news');
  el.hidden = !s.news;
  if (!s.news) return;
  const lines = [
    ['clock', 'Nao vắng 1 giờ. Đảo đã sang ngày 3.'],
    ['ward', 'Vòm giữ trọn đêm, lúc bình minh còn 100%. 33 ma sương tan.'],
    ['shard', '4 mảnh tinh thể rơi ở mép đảo, mỗi mảnh 2 tinh thể. Bấm vào biển trên đảo để nhặt.'],
    ['tower', 'Tháp và vòm không sứt mẻ gì.'],
    ['tomori', 'Tomori thức canh vòm, bắn Cầu lửa suốt đêm.'],
    ['crane', 'Hạc giấy mang tới 2 lời đặt hàng mới.'],
  ];
  el.innerHTML = `<button class="x" aria-label="Đóng bản tin">${ic('close', 's18 mono')}</button>
    <h2>${ic('news', 's24')}Bản tin sáng <small>ngày 3</small></h2>
    <ul>${lines.map(([icon, text]) => `<li>${ic(icon, 's22')}<span>${text}</span></li>`).join('')}</ul>
    <div class="acts"><button class="ink" data-go="return">Đã đọc</button></div>`;
}

function drawCentre(s) {
  const n = $('nightHud');
  n.hidden = !s.night;
  if (s.night) n.innerHTML = `<div class="nhTop">${ic('moon', 's18')}Đêm 12 · Sóng 3/6</div><i class="nhBar"><i style="width:72%"></i></i>
    <div class="nhGain">${ic('ghost', 's18')}Tan 14 ·${ic('crystal', 's18')}+14 tinh thể</div><button class="nhSleep" title="Chạy nhanh phần còn lại của đêm, sáng ra trả lại tốc độ cũ.">Ngủ tới sáng</button>`;
  const t = $('notice');
  t.hidden = !s.notice;
  if (s.notice) { t.dataset.kind = s.notice[0]; t.innerHTML = s.notice[1]; }
}

/* ---------- signs on the island ---------- */

function drawMarks(s) {
  const phone = narrow(), size = phone ? [412, 860] : [1600, 900];
  const pos = ([x, y]) => `left:${(x / size[0] * 100).toFixed(2)}%;top:${(y / size[1] * 100).toFixed(2)}%`;
  $('marks').innerHTML = s.marks.map((m, i) => {
    const place = phone ? m.phone : m;
    if (!place) return '';   // this picture does not show that place
    const side = place.side || '';
    // a small paper receipt on the sign that was just pressed: the answer where the eye already is
    const receipt = m.receipt ? `<div class="paper notice at" style="${pos(place.at)}" data-side="${side}">${m.receipt}</div>` : '';
    if (m.guest) {
      if (m.away && !phone) {   // the guest is still outside the view: a badge 12 px inside the edge that points the way
        return `<button class="sign guest away" data-i="${i}" style="top:${(m.away / size[1] * 100).toFixed(2)}%" aria-label="${m.name} đang tới từ bên trái">${ic(m.guest, 's24')}</button>`;
      }
      return `<button class="sign guest${s.card ? ' open' : ''}" data-i="${i}" data-side="${side}" style="${pos(place.at)}" aria-label="${m.name}, ${m.left}">
        ${ic(m.guest, 's24')}<span class="txt"><span class="nm">${m.name}</span><span class="tm">${m.left}</span></span></button>` + receipt;
    }
    // a sign that cannot be emptied yet says why in two quiet words instead of inviting a press that does nothing
    return `<button class="sign${m.wait ? ' held' : ''}" data-i="${i}" data-side="${side}" style="${pos(place.at)}" aria-label="${m.wait ? `${m.n} ${UNIT[m.k]} còn ở đây, ${m.wait}, chưa cất được` : `Thu ${m.n} ${UNIT[m.k]}${m.full ? ', giỏ đã đầy' : ''}`}">
      ${ic(GOOD_ICON[m.k], 's22')}<b>${m.n}</b>${m.full ? '<span class="full">đầy</span>' : ''}${m.wait ? `<span class="tm">${m.wait}</span>` : ''}</button>` + receipt;
  }).join('');
  // a sign that would stand under Nao's slip stands beside its place instead
  if (!$('slip').hidden) {
    const slip = $('slip').getBoundingClientRect();
    for (const el of $('marks').querySelectorAll('.sign:not(.away)')) {
      const r = el.getBoundingClientRect();
      if (r.top < slip.bottom + 6 && r.left < slip.right && r.right > slip.left) el.dataset.side = r.right + r.width / 2 + 24 < innerWidth ? 'right' : 'left';
    }
  }
  // a receipt keeps off Nao's slip (it steps to the right of its sign) and slides rather than leave the view
  for (const el of $('marks').querySelectorAll('.notice.at')) {
    const edge = 12, slip = $('slip').hidden ? null : $('slip').getBoundingClientRect();
    let r = el.getBoundingClientRect();
    if (slip && r.left < slip.right + 6 && r.right > slip.left - 6 && r.top < slip.bottom + 6) {
      el.style.marginTop = Math.round(parseFloat(getComputedStyle(el).marginTop) + slip.bottom + 6 - r.top) + 'px';
      r = el.getBoundingClientRect();
    }
    const shift = r.right > innerWidth - edge ? innerWidth - edge - r.right : r.left < edge ? edge - r.left : 0;
    if (shift) el.style.marginLeft = Math.round((parseFloat(getComputedStyle(el).marginLeft) || 0) + shift) + 'px';
  }
}

/* ---------- cards ---------- */

function drawCard(s) {
  const el = $('guest');
  el.hidden = !s.card;
  el.classList.remove('tall');
  if (!s.card) return;
  const c = s.card;
  el.innerHTML = `<button class="grab" aria-label="Kéo phiếu cao lên"></button><button class="x" aria-label="Đóng">${ic('close', 's18 mono')}</button>
    <div class="cHead">${ic(c.icon, 's32')}<h2 id="gName">${c.title}</h2><p>${c.sub}</p></div>
    ${c.hint ? `<p class="cHint">${ic('info', 's18 mono')}${c.hint}</p>` : ''}
    <ul class="cBody">${c.rows.map(row).join('')}</ul>`;
  if (narrow()) return sheetUp(el);
  placeBeside(el, document.querySelector('.sign.guest'));
}

function drawSpot(s) {
  const el = $('spot');
  el.hidden = s.spot === undefined;
  if (s.spot === undefined) return;
  // One state line, then the button it explains. Two different things can be full and each has its own words:
  //   the basket at the place («Giỏ đã đầy»): work stops, the amber button empties it;
  //   the store («Kho … đã đầy»): nothing can be put away, the button is shut and no button is amber.
  const held = s.spot === 'held';
  el.innerHTML = `<button class="x" aria-label="Đóng">${ic('close', 's18 mono')}</button>
    <div class="cHead">${ic('wood', 's32')}<h2 id="sName">Đống củi</h2></div>
    ${held
      ? `<p>8 khúc củi chưa cất được. Bán hoặc dùng bớt củi thì thu tiếp được.</p>
    <p class="state">${why('<b>Kho củi đã đầy 18/18</b>')}</p>
    <button disabled>Thu củi</button>
    <button class="ink" aria-pressed="false">${ic('tomori', 's18')}Dặn Tomori ưu tiên chỗ này</button>`
      : `<p>Tomori nghỉ tay tới khi Nao thu.</p>
    <p class="state">${ic('basket', 's16')}<span><b>Giỏ đã đầy</b> · 19 khúc củi chờ thu</span></p>
    <button class="go">Thu 19 khúc củi</button>
    <button class="ink" aria-pressed="true">${ic('tomori', 's18')}Tomori đang ưu tiên chỗ này</button>`}
    <p class="note">Mỗi giỏ khoảng 20 khúc củi, đầy trong 2 giờ.</p>`;
  if (narrow()) return sheetUp(el);   // on a phone a work spot is a sheet too
  placeBeside(el, document.querySelector('.sign[data-i="0"]'));
}

/** On a phone a card is a sheet from the bottom; the clock rides just above it, however tall it is. */
function sheetUp(card) {
  document.body.dataset.sheet = 'card';
  document.body.style.setProperty('--sheet-h', card.offsetHeight + 'px');
}

/** A card stands beside its sign, on the side with more room, and never over the clock and narration strip at the bottom. */
function placeBeside(card, sign) {
  if (!sign) return;
  const r = sign.getBoundingClientRect(), w = card.offsetWidth, h = card.offsetHeight;
  const keepBottom = $('line').getBoundingClientRect().top - 28, keepTop = $('status').getBoundingClientRect().bottom + 12;
  let left = r.right + 18;
  if (left + w > innerWidth - 16) left = r.left - w - 18;
  let top = Math.min(r.top - 24, keepBottom - h);
  top = Math.max(top, left < 600 ? keepTop : 16);
  card.style.left = Math.round(left) + 'px';
  card.style.top = Math.round(top) + 'px';
}

/* ---------- the ledger ---------- */

const TABS = [['today', 'today', 'Hôm nay'], ['trade', 'stall', 'Buôn bán'], ['kitchen', 'pot', 'Bếp'], ['build', 'hammer', 'Xây đảo'], ['defence', 'shield', 'Phòng thủ']];
const BADGED = { trade: true, build: true };

const PANELS = {
  today: () => `
    <h3>${ic('flag')}Mục tiêu đảo</h3>
    <ul>
      ${row({ name: 'Gửi 10 đơn hạc giấy', gain: `<span class="done">${ic('check', 's16 mono')}10/10</span>`, info: `<span>Quà</span>${price(40)}`, acts: [btn('Nhận quà', 'go')] })}
      ${row({ name: 'Giữ đảo qua 15 đêm', gain: '<span class="count">11/15</span>', info: `<span>Quà</span>${price(30, 'crystal')}` })}
      ${row({ name: 'Nấu đủ bốn món trong bếp', gain: '<span class="count">3/4</span>', info: `<span>Quà</span>${price(25)}` })}
    </ul>
    <p class="note">Đã xong 6/10 mục tiêu.</p>
    <h3>${ic('basket')}Chờ thu</h3>
    <ul>
      ${wait('wood', 'Đống củi', 19, 'khúc', 'Giỏ đã đầy, dừng tới khi Nao thu.', 100)}
      ${wait('potion', 'Vạc thuốc', 2, 'chai', 'Giỏ đầy sau 3 giờ 35 phút.', 50)}
      ${wait('egg', 'Chuồng gà', 4, 'quả', 'Giỏ đã đầy, dừng tới khi Nao thu.', 100)}
      ${wait('fish', 'Bến câu', 3, 'con', 'Giỏ đầy sau 2 giờ 23 phút.', 48)}
      ${wait('pumpkin', 'Vườn bí', 0, '', 'Đang lớn, chín sau 1 giờ 47 phút.', 40)}
    </ul>
    <h3>${ic('tomori')}Tomori ưu tiên</h3>
    ${seg([['Củi', 'wood', true], ['Thuốc', 'potion'], ['Trứng', 'egg'], ['Cá', 'fish'], ['Bí', 'pumpkin']], 'Chỗ Tomori ưu tiên')}
    <p class="note" style="margin-top:6px">Tomori dành hai khoảng rảnh mỗi ngày cho đống củi; chỗ này làm ra thêm một nửa.</p>
    <h3>${ic('seed')}Vườn gieo</h3>
    ${seg([['Lứa ngắn · 1 giờ · 3 quả', '', false], ['Lứa vừa · 3 giờ · 8 quả', '', true], ['Lứa dài · 8 giờ · 18 quả', '', false]], 'Giống gieo trong vườn')}
    ${how('Cách tính', 'Mỗi chỗ tự làm theo giờ thật, cả khi bạn tắt trang. Chỗ nào giỏ đầy thì dừng, chờ Nao tới thu. Kho đầy thì hàng nằm lại trong giỏ. Chỗ Tomori ưu tiên làm ra thêm một nửa, tính từ lúc dặn. Vườn chín theo lứa: giống ngắn ra ít, giống dài ra nhiều.')}`,

  trade: s => s.trade === 'day5' ? `
    ${orderLists([{ from: 'Hội phù thủy tập sự', needs: [['potions', 0, 2]], pay: 36, label: 'Gửi hàng', shut: 'Thiếu 2 thuốc · vạc có thêm sau 35 phút', drop: true }], [])}
    <h3>${ic('stall')}Thuyền chợ</h3>
    <p class="note">Hôm nay thuyền còn nhận 13 món.</p>
    <ul>
      ${row({ pic: 'potion', name: 'Thuốc', small: 'Thuyền đang mong món này, còn nhận 2.', gain: each(11, 'chai'), shut: 'Kho chưa có chai thuốc nào', label: 'Bán' })}
      ${row({ pic: 'crystal', name: 'Túi tinh thể', small: '10 tinh thể cho vòm cổ ngữ.', gain: price(40), shut: 'Còn thiếu 39 xu', label: 'Mua' })}
      ${row({ pic: 'gift', name: 'Quà cho Tomori', small: 'Ấm trà gốm men lam.', gain: price(25), shut: 'Còn thiếu 24 xu', label: 'Mua tặng' })}
    </ul>
    <h3>${ic('guest')}Khách ghé đảo</h3>
    <ul>${row({ pic: 'crane', name: 'Hạc đưa thư đường xa', small: 'Đã nhận hàng, sắp bay.', acts: [btn('Xem trên đảo', 'link')] })}</ul>
    <h3>${ic('shelf')}Kệ đồ lạ <span class="count">2/20</span></h3>
    <div class="shelf">${curio('compass', 'La bàn mây', 'Thuyền chợ nhận thêm 3 món mỗi ngày')}${curio('feather', 'Lông vũ xanh', 'Bùa bắn nhanh hơn 5%', true)}</div>
    <p class="more">Còn 18 món chưa về tay Nao: 11 ở lái buôn, 4 ở hạc đưa thư, 3 trong rương lạ.</p>
    ${how('Cách tính', 'Thuyền chợ ghé mỗi ngày, mua rẻ hàng dư. Đơn hạc giấy vẫn trả hời hơn.')}` : `
    ${orderLists(s.trade === 'sent' ? [
      // Bà Sáu's order was just sent: its receipt stands where the button was, the ledger now holds two of three
      { receipt: `${ic('coin', 's22')}<b class="num">+15 xu</b> đã gửi 3 quả trứng cho Bà Sáu` },
      { from: 'Cô thợ rèn đảo Lửa', needs: [['wood', 5, 4], ['fish', 4, 2]], pay: 26, label: 'Gửi hàng', kind: 'go', drop: true },
      { from: 'Hội phù thủy tập sự', needs: [['potions', 3, 4]], pay: 36, label: 'Gửi hàng', shut: 'Thiếu 1 thuốc · vạc có thêm sau 35 phút', drop: true },
    ] : [
      { from: 'Bà Sáu đảo Mây Thấp', needs: [['eggs', 7, 3]], pay: 15, label: 'Gửi hàng', kind: 'go', drop: true },
      { from: 'Cô thợ rèn đảo Lửa', needs: [['wood', 5, 4], ['fish', 4, 2]], pay: 26, label: 'Gửi hàng', drop: true },
      { from: 'Hội phù thủy tập sự', needs: [['potions', 3, 4]], pay: 36, label: 'Gửi hàng', shut: 'Thiếu 1 thuốc · vạc có thêm sau 35 phút', drop: true },
    ], OFFERS)}
    <h3>${ic('stall')}Thuyền chợ</h3>
    <p class="note">Hôm nay thuyền còn nhận 25 món.</p>
    <ul>
      ${row({ pic: 'egg', name: 'Trứng', small: 'Thuyền đang mong món này, còn nhận 2.', gain: each(4, 'quả'), acts: [btn(`1 trứng ${arrow()} 4 xu`, 'ink'), btn(`2 trứng ${arrow()} 8 xu`, 'ink')] })}
      ${row({ pic: 'crystal', name: 'Túi tinh thể', small: '10 tinh thể cho vòm cổ ngữ.', gain: price(40), acts: [btn('Mua', 'ink')] })}
      ${row({ pic: 'gift', name: 'Quà cho Tomori', small: 'Ấm trà gốm men lam.', gain: price(25), acts: [btn('Mua tặng', 'ink')] })}
    </ul>
    <h3>${ic('guest')}Khách ghé đảo</h3>
    <ul>${row({ pic: 'boat', name: 'Lái buôn thuyền mây', small: 'Neo ở bến khách, còn 3 giờ.', acts: [btn('Xem trên đảo', 'link')] })}</ul>
    <h3>${ic('shelf')}Kệ đồ lạ <span class="count">2/20</span></h3>
    <div class="shelf">${curio('compass', 'La bàn mây', 'Thuyền chợ nhận thêm 3 món mỗi ngày')}${curio('feather', 'Lông vũ xanh', 'Bùa bắn nhanh hơn 5%')}</div>
    <p class="more">Còn 18 món chưa về tay Nao: 11 ở lái buôn, 4 ở hạc đưa thư, 3 trong rương lạ.</p>
    ${how('Cách tính', 'Thuyền chợ ghé mỗi ngày, mua rẻ hàng dư. Đơn hạc giấy vẫn trả hời hơn.')}`,

  kitchen: () => `
    <h3>${ic('dish')}Chạn</h3>
    <div class="tiles">
      ${dishTile('soup', 'Súp bí', 2)}${dishTile('pie', 'Bánh cá', 1)}${dishTile('omelet', 'Trứng chiên thảo mộc', 0)}${dishTile('tea', 'Trà sương', 3)}
    </div>
    <h3>${ic('clock')}Đang nấu</h3>
    <ul><li class="wait">${ic('soup', 's24')}<span class="nm">Súp bí</span><span class="tm" style="grid-column:3;grid-row:1">còn 12 phút</span><span class="bar"><i style="width:35%"></i></span></li></ul>
    <h3>${ic('pot')}Nấu món</h3>
    <ul>
      ${row({ pic: 'soup', name: 'Súp bí', small: '12 phút · chợ trả 13 xu', info: item('stock', 9, 1) + item('wood', 5, 1), acts: [btn('Nấu', 'go')] })}
      ${row({ pic: 'pie', name: 'Bánh cá', small: '19 phút · chợ trả 17 xu', info: item('fish', 4, 2) + item('eggs', 7, 1) + item('wood', 5, 1), acts: [btn('Nấu', 'ink')] })}
      ${row({ pic: 'omelet', name: 'Trứng chiên thảo mộc', small: '8 phút · chợ trả 11 xu', info: item('eggs', 7, 3) + item('wood', 5, 1), acts: [btn('Nấu', 'ink')] })}
      ${row({ pic: 'tea', name: 'Trà sương', small: '15 phút · chợ trả 20 xu', info: item('potions', 3, 1) + item('crystal', 227, 3), acts: [btn('Nấu', 'ink')] })}
    </ul>
    <h3>${ic('moon')}Bữa tối trước đêm</h3>
    ${seg([['Không', '', true], ['Súp bí', 'soup'], ['Bánh cá', 'pie'], ['Trà sương', 'tea']], 'Bữa tối trước đêm')}
    ${how('Cách tính', 'Tomori nấu lần lượt từng món, theo giờ thật, cả khi bạn tắt trang. Nguyên liệu trừ ngay khi dặn nấu; chọn bữa tối trước đêm để được thêm sức.')}`,

  build: () => `
    <div class="lv">${ic('level', 's24')}Cấp 10 <small>· đảo đã lên cấp cao nhất</small></div>
    <div class="lvBar"><i style="width:100%"></i></div>
    <h3>${ic('hammer')}Làm được ngay</h3>
    <ul>
      ${row({ pic: 'crate', name: 'Giá củi thứ hai', small: 'Kho củi · kho củi +6 khúc', gain: price(50), acts: [btn('Xem chỗ', 'link'), btn('Dựng', 'go')] })}
      ${row({ pic: 'tea', name: 'Ấm trà, chuông gió', small: 'Sân trước cửa · mỗi sáng thêm 1 lời đặt hàng', gain: price(60), acts: [btn('Xem chỗ', 'link'), btn('Dựng', 'ink')] })}
    </ul>
    <h3>${ic('lock', 'mono')}Chưa đủ đồ</h3>
    <ul>
      ${row({ pic: 'hen', name: 'Chuồng gà rộng', small: 'Chuồng gà · mỗi đợt thêm 1 quả trứng', gain: price(180), info: item('wood', 5, 20), shut: 'Còn thiếu 15 khúc củi', label: 'Dựng' })}
    </ul>
    <p class="more">Còn 10 công trình khác mở ở các cấp sau.</p>
    ${how('Đảo đang giúp', 'Kho củi +12 khúc · Chẻ được nhiều củi hơn 20% · Mỗi sáng thêm 1 lời đặt hàng · Vườn cho nhiều bí hơn 15%.')}
    ${how('Album đảo', 'Nhà cối nước 3/5 · Guồng nước 2/4 · Vườn 2/4 · Bến câu 2/4 · Chuồng gà 1/3.')}`,

  defence: () => `
    <div class="sum"><span>${ic('crystal', 's18')}<b>227</b>tinh thể</span><span>${ic('core', 's18')}<b>0</b>lõi sương</span><span>${ic('moon', 's18')}<b>11</b>đêm đã giữ</span></div>
    <h3>${ic('ward')}Vòm và tháp</h3>
    <ul>
      ${row({ pic: 'ward', name: 'Vòm cổ ngữ', info: pips(3, 12) + '<span>cấp 3/12</span>', gain: price(135, 'crystal'), acts: [btn('Nâng', 'go')] })}
      ${row({ pic: 'tower', name: 'Tháp 1', info: pips(3, 10) + '<span>cấp 3/10</span>', gain: price(108, 'crystal'), acts: [btn('Nâng', 'ink')] })}
      ${row({ pic: 'tower', name: 'Tháp 2', info: pips(2, 10) + '<span>cấp 2/10</span>', gain: price(48, 'crystal'), acts: [btn('Nâng', 'ink')] })}
      ${row({ pic: 'tower', name: 'Tháp 3', info: pips(1, 10) + '<span>cấp 1/10</span>', gain: price(12, 'crystal'), acts: [btn('Nâng', 'ink')] })}
    </ul>
    <h3>${ic('tomori')}Bùa của Tomori</h3>
    ${seg([['Cầu lửa', 'fire', true], ['Mưa sao', 'starfall', false, true], ['Sương giá', 'frost', false, true]], 'Bùa Tomori dùng trong đêm')}
    <ul>
      ${row({ pic: 'starfall', name: 'Mưa sao', gain: price(30, 'crystal'), acts: [btn('Mở', 'ink')] })}
      ${row({ pic: 'frost', name: 'Sương giá', gain: price(30, 'crystal'), info: item('core', 0, 1), shut: 'Còn thiếu 1 lõi sương', label: 'Mở' })}
    </ul>
    <h3>${ic('moon')}Đêm yên</h3>
    <ul>${row({ name: 'Đang tắt', small: 'Ma sương vẫn lên mỗi đêm; vòm và tháp tự giữ đảo.', acts: [btn('Bật đêm yên', 'ink')] })}</ul>`,
};

function drawLedger(s) {
  const el = $('ledger');
  el.hidden = !s.ledger;
  if (!s.ledger) return;
  const r = s.res;
  el.innerHTML = `<div class="lHead">${ic('paw', 's22 mono')}<h2>Sổ của Nao</h2><button class="x" id="lClose" aria-label="Đóng sổ của Nao">${ic('close', 's18 mono')}</button></div>
    <div id="lStore" aria-label="Kho">${['wood', 'stock', 'fish', 'eggs', 'potions'].map(k => `<span class="need" title="${GOODS[k]}">${ic(GOOD_ICON[k], 's18')}<b>${Array.isArray(r[k]) ? r[k].join('/') : r[k]}</b></span>`).join('')}</div>
    <div class="lTabs" role="tablist" aria-label="Mục trong sổ">${TABS.map(([id, icon, label]) =>
      `<button class="lTab" role="tab" data-tab="${id}" aria-selected="${id === s.ledger}">${ic(icon, 's22')}${label}${BADGED[id] && id !== s.ledger ? '<span class="dot"></span>' : ''}</button>`).join('')}</div>
    <div class="lBody" role="tabpanel">${PANELS[s.ledger](s)}</div>`;
  if (narrow()) document.body.dataset.sheet = 'book';
}

/* ---------- panels ---------- */

function drawPanels(s) {
  const menu = $('menu');
  menu.hidden = !s.menu;
  if (s.menu) {
    const entry = (icon, label, state) => `<button role="${state === undefined ? 'menuitem' : 'menuitemcheckbox'}"${state === undefined ? '' : ` aria-checked="${state}"`}>${ic(icon, 'mono')}<span>${label}</span>${state === undefined ? ic('arrow', 's16 mono') : `<span class="tick">${ic('check', 's16 mono')}</span>`}</button>`;
    const settings = entry('weather', 'Mùa và thời tiết') + entry('gauge', 'Hiệu năng') + entry('sound', 'Âm thanh', false) + entry('roof', 'Mở mái nhà', false)
      + (narrow() ? '' : entry('eye', 'Chế độ ngắm', false)) + entry('camera', 'Tự xem chỗ vừa làm', true) + entry('tomori', 'Mũ phù thủy', true)
      + '<div class="sepLine"></div>' + `<div class="status">${ic('cloudsave', 'mono')}Chỉ lưu trên máy này</div>` + entry('figure', 'Nạp mô hình VRoid khác') + entry('reset', 'Chơi lại từ đầu…');
    // On a phone «Thêm» is five named rows; everything that is a setting lives one step in, under «Cài đặt».
    const view = `<div class="mGroup"><span>${ic('overview', 'mono')}Góc nhìn</span>${seg([['Toàn đảo', '', true], ['Góc phim'], ['Theo Tomori']], 'Góc nhìn')}</div>`;
    const first = entry('journal', 'Nhật ký của Tomori') + view + entry('eye', 'Chế độ ngắm', false) + entry('help', 'Điều khiển')
      + '<div class="sepLine"></div>' + `<button role="menuitem" data-go="menu-settings">${ic('settings', 'mono')}<span>Cài đặt</span>${ic('arrow', 's16 mono')}</button>`;
    const back = `<button role="menuitem" class="mBack" data-go="menu">${ic('arrow', 's16 mono')}<span>Cài đặt</span><span></span></button><div class="sepLine"></div>`;
    menu.innerHTML = !narrow() ? settings : s.menu === 'settings' ? back + settings : first;
  }
  const help = $('help');
  help.hidden = !s.help;
  if (s.help) help.innerHTML = `<h2>${ic('help', 's22 mono')}Điều khiển</h2><ul style="margin-top:8px">
    ${['Kéo để xoay', 'Cuộn hoặc chụm tay để zoom', 'Nhấp đúp để đến gần một chỗ', 'Bấm vào biển trên đảo để thu hàng về kho', 'Bấm vào chỗ làm việc để dặn Tomori', 'Tắt «Về toàn đảo» để xoay tự do', 'Phím H ẩn chữ'].map(t => `<li>${t}</li>`).join('')}</ul>
    <button>Xem lại cách chơi</button>`;
  const wx = $('wxp');
  wx.hidden = !s.wxp;
  if (s.wxp) wx.innerHTML = `<button class="gx" aria-label="Đóng bảng mùa và thời tiết">${ic('close', 's18 mono')}</button><h2>${ic('weather', 's24')}Mùa và thời tiết</h2>
    <h3>Mùa</h3>${seg([['Theo lịch', '', true], ['Xuân', 'spring'], ['Hạ', 'sun'], ['Thu', 'autumn'], ['Đông', 'snow']], 'Mùa')}
    <p class="note">Mỗi mùa kéo dài một tuần trên đảo. Hôm nay là ngày 1 của mùa xuân.</p>
    <h3>Thời tiết</h3>${seg([['Theo ngày', '', true], ['Nắng', 'sun'], ['Nhiều mây', 'cloud'], ['Mưa', 'rain'], ['Giông', 'storm'], ['Tuyết', 'snow'], ['Sương mù', 'fog']], 'Thời tiết')}
    <p class="note">Hôm nay trời quang cả ngày.</p>`;
  const perf = $('perf');
  perf.hidden = !s.perf;
  if (s.perf) perf.innerHTML = `<button class="gx" aria-label="Đóng bảng hiệu năng">${ic('close', 's18 mono')}</button><h2>${ic('gauge', 's24 mono')}Hiệu năng</h2>
    <h3>Giới hạn khung hình</h3>${seg([['Tự động', '', true], ['180'], ['90'], ['60'], ['45']], 'Giới hạn khung hình')}
    <p class="note">Màn hình 180 Hz. Tự động: 60 khung/giây khi bạn đang xoay hay theo Tomori, 30 khi để yên 20 giây, 20 sau 3 phút.</p>
    <h3>Chất lượng hình</h3>${seg([['Tự động'], ['Thấp'], ['Vừa'], ['Cao', '', true], ['Tối đa']], 'Chất lượng hình')}
    <h3>Đang chạy</h3>
    <dl id="pLive"><dt>Khung hình</dt><dd><b>30</b>khung/giây · đang để yên</dd><dt>GPU</dt><dd><b>9,9</b>ms mỗi khung · khoảng 30%</dd><dt>CPU</dt><dd><b>4,9</b>ms mỗi khung</dd>
      <dt>Lệnh vẽ</dt><dd><b>169</b>lệnh · 0,86 triệu tam giác</dd><dt>Hình ảnh</dt><dd>1600×900 · Cao · MSAA 4× · bóng đổ 2048</dd></dl>
    <h3>GPU theo lớp</h3>
    <div class="pLayers">${[['Cảnh và bóng đổ', 8.7], ['Độ sâu trường ảnh', 0.6], ['Phát sáng', 0.4], ['Chỉnh màu cuối', 0.2]].map(([name, ms]) => `<span>${name}</span><i><u style="width:${Math.max(3, ms / 8.7 * 100)}%"></u></i><b>${String(ms).replace('.', ',')} ms</b>`).join('')}</div>
    <h3>Đo chi tiết</h3><p class="note" style="margin-top:0">Vẽ thử bốn mức chất lượng, xen kẽ ba vòng, ở góc nhìn hiện tại.</p><button class="run">Đo bốn mức</button>`;
  const j = $('journal');
  j.hidden = !s.journal;
  if (s.journal) j.innerHTML = `<button class="x" aria-label="Đóng nhật ký">${ic('close', 's18 mono')}</button><h2>${ic('journal', 's24')}Nhật ký của Tomori</h2>`
    + s.journal.map(([day, lines]) => `<h3>${day}</h3>` + lines.map(([t, text, icon]) => `<p><time>${t}</time><span>${icon ? ic(icon, 's18') + ' ' : ''}${text}</span></p>`).join('')).join('');
  if (s.journal && narrow()) document.body.dataset.sheet = 'book';
  if (narrow() && (s.menu || s.help || s.wxp || s.perf)) document.body.dataset.sheet = 'panel';   // a full-width panel takes the clock's place
}

/* ---------- scenes ---------- */

let current = '';
function show(name) {
  const s = SCENES[name] || SCENES['return'];
  current = SCENES[name] ? name : 'return';
  // phone pictures: the grown spring island by day and by night, the autumn island with a guest at the pier otherwise
  const phonePlate = s.plate === 'day' ? 'plate-day-412.jpg' : s.time === 'night' ? 'plate-night-412.jpg' : 'plate-merchant-412.jpg';
  $('plate').style.backgroundImage = `url(img/${narrow() ? phonePlate : (s.file || `plate-${s.plate}-1600.jpg`)})`;
  document.body.dataset.time = s.time || 'day';
  document.body.toggleAttribute('data-narrow', narrow());
  delete document.body.dataset.sheet;
  drawStatus(s); drawTools(s); drawSlip(s); drawNews(s); drawCentre(s); drawMarks(s);
  drawLedger(s); drawPanels(s); drawCard(s); drawSpot(s);
  $('dev').innerHTML = Object.keys(SCENES).map(k => `<a href="?s=${k}" data-s="${k}" class="${k === current ? 'on' : ''}">${k}</a>`).join('');
}

// Just enough behaviour to walk through the design by hand.
document.addEventListener('click', e => {
  const link = e.target.closest('#dev a');
  if (link) { e.preventDefault(); history.replaceState(null, '', '?s=' + link.dataset.s); show(link.dataset.s); return; }
  const b = e.target.closest('button');
  if (!b) return;
  const s = SCENES[current];
  if (b.dataset.go) return show(b.dataset.go);
  if (b.classList.contains('grab')) { $('guest').classList.toggle('tall'); return sheetUp($('guest')); }
  if (b.id === 'bLedger') return show(s.ledger ? 'hud' : 'ledger-today');
  if (b.id === 'bJournal') return show(s.journal ? 'hud' : 'journal');
  if (b.id === 'bMenu' || b.id === 'bMore') return show(s.menu ? 'hud' : 'menu');
  if (b.id === 'bHelp') return show(s.help ? 'hud' : 'help');
  if (b.classList.contains('lTab')) return show('ledger-' + b.dataset.tab);
  if (b.id === 'lClose') return show('hud');
  if (b.classList.contains('x') || b.classList.contains('gx')) {
    if (s.card) return show(current.startsWith('phone') ? 'phone-merchant' : current.startsWith('merchant') ? 'merchant-closed' : 'hud');
    return show(s.news ? 'return' : s.slip ? 'merchant-closed' : 'hud');
  }
  if (b.closest('.speed')) { for (const q of b.parentElement.children) q.setAttribute('aria-pressed', q === b); return; }
  if (b.classList.contains('guest')) {
    const kind = s.marks[b.dataset.i].guest;
    if (current.startsWith('phone')) return show(s.card ? 'phone-merchant' : 'phone-merchant-open');
    return show({ chest: 'chest', boat: s.card ? 'merchant-closed' : 'merchant', crane: s.card ? 'hud' : 'crane' }[kind]);
  }
  if (b.classList.contains('sign') && s.plate === 'day') return show(s.spot === undefined ? 'spot' : 'hud');
  if (current === 'ledger-trade' && b.classList.contains('go')) return show('ledger-trade-sent');
  if (b.textContent.startsWith('8 củi')) return show('merchant-sold');
  if (b.textContent.startsWith('Đổi 8')) return show('crane-done');
});
addEventListener('resize', () => show(current));

if (query.has('shot')) document.body.dataset.shot = '1';
document.fonts.ready.then(() => show(query.get('s') || 'return'));
show(query.get('s') || 'return');
