const Pins={els:{},
  build(){for(const k in BASKETS){const s=SPOTS.find(q=>q.k===k);if(!s)continue;
      const m=Signs.add(s.pin,UI.ICON[k],e=>{if(Box.held(k)){const r=m.b.getBoundingClientRect();Card.show(s,r.left+r.width/2,r.bottom);return}Box.collect(k)});m.b.dataset.k=k;this.els[k]=m}
    this.sync()},
  /** The answer to a collect stands on the sign of place k. */
  receipt(k,html){const s=SPOTS.find(q=>q.k===k);if(s)Signs.say(s.pin,html)},
  /** Counts and labels follow the baskets; called a few times a second and after every change, not every frame. The number on a sign is what
   *  waits there. «đầy» / «chín» means the basket is full (press to empty it); «kho đầy» means the store has no room, and that sign does not invite a press. */
  sync(){for(const k in BASKETS){const m=this.els[k];if(!m)continue;const n=Box.avail(k),on=Box.ready(k);if(!on){Signs.set(m,false);continue}
      const full=Box.full(k),held=Box.held(k),fit=Box.fit(k),u=Orders.UNIT[k],at=Box.name(k).toLowerCase();
      const lab=held?n+' '+u+' còn ở '+at+', kho đầy, chưa cất được':'Thu '+fit+' '+u+' ở '+at+(fit<n?', '+n+' đang chờ, kho còn '+fit+' chỗ':'')+(full?(BASKETS[k].batch?', đã chín':', giỏ đã đầy'):'');
      Signs.set(m,true,n,held?'kho đầy':'',lab,held||!full?'':BASKETS[k].batch?'chín':'đầy',held)}},};
const Card={s:null,hov:false,msg:'',msgT:0,sig:'',
  build(){cropRows($('sCrop'),why=>{this.msg=why;this.msgT=performance.now()+5000;this.sig='';this.fill()})},
  /** Opens the card of place s beside its sign, or beside the point pressed when the sign is not up; on a phone it is a sheet from the bottom. */
  show(s,x,y){const el=$('spot'),m=Pins.els[s.k];Guest.hide();this.s=s;this.msg='';this.sig='';el.classList.remove('tall');this.fill();el.hidden=false;
    const r=m&&!m.b.hidden&&m.b.style.visibility!=='hidden'?m.b.getBoundingClientRect():{left:x,right:x,top:y,bottom:y};UI.beside(el,r);UI.sheet()},
  /** One sentence of context, one state line, then the button it explains, then the standing requests that belong to the place. Two different
   *  things can be full and each has its own words: the basket here («Giỏ đã đầy»: work stops, the amber button empties it) and the store
   *  («Kho … đã đầy»: nothing can be put away, the button is shut and no button is amber). The button's number is Box.fit, what take() will move. */
  fill(){const s=this.s;if(!s)return;const k=s.k,n=Box.avail(k),fit=Box.fit(k),held=Box.held(k),full=Box.full(k),on=W.focus===k,u=Orders.UNIT[k],b=$('sGo'),f=$('sFocus'),cr=$('sCrop');
    if(this.msg&&performance.now()>this.msgT)this.msg='';
    const sig=[k,s.name,n,fit,held,full,on,W.crop,Math.floor(W.wood),this.msg,Box.line(k)].join('|');
    if(k==='stock')cropSync(cr);
    if(sig===this.sig)return;this.sig=sig;
    $('sHead').innerHTML=UI.good(k,'s32')+'<h2 id="sName">'+s.name+'</h2>';
    $('sInfo').textContent=Box.line(k);
    const st=$('sState');
    st.innerHTML=held?UI.why('').replace('</span>','<b>'+Box.storeFull(k)+'</b></span>')
      :!n?'':farmIcon('basket','s16')+'<span>'+(full?'<b>'+(BASKETS[k].batch?'Luống đã chín':'Giỏ đã đầy')+'</b> · ':'')+n+' '+u+' chờ thu'+(fit<n?' · '+UI.STORE[k].toLowerCase()+' còn '+fit+' chỗ':'')+'</span>';
    st.hidden=!n;
    b.textContent=held?'Thu '+ING[k]:'Thu '+fit+' '+u;b.hidden=!n;b.disabled=!fit;b.className=fit?'go':'';   // nothing waiting: no dead button, the sentence above says when
    f.innerHTML=farmIcon('tomori','s18')+(on?'Tomori đang ưu tiên chỗ này':'Dặn Tomori ưu tiên chỗ này');setPressed(f,on);
    cr.hidden=k!=='stock';
    $('sNote').textContent=this.msg||(k==='stock'?Mun.cropNote:'Mỗi giỏ khoảng '+Math.round(Box.cap(k))+' '+u+', đầy trong '+span(Box.hours(k)*36e5)+(on?'':'. Được ưu tiên thì thêm một nửa')+'.');
    if(!$('spot').hidden)UI.sheet()},
  hide(){if(!this.s&&$('spot').hidden)return;$('spot').hidden=true;this.s=null;UI.sheet()}};
$('sGo').onclick=()=>{const s=Card.s;if(!s)return;Box.collect(s.k);Card.sig='';Card.fill()};
$('sFocus').onclick=()=>{const s=Card.s;if(!s)return;Box.focus(s.k);Card.sig='';Card.fill()};
$('sClose').onclick=()=>Card.hide();