# Builds the three leafy tree crowns that the page swaps in for its procedural ones (crownGeometry): a lumpy core
# covered in small round leaves laid like roof tiles. Shade and variation are baked into the vertex colours, the
# normals are pulled towards the direction out of the crown's middle, and the three are written as one small GLB
# wrapped in dao-crowns.js.
# Run:  blender -b --factory-startup -P blender/crowns.py                        (writes dao-crowns.js)
#       blender -b --factory-startup -P blender/crowns.py -- --preview out.png   (also renders the side-by-side preview)
#       ... -- --check production/qa/evidence/L4a                                (also renders the old-against-new tree check)
#       ... -- --no-export                                                       (build and look only)
# Blender is z-up; the file is written y-up for the page. A crown is 1.25 units in radius and 0.8 of that in height;
# the page scales it per tree. Written: position, normal and colour, in whole-number form (KHR_mesh_quantization) to
# keep the file small. Colour is grey in r, g, b (shade); its alpha is the leaf's own number: 1 leans dark red in
# autumn, 0 warm yellow, .5 stays amber, and the page also draws each leaf's lighter-or-darker and its spring blossom from it.
import bpy, bmesh, math, random, sys, os, base64, json, struct
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ARGS = globals().get('CROWNS_ARGS')
if ARGS is None:
    ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PREVIEW = ARGS[ARGS.index('--preview') + 1] if '--preview' in ARGS else None
CHECK = ARGS[ARGS.index('--check') + 1] if '--check' in ARGS else None
GREY = '--grey' in ARGS          # render the row with the baked grey alone, to judge the bake
EXPORT = '--no-export' not in ARGS
OUT_JS = os.path.join(ROOT, 'dao-crowns.js')
OUT_GLB = os.path.join(ROOT, 'production', 'qa', 'evidence', 'L4a', 'crowns.glb')

TRIS = 700            # most triangles a crown may have
FAR = 1.25            # farthest point from the middle once the height is counted at full size (crownGeometry() is a ball of 1 to 1.13)
FLATTEN = .8          # height against width
LEAF = .42            # length of an average leaf; single leaves run from .75 to 1.35 of it
ROUND = .8            # share of a normal that points straight out of the crown's middle; the rest is the leaf's own
ROW = (-1.35, 1.35, 4.05)   # where the three stand to be looked at; the old crown stands left of them
OLD_X = -4.05
REACH = .45           # how far the bake looks for something that shades a point

# three layouts: how many leaves, how wide the crown is, and which way the core bulges
VARIANTS = [
    dict(seed=771, leaves=126, wide=1.00, lump=(.8, .3, .4)),
    dict(seed=1771, leaves=118, wide=1.06, lump=(-.5, .7, .2)),
    dict(seed=2771, leaves=130, wide=.96, lump=(.2, -.8, .5)),
]

scene = bpy.context.scene


def clean():
    """Remove what an earlier run made (every object of this script is called Crown...), and the startup objects of a file nobody has saved."""
    for ob in list(bpy.data.objects):
        if ob.name.startswith('Crown') or (not bpy.data.filepath and ob.name in ('Cube', 'Light', 'Camera')):
            bpy.data.objects.remove(ob, do_unlink=True)
    for group in (bpy.data.meshes, bpy.data.curves, bpy.data.lights, bpy.data.cameras):
        for block in list(group):
            if block.users == 0:
                group.remove(block)


def spread(rng, count, zmin):
    """Directions that keep apart without lining up: each new one is the best of 30 random tries."""
    out = []
    while len(out) < count:
        best, score = None, -1.0
        for _ in range(30):
            z = rng.uniform(zmin, 1.0)
            a, r = rng.uniform(0, 6.2832), math.sqrt(max(0.0, 1 - z * z))
            d = Vector((r * math.cos(a), r * math.sin(a), z))
            s = min((d - o).length for o in out) if out else 1.0
            if s > score:
                best, score = d, s
        out.append(best)
    return out


