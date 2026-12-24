import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng import *
HZ=2.72; GOLD='#FFD043'; WHITE='#F4F5F7'; INK='#22252F'
def bolder(*a,**k): return mat(*a,**k)
def head(holder=False):
    bl=[((s*.56,-.86,HZ-.34),(.27,.5,.19),1,'#E8524F',.42) for s in(-1,1)]
    sk=mat(T(),blobs=bl,bump=.2)
    blend([ball((0,0,HZ),(1.03,.95,.97)),ball((0,-.08,HZ-.33),(.86,.8,.66)),ball((-.55,-.3,HZ-.32),(.42,.42,.38)),ball((.55,-.3,HZ-.32),(.42,.42,.38))],sk,.035,10)
    for s in(-1,1): ball((s*1.02,.02,HZ-.14),(.17,.13,.22),sk); 
    if not holder: ball((0,-1.0,HZ-.24),(.085,.07,.06),sk)
def cap(m,extra=()):
    c=ball((0,.06,HZ+.09),(1.12,1.06,1.06)); cut(c,ball((0,-.95,HZ-.42),(.98,.8,.92))); cut(c,ball((0,-.55,HZ-1.05),(1.5,1.2,.85)))
    return blend([c,*extra],m,.025,5)
def sweep(): return [tube([(x0,-.62,HZ+.98),(x0*.5+x1*.4,-.98,HZ+.78),(x1,-.96+abs(x1)*.28,HZ+z1+.12),(x1*1.12,-.83+abs(x1)*.32,HZ+z1-.1)],[.2,.27,.2,.04]) for x0,x1,z1 in((-.1,-.55,.30),(-.05,-.82,.12),(-.12,-.25,.40),(.05,.35,.42),(.1,.66,.30),(.1,.88,.1))]
def bangs(d=0): return [tube([(x0,-.5,HZ+1.0),(x0*.6+x1*.4,-.92,HZ+.88),(x1,-.98+abs(x1)*.28,HZ+z1+.2-d),(x1+.13,-.95+abs(x1)*.3,HZ+z1-.02-d)],[.2,.27,.2,.05]) for x0,x1,z1 in((-.5,-.75,.22),(-.4,-.42,.34),(-.2,-.08,.38),(.1,.28,.42),(.35,.6,.38),(.5,.86,.2))]
def tie(p,r=.11): 
    ball(p,(r,r*.9,r),mat('#FF5D8F'))
def hair(st,part):
    """part 'f' lies over the face, 'b' behind the body"""
    m=mat(T(),bump=.45,noise=25)
    if part=='f':
        if st=='short': cap(m,bangs())
        elif st=='bob': cap(m,sweep()+[tube([(s*.8,-.14,HZ+.5),(s*1.08,-.2,HZ+.1),(s*1.12,-.22,HZ-.42),(s*.98,-.36,HZ-.78)],[.2,.24,.25,.1]) for s in(-1,1)])
        elif st=='long': cap(m,sweep()+[tube([(s*.8,-.1,HZ+.5),(s*1.08,-.12,HZ+.1),(s*1.13,-.12,HZ-.6),(s*1.08,-.18,HZ-1.15)],[.2,.22,.22,.05]) for s in(-1,1)])
        elif st in('ponytail','pigtails','braids'): cap(m,sweep())
        elif st in('buns','puff'): cap(m,sweep() if st=='buns' else [])
        elif st=='spiky': cap(m,bangs()+[tube([(x*.6,y,HZ+.75),(x*.95,y,HZ+z*.8),(x*1.3,y-.06,HZ+z)],[.32,.25,.02]) for x,y,z in((-.85,0,1.12),(-.5,-.2,1.42),(-.12,-.1,1.62),(.3,-.2,1.55),(.66,-.05,1.36),(.95,0,.98),(-.3,.3,1.5),(.45,.3,1.45))]+[tube([(s*.95,-.05,HZ+.4),(s*1.2,-.1,HZ+.35),(s*1.38,-.12,HZ+.55)],[.25,.17,.02]) for s in(-1,1)])
        elif st=='curly':
            P=[(x,-.72+abs(x)*.35,HZ+.62+.18*math.cos(x*1.6)) for x in(-.85,-.5,-.15,.2,.55,.88)]+[(x,-.35,HZ+1.0) for x in(-.65,-.22,.22,.65)]
            cap(m,[ball(p,.3) for p in P])
        if st=='pigtails':
            for s in(-1,1): tie((s*1.1,-.05,HZ+.12),.14)
        if st=='braids':
            for s in(-1,1):
                blend([ball((s*(1.06-.012*i),-.26-.02*i,HZ-.32-.3*i),(.2-.008*i,.18,.21)) for i in range(6)],m,.02,1); tie((s*.99,-.38,HZ-2.0),.13); ball((s*.985,-.38,HZ-2.17),(.12,.1,.13),m)
    else:
        if st=='bob': blend([ball((0,.22,HZ-.12),(1.24,.95,1.02)),ball((-.75,.1,HZ-.62),(.48,.5,.42)),ball((.75,.1,HZ-.62),(.48,.5,.42))],m,.03,5)
        elif st=='long': blend([tube([(x*.8,.35,HZ+.4),(x*1.12,.38,HZ-.3),(x*1.2,.36,HZ-1.2),(x*1.18+.05*x,.3,HZ-1.98)],[.34,.36,.32,.05]) for x in(-1.0,-.72,-.4,0,.4,.72,1.0)],m,.03,4)
        elif st=='ponytail': blend([tube([(.6,.55,HZ+.75),(1.25,.6,HZ+.95),(1.62,.5,HZ+.2),(1.45+d,.45,HZ-.6),(1.3+d*1.5,.4,HZ-1.25)],[.12,.3,.36,.25,.02]) for d in(-.14,0,.14)],m,.025,4); tie((.92,.5,HZ+.86),.17)
        elif st=='pigtails':
            for s in(-1,1): blend([tube([(s*(1.05+dx),.1+dy,HZ+.12),(s*(1.42+dx),.08+dy,HZ+.1),(s*(1.52+dx*1.6),.02+dy,HZ-.45),(s*(1.36+dx),dy,HZ-1.0),(s*(1.48+dx),dy,HZ-1.3)],[.1,.26,.3,.2,.02]) for dx,dy in((0,0),(.08,-.13),(-.08,-.1),(.02,.13))],m,.025,4)
        elif st=='buns':
            for s in(-1,1): ball((s*.78,.1,HZ+1.02),.42,m); tube([(s*.78+.2*math.cos(a*.7)*(1-a/20),-.33+.03*a*.2,HZ+1.02+.24*math.sin(a*.7)*(1-a/20)) for a in range(14)],.05,m)
        elif st=='puff': blend([ball((.42*math.cos(a)*.95,.1+.2*math.sin(a*3),HZ+1.3+.36*math.sin(a)),.34) for a in[i*math.pi/4 for i in range(8)]]+[ball((0,.1,HZ+1.3),.5)],m,.025,2); 
        elif st=='curly': blend([ball((1.12*math.cos(math.radians(a)),.15,HZ+.05+1.1*math.sin(math.radians(a))),.42) for a in range(-32,213,20)]+[ball((0,.3,HZ),1.1)],m,.03,2)
