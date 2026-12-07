# D2: the checks behind notes.md, kept so that a new session can run them again. Observations only, no verdict.
# Needs the headless test browser:  PT_PORT=9389 PT_WEB=8789 node tools/orchestra/playtest.mjs start D2 --fresh
# From the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/D2/tools"); from d2 import *; from d2_checks import *
# Shortcuts these use: the grown test island is injected state (U1i's scenario.js); views are set by code; a "finger" is a CDP touch event.
import json
import time

import numpy as np

import d2
from d2 import *

YAWS = list(range(0, 360, 15))


def best_square(rows, letters="bw"):
    """The largest square of points a tap gives to the bed, in a 2 px grid: (side in px, [x, y] of its top left corner)."""
    a = np.array([[c in letters for c in r] for r in rows], dtype=np.int32)
    dp = np.zeros_like(a)
    best, at = 0, None
    for i in range(a.shape[0]):
        for j in range(a.shape[1]):
            if a[i, j]:
                dp[i, j] = 1 if i == 0 or j == 0 else 1 + min(dp[i - 1, j], dp[i, j - 1], dp[i - 1, j - 1])
                if dp[i, j] > best:
                    best, at = int(dp[i, j]), [(j - int(dp[i, j]) + 1) * 2, (i - int(dp[i, j]) + 1) * 2]
    return best * 2, at


