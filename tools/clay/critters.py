# Soft clay critters: one still picture for each critter and form. The look comes from the same attributes the game uses
# (critters.json, made from src/critters.js) plus a KIND that gives each one its own animal or plant parts.
import sys,os,json,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng import *
from mathutils import Vector
DATA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'critters.json')))
KIND=dict(mossbun='bunny',puddlepip='jelly',sproutle='sprout',honeybuzz='bee',pebblit='rock',thistlehog='quills',clovercub='bear',dandefluff='puff',sunnyroo='roo',twiglet='twig',glowmoth='moth',mapleowl='owl',rockroo='roo',snowpuff='bear',emberkit='fox',frostfox='fox',bubblefin='fish',coralcrab='crab',driftseal='seal',squiddle='squid',pearlwhirl='fish',tidetoad='frog',cloudlamb='lamb',breezebat='bat',starfawn='deer',nimbuscat='cat',qwertle='turtle',keyvern='dragon',sandsnip='fox',cactoo='cactus',dunebug='beetle',sunscale='lizard',mirajay='bird',blazewing='bird',gemmouse='mouse',glowbit='worm',shardpaw='bear',lanternfin='fish',opalowl='owl',geodrake='dragon',capling='shroom',snailette='snail',puffshroom='shroom',fernfrog='frog',mossmole='mole',grandcap='shroom',ladybop='beetle',acornip='squirrel',ottertot='otter',humplet='camel',kitepup='pup',quartzling='crystal',pygmypuff='puff',bowtruckle='twig',niffler='snout',mandrake='root',kneazle='cat',fwooper='bird',pixie='pixie',hippogriff='griff',flurrypup='pup',icicub='bear',mittenmouse='mitten',sledhog='quills',auroraowl='owl',glaciursa='bear',jinglefawn='deer')
INK='#17131C'
def mixc(a,b,t): A,B=[[int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)] for h in(a,b)]; return '#%02X%02X%02X'%tuple(round(x+(y-x)*t) for x,y in zip(A,B))
dark=lambda c,t=.3: mixc(c,'#1E1636',t)
lite=lambda c,t=.4: mixc(c,'#FFFFFF',t)
#            eye z, top z, bottom, belly (z, half width, half height), half width at ear height
SH=dict(round=(1.45,2.27,.14,(.85,.62,.52)),pear=(1.66,2.38,.2,(.80,.66,.56)),tall=(1.86,2.58,.15,(.82,.50,.56)),long=(1.08,1.74,.14,(.45,.74,.34)),blob=(1.62,2.36,.3,(.95,.56,.38)))
BODY=None
def surf(x,z):
    ok,p,n,_=BODY.ray_cast(Vector((x,-6,z)),Vector((0,1,0)))
    return (p,n) if ok else (Vector((x,0,z)),Vector((0,-1,0)))
def face(n): return (-math.asin(max(-1,min(1,n.z))),0,math.atan2(n.x,-n.y))
def on(fn,x,z,out=.0): p,n=surf(x,z); return fn(tuple(p+n*out),face(n))
def eye(q,x,z,kind,iris,s=1,p=None):
    if p is None: p,n=surf(q*x,z); yaw=math.atan2(n.x,-n.y)*.8
    else: yaw=q*.12
    R=lambda dx,dy,dz:(p[0]+dx*math.cos(yaw)-dy*math.sin(yaw),p[1]+dx*math.sin(yaw)+dy*math.cos(yaw),p[2]+dz)
    dk=mat(INK,gloss=True)
    if kind=='sleepy':
        tube([R(-.2*s,-.03,.0),R(-.1*s,-.05,-.075*s),R(.1*s,-.05,-.075*s),R(.2*s,-.03,.0)],[.02,.034,.034,.02],mat(INK)); return
    w=mat('#FFFFFF',emit=.6,bump=0,sheen=0); big=1.14 if kind=='sparkle' else 1; s*=big; r=(0,0,yaw)
    ball(R(0,.0,0),(.185*s,.09*s,.22*s),dk,r); ball(R(0,-.045*s,-.055*s),(.13*s,.055*s,.14*s),mat(iris,gloss=True),r); ball(R(0,-.075*s,-.03*s),(.08*s,.035*s,.095*s),dk,r)
    ball(R(-.055*s,-.105*s,.08*s),(.058*s,.02*s,.064*s),w,r); ball(R(.06*s,-.1*s,-.11*s),(.028*s,.012*s,.03*s),w,r)
    if kind=='sparkle': ball(R(.075*s,-.105*s,.05*s),(.02*s,.012*s,.022*s),w,r); star(.05*s,w,R(-.06*s,-.12*s,-.1*s),(0,0,yaw),.012)
def mouth(k,z,w=.13):
    c=mat('#3A1D26'); P=lambda x,dz,o=.012:tuple(surf(x,z+dz)[0]+Vector((0,-o,0)))
    if k=='o': p,n=surf(0,z-.04); ball(p,(.085,.05,.11),mat('#7A2440',gloss=True),face(n)); ball(p+Vector((0,-.035,-.045)),(.055,.03,.045),mat('#FF8FA8')); return
    if k in('w','cat'):
        for q in(-1,1): tube([P(0,.02),P(q*.05,-.075),P(q*.13,-.075),P(q*.18,.0)],[.018,.024,.022,.012],c)
        return
    tube([P(-w*1.25,.02),P(-w*.7,-.075),P(w*.7,-.075),P(w*1.25,.02)],[.012,.024,.024,.012],c)
    if k=='fang':
        for x in(-.075,.075): p=Vector(P(x,-.045,.02)); tube([p,p+Vector((0,-.015,-.09))],[.034,.006],mat('#FFFFFF',gloss=True))
def beak(z,c='#FFA629',s=1,hook=0):
    p,_=surf(0,z); y=p.y; blend([tube([(0,y+.08,z+.02),(0,y-.13*s,z-.03),(0,y-(.17+.04*hook)*s,z-(.13+.09*hook)*s)],[.16*s,.12*s,.02])],mat(c,rough=.6),.016,2)
def snoot(z,c,s=1): p,_=surf(0,z); ball((0,p.y-.02,z),(.1*s,.075*s,.075*s),mat(c,gloss=True))
def whisk(z,c='#4A4A5A'):
    for q in(-1,1):
        for d in(-1,1): a=surf(q*.36,z+d*.04)[0]; tube([tuple(a),(q*(abs(a.x)+.46),a.y+.12,z+d*.13)],[.017,.006],mat(c))
def ear(q,pts,rad,m,inner=None,flat=.55):
    e=blend([tube([(q*x,y,z) for x,y,z in pts],rad)],m,.024,4); e.scale=(1,flat,1)
    if inner: i=tube([(q*x,y-.17*flat/.55,z) for x,y,z in inner[0]],inner[1],inner[2]); i.scale=(1,.6,1); i.location=(0,-.04,0)
def leaf(a,L,w,m,base,fold=.0,vein=None):          # a pointed leaf growing from `base` at angle a (degrees from up, + is right)
    t=math.radians(a); d=Vector((math.sin(t),0,math.cos(t))); s=Vector((d.z,0,-d.x)); b=Vector(base); P=[]
    o=blend([tube([b,b+d*L*.35+Vector((0,-.03,0)),b+d*L*.7+Vector((0,-.05,0)),b+d*L],[.05,w,w*.85,.01])],m,.02,3); o.scale=(1,.4,1); o.location=(0,b.y*.6,0)
    if vein: tube([b+Vector((0,-w*.42,0)),b+d*L*.5+Vector((0,-w*.42-.02,0)),b+d*L*.85+Vector((0,-w*.3,0))],[.022,.018,.006],vein)
def crystal(p,h,r,m,lean=(0,0,0)):
    o=lathe([(r*.75,0),(r,h*.25),(r*.9,h*.7),(.01,h)],m,p,seg=6); o.rotation_euler=lean
    for f in o.data.polygons: f.use_smooth=False
    b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=2; return o
def crown(z,s=1,y=-.02):
    gold=mat('#FFD043',rough=.45); n=5;N=n*8;r=.40*s;V=[]
    for ro,zz in((r,0),(r*1.14,1)):
        for i in range(N): t=2*math.pi*i/N-math.pi/2; f=abs(((i/8)%1)-.5)*2; V.append((ro*math.cos(t),y+ro*math.sin(t),z+(.14+.3*f if zz else 0)*s))
    me=bpy.data.meshes.new('c'); me.from_pydata(V,[],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]); o=link(me); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.05; me.materials.append(gold); ring(r,.055*s,gold,(0,y,z+.02))
    for i in range(n): t=2*math.pi*i/n-math.pi/2; ball((r*1.14*math.cos(t),y+r*1.14*math.sin(t),z+.46*s),.055*s,mat('#FFE58A',rough=.4))
    ball((0,y-r-.05,z+.1*s),(.07*s,.05,.07*s),mat('#FF5D8F',gloss=True))
def gem(z,c,s=1):
    p,n=surf(0,z); f=face(n); m=mat(c,rough=.18,bump=0,sheen=.0,emit=.12); r=.15*s
    o=plate([(0,r*1.25),(r,0),(0,-r*1.25),(-r,0)],.10,m,tuple(p+n*.02),f,.04); ring_=plate([(0,r*1.55),(r*1.28,0),(0,-r*1.55),(-r*1.28,0)],.05,mat('#FFD766',rough=.4),tuple(p),f,.02)