BACKS=('bob','long','ponytail','pigtails','buns','puff','curly')
def feyes(st):
    dk=mat('#17131C',gloss=True); w=mat('#FFFFFF',emit=.6,bump=0,sheen=0); iris=mat('#5B3218',gloss=True)
    for s in(-1,1):
        x=s*.36
        if st in('dots','sparkly'):
            k=1 if st=='dots' else 1.14; r=(0,0,s*.35)
            ball((x,-.875,HZ-.03),(.185*k,.075,.235*k),dk,r); ball((s*.365,-.915,HZ-.09),(.135*k,.05,.15*k),iris if st=='dots' else mat('#3B2A8C',gloss=True),r); ball((x,-.945,HZ-.06),(.085*k,.035,.105*k),dk,r)
            ball((x-.055*k,-.978,HZ+.07*k),(.055*k,.02,.062*k),w); ball((x+.065*k,-.972,HZ-.13*k),(.026*k,.012,.028*k),w)
            if st=='sparkly':
                star(.075,w,(x+.05,-.99,HZ+.02),depth=.02)
                for a in(0,1): tube([(s*(.47+.02*a),-.89,HZ+.15+.0*a),(s*(.58-.0*a),-.87,HZ+.2+.07*a),(s*(.64-.05*a),-.87,HZ+.27+.08*a)],[.03,.022,.006],dk)
        elif st=='happy': tube([(x-.2,-.93+abs(x-.2)*.05,HZ-.1),(x-.12,-.97,HZ+.09),(x+.12,-.97,HZ+.09),(x+.2,-.93,HZ-.1)],[.034,.048,.048,.034],dk)
        elif st=='starry': star(.25,dk,(x,-.93,HZ-.03),(0,0,s*.3),.09); ball((x-.05,-.99,HZ+.06),(.04,.015,.045),w); ball((x+.06,-.985,HZ-.08),(.02,.01,.022),w)
def fmouth(st):
    mm=mat('#7C2230'); dk=mat('#6B2430'); tg=mat('#F07F8B')
    if st=='smile': tube([(-.18,-.94,HZ-.42),(-.09,-.98,HZ-.51),(.09,-.98,HZ-.51),(.18,-.94,HZ-.42)],[.02,.03,.03,.02],dk)
    elif st in('grin','happy'):
        k=1 if st=='grin' else 1.18; o=ball((0,-.88,HZ-.41),(.22*k,.16,.19*k),mm); cut(o,ball((0,-.88,HZ-.16),(.7,.5,.25))); ball((0,-.965,HZ-.425),(.155*k,.06,.03),mat('#FFFFFF',gloss=True)); ball((0,-.96,HZ-.41-.135*k),(.11*k,.06,.05),tg)
    elif st=='tongue': tube([(-.18,-.94,HZ-.42),(-.09,-.98,HZ-.51),(.09,-.98,HZ-.51),(.18,-.94,HZ-.42)],[.02,.03,.03,.02],dk); ball((.07,-.975,HZ-.575),(.085,.05,.11),tg); tube([(.07,-1.02,HZ-.53),(.07,-1.027,HZ-.6)],.009,mat('#D45E6E'))
    elif st=='ooh': ball((0,-.945,HZ-.48),(.085,.05,.11),mm); vring(.095,.022,mat('#B4505C'),(0,-.965,HZ-.48),rz=.12)
    elif st=='worry': tube([(-.16,-.95,HZ-.5),(-.07,-.98,HZ-.42),(.05,-.98,HZ-.55),(.16,-.95,HZ-.47)],[.022,.03,.03,.022],dk)
def brows(worry=False):
    m=mat(T(),bump=.1)
    for s in(-1,1):
        z=((.31,.37,.31) if not worry else ((.27,.36,.45) if s<0 else (.45,.36,.27))); tube([(s*.36-.19,-.87,HZ+z[0]),(s*.36,-.905,HZ+z[1]),(s*.36+.19,-.87,HZ+z[2])],[.022,.036,.022],m)
# ---------- clothes ----------
PROF=[(.30,1.74),(.44,1.62),(.52,1.4),(.57,1.1),(.60,.82),(.55,.74),(.2,.72)]
def tr(z):
    P=sorted((z_,r) for r,z_ in PROF[:5]); return float(np.interp(z,[p[0] for p in P],[p[1] for p in P]))
def ty(z,x=0,off=.03): r=tr(z); return -.82*math.sqrt(max(.0,r*r-x*x))-off
def torso(m,k=1): 
    return blend([lathe([(r*k,z) for r,z in PROF],sy=.82),ball((0,0,1.35),(.52*k,.42*k,.36))],m,.03,6)
def sleeves(m,kind='long',cuff=None,k=1):
    for s in(-1,1):
        if kind=='long':
            blend([tube([(s*.36,0,1.52),(s*.62,-.02,1.36),(s*.8,-.1,1.08),(s*.84,-.2,.92)],[.2*k,.19*k,.18*k,.19*k])],m,.03,4)
            if cuff: tube([(s*.84+.17*k*math.cos(a),-.215+.16*k*math.sin(a),.90) for a in[i*math.pi/4 for i in range(8)]],.05,cuff,cyclic=True)
        elif kind=='short': blend([tube([(s*.34,0,1.53),(s*.56,-.01,1.42),(s*.72,-.05,1.2)],[.2,.21,.23])],m,.025,4)
        elif kind=='bell': blend([tube([(s*.36,0,1.54),(s*.62,-.02,1.36),(s*.82,-.1,1.08),(s*.9,-.2,.86)],[.2,.2,.23,.3])],m,.03,3)
def legs(pants='#39415C',shoe='#FFFFFF',sole='#FF8FB1',k=1):
    p=mat(pants) if not hasattr(pants,'node_tree') else pants; sh=mat(shoe); so=mat(sole)
    for s in(-1,1):
        blend([tube([(s*.27,0,.85),(s*.28,0,.5),(s*.29,0,.22)],[.25*k,.23*k,.23*k])],p,.03,3)
        blend([ball((s*.31,-.12,.13),(.26,.38,.17)),ball((s*.31,.05,.2),(.22,.22,.18))],sh,.025,4); ball((s*.31,-.12,.045),(.275,.40,.07),so)
def collar(m,r=.05): ring(.31,r,m,(0,0,1.68),ry=.27)
def hem(m,r=.045): ring(.60,r,m,(0,0,.80),ry=.5)
def skirt(m,trim=None,w=.86,bot=.24,top=1.25):
    lathe([(.54,top),(.62,.95),(w*.86,.55),(w,bot+.03),(w-.02,bot),(.2,bot)],m,sy=.85)
    if trim: ring(w,.04,trim,(0,0,bot+.05),ry=w*.85,n=24)
def buttons(zs,m,x=0,r=.05): 
    for z in zs: ball((x,ty(z,x),z),(r,r*.6,r),m)
