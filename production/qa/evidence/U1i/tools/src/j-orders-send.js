  send(i){const o=W.orders[i];if(!o||this.can(o))return false;const from=this.ORDER_T[o.t].from,what=Object.entries(o.need).map(([k,n])=>n+' '+this.UNIT[k]).join(', ');
    for(const k in o.need)this.spend(k,o.need[k]);W.coins+=o.pay;W.sent++;GrowArt.apply('marks');W.orders.splice(i,1);
    // the receipt takes the sent order's place for a moment, so the next amber button does not slide under the pointer
    UI.say('order',UI.receipt('coin','+'+o.pay+' xu','đã gửi '+what+' cho '+from),14,{at:i});   // long enough to be read after the book has stepped aside for the crane (5 s)
    if(typeof updStore=='function')updStore();this.launchCrane();Status.tick();Mun.render(true);logJ('Tomori buộc gói hàng vào chân hạc giấy gửi '+from+'. Nao ghi thêm '+o.pay+' xu.');saveW();return true},