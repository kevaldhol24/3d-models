import bpy, bmesh, sys, math, json
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
o=bpy.data.objects['wheel_front']; P=json.load(open('/home/claude/ride/pivots.json'))
cx,cz=P['front'][0],P['front'][1]
bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table()
seen=set(); comps=[]
for v in bm.verts:
    if v.index in seen: continue
    st=[v]; seen.add(v.index); c=[]
    while st:
        x=st.pop(); c.append(x.index)
        for e in x.link_edges:
            w=e.other_vert(x)
            if w.index not in seen: seen.add(w.index); st.append(w)
    comps.append(c)
print('components',len(comps), 'largest',sorted(map(len,comps))[-5:])
hits=[]
for c in comps:
    ang=[math.degrees(math.atan2(bm.verts[i].co.z-cz, bm.verts[i].co.x-cx)) for i in c]
    r=[math.hypot(bm.verts[i].co.x-cx,bm.verts[i].co.z-cz) for i in c]
    if min(ang)>35 and max(ang)<95 and min(r)>0.012: hits.append((len(c),round(min(ang)),round(max(ang)),round(min(r),4),round(max(r),4)))
print('sector comps',len(hits), sorted(hits,reverse=True)[:15], 'verts', sum(h[0] for h in hits))
