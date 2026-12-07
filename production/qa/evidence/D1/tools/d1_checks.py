# D1: the checks behind notes.md, kept so that a new session can run them again. Observations only, no verdict.
# Needs the headless test browser:  PT_PORT=9387 PT_WEB=8787 node tools/orchestra/playtest.mjs start D1
# From the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/D1/tools"); from d1 import *; from d1_checks import *
# U1i's helpers (grown island, views, real mouse and finger through CDP) are used as they are, pointed at this session's ports by d1.py / c1i.use_u1i().
# Shortcuts these use: the grown test island is injected state (U1i's scenario.js); views are set by code; a "finger" is a CDP touch event; the hen in
# hen_at_coop is put beside the coop by the test. A size override ends with its session: every measurement that needs a size sets it in its own plan.
import json
import time

import numpy as np

import d1
from d1 import *

r2h, hands, r4h = use_u1i()
S16 = (1600, 900)
PHONE = (412, 860)
GO = lambda page=PAGE: [{"touchMode": False}, {"go": d1.BASE_URL + page + "?t=" + str(int(time.time() * 1000)), "ready": "game", "settle": 2500}]

PETLOOK = "JSON.stringify({bed:__dao.job.bedW,says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ')),tip:(()=>{const j=__dao.job;return j.tipL?{hidden:j.tipL.hidden,lead:j.tipL.style.translate+' / '+j.tipL.style.rotate+' / '+j.tipL.style.scale,dot:j.tipD.style.translate}:null})(),q:__dao.job.q.map(j=>j.k)})"
SAYS = "JSON.stringify({says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ').slice(0,60)),rows:[...document.querySelectorAll('#pins .tray button')].filter(b=>b.getBoundingClientRect().width>0).length,q:__dao.job.q.map(j=>j.k)})"
BED_HIT = "(()=>{const D=__dao,W_=innerWidth,H_=innerHeight,cv=document.getElementById('w');let n=0,x0=1e9,y0=1e9,x1=-1,y1=-1;const pts=[];for(let y=60;y<H_-40;y+=2)for(let x=0;x<W_;x+=2){const el=document.elementFromPoint(x,y);if(el!==cv)continue;const s=D.spotAt(x,y,true,24);if(s&&s.k==='stock'){n++;x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x);y1=Math.max(y1,y)}}return JSON.stringify({px:n*4,box:n?[x0,y0,x1-x0+2,y1-y0+2]:null})})()"
TMAP = "(()=>{const D=__dao,cv=document.getElementById('w'),W_=innerWidth,H_=innerHeight,s=D.spots.find(q=>q.k==='stock'),B=D.job.bedW,rows=[];const inBed=(x,y)=>!!(B&&B.on&&D.job.inBed(x,y));let n=0;for(let y=0;y<H_;y+=2){let row='';for(let x=0;x<W_;x+=2){let c='0';if(document.elementFromPoint(x,y)===cv){const q=D.spotAt(x,y,true,24);if(q?q.k==='stock':inBed(x,y)){c='1';n++}}row+=c}rows.push(row)}return JSON.stringify({n,rows,win:B&&B.on?B.box.map(v=>Math.round(v)):null})})()"
PET_PTS = "(()=>{const D=__dao,cam=D.underCamera,pr=(x,y,z)=>{const v=cam.position.clone().set(x,y,z).project(cam);return [Math.round((v.x*.5+.5)*innerWidth),Math.round((-v.y*.5+.5)*innerHeight),v.z<1]};let isl=D.P.root;while(isl.parent)isl=isl.parent;let island=null;isl.traverse(o=>{if(o.name==='path ribbon')island=o.parent});const by=island.position.y;const hens=D.hens.filter(e=>e.g.visible).map(e=>pr(e.x,e.g.position.y+.1,e.z)),S=D.crit2.sheep,hub=D.place.mill.hub.getWorldPosition(cam.position.clone()),h=D.anim.hearthL.position;const at=p=>p[2]&&p[0]>8&&p[1]>8&&p[0]<innerWidth-8&&p[1]<innerHeight-8&&document.elementFromPoint(p[0],p[1])===document.getElementById('w')?D.pet.at(p[0],p[1],10)+'|'+(D.spotAt(p[0],p[1],true,10)||{k:''}).k+'|'+(D.job.overTom(p[0],p[1],10)?'tom':''):'covered';const sh=pr(S.x,S.y+by,S.z),ml=pr(hub.x,hub.y,hub.z),hr=pr(h.x,h.y,h.z);return JSON.stringify({hens:hens.map(p=>[p,at(p)]),sheep:[sh,at(sh),D.crit2.sheepOn,S.state],mill:[ml,at(ml),D.grow.has('mill')],hearth:[hr,at(hr)],hour:+document.getElementById('clock').textContent.replace(':','.')})})()"
PSTATE = "JSON.stringify({says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ')),q:__dao.job.q.map(j=>j.k),papers:['slip','guest','ledger','journal','dawn'].filter(id=>{const e=document.getElementById(id);return e&&!e.hidden}),whirl:+(__dao.place.mill.whirl||0).toFixed(2),rain:+__dao.crit2.sheep.rain.toFixed(2),sheepY:+__dao.crit2.sheep.y.toFixed(3),hop:__dao.hens.map(e=>+(e.hop||0).toFixed(2)),hearth:+__dao.anim.hearthL.intensity.toFixed(2),store:{wood:Math.floor(__dao.W.wood),fish:__dao.W.fish,eggs:__dao.W.eggs,potions:__dao.W.potions,stock:__dao.W.stock,coins:__dao.W.coins}})"
VIEW_HENS = '(()=>{const D=__dao,H=D.world.HENS;D.anchor=false;D.setView([H[0]-3.2,D.world.hAt(H[0],H[1])+3.4,H[1]+4.6],[H[0],D.world.hAt(H[0],H[1])+.2,H[1]]);return 1})()'
VIEW_HEARTH = '(()=>{const D=__dao,h=D.anim.hearthL.position;D.anchor=false;D.toggleRoof(true);D.setView([h.x+3.5,h.y+6.5,h.z+5],[h.x+.6,h.y,h.z+.3]);return 1})()'
NIGHT = [{"eval": "__dao.setHour(22.2);__dao.settle(400);1", "quiet": True}, {"wait": 600}]
PUT_HEN_AT_COOP = {"eval": "(()=>{const D=__dao,s=D.spots.find(q=>q.k==='eggs'),e=D.hens.find(h=>h.g.visible);e.x=e.tx=(s.p0.x+s.p1.x)/2-.25;e.z=e.tz=(s.p0.z+s.p1.z)/2+.45;e.wait=99;return 1})()", "quiet": True}
St = lambda n: {"eval": PSTATE, "label": "st:" + n}


