import bpy, sys, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
cols=[(1,0,0,1),(0,1,0,1),(1,1,0,1),(1,0,1,1),(0,1,1,1),(0.2,0.4,1,1),(1,.5,0,1)]
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
for i,o in enumerate(sorted(objs,key=lambda o:o.name)):
    o.color=cols[i%7]
    m=bpy.data.materials.new('c%d'%i); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); e=nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=cols[i%7]; out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0],out.inputs[0]); o.data.materials.clear(); o.data.materials.append(m)
    bb=[o.matrix_world@mathutils.Vector(c) for c in o.bound_box]
    mn=[min(v[k] for v in bb) for k in range(3)]; mx=[max(v[k] for v in bb) for k in range(3)]
    print(o.name, [round(x,4) for x in mn],[round(x,4) for x in mx], len(o.data.vertices))
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=2; sc.cycles.device='CPU'
sc.render.resolution_x=1200; sc.render.resolution_y=700
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera=cam
cam.data.type='ORTHO'; cam.data.ortho_scale=0.14
for name,loc,rot in [('side',(0,-0.5,0.047),(1.5708,0,0)),('top',(0,0,0.5),(0,0,0))]:
    # blender gltf import: Y-up -> Z-up; glTF z -> blender -y
    cam.location=loc; cam.rotation_euler=rot
    sc.render.filepath=f'/home/claude/ride/'+sys.argv[2]+f'_{name}.png'; bpy.ops.render.render(write_still=True)
