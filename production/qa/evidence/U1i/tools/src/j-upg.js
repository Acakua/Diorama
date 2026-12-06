  render(force){const L=$('lUpg'),S=$('lUpgShut');if(!L||!S)return;const G=Grow,pts=G.points(),lv=W.grow.lv,rc=UI.heard('upg'),
      sig=[lv,pts,Math.floor(W.coins),Math.floor(W.wood),Math.floor(W.def.cry),W.grow.pal,Object.values(W.grow.t).join(','),Box.hint('wood'),rc?rc.html:''].join('|');
    if(!force&&sig===this.sig)return;this.sig=sig;L.textContent='';S.textContent='';
    const KIND_IC={yield:'leaf',room:'crate',trade:'coin',kitchen:'pot',guard:'shield'},ZONE_IC={house:'house',garden:'pumpkin',wood:'crate',coop:'hen',dock:'rod'};
    const kindOf=k=>KIND_IC[GROW.keys[k]&&GROW.keys[k].k]||'leaf',icon=k=>farmIcon(kindOf(k),'s16');
    const top=$('lGrowLv'),bar=$('lGrowBar'),note=$('lGrowNote');
    if(top)top.innerHTML=farmIcon('level','s24')+(lv>=GROW.levels.length?'Cấp '+lv+' <small>· đảo đã lên cấp cao nhất</small>':'Cấp '+lv+' <small>· còn '+Math.max(0,GROW.levels[lv]-pts)+' điểm lên cấp '+(lv+1)+'</small>');
    if(bar){const lo=GROW.levels[lv-1]||0,hi=GROW.levels[lv];bar.style.width=(lv>=GROW.levels.length?100:clamp((pts-lo)/(hi-lo)*100,0,100)).toFixed(1)+'%'}
    if(note){note.textContent='';
      if(lv<GROW.levels.length){const names=G.opensAt(lv+1);
        let txt='Lên cấp '+(lv+1)+' sẽ mở: '+names.join(', ');const p=GROW.pals.find(x=>x.lv===lv+1);if(p)txt+=' · bạn mới: '+p.name;note.textContent=txt}}
    if(rc){const li=document.createElement('li');li.className='order sent';li.innerHTML='<span class="receipt">'+rc.html+'</span>';L.append(li)}
    const costOf=t=>(t.cost.coins||0)+(t.cost.wood||0)+(t.cost.cry||0);
    const open=G.open().sort((a,b)=>(b.t.act?1:0)-(a.t.act?1:0)||costOf(a.t)-costOf(b.t));
    const pinIdx=open.findIndex(o=>o.z==='house'&&o.i===0);
    const pin=pinIdx>=0?open.splice(pinIdx,1)[0]:null;
    const shown=lv>=2&&open.length>2&&!this.fold?2:open.length;
    const rows=pin?[pin,...open.slice(0,shown)]:open.slice(0,shown);
    let amber=false,can=0,shut=0;
    for(const {z,i,t} of rows){const why=G.can(z),c=t.cost,key=z+':'+i,fresh=lv>=2&&t.lv===lv&&!(W.grow.seen||[]).includes(key);
      const markSeen=()=>{if(!fresh)return;const s=W.grow.seen||(W.grow.seen=[]);if(!s.includes(key)){s.push(key);saveW();Upg.render(true)}};
      const gain=[c.coins?UI.price(c.coins):'',c.cry?UI.price(c.cry,'crystal'):''].join(' '),info=c.wood?UI.item('wood',Math.floor(W.wood),c.wood):'';
      // a closed project says once what is short; where the missing coins or logs can come from is one more quiet line under it
      let hint='',sell=null;
      const missCoins=(c.coins||0)-Math.floor(W.coins),missWood=(c.wood||0)-Math.floor(W.wood);
      if(why&&missCoins>0&&why==='Còn thiếu '+missCoins+' xu.'){const h=sellFor(missCoins,c);
        if(!h)hint='Xu đến từ đơn hạc giấy và thuyền chợ (Buôn bán).';
        else{hint=h.pay>=missCoins?'Bán '+h.n+' '+Orders.UNIT[h.k]+' ở chợ được '+h.pay+' xu.':'Bán hết hàng trong kho được '+h.pay+' xu; phần còn lại có thể đến từ đơn hạc giấy.';sell=h}}
      if(why&&missWood>0&&why==='Còn thiếu '+missWood+' củi.'){const h=Box.hint('wood');hint=h[0].toUpperCase()+h.slice(1)+'.'}
      const acts=[{label:'Xem chỗ',kind:'link',free:true,aria:'Xem chỗ '+GROW.zones[z].name,fn:()=>{markSeen();G.view(z)}}];
      if(sell)acts.push({label:'Bán '+sell.n+' '+(ING[sell.k]||Orders.UNIT[sell.k]),kind:'link',free:true,fn:()=>{Market.sell(sell.k,sell.n);Upg.render(true)}});
      acts.push({label:G.tier(z)?'Sửa':'Dựng',kind:!why&&!amber?'go':'ink',fn:()=>G.build(z),aria:(G.tier(z)?'Sửa ':'Dựng ')+t.name});
      if(!why)amber=true;
      const li=UI.row({pic:ZONE_IC[z]||kindOf(Object.keys(t.fx)[0]),name:t.name,tag:fresh?'mới':'',small:GROW.zones[z].name+' · '+(t.opens?t.opens+' · ':'')+G.line(t),gain,info,shut:why?why.replace(/\.$/,''):'',hint,acts});
      li.onclick=markSeen;(why?S:L).append(li);why?shut++:can++}
    if(open.length>shown){const li=document.createElement('li');li.className='fold';const b=document.createElement('button');b.className='link';b.textContent='Còn '+(open.length-shown)+' công trình khác';b.setAttribute('aria-label','Mở thêm '+(open.length-shown)+' công trình khác');b.onclick=()=>{Upg.fold=true;Upg.render(true)};li.append(b);L.append(li)}
    if(!can&&!rc)L.append(UI.empty(rows.length?'Chưa đủ đồ cho công trình nào. Xem bên dưới còn thiếu gì.':'Chưa có chỗ nào dựng được. Lên cấp đảo để mở thêm.'));
    $('lUpgShutH').hidden=S.hidden=!S.firstChild;
    const fxBox=$('lGrowFx');if(fxBox){fxBox.textContent='';
      for(const kind in GROW.kinds)for(const k in GROW.keys){if(GROW.keys[k].k!==kind)continue;const v=G.fx(k);if(!v)continue;
        const line=document.createElement('p');line.innerHTML=icon(k);line.append(document.createTextNode(GROW.keys[k].t(v)));fxBox.append(line)}}
    const album=$('lGrowAlbum');if(album){album.textContent='';
      for(const z in GROW.zones){const zz=GROW.zones[z],t=G.tier(z),row=document.createElement('div');row.className='alRow';
        row.innerHTML='<span class="nm">'+zz.name+' '+UI.pips(t,zz.tiers.length)+'</span><span class="cur">'+(t?zz.tiers[t-1].name:'Chưa dựng')+'</span><button class="link">Xem</button>';
        const view=row.querySelector('button');view.setAttribute('aria-label','Xem '+zz.name);view.onclick=()=>G.view(z);album.append(row)}}}};