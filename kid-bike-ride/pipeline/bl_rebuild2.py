import bpy, bmesh, sys, math, mathutils, json
import numpy as np
src, out, ang, pjson = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
O=bpy.data.objects
def fit(pts):  # Kasa circle fit in x/z
    A=np.c_[pts[:,0],pts[:,1],np.ones(len(pts))]; b=-(pts[:,0]**2+pts[:,1]**2)
    a,bb,c=np.linalg.lstsq(A,b,rcond=None)[0]; cx,cz=-a/2,-bb/2; return cx,cz,math.sqrt(max(cx*cx+cz*cz-c,0))
def verts(o): return np.array([[v.co.x,v.co.y,v.co.z] for v in o.data.vertices])
def wheel_center(o, rough):
    V=verts(o); cx,cz=rough
    for _ in range(3):
        r=np.hypot(V[:,0]-cx,V[:,2]-cz); sel=(np.abs(V[:,1])<0.0022)&(r>0.93*np.percentile(r,99.5))
        cx,cz,R=fit(V[sel][:,[0,2]])
    return cx,cz,R
FH=wheel_center(O['model_part0'],(-0.0384,0.0228)); RH=wheel_center(O['model_part6'],(0.03785,0.0225))
print('front',FH,'rear',RH)
# crank: fit the chainring teeth
C=verts(O['model_part4']); cx,cz=0.0025,0.0213
for _ in range(3):
    r=np.hypot(C[:,0]-cx,C[:,2]-cz); band=(C[:,1]>0.0028)&(C[:,1]<0.0047)&(C[:,0]<cx+0.0095)
    rr=r[band]; sel=band&(r>np.percentile(rr,85))&(r<0.0115)
    cx,cz,Rr=fit(C[sel][:,[0,2]])
BB=(cx,cz,Rr); print('bb',BB)
fh=mathutils.Vector((FH[0],0,FH[1])); rh=mathutils.Vector((RH[0],0,RH[1])); bbv=mathutils.Vector((BB[0],0,BB[1]))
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
    bmesh.update_edit_mesh(obj.data)
    if n==0:
        bpy.ops.object.mode_set(mode='OBJECT'); print('split',obj.name,'->',newname,0); return None
    bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    new=[o for o in bpy.context.selected_objects if o!=obj]; print('split',obj.name,'->',newname,n)
    if new: new[0].name=newname; return new[0]
RF=FH[2]; RR=RH[2]
# front wheel keeps only: tyre/rim (|y| within tyre width, r <= tyre), spokes, hub/axle (r small)
def not_front_wheel(c):
    r=d2(c,fh)
    if r>RF*1.01: return True
    if r<0.0032: return False                 # hub, axle, nuts
    if abs(c.y)>0.0031: return True           # fork legs, dropouts, brake bits
    return abs(c.y)>0.0024 and lined(c,fh,HEAD)<0.0042
def not_rear_wheel(c):
    r=d2(c,rh)
    if r>RR*1.01: return True
    if r<0.0045: return False                  # hub, sprocket, nuts
    return abs(c.y)>0.0031
fork=split(O['model_part0'], not_front_wheel, 'fork')
rx=split(O['model_part6'], not_rear_wheel, 'rearx')
chain=split(O['model_part4'], lambda c: c.x>bbv.x+0.0105 or d2(c,bbv)>0.0175 or (0.0072<abs(c.z-bbv.z)<0.0110 and c.x>bbv.x+0.0030), 'chain')
ped2=split(O['model_part5'], lambda c: c.y<-0.0028 and d2(c,bbv)<0.0165 and c.x<bbv.x+0.003 and c.z>bbv.z-0.001 and c.z<0.040, 'ped2')
def symmetry_split(obj, cen, newname, nang=36, rb=0.0005, yb=0.0005, keep_r=0.0045, thresh=0.34):
    V=verts(obj); r=np.hypot(V[:,0]-cen.x,V[:,2]-cen.z); a=np.arctan2(V[:,2]-cen.z,V[:,0]-cen.x)
    ri=(r/rb).astype(int); yi=((V[:,1]+0.02)/yb).astype(int); ai=((a+math.pi)/(2*math.pi)*nang).astype(int)%nang
    occ={}
    for k in range(len(V)): occ.setdefault((ri[k],yi[k]),set()).add(ai[k])
    def frag(c):
        rr=math.hypot(c.x-cen.x,c.z-cen.z)
        if rr<keep_r: return False
        key=(int(rr/rb),int((c.y+0.02)/yb)); n=0
        for dr in (-1,0,1):
            for dy in (-1,0,1): n=max(n,len(occ.get((key[0]+dr,key[1]+dy),())))
        return n<thresh*nang
    return split(obj, frag, newname)
def sector_patch(obj, cen, a0, a1, rin, newname):
    span=a1-a0
    def ang(c): return math.degrees(math.atan2(c.z-cen.z, c.x-cen.x))
    def rad(c): return math.hypot(c.x-cen.x,c.z-cen.z)
    # 0) exact radial cuts through the tyre/rim ring at a0, a1, a1+span
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=obj; obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bm=bmesh.from_edit_mesh(obj.data)
    for a in (a0, a1, a1+span):
        t=math.radians(a); ring=[f for f in bm.faces if rad(f.calc_center_median())>rin-0.0004]
        geom=list(set([v for f in ring for v in f.verts]))+list(set([e for f in ring for e in f.edges]))+ring
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=cen, plane_no=mathutils.Vector((-math.sin(t),0,math.cos(t))))
    bmesh.update_edit_mesh(obj.data); bpy.ops.object.mode_set(mode='OBJECT')
    eps=0.05
    cut=split(obj, lambda c: a0+eps<=ang(c)<a1-eps and rad(c)>rin, newname)
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=obj; obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bm=bmesh.from_edit_mesh(obj.data)
    src=[f for f in bm.faces if a1+eps<=ang(f.calc_center_median())<a1+span-eps and rad(f.calc_center_median())>rin]
    dup=bmesh.ops.duplicate(bm, geom=src)
    vs=[g for g in dup['geom'] if isinstance(g,bmesh.types.BMVert)]
    bmesh.ops.rotate(bm, verts=vs, cent=cen, matrix=mathutils.Matrix.Rotation(math.radians(span),3,'Y'))
    bmesh.update_edit_mesh(obj.data); bpy.ops.object.mode_set(mode='OBJECT'); print('patched',len(src),'faces')
    return cut
