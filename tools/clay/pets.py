import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng import *
HZ=1.95; WHITE='#F6F5F3'; DARK='#3B4256'
def eyes(x=.37,y=-.74,z=HZ+.04,s=1,iris='#5B3218',tilt=.3):
    dk=mat('#17131C',gloss=True); w=mat('#FFFFFF',emit=.6,bump=0,sheen=0); ir=mat(iris,gloss=True)
    for q in(-1,1):
        ball((q*x,y,z),(.185*s,.09*s,.22*s),dk,(0,0,q*tilt)); ball((q*x,y-.045*s,z-.055*s),(.13*s,.055*s,.14*s),ir,(0,0,q*tilt)); ball((q*x,y-.075*s,z-.03*s),(.08*s,.035*s,.095*s),dk,(0,0,q*tilt))
        ball((q*x-.055*s,y-.105*s,z+.08*s),(.055*s,.02*s,.06*s),w); ball((q*x+.06*s,y-.1*s,z-.11*s),(.026*s,.012*s,.028*s),w)
def smile(y,z,w=.12,c='#3A1D26'):
    m=mat(c)
    for q in(-1,1): tube([(0,y,z),(q*w*.45,y,z-w*.62),(q*w,y+.02,z-w*.35),(q*w*1.25,y+.05,z+w*.1)],[.02,.024,.022,.012],m)
def nose(y,z,c='#241519',s=1): ball((0,y,z),(.095*s,.07*s,.07*s),mat(c,gloss=True))
def blush(z=HZ-.26,x=.58,c='#FF6B7E',st=.45): return [((q*x,-.75,z),(.2,.45,.13),1,c,st) for q in(-1,1)]
def body(m,big=1,y=.05): return blend([ball((0,y,.72),(.68*big,.62*big,.70)),ball((0,.02,1.15),(.46*big,.42*big,.42))],m,.03,8)
def skull(m,cheeks=.46,muzzle=0,w=.86,h=.70,extra=()):
    P=[ball((0,-.08,HZ),(w,.72,h)),ball((-.42,-.22,HZ-.2),(cheeks,.42,.36)),ball((.42,-.22,HZ-.2),(cheeks,.42,.36)),*extra]
    if muzzle: P.append(ball((0,-.62,HZ-.24),(.27*muzzle,.3,.2*muzzle)))
    return blend(P,m,.03,8)
def paws(m,toe=None,front=True,hm=None):
    for q in(-1,1):
        if front: blend([tube([(q*.27,-.42,.85),(q*.29,-.55,.5),(q*.29,-.6,.14)],[.2,.17,.17]),ball((q*.29,-.68,.12),(.2,.24,.13))],toe or m,.025,4)
        blend([ball((q*.62,-.1,.3),(.27,.4,.3)),ball((q*.64,-.42,.12),(.2,.28,.13))],hm or m,.025,4)
def arms(m,z=.92,x=.62):          # little arms resting at the sides
    for q in(-1,1): blend([tube([(q*.5,-.15,z+.18),(q*x,-.42,z),(q*(x-.12),-.6,z-.12)],[.17,.15,.13])],m,.025,3)
def feet(m,x=.36):
    for q in(-1,1): blend([ball((q*x,-.5,.13),(.25,.36,.15))],m,.025,3)
def ear(q,pts,rad,m,inner=None,flat=.55,vox=.025):
    e=blend([tube([(q*x,y,z) for x,y,z in pts],rad)],m,vox,4); e.scale=(1,flat,1)
    if inner: i=tube([(q*x,y-.17*flat/.55,z) for x,y,z in inner[0]],inner[1],inner[2]); i.scale=(1,.6,1); i.location=(0,-.04,0)
def tail(pts,rad,m,vox=.03): return blend([tube(pts,rad)],m,vox,4)
def roundear(q,x,z,r,m,mi,y=.0):
    e=ball((q*x,y,z),(r,r*.55,r),m); ball((q*x,y-r*.42,z-.01),(r*.6,r*.25,r*.6),mi)
