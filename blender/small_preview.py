"""Preview renders of the small structures (scene "Small", built by small.py).

    import runpy
    render = runpy.run_path(r"...\\blender\\small_preview.py")["small_preview"]
    render(["mill", "sails"], tier=3, lod=0, name="mill_t3", camera_from=(22, -7, 3.2), target=(18.2, 0, 1.6))

Coordinates are Blender's (x, y, z up); a structure stands at x = its row in small.py (PREVIEW_ROW), facing -y.
"""
import math
import os

import bmesh
import bpy
from mathutils import Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "small")


def small_preview(names, tier, lod, name, camera_from, target, lens=50, size=(1100, 760), sun=(0.95, 0.0, -0.7), ground=0.0, water=None, spin=0.0):
    scene = bpy.data.scenes["Small"]
    for obj in list(scene.objects):
        if obj.name.startswith("Preview"):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if isinstance(data, bpy.types.Mesh) and data.users == 0:
                bpy.data.meshes.remove(data)
    for collection in scene.collection.children:
        collection.hide_render = True
    for part in names:
        source = bpy.data.objects[f"Small.{part}.L{lod}"]
        mesh = source.data.copy()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        layer_from = bm.faces.layers.int["tier_from"]
        layer_to = bm.faces.layers.int["tier_to"]
        doomed = [f for f in bm.faces if not (f[layer_from] <= tier < f[layer_to])]
        bmesh.ops.delete(bm, geom=doomed, context="FACES")
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"Preview.{part}", mesh)
        scene.collection.objects.link(obj)
    planes = [("PreviewGround", ground, (0.16, 0.2, 0.06, 1), 0.95)]
    if water is not None:
        planes.append(("PreviewWater", water, (0.05, 0.2, 0.26, 1), 0.25))
    for plane_name, level, colour, roughness in planes:
        mesh = bpy.data.meshes.new(plane_name)
        mesh.from_pydata([(-20, -20, level), (60, -20, level), (60, 20, level), (-20, 20, level)], [], [(0, 1, 2, 3)])
        material = bpy.data.materials.get(plane_name) or bpy.data.materials.new(plane_name)
        material.use_nodes = True
        material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = colour
        material.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = roughness
        mesh.materials.append(material)
        scene.collection.objects.link(bpy.data.objects.new(plane_name, mesh))
    light_data = bpy.data.lights.new("PreviewSun", "SUN")
    light_data.energy = 2.6
    light_data.color = (1.0, 0.93, 0.82)
    light_data.angle = 0.05
    light = bpy.data.objects.new("PreviewSun", light_data)
    light.rotation_euler = sun
    scene.collection.objects.link(light)
    camera_data = bpy.data.cameras.new("PreviewCamera")
    camera_data.lens = lens
    camera = bpy.data.objects.new("PreviewCamera", camera_data)
    camera.location = camera_from
    direction = Vector(target) - Vector(camera_from)
    camera.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.collection.objects.link(camera)
    scene.camera = camera
    world = bpy.data.worlds.get("PreviewWorld") or bpy.data.worlds.new("PreviewWorld")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.58, 0.62, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.7
    scene.world = world
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "Standard"
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True, scene=scene.name)
    return scene.render.filepath
