# U1i round 4: the runs behind production/qa/evidence/U1i/round4/. Observations with their inputs named; no verdict on the design.
#   PT_PORT=9384 PT_WEB=8784 node tools/orchestra/playtest.mjs start U1i-r4 --fresh        (headless Chrome, no window)
#   import sys; sys.path.insert(0, "production/qa/evidence/U1i/tools"); from r4_evidence import *
#   grown_reload(); res = u1i04_all(); ...
# Shortcuts these runs use: the grown island is injected state (tools/scenario.js 'hud', then a reload); the camera is turned by script where a
# label says "yaw"; a "finger" is CDP touch events in a headless browser, not a hand on a phone; job.ask / job.keep are named where they stand in
# for a touch. A window-size override ends with its shoot.mjs session, so every chain runs in one session.
import hashlib, json, time
from r4_helpers import *

SZ = (412, 860)
U4, FT, SW, P3 = R4 / "u1i-04", R4 / "first-touch", R4 / "sweep-held", R4 / "p3"
for d in (U4, FT, SW, P3): d.mkdir(parents=True, exist_ok=True)
sha = lambda: hashlib.sha256((ROOT / "dao-coi-nuoc.html").read_bytes()).hexdigest()
shots_to = lambda outdir, tag: (lambda n: [WAKE, {"shot": str(outdir / f"{tag}-{n}.jpg")}])
FREE_BAND = ("(()=>{const D=__dao,c=document.getElementById('w');for(const y of [180,200,220,760,740,300,340,380,420,460,500,540,580,620,660,700]){let ok=true;"
             "for(let x=170;x<=330&&ok;x+=10){if(document.elementFromPoint(x,y)!==c||D.spotAt(x,y,true,24)||D.job.overTom(x,y,30))ok=false}if(ok)return y}return null})()")

def grown_reload():
    """Scenario, then a reload: the page moves the potion place from the camp cauldron to the tower only on load (or on a real upgrade).
    Needed again after every run on a new save (first_touch, smoke): without it the potion sign stands over the wood pile, where Tomori works."""
    run(grown((1600, 900), 0, extra=DONE_HAND), timeout=200)
    out = pt("reload")
    r = run(grown(SZ, 0, extra=DONE_HAND) + [{"eval": "JSON.stringify({page:location.pathname,potions:__dao.spots.find(s=>s.k==='potions').name,house:__dao.grow.has('house'),day:__dao.W.day})", "label": "x"}], timeout=200)
    return out, vals(r, "x")[0]

# ---- U1i-04 ---------------------------------------------------------------------------------------------------------------------
def chain_touch_bed(tag, yaw, bed_pt=None, outdir=U4):
    """A view where the bed can be touched: a real finger on the bed, then on the row «Bí non»."""
    S = shots_to(outdir, tag); pre = grown(SZ, yaw, extra=DONE_HAND)
    if bed_pt is None: bed_pt = vals(run(pre + [{"eval": BED_PT, "label": "bed"}], timeout=200), "bed")[0]
    plan = pre + [{"touchMode": True}, {"eval": MON_START, "quiet": True}, L("0 before")] + S("0-before") + \
        [{"touch": [list(bed_pt)], "settle": 350}, L("1 finger on the bed")] + S("1-answer-and-rows") + [{"wait": 900}] + \
        [{"pressEl": "#pins .tray button", "has": "Bí non", "finger": True, "settle": 350}, L("2 finger on «Bí non»")] + S("2-receipt") + \
        [{"wait": 5200}, L("3 five seconds later")] + S("3-after") + [{"eval": MON_STOP, "label": "mon"}, {"touchMode": False}]
    r = run(plan, timeout=250)
    return {"chain": tag, "input": "finger (CDP touch events)", "bedTouchedAt": bed_pt, "steps": looks(r), "everyFrame": json.loads(vals(r, "mon")[0]), "problems": problems(r)}

