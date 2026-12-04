"""The A1c capture plans: one session per (page, level)."""
from a1c import *
from a1c_views import VIEWS, ISLAND, creature

MAND = lambda distance, height: ("JSON.stringify((() => { const D = window.__dao, m = D.crit2.mand[0], v = D.anim.propArt.v.clone(); m.m.getWorldPosition(v); D.anchor = false; window.__grass(true); const cam = [v.x - %s * .55, v.y + %s, v.z + %s * .83], tgt = [v.x, v.y + .08, v.z]; D.setView(cam, tgt); return { state: m.state, y: +m.y.toFixed(3), cam, tgt }; })())" % (distance, height, distance))
# one moth is set down over open grass at the front of the island (the held page does not move it) and looked at from above, so the grass is its background
MOTH = "JSON.stringify((() => { const D = window.__dao, m = D.crit2.moths.items[0], iy = D.anim.coopBody.parent.position.y; m.x = -6.0; m.z = 8.0; m.y = 1.3; D.anchor = false; window.__grass(true); const l = Math.hypot(m.x, m.z), tgt = [m.x, m.y + iy, m.z], cam = [m.x + m.x / l * .32, m.y + iy + .5, m.z + m.z / l * .32]; D.setView(cam, tgt); return [cam, tgt].map(v => v.map(x => +x.toFixed(2))); })())"
MOTH_SET = "(() => { const D = window.__dao, m = D.crit2.moths.items[0]; m.x = -6.0; m.z = 8.0; m.y = 1.3; D.bench(1); return [m.x, m.y, m.z].map(x => +x.toFixed(2)) })()"
PHASE = lambda dt: "(() => { const D = window.__dao; D.dbg.U.time.value = window.__t0 + %s; D.bench(1); D.dbg.U.time.value = window.__t0 + %s; D.bench(1); return 1 })()" % (dt, dt)
SOFT = lambda name, distance, turn=0, up=0.05: ("JSON.stringify((() => { const D = window.__dao, V = D.anim.propArt.v.constructor; let o = null; D.anim.houseG.traverse(q => { if (q.name === '%s') o = q; }); if (!o) return 'none'; D.toggleRoof(true); if (D.V && D.V.vrm) D.V.vrm.scene.visible = false;"
    " let lo = [9e9, 9e9, 9e9], hi = [-9e9, -9e9, -9e9]; o.updateWorldMatrix(true, true); o.traverse(q => { if (!q.isMesh) return; q.geometry.computeBoundingBox(); const b = q.geometry.boundingBox; for (let i = 0; i < 8; i++) { const p = new V(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z).applyMatrix4(q.matrixWorld); p.toArray().forEach((x, k) => { lo[k] = Math.min(lo[k], x); hi[k] = Math.max(hi[k], x); }); } });"
    " const c = lo.map((x, k) => (x + hi[k]) / 2), h = new V(); D.anim.houseG.getWorldPosition(h); let dx = h.x - c[0], dz = h.z - c[2]; const l = Math.hypot(dx, dz) || 1, tn = %s; [dx, dz] = [(dx * Math.cos(tn) - dz * Math.sin(tn)) / l, (dx * Math.sin(tn) + dz * Math.cos(tn)) / l]; D.anchor = false; const cam = [c[0] + dx * %s, hi[1] + %s, c[2] + dz * %s], tgt = [c[0], hi[1] - .02, c[2]]; D.setView(cam, tgt); return { lo: lo.map(x => +x.toFixed(2)), hi: hi.map(x => +x.toFixed(2)), cam: cam.map(x => +x.toFixed(2)) }; })())" % (name, turn, distance, up, distance))
UNSOFT = "(() => { const D = window.__dao; D.toggleRoof(false); if (D.V && D.V.vrm) D.V.vrm.scene.visible = true; return 1 })()"
WX = lambda kind: "(() => { window.__dao.W.wxWant = '%s'; return window.__dao.W.wxWant })()" % kind
STREAM_ALONG = local(ISLAND, [7.5, 6.5, 12.5], [-1.0, 0.5, 2.0])


def seq(name, view, tag, count, gap, hour=None, pre=None, first_wait=900):
    """Frames of the page running (not held), `gap` ms apart, from one camera."""
    steps = []
    if hour is not None:
        steps.append({"eval": "(() => { window.__dao.setHour(%s); return 1 })()" % hour, "quiet": True})
    if pre:
        steps.append({"eval": pre, "label": "pre " + name})
    steps += [{"eval": view, "label": "view " + name}, {"wait": first_wait}, {"file": T + "tiers.js", "quiet": True}, {"eval": view, "quiet": True}, {"wait": 500}]
    for index in range(count):
        steps += [{"shot": E + "raw/%s-%d-%s.jpg" % (name, index, tag), "quality": 92}, {"wait": gap}]
    return steps


