"""U1i-03 / U1i-01: tools/sign-anchor.js over many camera angles and four states of the screen, per window size.

Scenario 'multi' (wood store 24/24; potions, eggs and fish waiting; crystals on the rim). States:
  no paper                     16 yaws at the opening distance, 12 yaws nearer (x0.7), 12 yaws further (x1.35)   = 40 views
  Nao's slip up (one line)     16 yaws
  the morning news open        16 yaws
  errands asked, seed tray up  16 yaws
Each view is measured 0.9 s after the camera moved (a sign keeps its side for 0.6 s, then glides). Observations only.

    from u1i03_scan import scan_size, scan_summary
    runs = scan_size("412")
"""
import json

from r2_helpers import ACT, CLEAN, SIZES2, TOOLS, WAKE, run, scen, view_js
from u1i03_pairs import PREP

YAWS16 = [i * 22.5 for i in range(16)]
YAWS12 = [i * 30 for i in range(12)]
NEWS = ACT["news"]
ERRANDS = "(()=>{const D=__dao;D.job.ask('eggs');D.job.ask('fish');D.job.ask('stock');return 1})()"

STATES = [
    ("no paper (40 views)", None, [(y, 1.0) for y in YAWS16] + [(y, 0.7) for y in YAWS12] + [(y, 1.35) for y in YAWS12]),
    ("Nao's slip up, one line (16 views)", ACT["back"], [(y, 1.0) for y in YAWS16]),
    ("the morning news open (16 views)", NEWS, [(y, 1.0) for y in YAWS16]),
    ("errands asked and the seed tray up (16 views)", ERRANDS, [(y, 1.0) for y in YAWS16]),
]


def scan_size(size):
    runs = []
    for state, act, views in STATES:
        plan = [{"size": list(SIZES2[size])}, {"eval": CLEAN, "quiet": True}, scen("multi", q="high"), {"eval": CLEAN, "quiet": True},
                {"eval": PREP, "quiet": True}, {"wait": 400}]
        if act:
            plan += [{"eval": act, "quiet": True}, {"wait": 900}]
        for yaw, dist in views:
            tag = "yaw%05.1f x%.2f" % (yaw, dist)
            plan += [{"eval": view_js(yaw, dist), "quiet": True}, {"wait": 900}, WAKE,
                     {"file": str(TOOLS / "sign-anchor.js"), "args": {"brief": True}, "label": "a:" + tag}]
        plan += [{"eval": CLEAN, "quiet": True}]
        for x in run(plan):
            if isinstance(x, dict) and str(x.get("eval", "")).startswith("a:") and x.get("value"):
                d = json.loads(x["value"])
                d.update(view=x["eval"][2:], state=state, sizeKey=size)
                runs.append(d)
            elif isinstance(x, dict) and ("error" in x or "stderr" in x):
                runs.append({"problem": x, "state": state, "sizeKey": size})
    return runs


def why(reason):
    r = reason.split(": ", 1)[1]
    return "under a paper, the glass or a button" if r.startswith("under") else r


def scan_summary(runs):
    out = {}
    for state, _, views in STATES:
        rs = [r for r in runs if r.get("state") == state and "problem" not in r]
        if not rs:
            continue
        reasons = {}
        for r in rs:
            for n in r["noSign"]:
                reasons[why(n)] = reasons.get(why(n), 0) + 1
        out[state] = {
            "views": len(rs), "tips": sum(r["tips"] for r in rs), "worstTip": max(r["worstTip"] for r in rs), "tipsOver2": sum(r["tipsOver2"] for r in rs),
            "onStem": sum(r["onStem"] for r in rs), "longestStem": max(r["longestStem"] for r in rs), "edges": sum(r["edges"] for r in rs),
            "worstBearing": max(r["worstBearing"] for r in rs), "worstSlide": max(r["worstSlide"] for r in rs), "slideOver44": sum(1 for r in rs if r["worstSlide"] > 44),
            "overlap": sum(r["overlap"] for r in rs), "onPoint": sum(r["onPoint"] for r in rs), "stemCross": sum(r["stemCross"] for r in rs),
            "underUI": sum(r["underUI"] for r in rs), "stemUnderUI": sum(r["stemUnderUI"] for r in rs), "tipsUnder": sum(r["tipsUnder"] for r in rs), "outside": sum(r["outside"] for r in rs),
            "leastMargin": min(r["leastMargin"] for r in rs), "leastHeight": min(r["leastHeight"] for r in rs),
            "workOn": sum(r["workOn"] for r in rs), "noSign": sum(len(r["noSign"]) for r in rs), "noSignWhy": reasons,
        }
    return out
