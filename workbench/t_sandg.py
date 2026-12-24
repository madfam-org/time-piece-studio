from law import family
import math, random, json, re
m=json.load(open('parts/sand-glass/project.json')); random.seed(4)
def holds(e,env): return bool(eval(re.sub(r"!(?!=)"," not ",e.replace("&&"," and ").replace("||"," or ")),{"__builtins__":{}},env))
key=[k for k in m['constraints'][0] if isinstance(m['constraints'][0][k],str) and '>=' in m['constraints'][0][k]][0]
n=0; tries=0
while n<300:
    tries+=1; o={}
    for p in m['parameters']:
        v=p['default'] if tries==1 or random.random()<.35 else p['min']+round((p['max']-p['min'])*random.random()/p['step'])*p['step']; o[p['id']]=int(round(v)) if isinstance(p['default'],int) and p['step']==1 else round(v,3)
    if not all(holds(c[key],o) for c in m['constraints']): continue
    n+=1; f=family('sand-glass',o)
    full=f['volume']([(0.0,f['LEVELS'][0])]+[(f['inner'](z),z) for z in f['LEVELS']]+[(0.0,f['END'])])
    for b,share in ((False,1-f['passed']),(True,f['passed'])):
        out=f['pile'](share*f['SAND'],b); v=f['volume'](out); assert abs(v/(share*f['SAND'])-1)<.002,(o,b,v,share*f['SAND'],full)
        top=max(z for r,z in out); assert top<=f['END'],(o,b,top)
        assert min(math.dist(p,q) for p,q in zip(out,out[1:]+out[:1]))>1e-3,(o,b,out)
    if n==1: print({k:round(f[k],2) for k in ('SAND','FLOW','END','NECK')}, 'bulb holds',round(full), 'share',round(f['SAND']/full,2))
print(n,'of',tries)
