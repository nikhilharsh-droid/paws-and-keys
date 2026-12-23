# merge.py NEWDIR: adds newly exported pictures and their places to game/src/clay-list.js and assets-clay/
import sys,json,re,shutil,glob,os
N=sys.argv[1]; G=os.path.dirname(os.path.abspath(__file__))+'/../'
rd=lambda f:json.loads(re.search(r'const CLAY = (\{.*\});',open(f).read(),re.S)[1])
f=G+'game/src/clay-list.js'; L=rd(f); L.update(rd(N+'/clay-list.js')); L=dict(sorted(L.items()))
s=open(f).read(); open(f,'w').write(s[:s.index('const CLAY')]+'const CLAY = '+json.dumps(L,separators=(',',':'))+';\n')
os.makedirs(G+sys.argv[2],exist_ok=True); n=0
for p in glob.glob(N+'/clay/*.webp'): shutil.copy(p,G+sys.argv[2]); n+=1
print(len(L),'entries',n,'files copied')
