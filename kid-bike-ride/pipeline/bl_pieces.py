import bpy, bmesh, sys, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
for name in ['model_part0','model_part4','model_part5','model_part1','model_part6']:
    o=bpy.data.objects[name]
    bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
    # connected components
    seen=set(); comps=[]
    for v in bm.verts:
        if v.index in seen: continue
        stack=[v]; seen.add(v.index); idx=[]
        while stack:
            x=stack.pop(); idx.append(x.index)
            for e in x.link_edges:
                w=e.other_vert(x)
                if w.index not in seen: seen.add(w.index); stack.append(w)
        comps.append(idx)
    print('==',name,'components',len(comps))
    big=sorted(comps,key=len,reverse=True)[:25]
    for c in big:
        co=[bm.verts[i].co for i in c]
        mn=[round(min(p[k] for p in co),4) for k in range(3)]; mx=[round(max(p[k] for p in co),4) for k in range(3)]
        print(len(c),mn,mx)