def chain_injected_away(tag, yaw, drag, outdir=U4):
    """The view of the round-3 pictures that failed (the bed outside the view): the answer is raised by the QA hook, as those pictures were;
    then a real finger turns the island until the bed is in view and presses «Bí non»."""
    S = shots_to(outdir, tag)
    plan = grown(SZ, yaw, extra=DONE_HAND) + [{"touchMode": True}, {"eval": MON_START, "quiet": True}, L("0 before")] + S("0-before") + \
        [{"eval": "__dao.job.ask('stock')", "label": "ask"}, {"wait": 350}, L("1 answer raised by the QA hook, bed outside the view")] + S("1-answer-points-the-way") + \
        [{"touch": drag, "steps": 24, "settle": 500}, L("2 finger turned the island")] + S("2-bed-in-view-rows") + \
        [{"pressEl": "#pins .tray button", "has": "Bí non", "finger": True, "settle": 350}, L("3 finger on «Bí non»")] + S("3-receipt") + \
        [{"eval": MON_STOP, "label": "mon"}, {"touchMode": False}]
    r = run(plan, timeout=250)
    return {"chain": tag, "input": "QA hook job.ask('stock') for the answer; finger (CDP touch events) for the turn and the row", "steps": looks(r), "everyFrame": json.loads(vals(r, "mon")[0]), "problems": problems(r)}

def chain_player_turns(tag, bed_pt, y=180, outdir=U4):
    """From a state a player reaches: finger on the bed at the opening view, turn the island so the bed leaves, turn back, press «Bí non»."""
    S = shots_to(outdir, tag)
    plan = grown(SZ, 0, extra=DONE_HAND) + [{"touchMode": True}, {"eval": MON_START, "quiet": True}, {"touch": [list(bed_pt)], "settle": 350}, L("1 finger on the bed")] + S("1-answer-and-rows") + \
        [{"eval": FREE_BAND, "label": "band"}, {"touch": [[310, y], [200, y]], "steps": 24, "settle": 450}, L("2 finger turned the island, bed outside the view")] + S("2-turned-away-points-the-way") + \
        [{"touch": [[190, y], [330, y]], "steps": 24, "settle": 500}, L("3 finger turned back")] + S("3-turned-back-rows") + \
        [{"pressEl": "#pins .tray button", "has": "Bí non", "finger": True, "settle": 350}, L("4 finger on «Bí non»")] + S("4-receipt") + \
        [{"eval": MON_STOP, "label": "mon"}, {"touchMode": False}]
    r = run(plan, timeout=250)
    return {"chain": tag, "input": "finger (CDP touch events) throughout", "bedTouchedAt": bed_pt, "turnedAlongY": y, "freeBandFoundByThePage": vals(r, "band")[0], "steps": looks(r), "everyFrame": json.loads(vals(r, "mon")[0]), "problems": problems(r)}

def full_turn():
    """The island turned once round by script with the answer kept open; every frame counted (works on round 3's page as well)."""
    r = run(grown(SZ, 0, extra=DONE_HAND) + [{"eval": MON_START, "quiet": True}, {"eval": FULL_TURN, "quiet": True}, {"eval": MON_STOP, "label": "mon"}] + turn_to(SZ, 0) + [{"eval": CLEAN, "quiet": True}], timeout=300)
    return json.loads(vals(r, "mon")[0]), problems(r)

def ask_shot(tag, yaw, outdir=U4):
    """One picture of the garden's answer raised by the QA hook at a view (the round-3 pictures were made this way)."""
    r = run(grown(SZ, yaw, extra=DONE_HAND) + [{"eval": "__dao.job.ask('stock')", "quiet": True}, {"wait": 500}, L("x")] + shots_to(outdir, tag)("answer"), timeout=200)
    return looks(r)["x"], problems(r)

def u1i04_all():
    res = {"open": chain_touch_bed("open", 0, bed_pt=[390, 338]), "yaw90": chain_touch_bed("yaw90", 90),
           "yaw29": chain_injected_away("yaw29", 28.6, [[150, 690], [300, 690]]), "player": chain_player_turns("player", [390, 338])}
    t, pr = full_turn(); res["fullTurnRound4"] = {"everyFrame": t, "problems": pr}
    return res

