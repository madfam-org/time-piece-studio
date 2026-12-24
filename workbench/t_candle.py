from law import family
import json, random, re, math
from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
m=json.load(open('parts/candle-clock/project.json')); random.seed(4)
key=[k for k in m['constraints'][0] if isinstance(m['constraints'][0][k],str) and '<=' in m['constraints'][0][k]][0]
def holds(e,env): return bool(eval(re.sub(r"!(?!=)"," not ",e.replace("&&"," and ").replace("||"," or ")),{"__builtins__":{}},env))
n=0;t=0
while n<200:
    t+=1; o={}
    for p in m['parameters']:
        v=p['default'] if t==1 or random.random()<.35 else p['min']+round((p['max']-p['min'])*random.random()/p['step'])*p['step']; o[p['id']]=int(round(v)) if isinstance(p['default'],int) and p['step']==1 else round(v,3)
    if not all(holds(c[key],o) for c in m['constraints']): continue
    n+=1; f=family('candle-clock',o)
    pts=[f['along'](f['TRAIL']*k/2000) for k in range(2001)]; L=sum(math.dist(a,b) for a,b in zip(pts,pts[1:])); assert abs(L/f['TRAIL']-1)<.01,(o,L,f['TRAIL'])
    way=LineString(pts).buffer(f['groove']/2,cap_style=3,join_style=2)
    assert f['FULL']>=1,o
    for i,(x,y) in enumerate(f['pegs']()):
        d=Point(x,y).buffer((f['PEG']+f['play'])/2); a=d.intersection(way).area; assert a<1e-6,(o,i,a)
        near=math.dist((x,y),f['along']((i+1)*f['trail'])); assert near<=f['groove']+f['PITCH']*1.2,(o,i,near)
    if n==1: print({k:round(f[k],2) for k in ('TURNS','PITCH','TRAIL','FULL','PEG','TIP')})
print(n,'of',t)
