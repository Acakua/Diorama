"""Camera views of A1c (A1b's, kept by name, plus this round's)."""
from a1c import local, world

ISLAND = "coopBody.parent"
FALL = "JSON.stringify((() => { const D = window.__dao, b = D.anim.fallBot, iy = window.__dao.anim.coopBody.parent.position.y, l = Math.hypot(b.x, b.z), ox = b.x / l, oz = b.z / l; D.anchor = false; const tgt = [b.x, iy + b.y + 1.3, b.z], cam = [tgt[0] + ox * 13 - oz * 2.5, tgt[1] + 0.6, tgt[2] + oz * 13 + ox * 2.5]; D.setView(cam, tgt); return [cam, tgt].map(v => v.map(x => +x.toFixed(2))); })())"
CLOUD = "JSON.stringify((() => { const D = window.__dao, p = D.anim.clouds[0].g.position; D.anchor = false; const cam = [p.x - 16, p.y + 5, p.z + 26], tgt = [p.x + 2, p.y + 7.5, p.z]; D.setView(cam, tgt); return [cam, tgt].map(v => v.map(x => +x.toFixed(2))); })())"
DEFAULT = world([-32.6, 29.5, 36.3], [0, 1, 0])
VIEWS = {
    "vane-a": local("houseG", [-1.1, 4.65, 1.9], [-1.5, 4.51, 0]),
    "vane-b": local("houseG", [-2.6, 4.75, -1.5], [-1.5, 4.51, 0]),
    "vane-far": local("houseG", [-5.5, 6.45, 8.5], [-1.2, 3.45, 0]),
    "boulders-a": local(ISLAND, [-7.6, 2.3, 5.6], [-10.9, 0.75, 2.7]),
    "boulders-b": local(ISLAND, [8.3, 2.6, 1.6], [10.6, 0.8, -0.9]),
    "stream-top": local(ISLAND, [-0.1, 4.4, 5.2], [-0.6, 0.48, 3.3]),
    "fall": FALL,
    "cloud": CLOUD,
    "default": DEFAULT,
    "rain-close": local("houseG", [-2.0, 1.7, 6.6], [0.2, 1.4, 2.7]),
}


def creature(expr, distance, height, side=1, grass=True, look=0.1):
    """A camera `distance` from a creature (expr gives its Object3D), on its heading turned half a radian; side -1 is behind it."""
    return ("JSON.stringify((() => { const D = window.__dao, g = %s, v = D.anim.propArt.v.clone(); g.getWorldPosition(v); const a = g.rotation.y; D.anchor = false; window.__grass(%s);"
            " const cam = [v.x + Math.sin(a + .5) * %s * %s, v.y + %s, v.z + Math.cos(a + .5) * %s * %s], tgt = [v.x, v.y + %s, v.z]; D.setView(cam, tgt); return [cam, tgt].map(q => q.map(x => +x.toFixed(2))); })())"
            % (expr, "true" if grass else "false", distance, side, height, distance, side, look))