def angle_table(page=PAGE, size=PHONE, yaws=YAWS, shots=None, tag="yaw", scen_name="hud", extra=None, keep_rows=False):
    """For every view (the grown test island turned `yaw` degrees from the opening view, set twice a frame apart as U1i round 4 found necessary):
    touch-map.js after the signs have settled - the area a finger's tap gives to the growing bed, the largest square in it, the bed's window,
    every sign with its box, overlapping pairs, places with goods waiting that show no sign. One session for all views."""
    plan = GO(page) + r4h.grown(size, None, scen_name, extra) + [{"touchMode": size[0] < 700}]
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, {"wait": 1300}, d2js("touch-map.js", None, f"yaw:{y}")]
        if shots:
            plan += [{"shot": str(shots / f"{tag}-{y:03d}.jpg")}]
    r = run_raw(plan + [{"touchMode": False}], timeout=900)
    out = {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", "")).startswith("yaw:") and x.get("value"):
            v = json.loads(x["value"])
            side, at = best_square(v["rows"])
            row = {"area": v["n"] * 4, "square": side, "squareAt": at, "win": v["win"], "bedAxis": v["bedAxis"], "yawRead": v["yaw"],
                   "signs": [[s["k"] + (":edge" if s["side"] == "edge" else ":far" if s["side"] == "far" else ""), s["text"], s["box"]] for s in v["signs"]],
                   "overlaps": v["overlaps"], "missing": v["missing"], "leastMargin": v["leastMargin"]}
            if keep_rows:
                row["rows"] = v["rows"]
            out[int(x["eval"][4:])] = row
    return out, problems(r)


# ---- what stands on the island after a tap on the bed: the garden's answer, its mark to the bed, the signs -------------------------------------
ANCHOR = ("(()=>{const j=__dao.job,B=j.bedW,vis=e=>!!e&&!e.hidden;const box=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]};"
          "const blk=[...document.querySelectorAll('#pins .notice.at.seeds')].filter(e=>!e.hidden)[0];"
          "const top=(x,y)=>{const e=document.elementFromPoint(x,y);return e?(e.id||(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)||e.tagName).toString().slice(0,30):''};"
          "const dot=vis(j.tipD)?box(j.tipD):null,lead=vis(j.tipL)?box(j.tipL):null;"
          "return JSON.stringify({win:B.on?B.box.map(Math.round):null,seen:B.seen===undefined?null:B.seen,block:blk?box(blk):null,rows:[...document.querySelectorAll('#pins .tray button')].filter(b=>b.getBoundingClientRect().width>0).length,"
          "way:blk&&blk.querySelector('.way')?blk.querySelector('.way').innerText.replace(/\\n+/g,' '):null,"
          "dot,lead,leadLen:vis(j.tipL)?Math.round(parseFloat(j.tipL.style.scale)*100):null,dotUnder:dot?top((dot[0]+dot[2])/2,(dot[1]+dot[3])/2):null,"
          "says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ').slice(0,60)),q:j.q.map(x=>x.k+(x.sow?':sow':'')),"
          "toast:!document.getElementById('notice').hidden,"
          "signs:[...document.querySelectorAll('#pins .sign')].filter(b=>!b.hidden&&b.style.visibility!=='hidden'&&b.getBoundingClientRect().width>0).map(b=>[(b.dataset.k||'mark')+(b.dataset.side?':'+b.dataset.side:''),box(b)])})})()")
DEBUG = ("(()=>{const D=__dao,B=D.job.bedW,S=D.signs;return JSON.stringify({B:{on:B.on,seen:B.seen,pool:B.pool,pooled:B.pooled,x:B.x,y:B.y,box:B.box,claim:B.claim,sc:B.sc,sf:B.sf,c1:B.m.c1,c0:B.m.c0,rim:B.m.rim,o:B.m.o},"
         "rim:(S.rim||[]).map(m=>({k:m.b?m.b.dataset.k:'bed',fake:!!m.fake,rim:m.rim,c0:m.c0,c1:m.c1,o:m.o,w:m.w,h:m.h,ax:m.ax,ay:m.ay,ex:m.ex,ey:m.ey,shown:m.shown,side:m.side})),"
         "fix:(S.fix||[]).map(b=>Array.from(b).map(Math.round)),hold:S.hold})})()")


def brief(problem_list, width=300):
    return [p[:width] for p in problem_list[:4]] + ([f"... {len(problem_list)} in all"] if len(problem_list) > 4 else [])


def print_table(table):
    for yaw, row in table.items():
        print(yaw, "area", row["area"], "sq", row["square"], row["squareAt"], "win", row["win"], "axis", row["bedAxis"],
              [s[0] for s in row["signs"]], "over", row["overlaps"], "missing", row["missing"], "margin", row["leastMargin"])


def fresh_profile_steps(page=PAGE):
    """A save that is really new (cleared from another page of the same origin), then the game. The grown test island laid over it keeps the camp
    cauldron as its potion place until a reload (the page moves it to the tower only on load or on a real upgrade): the judge's session of D1."""
    return [{"touchMode": False}, {"go": d2.BASE_URL + "tools/", "settle": 300},
            {"eval": "(()=>{for(const k of Object.keys(localStorage))if(k.startsWith('dao'))localStorage.removeItem(k);return Object.keys(localStorage).length})()", "label": "cleared"},
            {"go": d2.BASE_URL + page + "?fresh=" + str(int(time.time())), "ready": "game", "settle": 2500}]


NO_TOAST = {"eval": "(()=>{const D=__dao,n=document.getElementById('notice');D.toast.q.length=0;if(D.toast.cur){clearTimeout(D.toast.tm);D.toast.cur=null}n.hidden=true;D.signs.keepAt=0;return 1})()", "quiet": True}


def tap_bed(tag, page=PAGE, size=PHONE, view=None, fresh=False, at=None, outdir=None, wait=700, finger=True):
    """One real tap on the bed's window (its middle, or `at`), on the grown test island; what stands there before and after, with a picture of each.
    A news toast that happens to be up is put away first (it changes where the signs stand); `toast` in the result says whether one was up at the reading."""
    outdir = outdir or d2.STAGE
    pre = (fresh_profile_steps(page) if fresh else GO(page)) + r4h.grown(size, view) + [NO_TOAST, {"wait": 900}] + ([{"touchMode": True}] if finger else [])
    r = run_raw(pre + [{"eval": ANCHOR, "label": "a0"}, {"shot": str(outdir / f"{tag}-0.jpg")}], timeout=600)
    a0 = json.loads(r4h.vals(r, "a0")[0])
    out = {"before": a0, "problems": problems(r)}
    if not a0["win"] and not at:
        run_raw([{"touchMode": False}])
        return out
    p = at or [round((a0["win"][0] + a0["win"][2]) / 2), round((a0["win"][1] + a0["win"][3]) / 2)]
    r = run_raw([{"size": list(size)}, ({"touch": [p]} if finger else {"tap": p}), {"wait": wait}, {"eval": ANCHOR, "label": "a1"}, {"shot": str(outdir / f"{tag}-1.jpg")},
                 {"eval": "__dao.job.trayHide();1", "quiet": True}, {"touchMode": False}], timeout=300)
    out["tap"] = p
    out["after"] = json.loads(r4h.vals(r, "a1")[0])
    out["problems"] += problems(r)
    return out


def at_yaw(yaw, evals, size=PHONE, page=PAGE, wait=1500, reload=False):
    plan = (GO(page) if reload else []) + r4h.grown(size, yaw) + [{"touchMode": size[0] < 700}, {"wait": wait}]
    for label, code in evals:
        plan.append({"eval": code, "label": label})
    r = run_raw(plan + [{"touchMode": False}], timeout=300)
    out = {}
    for label, _ in evals:
        v = r4h.vals(r, label)
        out[label] = json.loads(v[0]) if v and isinstance(v[0], str) and v[0][:1] in "[{" else (v[0] if v else None)
    return out, problems(r)


def hop(page, size, notice=False):
    """U1i's sign-hop.js: one full turn in 1-degree steps; planks that jump, and why signs changed places."""
    r = run_raw(GO(page) + r4h.grown(size, 0, extra=r4h.DONE_HAND) + [{"file": str(d2.U1I_TOOLS / "sign-hop.js"), "args": {"notice": notice}, "label": "hop"}, {"eval": r2h.CLEAN, "quiet": True}], timeout=400)
    v = r4h.vals(r, "hop")
    return (json.loads(v[0]) if v and v[0] else None), problems(r)


def hop_log(page, size):
    """sign-hop-log.js: the same turn, with every plank step over 50 px listed and every step in which the bed's window moved more than 20 px."""
    r = run_raw(GO(page) + r4h.grown(size, 0, extra=r4h.DONE_HAND) + [d2js("sign-hop-log.js", None, "hop"), {"eval": r2h.CLEAN, "quiet": True}], timeout=400)
    v = r4h.vals(r, "hop")
    return (json.loads(v[0]) if v and v[0] else None), problems(r)


def bare_shots(yaws, tag, size=PHONE, outdir=None):
    """The view at each angle with every sign hidden for the picture (to see whether the bed itself can be seen)."""
    outdir = outdir or d2.STAGE
    plan = r4h.grown(size, None) + [{"touchMode": size[0] < 700}]
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, {"wait": 900},
                 {"eval": "document.getElementById('pins').style.visibility='hidden';1", "quiet": True}, {"wait": 150}, {"shot": str(outdir / f"{tag}-{y:03d}.jpg")},
                 {"eval": "document.getElementById('pins').style.visibility='';1", "quiet": True}]
    return problems(run_raw(plan + [{"touchMode": False}], timeout=600))