def vneck(c,h=.42,w=.26): plate([(-w,0),(w,0),(0,-h)],.09,c,(0,ty(1.5)-.02,1.68),(-.28,0,0))
def outfit(o):
    c=T(); d=T(.55); m=mat(c); md=mat(d); w=mat(WHITE); gold=mat(GOLD)
    if o=='tee': torso(m); sleeves(m,'short'); collar(md); legs()
    elif o=='stripes':
        s=mat(c,stripes=('Z',15,WHITE,1.2,.15)); torso(s); sleeves(s,'short'); collar(m); legs('#4A5A8C','#FF7A3D','#FFFFFF')
    elif o=='hoodie':
        torso(m); sleeves(m,'long',md); blend([ring(.40,.15,None,(0,.05,1.62),ry=.36,tilt=.12),ball((0,.38,1.62),(.36,.16,.24))],m,.03,3); blend([rbox(.66,.34,None,(0,ty(1.0)-.02,1.0),.12)],md,.025,3)
        for s in(-1,1): tube([(s*.13,ty(1.5)-.05,1.52),(s*.14,ty(1.35)-.05,1.38),(s*.13,ty(1.2)-.03,1.22)],.024,w); ball((s*.13,ty(1.2)-.03,1.2),.036,w)
        legs('#39415C','#FF7A3D','#FFFFFF')
    elif o=='dress':
        torso(m); sleeves(m,'short'); skirt(m,w,.92,.36); ring(.585,.06,w,(0,0,1.03),ry=.49); legs('#F1E9F5','#FF8FB1','#FFFFFF')
        for i in range(-3,4): a=math.radians(-90+i*21); ball((.84*math.cos(a),.72*math.sin(a),.56),.05,w)
        for s in(-1,1): plate([(0,0),(s*.2,.12),(s*.2,-.12)],.08,w,(0,ty(1.03)-.06,1.03))
        ball((0,ty(1.03)-.08,1.03),.055,md)
    elif o=='overalls':
        torso(w); sleeves(w,'short'); collar(w); lathe([(.62,1.02),(.645,.8),(.58,.70),(.2,.7)],m,sy=.84); rbox(.62,.5,m,(0,ty(1.16)-.03,1.18),.09,(.05,0,0)); rbox(.3,.22,md,(0,ty(1.12)-.09,1.14),.07)
        for s in(-1,1): tube([(s*.25,ty(1.4)-.05,1.38),(s*.27,ty(1.55,.2)-.04,1.58),(s*.25,-.1,1.74)],.055,m); ball((s*.25,ty(1.36)-.1,1.37),.055,gold)
        legs(m,'#C98A52','#FFFFFF',1.08)
    elif o=='jersey':
        torso(m); sleeves(m,'short'); collar(w); text('8',.62,w,(0,ty(1.15)-.04,1.18)); legs(w,'#3B4256','#FFFFFF')
        for s in(-1,1): tube([(s*.72+.225*math.cos(a)*.9,-.05+.22*math.sin(a),1.24+.05*math.cos(a)*s) for a in[i*math.pi/4 for i in range(8)]],.035,w,cyclic=True)
    elif o=='star': torso(m); sleeves(m,'long',md); collar(md); hem(md); star(.24,gold,(0,ty(1.2)-.03,1.2),(-.05,0,0),.1); legs('#3B5BA8')
    elif o=='hero':
        cp=mat('#FF5C6C'); torso(m); sleeves(m); disc(.24,w,(0,ty(1.22)-.02,1.22),.07); bolt(.2,cp,(0,ty(1.22)-.08,1.22),depth=.06); ring(.36,.07,cp,(0,.02,1.66),ry=.3)
        blend([tube([(x*.45,.32,1.62),(x*.8,.5,1.1),(x*1.05,.6,.3)],[.12,.17,.2]) for x in(-1,-.66,-.33,0,.33,.66,1)],cp,.03,3); ring(.61,.06,gold,(0,0,.86),ry=.51); legs(m,'#FF5C6C','#FFFFFF')
    elif o=='robe':
        r=mat('#33364F'); torso(r); sleeves(r,'bell'); skirt(r,mat(c)); vneck(w,.5,.27); tie_=mat(c); plate([(-.05,0),(.05,0),(.09,-.42),(0,-.5),(-.09,-.42)],.06,tie_,(0,ty(1.5)-.09,1.66),(-.24,0,0))
        for s in(-1,1): tube([(s*.29,ty(1.66,.2)-.0,1.7),(s*.17,ty(1.4)-.04,1.4),(s*.01,ty(1.12)-.03,1.12)],.05,mat(c))
        rbox(.2,.2,mat(c),(.33,ty(1.2,.33)-.0,1.16),.06,(0,0,.5)); 
        for s in(-1,1): tube([(s*.9+.27*math.cos(a),-.22+.25*math.sin(a),.84) for a in[i*math.pi/4 for i in range(8)]],.04,mat(c),cyclic=True)
        legs('#2B2F45','#2A2D3E','#4A4E66')
    elif o=='pajamas':
        torso(m); sleeves(m,'long',md); vneck(w,.26,.24); buttons((1.24,1.05,.88),w); y=mat('#FFF3B0')
        for x,z in((-.33,1.3),(.34,1.36),(-.36,.95),(.36,1.0),(-.14,1.12),(.17,.9)): star(.085,y,(x,ty(z,x)-.0,z),(0,0,x*1.4),.05)
        legs(m,'#FFC9DC','#FFFFFF')
    elif o=='karate':
        torso(w); sleeves(w,'bell'); skirt(w,None,.72,.66,1.1); g=mat('#C9CFDB')
        for s in(-1,1): tube([(s*.27,ty(1.66,.2),1.7),(s*.08,ty(1.35)-.03,1.36),(-s*.16,ty(1.05,.16)-.03,1.06)],.055,mat('#E3E7EF'))
        ring(.625,.075,m,(0,0,1.0),ry=.525); rbox(.2,.17,m,(0,ty(1.0)-.1,1.0),.12)
        for s in(-1,1): tube([(s*.04,ty(1.0)-.1,.98),(s*.13,ty(.9)-.15,.82),(s*.17,ty(.8)-.17,.62)],[.05,.055,.06],m)
        legs(w,'#3B4256','#22252F')
    elif o=='sweater':
        torso(m); sleeves(m,'long',w); collar(w,.07); hem(w,.06); flake(.25,w,(0,ty(1.16)-.03,1.16),.028); legs('#4A5A8C','#8C5E33','#F1E3CF')
        for i in range(-3,4): a=math.radians(-90+i*24); r=tr(1.5)+.02; plate([(0,.06),(.06,0),(0,-.06),(-.06,0)],.05,w,(r*math.cos(a),r*.86*math.sin(a),1.48),(0,0,math.radians(i*24)))
    elif o=='astro':
        torso(w,1.08); sleeves(w,'long',m,1.12); ring(.42,.1,mat('#ADB5BD'),(0,0,1.64),ry=.36); rbox(.56,.4,mat('#D5DAE1'),(0,ty(1.15)-.07,1.17),.1)
        for x,k in((-.16,'#FF5C6C'),(0,'#51CF66'),(.16,'#4C8DFF')): ball((x,ty(1.15)-.14,1.25),.05,mat(k))
        rbox(.36,.08,m,(0,ty(1.15)-.13,1.07),.05); legs(w,'#D5DAE1','#ADB5BD',1.12); ring(.63,.05,m,(0,0,.84),ry=.54)
    elif o=='quidkit':
        lt=mat('#A9835A'); torso(m); sleeves(m); skirt(m,w,.8,.45); vneck(w,.26,.25)
        for s in(-1,1): blend([ball((s*.5,-.02,1.52),(.24,.26,.18))],lt,.025,2); tube([(s*.83+.2*math.cos(a),-.17+.2*math.sin(a),1.0) for a in[i*math.pi/4 for i in range(8)]],.08,lt,cyclic=True); ball((s*.24,ty(1.2,.2)-.03,1.24),(.13,.04,.075),w,(0,s*.4,0))
        ball((0,ty(1.2)-.04,1.2),(.13,.09,.13),gold); legs(w,'#8C5E33','#5C3B21')
    elif o=='cloak':
        n=mat('#303C82'); torso(n); sleeves(n,'bell'); skirt(n,m,.94,.2); y=mat('#FFE066'); ring(.42,.13,m,(0,0,1.62),ry=.37); disc(.12,gold,(0,ty(1.55)-.12,1.52),.08); 
        for x,z in((-.38,1.25),(.3,1.12),(-.16,.98),(.46,.72),(-.5,.6),(.1,.62),(-.1,.4),(.36,.42)): r=tr(z) if z>.95 else float(np.interp(z,[.2,.55,.95],[.92,.8,.64])); star(.085 if x>0 else .065,y,(x,-.85*math.sqrt(max(.01,r*r-x*x))-.02,z),(-.2,0,x),.05)
        legs('#26306B','#5C4A8C','#FFE066')
    elif o=='explorer':
        v=mat('#B8935A'); vd=mat('#97733F'); torso(m); sleeves(m,'short'); collar(m,.07)
        ob=blend([lathe([(.36,1.68),(.49,1.6),(.57,1.4),(.62,1.1),(.645,.82),(.6,.78),(.2,.78)],sy=.84)],v,.025,4); cutbox(ob,(0,-.6,1.2),(.15,.6,.7)); 
        for s in(-1,1): rbox(.24,.24,vd,(s*.38,ty(1.0,.33)-.04,.98),.09,(0,0,s*.6)); 
        disc(.1,w,(-.3,ty(1.36,.3)-.03,1.38),.06,(0,0,-.5)); plate([(0,.07),(.03,0),(0,-.07),(-.03,0)],.03,mat('#E03131'),(-.31,ty(1.36,.3)-.07,1.38),(0,0,-.5)); legs('#8A744E','#7A5230','#3E2E20')
    elif o=='champjacket':
        torso(m); sleeves(m,'long',md); collar(w,.09); hem(md,.07); tube([(0,ty(z)-.01,z) for z in(1.6,1.3,1.0,.82)],.018,mat('#ADB5BD')); star(.14,gold,(.28,ty(1.32,.28)-.02,1.32),(0,0,.5),.07); rbox(.06,.12,mat('#ADB5BD'),(0,ty(1.42)-.03,1.42),.04)
        for s in(-1,1): tube([(s*.45,-.12,1.66),(s*.74,-.17,1.36),(s*.95,-.24,1.0)],.05,gold)
        legs('#2F3650','#FFFFFF','#FFD043')
    elif o=='raincoat':
        y=mat('#FFCF3A'); yd=mat('#F2AE12'); torso(y,1.06); sleeves(y,'bell'); skirt(y,yd,.84,.4); blend([ring(.42,.14,None,(0,.05,1.62),ry=.37,tilt=.12),ball((0,.4,1.62),(.38,.17,.26))],yd,.03,3)
        for z in(1.35,1.1,.85): tube([(-.09,ty(z)-.09,z),(.09,ty(z)-.09,z)],.035,mat('#A8683A'))
        for s in(-1,1): rbox(.24,.1,yd,(s*.36,-.6,.78),.08,(0,0,s*.5))
        legs('#4A5A8C',c if False else '#E03131','#FFFFFF')
    elif o=='suit':
        k=mat('#33364F'); k2=mat('#464B68'); torso(k); sleeves(k,'long',w); vneck(w,.52,.24); plate([(-.05,0),(.05,0),(.085,-.36),(0,-.46),(-.085,-.36)],.06,m,(0,ty(1.5)-.09,1.64),(-.24,0,0)); ball((0,ty(1.6)-.07,1.62),(.07,.05,.06),m)
        for s in(-1,1): plate([(s*.24,.0),(s*.36,-.12),(s*.27,-.2),(s*.31,-.27),(s*.02,-.6),(s*.12,-.2)],.06,k2,(0,ty(1.5)-.05,1.68),(-.26,0,0))
        buttons((.98,.86),mat('#ADB5BD'),0,.035); plate([(-.08,0),(.08,.02),(.03,.1),(0,.05),(-.05,.09)],.04,w,(.33,ty(1.32,.33)-.02,1.3),(0,0,.5)); legs(k,'#22252F','#11131A')
    elif o=='wizsweater':
        s=mat(c,stripes=('Z',28,d,1.0,1.4),bump=.6); torso(m); sleeves(m,'long',md); collar(md,.075); hem(md,.07); ring(.605,.035,md,(0,0,.98),ry=.505); disc(.21,w,(0,ty(1.26)-.02,1.28),.07); star(.13,m,(0,ty(1.26)-.08,1.28),depth=.06); legs('#5C5F7A','#8C5E33','#F1E3CF')
