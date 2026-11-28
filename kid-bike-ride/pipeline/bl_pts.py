import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
O=bpy.data.objects
def ctr(vs): return tuple(round(sum(v[k] for v in vs)/len(vs),5) for k in range(3)), len(vs)
fr=[O['frame'].matrix_world@v.co for v in O['frame'].data.vertices]
print('gripL(+y)',ctr([v for v in fr if v.y>0.017 and v.z>0.075]))
print('gripR(-y)',ctr([v for v in fr if v.y<-0.017 and v.z>0.075]))
st=[v for v in fr if -0.018<v.x<0.0 and abs(v.y)<0.004 and v.z>0.06]
print('seat top max z', max(v.z for v in st) if st else None)
for xs in [-0.016,-0.012,-0.008,-0.004,0.0,0.004,0.008]:
    s=[v.z for v in fr if abs(v.x-xs)<0.001 and abs(v.y)<0.003 and v.z>0.055]
    print('seat x',xs, round(max(s),4) if s else None)
cr=O['crank']; cv=[v.co for v in cr.data.vertices]
print('pedal +y',ctr([v for v in cv if v.y>0.0075]))
print('pedal -y',ctr([v for v in cv if v.y<-0.0075]))