# leaf outlines in a leaf's own frame: x across, y from the stalk (0) to the far end (1), z off the leaf's plane.
# Round leaves: blunt ends, no points, gently cupped, no midrib. Faces are counter-clockwise seen from above.
SHAPES = [
    # an oval with a blunt end
    ([(-.17, 0, -.03), (.17, 0, -.03), (-.43, .46, .05), (.43, .46, .05), (-.25, .96, -.05), (.25, .96, -.05)],
     [(0, 1, 3), (0, 3, 2), (2, 3, 5), (2, 5, 4)]),
    # a broad round leaf
    ([(0, 0, -.03), (-.36, .20, .02), (.36, .20, .02), (-.47, .62, .05), (.47, .62, .05), (-.21, .97, -.04), (.21, .97, -.04)],
     [(0, 2, 1), (1, 2, 4), (1, 4, 3), (3, 4, 6), (3, 6, 5)]),
    # two round lobes
    ([(0, 0, -.03), (-.44, .42, .04), (.44, .42, .04), (-.47, .80, 0), (-.19, .98, -.05), (0, .72, .03), (.19, .98, -.05), (.47, .80, 0)],
     [(0, 2, 1), (1, 2, 5), (1, 5, 4), (1, 4, 3), (5, 2, 6), (2, 7, 6)]),
]


def crown(spec):
    """One crown as a single mesh: the core, then the leaves. Per point it also notes how far along its leaf the point is
    (-1 for the core), how light that leaf is and which way it leans, for the bake."""
    rng = random.Random(spec['seed'])
    lump = Vector(spec['lump']).normalized()
    offset = Vector((spec['seed'] * .013, 0, spec['seed'] * .007))

    def core_at(d):
        # a lumpy, lopsided core: lower than the leaves everywhere, bulging to one side
        r = .60 * (1 + .22 * noise.noise(d * 1.7 + offset)) + .15 * max(0.0, d.dot(lump)) ** 2
        return Vector((d.x * r * spec['wide'], d.y * r * spec['wide'], d.z * r * .9))

    bm = bmesh.new()
    along = bm.verts.layers.float.new('along')
    light = bm.verts.layers.float.new('light')
    lean = bm.verts.layers.float.new('lean')
    for v in bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)['verts']:
        v.co = core_at(v.co.normalized())
        v[along], v[light], v[lean] = -1.0, 1.0, 0.0
    tris, count = 80, 0
    for d in spread(rng, spec['leaves'], -.42):
        shape = rng.choice((0, 0, 0, 1, 1, 2))
        if tris + len(SHAPES[shape][1]) > TRIS:
            break
        rim = abs(d.z) < .28                                      # the leaves round the widest part break up the outline
        n = Vector((d.x, d.y, d.z * 1.2)).normalized()
        flat = Vector((0, 0, -1)) - n * n.dot(Vector((0, 0, -1)))
        a = rng.uniform(0, 6.2832)
        down = flat.normalized() if flat.length > .25 else (Vector((math.cos(a), math.sin(a), 0)) - n * n.dot(Vector((math.cos(a), math.sin(a), 0)))).normalized()
        down = (Matrix.Rotation(rng.uniform(-.75, .75), 3, n) @ down).normalized()     # not all pointing straight down the slope
        tilt = math.radians(rng.uniform(16, 58) if rim else rng.uniform(8, 26))        # tips lift off the crown, like tiles
        run = (down * math.cos(tilt) + n * math.sin(tilt)).normalized()
        up = (n * math.cos(tilt) - down * math.sin(tilt)).normalized()
        if rim:
            up = (Matrix.Rotation(rng.uniform(-.45, .45), 3, run) @ up).normalized()     # and roll to either side
        across = run.cross(up).normalized()
        size = LEAF * rng.uniform(.75, 1.35) * (1.0 if d.z > -.1 else .85)
        stalk = core_at(d) + n * rng.uniform(.05, .13) - run * (.42 * size)             # the stalk end tucks under the leaf above
        shade = rng.uniform(.92, 1.05) * (.88 if rng.random() < .25 else 1.0)           # some leaves sit in the shade of others
        # the leaf's own number, hashed from its index alone so that neighbours never agree: about a fifth lean dark
        # red, nearly half stay amber, a third lean warm yellow, scattered evenly over the crown
        own = random.Random(spec['seed'] * 7919 + count * 104729)
        pick = own.random()
        way = own.uniform(.6, 1) if pick < .20 else own.uniform(-.14, .14) if pick < .65 else -own.uniform(.6, 1)
        made = []
        for x, y, z in SHAPES[shape][0]:
            v = bm.verts.new(stalk + (across * x * rng.uniform(.9, 1.1) + run * y + up * z) * size)
            v[along], v[light], v[lean] = min(1.0, y), shade, way
            made.append(v)
        for f in SHAPES[shape][1]:
            bm.faces.new([made[i] for i in f])
        tris += len(SHAPES[shape][1])
        count += 1
    for v in bm.verts:
        # a flatter underside, then the whole crown a little lower than it is wide
        if v.co.z < -.40:
            v.co.z = -.40 + (v.co.z + .40) * .42
        v.co.z *= FLATTEN
    far = max(Vector((v.co.x, v.co.y, v.co.z / FLATTEN)).length for v in bm.verts)
    for v in bm.verts:
        v.co *= FAR / far
    bm.normal_update()
    me = bpy.data.meshes.new('crown_raw')
    bm.to_mesh(me)
    bm.free()
    return me, count