def armskin():
    sk=mat(T(),bump=.2); ball((0,0,1.7),(.25,.24,.32),sk)
    for s in(-1,1): blend([tube([(s*.55,0,1.38),(s*.72,-.06,1.16),(s*.83,-.2,.88)],[.14,.135,.125]),ball((s*.85,-.25,.8),(.155,.15,.165)),ball((s*.75,-.33,.82),(.055,.055,.08))],sk,.022,3)
# ---------- hats ----------
def dome(m,z0=.45,r=1.2,h=1.3,n=14,bend=None): 
    P=[]
    for i in range(n+1): t=math.asin((z0-.1)/(h-.1))+(math.pi/2-math.asin((z0-.1)/(h-.1)))*i/n; P.append((max(.01,r*math.cos(t)),.1+(h-.1)*math.sin(t)))
    return lathe([(P[0][0]-.1,z0)]+P,m,(0,.05,HZ),sy=.95,bend=bend)
def band(m,z=.45,rad=.1,r=1.17): return ring(r,rad,m,(0,.05,HZ+z),n=24,ry=r*.95)
def cone(m,r,z0,h,lean=0,tip=.06,n=8): return lathe([(r*(1-i/n)+tip*(i/n),z0+h*i/n) for i in range(n+1)]+[(.01,z0+h+tip*.6)],m,(0,.02,HZ),bend=lambda v:(v[0]+lean*((v[2]-z0)/h)**2,v[1],v[2]))
def visor(m,s=.5): 
    o=blend([ball((s,-.98,HZ+.44),(.78,.62,.07),rot=(.12,.0,0))],m,.025,3); cut(o,ball((0,.05,HZ+.3),(1.1,1.0,1.3))); return o
def zigcrown(m,r=.82,z0=.86,h1=.24,h2=.62,n=8,th=.07,tips=None):
    N=n*8; vs=[];
    for i in range(N): a=2*math.pi*i/N-math.pi/2; f=abs(((i/8.0)%1)-.5)*2; vs.append((a,z0+h1+(h2-h1)*f))
    V=[(r*math.cos(a),r*.93*math.sin(a),HZ+z0) for a,_ in vs]+[(r*1.06*math.cos(a),r*.99*math.sin(a),HZ+z) for a,z in vs]
    me=bpy.data.meshes.new('c'); me.from_pydata(V,[],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]); me.update(); o=link(me); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=th; b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=2; me.materials.append(m)
    ring(r,.075,m,(0,0,HZ+z0+.02),ry=r*.93,n=24)
    if tips:
        for i in range(n): a=2*math.pi*i/n-math.pi/2; ball((r*1.06*math.cos(a),r*math.sin(a),HZ+z0+h2+.03),.065,tips)
