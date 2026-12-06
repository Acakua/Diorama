# U1i round 4: helpers on top of r2_helpers.py / hands_test.py (kept in a file so a restarted interpreter can import them again).
#   import sys; sys.path.insert(0, "production/qa/evidence/U1i/tools"); from r4_helpers import *
# Needs the headless test browser:  PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs start U1i-r4 --fresh
import json, time
from PIL import Image, ImageDraw, ImageFont
from r2_helpers import *
from hands_test import *

R4 = EV / "round4"
SCR = R4 / "shots"
SCR.mkdir(parents=True, exist_ok=True)
OLD_PAGE = "dao-coi-nuoc.r3.html"   # the page as round 3 left it (sha256 43734a62...), a temporary copy at the repo root for the "before" pictures

BOX = "const box=e=>{const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)]};"
# What stands on the island now: the answers (papers at a place), the seed rows with their size and whether a press at their middle lands on them, the signs.
LOOK = ("(()=>{const D=__dao;" + BOX +
        "const vis=b=>!b.hidden&&b.style.visibility!=='hidden'&&b.getBoundingClientRect().width>0;"
        "const s=D.spots.find(q=>q.k==='stock'),pr=v=>{const p=v.clone();p.project(D.underCamera);return [Math.round((p.x*.5+.5)*innerWidth),Math.round((-p.y*.5+.5)*innerHeight),p.z>1?1:0]};"
        "return JSON.stringify({hint:D.job.hint?D.job.hint.st:null,hand:localStorage.getItem('dao-hand'),q:D.job.q.map(j=>j.k+(j.sow?':sow':j.keep?':keep':'')),crop:D.W.crop,focus:D.W.focus,"
        "bed:[pr(s.p0),pr(s.p1)],"
        "says:[...document.querySelectorAll('#pins .notice.at')].filter(e=>!e.hidden).map(e=>[e.innerText.replace(/\\n+/g,' | '),box(e)]),"
        "rows:[...document.querySelectorAll('#pins .tray button')].filter(vis).map(b=>{const r=b.getBoundingClientRect(),hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);"
        "return [b.innerText.replace(/\\n+/g,' '),box(b),!!hit&&(hit===b||b.contains(hit)),r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight]}),"
        "signs:[...document.querySelectorAll('#pins .sign')].filter(vis).map(b=>[(b.dataset.k||'mark')+':'+b.innerText.replace(/\\n+/g,' ')+(b.classList.contains('asked')?' [asked]':'')+(b.classList.contains('kept')&&b.classList.contains('rim')?' [flag]':'')+(b.querySelector('.dir')&&!b.querySelector('.dir').hidden?' [arrow]':''),box(b),b.dataset.side||'']),"
        "store:{wood:Math.floor(D.W.wood),fish:D.W.fish,eggs:D.W.eggs,potions:D.W.potions,stock:D.W.stock},cam:D.underCamera.position.toArray().map(v=>+v.toFixed(2)),yaw:(()=>{const c=D.underCamera.position;let a=(Math.atan2(c.x,c.z)-Math.atan2(-32.61,36.3))*57.29578;if(a>180)a-=360;if(a<-180)a+=360;return +a.toFixed(1)})(),clock:document.getElementById('clock').textContent})})()")
L = lambda n: {"eval": LOOK, "label": "look:" + n}
OPEN_VIEW = view_js(0)   # the opening view, set exactly (the «Về toàn đảo» glide ends within a pixel or two of it)

