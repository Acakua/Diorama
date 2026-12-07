# D1: helpers for the runs behind production/qa/evidence/D1/. Observations only, no verdict.
# Needs the headless test browser (no window):
#   PT_PORT=9387 PT_WEB=8787 node tools/orchestra/playtest.mjs start D1 --fresh
# Then, from the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/D1/tools"); from d1 import *
# C1i's and U1i's tools are reused as they are; only their ports and the plan file are pointed at this session here.
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
EV = ROOT / "production/qa/evidence/D1"
TOOLS = EV / "tools"
STAGE = EV / "stage"
C1I_TOOLS = ROOT / "production/qa/evidence/C1i/tools"
U1I_TOOLS = ROOT / "production/qa/evidence/U1i/tools"
C1_TOOLS = ROOT / "prototypes/c1-tomori/tools"
PT_PORT = "9387"
PT_WEB = "8787"

if str(C1I_TOOLS) not in sys.path:
    sys.path.insert(0, str(C1I_TOOLS))
import c1i

c1i.PT_PORT = PT_PORT
c1i.PT_WEB = PT_WEB
c1i.BASE_URL = f"http://localhost:{PT_WEB}/"
c1i.ENV = dict(os.environ, PT_PORT=PT_PORT, PT_WEB=PT_WEB)
c1i.TOOLS = TOOLS          # run_raw writes its plan file here; js() keeps C1i's folder as its default
c1i.EV = EV
c1i.STAGE = STAGE

from c1i import run, run_raw, pt, problems, values, labelled, js, go, setup_steps, tomo, save_built, hero, act_shots, sheet, font, use_u1i, SEEN, DAY_PLAN, PAGE

BASE_URL = c1i.BASE_URL
# the page as 4d1d3c8 left it, plus <base href="/">, nothing else
BEFORE_PAGE = "production/qa/evidence/D1/stage/page-before.html"


def d1js(name, args=None, label=None):
    """A script of this folder as a plan step."""
    return js(name, args, label, TOOLS)
