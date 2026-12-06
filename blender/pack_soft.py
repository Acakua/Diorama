"""Wrap Blender's soft-furnishing GLB, or repack only A1d nodes over a previous JS bundle.

    python blender/pack_soft.py source.glb target.js [baseline.js]

With a baseline all non-target primitives, bufferView bytes, node transforms and material
assignments are carried verbatim. Refuse layouts we don't know how to relocate. The source
GLB must match a complete revision's patch (A1d: four pieces; A1e: three) at all three levels.
"""
import base64
import copy
import json
import struct
import sys
from pathlib import Path

TARGET = {name + suffix for name in ('Blanket', 'Curtains', 'Pillow1', 'Pillow2')
          for suffix in ('', '_L1', '_L2')}
PREFIX = 'window.__daoSoft='


def decode(data):
    if data[:4] != b'glTF' or struct.unpack_from('<II', data, 4) != (2, len(data)):
        raise ValueError('not a complete GLB v2')
    length, kind = struct.unpack_from('<I4s', data, 12)
    if kind != b'JSON':
        raise ValueError('missing JSON chunk')
    doc = json.loads(data[20:20 + length])
    binary_length, kind = struct.unpack_from('<I4s', data, 20 + length)
    binary = data[28 + length:]
    if kind != b'BIN\0' or len(binary) != binary_length:
        raise ValueError('missing binary chunk')
    return doc, binary


def encode(doc, binary):
    data = json.dumps(doc, separators=(',', ':')).encode('utf8')
    data += b' ' * (-len(data) % 4)
    binary += b'\0' * (-len(binary) % 4)
    return (struct.pack('<4sIIII', b'glTF', 2, 28 + len(data) + len(binary), len(data), 0x4e4f534a)
            + data + struct.pack('<I4s', len(binary), b'BIN\0') + binary)


def scoped(before, patch):
    (old, ob), (new, nb) = decode(before), decode(patch)
    if len(old['buffers']) != 1 or len(new['buffers']) != 1 or set(old) - {
            'asset', 'scene', 'scenes', 'nodes', 'materials', 'meshes', 'accessors', 'bufferViews', 'buffers'}:
        raise ValueError('unexpected content in static cloth baseline')
    replacements = {n['name']: n for n in new['nodes'] if 'mesh' in n}
    target = set(replacements)
    if target not in (TARGET, {name for name in TARGET if not name.startswith('Pillow2')}):
        raise ValueError('expected the complete 12-node A1d or 9-node A1e patch')
    dst = copy.deepcopy(old)
    dst['bufferViews'], dst['accessors'] = [], []
    blob = bytearray()
    material_slots = {m['name']: i for i, m in enumerate(old['materials'])}
    seen = set()
    for node in dst['nodes']:
        if 'mesh' not in node:
            continue
        name = node['name']
        is_new = name in target
        src, binary = (new, nb) if is_new else (old, ob)
        source_node = replacements[name] if is_new else node
        if is_new:
            seen.add(name)
            for key in ('rotation', 'scale', 'translation', 'matrix'):
                if key in source_node or key in node:
                    a, b = source_node.get(key), node.get(key)
                    if a is None or b is None or len(a) != len(b) or max(abs(x - y) for x, y in zip(a, b)) > .00003:
                        raise ValueError(f'{name}: game pivot changed')
        mesh = copy.deepcopy(src['meshes'][source_node['mesh']])
        for prim in mesh['primitives']:
            if prim.get('mode', 4) != 4 or set(prim) - {'attributes','indices','material','mode'}:
                raise ValueError(f'{name}: not a static triangle primitive')
            prim['material'] = material_slots[src['materials'][prim['material']]['name']]
            # One packed bufferView per original accessor; remove old target bytes rather than append an unused LOD.
            references = [(prim, 'indices'), *((prim['attributes'], k) for k in prim['attributes'])]
            for owner, key in references:
                accessor = copy.deepcopy(src['accessors'][owner[key]])
                if 'sparse' in accessor:
                    raise ValueError('sparse accessors unsupported')
                view = copy.deepcopy(src['bufferViews'][accessor['bufferView']])
                offset = view.get('byteOffset', 0)
                blob.extend(bytes(-len(blob) % 4))
                view['byteOffset'] = len(blob)
                blob.extend(binary[offset:offset + view['byteLength']])
                accessor['bufferView'] = len(dst['bufferViews'])
                dst['bufferViews'].append(view)
                owner[key] = len(dst['accessors'])
                dst['accessors'].append(accessor)
        dst['meshes'][node['mesh']] = mesh
    if seen != target:
        raise ValueError('baseline missing named target nodes')
    dst['buffers'] = [{'byteLength': len(blob)}]
    return encode(dst, bytes(blob))


def main(source, target, baseline=None):
    data = Path(source).read_bytes()
    decode(data)
    if baseline:
        text = Path(baseline).read_text(encoding='ascii').strip()
        if not text.startswith(PREFIX):
            raise ValueError('not a soft bundle')
        data = scoped(base64.b64decode(json.loads(text[len(PREFIX):].rstrip(';'))), data)
    Path(target).write_text(PREFIX + '"' + base64.b64encode(data).decode('ascii') + '";\n', encoding='ascii', newline='')
    return {'glb': len(data), 'js': Path(target).stat().st_size}


if __name__ == '__main__':
    print(main(*sys.argv[1:]))
