  render(force){const el=$('lDef');if(!el||el.hidden)return;const d=W.def,rc=UI.heard('def'),sig=[d.tw.join(),d.ward,d.charm,d.charms.join(),Math.floor(d.cry),Math.floor(d.core),d.nights,d.lvl,d.calm,Math.floor(W.coins),this.on,rc?rc.html:''].join();
    if(!force&&sig===this.sig)return;this.sig=sig;el.textContent='';
    const sum=document.createElement('div');sum.className='sum';
    sum.innerHTML='<span>'+farmIcon('crystal','s18')+'<b>'+Math.floor(d.cry)+'</b>tinh thể</span><span>'+farmIcon('core','s18')+'<b>'+Math.floor(d.core)+'</b>lõi sương</span><span>'+farmIcon('moon','s18')+'<b>'+d.nights+'</b>đêm đã giữ</span>';el.append(sum);
    // a settled state once the ward, the three towers and both charms are maxed: no new defence choice is left, so say so plainly (GD3 C5)
    if(d.ward>=12&&d.tw.every(t=>t>=10)&&d.charms.includes('star')&&d.charms.includes('frost')){const done=document.createElement('p');done.className='note';done.textContent='Vòm và ba tháp đã vững hết mức. Đêm nào cũng giữ được; tinh thể dư để dành cho các công trình trên đảo, hoặc bật Đêm yên để Tomori ngủ trọn đêm.';el.append(done)}
    const head=(icon,text)=>{const h=document.createElement('h3');h.innerHTML=farmIcon(icon)+text;el.append(h)},list=()=>{const u=document.createElement('ul');el.append(u);return u};
    let amber=false;
    const gainOf=c=>[c.coins?UI.price(c.coins):'',c.cry?UI.price(c.cry,'crystal'):''].join(' ');
    head('ward','Vòm và tháp');const U=list();
    if(rc){const li=document.createElement('li');li.className='order sent';li.innerHTML='<span class="receipt">'+rc.html+'</span>';U.append(li)}
    const card=(pic,name,lvl,max,verb,k,a)=>{const top=lvl>=max,why=top?'':this.why(k,a),c=top?null:this.cost(k,a),open=!top&&!why;
      U.append(UI.row({pic,name,gain:top?'<span class="done">'+farmIcon('check','s16 mono')+'đã tối đa</span>':c?gainOf(c):'',info:UI.pips(lvl,max)+'<span>cấp '+lvl+'/'+max+'</span>',
        shut:why?why.replace(/\.$/,''):'',acts:top?[]:[{label:verb,kind:open&&!amber?'go':'ink',aria:verb+' '+name,fn:()=>this.buy(k,a)}]}));if(open)amber=true};
    card('ward','Vòm cổ ngữ',d.ward,12,'Nâng','ward');
    for(let i=0;i<3;i++){const t=d.tw[i];if(t)card('tower','Tháp '+(i+1),t,10,'Nâng','tw',i);else card('tower','Tháp '+(i+1),0,10,'Dựng','build',i)}
    head('tomori','Bùa của Tomori');
    const cn={bolt:'Cầu lửa',star:'Mưa sao',frost:'Sương giá'},ci={bolt:'fire',star:'starfall',frost:'frost'},seg=document.createElement('div');seg.className='seg';seg.setAttribute('role','group');seg.setAttribute('aria-label','Bùa Tomori dùng trong đêm');
    for(const k of this.NAME){const b=document.createElement('button'),has=d.charms.includes(k);b.innerHTML=farmIcon(ci[k],'s18')+cn[k]+(has?'':farmIcon('lock','s16 mono'));
      if(has){b.setAttribute('aria-pressed',d.charm==k?'true':'false');b.onclick=()=>this.buy('pick',k)}else{b.disabled=true;b.setAttribute('aria-pressed','false');b.title='Chưa mở.'}
      seg.append(b)}
    el.append(seg);
    const un=list();
    for(const k of this.NAME){if(d.charms.includes(k))continue;const why=this.why('unlock',k),c=this.cost('unlock',k);
      un.append(UI.row({pic:ci[k],name:cn[k],gain:gainOf(c),info:c.core?UI.item('core',Math.floor(d.core),c.core):'',shut:why?why.replace(/\.$/,''):'',acts:[{label:'Mở',kind:'ink',aria:'Mở bùa '+cn[k],fn:()=>this.buy('unlock',k)}]}))}
    if(!un.firstChild)un.remove();
    head('moon','Đêm yên');
    list().append(UI.row({name:d.calm?'Đang bật':'Đang tắt',small:d.calm?'Không có ma sương; Tomori ngủ trọn đêm, sáng ra không có tinh thể.':'Ma sương vẫn lên mỗi đêm; vòm và tháp tự giữ đảo.',acts:[{label:d.calm?'Tắt đêm yên':'Bật đêm yên',kind:'ink',fn:()=>this.buy('calm')}]}));
  }
};