  /** What the place says about its basket, for its card: one sentence of context. The state line and the button under it say the rest. */
  line(k){const n=this.avail(k),u=Orders.UNIT[k];
    if(BASKETS[k].batch)return n?(this.held(k)?n+' '+u+' chưa cất được.':'Luống đã chín, chờ Nao thu.'):'Luống đang lớn. '+CROP[W.crop].name+' chín sau '+span(this.untilFull(k))+'.';
    if(this.held(k))return n+' '+u+' chưa cất được. Bán hoặc dùng bớt '+ING[k]+' thì thu tiếp được.';
    if(this.full(k))return'Tomori nghỉ tay tới khi Nao thu.';
    return n?'Giỏ đầy sau '+span(this.untilFull(k))+'.':'Chưa có gì để thu. '+span(this.untilNext(k))+' nữa có '+u+' đầu tiên.'},
  /** The same in a few words, for the ledger's row under the basket's bar. Two things can be full and each has its own words: the basket at
   *  the place (work stops, collect) and the store (nothing can be put away). */
  short(k){const n=this.avail(k);
    if(this.held(k))return this.storeFull(k)+', chưa cất được.';
    if(BASKETS[k].batch)return n?'Đã chín, chờ Nao thu.':'Đang lớn, chín sau '+span(this.untilFull(k))+'.';
    if(this.full(k))return'Giỏ đã đầy, dừng tới khi Nao thu.';
    return n?'Giỏ đầy sau '+span(this.untilFull(k))+'.':'Chưa có gì, '+span(this.untilNext(k))+' nữa có '+BASKETS[k].u+' đầu tiên.'},
  /** How full the basket is, 0..100, for its bar. */
  fill(k){return Math.round(clamp(W.box[k].p)*100)},
  /** Where a missing good will come from, for an order that waits for it. */
  hint(k){const n=this.avail(k);return n?n+' '+BASKETS[k].u+' đang chờ thu ở '+BASKETS[k].loc:BASKETS[k].loc+' có thêm sau '+span(this.untilNext(k))},