def looks(r):
    out = {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", "")).startswith("look:") and x.get("value"):
            out[x["eval"][5:]] = json.loads(x["value"])
    return out

def vals(r, label):
    return [x.get("value") for x in r if isinstance(x, dict) and x.get("eval") == label]

def fresh_load(page=PAGE):
    """A save that is really new: cleared from another page of the same origin, then the game is opened."""
    return run([{"go": BASE_URL + "tools/", "settle": 300},
                {"eval": "(()=>{for(const k of Object.keys(localStorage))if(k.startsWith('dao'))localStorage.removeItem(k);return Object.keys(localStorage).length})()", "label": "cleared"},
                {"go": BASE_URL + page + "?fresh=" + str(int(time.time())), "ready": "game", "settle": 2500},
                {"eval": "JSON.stringify({day:__dao.W.day,hand:localStorage.getItem('dao-hand'),guide:__dao.W.guide||0})", "label": "state"}], timeout=300)

def still(size):
    """A real press on the bottom right corner of the scene (sky under the island): it ends any camera glide still running (the «Về toàn đảo»
    glide holds the camera for 4.8 s)."""
    return [{"tap": [size[0] - 5, size[1] - 5], "settle": 80}]

def turn_to(size, yaw):
    """The view turned `yaw` degrees from the opening one, for certain. Found in round 4: view_js() switches the anchored view off and sets the camera
    in one call, but the orbit limits of the anchored view (0.5 rad either way) are only lifted on the next frame, so the first call is clamped at
    28.6 degrees. The round-3 pictures filed as "yaw 90" were therefore at 28.6 degrees (the bed's place in them matches). Here the view is set
    twice, a frame apart, after a press that ends any glide; every picture's log carries the angle read back from the camera."""
    return still(size) + [{"eval": view_js(yaw or 0), "quiet": True}, {"wait": 150}, {"eval": view_js(yaw or 0), "quiet": True}]

def grown(size, view=None, scen_name="hud", extra=None):
    """The grown test island of rounds 1-3 (injected state), all papers put away, the camera at the opening view or turned `view` degrees from it."""
    plan = [{"size": list(size)}, {"eval": CLEAN, "quiet": True}, {"eval": "__dao.W.wxWant='clear';__dao.W.focus='wood';__dao.W.crop='normal';1", "quiet": True},
            scen(scen_name, q="high"), {"eval": CLEAN, "quiet": True}, {"eval": PREP, "quiet": True}] + turn_to(size, view)
    return plan + (extra or []) + [{"wait": 1600}]

def strip(cells, path, cell_w=412, cols=None, label_h=44, gap=8, bg=(22, 22, 22), quality=90):
    """A contact sheet: (two-line label, image path, optional crop). Labels are outside the pictures; nothing is drawn on a picture."""
    try: font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
    except Exception: font = ImageFont.load_default()
    ims = []
    for c in cells:
        im = Image.open(c[1]).convert("RGB")
        if len(c) > 2 and c[2]: im = im.crop(c[2])
        ims.append((c[0], im.resize((cell_w, round(im.height * cell_w / im.width)), Image.LANCZOS) if im.width != cell_w else im))
    cols = cols or len(ims)
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    Hh = sum(label_h + max(im.height for _, im in r) + gap for r in rows) + gap
    Ww = cols * cell_w + (cols + 1) * gap
    out = Image.new("RGB", (Ww, Hh), bg); d = ImageDraw.Draw(out); y = gap
    for r in rows:
        for i, (lab, im) in enumerate(r):
            x = gap + i * (cell_w + gap)
            for j, line in enumerate(str(lab).split("\n")[:2]): d.text((x + 2, y + 2 + j * 19), line, fill=(236, 230, 214), font=font)
            out.paste(im, (x, y + label_h))
        y += label_h + max(im.height for _, im in r) + gap
    out.save(path, quality=quality); return out.size


# ---- P2: the signs while a finger is still down --------------------------------------------------------------------------------
# What the layout rules ask of the signs in one frame: the margin, overlaps between planks, arrows whole and inside the view.
HELD = ("(()=>{const vis=b=>!b.hidden&&b.style.visibility!=='hidden'&&b.getBoundingClientRect().width>0,edge=innerWidth<=700?12:8;"
        "const S=[...document.querySelectorAll('#pins .sign')].filter(vis).map(b=>{const r=b.getBoundingClientRect(),d=b.querySelector('.dir'),dr=d&&!d.hidden?d.getBoundingClientRect():null;"
        "return {k:(b.dataset.k||'mark'),text:b.innerText.replace(/\\n+/g,' '),box:[+r.left.toFixed(1),+r.top.toFixed(1),+r.right.toFixed(1),+r.bottom.toFixed(1)],side:b.dataset.side||'',asked:b.classList.contains('asked'),tight:b.classList.contains('tight'),"
        "margin:+Math.min(r.left,r.top,innerWidth-r.right,innerHeight-r.bottom).toFixed(1),arrow:dr?(dr.left>=0&&dr.right<=innerWidth&&dr.top>=0&&dr.bottom<=innerHeight&&dr.width>=15?'whole':'cut'):''}});"
        "const over=[];for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){const a=S[i].box,b=S[j].box,ox=Math.min(a[2],b[2])-Math.max(a[0],b[0]),oy=Math.min(a[3],b[3])-Math.max(a[1],b[1]);if(ox>0&&oy>0)over.push([S[i].k,S[j].k,+ox.toFixed(1),+oy.toFixed(1)])}"
        "return JSON.stringify({hold:!!(__dao.signs&&__dao.signs.hold),edge,signs:S,overlaps:over,leastMargin:Math.min(...S.map(s=>s.margin)),arrows:S.filter(s=>s.arrow).map(s=>s.k+':'+s.arrow),q:__dao.job.q.map(j=>j.k),clock:document.getElementById('clock').textContent})})()")
VISIBLE_K = "JSON.stringify([...document.querySelectorAll('#pins .sign[data-k]')].filter(b=>!b.hidden&&b.style.visibility!=='hidden'&&b.getBoundingClientRect().width>0&&!b.classList.contains('held')&&+b.innerText.split(/\\s/)[0]>0).map(b=>b.dataset.k))"
DONE_HAND = [{"eval": "(()=>{localStorage.setItem('dao-hand','2');const j=__dao.job;if(j.hint){j.hint.st=2;j.hintOff()}return 1})()", "quiet": True}]   # the first-visit sentences are not part of these pictures

def sweep_run(tag, size=(412, 860), view=-30, finger=True, order=("wood", "eggs", "fish"), hold=400, outdir=SCR, pre=None):
    """One real sweep over the signs named, with a picture and the measures taken while the finger is still down."""
    tm = [{"touchMode": True}] if finger else []; te = [{"touchMode": False}] if finger else []
    plan = grown(size, view, extra=pre) + tm + [{"eval": HELD, "label": "before"}, WAKE, {"shot": str(outdir / f"{tag}-0-before.jpg")},
        {"sweepEls": ["#pins .sign[data-k=%s]" % k for k in order], "finger": finger, "steps": 10, "hold": hold, "shot": str(outdir / f"{tag}-1-held.jpg"), "holdEval": HELD, "holdLabel": "held"},
        {"wait": 900}, {"eval": HELD, "label": "after"}, WAKE, {"shot": str(outdir / f"{tag}-2-released.jpg")}] + te
    r = run(plan, timeout=300)
    return {k: json.loads(vals(r, k)[0]) for k in ("before", "held", "after") if vals(r, k) and vals(r, k)[0]}, problems(r)

def sweep_scan(size, yaws, finger, pre=None):
    """At every view: a real sweep over every workplace sign that shows, measured while the finger is still down."""
    rows = []; tm = [{"touchMode": True}] if finger else []; te = [{"touchMode": False}] if finger else []; edge = 12 if size[0] <= 700 else 8
    width = lambda s: s["box"][2] - s["box"][0]
    for yaw in yaws:
        r = run(grown(size, yaw, extra=pre) + [{"eval": VISIBLE_K, "label": "ks"}], timeout=200)
        ks = json.loads(vals(r, "ks")[0])
        if len(ks) < 2: rows.append({"yaw": yaw, "signs": ks, "skipped": "fewer than two signs to sweep"}); continue
        r = run([{"size": list(size)}, {"wait": 1500}] + tm + [{"eval": HELD, "label": "before"},
                 {"sweepEls": ["#pins .sign[data-k=%s]" % k for k in ks], "finger": finger, "steps": 8, "hold": 300, "holdEval": HELD, "holdLabel": "held"},
                 {"wait": 400}, {"eval": HELD, "label": "after"}] + te, timeout=200)
        b, h, a = (json.loads(vals(r, k)[0]) if vals(r, k) and vals(r, k)[0] else None for k in ("before", "held", "after"))
        if not h: rows.append({"yaw": yaw, "signs": ks, "skipped": "a sign went away before the sweep", "problems": problems(r)}); continue
        pairs = [(s, t) for s in h["signs"] for t in b["signs"] if s["k"] == t["k"] and s["k"] != "mark"]
        rows.append({"yaw": yaw, "swept": ks, "problems": problems(r), "edge": edge,
                     "before": {"overlaps": b["overlaps"], "leastMargin": b["leastMargin"], "arrows": b["arrows"]},
                     "held": {"hold": h["hold"], "asked": [s["k"] + ":" + s["text"] + (" (words dropped)" if s["tight"] else "") for s in h["signs"] if s["asked"]], "overlaps": h["overlaps"], "leastMargin": h["leastMargin"], "arrows": h["arrows"],
                              "grew": [[s["k"], round(width(s) - width(t), 1)] for s, t in pairs if abs(width(s) - width(t)) > .5],
                              "centreMoved": round(max([abs((s["box"][0] + s["box"][2]) - (t["box"][0] + t["box"][2])) / 2 for s, t in pairs] + [abs(s["box"][1] - t["box"][1]) for s, t in pairs] or [0]), 1)},
                     "after": {"overlaps": a["overlaps"], "leastMargin": a["leastMargin"], "arrows": a["arrows"], "q": a["q"]} if a else None})
    return rows

def scan_summary(rows):
    done = [r for r in rows if r.get("held")]
    return {"views": len(rows), "swept": len(done), "skipped": [(r["yaw"], r["skipped"]) for r in rows if r.get("skipped")],
            "heldOverlaps": sum(len(r["held"]["overlaps"]) for r in done), "viewsWithOverlap": [r["yaw"] for r in done if r["held"]["overlaps"]],
            "heldLeastMargin": min(r["held"]["leastMargin"] for r in done), "viewsUnderMargin": [r["yaw"] for r in done if r["held"]["leastMargin"] < r["edge"] - .05],
            "arrowsCut": sum(1 for r in done for a in r["held"]["arrows"] if a.endswith("cut")), "arrowsWhole": sum(1 for r in done for a in r["held"]["arrows"] if a.endswith("whole")),
            "wordsDropped": sum(1 for r in done for s in r["held"]["asked"] if "dropped" in s), "askedSigns": sum(len(r["held"]["asked"]) for r in done),
            "largestCentreMove": max(r["held"]["centreMoved"] for r in done), "pageProblems": sum(len(r["problems"]) for r in done)}


# ---- U1i-04: the garden's answer and its seed rows -----------------------------------------------------------------------------
# Every animation frame while it runs: is the invitation on screen, are the three rows, is the way to the bed. Counts, never a verdict.
MON_START = ("(()=>{const M=window.__mon={n:0,open:0,invite:0,inviteWithRows:0,inviteNoRows:0,way:0,wayWithRows:0,neither:0,bedIn:0,bedOutInvite:0,minRowH:1e9,rowOut:0,rowMiss:0,flips:0,last:'',stop:false,firstBad:null};"
             "const vis=b=>!b.hidden&&b.getBoundingClientRect().width>0;"
             "const tick=()=>{if(M.stop)return;M.n++;const e=[...document.querySelectorAll('#pins .notice.at')].find(q=>!q.hidden&&/Vườn bí/.test(q.innerText)&&/Luống đang lớn/.test(q.innerText));"
             "if(e){M.open++;const t=e.innerText,inv=/Bấm một hàng/.test(t),way=/Luống ở /.test(t),rows=[...document.querySelectorAll('#pins .tray button')].filter(b=>vis(b)&&getComputedStyle(b).visibility!=='hidden');let good=0;"
             "for(const b of rows){const r=b.getBoundingClientRect(),hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);M.minRowH=Math.min(M.minRowH,r.height);"
             "const inside=r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight,ok=!!hit&&(hit===b||b.contains(hit));if(!inside)M.rowOut++;if(!ok)M.rowMiss++;if(inside&&ok)good++}"
             "const s=__dao.spots.find(q=>q.k==='stock');let bedIn=false;for(const u of [0,.5,1]){const p=s.p0.clone().lerp(s.p1,u);p.project(__dao.underCamera);const x=(p.x*.5+.5)*innerWidth,y=(-p.y*.5+.5)*innerHeight;if(p.z<1&&x>0&&x<innerWidth&&y>0&&y<innerHeight)bedIn=true}"
             "if(bedIn)M.bedIn++;if(inv){M.invite++;if(good===3)M.inviteWithRows++;else{M.inviteNoRows++;if(!M.firstBad)M.firstBad={frame:M.n,text:t.slice(0,120),rows:rows.length,good}}if(!bedIn)M.bedOutInvite++}"
             "if(way){M.way++;if(rows.length)M.wayWithRows++}if(!inv&&!way){M.neither++;if(!M.firstBad)M.firstBad={frame:M.n,text:t.slice(0,120)}}"
             "const st=inv?'tray':way?'way':'none';if(M.last&&st!==M.last)M.flips++;M.last=st}requestAnimationFrame(tick)};requestAnimationFrame(tick);return 1})()")
MON_STOP = "(()=>{const M=window.__mon;if(!M)return null;M.stop=true;if(M.minRowH>1e8)M.minRowH=null;return JSON.stringify(M)})()"
BED_PT = FREE_PT + "('stock')"   # a point of the bed itself that is in view, under no sign, and that the game takes for the bed


# ---- the layout and contrast audits of round 3 over the round-3 screens, at any window size and any turn of the view -----------
YAW = "(()=>{const c=__dao.underCamera.position;let a=(Math.atan2(c.x,c.z)-Math.atan2(-32.61,36.3))*57.29578;if(a>180)a-=360;if(a<-180)a+=360;return +a.toFixed(1)})()"   # degrees from the opening view, read from the camera
SIZES4 = {"1600": [1600, 900], "1280": [1280, 720], "768": [768, 1024], "412": [412, 860]}
def audit4(size, outdir, yaw=None, screens=SCREENS3, contrast=True, q="high"):
    """Every screen at one size: the layout audit, the contrast audit and a picture, in one session. yaw turns the view that many degrees from the opening one."""
    outdir.mkdir(parents=True, exist_ok=True)
    plan = [{"size": SIZES4[size]}] + DONE_HAND
    turn = turn_to(SIZES4[size], yaw)   # the view is set again at every screen
    for name, sc, act, wait in list(screens) + [("asleep-nao", "hud", "nao", 500)]:
        plan += [{"eval": CLEAN, "quiet": True}, {"eval": "__dao.W.focus='wood';__dao.W.crop='normal';__dao.job.flagSync();1", "quiet": True}, scen(sc, q=q), {"eval": CLEAN, "quiet": True}] + turn + [{"wait": wait}, {"eval": ACT[act], "quiet": True}, {"wait": 1500 if name == "asleep-nao" else 600}, WAKE,
                 {"file": str(TOOLS / "layout-audit.js"), "label": "L:" + name}]
        if contrast: plan.append({"file": str(TOOLS / "contrast-audit.js"), "label": "C:" + name})
        plan += [{"eval": YAW, "label": "Y:" + name}, {"shot": str(outdir / f"{name}-{q}-{size}.jpg")}]
        if name == "asleep-nao": plan += [{"eval": "__dao.setHour(10.5);__dao.settle(30);1", "quiet": True}]
    plan += [{"eval": CLEAN, "quiet": True}, scen("hud", q=q), {"wait": 1200}, {"eval": CLEAN, "quiet": True}]
    r = run(plan, timeout=560)
    Lr, Cr, Yr = {}, {}, {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", ""))[:2] in ("L:", "C:") and x.get("value"): (Lr if x["eval"][0] == "L" else Cr)[x["eval"][2:]] = json.loads(x["value"])
        if isinstance(x, dict) and str(x.get("eval", ""))[:2] == "Y:": Yr[x["eval"][2:]] = x.get("value")
    return Lr, Cr, problems(r), Yr

# The island turned once round by script, one degree every two frames, the garden's answer raised again every two seconds so it is open throughout.
FULL_TURN = ("(async()=>{const D=__dao,o=[-32.61,28.46,36.3];D.anchor=false;for(let d=0;d<=360;d++){if(d%60===0)D.job.ask('stock');const a=d*Math.PI/180,c=Math.cos(a),s=Math.sin(a);"
             "D.setView([o[0]*c+o[2]*s,1+o[1],-o[0]*s+o[2]*c],[0,1,0]);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}return 1})()")
