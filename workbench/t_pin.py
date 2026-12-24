from law import *
from collections import Counter
import sys
def test(v,draw=None):
    f=family('pin-pallet-escapement',v); w=poly(f['wheel_points']()); A=f['swing']/2; p=360/f['teeth']
    b=unary_union([Point(c).buffer(f['PIN'],64) for c in f['pins']()]); at=lambda th: affinity.translate(affinity.rotate(b,-th,origin=(0,0)),0,f['D'])
    t=cycle(w,at,swing(A,30)); m=[]
    if draw: picture([(affinity.rotate(w,-(t[0][1] if t else 0),origin=(0,0)),(201,162,74,255)),(at(-A),(150,160,170,255))],draw)
    if t is None: return ['jam']
    if not p*.5<t[-1][1]-t[0][1]<p*1.02: m.append('turn')
    if not w.is_valid or w.geom_type!='Polygon' or poly(f['wheel_points']()).area<0: m.append('wheel')
    if not v and draw: print([(round(a,1),round(b,2)) for a,b in t[::4]], jumps(t))
    return m
S='/private/tmp/claude-502/-Users-aldoruizluna-labspace/fa6b0fd5-9a77-4060-a8b7-d691b2976bb2/scratchpad/'
print(test({},S+'pp.png')); why=Counter(); n=0
for v in samples('pin-pallet-escapement',int(sys.argv[1]),3):
    m=test(v)
    if m: n+=1; why.update(m); (n<4) and print(m,{k:x for k,x in v.items() if k in('teeth','outer_dia','tooth_height','pallet_pin','swing','lock','drop','draw')})
print(n,why)
