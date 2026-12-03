"""Preview renders of the island's underside (scene "Under", built by under.py).

    import runpy
    render = runpy.run_path(r"...\\blender\\under_preview.py")["under_preview"]
    render("side", lod=0, tier=3, camera_from=(-22, 2.5, 26), target=(0, -4, 0))

camera_from and target are in the page's axes (x, y up, z). A green disc stands in for the turf.
"""
import math
import os

import bmesh
import bpy
from mathutils import Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "under")


def to_blender(p):
    return Vector((p[0], -p[2], p[1]))


def under_preview(name, lod=0, tier=3, camera_from=(-32.6, 29.5, 36.3), target=(0, 1, 0), lens=43.9, size=(1280, 720), sun=(0.9, 0.0, -0.6), energy=3.0):
    scene = bpy.data.scenes["Under"]
    for obj in list(scene.objects):
        if obj.name.startswith("Preview"):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if isinstance(data, bpy.types.Mesh) and data.users == 0:
                bpy.data.meshes.remove(data)
    for collection in scene.collection.children:
        collection.hide_render = True
    source = bpy.data.objects[f"Under.L{lod}"]
    mesh = source.data.copy()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    layer = bm.faces.layers.int["tier_from"]
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[layer] > tier], context="FACES")
    bm.to_mesh(mesh)
    bm.free()
    scene.collection.objects.link(bpy.data.objects.new("Preview.under", mesh))

    turf = bpy.data.meshes.new("PreviewTurf")
    ring = [(13.0 * math.cos(i / 96 * math.tau), 13.0 * math.sin(i / 96 * math.tau), 0.02) for i in range(96)]
    turf.from_pydata(ring, [], [tuple(range(96))])
    material = bpy.data.materials.get("PreviewTurf") or bpy.data.materials.new("PreviewTurf")
    material.use_nodes = True
    material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.13, 0.19, 0.045, 1)
    material.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.95
    turf.materials.append(material)
    scene.collection.objects.link(bpy.data.objects.new("PreviewTurf", turf))

    light_data = bpy.data.lights.new("PreviewSun", "SUN")
    light_data.energy = energy
    light_data.color = (1.0, 0.94, 0.86)
    light_data.angle = 0.05
    light = bpy.data.objects.new("PreviewSun", light_data)
    light.rotation_euler = sun
    scene.collection.objects.link(light)
    camera_data = bpy.data.cameras.new("PreviewCamera")
    camera_data.lens = lens
    camera_data.clip_end = 400
    camera = bpy.data.objects.new("PreviewCamera", camera_data)
    camera.location = to_blender(camera_from)
    camera.rotation_euler = (to_blender(target) - to_blender(camera_from)).to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.get("PreviewWorld") or bpy.data.worlds.new("PreviewWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.58, 0.62, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.8
    scene.world = world
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    return scene.render.filepath
