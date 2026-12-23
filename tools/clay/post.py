# colours the raw layers and writes small WebP pictures
import numpy as np, sys, os
from PIL import Image
RAW=os.environ.get('CLAYOUT','/tmp/work/look/raw')
f=lambda v:np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
g=lambda v:np.where(v<=.0031308,v*12.92,1.055*np.maximum(v,1e-9)**(1/2.4)-.055)
lin=lambda h:f(np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32))
RB=['#FF6B6B','#FFD43B','#51CF66','#4DABF7','#B197FC']
def rainbow(h,w):
    y,x=np.mgrid[0:h,0:w]; t=np.clip((x/w*.5+y/h*.9)*1.25-.18,0,1); c=np.array([lin(q) for q in RB]); return np.stack([np.interp(t,np.linspace(0,1,5),c[:,i]) for i in range(3)],2)
def make(name,tint=None):
    z=np.load(f'{RAW}/{name}.npz'); A=z['A'].astype(np.float32); a=np.clip(z['a'].astype(np.float32),0,1)
    if tint is not None and z['B'].shape[0]>1: A=A+z['B'].astype(np.float32)*(rainbow(*a.shape) if tint=='rainbow' else lin(tint))
    rgb=g(np.clip(A/np.maximum(a,1e-3)[...,None],0,1)); return Image.fromarray((np.dstack([rgb,a])*255+.5).astype(np.uint8),'RGBA')
