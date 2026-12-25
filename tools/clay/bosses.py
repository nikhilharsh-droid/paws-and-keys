# Team Raid boss lineup (Dec 25): one giant boss a day from Dec 26 to Jan 1, built with the critter builder from their own
# attributes (original designs). Run: CLAYOUT=dir SAMPLES=40 python3 bosses.py [id ...]; pictures are cr_rb_{id}-2.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import critters as C
BOSSES={
 'icedragon':('dragon',dict(name='Ice Dragon',rare=4,shape='tall',c='#8FD3FF',b='#E6F7FF',ears='horns',wings='bat',tail='spike',feet=1,mouth='fang',pat='stars',pc='#FFFFFF',gem='#FFFFFF',claws=1,crown=1)),
 'basilisk':('snake',dict(name='Basilisk',rare=4,shape='long',c='#3FA34D',b='#C8F2B0',pat='stripes',pc='#2B7A36',tail='spike',feet=1,ears='crest',mouth='fang',eyes='sparkle',crown=1,gem='#FFD43B')),
 'lavagolem':('rock',dict(name='Lava Golem',rare=4,shape='tall',c='#6A5560',b='#9C8790',pat='spots',pc='#FF7A2E',gem='#FF922B',claws=1,feet=1,mouth='fang')),
 'kraken':('squid',dict(name='Storm Kraken',rare=4,shape='blob',c='#4C5FD6',b='#D6DDFF',pat='spots',pc='#2F3FA8',ears='fin',gem='#FFE066',eyes='sparkle',crown=1)),
 'shadowowl':('owl',dict(name='Shadow Owl',rare=4,shape='tall',c='#5B4A8F',b='#C9BCF2',ears='crest',wings='feather',mouth='beak',gem='#B6F36A',pat='stars',pc='#E9E3FF',feet=1,eyes='sparkle')),
 'fwphoenix':('bird',dict(name='Firework Phoenix',rare=4,shape='tall',c='#FF4F86',b='#FFE0EC',ears='crest',wings='feather',tail='flame',mouth='beak',feet=1,eyes='sparkle',pat='stars',pc='#FFE27A',gem='#FFD43B')),
 'nydragon':('dragon',dict(name='New Year Dragon',rare=4,shape='tall',c='#FFC83D',b='#FFF3BF',ears='horns',wings='bat',tail='spike',feet=1,mouth='fang',pat='stars',pc='#FF5C6C',gem='#FF5C6C',claws=1,crown=1,eyes='sparkle')),
}
for k,(kind,a) in BOSSES.items(): C.KIND['rb_'+k]=kind; C.DATA['rb_'+k+'-2']=a
import math
from eng import ball,tube,mat,blend,star
from mathutils import Vector
def snake(key):      # the Basilisk: a long snake in a coil on the ground, its neck rising to a crowned head facing us
    a=C.DATA[key]; c=a['c']; pc=a['pc']; lt=a['b']; m=mat(c)
    P=[];R=[]; turns=2.0; n=40
    for i in range(n+1):                       # tail tip in front, winding round twice and up
        u=i/n; t=-math.pi*.30+u*turns*2*math.pi; r=1.30-.38*u; P.append((r*math.cos(t),.45+r*.62*math.sin(t),.18+.66*u)); R.append(.05+.25*min(1,u*2.6))
    P+=[(-.02,.06,1.02),(.05,-.06,1.38),(-.05,-.18,1.72),(0,-.26,2.0)]; R+=[.30,.28,.26,.25]
    tube(P[:n+1],R[:n+1],m)                    # the coil stays its own piece, so the two rounds show apart
    body=tube(P[n-3:],R[n-3:])
    head=[ball((0,-.36,2.20),(.50,.50,.36)),ball((0,-.72,2.10),(.36,.34,.25)),ball((0,-.30,2.02),(.40,.40,.28))]
    C.BODY=blend([body]+head,mat(c),.03,6); bpy.context.view_layer.update()
    x,y,z=P[0]; tube([(x,y,z),(x+.14,y-.10,z+.01),(x+.30,y-.16,z+.06)],[.05,.04,.008],mat('#FFD43B',rough=.5))
    dm=mat(pc)
    for i in range(4,n,2):                     # diamond scales along the top of the coil
        x,y,z=P[i]; t=math.atan2((y-.45)/.62,x); ball((x,y,z+R[i]*.9),(R[i]*.5,R[i]*.5,.06),dm,(0,0,t+math.pi/4))
    bm=mat(lt)
    for j in range(7):                         # pale belly scales up the front of the neck
        z=.95+j*.14; xx=.02*math.sin(j); p,_=C.surf(xx,z); ball((xx,p.y+.02,z),(.19,.07,.065),bm)
    for q in(-1,1): C.eye(q,.27,2.30,'sparkle','#FFD43B',.82)
    for q in(-1,1): p,_=C.surf(q*.10,2.08); ball(tuple(p),(.04,.03,.025),mat('#173B1E'))
    p,_=C.surf(0,1.98); y=p.y
    tube([(-.20,y+.02,2.00),(-.08,y-.03,1.94),(.08,y-.03,1.94),(.20,y+.02,2.00)],[.012,.022,.022,.012],mat('#173B1E'))
    for x in(-.10,.10): tube([(x,y-.01,1.96),(x,y-.04,1.84)],[.035,.006],mat('#FFFFFF',gloss=True))
    tg=mat('#E0485A',gloss=True); tube([(0,y,1.92),(0,y-.16,1.86),(0,y-.30,1.80)],[.03,.028,.02],tg)
    for q in(-1,1): tube([(0,y-.30,1.80),(q*.07,y-.40,1.77)],[.02,.008],tg)
    for i,(x,z) in enumerate(((-.22,2.46),(.22,2.46),(0,2.30))): pass
    C.crown(2.46,.70,-.30)
    if a.get('gem'): p,_=C.surf(0,2.52); 
    C.finish(2,True)
_build=C.build
def build(key):
    if key=='rb_basilisk-2': return snake(key)
    return _build(key)
C.build=build
import bpy
if __name__=='__main__':
    import traceback
    for k in sys.argv[1:] or list(BOSSES):
        try: C.job('rb_'+k+'-2')
        except Exception: print('FAIL',k); traceback.print_exc()