def plan(tag, url, level, parts=("day", "night", "weather")):
    full = "%s-%s" % (tag, level)
    steps = session_steps(url, level)
    if "day" in parts:
        for name in ("boulders-a", "boulders-b", "stream-top"):
            steps += view_steps(name, VIEWS[name], full)
        steps += view_steps("boulders-bank", local(ISLAND, [5.2, 3.4, 12.6], [1.9, 0.5, 8.4]), full)
        steps += view_steps("stream-nolily", VIEWS["stream-top"], full, pre="(() => { const D = window.__dao; D.growArt.apply('wheel', 2); return 1 })()", tiers=False,
                            post="(() => { const D = window.__dao, GA = D.growArt; let mx = 0; for (const b of GA.bands.wheel) { mx = Math.max(mx, b.from); if (isFinite(b.to)) mx = Math.max(mx, b.to); } GA.apply('wheel', mx); return 1 })()")
        steps += view_steps("fall", VIEWS["fall"], full)
        steps += seq("fall-seq", VIEWS["fall"], full, 4, 450)
        for hour in (12, 18, 22):
            steps += view_steps("cloud-%dh" % hour, VIEWS["cloud"], full, hour=hour, wait=2500 if hour != 12 else 900)
        for index in (4,):
            steps += view_steps("mossling%d-front" % index, creature("D.crit.moss[%d].g" % index, 0.9, 0.38, 1), full)
            steps += view_steps("mossling%d-back" % index, creature("D.crit.moss[%d].g" % index, 0.75, 0.8, -1), full)
        steps += view_steps("mandrake-close", MAND(0.5, 0.3), full)
        steps += view_steps("mandrake-bed", MAND(2.6, 1.7), full)
        steps += view_steps("cushion-chair", SOFT("ChairCushion", 1.1), full, hour=10, tiers=False, wait=2500)
        steps += view_steps("cushion-cat", SOFT("CatCushion", 0.55, 1.2, 0.5), full, hour=10, tiers=False, wait=1500, post=UNSOFT)
    if "night" in parts:
        steps += [{"eval": "(() => { window.__dao.setHour(22); return 1 })()", "quiet": True}, {"wait": 3500}, {"eval": MOTH, "label": "view moth"}, {"wait": 900}, {"file": T + "tiers.js", "quiet": True}, {"eval": MOTH, "quiet": True}, {"wait": 400}, {"eval": HOLD, "quiet": True}, {"eval": MOTH_SET, "label": "moth at"}, {"eval": MOTH_SET, "quiet": True}]
        for index, dt in enumerate((0, 0.05, 0.1, 0.15, 0.2, 0.25)):
            steps += [{"eval": PHASE(dt), "quiet": True}, {"shot": E + "raw/moth-p%d-%s.jpg" % (index, full), "quality": 92}]
        steps.append({"eval": THAW, "quiet": True})
    if "weather" in parts:
        steps += view_steps("fog-default", VIEWS["default"], full, hour=9, pre=WX("fog"), wait=9000)
        steps += view_steps("fog-stream", STREAM_ALONG, full, hour=9, pre=WX("fog"), wait=2500)
        steps += view_steps("fog-stream-top", VIEWS["stream-top"], full, hour=9, pre=WX("fog"), wait=1500)
        steps += view_steps("rain-default", VIEWS["default"], full, hour=12, pre=WX("rain"), wait=9000)
        steps += view_steps("rain-close", VIEWS["rain-close"], full, hour=12, pre=WX("rain"), wait=2500)
        steps += seq("rain-seq", VIEWS["rain-close"], full, 3, 300)
        steps += view_steps("storm-default", VIEWS["default"], full, hour=12, pre=WX("storm"), wait=9000)
        steps += view_steps("storm-close", VIEWS["rain-close"], full, hour=12, pre=WX("storm"), wait=2500)
        steps += seq("storm-seq", VIEWS["rain-close"], full, 3, 300)
        steps.append({"eval": WX("clear"), "quiet": True})
    steps.append({"eval": "JSON.stringify(window.__log||[])", "label": "log"})
    return steps
