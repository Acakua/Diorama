# M1: the small helpers of the session's later part (the view probes, the page patcher). Use after m1:
#   import sys; sys.path.insert(0, "production/qa/evidence/M1/tools"); from m1 import *; from m1x import *
import hashlib
import json
import subprocess
import time

import m1
from m1 import ROOT, EV, STAGE, TOOLS, PAGE, m1js

PAGE_FILE = ROOT / PAGE


def sha():
    return hashlib.sha256(PAGE_FILE.read_bytes()).hexdigest()


def patch(old, new, count=1):
    """Replace text in the page; refuses unless it stands there exactly `count` times."""
    text = PAGE_FILE.read_text(encoding="utf-8")
    found = text.count(old)
    if found != count:
        raise SystemExit(f"expected {count} occurrence(s), found {found}: {old[:80]!r}")
    PAGE_FILE.write_text(text.replace(old, new), encoding="utf-8", newline="")
    return True


def check():
    result = subprocess.run(
        ["node", "tools/orchestra/check-page.mjs", PAGE],
        capture_output=True, text=True, encoding="utf-8", cwd=ROOT,
    )
    return "\n".join((result.stdout + result.stderr).strip().splitlines()[-4:])


def by_label(result):
    """{label: parsed value} of every evaluating step."""
    out = {}
    for item in result:
        if isinstance(item, dict) and "eval" in item:
            value = item.get("value")
            if isinstance(value, str):
                try:
                    value = json.loads(value)
                except Exception:
                    pass
            out[item["eval"]] = value
    return out


def view(label):
    return m1js("view.js", None, label)


def show_views(result, save=None):
    views = {k: v for k, v in by_label(result).items() if isinstance(v, dict) and "az" in v}
    for label, value in views.items():
        print(f"{label:20s} az {value['az']:+.3f} polar {value['polar']:.3f} dist {value['dist']:6.2f} camY {value['camY']:7.2f} "
              f"target {value['target']} glide {value['glide']} pressed {value['pressed']} shot {value['shot']}")
    if save:
        (STAGE / save).write_text(json.dumps(views, indent=1), encoding="utf-8")
    return views


def drag_h(dx, y=420, x0=800, steps=12):
    return {"drag": [[x0, y], [x0 + dx, y]], "steps": steps, "settle": 500}


def drag_v(dy, x=800, y0=450, steps=12):
    return {"drag": [[x, y0], [x, y0 + dy]], "steps": steps, "settle": 500}


def swipe(points, steps=10):
    return {"touch": points, "steps": steps, "settle": 500}


def phone_go(page=PAGE):
    return [{"touchMode": True}, {"size": [412, 860, 2]},
            {"go": m1.BASE_URL + page + "?t=" + str(int(time.time() * 1000)), "ready": "game", "settle": 2500}]


# ---- the motion checks: Tomori at work in the garden and on the dock, film then follow, the HUD showing ----
CAM_FINAL = STAGE / "cam-final"
CLOSE_DAWN = {"eval": "(()=>{const d=document.getElementById('dawn'),b=document.getElementById('dawnOk');if(d&&!d.hidden&&b)b.click();return true})()", "label": "close-dawn"}
WAKE_HUD = {"eval": "(()=>{document.getElementById('hud').classList.remove('off');document.body.classList.remove('idle');window.dispatchEvent(new PointerEvent('pointermove',{clientX:300,clientY:640}));return 1})()", "quiet": True}
STATE = "(()=>{const A=__dao.agent,v=__dao.cam.view();return JSON.stringify({cur:A.cur,walking:!!A.walking,inside:!!A.inside,shot:v.shot,follow:v.follow})})()"


def at_hour(hour):
    return [{"eval": f"__dao.W.wxWant='clear';__dao.setHour({hour});__dao.settle(60);1", "quiet": True}, {"wait": 1500}]


GARDEN = at_hour(8.12)   # she waters the garden from 7.6 or (a late morning) 8.05 until 8.75
FISH = [{"eval": "__dao.W.focus=null;__dao.W.plan=Object.assign({},__dao.W.plan,{b:'fish'});1", "quiet": True}] + at_hour(14.56)


