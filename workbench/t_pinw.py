from law import *
from collections import Counter
import sys
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
def test(v={},draw=None):
    f=family('pinwheel-escapement',v); R,N=f['R'],f['pins']; pin=Point(R,0).buffer(f['pin_dia']/2,24).intersection(poly([(R-9,-9),(R+9,-9),(R+9,0),(R-9,0)]))
    w=unary_union([affinity.rotate(pin,360*k/N,origin=(0,0)) for k in range(N) if min(k,N-k)*360/N<50]); toes=[poly(f['toe_points'](s)) for s in (-1,1)]; T=unary_union(toes)
    at=lambda th: affinity.translate(affinity.rotate(T,th,origin=(0,0)),R,f['arm'])
    A=f['lift']/2+1.2; W=unary_union([affinity.rotate(pin,360*k/N,origin=(0,0)) for k in range(N)])
    t=cycle(W,at,swing(A,60),step=.05,back=2.0)
    if t is None: return ['jam']
    p=360/N; m=[]; turn=t[-1][1]-t[0][1]
    if not .5*p<turn<1.02*p: m.append(f'turn')
    if draw: print(turn,p,jumps(t,.3)); picture([(affinity.rotate(W,-t[0][1],origin=(0,0)).intersection(Point(R,0).buffer(22)),(201,162,74,255)),(at(t[0][0]),(120,140,170,255))],draw)
    b=[y-x for (_,x),(_,y) in zip(t,t[1:])]
    if min(b)<-.02: m.append('recoil')
    return m
print(test({},S+'pw.png')); c=Counter()
for v in samples('pinwheel-escapement',int(sys.argv[1]),3):
    m=test(v); c.update(m or ['ok'])
    if m and sum(c.values())-c['ok']<5: print(m,v)
print(c)
