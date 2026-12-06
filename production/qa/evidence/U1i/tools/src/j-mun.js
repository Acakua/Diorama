  /** The buttons of the two standing requests; rebuilt when a new place is built. */
  build(){const F=$('lFocus'),C=$('lCrop');F.textContent='';C.textContent='';
    for(const k in BASKETS){if(!Box.has(k))continue;const b=document.createElement('button');b.dataset.k=k;b.innerHTML=UI.good(k,'s18')+ING[k][0].toUpperCase()+ING[k].slice(1);b.title=Box.name(k);b.onclick=()=>{Box.focus(k)};F.append(b)}
    cropRows(C,why=>{if(why)$('lCropNote').textContent=why});this.sig=''},
  /** Redraws the book when it is open and something in it has changed. */
  render(force){LedgerUI.badge();const el=$('ledger');if(!el||el.hidden)return;Orders.render(force);Upg.render(force);Def.render(force);Kitchen.render(force);Market.render(force);Goals.render(force);
    const keys=Object.keys(BASKETS).filter(k=>Box.has(k)),store=['wood','stock','fish','eggs','potions'].map(k=>Math.floor(W[k]||0)).join()+'/'+woodMax(),
      sig=keys.map(k=>k+Box.avail(k)+':'+Box.fill(k)+':'+Box.short(k)).join('|')+'|'+W.focus+'|'+W.crop+'|'+Math.round(Box.cap('stock'))+'|'+store;
    if(!force&&sig===this.sig)return;this.sig=sig;
    $('lStore').innerHTML=['wood','stock','fish','eggs','potions'].map(k=>'<span class="need" title="'+ING[k]+'">'+UI.good(k,'s18')+'<b>'+Math.floor(W[k]||0)+(k=='wood'?'/'+woodMax():'')+'</b></span>').join('');
    const L=$('lBoxes');L.textContent='';
    for(const k of keys){const li=document.createElement('li'),n=Box.avail(k),fill=Box.fill(k);li.className='wait';
      li.innerHTML=UI.good(k,'s24')+'<span class="nm">'+Box.name(k)+(n?'<b>'+n+'</b><small>'+BASKETS[k].u+'</small>':'')+'</span><button class="link">Xem chỗ</button>'
        +'<span class="bar'+(fill>=100?' full':'')+'"><i style="width:'+fill+'%"></i></span><span class="tm">'+Box.short(k)+'</span>';
      const v=li.querySelector('button');v.setAttribute('aria-label','Xem chỗ '+Box.name(k));v.onclick=()=>Box.view(k);L.append(li)}
    {const h=Box.horizon(),w=Box.waiting();$('lBoxNote').textContent=(w?'Bấm vào biển ở từng chỗ trên đảo để thu về kho. ':'')+(!h?'Mọi giỏ đã đầy.':h.first.k===h.last.k?'Giỏ ở '+BASKETS[h.first.k].loc+' đầy sau '+span(h.first.ms)+'.':'Giỏ đầy sớm nhất là ở '+BASKETS[h.first.k].loc+', sau '+span(h.first.ms)+'; mọi giỏ đầy sau '+span(h.last.ms)+'.')}
    for(const b of $('lFocus').children)setPressed(b,b.dataset.k===W.focus);
    $('lFocusNote').textContent='Tomori dành hai khoảng rảnh mỗi ngày cho '+BASKETS[W.focus].loc+'; chỗ này làm ra thêm một nửa.';
    $('lCropSec').hidden=!Box.has('stock');cropSync($('lCrop'));$('lCropNote').textContent=this.cropNote}};