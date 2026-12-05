"""Assemble Tomori's derived model (round C1): the bundled VRM with her farm-witch outfit sewn in.

    python prototypes/c1-tomori/tools/build_tomori.py

Reads   dao-model-1.js .. dao-model-3.js      the bundled VRoid AvatarSample_B (never written to)
        build/outfit.glb                       the outfit, exported from Blender by blender/tomori_outfit.py
        build/atlas.png                        the outfit's texture, painted by tools/paint_atlas.py
Writes  build/tomori.vrm                       the derived VRM 1.0
        dao-tomori-1.js, dao-tomori-2.js       the same file in base64, in the chunks the page's loader takes
        build/tomori-report.json               what changed, in numbers

What is changed in the model, and nothing else:
  * its coat, shorts and shoes are taken out (three primitives of the Body mesh, and their three pictures);
  * the skin that the new clothes always cover is taken out of the skin's triangle list, so it cannot poke through;
  * the outfit's meshes are added, bound to the model's own skeleton, with three MToon materials and one atlas;
  * the springs that moved the coat, the chest and the old short skirt are removed; the new skirt brings six spring chains
    of its own (new bones under the thighs) and the legs get a few more collision spheres for them;
  * the model's own pictures are deflated again without loss (each is checked to decode to the very same pixels).
The licence block (VRMC_vrm.meta), the skeleton, the face, the hair and every expression are byte-for-byte what they were.
"""
import base64
import io
import json
import struct
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parents[1]
BUILD = HERE / "build"
CHUNK = 14_000_000

COMPONENT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
WIDTH = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}
REMOVED_MATERIALS = ("Tops_01_CLOTH", "Bottoms_01_CLOTH", "Shoes_01_CLOTH")
REMOVED_SPRINGS = ("Bust", "TopsUpperArm", "Skirt")
# the skirt's four joints from hip to hem: (stiffness, gravityPower, dragForce, hitRadius)
SKIRT_JOINTS = ((1.00, 0.15, 0.45, 0.020), (0.70, 0.30, 0.45, 0.022), (0.50, 0.42, 0.45, 0.024), (0.38, 0.50, 0.45, 0.024))
# extra leg spheres: (bone, offset in the bone's own space, radius)
SKIRT_COLLIDERS = (("thigh", [0, -0.27, 0], 0.062), ("shin", [0, 0, 0], 0.058), ("shin", [0, -0.13, 0], 0.052), ("shin", [0, -0.26, 0], 0.048))
TINY_PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")


def read_bundled_vrm():
    parts = []
    for index in (1, 2, 3):
        text = (ROOT / f"dao-model-{index}.js").read_text(encoding="ascii")
        parts.append(text[text.index('push("') + 6:text.rindex('")')])
    return base64.b64decode("".join(parts))


def parse_glb(data):
    magic, _version, _length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF":
        raise ValueError("not a GLB")
    json_length = struct.unpack_from("<I", data, 12)[0]
    document = json.loads(data[20:20 + json_length])
    bin_start = 20 + json_length
    bin_length = struct.unpack_from("<I", data, bin_start)[0]
    return document, data[bin_start + 8:bin_start + 8 + bin_length]


def read_accessor(document, binary, index):
    accessor = document["accessors"][index]
    view = document["bufferViews"][accessor["bufferView"]]
    dtype = np.dtype(COMPONENT[accessor["componentType"]])
    width = WIDTH[accessor["type"]]
    start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
    stride = view.get("byteStride") or dtype.itemsize * width
    count = accessor["count"]
    if stride == dtype.itemsize * width:
        values = np.frombuffer(binary, dtype=dtype, count=count * width, offset=start)
    else:
        raw = np.frombuffer(binary, dtype=np.uint8, count=stride * (count - 1) + dtype.itemsize * width, offset=start)
        rows = np.lib.stride_tricks.as_strided(raw, shape=(count, dtype.itemsize * width), strides=(stride, 1))
        values = np.ascontiguousarray(rows).view(dtype)
    return values.reshape(count, width) if width > 1 else values.reshape(count)