def onhead(x,z): return -.95*math.sqrt(max(.02,1.24**2-x*x-(z-.1)**2))+.02
def hat(h):
    gold=mat(GOLD); w=mat(WHITE)
    def st(x,z,r,m=None): star(r,m or gold,(x,onhead(x,z)-.03,HZ+z),(-.45*(z-.2),0,x*.8),.07)
    if h=='cap': b=mat('#4C8DFF'); dome(b); band(mat('#2F6BDD'),.47,.05); visor(mat('#2F6BDD')); ball((0,.05,HZ+1.32),(.1,.1,.06),gold)
    elif h=='trainercap': t=mat('#20A39E'); dome(t); visor(mat('#147A76')); blend([ball((0,-.5,HZ+.72),(.62,.62,.56))],mat('#FFE066'),.03,2); bolt(.24,mat('#FF922B'),(0,-1.1,HZ+.78),(-.35,0,0),.08); ball((0,.05,HZ+1.32),(.1,.1,.06),mat('#FFE066'))
    elif h in('beanie','snowbeanie'):
        b=h=='beanie'; dome(mat('#FF5D8F' if b else '#74C0FC',stripes=('ANG',26,'#F04A80' if b else '#62B2F2',0,0),bump=.5)); band(mat('#D93C6E' if b else WHITE,stripes=('ANG',34,'#C22F60' if b else '#DDE6F2',0,.3)),.45,.15); blend([ball((.16*math.cos(i*2.4),.05+.16*math.sin(i*2.4),HZ+1.42+.13*math.cos(i*1.7)),.14) for i in range(9)],w,.025,1)
        if not b: flake(.26,w,(0,-.95,HZ+.92),.035)
    elif h=='bow':
        p=mat('#FF5D8F')
        for s in(-1,1): blend([tube([(.72,-.45,HZ+.92),(.72+s*.26,-.5,HZ+1.02+s*-.08),(.72+s*.48,-.45,HZ+.98+s*-.12)],[.06,.2,.24])],p,.02,3)
        ball((.72,-.52,HZ+.92),(.13,.12,.14),mat('#D93C6E'))
    elif h=='flowers':
        for i,(a,c) in enumerate(zip((-64,-38,-12,12,38,64),('#FF8FB1','#FFD43B','#B197FC','#FF8FB1','#FFD43B','#B197FC'))):
            q=math.radians(a); x,y=1.05*math.sin(q),-1.03*math.cos(q); z=HZ+.72+.12*math.cos(q); m=mat(c)
            for k in range(5): t=k*2*math.pi/5; ball((x+.13*math.cos(t)*math.cos(q),y+.13*math.cos(t)*math.sin(q),z+.13*math.sin(t)),.095,m)
            ball((x*1.08,y*1.08,z),.07,w)
        ring(1.05,.05,mat('#5FB85F'),(0,.02,HZ+.72),ry=1.0,n=24)
    elif h in('party','nyhat'):
        p=h=='party'; cone(mat('#51CF66' if p else '#2C3566',stripes=('Z',17,'#FFD43B',0,.55) if p else None),.52,.98,.86); blend([ball((.1*math.cos(i*2.4),.02+.1*math.sin(i*2.4),HZ+1.88+.08*math.cos(i*1.7)),.1) for i in range(8)],mat('#FF5D8F' if p else GOLD),.02,1); ring(.52,.05,mat('#FF5D8F' if p else GOLD),(0,.02,HZ+1.0))
        if not p:
            for x,z,r in((0,1.4,.11),(-.2,1.18,.08),(.2,1.2,.09)): star(r,gold,(x,-.5+(z-1)*.5,HZ+z),(-.4,0,x),.06)
    elif h=='fwhat':   # New Year's Eve fireworks top hat (Dec 24): navy top hat, gold band, three little bursts out of the top
        k=mat('#1E2A5A',bump=.35); lathe([(1.58,0),(1.62,.05),(1.54,.1),(1.1,.13),(1.04,.2),(.99,.55),(1.02,.88),(1.04,.92),(.02,.94)],k,(0,.05,HZ+.44))
        lathe([(1.05,.18),(1.08,.22),(1.03,.4),(1.0,.42)],mat(GOLD),(0,.05,HZ+.44))
        for x,z,r in((-.55,.66,.09),(0,.75,.11),(.55,.64,.09)): star(r,mat('#FFE066',emit=.2),(x,-1.0+abs(x)*.12,HZ+.44+z),(-.1,0,x*.6),.06)
        for (x,z),c in zip(((-.62,1.72),(0,1.82),(.62,1.72)),('#FF5D8F','#FFD43B','#4DABF7')):
            m=mat(c,emit=.3); tube([(x*.35,.05,HZ+1.36),(x*.8,0,HZ+z-.22),(x,-.02,HZ+z-.1)],.032,mat('#E9ECF2'))
            ball((x,-.05,HZ+z),.09,m)
            for i in range(8): a=i*math.pi/4; ball((x+.2*math.cos(a),-.05,HZ+z+.2*math.sin(a)),.055,m)
    elif h in('crown','icecrown'):
        i=h=='icecrown'; zigcrown(mat('#BFEAFF' if i else GOLD),tips=mat('#FFFFFF' if i else '#FFE58A'))
        for a,c in((-90,'#4DABF7' if i else '#FF5D8F'),(-50,'#FFFFFF' if i else '#4DABF7'),(-130,'#FFFFFF' if i else '#51CF66')): q=math.radians(a); ball((.88*math.cos(q),.84*math.sin(q),HZ+1.02),(.085,.07,.085),mat(c,gloss=True))
        if i: flake(.13,w,(0,-.92,HZ+1.32),.02)
    elif h in('wizard','startip'):
        s=h=='startip'; c='#303C82' if s else '#7A55EE'
        def bd(v): x,y,z=v; t=max(0,z-.35)/1.5; return (x+(.5*t*t if s else .16*t*t),y+.1*t,z-(.18*t*t if s else 0))
        lathe([(1.72,.02),(1.76,.06),(1.70,.11),(1.25,.15),(1.12,.2),(1.0,.45),(.8,.85),(.52,1.25),(.24,1.56),(.09,1.66),(.02,1.67)],mat(c),(0,.05,HZ+.44),bend=bd); lathe([(1.13,.16),(1.15,.2),(1.09,.38),(.98,.4)],mat(GOLD if s else '#5F3DC4'),(0,.05,HZ+.44))
        for x,z,r in((-.3,1.12,.14),(.16,1.42,.11),(.42,1.02,.1)):
            R=float(np.interp(z-.44,[.2,.45,.85,1.25,1.56],[1.12,1.0,.8,.52,.24])); ox=(.5 if s else .16)*max(0,(z-.44-.35)/1.5)**2; star(r,mat('#FFE066'),(x+ox,-math.sqrt(max(.01,R*R-x*x))+.06,HZ+z-.02),(-.5,0,x),.07)
    elif h=='safari': m=mat('#DCC189'); dome(m,.45,1.15,1.3); blend([lathe([(1.0,.4),(1.62,.33),(1.66,.38),(1.1,.5)],None,(0,.03,HZ))],mat('#CDAE72'),.03,2); band(mat('#7A5A40'),.58,.075,1.13); ball((0,.05,HZ+1.32),(.12,.12,.06),mat('#B08A4F'))
    elif h=='laurel':
        g=mat(GOLD)
        for s in(-1,1):
            for i in range(7): q=math.radians(12+i*22); ball((s*1.1*math.sin(q),-1.06*math.cos(q),HZ+.62+.18*(i%2)-.02*i),(.17,.06,.09),g,(0,-s*.6,s*q))
        ring(1.08,.035,mat('#E0A500'),(0,0,HZ+.66),ry=1.03,n=24)
    elif h=='viking':
        s=mat('#B9C1CB'); dome(s); band(mat('#8A93A0'),.47,.11); tube([(0,-1.08,HZ+.5),(0,-.98,HZ+.88),(0,-.55,HZ+1.22),(0,.1,HZ+1.32)],.09,mat('#8A93A0'))
        for x in(-.8,-.42,.42,.8): ball((x,-1.17*math.sqrt(1-(x/1.27)**2)*.98-.05,HZ+.47),.05,mat('#E6EAF0'))
        for q in(-1,1): tube([(q*1.05,0,HZ+.72),(q*1.42,-.05,HZ+.82),(q*1.62,-.05,HZ+1.25),(q*1.5,-.02,HZ+1.72)],[.2,.19,.13,.015],mat('#F6ECD9')); ring(.2,.05,mat('#8A93A0'),(q*1.08,0,HZ+.72),tilt=0)
    elif h=='ninjaband':
        k=mat('#3A4048'); lathe([(1.12,.40),(1.17,.44),(1.17,.70),(1.10,.74)],k,(0,.03,HZ),sy=.96); rbox(.56,.24,mat('#CED4DA'),(0,-1.12,HZ+.57),.08); vring(.06,.018,mat('#3A4048'),(-.12,-1.18,HZ+.57)); tube([(-.05,-1.18,HZ+.57),(.16,-1.18,HZ+.57)],.018,k); tube([(.13,-1.18,HZ+.57),(.13,-1.18,HZ+.51)],.018,k)
        for z in(.2,-.15): blend([tube([(1.1,.05,HZ+.56),(1.4,.05,HZ+.5+z*.5),(1.7,0,HZ+.35+z)],[.07,.11,.12])],k,.02,2)
    elif h=='starhalo':
        ring(.95,.06,mat('#FFDD55',emit=.25),(0,0,HZ+1.45),ry=.8,n=24)
        for a,r in((-90,.2),(-50,.14),(-130,.14),(-12,.12),(-168,.12)): q=math.radians(a); star(r,mat('#FFE066',emit=.2),(.95*math.cos(q),.8*math.sin(q)-.06,HZ+1.47),depth=.08)
    elif h=='thinkcap':
        dome(mat('#20C997')); band(mat('#12B886'),.45,.12); lathe([(.17,1.28),(.17,1.45),(.12,1.48)],mat('#ADB5BD'),(0,.05,HZ)); ball((0,.05,HZ+1.72),(.27,.27,.29),mat('#FFE883',emit=.35)); 
        for x,z in((-.5,1.75),(.5,1.75),(-.42,2.0),(.42,2.0)): tube([(x*.85,.0,HZ+z-.03),(x*1.2,0,HZ+z+.03)],.035,mat('#FAB005'))
        lathe([(.19,-.05),(.2,0),(.19,.05)],gold,(-.55,-.93,HZ+.85)).rotation_euler=(math.pi/2-.3,0,-.5)
        ball((-.55,-1.0,HZ+.85),(.08,.05,.08),mat('#12B886'))
    elif h=='beret': r=mat('#E03131'); blend([ball((.1,.0,HZ+.83),(1.34,1.2,.42),rot=(0,.09,0))],r,.03,3); band(mat('#A61E1E'),.5,.07,1.12); tube([(.1,0,HZ+1.25),(.12,0,HZ+1.45)],.06,mat('#A61E1E'))
    elif h=='sortinghat':
        b=mat('#94704B',bump=.8,noise=18); d=mat('#5C4430')
        def bd(v): x,y,z=v; t=max(0,z-.3)/1.3; k=.07*math.sin(z*9+x*2); return (x+.42*t**3+k*.5,y,z+k*.4)
        lathe([(1.62,.0),(1.66,.05),(1.55,.12),(1.2,.17),(1.06,.3),(.98,.55),(.72,.8),(.66,1.0),(.42,1.25),(.3,1.45),(.1,1.6),(.02,1.62)],b,(0,.05,HZ+.44),bend=bd); ring(1.09,.05,d,(0,.05,HZ+.66),ry=1.05,n=24)
        for s in(-1,1): tube([(s*.42,-.93,HZ+1.12),(s*.25,-.95,HZ+1.2),(s*.1,-.95,HZ+1.1)],.04,d)
        tube([(-.35,-1.03,HZ+.86),(-.1,-1.08,HZ+.8),(.15,-1.08,HZ+.86),(.38,-1.02,HZ+.8)],.04,d); rbox(.18,.15,mat('#B38C62'),(.1,-.62,HZ+1.6),.06,(-.4,.2,0))
    elif h in('catears','bunnyears'):
        c=h=='catears'; k=mat('#3B4256' if c else WHITE); tube([(1.13*math.cos(math.radians(a)),-.05,HZ+.08+1.1*math.sin(math.radians(a))) for a in range(0,181,15)],.055,mat('#3B4256' if c else '#FFB3C7')); pk=mat('#FF8FB1')
        for s in(-1,1):
            if c: o=blend([tube([(s*.58,-.05,HZ+.95),(s*.68,-.05,HZ+1.3),(s*.76,-.05,HZ+1.72)],[.33,.23,.02])],k,.025,3); o.scale=(1,.5,1); i=tube([(s*.6,-.3,HZ+1.05),(s*.67,-.3,HZ+1.27),(s*.73,-.3,HZ+1.52)],[.18,.13,.015],pk); i.scale=(1,.5,1); i.location=(0,-.1,0)
            else: o=blend([tube([(s*.42,-.05,HZ+1.0),(s*.5,-.05,HZ+1.4),(s*.62,-.05,HZ+1.85),(s*.66,-.05,HZ+2.05)],[.2,.27,.22,.05])],k,.025,3); o.scale=(1,.6,1); i=tube([(s*.46,-.3,HZ+1.2),(s*.53,-.32,HZ+1.45),(s*.6,-.3,HZ+1.85)],[.09,.14,.03],pk); i.scale=(1,.6,1); i.location=(0,-.08,0)
    elif h=='gradcap':
        k=mat('#3B4256'); dome(k,.5,1.14,1.15); o=plate([(-1.55,0),(0,-1.25),(1.55,0),(0,1.25)],.1,mat('#2B2F45'),(0,-.02,HZ+1.22),(-math.pi/2+.18,0,0)); ball((0,-.02,HZ+1.3),(.09,.09,.05),gold); tube([(0,-.02,HZ+1.3),(.8,-.45,HZ+1.24),(1.18,-.5,HZ+1.1),(1.2,-.52,HZ+.7)],.035,gold); tube([(1.2,-.52,HZ+.72),(1.2,-.52,HZ+.45)],[.05,.11],gold)
    elif h=='keycrown':
        ring(.88,.12,gold,(0,0,HZ+.92),ry=.84,n=24)
        for x,t,z,y in((-.56,'F',1.18,-.62),(0,'J',1.34,-.86),(.56,'★',1.18,-.62)):
            rbox(.46,.46,mat('#C9D1E0'),(x,y+.06,HZ+z),.24,(0,0,x*.9),.1); rbox(.38,.38,w,(x+(.1*x),y-.07,HZ+z+.02),.08,(0,0,x*.9),.09)
            if t=='★': star(.13,mat('#FF5D8F'),(x*1.14,y-.13,HZ+z+.02),(0,0,x*.9),.04)
            else: o=text(t,.32,mat('#22305A'),(x*1.14,y-.11,HZ+z+.02),.02); o.rotation_euler[2]=x*.9
        for x in(-.3,.3): ball((x,-.9,HZ+.92),.07,mat('#FF5D8F',gloss=True))
    elif h=='santa':
        r=mat('#E03131'); blend([dome(None),tube([(0,.05,HZ+.95),(.6,.0,HZ+1.45),(1.2,-.05,HZ+1.15),(1.5,-.08,HZ+.6)],[.75,.5,.3,.12])],r,.03,5); band(w,.45,.17); ball((1.52,-.1,HZ+.42),.24,w)
    elif h=='chef':
        lathe([(1.05,.42),(1.09,.46),(1.07,1.0),(1.0,1.02)],w,(0,.04,HZ),sy=.95); blend([ball((.72*math.cos(a),.04+.62*math.sin(a),HZ+1.36),.5) for a in[i*math.pi/3.5 for i in range(7)]]+[ball((0,0,HZ+1.6),.62)],w,.03,2)
    elif h=='cowboy':
        b=mat('#C98A52'); blend([lathe([(1.0,.02),(1.78,.0),(1.84,.05),(1.78,.1),(1.05,.16)],None,(0,.04,HZ+.42),bend=lambda v:(v[0],v[1],v[2]+.24*max(0,abs(v[0])-1.0)**1.2))],mat('#B5733F'),.03,2)
        o=blend([lathe([(1.12,.02),(1.05,.4),(.9,.85),(.62,1.02),(.02,1.0)],None,(0,.04,HZ+.46))],b,.03,3); cut(o,ball((0,.0,HZ+1.72),(.22,1.2,.38))); ring(1.1,.085,mat('#7A4A2A'),(0,.04,HZ+.62),ry=1.06,n=24); star(.15,gold,(0,-1.14,HZ+.63),depth=.07)
    elif h=='propeller':
        dome(mat('#4C8DFF',stripes=('ANG',3,'#FFD43B',0,0))); band(mat('#FF5C6C'),.45,.07); tube([(0,.05,HZ+1.25),(0,.05,HZ+1.55)],.045,mat('#3B4256')); ball((-.42,.03,HZ+1.57),(.42,.13,.05),mat('#FF5C6C'),(.3,0,0)); ball((.42,.03,HZ+1.57),(.42,.13,.05),mat('#51CF66'),(-.3,0,0)); ball((0,.02,HZ+1.58),.09,gold)
    elif h=='pirate':
        k=mat('#33364F'); dome(k,.45,1.1,1.2); blend([tube([(-1.5,-.35,HZ+.42),(-.95,-.95,HZ+.62),(-.35,-1.06,HZ+1.15),(0,-1.04,HZ+1.32),(.35,-1.06,HZ+1.15),(.95,-.95,HZ+.62),(1.5,-.35,HZ+.42)],[.06,.24,.36,.4,.36,.24,.06])],k,.03,3)
        tube([(-1.5,-.42,HZ+.36),(-.9,-1.15,HZ+.42),(0,-1.3,HZ+.5),(.9,-1.15,HZ+.42),(1.5,-.42,HZ+.36)],.05,gold); blend([ball((0,-1.45,HZ+1.08),(.2,.09,.18)),ball((0,-1.45,HZ+.93),(.12,.08,.1))],w,.018,2)
        for s in(-1,1): ball((s*.08,-1.54,HZ+1.07),(.05,.03,.055),mat('#22252F')); tube([(-s*.28,-1.38,HZ+.72),(s*.28,-1.38,HZ+.86)],.04,w)
    elif h=='tiara':
        s=mat('#E3EEFA'); tube([(1.05*math.sin(math.radians(a)),-1.0*math.cos(math.radians(a)),HZ+.72+.04*math.cos(math.radians(a))) for a in range(-80,81,16)],.055,s)
        for a,h_ in((0,.52),(-22,.34),(22,.34),(-44,.22),(44,.22)): q=math.radians(a); x,y=1.05*math.sin(q),-1.0*math.cos(q); tube([(x-.12*math.cos(q),y-.12*math.sin(q)*-1*-1,HZ+.75),(x,y-.02,HZ+.76+h_),(x+.12*math.cos(q),y+.12*math.sin(q),HZ+.75)],.035,s,sharp=True); ball((x,y-.03,HZ+.78+h_),.07 if a else .1,mat('#B197FC' if not a else '#FF8FB1',gloss=True))
    elif h=='headphones':
        p=mat('#9775FA'); tube([(1.2*math.cos(math.radians(a)),0,HZ+.05+1.18*math.sin(math.radians(a))) for a in range(0,181,12)],.085,p)
        for s in(-1,1): blend([ball((s*1.2,-.05,HZ-.1),(.18,.34,.38))],p,.025,2); ball((s*1.1,-.05,HZ-.1),(.14,.32,.35),mat('#5F3DC4')); ball((s*1.38,-.08,HZ-.1),(.04,.16,.18),mat('#C9B6FF'))