def feathers(q,c,big,z,x=.7,tips=None,n=3):
    for i in range(n+big):
        a=math.radians((58 if not big else 66)-i*(28 if big else 27)); L=(1.02 if big else .86)-.13*i; c1=tips if tips and i%2 else c
        blend([tube([(q*x,.38+.03*i,z-.1*i),(q*(x+L*.55*math.cos(a)),.42+.03*i,z-.1*i+L*.6*math.sin(a)),(q*(x+L*math.cos(a)),.42+.03*i,z-.1*i+L*math.sin(a))],[.13,.2,.05])],mat(c1),.025,2)
def batwing(q,z,web,rib,x=.6,k=1):
    r=Vector((q*x,.4,z)); T_=[Vector((q*1.6*k,.5,z+.72*k)),Vector((q*1.72*k,.5,z+.12)),Vector((q*1.42*k,.45,z-.38))]; out=[]
    for i in range(3):
        out.append(T_[i])
        if i<2: out.append((T_[i]+T_[i+1])/2*.84+r*.16)
    vs=[r+Vector((0,0,.05))]+out; me=bpy.data.meshes.new('w'); me.from_pydata([tuple(v) for v in vs],[],[(0,i,i+1) for i in range(1,len(vs)-1)]); w=link(me); me.materials.append(web); s=w.modifiers.new('s','SOLIDIFY'); s.thickness=.06
    for t in T_: tube([r,(r+t)/2+Vector((0,0,.10)),t],[.10,.075,.03],rib)
def bugwing(q,z,c,x=.62):
    m=mat(c,rough=.3,bump=.05,emit=.10); v=mat(mixc(c,'#8FA6D8',.35))
    for a,L,w in((35,1.05,.34),(-22,.78,.27)):
        t=math.radians(a); d=Vector((q*math.cos(t),.05,math.sin(t))); b=Vector((q*x,.42,z)); o=ball(tuple(b+d*L*.55),(L*.56,.05,w),m,(0,-q*t,0))
        tube([b,b+d*L*.5+Vector((0,-.07,0)),b+d*L*.9+Vector((0,-.05,0))],[.02,.016,.006],v)
def digger(key):     # a plump treasure digger: long bendy snout, shovel paws, a pouch of coins
    global BODY
    a=DATA[key]; st=int(key[-1]); c=a['c']; c1=lite(c,.10); lt=a['b']; pk=mat('#F2A7B5'); gold=mat('#FFC933',rough=.28,bump=0); gd=mat('#E0A012',rough=.35,bump=0)
    B=[((0,-1,.82),(.60,.85,.60),.18,lt,1)]+[((q*.36,-.9,1.80),(.33,.6,.33),.45,lite(c,.30),.9) for q in(-1,1)]+[((q*.66,-.75,1.52),(.17,.5,.11),1,'#FF6B7E',.45) for q in(-1,1)]
    fm=mat(c1,blobs=B,bump=.75); m=mat(c1,bump=.6)
    BODY=blend([ball((0,.05,.86),(.98,.86,.80)),ball((0,-.03,1.68),(.76,.70,.66))],fm,.028,8); bpy.context.view_layer.update()
    # little ears low on the sides, a tuft, a stubby tail
    for q in(-1,1): ball((q*.62,.08,2.12),(.17,.10,.17),m); ball((q*.62,.0,2.12),(.10,.05,.10),pk)
    if not a.get('crown'): blend([tube([(x*.5,-.05,2.22),(x,-.08,2.42),(x*1.9+.05,-.03,2.56+.05*(x==0))],[.10,.09,.012]) for x in(-.12,0,.12)],m,.02,2)
    blend([tube([(.7,.45,.45),(1.15,.45,.40),(1.42,.40,.72)],[.22,.18,.05])],m,.026,4)
    # snout: long, bending to one side, with a soft pink tip
    blend([tube([(0,-.42,1.58),(-.04,-.80,1.52),(-.24,-1.08,1.40),(-.56,-1.16,1.22),(-.84,-1.10,1.18)],[.34,.27,.21,.165,.13])],mat(lite(c,.22),bump=.4),.022,5)
    ball((-.90,-1.10,1.19),(.15,.14,.14),pk); [ball((-.98,-1.22,1.19+d),(.028,.02,.035),mat('#8C3F52')) for d in(-.04,.045)]
    p=[(.10,-.70,1.26),(.24,-.72,1.20),(.40,-.66,1.27)]; tube([tuple(surf(x,z)[0]+Vector((0,-.015,0))) for x,_,z in p],[.014,.026,.014],mat('#1A1420'))
    # big shovel paws
    cl=mat('#FFF3DC',rough=.45)
    for q in(-1,1):
        blend([tube([(q*.74,-.15,1.10),(q*1.06,-.36,1.02),(q*1.20,-.46,1.20)],[.20,.17,.18])],m,.026,3); blend([ball((q*1.24,-.50,1.36),(.27,.14,.25))],pk,.022,3)
        for j,t in enumerate((-.21,-.07,.07,.21)): tube([(q*1.24+t,-.56,1.50-abs(t)*.25),(q*1.24+t*1.35,-.62,1.70-abs(t)*.4)],[.072,.02],cl)
        blend([ball((q*.42,-.45,.14),(.30,.40,.16))],pk,.025,3)
    # pouch full of coins
    def coin(x,y,z,r,tl=0): disc(r,gold,(x,y,z),.09,(tl,0,0)); ring_=vring(r*.72,.018,gd,(x,y-.055,z))
    n=(2,3,4)[st]; [coin((j-(n-1)/2)*.24,-.86-.02*(j%2),1.00+.05*(j%2),.17,-.15) for j in range(n)]
    pch=mat(lite(c,.38),bump=.5); o=blend([ball((0,-.68,.68),(.52,.30,.32))],pch,.024,4)
    tube([(x,-.93+.55*x*x,.92-.10*(1-(x/.5)**2)) for x in(-.48,-.3,0,.3,.48)],[.035,.05,.055,.05,.035],mat(lite(c,.55)))
    if a.get('pat')=='spots': [coin(x,y,z,.12) for x,y,z in((-1.05,-.30,.13),(1.02,-.34,.13))]
    if st==2: coin(-1.02,-.30,.13,.15); coin(1.0,-.34,.13,.17); coin(1.22,-.20,.12,.12)
    for q in(-1,1): eye(q,.36,1.84,a.get('eyes','open'),'#C98A1E',.95)
    if a.get('crown'): crown(2.20,.92,-.10)
    if a.get('gem') and st==2: gem(2.10,a['gem'],.8)
    finish(st,True)
def keyturtle(key):  # turned a little to the side, so the shell shows its keyboard
    global BODY
    a=DATA[key]; st=int(key[-1]); c=a['c']; m=mat(c); dk=mat(dark(c,.25)); lt=a['b']
    C=Vector((1.02,.45,1.12)); R=Vector((1.26,.88,1.12)); shell=mat(dark(c,.48),rough=.7); rim=mat('#F2DE9B')
    sh=blend([ball(tuple(C),tuple(R))],shell,.03,3); cutbox(sh,(1.02,.45,-.42),(3,3,1.0)); ring(R.x*.98,.12,rim,(C.x,C.y,.62),ry=R.y*.99,n=30)
    blend([ball((1.0,.42,.60),(1.08,.72,.34))],mat(lt),.028,3)
    for x,y in((.28,-.12),(.70,.30),(1.62,-.12),(1.96,.40)): blend([ball((x,y,.30),(.27,.30,.32)),ball((x-.02,y-.12,.12),(.29,.30,.13))],m,.025,4)
    blend([tube([(2.1,.45,.55),(2.42,.42,.48),(2.58,.40,.62)],[.15,.10,.02])],m,.022,3)
    BODY=blend([ball((-.10,-.22,1.42),(.70,.66,.62)),ball((-.10,-.50,1.24),(.46,.42,.32)),tube([(.42,.1,.72),(.10,.0,.95),(-.05,-.1,1.25)],[.36,.34,.36])],mat(c,blobs=[((-.10+q*.52,-.8,1.20),(.17,.55,.11),1,'#FF6B7E',.5) for q in(-1,1)]+[((-.10,-1.0,1.10),(.40,.6,.20),.3,lt,.8)]),.028,6); bpy.context.view_layer.update()
    caps=['#FFFFFF','#FFFFFF','#FFFFFF'] if st==0 else ['#FFFFFF','#FFE9A8','#CFE8FF'] if st==1 else ['#FFD3E0','#FFE9A8','#CFE8FF','#D9F5D0']; cm=[mat(q,rough=.5) for q in caps]; side=mat('#C9D3E6'); ink=mat('#22305A'); k=0
    for z,row in((1.86,'QWE'),(1.45,'RTY'),(1.03,'ASDF')):
        for j,ch in enumerate(row):
            x=C.x+.16+(j-(len(row)-1)/2)*.43+(.12 if z<1.2 else .20 if z<1.6 else 0); dx,dz=(x-C.x)/R.x,(z-C.z)/R.z; v=1-dx*dx-dz*dz
            if v<.05: continue
            y=C.y-R.y*math.sqrt(v); n=Vector((dx/R.x,-math.sqrt(v)/R.y,dz/R.z)).normalized(); f=face(n); P=Vector((x,y,z))
            rbox(.40,.38,side,tuple(P+n*.02),.14,f,.09); rbox(.33,.31,cm[k%len(cm)],tuple(P+n*.12),.10,f,.08); cu=bpy.data.curves.new('f','FONT'); cu.body=ch; cu.size=.27; cu.extrude=.02; cu.offset=.004; cu.align_x='CENTER'; cu.align_y='CENTER'; o=link(cu); o.location=tuple(P+n*.165); o.rotation_euler=(math.pi/2+f[0],0,f[2]); act(o); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.append(ink); k+=1
    HX=-.10; ek=a.get('eyes','open')
    for q in(-1,1): p,_=surf(HX+q*.33,1.50); eye(q,0,0,ek,'#7A4A1E',.95,p)
    c_=mat('#23402C'); P=lambda x,dz:tuple(surf(HX+x,1.16+dz)[0]+Vector((0,-.012,0))); tube([P(-.18,.03),P(-.10,-.06),P(.10,-.06),P(.18,.03)],[.013,.025,.025,.013],c_)
    for q in(-1,1): ball(tuple(surf(HX+q*.07,1.33)[0]),(.022,.02,.022),c_)
    if a.get('gem'):
        p,n=surf(HX,1.86); f=face(n); r_=.13; plate([(0,r_*1.55),(r_*1.28,0),(0,-r_*1.55),(-r_*1.28,0)],.05,mat('#FFD766',rough=.4),tuple(p),f,.02); plate([(0,r_*1.2),(r_,0),(0,-r_*1.2),(-r_,0)],.10,mat(a['gem'],rough=.18,bump=0,sheen=0,emit=.12),tuple(p+n*.02),f,.04)
    if a.get('crown'):
        old=set(bpy.data.objects); crown(1.95,.86,-.16)
        for o in set(bpy.data.objects)-old: o.location.x+=HX
    finish(st,True)