# ---- the waterwheel answers a touch (Pet.wheel) ------------------------------------------------------------------------------------------------
WSTATE = ("JSON.stringify({says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ')),"
          "sayBox:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}),"
          "q:__dao.job.q.map(j=>j.k),papers:['slip','guest','ledger','journal','dawn'].filter(id=>{const e=document.getElementById(id);return e&&!e.hidden}),"
          "whirl:+(__dao.anim.wheelWhirl||0).toFixed(3),angle:+__dao.anim.wheel.rotation.x.toFixed(3),speed:+(__dao.anim.wheelSpeed||0).toFixed(3),t:Math.round(performance.now()),"
          "tier:__dao.grow.tier('wheel'),cursor:document.getElementById('w').style.cursor,"
          "store:{wood:Math.floor(__dao.W.wood),fish:__dao.W.fish,eggs:__dao.W.eggs,potions:__dao.W.potions,stock:__dao.W.stock,coins:__dao.W.coins}})")
# where a wheel is drawn now, what the page says is there, and an unseen 2 px marker put on it (no pointer events): a real press on the marker's place lands on the canvas there
WHEEL_MARK = ("(()=>{const D=__dao,cam=D.underCamera,w=%s,cv=document.getElementById('w');if(!w)return JSON.stringify({none:1});const v=w.getWorldPosition(cam.position.clone()).project(cam);"
              "const p=[Math.round((v.x*.5+.5)*innerWidth),Math.round((-v.y*.5+.5)*innerHeight)];"
              "let m=document.getElementById('qa-pt');if(!m){m=document.createElement('i');m.id='qa-pt';m.style.cssText='position:fixed;width:2px;height:2px;pointer-events:none;opacity:0;z-index:99';document.body.append(m)}"
              "m.style.left=(p[0]-1)+'px';m.style.top=(p[1]-1)+'px';const on=document.elementFromPoint(p[0],p[1])===cv;"
              "return JSON.stringify({at:p,onCanvas:on,pet:on?D.pet.at(p[0],p[1],10):null,place:on?(D.spotAt(p[0],p[1],true,10)||{k:''}).k:null,tom:on?D.job.overTom(p[0],p[1],10):null})})()")
