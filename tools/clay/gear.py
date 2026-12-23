import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng import *
from mathutils import Matrix
C=dict(woodsword=('#E9B57A','#B57B3F','#8C5E33'),stonesword=('#C9D1E0','#727D97','#8C5E33'),goldsword=('#FFE38A','#D9A21E','#7A5BDF'),lavahammer=('#FF7A1F','#C9400F','#8C5E33'),crystalsword=('#D9CCFF','#7A5BDF','#2F84D2'),starwand=('#FFE066','#DB950F','#B197FC'),woodshield=('#E3A866','#B57B3F'),brickshield=('#DE6B58','#F8D3C9'),iceshield=('#BFE6FF','#FFFFFF'),goldshield=('#F7C531','#C9921A'),rainbowshield=('#FFFFFF','#B197FC'))
def turn(deg):
    bpy.context.view_layer.update(); R=Matrix.Rotation(math.radians(deg),4,'Y')
    for o in bpy.data.objects:
        if o.type=='MESH': o.matrix_world=R@o.matrix_world
def gear(k):
    c=C[k]
    if 'sword' in k:
        plate([(-.27,-.5),(.27,-.5),(.27,1.1),(0,1.55),(-.27,1.1)],.2,mat(c[0]),bev=.06); tube([(0,-.13,-.4),(0,-.13,1.1)],.035,mat(c[1])); blend([rbox(1.4,.24,None,(0,0,-.6),.3,r=.1)],mat(c[1]),.03,3); tube([(0,0,-.7),(0,0,-1.3)],.12,mat(c[2])); ball((0,0,-1.42),.17,mat(c[1])); turn(45)
    elif k=='lavahammer':
        tube([(0,0,.6),(0,0,-1.5)],.14,mat(c[2])); blend([rbox(1.9,.85,None,(0,0,.9),.8,r=.2)],mat(c[0]),.04,4)
        for z in(.7,.9,1.1): tube([(-.7,-.44,z),(-.3,-.46,z+.08),(.2,-.46,z-.06),(.7,-.44,z+.04)],.035,mat('#FFD166',emit=.4))
        turn(35)
    elif k=='starwand': tube([(0,0,.3),(0,0,-1.5)],[.1,.13],mat(c[2])); star(.8,mat(c[0],emit=.1),(0,-.05,.8),depth=.3); ball((0,0,.12),.16,mat(c[1])); ball((0,0,-1.5),.16,mat(c[1])); turn(30)
    else:
        P=[(0,1.4),(1.15,1.0),(1.15,.1)]+[(1.15*math.cos(t),.1-1.55*math.sin(t)**1.0) for t in[i*math.pi/16 for i in range(1,16)]]+[(-1.15,.1),(-1.15,1.0)]
        rb='rainbow' in k; m=mat(c[0]) if not rb else None
        if rb:
            m=mat('#FF6B6B',blobs=[((0,0,-9.1+z),(9,9,10),.004,q,1) for z,q in((.0,'#FFA94D'),(-.45,'#FFE066'),(-.9,'#69DB7C'),(-1.35,'#4DABF7'),(-1.8,'#B197FC'))])
        plate(P,.3,m,bev=.1); rim=mat(c[1] if k!='iceshield' else '#7CC4F2'); tube([(x*.97,-.13,z*.97) for x,z in P],.09,rim,cyclic=True,sharp=True)
        if k=='woodshield': [tube([(x,-.16,1.0-abs(x)*.3),(x,-.16,-1.0+abs(x)*.7)],.025,mat(c[1])) for x in(-.55,0,.55)]; ball((0,-.18,0),(.3,.16,.3),mat('#C9CEDF'))
        if k=='brickshield':
            for i,z in enumerate((.75,.3,-.15,-.6)): tube([(-1.0+.3*max(0,-z),-.16,z),(1.0-.3*max(0,-z),-.16,z)],.03,mat(c[1])); [tube([(x,-.16,z),(x,-.16,z+.45 if z<.7 else 1.05)],.03,mat(c[1])) for x in((-.5,.5) if i%2 else (0,))]
        if k=='iceshield': flake(.7,mat('#FFFFFF'),(0,-.18,.1),.07)
        if k=='goldshield': star(.55,mat('#FFF1A6'),(0,-.18,.1),depth=.12)
        if rb: heart(.4,mat('#FFFFFF'),(0,-.18,.1),depth=.1)
if __name__=='__main__':
    for n in sys.argv[1:] or C: reset('gear'); gear(n); layer('g_'+n)
