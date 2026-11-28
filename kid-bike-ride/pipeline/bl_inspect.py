import bpy, sys, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
keep=sys.argv[2].split(',')
for o in list(bpy.context.scene.objects):
    if o.type=='MESH' and o.name not in keep: bpy.data.objects.remove(o)
cols={'wheel_front':(1,.8,.2,1),'wheel_rear':(1,.3,1,1),'crank':(1,.2,.1,1),'frame':(.3,.8,.3,1)}
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=cols.get(o.name,(1,1,1,1)); out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],out.inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=2; sc.render.resolution_x=900; sc.render.resolution_y=900
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam; cam.data.type='ORTHO'
cx,cz,size=float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
cam.data.ortho_scale=size
cam.location=(cx,-0.5,cz); cam.rotation_euler=(1.5708,0,0); sc.render.filepath=sys.argv[6]+'_side.png'; bpy.ops.render.render(write_still=True)
cam.location=(cx-0.5,0,cz); cam.rotation_euler=(1.5708,0,-1.5708); sc.render.filepath=sys.argv[6]+'_front.png'; bpy.ops.render.render(write_still=True)