Wt = lambda n: {"eval": WSTATE, "label": "st:" + n}


def wheel_press(name, size=S16, finger=False, view=None, second=False, page=PAGE, outdir=None, pre=None, scen_name="hud"):
    """One real press on the waterwheel (the second one with second=True): the state before, 0.12 s after and about 1 s and 3 s after, a picture of the first three."""
    outdir = outdir or d2.STAGE
    mark = WHEEL_MARK % ("D.anim.wheel2" if second else "D.anim.wheel")
    plan = GO(page) + r4h.grown(size, view, scen_name, pre) + [NO_TOAST, {"wait": 600}] + ([{"touchMode": True}] if finger else [])
    plan += [{"eval": mark, "label": "mark"}, Wt("0"), {"shot": str(outdir / f"{name}-0.jpg")}]
    plan += [{"pressEl": "#qa-pt", "finger": finger, "settle": 0}, {"wait": 120}, Wt("a"), {"shot": str(outdir / f"{name}-1.jpg")}, {"wait": 900}, Wt("b"), {"shot": str(outdir / f"{name}-2.jpg")},
             {"wait": 2200}, Wt("c"), {"wait": 1000}, Wt("d")] + ([{"touchMode": False}] if finger else [])
    r = run_raw(plan, timeout=600)
    out = {x["eval"][3:]: json.loads(x["value"]) for x in r if isinstance(x, dict) and str(x.get("eval", "")).startswith("st:") and x.get("value")}
    mk = r4h.vals(r, "mark")
    out["mark"] = json.loads(mk[0]) if mk and mk[0] else None
    out["problems"] = problems(r)
    return out


# ---- the garden's answer and its mark to the bed, at every view that has the bed's window -------------------------------------------------------
WIN_MARK = ("(()=>{const B=__dao.job.bedW;let m=document.getElementById('qa-pt');if(!m){m=document.createElement('i');m.id='qa-pt';m.style.cssText='position:fixed;width:2px;height:2px;pointer-events:none;opacity:0;z-index:99';document.body.append(m)}"
            "if(!B.on){m.style.left='-50px';return null}const x=Math.round((B.box[0]+B.box[2])/2),y=Math.round((B.box[1]+B.box[3])/2);m.style.left=(x-1)+'px';m.style.top=(y-1)+'px';return JSON.stringify([x,y])})()")


