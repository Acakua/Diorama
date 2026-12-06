  /** What the boat pays for n of good k right now: the same sum sell() adds to the purse (the wished good at 1,5 times for as many as it still wants). */
  quote(k,n){const w=W.wish,boost=w&&w.day===W.day&&w.k===k&&hour>=8&&hour<18?Math.min(n,w.left):0,base=this.P[k]+Grow.fx('price.'+k)+(Object.hasOwn(RECIPE,k)?Grow.fx('price.dish'):0);return boost*Math.round(base*1.5)+(n-boost)*base},
  render(force){const el=$('ledger');if(!el||el.hidden)return;const L=$('lMkt');if(!L)return;const room=this.room(),wish=W.wish&&W.wish.day===W.day?W.wish:null,bucket=hour<8?0:hour<18?1:2,said=Object.keys(UI.said).filter(q=>q.startsWith('mkt:')&&UI.heard(q)).join(),
      sig=W.day+':'+room+':'+Math.floor(W.coins)+':'+W.gift.day+':'+W.gift.given+':'+W.gift.use+':'+Math.max(0,Sea.cur>=0?Sea.cur:seasonNow())+':'+bucket+':'+(wish?wish.k+','+wish.left:'' )+':'+Orders.K.map(k=>Orders.have(k)).join()+':'+said;
    if(!force&&sig===this.sig)return;this.sig=sig;L.textContent='';
    const roomEl=$('lMktRoom');if(roomEl)roomEl.textContent=hour<8?'Sáng nay thuyền chợ sẽ mong một món.':'Hôm nay thuyền còn nhận '+room+' món.';
    const rows=[],heard=q=>{const r=UI.heard(q);return r?r.html:''},cap=t=>t[0].toUpperCase()+t.slice(1);
    for(const k of Orders.K){if(needWhy(k))continue;const n=Orders.have(k),wanted=wish&&wish.k===k&&bucket===1&&wish.left>0,rc=heard('mkt:'+k);if(n<=0&&!wanted&&!rc)continue;
      const g=ING[k]||Orders.UNIT[k],u=BASKETS[k]?BASKETS[k].u:'món',m=Math.min(n,room,5),sell=q=>()=>this.sell(k,q),
        why=n<1?'Kho chưa có '+Orders.UNIT[k]+' nào':room<1?'Thuyền chợ hôm nay đã nhận đủ '+(15+Grow.fx('market.room'))+' món':'';
      // a sale button says what the press brings: «2 trứng → 8 xu»
      const acts=why?[{label:'Bán'}]:[{label:'1 '+g+' '+UI.arrow()+' '+this.quote(k,1)+' xu',fn:sell(1),aria:'Bán 1 '+Orders.UNIT[k]+' lấy '+this.quote(k,1)+' xu'}];
      if(!why&&m>=2)acts.push({label:m+' '+g+' '+UI.arrow()+' '+this.quote(k,m)+' xu',fn:sell(m),aria:'Bán '+m+' '+Orders.UNIT[k]+' lấy '+this.quote(k,m)+' xu'});
      rows.push({pic:UI.ICON[k]||'dish',name:cap(g),small:wanted?'Thuyền đang mong món này, còn nhận '+wish.left+'.':'Kho có '+n+'.',gain:UI.each(this.price(k),u),shut:why,acts,receipt:rc})}
    {const why=W.coins<40?'Còn thiếu '+(40-Math.floor(W.coins))+' xu':'';
      rows.push({pic:'crystal',name:'Túi tinh thể',small:'10 tinh thể cho vòm cổ ngữ.',gain:UI.price(40),shut:why,acts:[{label:'Mua',aria:'Mua túi tinh thể',fn:()=>this.buy()}],receipt:heard('mkt:buy')})}
    const gift=W.gift,season=MARKET_TREATS[Math.max(0,Sea.cur>=0?Sea.cur:seasonNow())],item=gift.given<GIFTS.length?GIFTS[gift.given]:season,price=gift.given<GIFTS.length?Math.min(60,25+5*gift.given):30,givenToday=gift.day===W.day;
    const giftWhy=givenToday?'Hôm nay Nao đã tặng quà rồi':W.coins<price?'Còn thiếu '+(price-Math.floor(W.coins))+' xu':'',grc=heard('mkt:gift');
    rows.push({pic:'gift',name:'Quà cho Tomori',small:cap(item.name)+'.',gain:UI.price(price),shut:grc&&givenToday?'':giftWhy,acts:grc&&givenToday?[]:[{label:'Mua tặng',fn:()=>this.gift()}],receipt:grc});
    rows.sort((a,b)=>(a.shut?1:0)-(b.shut?1:0));
    for(const r of rows)L.append(UI.row(r));
    }