def srgb(color):
    """A #rrggbb colour as the linear factors glTF wants."""
    color = color.lstrip("#")
    channels = [int(color[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return [round(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4, 6) for c in channels]


def quaternion_matrix(q):
    x, y, z, w = q
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ])


def matrix_quaternion(m):
    trace = m[0, 0] + m[1, 1] + m[2, 2]
    if trace > 0:
        s = 0.5 / np.sqrt(trace + 1.0)
        return [(m[2, 1] - m[1, 2]) * s, (m[0, 2] - m[2, 0]) * s, (m[1, 0] - m[0, 1]) * s, 0.25 / s]
    i = int(np.argmax([m[0, 0], m[1, 1], m[2, 2]]))
    j, k = (i + 1) % 3, (i + 2) % 3
    s = 2.0 * np.sqrt(max(1e-12, 1.0 + m[i, i] - m[j, j] - m[k, k]))
    q = [0.0, 0.0, 0.0, 0.0]
    q[i] = 0.25 * s
    q[j] = (m[j, i] + m[i, j]) / s
    q[k] = (m[k, i] + m[i, k]) / s
    q[3] = (m[k, j] - m[j, k]) / s
    return q


def world_matrices(document):
    """World matrix of every node of a glTF document."""
    def local(node):
        if "matrix" in node:
            return np.array(node["matrix"], dtype=np.float64).reshape(4, 4).T
        matrix = np.eye(4)
        matrix[:3, :3] = quaternion_matrix(node.get("rotation", [0, 0, 0, 1])) * np.array(node.get("scale", [1, 1, 1]))[None, :]
        matrix[:3, 3] = node.get("translation", [0, 0, 0])
        return matrix
    parent = {child: index for index, node in enumerate(document["nodes"]) for child in node.get("children", [])}
    done = {}

    def world(index):
        if index not in done:
            own = local(document["nodes"][index])
            done[index] = world(parent[index]) @ own if index in parent else own
        return done[index]
    return [world(index) for index in range(len(document["nodes"]))], parent


class Packer:
    """Rebuilds the binary chunk: keeps what is still used from the source, takes new data, renumbers views and accessors."""

    def __init__(self, document, binary):
        self.document = document
        self.source = binary
        self.chunks = []
        self.length = 0
        self.views = []
        self.accessors = []
        self.old_view = {}
        self.old_accessor = {}

    def _append(self, data):
        padding = (-self.length) % 4
        if padding:
            self.chunks.append(b"\0" * padding)
            self.length += padding
        offset = self.length
        self.chunks.append(bytes(data))
        self.length += len(data)
        return offset

    def keep_view(self, index):
        if index not in self.old_view:
            view = dict(self.document["bufferViews"][index])
            start = view.get("byteOffset", 0)
            view["byteOffset"] = self._append(self.source[start:start + view["byteLength"]])
            view["buffer"] = 0
            self.views.append(view)
            self.old_view[index] = len(self.views) - 1
        return self.old_view[index]

    def keep_accessor(self, index):
        if index not in self.old_accessor:
            accessor = dict(self.document["accessors"][index])
            accessor["bufferView"] = self.keep_view(accessor["bufferView"])
            self.accessors.append(accessor)
            self.old_accessor[index] = len(self.accessors) - 1
        return self.old_accessor[index]

    def new_view(self, data, target=None):
        view = {"buffer": 0, "byteOffset": self._append(data), "byteLength": len(data)}
        if target:
            view["target"] = target
        self.views.append(view)
        return len(self.views) - 1

    def new_accessor(self, values, kind, component, target=None, bounds=False, normalized=False):
        values = np.ascontiguousarray(values, dtype=COMPONENT[component])
        accessor = {"bufferView": self.new_view(values.tobytes(), target), "componentType": component, "count": int(values.shape[0]), "type": kind}
        if normalized:
            accessor["normalized"] = True
        if bounds:
            accessor["min"] = [float(v) for v in values.min(axis=0)]
            accessor["max"] = [float(v) for v in values.max(axis=0)]
        self.accessors.append(accessor)
        return len(self.accessors) - 1


def repack_png(original):
    """The same picture, pixel for pixel, deflated harder. Returns the original bytes unless the copy is smaller and identical."""
    if original[:8] != b"\x89PNG\r\n\x1a\n":
        return original
    picture = Image.open(io.BytesIO(original))
    picture.load()
    buffer = io.BytesIO()
    picture.save(buffer, format="PNG", optimize=True)
    packed = buffer.getvalue()
    again = Image.open(io.BytesIO(packed))
    same = again.mode == picture.mode and again.size == picture.size and np.array_equal(np.asarray(again), np.asarray(picture))
    return packed if same and len(packed) < len(original) else original


def covered_skin(positions, triangles):
    """Which skin triangles the outfit hides in every pose (model space: +Y up, +Z her front, metres)."""
    x, y, z = positions[:, 0], positions[:, 1], positions[:, 2]
    near_neck = (np.hypot(x, z + 0.02) < 0.058) & (y > 1.215)
    under_blouse = (y > 0.99) & (y < 1.252) & (np.abs(x) < 0.262) & ~near_neck
    in_boots = y < 0.30
    hidden = under_blouse | in_boots
    return hidden[triangles].all(axis=1)


def outfit_material(name, texture, glow=False, rim=1.0):
    """One of the outfit's MToon materials. rim scales the pale edge light: the hat's wide flat brim is seen edge-on and would go white with it."""
    mtoon = {
        "specVersion": "1.0",
        "transparentWithZWrite": False,
        "renderQueueOffsetNumber": 0,
        "shadeColorFactor": srgb("#b9a9c9"),
        "shadeMultiplyTexture": {"index": texture},
        "shadingShiftFactor": -0.05,
        "shadingToonyFactor": 0.55,
        "giEqualizationFactor": 0.9,
        "matcapFactor": [0, 0, 0],
        "parametricRimColorFactor": [round(v * rim, 6) for v in srgb("#ead9c2")],
        "rimLightingMixFactor": 1,
        "parametricRimFresnelPowerFactor": 4.5,
        "parametricRimLiftFactor": 0.08 if rim >= 0.5 else 0.0,
        "outlineWidthMode": "worldCoordinates",
        "outlineWidthFactor": 0.0013,
        "outlineColorFactor": srgb("#3a2733"),
        "outlineLightingMixFactor": 0,
        "uvAnimationScrollXSpeedFactor": 0,
        "uvAnimationScrollYSpeedFactor": 0,
        "uvAnimationRotationSpeedFactor": 0,
    }
    material = {
        "name": name,
        "pbrMetallicRoughness": {"baseColorTexture": {"index": texture, "texCoord": 0}, "baseColorFactor": [1, 1, 1, 1], "metallicFactor": 0, "roughnessFactor": 0.9},
        "emissiveFactor": [0, 0, 0],
        "alphaMode": "MASK",
        "alphaCutoff": 0.5,
        "doubleSided": True,
        "extensions": {"KHR_materials_unlit": {}, "VRMC_materials_mtoon": mtoon},
    }
    if glow:
        material["emissiveFactor"] = [round(v * 0.45, 6) for v in srgb("#a26cff")]
        material["emissiveTexture"] = {"index": texture, "texCoord": 0}
        mtoon["outlineWidthMode"] = "none"
    return material


def main():
    source_bytes = read_bundled_vrm()
    document, binary = parse_glb(source_bytes)
    outfit, outfit_binary = parse_glb((BUILD / "outfit.glb").read_bytes())
    report = {"source_bytes": len(source_bytes)}
    meta_before = json.dumps(document["extensions"]["VRMC_vrm"]["meta"], sort_keys=True)
    node_index = {node.get("name"): index for index, node in enumerate(document["nodes"])}

    def triangles_of(doc):
        return {mesh["name"]: [doc["accessors"][p["indices"]]["count"] // 3 for p in mesh["primitives"]] for mesh in doc["meshes"]}

    report["triangles_before"] = triangles_of(document)

    # ---- the Body mesh: keep the skin, minus what the clothes cover -------------------------------------------------
    body = next(mesh for mesh in document["meshes"] if mesh["name"].startswith("Body"))
    kept = [p for p in body["primitives"] if not any(tag in document["materials"][p["material"]]["name"] for tag in REMOVED_MATERIALS)]
    report["removed_primitives"] = [document["materials"][p["material"]]["name"] for p in body["primitives"] if p not in kept]
    body["primitives"] = kept
    skin_primitive = next(p for p in kept if "Body_00_SKIN" in document["materials"][p["material"]]["name"])
    positions = read_accessor(document, binary, skin_primitive["attributes"]["POSITION"])
    skin_index_accessor = document["accessors"][skin_primitive["indices"]]
    skin_triangles = read_accessor(document, binary, skin_primitive["indices"]).reshape(-1, 3)
    hidden = covered_skin(positions, skin_triangles)
    trimmed_skin = skin_triangles[~hidden]
    report["skin_triangles"] = {"before": int(len(skin_triangles)), "after": int(len(trimmed_skin))}

    # ---- pictures no longer drawn by any used material become one transparent pixel --------------------------------
    used_materials = {p["material"] for mesh in document["meshes"] for p in mesh["primitives"]}

    def textures_in(value, found):
        if isinstance(value, dict):
            if "index" in value and isinstance(value["index"], int) and set(value) <= {"index", "texCoord", "extensions", "scale", "strength"}:
                found.add(value["index"])
            for item in value.values():
                textures_in(item, found)
        elif isinstance(value, list):
            for item in value:
                textures_in(item, found)
        return found

    used_textures = set()
    for index in used_materials:
        textures_in(document["materials"][index], used_textures)
    used_images = {document["textures"][index]["source"] for index in used_textures}
    used_images.add(document["extensions"]["VRMC_vrm"]["meta"]["thumbnailImage"])
    dropped_images = [index for index in range(len(document["images"])) if index not in used_images]
    report["dropped_images"] = {document["images"][i].get("name", str(i)): document["bufferViews"][document["images"][i]["bufferView"]]["byteLength"] for i in dropped_images}

    # ---- repack ------------------------------------------------------------------------------------------------------
    packer = Packer(document, binary)
    for mesh in document["meshes"]:
        for primitive in mesh["primitives"]:
            primitive["attributes"] = {name: packer.keep_accessor(index) for name, index in primitive["attributes"].items()}
            if primitive is skin_primitive:
                primitive["indices"] = packer.new_accessor(trimmed_skin.reshape(-1), "SCALAR", skin_index_accessor["componentType"], target=34963)
            else:
                primitive["indices"] = packer.keep_accessor(primitive["indices"])
            if "targets" in primitive:
                primitive["targets"] = [{name: packer.keep_accessor(index) for name, index in target.items()} for target in primitive["targets"]]
    body_node_early = next(node for node in document["nodes"] if node.get("mesh") == document["meshes"].index(body))
    skin_inverse_source = document["skins"][body_node_early["skin"]]["inverseBindMatrices"]
    body_joints_plus = list(document["skins"][body_node_early["skin"]]["joints"])
    for skin in document["skins"]:
        if "inverseBindMatrices" in skin:
            skin["inverseBindMatrices"] = packer.keep_accessor(skin["inverseBindMatrices"])
    tiny_view = None
    saved_by_repacking = 0
    for index, image in enumerate(document["images"]):
        if index in dropped_images:
            if tiny_view is None:
                tiny_view = packer.new_view(TINY_PNG)
            image["bufferView"] = tiny_view
            image["mimeType"] = "image/png"
        else:
            view = document["bufferViews"][image["bufferView"]]
            start = view.get("byteOffset", 0)
            original = binary[start:start + view["byteLength"]]
            packed = repack_png(original)
            saved_by_repacking += len(original) - len(packed)
            image["bufferView"] = packer.new_view(packed)

    report["pictures_repacked_losslessly_saved_bytes"] = saved_by_repacking

    # ---- the outfit's picture and materials --------------------------------------------------------------------------
    atlas_bytes = (BUILD / "atlas.png").read_bytes()
    document["images"].append({"name": "C1_OutfitAtlas", "mimeType": "image/png", "bufferView": packer.new_view(atlas_bytes)})
    document["samplers"].append({"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497})
    document["textures"].append({"sampler": len(document["samplers"]) - 1, "source": len(document["images"]) - 1, "name": "C1_OutfitAtlas"})
    atlas_texture = len(document["textures"]) - 1
    document["materials"].append(outfit_material("C1_Outfit", atlas_texture, rim=0.7))
    outfit_material_index = len(document["materials"]) - 1
    document["materials"].append(outfit_material("C1_Hat", atlas_texture, rim=0.12))
    hat_material_index = len(document["materials"]) - 1
    document["materials"].append(outfit_material("C1_Glow", atlas_texture, glow=True, rim=0.3))
    glow_material_index = len(document["materials"]) - 1

    # ---- the outfit's meshes, bound to the Body's skin ---------------------------------------------------------------
    body_node = next(node for node in document["nodes"] if node.get("mesh") == document["meshes"].index(body))
    body_skin = document["skins"][body_node["skin"]]
    # bones the outfit brings with it (the skirt's spring chains) become nodes of the model, each under the bone it hangs from
    outfit_world, outfit_parent = world_matrices(outfit)
    model_world, _model_parent = world_matrices(document)
    brought = [index for index, node in enumerate(outfit["nodes"]) if node.get("name", "").startswith("C1_Skirt_") and "mesh" not in node]
    depth = lambda index: 0 if outfit_parent.get(index) not in brought else 1 + depth(outfit_parent[index])
    new_world = {}
    for index in sorted(brought, key=depth):
        name = outfit["nodes"][index]["name"]
        parent_name = outfit["nodes"][outfit_parent[index]]["name"]
        position = outfit_world[index][:3, 3]
        parent_index = node_index[parent_name]
        parent_world = new_world.get(parent_name, model_world[parent_index] if parent_index < len(model_world) else None)
        local = np.linalg.inv(parent_world) @ np.block([[np.eye(3), position[:, None]], [np.zeros((1, 3)), np.ones((1, 1))]])
        node = {"name": name, "translation": [float(v) for v in local[:3, 3]]}
        rotation = matrix_quaternion(local[:3, :3])
        if abs(rotation[3]) < 0.999999:
            node["rotation"] = [float(v) for v in rotation]
        document["nodes"].append(node)
        node_index[name] = len(document["nodes"]) - 1
        document["nodes"][parent_index].setdefault("children", []).append(node_index[name])
        world = np.eye(4)
        world[:3, 3] = position
        new_world[name] = world
    report["new_bones"] = len(new_world)
    old_inverse = read_accessor(document, binary, skin_inverse_source).reshape(-1, 16)
    added_inverse = []
    for name, world in new_world.items():
        if name.endswith("_end"):
            continue
        inverse = np.eye(4)
        inverse[:3, 3] = -world[:3, 3]
        added_inverse.append(inverse.T.reshape(16))  # glTF matrices are stored column by column
        body_joints_plus.append(node_index[name])
    outfit_skin = {"joints": body_joints_plus, "inverseBindMatrices": packer.new_accessor(np.vstack([old_inverse] + added_inverse), "MAT4", 5126)}
    if "skeleton" in body_skin:
        outfit_skin["skeleton"] = body_skin["skeleton"]
    document["skins"].append(outfit_skin)
    outfit_skin_index = len(document["skins"]) - 1
    joint_slot = {node: slot for slot, node in enumerate(outfit_skin["joints"])}
    outfit_names = [node.get("name") for node in outfit["nodes"]]
    report["outfit"] = {}
    scene_nodes = document["scenes"][document.get("scene", 0)]["nodes"]
    for node in sorted((n for n in outfit["nodes"] if "mesh" in n and n.get("name", "").startswith("C1_")), key=lambda n: n["name"]):
        mesh = outfit["meshes"][node["mesh"]]
        joints_of_skin = outfit["skins"][node["skin"]]["joints"]
        slot_of_joint = np.array([joint_slot.get(node_index.get(outfit_names[j], -1), 0) for j in joints_of_skin], dtype=np.uint16)
        primitives = []
        triangle_count = 0
        for primitive in mesh["primitives"]:
            attributes = primitive["attributes"]
            position = read_accessor(outfit, outfit_binary, attributes["POSITION"]).astype(np.float32)
            normal = read_accessor(outfit, outfit_binary, attributes["NORMAL"]).astype(np.float32)
            uv = read_accessor(outfit, outfit_binary, attributes["TEXCOORD_0"]).astype(np.float32) * 0.5  # into the spring quadrant
            joints = slot_of_joint[read_accessor(outfit, outfit_binary, attributes["JOINTS_0"]).astype(np.int64)]
            weights = read_accessor(outfit, outfit_binary, attributes["WEIGHTS_0"]).astype(np.float32)
            if weights.dtype != np.float32 or outfit["accessors"][attributes["WEIGHTS_0"]]["componentType"] != 5126:
                weights = weights / np.iinfo(COMPONENT[outfit["accessors"][attributes["WEIGHTS_0"]]["componentType"]]).max
            weights = weights / np.maximum(weights.sum(axis=1, keepdims=True), 1e-8)
            joints = np.where(weights > 0, joints, 0).astype(np.uint16)
            indices = read_accessor(outfit, outfit_binary, primitive["indices"]).astype(np.uint32)
            triangle_count += len(indices) // 3
            small = len(position) < 65535
            primitives.append({
                "mode": 4,
                "material": glow_material_index if "Feather" in node["name"] else hat_material_index if "Hat" in node["name"] else outfit_material_index,
                "indices": packer.new_accessor(indices, "SCALAR", 5123 if small else 5125, target=34963),
                "attributes": {
                    "POSITION": packer.new_accessor(position, "VEC3", 5126, target=34962, bounds=True),
                    "NORMAL": packer.new_accessor(normal, "VEC3", 5126, target=34962),
                    "TEXCOORD_0": packer.new_accessor(uv, "VEC2", 5126, target=34962),
                    "JOINTS_0": packer.new_accessor(joints, "VEC4", 5123, target=34962),
                    "WEIGHTS_0": packer.new_accessor(weights, "VEC4", 5126, target=34962),
                },
            })
        document["meshes"].append({"name": node["name"], "primitives": primitives})
        document["nodes"].append({"name": node["name"], "mesh": len(document["meshes"]) - 1, "skin": outfit_skin_index})
        scene_nodes.append(len(document["nodes"]) - 1)
        report["outfit"][node["name"]] = triangle_count

    # ---- springs ------------------------------------------------------------------------------------------------------
    spring_bone = document["extensions"]["VRMC_springBone"]
    springs = spring_bone["springs"]
    report["springs_before"] = len(springs)
    springs[:] = [spring for spring in springs if spring.get("name") not in REMOVED_SPRINGS]
    # the legs, as spheres the skirt cannot enter: the model's own three on each thigh, and more down to the boots
    colliders = spring_bone["colliders"]
    groups = spring_bone["colliderGroups"]
    leg_groups = []
    for side in ("L", "R"):
        thigh, shin = node_index[f"J_Bip_{side}_UpperLeg"], node_index[f"J_Bip_{side}_LowerLeg"]
        own = [index for index, collider in enumerate(colliders) if collider["node"] == thigh]
        for node, offset, radius in SKIRT_COLLIDERS:
            colliders.append({"node": thigh if node == "thigh" else shin, "shape": {"sphere": {"offset": offset, "radius": radius}}})
            own.append(len(colliders) - 1)
        groups.append({"name": f"C1_Leg_{side}", "colliders": own})
        leg_groups.append(len(groups) - 1)
    chains = sorted({name.rsplit("_", 1)[0] for name in new_world})
    for chain in chains:
        joints = []
        for joint, (stiffness, gravity, drag, radius) in zip((1, 2, 3, 4), SKIRT_JOINTS):
            joints.append({"node": node_index[f"{chain}_{joint}"], "hitRadius": radius, "stiffness": stiffness, "gravityPower": gravity,
                           "gravityDir": [0, -1, 0], "dragForce": drag})
        joints.append({"node": node_index[f"{chain}_end"]})
        springs.append({"name": "C1Skirt", "joints": joints, "colliderGroups": leg_groups})
    report["springs_after"] = len(springs)
    report["skirt_chains"] = chains

    document["bufferViews"] = packer.views
    document["accessors"] = packer.accessors
    document["buffers"] = [{"byteLength": packer.length}]
    document["asset"].setdefault("extras", {})["derivedBy"] = (
        "Dao Coi Nuoc (non-commercial fan project): outfit and hat added to VRoid AvatarSample_B; "
        "the licence in VRMC_vrm.meta is the original's and is unchanged."
    )
    if json.dumps(document["extensions"]["VRMC_vrm"]["meta"], sort_keys=True) != meta_before:
        raise RuntimeError("the licence block changed")

    json_bytes = json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    json_bytes += b" " * ((-len(json_bytes)) % 4)
    binary_out = b"".join(packer.chunks)
    binary_out += b"\0" * ((-len(binary_out)) % 4)
    document["buffers"][0]["byteLength"] = len(binary_out)
    json_bytes = json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    json_bytes += b" " * ((-len(json_bytes)) % 4)
    total = 12 + 8 + len(json_bytes) + 8 + len(binary_out)
    glb = b"".join([struct.pack("<4sII", b"glTF", 2, total), struct.pack("<I4s", len(json_bytes), b"JSON"), json_bytes,
                    struct.pack("<I4s", len(binary_out), b"BIN\0"), binary_out])
    (BUILD / "tomori.vrm").write_bytes(glb)

    encoded = base64.b64encode(glb).decode("ascii")
    chunks = [encoded[i:i + CHUNK] for i in range(0, len(encoded), CHUNK)]
    for number, chunk in enumerate(chunks, start=1):
        (ROOT / f"dao-tomori-{number}.js").write_text('(window.__daoM=window.__daoM||[]).push("' + chunk + '");\n', encoding="ascii")
    leftover = [path.name for path in ROOT.glob("dao-tomori-*.js") if path.name not in {f"dao-tomori-{n}.js" for n in range(1, len(chunks) + 1)}]
    if leftover:
        print("WARNING: chunk files from an earlier, larger build are still there and must not be loaded:", leftover)
    report["derived_bytes"] = len(glb)
    report["chunks"] = [f"dao-tomori-{n}.js" for n in range(1, len(chunks) + 1)]
    report["atlas_bytes"] = len(atlas_bytes)
    report["triangles_after"] = triangles_of(document)
    report["triangles_total"] = {
        "before": sum(sum(v) for v in report["triangles_before"].values()),
        "after_all_meshes_in_file": sum(sum(v) for v in report["triangles_after"].values()),
    }
    (BUILD / "tomori-report.json").write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