def tie_of(a):
    """How the garden's answer is tied to the bed in one reading of ANCHOR: the words used in notes.md."""
    if not a or not a.get("block"):
        return {"tie": "no answer"}
    if a.get("way"):
        return {"tie": "way", "words": a["way"]}
    b, w = a["block"], a.get("win")
    if a.get("dot"):
        hx, hy = (a["dot"][0] + a["dot"][2]) / 2, (a["dot"][1] + a["dot"][3]) / 2
    elif w:
        hx, hy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
    else:
        return {"tie": "none", "gap": None}
    nx, ny = min(max(hx, b[0]), b[2]), min(max(hy, b[1]), b[3])
    gap = round(((hx - nx) ** 2 + (hy - ny) ** 2) ** .5)
    if a.get("dot") and a.get("lead"):
        return {"tie": "pointer+nail" if a["leadLen"] <= 26 else "stem+nail", "gap": gap, "lead": a["leadLen"], "nailOn": a["dotUnder"]}
    if gap < 31:
        return {"tie": "at the bed", "gap": gap}
    return {"tie": "none", "gap": gap}


def anchor_scan(page=PAGE, fresh=False, yaws=YAWS, size=PHONE, shots=None, tag="tie", finger=True):
    """One session. At every view: a real tap on the middle of the bed's window, then what the garden answered and how that answer is tied to the bed.
    fresh=True: a new save first, so the potion place stays the camp cauldron (its sign stands beside the bed in the opening view)."""
    plan = (fresh_profile_steps(page) if fresh else GO(page)) + r4h.grown(size, None) + ([{"touchMode": True}] if finger else [])
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, NO_TOAST, {"wait": 1300}, {"eval": WIN_MARK, "label": f"win:{y}"},
                 {"pressEl": "#qa-pt", "finger": finger, "settle": 0}, {"wait": 700}, NO_TOAST, {"wait": 150}, {"eval": ANCHOR, "label": f"a:{y}"}]
        if shots:
            plan += [{"shot": str(shots / f"{tag}-{y:03d}.jpg")}]
        plan += [{"eval": "__dao.job.trayHide();__dao.job.q.length=0;__dao.pins.sync();1", "quiet": True}, {"wait": 250}]
    r = run_raw(plan + ([{"touchMode": False}] if finger else []), timeout=900)
    out = {}
    for y in yaws:
        w, a = r4h.vals(r, f"win:{y}"), r4h.vals(r, f"a:{y}")
        if not w or not w[0]:
            out[y] = {"window": None}
            continue
        a = json.loads(a[0]) if a and a[0] else None
        out[y] = dict({"tapped": json.loads(w[0]), "block": a and a["block"], "rows": a and a["rows"], "win": a and a["win"], "q": a and a["q"], "toast": a and a["toast"], "says": a and a["says"],
                       "signs": a and a["signs"]}, **tie_of(a))
    return out, problems(r)


# ---- a hen that stands in the bed's window ------------------------------------------------------------------------------------------------------
# Shortcut: the test puts a hen on the bed where the window is (hens do walk there by themselves; the test does not wait for one).
HEN_IN_WIN = ("(()=>{const D=__dao,B=D.job.bedW,s=D.spots.find(q=>q.k==='stock'),cam=D.underCamera,e=D.hens.find(h=>h.g.visible);if(!B.on||!e)return null;let best=null,bd=1e9;"
              "const cx=(B.box[0]+B.box[2])/2,cy=(B.box[1]+B.box[3])/2;"
              "for(let t=-.2;t<=1.2;t+=.05)for(let dz=-1.4;dz<=1.4;dz+=.1){const x=s.p0.x+(s.p1.x-s.p0.x)*t,z=s.p0.z+dz,v=cam.position.clone().set(x,D.world.hAt(x,z)+.1,z).project(cam),"
              "px=(v.x*.5+.5)*innerWidth,py=(-v.y*.5+.5)*innerHeight,d=Math.hypot(px-cx,py-cy);if(d<bd){bd=d;best=[x,z,px,py]}}"
              "e.x=e.tx=best[0];e.z=e.tz=best[1];e.wait=99;e.hop=0;window.__hen=e;return JSON.stringify({world:[+best[0].toFixed(2),+best[1].toFixed(2)],offWindowMiddle:+bd.toFixed(1)})})()")