def gearhat(h):
    if h=='g_hayhat':
        y=mat('#F5CC58',bump=.9,noise=22); blend([lathe([(1.0,.36),(1.66,.26),(1.7,.31),(1.1,.5)],None,(0,.03,HZ))],mat('#E8B93F',bump=.9,noise=22),.03,2); dome(y,.42,1.16,1.34); band(mat('#D9534F'),.58,.08,1.14)
    elif h=='g_pumpkinhelm':
        o=mat('#FF9A3C'); blend([ball((.62*math.cos(a),.05+.55*math.sin(a),HZ+.68),(.62,.62,.66)) for a in[i*math.pi/4 for i in range(8)]],o,.03,2); tube([(0,.05,HZ+1.2),(.04,.05,HZ+1.45),(.22,.02,HZ+1.6)],[.14,.1,.09],mat('#3E8E3A')); ball((.35,-.1,HZ+1.32),(.24,.14,.04),mat('#5CB85C'),(0,.3,0))
    elif h=='g_goldhelm':
        dome(mat('#F7C531')); band(mat('#D9A21E'),.46,.13); blend([tube([(0,.05,HZ+1.25),(.1,.2,HZ+1.65),(.45,.4,HZ+1.75),(.7,.5,HZ+1.45)],[.09,.2,.2,.02])],mat('#FF6B6B'),.025,2); tube([(0,-1.12,HZ+.55),(0,-1.0,HZ+.95),(0,-.5,HZ+1.25)],.08,mat('#D9A21E'))
        for x in(-.7,-.35,.35,.7): ball((x,-1.2*math.sqrt(1-(x/1.27)**2)-.02,HZ+.46),.045,mat('#FFF1A6'))
    elif h=='g_crystalcrown':
        zigcrown(mat('#CDBBFF'),tips=mat('#EFE7FF'))
        for a,c in((-90,'#7FE6DC'),(-50,'#FF6B9A'),(-130,'#FF6B9A')): q=math.radians(a); ball((.88*math.cos(q),.84*math.sin(q),HZ+1.03),(.1,.08,.1),mat(c,gloss=True))
