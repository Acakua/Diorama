# U1i: capture and audit helpers for the real page (dao-coi-nuoc.html). Needs the test browser:
#   PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs start U1i --fresh
# Then, from the repo root:  import sys; sys.path.insert(0, "production/qa/evidence/U1i/tools"); from u1i_helpers import *
import json, os, subprocess, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[5]
EV = ROOT / "production/qa/evidence/U1i"
TOOLS = EV / "tools"
A = EV / "after"
BASE_URL = "http://localhost:8784/"
PAGE = "dao-coi-nuoc.html"
SIZES = {"1600": [1600, 900], "1280": [1280, 720], "412": [412, 860]}

def run(plan, timeout=900):
    """Runs a shoot.mjs plan; returns its JSON lines. Size, action and shot must be in one plan: a size override ends with its session."""
    p = TOOLS / "_plan.json"
    p.write_text(json.dumps(plan, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run(["node", str(TOOLS / "shoot.mjs"), str(p)], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PT_PORT="9384"), timeout=timeout, cwd=ROOT)
    out = []
    for line in r.stdout.splitlines():
        try: out.append(json.loads(line))
        except Exception: out.append(line)
    if r.stderr.strip(): out.append({"stderr": r.stderr[-400:]})
    return out

def problems(r): return [str(x)[:400] for x in r if isinstance(x, dict) and ("error" in x or "pageErrors" in x or "stderr" in x)]
def scen(name, **kw): return {"file": str(TOOLS / "scenario.js"), "args": dict(name=name, **kw), "label": "scen:" + name}
def load(page=PAGE): return run([{"go": BASE_URL + page + "?t=" + str(int(time.time())), "ready": "game", "settle": 2500}, {"eval": "!!window.__dao", "label": "ok"}], timeout=200)

CLEAN = (TOOLS / "clean.js").read_text(encoding="utf-8")
tab = lambda t: "(()=>{const $=id=>document.getElementById(id); if($('ledger').hidden)$('bLedger').click(); $('lTab-%s').click(); return 1})()" % t
ACT = {
 "hud": "true",
 "trade": "(()=>{const $=id=>document.getElementById(id); if($('ledger').hidden)$('bLedger').click(); $('lTab-trade').click(); const o=$('lOffers'); if(o)o.scrollIntoView({block:'center'}); return 1})()",
 "card": "(()=>{const D=__dao,s=D.spots.find(q=>q.k==='wood'),p=D.screenOf('wood'); D.card.show(s,p[0],p[1]); return 1})()",
 "back": "(()=>{__dao.away.back(4000); return 1})()",
 "guest": "(()=>{__dao.guest.sync(); __dao.guest.show(); return __dao.guest.open})()",
 "slipAfter": "(()=>{__dao.away.back(4000);const b=document.getElementById('slipGo');if(b)b.click();return !!b})()",
 "today": tab("today"), "kitchen": tab("kitchen"), "upg": tab("upg"), "def": tab("def"),
 "menu": "(()=>{document.getElementById('bMenu').click();return 1})()",
 "journal": "(()=>{document.getElementById('bJournal').click();return 1})()",
 "perf": "(()=>{document.getElementById('bPerf').click();return 1})()",
 "wxp": "(()=>{document.getElementById('bWx').click();return 1})()",
 "help": "(()=>{document.getElementById('bHelp').click();return 1})()",
 "news": "(()=>{__dao.away.back(4000);const b=document.getElementById('slipNews');if(b)b.click();return !!b})()",
 "night": "(()=>{__dao.setHour(22.4);__dao.def.startNight();for(let i=0;i<40;i++)__dao.def.step(.5,22.4);__dao.def.hud();__dao.settle(20);document.getElementById('bLedger').click();document.getElementById('lTab-def').click();return __dao.def.on})()",
 "crane": "(()=>{__dao.guest.sync();__dao.guest.show();const b=[...document.querySelectorAll('#gRows button')].find(q=>!q.disabled);if(b)b.click();return !!b})()",
 "chest": "(()=>{__dao.guest.sync();__dao.guest.marks.drift.b.click();return 1})()",
 "more": "(()=>{document.getElementById('bMore').click();return 1})()",
}
SCREENS = [  # (name, scenario, action, wait before the action in ms)
 ("hud","hud","hud",500), ("ledger-today","hud","today",400), ("ledger-trade-full","ordersFull","trade",400), ("ledger-kitchen","hud","kitchen",400),
 ("ledger-build","hud","upg",400), ("ledger-defence","hud","def",400), ("return-collect","collect","back",500), ("return-collect-after","collect","slipAfter",500),
 ("return-multi","multi","back",500), ("return-multi-after","multi","slipAfter",500), ("news","collect","news",500), ("spot-collect","collect","card",500), ("spot-held","multi","card",500),
 ("merchant","merchant","guest",6500), ("crane","crane","crane",6500), ("menu","hud","menu",400), ("help","hud","help",400), ("journal","hud","journal",400),
 ("perf","hud","perf",900), ("weather","hud","wxp",400), ("night-ledger","hud","night",500),
]
WAKE = {"eval": "window.dispatchEvent(new PointerEvent('pointermove',{clientX:5,clientY:5}));document.getElementById('hud').classList.remove('off');1", "quiet": True}

def audit_run(size, q="high", contrast=True, shots=True, screens=SCREENS, outdir=A):
    """Every screen at one size: the layout audit, the contrast audit and the "after" picture, in one session."""
    plan = [{"size": SIZES[size]}]
    for name, sc, act, wait in screens:
        plan += [{"eval": CLEAN, "quiet": True}, scen(sc, q=q), {"eval": CLEAN, "quiet": True}, {"wait": wait}, {"eval": ACT[act], "quiet": True}, {"wait": 600}, WAKE,
                 {"file": str(TOOLS / "layout-audit.js"), "label": "L:" + name}]
        if contrast: plan.append({"file": str(TOOLS / "contrast-audit.js"), "label": "C:" + name})
        if shots: plan.append({"shot": str(outdir / f"{name}-{q}-{size}.jpg")})
    plan += [{"eval": CLEAN, "quiet": True}, scen("hud", q=q), {"wait": 1500}, {"eval": CLEAN, "quiet": True}]
    r = run(plan)
    L, C = {}, {}
    for x in r:
        if isinstance(x, dict) and str(x.get("eval", ""))[:2] in ("L:", "C:") and x.get("value"): (L if x["eval"][0] == "L" else C)[x["eval"][2:]] = json.loads(x["value"])
    return L, C, problems(r)

def lay_fail(L):
    out = {}
    for name, o in L.items():
        bad = {k: {kk: vv for kk, vv in v.items() if kk != "pass" and vv not in ([], 0, None)} for k, v in o.items() if isinstance(v, dict) and v.get("pass") is False}
        if bad: out[name] = bad
    return out

def lay_summary(Ls):
    out = {"runs": 0, "passed": 0, "rules": {}, "leastType": 99, "maxAmber": 0, "lockedButtons": 0, "screens": {}}
    for size, L in Ls.items():
        for name, o in L.items():
            out["runs"] += 1; out["passed"] += 1 if o.get("pass") else 0
            out["leastType"] = min(out["leastType"], o["type"]["least"]); out["maxAmber"] = max(out["maxAmber"], o["primary"]["n"]); out["lockedButtons"] += o["locked"]["shut"]
            for k, v in o.items():
                if isinstance(v, dict) and "pass" in v:
                    r = out["rules"].setdefault(k, [0, 0]); r[1] += 1; r[0] += 1 if v["pass"] else 0
            out["screens"][f"{name}@{size}"] = o
    return out

def con_summary(Cs):
    least = min([(o["least"]["ratio"], n + "@" + s, o["least"]["text"], o["least"]["surface"]) for s, C in Cs.items() for n, o in C.items() if o.get("least")])
    locked = min([(x["ratio"], n + "@" + s, x["text"]) for s, C in Cs.items() for n, o in C.items() for x in o["lowest"] if x.get("disabled")] or [None])
    return {"runs": sum(len(C) for C in Cs.values()), "passed": sum(o["pass"] for C in Cs.values() for o in C.values()), "textRuns": sum(o["runs"] for C in Cs.values() for o in C.values()),
            "least": least, "leastLockedButton": locked, "screens": {n + "@" + s: o for s, C in Cs.items() for n, o in C.items()}}

def shoot_many(items, size="1600", q="high", outdir=A):
    plan = [{"size": SIZES[size]}]
    for name, sc, act, wait in items:
        plan += [{"eval": CLEAN, "quiet": True}]
        if sc: plan += [scen(sc, q=q), {"eval": CLEAN, "quiet": True}]
        plan += [{"wait": wait}, {"eval": ACT.get(act, act), "quiet": True}, {"wait": 700}, WAKE, {"shot": str(outdir / name)}]
    return problems(run(plan))

def run_flow(size="1600", save=None):
    """flow-test.js with the scenario builder and the clean-up spliced in."""
    s = (TOOLS / "flow-test.js").read_text(encoding="utf-8")
    sc = (TOOLS / "scenario.js").read_text(encoding="utf-8").replace("ARGS", "ARGS_")
    s = s.replace("const setup = SETUP;", "const setup = name => { const ARGS_ = { name, settle: 5 }; return (\n" + sc.rstrip() + "\n); };").replace("const clean = CLEAN_FN;", "const clean = () => (" + CLEAN + ");")
    r = run([{"size": SIZES[size]}, {"eval": s, "label": "flow"}], timeout=300)
    v = [x for x in r if isinstance(x, dict) and x.get("eval") == "flow" and x.get("value")]
    res = json.loads(v[0]["value"]) if v else problems(r)
    if v and save: (EV / save).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res

SCROLL_OFF = "(()=>{document.getElementById('lOfferNote').scrollIntoView({block:'center'});return 1})()"
def orders_seq(size, q):
    """3/3 → drop one → 2/3 → take one → 3/3, a picture at each step; then send one and wait for the book to come back after the crane."""
    s = lambda n: {"shot": str(A / f"orders-{n}-{q}-{size}.jpg")}
    count = "document.getElementById('lOrderCount').textContent"
    plan = [{"size": SIZES[size]}, {"eval": CLEAN, "quiet": True}, scen("ordersFull", q=q), {"eval": CLEAN, "quiet": True}, {"wait": 400}, {"eval": ACT["trade"], "quiet": True}, {"eval": SCROLL_OFF, "quiet": True}, {"wait": 500}, s("1-full"),
            {"eval": "(()=>{const d=[...document.querySelectorAll('#lOrders button.drop')].pop();d.click();d.click();return " + count + "})()", "label": "dropped"}, {"eval": SCROLL_OFF, "quiet": True}, {"wait": 400}, s("2-dropped-one"),
            {"eval": "(()=>{document.querySelector('#lOffers button.take').click();return " + count + "})()", "label": "took"}, {"eval": SCROLL_OFF, "quiet": True}, {"wait": 400}, s("3-took-one-full-again"),
            {"eval": "(()=>{document.querySelector('#ledger .lBody').scrollTop=0;document.querySelector('#lOrders button.go').click();return " + count + "})()", "label": "sent"}, {"wait": 6100}, s("4-sent-one"), {"eval": CLEAN, "quiet": True}]
    r = run(plan)
    return [x.get("value") for x in r if isinstance(x, dict) and x.get("eval") in ("dropped", "took", "sent")], problems(r)

def pt(*args):
    r = subprocess.run(["node", "tools/orchestra/playtest.mjs", *map(str, args)], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PT_PORT="9384", PT_WEB="8784"), cwd=ROOT, timeout=120)
    return (r.stdout + r.stderr).strip()[:300]