HEN_MARK = ("(()=>{const D=__dao,e=window.__hen,cam=D.underCamera,v=cam.position.clone().set(e.x,e.g.position.y+.1,e.z).project(cam),p=[Math.round((v.x*.5+.5)*innerWidth),Math.round((-v.y*.5+.5)*innerHeight)];"
            "let m=document.getElementById('qa-pt');if(!m){m=document.createElement('i');m.id='qa-pt';m.style.cssText='position:fixed;width:2px;height:2px;pointer-events:none;opacity:0;z-index:99';document.body.append(m)}"
            "m.style.left=(p[0]-1)+'px';m.style.top=(p[1]-1)+'px';return JSON.stringify({at:p,inWindow:D.job.inBed(p[0],p[1]),petThere:D.pet.at(p[0],p[1],0),win:D.job.bedW.box.map(Math.round)})})()")
HEN_STATE = ("JSON.stringify({says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ').slice(0,50)),"
             "rows:[...document.querySelectorAll('#pins .tray button')].filter(b=>b.getBoundingClientRect().width>0).length,hop:+(window.__hen.hop||0).toFixed(2),q:__dao.job.q.map(j=>j.k)})")


def hen_in_window(size=PHONE, view=None, finger=True, page=PAGE, shot=None):
    """A hen put in the bed's window, then one real tap on the hen as drawn: who answers, and whether she starts (hop > 0)."""
    plan = GO(page) + r4h.grown(size, view) + [NO_TOAST, {"wait": 700}] + ([{"touchMode": True}] if finger else []) + \
        [{"eval": HEN_IN_WIN, "label": "put"}, {"wait": 500}, {"eval": HEN_MARK, "label": "mark"}, {"eval": HEN_STATE, "label": "s0"}, {"pressEl": "#qa-pt", "finger": finger, "settle": 0}, {"wait": 150}, {"eval": HEN_STATE, "label": "s1"}]
    if shot:
        plan += [{"shot": str(shot)}]
    plan += [{"eval": "__dao.job.trayHide();window.__hen.wait=0;1", "quiet": True}] + ([{"touchMode": False}] if finger else [])
    r = run_raw(plan, timeout=300)
    get = lambda k: (json.loads(r4h.vals(r, k)[0]) if r4h.vals(r, k) and r4h.vals(r, k)[0] else None)
    return {"put": get("put"), "mark": get("mark"), "before": get("s0"), "after": get("s1"), "problems": problems(r)}


def still(page, size, start=0):
    """sign-still.js: at each of 24 views (15 degrees apart, from `start`), 360 frames with the camera held: sign changes, plank steps, the bed's window's travel."""
    r = run_raw(GO(page) + r4h.grown(size, 0, extra=r4h.DONE_HAND) + [NO_TOAST, d2js("sign-still.js", {"from": start}, "still"), {"eval": r2h.CLEAN, "quiet": True}], timeout=600)
    v = r4h.vals(r, "still")
    return (json.loads(v[0]) if v and v[0] else None), problems(r)


# ---- nine real taps over the bed's window, with who was under each tap at that moment ----------------------------------------------------------
GRID_MARK = ("((i)=>{const D=__dao,B=D.job.bedW;let m=document.getElementById('qa-pt');if(!m){m=document.createElement('i');m.id='qa-pt';m.style.cssText='position:fixed;width:2px;height:2px;pointer-events:none;opacity:0;z-index:99';document.body.append(m)}"
             "if(!B.on){m.style.left='-50px';return null}const o=B.box,x=Math.round(o[0]+3+(o[2]-o[0]-6)*(i%3)/2),y=Math.round(o[1]+3+(o[3]-o[1]-6)*((i/3|0))/2),el=document.elementFromPoint(x,y),s=D.job.tapAt?D.job.tapAt(x,y,24):D.spotAt(x,y,true,24);"
             "m.style.left=(x-1)+'px';m.style.top=(y-1)+'px';return JSON.stringify({at:[x,y],on:el&&el.id==='w'?'canvas':el?(el.closest&&el.closest('#pins .sign')?'sign:'+(el.closest('#pins .sign').dataset.k||'mark'):'other'):'',place:s&&s.k,pet:D.pet.at(x,y,0),tom:D.job.overTom(x,y,24),win:o.map(Math.round)})})")
