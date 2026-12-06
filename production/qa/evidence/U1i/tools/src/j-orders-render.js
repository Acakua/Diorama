  drop(i){const o=W.orders[i];if(!o)return false;W.orders.splice(i,1);delete UI.said.order;saveW();Mun.render(true);return true},
  /** Why an order cannot be sent yet, in one sentence for the place beside its button: what is short, and where more will come from. */
  shortWhy(o){const parts=[];for(const k in o.need){const n=o.need[k]-this.have(k);if(n<=0)continue;
      parts.push('Thiếu '+n+' '+(ING[k]||this.UNIT[k])+(BASKETS[k]?' · '+(needWhy(k)||Box.hint(k)):''))}
    return parts.join(' · ')},
  /** The orders Nao holds, then what the cranes offer. An order has three parts: the goods with have/need, the reward, the button.
   *  While the ledger is full the offers stay readable, every «Nhận đơn» is shut, and the reason is said once at the head of the list. */
  render(force){const L=$('lOrders'),O=$('lOffers');if(!L||!O)return;const cap=this.cap(),room=this.room(),rc=UI.heard('order');
    const sig=W.orders.map(o=>o.id+':'+o.t+':'+Object.entries(o.need).map(([k,n])=>k+n).join(',')+':'+o.pay+':'+o.d).join('|')+'|'+W.offers.map(o=>o.t+':'+o.pay).join('|')+'|'+this.K.map(k=>this.have(k)).join()+'|'+Object.keys(BASKETS).map(k=>Box.hint(k)).join()+'|'+cap+'|'+(rc?rc.at+rc.html:'');
    if(!force&&sig===this.sig)return;this.sig=sig;L.textContent='';O.textContent='';
    $('lOrderCount').textContent=W.orders.length+'/'+cap;
    const body=(t,need)=>'<span class="items">'+Object.entries(need).map(([k,n])=>UI.item(k,this.have(k),n)).join('')+'</span>';
    const sent=()=>{const li=document.createElement('li');li.className='order sent';li.innerHTML='<span class="receipt">'+rc.html+'</span>';L.append(li)};
    let amber=false;
    W.orders.forEach((o,i)=>{if(rc&&rc.at===i)sent();
      const t=this.ORDER_T[o.t],li=document.createElement('li'),why=this.can(o)?this.shortWhy(o):'';
      li.className='order'+(why?' shut':'');
      li.innerHTML='<span class="from">'+t.from+'</span><button class="link drop">Bỏ đơn</button>'+body(t,o.need)
        +'<span class="pay">'+UI.arrow()+UI.price(o.pay,'coin','+')+'</span><button class="send">Gửi hàng</button>'+(why?UI.why(why):'');
      const go=li.querySelector('.send'),x=li.querySelector('.drop');
      if(why)go.disabled=true;else{go.classList.add(amber?'ink':'go');amber=true}
      go.onclick=()=>{const j=W.orders.findIndex(u=>u.id===o.id);if(j>=0)this.send(j)};
      x.setAttribute('aria-label','Bỏ đơn của '+t.from);
      x.onclick=()=>{if(x.confirmTimer){clearTimeout(x.confirmTimer);x.confirmTimer=null;const j=W.orders.findIndex(u=>u.id===o.id);if(j>=0)this.drop(j);return}
        x.textContent='Bỏ thật?';x.setAttribute('aria-label','Bỏ thật đơn của '+t.from+'?');x.confirmTimer=setTimeout(()=>{x.textContent='Bỏ đơn';x.setAttribute('aria-label','Bỏ đơn của '+t.from);x.confirmTimer=null},4000)};
      L.append(li)});
    if(rc&&rc.at>=W.orders.length)sent();
    if(!W.orders.length&&!rc)L.append(UI.empty('Chưa có đơn nào. Hạc giấy thường tới vào buổi sáng.'));
    const note=$('lOfferNote');
    if(!W.offers.length){note.hidden=true;delete O.dataset.closed;O.append(UI.empty('Sáng mai hạc giấy lại mang lời đặt hàng tới.'));return}
    note.hidden=false;
    if(room>0){note.textContent='Sổ còn chỗ cho '+room+' đơn nữa.';delete O.dataset.closed}
    else{note.innerHTML=farmIcon('lock','s16 mono')+' Sổ đang nhận đủ '+cap+' đơn. Gửi hoặc bỏ một đơn thì nhận thêm được.';O.dataset.closed='ledger-full'}
    W.offers.forEach((o,i)=>{const t=this.ORDER_T[o.t],li=document.createElement('li');
      li.className='order'+(room>0?'':' shut');
      li.innerHTML='<span class="from">'+t.from+'</span>'+body(t,t.need)+'<span class="pay">'+UI.arrow()+UI.price(o.pay,'coin','+')+'</span><button class="take">Nhận đơn</button>';
      const b=li.querySelector('.take');b.setAttribute('aria-label','Nhận đơn của '+t.from);
      if(room>0)b.classList.add('ink');else b.disabled=true;   // the same condition accept() refuses on
      b.onclick=()=>this.accept(i);O.append(li)})}};