GH=['g_hayhat','g_pumpkinhelm','g_goldhelm','g_crystalcrown']
HATS='bow cap beanie party catears bunnyears flowers headphones wizard crown santa chef cowboy propeller pirate tiara gradcap keycrown sortinghat startip safari laurel viking beret ninjaband starhalo thinkcap trainercap snowbeanie nyhat icecrown fwhat'.split()
# ---------- extras ----------
HOUSE=dict(scarfG=('#A6262C','#F2C14E'),scarfH=('#F2C14E','#3A3A3A'),scarfR=('#2350A8','#C08A4E'),scarfS=('#1E7B4A','#C9D1D9'),scarf=('#FF5D8F','#FFFFFF'))
def glasses(m,r=.27,rad=.035,lens=None,rz=None):
    for s in(-1,1): vring(r,rad,m,(s*.36,-1.02,HZ-.03),rz=rz); tube([(s*(.36+r),-1.0,HZ),(s*.9,-.7,HZ+.03),(s*1.02,-.2,HZ+.02)],rad*.9,m)
    tube([(-.36+r,-1.02,HZ),(0,-1.07,HZ+.05),(.36-r,-1.02,HZ)],rad,m)
def cheek(x,z): return -.95*math.sqrt(max(.05,1-(x/1.03)**2-((z)/.97)**2))-.03
def extra(x):
    gold=mat(GOLD); w=mat(WHITE); ink=mat('#22252F')
    if x=='freckles':
        for s in(-1,1):
            for a,b in((.5,-.26),(.63,-.32),(.42,-.36)): ball((s*a,cheek(s*a,b)+.03,HZ+b),(.032,.02,.03),mat('#A8623C'))
    elif x=='paint': star(.17,mat('#4DABF7'),(.62,cheek(.62,-.32)-.0,HZ-.32),(0,0,.6),.05); heart(.16,mat('#FF5D8F'),(-.62,cheek(.62,-.32),HZ-.32),(0,0,-.6),.05)
    elif x=='cheekstars': star(.17,gold,(-.62,cheek(.62,-.32),HZ-.32),(0,0,-.6),.05); heart(.16,mat('#FF5D8F'),(.62,cheek(.62,-.32),HZ-.32),(0,0,.6),.05)
    elif x=='whiskers':
        for s in(-1,1):
            for i in(-1,0,1): tube([(s*.42,-.98,HZ-.34-i*-.03),(s*.75,-.85,HZ-.34+i*.08),(s*1.08,-.68,HZ-.36+i*.13)],[.022,.018,.008],ink)
        ball((0,-1.05,HZ-.25),(.1,.07,.07),mat('#FF8FB1'))
    elif x in HOUSE:
        a,b=HOUSE[x]; ring(.42,.15,mat(a,bump=.6,stripes=('ANG',5,b,.4,.25)),(0,0,1.66),ry=.37); tube([(.22,-.4,1.62),(.27,-.58,1.4),(.27,-.63,1.05),(.27,-.65,.88)],[.12,.15,.16,.16],mat(a,bump=.6,stripes=('Z',20,b,.2,.35)))
        for i in range(4): tube([(.15+.08*i,-.66,.9),(.15+.08*i,-.67,.76)],.025,mat(a))
    elif x=='goldstar': 
        for s in(-1,1): plate([(-.06,0),(.06,0),(.09,-.26),(0,-.2),(-.08,-.27)],.05,mat('#FF5D8F'),(.33+s*.06,-.5,1.26),(0,s*.25,.4))
        star(.19,gold,(.33,-.56,1.32),(0,0,.45),.09)
    elif x=='medal': 
        for s in(-1,1): tube([(s*.26,-.34,1.68),(s*.15,-.55,1.42),(0,-.58,1.2)],.05,mat('#4C8DFF'))
        disc(.2,mat('#FFC83D'),(0,-.6,1.06),.1); vring(.19,.03,gold,(0,-.65,1.06)); bolt(.12,w,(0,-.67,1.06),depth=.04)
    elif x=='owlpal':
        b=mat('#A27B5C',blobs=[((.93,-.4,1.62),(.17,.3,.2),.2,'#EFDDC6',1)]); blend([ball((.93,-.05,1.68),(.27,.24,.3)),ball((.93,-.05,1.82),(.25,.22,.2))],b,.02,4)
        for s in(-1,1): ball((.93+s*.1,-.25,1.93),(.1,.05,.1),w); ball((.93+s*.1,-.3,1.93),(.055,.03,.06),mat('#17131C',gloss=True)); tube([(.93+s*.14,-.08,2.02),(.93+s*.22,-.08,2.2)],[.09,.01],mat('#7A5A40')); ball((.93+s*.26,-.05,1.68),(.07,.16,.2),mat('#7A5A40')); ball((.93+s*.09,-.2,1.39),(.06,.08,.04),mat('#FFA94D'))
        tube([(.93,-.28,1.88),(.93,-.36,1.82)],[.05,.01],mat('#FFA94D'))
    elif x=='lightning': bolt(.17,mat('#FF5C6C'),(.3,-.9,HZ+.52),(-.35,0,.25),.05)
    elif x=='snitch':
        c=(1.36,-.3,HZ+.78); ball(c,.2,mat('#FFD043')); ring(.2,.018,mat('#E0A100'),c,ry=.2,tilt=.5)
        for s in(-1,1): 
            for i in(0,1,2): ball((c[0]+s*(.34+.06*i),c[1]+.05,c[2]+.12-.09*i),(.2-.03*i,.03,.06),w,(0,-s*(.5-.35*i),0))
    elif x=='roundglasses': glasses(ink,.26,.03)
    elif x=='glasses': glasses(mat('#4C6FE0'),.29,.045)
    elif x=='eaglegoggles': glasses(mat('#E8590C'),.31,.07); 
    elif x=='sweatband': lathe([(1.13,.42),(1.18,.46),(1.18,.66),(1.11,.7)],mat('#FF5C6C',stripes=('Z',22,WHITE,3.0,.72)),(0,.03,HZ),sy=.96)
    elif x=='monocle': vring(.28,.045,gold,(.36,-1.03,HZ-.03)); tube([(.58,-1.0,HZ-.2),(.85,-.95,HZ-.6),(.75,-.7,HZ-1.0),(.5,-.5,HZ-1.2)],.018,gold)
    elif x=='shades':
        p=mat('#FF4F86',gloss=True)
        for s in(-1,1): heart(.33,p,(s*.37,-1.05,HZ-.02),(0,0,s*.15),.08); tube([(s*.66,-1.0,HZ+.1),(s*.95,-.65,HZ+.08),(s*1.03,-.2,HZ+.02)],.035,mat('#D93C6E'))
        tube([(-.12,-1.07,HZ+.08),(.12,-1.07,HZ+.08)],.035,mat('#D93C6E'))
    elif x=='clips': star(.19,gold,(-.78,-.78,HZ+.62),(-.2,0,-.75),.08); star(.15,mat('#FF8FB1'),(-.5,-.98,HZ+.78),(-.3,0,-.45),.08)
    elif x=='earpencil':
        o=[tube([(1.0,-.25,HZ+.75),(1.22,-.55,HZ-.25)],.075,gold,sharp=True),tube([(.965,-.2,HZ+.9),(1.0,-.25,HZ+.75)],.08,mat('#FF8FB1'),sharp=True),tube([(1.22,-.55,HZ-.25),(1.265,-.61,HZ-.45)],[.075,.012],mat('#F4D3A1'),sharp=True),tube([(1.25,-.59,HZ-.385),(1.268,-.614,HZ-.46)],[.028,.006],ink,sharp=True)]
    elif x=='mustache':
        for s in(-1,1): tube([(s*.02,-1.02,HZ-.36),(s*.2,-1.03,HZ-.34),(s*.36,-.98,HZ-.42),(s*.46,-.92,HZ-.3)],[.07,.095,.06,.01],mat('#5C3B21'))
    elif x=='eyepatch': ball((.36,-.93,HZ-.03),(.27,.09,.25),ink); tube([(.55,-.93,HZ+.08),(.9,-.6,HZ+.25),(1.08,-.1,HZ+.35)],.03,ink); tube([(.18,-.98,HZ+.12),(-.3,-.97,HZ+.42),(-.8,-.75,HZ+.72)],.03,ink)
    elif x=='starmask':
        p=mat('#9775FA'); o=blend([ball((s*.37,-.72,HZ-.02),(.4,.28,.27)) for s in(-1,1)]+[ball((0,-.85,HZ+.0),(.2,.18,.12))],p,.022,3)
        for s in(-1,1): cut(o,ball((s*.36,-.95,HZ-.03),(.215,.5,.25)))
        for s in(-1,1): tube([(s*.72,-.7,HZ+.05),(s*1.0,-.3,HZ+.12)],[.08,.04],p)
        star(.09,gold,(0,-1.06,HZ+.13),depth=.05)
    elif x in('sparkles','snowsparkle'):
        for (a,b,r),c in zip(((-1.3,.8,.24),(1.35,.55,.21),(1.5,-.75,.17),(-1.45,-.8,.17),(1.25,1.4,.14)),('#FFE066','#B197FC','#FF8FB1','#4DABF7','#FFE066')):
            if x=='sparkles': star(r,mat(c,emit=.15),(a,-.4,HZ+b),(0,a*.1,0))
            else: flake(r,mat('#E4F4FF',emit=.2),(a,-.4,HZ+b))
