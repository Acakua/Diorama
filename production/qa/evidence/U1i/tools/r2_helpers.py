# U1i rounds 2-3: helpers on top of u1i_helpers.py (kept in a file so a restarted interpreter can import them again).
#   import sys; sys.path.insert(0, "production/qa/evidence/U1i/tools"); from r2_helpers import *
import json, time, subprocess
import numpy as np
from PIL import Image
from u1i_helpers import *
R2 = EV / "round2"; R3 = EV / "round3"
SIZES2 = {"412": (412, 860), "768": (768, 1024), "1600": (1600, 900), "1280": (1280, 720)}
RESET_CAM = [{"eval": "(()=>{__dao.anchor=true;document.getElementById('bAnchor').click();return 1})()", "quiet": True}, {"wait": 2800}]

def ev(js, label="v", timeout=300, size=None):
    plan = []
    if size: plan.append({"size": list(size)})
    plan.append({"eval": js, "label": label})
    r = run(plan, timeout=timeout)
    vals = [x.get("value") for x in r if isinstance(x, dict) and x.get("eval") == label]
    return (vals[0] if vals else None), problems(r)

def black_frac(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    return float((a.sum(axis=2) < 12).mean())

def view_js(yaw_deg, dist=1.0, lift=0.0):
    """Orbit about the island's home target from the opening view: yaw in degrees, distance as a share of the opening one, lift added to the height."""
    return ("(()=>{const D=__dao;D.anchor=false;const o=[-32.61,28.46,36.3],a=%f*Math.PI/180,c=Math.cos(a),s=Math.sin(a),k=%f;"
            "D.setView([(o[0]*c+o[2]*s)*k,1+(o[1]+%f)*k,(-o[0]*s+o[2]*c)*k],[0,1,0]);D.bench(2);return D.underCamera.position.toArray().map(v=>+v.toFixed(2))})()" % (yaw_deg, dist, lift))

def patch(pairs, path=None):
    path = path or (ROOT / "dao-coi-nuoc.html")
    raw = path.read_bytes(); s = raw.decode("utf-8")
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (n, old[:100])
        s = s.replace(old, new)
    path.write_bytes(s.encode("utf-8"))
    return len(raw), len(s.encode("utf-8"))

def check_page():
    r = subprocess.run(["node", "tools/orchestra/check-page.mjs"], capture_output=True, text=True, cwd=ROOT)
    return r.stdout.strip().replace("\n", " | "), r.returncode

def grown_island(q="high"):
    """The test island of rounds 1-2: scenario 'hud', then a reload so the potion place is the tower (the page moves it only on load or on a real upgrade)."""
    run([{"size": [1600, 900]}, {"eval": CLEAN, "quiet": True}, scen("hud", q=q), {"wait": 1500}])
    return pt("reload")

def shot_plan(name, outdir): return {"shot": str(outdir / name)}

def sheet(cells, cols, cell_w, path, label_h=26, gap=6, bg=(22, 22, 22), quality=88):
    """cells: (label, image path or PIL image, optional crop box). Every image is scaled to cell_w wide."""
    from PIL import ImageDraw, ImageFont
    try: font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 17)
    except Exception: font = ImageFont.load_default()
    ims = []
    for c in cells:
        im = c[1] if isinstance(c[1], Image.Image) else Image.open(c[1]).convert("RGB")
        if len(c) > 2 and c[2]: im = im.crop(c[2])
        h = round(im.height * cell_w / im.width); ims.append((c[0], im.resize((cell_w, h), Image.LANCZOS)))
    rows = [ims[i:i + cols] for i in range(0, len(ims), cols)]
    H = sum(label_h + max(im.height for _, im in r) + gap for r in rows) + gap
    W = cols * cell_w + (cols + 1) * gap
    out = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(out); y = gap
    for r in rows:
        for i, (lab, im) in enumerate(r):
            x = gap + i * (cell_w + gap); d.text((x + 2, y + 2), lab, fill=(236, 230, 214), font=font); out.paste(im, (x, y + label_h))
        y += label_h + max(im.height for _, im in r) + gap
    out.save(path, quality=quality); return out.size

