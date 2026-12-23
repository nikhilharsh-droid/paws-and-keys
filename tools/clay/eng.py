# Clay renderer for Paws & Keys (free: Blender as a Python module, CPU only). One scene per layer, saved as linear A + tint*B.
import bpy, math, sys, os, numpy as np
from mathutils import Vector
OUT=os.environ.get('CLAYOUT','/tmp/work/look/raw'); SAMPLES=int(os.environ.get('SAMPLES','48')); SCALE=float(os.environ.get('SCALE','1'))
os.makedirs(OUT,exist_ok=True)
class T:                      # a colour that follows the kid's pick: pick*k + white*w
    def __init__(s,k=1,w=0): s.k,s.w=k,w
TINTS=[]
def hexc(h):
    h=h.lstrip('#'); f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
    return tuple(f(int(h[i:i+2],16)/255) for i in (0,2,4))+(1,)
def setc(sock,c):
    if isinstance(c,T): TINTS.append((sock,c.k,c.w)); v=.6*c.k+c.w; sock.default_value=(v,v,v,1)
    else: sock.default_value=hexc(c)
def set_tint(t):
    for s,k,w in TINTS: v=t*k+w; s.default_value=(v,v,v,1)
def light(loc,size,power,col,t):
    d=bpy.data.lights.new('l','AREA'); d.size=size; d.energy=power; d.color=col
    o=bpy.data.objects.new('l',d); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def reset(kind):
    """kind: 'av' 200x244 box, 'pet' 120x120 box, 'gear' 48x48 box"""
    TINTS.clear(); bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=SAMPLES; c.use_denoising=True; c.max_bounces=4; c.use_adaptive_sampling=True
    s.render.film_transparent=True; s.render.use_persistent_data=True
    s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.color_mode='RGBA'
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True
    b=wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=(.80,.88,1,1); b.inputs[1].default_value=.55
    W,H,px,cx,cz,t=dict(av=(200,244,50,0,(242-122)/50,(0,0,2)),pet=(120,120,35,0,(116-60)/35,(0,0,1.4)),gear=(48,48,14,0,0,(0,0,0)),broom=(220,46,50,0,0,(0,0,0)),snitch=(80,44,22,0,0,(0,0,0)))[kind]
    q=dict(av=2.3,pet=3.2,gear=4,broom=3,snitch=4)[kind]*SCALE; s.render.resolution_x=round(W*q); s.render.resolution_y=round(H*q)
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); bpy.context.collection.objects.link(o); d.type='ORTHO'; d.sensor_fit='VERTICAL'; d.ortho_scale=H/px
    e=math.radians(5); o.location=(cx,-30*math.cos(e),cz+30*math.sin(e)); o.rotation_euler=(math.pi/2-e,0,0); s.camera=o
    k=1 if kind in('av','pet') else .9
    light((t[0]-3.5,-5.5,t[2]+4.4),6,430*k,(1,.95,.88),t); light((5,-4,t[2]+.9),6,170*k,(.88,.92,1),t); light((1,5,t[2]+4.4),5,200*k,(1,.95,.9),t)
def mat(col,rough=.95,bump=.3,blobs=(),stripes=None,gloss=False,emit=0,sheen=.25,noise=60):
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links
    p=[n for n in N if n.type=='BSDF_PRINCIPLED'][0]
    if gloss: rough,bump,sheen=.12,0,0; p.inputs['Coat Weight'].default_value=.8; p.inputs['Coat Roughness'].default_value=.1
    p.inputs['Roughness'].default_value=rough; p.inputs['Sheen Weight'].default_value=sheen
    r=N.new('ShaderNodeRGB'); setc(r.outputs[0],col); cur=r.outputs[0]; geo=N.new('ShaderNodeNewGeometry')
    def mix(fac,cur,c):
        mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(fac,mx.inputs['Factor']); L.new(cur,mx.inputs[6])
        r=N.new('ShaderNodeRGB'); setc(r.outputs[0],c); L.new(r.outputs[0],mx.inputs[7]); return mx.outputs[2]
    if stripes:                                          # (axis or 'ANG', count, colour, phase, threshold)
        ax,cnt,sc,ph,th=stripes; sep=N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'],sep.inputs[0])
        if ax=='ANG': at=N.new('ShaderNodeMath'); at.operation='ARCTAN2'; L.new(sep.outputs['X'],at.inputs[0]); L.new(sep.outputs['Y'],at.inputs[1]); v=at.outputs[0]
        else: v=sep.outputs[ax]
        mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; L.new(v,mu.inputs[0]); mu.inputs[1].default_value=cnt; mu.inputs[2].default_value=ph
        si=N.new('ShaderNodeMath'); si.operation='SINE'; L.new(mu.outputs[0],si.inputs[0])
        gt=N.new('ShaderNodeMapRange'); L.new(si.outputs[0],gt.inputs['Value']); gt.inputs['From Min'].default_value=th-.12; gt.inputs['From Max'].default_value=th+.12
        cur=mix(gt.outputs[0],cur,sc)
    for c,rad,soft,bc,st in blobs:                       # colour patches painted by position: centre, radii, softness, colour, strength
        a=N.new('ShaderNodeVectorMath'); a.operation='SUBTRACT'; L.new(geo.outputs['Position'],a.inputs[0]); a.inputs[1].default_value=c
        d=N.new('ShaderNodeVectorMath'); d.operation='DIVIDE'; L.new(a.outputs[0],d.inputs[0]); d.inputs[1].default_value=rad
        n=N.new('ShaderNodeVectorMath'); n.operation='LENGTH'; L.new(d.outputs[0],n.inputs[0])
        mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; L.new(n.outputs['Value'],mr.inputs['Value'])
        mr.inputs['From Min'].default_value=1-soft; mr.inputs['From Max'].default_value=1; mr.inputs['To Min'].default_value=st; mr.inputs['To Max'].default_value=0
        cur=mix(mr.outputs[0],cur,bc)
    L.new(cur,p.inputs['Base Color'])
    if emit: L.new(cur,p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    if bump:
        nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=noise; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02
        L.new(geo.outputs['Position'],nz.inputs['Vector']); L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p.inputs['Normal'])
    return m