def tummy(c,z=.62,w=.44,h=.52,st=1): return [((0,-.95,z),(w,.75,h),.22,c,st)]
def pet(k):
    f=T(); dk=T(.55); lt=T(.55,.45); cr='#FFF1DE'; pk=mat('#FFB3C7')
    def cam_ok(): pass
    if k=='fox':
        bl=[((q*.5,-.85,HZ-.33),(.56,.62,.36),.18,cr,1) for q in(-1,1)]+[((0,-1.05,HZ-.3),(.3,.5,.26),.2,cr,1)]
        body(mat(f,blobs=tummy(cr,.95,.46,.62))); skull(mat(f,blobs=bl),muzzle=1)
        for q in(-1,1): ear(q,[(.5,.02,HZ+.38),(.58,.02,HZ+.75),(.70,.02,HZ+1.18)],[.34,.26,.03],mat(f,blobs=[((q*.7,0,HZ+1.2),(.4,.6,.38),.2,'#4A2A22',1)]),([(.5,.03,HZ+.45),(.58,.02,HZ+.72),(.66,.07,HZ+.98)],[.17,.15,.02],mat('#FFC9B0')))
        toe=mat(f,blobs=[((0,-.65,.05),(1.2,.8,.42),.2,'#4A2A22',1)]); paws(mat(f),toe); tail([(.35,.45,.3),(.95,.5,.25),(1.38,.42,.65),(1.42,.32,1.25),(1.5,.28,1.85)],[.14,.26,.38,.34,.02],mat(f,blobs=[((1.52,.28,1.62),(.62,.8,.5),.18,cr,1)]))
        nose(-.93,HZ-.14); smile(-.885,HZ-.27,.13); eyes()
    elif k=='kitten':
        m=mat(f,blobs=blush()+[((0,-.95,HZ-.28),(.3,.42,.2),.4,cr,1)]+[((x,-.5,HZ+.62),(.07,.6,.24),.4,dk,1) for x in(-.2,0,.2)]); body(mat(f,blobs=tummy(cr))); skull(m,muzzle=.9); paws(mat(f),mat(f,blobs=[((0,-.65,.02),(1.2,.8,.26),.2,cr,1)]))
        for q in(-1,1): ear(q,[(.48,.02,HZ+.36),(.56,.02,HZ+.66),(.66,.02,HZ+.98)],[.33,.24,.03],mat(f),([(.48,.03,HZ+.42),(.55,.02,HZ+.64),(.62,.07,HZ+.84)],[.17,.14,.02],pk))
        tail([(.4,.45,.25),(1.0,.45,.2),(1.32,.4,.6),(1.2,.35,1.1),(1.38,.3,1.5)],[.13,.14,.14,.13,.11],mat(f,stripes=('Z',9,dk,0,.45)))
        nose(-.905,HZ-.15,'#E8788C',.8); smile(-.875,HZ-.25,.12); eyes(iris='#3E8E5A'); wm=mat('#FFFFFF')
        for q in(-1,1):
            for d in(-1,1): tube([(q*.55,-.74,HZ-.24+d*.05),(q*1.02,-.6,HZ-.22+d*.11)],[.018,.007],mat('#5A4A4A'))
    elif k=='puppy':
        m=mat(f,blobs=blush()+[((0,-1.0,HZ-.24),(.4,.5,.36),.25,cr,1),((0,-.8,HZ+.35),(.13,.6,.5),.3,cr,1)]); body(mat(f,blobs=tummy(cr,.8,.4,.6))); skull(m,muzzle=1.2); paws(mat(f),mat(f,blobs=[((0,-.65,.02),(1.2,.8,.3),.2,cr,1)]))
        for q in(-1,1): ear(q,[(.55,.0,HZ+.55),(.92,-.05,HZ+.42),(1.05,-.1,HZ-.1),(.98,-.12,HZ-.42)],[.16,.26,.28,.16],mat(dk),None,.62)
        tail([(.4,.45,.3),(.95,.45,.4),(1.2,.4,.85),(1.12,.35,1.15)],[.13,.14,.12,.05],mat(f)); nose(-.965,HZ-.13,s=1.2); smile(-.93,HZ-.29,.14); eyes(); blend([ball((0,-.93,HZ-.46),(.09,.05,.1))],mat('#FF8A9B'),.012,1)
    elif k=='bunny':
        m=mat(f,blobs=blush(st=.6)+[((0,-.95,HZ-.28),(.32,.42,.2),.4,WHITE,1)]); body(mat(f,blobs=tummy(WHITE))); skull(m,muzzle=.8); paws(mat(f))
        for q in(-1,1): ear(q,[(.3,.05,HZ+.45),(.36,.05,HZ+.85),(.46,.02,HZ+1.12),(.48,.0,HZ+1.27)],[.17,.23,.19,.03],mat(f),([(.32,.05,HZ+.62),(.37,.02,HZ+.86),(.45,.04,HZ+1.15)],[.07,.115,.03],pk))
        blend([ball((.8,.45,.45),.3)],mat(WHITE),.025,2); nose(-.895,HZ-.16,'#E8788C',.75); smile(-.87,HZ-.25,.11); eyes(); 
        for x in(-.035,.035): rbox(.06,.1,mat('#FFFFFF',gloss=True),(x,-.885,HZ-.39),.03,r=.02)
    elif k=='hamster':
        m=mat(f,blobs=[((q*.6,-.7,HZ-.28),(.42,.6,.32),.25,cr,1) for q in(-1,1)]+blush(HZ-.3,.66)+[((0,-1,HZ-.28),(.35,.5,.26),.3,cr,1)]); body(mat(f,blobs=tummy(cr,.7,.5,.62)),1.1); skull(m,.54,.9,.92,.68); arms(mat(f)); feet(mat('#FFB9A8'),.34)
        for q in(-1,1): roundear(q,.62,HZ+.62,.24,mat(f),pk)
        nose(-.9,HZ-.14,'#E8788C',.75); smile(-.875,HZ-.24,.11); eyes(); ball((0,-.72,.72),(.1,.08,.14),mat('#8A5A33')); 
    elif k=='turtle':
        sh=mat('#3E9B50',blobs=[((0,-.4,2.2),(.01,.01,.01),1,'#5CC26E',1)]); blend([ball((0,.38,.95),(1.12,.62,.98))],mat('#47A65A',bump=.4),.03,3); o=vring(1.04,.13,mat('#E8D48A'),(0,.12,.95),rz=.92)
        for x,z in((-.72,1.45),(.72,1.45),(0,1.75),(-.9,.8),(.9,.8)): ball((x,.0,z),(.24,.2,.24),mat('#6BCB7D'))
        body(mat(f,blobs=tummy('#F6E7A8',.72,.5,.62)),.95); skull(mat(f,blobs=blush()),.44,.7); arms(mat(f)); feet(mat(f),.4); smile(-.87,HZ-.28,.16); eyes(iris='#7A4A1E')
        for q in(-1,1): ball((q*.07,-.885,HZ-.13),(.022,.02,.022),mat('#2F6B3C'))
    elif k=='panda':
        b=mat(DARK); m=mat(f,blobs=[((q*.38,-.8,HZ+.0),(.31,.5,.34),.2,DARK,1) for q in(-1,1)]+blush(HZ-.32,.64)); body(mat(f,blobs=[((0,0,1.35),(.9,.9,.24),.15,DARK,1)])); skull(m,.5,.9); arms(b); feet(b,.4)
        for q in(-1,1): blend([ball((q*.64,-.1,.3),(.27,.4,.3))],b,.025,3); ball((q*.63,.02,HZ+.58),(.27,.17,.27),b)
        nose(-.91,HZ-.17); smile(-.885,HZ-.28,.12); eyes(s=.92)
    elif k=='owl':
        m=mat(f,blobs=[((q*.36,-.8,HZ+.02),(.42,.7,.44),.12,WHITE,1) for q in(-1,1)]); body(mat(f,blobs=tummy(lt,.75,.5,.65)),1.05); skull(m,.42); wg=mat(dk)
        for q in(-1,1): blend([tube([(q*.6,.0,1.3),(q*.86,-.08,.95),(q*.74,-.05,.4)],[.16,.27,.05])],wg,.025,3); ear(q,[(.42,-.05,HZ+.48),(.56,-.05,HZ+.75),(.72,-.05,HZ+1.02)],[.24,.17,.02],wg); 
        for q in(-1,1):
            for t in(-.1,0,.1): ball((q*.3+t,-.62,.07),(.055,.18,.07),mat('#FFA94D'))
        for r,(z,n) in enumerate(((.98,3),(.78,4),(.58,3))): 
            for i in range(n): x=(i-(n-1)/2)*.2; tube([(x-.06,-.58+abs(x)*.12-.02*(z<.9)-.05,z+.04),(x,-.6+abs(x)*.12-.05,z-.03),(x+.06,-.58+abs(x)*.12-.05,z+.04)],.018,wg)
        blend([tube([(0,-.8,HZ-.06),(0,-.98,HZ-.14),(0,-.95,HZ-.3)],[.13,.1,.015])],mat('#FFA94D'),.018,2); eyes(x=.36,s=1.1,iris='#D98A1E')
    elif k=='dragon':
        Y='#FFE79A'; m=mat(f,blobs=blush(HZ-.3,.56)); d=mat(dk); horn=mat('#FFD766'); blend([ball((0,.05,.74),(.68,.62,.70)),ball((0,.02,1.2),(.46,.42,.4)),tube([(.3,.4,.3),(.95,.45,.12),(1.35,.2,.2),(1.52,-.05,.55)],[.34,.26,.17,.05])],mat(f,blobs=[((0,-.95,.78),(.42,.75,.58),.08,Y,1)]),.03,8)
        blend([ball((0,-.08,HZ),(.84,.74,.72)),ball((0,-.45,HZ-.24),(.52,.45,.34))],m,.03,8)
        for q in(-1,1):
            tube([(q*.42,.05,HZ+.5),(q*.56,.08,HZ+.82),(q*.44,.05,HZ+1.08)],[.16,.12,.015],horn); ball((q*.14,-.905,HZ-.12),(.035,.03,.03),d); blend([ball((q*.33,-.55,.12),(.23,.34,.14)),ball((q*.42,-.2,.3),(.3,.34,.3))],mat(f),.025,4); blend([tube([(q*.42,-.25,1.12),(q*.6,-.52,.98),(q*.5,-.72,.95)],[.15,.12,.12])],mat(f),.025,3)
            wing(q,mat('#FFC46B'),d)
        for y,z,r in((.1,HZ+.74,.15),(.45,HZ+.6,.14)): tube([(0,y,z-.12),(0,y+.04,z+.05),(0,y+.12,z+.22)],[r,r*.7,.01],horn)
        smile(-.885,HZ-.34,.15); eyes(iris='#B4561E',s=1.05)
    elif k=='unicorn':
        a,b=mat('#B197FC'),mat('#FF8FB1'); body(mat(f)); skull(mat(f,blobs=blush(st=.6)+[((0,-1.05,HZ-.32),(.42,.5,.28),.4,'#FFE3EC',1)]),.42,1.5); paws(mat(f),mat(f,blobs=[((0,-.65,.02),(1.2,.8,.24),.12,'#CDB8FF',1)]))
        for q in(-1,1): ear(q,[(.5,.02,HZ+.4),(.58,.02,HZ+.66),(.66,.02,HZ+.92)],[.2,.16,.02],mat(f),([(.51,.03,HZ+.46),(.57,.02,HZ+.64),(.62,.06,HZ+.8)],[.1,.09,.02],pk))
        o=lathe([(.16*(1-i/12)+.012,.62*i/12) for i in range(13)],mat('#FFD766',stripes=('Z',34,'#F0B429',0,.5)),(0,-.42,HZ+.58)); o.rotation_euler=(.3,0,0)
        blend([tube([(.05,-.35,HZ+.72),(-.3,-.62,HZ+.62),(-.62,-.62,HZ+.28),(-.88,-.4,HZ-.15)],[.17,.21,.18,.02])],a,.022,3); blend([tube([(.0,.1,HZ+.72),(.62,.1,HZ+.6),(1.0,.12,HZ-.05),(.86,.1,HZ-.75)],[.2,.26,.24,.03])],b,.025,3); blend([tube([(-.1,.15,HZ+.7),(-.75,.2,HZ+.5),(-1.02,.2,HZ-.1),(-.84,.15,HZ-.6)],[.2,.24,.2,.03])],b,.025,3)
        tail([(.4,.45,.4),(.95,.45,.62),(1.3,.4,.5),(1.42,.35,.12)],[.14,.27,.22,.03],a); tail([(.4,.5,.45),(1.0,.5,.95),(1.45,.45,.85),(1.6,.4,.45)],[.12,.22,.19,.03],b)
        for q in(-1,1): ball((q*.12,-1.0,HZ-.24),(.03,.025,.035),mat('#D98FA5'))
        smile(-1.0,HZ-.4,.11); eyes(iris='#6A4AC2',s=1.05)
    elif k=='penguin':
        m=mat(f,blobs=[((q*.34,-.85,HZ-.02),(.46,.75,.46),.1,WHITE,1) for q in(-1,1)]+[((0,-.95,HZ-.3),(.56,.6,.36),.1,WHITE,1)]+blush(HZ-.28,.56)); body(mat(f,blobs=tummy(WHITE,.72,.56,.78)),1.05); skull(m,.42)
        for q in(-1,1): blend([tube([(q*.52,.0,1.28),(q*.86,-.1,.98),(q*1.0,-.12,.55)],[.14,.19,.05])],mat(f),.025,3)
        feet(mat('#FFA94D'),.32); blend([tube([(0,-.78,HZ-.12),(0,-1.02,HZ-.17)],[.13,.03])],mat('#FFA94D'),.018,2); eyes(s=.95)
    elif k=='lamb':
        w=mat(f,bump=.5); fc=mat('#FFE9DA',blobs=blush(st=.5)); P=[ball((.62*math.cos(a)*math.cos(e),.05+.56*math.sin(a)*math.cos(e),.78+.6*math.sin(e)),.27) for e in(-.6,-.05,.5) for a in[i*math.pi/4+e for i in range(8)]]+[ball((0,.05,.78),.62)]; blend(P,w,.03,2)
        skull(fc,.42,.9,.78,.64); blend([ball((.72*math.sin(a),.05,HZ+.05+.68*math.cos(a)),.27) for a in[i*.42-1.9 for i in range(10)]]+[ball((x,-.42,HZ+.62),.24) for x in(-.4,-.02,.36)]+[ball((0,.25,HZ+.1),.75)],w,.028,2)
        for q in(-1,1): blend([tube([(q*.72,-.15,HZ+.12),(q*1.02,-.15,HZ+.05),(q*1.18,-.15,HZ-.12)],[.12,.16,.09])],mat('#4A4F63'),.02,3)
        feet(mat('#4A4F63'),.32); nose(-.87,HZ-.16,'#C9737F',.75); smile(-.85,HZ-.26,.11); eyes()
    elif k=='monkey':
        tn='#F3D3B5'; m=mat(f,blobs=[((q*.27,-.85,HZ+.05),(.38,.7,.36),.12,tn,1) for q in(-1,1)]+[((0,-.95,HZ-.3),(.55,.6,.34),.12,tn,1)]+blush(HZ-.27,.52)); body(mat(f,blobs=tummy(tn,.7,.42,.5))); skull(m,.42,1.2); arms(mat(f)); feet(mat(tn),.38)
        for q in(-1,1): roundear(q,.95,HZ+.05,.28,mat(f),mat(tn))
        tail([(.4,.45,.3),(1.05,.45,.2),(1.4,.4,.7),(1.2,.38,1.2),(.98,.36,1.0),(1.15,.36,.85)],[.1,.1,.1,.095,.09,.07],mat(f)); ball((0,-.93,HZ-.14),(.07,.04,.04),mat('#8A5A3C')); smile(-.92,HZ-.28,.17); eyes(x=.31,s=.95)
        blend([tube([(-.1,-.35,HZ+.68),(.0,-.4,HZ+.9),(.12,-.42,HZ+.98)],[.14,.09,.01])],mat(f),.02,2)
    elif k=='koala':
        li=mat(lt); body(mat(f,blobs=tummy(lt,.72,.44,.55))); skull(mat(f,blobs=blush(HZ-.3,.6)),.46,.8); arms(mat(f)); feet(mat(f),.38)
        for q in(-1,1): blend([ball((q*(.92+.1*math.cos(a)),.02,HZ+.38+.12*math.sin(a)),(.3,.2,.3)) for a in(0,1.6,3.1,4.7)],mat(f),.025,2); blend([ball((q*.93,-.17,HZ+.36),(.22,.1,.22))],li,.02,2)
        blend([ball((0,-.86,HZ-.1),(.16,.13,.22))],mat('#3B4256',gloss=True),.018,2); smile(-.87,HZ-.38,.11); eyes(x=.4)
    elif k=='axolotl':
        g=mat('#FF6B95'); body(mat(f,blobs=tummy(lt,.72,.42,.55))); skull(mat(f,blobs=blush(HZ-.24,.62)),.52,0,.98,.62); arms(mat(f)); feet(mat(f),.38)
        for q in(-1,1):
            for z,dz,l in((.32,.42,.5),(.05,.1,.58),(-.2,-.2,.48)): blend([tube([(q*.82,.05,HZ+z*.9),(q*(.82+l*.6),.02,HZ+z+dz*.6),(q*(.82+l),0,HZ+z+dz)],[.11,.09,.04])]+[ball((q*(.86+l*t),-.03,HZ+z*.95+dz*t+s_*.09),(.07,.05,.07)) for t in(.35,.65,.95) for s_ in(-1,1)],g,.018,1)
        tail([(.4,.4,.3),(1.0,.42,.35),(1.4,.35,.85),(1.5,.3,1.25)],[.25,.24,.2,.03],mat(f)); smile(-.83,HZ-.2,.2); eyes(x=.5,y=-.67,s=.85)
    elif k=='phoenix':
        ye=mat('#FFC83D'); re=mat('#FF5A36'); body(mat(f,blobs=tummy('#FFE0B2',.72,.46,.6))); skull(mat(f,blobs=blush()+[((q*.36,-.8,HZ+.02),(.36,.6,.38),.2,'#FFE7C7',1) for q in(-1,1)]),.42)
        for x,z,c in((-.16,.32,re),(0,.48,ye),(.18,.34,re)): blend([tube([(x*.5,-.1,HZ+.6),(x,-.1,HZ+.6+z*.6),(x*1.9+.06,-.05,HZ+.62+z*1.1)],[.12,.13,.015])],c,.02,2)
        for q in(-1,1): blend([tube([(q*.5,.05,1.25),(q*.95,.05,1.3),(q*1.3,.05,1.62-.32*i),(q*(1.5-.05*i),.05,1.9-.42*i)],[.12,.17,.13,.02]) for i in range(3)],ye,.025,2)
        for i,(p,c) in enumerate(zip(((1.45,1.3),(1.62,.75),(1.4,.25)),(ye,re,ye))): tail([(.35,.4,.35),(.9,.45,.3+.12*(2-i)),(p[0]-.15,.4,p[1]-.2),(p[0],.35,p[1]+.12)],[.12,.15,.15,.015],c,.025)
        for q in(-1,1):
            for t in(-.1,0,.1): ball((q*.28+t,-.62,.07),(.055,.18,.07),mat('#FFA94D'))
        blend([tube([(0,-.76,HZ-.08),(0,-.98,HZ-.14),(0,-.95,HZ-.27)],[.13,.1,.015])],mat('#FFB02E'),.018,2); eyes(iris='#C2410C')
    elif k=='hedgehog':
        sp=mat(dk); fc='#F8DFC6'; body(mat(fc),.98); skull(mat(fc,blobs=blush()),.44,1.1)
        import random; R=random.Random(4); P=[]
        for i in range(120):
            t=R.uniform(0,2*math.pi); u=R.uniform(-.55,1); s=math.sqrt(1-u*u); d=Vector((s*math.cos(t),s*math.sin(t),u))
            if d.y<-.32+max(0,(d.z-.45))*-1.4 or d.y<-.75: continue
            c=Vector((0,.05,HZ+.02)); P.append(tube([c+Vector((d.x*.72,d.y*.62,d.z*.6)),c+Vector((d.x*1.22,d.y*1.05,d.z*1.05))],[.13,.012],sp))
        for i in range(70):
            t=R.uniform(0,math.pi); u=R.uniform(-.6,.7); s=math.sqrt(1-u*u); d=Vector((s*math.cos(t),s*math.sin(t),u)); c=Vector((0,.1,.8)); P.append(tube([c+d*.55,c+Vector((d.x*1.05,d.y*.9,d.z*.95))],[.13,.012],sp))
        ball((0,.12,HZ+.06),(.84,.62,.68),sp); ball((0,.25,.8),(.68,.5,.66),sp)
        for q in(-1,1): roundear(q,.62,HZ+.36,.19,mat(fc),pk,-.3)
        arms(mat(fc)); feet(mat('#E8B99A'),.34); nose(-.95,HZ-.14); smile(-.9,HZ-.28,.12); eyes()
    elif k=='seal':
        blend([ball((0,.05,.62),(.78,.68,.58)),ball((0,.0,1.1),(.5,.45,.45)),tube([(.3,.4,.3),(.95,.5,.22),(1.35,.45,.38)],[.4,.25,.12])],mat(f,blobs=tummy(lt,.66,.5,.55)),.03,8); skull(mat(f,blobs=blush()+[((q*.15,-1.0,HZ-.27),(.22,.4,.18),.3,lt,1) for q in(-1,1)]),.46,1.2)
        for q in(-1,1): blend([tube([(q*.55,-.2,.75),(q*.85,-.42,.4),(q*1.08,-.5,.12)],[.18,.19,.09])],mat(dk),.025,3); blend([tube([(1.3,.42,.38),(1.5+.08*q,.36,.6+q*.16)],[.12,.1])],mat(dk),.022,2)
        nose(-.97,HZ-.13); smile(-.94,HZ-.27,.13); eyes(s=1.12)
        for q in(-1,1):
            for d in(-1,1): tube([(q*.3,-.88,HZ-.26+d*.04),(q*.72,-.8,HZ-.26+d*.11)],[.016,.006],mat('#5A5F70'))
    elif k=='redpanda':
        bd=mat('#5A3228'); m=mat(f,blobs=[((q*.52,-.8,HZ-.3),(.4,.6,.3),.18,cr,1) for q in(-1,1)]+[((0,-1.05,HZ-.3),(.32,.5,.26),.2,cr,1)]+[((q*.34,-.7,HZ+.42),(.19,.6,.12),.3,cr,1) for q in(-1,1)]); body(mat(f,blobs=tummy('#5A3228',.72,.52,.72))); skull(m,muzzle=1); arms(bd); feet(bd,.4)
        for q in(-1,1): ear(q,[(.55,.02,HZ+.36),(.68,.02,HZ+.62),(.82,.02,HZ+.86)],[.28,.24,.06],mat(cr),([(.56,.06,HZ+.44),(.67,.05,HZ+.62),(.76,.08,HZ+.78)],[.16,.14,.03],bd))
        tail([(.35,.45,.3),(1.0,.5,.25),(1.38,.42,.7),(1.36,.35,1.3),(1.5,.3,1.7)],[.16,.27,.31,.28,.06],mat(f,stripes=('Z',9.5,'#8A3B22',.6,.1))); nose(-.93,HZ-.14); smile(-.885,HZ-.27,.13); eyes()
    elif k=='toad':
        blend([ball((0,.05,.68),(.86,.68,.66)),ball((0,.0,1.15),(.62,.5,.4))],mat(f,blobs=tummy(lt,.6,.56,.52)),.03,8); m=mat(f,blobs=blush(HZ-.4,.74)); blend([ball((0,-.08,HZ-.12),(1.0,.74,.58)),ball((-.46,-.1,HZ+.36),(.36,.34,.36)),ball((.46,-.1,HZ+.36),(.36,.34,.36))],m,.03,6)
        for q in(-1,1): blend([ball((q*.72,-.15,.32),(.32,.42,.3)),ball((q*.8,-.48,.1),(.3,.3,.12))],mat(f),.025,4); blend([tube([(q*.5,-.3,.95),(q*.52,-.62,.5),(q*.42,-.72,.14)],[.16,.13,.14])],mat(f),.025,3); ball((q*.07,-.81,HZ-.02),(.025,.02,.025),mat('#4A6A2E'))
        for x,y,z,r in((-.58,-.42,.98,.08),(.62,-.4,1.02,.09),(-.86,-.36,HZ-.02,.07),(.87,-.36,HZ-.08,.07),(.0,-.6,HZ+.27,.08),(.17,-.62,HZ+.2,.05)): ball((x,y,z),r,mat(dk))
        tube([(-.62,-.56,HZ-.2),(-.3,-.79,HZ-.36),(.3,-.79,HZ-.36),(.62,-.56,HZ-.2)],[.015,.028,.028,.015],mat('#3A4A22')); eyes(x=.46,y=-.415,z=HZ+.36,s=.95,tilt=.15,iris='#C98A1E')
