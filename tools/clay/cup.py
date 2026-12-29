# House Cup trophy (Dec 29): a gold clay cup with handles and a ribbon in the house's colours. One picture per house.
import sys,os,math; sys.path.insert(0,'/home/user/paws-and-keys/tools/clay')
from eng import *
from mathutils import Vector
H=dict(G=('#A6262C','#F2C14E'),H=('#E0A82E','#2B2B2B'),R=('#2350A8','#C08A4E'),S=('#1E7B4A','#C9D1D9'))
def cup(k):
    reset('pet'); a,b=H[k]; gold=mat('#FFC531',rough=.32,bump=.15); dk=mat('#C98A0E',rough=.4,bump=.15); wood=mat('#6B3F1D',rough=.7)
    lathe([(.0,2.98),(.74,2.98),(.80,2.90),(.78,2.55),(.68,2.15),(.46,1.80),(.20,1.62),(.15,1.40),(.17,1.15),(.30,1.0),(.42,.92),(.0,.92)],gold,(0,0,0))
    lathe([(.0,.92),(.62,.92),(.66,.82),(.66,.36),(.0,.36)],wood,(0,0,0)); lathe([(.0,.36),(.74,.36),(.78,.30),(.78,.12),(.0,.12)],wood,(0,0,0))
    for q in(-1,1): tube([(q*.74,0,2.70),(q*1.18,0,2.62),(q*1.12,0,2.10),(q*.58,0,1.98)],[.10,.11,.10,.08],gold)
    ring(.80,.06,dk,(0,0,2.92))
    # the house ribbon round the cup, with two tails
    rb=mat(a,rough=.8,bump=.4); r2=mat(b,rough=.8,bump=.4)
    lathe([(.73,2.36),(.79,2.40),(.80,2.56),(.75,2.60)],rb,(0,0,0),seg=48); lathe([(.70,2.27),(.75,2.30),(.77,2.36),(.73,2.38)],r2,(0,0,0),seg=48)
    for q in(-1,1): plate([(-.11,0),(.11,0),(.14,-.62),(0,-.50),(-.14,-.62)],.05,rb,(q*.22,-.82,2.36),(0,q*.25,q*.12),.02)
    ball((0,-.80,2.42),(.17,.08,.15),r2)
    star(.22,mat('#FFF3B0',rough=.3,emit=.2),(0,-.70,1.62+.95),(math.pi/2,0,0),.06)
    bpy.context.view_layer.update(); layer('hcup_'+k)
if __name__=='__main__':
    for k in sys.argv[1:] or list(H): cup(k)
