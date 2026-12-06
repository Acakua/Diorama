  /* what happens on screen */
  /** After a trade: the stores and the HUD follow, the journal keeps a line. The answer itself is a receipt in the row that was pressed. */
  done(log,gold){tmpV.copy(this.p);tmpV.y+=island.position.y-.6;burst(tmpV,gold?Magic.C.gold:Magic.C.violet,20,.8);Sound.chime(gold?1:1.2);
    logJ(log);updStore();Status.tick();saveW();this.sig='';this.lsig='';this.sync();Mun.render(true)},
  /** A curio came home: the shelf counts it, marks it new for a while, and the caller's journal line names it. */
  got(id,how){UI.say('curio:'+id,'1',90);return how+' '+CURIO[id].name+'. '+this.line(id)+'.'},
  shelfText(){return'kệ đồ lạ '+this.s.own.length+'/'+Object.keys(CURIO).length},
  doSell(n){const w=this.s.want,k=w&&w.k,pay=w&&w.pay;if(this.sell(n))return;UI.say('guest:sell',UI.receipt('coin','+'+n*pay+' xu','đã bán '+n+' '+Orders.UNIT[k]));
    this.done('Nao bán '+n+' '+Orders.UNIT[k]+' cho lái buôn thuyền mây, được '+n*pay+' xu.',true)},
  doBuy(){const id=this.s.item;if(!id||this.buy())return;const log=this.got(id,'Nao trả lái buôn '+CURIO[id].cost+' xu, mang về');
    UI.say('guest:top',farmIcon(UI.CURIO[id]||'gift','s22')+'<span><b>Đã nhận '+CURIO[id].name+'</b> · '+this.shelfText()+'</span>');this.done(log,true)},
  doChest(){if(this.chest())return;UI.say('guest:chest',UI.receipt('crystal','+'+CHEST.cry+' tinh thể','đã mua một rương, trả '+CHEST.cost+' xu'));
    this.done('Nao mua của lái buôn một rương '+CHEST.cry+' tinh thể, trả '+CHEST.cost+' xu.',false)},
  doTrade(){const s=this.s,id=s.item,need=s.need&&this.needText(s.need),from=Orders.ORDER_T[s.who].from,cry=s.cry;if(this.trade())return;
    const log=id?this.got(id,'Nao gửi hạc '+need+' cho '+from+'; hạc để lại'):'Nao gửi hạc '+need+' cho '+from+'; hạc để lại '+cry+' tinh thể.';
    UI.say('guest:trade',id?farmIcon(UI.CURIO[id]||'gift','s22')+'<span><b>Đã nhận '+CURIO[id].name+'</b> · '+this.shelfText()+'</span>':UI.receipt('crystal','+'+cry+' tinh thể','đã gửi '+need));
    this.done(log,!id)},
  doOpen(){const b=this.unpack();if(!b)return;const what=b.item?CURIO[b.item].name:b.cry?b.cry+' tinh thể':b.coins+' xu';
    // the chest has no card: its answer stands on its own sign
    Signs.say(this.p,b.item?farmIcon(UI.CURIO[b.item]||'gift','s22')+'<span><b>Đã nhận '+what+'</b> · '+this.shelfText()+'</span>':UI.receipt(b.cry?'crystal':'coin','+'+what,'trong rương'),4.5);
    this.done(b.item?this.got(b.item,'Nao mở rương lạ ở mép đảo: bên trong là'):'Nao mở rương lạ ở mép đảo: bên trong có '+what+'.',!b.cry)},