# ---------- shapes ----------
def act(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
def link(me):
    o=bpy.data.objects.new('o',me); bpy.context.collection.objects.link(o); return o
def smooth(o,m=None):
    for p in o.data.polygons: p.use_smooth=True
    if m: o.data.materials.append(m)
    return o
def ball(loc,sc,m=None,rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=loc,rotation=rot); o=bpy.context.object
    o.scale=sc if hasattr(sc,'__len__') else (sc,)*3; return smooth(o,m)
def tube(pts,rad,m=None,cyclic=False,sharp=False):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=5; cu.use_fill_caps=True; cu.resolution_u=12
    n=len(pts); sp=cu.splines.new('POLY' if sharp else 'NURBS'); sp.points.add(n-1)
    for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=rad[i] if hasattr(rad,'__len__') else rad
    sp.use_cyclic_u=cyclic
    if not sharp: sp.use_endpoint_u=not cyclic; sp.order_u=min(4,n)
    o=link(cu); act(o); bpy.ops.object.convert(target='MESH'); return smooth(bpy.context.object,m)
def ring(r,rad,m=None,loc=(0,0,0),n=16,a0=0,a1=360,ry=None,tilt=0):
    ry=ry or r; full=(a1-a0)>=360; k=n if full else n+1; P=[]
    for i in range(k):
        a=math.radians(a0+(a1-a0)*i/n); x,y=r*math.cos(a),ry*math.sin(a); P.append((loc[0]+x,loc[1]+y,loc[2]+tilt*y))
    return tube(P,rad,m,cyclic=full)
def vring(r,rad,m=None,loc=(0,0,0),n=20,a0=0,a1=360,rz=None):      # ring facing the camera
    rz=rz or r; full=(a1-a0)>=360; k=n if full else n+1
    return tube([(loc[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)),loc[1],loc[2]+rz*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(k)],rad,m,cyclic=full)
def lathe(prof,m=None,loc=(0,0,0),seg=64,bend=None,sy=1):
    vs=[];fs=[]
    for r,z in prof:
        for i in range(seg): a=2*math.pi*i/seg; vs.append((r*math.cos(a),r*math.sin(a)*sy,z))
    for j in range(len(prof)-1):
        for i in range(seg): k=(i+1)%seg; fs.append((j*seg+i,j*seg+k,(j+1)*seg+k,(j+1)*seg+i))
    fs.append(tuple(range(seg-1,-1,-1))); fs.append(tuple(range((len(prof)-1)*seg,len(prof)*seg)))
    if bend: vs=[bend(v) for v in vs]
    me=bpy.data.meshes.new('l'); me.from_pydata(vs,[],fs); me.update(); o=link(me); o.location=loc; return smooth(o,m)
def plate(poly,depth,m,loc=(0,0,0),rot=(0,0,0),bev=.03):            # flat shape (x,z) with soft edges, facing the camera
    n=len(poly); ar=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n))
    if ar<0: poly=poly[::-1]
    me=bpy.data.meshes.new('s'); me.from_pydata([(x,-depth/2,z) for x,z in poly]+[(x,depth/2,z) for x,z in poly],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[((i+1)%n,i,i+n,(i+1)%n+n) for i in range(n)])
    me.update(); o=link(me); o.location=loc; o.rotation_euler=rot; me.materials.append(m)
    b=o.modifiers.new('b','BEVEL'); b.width=min(bev,depth*.48); b.segments=3; b.limit_method='ANGLE'
    act(o); bpy.ops.object.modifier_apply(modifier='b'); act(o); bpy.ops.object.shade_smooth_by_angle(angle=1.0) if hasattr(bpy.ops.object,'shade_smooth_by_angle') else None
    return o