def finish(me, seed):
    """Baked colour, then the round normals. Grey: leaf tips that see the sky are light, tucked-in stalk ends and
    shaded leaves a little darker, the core and the undersides a soft mid grey (never black: dusk must not turn
    the underside to mud), with a fine speckle. Alpha: the leaf's own number."""
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.normal_update()
    bm.verts.ensure_lookup_table()
    along, light, lean = (bm.verts.layers.float[k] for k in ('along', 'light', 'lean'))
    tree = BVHTree.FromBMesh(bm)
    rng = random.Random(seed + 5)
    dirs = []
    for k in range(120):
        u, w = (k + .5) / 120, k * math.pi * (3 - math.sqrt(5))
        s = math.sqrt(u)
        dirs.append(Vector((s * math.cos(w), s * math.sin(w), math.sqrt(1 - u))))
    step = lambda a, b, x: max(0.0, min(1.0, (x - a) / (b - a))) ** 2 * (3 - 2 * max(0.0, min(1.0, (x - a) / (b - a))))
    layer = bm.verts.layers.float_color.new('Color')
    grey, round_normals = [], []
    for v in bm.verts:
        n = v.normal
        frame = n.to_track_quat('Z', 'Y').to_matrix()
        start = v.co + n * .015
        seen = 0.0
        for d in dirs:
            hit = tree.ray_cast(start, frame @ d, REACH)
            seen += 1.0 if hit[0] is None else min(1.0, hit[3] / REACH) ** 2 * .35
        ao = seen / len(dirs)
        h = max(0.0, min(1.0, (v.co.z / FLATTEN / FAR + 1) / 2))
        if v[along] < 0:
            c = .62 + .10 * step(.3, .9, ao)                       # the core between the leaves: shaded, not black
        else:
            c = .62 + .38 * step(.25, .9, ao)                      # tucked-in parts .62, open tips 1
            c *= .82 + .18 * v[along] ** .8                        # every leaf runs from a darker stalk end to a light far end
            c *= v[light]
            c *= 1 - .16 * max(0.0, -n.z)                          # undersides
            c *= .90 + .10 * step(.1, .7, h)                       # the lower half of the crown
            c *= rng.uniform(.97, 1.03)                            # a felt-like speckle
            c = max(.50, min(1.0, c))
        grey.append(c)
        v[layer] = (c, c, c, .5 + .5 * v[lean])
        # round normals: mostly the direction out of the crown's middle, a little of the leaf's own, so light slides
        # over the whole crown as over felt instead of flashing leaf by leaf
        out = Vector((v.co.x, v.co.y, v.co.z / FLATTEN)).normalized()
        round_normals.append((out * ROUND + n * (1 - ROUND)).normalized())
    core_edges = sum(1 for e in bm.edges if len(e.link_faces) != 2 and e.verts[0][along] < 0 and e.verts[1][along] < 0)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(round_normals)
    me.color_attributes.active_color = me.color_attributes['Color']
    try:
        me.color_attributes.render_color_index = 0
    except Exception:
        pass
    ways = [me.attributes['lean'].data[me.polygons[i].vertices[0]].value for i in range(len(me.polygons)) if me.attributes['along'].data[me.polygons[i].vertices[0]].value >= 0]
    ordered = sorted(grey)
    return dict(tris=sum(len(p.vertices) - 2 for p in me.polygons), verts=len(me.vertices), core_open_edges=core_edges, custom_normals=me.has_custom_normals,
                grey=[round(ordered[int(q * (len(ordered) - 1))], 2) for q in (0, .1, .25, .5, .75, .9, 1)],
                red_amber_yellow=[round(sum(1 for w in ways if w > .4) / len(ways), 2), round(sum(1 for w in ways if abs(w) <= .4) / len(ways), 2),
                                  round(sum(1 for w in ways if w < -.4) / len(ways), 2)])


