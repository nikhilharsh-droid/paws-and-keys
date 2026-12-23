# raw layers -> cropped, coloured WebP files + a small list of where each one sits (clay-list.js)
import sys,json,glob,os
from post import *
from comp import HC,SK,OC
from petgrid import PC
from concurrent.futures import ProcessPoolExecutor
DST=sys.argv[1]; os.makedirs(DST,exist_ok=True)
PCOL=dict(natural=None,pink='#FFB3D1',lilac='#CDBBFF',sky='#9AD0FF',mint='#A8E6CF',gold='#FFD166',midnight='#5C6B9E',rainbow='rainbow',peach='#FFC9A8',cocoa='#8D6346',berry='#C2255C')
BR={k:(v if k!='rainbow' else '#6B4423') for k,v in HC.items()}
BR['black']='#2B2730'
def tints(n):
    if n[:3] in('hf_','hb_'): return HC
    if n in('head','arms'): return SK
    if n[:3]=='of_': return OC
    if n[:3]=='br_': return BR
    if n[:4]=='pet_': return {k:(v or PC[n[4:]]) for k,v in PCOL.items()}
    return None
def one(n):
    z=np.load(f'{RAW}/{n}.npz'); a=z['a'].astype(np.float32); t=tints(n) if z['B'].shape[0]>1 and np.abs(z['B'].astype(np.float32)[a>.5]).max()>.02 else None
    ys,xs=np.where(a>.02); h,w=a.shape; x0,x1,y0,y1=max(0,xs.min()-1),min(w,xs.max()+2),max(0,ys.min()-1),min(h,ys.max()+2)
    H=48 if n[:2]=='g_' else 46 if n=='q_broom' else 44 if n=='q_snitch' else 120 if n[:3] in('pa_','fm_','cr_') or n[:4]=='pet_' else 244; q=H/h; size=0
    for c,v in (t or {'':None}).items():
        im=make(n,v).crop((x0,y0,x1,y1)); f=f'{DST}/{n.lower()}{"-"+c if c else ""}.webp'; im.save(f,quality=84,alpha_quality=88,method=5); size+=os.path.getsize(f)
    return n,[round(float(v)*q,2) for v in(x0,y0,x1-x0,y1-y0)]+([1] if t else []),len(t or [1]),size
if __name__=='__main__':
    N=sorted(os.path.basename(f)[:-4] for f in glob.glob(RAW+'/*.npz'))
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(one,N))
    L={r[0]:r[1] for r in R}
    open(os.path.join(os.path.dirname(DST.rstrip('/')),'clay-list.js'),'w').write('/* where each clay picture sits: x, y, width, height, and 1 when it comes in several colours. Made by look3d-work/render/export.py */\nconst CLAY = '+json.dumps(L,separators=(',',':'))+';\n')
    print(len(N),'layers',sum(r[2] for r in R),'files',round(sum(r[3] for r in R)/1e6,2),'MB')
