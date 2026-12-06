    el.hidden=false;const top='Đêm '+(W.def.nights+1)+' · Sóng '+this.wave+'/6',gain='Tan '+this.kills+' ·'+this.cryGain;
    if(this.hudTopT!==top){this.hudTopT=top;this.hudTop.innerHTML=farmIcon('moon','s18')+top}
    this.hudBar.style.width=pct.toFixed(1)+'%';this.hudBar.classList.toggle('low',pct<35);
    if(this.hudGainT!==gain){this.hudGainT=gain;this.hudGain.innerHTML=farmIcon('ghost','s18')+'Tan '+this.kills+' ·'+farmIcon('crystal','s18')+'+'+this.cryGain+' tinh thể'}},