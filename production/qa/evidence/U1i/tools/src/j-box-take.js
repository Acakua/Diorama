  /** Whole units that would go into the store if Nao collected at place k now: what waits, as far as the store has room. Every button that
   *  says "Thu n" reads this, and take() moves exactly this many. */
  fit(k){return Math.max(0,Math.min(this.avail(k),this.room(k)))},
  /** True while goods wait at place k and its store has no room for any of them. */
  held(k){return this.avail(k)>0&&this.room(k)<=0},
  /** "Kho củi đã đầy 18/18": the reason a place cannot be emptied, the same words on the sign's card, on Nao's slip and in the ledger. */
  storeFull(k){return k=='wood'?'Kho củi đã đầy '+Math.floor(W.wood)+'/'+woodMax():''},
  /** Moves what waits at place k into the store, as much as the store has room for, and returns how many went. The fraction left over starts the
   *  next fill, so an effect such as "+20%" holds on average. */
  take(k){this.step();const b=W.box[k],n=this.fit(k);if(n<=0)return 0;
    W[k]=(W[k]||0)+n;b.n=Math.max(0,b.n-n);const left=Math.floor(b.n+1e-9);b.p=BASKETS[k].batch?(left?1:0):Math.min(1,left/this.cap(k));b.at=this.now();return n},
  /** Nao collects at place k: the goods go to the stores, the HUD counts up, and the answer stands once, on the sign that was pressed (quiet: the
   *  caller writes the answer itself, as Nao's slip does). Returns how many went in; a store with no room takes none and the sign says why. */
  collect(k,quiet){if(!BASKETS[k])return 0;const n=this.take(k);
    if(!n){Pins.sync();return 0}
    const left=this.avail(k);
    Status.tick();Status.gain(k,n);
    if(!quiet)Pins.receipt(k,UI.good(k,'s22')+'<b class="num">+'+n+'</b> '+ING[k]+(left?' <small>· còn '+left+' ở '+BASKETS[k].loc+'</small>':''));
    const s=SPOTS.find(q=>q.k===k);if(s){tmpV.copy(s.pin);tmpV.y+=island.position.y-.45;burst(tmpV,k=='potions'?Magic.C.violet:k=='fish'?Magic.C.aqua:k=='eggs'?Magic.C.ember:Magic.C.gold,22,.8)}
    Sound.chime(1);updStore();this.draw(true);
    saveW();Pins.sync();Mun.render(true);return n},