fx=sector_patch(O['model_part0'], fh, 50, 80, 0.0158, 'frontfrag')
bars=O['model_part1']; S=mathutils.Vector((-0.0254,0,0.060)); ax=(S-fh).normalized()
R=mathutils.Matrix.Translation(S)@mathutils.Matrix.Rotation(math.radians(ang),4,ax)@mathutils.Matrix.Translation(-S)
bars.data.transform(R)
def join(names,target):
    bpy.ops.object.select_all(action='DESELECT')
    for n in names:
        if n in O: O[n].select_set(True)
    bpy.context.view_layer.objects.active=O[target]; bpy.ops.object.join()
join(['model_part5','fork','rearx','frontfrag','model_part1','model_part2','model_part3'],'model_part5'); O['model_part5'].name='frame'
join(['model_part4','ped2'],'model_part4'); O['model_part4'].name='crank'
O['model_part0'].name='wheel_front'; O['model_part6'].name='wheel_rear'
O['chain'].name='chain'
CHV=np.array([[v.co.x,v.co.y,v.co.z] for v in O['chain'].data.vertices]) if 'chain' in O else None
RWV=np.array([[v.co.x,v.co.y,v.co.z] for v in O['wheel_rear'].data.vertices])
CV=np.array([[v.co.x,v.co.y,v.co.z] for v in O['crank'].data.vertices])
cA=CV[CV[:,1]>0.0075].mean(0); cB=CV[CV[:,1]<-0.0075].mean(0); print('pedal centres',cA,cB)
inbox=lambda c,cc: bool(abs(c.x-cc[0])<0.0043 and abs(c.z-cc[2])<0.0022 and abs(c.y)>0.0026 and c.y*cc[1]>0)
tube=split(O['crank'], lambda c: abs(c.y)<0.0026 and math.hypot(c.x-bbv.x,c.z-bbv.z)>0.0035, 'cranktube')
if tube:
    bpy.ops.object.select_all(action='DESELECT'); O['frame'].select_set(True); tube.select_set(True); bpy.context.view_layer.objects.active=O['frame']; bpy.ops.object.join()
for nm in ['crank','chain']: bpy.data.objects.remove(O[nm])
# chain line + ring/cog sizes for the procedural drivetrain
ring_plane=float(np.median(CV[(np.hypot(CV[:,0]-BB[0],CV[:,2]-BB[1])>0.008)&(np.hypot(CV[:,0]-BB[0],CV[:,2]-BB[1])<0.0108)][:,1]))
ch_y=float(np.median(CHV[:,1])) if CHV is not None else ring_plane
rr=np.hypot(RWV[:,0]-RH[0],RWV[:,2]-RH[1]); cog=RWV[(rr<0.0065)&(np.abs(RWV[:,1]-ch_y)<0.0012)]
cog_r=float(np.percentile(np.hypot(cog[:,0]-RH[0],cog[:,2]-RH[1]),97)) if len(cog) else 0.004
print('ring_plane',ring_plane,'chain_y',ch_y,'cog_r',cog_r,len(cog))
DRIVE={'ring_y':ring_plane,'chain_y':ch_y,'cog_r':cog_r,'ring_r':BB[2]}
ratios={'wheel_front':0.35,'wheel_rear':0.35,'frame':0.6}
for o in list(bpy.context.scene.objects):
    if o.type!='MESH': continue
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    try: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    except Exception: pass
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.00001); bpy.ops.object.mode_set(mode='OBJECT')
    bpy.ops.object.shade_smooth()
    m=o.modifiers.new('dec','DECIMATE'); m.ratio=ratios.get(o.name,0.6); bpy.ops.object.modifier_apply(modifier='dec')
    print('final',o.name,len(o.data.polygons))
# grips: axis + radius per side (PCA on the rubber grip region)
fr=O['frame']; F=np.array([[v.co.x,v.co.y,v.co.z] for v in fr.data.vertices])
grips={}
for nm,sel in [('A',(F[:,1]>0.017)&(F[:,2]>0.078)),('B',(F[:,1]<-0.017)&(F[:,2]>0.078))]:
    G=F[sel]; c=G.mean(0); u,sv,vt=np.linalg.svd(G-c); ax=vt[0]
    d=G-c; perp=d-np.outer(d@ax,ax); rad=float(np.median(np.linalg.norm(perp,axis=1)))
    t=d@ax; grips[nm]={'c':[c[0],c[2],-c[1]],'ax':[ax[0],ax[2],-ax[1]],'r':rad,'len':float(t.max()-t.min())}
    print('grip',nm,grips[nm])
# pivots in glTF coords (x, z, -y)
def ctr(vs): return [sum(v[k] for v in vs)/len(vs) for k in range(3)]
g=lambda p:[p[0],p[2],-p[1]]
json.dump({'front':[FH[0],FH[1],0],'rear':[RH[0],RH[1],0],'bb':[BB[0],BB[1],0],'R_front':FH[2],'R_rear':RH[2],'grips':grips,'drive':DRIVE},open(pjson,'w'),indent=1)
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_image_format='WEBP', export_apply=True)
