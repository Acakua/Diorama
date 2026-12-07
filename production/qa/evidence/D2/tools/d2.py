# D2: helpers for the runs behind production/qa/evidence/D2/. Observations only, no verdict.
# Needs the headless test browser (no window):
#   PT_PORT=9389 PT_WEB=8789 node tools/orchestra/playtest.mjs start D2 --fresh
# Then, from the repo root:
#   import sys; sys.path.insert(0, "production/qa/evidence/D2/tools"); from d2 import *
# D1's, C1i's and U1i's tools are reused as they are; only their ports, plan file and output folders are pointed at this session here.
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
EV = ROOT / "production/qa/evidence/D2"
TOOLS = EV / "tools"
STAGE = EV / "stage"
D1_TOOLS = ROOT / "production/qa/evidence/D1/tools"
U1I_TOOLS = ROOT / "production/qa/evidence/U1i/tools"
PT_PORT = "9389"
PT_WEB = "8789"

if str(D1_TOOLS) not in sys.path:
    sys.path.insert(0, str(D1_TOOLS))
import d1      # points C1i's helpers at D1's ports; they are pointed at this session's just below, before U1i's modules are wired
import c1i

c1i.PT_PORT = PT_PORT
c1i.PT_WEB = PT_WEB
c1i.BASE_URL = f"http://localhost:{PT_WEB}/"
c1i.ENV = dict(os.environ, PT_PORT=PT_PORT, PT_WEB=PT_WEB)
c1i.TOOLS = TOOLS          # run_raw writes its plan file here
c1i.EV = EV
c1i.STAGE = STAGE
d1.BASE_URL = c1i.BASE_URL
d1.PT_PORT = PT_PORT
d1.PT_WEB = PT_WEB

import d1_checks           # use_u1i() runs here, with this session's ports
from d1_checks import *

EV = ROOT / "production/qa/evidence/D2"      # d1_checks' star import carries D1's folders: these are this session's again
TOOLS = EV / "tools"
STAGE = EV / "stage"

BASE_URL = c1i.BASE_URL
PAGE = "dao-coi-nuoc.html"
# the page as 9c8329a left it (sha256 19ec668c...), plus <base href="/">, nothing else
BEFORE_PAGE = "production/qa/evidence/D2/stage/page-before.html"


def d2js(name, args=None, label=None):
    """A script of this folder as a plan step."""
    return js(name, args, label, TOOLS)