def follow_run(save="sign-follow.json"):
    """Signs against their 3D points: five camera states (real mouse drags and wheel) × four window sizes."""
    out = []
    run([{"size": [1600, 900]}, {"eval": CLEAN, "quiet": True}, scen("hud", q="high"), {"eval": CLEAN, "quiet": True}, {"wait": 500}])
    for label, act in (("as opened", None), ("dragged right", ("drag", 790, 400, 1010, 420)), ("dragged left and up", ("drag", 790, 400, 530, 340)), ("zoomed in", ("wheel", 790, 400, -400)), ("zoomed out", ("wheel", 790, 400, 900))):
        if act: pt(*act)
        else: run([{"eval": "document.getElementById('bAnchor').click();1", "quiet": True}, {"wait": 2200}])
        for size in ([1600, 900], [1280, 720], [412, 860], [1000, 600]):
            steps = [{"size": size}, WAKE, {"wait": 700}, {"file": str(TOOLS / "sign-follow.js"), "label": "follow"}]
            if label in ("dragged right", "zoomed in") and size[0] in (1600, 412): steps.append({"shot": str(A / f"signs-{label.replace(' ', '-')}-{size[0]}.jpg")})
            v = [x for x in run(steps) if isinstance(x, dict) and x.get("eval") == "follow" and x.get("value")]
            d = json.loads(v[0]["value"]) if v else {"error": "no result"}
            d["step"] = label; out.append(d)
    (EV / save).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    return out