GRID_SAYS = ("JSON.stringify({says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n+/g,' | ').slice(0,44)),"
             "rows:[...document.querySelectorAll('#pins .tray button')].filter(b=>b.getBoundingClientRect().width>0).length,q:__dao.job.q.map(j=>j.k)})")
GRID_RESET = "(()=>{const D=__dao;D.job.trayHide();D.job.q.length=0;D.signs.clear();D.pins.sync();return 1})()"


def grid_taps(yaws, size=PHONE, finger=True, page=PAGE):
    """One session. At every view: nine real taps on a 3 x 3 grid over the bed's window (3 px inside its corners), 1 s apart. For each: what was under
    the tap just before it (the canvas or a sign; the place the page would give it to; a small thing or Tomori drawn there) and who answered."""
    plan = GO(page) + r4h.grown(size, None) + ([{"touchMode": True}] if finger else [])
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, NO_TOAST, {"wait": 1300}]
        for i in range(9):
            plan += [{"eval": GRID_MARK + f"({i})", "label": f"m:{y}:{i}"}, {"pressEl": "#qa-pt", "finger": finger, "settle": 0}, {"wait": 350}, {"eval": GRID_SAYS, "label": f"s:{y}:{i}"},
                     {"eval": GRID_RESET, "quiet": True}, {"wait": 600}]
    r = run_raw(plan + ([{"touchMode": False}] if finger else []), timeout=900)
    out = {}
    for y in yaws:
        taps = []
        for i in range(9):
            m, s = r4h.vals(r, f"m:{y}:{i}"), r4h.vals(r, f"s:{y}:{i}")
            if not m or not m[0]:
                continue
            m, s = json.loads(m[0]), json.loads(s[0])
            taps.append(dict(m, garden=any(x.startswith("Vườn bí") for x in s["says"]), rows=s["rows"], says=s["says"], q=s["q"]))
        out[y] = {"window": taps[0]["win"] if taps else None, "garden": sum(t["garden"] for t in taps), "of": len(taps),
                  "others": [{k: t[k] for k in ("at", "on", "place", "pet", "tom", "says", "q")} for t in taps if not t["garden"]], "rows": sorted(set(t["rows"] for t in taps)), "taps": taps}
    return out, problems(r)


# the wheel's tier 4 (the second wheel down the stream) for one run; the next grown() puts the test island's tiers back
TIER4 = [{"eval": "(()=>{const D=__dao;D.W.grow.t.wheel=4;D.grow.dirty=true;D.grow.check();D.growArt.applyAll();D.settle(30);return D.grow.tier('wheel')})()", "label": "tier4"}, {"wait": 800}]


def wheel_frames(tag, size=S16, finger=False, times=(200, 150, 150, 200), second=False, view=None, outdir=None):
    """One real press on the wheel, then a picture after each of `times` ms (to see the turn and the drops)."""
    outdir = outdir or d2.STAGE
    mark = WHEEL_MARK % ("D.anim.wheel2" if second else "D.anim.wheel")
    plan = r4h.grown(size, view) + [NO_TOAST, {"wait": 600}] + ([{"touchMode": True}] if finger else []) + [{"eval": mark, "label": "mark"}, {"pressEl": "#qa-pt", "finger": finger, "settle": 0}]
    for i, t in enumerate(times):
        plan += [{"wait": t}, {"shot": str(outdir / f"{tag}-f{i}.jpg"), "quality": 92}]
    r = run_raw(plan + ([{"touchMode": False}] if finger else []), timeout=300)
    return json.loads(r4h.vals(r, "mark")[0]), problems(r)


