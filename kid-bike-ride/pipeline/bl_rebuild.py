import bpy, bmesh, sys, math, mathutils
src, out, ang = sys.argv[1], sys.argv[2], float(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
O=bpy.data.objects
FH=mathutils.Vector((-0.0384,0,0.0228)); RH=mathutils.Vector((0.03785,0,0.0225)); BB=mathutils.Vector((0.0025,0,0.0213))
HEAD=mathutils.Vector((-0.0280,0,0.0447))
def d2(a,b): return math.hypot(a.x-b.x,a.z-b.z)
def lined(p,a,b):
    ab=mathutils.Vector((b.x-a.x,b.z-a.z)); ap=mathutils.Vector((p.x-a.x,p.z-a.z))
    t=max(-0.5,min(1.5,ap.dot(ab)/ab.length_squared)); q=mathutils.Vector((a.x,a.z))+ab*t
    return (mathutils.Vector((p.x,p.z))-q).length
def split(obj, pred, newname):
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=obj; obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bm=bmesh.from_edit_mesh(obj.data)
    for v in bm.verts: v.select=False
    for e in bm.edges: e.select=False
    n=0
    for f in bm.faces:
        s=pred(f.calc_center_median()); f.select=s; n+=s
    bmesh.update_edit_mesh(obj.data); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    new=[o for o in bpy.context.selected_objects if o!=obj]
    print('split',obj.name,'->',newname,n)
    if new: new[0].name=newname; return new[0]
fork=split(O['model_part0'], lambda c: (abs(c.y)>0.0026 and lined(c,FH,HEAD)<0.0042 and c.z>FH.z-0.002) or d2(c,FH)>0.0236, 'fork')
chain=split(O['model_part4'], lambda c: c.x>BB.x+0.0105 or d2(c,BB)>0.0175, 'chain')
ped2=split(O['model_part5'], lambda c: c.y<-0.0028 and d2(c,BB)<0.0165 and c.x<BB.x+0.003 and c.z>BB.z-0.001 and c.z<0.040, 'ped2')
# straighten bars about steering axis
bars=O['model_part1']; S=mathutils.Vector((-0.0254,0,0.060)); ax=(S-FH).normalized()
R=mathutils.Matrix.Translation(S)@mathutils.Matrix.Rotation(math.radians(ang),4,ax)@mathutils.Matrix.Translation(-S)
bars.data.transform(R)
def join(names,target):
    bpy.ops.object.select_all(action='DESELECT')
    for n in names: O[n].select_set(True)
    bpy.context.view_layer.objects.active=O[target]; bpy.ops.object.join()
join(['model_part5','fork','chain','model_part1','model_part2','model_part3'],'model_part5'); O['model_part5'].name='frame'
join(['model_part4','ped2'],'model_part4'); O['model_part4'].name='crank'
O['model_part0'].name='wheel_front'; O['model_part6'].name='wheel_rear'
for n,c in [('wheel_front',FH),('wheel_rear',RH),('crank',BB)]:
    o=O[n]; o.data.transform(mathutils.Matrix.Translation(-c)); o.location=c
for o in bpy.context.scene.objects:
    if o.type=='MESH': print(o.name,len(o.data.polygons),tuple(round(x,4) for x in o.location))
ratios={'wheel_front':0.35,'wheel_rear':0.35,'frame':0.6,'crank':0.6}
for o in list(bpy.context.scene.objects):
    if o.type!='MESH': continue
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    try: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    except Exception as e: print('noclear',e)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.00001); bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.shade_smooth()
    m=o.modifiers.new('dec','DECIMATE'); m.ratio=ratios.get(o.name,0.6)
    bpy.ops.object.modifier_apply(modifier='dec')
    print('final',o.name,len(o.data.polygons))
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_image_format='WEBP', export_apply=True)