CHEST=['goldstar','medal','owlpal','scarf','scarfG','scarfH','scarfR','scarfS']
FACE=['freckles','paint','cheekstars','whiskers']
FRONT='lightning snitch roundglasses glasses eaglegoggles sweatband monocle shades clips earpencil mustache eyepatch starmask sparkles snowsparkle'.split()
HAIRS='short bob long ponytail pigtails spiky curly puff buns braids'.split()
OUTFITS='tee stripes hoodie dress overalls jersey star hero robe pajamas karate sweater astro quidkit cloak wizsweater explorer champjacket raincoat suit'.split()
def job(n):
    k,_,v=n.partition('_'); reset('av')
    if n=='head': head(); layer(n)
    elif n=='arms': armskin(); layer(n)
    elif k=='hf': 
        head(True); tag('head'); hair(v,'f'); layer(n,hold=('head',)); shadow('hs_'+v,('head',),('vis',))
    elif k=='hb': hair(v,'b'); layer(n)
    elif k=='of': head(True); tag('head'); outfit(v); layer(n,cast=('head',))
    elif k=='hat':
        head(True); 
        if v not in('ninjaband','laurel','tiara','flowers','headphones','catears','bunnyears'): cap(mat(T()))
        else: cap(mat(T()))
        tag('head'); (gearhat if v in GH else hat)(v); layer(n,hold=('head',)); shadow('hts_'+v,('head',),('vis',))
    elif k=='ex': 
        head(True); tag('head'); extra(v)
        if v in CHEST: layer(n,cast=('head',))
        else: layer(n,hold=('head',) if v not in FACE else ())
    elif k=='eye': feyes(v); tag('vis'); layer(n)
    elif k=='mo': fmouth(v); layer(n)
    elif k=='br': brows(v=='worry'); layer(n)
ALL=['head','arms','eye_dots','eye_sparkly','eye_happy','eye_starry','mo_smile','mo_grin','mo_tongue','mo_ooh','mo_happy','mo_worry','br_base','br_worry']+['hf_'+h for h in HAIRS]+['hb_'+h for h in BACKS]+['of_'+o for o in OUTFITS]+['hat_'+h for h in HATS+GH]+['ex_'+e for e in CHEST+FACE+FRONT]
if __name__=='__main__':
    import traceback
    want=sys.argv[1:] or ALL
    for n in want:
        try: job(n)
        except Exception: print('FAIL',n); traceback.print_exc()
