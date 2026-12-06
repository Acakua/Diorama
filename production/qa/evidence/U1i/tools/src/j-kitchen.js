  render(force){const el=$('ledger');if(!el||el.hidden)return;const f=v=>Math.floor(v||0),
    sig=['stock','wood','fish','eggs','potions','cry'].map(i=>f(this.have(i))).join()+':'+Object.keys(RECIPE).map(k=>f(W.dish[k])).join()+W.cookQ.map(q=>q.k+Math.ceil(q.left)).join()+'|'+W.meal;
    if(!force&&sig===this.sig)return;this.sig=sig;
    $('lDish').innerHTML=Object.keys(RECIPE).map(k=>'<div class="tile'+(f(W.dish[k])?'':' none')+'"><span class="pic">'+UI.good(k,'s32')+'</span><span><span class="n">'+f(W.dish[k])+'</span><small>'+RECIPE[k].name+'</small></span></div>').join('');
    const Q=$('lCook');Q.textContent='';if(!W.cookQ.length)Q.append(UI.empty('Bếp đang rảnh.'));
    else W.cookQ.forEach((q,i)=>{const li=document.createElement('li'),left=Math.max(1,Math.ceil(q.left/(1+Grow.fx('cook.speed')))),all=Math.max(1,Math.round(RECIPE[q.k].cook/(1+Grow.fx('cook.speed'))));li.className='wait';
      li.innerHTML=UI.good(q.k,'s24')+'<span class="nm">'+RECIPE[q.k].name+'</span><span class="tm right">'+(i?'chờ · ':'')+'còn '+left+' phút</span>'+(i?'':'<span class="bar"><i style="width:'+Math.round(clamp(1-left/all)*100)+'%"></i></span>');Q.append(li)});
    const R=$('lRecipes');R.textContent='';let amber=false;const rows=[];
    for(const k in RECIPE){const why=this.can(k),min=Math.max(1,Math.round(RECIPE[k].cook/(1+Grow.fx('cook.speed'))));
      rows.push({pic:UI.ICON[k]||'dish',name:RECIPE[k].name,small:min+' phút · chợ trả '+Market.price(k)+' xu',info:Object.entries(RECIPE[k].need).map(([i,n])=>UI.item(i,f(this.have(i)),n)).join(''),shut:why?why.replace(/\.$/,''):'',
        acts:[{label:'Nấu',aria:'Nấu '+RECIPE[k].name,fn:()=>{this.queue(k);this.render(true)}}]})}
    rows.sort((a,b)=>(a.shut?1:0)-(b.shut?1:0));
    for(const r of rows){r.acts[0].kind=!r.shut&&!amber?'go':'ink';if(!r.shut)amber=true;R.append(UI.row(r))}
    const M=$('lMeal');M.textContent='';for(const k of['Không',...Object.keys(RECIPE).filter(k=>f(W.dish[k])>=1)]){const b=document.createElement('button');b.innerHTML=(k=='Không'?'':UI.good(k,'s18'))+(k=='Không'?'Không':RECIPE[k].name);b.setAttribute('aria-pressed',(k=='Không'?!W.meal:W.meal==k)?'true':'false');b.title=k=='Không'?'Không ăn gì trước đêm.':RECIPE[k].desc;b.onclick=()=>{this.choose(k=='Không'?null:k);this.render(true)};M.append(b)}
  }