# a new save: every point of a 20 px grid - is a small thing or a place there? - and the wheel's own place (the house is not built: nothing answers)
FRESH_SCAN = ("(()=>{const D=__dao,cv=document.getElementById('w');let n=0,pets={},places={};for(let y=10;y<innerHeight;y+=20)for(let x=10;x<innerWidth;x+=20){if(document.elementFromPoint(x,y)!==cv)continue;n++;"
              "const p=D.pet.at(x,y,24);if(p)pets[p]=(pets[p]||0)+1;const s=D.job.tapAt(x,y,24);if(s)places[s.k]=(places[s.k]||0)+1}"
              "const cam=D.underCamera,v=D.anim.wheel.getWorldPosition(cam.position.clone()).project(cam),wp=[Math.round((v.x*.5+.5)*innerWidth),Math.round((-v.y*.5+.5)*innerHeight)];"
              "return JSON.stringify({day:D.W.day,tiers:D.W.grow.t,points:n,pets,places,wheelAt:wp,petAtWheel:D.pet.at(wp[0],wp[1],24),bedWindow:D.job.bedW.on})})()")
PLACE_COST = "(()=>{const D=__dao,S=D.signs,N=3000;S.place(.016);const t=performance.now();for(let i=0;i<N;i++)S.place(.0001);return +((performance.now()-t)/N*1000).toFixed(1)})()"


def place_cost(page, size, yaws=(0, 150, 270, 345), with_block=False):
    """Microseconds for one Signs.place() call (mean of 3000) at each view; with_block: while the garden's answer is up."""
    plan = GO(page) + r4h.grown(size, None)
    for y in yaws:
        plan += [{"eval": r2h.view_js(y), "quiet": True}, {"wait": 120}, {"eval": r2h.view_js(y), "quiet": True}, NO_TOAST, {"wait": 1200}]
        if with_block:
            plan += [{"eval": "__dao.job.ask('stock');1", "quiet": True}, {"wait": 500}]
        plan += [{"eval": PLACE_COST, "label": f"us:{y}"}]
        if with_block:
            plan += [{"eval": "__dao.job.trayHide();1", "quiet": True}]
    r = run_raw(plan, timeout=400)
    return {y: r4h.vals(r, f"us:{y}")[0] for y in yaws}, problems(r)


def perf_low(page):
    """U1i's perf.js at quality Low on the grown test island."""
    r = run_raw(GO(page) + [{"size": [1600, 900]}, r2h.scen("hud", q="low"), {"wait": 800}, {"eval": r2h.CLEAN, "quiet": True}, {"file": str(d2.U1I_TOOLS / "perf.js"), "label": "perf"}], timeout=400)
    v = r4h.vals(r, "perf")
    return (json.loads(v[0]) if v and v[0] else None), problems(r)


# How the evidence of notes.md was made, on the page with the sha256 in numbers.json (every call needs the browser of d2.py; a call takes 1 to 5 minutes):
#   smoke                c1i.pt("stop"); c1i.pt("start", "D2", "--fresh"); c1i.pt("eval-file", "tools/orchestra/smoke-page.js")
#   U1i regression       run_raw(r4h.grown(S16, None)); run_raw(GO(PAGE))   # the reload U1i's tests expect: the potion place becomes the tower
#                        r2h.run_flow3("1600"); r2h.run_flow3("412"); hands.run_hands(S16, False, shots, "1600-mouse"); hands.run_hands(PHONE, True, shots, "412-finger")
#   24 views             angle_table(BEFORE_PAGE / PAGE, shots=..., keep_rows=True)          1600: angle_table(page, size=S16, yaws=range(0, 360, 30))
#   taps                 grid_taps([...])                                                    the judge's two cases: tap_bed(tag, view=345, fresh=True, at=[348, 340]); tap_bed(tag, fresh=True)
#   the answer's tie     anchor_scan(page, fresh=False / True, shots=...)
#   small things         wheel_press(...), wheel_frames(...), hen_in_window(page=...), FRESH_SCAN after fresh_profile_steps()
#   motion               hop(page, size), hop_log(page, size), still(page, size, start), r4h.sweep_scan(PHONE, range(0, 360, 30), True)
#   cost                 place_cost(page, size, with_block=...), perf_low(page)