def at_view(view, wait=1200):
    """The grown test island at 1600 x 900 with the camera put by `view` (set twice: the anchored view lifts its limits a frame late)."""
    return r4h.grown(S16) + [{"eval": view, "quiet": True}, {"wait": 200}, {"eval": view, "quiet": True}, {"wait": wait}]


def MARK(kind, want=""):
    """Puts an unseen 2 px marker (no pointer events) where a thing is drawn now; a real press on the marker's place lands on the canvas there.
    kind: 'hen' (want: '' = a hen on no workplace, 'stock' / 'eggs' = a hen within that place's reach), 'sheep', 'mill', 'hearth'."""
    return ("(()=>{const P=JSON.parse(" + PET_PTS + ");let p=null;if('%s'==='hen'){const h=P.hens.find(q=>q[1]==='hen|%s|');p=h&&h[0]}else p=P['%s'][0];"
            "let m=document.getElementById('qa-pt');if(!m){m=document.createElement('i');m.id='qa-pt';m.style.cssText='position:fixed;width:2px;height:2px;pointer-events:none;opacity:0;z-index:99';document.body.append(m)}"
            "if(!p){m.style.left='-50px';return null}m.style.left=(p[0]-1)+'px';m.style.top=(p[1]-1)+'px';return JSON.stringify(p)})()") % (kind, want, kind)


def pet_press(name, pre, kind, want="", finger=False, shots=True, waits=(120, 900), outdir=None):
    """One real press on a small thing: the state before, 0.12 s after and about 1 s after, with a picture of each (stage/<name>-0/1/2.jpg)."""
    outdir = outdir or STAGE
    shot = lambda i: [{"shot": str(outdir / f"{name}-{i}.jpg")}] if shots else []
    plan = list(pre) + ([{"touchMode": True}] if finger else []) + [St("0")] + shot(0) + [{"eval": MARK(kind, want), "label": "mark"}, {"pressEl": "#qa-pt", "finger": finger, "settle": 0}, {"wait": waits[0]}, St("a")] + shot(1) + \
        [{"wait": waits[1]}, St("b")] + shot(2) + ([{"touchMode": False}] if finger else [])
    r = run_raw(plan, timeout=600)
    out = {x["eval"][3:]: json.loads(x["value"]) for x in r if isinstance(x, dict) and str(x.get("eval", "")).startswith("st:")}
    mark = r4h.vals(r, "mark")
    out["at"] = json.loads(mark[0]) if mark and mark[0] else None
    out["problems"] = problems(r)
    return out


