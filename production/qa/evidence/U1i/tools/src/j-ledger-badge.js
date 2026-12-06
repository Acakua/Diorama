  badge(){const send=this.senders(),dish=this.dishes();
    const fresh=send?send.split(',').filter(id=>!Object.hasOwn(this.ack,id)):[];
    if(fresh.length)this.tradeAlert=true;
    for(const id of fresh)this.ack[id]=1;
    if(dish>this.seenDish)this.kitchenAlert=true;this.seenDish=dish;
    const goal=Goals.claimable(),goalDot=!!goal&&goal!==this.seenGoals,upgDot=Grow.open().some(o=>Grow.can(o.z)==='');
    this.alert=this.tradeAlert||this.kitchenAlert||goalDot||upgDot;
    // the dot is amber: «có việc mới». It sits on the ledger's button and on each tab that is not the one being read
    const open=!$('ledger').hidden,dot=(id,on,key)=>{const d=$(id)&&$(id).querySelector('.dot');if(d&&d.hidden!==!(on&&!(open&&this.key===key)))d.hidden=!(on&&!(open&&this.key===key))};
    if($('bLedgerDot').hidden!==!this.alert)$('bLedgerDot').hidden=!this.alert;
    dot('lTab-trade',this.tradeAlert,'trade');dot('lTab-kitchen',this.kitchenAlert,'kitchen');dot('lTab-today',goalDot,'today');dot('lTab-upg',upgDot,'upg')},
  /** Something new for tab k (an offer, a guest at the landing): its dot lights; nothing is announced over the island. */
  ping(k){if(k==='trade'){if(!$('ledger').hidden&&this.key==='trade')return;this.tradeAlert=true}this.badge()},