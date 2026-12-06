# U1i đợt 3: the island answers real input. Every action here is a real mouse press / drag or a real finger (CDP Input events) on the live page;
# what is read afterwards comes from the game's state (W, Job.q) and from the DOM. Observations with an expectation each, no verdict on the design.
import json, time
from r2_helpers import *

SIGN_PT = "(k=>{const b=document.querySelector('#pins .sign[data-k='+k+']');if(!b||b.hidden||b.style.visibility==='hidden')return null;const r=b.getBoundingClientRect();return [Math.round(r.left+r.width/2),Math.round(r.top+r.height/2)]})"
FREE_PT = "((k)=>{const D=__dao,s=D.spots.find(q=>q.k===k);for(const t of [.5,.3,.7,.15,.85,0,1])for(const dy of [0,-.3,.3]){const v=s.p0.clone().lerp(s.p1,t);v.y+=dy;v.project(D.underCamera);const x=Math.round((v.x*.5+.5)*innerWidth),y=Math.round((-v.y*.5+.5)*innerHeight);if(x>8&&y>8&&x<innerWidth-8&&y<innerHeight-8&&document.elementFromPoint(x,y)===document.getElementById('w')&&D.spotAt(x,y,true,10)===s)return [x,y]}return null})"
TOM = "(()=>{const D=__dao,o=D.job.tomAt([0,0,0]);return o&&o.map(Math.round)})()"
SKY = "(()=>{for(const p of [[60,innerHeight-220],[innerWidth-60,innerHeight-200],[40,260]]){if(document.elementFromPoint(p[0],p[1])===document.getElementById('w')&&!__dao.spotAt(p[0],p[1],false,30)&&!__dao.job.overTom(p[0],p[1],30))return p}return null})()"
POSJS = "JSON.stringify({sign:{wood:%s('wood'),eggs:%s('eggs'),fish:%s('fish'),potions:%s('potions')},place:{wood:%s('wood'),eggs:%s('eggs'),fish:%s('fish'),stock:%s('stock'),potions:%s('potions')},tom:%s,sky:%s})" % (SIGN_PT, SIGN_PT, SIGN_PT, SIGN_PT, FREE_PT, FREE_PT, FREE_PT, FREE_PT, FREE_PT, TOM, SKY)
STATE = ("JSON.stringify({q:__dao.job.q.map(j=>j.k+(j.sow?':sow':j.keep?':keep':'')),focus:__dao.W.focus,crop:__dao.W.crop,act:__dao.agent.cur,line:document.getElementById('line').textContent,"
         "store:{wood:Math.floor(__dao.W.wood),fish:__dao.W.fish,eggs:__dao.W.eggs,potions:__dao.W.potions,stock:__dao.W.stock},"
         "signs:[...document.querySelectorAll('#pins .sign')].filter(b=>!b.hidden&&b.style.visibility!=='hidden').map(b=>(b.dataset.k||b.className.replace('sign','').trim()||'mark')+':'+b.innerText.replace(/\\n/g,' ')+(b.classList.contains('asked')?' [asked]':'')),"
         "says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>e.innerText.replace(/\\n/g,' | ')),"
         "rows:[...document.querySelectorAll('#pins .tray button')].filter(b=>b.getBoundingClientRect().width>0).map(b=>{const r=b.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return [b.innerText.replace(/\\n/g,' '),+r.height.toFixed(1),!!h&&(h===b||b.contains(h))]}),"
         "papers:['slip','guest','ledger','journal','dawn','spot'].filter(id=>{const e=document.getElementById(id);return e&&!e.hidden}),"
         "cam:__dao.underCamera.position.toArray().map(v=>+v.toFixed(2)),flag:(()=>{const f=__dao.job.flag,s=__dao.spots.find(q=>q.k===__dao.W.focus);return f&&f.visible&&s?+Math.hypot(f.position.x-s.pin.x,f.position.z-s.pin.z).toFixed(2):null})(),rings:Object.entries(__dao.job.ring).filter(([k,r])=>r.visible).map(([k])=>k)})")