def build():
    clean()
    made = []
    for i, spec in enumerate(VARIANTS):
        me, leaves = crown(spec)
        me.name = 'Crown%d' % i
        info = finish(me, spec['seed'])
        info['leaves'] = leaves
        ob = bpy.data.objects.new('Crown%d' % i, me)
        scene.collection.objects.link(ob)
        ob.location = (ROW[i], 0, 0)
        made.append(ob)
        print('Crown%d' % i, info)
    return made


def export(crowns):
    """Write the three crowns as one binary glTF by hand, y-up, each around its own middle. Positions are 16-bit and
    normals and colours 8-bit whole numbers (KHR_mesh_quantization, which three.js reads without a decoder): under half
    the size of the stock exporter's floats. Positions are stored as a share of BOX; the page sizes a crown itself."""
    BOX = 1.3
    os.makedirs(os.path.dirname(OUT_GLB), exist_ok=True)
    blob, views, accessors, meshes = bytearray(), [], [], []

    def view(data, stride, target):
        views.append(dict(buffer=0, byteOffset=len(blob), byteLength=len(data), target=target, **({'byteStride': stride} if stride else {})))
        blob.extend(data)
        blob.extend(b'\0' * (-len(blob) % 4))
        return len(views) - 1

    def accessor(index, kind, count, shape, **more):
        accessors.append(dict(bufferView=index, componentType=kind, count=count, type=shape, **more))
        return len(accessors) - 1

    for ob in crowns:
        me = ob.data
        normals = [None] * len(me.vertices)
        for loop, corner in zip(me.loops, me.corner_normals):
            normals[loop.vertex_index] = corner.vector
        colours = me.color_attributes['Color'].data
        whole = [[round(max(-1.0, min(1.0, c / BOX)) * 32767) for c in (v.co.x, v.co.z, -v.co.y)] for v in me.vertices]
        position = b''.join(struct.pack('<3hxx', *p) for p in whole)
        normal = b''.join(struct.pack('<3bx', *[round(max(-1.0, min(1.0, c)) * 127) for c in (n.x, n.z, -n.y)]) for n in normals)
        colour = b''.join(struct.pack('<4B', *[round(max(0.0, min(1.0, c)) * 255) for c in colours[i].color]) for i in range(len(me.vertices)))
        index = struct.pack('<%dH' % (3 * len(me.polygons)), *[i for p in me.polygons for i in p.vertices])
        count = len(me.vertices)
        meshes.append(dict(name=ob.name, primitives=[dict(mode=4, indices=accessor(view(index, None, 34963), 5123, 3 * len(me.polygons), 'SCALAR'), attributes=dict(
            POSITION=accessor(view(position, 8, 34962), 5122, count, 'VEC3', normalized=True, min=[min(p[k] for p in whole) for k in range(3)], max=[max(p[k] for p in whole) for k in range(3)]),
            NORMAL=accessor(view(normal, 4, 34962), 5120, count, 'VEC3', normalized=True),
            COLOR_0=accessor(view(colour, 4, 34962), 5121, count, 'VEC4', normalized=True)))]))
        print(ob.name, 'points', count, 'triangles', len(me.polygons))
    doc = dict(asset=dict(version='2.0', generator='blender/crowns.py'), extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'],
               scene=0, scenes=[dict(nodes=list(range(len(crowns))))], nodes=[dict(name=ob.name, mesh=i, scale=[BOX] * 3) for i, ob in enumerate(crowns)],
               meshes=meshes, accessors=accessors, bufferViews=views, buffers=[dict(byteLength=len(blob))])
    text = json.dumps(doc, separators=(',', ':')).encode('utf8')
    text += b' ' * (-len(text) % 4)
    data = struct.pack('<4sII', b'glTF', 2, 12 + 8 + len(text) + 8 + len(blob)) + struct.pack('<I4s', len(text), b'JSON') + text + struct.pack('<I4s', len(blob), b'BIN\0') + bytes(blob)
    with open(OUT_GLB, 'wb') as f:
        f.write(data)
    with open(OUT_JS, 'w', newline='') as f:
        f.write('window.__daoCrowns="' + base64.b64encode(data).decode('ascii') + '";')
    print('wrote', OUT_GLB, len(data), 'bytes;', OUT_JS, os.path.getsize(OUT_JS), 'bytes')


