# U1i: builds dao-coi-nuoc.html from the untouched page (git db57593) and the pieces in src/.
# Line numbers are those of the untouched page. Run from the repo root: python production/qa/evidence/U1i/tools/apply_u1i.py
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[5]
SRC = Path(__file__).resolve().parent / "src"
import subprocess
BASE = "db57593"   # the commit the U1i work started from
L = subprocess.run(["git", "show", BASE + ":dao-coi-nuoc.html"], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8").split("\n")
S = lambda n: (SRC / n).read_text(encoding="utf-8").rstrip("\n")
out = {}          # first line -> (last line, new text)
def rep(a, b, text): out[a] = (b, text)
def sub(n, old, new, count=1):
    line = out[n][1] if n in out else L[n - 1]
    assert line.count(old) >= 1, (n, old[:60])
    out[n] = (n, line.replace(old, new, count))

sub(6, "Be+Vietnam+Pro:wght@400;500&family=Literata:ital,opsz,wght@0,7..72,400;1,7..72,400", "Be+Vietnam+Pro:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,400..600;1,7..72,400..600")
rep(7, 264, "<style>\n" + S("ui.css") + "\n</style>")
rep(265, 433, S("body.html").lstrip("\n"))
sub(3871, "$('bModel').textContent", "$('bModelT').textContent")
sub(3878, "$('bModel').textContent", "$('bModelT').textContent")
sub(4045, "Toast.show('Đảo vừa đổi khác: '+t.name+' · '+line,'gold',6);", "UI.say('upg',farmIcon('hammer','s22')+'<span><b>Đã '+(i?'sửa':'dựng')+' '+t.name+'</b> · '+line+'</span>');   // the answer stands in the list that was pressed")
sub(4049, "Toast.hold('Đảo lên cấp '+n+' — Bạn mới: '+p.name+' · '+line,'gold',8)", "logJ('Đảo lên cấp '+n+'.');LedgerUI.ping('upg')")
sub(4049, "else Toast.hold('Đảo lên cấp '+n+': mở '+k+' chỗ làm mới','gold',8)", "else{logJ('Đảo lên cấp '+n+': mở '+k+' chỗ làm mới.');LedgerUI.ping('upg')}")
sub(4429, "document.createElement('b');b.textContent=e.h+' ';", "document.createElement('time');b.textContent=e.h;")
rep(4714, 4714, S("j1-icons-ui.js") + "\n" + L[4713])
rep(4757, 4768, S("j-box-take.js"))
rep(4779, 4790, S("j-box-line.js"))
rep(4806, 4820, S("j-mun.js"))
sub(4841, "note('Có đơn hàng mới bằng hạc giấy. Mở Sổ của Nao để xem.',5);", "LedgerUI.ping('trade');")
sub(4844, "note('Hạc giấy mang tới lời đặt hàng. Mở Sổ của Nao để chọn.',5)", "LedgerUI.ping('trade')")
rep(4845, 4845, S("j-orders-accept.js"))
rep(4853, 4853, S("j-orders-send.js"))
rep(4857, 4869, S("j-orders-render.js"))
rep(4880, 4924, S("j-upg.js"))
rep(4957, 4978, S("j-away-slip.js"))
rep(5069, 5069, S("j-def-hud.js"))
rep(5086, 5117, S("j-def-render.js"))
rep(5118, 5144, S("j-marks.js"))
sub(5193, "bấm vào dấu để nhặt", "bấm vào biển trên đảo để nhặt")
sub(5206, "if(why){Toast.show(why,'info',5);return false}", "if(why){Signs.say(this.chipAt(c),UI.why(why.replace(/\\.$/,'')),4.5);return false}")
sub(5215, "Marks.add(p,ic,", "Marks.add(p,'shard',")
sub(5216, "Marks.HAMMER", "'hammer'")
rep(5218, 5219, """    const read=()=>{const n=this.s.news;if(n&&!n.seen){n.seen=1;saveW()}if(Slip.reading){Slip.reading=false;Slip.sig='';Slip.render()}this.nsig=null;this.sync();Status.vals=null};
    $('dawnOk').onclick=read;$('dawnX').onclick=read;
    addEventListener('keydown',e=>{if(e.key=='Escape'&&!$('dawn').hidden)read()});""")
rep(5230, 5231, """    // the morning news: last night, and (opened from Nao's slip) what happened while Nao was away, one line and one picture each. While the slip
    // is up the news waits behind its link; without a slip an unread night shows it at once.
    const n=s.news,night=n&&(!n.seen||(Slip.reading&&Slip.night===n.d))?n:null,show=Slip.reading||(!!night&&!Slip.open),
      nsig=show?[Slip.reading?1:0,night?[n.d,n.held,n.pct,n.at,n.kills,n.fell,n.v,n.cap,n.chip?n.chip.k+(n.chip.i??''):'',n.old,n.ate,n.pot,n.charm,n.core].join():'',Slip.reading&&Slip.away?Slip.away.length:0,c?1:0].join('|'):'';
    if(nsig!==this.nsig){this.nsig=nsig;const el=$('dawn');if(!nsig)el.hidden=true;else{$('dawnDay').textContent='ngày '+(night?n.d:W.day);
        const IC=['ward','shard','tower','tomori'],lines=[...(Slip.reading&&Slip.away||[])];if(night)this.lines(n).forEach((t,i)=>lines.push([IC[i]||'info',t]));
        $('dawnLines').innerHTML=lines.map(([i,t])=>'<li>'+farmIcon(i,'s22')+'<span>'+UI.esc(t)+'</span></li>').join('');el.hidden=false}Status.vals=null}""")
sub(5328, "if(!document.hidden&&this.shownOnce)Toast.hold(KIND[k].came+' Ở lại '+span(s.till-Date.now())+'.','gold',7)", "LedgerUI.ping('trade')")
sub(5330, "if(!document.hidden&&!s.done)Toast.hold(KIND[k].gone,'info',5)", "")
rep(5351, 5363, S("j-guest-done.js"))
for n in (5281, 5283, 5285):   # the three hand-drawn guest icons: the signs use the farm set now
    assert L[n - 1].lstrip().startswith("icon:'<svg"), n
rep(5281, 5281, "  },")
rep(5283, 5283, "  },")
rep(5285, 5285, "  }")
sub(5211, "build(){const D=Place.def,ic=document.querySelector('.chip[data-k=\"cry\"] svg');", "build(){const D=Place.def;")
sub(6858, "Pins.place();", "")
sub(5367, "Marks.add(this.p,KIND[k].icon,()=>this.press(k))", "Marks.add(this.p,UI.GUEST[k],()=>this.press(k),'guest')")
sub(5369, "closest('.pin')", "closest('.sign')")
rep(5388, 5424, S("j-guest-ui.js"))
rep(5476, 5487, S("j-kitchen.js"))
rep(5489, 5545, S("j-status-toast.js"))
rep(5555, 5566, S("j-ledger-badge.js"))
sub(5572, "this.key=key;", "if(this.key!==key){const body=document.querySelector('#ledger .lBody');if(body)body.scrollTop=0}this.key=key;")
sub(5616, "note('Hôm nay thuyền chợ mua '+n+' '+Orders.UNIT[k]+' giá cao, tới 18:00.',6);", "logJ('Hôm nay thuyền chợ mua '+n+' '+Orders.UNIT[k]+' giá cao, tới 18:00.');LedgerUI.ping('trade');")
sub(5619, "logJ('Nao bán '", "UI.say('mkt:'+k,UI.receipt('coin','+'+pay+' xu','đã bán '+n+' '+Orders.UNIT[k]));Status.tick();logJ('Nao bán '")
sub(5621, "logJ('Nao mua một túi", "UI.say('mkt:buy',UI.receipt('crystal','+10 tinh thể','đã mua một túi, trả 40 xu'));Status.tick();logJ('Nao mua một túi")
sub(5623, "note(asleep?", "UI.say('mkt:gift',farmIcon('gift','s22')+'<span>'+(asleep?")
sub(5623, ",5,false);moodAdd(.12)", ")+'</span>');moodAdd(.12)")
rep(5625, 5645, S("j-market-render.js"))
sub(5673, "note('Xong mục tiêu: '+text+' · '+this.giftText(gift),5,false);", "UI.say('goal',farmIcon('flag','s22')+'<span><b>+'+this.giftText(gift)+'</b> · xong mục tiêu: '+text+'</span>');Status.tick();")
rep(5679, 5691, S("j-goals-render.js"))
sub(6207, "setPressed($('bJournal'),!j.hidden);renderJ();", "setPressed($('bJournal'),!j.hidden);renderJ();UI.sheet();")
sub(6209, "function shutLedger(){$('ledger').hidden=true;setPressed($('bLedger'),false)}", "function shutLedger(){$('ledger').hidden=true;setPressed($('bLedger'),false);UI.sheet()}")
sub(6210, "if(p.hidden)return;LedgerUI.setH();placePanel(p);p.style.maxHeight=Math.max(160,innerHeight-parseFloat(p.style.top)-16)+'px';Mun.render(true);", "LedgerUI.badge();if(p.hidden){UI.sheet();return}LedgerUI.setH();placePanel(p);Mun.render(true);Guest.lsig='';LedgerUI.open(LedgerUI.key,false);")
sub(6212, "$('lClose').onclick=()=>$('bLedger').click();", "$('lClose').onclick=()=>$('bLedger').click();$('jClose').onclick=()=>$('bJournal').click();")
rep(6233, 6268, S("j-pins-card.js"))
sub(6467, "function placePanel(el){el.style.top=Math.round(document.querySelector('#hud .tools').getBoundingClientRect().bottom+8)+'px'}", "function placePanel(el){if(LedgerUI.setH)LedgerUI.setH();UI.sheet()}   // U1: panels hang under the toolbar by CSS (--toolbar-h); a phone lays them out as sheets")
sub(6469, "setPressed($('bPerf'),PerfUI.open);", "setPressed($('bPerf'),PerfUI.open);UI.sheet();")
sub(6708, "setPressed($('bWx'),!p.hidden);", "setPressed($('bWx'),!p.hidden);UI.sheet();")
sub(6779, "const lineEl=$('line'),clockEl=$('clock'),dayLbl=$('dayLbl');", "const lineEl=$('line'),clockEl=$('clock');")
sub(6867, "dayLbl.textContent=WEEK[(W.day-1)%7]+' · ngày '+W.day+' · mùa '+SEAW[Math.max(0,Sea.cur)]+' · '+Wx.label()+' · '+moodLabel();", "Status.day();Status.views();UI.time();UI.sheet();")
sub(6944, "Object.assign(window.__dao,{mun:Mun,card:Card,", "Object.assign(window.__dao,{slip:Slip,status:Status,ui:UI,signs:Signs,toast:Toast,ledgerUI:LedgerUI,farmIcon,FARM_ICON,mun:Mun,card:Card,")

res, i = [], 1
while i <= len(L):
    if i in out:
        b, text = out[i]
        res.append(text)
        i = b + 1
    else:
        res.append(L[i - 1])
        i += 1
(ROOT / "dao-coi-nuoc.html").write_text("\n".join(res), encoding="utf-8", newline="\n")
print("wrote dao-coi-nuoc.html:", len(res), "lines")