def wing(q,web,rib,big=1,root=(.42,.42,1.2)):
    r=Vector((q*root[0],root[1],root[2])); tips=[Vector((q*1.42,.55,2.05)),Vector((q*1.58,.55,1.45)),Vector((q*1.32,.5,.95))]; out=[]
    for i in range(3):
        out.append(tips[i]); 
        if i<2: out.append((tips[i]+tips[i+1])/2*.86+r*.14)
    vs=[r]+out; me=bpy.data.meshes.new('w'); me.from_pydata([tuple(v) for v in vs],[],[(0,i,i+1) for i in range(1,len(vs)-1)]); w=link(me); me.materials.append(web); s=w.modifiers.new('s','SOLIDIFY'); s.thickness=.05
    for t in tips: tube([r,(r+t)/2+Vector((0,0,.10)),t],[.10,.075,.03],rib)
# ---------- accessories: sit on the shared head and neck size ----------
def headstub(): return [ball((0,-.08,HZ),(.86,.72,.70)),ball((0,.05,.8),(.6,.55,.75))]
def acc(a):
    gold=mat('#FFD043'); w=mat(WHITE); ink=mat('#22252F'); NZ=1.34
    def neck(m,r=.09,z=NZ): return ring(.60,r,m,(0,-.05,z),ry=.60,n=24,tilt=.12)
    if a=='bow':
        p=mat('#FF5D8F'); x,z=.6,HZ+.62
        for q in(-1,1): blend([tube([(x,-.45,z),(x+q*.2,-.48,z+.07-q*.05),(x+q*.36,-.45,z+.05-q*.08)],[.05,.15,.18])],p,.016,2)
        ball((x,-.52,z),(.1,.09,.11),mat('#D93C6E'))
    elif a=='bandana':
        r=mat('#FF5C6C'); neck(r,.085); plate([(-.5,.05),(.5,.05),(0,-.52)],.09,r,(0,-.72,NZ-.08),(-.12,0,0),.04)
        for x,z in((-.2,-.08),(.18,-.1),(0,-.26)): ball((x,-.79+z*-.12,NZ-.08+z),(.045,.02,.045),w)
    elif a=='flower':
        y=mat('#FFD43B'); x,z=.58,HZ+.58
        for i in range(5): t=i*2*math.pi/5+.3; ball((x+.16*math.cos(t),-.5,z+.16*math.sin(t)),(.12,.07,.12),y)
        ball((x,-.57,z),(.1,.07,.1),mat('#FF8FB1'))
    elif a=='specs':
        for q in(-1,1): vring(.27,.04,ink,(q*.37,-.92,HZ+.04)); tube([(q*.64,-.9,HZ+.08),(q*.85,-.5,HZ+.1)],.034,ink)
        tube([(-.1,-.93,HZ+.06),(0,-.96,HZ+.1),(.1,-.93,HZ+.06)],.036,ink)
    elif a=='sunnies':
        g=mat('#1D2130',gloss=True)
        for q in(-1,1): rbox(.54,.46,g,(q*.37,-.97,HZ+.04),.09,(0,0,q*.18),.16); tube([(q*.6,-.92,HZ+.12),(q*.86,-.45,HZ+.12)],.035,ink)
        tube([(-.14,-1.0,HZ+.12),(.14,-1.0,HZ+.12)],.04,ink)
    elif a=='tophat': k=mat('#3B4256'); lathe([(.6,.0),(.63,.04),(.6,.08),(.4,.1),(.38,.4),(.42,.72),(.38,.75),(.02,.75)],k,(0,-.1,HZ+.56)); lathe([(.40,.1),(.43,.12),(.42,.25),(.38,.27)],mat('#FF5C6C'),(0,-.1,HZ+.56))
    elif a=='crown':
        n=6;N=n*8;r=.42;V=[]
        for ro,zz in((r,0),(r*1.12,1)):
            for i in range(N): t=2*math.pi*i/N-math.pi/2; f=abs(((i/8)%1)-.5)*2; V.append((ro*math.cos(t),-.12+ro*math.sin(t),HZ+.58+(.14+.3*f if zz else 0)))
        me=bpy.data.meshes.new('c'); me.from_pydata(V,[],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]); o=link(me); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05; me.materials.append(gold); ring(r,.05,gold,(0,-.12,HZ+.6))
        for i in range(n): t=2*math.pi*i/n-math.pi/2; ball((r*1.12*math.cos(t),-.12+r*1.12*math.sin(t),HZ+1.04),.05,mat('#FFE58A'))
        ball((0,-.12-r-.05,HZ+.68),(.06,.05,.06),mat('#FF5D8F',gloss=True))
    elif a=='bell': neck(mat('#E03131'),.075); ball((0,-.8,NZ-.2),.17,gold); ring(.165,.022,mat('#E0A500'),(0,-.8,NZ-.2)); ball((0,-.93,NZ-.28),(.04,.03,.04),ink)
    elif a=='partyhat': o=lathe([(.38*(1-i/8)+.03,.62*i/8) for i in range(9)],mat('#9775FA',stripes=('Z',22,'#FFD43B',1,.5)),(.1,-.1,HZ+.54)); ball((.1,-.1,HZ+1.18),.09,mat('#FF5D8F')); ring(.38,.045,mat('#FFD43B'),(.1,-.1,HZ+.56))
    elif a=='petscarf' or a.startswith('housescarf'):
        A,B=dict(petscarf=('#4C8DFF','#FFFFFF'),housescarfG=('#A6262C','#F2C14E'),housescarfH=('#F2C14E','#3A3A3A'),housescarfR=('#2350A8','#C08A4E'),housescarfS=('#1E7B4A','#C9D1D9'))[a if a!='housescarf' else 'housescarfG']
        ring(.6,.13,mat(A,bump=.6,stripes=('ANG',7,B,.4,.35)),(0,-.05,NZ),ry=.6,n=24,tilt=.12); tube([(.2,-.68,NZ-.05),(.26,-.8,NZ-.25),(.28,-.84,NZ-.6)],[.1,.12,.13],mat(A,bump=.6,stripes=('Z',24,B,.2,.3)))
    elif a=='cape':
        r=mat('#E03131'); blend([tube([(x*.45,.3,NZ),(x*.95,.45,.8),(x*1.22,.4,.12)],[.09,.14,.16]) for x in(-1,-.7,-.35,0,.35,.7,1)],r,.03,3)
    elif a=='capef': neck(mat('#E03131'),.075); ball((0,-.7,NZ-.06),(.1,.06,.1),gold)
    elif a=='gradcap': k=mat('#3B4256'); lathe([(.45,.0),(.47,.03),(.42,.25),(.02,.27)],k,(0,-.1,HZ+.52)); plate([(-.75,0),(0,-.62),(.75,0),(0,.62)],.07,mat('#2B2F45'),(0,-.12,HZ+.84),(-math.pi/2+.2,0,0)); tube([(0,-.14,HZ+.89),(.42,-.34,HZ+.86),(.56,-.38,HZ+.75),(.57,-.39,HZ+.55)],.025,gold); ball((.57,-.39,HZ+.5),(.05,.05,.09),gold); ball((0,-.14,HZ+.9),.05,gold)
    elif a=='petwizhat':
        lathe([(.72,0),(.74,.03),(.7,.07),(.46,.1),(.36,.32),(.2,.58),(.04,.75),(.01,.76)],mat('#7A55EE'),(0,-.1,HZ+.54),bend=lambda v:(v[0]+.22*max(0,v[2]-.2)**2,v[1],v[2])); lathe([(.47,.08),(.485,.1),(.46,.2),(.42,.21)],mat('#5F3DC4'),(0,-.1,HZ+.54))
        for x,z,r,y in((-.1,.33,.09,-.38),(.12,.5,.065,-.29)): star(r,mat('#FFE066'),(x,-.1+y,HZ+.54+z),(-.3,0,x),.04)
    elif a=='petpack':
        o=mat('#FF922B'); d=mat('#E8590C')
        for q in(-1,1): tube([(q*.38,-.3,1.42),(q*.42,-.62,1.1),(q*.44,-.55,.7)],.06,d)
        blend([ball((.86,.15,1.0),(.34,.3,.44))],o,.025,3); rbox(.32,.22,d,(.94,-.17,.88),.1,(0,0,.3)); ring(.1,.03,d,(.86,.1,1.46))
    elif a=='petmedal':
        for q in(-1,1): tube([(q*.4,-.4,NZ+.05),(q*.22,-.7,NZ-.15),(0,-.76,NZ-.4)],.045,mat('#4C8DFF'))
        disc(.19,mat('#FFC83D'),(0,-.8,NZ-.52),.09); star(.1,w,(0,-.87,NZ-.52),depth=.03)
    elif a=='bowtie':
        r=mat('#E03131'); neck(mat('#C22525'),.04)
        for q in(-1,1): blend([tube([(0,-.74,NZ-.1),(q*.2,-.76,NZ-.08),(q*.36,-.7,NZ-.07)],[.06,.13,.18])],r,.016,2)
        ball((0,-.8,NZ-.1),(.09,.08,.1),mat('#A61E1E'))
    elif a=='ninjascarf':
        k=mat('#3A4048'); ring(.6,.12,k,(0,-.05,NZ),ry=.6,n=24,tilt=.12)
        for x,z in((1.15,.75),(1.05,.45)): blend([tube([(.5,-.35,NZ),(.85,-.3,NZ-.1),(x,-.25,z)],[.09,.12,.13])],mat('#4A515C') if z<.5 else k,.02,2)
    elif a=='petphones':
        b=mat('#4C8DFF'); tube([(.98*math.cos(math.radians(t)),-.08,HZ+.02+.86*math.sin(math.radians(t))) for t in range(0,181,15)],.06,b)
        for q in(-1,1): blend([ball((q*.98,-.1,HZ-.02),(.15,.27,.3))],b,.02,2); ball((q*.89,-.12,HZ-.02),(.11,.25,.28),mat('#2F6BDD'))
    elif a=='petbeanie':
        lathe([(.5,.0)]+[(.55*math.cos(t),.05+.46*math.sin(t)) for t in[i*math.pi/20 for i in range(10)]]+[(.01,.51)],mat('#74C0FC',stripes=('ANG',18,'#62B2F2',0,0)),(0,-.1,HZ+.5)); ring(.55,.09,w,(0,-.1,HZ+.54)); ball((0,-.1,HZ+1.07),.13,w)
    elif a=='starcollar': neck(mat('#7A55EE'),.075); star(.2,gold,(0,-.8,NZ-.2),(-.1,0,0),.08); star(.09,mat('#FFE066'),(-.38,-.62,NZ-.05),(0,0,-.5),.05); star(.09,mat('#FFE066'),(.38,-.62,NZ-.05),(0,0,.5),.05)
