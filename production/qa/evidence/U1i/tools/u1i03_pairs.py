"""U1i-03: the open/closed pairs Astra asked for, at the same camera angle.

Scenario 'multi' (wood store 24/24; potions, eggs and fish waiting), Nao back after an absence.
For each camera pose, three states without touching the camera in between:
  1  Nao's slip up (one line in round 3)
  2  the morning news open (the large paper)
  3  both put away
After each: tools/sign-anchor.js (observations only) and a screenshot.

    from u1i03_pairs import pairs_run, pairs_sheet
    rows = pairs_run("412"); rows += pairs_run("768")
"""
import json

from r2_helpers import ACT, CLEAN, R3, RESET_CAM, SIZES2, TOOLS, WAKE, run, scen, sheet, view_js

OUT = R3 / "u1i-03"

# a real mouse drag over open water (left and up), per window size
DRAGS = {"412": [[330, 700], [70, 640]], "768": [[640, 860], [380, 800]]}

POSES = [
    ("vua-mo", "vừa mở", "open"),
    ("trai-len", "kéo trái/lên", "drag"),
    ("goc-0", "góc 0°", 0),
    ("gan-90", "gần 90°", 90),
]
STATES = [
    ("1-phieu-mo", "phiếu của Nao mở (một dòng)"),
    ("2-ban-tin-mo", "bản tin sáng mở"),
    ("3-dong", "đã đóng"),
]

PREP = "(()=>{const D=__dao;D.W.wxWant='clear';D.W.focus='wood';D.anchor=false;return 1})()"
CAM = "JSON.stringify(__dao.underCamera.position.toArray().map(v=>+v.toFixed(2)))"
PAPERS = ("JSON.stringify(['slip','dawn','notice','ledger','guest'].filter(id=>{const e=document.getElementById(id);"
          "return e&&!e.hidden&&e.getBoundingClientRect().height>0}))")
NEWS = "(()=>{const b=document.getElementById('slipNews');if(b)b.click();return !!b})()"
SETTLE = 1800  # a sign keeps its side for 0.6 s and then glides; measured after it has come to rest


def pose_steps(kind, size):
    if kind == "open":
        return list(RESET_CAM)
    if kind == "drag":
        return list(RESET_CAM) + [{"drag": DRAGS[size], "steps": 12}, {"wait": 1200}]
    return [{"eval": view_js(kind), "quiet": True}, {"wait": 900}]


def observe(tag, path):
    return [WAKE,
            {"eval": CAM, "label": "cam:" + tag},
            {"eval": PAPERS, "label": "papers:" + tag},
            {"file": str(TOOLS / "sign-anchor.js"), "args": {"brief": True}, "label": "anchor:" + tag},
            {"shot": str(path)}]


def pairs_run(size):
    rows = []
    for slug, pose, kind in POSES:
        plan = [{"size": list(SIZES2[size])}, {"eval": CLEAN, "quiet": True}, scen("multi", q="high"), {"eval": CLEAN, "quiet": True},
                {"eval": PREP, "quiet": True}, {"wait": 400}] + pose_steps(kind, size)
        plan += [{"eval": ACT["back"], "quiet": True}, {"wait": SETTLE}] + observe("1", OUT / f"{size}-{slug}-{STATES[0][0]}.jpg")
        plan += [{"eval": NEWS, "quiet": True}, {"wait": SETTLE}] + observe("2", OUT / f"{size}-{slug}-{STATES[1][0]}.jpg")
        plan += [{"eval": CLEAN, "quiet": True}, {"wait": SETTLE}] + observe("3", OUT / f"{size}-{slug}-{STATES[2][0]}.jpg")
        plan += [{"eval": "JSON.stringify({q:__dao.job.q.length,focus:__dao.W.focus})", "label": "after"}]
        got = {x["eval"]: x.get("value") for x in run(plan) if isinstance(x, dict) and "eval" in x and not x.get("quiet")}
        for i, (file_part, state) in enumerate(STATES, 1):
            d = json.loads(got[f"anchor:{i}"])
            rows.append({"size": list(SIZES2[size]), "pose": pose, "state": state, "shot": f"u1i-03/{size}-{slug}-{file_part}.jpg",
                         "cam": json.loads(got[f"cam:{i}"]), "papers": json.loads(got[f"papers:{i}"]),
                         "signs": d["tips"] + d["edges"], "tips": d["tips"], "worstTip": d["worstTip"], "badges": d["edges"],
                         "worstSlide": d["worstSlide"], "worstBearing": d["worstBearing"], "underUI": d["underUI"], "overlap": d["overlap"],
                         "stemCross": d["stemCross"], "stemUnderUI": d["stemUnderUI"], "onPoint": d["onPoint"], "tipsUnder": d["tipsUnder"],
                         "leastMargin": d["leastMargin"], "leastHeight": d["leastHeight"], "noSign": d["noSign"], "after": got.get("after")})
    return rows


def pairs_sheet(size, cell_w=None):
    """One sheet per size: a row for each pose, the three states side by side."""
    cells = []
    for slug, pose, _ in POSES:
        for file_part, state in STATES:
            cells.append((f"{size} · {pose} · {state}", OUT / f"{size}-{slug}-{file_part}.jpg"))
    path = R3 / f"compare-15-u1i03-open-closed-{size}.jpg"
    return path, sheet(cells, 3, cell_w or (412 if size == "412" else 560), path)