def quad(key):       # the two that stand on four legs, turned to the side with the face to us
    global BODY
    a=DATA[key]; i,f=key.rsplit('-',1); st=int(f); g=KIND[i]=='griff'; c=a['c']; lt=a.get('b'); pc=a.get('pc') or dark(c)
    bl=lambda x,z:[((q*x,-.8,z),(.17,.55,.11),1,'#FF6B7E',.5) for q in(-1,1)]; ek=a.get('eyes','open')
    if g:
        hc=mixc(c,'#7A5A48',.55); hm=mat(hc); hd=mat(dark(hc,.45)); fm=mat(c,blobs=[((q*.36,-.9,2.02),(.40,.7,.38),.35,'#FFFFFF',.85) for q in(-1,1)]+bl(.56,1.78)); w=lt
        # horse: barrel, back legs with hooves, long hair tail
        blend([ball((.95,.32,1.12),(.78,.50,.52)),ball((1.42,.32,1.10),(.52,.48,.56)),ball((.35,.2,1.15),(.5,.45,.5))],hm,.028,6)
        for x,y in((1.18,.02),(1.66,.42)):
            blend([tube([(x,y+.12,.95),(x+.10,y,.60),(x+.02,y-.02,.18)],[.27,.18,.14]),ball((x,y+.12,.98),(.30,.28,.34))],hm,.026,4); lathe([(.19,0),(.20,.03),(.15,.24),(.02,.25)],hd,(x+.02,y-.04,.0))
        for d,cc in((0,hd),(.10,mat(dark(hc,.3))),(-.10,hd)): blend([tube([(1.78,.42,1.36),(2.15,.42+d,1.42+d),(2.38+d,.40,1.0),(2.30+d*1.5,.38,.42)],[.10,.15,.17,.02])],cc,.024,3)
        # eagle: feathered chest and head, orange front legs with talons
        blend([ball((.06,-.02,1.18),(.58,.52,.60)),ball((.02,-.12,1.55),(.46,.44,.4))],mat(c,blobs=[((.02,-.6,1.15),(.36,.6,.48),.25,'#FFFFFF',.9)]),.028,5)
        for z,n,cc in((1.40,4,lite(c,.35)),(1.20,3,lite(c,.65)),(1.02,2,'#FFFFFF')):
            for j in range(n): xx=(j-(n-1)/2)*.21; blend([tube([(xx*.9+.03,-.50+abs(xx)*.18,z+.12),(xx+.03,-.60+abs(xx)*.2,z-.02),(xx*1.05+.03,-.58+abs(xx)*.2,z-.17)],[.09,.11,.02]),ball((xx*.9+.03,-.50+abs(xx)*.18,z+.12),(.10,.09,.10))],mat(cc),.018,2)
        og=mat('#FFB02E')
        for x,y in((-.26,-.10),(.34,-.22)):
            blend([ball((x,y+.08,.92),(.25,.25,.27)),tube([(x,y+.05,.92),(x,y,.58)],[.22,.13])],mat(c),.024,4); tube([(x,y,.66),(x,y-.02,.14)],[.10,.09],og)
            for t in(-.15,0,.15): tube([(x,y-.03,.13),(x+t,y-.26,.09),(x+t*1.15,y-.38,.03)],[.08,.075,.03],og)
        BODY=blend([ball((0,-.12,2.05),(.74,.68,.64))],fm,.028,4); bpy.context.view_layer.update()
        dm=mat(dark(c,.3))
        for x,l,y in((0,.50,-.1),(-.22,.40,-.05),(.22,.40,-.05),(-.38,.24,.05),(.38,.24,.05)):
            if a.get('crown') and abs(x)<.3: continue
            blend([tube([(x*.8,y,2.52),(x*1.2,y+.03,2.60+l*.5),(x*1.9,y+.12,2.60+l)],[.14,.13,.015])],dm,.02,2)
        def fan(root,angs,Ls,y): 
            for n,(an,L) in enumerate(zip(angs,Ls)):
                t=math.radians(an); d=Vector((math.cos(t),0,math.sin(t))); b=Vector(root)+Vector((0,y*n,0)); blend([tube([tuple(b),tuple(b+d*L*.55),tuple(b+d*L)],[.16,.23,.05])],mat(w if n%2==0 else lite(c,.35)),.025,2)
        blend([ball((.74,-.16,1.44),(.26,.22,.24)),ball((-.1,.5,1.5),(.3,.2,.25))],mat(lite(c,.35)),.024,3)
        L=1+.10*st; fan((.72,-.22,1.42),(74,52,30,8),(1.30*L,1.32*L,1.15*L,.85),.05); fan((-.1,.55,1.5),(118,140,162),(1.42*L,1.28*L,1.05*L),.04)
        for q in(-1,1): eye(q,.37,2.06,ek,'#D98A1E',.98)
        p,_=surf(0,1.86); y=p.y; blend([tube([(0,y+.10,1.92),(0,y-.20,1.88),(0,y-.30,1.70),(0,y-.24,1.56)],[.20,.17,.11,.02])],mat(og and '#FFA629',rough=.6),.016,2)
        if a.get('crown'): crown(2.56,.92,-.12)
        if a.get('gem'): gem(2.42,a['gem'],.95)
        if a.get('pat')=='stars': m=mat(pc,emit=.15); [star(r_,m,(x,y,z),(0,0,.15),.05) for x,y,z,r_ in((1.05,-.20,1.12,.14),(1.45,-.16,1.28,.11),(1.38,-.18,.92,.10))]
    else:
        cr='#FFF3E2'; dk=dark(c,.28); m=mat(c); hair=mat(dark(c,.38),bump=.8); S=mat(c,blobs=[((0,-1.1,1.98),(.40,.6,.27),.25,cr,1)]+bl(.58,1.95))
        band=[((0,0,1.0),(9,9,.07),.3,pc,.9),((0,0,.72),(9,9,.07),.3,pc,.9)] if a.get('pat')=='stripes' else []
        # body, long neck and a tall hump
        blend([ball((.95,.32,1.05),(.86,.52,.50)),ball((1.42,.32,1.02),(.50,.48,.50)),ball((.30,.18,1.02),(.50,.46,.48)),tube([(.25,.1,1.05),(-.02,.0,1.35),(-.04,.0,1.95)],[.42,.33,.32]),ball((1.02,.34,1.52),(.66,.46,.52)),ball((1.04,.34,1.86+.06*st),(.44,.38,.42))],mat(c,blobs=band),.028,16)
        blend([ball((1.05+.20*math.cos(t),.30+.14*math.sin(t),2.20+.06*st+z),(.19,.18,.14)) for t,z in((0,0),(1.05,.0),(2.1,.0),(3.14,0),(4.2,-.02),(5.2,-.02))]+[ball((1.05,.30,2.27+.06*st),(.2,.18,.13))],hair,.022,2)
        for x,y in((.10,-.12),(.46,.22),(1.24,-.02),(1.66,.40)):
            blend([tube([(x,y+.1,.88),(x,y,.55),(x,y-.02,.12)],[.24,.145,.13]),ball((x,y,.52),(.165,.165,.14))],m,.024,3); blend([ball((x,y-.10,.10),(.21,.26,.12))],mat(dk),.022,2)
        tube([(1.86,.4,1.2),(2.10,.4,1.02),(2.12,.38,.72)],[.075,.06,.05],m); blend([ball((2.12,.38,.62),(.13,.12,.19))],hair,.02,2)
        BODY=blend([ball((0,-.12,2.22),(.70,.64,.58)),ball((0,-.62,2.02),(.40,.36,.27)),ball((.25,-.30,2.02),(.36,.36,.27)),ball((-.25,-.30,2.02),(.36,.36,.27))],S,.028,5); bpy.context.view_layer.update()
        for q in(-1,1): ear(q,[(.52,.05,2.52),(.78,.05,2.66),(.96,.05,2.62)],[.12,.15,.03],m,([(.58,.05,2.55),(.78,.05,2.65),(.90,.05,2.62)],[.05,.08,.02],mat('#FFB3C7')))
        if not a.get('crown'): blend([ball((x,-.22,2.78+z),(.15,.15,.15)) for x,z in((-.17,0),(0,.08),(.17,0),(.02,-.04))],hair,.022,2)
        for q in(-1,1): eye(q,.36,2.32,ek,'#7A4A1E',.95); p,_=surf(q*.11,2.12); ball(tuple(p),(.045,.03,.028),mat('#6B4326'),(0,q*.5,0))
        mouth(None,2.0,.15)
        if a.get('gem'): gem(2.62,a['gem'],.85)
        if a.get('crown'): crown(2.70,.92,-.12)
        if st: # a saddle blanket for the grown ones
            rug='#3FA9F5' if st==1 else '#E0485A'; q=mat(rug,bump=.7,noise=24); tr=mat('#FFD766')
            for x0,wd in((.98,.62),): 
                plate([(-wd/2,.34),(wd/2,.34),(wd/2,-.34),(-wd/2,-.34)],.09,q,(x0,-.24,1.02),(-.12,0,0),.04); tube([(x0-wd/2+.03,-.33,.72),(x0+wd/2-.03,-.33,.72)],.045,tr); [ball((x0-wd/2+.08+j*.155,-.33,.62),(.05,.05,.07),tr) for j in range(4)]; star(.15,tr,(x0,-.31,1.05),(-.12,0,0),.05)
    finish(st,True)