def srgb(hexa):
    c = [int(hexa[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]


def old_crown(seed=771):
    """The page's crownGeometry(seed) rebuilt for comparison only: an 80-triangle ball, nudged, lower than wide, with its
    height-graded grey per face and its normals blended 70/30 between the direction from the middle and the face."""
    rng = random.Random(seed)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    height = {}
    for v in bm.verts:
        x, y, z = v.co.x, v.co.z, -v.co.y                      # the page's axes
        broad = .5 * math.sin(x * 3.1 + y * 1.7 + seed * .01) + .3 * math.sin(z * 3.7 - y * 2.4 + seed * .02) + .2 * math.sin((x + z) * 4.2 + y)
        f = 1 + broad * .12 + (rng.random() - .5) * .025
        height[v.index] = y
        v.co = Vector((v.co.x * f, v.co.y * f, v.co.z * f * FLATTEN))
    me = bpy.data.meshes.new('CrownOld')
    bm.to_mesh(me)
    bm.free()
    me.update()
    me.shade_smooth()
    attr = me.color_attributes.new('Color', 'FLOAT_COLOR', 'CORNER')
    normals = []
    for poly in me.polygons:
        n = .94 + rng.random() * .12
        for li in poly.loop_indices:
            vi = me.loops[li].vertex_index
            c = (.55 + .4 * (height[vi] + 1) / 2) * n
            attr.data[li].color = (c, c, c, .5)
            normals.append((me.vertices[vi].co.normalized() * .7 + poly.normal * .3).normalized())
    me.normals_split_custom_set(normals)
    ob = bpy.data.objects.new('CrownOld', me)
    scene.collection.objects.link(ob)
    ob.location = (OLD_X, 0, 0)
    return ob


def leaf_material():
    """Stands in for the page: the object's own colour (the page's instance colour) times the baked grey. Where the
    object's alpha is 1 (an autumn crown) leaves also lean red or yellow by the colour's alpha, as the page does."""
    mat = bpy.data.materials.get('Crown Leaf') or bpy.data.materials.new('Crown Leaf')
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    new, link = nt.nodes.new, nt.links.new
    outn, bsdf, att, own = new('ShaderNodeOutputMaterial'), new('ShaderNodeBsdfPrincipled'), new('ShaderNodeVertexColor'), new('ShaderNodeObjectInfo')
    att.layer_name = 'Color'

    def math_node(kind, a, b):
        node = new('ShaderNodeMath')
        node.operation, node.use_clamp = kind, True
        for socket, value in zip(node.inputs, (a, b)):
            if isinstance(value, (int, float)):
                socket.default_value = value
            else:
                link(value, socket)
        return node.outputs[0]

    def mix_node(kind, factor, a, b):
        node = new('ShaderNodeMix')
        node.data_type, node.blend_type = 'RGBA', kind
        for name, value in (('Factor', factor), ('A', a), ('B', b)):
            if isinstance(value, (int, float)):
                node.inputs[name].default_value = value
            elif isinstance(value, tuple):
                node.inputs[name].default_value = value
            else:
                link(value, node.inputs[name])
        return node.outputs['Result']

    red = math_node('MULTIPLY', math_node('MULTIPLY', math_node('SUBTRACT', att.outputs['Alpha'], .5), 2.0), own.outputs['Alpha'])
    yellow = math_node('MULTIPLY', math_node('MULTIPLY', math_node('SUBTRACT', .5, att.outputs['Alpha']), 2.0), own.outputs['Alpha'])
    colour = mix_node('MULTIPLY', 1.0, own.outputs['Color'], att.outputs['Color'])
    colour = mix_node('MULTIPLY', red, colour, (.74, .41, .46, 1))
    colour = mix_node('MULTIPLY', yellow, colour, (1.18, 1.8, 1.45, 1))
    link(colour, bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = .85
    link(bsdf.outputs['BSDF'], outn.inputs['Surface'])
    return mat


def plain(name, rgb, glow=False):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    outn = nt.nodes.new('ShaderNodeOutputMaterial')
    node = nt.nodes.new('ShaderNodeEmission' if glow else 'ShaderNodeBsdfPrincipled')
    node.inputs['Color' if glow else 'Base Color'].default_value = (*rgb, 1)
    if not glow:
        node.inputs['Roughness'].default_value = 1
    nt.links.new(node.outputs[0], outn.inputs['Surface'])
    return mat


def label(text, x, y, z):
    cu = bpy.data.curves.new('CrownLabel', 'FONT')
    cu.body, cu.size, cu.align_x = text, .17, 'CENTER'
    cu.materials.append(plain('Crown Ink', (.04, .04, .04)))
    ob = bpy.data.objects.new('CrownLabel', cu)
    ob.location = (x, y, z)
    scene.collection.objects.link(ob)
    return ob


def aim(cam, at, target):
    cam.location = at
    cam.rotation_euler = (Vector(target) - Vector(at)).to_track_quat('-Z', 'Y').to_euler()


def preview_rig(crowns, old):
    """A grey room, one warm slanting sun and a cool fill. The old crown and the first new one wear the same autumn colour;
    the other two wear summer and spring. Colours are the page's own (PAL, SEAP.leaf)."""
    leaf = leaf_material()
    floor_z = -1.0
    for ob, hexa in zip([old] + crowns, ('#e0812c', '#e0812c', '#5c9b41', '#9fd46b')):
        ob.data.materials.clear()
        ob.data.materials.append(leaf)
        ob.color = srgb(hexa)[:3] + [1.0 if hexa == '#e0812c' else 0.0]      # alpha 1: an autumn crown, its leaves lean red or yellow
    row = [old] + crowns
    row.append(label('old crownGeometry(771): %d triangles' % len(old.data.polygons), OLD_X, -1.75, floor_z + .01))
    for ob in crowns:
        row.append(label('new %s: %d triangles' % (ob.name, len(ob.data.polygons)), ob.location.x, -1.75, floor_z + .01))
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=120)
    me = bpy.data.meshes.new('CrownFloor')
    bm.to_mesh(me)
    bm.free()
    floor = bpy.data.objects.new('CrownFloor', me)
    floor.location = (0, 0, floor_z)
    scene.collection.objects.link(floor)
    me.materials.append(plain('Crown Grey', (.36, .36, .36)))
    sun = bpy.data.objects.new('CrownSun', bpy.data.lights.new('CrownSun', 'SUN'))
    sun.data.energy, sun.data.color, sun.data.angle = 3.4, (1, .95, .86), math.radians(4)
    sun.rotation_euler = (math.radians(52), 0, math.radians(38))
    scene.collection.objects.link(sun)
    fill = bpy.data.objects.new('CrownFill', bpy.data.lights.new('CrownFill', 'SUN'))
    fill.data.energy, fill.data.color = .5, (.75, .85, 1)
    fill.data.use_shadow = False
    fill.rotation_euler = (math.radians(70), 0, math.radians(-120))
    scene.collection.objects.link(fill)
    cam = bpy.data.objects.new('CrownCamera', bpy.data.cameras.new('CrownCamera'))
    scene.collection.objects.link(cam)
    scene.camera = cam
    world = scene.world or bpy.data.worlds.new('World')
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get('Background')
    if bg:
        bg.inputs['Color'].default_value = (.36, .37, .38, 1)
        bg.inputs['Strength'].default_value = 1.0
    scene.view_settings.view_transform = 'Standard'
    scene.render.resolution_percentage = int(ARGS[ARGS.index('--percent') + 1]) if '--percent' in ARGS else 100
    return dict(row=row, floor=floor, cam=cam, leaf=leaf)


def row_view(rig):
    cam = rig['cam']
    cam.data.sensor_fit, cam.data.lens = 'AUTO', 66
    aim(cam, (0, -21.5, 6.2), (0, -.25, -.12))
    scene.render.resolution_x, scene.render.resolution_y = 2000, 640
    scene.render.use_border = False


def tree_check(rig, crowns, old, folder):
    """Two stand-in trees with the same eighteen crowns in the same places, old on the left and new on the right, seen
    along the page's opening direction: close (20 units), at the opening distance (67 units, cut out at full size) and
    as flat shapes. Sizes, colours and shading per crown follow buildTrees for a tree with crown 2.4 and palette 0."""
    pal = ('#e0812c', '#d56a22', '#ee9f30', '#c4551c', '#f4b63f')
    view = Vector((-.62, -.69, .56)).normalized()                    # HERO_DIR in Blender's axes
    right = Vector((-view.y, view.x, 0)).normalized()                  # to the camera's right
    floor_z, c, made = rig['floor'].location.z, 2.4, []
    bark = plain('Crown Bark', srgb('#54392a')[:3])
    for side, meshes in ((-1, [old.data]), (1, [o.data for o in crowns])):
        rng = random.Random(4)
        base = right * (side * 4.3)
        cen = Vector((base.x, base.y, floor_z + 5.0))
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=.26, radius2=.16, depth=4.6)
        me = bpy.data.meshes.new('CrownTreeTrunk')
        bm.to_mesh(me)
        bm.free()
        me.materials.append(bark)
        trunk = bpy.data.objects.new('CrownTreeTrunk', me)
        trunk.location = (base.x, base.y, floor_z + 2.3)
        scene.collection.objects.link(trunk)
        made.append(trunk)
        for k in range(18):
            z = rng.uniform(-.35, 1)
            a, r = rng.uniform(0, 6.2832), math.sqrt(1 - z * z)
            out = Vector((r * math.cos(a), r * math.sin(a), z * .75)) * c * rng.uniform(.4, 1.0)
            rn = min(1.0, out.length / (c * 1.15))
            nrm = (out.normalized() + Vector((0, 0, .35))).normalized()
            shade = (.5 + .62 * rn) * (.76 + .32 * max(0.0, min(1.0, nrm.z * .5 + .5)))
            s = c * rng.uniform(.3, .46) * 1.15
            ob = bpy.data.objects.new('CrownTreeLeaf', meshes[int(rng.random() * 3) % len(meshes)])
            ob.location = cen + out
            ob.rotation_euler = (0, 0, rng.uniform(0, 6.2832))
            ob.scale = (s * .8 * rng.uniform(.9, 1.1), s * .8 * rng.uniform(.9, 1.1), s * .8 * rng.uniform(.9, 1.1))
            tint, amber = srgb(pal[int(rng.random() * 5)]), srgb('#e0812c')
            if len(meshes) > 1:                                        # as the page does in autumn: the new crowns' own colour is pulled most of the way to amber
                tint = [tint[k] + (amber[k] - tint[k]) * .8 for k in range(3)]
            ob.color = (tint[0] * shade, tint[1] * shade, tint[2] * shade, 1)
            scene.collection.objects.link(ob)
            made.append(ob)
    for ob in rig['row']:
        ob.hide_render = True
    cam, target = rig['cam'], Vector((0, 0, floor_z + 4.4))
    cam.data.sensor_fit, cam.data.angle_y = 'VERTICAL', math.radians(26)
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    aim(cam, target + view * 20, target)
    render(os.path.join(folder, 'crowns-tree-close.png'))
    aim(cam, target + view * 67, target)
    scene.render.use_border, scene.render.use_crop_to_border = True, True
    scene.render.border_min_x, scene.render.border_max_x, scene.render.border_min_y, scene.render.border_max_y = .30, .70, .30, .70
    render(os.path.join(folder, 'crowns-tree-far.png'))
    scene.render.use_border = False
    aim(cam, target + view * 20, target)
    bpy.context.view_layer.material_override = plain('Crown Flat', (.05, .06, .05), glow=True)
    rig['floor'].hide_render = True
    render(os.path.join(folder, 'crowns-tree-flat.png'))
    bpy.context.view_layer.material_override = None
    rig['floor'].hide_render = False
    for ob in rig['row']:
        ob.hide_render = False
    for ob in made:                                                  # kept in the file, out of the way of the row
        ob.hide_render = True
        ob.hide_viewport = True


def render(path):
    for engine in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try:
            scene.render.engine = engine
            break
        except TypeError:
            pass
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)
    print('rendered', scene.render.filepath)


crowns = build()
if EXPORT:
    export(crowns)
old = old_crown()
rig = preview_rig(crowns, old)
if CHECK:
    tree_check(rig, crowns, old, CHECK)
row_view(rig)
if PREVIEW:
    if GREY:
        for ob in [old] + crowns:
            ob.color = (.42, .42, .42, 1)
    render(PREVIEW)