# ---- round 3: the screens of the layout and contrast audits, with the place card and the collecting slip gone and the hands-on states added
_J = lambda body: "(()=>{const D=__dao;%s;return 1})()" % body
ACT.update({
 "news": "(()=>{__dao.away.back(4000);const b=document.getElementById('slipNews');if(b)b.click();return !!b})()",
 "asked": _J("D.job.ask('fish')"), "queue": _J("D.job.ask('wood');D.job.ask('eggs');D.job.ask('fish')"), "seeds": _J("D.job.ask('stock')"), "heldSay": _J("D.job.ask('wood')"),
 "hello": _J("D.job.hello()"), "kept": _J("D.job.keep('fish')"),
 "nao": "(()=>{const D=__dao,$=id=>document.getElementById(id);D.setHour(23.5);D.settle(30);D.dawn.sync();if(!$('dawn').hidden)$('dawnOk').click();D.job.ask('eggs');return 1})()",
})
SCREENS3 = [("hud","hud","hud",500), ("ledger-today","hud","today",400), ("ledger-trade-full","ordersFull","trade",400), ("ledger-kitchen","hud","kitchen",400),
 ("ledger-build","hud","upg",400), ("ledger-defence","hud","def",400), ("return-tab","collect","back",500), ("return-tab-multi","multi","back",500), ("news","collect","news",500),
 ("errand-asked","hud","asked",500), ("errand-queue","hud","queue",500), ("garden-seeds","hud","seeds",500), ("store-full","multi","heldSay",500), ("tomori-hello","hud","hello",500), ("tomori-kept","hud","kept",500),
 ("merchant","merchant","guest",6500), ("crane","crane","crane",6500), ("menu","hud","menu",400), ("help","hud","help",400), ("journal","hud","journal",400),
 ("perf","hud","perf",900), ("weather","hud","wxp",400), ("night-ledger","hud","night",500)]

def one_screen(name, sc, act, size, outdir, settle=1500):
    """One screen audited after its entrance effects have ended (the «+4» beside a number fades for 0.8 s; measured mid-fade it reads as low contrast)."""
    plan = [{"size": list(SIZES2[size])}, {"eval": CLEAN, "quiet": True}, scen(sc, q="high"), {"eval": CLEAN, "quiet": True}, {"wait": 500}, {"eval": ACT[act], "quiet": True}, {"wait": settle}, WAKE,
            {"file": str(TOOLS / "layout-audit.js"), "label": "L"}, {"file": str(TOOLS / "contrast-audit.js"), "label": "C"}, {"shot": str(outdir / f"{name}-high-{size}.jpg")},
            {"eval": "__dao.setHour(10.5);__dao.settle(30);1", "quiet": True}, {"eval": CLEAN, "quiet": True}]
    r = run(plan)
    L = json.loads([x["value"] for x in r if isinstance(x, dict) and x.get("eval") == "L"][0]); C = json.loads([x["value"] for x in r if isinstance(x, dict) and x.get("eval") == "C"][0])
    return L, C, problems(r)

def audits3(outdir):
    """Layout at 1600, 412, 1280 and contrast at 1600, 412 over SCREENS3 plus the night screen where Nao collects."""
    Ls, Cs, log = {}, {}, []
    for sz in ("1600", "412", "1280"):
        L, C, p = audit_run(sz, "high", contrast=(sz != "1280"), shots=True, screens=SCREENS3, outdir=outdir)
        L2, C2, p2 = one_screen("asleep-nao", "hud", "nao", sz, outdir)
        L["asleep-nao"] = L2; Ls[sz] = L
        if sz != "1280": C["asleep-nao"] = C2; Cs[sz] = C
        log.append((sz, sum(1 for o in L.values() if o.get("pass")), len(L), sum(1 for o in C.values() if o.get("pass")), len(C), p + p2, lay_fail(L), [(n, o["failing"][:2]) for n, o in C.items() if not o["pass"]]))
    return Ls, Cs, log

def run_flow3(size="1600", save=None):
    """tools/flow-test-r3.js: the errands' numbers, the orders and the market, with the scenario builder and the clean-up spliced in."""
    s_ = (TOOLS / "flow-test-r3.js").read_text(encoding="utf-8")
    sc = (TOOLS / "scenario.js").read_text(encoding="utf-8").replace("ARGS", "ARGS_")
    s_ = s_.replace("const setup = SETUP;", "const setup = name => { const ARGS_ = { name, settle: 5 }; return (\n" + sc.rstrip() + "\n); };").replace("const clean = CLEAN_FN;", "const clean = () => (" + CLEAN + ");")
    r = run([{"size": SIZES[size]}, {"eval": "__dao.W.focus='wood';__dao.W.crop='normal';1", "quiet": True}, {"eval": s_, "label": "flow"}], timeout=380)
    v = [x for x in r if isinstance(x, dict) and x.get("eval") == "flow" and x.get("value")]
    res = json.loads(v[0]["value"]) if v else problems(r)
    if v and save: (R3 / save).write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    return res
