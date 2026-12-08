# L1 (light and air after Astra's direction): helpers for the runs behind production/qa/evidence/L1/. Observations only, no verdict.
# Needs the headless test browser (no window):
#   PT_PORT=9390 PT_WEB=8790 node tools/orchestra/playtest.mjs start L1 --fresh
# Then, from the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/L1/tools"); from l1 import *
# M1's helpers are reused as they are (m1.py: the browser's ports, run, GO, built; m1x.py: patch, check, by_label); only the folders are pointed here.
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
M1_TOOLS = ROOT / "production/qa/evidence/M1/tools"
if str(M1_TOOLS) not in sys.path:
    sys.path.insert(0, str(M1_TOOLS))
import m1
from m1 import *
import m1x
from m1x import patch, check, sha, by_label, PAGE_FILE, make_edits, apply_edits

EV = ROOT / "production/qa/evidence/L1"
TOOLS = EV / "tools"
STAGE = EV / "stage"
m1.c1i.TOOLS = TOOLS      # run_raw writes its plan file here
m1.c1i.EV = EV
m1.c1i.STAGE = STAGE
# the page as M1 and G1 left it (commit 79ad054), plus <base href="/">, nothing else
BEFORE = "production/qa/evidence/L1/stage/page-before.html"


def l1js(name, args=None, label=None):
    """A script of this folder as a plan step."""
    return m1.js(name, args, label, TOOLS)


def make_before():
    base = subprocess.run(["git", "show", "79ad054:dao-coi-nuoc.html"], capture_output=True, cwd=ROOT, check=True).stdout
    text = base.decode("utf-8").replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<base href="/">\n', 1)
    (ROOT / BEFORE).write_text(text, encoding="utf-8", newline="")
    return hashlib.sha256(base).hexdigest()


# ---- Astra's frames: the same island state and the same view on every page that is compared (tools/frames.json, tools/stage.js) ----
SPEC = json.loads((TOOLS / "frames.json").read_text(encoding="utf-8")) if (TOOLS / "frames.json").exists() else {"season": 1, "home": None, "frames": {}}
FRAMES = SPEC["frames"]
S16 = (1600, 900)


def shoot_frame(name, spec, level, out_dir, extra_wait=1500, hud=True):
    """The plan steps for one frame: stage, let the lamps and the weather come to rest, picture, release."""
    args = dict(spec, q=level, sea=SPEC["season"])
    if args.get("view") == "home":
        args["view"] = SPEC["home"]
    if not hud:
        args["hud"] = False
    return [l1js("stage.js", args, f"stage:{name}:{level}"), {"wait": extra_wait},
            {"eval": "(()=>{for(let i=0;i<3;i++)__dao.bench(1);return 1})()", "quiet": True}, {"wait": 200},
            {"shot": str(out_dir / f"{name}-{level}.jpg"), "quality": 90},
            l1js("release.js", None, "release")]


def staged_of(result):
    return {k[6:]: v for k, v in by_label(result).items() if k.startswith("stage:")}


def capture_set(page_name, out_dir, levels=("high", "low"), names=None, timeout=560, hud=True):
    """Every frame (or `names`) of frames.json on a page, one page load a level. Returns what stage.js said of each."""
    out_dir.mkdir(parents=True, exist_ok=True)
    staged_all = {}
    for level in levels:
        steps = GO(page_name) + [{"size": list(S16)}, {"wait": 5000}]
        for name, spec in FRAMES.items():
            if names and name not in names:
                continue
            steps += shoot_frame(name, spec, level, out_dir, hud=hud)
        result = run(steps, timeout=timeout)
        issues = problems(result)
        if issues:
            print(level, issues[:3])
        staged_all.update(staged_of(result))
    return staged_all


def contact(names, folder, level="high", cols=2, cell_w=760, title=None, path=None):
    return sheet([(n, folder / f"{n}-{level}.jpg") for n in names], cols, cell_w, path, title=title)


def pair(name, before_dir, after_dir, level="high", cell_w=780, crop=None, path=None, title=None):
    """One frame before and after, side by side (crop: a box of the 1600x900 picture)."""
    cells = [(f"before · {name} · {level}", before_dir / f"{name}-{level}.jpg", crop), (f"after · {name} · {level}", after_dir / f"{name}-{level}.jpg", crop)]
    return sheet(cells, 2, cell_w, path, title=title)