# ---------- pet form extras ----------
def form(k):
    if k in('wsmall','wbig','wrain'):
        big=k!='wsmall'
        for q in(-1,1):
            for i in range(4 if big else 3):
                a=math.radians((66 if big else 48)-i*(27 if big else 26)); L=(1.18 if big else .82)-(.16*i if big else .12*i); r=(q*.42,.5,1.15)
                c=('#FFF1B8' if k=='wbig' else '#FFFFFF') if k!='wrain' else ('#FF9FCB','#FFE27A','#9FE3FF','#C9B6FF')[i]
                blend([tube([(r[0],r[1]+.03*i,r[2]-.1*i),(r[0]+q*L*.6*math.cos(a),.55+.03*i,r[2]-.1*i+L*.6*math.sin(a)),(r[0]+q*L*math.cos(a)*1.02,.55+.03*i,r[2]-.1*i+L*math.sin(a))],[.12,.2,.05])],mat(c),.025,2)
    elif k=='halo': ring(.55,.055,mat('#FFDD55',emit=.3),(0,-.05,3.0),ry=.5,n=24)
    elif k=='heart': heart(.17,mat('#FF5D8F'),(0,-1,.58),depth=.08)
    elif k=='fstar': star(.19,mat('#FFD043'),(0,-1,HZ+.5),(-.35,0,0),.08)
PETS='kitten puppy bunny hamster turtle fox panda owl dragon unicorn penguin lamb monkey koala axolotl phoenix hedgehog seal redpanda toad'.split()
ACCS='bow bandana flower specs tophat crown bell partyhat petscarf sunnies cape capef gradcap petwizhat housescarfG housescarfH housescarfR housescarfS petpack petmedal bowtie petphones ninjascarf starcollar petbeanie'.split()
FORMS='wsmall wbig wrain halo heart fstar'.split()
def job(n):
    k,_,v=n.partition('_'); reset('pet')
    if k=='pet': pet(v); layer(n)
    elif k=='pa': 
        h=mat(T()); [o.data.materials.append(h) for o in headstub()]; tag('head'); acc(v); layer(n,cast=() if v in('cape','petpack') else (),hold=('head',) if v not in('cape',) else ())
    elif k=='fm': form(v); layer(n)
ALL=['pet_'+p for p in PETS]+['pa_'+a for a in ACCS]+['fm_'+f for f in FORMS]
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or ALL:
        try: job(n)
        except Exception: print('FAIL',n); traceback.print_exc()