def perf_run(tag, page=None):
    if page: load(page)
    res = []
    for i in range(3):
        r = run([{"size": [1600, 900]}, scen("hud", q="low"), {"wait": 800}, {"eval": CLEAN, "quiet": True}, {"file": str(TOOLS / "perf.js"), "label": "perf"}], timeout=400)
        v = [x for x in r if isinstance(x, dict) and x.get("eval") == "perf" and x.get("value")]
        res.append(json.loads(v[0]["value"]) if v else problems(r))
    (EV / f"perf-{tag}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    return res

def smoke(page=PAGE):
    """tools/orchestra/smoke-page.js on a save that is really new: the save is cleared from another page of the same origin, then the game is opened."""
    r = run([{"go": BASE_URL + "tools/", "settle": 300},
             {"eval": "(()=>{for(const k of Object.keys(localStorage))if(k.startsWith('dao'))localStorage.removeItem(k);return 1})()", "quiet": True},
             {"go": BASE_URL + page + "?fresh=" + str(int(time.time())), "ready": "game", "settle": 2500},
             {"file": str(ROOT / "tools/orchestra/smoke-page.js"), "label": "smoke"}], timeout=420)
    v = [x for x in r if isinstance(x, dict) and x.get("eval") == "smoke" and x.get("value")]
    j = v[0]["value"] if v else None
    if isinstance(j, str): j = json.loads(j)
    return j, problems(r)
