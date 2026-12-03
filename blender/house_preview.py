
import math
import os
import bmesh
import bpy
from mathutils import Vector

OUT = r"C:\Users\Admin\Desktop\diorama\blender\out\house"


def house_preview(lod, tier, name, camera_from, target=(0.4, 0.4, 2.2), lens=50, size=(1100, 760), sun=(0.9, 0.0, -0.75), roof_lift=0.0):
    """Render one level of detail at one tier in the scene "House" and return the PNG path."""
    scene = bpy.data.scenes["House"]
    for obj in list(scene.objects):
        if obj.name.startswith("Preview"):
            data = obj.data
            bpy.data.objects.remove(obj, do_unlink=True)
            if isinstance(data, bpy.types.Mesh) and data.users == 0:
                bpy.data.meshes.remove(data)
    for collection in scene.collection.children:
        collection.hide_render = True
    for group in ("body", "roof"):
        source = bpy.data.objects[f"HouseL{lod}.{group}"]
        mesh = source.data.copy()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        layer_from = bm.faces.layers.int["tier_from"]
        layer_to = bm.faces.layers.int["tier_to"]
        doomed = [f for f in bm.faces if not (f[layer_from] <= tier < f[layer_to])]
        bmesh.ops.delete(bm, geom=doomed, context="FACES")
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"Preview.{group}", mesh)
        if group == "roof" and roof_lift:
            obj.location = (0, 1.7 * roof_lift, 4.2 * roof_lift)
            obj.rotation_euler = (0.3 * roof_lift, 0, 0)
        scene.collection.objects.link(obj)
    ground_mesh = bpy.data.meshes.new("PreviewGround")
    ground_mesh.from_pydata([(-14, -14, 0), (14, -14, 0), (14, 14, 0), (-14, 14, 0)], [], [(0, 1, 2, 3)])
    ground_material = bpy.data.materials.get("PreviewGrass") or bpy.data.materials.new("PreviewGrass")
    ground_material.use_nodes = True
    ground_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.16, 0.2, 0.06, 1)
    ground_material.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.95
    ground_mesh.materials.append(ground_material)
    scene.collection.objects.link(bpy.data.objects.new("PreviewGround", ground_mesh))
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
