  press(k){if(k=='drift'){this.doOpen();return}this.open?this.hide():this.show()},
  show(){const el=$('guest'),m=this.marks[this.here()];if(!m)return;Card.hide();this.open=true;this.sig='';el.classList.remove('tall');this.fill();el.hidden=false;
    UI.beside(el,m.b.getBoundingClientRect());UI.sheet();Status.vals=null},
  hide(){if(!this.open)return;this.open=false;$('guest').hidden=true;for(const k in KIND)this.marks[k]&&this.marks[k].b.classList.remove('open');UI.sheet();Status.vals=null},
  /** The guest's card: who it is, how long it stays, and one row for each thing it buys, sells or swaps. A row Nao can act on stands first, with
   *  the one amber button; a closed row says why once, beside its button. Redrawn only when something on it changed. */
  fill(){const k=this.here(),s=this.s;if(!k||k=='drift'){this.hide();return}
    const coins=Math.floor(W.coins),w=s.want,have=w?Orders.have(w.k):0,left=span(s.till-Date.now()),said=['guest:sell','guest:top','guest:chest','guest:trade'].map(q=>UI.heard(q)?q:'').join(),
      sig=[k,left,coins,w?w.k+w.n+':'+have:'',s.item,s.chests,s.done,s.need?Object.keys(s.need).map(g=>Orders.have(g)).join():'',said].join('|');
    if(sig===this.sig)return;this.sig=sig;
    const rows=[],heard=q=>{const r=UI.heard(q);return r?r.html:''};let info='',hint='';
    if(k=='boat'){info='Thuyền mây neo ở mép đảo thêm '+left+'.';
      {const n=Math.min(w.n,have),g=ING[w.k]||Orders.UNIT[w.k],why=w.n<1?'Lái buôn đã mua đủ':have<1?'Kho chưa có '+Orders.UNIT[w.k]+' nào':'',sell=q=>()=>this.doSell(q);
        rows.push({pic:UI.ICON[w.k]||w.k,name:'Bán '+Orders.UNIT[w.k],small:'Gấp đôi giá thường của thuyền chợ. '+(w.n>0?'Ông mua tới '+w.n+', kho có '+have+'.':''),gain:UI.each(w.pay,'món'),shut:why,receipt:heard('guest:sell'),
          acts:why?[{label:'Bán'}]:n>=2?[{label:'1 '+g+' '+UI.arrow()+' '+w.pay+' xu',fn:sell(1),aria:'Bán 1 '+Orders.UNIT[w.k]+' lấy '+w.pay+' xu'},{label:n+' '+g+' '+UI.arrow()+' '+n*w.pay+' xu',main:1,fn:()=>this.doSell(Math.min(this.s.want.n,Orders.have(this.s.want.k))),aria:'Bán '+n+' '+Orders.UNIT[w.k]+' lấy '+n*w.pay+' xu'}]:[{label:'1 '+g+' '+UI.arrow()+' '+w.pay+' xu',main:1,fn:sell(1),aria:'Bán 1 '+Orders.UNIT[w.k]+' lấy '+w.pay+' xu'}]})}
      if(s.item){const c=CURIO[s.item];rows.push({pic:UI.CURIO[s.item]||'gift',name:c.name,small:this.line(s.item)+', giữ mãi trên kệ đồ lạ.',gain:UI.price(c.cost),shut:coins<c.cost?'Còn thiếu '+(c.cost-coins)+' xu':'',acts:[{label:'Mua',main:1,fn:()=>this.doBuy(),aria:'Mua '+c.name}]})}
      rows.push({pic:'crystal',name:'Rương tinh thể',small:CHEST.cry+' tinh thể mỗi rương, còn '+s.chests+' rương.',gain:UI.price(CHEST.cost),shut:s.chests<1?'Lái buôn đã hết rương':coins<CHEST.cost?'Còn thiếu '+(CHEST.cost-coins)+' xu':'',receipt:heard('guest:chest'),acts:[{label:'Mua',main:1,fn:()=>this.doChest(),aria:'Mua rương tinh thể'}]});
      if(rows.every(r=>r.shut))hint='Chưa đổi được gì lúc này.'+(w.n>0&&BASKETS[w.k]?' '+(h=>h[0].toUpperCase()+h.slice(1))(Box.hint(w.k))+'.':'')}
    else{const from=Orders.ORDER_T[s.who].from,miss=[];for(const g in s.need){const n=s.need[g]-Orders.have(g);if(n>0)miss.push(n+' '+Orders.UNIT[g])}
      info=s.done?'Hạc đã nhận hàng và sắp bay về với '+from+'.':'Hạc mang thư của '+from+' và đợi thêm '+left+'.';
      rows.push({pic:s.item?UI.CURIO[s.item]||'gift':'crystal',name:s.item?'Đổi lấy '+CURIO[s.item].name:'Đổi lấy '+s.cry+' tinh thể',small:s.item?this.line(s.item)+', giữ mãi trên kệ đồ lạ.':'Thư xin một ít hàng, gửi lại tinh thể.',
        info:s.done?'':Object.entries(s.need).map(([g,n])=>UI.item(g,Orders.have(g),n)).join(''),shut:s.done?(heard('guest:trade')?'':'Hạc đã nhận hàng'):miss.length?'Còn thiếu '+miss.join(', '):'',receipt:heard('guest:trade'),
        acts:s.done&&heard('guest:trade')?[]:[{label:'Đổi',main:1,fn:()=>this.doTrade(),aria:'Đổi hàng với hạc'}]})}
    $('gHead').innerHTML=farmIcon(UI.GUEST[k],'s32')+'<h2 id="gName">'+KIND[k].who+'</h2><p id="gInfo">'+info+'</p>';
    const top=heard('guest:top'),H=$('gHint');H.hidden=!(top||hint);H.className=top?'receipt':'cHint';H.innerHTML=top||(hint?farmIcon('info','s18 mono')+hint:'');
    const R=$('gRows');R.textContent='';let amber=false;
    rows.sort((a,b)=>(a.shut?1:0)-(b.shut?1:0));   // what can be done stands first
    for(const r of rows){for(const a of r.acts){a.kind=a.main&&!r.shut&&!amber?'go':'ink';if(a.kind=='go')amber=true}R.append(UI.row(r))}
    $('gNote').textContent=k=='boat'&&!s.item&&!Object.keys(CURIO).some(id=>CURIO[id].by=='boat'&&!s.own.includes(id))?'Kệ đồ lạ đã đủ mọi món lái buôn có.':'';
    for(const q in KIND)this.marks[q]&&this.marks[q].b.classList.toggle('open',q===k);
    if(!$('guest').hidden)UI.sheet()},
  /** Flies the camera to the landing where guests stay. */
  view(){follow=false;setPressed($('bFollow'),false);const t=this.p.clone();t.y+=island.position.y-1.2;const d=camera.position.clone().sub(controls.target);d.setLength(13);if(d.y<5)d.y=5;camGoal={pos:t.clone().add(d),target:t,t:1.4}},
  /** A few times a second and after every change: time moves the guests, and the sign, the card and the ledger's lines follow. */
  sync(){if(!this.ready)return;this.step();const s=this.s,k=this.here();
    if(k&&!s.seen&&!document.hidden){s.seen=1}
    for(const q in KIND){const m=this.marks[q],on=q===k&&!(q=='crane'&&s.done);if(!on){Marks.show(m,false);continue}const ms=s.till-Date.now(),mins=Math.max(1,Math.round(ms/6e4)),tag='còn '+(mins<60?mins+' phút':Math.floor(mins/60)+' giờ');
      Marks.show(m,true,KIND[q].short,tag,q=='drift'?'Mở rương lạ ở mép đảo, '+span(ms)+' nữa rương trôi đi':KIND[q].who+': ở lại thêm '+span(ms))}
    if(this.open){if(k&&k!='drift')this.fill();else this.hide()}
    if(k&&!this.obj[k])this.make(k);
    const cr=this.obj.crane;if(cr&&cr.userData.src!==Crit.mail.g.children[0].geometry){island.remove(cr);delete this.obj.crane}   // the crane's Blender shape arrived after ours was copied: copy it again
    const led=$('ledger');if(led&&!led.hidden&&!$('lPanel-trade').hidden){const own=s.own,total=Object.keys(CURIO).length,fresh=own.filter(id=>UI.heard('curio:'+id)).join(),lsig=k+'|'+(k?span(s.till-Date.now()):'')+'|'+s.done+'|'+own.length+'|'+(W.sent||0)+'|'+fresh;
      if(lsig!==this.lsig){this.lsig=lsig;const G=$('lGuestNow');G.textContent='';
        if(k)G.append(UI.row({pic:UI.GUEST[k],name:KIND[k].who,small:k=='boat'?'Neo ở mép đảo, ở lại thêm '+span(s.till-Date.now())+'.':k=='crane'?(s.done?'Đã nhận hàng, sắp bay.':'Đợi ở mép đảo thêm '+span(s.till-Date.now())+'.'):'Mắc ở mép đảo, '+span(s.till-Date.now())+' nữa sẽ trôi đi.',acts:[{label:'Xem trên đảo',kind:'link',fn:()=>this.view()}]}));
        else G.append(UI.empty(this.begun()?'Mép đảo đang vắng khách. Khách ghé vài giờ rồi đi: khi thì lái buôn, khi thì hạc đưa thư, khi thì một chiếc rương trôi tới.':'Khách sẽ ghé mép đảo khi đảo đã gửi ba đơn hạc giấy; mới gửi '+(W.sent||0)+'.'));
        $('lShelfSum').textContent=own.length+'/'+total;const box=$('lShelf');box.hidden=!own.length;
        box.innerHTML=own.map(id=>'<div class="tile"><span class="pic">'+farmIcon(UI.CURIO[id]||'gift','s32')+'</span><span><b>'+CURIO[id].name+(UI.heard('curio:'+id)?'<span class="tag">mới</span>':'')+'</b><small>'+this.line(id)+'</small></span></div>').join('');
        const rest=by=>Object.keys(CURIO).filter(id=>CURIO[id].by==by&&!own.includes(id)).length,parts=[[rest('boat'),'ở lái buôn'],[rest('crane'),'ở hạc đưa thư'],[rest('drift'),'trong rương lạ']].filter(q=>q[0]).map(q=>q[0]+' '+q[1]);
        $('lShelfMore').textContent=own.length>=total?'Kệ đã đủ mọi món.':(own.length?'Còn '+(total-own.length)+' món chưa về tay Nao: ':'Kệ còn trống. Món lạ đến từ khách ghé mép đảo: ')+parts.join(', ')+'.'}}},