# ---- P2: the first visit ---------------------------------------------------------------------------------------------------------
def first_touch(tag, size, finger, page=PAGE, outdir=FT):
    """A save that is really new, the default view, no help opened: the save as it opens, «Đã hiểu», the first touch, what follows."""
    fl = fresh_load(page); tm = [{"touchMode": True}] if finger else []; te = [{"touchMode": False}] if finger else []; S = shots_to(outdir, tag)
    plan = [{"size": list(size)}, {"wait": 1500}] + tm + S("0-new-save-as-it-opens") + [L("0 the new save as it opens"),
            {"pressEl": "#lGuideOk", "finger": finger}, {"wait": 2600}, L("1 before the first touch")] + S("1-before-first-touch") + \
           [{"pressEl": "#pins .sign[data-k=wood]", "finger": finger, "settle": 60}, L("2 just touched")] + S("2-just-touched") + \
           [{"wait": 1300}, L("3 1.3 s later")] + S("3-second-sentence") + [{"wait": 9000}, L("4 10 s later")] + S("4-after") + te
    r = run(plan, timeout=250)
    return {"run": tag, "window": list(size), "input": "finger (CDP touch events)" if finger else "mouse (CDP mouse events)", "saveAtLoad": json.loads(vals(fl, "state")[0]), "steps": looks(r), "problems": problems(r)}

NEW_HAND = [{"eval": "(()=>{const D=__dao;localStorage.removeItem('dao-hand');D.job.hintOff();D.job.hint.st=-1;D.job.hint.from='';D.job.hint.t=0;for(const k of ['wood','potions'])D.W.box[k]={n:0,p:.05,at:D.box.now()};D.box.step();D.pins.sync();return 1})()", "quiet": True}]
def first_touch_badge(tag="412-badge", outdir=FT):
    """The same lesson when the first basket that can be collected is outside the view: the sentence stands on its badge at the edge.
    Injected state: the grown test island, its wood and potion baskets emptied, the save's «đã gọi Tomori» mark removed."""
    S = shots_to(outdir, tag)
    plan = grown(SZ, 0, extra=NEW_HAND) + [{"wait": 1800}, {"touchMode": True}, L("1 before the first touch")] + S("1-before-first-touch") + \
        [{"eval": "__dao.job.hint.k", "label": "k"}, {"pressEl": "#pins .sign[data-k=eggs]", "finger": True, "settle": 60}, L("2 just touched")] + S("2-just-touched") + \
        [{"wait": 1300}, L("3 1.3 s later")] + S("3-second-sentence") + [{"touchMode": False}]
    r = run(plan, timeout=250)
    return {"run": tag, "window": list(SZ), "input": "finger (CDP touch events)", "state": "injected: grown test island, wood and potion baskets emptied, dao-hand removed", "sentenceOn": vals(r, "k")[0], "steps": looks(r), "problems": problems(r)}

# ---- P3 ---------------------------------------------------------------------------------------------------------------------------
def flag_run(tag="flag-412"):
    S = shots_to(P3, tag)
    plan = grown(SZ, 0, extra=DONE_HAND) + [L("0 before: Tomori keeps to the wood pile")] + S("0-before") + \
        [{"eval": "__dao.job.keep('fish')", "label": "keep"}, {"wait": 600}, L("1 Tomori told to keep to the dock (QA hook job.keep)")] + S("1-kept-answer") + \
        [{"wait": 4300}, L("2 the answer has gone")] + S("2-answer-gone") + [SPEED(6), {"wait": 9000}, SPEED(1), {"wait": 900}, L("3 she has been and collected; nothing waits at the dock")] + S("3-nothing-waiting") + \
        turn_to(SZ, -40) + [{"wait": 1500}, L("4 the island turned so the dock is in view")] + S("4-dock-in-view")
    r = run(plan, timeout=250)
    return {"run": tag, "window": list(SZ), "input": "QA hook job.keep('fish') (the real drag of Tomori onto a place is in hands-test, group E); the camera turned by script for the last picture", "steps": looks(r), "problems": problems(r)}

GUEST_LOCK = ("(()=>{const D=__dao,W=D.W,g=D.guest.s;g.want.k='stock';g.want.n=8;W.stock=0;W.coins=3;"
              "for(const k of ['wood','eggs','potions','fish'])W.box[k]={n:0,p:.05,at:D.box.now()};W.box.stock={n:.93*D.box.cap('stock'),p:.93,at:D.box.now()};"
              "D.box.step();D.pins.sync();D.guest.sig='';D.guest.sync();D.status.vals=null;D.status.tick();return JSON.stringify(D.guest.state())})()")