def star(r,m,loc,rot=(0,0,0),depth=None,inner=.52,n=5): return plate([((r if i%2==0 else r*inner)*math.cos(math.pi/2+i*math.pi/n),(r if i%2==0 else r*inner)*math.sin(math.pi/2+i*math.pi/n)) for i in range(2*n)],depth or r*.5,m,loc,rot,r*.14)
def heart(r,m,loc,rot=(0,0,0),depth=None):
    P=[]
    for i in range(28): t=2*math.pi*i/28; P.append((r*.062*16*math.sin(t)**3,r*.062*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))))
    return plate(P,depth or r*.5,m,loc,rot,r*.18)
def bolt(r,m,loc,rot=(0,0,0),depth=None): return plate([(x*r,z*r) for x,z in((.25,1),(-.6,-.1),(-.05,-.1),(-.35,-1),(.6,.2),(.08,.2))],depth or r*.4,m,loc,rot,r*.08)
def disc(r,m,loc,depth=.08,rot=(0,0,0)): return plate([(r*math.cos(i*math.pi/18),r*math.sin(i*math.pi/18)) for i in range(36)],depth,m,loc,rot,.03)
def rbox(w,h,m,loc,depth=.08,rot=(0,0,0),r=.05):
    P=[]
    for cx,cz,a in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(5): t=math.radians(a+i*22.5); P.append((cx+r*math.cos(t),cz+r*math.sin(t)))
    return plate(P,depth,m,loc,rot,.025)
def flake(r,m,loc,w=None):
    x,y,z=loc
    for a in(30,90,150):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); tube([(x-r*c,y,z-r*s),(x+r*c,y,z+r*s)],w or r*.13,m,sharp=True)
        for sg in(-1,1):
            bx,bz=x+sg*r*.6*c,z+sg*r*.6*s
            for d in(-45,45): q=math.radians(a+d); tube([(bx,y,bz),(bx+sg*r*.34*math.cos(q),y,bz+sg*r*.34*math.sin(q))],(w or r*.13)*.8,m,sharp=True)
def text(ch,size,m,loc,depth=.05):
    cu=bpy.data.curves.new('f','FONT'); cu.body=ch; cu.size=size; cu.extrude=depth; cu.bevel_depth=.02; cu.offset=.02; cu.align_x='CENTER'; cu.align_y='CENTER'
    o=link(cu); o.location=loc; o.rotation_euler=(math.pi/2,0,0); act(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.append(m); return o
def blend(objs,m,vox=.03,smooth_n=8):
    act(objs[0]); [o.select_set(True) for o in objs]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    if smooth_n: s=o.modifiers.new('s','SMOOTH'); s.iterations=smooth_n; s.factor=.5
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    o.data.materials.clear(); return smooth(o,m)
def cut(o,other):
    act(o); b=o.modifiers.new('b','BOOLEAN'); b.object=other; b.operation='DIFFERENCE'; b.solver='EXACT'
    bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(other); return o
def cutbox(o,c,s):
    bpy.ops.mesh.primitive_cube_add(size=2,location=c); q=bpy.context.object; q.scale=s; return cut(o,q)
# ---------- layers ----------
def tag(t):
    for o in bpy.data.objects:
        if o.type=='MESH' and 't' not in o: o['t']=t
def show(vis=('vis',),cast=(),hold=()):
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        t=o.get('t','vis'); o.hide_render=t not in vis+cast+hold; o.visible_camera=t not in cast; o.is_holdout=t in hold
def raw():
    s=bpy.context.scene; p=f'/tmp/_clay{os.getpid()}.exr'; s.render.filepath=p; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load(p,check_existing=False); w,h=im.size; a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h,w,4)[::-1].copy()
def layer(name,vis=('vis',),cast=(),hold=()):
    tag('vis'); show(vis,cast,hold)
    if TINTS:
        set_tint(.02); a=raw(); set_tint(.6); b=raw(); B=(b[...,:3]-a[...,:3])/.58; A=a[...,:3]-.02*B; al=a[...,3]
    else: a=raw(); A,al=a[...,:3],a[...,3]; B=np.zeros((1,1,3),np.float32)
    np.savez_compressed(f'{OUT}/{name}.npz',A=A.astype(np.float16),B=B.astype(np.float16),a=al.astype(np.float16)); print('done',name,flush=True)
def shadow(name,base,cast):
    """soft contact shadow that `cast` drops on `base`, saved as a dark see-through layer"""
    show(base); set_tint(.5); a=raw(); show(base,cast); b=raw()
    la,lb=a[...,:3].sum(2),b[...,:3].sum(2); s=np.where(a[...,3]>.02,1-np.clip(lb/np.maximum(la,1e-4),0,1),0)*a[...,3]; s[s<.03]=0
    np.savez_compressed(f'{OUT}/{name}.npz',A=np.zeros(s.shape+(3,),np.float16),B=np.zeros((1,1,3),np.float16),a=(s*.9).astype(np.float16)); print('done',name,flush=True)