def build(key):
    global BODY
    if KIND[key.rsplit('-',1)[0]] in('griff','camel'): return quad(key)
    if key[:-2]=='niffler': return digger(key)
    if key[:-2]=='qwertle': return keyturtle(key)
    a=DATA[key]; i,f=key.rsplit('-',1); st=int(f); k=KIND[i]; sh=a['shape']; ez,top,bot,(bz,bw,bh)=SH[sh]
    c=a['c']; lt=a.get('b') or lite(c); dk=dark(c,.28); pc=a.get('pc') or dk; ears=a.get('ears'); pat=a.get('pat'); wing=a.get('wings'); tail_=a.get('tail'); mo=a.get('mouth'); ek=a.get('eyes','open'); g=a.get('gem'); X=.42
    hue=[int(c[j:j+2],16) for j in(1,3,5)]; iris='#2C4C9A' if hue[2]>hue[0]+12 else '#2E6B4A' if hue[1]>hue[0]+10 else '#5B3218'
    white=min(hue)>215; blush_c=a.get('cheek') or '#FF6B7E'; mz=ez-.30
    if k=='turtle': u=1 if sh=='long' else 1.12; ez,top,mz=1.02*u,1.47*u,.74*u; bz,bw,bh=.42*u,.52*u,.34*u
    if k=='worm' and sh=='long': bz,bw,bh=.42,.45,.26
    # ---- painted patches on the body
    B=[]; cream=mixc(lt,'#FFF3E2',.35)
    if k not in('jelly','squid','crystal','rock'): B.append(((0,-1,bz),(bw,.85,bh),.16,lt,1))
    elif k in('rock','crystal'): B.append(((0,-1,bz),(bw,.85,bh),.5,lt,.8))
    else: B.append(((0,-1,bz),(bw*1.1,.85,bh),.6,lt,.9))
    if pat=='spots' and k not in('turtle','cactus','shroom','beetle'):
        for x,z,r in((-.72,.95,.17),(.74,1.08,.2),(.52,.58,.13),(-.52,.5,.12),(-.86,1.5,.13),(.6,top-.38,.12)):
            if z<top-.2 and not (sh=='long' and x==.6): B.append(((x,-.75,z*top/2.35),(r,.9,r),.25,pc,.85))
    if pat=='stripes':
        for z in((ez-.62,ez-1.06) if sh!='long' else (ez-.5,ez-.82)): B.append(((0,0,z),(9,9,.12),.3,pc,.95))
        if k in('bee','lizard','cat','fox'): B.append(((0,0,top-.12),(9,9,.10),.3,pc,.9))
    if k in('fox','otter'): B+=[((q*.4,-.95,mz-.02),(.5,.7,.30),.2,cream,1) for q in(-1,1)]
    if k=='owl': B+=[((q*X,-.9,ez),(.42,.8,.42),.12,lt,1) for q in(-1,1)]
    if k in('bear','pup','mouse','cat','roo','deer','camel','squirrel','bunny','mole','mitten','bat','griff'): B.append(((0,-1.05,mz+.02),(.34,.6,.25),.35,lt if k!='bat' else lite(c,.35),1))
    if k=='bat': B+=[((q*.3,-.95,ez-.05),(.44,.7,.40),.25,lite(c,.28),.9) for q in(-1,1)]
    if k=='deer': B+=[((x,-.7,z),(.085,.5,.085),.3,'#FFF6DF',.9) for x,z in((-.6,2.2),(-.42,2.38),(.44,2.36),(-.6,.75),(.62,.72))]
    if k=='bird' or k=='griff': B+=[((q*.38,-.9,ez+.02),(.42,.7,.40),.35,lite(c,.55),.8) for q in(-1,1)]
    B+=[((q*.68 if sh!='tall' else q*.6,-.75,ez-.27),(.19,.55,.12),1,blush_c,.55 if sum(hue)>260 else .28) for q in(-1,1)]
    fm=mat(c,blobs=B,bump=.7 if a.get('fuzz') or k in('lamb','puff') else .35); pl=mat(c); dm=mat(dk); lm=mat(lt)
    # ---- body
    P={'round':lambda:[ball((0,0,1.20),(1.04,.92,1.07))],'pear':lambda:[ball((0,.03,.94),(1.0,.88,.76)),ball((0,-.03,1.66),(.82,.76,.73))],
       'tall':lambda:[ball((0,.04,.80),(.72,.66,.68)),ball((0,-.03,1.84),(.86,.78,.75))],'long':lambda:[ball((0,.05,.92),(1.18,.95,.80))],
       'blob':lambda:[ball((0,0,1.42),(1.0,.88,.95)),ball((0,0,.85),(.97,.85,.55))]}[sh]()
    OLD=list(P)
    if k in('bear','pup','cat','fox','otter','mouse','deer','camel','squirrel','mole','roo','mitten','seal','bunny'):
        s={'camel':1.5,'pup':1.15,'deer':1.15,'fox':1.05,'mole':1.2,'mouse':.95,'cat':.85,'bunny':.85}.get(k,1); y=surfy(P,mz); P.append(ball((0,y+.12,mz),(.27*s,.30,.185*s))); P+=[ball((q*.42,y+.33,mz-.02),(.34,.34,.26)) for q in(-1,1)]
    if k=='snout': y=surfy(P,mz); P.append(tube([(0,y+.25,mz+.05),(0,y-.05,mz+.02),(0,y-.26,mz-.04)],[.32,.22,.17]))
    if k=='dragon': y=surfy(P,mz); P.append(ball((0,y+.16,mz),(.44,.36,.27)))
    if k=='rock': R=random.Random(7); P+=[ball((x,-.1+R.uniform(-.2,.2),z*top/2.3),(r,r*.9,r*.8)) for x,z,r in((-.72,1.7,.36),(.8,1.5,.38),(-.86,.8,.4),(.84,.7,.36),(.2,2.05,.4))]
    if k=='frog': P+=[ball((q*.5,-.12,top-.06),(.36,.34,.36)) for q in(-1,1)]
    if k in('puff',): R=random.Random(3); P+=[ball((x*(1.0 if sh!='tall' else .82),y*.9,1.28 if sh=='round' else 1.35),(.0,0,0)) for x,y in()]
    if k=='squid': P+=[tube([(.8*math.cos(t),.68*math.sin(t),.8),(.95*math.cos(t),.8*math.sin(t),.4),(1.12*math.cos(t),.95*math.sin(t),.17),(1.3*math.cos(t),1.08*math.sin(t),.26)],[.24,.2,.15,.07]) for t in[math.radians(d) for d in(-160,-125,-90,-55,-20,20,160)]]
    elif sh=='blob': P+=[ball((.78*math.cos(t),.68*math.sin(t),.36),(.27,.25,.34)) for t in[2*math.pi*j/9-math.pi/2 for j in range(9)]]
    if k=='worm' and sh=='long': P=[ball((-.0,-.1,.98),(.82,.78,.82)),ball((.72,.15,.62),(.55,.55,.54)),ball((1.15,.3,.45),(.4,.4,.38)),ball((-.62,.1,.55),(.45,.5,.48))]; top=1.82; ez=1.12; mz=ez-.3
    if k=='camel': pass
    if k=='turtle' or k=='worm' and sh=='long': [bpy.data.objects.remove(o) for o in OLD]
    if k=='turtle': u=1 if sh=='long' else 1.12; P=[ball((0,-.12,.74*u),(.84*u,.80,.66*u)),ball((0,-.2,1.0*u),(.70*u,.70,.5*u))]
    BODY=blend(P,fm,.028,6 if k!='rock' else 3); bpy.context.view_layer.update()
    # ---- feet and arms
    y0=0
    if a.get('feet') or k in('bee','bird','moth'):
        fc=mat({'owl':'#FFA629','bird':'#FFA629','griff':'#FFB347'}.get(k,dk)); w=.40 if sh!='long' else .62
        if k in('owl','bird','griff'):
            for q in(-1,1):
                tube([(q*w,-.25,.42),(q*w,-.40,.12)],[.085,.075],fc)
                for t in(-.13,0,.13): ball((q*w+t,-.55-(t==0)*.06,.10),(.082,.22,.095),fc)
        elif k!='crab':
            for q in(-1,1): blend([ball((q*w,-.42,.15),(.27,.38,.17))],fc,.025,3)
            if sh=='long' and k!='seal':
                for q in(-1,1): blend([ball((q*.95,-.1,.17),(.24,.3,.19))],fc,.025,3)
    armz={'round':.95,'pear':1.0,'tall':.92,'long':.7,'blob':1}[sh]; ax={'round':.98,'pear':.94,'tall':.66,'long':1.12,'blob':.95}[sh]
    if k=='crab':
        rd=mat(c); shell=mat(dark(c,.12))
        for q in(-1,1):
            blend([tube([(q*(ax-.15),-.25,armz),(q*(ax+.22),-.4,armz+.22),(q*(ax+.28),-.45,armz+.5)],[.13,.12,.12])],rd,.022,2); s=.9+.12*st
            blend([ball((q*(ax+.24),-.48,armz+.72),(.27*s,.2*s,.24*s)),tube([(q*(ax+.05),-.48,armz+.82),(q*(ax-.02),-.5,armz+1.02),(q*(ax+.14),-.5,armz+1.17)],[.13*s,.12*s,.03]),tube([(q*(ax+.42),-.48,armz+.8),(q*(ax+.5),-.5,armz+1.0),(q*(ax+.36),-.5,armz+1.17)],[.13*s,.11*s,.03])],rd,.02,2)
            for j in range(3): tube([(q*(.75+.12*j),-.2+.15*j,.45),(q*(1.05+.12*j),-.3+.15*j,.42),(q*(1.15+.14*j),-.35+.15*j,.08)],[.09,.085,.03],shell)
    elif k in('twig','cactus'):
        for q in(-1,1):
            if k=='twig': m=mat(dk); tube([(q*(ax-.12),-.05,armz+.1),(q*(ax+.3),-.12,armz+.2),(q*(ax+.55),-.12,armz+.52)],[.085,.07,.03],m); tube([(q*(ax+.32),-.12,armz+.24),(q*(ax+.62),-.12,armz+.2)],[.055,.02],m); leaf(q*40,.3,.11,mat('#5CC46E'),(q*(ax+.52),-.12,armz+.48))
            else: blend([tube([(q*(ax-.2),.0,armz),(q*(ax+.28),-.05,armz+.0),(q*(ax+.36),-.08,armz+.28),(q*(ax+.36),-.08,armz+(.42 if q>0 else .56))],[.2,.2,.19,.17])],pl,.025,3)
    elif a.get('claws') or k in('bear','pup','cat','fox','mouse','squirrel','otter','camel','deer','roo','mole','snout','dragon','pixie','frog','lizard','rock','crystal','root','sprout','shroom','mitten','bunny','quills'):
        up=a.get('claws') and k!='griff'
        for q in(-1,1):
            if sh=='long' : continue
            m=pl if k!='mitten' else mat('#B9B3C9')
            if up: blend([tube([(q*(ax-.18),-.15,armz+.12),(q*(ax+.16),-.34,armz+.08),(q*(ax+.28),-.42,armz+.36)],[.18,.16,.17]),ball((q*(ax+.29),-.44,armz+.42),(.21,.2,.2))],m,.024,3)
            else: blend([tube([(q*(ax-.16),-.25,armz+.18),(q*(ax-.02),-.55,armz+.0),(q*(ax-.24),-.78,armz-.12)],[.17,.15,.14])],m,.024,3)
            if up:
                cm=mat('#FFF3DC' if k not in('mole','snout') else '#FFD9C9',rough=.5)
                for t in(-.11,0,.11): tube([(q*(ax+.29)+t,-.56,armz+.52),(q*(ax+.29)+t*1.25,-.64,armz+.66)],[.05,.012],cm)
    elif k in('fish','seal'):
        for q in(-1,1): blend([tube([(q*(ax-.25),-.35,armz*.85),(q*(ax+.12),-.5,armz*.62),(q*(ax+.38),-.5,armz*.5-.05)],[.15,.2,.05])],dm if k=='fish' else pl,.022,2)
    if k=='griff':
        for q in(-1,1):
            blend([tube([(q*.3,-.45,.95),(q*.34,-.62,.5),(q*.34,-.68,.14)],[.14,.11,.1])],mat('#FFB347'),.022,2)
            for t in(-.11,0,.11): tube([(q*.34+t,-.7,.12),(q*.34+t*1.5,-.9,.06)],[.06,.025],mat('#FFB347'))
    # ---- tails (behind, to the right)
    tz=.55 if sh!='long' else .5; tx={'round':.72,'pear':.78,'tall':.5,'long':1.0,'blob':.8}[sh]
    if tail_=='fluff':
        if k in('fox','cat'): blend([tube([(tx-.2,.45,.35),(tx+.4,.5,.3),(tx+.78,.42,.78),(tx+.72,.35,1.35),(tx+.86,.3,1.75)],[.14,.26,.36,.3,.02])],mat(c,blobs=[((tx+.85,.3,1.62),(.6,.9,.5),.2,lt if i!='frostfox' else '#FFFFFF',1)]),.028,4)
        else: blend([ball((tx+.28+.2*math.cos(t),.42,tz+.05+.2*math.sin(t)),.24) for t in(0,1.26,2.5,3.8,5)],lm,.026,2)
    if tail_=='curl':
        if k=='squirrel': blend([tube([(tx-.2,.45,.3),(tx+.3,.5,.4),(tx+.55,.45,1.05),(tx+.5,.4,1.7),(tx+.85,.35,2.0),(tx+.98,.32,1.65)],[.15,.24,.32,.34,.3,.1])],mat(c,blobs=[((tx+.75,.0,1.85),(.36,.9,.32),.4,lt,.9)]),.028,4)
        elif k=='lamb': blend([ball((tx+.3,.42,tz+.1),.26),ball((tx+.42,.42,tz+.22),.18)],lm,.025,2)
        elif k=='mouse': tube([(tx,.45,.3),(tx+.45,.45,.22),(tx+.8,.4,.55),(tx+.6,.38,.95),(tx+.85,.36,1.3)],[.075,.07,.06,.05,.02],mat('#FFB3C7'))
        elif k=='mitten': pass
        else: blend([tube([(tx-.1,.45,.35),(tx+.4,.48,.3),(tx+.74,.42,.65),(tx+.6,.38,1.12),(tx+.78,.34,1.45)],[.14,.14,.14,.13,.1])],mat(c,stripes=('Z',9,pc,0,.45) if pat=='stripes' else None),.026,3)
    if tail_=='flame':
        blend([tube([(tx-.1,.45,.4),(tx+.35,.45,.35),(tx+.58,.4,.75)],[.13,.12,.1])],pl,.025,3); x,z=tx+.6,.92
        for s,cc,y in((1,'#FF8A2B',.4),(.68,'#FFC83D',.24),(.36,'#FFF2B0',.14)): blend([tube([(x,y,z-.12),(x-.05*s,y,z+.12*s),(x+.05*s,y,z+.45*s),(x-.03,y,z+.78*s)],[.12*s,.26*s,.17*s,.01])],mat(cc,emit=.25),.02,2)
    if tail_=='fish' and k=='otter':
        blend([tube([(tx-.2,.35,.3),(tx+.35,.4,.3),(tx+.72,.35,.62),(tx+.86,.3,1.12)],[.24,.22,.19,.07])],pl,.028,4)
    elif tail_=='fish':
        x=tx+.05; blend([tube([(x-.1,.25,tz+.15),(x+.3,.25,tz+.2)],[.2,.13])],pl,.025,2)
        for d in(1,-1): blend([tube([(x+.22,.25,tz+.2),(x+.5,.25,tz+.2+d*.26),(x+.66,.25,tz+.2+d*.54)],[.1,.18,.04])],dm if k!='otter' else pl,.022,2)
    if tail_=='spike':
        blend([tube([(tx-.2,.4,.4),(tx+.35,.45,.24),(tx+.75,.38,.5),(tx+.86,.32,.98)],[.3,.24,.16,.05])],pl,.028,4)
        for x,z,t in((tx+.32,.5,-.1),(tx+.62,.62,-.35),(tx+.74,.88,-.7)): o=lathe([(.11,0),(.01,.26)],mat(dk),(x,.36,z)); o.rotation_euler=(0,t,0)
    if tail_=='ribbon':
        m=mat(pc); s0=mat('#FFFFFF' if k=='pup' else dk)
        if k=='camel': tube([(tx,.45,.7),(tx+.35,.45,.62),(tx+.5,.42,.35)],[.075,.06,.05],pl); blend([ball((tx+.52,.42,.27),(.13,.12,.17))],mat(dk),.02,2); 
        else: tube([(tx,.45,.6),(tx+.45,.45,.75),(tx+.5,.42,1.2),(tx+.85,.4,1.55)],[.035,.03,.03,.028],s0)
        for x,z in(((tx+.5,.85),(tx+.62,1.32)) if k=='pup' else ()):
            for q in(-1,1): blend([tube([(x,.36,z),(x+q*.12,.34,z+.05),(x+q*.22,.36,z+.03)],[.03,.08,.09])],m,.014,1)
        if k=='pup': plate([(0,.42),(.3,.05),(0,-.36),(-.3,.05)],.07,m,(tx+.92,.36,1.72),(0,.5,0),.03)
    if tail_=='shell' or k=='snail':
        x,z=(.42,1.72) if sh=='long' else (.78,1.42); y=.42; m=mat(pc if a.get('ears')=='antenna' and i=='snailette' else dk,stripes=None); sc='#FFB347'; m=mat(sc)
        ball((x+.1,y+.1,z),(.80,.46,.80),m); cl=mat(dark(sc,.2)); Q=[]
        for j in range(26): t=j*.52; r=.70*(1-j/27); Q.append((x+.1+r*math.cos(t),y-.34-.06*(j/26),z+r*math.sin(t)))
        tube(Q,.055,cl)
    # ---- wings
    wz={'round':1.35,'pear':1.35,'tall':1.2,'long':1.1,'blob':1.4}[sh]; wx=.72 if sh!='tall' else .52
    if wing:
        for q in(-1,1):
            if wing=='bug': bugwing(q,wz+.15,{'beetle':'#FFFFFF','moth':'#EFE6FF','pixie':'#DFF3FF'}.get(k,'#F4FBFF'),wx)
            elif wing=='feather': feathers(q,'#FFC46B' if i=='blazewing' else '#D6CDFF' if k=='lamb' else lt,st>=2,wz,wx,dict(blazewing='#FF8A3D',mirajay='#BFF3EE',fwooper='#FF8FB1',auroraowl='#C9B6FF').get(i))
            else: batwing(q,wz+.05,mat(lite(c,.3) if k=='dragon' else dark(c,.12)),dm,wx-.1)
        if k=='moth' and st: 
            for q in(-1,1): star(.12,mat('#FFF3B0',emit=.2),(q*(wx+.55),.22,wz+.52),depth=.04)
    if k=='beetle':            # shiny wing cases
        m=mat(c if i=='ladybop' else dark(c,.1),rough=.35,bump=.1)
    # ---- things on the back or sides
    if k=='quills':
        R=random.Random(5); sp=mat(dk); cc=Vector((0,.12,1.12 if sh!='long' else .9)); H=1.0 if sh in('round','pear') else 1.12 if sh=='tall' else .78; W=1.0 if sh!='tall' else .8; W=1.14 if sh=='long' else W
        if sh=='tall': cc.z=1.35
        for j in range(170):
            t=R.uniform(0,2*math.pi); u=R.uniform(-.5,1); s=math.sqrt(1-u*u); d=Vector((s*math.cos(t),s*math.sin(t),u))
            if d.y<-.18-max(0,d.z-.5)*.9: continue
            tube([cc+Vector((d.x*W*.75,d.y*.7,d.z*H*.8)),cc+Vector((d.x*(W+.36),d.y*1.15,d.z*(H+.42)))],[.14,.012],sp)
    if k=='turtle':
        u=1 if sh=='long' else 1.12; m=mat(dark(c,.38)); R3=Vector((1.38*u,.80,1.05*u)); C3=Vector((0,.42,1.16*u)); blend([ball(tuple(C3),tuple(R3))],m,.03,3); ring(R3.x*.99,.12,mat('#F2DE9B'),(0,.42,.80*u),ry=.84,n=30)
        km=[mat(q,rough=.5) for q in a.get('shell',('#FFFFFF','#FFE9A8','#CFE8FF','#FFD3E0'))]; n=0
        for e,hs in((23,(-74,74)),(42,(-72,-44,44,72)),(61,(-66,-33,0,33,66)),(80,(-50,0,50))):
            for h in hs:
                el,th=math.radians(e),math.radians(h-90); d=Vector((math.cos(el)*math.cos(th),math.cos(el)*math.sin(th),math.sin(el))); q=C3+Vector((d.x*R3.x,d.y*R3.y,d.z*R3.z)); nn=Vector((d.x/R3.x,d.y/R3.y,d.z/R3.z)).normalized()
                rbox(.33,.30,km[n%4],tuple(q+nn*.05),.16,face(nn),.08); n+=1
    if k=='lamb':
        w=mat('#FFFFFF' if not st else lite(c,.5),bump=.6); hz=(ez,top); 
        blend([ball((.86*math.cos(t)*(1 if sh=='round' else .78),.2+.55*math.sin(t),1.25+(e-.4)*1.4),.3) for e in(-.05,.35,.75) for t in[j*math.pi/5 for j in range(11)] if math.sin(t)>-.35]+[ball((x,-.30,top-.08+(.1 if x==0 else 0)),.27) for x in(-.42,0,.42)]+[ball((0,.2,top-.35),.6)],w,.028,2)
    if k=='puff':
        w=mat(c if i!='dandefluff' else '#FFFFFF',bump=.8); R=random.Random(2)
        for j in range(150):
            t=R.uniform(0,2*math.pi); u=R.uniform(-.85,1); s=math.sqrt(1-u*u); d=Vector((s*math.cos(t),s*math.sin(t),u))
            if d.y<-.30: continue
            tube([(d.x*.9,d.y*.8,1.28+d.z*.88),(d.x*1.2,d.y*1.05,1.3+d.z*1.2)],[.17,.02],w)
        for x,l in((-.12,.32),(.02,.42),(.16,.3)): tube([(x*.4,-.25,top-.1),(x,-.32,top+l*.5),(x*2.2,-.36,top+l)],[.12,.1,.012],w)
    if k=='camel':
        blend([ball((.62,.5,1.22),(.46,.40,.46)),ball((.5,.45,.8),(.5,.4,.5))],mat(dark(c,.12)),.03,3); blend([ball((x,-.25,top+.0+(.05 if x==0 else 0)),(.12,.13,.15)) for x in(-.12,0,.12)],mat(dk),.022,2)
    if k=='mitten':
        rd=mat(c,bump=.9,noise=26); cf=mat('#FFFFFF' if pat!='stripes' else '#FFE3E3',bump=.9,noise=26); z=ez-.55
        r1=.98 if sh=='pear' else 1.04; blend([ball((0,.02,.72),(r1+.1,.98,.76)),ball((0,.02,z-.15),(r1+.02,.93,.32))],rd if pat!='stripes' else mat(c,bump=.9,noise=26,blobs=[((0,0,.62),(9,9,.12),.3,'#FFFFFF',1)]),.028,4); ring(r1-.02,.17,cf,(0,.0,z+.05),ry=.90,n=26); blend([tube([(r1-.05,-.1,.6),(r1+.32,-.15,.85),(r1+.38,-.15,1.15)],[.24,.24,.18])],rd,.028,4)
        if pat=='hearts': heart(.27,mat('#FFFFFF'),(0,-1.04,.60),(0,0,0),.12)
    if k=='shroom' or ears=='cap':
        cc=pc if pat not in('spots','stars','hearts') or i=='capling' and st==0 else {'capling':'#FF6B5E','puffshroom':'#8E6BE0','grandcap':'#E8443A'}[i]; s={'pear':1.0,'blob':1.12,'tall':1.05}.get(sh,1); m=mat(cc,rough=.55,bump=.12); z=ez+.42
        lathe([(.02,-.02),(.75*s,-.06),(1.14*s,-.10),(1.22*s,.0),(1.16*s,.16),(1.0*s,.42),(.72*s,.68),(.36*s,.83),(.02,.88)],m,(0,-.02,z)); lathe([(.02,-.0),(1.12*s,-.11),(1.1*s,-.13),(.6,-.17)],mat('#FFF1DE'),(0,-.02,z))
        w=mat('#FFFFFF')
        for t,e,r in((-105,40,.17),(-62,22,.13),(-140,18,.13),(-90,8,.09),(-30,38,.15),(-165,42,.12),(-78,66,.12)):
            t,e=math.radians(t),math.radians(e); d=Vector((math.cos(e)*math.cos(t),math.cos(e)*math.sin(t),math.sin(e))); ball((d.x*1.2*s,-.02+d.y*1.2*s,z+.02+d.z*.88),(r,r,r*.62),w,(0,0,0)) if d.y<.1 else None
        top=z+.80
    if k=='cactus':
        w=mat('#F4FFE9')
        for x in(-.62,-.32,.32,.62):
            for z in(.45,.85,1.25,2.2):
                p,n=surf(x,z)
                if p.y<-.05: tube([p,p+n*.13],[.022,.006],w)
        p=(.12,-.1,top-.02); [ball((p[0]+.2*math.cos(t),p[1]-.05,p[2]+.1+.17*math.sin(t)),(.15,.1,.14),mat(g or '#FF8FB1')) for t in[j*2*math.pi/5+.3 for j in range(5)]]; ball((p[0],p[1]-.16,p[2]+.1),.1,mat('#FFE066')); g=None if st<2 else None
    if k=='rock' and st: 
        for q in(-1,1): crystal((q*.62,.1,top-.42),.42,.13,mat('#9FE3FF',rough=.15,bump=0,emit=.1),(0,q*.5,0))
    if k=='crystal' or i=='geodrake' or i=='shardpaw':
        m=mat('#FFD3E8' if k=='crystal' else '#A9E6FF' if i=='geodrake' else '#D9D0FF',rough=.12,bump=0,emit=.12); m2=mat(lite(c,.25),rough=.12,bump=0,emit=.08)
        if i=='geodrake': L=[(q*x,.45,z,h,q*l) for q in(-1,1) for x,z,h,l in((.3,top-.5,.7,.35),)]+[(0,.4,top-.35,.6,0)]
        else: L=[(0,-.02,top-.16,.62,0),(-.3,.0,top-.2,.46,-.35),(.3,.0,top-.2,.5,.35)]+([(-.56,.12,top-.38,.36,-.7),(.56,.12,top-.38,.36,.7)] if st or k=='crystal' else [])
        for n,(x,y,z,h,l) in enumerate(L):
            if a.get('crown') and abs(x)<.4 and i!='geodrake': continue
            crystal((x,y,z),h,.15,m if n%2==0 else m2,(0,l,0))
        if ears=='crest': ears=None
    # ---- ears and head bits
    e0=top-.2; inn=mat('#FFB3C7') if k not in('bat','snout') else mat('#C98FB5'); ew={'round':.56,'pear':.5,'tall':.54,'long':.62,'blob':.5}[sh]
    if k in('lamb',): 
        for q in(-1,1): blend([tube([(q*(ew+.22),-.1,ez+.28),(q*(ew+.52),-.12,ez+.2),(q*(ew+.68),-.12,ez+.02)],[.11,.15,.08])],mat('#FFD9D0'),.02,3)
        if ears=='horns':
            for q in(-1,1): tube([(q*(ew-.1),-.15,top-.0),(q*(ew+.22),-.05,top+.12),(q*(ew+.42),-.1,top-.15),(q*(ew+.26),-.2,top-.3)],[.13,.13,.1,.03],mat('#FFE3A8',stripes=('Z',26,'#E8C27A',0,.4)))
    elif k=='deer':
        for q in(-1,1):
            ear(q,[(ew+.02,.05,e0-.12),(ew+.36,.05,e0+.02),(ew+.62,.05,e0+.0)],[.13,.17,.03],pl,([(ew+.1,.05,e0-.08),(ew+.36,.05,e0+.02),(ew+.52,.05,e0+.01)],[.05,.1,.02],inn))
            h=mat('#E8C98A' if i=='starfawn' else '#A9774A',rough=.6); b=.34+.16*st; tube([(q*.26,.0,top-.12),(q*.36,.0,top+b*.6),(q*.52,.0,top+b*1.35)],[.075,.06,.035],h); tube([(q*.35,.0,top+b*.55),(q*.16,-.02,top+b*1.05)],[.05,.03],h)
            if st: tube([(q*.44,.0,top+b*1.0),(q*.70,-.02,top+b*1.2)],[.045,.025],h)
            if i=='jinglefawn': ball((q*.52,-.03,top+b*1.35-.12),.09,mat('#FFD043',gloss=True)); 
        if i=='jinglefawn': ring(.66,.075,mat('#E03131'),(0,-.02,1.28),ry=.62,tilt=.1); ball((0,-.74,1.13),.16,mat('#FFD043',rough=.35)); ball((0,-.88,1.07),.035,mat(INK)); snz='#E03A3A'
    elif k=='pup' and ears=='round':
        for q in(-1,1): ear(q,[(ew-.05,.0,e0+.05),(ew+.24,-.06,e0+.06),(ew+.40,-.12,e0-.22),(ew+.38,-.14,e0-.42)],[.13,.2,.21,.12],mat('#C3DCF5'),None,.6)
    elif k=='camel' or ears=='round':
        r={'mouse':.40,'mitten':.36,'otter':.18,'mole':.15,'camel':.18}.get(k,.27); x0={'mouse':ew+.14,'mitten':ew+.12}.get(k,ew+.04); z0=e0+{'mouse':.16,'mitten':.14,'otter':-.02,'mole':-.08}.get(k,.08)
        for q in(-1,1): 
            p=ball((q*x0,.05,z0),(r,r*.5,r),pl if k!='mitten' else mat('#B9B3C9')); ball((q*x0,.05-r*.38,z0-.01),(r*.64,r*.25,r*.64),inn if k not in('camel',) else lm)
    elif ears=='pointy':
        big={'sandsnip':1.28,'breezebat':1.22,'pixie':1.0}.get(i,1.0)
        if k=='pup':
            for q in(-1,1): ear(q,[(ew,.02,e0-.05),(ew+.1,.02,e0+.3),(ew+.2,.02,e0+.62)],[.27,.2,.03],pl,([(ew+.02,.03,e0+.05),(ew+.09,.02,e0+.28),(ew+.16,.06,e0+.46)],[.14,.11,.02],mat('#BBD9F7')))
        elif k=='pixie':
            for q in(-1,1): ear(q,[(ew+.2,.05,ez+.05),(ew+.55,.05,ez+.22),(ew+.98,.05,ez+.55)],[.2,.17,.02],pl,([(ew+.28,.05,ez+.1),(ew+.55,.05,ez+.22),(ew+.82,.05,ez+.42)],[.09,.09,.02],inn))
            if not a.get('crown'): blend([tube([(x,-.15,top-.12),(x*1.3+.05,-.2,top+.2),(x*1.8+.12,-.15,top+.42)],[.15,.12,.01]) for x in(-.22,0,.2)],mat('#2B4FB8'),.022,2)
        else:
            for q in(-1,1): ear(q,[(ew-.04,.02,e0-.05),(ew+.06,.02,e0+.26*big),(ew+.2*big,.02,e0+.62*big)],[.31*big,.22*big,.03],mat(c,blobs=[((q*(ew+.2*big),0,e0+.64*big),(.3,.6,.26),.25,dk,1)] if k in('fox',) else ()),([(ew-.03,.03,e0+.02),(ew+.05,.02,e0+.24*big),(ew+.14*big,.06,e0+.46*big)],[.17*big,.13*big,.02],inn))
            if k=='squirrel' : pass
    elif ears=='long':
        for q in(-1,1):
            if k=='pup': ear(q,[(ew,.0,e0+.02),(ew+.36,-.06,e0-.02),(ew+.52,-.12,e0-.42),(ew+.46,-.14,e0-.72)],[.15,.24,.26,.14],mat(dark(c,.12) if not white else '#C9D8FF'),None,.6)
            elif k=='roo': ear(q,[(ew-.1,.05,e0-.05),(ew+.08,.05,e0+.35),(ew+.26,.02,e0+.62),(ew+.32,.0,e0+.82)],[.15,.23,.18,.03],pl,([(ew-.06,.05,e0+.06),(ew+.08,.02,e0+.35),(ew+.24,.04,e0+.64)],[.06,.12,.03],inn))
            else: ear(q,[(ew-.22,.05,e0),(ew-.16,.05,e0+.4),(ew-.04,.02,e0+.72),(ew+.02,-.0,e0+.92)],[.16,.22,.19,.04],pl,([(ew-.2,.05,e0+.15),(ew-.15,.02,e0+.42),(ew-.05,.04,e0+.74)],[.07,.115,.03],lm if k=='bunny' else inn))
    elif ears=='leaf':
        gr,g2,v=mat('#4CB85F'),mat('#74D486'),mat('#2F8F49'); b=(0,-.05,top-.05); s=1 if k!='frog' else .85
        tube([(0,-.05,top-.12),(0,-.05,top+.12)],[.06,.045],v); b=(0,-.05,top+.08)
        leaf(-48,.68*s,.2*s,gr,b,vein=v); leaf(46,.62*s,.19*s,g2,b,vein=v)
        if k=='root' or st>=1: leaf(-4,.62*s,.17*s,g2,(0,.02,top+.06),vein=v)
        if k in('sprout',) and st>=1 or i=='sproutle' and st==2: [ball((.0+.13*math.cos(t),-.3,top+.16+.13*math.sin(t)),(.1,.07,.1),mat('#FF8FB1')) for t in[j*1.257 for j in range(5)]]; ball((0,-.37,top+.16),.07,mat('#FFE066')); g=None
    elif ears=='horns':
        h=mat('#FFE3A8',rough=.5,stripes=('Z',24,'#F0C878',0,.5))
        for q in(-1,1):
            if k=='twig': m=mat(dark(c,.35)); tube([(q*.3,0,top-.15),(q*.42,0,top+.25),(q*.62,0,top+.55)],[.1,.075,.03],m); tube([(q*.42,0,top+.2),(q*.24,-.02,top+.48)],[.055,.02],m); leaf(q*30,.34,.12,mat('#5CC46E'),(q*.6,0,top+.48)); leaf(q*75,.28,.1,mat('#74D486'),(q*.46,-.02,top+.22))
            elif k=='beetle': blend([tube([(q*.2,-.2,top-.12),(q*.5,-.35,top+.18),(q*.38,-.4,top+.5)],[.13,.11,.03])],mat(dark(c,.4),rough=.35),.02,2)
            else: tube([(q*(ew-.12),.0,e0+.05),(q*(ew+.1),.03,e0+.38),(q*(ew-.02),.0,e0+.66)],[.17,.12,.012],h)
    elif ears=='antenna':
        m=mat(dark(c,.35)); tip=mat(pc if a.get('pc') else {'moth':'#FFF3B0'}.get(k,'#FF8FB1'),emit=.12)
        for q in(-1,1):
            if k=='snail': blend([tube([(q*.42,-.45,top-.2),(q*.56,-.55,top+.26)],[.12,.085])],pl,.02,2); ball((q*.57,-.56,top+.34),.15,pl)
            elif k=='moth': tube([(q*.2,-.15,top-.08),(q*.32,-.2,top+.25),(q*.62,-.2,top+.5)],[.045,.045,.03],m); [tube([(q*(.32+.075*j),-.2,top+.24+.065*j),(q*(.30+.075*j),-.2,top+.42+.06*j)],[.03,.015],m) for j in range(4)]
            elif k=='fish': continue
            else: tube([(q*.26,-.1,top-.08),(q*.36,-.15,top+.28),(q*.56,-.18,top+.46)],[.05,.045,.04],m); ball((q*.58,-.19,top+.52),.13,tip)
        if k=='fish': tube([(-.1,-.0,top-.1),(-.1,-.1,top+.34),(.2,-.25,top+.62),(.55,-.35,top+.42)],[.065,.055,.05,.04],m); ball((.58,-.37,top+.26),.17,mat('#FFE27A',emit=1.1,bump=0)); 
    elif ears=='crest':
        col={'blazewing':'#FFC83D','fwooper':'#FF5D8F','mapleowl':'#D9502A','lanternfin':dk}.get(i,dk); m=mat(col)
        if k=='owl':
            for q in(-1,1): ear(q,[(.42,-.05,top-.28),(.56,-.05,top+.06),(.76,-.05,top+.36)],[.27,.19,.02],dm)
            if i=='mapleowl': leaf(-30,.34,.13,m,(0,-.35,top-.12)); leaf(0,.44,.13,m,(0,-.35,top-.12)); leaf(30,.34,.13,m,(0,-.35,top-.12))
        elif k in('quills',): 
            for x,l in((-.24,.32),(0,.42),(.24,.32)): tube([(x,-.32,top-.15),(x*1.7,-.42,top+l)],[.13,.012],mat(dk))
        elif k in('lizard','fish'): 
            for y,h in((-.2,.34),(.12,.42),(.42,.36)): o=lathe([(.17,-.1),(.01,h)],m,(0,y,top-.05)); o.scale=(.5,1,1); 
            for q in(-1,1): blend([tube([(q*.25,.0,top-.1),(q*.36,.05,top+.26)],[.14,.015])],m,.02,2)
        elif k=='frog':
            for t in(-40,-14,14,40): leaf(t,.46,.1,mat('#4CB85F'),(0,.05,top-.05))
        else: [blend([tube([(x*.4,-.12,top-.12),(x,-.12,top+l*.55),(x*2+.05,-.06,top+l)],[.13,.13,.015])],m,.02,2) for x,l in((-.2,.36),(0,.52),(.2,.38))]
    elif ears=='fin':
        blend([tube([(-.05,.05,top-.2),(.0,.1,top+.16),(.22,.22,top+.36)],[.24,.18,.03]),tube([(0,.35,top-.25),(.12,.42,top+.12)],[.2,.04])],dm,.025,3)
    if k=='squirrel':     # a little acorn cap
        m=mat('#8A5A33',bump=.9,noise=22); lathe([(.02,-.02),(.44,-.03),(.47,.04),(.40,.18),(.22,.29),(.02,.33)],m,(0,-.22,top-.12)); tube([(0,-.22,top+.18),(.05,-.24,top+.36)],[.055,.04],m); g=g if st==2 else None
    if i=='clovercub':
        m=mat(g); b=(.0,-.35,top-.02); tube([(0,-.3,top-.2),(0,-.35,top+.12)],[.04,.035],mat('#2F8F49'))
        if st<2: [blend([ball((.0+.15*math.cos(t),-.4,top+.24+.15*math.sin(t)),(.13,.07,.13))],m,.018,2) for t in[math.pi/4+j*math.pi/2 for j in range(4)]]; g=None
    if i=='humplet' and st: pass
    if a.get('crown'): 
        z=top-.10 if k not in('frog','shroom') else top-(.0 if k=='shroom' else .16); crown(z,.92 if k!='shroom' else .8,-.12)
    # ---- things stuck on the front
    if g:
        if k=='fish' and i=='pearlwhirl' : p,n=surf(0,top-.3); ball(p,.15,mat('#FFFFFF',gloss=True))
        else: gem(top-.30 if k not in('shroom',) else ez+.3,g,.95 if sh!='long' else .85)
    q3=((-.62,.95),(.64,1.08),(.48,.58)) if sh not in('long','tall') else ((-.78,.72),(.8,.8),(.6,.42)) if sh=='long' else ((-.42,.42),(.42,.48),(.58,2.22))
    if sh=='tall' and k in('owl','bird','griff'): q3=((-.52,.86),(.52,.92),(.58,2.22))
    if pat=='stars' : [star(.15 if j<2 else .11,mat(pc,emit=.12),*on(lambda p,r:(p,r),x,z,.01),.05) for j,(x,z) in enumerate(q3)]
    if pat=='hearts' and k!='mitten': [heart(.14 if j<2 else .1,mat(pc),*on(lambda p,r:(p,r),x,z,.01),.05) for j,(x,z) in enumerate(q3)]
    if pat=='keys' and k!='turtle':
        w=mat('#FFFFFF',rough=.5); n=0
        for r in(0,1):
            for x in(-.16,.16): p,nn=surf(x,1.0-.33*r); rbox(.27,.27,(w,mat('#FFE9A8',rough=.5),mat('#CFE8FF',rough=.5))[n%3],tuple(p+nn*.03),.12,face(nn),.06); n+=1
    if k=='beetle':
        for q in(-1,1):
            for x,z,r in((.74,1.25,.17),(.80,.80,.13),(.52,2.02,.13)):
                if pat=='spots' or i=='ladybop' and pat!='hearts': p,n=surf(q*x,z if z<top-.15 else top-.3); ball(p,(r,r*.35,r),mat(pc),face(n))
        if i=='ladybop': pass
    if k=='bee': o=lathe([(.15,0),(.01,.36)],mat(INK),(tx+.12,.15,.62)); o.rotation_euler=(0,2.0,0)
    if k=='roo': p,n=surf(0,.72); tube([tuple(surf(x,.86-.18*(1-(x/.36)**2))[0]) for x in(-.36,-.2,0,.2,.36)],[.03,.045,.05,.045,.03],mat(dark(c,.15)))
    if k=='griff':
        for q in(-1,1): ear(q,[(ew-.05,.05,e0),(ew+.08,.05,e0+.36)],[.15,.02],pl)
    # ---- face
    if k=='frog':
        for q in(-1,1): eye(q,0,0,ek,'#C98A1E' if i=='tidetoad' else '#D98A1E',.95,Vector((q*.5,-.44,top-.05)))
        ez2=ez-.02; mz=ez-.12; [ball(tuple(surf(q*.07,ez+.08)[0]),(.022,.02,.022),mat(dark(c,.5))) for q in(-1,1)]; P_=lambda x,dz:tuple(surf(x,mz+dz)[0]+Vector((0,-.01,0))); tube([P_(-.46,.06),P_(-.24,-.08),P_(0,-.02 if mo=='w' else -.1),P_(.24,-.08),P_(.46,.06)],[.012,.026,.028,.026,.012],mat('#2A3A22'))
        return finish(st)
    s=1.0 if k!='owl' else 1.12; s=1.05 if k in('puff','jelly','squid') else s; x=X if sh!='tall' else .38; x={'fish':.5,'seal':.42,'dragon':.44,'camel':.44}.get(k,x)
    for q in(-1,1): eye(q,x,ez,ek,{'owl':'#D98A1E','cat':'#3E8E5A','bird':'#C2410C' if hue[0]>hue[2] else iris}.get(k,iris),s)
    if mo=='beak': beak(ez-.2,s=1.05 if k!='griff' else 1.35,hook=k in('owl','griff'))
    elif k in('bear','pup','cat','fox','otter','mouse','deer','camel','squirrel','mole','roo','mitten','seal','bunny','snout'):
        nc={'bunny':'#E8788C','cat':'#E8788C','mouse':'#E8788C','mitten':'#E8788C','mole':'#FF8FA8','squirrel':'#6B3A24','camel':'#8A5A33','snout':'#E8A0B0'}.get(k,'#241519')
        if i=='jinglefawn': nc='#E03A3A'
        nz=mz+.12 if k!='snout' else mz-.0
        if k!='snout': snoot(nz,nc,{'mole':1.5,'pup':1.15,'seal':1.05,'bear':1.05,'bunny':.75,'cat':.75,'mouse':.75,'mitten':.75}.get(k,.95))
        else: p,_=surf(0,mz-.04); ball((0,p.y+.0,mz-.02),(.15,.09,.12),mat(nc,gloss=True))
        if k!='snout': mouth(mo or ('w' if k in('cat','bunny') else None),mz-.02 if mo!='o' else mz-.05,.11)
        else: mouth(None,mz-.26,.12)
        if k in('cat','seal','otter','mouse','mitten'): whisk(mz,'#5A5F70' if not white else '#7A86A8')
        if k in('bunny','squirrel','mouse') and mo!='o':
            for x in(-.035,.035): p,_=surf(x,mz-.13); rbox(.062,.1,mat('#FFFFFF',gloss=True),(x,p.y-.01,mz-.13),.03,r=.02)
    else: mouth(mo,mz+.02 if k!='dragon' else mz-.02,.14 if k not in('fish','dragon') else .17)
    if k=='dragon':
        for q in(-1,1): p,_=surf(q*.13,mz+.14); ball(p,(.035,.03,.03),dm)
    finish(st)
