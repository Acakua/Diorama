# M1 (cameras, Tomori in the frame, performance): helpers for the runs behind production/qa/evidence/M1/. Observations only, no verdict.
# Needs the headless test browser (no window):
#   PT_PORT=9390 PT_WEB=8790 node tools/orchestra/playtest.mjs start M1 --fresh
# Then, from the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/M1/tools"); from m1 import *
# C1's, C1i's and U1i's tools are reused as they are; only their ports, plan file and output folders are pointed at this session here.
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
EV = ROOT / "production/qa/evidence/M1"
TOOLS = EV / "tools"
STAGE = EV / "stage"
C1I_TOOLS = ROOT / "production/qa/evidence/C1i/tools"
U1I_TOOLS = ROOT / "production/qa/evidence/U1i/tools"
C1_TOOLS = ROOT / "prototypes/c1-tomori/tools"
PT_PORT = "9390"
PT_WEB = "8790"

if str(C1I_TOOLS) not in sys.path:
    sys.path.insert(0, str(C1I_TOOLS))
import c1i

c1i.PT_PORT = PT_PORT
c1i.PT_WEB = PT_WEB
c1i.BASE_URL = f"http://localhost:{PT_WEB}/"
c1i.ENV = dict(os.environ, PT_PORT=PT_PORT, PT_WEB=PT_WEB)
c1i.TOOLS = TOOLS          # run_raw writes its plan file here
c1i.EV = EV
c1i.STAGE = STAGE
from c1i import run, run_raw, pt, problems, values, labelled, js, go, setup_steps, tomo, sheet, font, use_u1i, SEEN, DAY_PLAN

r2h, hands, r4h = use_u1i()
BASE_URL = c1i.BASE_URL
PAGE = "dao-coi-nuoc.html"
# the page as 6d577af left it (sha256 669322b0...), plus <base href="/">, nothing else
BEFORE_PAGE = "production/qa/evidence/M1/stage/page-before.html"
S16 = (1600, 900)
FHD = (1920, 1080)
PHONE = (412, 860)


def GO(page=PAGE):
    return [{"touchMode": False}, {"go": BASE_URL + page + "?t=" + str(int(time.time() * 1000)), "ready": "game", "settle": 2500}]


def m1js(name, args=None, label=None):
    """A script of this folder as a plan step."""
    return js(name, args, label, TOOLS)


def val(r, label):
    v = [x.get("value") for x in r if isinstance(x, dict) and x.get("eval") == label]
    if not v or v[0] is None:
        return None
    try:
        return json.loads(v[0]) if isinstance(v[0], str) else v[0]
    except Exception:
        return v[0]


def built(extra=None):
    """A played-up island in the test profile's save (C1's page-save.js: every zone at its last tier), then a reload so that everything stands as on a real load."""
    r = run([js("page-save.js", {}, "save", C1_TOOLS), {"wait": 600}] + GO(PAGE) + (extra or []))
    return values(r, "save"), problems(r)
