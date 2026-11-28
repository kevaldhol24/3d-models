import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
keep=sys.argv[2].split(',')
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and o.name not in keep: bpy.data.objects.remove(o)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.render.resolution_x=900; sc.render.resolution_y=900
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=1.5
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'
cx,cz,size=float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); cam.data.ortho_scale=size
yaw=float(sys.argv[7]) if len(sys.argv)>7 else 0
import math
cam.location=(cx+0.5*math.sin(yaw),-0.5*math.cos(yaw),cz); cam.rotation_euler=(1.5708,0,yaw); sc.render.filepath=sys.argv[6]; bpy.ops.render.render(write_still=True)
