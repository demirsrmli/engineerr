"""blender -b -t 6 -P tests/render.py -- path/to/builds docs"""
import sys
from pathlib import Path
import json

import bpy
from mathutils import Vector

source, dest = map(Path, sys.argv[sys.argv.index('--')+1:])
dest.mkdir(exist_ok=True)
for model in ('dial', 'swatch', 'helix'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 128
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 5
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'JPEG'
    scene.render.image_settings.quality = 93
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Medium High Contrast'
    world = bpy.data.worlds.new('Softbox')
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (.65,.71,.78,1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .55
    bpy.ops.import_scene.gltf(filepath=str((source/model/(model+'.glb')).resolve()))
    objs = [o for o in scene.objects if o.type == 'MESH']
    info = json.loads((source/model/'report.json').read_text())
    expected = {row['name']:row for row in info['parts']}
    assert set(expected)=={o.name for o in objs}
    for o in objs:
        row = expected[o.name]
        assert len(o.data.polygons)==row['triangles']
        assert max(abs(d*1000-(b-a)) for d,a,b in zip(o.dimensions,row['min_mm'],row['max_mm']))<.01
        o.scale *= 100
        shader = o.active_material.node_tree.nodes.get('Principled BSDF')
        shader.inputs['Roughness'].default_value = .38
        if o.name == 'Collar':
            shader.inputs['Metallic'].default_value = .68
        bevel = o.modifiers.new('Edge highlight','BEVEL')
        bevel.width = .00012
        bevel.segments = 3
        bevel.angle_limit = .65
        bevel.harden_normals = True
    def aim(o, point):
        o.rotation_euler = (Vector(point)-o.location).to_track_quat('-Z','Y').to_euler()
    bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.006))
    mat = bpy.data.materials.new('Paper')
    mat.diffuse_color = (.66,.69,.72,1)
    bpy.context.object.data.materials.append(mat)
    for pos, energy, size in [((-8,-6,16),2650,9),((2,11,13),1500,7),((11,-6,7),800,8)]:
        bpy.ops.object.light_add(type='AREA',location=pos)
        light = bpy.context.object
        light.data.energy = energy
        light.data.shape = 'DISK'
        light.data.size = size
        aim(light,(0,0,1))
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    scene.camera = cam
    cam.data.type = 'ORTHO'
    if model=='dial':
        # Offset in camera space to place two views on one seamless ground.
        shift = Vector((20,12,0)).normalized()
        for obj in objs:
            other = obj.copy()
            scene.collection.objects.link(other)
            other.location += shift*6.35
            other.location.z += {'Housing':0,'Collar':1.95,'Grip':4.1,'Index':5.65}[obj.name]
            obj.location -= shift*6.35

        target, angle, width, res = (0,0,3.2),(12,-20,19),26.6,(1560,816)
    elif model=='swatch':
        target, angle, width, res = (0,0,.21),(8,-17,21),12,(900,660)
    else:
        target, angle, width, res = (0,0,4.5),(8,-18,10),19.5,(900,660)
    cam.location = Vector(target)+Vector(angle)
    aim(cam,target)
    cam.data.ortho_scale = width
    scene.render.resolution_x, scene.render.resolution_y = res
    scene.render.filepath = str((dest/(model+'.jpg')).resolve())
    bpy.ops.render.render(write_still=True)
