"""The bent fork, swinging, against the escape wheel, the roller and the pallet arms."""
from flat25 import *
import law, sys
from shapely.geometry import Point
from collections import Counter
def test(v):
    f=parts('lever-escapement',v); D=f['D']; R=f['outer_dia']/2; A=f['swing']/2; out=[]
    fork=f['lever_fork'](f['FORK'],0.0).rotate((0,0,0),(0,0,1),f['bend']).shadow()
    for a in (-A,0,A):
        g=law.affinity.rotate(fork,a,origin=(0,0))
        if g.distance(Point(0,-D).buffer(R))<.3: out.append(f"wheel")
    s=f['fork_sizes'](f['FORK']); b=math.radians(f['bend']); c=s['centre']; st=(-c*math.sin(b),c*math.cos(b))
    if math.hypot(st[0],st[1]+D)<R+2: out.append('staff in the wheel')
    arms=unary_union([Polygon(p) for p in f['stones']()])
    if fork.distance(arms)<.5: out.append('fork on a stone')
    return out
if __name__=='__main__':
    c=Counter(); keep={}
    for v in law.samples('lever-escapement',int(sys.argv[1]),3):
        v['bend']=float(__import__('random').Random(str(v)).randrange(-90,91,5))
        b=sorted(set(test(v))); c.update(b or ['ok']); 
        for q in b: keep.setdefault(q,[]).append((v['bend'],v))
    print(c)
    for q in keep: print(q, sorted(x[0] for x in keep[q])); print(min(keep[q],key=lambda x:abs(x[0]))[1])
