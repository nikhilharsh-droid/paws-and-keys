# Ride mounts (Dec 28): each ride critter's grown form, turned to the side with a saddle on its back, so the kid can sit on it.
# Two layers per ride: rd_{id} (critter and saddle) and rs_{id} (the saddle alone, drawn over the kid's lap), plus the seat point.
import sys,os,math,json
sys.path.insert(0,'/home/user/paws-and-keys/tools/clay')
import critters as C
import ember   # adds the Ember Caves critters to C.DATA
from eng import *
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
OUTJ=os.environ.get('SEATS','/tmp/seats.json')
SAD=dict(frostfox='#7B5BD6',hippogriff='#C0392B',keyvern='#2F9E44',basaltoise='#F59F00',cloudlamb='#E64980',rockroo='#1C7ED6',
         driftseal='#F76707',mapleowl='#2B8A3E',emberwyrm='#1971C2',sunnyroo='#AE3EC9',geodrake='#E03131')
EL=float(os.environ.get('EL','16'))
FLY=dict(keyvern=1,emberwyrm=1,geodrake=1,mapleowl=1,frostfox=1)
def saddle_at(p,i,ang=0):
    leather=mat('#7A4A21',rough=.6,bump=.4); rug=mat(SAD.get(i,'#E0485A'),bump=.7,noise=24); gold=mat('#FFD766',rough=.4)
    s0=len(bpy.data.objects); up=Vector((0,0,1))
    ball(tuple(p+Vector((0,0,.02))),(.50,.62,.08),rug); ball(tuple(p+Vector((0,0,.10))),(.38,.46,.10),leather)
    ball(tuple(p+Vector((0,-.40,.20))),(.08,.08,.11),leather); ball(tuple(p+Vector((0,.40,.17))),(.30,.07,.09),leather)
    for q in(-1,1): tube([tuple(p+Vector((q*.44,0,.04))),tuple(p+Vector((q*.52,0,-.40)))],[.035,.03],leather); ring(.08,.022,gold,tuple(p+Vector((q*.53,0,-.48))))
    for o in bpy.data.objects[s0:]:
        if o.type=='MESH': o['t']='saddle'
def ride(i, yaw=float(os.environ.get('YAW','52'))):
    reset('pet'); key=i+'-2'; a=C.DATA[key]; k=C.KIND.get(i,'')
    C.build(key)
    if k=='griff':                      # already a four-legged steed, side on: saddle on the horse back
        p=Vector((1.0,.32,1.62)); saddle_at(p,i); yaw=-18
        R=Matrix.Rotation(math.radians(90),4,'Z')
        for o in bpy.data.objects:
            if o.type=='MESH' and o.get('t')=='saddle': o.matrix_world=Matrix.Translation(p)@R@Matrix.Translation(-p)@o.matrix_world
    elif k in('turtle','seal'):         # wide and low: saddle on the middle of the back
        sc=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
        ys=[.15,.3,.45] if k=='seal' else [.2,.35,.5]; best=None
        for y in ys:
            ok,pp,n,_,o,_=sc.ray_cast(dg,Vector((0,y,12)),Vector((0,0,-1)))
            if ok and (best is None or pp.z>best.z): best=pp
        p=best; saddle_at(p,i)
    else:                               # an upright critter: its body becomes the head and chest, with a back, hind legs and tail behind
        c=a['c']; lt=a.get('b') or C.lite(c,.5); dk=C.dark(c,.28); m=mat(c,blobs=[((0,0,.5),(.5,9,.32),.3,lt,.9)])
        bz=.98; L=1.15
        blend([ball((0,1.10,bz),(.66,1.05,.62)),ball((0,.45,bz+.05),(.60,.55,.60))],m,.03,5)
        for q in(-1,1):
            blend([tube([(q*.36,1.72,bz-.05),(q*.40,1.78,.55),(q*.38,1.74,.16)],[.30,.20,.16])],mat(c),.026,4); ball((q*.38,1.70,.10),(.22,.28,.12),mat(dk))
        tube([(0,2.05,bz+.15),(0,2.45,bz+.45),(0,2.60,bz+.85)],[.16,.12,.05],mat(C.dark(c,.12)))
        if FLY.get(i):
            for q in(-1,1): blend([tube([(q*.55,1.0,bz+.45),(q*1.05,1.05,bz+.85),(q*1.30,1.20,bz+1.05)],[.16,.12,.03])],mat(C.lite(c,.3)),.022,3)
        p=Vector((0,1.05,bz+.62)); saddle_at(p,i)
    R=Matrix.Rotation(math.radians(yaw),4,'Z')
    for o in bpy.data.objects:
        if o.type=='MESH': o.matrix_world=R@o.matrix_world
    p=R@p; bpy.context.view_layer.update(); sc=bpy.context.scene
    C.finish(2,True)
    cam=sc.camera; e=math.radians(EL); cz=cam.location.z-30*math.sin(math.radians(5)); cam.location=(cam.location.x,-30*math.cos(e),cz+30*math.sin(e)); cam.rotation_euler=(math.pi/2-e,0,0); cam.data.ortho_scale*=1.06
    uv=world_to_camera_view(sc,cam,p+Vector((0,0,.2)))
    seat_pt=[round(uv.x*120,2),round((1-uv.y)*120,2)]
    layer('rd_'+i,vis=('vis','saddle'))
    layer('rs_'+i,vis=('saddle',),hold=('vis',))
    try: S=json.load(open(OUTJ))
    except Exception: S={}
    S[i]=seat_pt; json.dump(S,open(OUTJ,'w')); print('seat',i,seat_pt,flush=True)
if __name__=='__main__':
    for i in sys.argv[1:]: ride(i)