def bed_taps(size, view=None, finger=True, shot=None, inset=3, page=PAGE):
    """Real taps on a 3 x 3 grid over the bed's window (its corners `inset` px inside): each should bring the garden's answer with its three rows; then a
    real press on the egg sign. The window is read in one session and tapped in the next, with the same island and view set again; 1 s between taps."""
    pre = GO(page) + r4h.grown(size, view) + ([{"touchMode": True}] if finger else [])
    r = run_raw(pre + [{"eval": PETLOOK, "label": "pet0"}, r4h.L("0"), {"eval": BED_HIT, "label": "bedhit"}], timeout=600)
    b = json.loads(r4h.vals(r, "pet0")[0])["bed"]
    out = {"size": list(size), "view": view or 0, "input": "finger" if finger else "mouse", "window": [round(v, 1) for v in b["box"]], "on": b["on"], "signs": r4h.looks(r)["0"]["signs"],
           "bedRegionBySpotOnly": json.loads(r4h.vals(r, "bedhit")[0]), "taps": [], "problems": problems(r)}
    if not b["on"]:
        return out
    x0, y0, x1, y1 = b["box"]
    pts = [[round(x0 + inset + (x1 - x0 - 2 * inset) * i / 2), round(y0 + inset + (y1 - y0 - 2 * inset) * j / 2)] for j in range(3) for i in range(3)]
    plan = list(pre) + [{"eval": PETLOOK, "label": "pet1"}]
    for n, p in enumerate(pts):
        plan += [({"touch": [p]} if finger else {"tap": p}), {"wait": 350}, {"eval": SAYS, "label": f"tap:{n}"}]
        if shot and n == 4:
            plan += [{"eval": PETLOOK, "label": "tip"}, r4h.L("block"), {"shot": str(shot)}]
        plan += [{"eval": "__dao.job.trayHide();1", "quiet": True}, {"wait": 650}]
    plan += [{"pressEl": "#pins .sign[data-k=eggs]", "finger": finger}, {"wait": 400}, {"eval": SAYS, "label": "eggs"}] + ([{"touchMode": False}] if finger else [])
    r = run_raw(plan, timeout=600)
    out["windowWhenTapped"] = [round(v, 1) for v in json.loads(r4h.vals(r, "pet1")[0])["bed"]["box"]]
    for n, p in enumerate(pts):
        v = json.loads(r4h.vals(r, f"tap:{n}")[0])
        out["taps"].append({"at": p, "garden": any("Vườn bí" in s for s in v["says"]), "rows": v["rows"]})
    eggs = r4h.vals(r, "eggs")
    out["eggsPress"] = json.loads(eggs[0]) if eggs else None
    tip = r4h.vals(r, "tip")
    out["tip"] = json.loads(tip[0])["tip"] if tip else None
    looks = r4h.looks(r)
    out["block"] = looks["block"]["says"] if "block" in looks else None
    out["problems"] += problems(r)
    out["all"] = all(t["garden"] and t["rows"] == 3 for t in out["taps"])
    return out


def max_square(rows):
    """The side (px) of the largest square of touchable points in a 2 px grid of '0' / '1' rows."""
    a = np.array([[c == "1" for c in r] for r in rows], dtype=np.int32)
    dp = np.zeros_like(a)
    best = 0
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            if a[i, j]:
                dp[i, j] = 1 if i == 0 or j == 0 else 1 + min(dp[i - 1, j], dp[i, j - 1], dp[i - 1, j - 1])
                best = max(best, int(dp[i, j]))
    return best * 2


def touch_map(page, size=PHONE, yaws=range(0, 360, 15)):
    """For each view: every point of the scene (2 px grid) where a finger's tap is a tap on the growing bed (no sign or paper over it, and the page
    gives it to the garden): the area in px2 and the largest square inside it. Works on the page before D1 too (it has no window)."""
    plan = GO(page) + r4h.grown(size) + [{"touchMode": size[0] < 700}]
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, {"wait": 1100}, {"eval": TMAP, "label": f"yaw:{y}"}]
    r = run_raw(plan + [{"touchMode": False}], timeout=600)
    out = {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", "")).startswith("yaw:") and x.get("value"):
            v = json.loads(x["value"])
            out[int(x["eval"][4:])] = {"area": v["n"] * 4, "square": max_square(v["rows"]), "win": v["win"]}
    return out, problems(r)


def watch(page=PAGE, hour=15.2, samples=60, every=8):
    """Tomori fishing, watched for samples x every x 0.05 s: cloth and boots against the drawn deck (page-watch.js). Set the dock's tier first:
    run([js("page-save.js", {"less": {"dock": 0}}, "save", d1.C1_TOOLS)])  (0 = tier 4, 2 = tier 2, 3 = tier 1)."""
    plan = [{"size": [1600, 900]}, go(page)] + setup_steps("high", hour, 2, focus="fish") + \
        [tomo({"hour": hour, "focus": "fish", "frames": 10, "a": 0, "d": 2.6, "h": 0.1, "steps": 100}, "tomo"), d1js("page-watch.js", {"samples": samples, "every": every}, "watch")]
    r = run(plan, timeout=600)
    v = values(r, "watch")
    return (v[0] if v else None), problems(r)