def frames(prefix, count, every_ms):
    steps = []
    for i in range(count):
        steps += [{"wait": every_ms}, WAKE_HUD, {"wait": 120},
                  {"shot": str(CAM_FINAL / f"{prefix}-{i:02d}.jpg"), "quality": 82},
                  {"eval": STATE, "label": f"{prefix}-{i:02d}"}]
    return steps


def scene(tag, name, prep, start, cine_frames=8, every_ms=2400):
    """Open the page, stage the hour, film for cine_frames pictures, then follow for two."""
    steps = start + [{"wait": 9000}, CLOSE_DAWN, {"wait": 300}] + prep
    if cine_frames:
        steps += [{"click": "#bCine"}] + frames(f"{tag}-{name}-cine", cine_frames, every_ms) + [{"click": "#bCine"}, {"wait": 600}]
    steps += [{"click": "#bFollow"}, {"wait": 3800}] + frames(f"{tag}-{name}-follow", 2, 1500) + [{"click": "#bFollow"}, {"wait": 600}]
    return steps


def states_of(result, prefix):
    return {k: v for k, v in by_label(result).items() if k.startswith(prefix)}


def seq_sheet(prefix, states, cols=4, cell_w=480, title=None):
    from m1 import sheet
    cells = []
    for key in sorted(k for k in states if k.startswith(prefix)):
        st = states[key]
        label = f"{key.split('-', 1)[1]} · {st['cur']} · {st['shot'] or ('follow' if st['follow'] else '')}"
        cells.append((label, CAM_FINAL / f"{key}.jpg"))
    out = CAM_FINAL / f"sheet-{prefix.rstrip('-')}.jpg"
    return sheet(cells, cols, cell_w, out, title=title), out


# ---- the control page: the page as it is now (the new cameras), with M1's two performance changes taken out again ----
def make_control():
    """Writes stage/page-control.html: the sky drawn first as before M1, Lean never stepped (no aliases, the point lights always in the lighting)."""
    text = PAGE_FILE.read_text(encoding="utf-8")
    for old, new in [
        ("sky=new THREE.Mesh(skyGeo,skyLate);sky.frustumCulled=false;sky.renderOrder=1e3;", "sky=new THREE.Mesh(skyGeo,skyMat);sky.frustumCulled=false;sky.renderOrder=-10;"),
        ("Inner.step();Lean.step(raw);", "Inner.step();"),
        ("renderer.shadowMap.type=ty;Lean.again();", "renderer.shadowMap.type=ty;"),
        ("ui:UI,lean:Lean,signs:Signs", "ui:UI,lean:null,signs:Signs"),
        ('<meta charset="utf-8">\n', '<meta charset="utf-8">\n<base href="/">\n'),
    ]:
        if text.count(old) != 1:
            raise SystemExit(f"control: expected once: {old[:60]!r} ({text.count(old)})")
        text = text.replace(old, new)
    out = STAGE / "page-control.html"
    out.write_text(text, encoding="utf-8", newline="")
    return out


# ---- the page as line edits against a base, so that a later session can build it again byte for byte ----
def make_edits(base_bytes, out_json):
    """Writes the line edits that turn base_bytes into the page as it is now ({"line": first base line, 1-based, "old": [...], "new": [...]}); returns (number of edits, added, removed)."""
    import difflib
    old = base_bytes.decode("utf-8").split("\n")
    new = PAGE_FILE.read_bytes().decode("utf-8").split("\n")
    edits, added, removed = [], 0, 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        edits.append({"line": i1 + 1, "old": old[i1:i2], "new": new[j1:j2]})
        added += j2 - j1
        removed += i2 - i1
    out_json.write_text(json.dumps(edits, ensure_ascii=False, indent=0), encoding="utf-8")
    return len(edits), added, removed


def apply_edits(base_bytes, edits_json):
    lines = base_bytes.decode("utf-8").split("\n")
    edits = json.loads(edits_json.read_text(encoding="utf-8"))
    for e in sorted(edits, key=lambda e: -e["line"]):
        i = e["line"] - 1
        assert lines[i:i + len(e["old"])] == e["old"], f"line {e['line']}: the base does not read as expected"
        lines[i:i + len(e["old"])] = e["new"]
    return "\n".join(lines).encode("utf-8")