def surfy(P,z):       # front of the rough shapes at height z on the middle line
    dg=bpy.context.view_layer; dg.update(); y=0
    for o in P:
        M=o.matrix_world.inverted(); a_=M@Vector((0,-6,z)); d=(M.to_3x3()@Vector((0,1,0))).normalized(); ok,p,n,_=o.ray_cast(a_,d)
        if ok: y=min(y,(o.matrix_world@p).y)
    return y
def finish(st,mid=False):       # make it fit the 120 x 120 box, first forms a little smaller
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); X=0;Z=0;lo=9;hi=-9; e=math.radians(5)
    for o in bpy.data.objects:
        if o.type!='MESH': continue
        for v in o.bound_box: w=o.matrix_world@Vector(v); X=max(X,abs(w.x)); lo=min(lo,w.x); hi=max(hi,w.x); Z=max(Z,w.z*math.cos(e)+max(w.y,-.2)*0)
    cx=(lo+hi)/2 if mid else 0; X=(hi-lo)/2 if mid else X
    f=max((1.14,1.06,1.0)[st],X/1.69,Z/3.18); cam=bpy.context.scene.camera; cam.data.ortho_scale=120/35*f; cz=(116-60)/35*f; cam.location=(cx,-30*math.cos(e),cz+30*math.sin(e)); print('fit',round(f,2),flush=True)
def job(n): reset('pet'); build(n); layer('cr_'+n)
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or list(DATA):
        try: job(n)
        except Exception: print('FAIL',n); traceback.print_exc()