RESET = [{"eval": "(()=>{__dao.anchor=true;document.getElementById('bAnchor').click();return 1})()", "quiet": True}, {"wait": 5400}]
PREP = "(()=>{const D=__dao;try{localStorage.setItem('dao-hand','2')}catch(e){}if(D.job.hint){D.job.hint.st=2;D.job.hintOff()}D.W.focus='wood';D.W.crop='normal';D.job.q.length=0;D.job.flagSync();D.pins.sync();document.querySelector('.speed button[data-s=\"1\"]').click();return 1})()"
SPEED = lambda n: {"eval": "document.querySelector('.speed button[data-s=\"%s\"]').click();1" % n, "quiet": True}
S = lambda n: {"eval": STATE, "label": "st:" + n}

def seq(steps, size, scen_name="hud", pre=None, view=None):
    plan = [{"size": list(size)}, {"eval": CLEAN, "quiet": True}, {"eval": "__dao.W.wxWant='clear';__dao.W.focus='wood';__dao.W.crop='normal';1", "quiet": True}] + (pre or []) + [scen(scen_name, q="high"), {"eval": CLEAN, "quiet": True}, {"eval": PREP, "quiet": True}]
    if view is not None: plan += [{"eval": view_js(view), "quiet": True}]
    plan += [{"wait": 1600}] + steps + [SPEED(1)]   # signs settle first: a better side is taken only after 0.6 s, then the plank glides there
    r = run(plan, timeout=500)
    st = {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", "")).startswith("st:") and x.get("value") is not None:
            v = x["value"]
            try: v = json.loads(v)
            except Exception: pass
            st[x["eval"][3:]] = v
    return st, problems(r)

def positions(size, scen_name="hud", pre=None, view=None):
    st, pr = seq([{"eval": POSJS, "label": "st:pos"}], size, scen_name, pre, view)
    return st.get("pos"), pr

def run_hands(size, touch, shots=None, tag=""):
    """The whole list at one window size; touch=True uses a finger for every press and drag."""
    W_, H_ = size; out = {"size": list(size), "input": "finger" if touch else "mouse", "checks": [], "problems": []}
    chk = lambda name, ok, seen: out["checks"].append({"name": name, "ok": bool(ok), "seen": seen})
    TM = [{"touchMode": True}] if touch else []; TE = [{"touchMode": False}] if touch else []
    press = (lambda p: {"touch": [p]}) if touch else (lambda p: {"tap": p})
    drag = (lambda pts, **kw: dict({"touch": pts, "steps": 10}, **kw)) if touch else (lambda pts, **kw: dict({"drag": pts, "steps": 12}, **kw))
    shot = lambda n: ([{"shot": str(shots / f"{tag}-{n}.jpg")}] if shots else [])
    view = -30 if W_ < 700 else None   # on a phone the opening view has the coop and the dock past the right edge; turned 30 degrees they are in view
    P, pr = positions(size, pre=RESET, view=view); out["positions"] = P; out["problems"] += pr
    # A. a press on a place itself (the 3D thing, not its sign)
    k = next(x for x in ("fish", "eggs", "potions", "wood") if P["place"][x] and not (P["tom"] and abs(P["place"][x][0] - P["tom"][0]) < 40 and abs(P["place"][x][1] - P["tom"][1]) < 50))
    sign = lambda x, at=None: dict({"pressEl": "#pins .sign[data-k=%s]" % x, "finger": touch}, **({"at": at} if at else {}))
    st, pr = seq(TM + [S("0")] + shot("a0-before") + [press(P["place"][k]), S("pressed")] + shot("a1-pressed") + [{"wait": 2500}, S("2.5s")] + shot("a2-on-the-way") + [{"wait": 3500}, S("6s"), {"wait": 3000}, S("9s")] + shot("a3-done") + [{"wait": 5000}, S("14s"), {"wait": 6000}, S("20s"), {"wait": 10000}, S("30s")] + TE, size, view=view)
    out["problems"] += pr; a, b = st["0"], st["pressed"]; n0 = a["store"][k]
    done = next((t for t in ("2.5s", "6s", "9s", "14s", "20s", "30s") if st[t]["store"][k] > n0), None)
    chk("A1 press on the place: an errand starts, the store has not changed yet", b["q"] == [k] and b["store"][k] == n0, {"place": k, "q": b["q"], "store": [n0, b["store"][k]]})
    chk("A2 its sign says so: amber edge and «Tomori đang tới»", any(s.startswith(k + ":") and "[asked]" in s and "Tomori đang tới" in s for s in b["signs"]), [s for s in b["signs"] if s.startswith(k)])
    chk("A3 a ring shows on the ground of that place (the tower has none: it stands behind the roof)", k in b["rings"] or k == "potions", {"place": k, "rings": b["rings"]})
    chk("A4 the line under the clock says Nao called her", st["2.5s"]["line"].startswith("Nao gọi:"), st["2.5s"]["line"])
    chk("A5 she arrives and the goods go in (within 30 s at 1x)", done is not None, {"firstSeenAt": done, "store": [n0, st["30s"]["store"][k]], "receipt": (st[done]["says"] if done else None)})
    chk("A6 the answer stands on the place, no paper opened", done is not None and any("+" in s for s in st[done]["says"]) and not st[done]["papers"], {"says": st[done]["says"] if done else None, "papers": b["papers"]})
    chk("A7 afterwards the list is empty and she goes back to her day", st["30s"]["q"] == [] and not st["30s"]["line"].startswith("Nao gọi:"), {"q": st["30s"]["q"], "line": st["30s"]["line"]})
    # B. a sweep over three signs (the path is taken through the signs where they stand at that moment)
    ks = [x for x in ("wood", "eggs", "fish", "potions") if P["sign"][x]][:3]
    st, pr = seq(TM + [S("0"), dict({"sweepEls": ["#pins .sign[data-k=%s]" % x for x in ks], "finger": touch, "steps": 10, "hold": 250}, **({"shot": str(shots / f"{tag}-b1-sweeping.jpg")} if shots else {})), S("swept")] + shot("b2-swept") + [SPEED(6), {"wait": 9000}, S("later")] + shot("b3-done") + TE, size, view=view)
    out["problems"] += pr; b, c = st["swept"], st["later"]
    chk("B1 a sweep over %d signs lists the places in the order crossed" % len(ks), [x for x in ks if any(q == x for q in b["q"])] == [q for q in b["q"] if q in ks] and len([q for q in b["q"] if q in ks]) + sum(st["0"]["store"][x] < b["store"][x] for x in ks) == len(ks), {"crossed": ks, "q": b["q"], "signs": [s for s in b["signs"] if "[asked]" in s]})
    chk("B2 every one of them is emptied into its store", all(c["store"][x] > st["0"]["store"][x] for x in ks) and c["q"] == [], {x: [st["0"]["store"][x], c["store"][x]] for x in ks})
    chk("B3 the view did not turn during the sweep", b["cam"] == st["0"]["cam"], [st["0"]["cam"], b["cam"]])
    # C. a store with no room
    st, pr = seq(TM + [S("0"), sign("wood"), S("pressed")] + shot("c1-store-full") + TE, size, "multi", view=view)
    out["problems"] += pr; c = st["pressed"]
    chk("C1 a place whose store is full: no errand, the reason stands on the place", c["q"] == [] and any("Kho củi đã đầy" in s for s in c["says"]) and c["store"]["wood"] == st["0"]["store"]["wood"], {"q": c["q"], "says": c["says"]})
    # D. a place with nothing yet; the garden's seeds
    if P["place"]["stock"]:
        st, pr = seq(TM + [press(P["place"]["stock"]), S("pressed")] + shot("d1-seeds") + [{"pressEl": "#pins .tray button", "has": "Bí non", "finger": touch}, S("sown")] + shot("d2-sown") + TE, size, view=view)
        out["problems"] += pr; d = st["pressed"]; e = st["sown"]; seeds = d.get("rows", [])   # đợt 4: the tray hangs under the garden's answer (one piece), it is no longer a sign
        chk("D1 a bed that is still growing: no errand, it says when, and the three seed rows hang under that answer (each at least %d px tall, each takes a press at its middle)" % (44 if W_ <= 700 else 36), d["q"] == [] and len(seeds) == 3 and all(any(n in r[0] for r in seeds) for n in ("Bí non", "Bí vườn", "Bí khổng lồ")) and all(r[1] >= (44 if W_ <= 700 else 36) - .5 and r[2] for r in seeds) and any("chín sau" in s and "Bấm một hàng bên dưới" in s for s in d["says"]), {"rows": seeds, "says": d["says"]})
        chk("D2 a press on a row of the tray sows that seed and sends her to the bed", e["crop"] == "quick" and e["q"] == ["stock:sow"] and any("Gieo" in s for s in e["says"]), {"crop": e["crop"], "q": e["q"], "says": e["says"]})
    # E. Tomori herself
    if P["tom"]:
        t = P["tom"][:2]; dest = "fish" if (P["place"]["fish"] or P["sign"]["fish"]) else "eggs"; to = P["place"][dest] or P["sign"][dest]
        st, pr = seq(TM + [S("0"), press(t), S("hello")] + shot("e1-tomori") + [{"wait": 4800}, drag([t, [t[0] + 30, t[1] + 20], to], hold=300, **({"shot": str(shots / f"{tag}-e2-carried.jpg")} if shots else {})), S("dropped")] + shot("e3-dropped") + [SPEED(6), {"wait": 5000}, S("later")] + TE, size, view=view)
        out["problems"] += pr; h, d, l = st["hello"], st["dropped"], st["later"]
        chk("E1 a press on Tomori: she answers where she stands, nothing else changes", any(s.startswith("Tomori") for s in h["says"]) and h["q"] == [] and h["focus"] == st["0"]["focus"], h["says"])
        chk("E2 Tomori dragged onto a place: she keeps to it from now on", d["focus"] == dest and any("ở lại" in s for s in d["says"]), {"to": dest, "focus": [st["0"]["focus"], d["focus"]], "says": d["says"]})
        chk("E3 the flag stands at that place (within 2.5 m of it)", d["flag"] is not None and d["flag"] < 2.5, d["flag"])
        chk("E4 she goes there now, and the view did not turn while she was carried", (d["q"] == [dest + ":keep"] or d["act"] in ("fish", "eggs", "feed")) and d["cam"] == st["0"]["cam"], {"q": d["q"], "act": d["act"], "cam": d["cam"]})
    else: chk("E Tomori in view", False, "Tomori is not in view at this size and angle")
    # F. she cannot come: asleep, and the clock stopped
    k = next(x for x in ("eggs", "wood", "potions") if P["sign"][x])
    st, pr = seq(TM + [{"eval": "(()=>{__dao.setHour(23.5);__dao.settle(30);return __dao.agent.cur})()", "label": "st:asleep"}, {"wait": 400}, S("0"), sign(k), S("pressed")] + shot("f1-asleep") + [{"eval": "(()=>{__dao.setHour(10.5);__dao.settle(30);return 1})()", "quiet": True}] + TE, size, view=view)
    out["problems"] += pr; f = st["pressed"]
    chk("F1 Tomori asleep: the goods go in at once and the place says Nao took them", f["store"][k] > st["0"]["store"][k] and f["q"] == [] and any("Nao tự tha" in s for s in f["says"]), {"act": st["asleep"], "store": [st["0"]["store"][k], f["store"][k]], "says": f["says"]})
    k2 = next(x for x in ("wood", "potions", "eggs") if P["sign"][x] and x != k)
    st, pr = seq(TM + [SPEED(0), {"wait": 300}, S("0"), sign(k2), S("pressed"), SPEED(1)] + TE, size, view=view)
    out["problems"] += pr; g = st["pressed"]
    chk("F2 the clock stopped: the same", g["store"][k2] > st["0"]["store"][k2] and any("Đồng hồ đang dừng" in s for s in g["says"]), {"store": [st["0"]["store"][k2], g["store"][k2]], "says": g["says"]})
    # H. every part of a sign answers a real press
    hit = []
    for cx, cy in ((.12, .25), (.88, .25), (.12, .8), (.88, .8), (.5, .5)):
        st2, pr2 = seq(TM + [sign(k, [cx, cy]), S("x")] + TE, size, view=view); out["problems"] += pr2
        hit.append([cx, cy, k in st2["x"]["q"]])
    chk("H1 a real press on each corner and the middle of a sign reaches it (5 of 5)", all(h[2] for h in hit), hit)
    # G. turning the view still works from anywhere that is not a waiting place or Tomori
    if P["sky"]:
        sx, sy = P["sky"]; st, pr = seq(TM + [S("0"), drag([[sx, sy], [sx + (70 if sx < W_ / 2 else -70), sy - 30]]), {"wait": 300}, S("dragged")] + TE, size, view=view)
        out["problems"] += pr
        chk("G1 a drag on the empty scene turns the view as before", st["dragged"]["cam"] != st["0"]["cam"] and st["dragged"]["q"] == [], [st["0"]["cam"], st["dragged"]["cam"]])
    run([{"size": list(size)}, {"eval": "__dao.W.wxWant='';1", "quiet": True}] + RESET[:1] + [{"wait": 600}])
    out["passed"] = sum(c["ok"] for c in out["checks"]); out["total"] = len(out["checks"])
    return out
