# the broom and the little golden ball for the flying game
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng import *
def broom():        # 220 x 46 box, 50 px a unit: bristles left, handle right
    tube([(-1.15,0,-.02),(.2,0,.04),(1.4,0,.02),(2.02,0,.10)],[.085,.08,.075,.07],mat('#9C6B3C',noise=18)); ball((2.03,0,.10),(.09,.09,.09),mat('#7A5230'))
    import random; R=random.Random(3); ms=[mat(q,bump=.5) for q in('#E7B65C','#D9A244','#F2CB7A')]
    for j in range(46):
        a=R.uniform(0,6.28); d=R.uniform(.15,1); y,z=math.cos(a)*d,math.sin(a)*d; L=R.uniform(.80,.98)
        tube([(-1.15,y*.1,z*.1),(-1.5,y*.26,z*.27),(-1.15-L,y*.2,z*.33-.02)],[.055,.06,.012],ms[j%3])
    rb=mat('#7A55EE')
    for x in(-1.2,-1.09): vr=ring(.155,.05,rb,(0,0,0)); vr.rotation_euler=(0,math.pi/2,0); vr.location=(x,0,0)
def snitch():       # 80 x 44 box, 22 px a unit
    g=mat('#FFCB2E',rough=.22,bump=0); ball((0,-.1,0),.46,g); gd=mat('#D99A12',rough=.3,bump=0)
    for t in(-.17,.17): tube([(.47*math.cos(a)*math.cos(t*2.0),-.1+.47*math.sin(a),t+.05*math.sin(a*2)) for a in[math.pi+i*math.pi/14 for i in range(15)]],.022,gd)
    for q in(-1,1):
        for i,(a,L) in enumerate(((36,1.35),(17,1.2),(-1,.95))):
            a=math.radians(a); blend([tube([(q*.3,.12+.03*i,.06-.05*i),(q*(.3+L*.5*math.cos(a)),.12+.03*i,.06-.05*i+L*.62*math.sin(a)),(q*(.3+L*math.cos(a)),.12+.03*i,.06-.05*i+L*math.sin(a))],[.08,.21,.03])],mat('#F4F7FF' if i!=1 else '#DCE5FB'),.022,2)
if __name__=='__main__':
    for n in('broom','snitch'): reset(n); globals()[n](); layer('q_'+n)
