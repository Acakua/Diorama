  /** Back on the island: Nao's slip says what waits, with one action; what happened meanwhile is kept for the morning news it links to. */
  show(){
    const s=this.sum;if(!s)return;this.sum=null;
    const gone=span(s.real*1000),L=[['clock','Nao vắng '+gone+'.'+(s.long?' Đảo đã sang ngày '+W.day+'.':'')]];
    const done=Object.keys(s.cooked).map(k=>s.cooked[k]+' '+DISHU[k]);
    if(done.length)L.push(['pot','Bếp nấu xong '+done.join(', ')+'.']);
    if(this.quiet&&!this.nightRes)L.push(['moon','Đêm qua yên: sương chưa kịp tụ lại sau đêm trước.']);
    {const g=Guest.note();if(g)L.push([UI.GUEST[Guest.here()]||'guest',g])}
    if(s.offers)L.push(['crane','Hạc giấy mang tới '+s.offers+' lời đặt hàng mới.']);
    if(this.lv1>this.lv0){let k=0;for(let n=this.lv0+1;n<=this.lv1;n++)k+=Grow.opensAt(n).length;
      L.push(['level','Đảo lên cấp '+this.lv1+': mở '+k+' chỗ làm mới.'])}
    logJ('Nao mở sổ ghi: bạn vắng '+gone+', Tomori vẫn giữ '+(Grow.has('house')?'bếp':'lửa trại')+' ấm.');
    Slip.show(L);
  }
};
/* ---------- Nao's slip (U1): on coming back, one small paper under the status says what waits, with one action and one way to the news ---------- */
const Slip={open:false,reading:false,away:null,night:0,done:'',sig:'',
  show(lines){const n=Dawn.s&&Dawn.s.news;this.night=n&&!n.seen?n.d:0;this.open=true;this.reading=false;this.away=lines||null;this.done='';this.sig='';Card.hide();Guest.hide();this.render();Dawn.nsig=null;Dawn.sync();Status.vals=null},
  hide(){if(!this.open)return;this.open=false;this.reading=false;this.away=null;this.done='';this.render();Dawn.nsig=null;Dawn.sync();Status.vals=null},
  /** Collects at every place whose store has room, through the same Box.collect a sign uses, and writes what really went in: the receipt is
   *  built from what each call returned and from what is left in each basket afterwards. */
  collect(){const got=[],left=[];
    for(const k in BASKETS){if(Box.avail(k)<1)continue;const n=Box.fit(k)>0?Box.collect(k,true):0,rest=Box.avail(k);if(n)got.push([k,n]);if(rest)left.push([k,rest])}
    if(!got.length){this.sig='';this.render();return got}
    const rest=left.map(([k,n])=>'Còn '+n+' ở '+BASKETS[k].loc).join(' · '),why=left.map(([k])=>Box.held(k)?Box.storeFull(k):'').filter(Boolean).join(' · ');
    this.done=got.length==1
      ?UI.good(got[0][0],'s22')+'<span><b>Đã cất '+got[0][1]+(rest?'':' '+Orders.UNIT[got[0][0]])+'</b>'+(rest?' · '+rest:'')+(why?'<small>'+why+'</small>':'')+'</span>'
      :farmIcon('basket','s22')+'<span><b>Đã cất '+got.map(([k,n])=>n+' '+Orders.UNIT[k]).join(', ')+'</b>'+(rest||why?'<small>'+[rest,why].filter(Boolean).join(' · ')+'</small>':'')+'</span>';
    this.sig='';this.render();return got},
  /** A few times a second while it is open: the rows and the button follow the baskets and the stores. */
  render(){const el=$('slip');if(!this.open||this.reading){if(!el.hidden)el.hidden=true;return}
    const keys=Object.keys(BASKETS).filter(k=>Box.avail(k)>0),fit=keys.filter(k=>Box.fit(k)>0),g=Guest.here(),gs=Guest.s,shards=Dawn.s?Dawn.s.shards.length:0,
      nn=Dawn.s&&Dawn.s.news,news=!!(this.away||(nn&&(!nn.seen||nn.d===this.night))),
      sig=keys.map(k=>k+Box.avail(k)+'/'+Box.fit(k)+Box.full(k)).join()+'|'+Math.floor(W.wood)+'|'+g+(g?span(gs.till-Date.now())+gs.done:'')+'|'+shards+'|'+Status.sendable+'|'+this.done+'|'+news;
    if(sig===this.sig&&!el.hidden)return;this.sig=sig;
    const rows=[];
    for(const k of keys){const n=Box.avail(k),f=Box.fit(k),u=Orders.UNIT[k];
      rows.push('<li'+(f?'':' class="held"')+'>'+UI.good(k,'s24')+'<span><b>'+n+'</b> '+u+' chờ thu<small>'
        +(!f?UI.why(Box.storeFull(k)):f<n?UI.STORE[k]+' còn '+f+' chỗ':Box.name(k)+(Box.full(k)?(BASKETS[k].batch?' · đã chín':' · giỏ đã đầy'):''))+'</small></span></li>')}
    if(g&&!(g=='crane'&&gs.done))rows.push('<li>'+farmIcon(UI.GUEST[g],'s24')+'<span>'+KIND[g].who+'<small>'+(g=='drift'?span(gs.till-Date.now())+' nữa rương trôi đi':'ở lại thêm '+span(gs.till-Date.now()))+'</small></span></li>');
    if(shards)rows.push('<li>'+farmIcon('shard','s24')+'<span><b>'+shards+'</b> mảnh tinh thể ở mép đảo<small>Bấm vào biển của từng mảnh để nhặt</small></span></li>');
    if(Status.sendable)rows.push('<li>'+farmIcon('order','s24')+'<span><b>'+Status.sendable+'</b> đơn gửi được<small>Trong Sổ của Nao, mục Buôn bán</small></span></li>');
    // the button promises only what will happen: one place names its goods and the number that fits the store, several places count the places
    // that will give something; when nothing fits it stays where the hand expects it, shut, with the reason beside it, and nothing is amber
    let act='';
    if(fit.length==1)act='<button class="go" id="slipGo">Thu '+Box.fit(fit[0])+' '+Orders.UNIT[fit[0]]+'</button>';
    else if(fit.length>1)act='<button class="go" id="slipGo">Thu cả '+fit.length+' chỗ</button>';
    else if(keys.length)act='<button disabled>Thu '+ING[keys[0]]+'</button>'+UI.why(Box.storeFull(keys[0]));
    el.innerHTML='<button class="x" id="slipX" aria-label="Cất phiếu">'+farmIcon('close','s18 mono')+'</button>'
      +(this.done?'<p class="receipt">'+this.done+'</p>':'')
      +(rows.length?'<ul>'+rows.join('')+'</ul>':this.done?'':'<p class="sHead">Chưa có gì chờ Nao lúc này.</p>')
      +'<div class="acts">'+act+(news?'<button class="link" id="slipNews">Xem bản tin sáng</button>':'')+'</div>';
    el.hidden=false;
    $('slipX').onclick=()=>this.hide();
    if($('slipGo'))$('slipGo').onclick=()=>this.collect();
    if($('slipNews'))$('slipNews').onclick=()=>{this.reading=true;this.render();Dawn.nsig=null;Dawn.sync()}}
};