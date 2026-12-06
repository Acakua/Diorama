  /** How many orders the ledger holds at once. accept() refuses on this, and the «Nhận đơn» buttons are open or shut on this: one condition. */
  cap(){return 2+Grow.fx('order.slots')},
  room(){return Math.max(0,this.cap()-W.orders.length)},
  accept(j){if(this.room()<1)return false;const o=W.offers[j];if(!o)return false;W.offers.splice(j,1);this.create(o.t,o.pay);saveW();Mun.render(true);return true},