GUEST_TEXT = ("(()=>{const t=id=>{const e=document.getElementById(id);return e&&!e.hidden?e.innerText.replace(/\\n+/g,' | '):null};"
              "return JSON.stringify({hudNext:t('stNext'),open:__dao.guest.open,hint:t('gHint'),info:t('gInfo'),rows:[...document.querySelectorAll('#gRows>*')].map(r=>r.innerText.replace(/\\n+/g,' | ')),"
              "buttons:[...document.querySelectorAll('#gRows button')].map(b=>b.innerText+(b.disabled?' (khóa)':'')),clock:document.getElementById('clock').textContent})})()")
def guest_run(tag="guest-locked-412"):
    """The old P3 «dự báo giỏ lặp khi thẻ khách khóa»: the same guest with every trade shut and the garden nearly ripe, card closed / open / closed."""
    S = shots_to(P3, tag)
    plan = [{"size": [412, 860]}, {"eval": CLEAN, "quiet": True}, {"eval": "__dao.W.focus='wood';__dao.W.crop='normal';1", "quiet": True}, scen("merchant", q="high"), {"eval": CLEAN, "quiet": True}] + DONE_HAND + turn_to(SZ, 0) + \
        [{"eval": GUEST_LOCK, "label": "lock"}, {"wait": 6500}, {"eval": GUEST_TEXT, "label": "closed"}] + S("0-card-closed") + \
        [{"touchMode": True}, {"pressEl": "#pins .sign.guest", "finger": True, "settle": 900}, {"eval": GUEST_TEXT, "label": "open"}] + S("1-card-open") + \
        [{"pressEl": "#guest .x", "finger": True, "settle": 700}, {"eval": GUEST_TEXT, "label": "closed again"}] + S("2-card-closed-again") + [{"touchMode": False}, {"eval": CLEAN, "quiet": True}]
    r = run(plan, timeout=250)
    out = {"run": tag, "window": [412, 860], "state": "injected: the merchant at the landing wants pumpkins, the store has none, 3 coins (the curio costs 150, a chest 90), no basket ready, the garden 93% grown",
           "guest": json.loads(vals(r, "lock")[0]), "closed": json.loads(vals(r, "closed")[0]), "open": json.loads(vals(r, "open")[0]), "closedAgain": json.loads(vals(r, "closed again")[0]), "problems": problems(r)}
    for k in ("closed", "closedAgain"):   # the card's own lines are read only while it is open
        if not out[k]["open"]: out[k].update(hint=None, info=None, rows=[], buttons=[])
    return out

# ---- regressions of round 3, on round 4's page ---------------------------------------------------------------------------------
def audit_pass(size, yaw=None, outdir=None):
    t0 = time.time(); outdir = outdir or (R4 / ("after" if yaw is None else f"after-yaw{round(yaw)}"))
    Lr, Cr, pr, Yr = audit4(size, outdir, yaw=yaw)
    res = {"size": size, "yawAsked": yaw or 0, "yawRead": sorted(set(Yr.values())), "layout": [sum(1 for o in Lr.values() if o.get("pass")), len(Lr)], "contrast": [sum(1 for o in Cr.values() if o.get("pass")), len(Cr)],
           "leastContrast": min([(o["least"]["ratio"], n, o["least"]["text"]) for n, o in Cr.items() if o.get("least")] or [None]),
           "layoutFail": lay_fail(Lr), "contrastFail": [(n, o["failing"][:3]) for n, o in Cr.items() if not o["pass"]], "problems": pr, "secs": round(time.time() - t0)}
    return Lr, Cr, res

def hop(size, notice):
    r = run(grown(size, 0, extra=DONE_HAND) + [{"file": str(TOOLS / "sign-hop.js"), "args": {"notice": notice}, "label": "hop"}, {"eval": CLEAN, "quiet": True}], timeout=300)
    v = vals(r, "hop")
    return (json.loads(v[0]) if v and v[0] else None), problems(r)
