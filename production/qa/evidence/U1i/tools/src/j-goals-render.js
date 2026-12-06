  render(force){const el=$('ledger');if(!el||el.hidden)return;const L=$('lGoals');if(!L)return;const done=W.goals.length,shown=this.shown(),rc=UI.heard('goal'),
      sig=W.goals.join()+':'+shown.map(id=>this.defs[id].need().join('/')).join('|')+(rc?rc.html:'');
    if(!force&&sig===this.sig)return;this.sig=sig;L.textContent='';
    const foot=$('lGoalFoot');
    if(rc){const li=document.createElement('li');li.className='order sent';li.innerHTML='<span class="receipt">'+rc.html+'</span>';L.append(li)}
    if(done>=this.IDS.length){const li=document.createElement('li');li.className='fin';li.textContent='Chương một đã xong. Người giữ đảo: Nao.';L.append(li);
      if(foot)foot.textContent='Đã xong '+done+'/'+this.IDS.length+' mục tiêu.';return}
    const gift=g=>'<span>Quà</span>'+(g.coins?UI.price(g.coins):'')+(g.cry?UI.price(g.cry,'crystal'):'')+(g.core?'<span class="price">'+farmIcon('core','s18')+g.core+'</span>':'');
    let amber=false;const rows=[];
    for(const id of shown){const g=this.defs[id],[have,want]=g.need(),ok=have>=want;
      rows.push({ok,name:g.text,gain:ok?'<span class="done">'+farmIcon('check','s16 mono')+want+'/'+want+'</span>':'<span class="count">'+Math.min(have,want)+'/'+want+'</span>',info:gift(g.gift),acts:ok?[{label:'Nhận quà',fn:()=>this.claim(id)}]:[]})}
    rows.sort((a,b)=>(b.ok?1:0)-(a.ok?1:0));
    for(const r of rows){if(r.acts[0]){r.acts[0].kind=amber?'ink':'go';amber=true}L.append(UI.row(r))}
    if(foot)foot.textContent='Đã xong '+done+'/'+this.IDS.length+' mục tiêu.'}
};