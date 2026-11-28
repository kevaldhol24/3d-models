import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
def bb(vs):
    return [round(min(v[k] for v in vs),4) for k in range(3)],[round(max(v[k] for v in vs),4) for k in range(3)]
p0=[v.co for v in bpy.data.objects['model_part0'].data.vertices]
p6=[v.co for v in bpy.data.objects['model_part6'].data.vertices]
p4=[v.co for v in bpy.data.objects['model_part4'].data.vertices]
# tyre only: |y|<0.0045 and far from center region -> use extreme bbox in x and z of tyre
for nm,p in [('front',p0),('rear',p6)]:
    t=[v for v in p if abs(v.y)<0.003]
    print(nm,'bb',bb(t))
ring=[v for v in p4 if 0.0028<v.y<0.0047 and v.x<0.017]
print('ring',bb(ring))
# crank arm/pedal side
print('p4 y>0.0047',bb([v for v in p4 if v.y>0.0047]))
print('p4 y<0.0028',bb([v for v in p4 if v.y<0.0028]) if [v for v in p4 if v.y<0.0028] else None)
p5=[v.co for v in bpy.data.objects['model_part5'].data.vertices]
pd=[v for v in p5 if v.y<-0.0028 and v.x<0.008 and 0.026<v.z<0.042]
print('frame pedal box',bb(pd),len(pd))
p1=[v.co for v in bpy.data.objects['model_part1'].data.vertices]
print('bars',bb(p1))
low=[v for v in p1 if v.z<0.062]; print('bars low',bb(low))
